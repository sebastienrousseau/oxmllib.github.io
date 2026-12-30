<!--
SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
SPDX-License-Identifier: Apache-2.0 OR MIT
-->

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Every member of the [oxml](https://github.com/sebastienrousseau/oxml)
suite ships the same version number, and this website is a member.

## [Unreleased]

### Added

- `make verify`: the README's shape, links, brand keys, the dependency
  baseline, and lint, format and tests for the build scripts. CI runs it with
  the Markdown lint.
- `make check` runs the homepage's snippets, with `clippy` and `rustfmt`; it
  only compiled them before.
- A development container, built in CI, a daily `cargo audit` of the snippets'
  lockfile, and the OpenSSF Scorecard.
- Architecture, decision records, and the contributing, support and security
  documents.
- The command-line, language-server and MCP pages say how to print shell
  completions and a manual page, from 0.0.23.
- A page for `oxml-json`, in English and French.
- Every production deploy signs the list of its files with SLSA build
  provenance. `KEYS.asc` holds the keys that signed the release tags.
- `make checksums` and `make dist`, a coverage floor for the build scripts,
  and `docs/MIGRATION.md`.

### Changed

- The README follows the family's template.
- The release notes moved from `doc/` to `docs/`.
- `llms.txt` lists the two migration pages under its migration guides.

- The Cloudflare Workers say what they are: `oxmllib` is now `oxmllib-site` and
  `oxmllib-preview` is now `oxmllib-site-preview`. The route and the site are
  unchanged.

## [0.0.22] - 2026-12-11

The site published no 0.0.21. This release carries the work prepared
for it and joins the oxml family at 0.0.22.

### Changed

- **The Lapis theme replaces Document.** The layouts come from
  `themes/lapis` in ssg-themes, in Luminous Blue (#13427c, read from
  Coloro 125-28-38, the WGSN x Coloro Colour of the Year 2027): centred
  links with a GitHub pill, a navy home banner over the hero artwork,
  code tabs drawn as a terminal window, and a navy band over every
  page. Lapis keeps Document's front matter, so no page changed beyond
  the new `nav_cta_label` and `nav_cta_url` brand keys. CI checks the
  layouts against the pinned Lapis commit.
- **The logo and favicon move to the same blue.** The `<o/>` tile is
  #13427c instead of #08417f, with the dark-mode accent #93b6ff on the
  ring. They are published on cloudcdn.pro under new names,
  `logos/oxml-0.0.22.svg` and `favicon-0.0.22.ico`, because a
  published image is never replaced.
- **Family versions read 0.0.22** in install snippets, the hero tag,
  the JSON-LD version, the playground and `VERSION`, in English and
  French; every family crate is 0.0.22 on crates.io. The snippet crate
  in `examples/` builds against oxml 0.0.22, and `llms-full.txt` is
  regenerated.
- **The playground runs oxml-wasm 0.0.22.** `oxml_wasm_bg.wasm` is
  rebuilt from the oxml-wasm v0.0.22 tag with `wasm-pack build --target
  web --release` (wasm-pack 0.15.1, Rust 1.98.0); two builds give the
  same SHA-256, and the generated JavaScript bindings are unchanged.
- **The security page lists the published advisories.**
  GHSA-jxm2-mmgm-ggm5 (streaming reader memory through unique names,
  Medium, CVSS 3.1 5.3; 0.0.7 to 0.0.21, fixed in 0.0.22) and
  GHSA-ccjf-58vf-f66c (DTD default checking and entity expansion
  denial of service, High; 0.0.4 to 0.0.20, fixed in 0.0.21), with the
  0.0.22 hardening. Its fuzzing section describes nine targets,
  ClusterFuzzLite on pull requests and the `parse` round-trip check.
- **A preview for every pull request.** The workers.dev preview is
  deployed from pull requests from this repository, as
  WEBSITE-STANDARD section 1 asks, instead of from `feat/**` pushes,
  and the deploy logs the SHA-256 of every file it uploads.
- **No more GitHub Pages deploys.** The Pages workflow is removed;
  production is the Worker only.
- **An oxml logo replaces the theme's placeholder.** The Lucid "L" mark
  gives way to `<o/>`, an empty XML element named o, in the same blues.
  `static/assets/logo.svg` and `static/favicon.ico` are the masters
  cloudcdn.pro syncs from.
- **The favicon comes from cloudcdn.pro.** Pages link
  `cloudcdn.pro/oxml/v1/favicon.ico` and `logos/oxml.svg`, the build no
  longer publishes `favicon.ico` or `assets/logo.svg`, and the
  `ai-plugin.json` `logo_url` points at cloudcdn.pro.
- **No agent manifests until ssg writes correct ones.** ssg 0.0.77's
  `.well-known/ai-plugin.json` names `/openapi.yaml`, `/legal` and a
  mail address that do not exist, and its `mcp.json` an MCP endpoint
  that does not exist, so both are switched off in `ssg.toml`. They had
  never been deployed: the Pages upload skips dot-directories. The
  `logo_url` rewrite goes with them.
- **Homepage front matter is read as YAML again.** frontmatter-gen
  0.0.12 (used by ssg 0.0.77) guesses the format from the content, and
  takes front matter holding both `{` and `=` for TOML. The homepages'
  code samples did, so every build logged four TOML errors and ssg's
  schema check silently skipped both homepages. Their `{` are now
  written as `\u007B`, which YAML reads back as `{`: the built HTML is
  byte-identical, and the schema check covers every page.

- **Every image is served from cloudcdn.pro.** The social-preview
  image (`og:image`, `twitter:image`) was a screenshot of the Lucid
  theme demo, with a magazine cover showing a real person; it is now an
  oxml card at `https://cloudcdn.pro/oxml/v1/og/home.png`, and its alt
  text names the card. The homepage hero, a stock image with no recorded
  source or licence, is now Conny Schneider's "A blue background with
  lines and dots" (Unsplash License), served in six widths from
  `https://cloudcdn.pro/oxml/v1/images/`. The `images/` folder and the
  Makefile step that copied it into the site are removed.

- **Hosted on Cloudflare Workers, not GitHub Pages.** `wrangler.jsonc`
  serves `public/` from Workers static assets: `oxmllib-preview` on
  workers.dev for `feat/**` pushes, `oxmllib` on `oxmllib.com/*` from
  `main`. A missing page answers 404 with the site's own page, and
  `/404/` is no longer a 200 page. The Pages workflow and `CNAME` are
  removed; `docs/WEBSITE-RUNBOOK.md` tracks the domain against the
  website standard.
- **ssg 0.0.77 comes from mise.** `mise.toml` pins it, and CI installs
  the same release from its archive after checking its SHA-256, instead
  of compiling it with `cargo install`.
- **The layouts are the anonymous Document theme.** `_layouts/` is
  `themes/document` in ssg-themes.github.io byte for byte, a theme that
  passes every gallery gate. It prints no site of its own: the name,
  logo, links, labels, software facts, images and copyright holder are
  front matter, kept once per locale in `brand/<locale>.yml` and copied
  into every page by `scripts/brand_keys.py` (`make brand`; `make build`
  fails when a page is stale). The playground's engine moves to
  `static/assets/` and the build stages it beside the layouts, so ssg
  still fingerprints it and pins it with SRI, and only the playground
  page loads it. CI fails when `_layouts/` differs from the theme at the
  pinned commit (`THEME_SHA` 1d1ee16);
  `make theme-sync` copies it.
- **`make build` checks the URLs search engines report.**
  `scripts/check-seo.py` fails on `/x/index.html` links, sitemap entries
  that are not canonical, hreflang alternates that are not built pages,
  `og:url` that differs from the canonical and development hosts.
- **The French pages are labelled in French.** The skip link, footer
  note and copy-as-Markdown button now read the same on every French
  page, instead of three wordings of the note and an English button.
- **The build publishes only what the site serves.**
  `scripts/prune-output.py` drops the per-page copies of sitemap, RSS,
  robots and manifest files, the news and per-language sitemaps, ssg's
  caches and the unused logo copy; links and hreflang use `/x/`, not
  `/x/index.html`; the 404 page is `noindex`; and `security.txt`
  (RFC 9116) is published at the root and in `.well-known/`. `make
  build` then runs `ssg audit`.

### Fixed

- **Claims match the oxml 0.0.22 sources.** The XML suite result is
  100% of 2,557 decided tests (98.9% coverage), not of every test;
  XPath is checked by oxml's own tests, not an OASIS suite; the XPath
  page lists all 13 axes and 27 functions and says which entry points
  are bounded; oxml-lsp gives diagnostics, not completions; "Zero
  Vulnerabilities" is gone; streaming memory is bounded for names only
  from 0.0.22; the withdrawn +149% figure and "SIMD" are gone; the
  engine is 273 KB and uploads stop at 8 MiB; quick-xml has some
  unsafe; XSD 1.1 points to Xerces; the 96.1% is of the full XSD
  suite's decided tests; the x86_64 benchmark ratios come from a
  GitHub runner; the billion-laughs payload has nine levels.
- **The 404 page names no URL of its own.** Its canonical link and
  `og:url` pointed at `/404/`, which answers 404.
- **`security.txt` expires within a year**: 2027-12-01, not
  2027-12-31.
- **The home page code samples show their XML.** The Rust, MCP and
  WebAssembly tabs printed `parse("Dune")` because the browser read
  `<library><book>` in the sample as markup; the samples are escaped.
- **The search button's name matches its label.** The generator's
  shortcut hint made the visible text "Search K" while the accessible
  name was "Search" (WCAG 2.5.3); the hint is no longer shown.
- **Every control is a 44 px target.** The code tabs (40 px), the
  copy-as-Markdown button and playground buttons (38 px) and the
  `llms.txt` link (36 px) were below the AAA target size.
- **The playground has no blocked inline styles.** Four `style`
  attributes the page's CSP blocks, and the console reported, are gone.
- **The logo is labelled oxml.** `assets/logo.svg` carried the Lucid
  theme's `aria-label="Lucid"`, so screen readers announced the oxml
  logo and favicon as "Lucid".
- **Dependabot watches the repository.** There was no configuration,
  so the SHA-pinned actions and the oxml release the snippets compile
  against never got update pull requests.
- **The build scripts pass ruff.** An unused import is gone and the
  scripts are formatted.

## [0.0.20] - 2026-12-05

### Changed

- **Family versions read 0.0.20** in install snippets, the hero tag,
  the JSON-LD version, the playground and `VERSION`, in English and
  French. The snippet crate in `examples/` builds against oxml 0.0.20,
  and `llms-full.txt` is regenerated.
- **The playground runs oxml-wasm 0.0.20.** `oxml_wasm_bg.wasm` is
  rebuilt from the oxml-wasm v0.0.20 tag with `wasm-pack build --target
  web --release` (wasm-pack 0.15.1); two builds give the same SHA-256,
  and the generated JavaScript bindings are unchanged.

### Fixed

- **A release reached visitors up to a week late.** Cloudflare caches
  `/assets/*` for seven days, and the playground loaded its WebAssembly
  engine and bindings from unversioned URLs, so after the 0.0.19 deploy
  the site kept serving the 0.0.18 engine. Both URLs now end in
  `?v=<VERSION>`, and `make check` fails if they do not name the
  site's version.
- **The masthead wrapped onto two rows on laptops.** Seven links pushed
  the language, search and theme controls to a second row at 1393px.
  It now keeps four (Installation, Playground, Compare Libraries,
  Benchmarks); CLI Tool, XPath 1.0 and Security move to a new
  Documentation list in the footer that links all thirteen docs pages.

## [0.0.19] - 2026-12-03

### Changed

- **Family versions read 0.0.19** in install snippets, the hero tag,
  the JSON-LD version, the playground and `VERSION`, in English and
  French. The snippet crate in `examples/` builds against oxml 0.0.19.
- **The playground runs oxml-wasm 0.0.19.** `oxml_wasm_bg.wasm` is
  rebuilt from the oxml-wasm v0.0.19 tag with `wasm-pack build --target
  web --release` (wasm-pack 0.15.1, the version CI installs); two builds
  give the same SHA-256, and the generated JavaScript bindings are
  unchanged.
- **The security page gives one reporting channel.** In English and
  French it sends reports to GitHub's private vulnerability reporting,
  as the family's `SECURITY.md` files do, instead of a personal email
  address. The SPDX headers name the GitHub noreply address.
- **The Pages workflow runs the current rust-toolchain commit**, as
  every family repository now does.

### Fixed

- **The playground's "Link copied" toast showed on every page load.**
  Its `display: flex` outranked the theme's `[hidden]` rule, which sits
  in a cascade layer, and the click handler toggled a class no rule
  styled. The toast now stays hidden until a link is copied and hides
  again 2.5 seconds later.

## [0.0.18] - 2026-12-03

The site's first tagged release. Until now it was versioned only by
its `VERSION` file and never tagged: 0.0.13 (1843a3e), then 0.0.17,
deployed on 2026-12-02 from pull request #2 without a tag. It joins
the family in lockstep at the family's current version, 0.0.18. With
no earlier release to compare against, the changes below run from
0.0.13 and include the untagged 0.0.17 work.

### Changed

- **Family versions read 0.0.18** in install snippets, the hero tag,
  the JSON-LD version, the playground and `VERSION`, in English and
  French. The snippet crate in `examples/` builds against oxml
  0.0.18.
- **The playground runs oxml-wasm 0.0.18.** At 0.0.13 its
  `oxml_wasm_bg.wasm` had been built from oxml 0.0.9, and 0.0.17
  rebuilt it from oxml-wasm 0.0.17; it is now rebuilt from the
  oxml-wasm v0.0.18 tag with `wasm-pack build --target web
  --release`, and two builds give the same SHA-256.
- **Built with ssg 0.0.77**, the latest release, in CI and the
  README, replacing 0.0.63.
- **Rust examples use the real API.** Nine cookbook and migration
  examples called functions oxml and xmlschema do not have. Each of
  the site's 24 Rust blocks that use oxml now builds without warnings
  and runs against oxml 0.0.18 and xmlschema 0.0.18.
- **The oxml-lsp page gives a working editor setup**: `oxml-lsp
  --stdio` with Neovim's built-in `vim.lsp.config`.
- **oxml-json is described as the JSON-RPC crate** oxml-lsp uses, not
  a JSON converter fed by the core.

### Fixed

- **Claims the family repos do not support** are corrected or
  removed: oxml's feature flags, oxml-cli's commands and flags, the
  oxml-mcp tools and transports, oxml-lsp's diagnostics, the
  oxml-wasm API and size, and xmlschema's W3C pass rate.
- **The benchmarks page publishes only what oxml measured**: the
  paired ratios and allocation counts in oxml's `doc/BENCHMARKS.md`,
  without the absolute throughput, latency and memory figures it
  carried before.
- **The architecture page states what the streaming reader
  measures** (34,722 bytes held on 185 KB and 1,929 KB documents)
  rather than a constant cap.
- **The WebAssembly page describes memory** as the oxml-wasm README
  does, without an unsourced comparison with DOMParser.
- **The security page matches the source and `SECURITY.md`**: entity
  and depth limits, error kinds, fuzz targets, the reporting address
  and response times.
- **The playground samples state facts** instead of invented release
  news and figures.
- **The copyright line links the author's site** on every page
  (`rel="author"`).
- **"On this page" links reach their headings**: 78 same-page links
  across 13 pages pointed at ids no heading had.
