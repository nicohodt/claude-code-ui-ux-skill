"""Directions must differ from each other; the audit must catch real problems
without flagging clean code."""

from __future__ import annotations

import csv
import importlib
import re

import pytest

from conftest import DATA_DIR, REPO_ROOT

BRIEFS = [
    "farm shop organic vegetables", "analytics dashboard for warehouse", "law firm",
    "house painter", "developer API platform", "dental clinic", "wedding photographer",
    "indie game studio", "xyzzy",
]


@pytest.fixture(scope="module")
def directions(core):
    return importlib.import_module("directions")


@pytest.fixture(scope="module")
def audit(core):
    return importlib.import_module("audit")


@pytest.mark.parametrize("brief", BRIEFS)
def test_directions_are_different_and_complete(directions, brief) -> None:
    result = directions.generate_directions(brief)
    assert len(result) == 3
    for key in ("composition", "palette_from", "heading_font", "effect"):
        assert len({item[key] for item in result}) == 3, key
    assert result == directions.generate_directions(brief), "must be deterministic"
    for item in result:
        assert item["heading_font"].lower() not in directions.DEFAULT_FONTS


def test_directions_avoid_purple_unless_asked(directions) -> None:
    hue = directions._hsl
    for brief in BRIEFS:
        for item in directions.generate_directions(brief):
            color = hue(item["colors"]["Primary"])
            assert not (color[1] > 0.3 and 235 <= color[0] <= 300), (brief, item["palette_from"])


def test_dashboards_get_app_layouts(directions) -> None:
    with open(DATA_DIR / "compositions.csv", encoding="utf-8", newline="") as handle:
        section = {row["Composition"]: row["Section"] for row in csv.DictReader(handle)}
    for item in directions.generate_directions("analytics dashboard for warehouse"):
        assert section[item["composition"]] == "App"


def _rules(audit, tmp_path, code, name="page.html"):
    (tmp_path / name).write_text(code, encoding="utf-8")
    return {finding["rule"] for finding in audit.audit([tmp_path])["findings"]}


@pytest.mark.parametrize("rule,code", [
    ("img-alt", "<img src=a.png>"),
    ("zoom-blocked", '<meta name="viewport" content="user-scalable=no">'),
    ("focus-removed", "<style>a:focus{outline:none}</style>"),
    ("placeholder-label", '<input placeholder="Email">'),
    ("icon-button-name", "<button><svg></svg></button>"),
    ("reduced-motion", "<style>@keyframes a{}</style>"),
    ("transition-all", "<style>a{transition:all .2s}</style>"),
    ("lorem", "<p>Lorem ipsum dolor</p>"),
    ("default-gradient", "<style>a{background:linear-gradient(90deg,#6366f1,#a855f7)}</style>"),
    ("gradient-text", '<b class="bg-clip-text">x</b>'),
    ("eyebrow", '<p class="text-xs uppercase tracking-widest">Features</p>'),
    ("split-headline", "<h1>Ship <em>faster</em></h1>"),
    ("hero-badge", '<span class="badge">New</span><h1>Title</h1>'),
    ("three-cards", '<div class="grid md:grid-cols-3"></div>'),
    ("stat-row", "<b>99%</b><b>10k+</b><b>24/7</b>"),
    ("decorative-number", "<i>01</i><i>02</i><i>03</i>"),
    ("emoji-icon", "<button>\U0001F680 Launch</button>"),
    ("fake-proof", "<p>Trusted by 10,000 teams</p>"),
    ("vague-copy", "<p>Supercharge your workflow</p>"),
])
def test_audit_finds(audit, tmp_path, rule, code) -> None:
    assert rule in _rules(audit, tmp_path, code)


@pytest.mark.parametrize("code", [
    '<img src="a.png" alt=""><img alt={name} src={src} />',
    '<label for="e">Email</label><input id="e" placeholder="you@example.com">',
    '<label>Email <input placeholder="you@example.com"></label>',
    '<button aria-label="Close"><svg></svg></button>',
    "<style>a:focus{outline:none}a:focus-visible{outline:2px solid}</style>",
    "<style>@keyframes a{}@media (prefers-reduced-motion:reduce){*{animation:none}}</style>",
    "<ul><li>00</li><li>03</li><li>06</li><li>09</li></ul>",
    "<pre><code>transition: all; lorem ipsum</code></pre>",
    "<!-- <img src=a.png> -->",
    "<style>a{background:linear-gradient(#0d2f33,#14555a)}</style>",
])
def test_audit_accepts_clean_code(audit, tmp_path, code) -> None:
    assert _rules(audit, tmp_path, code) == set()


def test_audit_can_be_told_to_keep_something(audit, tmp_path) -> None:
    code = "<!-- design-audit-ignore: split-headline --><h1>The <em>Emma</em></h1>"
    assert _rules(audit, tmp_path, code) == set()


def test_every_tell_the_audit_reports_is_documented(audit) -> None:
    source = (DATA_DIR.parent / "scripts" / "audit.py").read_text(encoding="utf-8")
    body = source[source.index("def _tells"):source.index("def _a11y")]
    assert set(re.findall(r'yield "([\w-]+)"', body)) <= set(audit.load_tells())


def test_the_example_page_passes_its_own_audit(audit) -> None:
    assert audit.audit([REPO_ROOT / "docs" / "examples"])["findings"] == []


def test_skill_file_stays_short() -> None:
    text = (REPO_ROOT / ".claude/skills/ui-ux-pro-max/SKILL.md").read_text(encoding="utf-8")
    assert len(text.split()) < 1100, "move detail to references/ instead of growing SKILL.md"
