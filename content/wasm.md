---
name: "oxml"
short_name: "OXML"
title: "WebAssembly & Browser Runtime (oxml-wasm) — oxml"
description: "XML parsing and XPath 1.0 queries in browsers and Node.js, through WebAssembly."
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
translation_key: "wasm"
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
headline: "oxml-wasm — WebAssembly XML Engine"
lead: "oxml's parser and XPath 1.0 engine in the browser and Node.js, compiled to WebAssembly from safe Rust."
prev_href: "/mcp/"
prev_label: "MCP Server"
next_href: "/lsp/"
next_label: "Language Server"
toc_1: "Installation"
toc_1_id: "install"
toc_2: "JavaScript Usage"
toc_2_id: "usage"
toc_3: "Memory and Lifetimes"
toc_3_id: "memory"
cur_install: ""
cur_cli: ""
cur_xpath: ""
cur_wasm: " aria-current=\"page\""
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

`oxml-wasm` is not published to npm. Build the package with `wasm-pack` in a clone of [oxml-wasm](https://github.com/sebastienrousseau/oxml-wasm) and install it from the directory that produces:

```bash
wasm-pack build --target web      # or nodejs, or bundler
npm install ./pkg                 # the generated package is named oxml-wasm
```

<h2 id="usage">JavaScript Usage</h2>

Use `oxml-wasm` in Node.js or browser ES modules:

```javascript
import init, { parse } from 'oxml-wasm';

await init();

const xml = `
  <catalog>
    <product sku="A100"><name>Widget</name><price>19.99</price></product>
    <product sku="B200"><name>Gadget</name><price>29.99</price></product>
  </catalog>
`;

const doc = parse(xml);
const names = doc.queryText("//product[price < 25]/name");
console.log(names[0]); // Widget
doc.free();
```

<h2 id="memory">Memory and Lifetimes</h2>

A `Document` holds memory inside the WebAssembly instance, not on the JavaScript heap. The JavaScript garbage collector does not know how large it is and will not run on its account, so call `free()` when you are done with a large document.
