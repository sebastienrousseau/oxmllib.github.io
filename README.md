<!-- SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com> -->
<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/oxml/v1/logos/oxml.svg" alt="oxml logo" width="128" />
</p>

<h1 align="center">oxmllib.com</h1>

<p align="center">
  The website and manual for oxml, the Rust XML toolkit with no unsafe code: guides in English and French, and a playground that runs oxml in the browser.
</p>

<p align="center">
  <a href="https://github.com/sebastienrousseau/oxmllib.github.io/actions"><img src="https://img.shields.io/github/actions/workflow/status/sebastienrousseau/oxmllib.github.io/deploy-cloudflare.yml?style=for-the-badge&logo=github" alt="Build" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/sebastienrousseau/oxmllib.github.io"><img src="https://img.shields.io/ossf-scorecard/github.com/sebastienrousseau/oxmllib.github.io?style=for-the-badge&label=OpenSSF%20Scorecard&logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE-MIT"><img src="https://img.shields.io/badge/license-Apache--2.0%20OR%20MIT-blue.svg?style=for-the-badge" alt="License: Apache-2.0 OR MIT" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/oxmllib.github.io/v1/images/demo-0.0.22.png" alt="The oxmllib.com homepage in a browser" width="800" />
</p>

---

## Contents

**Getting started**

- [Install](#install): get the source and the tools
- [Requirements](#requirements): what a build needs
- [Quick Start](#quick-start): build it and open it

**The oxmllib.com ecosystem**

- [The oxmllib.com ecosystem](#the-oxmllibcom-ecosystem): the library, the theme and the generator

**Reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what each page covers
- [Ecosystem comparison](#ecosystem-comparison): where to find one
- [Benchmarks](#benchmarks): what has and has not been measured
- [Features](#features): what every build holds
- [Configuration](#configuration): files and variables
- [Examples](#examples): common tasks

**Operational**

- [When not to use oxmllib.com](#when-not-to-use-oxmllibcom): limitations
- [Development](#development): checks and deployment
- [Security](#security): reporting vulnerabilities
- [Documentation](#documentation): reference guides
- [Stability guarantees](#stability-guarantees): what stays put
- [License](#license)

---

## Install

To read the manual there is nothing to install: open <https://oxmllib.com>. To
work on the site:

```bash
git clone https://github.com/sebastienrousseau/oxmllib.github.io.git
cd oxmllib.github.io
mise install          # ssg, as pinned in mise.toml
```

---

## Requirements

- [mise](https://mise.jdx.dev/), which installs
  [ssg](https://github.com/sebastienrousseau/static-site-generator) 0.0.77
- Python 3.11 or later for the build scripts, and
  [ruff](https://docs.astral.sh/ruff/) 0.15.0 for `make verify`
- [Rust](https://rustup.rs/) stable, for the homepage snippets

Toolchain policy:

| Tool | Minimum | Used in CI |
| :--- | :--- | :--- |
| ssg | 0.0.77 (`mise.toml`) | 0.0.77, from its checksummed archive |
| Python | 3.11 (`ruff.toml`) | the runner's own |
| Rust | the MSRV of `oxml` | stable |

---

## Quick Start

```bash
make build            # build the site into public/ and audit it
make serve            # build, then serve on http://127.0.0.1:8000
```

---

## The oxmllib.com ecosystem

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [oxml](https://github.com/sebastienrousseau/oxml) | Parser, tree and XPath 1.0; holds the [family's plan](https://github.com/sebastienrousseau/oxml/blob/main/docs/IMPLEMENTATION-PLAN.md) | Reading XML from Rust |
| [xmlschema](https://github.com/sebastienrousseau/xmlschema) | XSD validation | Checking a document against a schema |
| [oxml-cli](https://github.com/sebastienrousseau/oxml-cli) | The command line | Querying XML in a shell or CI |
| [oxml-lsp](https://github.com/sebastienrousseau/oxml-lsp) | Linter and language server | Editor diagnostics |
| [oxml-mcp](https://github.com/sebastienrousseau/oxml-mcp) | Model Context Protocol server | Giving an agent XML tools |
| [oxml-wasm](https://github.com/sebastienrousseau/oxml-wasm) | WebAssembly bindings | The engine behind the playground |
| [oxml-json](https://github.com/sebastienrousseau/oxml-json) | JSON for the language server | Protocol messages for `oxml-lsp` |
| [ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io) | The Lapis theme `_layouts/` is copied from | Changing how the site looks |

---

## Capabilities at a glance

| Page | What it covers |
| :--- | :--- |
| [Installation](https://oxmllib.com/installation/) | Cargo setup, feature flags and the programs |
| [XPath](https://oxmllib.com/xpath/) | The XPath 1.0 engine: axes, predicates, functions |
| [Command line](https://oxmllib.com/cli/) | `oxml-cli` |
| [MCP server](https://oxmllib.com/mcp/) | `oxml-mcp` |
| [Language server](https://oxmllib.com/lsp/) | `oxml-lsp` |
| [WebAssembly](https://oxmllib.com/wasm/) | `oxml-wasm` |
| [JSON](https://oxmllib.com/json/) | `oxml-json` |
| [Schema validation](https://oxmllib.com/schema/) | `xmlschema` |
| [Cookbook](https://oxmllib.com/cookbook/) | Common tasks |
| [Playground](https://oxmllib.com/playground/) | oxml running in the page |
| [Migration from lxml](https://oxmllib.com/migrate-lxml/) and [from roxmltree](https://oxmllib.com/migrate-roxmltree/) | What changes in your code |
| [Architecture](https://oxmllib.com/architecture/), [conformance](https://oxmllib.com/conformance/) and [benchmarks](https://oxmllib.com/benchmarks/) | How oxml works and how it is measured |

---

## Ecosystem comparison

This repository is a website. The [comparison page](https://oxmllib.com/compare/)
sets oxml beside other XML libraries.

---

## Benchmarks

The site has no recorded speed measurements. oxml's own are on the
[benchmarks page](https://oxmllib.com/benchmarks/).

---

## Features

- **Two languages.** Every page exists in English and French; a test fails when
  one is missing.
- **Snippets that run.** CI compiles and runs the homepage's Rust code against
  the published `oxml`.
- **What you type in the playground stays in the tab.** oxml runs there as
  WebAssembly.
- **Readable by agents.** The build writes `llms.txt` and `llms-full.txt`.
- **Images** load only from [cloudcdn.pro](https://cloudcdn.pro/).

---

## Configuration

| Path | What it holds |
| :--- | :--- |
| `content/`, `content/fr/` | The pages, in Markdown with front matter |
| `brand/<locale>.yml` | The names, links and labels every page carries; `make brand` writes them |
| `_layouts/` | The Lapis theme, copied by `make theme-sync` |
| `static/` | Files published at the site root, the playground's engine included |
| `examples/` | The homepage's Rust snippets |
| `scripts/`, `tests/` | The build steps and checks, and their tests |
| `wrangler.jsonc`, `worker/` | The Cloudflare Workers configuration, and the script that answers `/404` |

---

## Examples

Run the homepage's snippets:

```bash
make test-snippets
```

Bring in a new version of the theme:

```bash
make theme-sync THEME_DIR=../ssg-themes.github.io/themes/lapis
```

---

## When not to use oxmllib.com

- **You need the API reference.** It is on [docs.rs](https://docs.rs/oxml).
- **You need the manual for an older release.** The site describes the latest
  one only; older documents are in each repository's tags.

---

## Development

```bash
make verify           # README, links, dependencies, brand keys, script tests
make check            # the build, every audit on the output, and the snippets
```

[`DEVELOPMENT.md`](DEVELOPMENT.md) lists every command and what it needs.

### Deployment

Cloudflare Workers static assets serve the site
(`.github/workflows/deploy-cloudflare.yml`). A pull request from this repository
gets a dry run and a preview (`oxmllib-site-preview` on workers.dev); `main`
deploys the live site (`oxmllib-site`, route `oxmllib.com/*`). Each deploy logs
the SHA-256 of every file it uploads.

---

## Security

Report vulnerabilities privately, as [`SECURITY.md`](SECURITY.md) describes.

Every release is a signed tag, with a key in [`KEYS.asc`](KEYS.asc). Every
production deploy lists the SHA-256 of its files and signs that list with SLSA
build provenance. ssg writes a CycloneDX SBOM into the build.

---

## Documentation

- [Architecture](docs/ARCHITECTURE.md) and [decisions](docs/adr/README.md)
- [Website runbook](docs/WEBSITE-RUNBOOK.md)
- [Implementation plan](https://github.com/sebastienrousseau/oxml/blob/main/docs/IMPLEMENTATION-PLAN.md), one for the whole family
- [Contributing](CONTRIBUTING.md), [support](SUPPORT.md) and [rules for agents](AGENTS.md)
- [Changelog](CHANGELOG.md) and [migration notes](docs/MIGRATION.md)

---

## Stability guarantees

- **Versions** move in `0.0.1` steps, together with the oxml family.
- **Addresses** stay put: a page that moves leaves a permanent redirect.

---

## License

Licensed under either of [Apache License, Version 2.0](LICENSE-APACHE) or
[MIT](LICENSE-MIT), at your option.
