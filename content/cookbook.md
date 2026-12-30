---
title: "Production XML Cookbook — Recipes & Patterns"
description: "Recipes for XML processing: streaming large documents, Billion Laughs mitigation, and namespace resolution."
keywords: "rust xml cookbook, xml streaming recipe, billion laughs rust, xpath namespace recipe, oxml patterns"
date: "2026-10-05"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "cookbook"
eyebrow: "Production Patterns"
headline: "Production XML Cookbook"
lead: "Field-tested architectural patterns for high-throughput streaming, memory bounding, and security shielding."
prev_href: "/migrate-roxmltree/"
prev_label: "Migrating from roxmltree"
next_href: "/playground/"
next_label: "Playground"
toc_1: "Streaming Large Documents"
toc_1_id: "streaming"
toc_2: "Denial of Service Shielding"
toc_2_id: "security"
toc_3: "Complex Namespace Traversal"
toc_3_id: "namespaces"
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
side_15_cur: ""
side_16_cur: " aria-current=\"page\""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="streaming">Streaming Large Documents</h2>

When processing multi-gigabyte XML data sets (such as Wikipedia XML dumps, OpenStreetMap feeds, or financial transaction logs), building an in-memory tree costs memory in proportion to the document.

`oxml` provides `Reader::from_reader`, which reads a `std::io::BufRead` a buffer at a time and holds only the construct being read, and `next_borrowed()`, which yields events whose text and attribute values borrow from that buffer where the input holds them verbatim. Names are resolved and owned. Reading is not faster than parsing; it trades time for memory.

### Pattern: Counting Records in a Stream

```rust
use oxml::stream::{BorrowedEvent, Reader};
use std::fs::File;
use std::io::BufReader;

fn process_large_dump(path: &str) -> Result<usize, Box<dyn std::error::Error>> {
    let file = BufReader::with_capacity(64 * 1024, File::open(path)?);
    let mut reader = Reader::from_reader(file)?;
    let mut total_records = 0;
    let mut in_record = false;

    while let Some(event) = reader.next_borrowed()? {
        match event {
            BorrowedEvent::StartElement { name, .. } if name.local == "record" => {
                in_record = true;
                total_records += 1;
            }
            BorrowedEvent::Text(content) if in_record => {
                // `content` borrows from the reader's buffer unless an
                // entity or a CDATA section rewrote it.
                if content.contains("CRITICAL_ALERT") {
                    println!("Matched alert in record #{total_records}");
                }
            }
            BorrowedEvent::EndElement { name, .. } if name.local == "record" => {
                in_record = false;
            }
            _ => {}
        }
    }

    Ok(total_records)
}
```

<h2 id="security">Denial of Service Shielding</h2>

XML entity expansion attacks ("Billion Laughs" and quadratic blowup) nest DTD entities so that a few hundred bytes of input expand until the host runs out of memory.

### Billion Laughs Mitigation

`oxml` defends against entity expansion denial-of-service by design:

1. **Entity expansion budget:** expansion is bounded per document (`Limits::max_entity_expansion`) and in nesting (`Limits::max_entity_depth`); exceeding either fails with `ErrorKind::EntityLimitExceeded`.
2. **Depth cap:** element nesting is bounded (`Limits::max_depth`, 256 by default), so a deep document cannot overflow the stack.

```rust
use oxml::{parse, ErrorKind};

// Attack payload: "Billion Laughs", nine levels of tenfold entity expansion
let attack_xml = r#"<?xml version="1.0"?>
<!DOCTYPE lolz [
 <!ENTITY lol "lol">
 <!ENTITY lol2 "&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;">
 <!ENTITY lol3 "&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;">
 <!ENTITY lol4 "&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;">
 <!ENTITY lol5 "&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;">
 <!ENTITY lol6 "&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;">
 <!ENTITY lol7 "&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;">
 <!ENTITY lol8 "&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;">
 <!ENTITY lol9 "&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;">
]>
<root>&lol9;</root>"#;

// The expansion budget in `Limits` stops it with an error, not a crash.
let err = parse(attack_xml).unwrap_err();
assert_eq!(err.kind, ErrorKind::EntityLimitExceeded);
```

<h2 id="namespaces">Complex Namespace Traversal</h2>

In XML 1.0, elements without a prefix in a namespaced document belong to the default namespace (`xmlns="http://example.com/ns"`). According to the W3C XPath 1.0 specification, unprefixed names in an XPath expression **only** match elements in no namespace.

### The Problem in Legacy Code

In `lxml` or standard tools, querying a document with a default namespace using `//entry` returns 0 results, confusing developers:

```xml
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry><title>Hello</title></entry>
</feed>
```

### The oxml Solution

Bind an explicit prefix to the namespace URI. Both `oxml-cli` and the Rust API bind prefixes explicitly so that expressions remain stable regardless of document prefix aliases:

#### CLI Approach:
```bash
oxml query -n atom=http://www.w3.org/2005/Atom \
  -t '//atom:entry/atom:title' feed.xml
```

#### Rust API Approach:
```rust
use oxml::{parse, XPath};

let xml = r#"<feed xmlns="http://www.w3.org/2005/Atom"><title>Release</title></feed>"#;
let doc = parse(xml)?;

let atom = [("atom", "http://www.w3.org/2005/Atom")];
let title = XPath::compile_with_namespaces("//atom:title", &atom)?;
assert_eq!(title.evaluate(&doc).to_str(&doc), "Release");

// Unprefixed, `title` matches only elements in no namespace:
assert_eq!(XPath::compile("count(//title)")?.evaluate(&doc).to_number(&doc), 0.0);
```

## W3C XML Schema (XSD) Validation Pipeline

Validate documents against complex enterprise XSD definitions in automated pipelines:

```rust
use xmlschema::{parse_schema, validate};

let schema = parse_schema(&std::fs::read_to_string("schema.xsd")?)?;
let doc = oxml::parse(&std::fs::read_to_string("incoming.xml")?)?;

let report = validate(&doc, &schema);
if report.is_valid() {
    println!("Document conforms to the schema.");
} else {
    for violation in &report.violations {
        eprintln!("Validation failure at {}: {}", violation.path, violation.message);
    }
}
```
