---
title: "Security Architecture & Threat Model — oxml"
description: "Zero unsafe code, W3C entity expansion limits, XXE mitigation, continuous fuzzing, and responsible vulnerability disclosure."
keywords: "rust xml security, xxe rust, billion laughs rust, forbid unsafe code, xml parser security"
date: "2026-10-06"
layout: "doc"
language: "en"
schema: "page"
changefreq: "weekly"
translation_key: "security"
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
toc_4: "Published Security Advisories"
toc_4_id: "advisories"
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
side_13_cur: " aria-current=\"page\""
side_14_cur: ""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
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
<p>The parser, the streaming reader, the XPath engine and the schema validator are fuzzed with <code>cargo-fuzz</code> (LLVM libFuzzer):</p>

<ul>
  <li><code>oxml</code> has nine targets. On every pull request and every push to <code>main</code>, CI runs eight of them for 300 seconds each: parsing, parsing under limits, the streaming reader on whole and chunked input, tree walking, mutation, XPath compilation and XPath evaluation. The <code>parse</code> target also checks round trips: every document it accepts must serialise, parse again and serialise to the same bytes.</li>
  <li>On every pull request, ClusterFuzzLite fuzzes the code the change touches for five minutes, with all nine targets, including <code>dtd_grammar</code>, which builds internal DTD subsets with entity chains and references in <code>&lt;!ATTLIST&gt;</code> defaults and fails on any parse slower than 100 ms plus 1 ms per KiB. <code>xmlschema</code> fuzzes schema parsing and validation the same way.</li>
  <li>Each target starts from committed seeds, including the inputs it has failed on, with an XML dictionary, and CI keeps the corpus between runs.</li>
  <li>Automated GitHub Actions CI runs <code>cargo-deny</code> and <code>cargo-audit</code> to verify that dependencies have no known security advisories.</li>
</ul>

<h3>Responsible Vulnerability Disclosure</h3>
<p>If you identify a security defect, unexpected panic, or resource exhaustion vulnerability in any <code>oxml</code> crate:</p>

<ol>
  <li><strong>Report privately:</strong> Open a private vulnerability report through <a href="https://github.com/sebastienrousseau/oxml/security/advisories/new">GitHub Security Advisories</a>, the channel <a href="https://github.com/sebastienrousseau/oxml/blob/main/SECURITY.md"><code>SECURITY.md</code></a> gives. Please do not open a public issue.</li>
  <li><strong>Response:</strong> You should get an acknowledgement within <strong>72 hours</strong> and a fix or a written assessment within <strong>90 days</strong>. A valid report is credited in the advisory unless you ask not to be.</li>
</ol>

<h2 id="advisories">Published Security Advisories</h2>

<p>Only the latest <code>0.0.x</code> release receives security fixes, and the whole family ships at one version, so a fix reaches <code>oxml</code>, <code>oxml-cli</code>, <code>oxml-wasm</code>, <code>oxml-mcp</code>, <code>oxml-lsp</code>, <code>xmlschema</code> and <code>oxml-json</code> at once. Upgrade to <strong>0.0.22</strong>, which fixes both advisories below. No CVE identifier has been assigned to either yet.</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Advisory</th>
        <th scope="col">Issue</th>
        <th scope="col">Affected / Fixed</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row"><a href="https://github.com/sebastienrousseau/oxml/security/advisories/GHSA-jxm2-mmgm-ggm5">GHSA-jxm2-mmgm-ggm5</a><br>Medium, CVSS 3.1 5.3</th>
        <td><strong>Unbounded memory in the streaming reader through unique names (CWE-770).</strong> <code>Reader::from_reader</code>, <code>AsyncReader</code> and <code>Core</code> kept every element and attribute name, and the checked text of every entity, for the whole stream: 200,000 unique element names (about 3.8 MB of input) held 84 MB. The reader now empties both tables between events past 4,096 entries; the same input peaks at 1.13 MB. <code>oxml::parse</code> is not affected beyond its expected cost.</td>
        <td>0.0.7 to 0.0.21<br><strong>Fixed in 0.0.22</strong></td>
      </tr>
      <tr>
        <th scope="row"><a href="https://github.com/sebastienrousseau/oxml/security/advisories/GHSA-ccjf-58vf-f66c">GHSA-ccjf-58vf-f66c</a><br>High</th>
        <td><strong>Denial of service through entity references in DTD defaults and entity expansion (CWE-407, CWE-674, CWE-776).</strong> Checking an <code>&lt;!ATTLIST&gt;</code> default followed every entity it referenced recursively, with no memo and no depth bound, so a small DTD took exponential time and a long chain overflowed the stack; entity expansion was quadratic in the replacement text. Each entity is now checked once, nesting past <code>Limits::max_entity_depth</code> fails with <code>ErrorKind::EntityLimitExceeded</code>, and expansion takes linear time.</td>
        <td>0.0.4 to 0.0.20<br><strong>Fixed in 0.0.21</strong></td>
      </tr>
    </tbody>
  </table>
</div>

<p>0.0.22 also hardens paths that were not vulnerable under the default <code>Limits</code>: the <code>&lt;!ATTLIST&gt;</code> default check no longer recurses at any <code>max_entity_depth</code>; <code>Document::xpath_one</code>, <code>Document::xpath_all</code> and <code>EvalContext::new()</code> evaluate under the default <code>EvalLimits</code> (a breaking change; <code>EvalContext::unbounded()</code> and the <code>_with</code> variants opt out); limit errors inside parameter-entity declarations in the external subset are reported; and <code>try_to_xml</code> refuses a tree nested deeper than <code>parse</code> reads back. The <a href="https://github.com/sebastienrousseau/oxml/blob/main/CHANGELOG.md">changelog</a> has the full list.</p>
