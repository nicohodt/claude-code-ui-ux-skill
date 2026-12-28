"""The generated reference pages must match the CSV database."""

from __future__ import annotations

import re
import subprocess
import sys

from conftest import REPO_ROOT

DOCS = REPO_ROOT / "docs"
SITE = "https://nicohodt.github.io/claude-code-ui-ux-skill/"


def test_generated_pages_are_current() -> None:
    result = subprocess.run(
        [sys.executable, str(REPO_ROOT / "scripts" / "build-docs.py"), "--check"],
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_every_sitemap_url_has_a_page() -> None:
    urls = re.findall(r"<loc>(.*?)</loc>", (DOCS / "sitemap.xml").read_text(encoding="utf-8"))
    assert len(urls) > 30
    for url in urls:
        assert (DOCS / url[len(SITE):] / "index.html").exists(), url


def test_internal_links_resolve() -> None:
    broken = []
    for page in DOCS.rglob("index.html"):
        for link in re.findall(r'(?:href|src)="([^"#]+)"', page.read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:", link):
                continue
            target = page.parent / link
            if not (target / "index.html").exists() and not target.is_file():
                broken.append(f"{page.relative_to(DOCS)} -> {link}")
    assert not broken, broken


def test_original_copyright_is_kept() -> None:
    assert "Copyright (c) 2024 Next Level Builder" in (REPO_ROOT / "LICENSE").read_text(encoding="utf-8")
