#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Reduce the built site to what the host should serve.

- ssg writes sitemap.xml, rss.xml, news-sitemap.xml, robots.txt and
  manifest.json into every page directory as well as the root; pages
  link only the root copies, so the nested ones are removed. So are the
  news sitemap (the site has no news), the per-language sitemaps (they
  list /x/index.html URLs and the 404 page; robots.txt names only
  sitemap.xml), ssg's caches, and the CNAME and .nojekyll files only
  GitHub Pages read.
- The logo and favicon are served from cloudcdn.pro, so the copy ssg
  fingerprints from static/assets/logo.svg is removed.
- Internal links and hreflang alternates use the directory form /x/,
  never /x/index.html, so they match the canonical URL.
- The 404 page is published only as the root 404.html, marked noindex
  and naming no canonical or og:url of its own,
  so /404/ is not a 200 page that search engines report as a soft 404,
  and its item is dropped from the RSS, Atom and JSON feeds.
- Publishes the RFC 9116 security.txt at /.well-known/ and the root.

Running it twice gives the same tree.

Usage: prune-output.py <output-dir>
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

BASE = "https://oxmllib.com"
NESTED_COPIES = (
    "sitemap.xml",
    "rss.xml",
    "news-sitemap.xml",
    "robots.txt",
    "manifest.json",
)
DROPPED_FILES = (
    "news-sitemap.xml",
    "sitemap-en.xml",
    "sitemap-fr.xml",
    "CNAME",
    ".nojekyll",
    ".ssg-plugin-cache.json",
)
DROPPED_DIRS = (".meta", ".ssg", ".ssg-cache", "404", "fr/404")
NOT_FOUND = "404"
ROBOTS_META = re.compile(r'<meta name="robots" content="[^"]*">')
HREFLANG = re.compile(r'\s*<link rel="alternate" hreflang="[^"]*" href="[^"]*" />')
# The 404 page answers any missing path, so it names no URL of its own:
# /404/ is not served, and a canonical or og:url pointing there is a link
# to a missing page.
SELF_URL = re.compile(
    r'\s*(?:<link rel="canonical" href="[^"]*/404/"\s*/?>'
    r'|<meta property="og:url" content="[^"]*/404/"\s*/?>)'
)
INDEX_LINK = re.compile(r'(href="' + re.escape(BASE) + r'/(?:[^"]*/)?)index\.html"')
SECURITY_TXT = f"""# RFC 9116 Coordinated Vulnerability Disclosure Metadata
Contact: https://github.com/sebastienrousseau/oxml/security/advisories/new
Expires: 2027-12-01T00:00:00.000Z
Preferred-Languages: en, fr
Canonical: {BASE}/.well-known/security.txt
Policy: {BASE}/security/
"""


def drop_unpublished(out: Path) -> int:
    removed = 0
    for page in out.rglob("index.html"):
        if page.parent == out:
            continue
        for name in NESTED_COPIES:
            copy = page.parent / name
            if copy.is_file():
                copy.unlink()
                removed += 1
    for name in DROPPED_FILES:
        (out / name).unlink(missing_ok=True)
    for logo in (out / "assets").glob("logo*.svg"):
        logo.unlink()
    return removed


def directory_links(out: Path) -> None:
    for page in out.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        fixed = INDEX_LINK.sub(r'\g<1>"', text)
        if fixed != text:
            page.write_text(fixed, encoding="utf-8")


def publish_not_found(out: Path) -> None:
    page = out / "404.html"
    if not page.is_file():
        shutil.copyfile(out / NOT_FOUND / "index.html", page)
    text = page.read_text(encoding="utf-8")
    text, count = ROBOTS_META.subn(
        '<meta name="robots" content="noindex, follow">', text
    )
    if count != 1:
        sys.exit(f"prune-output: expected one robots meta in {page}, found {count}")
    page.write_text(SELF_URL.sub("", HREFLANG.sub("", text)), encoding="utf-8")
    for name in DROPPED_DIRS:
        shutil.rmtree(out / name, ignore_errors=True)


def _is_not_found(url: str) -> bool:
    return url.rstrip("/").removesuffix("/index.html").endswith("/" + NOT_FOUND)


def prune_xml_feed(path: Path, tag: str, link: str) -> None:
    if not path.is_file():
        return

    def keep(match: re.Match[str]) -> str:
        found = re.search(link, match.group(0))
        return "" if found and _is_not_found(found.group(1)) else match.group(0)

    text = re.sub(
        rf"\s*<{tag}>.*?</{tag}>",
        keep,
        path.read_text(encoding="utf-8"),
        flags=re.DOTALL,
    )
    path.write_text(text, encoding="utf-8")


def prune_feeds(out: Path) -> None:
    prune_xml_feed(out / "rss.xml", "item", r"<link>([^<]+)</link>")
    prune_xml_feed(out / "atom.xml", "entry", r'<link href="([^"]+)"')
    feed_path = out / "feed.json"
    if feed_path.is_file():
        feed = json.loads(feed_path.read_text(encoding="utf-8"))
        feed["items"] = [
            i for i in feed.get("items", []) if not _is_not_found(i.get("url", ""))
        ]
        feed_path.write_text(
            json.dumps(feed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )


def publish_security_txt(out: Path) -> None:
    (out / ".well-known").mkdir(exist_ok=True)
    for path in (out / ".well-known" / "security.txt", out / "security.txt"):
        path.write_text(SECURITY_TXT, encoding="utf-8")


def main(argv: list[str]) -> None:
    if len(argv) != 2:
        sys.exit(__doc__.strip().splitlines()[-1])
    out = Path(argv[1])
    publish_not_found(out)
    removed = drop_unpublished(out)
    directory_links(out)
    prune_feeds(out)
    publish_security_txt(out)
    print(
        f"prune-output: removed {removed} nested copies; 404 published as 404.html only"
    )


if __name__ == "__main__":
    main(sys.argv)
