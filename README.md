<!--
SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
SPDX-License-Identifier: Apache-2.0 OR MIT
-->

<div align="center">

# oxmllib.com

**Official Documentation Website for the oxml Pure Rust XML Toolkit**

[![Website](https://img.shields.io/website?url=https%3A%2F%2Foxmllib.com)](https://oxmllib.com)
[![License: MIT or Apache 2.0](https://img.shields.io/badge/License-MIT%2FApache--2.0-blue.svg)](LICENSE)
[![WCAG 2.2 AAA](https://img.shields.io/badge/WCAG-2.2%20AAA-success.svg)](https://oxmllib.com/accessibility/)

</div>

---

## Overview

`oxmllib.com` is the official documentation platform and knowledge base for the [`oxml`](https://github.com/sebastienrousseau/oxml) ecosystem—a fast, ergonomic, memory-safe pure Rust XML toolkit built with `#![forbid(unsafe_code)]`.

Built with the anonymous Document theme (`themes/document` in [ssg-themes](https://github.com/sebastienrousseau/ssg-themes.github.io); the site's brand lives in `brand/<locale>.yml`) on the [Static Site Generator (SSG)](https://static-site-generator.com/) engine, `oxmllib.com` enforces rigorous standards:
- **WCAG 2.2 AAA Accessibility**: 7:1 minimum contrast ratios, 44px minimum target sizes, full keyboard navigation, zero client-side JavaScript required for baseline readability.
- **Bilingual Internationalization**: Complete parallel English (`en`) and French (`fr`) manuals.
- **High-Resolution Photography**: Optimized responsive stock photography hosted on [CloudCDN](https://cloudcdn.pro).
- **Agentic AI Discovery**: Automated generation of `llms.txt`, `llms-full.txt`, `mcp.json`, and `ai-plugin.json` for AI coding agents.

---

## Ecosystem Documentation

The website hosts in-depth documentation for all seven crates and tools in the `oxml` ecosystem:

| Section | Topic | Description |
| :--- | :--- | :--- |
| [`/installation/`](https://oxmllib.com/installation/) | **Installation & Quick Start** | Cargo manifest setup, feature flags, and binary installation |
| [`/cli/`](https://oxmllib.com/cli/) | **`oxml-cli`** | XPath queries, XSD validation, well-formedness checks, and document summaries |
| [`/xpath/`](https://oxmllib.com/xpath/) | **XPath 1.0 Engine** | 13 axis steps, predicates, standard functions, and variable binding |
| [`/mcp/`](https://oxmllib.com/mcp/) | **`oxml-mcp`** | Model Context Protocol server enabling LLMs to query XML documents |
| [`/wasm/`](https://oxmllib.com/wasm/) | **`oxml-wasm`** | Browser and Edge runtime WebAssembly bindings with TypeScript types |
| [`/lsp/`](https://oxmllib.com/lsp/) | **`oxml-lsp`** | Language Server Protocol server for editor diagnostics |
| [`/schema/`](https://oxmllib.com/schema/) | **`xmlschema`** | W3C XML Schema (XSD 1.0) structural validator in pure safe Rust |
| [`/architecture/`](https://oxmllib.com/architecture/) | **Architecture** | Generational arena DOM, SWAR chunked scanning, zero unsafe code |
| [`/conformance/`](https://oxmllib.com/conformance/) | **Conformance** | W3C XML recommendation test suite compliance and benchmarks |
| [`/accessibility/`](https://oxmllib.com/accessibility/) | **Accessibility** | WCAG 2.2 AAA audit metrics, contrast checks, and keyboard traversal |

---

## Local Development

### Prerequisites

- [Rust](https://rustup.rs/) (stable toolchain)
- [SSG](https://crates.io/crates/ssg) 0.0.77, pinned in `mise.toml` (`mise install`); CI installs the same release from its checksummed archive

### Build Commands

```bash
# Build the website into public/ and audit it
make build

# Validate schemas, frontmatter, and accessibility gates
make check

# Clean build artifacts
make clean
```

---

## Deployment

The site is served from Cloudflare Workers static assets (`wrangler.jsonc`), deployed by `.github/workflows/deploy-cloudflare.yml`:

- **Pull request:** a Wrangler dry run of both Workers, the quality gate (`make check` and the theme fidelity check), and a preview on `https://oxmllib-preview.team-rousseau-account.workers.dev/` (pull requests from this repository; forks and Dependabot get no secrets). The deploy logs the SHA-256 of every file it uploads.
- **Push to `main`:** production on `https://oxmllib.com/` (Worker `oxmllib`, route `oxmllib.com/*`), and the same build to GitHub Pages, the fallback origin, until the Worker has served the site for one full release.

`worker/notFound.js` answers `/404` with a 404 status. The runbook for the domain is `docs/WEBSITE-RUNBOOK.md`.

---

## License

Licensed under either of:
- Apache License, Version 2.0 ([LICENSE-APACHE](LICENSE-APACHE) or http://www.apache.org/licenses/LICENSE-2.0)
- MIT License ([LICENSE-MIT](LICENSE-MIT) or http://opensource.org/licenses/MIT)

at your option.
