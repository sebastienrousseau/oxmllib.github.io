---
name: "oxml"
short_name: "OXML"
title: "Command Line Interface (oxml-cli) — oxml"
description: "Query, validate, check, and summarise XML directly from the terminal or shell scripts."
keywords: "rust xml parser, xpath 1.0, oxml, zero unsafe code, xml schema, webassembly xml, mcp xml"
author: "Sebastien Rousseau"
date: "2026-10-04"
layout: "doc"
language: "en"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "cli"
locale_path: "/"
base_path: "/"
en_current: " aria-current=\"true\""
fr_current: ""
slug_install: "installation"
slug_cli: "cli"
slug_xpath: "xpath"
slug_wasm: "wasm"
slug_mcp: "mcp"
slug_lsp: "lsp"
slug_schema: "schema"
slug_arch: "architecture"
slug_conformance: "conformance"
slug_a11y: "accessibility"
label_skip: "Skip to main content"
label_menu: "Menu"
label_nav: "Main"
label_langs: "Language"
label_theme: "Theme"
label_theme_system: "System"
label_theme_light: "Light"
label_theme_dark: "Dark"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_made_with: "Made with SSG"
label_docs_nav: "Documentation sections"
label_crumbs: "Breadcrumb"
label_pager: "Page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
nav_home: "Home"
nav_install: "Installation"
nav_cli: "CLI Tool"
nav_xpath: "XPath 1.0"
nav_wasm: "WebAssembly"
nav_mcp: "MCP Server"
nav_lsp: "Language Server"
nav_schema: "XML Schema"
nav_arch: "Architecture"
nav_conformance: "Conformance"
nav_a11y: "Accessibility"
nav_migrate_lxml: "Migrating from lxml"
nav_migrate_roxmltree: "Migrating from roxmltree"
nav_cookbook: "Cookbook"
nav_playground: "Playground"
nav_compare: "Compare Libraries"
nav_benchmarks: "Benchmarks"
nav_security: "Security"
footer_note: "A pure Rust XML toolkit with zero unsafe code, published under MIT or Apache-2.0."
copyright: "© 2026 Sebastien Rousseau. Licensed under MIT or Apache-2.0."
eyebrow: "Documentation"
headline: "oxml-cli — Command Line XML Tool"
lead: "Run XPath queries, validate documents, and process XML streams in your shell and CI pipelines."
prev_href: "/installation/"
prev_label: "Installation"
next_href: "/xpath/"
next_label: "XPath 1.0"
toc_1: "Installation"
toc_1_id: "install"
toc_2: "XPath Querying"
toc_2_id: "querying"
toc_3: "Piping & CI"
toc_3_id: "piping"
cur_install: ""
cur_cli: " aria-current=\"page\""
cur_xpath: ""
cur_wasm: ""
cur_mcp: ""
cur_lsp: ""
cur_schema: ""
cur_arch: ""
cur_conformance: ""
cur_a11y: ""
cur_migrate_lxml: ""
cur_migrate_roxmltree: ""
cur_cookbook: ""
cur_playground: ""
cur_compare: ""
cur_benchmarks: ""
cur_security: ""
form_origin: "https://oxmllib.com"
screenshot_alt: "The oxml documentation website showing navigation, code examples, and architecture guides."
---

<h2 id="install">Installation</h2>

Install `oxml-cli` with Cargo:

```bash
cargo install oxml-cli --version 0.0.18 --locked
```

Verify the installation:

```bash
oxml --version
```

<h2 id="querying">XPath Querying</h2>

Execute XPath 1.0 expressions directly against XML files:

```bash
# Extract book titles from a catalog
oxml query '//book[@available="true"]/title' catalog.xml

# Count elements matching a pattern
oxml query --count '//item' feed.xml

# Print the text of each match rather than a summary
oxml query -t '//record' data.xml
```

<h2 id="piping">Piping & CI</h2>

Validate well-formedness and pipe data through standard Unix streams:

```bash
# Check document well-formedness
oxml check document.xml

# Stream remote feeds directly into XPath filters
curl -s https://example.com/rss.xml | oxml query '//item[1]/title'
```
