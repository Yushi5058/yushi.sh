#!/usr/bin/env python3
"""Strip personal contact data from a CV PDF before it is published.

    uv run --with pymupdf python scripts/sanitize-cv.py IN.pdf src/assets/cv.pdf

Removes every phone number and the phone glyph beside it, patches the area with
the colour of the panel it sits on, and puts a single separator bullet back when
the number was padded by two of them (so the header line still reads cleanly).
Clears the PDF metadata too: editor names, producers and file paths do not
travel with the file.

Run whenever the CV changes. `pytest` fails if a phone number reaches the built
site.
"""

from __future__ import annotations

import contextlib
import re
import sys
from pathlib import Path

import pymupdf

# Add patterns here if a future CV formats numbers differently.
PHONE_PATTERNS = (
    r"\+212[\s.-]?\d{3}[\s.-]?\d{3}[\s.-]?\d{3}",
    r"\b0\d{3}[\s.-]?\d{3}[\s.-]?\d{3}\b",
)
PHONE_GLYPHS = ("✆", "☎", "📞", "📱")

NEAR = 16.0  # points; a separator this close to the number belongs to it
BULLET_RADIUS = 1.35  # points; matches the separator dots already on the page


def same_line(a: pymupdf.Rect, b: pymupdf.Rect) -> bool:
    return a.y0 < b.y1 and a.y1 > b.y0


def phone_rects(page: pymupdf.Page) -> list[pymupdf.Rect]:
    rects: list[pymupdf.Rect] = []
    text = page.get_text()
    for pattern in PHONE_PATTERNS:
        for match in re.finditer(pattern, text):
            rects.extend(page.search_for(match.group(0)))
    for glyph in PHONE_GLYPHS:
        rects.extend(page.search_for(glyph))

    # search_for scans the whole page, so a pattern found twice yields both
    # rects twice; patch each area exactly once.
    seen: set[tuple[int, int, int, int]] = set()
    unique: list[pymupdf.Rect] = []
    for rect in rects:
        key = (round(rect.x0), round(rect.y0), round(rect.x1), round(rect.y1))
        if key not in seen:
            seen.add(key)
            unique.append(rect)
    return unique


def dominant_colour(page: pymupdf.Page, rect: pymupdf.Rect) -> tuple[float, float, float]:
    """Most common colour in a rect, normalised to 0-1 for pymupdf."""
    pix = page.get_pixmap(clip=rect, colorspace=pymupdf.csRGB)
    counts: dict[tuple[int, int, int], int] = {}
    for y in range(pix.height):
        for x in range(pix.width):
            colour = pix.pixel(x, y)
            counts[colour] = counts.get(colour, 0) + 1
    r, g, b = max(counts, key=counts.get)
    return (r / 255, g / 255, b / 255)


def text_colour_for(background: tuple[float, float, float]) -> tuple[float, float, float]:
    """White on a dark panel, near-black on a light one."""
    r, g, b = background
    luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
    return (1.0, 1.0, 1.0) if luminance < 0.45 else (0.05, 0.05, 0.05)


def plan(page: pymupdf.Page) -> list[dict]:
    """One patch per phone number: the number, its glyph, its separators."""
    bullets = page.search_for("•")
    patches: list[dict] = []
    for rect in phone_rects(page):
        span = pymupdf.Rect(rect)
        left_bullets, right_bullets = [], []
        for bullet in bullets:
            if not same_line(rect, bullet):
                continue
            if 0 < rect.x0 - bullet.x1 < NEAR:
                left_bullets.append(bullet)
            elif 0 < bullet.x0 - rect.x1 < NEAR:
                right_bullets.append(bullet)
        for bullet in left_bullets + right_bullets:
            span |= bullet
        patches.append(
            {
                "span": span,
                "restore_bullet": bool(left_bullets and right_bullets),
            }
        )
    return patches


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: sanitize-cv.py IN.pdf OUT.pdf", file=sys.stderr)
        return 2

    source, target = Path(argv[1]), Path(argv[2])
    doc = pymupdf.open(source)

    removed = 0
    for page in doc:
        patches = plan(page)
        # sample backgrounds before anything is painted over the panels
        for patch in patches:
            patch["fill"] = dominant_colour(page, patch["span"])
            patch["bullet_colour"] = text_colour_for(patch["fill"])
            page.add_redact_annot(patch["span"], fill=patch["fill"])
            removed += 1
        page.apply_redactions(
            images=pymupdf.PDF_REDACT_IMAGE_REMOVE,
            graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
            text=pymupdf.PDF_REDACT_TEXT_REMOVE,
        )
        # keep one separator where the number sat between two of them. Drawn as
        # geometry, not text, so it matches the original dot exactly and does
        # not depend on a font being embedded.
        for patch in patches:
            if not patch["restore_bullet"]:
                continue
            span = patch["span"]
            page.draw_circle(
                ((span.x0 + span.x1) / 2, (span.y0 + span.y1) / 2),
                radius=BULLET_RADIUS,
                color=None,
                fill=patch["bullet_colour"],
                width=0,
            )

    doc.set_metadata(
        {
            "title": "CV",
            "author": "",
            "subject": "",
            "keywords": "",
            "creator": "",
            "producer": "",
            "creationDate": "",
            "modDate": "",
        }
    )
    # XMP is optional; older files simply do not carry it.
    with contextlib.suppress(Exception):
        doc.del_xml_metadata()

    target.parent.mkdir(parents=True, exist_ok=True)
    doc.save(target, garbage=4, deflate=True)
    doc.close()

    print(f"redacted {removed} region(s) -> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
