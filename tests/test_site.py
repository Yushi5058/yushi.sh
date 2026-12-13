"""Assertions about the generated site, not about the generator."""

from __future__ import annotations

import re
import subprocess
from urllib.parse import urljoin

import pytest

import build as builder
from src import content


@pytest.fixture(scope="module")
def site():
    return builder.build()


@pytest.fixture(scope="module")
def index(site):
    return (site / "index.html").read_text(encoding="utf-8")


def test_pages_and_files_exist(site):
    for name in ("index.html", "404.html", "robots.txt", "sitemap.xml", "cv.pdf"):
        assert (site / name).is_file(), f"missing {name}"


def test_static_assets_copied(site):
    expected = (
        "static/css/main.css",
        "static/js/main.js",
        "static/favicon.svg",
        "static/apple-touch-icon.png",
        "static/og.png",
        "static/fonts/archivo-var.woff2",
        "static/fonts/archivo-italic-var.woff2",
        "static/fonts/jetbrains-mono-var.woff2",
    )
    for rel in expected:
        assert (site / rel).is_file(), f"missing {rel}"


def test_cv_is_a_real_pdf(site):
    head = (site / "cv.pdf").read_bytes()[:5]
    assert head == b"%PDF-"


def test_css_is_shipped_minified(site):
    css = (site / "static/css/main.css").read_text(encoding="utf-8")
    assert "/*" not in css, "comments should not ship"
    assert len(css) < 22_000, "stylesheet grew past the minified budget"
    assert 'content:"● "' in css, "string literals must survive minification"


def test_local_references_are_relative(index):
    """The site is served from a sub-path, so rooted URLs would break."""
    refs = re.findall(r'(?:src|href)="([^"]+)"', index)
    local = [r for r in refs if not r.startswith(("http://", "https://", "mailto:", "#"))]
    assert local, "expected local references"
    absolute = [r for r in local if r.startswith("/")]
    assert not absolute, f"root-relative paths break sub-path hosting: {absolute}"


def test_no_third_party_requests(index):
    for marker in ("googleapis", "gstatic", "cdn.", "unpkg", "jsdelivr", "googletagmanager"):
        assert marker not in index, f"third-party dependency leaked: {marker}"


def test_external_links_use_https(index):
    for url in re.findall(r'href="(http://[^"]+)"', index):
        pytest.fail(f"insecure external link: {url}")


def test_document_basics(index):
    assert 'lang="en"' in index
    assert re.search(r"<title>[^<]+</title>", index)
    assert '<meta name="description" content="' in index
    assert 'rel="canonical"' in index
    assert index.count("<h1") == 1
    assert 'class="skip-link"' in index


def test_sections_are_linked(index):
    for anchor in ("#work", "#experience", "#stack", "#contact"):
        assert f'href="{anchor}"' in index


def test_every_featured_project_is_rendered(index):
    for project in content.PROJECTS:
        assert project.title in index, f"{project.title} missing from output"
        assert project.kicker in index, f"{project.kicker} missing from output"
        for tech in project.stack:
            assert f"<li>{tech}</li>" in index, f"{tech} not rendered as a tag"


def test_featured_work_links_are_public(index):
    for project in content.PROJECTS:
        for link in project.links:
            assert link.href.startswith("https://"), link.href
            assert "yushi_61/" in link.href or "Yushi5058/" in link.href or "Knizmo/" in link.href or "Omux25/" in link.href or "npmjs.com" in link.href
        if not project.links:
            assert project.context, f"{project.title} has no link and no explanation"


def test_archive_entries_all_link_https(index):
    for link in content.ARCHIVE:
        assert link.href.startswith("https://")
        assert link.label in index
        assert link.note in index


def test_private_project_renders_without_a_link(index):
    """aevum has no public repository: it must appear, unlinked, with a reason."""
    private = [p for p in content.PROJECTS if not p.links]
    assert private, "expected at least one unlinked project"
    for project in private:
        assert project.title in index
        assert 'href="">' not in index
        assert project.context in index


def test_404_resolves_assets_from_any_depth(site):
    """A bad URL like /yushi.sh/a/b must still load the stylesheet."""
    page = (site / "404.html").read_text(encoding="utf-8")
    assert '<base href="' in page
    assert content.SITE["url"] in page


def test_sitemap_and_robots_use_the_same_url(site):
    url = content.SITE["url"].rstrip("/") + "/"
    assert f"<loc>{url}</loc>" in (site / "sitemap.xml").read_text(encoding="utf-8")
    assert f"Sitemap: {url}sitemap.xml" in (site / "robots.txt").read_text(encoding="utf-8")


def test_contact_details_present(index):
    assert content.SITE["email_primary"] in index
    assert content.SITE["codeberg"] in index
    assert content.SITE["github"] in index
    assert f'href="{content.SITE["cv"]}"' in index


def test_only_one_contact_address_is_public(index):
    """Extra addresses on a public page are scrape and spam surface."""
    addresses = set(re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", index))
    assert addresses == {content.SITE["email_primary"]}, addresses


def test_cv_carries_no_phone_number(site):
    """The CV is downloadable; it must not expose a phone number."""
    try:
        text = subprocess.run(
            ["pdftotext", "-layout", str(site / "cv.pdf"), "-"],
            capture_output=True,
            text=True,
            check=True,
            timeout=30,
        ).stdout
    except (FileNotFoundError, subprocess.SubprocessError):
        pytest.skip("pdftotext unavailable")

    assert "+212" not in text
    assert "669" not in text and "858 697" not in text

    # Any line whose digits add up to a phone-length run is suspicious. Dates
    # stay short, so this does not fire on "2024 – present".
    for line in text.splitlines():
        digits = re.sub(r"\D", "", line)
        assert len(digits) < 9, f"possible phone number on line: {line.strip()!r}"


def test_no_placeholder_copy(site):
    for page in ("index.html", "404.html"):
        text = (site / page).read_text(encoding="utf-8").lower()
        for marker in ("lorem ipsum", "todo", "placeholder", "your name", "fixme"):
            assert marker not in text, f"{page} still contains {marker!r}"


def test_robots_points_at_the_sitemap(site):
    robots = (site / "robots.txt").read_text(encoding="utf-8")
    assert "Sitemap:" in robots
    assert "sitemap.xml" in robots


def test_404_assets_survive_a_nested_path(site):
    """git-pages serves 404.html for any missing path, however deep."""
    page = (site / "404.html").read_text(encoding="utf-8")
    base = re.search(r'<base href="([^"]+)"', page)
    assert base, "404 needs a <base> so relative assets resolve at any depth"
    for ref in re.findall(r'(?:src|href)="([^"#][^"]*)"', page):
        if ref.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = urljoin(base.group(1), ref)
        local = resolved.split("/yushi.sh/")[-1]
        assert (site / local).exists() or ref == "./", ref


def test_ids_are_unique(index):
    ids = re.findall(r'id="([^"]+)"', index)
    duplicates = {i for i in ids if ids.count(i) > 1}
    assert not duplicates, f"duplicate ids: {sorted(duplicates)}"


def test_in_page_anchors_resolve(index):
    ids = set(re.findall(r'id="([^"]+)"', index))
    for target in set(re.findall(r'href="#([^"]+)"', index)):
        if target == "top":
            continue
        assert target in ids, f"anchor #{target} has no target"


def test_404_offers_a_way_back(site):
    page = (site / "404.html").read_text(encoding="utf-8")
    assert 'href="./"' in page
    assert "404" in page
