---
name: "oxml"
short_name: "OXML"
title: "Production XML Cookbook — Recipes & Patterns"
description: "Recipes for XML processing: streaming large documents, Billion Laughs mitigation, and namespace resolution."
keywords: "rust xml cookbook, xml streaming recipe, billion laughs rust, xpath namespace recipe, oxml patterns"
author: "Sebastien Rousseau"
date: "2026-10-05"
layout: "doc"
language: "en"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "cookbook"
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
cur_install: ""
cur_cli: ""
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
cur_cookbook: " aria-current=\"page\""
cur_playground: ""
cur_compare: ""
cur_benchmarks: ""
cur_security: ""
form_origin: "https://oxmllib.com"
screenshot_alt: "The oxml production cookbook showing safe Rust patterns and architecture recipes."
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

// Attack payload: "Billion Laughs", ten levels of tenfold entity expansion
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
