---
title: "Comparing oxml to Rust XML Libraries — oxml"
description: "An honest technical comparison between oxml, quick-xml, roxmltree, xot, xee, and libxml2. Trade-offs, benchmarks, and when to pick each crate."
keywords: "rust xml comparison, roxmltree vs quick-xml, oxml vs roxmltree, rust xpath, libxml2 alternative rust, xml crate comparison"
date: "2026-10-06"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "compare"
eyebrow: "Architecture & Trade-offs"
headline: "Comparing oxml to Rust XML Peers"
lead: "An honest, technical assessment of architectural trade-offs across quick-xml, roxmltree, xot, xee, and libxml2. When to choose oxml, and when to pick an alternative."
prev_href: "/architecture/"
prev_label: "Architecture"
next_href: "/benchmarks/"
next_label: "Benchmarks"
toc_1: "Ecosystem Matrix"
toc_1_id: "matrix"
toc_2: "Head-to-Head Details"
toc_2_id: "head-to-head"
toc_3: "When Not to Use oxml"
toc_3_id: "when-not-to-use"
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
side_10_cur: " aria-current=\"page\""
side_11_cur: ""
side_12_cur: ""
side_13_cur: ""
side_14_cur: ""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="matrix">Ecosystem Capability Matrix</h2>

<p>Every XML library makes deliberate trade-offs between memory footprint, mutation capability, streaming throughput, and query ergonomics. The table below compares the primary Rust XML libraries as of October 2026.</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Capability</th>
        <th scope="col">oxml</th>
        <th scope="col">quick-xml</th>
        <th scope="col">roxmltree</th>
        <th scope="col">xot</th>
        <th scope="col">xee</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Primary Model</th>
        <td>Mutable Arena DOM</td>
        <td>Pull Parser (Streaming)</td>
        <td>Read-Only Slice Tree</td>
        <td>Mutable Arena Tree</td>
        <td>Read-Only Tree</td>
      </tr>
      <tr>
        <th scope="row">Memory Safety</th>
        <td class="matrix-badge-pass"><code>#![forbid(unsafe_code)]</code></td>
        <td class="matrix-badge-pass">Safe Rust</td>
        <td class="matrix-badge-pass">Safe Rust</td>
        <td class="matrix-badge-pass">Safe Rust</td>
        <td class="matrix-badge-pass">Safe Rust</td>
      </tr>
      <tr>
        <th scope="row">DOM Mutation</th>
        <td class="matrix-badge-pass">O(1) Generational</td>
        <td class="matrix-badge-fail">None (Event Stream)</td>
        <td class="matrix-badge-fail">None (Read-Only)</td>
        <td class="matrix-badge-pass">Arena Mutation</td>
        <td class="matrix-badge-fail">None (Read-Only)</td>
      </tr>
      <tr>
        <th scope="row">XPath Support</th>
        <td class="matrix-badge-pass">W3C XPath 1.0</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None (Cursor only)</td>
        <td class="matrix-badge-fail">None (Cursor only)</td>
        <td class="matrix-badge-pass">W3C XPath 3.1</td>
      </tr>
      <tr>
        <th scope="row">XML Schema (XSD)</th>
        <td class="matrix-badge-pass">Partial (96.1% W3C)</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None</td>
      </tr>
      <tr>
        <th scope="row">WebAssembly</th>
        <td class="matrix-badge-pass">Native</td>
        <td>Supported (Reader)</td>
        <td>Supported (Read-Only)</td>
        <td>Supported (Tree)</td>
        <td>Supported (Engine)</td>
      </tr>
      <tr>
        <th scope="row">AI Agent (MCP)</th>
        <td class="matrix-badge-pass">Native (oxml-mcp)</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None</td>
        <td class="matrix-badge-fail">None</td>
      </tr>
      <tr>
        <th scope="row">Core Dependencies</th>
        <td>0 (Parser core)</td>
        <td>0 (Minimal)</td>
        <td>0 (Minimal)</td>
        <td>Minimal</td>
        <td>Minimal</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="head-to-head">Head-to-Head Deep Dive</h2>

<h3>1. oxml vs quick-xml</h3>

<p><strong>quick-xml strengths:</strong> With over 379 million downloads, <code>quick-xml</code> is the performance standard for raw streaming pull-parsing in Rust. Because it does not build an in-memory document tree, it achieves streaming throughputs between 1.2 GB/s and 1.5 GB/s with near-zero heap allocations. If you are processing 50 GB log files, financial transaction streams, or running batch ETL where elements are processed and discarded immediately, <strong>quick-xml is the best choice</strong>.</p>

<p><strong>Where oxml wins:</strong> <code>quick-xml</code> does not provide a DOM, XPath evaluation, or schema validation. If your application needs to locate nodes via XPath expressions (such as <code>//soap:Body//m:GetStockPrice</code>), mutate node attributes, re-order children, or serialize formatted XML, <code>quick-xml</code> requires you to implement your own tree data structures. <code>oxml</code> provides a high-level, generational arena DOM with full XPath 1.0 evaluation out of the box.</p>

<h3>2. oxml vs roxmltree</h3>

<p><strong>roxmltree strengths:</strong> <code>roxmltree</code> (&gt;66M downloads) is an exceptionally mature, read-only XML tree representation. By intentionally forbidding mutation and node insertion, it stores the document as a contiguous array of node descriptors referencing the original input string. Memory consumption is predictably low (typically 1.5x to 2x the raw document size), and document parsing is fast and memory-efficient.</p>

<p><strong>Where oxml wins:</strong> <code>roxmltree</code> is strictly read-only. You cannot add children, update text, rename tags, or delete elements. Furthermore, <code>roxmltree</code> does not include an XPath engine; queries must be performed manually using Rust iterator methods (e.g. <code>node.children().filter(...)</code>). <code>oxml</code> combines mutable arena operations with standard XPath 1.0 queries and XSD validation.</p>

<h3>3. oxml vs xot</h3>

<p><strong>xot strengths:</strong> <code>xot</code> is a mutable XML tree library that treats XML namespaces, prefixes, and comments as first-class citizens. Like <code>oxml</code>, it uses an arena allocation pattern to avoid pointer indirection and reference counting cycles.</p>

<p><strong>Where oxml wins:</strong> <code>oxml</code> ships as an integrated ecosystem: a pure-Rust XPath 1.0 engine, partial W3C XML Schema validation (<code>xmlschema</code>), WebAssembly bindings, a developer CLI tool, and an MCP server for AI agents, all versioned together without dependency mismatches.</p>

<h3>4. oxml vs xee</h3>

<p><strong>xee strengths:</strong> <code>xee</code> (developed by Paligo) is the premier pure-Rust implementation of <strong>W3C XPath 3.1</strong> and partial XSLT 3.0. If you require XPath 2.0 or 3.1 capabilities—including regular expression functions (<code>fn:matches</code>), sequence operations, dynamic maps, arrays, or XSLT transformation templates—<strong>xee is the library to choose</strong>.</p>

<p><strong>Where oxml wins:</strong> <code>oxml</code> targets W3C XPath 1.0 and pairs it with mutable DOM manipulation, partial XSD validation, and cross-platform runtimes (WASM, CLI, MCP). If you do not require XPath 3.1 constructs, <code>oxml</code> provides a unified, zero-unsafe package.</p>

<h3>5. oxml vs lxml &amp; libxml2</h3>

<p><strong>libxml2 / lxml context:</strong> <code>libxml2</code> is the venerable C library underlying Python's <code>lxml</code>, R's <code>xml2</code>, and PHP's XML extensions. In 2025, libxml2 experienced a maintainer transition that highlighted long-standing security challenges inherent in large legacy C codebases (buffer overflows, integer overflows, memory exhaustion, and use-after-free bugs).</p>

<p><strong>Where lxml wins:</strong> Decades of maturity, full XSLT 1.0 support, Schematron, RelaxNG, and complete Python ecosystem integration.</p>

<p><strong>Where oxml wins:</strong> Complete memory safety enforced by <code>#![forbid(unsafe_code)]</code> at compile time. Pure Rust ensures that untrusted XML inputs cannot trigger undefined behavior, memory corruption, or remote code execution. <code>oxml</code> compiles cleanly to WebAssembly without Emscripten C runtime shims and provides a native Model Context Protocol (MCP) server for modern AI agent integrations.</p>

<h2 id="when-not-to-use">When Not to Use oxml — Honestly</h2>

<p>We believe engineering honesty builds long-term trust. We explicitly recommend choosing alternative tools under the following conditions:</p>

<ol>
  <li><strong>Multi-Gigabyte Streaming Pipelines:</strong> If raw event throughput is what matters and you need no tree, XPath or schema, use <code>quick-xml</code>: oxml's <code>Reader::from_reader</code> also reads documents larger than memory, but more slowly.</li>
  <li><strong>Strict Read-Only Document Crawling:</strong> If you only need to inspect small-to-medium documents without modifying them or running XPath queries, use <code>roxmltree</code> for minimal memory consumption.</li>
  <li><strong>XPath 3.1 and XSLT Transformations:</strong> If you require XPath 3.1 functions, sequence comprehension, or XSLT stylesheets, use <code>xee</code> or <code>Saxon</code>.</li>
  <li><strong>Exhaustive XSD 1.1 with Complex Redefines:</strong> If you depend on edge-case XSD 1.1 features or complex schema redefinitions, use <code>Xerces</code>: <code>xmlschema</code> implements XSD 1.0 only.</li>
</ol>
