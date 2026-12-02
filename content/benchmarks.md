---
name: "oxml"
short_name: "OXML"
title: "Reproducible Benchmarks & Performance — oxml"
description: "How oxml is benchmarked, its measured ratios against quick-xml and roxmltree, and its allocation counts."
keywords: "rust xml benchmarks, xml parser performance, quick-xml speed, roxmltree memory, oxml benchmark"
author: "Sebastien Rousseau"
date: "2026-10-06"
layout: "doc"
language: "en"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "benchmarks"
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
eyebrow: "Proof & Performance"
headline: "Reproducible Benchmarks & Performance"
lead: "Measured ratios against quick-xml and roxmltree, allocation counts, and why no absolute throughput figure is published yet."
prev_href: "/compare/"
prev_label: "Compare Libraries"
next_href: "/conformance/"
next_label: "W3C Conformance"
toc_1: "Methodology"
toc_1_id: "methodology"
toc_2: "Ratios"
toc_2_id: "throughput"
toc_3: "Allocation Counts"
toc_3_id: "memory-xpath"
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
cur_cookbook: ""
cur_playground: ""
cur_compare: ""
cur_benchmarks: " aria-current=\"page\""
cur_security: ""
form_origin: "https://oxmllib.com"
screenshot_alt: "Criterion performance benchmark charts comparing oxml to other Rust XML parsers."
---

<h2 id="methodology">Methodology</h2>

<p>These figures come from <a href="https://github.com/sebastienrousseau/oxml/blob/main/doc/BENCHMARKS.md">oxml's <code>doc/BENCHMARKS.md</code></a>. It publishes <strong>no absolute throughput figures (MB/s)</strong>: the same benchmark binary on the same machine on the same day measured oxml at 14.7 MB/s and at 123.1 MB/s, depending on the machine's load. Until a figure is taken on a quiet machine, with the machine, toolchain, load average and confidence interval stated, none is published.</p>

<p>It does publish <strong>ratios</strong> against <code>quick-xml</code> and <code>roxmltree</code>, measured back to back on the same document, which survive machine load far better than an absolute figure does, and allocation counts, which do not depend on load at all.</p>

<pre><code class="language-bash"># Reproduce on your own hardware:
git clone https://github.com/sebastienrousseau/oxml.git
cd oxml
cargo bench --bench comparison
</code></pre>

<h2 id="throughput">Ratios Against quick-xml and roxmltree</h2>

<p>Recorded 2026-08-26 on a 6-core Mac17,5 with rustc 1.98.0, on an 855 KB catalogue. Each ratio is oxml's speed divided by the reference's, from the fastest run of each:</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Work compared</th>
        <th scope="col">oxml</th>
        <th scope="col">Reference</th>
        <th scope="col">Ratio (aarch64)</th>
        <th scope="col">Ratio (x86_64)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Events, no tree</th>
        <td><code>oxml::stream</code></td>
        <td><code>quick-xml</code></td>
        <td><strong>0.089x</strong></td>
        <td>0.113x</td>
      </tr>
      <tr>
        <th scope="row">Building a tree</th>
        <td><code>oxml::parse</code></td>
        <td><code>roxmltree</code></td>
        <td><strong>0.319x</strong></td>
        <td>0.321x</td>
      </tr>
    </tbody>
  </table>
</div>

<p><strong>Read it plainly:</strong> on this document <code>quick-xml</code> is roughly ten times faster than oxml's streaming reader, and <code>roxmltree</code> roughly three times faster than oxml's tree. <code>roxmltree</code> borrows its strings from the input rather than owning them, which accounts for much of the difference. If raw parsing speed is what you need, pick one of them.</p>

<h2 id="memory-xpath">Allocation Counts</h2>

<p>Allocation behaviour is deterministic, so it is published as measured, and held to a ceiling by <code>crates/oxml/tests/allocations.rs</code>:</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Measurement</th>
        <th scope="col">Value</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Allocations per node, building a tree</th>
        <td><strong>0.50</strong> (8,076 for 16,004 nodes)</td>
      </tr>
      <tr>
        <th scope="row">Allocations for a 1 MB text node</th>
        <td><strong>17</strong></td>
      </tr>
    </tbody>
  </table>
</div>

<p>No XPath latency or peak-memory comparison is published yet.</p>
