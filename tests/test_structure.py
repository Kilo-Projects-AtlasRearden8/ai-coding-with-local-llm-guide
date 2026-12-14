"""Offline tests verifying the beginner manual project structure."""

import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
STATIC = ROOT / "static"


def _md_files():
    return sorted(DOCS.glob("*.md"))


def _total_words():
    total = 0
    for path in _md_files():
        total += len(path.read_text(encoding="utf-8").split())
    return total


def test_docs_directory_exists():
    assert DOCS.is_dir(), "docs/ directory is missing"


def test_at_least_three_doc_files():
    files = _md_files()
    assert len(files) >= 3, f"expected >=3 doc files, found {len(files)}"


def test_doc_word_count_at_least_3000():
    total = _total_words()
    assert total >= 3000, f"expected >=3000 words in docs, found {total}"


def test_no_stub_markers():
    stub_markers = ("TODO", "FIXME", "PLACEHOLDER", "XXX", "stub")
    count = 0
    for path in _md_files():
        text = path.read_text(encoding="utf-8")
        for marker in stub_markers:
            count += text.lower().count(marker.lower())
    assert count <= 3, f"found {count} stub/TODO/placeholder markers"


def test_static_directory_exists():
    assert STATIC.is_dir(), "static/ directory is missing"


def test_static_has_html_files():
    html_files = list(STATIC.glob("*.html"))
    assert len(html_files) >= 3, f"expected >=3 HTML files, found {len(html_files)}"


def test_static_links_resolve():
    """Verify internal <a href> links point to existing local files."""
    html_files = list(STATIC.glob("*.html"))
    missing = []
    for path in html_files:
        text = path.read_text(encoding="utf-8")
        for match in re.finditer(r'href="([^"]+)"', text):
            href = match.group(1)
            if href.startswith("http") or href.startswith("#") or href.startswith("mailto:"):
                continue
            target = (path.parent / href).resolve()
            if not target.exists():
                missing.append((path.name, href))
    assert not missing, f"broken local links: {missing}"


def test_readme_exists():
    assert (ROOT / "README.md").is_file(), "README.md is missing"


def test_readme_has_usage_section():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Usage" in text, "README missing Usage section"


def test_license_exists():
    assert (ROOT / "LICENSE").is_file(), "LICENSE is missing"


def test_license_exact_copyright():
    text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    assert "Copyright (c) 2026 Asdale Dynamics, LLC" in text, \
        "LICENSE missing exact copyright line"


def test_readme_credits_asadale():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "Asdale Dynamics, LLC" in text, "README missing Asdale Dynamics credit"


def test_idea_verdict_build():
    text = (ROOT / "idea.md").read_text(encoding="utf-8")
    assert "VERDICT: BUILD" in text, "idea.md must contain VERDICT: BUILD"
