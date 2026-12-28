#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Propose three clearly different design directions for one brief.

The design system generator returns the single best match, which makes similar
briefs look alike. This picks three starting points that differ in composition,
hue, type and energy, and skips the palettes and fonts that models fall back on.
Results are deterministic: the same query always gives the same directions.
"""

import colorsys
import re

from core import search

# Good typefaces, but so common in generated pages that they say nothing.
DEFAULT_FONTS = {
    "inter", "roboto", "poppins", "open sans", "montserrat", "lato",
    "space grotesk", "playfair display", "dm sans", "plus jakarta sans",
}
APP_WORDS = {
    "dashboard", "admin", "console", "editor", "crm", "inbox", "monitoring",
    "analytics", "erp", "tracker", "backoffice", "internal",
}
PURPLE_WORDS = {"purple", "violet", "indigo", "lavender"}
DARK_WORDS = {"dark", "night", "oled", "black", "cinema", "gaming", "game"}
CASUAL_WORDS = {
    "kids", "children", "child", "toy", "playful", "game", "gaming", "handmade", "craft",
    "party", "retro", "pixel", "cyberpunk", "festival", "school",
}
SCRIPT_WORDS = {
    "japanese", "japan", "chinese", "china", "taiwan", "korean", "korea", "arabic", "hebrew",
    "thai", "vietnamese", "hindi", "devanagari", "russian", "cyrillic", "multilingual",
}


def _hsl(value):
    match = re.fullmatch(r"#([0-9a-fA-F]{6})", (value or "").strip())
    if not match:
        return None
    raw = match.group(1)
    red, green, blue = (int(raw[i:i + 2], 16) / 255 for i in (0, 2, 4))
    hue, light, sat = colorsys.rgb_to_hls(red, green, blue)
    return hue * 360, sat, light


def _hue_gap(first, second):
    gap = abs(first - second) % 360
    return min(gap, 360 - gap)


def is_default_palette(row):
    """True for the purple and cream-with-clay palettes models reach for."""
    primary, background = _hsl(row.get("Primary")), _hsl(row.get("Background"))
    if primary and primary[1] > 0.3 and 235 <= primary[0] <= 300:
        return True
    if primary and background:
        clay = 8 <= primary[0] <= 28 and 0.35 < primary[1] < 0.8
        cream = 30 <= background[0] <= 55 and 0.88 < background[2] < 0.975
        return clay and cream
    return False


def _rank(query, domain, fallback=""):
    """Ranked rows for the query, then rows for the fallback query."""
    found = list(search(query, domain, 40)["results"])
    for row in search(fallback, domain, 40)["results"] if fallback else []:
        if row not in found:
            found.append(row)
    return found


def _wants(query, words):
    return bool(set(re.findall(r"[a-z]+", query.lower())) & words)


def _brief(query):
    """Add the words the database links to the closest product type."""
    products = search(query, "product", 1)["results"]
    if not products:
        return query
    return " ".join([query, products[0]["Product Type"], products[0]["Keywords"]])


def _pick_palettes(query, brief):
    dark = _wants(query, DARK_WORDS)
    own = search(query, "color", 8)["results"]
    rows = own + [row for row in _rank(brief, "color", "professional warm natural trust fresh calm") if row not in own]

    def allowed(row):
        background = _hsl(row["Background"])
        if not _wants(query, PURPLE_WORDS) and is_default_palette(row):
            return False
        # An unrelated dark palette is a poor guess, so only the best match may be dark.
        return dark or row in own[:1] or (background and background[2] > 0.5)

    rows = [row for row in rows if _hsl(row["Primary"]) and allowed(row)]
    picked, hues = [], []
    for gap in (50, 25, 0):
        for row in rows:
            hue = _hsl(row["Primary"])[0]
            if len(picked) < 3 and row not in picked and all(_hue_gap(hue, other) >= gap for other in hues):
                picked.append(row)
                hues.append(hue)
    return picked


def _pick_fonts(query, brief):
    picked, used = [], set()
    casual = _wants(query, CASUAL_WORDS)
    for row in _rank(brief, "typography", "professional editorial readable elegant modern trustworthy"):
        fonts = {row["Heading Font"].lower(), row["Body Font"].lower()}
        words = (row["Category"] + " " + row["Mood/Style Keywords"]).lower()
        if re.search(r"japanese|chinese|korean|arabic|hebrew|thai|vietnamese|devanagari|cyrillic", words) and not _wants(query, SCRIPT_WORDS):
            continue
        if not casual and re.search(r"handwrit|hand-drawn|script|playful|kids|pixel|cyberpunk", words):
            continue
        if fonts & (DEFAULT_FONTS | used) or "fonts.googleapis.com" not in row["Google Fonts URL"]:
            continue
        picked.append(row)
        used |= fonts
        if len(picked) == 3:
            break
    return picked


def _pick_compositions(query, brief):
    section = "App" if _wants(query, APP_WORDS) else "Hero"
    rows = [row for row in _rank(brief, "composition", section.lower() + " performance typography product list")
            if row["Section"] == section]
    return rows[:3]


def _pick_effects(query, compositions):
    """Match one restrained effect to the energy of each composition."""
    kinds = {"Calm": "Typography", "Balanced": "Interaction", "Bold": "Motion"}
    picked = []
    for layout in compositions:
        kind = kinds[layout["Energy"]]
        rows = [row for row in _rank(query, "effects", kind.lower() + " performance") if row["Category"] == kind]
        picked.append(next((row for row in rows if row not in picked), rows[0]))
    return picked


def generate_directions(query):
    """Return three directions as a list of dicts."""
    brief = _brief(query)
    palettes, fonts = _pick_palettes(query, brief), _pick_fonts(query, brief)
    compositions = _pick_compositions(query, brief)
    effects = _pick_effects(query, compositions)
    result = []
    for index in range(3):
        palette, font, layout = palettes[index], fonts[index], compositions[index]
        result.append({
            "name": "ABC"[index],
            "energy": layout["Energy"],
            "composition": layout["Composition"],
            "structure": layout["Structure"],
            "mobile": layout["Mobile"],
            "avoid_when": layout["Avoid When"],
            "css": layout["CSS Skeleton"],
            "palette_from": palette["Product Type"],
            "colors": {key: palette[key] for key in
                       ("Background", "Foreground", "Primary", "On Primary", "Accent", "Muted", "Border")},
            "heading_font": font["Heading Font"],
            "body_font": font["Body Font"],
            "font_import": font["CSS Import"],
            "effect": effects[index]["Effect"],
            "effect_code": effects[index]["Code Good"],
        })
    return result


def format_directions(query, directions):
    lines = [f"## Three directions for: {query}", ""]
    for item in directions:
        colors = ", ".join(f"{key} {value}" for key, value in item["colors"].items())
        lines += [
            f"### {item['name']}. {item['composition']} ({item['energy'].lower()})",
            f"- **Layout:** {item['structure']}",
            f"- **On phones:** {item['mobile']}",
            f"- **Wrong choice when:** {item['avoid_when']}",
            f"- **Colors:** {colors}",
            f"- **Type:** {item['heading_font']} with {item['body_font']}",
            f"- **Font import:** `{item['font_import']}`",
            f"- **Layout CSS:** `{item['css']}`",
            f"- **One effect at most:** {item['effect']}: `{item['effect_code']}`",
            "",
        ]
    lines += [
        "These are starting points, not answers. Before building:",
        "1. Pick the one that fits the brief and say why. Mix parts if that is better.",
        "2. Replace at least one color or image idea with something from the subject itself.",
        "3. If the brief or brand already fixes a color, font or layout, that wins.",
    ]
    return "\n".join(lines)
