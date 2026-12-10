---
title: "XML Schema Validation (xmlschema) — oxml"
description: "W3C XML Schema (XSD) 1.0 validation library with zero unsafe code; substitution groups and xs:redefine are not supported yet."
keywords: "rust xml parser, xpath 1.0, oxml, zero unsafe code, xml schema, webassembly xml, mcp xml"
date: "2026-10-04"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "schema"
eyebrow: "Documentation"
headline: "xmlschema — XSD 1.0 Validator"
lead: "Rigorous W3C XML Schema validation engine built for enterprise compliance and high assurance pipelines."
prev_href: "/lsp/"
prev_label: "Language Server"
next_href: "/architecture/"
next_label: "Architecture"
toc_1: "Installation"
toc_1_id: "install"
toc_2: "Validation Example"
toc_2_id: "example"
toc_3: "Supported Types"
toc_3_id: "types"
name: "oxml"
short_name: "OXML"
author: "Sebastien Rousseau"
lang_code: "EN"
lang_change: "Change language"
locale_path: "/"
base_path: "/"
copyright_year: "2026"
img_origin: "https://cloudcdn.pro"
form_origin: "https://oxmllib.com"
favicon: "https://cloudcdn.pro/oxml/v1/favicon.ico"
logo: "https://cloudcdn.pro/oxml/v1/logos/oxml.svg"
og_image: "https://cloudcdn.pro/oxml/v1/og/home.png"
og_image_width: "1500"
og_image_height: "1000"
og_image_local: ""
og_image_alt: "oxml — Memory-Safe XML Toolkit for Rust and WebAssembly"
org_type: "Person"
org_name: "Sebastien Rousseau"
org_url: "https://sebastienrousseau.com/"
org_same_as_1: "https://github.com/sebastienrousseau"
org_same_as_2: "https://crates.io/users/sebastienrousseau"
software_name: "oxml"
software_description: "Pure Rust XML toolkit with zero unsafe code: parsing, mutable arena DOM, XPath 1.0, XSD 1.0 validation, CLI, WebAssembly, and MCP server."
software_language: "Rust"
software_platforms: "Linux, macOS, Windows, WebAssembly"
software_repo: "https://github.com/sebastienrousseau/oxml"
software_licence_url: "https://opensource.org/licenses/MIT"
software_version: "0.0.22"
app_name: "oxml-cli"
app_path: "cli/"
app_os: "Linux, macOS, Windows"
lang_1_label: "English"
lang_1_code: "en"
lang_1_url: "/?lang=en"
lang_1_current: " aria-current=\"true\""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/?lang=fr"
lang_2_current: ""
lang_3_label: ""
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
label_docs_nav: "Documentation sections"
label_crumbs: "Breadcrumb"
label_pager: "Page"
label_prev: "Previous"
label_next: "Next"
label_toc: "On this page"
label_copy_md: "Copy Markdown"
label_copy_md_title: "Copy this page as Markdown for AI agents"
label_copied: "Copied!"
label_llms_title: "Curated documentation index for AI agents"
llms_url: "/llms.txt"
nav_home: "Home"
nav_1_label: "Installation"
nav_1_url: "/installation/"
nav_2_label: "Playground"
nav_2_url: "/playground/"
nav_3_label: "Compare Libraries"
nav_3_url: "/compare/"
nav_4_label: "Benchmarks"
nav_4_url: "/benchmarks/"
side_1_label: "Installation"
side_1_url: "/installation/"
side_2_label: "CLI Tool"
side_2_url: "/cli/"
side_3_label: "XPath 1.0"
side_3_url: "/xpath/"
side_4_label: "WebAssembly"
side_4_url: "/wasm/"
side_5_label: "MCP Server"
side_5_url: "/mcp/"
side_6_label: "Language Server"
side_6_url: "/lsp/"
side_7_label: "XML Schema"
side_7_url: "/schema/"
side_8_label: "Architecture"
side_8_url: "/architecture/"
side_9_label: "Compare Libraries"
side_9_url: "/compare/"
side_10_label: "Benchmarks"
side_10_url: "/benchmarks/"
side_11_label: "Conformance"
side_11_url: "/conformance/"
side_12_label: "Security"
side_12_url: "/security/"
side_13_label: "Migrating from lxml"
side_13_url: "/migrate-lxml/"
side_14_label: "Migrating from roxmltree"
side_14_url: "/migrate-roxmltree/"
side_15_label: "Cookbook"
side_15_url: "/cookbook/"
side_16_label: "Playground"
side_16_url: "/playground/"
side_17_label: "Accessibility"
side_17_url: "/accessibility/"
foot_1_label: "CLI Tool"
foot_1_url: "/cli/"
foot_2_label: "XPath 1.0"
foot_2_url: "/xpath/"
foot_3_label: "XML Schema"
foot_3_url: "/schema/"
foot_4_label: "WebAssembly"
foot_4_url: "/wasm/"
foot_5_label: "MCP Server"
foot_5_url: "/mcp/"
foot_6_label: "Language Server"
foot_6_url: "/lsp/"
foot_7_label: "Cookbook"
foot_7_url: "/cookbook/"
foot_8_label: "Architecture"
foot_8_url: "/architecture/"
foot_9_label: "Conformance"
foot_9_url: "/conformance/"
foot_10_label: "Migrating from lxml"
foot_10_url: "/migrate-lxml/"
foot_11_label: "Migrating from roxmltree"
foot_11_url: "/migrate-roxmltree/"
foot_12_label: "Security"
foot_12_url: "/security/"
foot_13_label: "Accessibility"
foot_13_url: "/accessibility/"
footer_note: "A pure Rust XML toolkit with zero unsafe code, published under MIT or Apache-2.0."
side_1_cur: ""
side_2_cur: ""
side_3_cur: ""
side_4_cur: ""
side_5_cur: ""
side_6_cur: ""
side_7_cur: " aria-current=\"page\""
side_8_cur: ""
side_9_cur: ""
side_10_cur: ""
side_11_cur: ""
side_12_cur: ""
side_13_cur: ""
side_14_cur: ""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
---

<h2 id="install">Installation</h2>

Add `xmlschema` to your dependencies:

```toml
[dependencies]
xmlschema = "0.0.22"
```

<h2 id="example">Validation Example</h2>

Validate XML documents against standard XSD schemas:

```rust
use xmlschema::{parse_schema, validate};

let xsd = std::fs::read_to_string("schema.xsd")?;
let schema = parse_schema(&xsd)?;

let xml = std::fs::read_to_string("document.xml")?;
let doc = oxml::parse(&xml)?;
let report = validate(&doc, &schema);

if report.is_valid() {
    println!("Document is strictly valid!");
} else {
    for violation in &report.violations {
        eprintln!("Validation error: {violation}");
    }
}
```

<h2 id="types">Supported Types & Facets</h2>

- **Simple types:** string, integer, decimal, boolean, dateTime, date, anyURI, hexBinary, base64Binary
- **Complex types:** sequences, choices, all groups, attribute declarations
- **Restriction facets:** minInclusive, maxInclusive, minExclusive, maxExclusive, length, minLength, maxLength, pattern (regex engine), enumeration
- **Value-space comparisons:** enumerations compare in the datatype value space (e.g. `true` and `1`, numeric formatting, case-insensitive `hexBinary`)
- **Binary length validation:** octet-based length validation for `xs:hexBinary` and `xs:base64Binary`
- **W3C Conformance:** **96.1% pass rate** over 35,963 decided tests (34,564 pass, 0 panics) across the 39,420-test W3C XSD test suite.
