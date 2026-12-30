<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Migration notes

What to change when something this repository offers has moved. Page addresses
on oxmllib.com stay put; a page that moves leaves a permanent redirect.

## Unreleased

- **Release notes** moved from `doc/release-notes/` to `docs/release-notes/`.
  Update links into the repository.
- **`make verify`** runs `scripts/coverage_gate.py` in place of
  `python3 -m unittest`. The tests run the same way, under a coverage floor.

## 0.0.22

- **Hosting** moved from GitHub Pages to Cloudflare Workers. The address is
  the same. `sebastienrousseau.github.io/oxmllib.github.io` is no longer
  deployed: link to <https://oxmllib.com/>.
- **`/404/`** is no longer a page that answers 200. A missing page answers 404.
- **Images** are served from cloudcdn.pro. `favicon.ico` and
  `assets/logo.svg` are gone from the site: use
  `https://cloudcdn.pro/oxml/v1/logos/oxml.svg`.
