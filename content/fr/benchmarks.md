---
name: "oxml"
short_name: "OXML"
title: "Benchmarks reproductibles & Performances — oxml"
description: "Comment oxml est mesuré, ses ratios mesurés face à quick-xml et roxmltree, et ses nombres d'allocations."
keywords: "benchmarks rust xml, performances parseur xml, vitesse quick-xml, mémoire roxmltree, benchmark oxml"
author: "Sebastien Rousseau"
date: "2026-10-06"
layout: "doc"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "benchmarks"
locale_path: "/fr/"
base_path: "/"
en_current: ""
fr_current: " aria-current=\"true\""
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
label_skip: "Aller au contenu principal"
label_menu: "Menu"
label_nav: "Navigation principale"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_footer_nav: "Sections de documentation"
label_made_with: "Créé avec SSG"
label_docs_nav: "Navigation documentaire"
label_crumbs: "Fil d'Ariane"
label_pager: "Pagination"
label_prev: "Précédent"
label_next: "Suivant"
label_toc: "Sur cette page"
nav_home: "Accueil"
nav_install: "Installation"
nav_cli: "Outil CLI"
nav_xpath: "XPath 1.0"
nav_wasm: "WebAssembly"
nav_mcp: "Serveur MCP"
nav_lsp: "Serveur de langage"
nav_schema: "Schéma XML"
nav_arch: "Architecture"
nav_conformance: "Conformité"
nav_a11y: "Accessibilité"
nav_migrate_lxml: "Migration depuis lxml"
nav_migrate_roxmltree: "Migration depuis roxmltree"
nav_cookbook: "Recettes"
nav_playground: "Bac à sable"
nav_compare: "Comparatif des bibliothèques"
nav_benchmarks: "Benchmarks"
nav_security: "Sécurité"
footer_note: "Une boîte à outils XML purement Rust sans code unsafe, sous licences MIT ou Apache-2.0."
copyright: "© 2026 Sebastien Rousseau. Sous licences MIT ou Apache-2.0."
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
screenshot_alt: "Graphiques de benchmarks Criterion comparant oxml aux autres parseurs XML en Rust."
---

<h2 id="methodology">Méthodologie</h2>

<p>Ces chiffres proviennent du <a href="https://github.com/sebastienrousseau/oxml/blob/main/doc/BENCHMARKS.md">fichier <code>doc/BENCHMARKS.md</code> d'oxml</a>. Il ne publie <strong>aucun débit absolu (Mo/s)</strong> : le même binaire de benchmark, sur la même machine et le même jour, a mesuré oxml à 14,7 Mo/s puis à 123,1 Mo/s selon la charge de la machine. Tant qu'une mesure n'est pas prise sur une machine au repos, avec la machine, la chaîne d'outils, la charge moyenne et l'intervalle de confiance, aucune n'est publiée.</p>

<p>Il publie en revanche des <strong>ratios</strong> face à <code>quick-xml</code> et <code>roxmltree</code>, mesurés l'un après l'autre sur le même document, qui résistent bien mieux à la charge qu'un chiffre absolu, ainsi que des nombres d'allocations, qui n'en dépendent pas.</p>

<pre><code class="language-bash"># Reproduire sur votre propre matériel :
git clone https://github.com/sebastienrousseau/oxml.git
cd oxml
cargo bench --bench comparison
</code></pre>

<h2 id="throughput">Ratios face à quick-xml et roxmltree</h2>

<p>Mesuré le 2026-08-26 sur un Mac17,5 à 6 cœurs avec rustc 1.98.0, sur un catalogue de 855 Ko. Chaque ratio est la vitesse d'oxml divisée par celle de la référence, d'après l'exécution la plus rapide de chacun :</p>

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
