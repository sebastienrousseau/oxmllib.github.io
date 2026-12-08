#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Fail unless the playground's engine URLs carry ?v=<VERSION>.

Cloudflare caches /assets/* for seven days, so an unversioned URL keeps
serving the previous release's file after a deploy. ssg fingerprints
playground.js itself, but not the files it loads at run time: the
wasm-bindgen glue and the WebAssembly binary. Each reference below must
name the site's VERSION, which the release bumps.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAYGROUND = "_layouts/assets/playground.js"
URLS = ("./wasm/oxml_wasm.js", "./wasm/oxml_wasm_bg.wasm")


def main() -> int:
    version = (ROOT / "VERSION").read_text().strip()
    want = f"?v={version}"
    text = (ROOT / PLAYGROUND).read_text()
    bad = []
    for url in URLS:
        found = re.findall(re.escape(url) + r"(\?v=[0-9.]+)?['\"]", text)
        if not found or any(q != want for q in found):
            bad.append(
                f"{PLAYGROUND}: {url} must end in {want}, found {found or 'nothing'}"
            )
    for line in bad:
        print(f"FAIL {line}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
