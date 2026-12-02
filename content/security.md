---
name: "oxml"
short_name: "OXML"
title: "Security Architecture & Threat Model — oxml"
description: "Zero unsafe code, W3C entity expansion limits, XXE mitigation, continuous fuzzing, and responsible vulnerability disclosure."
keywords: "rust xml security, xxe rust, billion laughs rust, forbid unsafe code, xml parser security"
author: "Sebastien Rousseau"
date: "2026-10-06"
layout: "doc"
language: "en"
lang_code: "EN"
lang_change: "Change language"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "security"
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
eyebrow: "Assurance & Hardening"
headline: "Security Architecture & Threat Model"
lead: "Engineered from the ground up for memory safety: #![forbid(unsafe_code)], proactive defenses against XXE and Billion Laughs attacks, and automated continuous fuzzing."
prev_href: "/conformance/"
prev_label: "W3C Conformance"
next_href: "/migrate-lxml/"
next_label: "Migrating from lxml"
toc_1: "Memory Safety Guarantees"
toc_1_id: "memory-safety"
toc_2: "XML Attack Mitigations"
toc_2_id: "threat-model"
toc_3: "Fuzzing & Vulnerability Policy"
toc_3_id: "fuzzing-policy"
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
cur_benchmarks: ""
cur_security: " aria-current=\"page\""
form_origin: "https://oxmllib.com"
screenshot_alt: "Security architecture and XML threat model documentation for oxml."
---

<h2 id="memory-safety">Memory Safety & Zero-Unsafe Guarantee</h2>

<p>Historically, XML parsers implemented in C and C++ (including <code>libxml2</code>, <code>Expat</code>, and <code>Xerces</code>) have been subject to severe memory safety vulnerabilities: buffer overruns, use-after-free conditions, integer truncation, and out-of-bounds pointer arithmetic.</p>

<p><code>oxml</code> guarantees compile-time memory safety across its entire codebase:</p>

<ul>
  <li><strong><code>#![forbid(unsafe_code)]</code>:</strong> Statically enforced at the root of every crate in the workspace. Any attempt to introduce an <code>unsafe</code> block fails compilation during <code>cargo check</code> and CI gating.</li>
  <li><strong>Generational Arena Management:</strong> DOM node lifetimes are bounded by the document container. Node relationships use safe generational indices instead of raw pointers, eliminating dangling references and use-after-free bugs.</li>
  <li><strong>No third-party dependency by default:</strong> With its default features, <code>oxml</code> depends only on the Rust standard library (and <code>core</code>/<code>alloc</code> under <code>no_std</code>). The optional <code>async</code>, <code>tracing</code> and <code>libm</code> features each add one dependency.</li>
</ul>

<h2 id="threat-model">XML Attack Mitigations & Threat Model</h2>

<p>Untrusted XML documents can be crafted maliciously to exhaust CPU, consume unbounded RAM, or exfiltrate private system files. <code>oxml</code> implements strict, deterministic defenses against standard XML attack vectors:</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Vulnerability Class</th>
        <th scope="col">Attack Vector</th>
        <th scope="col">oxml Mitigation Strategy</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row"><strong>XXE Injection (CWE-611)</strong></th>
        <td>External DTDs and <code>SYSTEM</code> entities attempting to read local files (e.g. <code>/etc/passwd</code>) or trigger SSRF network requests.</td>
        <td class="matrix-badge-pass"><strong>Disabled by default.</strong> External DTD retrieval is disabled. No network sockets or filesystem reads are ever initiated during parsing.</td>
      </tr>
      <tr>
        <th scope="row"><strong>Billion Laughs (CWE-776)</strong></th>
        <td>Exponential entity expansion where recursive internal general entities expand into gigabytes of memory.</td>
        <td class="matrix-badge-pass"><strong>Bounded expansion depth.</strong> Entity expansion may nest 10 levels (<code>Limits::max_entity_depth</code>), and one document may expand at most 10,000,000 characters (<code>Limits::max_entity_expansion</code>). Exceeding either stops parsing with <code>ErrorKind::EntityLimitExceeded</code>.</td>
      </tr>
      <tr>
        <th scope="row"><strong>Quadratic Blowup</strong></th>
        <td>Thousands of large entities defined within a single DTD to consume CPU time quadratically.</td>
        <td class="matrix-badge-pass"><strong>Per-document expansion budget.</strong> Every expanded character counts against <code>Limits::max_entity_expansion</code>, so one large entity referenced many times at depth one still stops at the budget.</td>
      </tr>
      <tr>
        <th scope="row"><strong>Stack Overflow / Deep Nesting</strong></th>
        <td>XML documents with thousands of deeply nested open tags designed to smash the call stack.</td>
        <td class="matrix-badge-pass"><strong>Maximum depth limit.</strong> Element nesting depth is bounded by <code>Limits::max_depth</code> (default 256). Parsing fails deterministically with <code>ErrorKind::DepthLimitExceeded</code>.</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="fuzzing-policy">Continuous Fuzzing & Vulnerability Disclosure</h2>

<h3>Continuous Fuzzing Harnesses</h3>
<p>The parser, the streaming reader, the XPath engine and the schema validator are fuzzed with <code>cargo-fuzz</code> (LLVM libFuzzer) on every pull request and every push to <code>main</code>:</p>

<ul>
  <li><code>oxml</code> runs eight targets for 300 seconds each: parsing, parsing under limits, the streaming reader on whole and chunked input, tree walking, mutation, XPath compilation and XPath evaluation. <code>xmlschema</code> fuzzes schema parsing and validation.</li>
  <li>Each target starts from committed seeds, including the inputs it has failed on, with an XML dictionary, and CI keeps the corpus between runs.</li>
  <li>Automated GitHub Actions CI runs <code>cargo-deny</code> and <code>cargo-audit</code> to verify that dependencies have no known security advisories.</li>
</ul>

<h3>Responsible Vulnerability Disclosure</h3>
<p>If you identify a security defect, unexpected panic, or resource exhaustion vulnerability in any <code>oxml</code> crate:</p>

<ol>
  <li><strong>Email:</strong> Send a confidential report to <a href="mailto:sebastian.rousseau@gmail.com"><code>sebastian.rousseau@gmail.com</code></a>, as <a href="https://github.com/sebastienrousseau/oxml/blob/main/SECURITY.md"><code>SECURITY.md</code></a> gives.</li>
  <li><strong>GitHub Security Advisories:</strong> Alternatively, open a private vulnerability report via <a href="https://github.com/sebastienrousseau/oxml/security/advisories/new">GitHub Security Advisory</a>.</li>
  <li><strong>Response:</strong> You should get an acknowledgement within <strong>72 hours</strong> and a fix or a written assessment within <strong>90 days</strong>. A valid report is credited in the advisory unless you ask not to be.</li>
</ol>
