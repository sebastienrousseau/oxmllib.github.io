---
title: "Benchmarks reproductibles & Performances — oxml"
description: "Comment oxml est mesuré, ses ratios mesurés face à quick-xml et roxmltree, et ses nombres d'allocations."
keywords: "benchmarks rust xml, performances parseur xml, vitesse quick-xml, mémoire roxmltree, benchmark oxml"
date: "2026-10-06"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "benchmarks"
eyebrow: "Preuve & Performances"
headline: "Benchmarks reproductibles & Performances"
lead: "Ratios mesurés face à quick-xml et roxmltree, nombres d'allocations, et pourquoi aucun débit absolu n'est encore publié."
prev_href: "/fr/compare/"
prev_label: "Comparatif des bibliothèques"
next_href: "/fr/conformance/"
next_label: "Conformité W3C"
toc_1: "Méthodologie"
toc_1_id: "methodology"
toc_2: "Ratios"
toc_2_id: "throughput"
toc_3: "Nombre d'Allocations"
toc_3_id: "memory-xpath"
name: "oxml"
short_name: "OXML"
author: "Sebastien Rousseau"
lang_code: "FR"
lang_change: "Changer de langue"
locale_path: "/fr/"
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
lang_1_current: ""
lang_2_label: "Français"
lang_2_code: "fr"
lang_2_url: "/fr/?lang=fr"
lang_2_current: " aria-current=\"true\""
lang_3_label: ""
label_skip: "Passer au contenu principal"
label_menu: "Menu"
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_docs_nav: "Sections de documentation"
label_crumbs: "Fil d'Ariane"
label_pager: "Page"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
label_copy_md: "Copier en Markdown"
label_copy_md_title: "Copier cette page en Markdown pour les agents IA"
label_copied: "Copié !"
label_llms_title: "Index de la documentation pour les agents IA"
llms_url: "/llms.txt"
nav_home: "Accueil"
nav_1_label: "Installation"
nav_1_url: "/fr/installation/"
nav_2_label: "Bac à sable"
nav_2_url: "/fr/playground/"
nav_3_label: "Comparatif des bibliothèques"
nav_3_url: "/fr/compare/"
nav_4_label: "Benchmarks"
nav_4_url: "/fr/benchmarks/"
nav_cta_label: "GitHub"
nav_cta_url: "https://github.com/sebastienrousseau/oxml"
side_1_label: "Installation"
side_1_url: "/fr/installation/"
side_2_label: "Outil CLI"
side_2_url: "/fr/cli/"
side_3_label: "XPath 1.0"
side_3_url: "/fr/xpath/"
side_4_label: "WebAssembly"
side_4_url: "/fr/wasm/"
side_5_label: "Serveur MCP"
side_5_url: "/fr/mcp/"
side_6_label: "Serveur de langage"
side_6_url: "/fr/lsp/"
side_7_label: "JSON"
side_7_url: "/fr/json/"
side_8_label: "Schéma XML"
side_8_url: "/fr/schema/"
side_9_label: "Architecture"
side_9_url: "/fr/architecture/"
side_10_label: "Comparatif des bibliothèques"
side_10_url: "/fr/compare/"
side_11_label: "Benchmarks"
side_11_url: "/fr/benchmarks/"
side_12_label: "Conformité"
side_12_url: "/fr/conformance/"
side_13_label: "Sécurité"
side_13_url: "/fr/security/"
side_14_label: "Migration depuis lxml"
side_14_url: "/fr/migrate-lxml/"
side_15_label: "Migration depuis roxmltree"
side_15_url: "/fr/migrate-roxmltree/"
side_16_label: "Livre de recettes"
side_16_url: "/fr/cookbook/"
side_17_label: "Bac à sable"
side_17_url: "/fr/playground/"
side_18_label: "Accessibilité"
side_18_url: "/fr/accessibility/"
foot_1_label: "Outil CLI"
foot_1_url: "/fr/cli/"
foot_2_label: "XPath 1.0"
foot_2_url: "/fr/xpath/"
foot_3_label: "Schéma XML"
foot_3_url: "/fr/schema/"
foot_4_label: "WebAssembly"
foot_4_url: "/fr/wasm/"
foot_5_label: "Serveur MCP"
foot_5_url: "/fr/mcp/"
foot_6_label: "Serveur de langage"
foot_6_url: "/fr/lsp/"
foot_7_label: "Livre de recettes"
foot_7_url: "/fr/cookbook/"
foot_8_label: "Architecture"
foot_8_url: "/fr/architecture/"
foot_9_label: "Conformité"
foot_9_url: "/fr/conformance/"
foot_10_label: "Migration depuis lxml"
foot_10_url: "/fr/migrate-lxml/"
foot_11_label: "Migration depuis roxmltree"
foot_11_url: "/fr/migrate-roxmltree/"
foot_12_label: "Sécurité"
foot_12_url: "/fr/security/"
foot_13_label: "Accessibilité"
foot_13_url: "/fr/accessibility/"
footer_note: "Boîte à outils XML en pur Rust avec zéro code unsafe, sous licences MIT ou Apache-2.0."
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

<h2 id="methodology">Méthodologie</h2>

<p>Ces chiffres proviennent du <a href="https://github.com/sebastienrousseau/oxml/blob/main/docs/BENCHMARKS.md">fichier <code>docs/BENCHMARKS.md</code> d'oxml</a>. Il ne publie <strong>aucun débit absolu (Mo/s)</strong> : le même binaire de benchmark, sur la même machine et le même jour, a mesuré oxml à 14,7 Mo/s puis à 123,1 Mo/s selon la charge de la machine. Tant qu'une mesure n'est pas prise sur une machine au repos, avec la machine, la chaîne d'outils, la charge moyenne et l'intervalle de confiance, aucune n'est publiée.</p>

<p>Il publie en revanche des <strong>ratios</strong> face à <code>quick-xml</code> et <code>roxmltree</code>, mesurés l'un après l'autre sur le même document, qui résistent bien mieux à la charge qu'un chiffre absolu, ainsi que des nombres d'allocations, qui n'en dépendent pas.</p>

<pre><code class="language-bash"># Reproduire sur votre propre matériel :
git clone https://github.com/sebastienrousseau/oxml.git
cd oxml
cargo bench --bench comparison
</code></pre>

<h2 id="throughput">Ratios face à quick-xml et roxmltree</h2>

<p>Mesuré le 2026-08-26 avec rustc 1.98.0 sur un catalogue de 855 Ko : les ratios aarch64 sur un Mac17,5 à 6 cœurs, médiane de six exécutions, et les ratios x86_64 sur un exécuteur GitHub <code>ubuntu-latest</code>. Chaque ratio est la vitesse d'oxml divisée par celle de la référence :</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Travail comparé</th>
        <th scope="col">oxml</th>
        <th scope="col">Référence</th>
        <th scope="col">Ratio (aarch64)</th>
        <th scope="col">Ratio (x86_64)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Événements, sans arbre</th>
        <td><code>oxml::stream</code></td>
        <td><code>quick-xml</code></td>
        <td><strong>0,089x</strong></td>
        <td>0,113x</td>
      </tr>
      <tr>
        <th scope="row">Construction d'un arbre</th>
        <td><code>oxml::parse</code></td>
        <td><code>roxmltree</code></td>
        <td><strong>0,319x</strong></td>
        <td>0,321x</td>
      </tr>
    </tbody>
  </table>
</div>

<p><strong>Clairement :</strong> sur ce document, <code>quick-xml</code> est environ dix fois plus rapide que le lecteur en flux d'oxml, et <code>roxmltree</code> environ trois fois plus rapide que l'arbre d'oxml. <code>roxmltree</code> emprunte ses chaînes à l'entrée au lieu de les posséder, ce qui explique une grande partie de l'écart. Si la vitesse d'analyse brute est votre besoin, choisissez l'un d'eux.</p>

<h2 id="memory-xpath">Nombre d'Allocations</h2>

<p>Le comportement des allocations est déterministe ; il est donc publié tel que mesuré et plafonné par <code>crates/oxml/tests/allocations.rs</code> :</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Mesure</th>
        <th scope="col">Valeur</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Allocations par nœud, construction d'un arbre</th>
        <td><strong>0,50</strong> (8 076 pour 16 004 nœuds)</td>
      </tr>
      <tr>
        <th scope="row">Allocations pour un nœud texte de 1 Mo</th>
        <td><strong>17</strong></td>
      </tr>
    </tbody>
  </table>
</div>

<p>Aucune comparaison de latence XPath ni de mémoire maximale n'est encore publiée.</p>
