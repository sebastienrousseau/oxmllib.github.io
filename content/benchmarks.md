---
title: "Reproducible Benchmarks & Performance — oxml"
description: "How oxml is benchmarked, its measured ratios against quick-xml and roxmltree, and its allocation counts."
keywords: "rust xml benchmarks, xml parser performance, quick-xml speed, roxmltree memory, oxml benchmark"
date: "2026-10-06"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "benchmarks"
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
side_11_cur: " aria-current=\"page\""
side_12_cur: ""
side_13_cur: ""
side_14_cur: ""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="methodology">Methodology</h2>

<p>These figures come from <a href="https://github.com/sebastienrousseau/oxml/blob/main/docs/BENCHMARKS.md">oxml's <code>docs/BENCHMARKS.md</code></a>. It publishes <strong>no absolute throughput figures (MB/s)</strong>: the same benchmark binary on the same machine on the same day measured oxml at 14.7 MB/s and at 123.1 MB/s, depending on the machine's load. Until a figure is taken on a quiet machine, with the machine, toolchain, load average and confidence interval stated, none is published.</p>

<p>It does publish <strong>ratios</strong> against <code>quick-xml</code> and <code>roxmltree</code>, measured back to back on the same document, which survive machine load far better than an absolute figure does, and allocation counts, which do not depend on load at all.</p>

<pre><code class="language-bash"># Reproduce on your own hardware:
git clone https://github.com/sebastienrousseau/oxml.git
cd oxml
cargo bench --bench comparison
</code></pre>

<h2 id="throughput">Ratios Against quick-xml and roxmltree</h2>

<p>Recorded 2026-08-26 with rustc 1.98.0 on an 855 KB catalogue: the aarch64 ratios on a 6-core Mac17,5, the median of six runs, and the x86_64 ratios on a GitHub <code>ubuntu-latest</code> runner. Each ratio is oxml's speed divided by the reference's:</p>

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
