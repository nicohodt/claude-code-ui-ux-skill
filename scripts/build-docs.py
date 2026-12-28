#!/usr/bin/env python3
"""Build the browsable reference pages in docs/ from the CSV database.

Usage:
    python3 scripts/build-docs.py            # write the pages
    python3 scripts/build-docs.py --check    # exit 1 if any page is out of date

Standard library only. docs/index.html is hand-written and is not touched.
"""

from __future__ import annotations

import csv
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "ui-ux-pro-max" / "data"
DOCS = ROOT / "docs"
SITE = "https://nicohodt.github.io/claude-code-ui-ux-skill/"
REPO = "https://github.com/nicohodt/claude-code-ui-ux-skill"
UPSTREAM = "https://github.com/nextlevelbuilder/ui-ux-pro-max-skill"

STACK_NAMES = {
    "angular": "Angular", "astro": "Astro", "avalonia": "Avalonia", "blazor": "Blazor",
    "flutter": "Flutter", "html-tailwind": "HTML and Tailwind CSS", "ionic": "Ionic",
    "javafx": "JavaFX", "jetpack-compose": "Jetpack Compose",
    "kotlin-multiplatform": "Kotlin Multiplatform", "laravel": "Laravel", "lit": "Lit",
    "nextjs": "Next.js", "nuxt-ui": "Nuxt UI", "nuxtjs": "Nuxt", "qwik": "Qwik",
    "react": "React", "react-native": "React Native", "remix": "Remix (React Router)",
    "shadcn": "shadcn/ui", "solid": "Solid", "svelte": "Svelte", "swiftui": "SwiftUI",
    "threejs": "Three.js", "uno": "Uno Platform", "uwp": "UWP", "vue": "Vue",
    "winui": "WinUI 3", "wpf": "WPF",
}


def rows(name: str) -> list[dict[str, str]]:
    with open(DATA / name, encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def ids():
    """Return a function that makes unique anchor ids for one page."""
    seen: dict[str, int] = {}

    def make(text: str) -> str:
        base = slug(text) or "item"
        seen[base] = seen.get(base, 0) + 1
        return base if seen[base] == 1 else f"{base}-{seen[base]}"

    return make


def page(path: str, title: str, description: str, intro: str, body: str) -> str:
    depth = path.count("/")
    up = "../" * depth
    url = SITE + path
    crumbs = [("Home", SITE)]
    if path.startswith("stacks/") and path != "stacks/":
        crumbs.append(("Tech stacks", SITE + "stacks/"))
    crumbs.append((title, url))
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i, "name": name, "item": link}
            for i, (name, link) in enumerate(crumbs, 1)
        ],
    }
    nav = " ".join(
        f'<a href="{up}{href}">{label}</a>'
        for href, label in [
            ("", "Home"), ("ui-styles/", "UI styles"), ("color-palettes/", "Color palettes"),
            ("font-pairings/", "Font pairings"), ("ux-guidelines/", "UX guidelines"),
            ("stacks/", "Tech stacks"), ("page-layouts/", "Page layouts"),
            ("css-effects/", "CSS effects"), ("ai-design-tells/", "AI design tells"),
        ]
    ).replace('href=""', 'href="./"')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | Claude Code UI/UX Skill</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Claude Code UI/UX Skill">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}assets/social-preview.png">
<meta property="og:image:width" content="1280">
<meta property="og:image:height" content="640">
<meta property="og:image:alt" content="Claude Code UI/UX Skill: design rules your coding agent can search">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{up}assets/reference.css">
<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>
</head>
<body>
<nav aria-label="Reference">{nav}</nav>
<main>
<h1>{escape(title)}</h1>
<p class="lead">{intro}</p>
{body}
</main>
<footer>
<p>Generated from the open <a href="{REPO}">Claude Code UI/UX Skill</a> database. MIT licensed.
Based on <a href="{UPSTREAM}">UI UX Pro Max</a> by Next Level Builder.</p>
</footer>
</body>
</html>
"""


def swatch(label: str, value: str) -> str:
    return (
        f'<li><span class="sw" style="background:{escape(value)}"></span>'
        f"{escape(label)} <code>{escape(value)}</code></li>"
    )


def dl(pairs: list[tuple[str, str]]) -> str:
    return "<dl>" + "".join(
        f"<dt>{escape(k)}</dt><dd>{escape(v)}</dd>" for k, v in pairs if v
    ) + "</dl>"


def build() -> dict[str, str]:
    out: dict[str, str] = {}
    styles, colors = rows("styles.csv"), rows("colors.csv")
    fonts, ux = rows("typography.csv"), rows("ux-guidelines.csv")

    make = ids()
    out["ui-styles/index.html"] = page(
        "ui-styles/", f"{len(styles)} UI design styles with CSS keywords",
        f"Reference of {len(styles)} UI styles, from glassmorphism and brutalism to bento grids. "
        "Each has best uses, when to avoid it, effects and CSS keywords.",
        "What each style is good for, when to avoid it, and the CSS that defines it.",
        "\n".join(
            f'<section id="{make(r["Style Category"])}"><h2>{escape(r["Style Category"])}</h2>'
            + dl([("Best for", r["Best For"]), ("Avoid for", r["Do Not Use For"]),
                  ("Effects", r["Effects & Animation"]), ("Accessibility", r["Accessibility"]),
                  ("CSS keywords", r["CSS/Technical Keywords"])]) + "</section>"
            for r in styles))

    make = ids()
    keys = ["Primary", "Secondary", "Accent", "Background", "Foreground", "Muted", "Border"]
    out["color-palettes/index.html"] = page(
        "color-palettes/", f"{len(colors)} color palettes by product type",
        f"{len(colors)} UI color palettes matched to product types such as SaaS, fintech, health and "
        "e-commerce. Text pairs are tested at WCAG AA 4.5:1.",
        "Hex values by product type. Body and component text pairs are tested at 4.5:1 on every push.",
        "\n".join(
            f'<section id="{make(r["Product Type"])}"><h2>{escape(r["Product Type"])}</h2><ul class="sws">'
            + "".join(swatch(k, r[k]) for k in keys) + "</ul></section>" for r in colors))

    make = ids()
    out["font-pairings/index.html"] = page(
        "font-pairings/", f"{len(fonts)} Google Fonts pairings for UI",
        f"{len(fonts)} heading and body font pairings from Google Fonts with moods, best uses and "
        "CSS imports, including Japanese, Chinese and Korean.",
        "Heading and body pairings with the CSS import ready to copy.",
        "\n".join(
            f'<section id="{make(r["Font Pairing Name"])}"><h2>{escape(r["Font Pairing Name"])}</h2>'
            + dl([("Heading", r["Heading Font"]), ("Body", r["Body Font"]),
                  ("Mood", r["Mood/Style Keywords"]), ("Best for", r["Best For"])])
            + f'<pre><code>{escape(r["CSS Import"])}</code></pre></section>' for r in fonts))

    make = ids()
    out["ux-guidelines/index.html"] = page(
        "ux-guidelines/", f"{len(ux)} UX guidelines with code examples",
        f"{len(ux)} UX and accessibility guidelines with do, don't and code examples, covering forms, "
        "navigation, animation, touch and WCAG 2.2.",
        "Each guideline has what to do, what to avoid and a code example of both.",
        "\n".join(
            f'<section id="{make(r["Issue"])}"><h2>{escape(r["Issue"])}</h2>'
            f'<p>{escape(r["Description"])}</p>'
            + dl([("Category", r["Category"]), ("Do", r["Do"]), ("Don't", r["Don't"]),
                  ("Severity", r["Severity"])])
            + f'<p>Good</p><pre><code>{escape(r["Code Example Good"])}</code></pre>'
            f'<p>Bad</p><pre><code>{escape(r["Code Example Bad"])}</code></pre></section>' for r in ux))

    tells, layouts, effects = rows("ai-tells.csv"), rows("compositions.csv"), rows("effects.csv")
    make = ids()
    out["ai-design-tells/index.html"] = page(
        "ai-design-tells/", f"{len(tells)} signs a design was made by AI",
        f"{len(tells)} patterns that make a website look AI-generated, why they read as generic, what to "
        "do instead and when they are fine to keep.",
        "Each pattern is fine when it is a choice. Several together make a page look generated. "
        "The skill can check your code for most of them.",
        "\n".join(
            f'<section id="{make(r["Rule ID"])}"><h2>{escape(r["Tell"])}</h2>'
            f'<p>{escape(r["Why It Reads Generic"])}.</p>'
            + dl([("Do instead", r["Do Instead"]), ("Keep it when", r["Keep It When"]),
                  ("Audit rule", r["Rule ID"])]) + "</section>" for r in tells))

    make = ids()
    out["page-layouts/index.html"] = page(
        "page-layouts/", f"{len(layouts)} page layouts with CSS",
        f"{len(layouts)} layouts for heroes, features, pricing, dashboards, forms and articles, with CSS, "
        "phone behavior and when to avoid each.",
        "What goes where, why it works, how it changes on phones and the CSS to start from.",
        "\n".join(
            f'<section id="{make(r["Composition"])}"><h2>{escape(r["Composition"])}</h2>'
            f'<p>{escape(r["Structure"])}.</p>'
            + dl([("Section", r["Section"]), ("Why it works", r["Why It Works"]), ("On phones", r["Mobile"]),
                  ("Best for", r["Best For"]), ("Avoid when", r["Avoid When"])])
            + f'<pre><code>{escape(r["CSS Skeleton"])}</code></pre></section>' for r in layouts))

    make = ids()
    out["css-effects/index.html"] = page(
        "css-effects/", f"{len(effects)} modern CSS effects with fallbacks",
        f"{len(effects)} small CSS effects such as popovers, view transitions, grain and scroll reveals, "
        "with code, fallback and cost.",
        "Each one says something about the content. Use one or two on a page.",
        "\n".join(
            f'<section id="{make(r["Effect"])}"><h2>{escape(r["Effect"])}</h2>'
            f'<p>{escape(r["What It Communicates"])}.</p>'
            + dl([("Category", r["Category"]), ("Fallback", r["Fallback"]),
                  ("Cost", r["Performance Cost"]), ("Limit", r["Limit"])])
            + f'<pre><code>{escape(r["Code Good"])}</code></pre></section>' for r in effects))

    items = []
    for file in sorted((DATA / "stacks").glob("*.csv")):
        key, data = file.stem, rows(f"stacks/{file.name}")
        name = STACK_NAMES[key]
        make = ids()
        items.append(f'<li><a href="{key}/">{escape(name)}</a> ({len(data)} guidelines)</li>')
        cats = ", ".join(dict.fromkeys(r["Category"].lower() for r in data[:40]))
        desc = f"{len(data)} UI guidelines for {name} with good and bad code examples: {cats}"
        if len(desc) > 155:
            desc = desc[:155].rsplit(",", 1)[0]
        parts = []
        for r in data:
            link = r["Docs URL"].strip()
            docs = f'<p><a href="{escape(link)}">Documentation</a></p>' if link.startswith("http") else ""
            parts.append(
                f'<section id="{make(r["Guideline"])}"><h2>{escape(r["Guideline"])}</h2>'
                f'<p>{escape(r["Description"])}</p>'
                + dl([("Category", r["Category"]), ("Do", r["Do"]), ("Don't", r["Don't"]),
                      ("Severity", r["Severity"])])
                + f'<p>Good</p><pre><code>{escape(r["Code Good"])}</code></pre>'
                f'<p>Bad</p><pre><code>{escape(r["Code Bad"])}</code></pre>{docs}</section>')
        out[f"stacks/{key}/index.html"] = page(
            f"stacks/{key}/", f"{name} UI guidelines for AI coding agents", desc + ".",
            f"{len(data)} rules this skill gives a coding agent when it builds {escape(name)} interfaces.",
            "\n".join(parts))
    out["stacks/index.html"] = page(
        "stacks/", f"UI guidelines for {len(items)} tech stacks",
        f"Framework-specific UI guidelines for {len(items)} stacks including React, Next.js, Vue, "
        "Svelte, SwiftUI, Flutter and Blazor, with code examples.",
        "Pick a framework to see its rules with good and bad code examples.",
        '<ul class="list">' + "\n".join(items) + "</ul>")

    urls = ["", "examples/tide-planner/"] + sorted(p[: -len("index.html")] for p in out)
    out["sitemap.xml"] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    raw = "https://raw.githubusercontent.com/nicohodt/claude-code-ui-ux-skill/main/"
    out["llms.txt"] = f"""# Claude Code UI/UX Skill

> Open-source agent skill that gives Claude Code, Cursor, Windsurf and other coding agents a searchable offline database of UI design rules. MIT licensed. Based on UI UX Pro Max by Next Level Builder ({UPSTREAM}).

It contains {len(styles)} UI styles, {len(colors)} color palettes, {len(fonts)} font pairings, {len(ux)} UX guidelines, {len(rows("ui-reasoning.csv"))} industry reasoning rules and guidelines for {len(items)} tech stacks. Text contrast in every palette is tested at WCAG AA 4.5:1. Search runs locally on the Python standard library with no API key.

Install in Claude Code: `/plugin marketplace add nicohodt/claude-code-ui-ux-skill` and then `/plugin install ui-ux-pro-max@claude-code-ui-ux-skill`
Install in other agents: `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max`

## Docs

- [README]({raw}README.md): features, installation and usage
- [Contributing]({raw}CONTRIBUTING.md): how to add a style, palette or stack
- [Source code]({REPO})

## Reference

- [UI styles]({SITE}ui-styles/)
- [Color palettes]({SITE}color-palettes/)
- [Font pairings]({SITE}font-pairings/)
- [UX guidelines]({SITE}ux-guidelines/)
- [Tech stack guidelines]({SITE}stacks/)
- [Page layouts]({SITE}page-layouts/)
- [CSS effects]({SITE}css-effects/)
- [Signs a design was made by AI]({SITE}ai-design-tells/)
- [Example page]({SITE}examples/tide-planner/)
"""
    return out


def main() -> int:
    pages, stale = build(), []
    for name, text in pages.items():
        target = DOCS / name
        if "--check" in sys.argv:
            if not target.exists() or target.read_text(encoding="utf-8") != text:
                stale.append(name)
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    if stale:
        print("Out of date, run python3 scripts/build-docs.py:", *stale, sep="\n  ")
        return 1
    print(f"{len(pages)} docs files are up to date.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
