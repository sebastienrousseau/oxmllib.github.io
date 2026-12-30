---
title: "Migrating from Python lxml to oxml — oxml"
description: "Step-by-step migration guide from Python lxml and libxml2 to pure-Rust memory safety, streaming, and XPath 1.0."
keywords: "migrate lxml rust, lxml alternative rust, python xml to rust, oxml vs lxml, zero unsafe xml, libxml2 rust"
date: "2026-10-05"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "migrate-lxml"
eyebrow: "Migration Guide"
headline: "Migrating from Python lxml to oxml"
lead: "Upgrade your XML processing pipelines from Python's C-dependent libxml2 wrapper to pure-Rust memory safety, streaming, and true multi-threaded concurrency."
prev_href: "/security/"
prev_label: "Security"
next_href: "/migrate-roxmltree/"
next_label: "Migrating from roxmltree"
toc_1: "Why Migrate?"
toc_1_id: "why-migrate"
toc_2: "Concept & API Mapping"
toc_2_id: "concept-mapping"
toc_3: "Code Comparisons"
toc_3_id: "code-comparisons"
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
side_14_cur: " aria-current=\"page\""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="why-migrate">Why Migrate?</h2>

Python's `lxml` has powered XML processing for two decades by wrapping the C libraries `libxml2` and `libxslt`. However, production engineering demands have evolved:

1. **Memory Safety:** `libxml2` has suffered numerous CVEs (buffer overflows, use-after-free, memory leaks). `oxml` enforces `#![forbid(unsafe_code)]` with 100% pure, safe Rust, which rules out that class of bug; resource exhaustion is bounded by `Limits` instead, and the advisories fixed so far are on the [security page](/security/#advisories).
2. **True Multi-Threading:** `lxml` is constrained by Python's Global Interpreter Lock (GIL). `oxml` structures (`Document`, `XPath`) implement `Send` and `Sync`, allowing multi-threaded parsing across CPU cores with Rayon or Tokio.
3. **Painless Cross-Compilation:** No C compiler toolchains, system package dependencies (`libxml2-dev`), or wheels mismatches across macOS, Linux (glibc/musl), and Windows.
4. **Edge & WebAssembly:** `oxml` compiles directly to WebAssembly (`oxml-wasm`), enabling identical XML processing in browsers and Cloudflare Workers.

<h2 id="concept-mapping">Concept & API Mapping</h2>

| Python `lxml.etree` | Rust `oxml` Ecosystem | Key Advantage |
| :--- | :--- | :--- |
| `etree.fromstring(xml)` | `oxml::parse(xml)` | Fast generational arena allocation |
| `etree.parse(file)` | `oxml::stream::Reader::from_reader(f)` | Memory bounded by the largest construct (34,722 bytes measured on a 1.9 MB document) |
| `tree.xpath("//book/text()")` | `XPath::compile("//book/text()")?.evaluate(&doc)` | Complete W3C XPath 1.0 with $O(1)$ integer fast-path |
| `XPath(expr)(tree)` | `oxml::XPath::compile(expr)?` | Precompiled expression reuse across threads |
| `etree.iterparse(...)` | `reader.next_borrowed()` | Text borrowed from the reader's buffer where it appears verbatim |
| `etree.tostring(el)` | `doc.to_xml_with(SerialiseOptions { .. })` | Indentation, minification, and empty element style control |
| `etree.XMLSchema(xsd).validate(doc)` | `xmlschema::validate(&doc, &schema)` | Pure-Rust XSD validator with 96.1% W3C conformance |
| Custom LLM agent scripts | `oxml-mcp` | 5 native MCP tools for Claude, Cursor, and AI agents |

<h2 id="code-comparisons">Code Comparisons</h2>

### 1. Document Parsing & XPath Queries

In Python with `lxml`:

```python
from lxml import etree

xml = """<catalog>
    <book id="bk101"><title>Dune</title><price>19.95</price></book>
    <book id="bk102"><title>Foundation</title><price>15.95</price></book>
</catalog>"""

root = etree.fromstring(xml.encode("utf-8"))
titles = root.xpath("//book[price > 18]/title/text()")
print(titles)  # ['Dune']
```

In Rust with `oxml`:

```rust
use oxml::{parse, XPath};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let xml = r#"<catalog>
        <book id="bk101"><title>Dune</title><price>19.95</price></book>
        <book id="bk102"><title>Foundation</title><price>15.95</price></book>
    </catalog>"#;

    let doc = parse(xml)?;
    let xpath = XPath::compile("//book[price > 18]/title/text()")?;
    let titles = xpath.evaluate(&doc);
    assert_eq!(titles.to_str(&doc), "Dune");
    Ok(())
}
```

### 2. High-Performance Streaming

In Python, `iterparse` requires careful manual node clearing (`elem.clear()`) to avoid unbounded memory expansion:

```python
for event, elem in etree.iterparse(file_obj, tag="item"):
    process(elem)
    elem.clear()  # Required to free C memory
```

In Rust with `oxml`, no tree is built, so there is nothing to clear; memory is bounded by the largest single construct (and, from 0.0.22, by a name table emptied past 4,096 entries):

```rust
use oxml::stream::{BorrowedEvent, Reader};
use std::{fs::File, io::BufReader};

let file = BufReader::new(File::open("feed.xml")?);
let mut reader = Reader::from_reader(file)?;
while let Some(event) = reader.next_borrowed()? {
    if let BorrowedEvent::StartElement { name, .. } = event {
        if name.local == "item" {
            // No tree is built, so there is nothing to clear.
        }
    }
}
```

### 3. XML Schema (XSD) Validation

In Python with `lxml`:

```python
schema = etree.XMLSchema(etree.parse("schema.xsd"))
doc = etree.parse("document.xml")
is_valid = schema.validate(doc)
if not is_valid:
    print(schema.error_log)
```

In Rust with `xmlschema`:

```rust
use xmlschema::{parse_schema, validate};

let schema = parse_schema(&std::fs::read_to_string("schema.xsd")?)?;
let doc = oxml::parse(&std::fs::read_to_string("document.xml")?)?;
let report = validate(&doc, &schema);

if report.is_valid() {
    println!("Document is strictly valid!");
} else {
    for violation in &report.violations {
        eprintln!("{violation}");
    }
}
```
