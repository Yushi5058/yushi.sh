#!/usr/bin/env python3
"""Build the static site into ``public/``.

    python build.py            # generate
    python build.py --serve    # generate, then preview on http://127.0.0.1:8000

The output is plain files: no server, no runtime dependency. Fonts live in the
repository and are self-hosted; nothing on the page calls a third party.
"""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path
from xml.sax.saxutils import escape

from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
OUT = ROOT / "public"


def minify_css(css: str) -> str:
    """Shrink our own stylesheet without a toolchain.

    String literals are set aside first (``content: "● "`` must keep its space),
    then comments and redundant whitespace go.
    """
    literals: list[str] = []
    chunks: list[str] = []
    segment: list[str] = []
    index, length = 0, len(css)

    def flush() -> None:
        if segment:
            chunks.append("".join(segment))
            segment.clear()

    while index < length:
        char = css[index]
        if char == "/" and index + 1 < length and css[index + 1] == "*":
            end = css.find("*/", index + 2)
            index = length if end < 0 else end + 2
            continue
        if char in "\"'":
            flush()
            quote, end = char, index + 1
            while end < length:
                if css[end] == "\\":
                    end += 2
                    continue
                if css[end] == quote:
                    end += 1
                    break
                end += 1
            literals.append(css[index:end])
            chunks.append(f"\x00{len(literals) - 1}\x00")
            index = end
            continue
        segment.append(char)
        index += 1

    flush()
    text = re.sub(r"\s+", " ", "".join(chunks))
    text = re.sub(r"\s*([{};,])\s*", r"\1", text)
    text = re.sub(r":\s+", ":", text)
    text = text.replace(";}", "}")
    text = re.sub(r"\x00(\d+)\x00", lambda m: literals[int(m.group(1))], text)
    return text.strip()


def build() -> Path:
    from src import content

    if OUT.is_symlink():
        raise SystemExit(f"refusing to delete symlinked output directory: {OUT}")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    env = Environment(
        loader=FileSystemLoader(SRC / "templates"),
        autoescape=select_autoescape(("html",)),
        trim_blocks=True,
        lstrip_blocks=True,
    )

    index = env.get_template("index.html").render(
        site=content.SITE,
        hero=content.HERO,
        readout=content.READOUT,
        projects=content.PROJECTS,
        archive=content.ARCHIVE,
        stack=content.STACK,
        timeline=content.TIMELINE,
        education=content.EDUCATION,
        contact=content.CONTACT,
        colophon=content.COLOPHON,
    )
    (OUT / "index.html").write_text(index, encoding="utf-8")

    not_found = env.get_template("404.html").render(site=content.SITE)
    (OUT / "404.html").write_text(not_found, encoding="utf-8")

    shutil.copytree(SRC / "static", OUT / "static")

    style = OUT / "static" / "css" / "main.css"
    style.write_text(minify_css(style.read_text(encoding="utf-8")), encoding="utf-8")

    assets = SRC / "assets"
    if assets.is_dir():
        for path in assets.iterdir():
            if path.is_file():
                shutil.copy2(path, OUT / path.name)

    site_url = content.SITE["url"].rstrip("/") + "/"

    (OUT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + site_url + "sitemap.xml\n",
        encoding="utf-8",
    )
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{escape(site_url)}</loc><changefreq>monthly</changefreq>"
        "<priority>1.0</priority></url>\n"
        "</urlset>\n",
        encoding="utf-8",
    )

    return OUT


def serve(directory: Path, port: int = 8000) -> None:
    import http.server

    class Handler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(directory), **kwargs)

    # ThreadingHTTPServer binds with SO_REUSEADDR, so a restart does not wait
    # for the previous socket to leave TIME_WAIT.
    with http.server.ThreadingHTTPServer(("127.0.0.1", port), Handler) as httpd:
        print(f"serving {directory} on http://127.0.0.1:{port} (ctrl-c to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nstopped")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true", help="preview after building")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    out = build()
    files = sorted(p.relative_to(out) for p in out.rglob("*") if p.is_file())
    print(f"built {len(files)} files into {out.relative_to(ROOT)}/")

    if args.serve:
        serve(out, args.port)


if __name__ == "__main__":
    main()
