---
title: "Migrating from roxmltree to oxml — oxml"
description: "How to upgrade from read-only roxmltree parsing to oxml: full XPath 1.0, mutable generational arena DOM, and W3C XML Schema validation."
keywords: "migrate roxmltree oxml, roxmltree alternative rust, mutable xml rust, xpath rust, pure safe rust xml"
date: "2026-10-05"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "migrate-roxmltree"
eyebrow: "Migration Guide"
headline: "Migrating from roxmltree to oxml"
lead: "Retain 100% safe Rust while unlocking full XPath 1.0, mutable DOM operations, XSD validation, and unified tooling."
prev_href: "/migrate-lxml/"
prev_label: "Migrating from lxml"
next_href: "/accessibility/"
next_label: "Accessibility"
toc_1: "Why Upgrade?"
toc_1_id: "why-upgrade"
toc_2: "Feature Comparison"
toc_2_id: "feature-comparison"
toc_3: "Code Migration"
toc_3_id: "code-migration"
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
favicon: "https://cloudcdn.pro/oxml/v1/favicon-0.0.22.ico"
logo: "https://cloudcdn.pro/oxml/v1/logos/oxml-0.0.22.svg"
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
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/oxml"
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
side_7_label: "JSON"
side_7_url: "/json/"
side_8_label: "XML Schema"
side_8_url: "/schema/"
side_9_label: "Architecture"
side_9_url: "/architecture/"
side_10_label: "Compare Libraries"
side_10_url: "/compare/"
side_11_label: "Benchmarks"
side_11_url: "/benchmarks/"
side_12_label: "Conformance"
side_12_url: "/conformance/"
side_13_label: "Security"
side_13_url: "/security/"
side_14_label: "Migrating from lxml"
side_14_url: "/migrate-lxml/"
side_15_label: "Migrating from roxmltree"
side_15_url: "/migrate-roxmltree/"
side_16_label: "Cookbook"
side_16_url: "/cookbook/"
side_17_label: "Playground"
side_17_url: "/playground/"
side_18_label: "Accessibility"
side_18_url: "/accessibility/"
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
side_7_cur: ""
side_8_cur: ""
side_9_cur: ""
side_10_cur: ""
side_11_cur: ""
side_12_cur: ""
side_13_cur: ""
side_14_cur: ""
side_15_cur: " aria-current=\"page\""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="why-upgrade">Why Upgrade?</h2>

`roxmltree` is a widely respected read-only XML parser in the Rust community known for its strict `#![forbid(unsafe_code)]` enforcement. However, many projects eventually hit structural limitations:

1. **Read-Only Wall:** `roxmltree` cannot modify nodes, insert children, update attributes, or serialize XML. `oxml` provides a mutable generational arena DOM.
2. **Missing XPath 1.0:** `roxmltree` requires manual recursive tree-walking functions. `oxml` includes a complete, compliant XPath 1.0 engine with standard functions and $O(1)$ integer predicate optimization.
3. **No Schema Validation:** `roxmltree` only verifies XML well-formedness. The `oxml` ecosystem includes `xmlschema` with 96.1% W3C XSD conformance.
4. **Beyond a Library:** `oxml` ships a CLI binary (`oxml-cli`), WebAssembly bindings (`oxml-wasm`), Language Server (`oxml-lsp`), and AI Model Context Protocol server (`oxml-mcp`).

<h2 id="feature-comparison">Feature Comparison</h2>

| Capability | `roxmltree` | `oxml` Toolkit | Advantage |
| :--- | :---: | :---: | :--- |
| **Safety (`#![forbid(unsafe_code)]`)** | Yes | Yes | Identical guarantee: zero unsafe blocks |
| **DOM Tree Mutation** | No (Read-only) | Yes | Generational slot recycling arena |
| **XML Serialization & Formatting** | No | Yes | Indentation and empty-element controls |
| **XPath 1.0 Engine** | No | Yes | 13 navigational axes + standard functions |
| **W3C XML Schema (XSD)** | No | Yes | 96.1% conformance over 35,963 decided tests |
| **Streaming (no tree)** | No | Yes | `Reader::next_borrowed()` events, text borrowed where verbatim |
| **CLI & Shell Integration** | No | Yes | `oxml-cli` pipe processing |
| **AI / MCP Tools** | No | Yes | 5 native tools for Claude & Cursor |

<h2 id="code-migration">Code Migration</h2>

### 1. Document Parsing & Node Access

In `roxmltree`:

```rust
use roxmltree::Document;

let text = "<library><book id='b1'>Dune</book></library>";
let doc = Document::parse(text)?;

// Manual traversal required to find elements
for node in doc.descendants() {
    if node.tag_name().name() == "book" {
        assert_eq!(node.attribute("id"), Some("b1"));
        assert_eq!(node.text(), Some("Dune"));
    }
}
```

In `oxml`:

```rust
use oxml::{parse, XPath};

let text = "<library><book id='b1'>Dune</book></library>";
let doc = parse(text)?;

// Direct traversal or high-level XPath query
let root = doc.root_element().unwrap();
let book = doc.children(root)[0];

assert_eq!(doc.attribute(book, "id"), Some("b1"));
assert_eq!(doc.text(book), "Dune");

// Or with XPath 1.0:
let titles = XPath::compile("//book[@id='b1']/text()")?;
assert_eq!(titles.evaluate(&doc).to_str(&doc), "Dune");
```

### 2. Modifying Nodes and Serializing (Impossible in roxmltree)

`roxmltree` cannot mutate document trees. In `oxml`:

```rust
use oxml::parse;

let mut doc = parse("<library/>")?;
let root = doc.root_element().unwrap();

// Create and append a new book element
let book = doc.append_element(root, None, "book")?;
doc.set_attribute(book, None, "id", "b2")?;

// Add text content
doc.append_text(book, "Neuromancer")?;

// Serialise
let output = doc.to_xml();
assert_eq!(output, r#"<library><book id="b2">Neuromancer</book></library>"#);
```

### 3. Streaming Without a Tree

`roxmltree` always builds a tree. In `oxml`, `Reader::next_borrowed()` yields `BorrowedEvent<'a>` items without building one; text and attribute values borrow from the input where it holds them verbatim:

```rust
use oxml::stream::{BorrowedEvent, Reader};

let mut reader = Reader::new("<items><item id='1'>Data</item></items>")?;
while let Some(event) = reader.next_borrowed()? {
    if let BorrowedEvent::StartElement { name, .. } = event {
        println!("Element: {}", name.local);
    }
}
```
