---
title: "Zero-Unsafe Architecture — oxml"
description: "Under the hood: how oxml delivers memory safety, generational arena recycling, and SWAR streaming throughput."
keywords: "rust xml parser, xpath 1.0, oxml, zero unsafe code, xml schema, webassembly xml, mcp xml"
date: "2026-10-04"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "architecture"
eyebrow: "Documentation"
headline: "Zero-Unsafe Architecture"
lead: "Designed for maximum memory safety and performance: `#![forbid(unsafe_code)]`, arena allocation, and SWAR scanning."
prev_href: "/schema/"
prev_label: "XML Schema"
next_href: "/compare/"
next_label: "Compare Libraries"
toc_1: "Zero Unsafe Rule"
toc_1_id: "zero-unsafe"
toc_2: "Arena Allocation"
toc_2_id: "arena"
toc_3: "SWAR Acceleration"
toc_3_id: "swar"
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
side_9_cur: " aria-current=\"page\""
side_10_cur: ""
side_11_cur: ""
side_12_cur: ""
side_13_cur: ""
side_14_cur: ""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="zero-unsafe">Zero Unsafe Rule</h2>

`oxml` strictly enforces `#![forbid(unsafe_code)]` at crate root across all crates in the workspace. There are zero exceptions:

- No raw pointer arithmetic
- No unverified memory transmutes
- No unchecked slice access

Every boundary check is verified at compile-time or hardware-accelerated without compromising memory safety.

<h2 id="arena">Arena Allocation</h2>

`oxml::Document` backs its DOM with a generational slot-recycling node arena:

- **O(1) Node Lookup:** Nodes are addressed via lightweight, copyable `NodeId` tokens.
- **Generational Recycling:** Deleted nodes increment their slot generation counter. Accessing a stale `NodeId` safely fails rather than pointing to dangling or reallocated memory.
- **Cache Locality:** Nodes are stored in contiguous vectors, maximizing CPU L1/L2 cache hit rates.

<h2 id="swar">SWAR Acceleration</h2>

Safe delimiter scanning uses SIMD Within A Register (SWAR) across 8-byte chunks to scan character data and attribute values, more than doubling streaming event throughput in the crate's own benchmark, without unsafe intrinsics.

## Ecosystem Architecture

The `oxml` ecosystem is cleanly separated into specialized, decoupled crates that share the zero-unsafe core:

<figure class="diagram-card">
  <svg viewBox="0 0 800 400" width="800" height="400" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="arch-diag1-title arch-diag1-desc">
    <title id="arch-diag1-title">oxml Ecosystem Architecture Diagram</title>
    <desc id="arch-diag1-desc">Diagram showing the core oxml engine (Parser, DOM, XPath 1.0) branching out into five runtime integrations and tooling crates: oxml-cli, oxml-wasm, oxml-mcp, oxml-lsp, and xmlschema; oxml-json, a dependency-free JSON value and parser, supports oxml-lsp.</desc>
    <defs>
      <marker id="arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ink-soft)" />
      </marker>
    </defs>
    <!-- Background Frame for Toolchain -->
    <rect x="20" y="160" width="760" height="220" rx="12" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="40" y="188" font-family="var(--sans)" font-size="12" font-weight="700" letter-spacing="0.06em" fill="var(--ink-muted)">RUNTIME INTEGRATIONS &amp; TOOLING</text>
    <!-- Core Engine Box -->
    <rect x="250" y="24" width="300" height="84" rx="10" fill="var(--surface)" stroke="var(--accent)" stroke-width="2" />
    <text x="400" y="50" font-family="var(--sans)" font-size="11" font-weight="700" letter-spacing="0.08em" fill="var(--accent)" text-anchor="middle">CORE ENGINE</text>
    <text x="400" y="74" font-family="var(--mono)" font-size="18" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml</text>
    <text x="400" y="94" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Parser · Generational DOM · XPath 1.0</text>
    <!-- Trunk Line & Distributor -->
    <line x1="400" y1="108" x2="400" y2="135" stroke="var(--ink-soft)" stroke-width="2" />
    <line x1="150" y1="135" x2="650" y2="135" stroke="var(--ink-soft)" stroke-width="2" />
    <!-- Drops to Row 1 -->
    <line x1="150" y1="135" x2="150" y2="204" stroke="var(--ink-soft)" stroke-width="2" marker-end="url(#arrow)" />
    <line x1="400" y1="135" x2="400" y2="204" stroke="var(--ink-soft)" stroke-width="2" marker-end="url(#arrow)" />
    <line x1="650" y1="135" x2="650" y2="204" stroke="var(--ink-soft)" stroke-width="2" marker-end="url(#arrow)" />
    <!-- Drop lines to Row 2 -->
    <line x1="150" y1="265" x2="150" y2="294" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="3 3" marker-end="url(#arrow)" />
    <line x1="400" y1="265" x2="400" y2="294" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="3 3" marker-end="url(#arrow)" />
    <line x1="650" y1="265" x2="650" y2="294" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="3 3" marker-end="url(#arrow)" />
    <!-- Row 1 Cards -->
    <rect x="40" y="205" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="150" y="228" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-cli</text>
    <text x="150" y="248" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Terminal &amp; CI/CD</text>
    <rect x="290" y="205" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="400" y="228" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-wasm</text>
    <text x="400" y="248" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Browser WebAssembly</text>
    <rect x="540" y="205" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="650" y="228" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-mcp</text>
    <text x="650" y="248" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">AI Agent JSON-RPC</text>
    <!-- Row 2 Cards -->
    <rect x="40" y="295" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="150" y="318" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-lsp</text>
    <text x="150" y="338" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">IDE Language Server</text>
    <rect x="290" y="295" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="400" y="318" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-json</text>
    <text x="400" y="338" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">JSON-RPC value &amp; parser</text>
    <rect x="540" y="295" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="650" y="318" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">xmlschema</text>
    <text x="650" y="338" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">W3C XSD Conformance</text>
  </svg>
  <figcaption class="diagram-caption">Figure 1: Modular crate architecture sharing the zero-unsafe core engine.</figcaption>
  <details class="diagram-details"><summary>View Mermaid source</summary><pre class="highlight language-mermaid"><code class="language-mermaid">graph TD
  subgraph Core["Core Engine"]
    OXML["oxml&lt;br/&gt;(Parser, DOM, XPath 1.0)"]
  end
  subgraph Toolchain["Runtime Integrations &amp; Tooling"]
    CLI["oxml-cli&lt;br/&gt;(Terminal &amp; CI/CD)"]
    WASM["oxml-wasm&lt;br/&gt;(Browser WebAssembly)"]
    MCP["oxml-mcp&lt;br/&gt;(AI Agent JSON-RPC)"]
    LSP["oxml-lsp&lt;br/&gt;(IDE Language Server)"]
    JSON["oxml-json&lt;br/&gt;(JSON-RPC value &amp; parser)"]
    XSD["xmlschema&lt;br/&gt;(W3C XSD Conformance)"]
  end
  OXML --&gt; CLI
  OXML --&gt; WASM
  OXML --&gt; MCP
  OXML --&gt; LSP
  JSON --&gt; LSP
  OXML --&gt; XSD</code></pre></details>
</figure>

## Streaming with Borrowed Events

For pipelines where memory matters more than speed. Reading events is not faster than parsing a tree; it trades time for memory:

- `Reader::from_reader` reads a `std::io::BufRead` a buffer at a time and holds only the construct being read plus what is still open around it, so a document larger than memory is readable. Memory is bounded by the largest single construct, which `Limits::max_construct_bytes` caps; from 0.0.22 the reader also empties its name table and entity cache between events past 4,096 entries, so documents with many distinct names stay bounded too (GHSA-jxm2-mmgm-ggm5).
- `Reader::next_borrowed()` yields `BorrowedEvent<'a>` items whose text, attribute values, comments and processing instructions borrow from the reader's buffer where the input holds them verbatim. An expanded entity or a merged `CDATA` section is owned, and names are always owned, because they are resolved against the namespaces in scope.
- Measured on a 185 KB and a 1,929 KB document, the reader held 34,722 bytes for both.

<figure class="diagram-card">
  <svg viewBox="0 0 800 370" width="800" height="370" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="arch-diag2-title arch-diag2-desc">
    <title id="arch-diag2-title">Streaming with Borrowed Events Sequence Diagram</title>
    <desc id="arch-diag2-desc">Sequence diagram of streaming: a byte source fills the reader buffer, which holds only the construct being read; a BorrowedEvent borrows text that appears verbatim; the application inspects it; dropping the event lets the reader move to the next construct.</desc>
    <defs>
      <marker id="seq-arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)" />
      </marker>
      <marker id="ret-arrow" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ink-muted)" />
      </marker>
    </defs>
    <!-- Lifelines -->
    <line x1="110" y1="70" x2="110" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <line x1="300" y1="70" x2="300" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <line x1="500" y1="70" x2="500" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <line x1="690" y1="70" x2="690" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <!-- Participant Boxes -->
    <rect x="25" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="110" y="42" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Input Stream</text>
    <text x="110" y="58" font-family="var(--mono)" font-size="11" fill="var(--ink-muted)" text-anchor="middle">Any BufRead source</text>
    <rect x="215" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--accent)" stroke-width="1.5" />
    <text x="300" y="42" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Reader Buffer</text>
    <text x="300" y="58" font-family="var(--mono)" font-size="11" fill="var(--accent)" text-anchor="middle">One construct at a time</text>
    <rect x="415" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="500" y="42" font-family="var(--mono)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">BorrowedEvent&lt;&apos;a&gt;</text>
    <text x="500" y="58" font-family="var(--sans)" font-size="11" fill="var(--ink-muted)" text-anchor="middle">Cow&lt;str&gt; text</text>
    <rect x="605" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="690" y="42" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Application</text>
    <text x="690" y="58" font-family="var(--sans)" font-size="11" fill="var(--ink-muted)" text-anchor="middle">Business Logic</text>
    <!-- Step 1: Stream -> Reader Buffer -->
    <circle cx="110" cy="115" r="10" fill="var(--accent)" />
    <text x="110" y="119" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--accent-ink)" text-anchor="middle">1</text>
    <line x1="125" y1="115" x2="294" y2="115" stroke="var(--accent)" stroke-width="2" marker-end="url(#seq-arrow)" />
    <text x="210" y="107" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Read the next buffer</text>
    <!-- Step 2: Reader Buffer -> BorrowedEvent -->
    <circle cx="300" cy="165" r="10" fill="var(--accent)" />
    <text x="300" y="169" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--accent-ink)" text-anchor="middle">2</text>
    <line x1="315" y1="165" x2="494" y2="165" stroke="var(--accent)" stroke-width="2" marker-end="url(#seq-arrow)" />
    <text x="405" y="157" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Borrow verbatim text</text>
    <!-- Step 3: BorrowedEvent -> Application -->
    <circle cx="500" cy="215" r="10" fill="var(--accent)" />
    <text x="500" y="219" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--accent-ink)" text-anchor="middle">3</text>
    <line x1="515" y1="215" x2="684" y2="215" stroke="var(--accent)" stroke-width="2" marker-end="url(#seq-arrow)" />
    <text x="600" y="207" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Inspect Tag / Attribute / Text</text>
    <!-- Step 4: Application -> Reader Buffer -->
    <circle cx="690" cy="265" r="10" fill="var(--ink-muted)" />
    <text x="690" y="269" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--bg)" text-anchor="middle">4</text>
    <line x1="675" y1="265" x2="306" y2="265" stroke="var(--ink-muted)" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ret-arrow)" />
    <text x="490" y="257" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink-muted)" text-anchor="middle">Drop event, read next construct</text>
    <!-- Memory Cap Banner -->
    <rect x="180" y="315" width="440" height="34" rx="6" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="400" y="337" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Measured: 34,722 bytes held for 185 KB and 1,929 KB inputs</text>
  </svg>
  <figcaption class="diagram-caption">Figure 2: Streaming sequence with borrowed events; memory is bounded by the largest construct.</figcaption>
  <details class="diagram-details"><summary>View Mermaid source</summary><pre class="highlight language-mermaid"><code class="language-mermaid">sequenceDiagram
  autonumber
  participant Stream as Input Stream (BufRead)
  participant Ring as Reader Buffer
  participant Event as BorrowedEvent (Cow&lt;str&gt;)
  participant App as Application Logic
  Stream-&gt;&gt;Ring: Read the next buffer
  Ring-&gt;&gt;Event: Borrow text that appears verbatim
  Event-&gt;&gt;App: Inspect Tag / Attribute / Text
  App--&gt;&gt;Ring: Drop event, read the next construct</code></pre></details>
</figure>

