#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Write the site's brand keys into the front matter of every page.

The layouts are anonymous: the site name, links, labels and software facts
come from front matter, and ssg gives a layout no site-wide variables and
no nested front matter. So every page carries the same flat keys, kept in
one file per locale (`brand/<locale>.yml`, one `key: value` line each) and
copied in by this script. It also marks the current page in the
documentation sidebar (`side_N_cur`).

    python3 scripts/brand_keys.py            # rewrite content/ in place
    python3 scripts/brand_keys.py --check    # fail if any page is stale

Idempotent: a second run changes nothing.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

KEY = re.compile(r"^([A-Za-z0-9_]+):(.*)$")
CURRENT = ' aria-current=\\"page\\"'


def read_brand(path: Path) -> list[tuple[str, str]]:
    """The `key: value` lines of a brand file, in order."""
    pairs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = KEY.match(line)
        if not m:
            raise SystemExit(f"{path}: not a flat `key: value` line: {line!r}")
        pairs.append((m.group(1), line))
    return pairs


def unquote(raw: str) -> str:
    raw = raw.strip()
    if len(raw) >= 2 and raw[0] == raw[-1] == '"':
        return raw[1:-1]
    return raw


def page_url(rel: Path, locale: str, default: str) -> str:
    """The URL a content file is served at."""
    parts = list(rel.with_suffix("").parts)
    if locale != default:
        parts = parts[1:]
    prefix = "/" if locale == default else f"/{locale}/"
    if parts == ["index"]:
        return prefix
    return prefix + "/".join(parts) + "/"


def split(text: str, name: str) -> tuple[list[str], list[str]]:
    """Front matter lines and the rest (closing fence onwards)."""
    lines = text.split("\n")
    if lines[0] != "---":
        raise SystemExit(f"{name}: no front matter")
    end = lines.index("---", 1)
    head = lines[1:end]
    if any(line.startswith((" ", "\t")) for line in head):
        raise SystemExit(f"{name}: multi-line front matter values are not supported")
    return head, lines[end:]


def side_urls(brand: list[tuple[str, str]]) -> dict[str, str]:
    """`side_N` -> its URL, for every sidebar link in the brand file."""
    return {
        k[: -len("_url")]: unquote(line.split(":", 1)[1])
        for k, line in brand
        if re.fullmatch(r"side_\d+_url", k)
    }


def owned(line: str, brand_keys: set[str]) -> bool:
    """True when this script writes the line's key."""
    m = KEY.match(line)
    if not m:
        return False
    return m.group(1) in brand_keys or bool(re.fullmatch(r"side_\d+_cur", m.group(1)))


def rewrite(text: str, brand: list[tuple[str, str]], url: str, name: str) -> str:
    head, body = split(text, name)
    brand_keys = {k for k, _ in brand}
    kept = [line for line in head if not owned(line, brand_keys)]
    out = [line for _, line in brand]
    for side, target in side_urls(brand).items():
        out.append(f'{side}_cur: "{CURRENT if target == url else ""}"')
    return "\n".join(["---", *kept, *out, *body])


def locale_of(rel: Path, locales: dict, default: str) -> str:
    head = rel.parts[0] if len(rel.parts) > 1 else ""
    return head if head in locales else default


def sync(content: Path, brands: dict, default: str, check: bool) -> list[str]:
    """Rewrite (or, with check, only list) the pages that are out of date."""
    stale = []
    for md in sorted(content.rglob("*.md")):
        rel = md.relative_to(content)
        locale = locale_of(rel, brands, default)
        text = md.read_text(encoding="utf-8")
        url = page_url(rel, locale, default)
        new = rewrite(text, brands[locale], url, str(md))
        if new == text:
            continue
        stale.append(str(md))
        if not check:
            md.write_text(new, encoding="utf-8")
    return stale


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--content", default="content")
    ap.add_argument("--brand", default="brand")
    ap.add_argument("--default-locale", default="en")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()

    brand_dir = Path(args.brand)
    brands = {p.stem: read_brand(p) for p in sorted(brand_dir.glob("*.yml"))}
    if args.default_locale not in brands:
        raise SystemExit(f"{brand_dir}/{args.default_locale}.yml is missing")
    stale = sync(Path(args.content), brands, args.default_locale, args.check)
    if args.check and stale:
        print("brand keys out of date (run make brand):", *stale, sep="\n  ")
        return 1
    print(f"brand keys: {len(stale)} page(s) {'stale' if args.check else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
