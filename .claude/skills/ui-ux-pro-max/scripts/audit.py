#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check finished UI code for generic design defaults and accessibility errors.

Usage:
    python audit.py <file-or-folder> [...]        # report
    python audit.py src --strict                  # exit 1 on any error
    python audit.py index.html --json

It reads HTML, CSS, JSX, TSX, Vue, Svelte and Astro files. Pattern matching
finds likely problems, not proven ones, so read each finding before changing
anything. To keep something on purpose, put this in a comment in the file:
    design-audit-ignore: eyebrow, three-cards
"""

import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

EXTENSIONS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SKIP_DIRS = {"node_modules", "dist", "build", ".next", ".git", "vendor", "coverage", ".svelte-kit", "out"}
TELLS_FILE = Path(__file__).parent.parent / "data" / "ai-tells.csv"

# id -> (level, message, fix). Tells take their text from ai-tells.csv.
A11Y = {
    "img-alt": ("error", "Image without an alt attribute", "Describe it, or use alt=\"\" if it is decoration"),
    "zoom-blocked": ("error", "Viewport blocks zoom", "Remove user-scalable=no and maximum-scale"),
    "focus-removed": ("error", "Focus outline removed with no replacement", "Add a :focus-visible style"),
    "placeholder-label": ("error", "Input has a placeholder but no label", "Add a visible label or aria-label"),
    "icon-button-name": ("error", "Icon button without an accessible name", "Add aria-label"),
    "reduced-motion": ("warning", "Animation with no prefers-reduced-motion rule", "Turn off non-essential motion in that media query"),
    "transition-all": ("warning", "transition: all", "Name the properties, usually transform and opacity"),
    "lorem": ("error", "Lorem ipsum left in the page", "Write the real text"),
}
EMOJI = r"[\U0001F300-\U0001FAFF\u2728\u26A1\u2705\u2B50]"


def _find(pattern, text, flags=re.I | re.S):
    return [m.start() for m in re.finditer(pattern, text, flags)]


def _strip_comments(text):
    """Blank out comments and code samples but keep offsets, so line numbers stay correct."""
    blank = lambda m: re.sub(r"[^\n]", " ", m.group(0))  # noqa: E731
    text = re.sub(r"<!--.*?-->", blank, text, flags=re.S)
    text = re.sub(r"<(pre|code)\b[^>]*>.*?</\1>", blank, text, flags=re.S | re.I)
    return re.sub(r"/\*.*?\*/", blank, text, flags=re.S)


def _tells(text):
    """Yield (rule id, offset) for generic design patterns."""
    purple = r"(?:from|via|to)-(?:purple|violet|indigo|fuchsia)-\d+"
    for pos in _find(r"(?:bg-gradient-to|bg-linear-to)-\w+[^\"'`]*?" + purple, text):
        yield "default-gradient", pos
    for match in re.finditer(r"(?:linear|radial|conic)-gradient\([^;{}]*", text, re.I):
        for raw in re.findall(r"#([0-9a-f]{6})\b", match.group(0), re.I):
            red, green, blue = (int(raw[i:i + 2], 16) for i in (0, 2, 4))
            if blue > 180 and red > 70 and green < min(red, blue) - 15:
                yield "default-gradient", match.start()
                break
    for pos in _find(r"(?:-webkit-)?background-clip:\s*text|\bbg-clip-text\b", text):
        yield "gradient-text", pos
    for pos in _find(r"class(?:Name)?=[\"'][^\"']*\buppercase\b[^\"']*\btracking-\w+|"
                     r"class(?:Name)?=[\"'][^\"']*\btracking-\w+[^\"']*\buppercase\b", text):
        yield "eyebrow", pos
    for match in re.finditer(r"\{([^{}]*)\}", text):
        body = match.group(1)
        if re.search(r"text-transform:\s*uppercase", body) and re.search(r"letter-spacing:\s*0?\.\d", body):
            yield "eyebrow", match.start()
    for match in re.finditer(r"<h1\b[^>]*>(.*?)</h1>", text, re.I | re.S):
        if re.search(r"<(?:em|i|span|strong|mark)\b[^>]*>[^<]+</", match.group(1), re.I):
            yield "split-headline", match.start()
        before = text[max(0, match.start() - 350):match.start()]
        if re.search(r"rounded-full|class(?:Name)?=[\"'][^\"']*\b(?:badge|pill|chip|eyebrow)\b", before, re.I):
            yield "hero-badge", match.start()
    for pos in _find(r"class(?:Name)?=[\"'][^\"']*\b(?:sm|md|lg|xl):grid-cols-3\b|"
                     r"grid-template-columns:\s*(?:repeat\(\s*3\s*,\s*1fr\s*\)|1fr 1fr 1fr)\s*[;}]", text):
        yield "three-cards", pos
    big = _find(r">\s*[$€£]?\d[\d.,]*\s*(?:k|m|b|x|%|\+|ms|/7)+\s*\+?\s*<", text)
    if len(big) >= 3 and big[2] - big[0] < 1500:
        yield "stat-row", big[0]
    glass = _find(r"backdrop-filter:\s*blur|\bbackdrop-blur\b", text)
    if len(glass) >= 3:
        yield "glass-default", glass[0]
    glow = _find(r"\bblur-(?:2xl|3xl)\b|filter:\s*blur\(\s*(?:[4-9]\d|\d{3,})px", text)
    if glow:
        yield "glow-blob", glow[0]
    lift = _find(r"hover:-translate-y-|:hover\s*\{[^}]*translate(?:Y)?\s*[:(]\s*(?:0\s+)?-", text)
    if len(lift) >= 2:
        yield "hover-lift", lift[0]
    fades = _find(r"whileInView|data-aos=|class(?:Name)?=[\"'][^\"']*\b(?:fade-up|fade-in-up|reveal)\b", text)
    if len(fades) >= 3:
        yield "section-fade", fades[0]
    marks = [spot for number in "123" for spot in _find(r">\s*0" + number + r"\s*[./]?\s*<", text)[:1]]
    if len(marks) == 3:
        yield "decorative-number", marks[0]
    arrows = _find(r"(?:→|&rarr;|<ArrowRight\b[^>]*>)\s*(?:</span>\s*)?</(?:a|button|Link|Button)>", text)
    if len(arrows) >= 3:
        yield "arrow-everywhere", arrows[0]
    for pos in _find(r"<(?:button|h[1-4]|a)\b[^>]*>\s*(?:<span[^>]*>\s*)?" + EMOJI, text):
        yield "emoji-icon", pos
    for pos in _find(r"trusted by (?:over )?[\d,.]+|loved by (?:over )?[\d,.]+|\bJane Doe\b|\bJohn Doe\b|\bAcme (?:Inc|Corp)\b", text):
        yield "fake-proof", pos
    for pos in _find(r"\b(?:supercharge|unlock the power|seamlessly|effortlessly|elevate your|revolutioni[sz]e|"
                     r"next-generation|game-chang\w+|cutting-edge|take your \w+ to the next level)\b", text):
        yield "vague-copy", pos


def _a11y(text, project_has_focus, project_has_reduced):
    for match in re.finditer(r"<img\b(?:[^>\"'{]|\"[^\"]*\"|'[^']*'|\{[^}]*\})*>", text, re.I):
        if not re.search(r"\balt\s*=|\balt\b(?=[\s/>])|\{\.\.\.", match.group(0)):
            yield "img-alt", match.start()
    for pos in _find(r"user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b", text):
        yield "zoom-blocked", pos
    if not project_has_focus:
        for pos in _find(r"outline:\s*(?:none|0)\b|\b(?:focus:)?outline-none\b", text):
            yield "focus-removed", pos
    for match in re.finditer(r"<(?:input|textarea)\b(?:[^>\"'{]|\"[^\"]*\"|'[^']*'|\{[^}]*\})*>", text, re.I):
        tag = match.group(0)
        if not re.search(r"\bplaceholder\s*=", tag) or re.search(r"aria-label|\{\.\.\.", tag):
            continue
        ident = re.search(r"\bid\s*=\s*[\"']([^\"']+)", tag)
        labelled = ident and re.search(r"(?:for|htmlFor)\s*=\s*[\"']" + re.escape(ident.group(1)), text)
        opened = text.rfind("<label", 0, match.start())
        wrapped = opened > text.rfind("</label", 0, match.start())
        if not labelled and not wrapped and not re.search(r"\bid\s*=\s*\{", tag):
            yield "placeholder-label", match.start()
    for match in re.finditer(r"<button\b([^>]*)>\s*(?:<svg\b.*?</svg>|<i\b[^>]*>\s*</i>)\s*</button>", text, re.I | re.S):
        if not re.search(r"aria-label|title\s*=", match.group(1)) and "<title" not in match.group(0):
            yield "icon-button-name", match.start()
    if not project_has_reduced:
        moves = _find(r"@keyframes\b|\banimate-(?!none)\w+|gsap\.|whileInView", text)
        if moves:
            yield "reduced-motion", moves[0]
    for pos in _find(r"transition:\s*all\b|\btransition-all\b", text):
        yield "transition-all", pos
    for pos in _find(r"\blorem ipsum\b", text):
        yield "lorem", pos


def load_tells():
    with open(TELLS_FILE, encoding="utf-8", newline="") as handle:
        return {row["Rule ID"]: row for row in csv.DictReader(handle)}


def collect(paths):
    files = []
    for path in map(Path, paths):
        if path.is_file():
            files.append(path)
        elif path.is_dir():
            files += [p for p in sorted(path.rglob("*")) if p.suffix.lower() in EXTENSIONS and p.is_file()
                      and not SKIP_DIRS & set(p.relative_to(path).parts)]
        else:
            raise FileNotFoundError(path)
    return files


def audit(paths):
    """Return findings, one per rule per file, sorted by severity."""
    tells = load_tells()
    sources = {path: path.read_text(encoding="utf-8", errors="replace") for path in collect(paths)}
    everything = "\n".join(sources.values())
    has_focus = bool(re.search(r":focus-visible|focus-visible:|focus:ring", everything))
    has_reduced = bool(re.search(r"prefers-reduced-motion|motion-reduce:|motion-safe:|useReducedMotion", everything))
    findings = []
    for path, raw in sources.items():
        ignored = set()
        for match in re.finditer(r"design-audit-ignore:\s*([\w\-, ]+)", raw):
            ignored |= set(re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", match.group(1)))
        text, grouped = _strip_comments(raw), {}
        for rule, pos in list(_tells(text)) + list(_a11y(text, has_focus, has_reduced)):
            if rule not in ignored:
                grouped.setdefault(rule, []).append(pos)
        for rule, spots in grouped.items():
            if rule in A11Y:
                level, message, fix = A11Y[rule]
                keep = ""
            else:
                row = tells[rule]
                level, message, fix, keep = "tell", row["Tell"], row["Do Instead"], row["Keep It When"]
            findings.append({
                "rule": rule, "level": level, "file": str(path),
                "line": text.count("\n", 0, min(spots)) + 1, "count": len(set(spots)),
                "message": message, "fix": fix, "keep_when": keep,
            })
    order = {"error": 0, "tell": 1, "warning": 2}
    findings.sort(key=lambda f: (order[f["level"]], f["file"], f["line"]))
    return {"files": len(sources), "findings": findings}


def format_report(result):
    findings = result["findings"]
    names = {"error": "Errors", "tell": "Generic defaults", "warning": "Warnings"}
    lines = [f"Checked {result['files']} file(s)."]
    if not findings:
        return lines[0] + " Nothing found. Look at the page in a browser before calling it done."
    for level, title in names.items():
        group = [f for f in findings if f["level"] == level]
        if not group:
            continue
        lines += ["", f"{title} ({len(group)})"]
        for item in group:
            times = f", {item['count']} places" if item["count"] > 1 else ""
            lines.append(f"  {item['file']}:{item['line']}  [{item['rule']}] {item['message']}{times}")
            lines.append(f"      Fix: {item['fix']}")
            if item["keep_when"]:
                lines.append(f"      Keep it if: {item['keep_when']}")
    distinct = len({f["rule"] for f in findings if f["level"] == "tell"})
    if distinct >= 3:
        lines += ["", f"{distinct} different defaults together make a page look generated. Rework the layout, not only the details."]
    return "\n".join(lines)


def main():
    for name in ("stdout", "stderr"):
        stream = getattr(sys, name)
        if stream.encoding and stream.encoding.lower() != "utf-8":
            setattr(sys, name, io.TextIOWrapper(stream.buffer, encoding="utf-8"))
    parser = argparse.ArgumentParser(description="Check UI code for generic design defaults and accessibility errors")
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true", help="exit with status 1 if there are errors")
    args = parser.parse_args()
    try:
        result = audit(args.paths)
    except FileNotFoundError as error:
        print(f"Not found: {error}", file=sys.stderr)
        return 2
    if not result["files"]:
        print("No HTML, CSS, JSX, TSX, Vue, Svelte or Astro files found.", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False) if args.json else format_report(result))
    return 1 if args.strict and any(f["level"] == "error" for f in result["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
