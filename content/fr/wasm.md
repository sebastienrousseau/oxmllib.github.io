---
name: "oxml"
short_name: "OXML"
title: "WebAssembly & Navigateur (oxml-wasm) — oxml"
description: "Analyse XML et requêtes XPath 1.0 dans les navigateurs et Node.js, via WebAssembly."
keywords: "parseur rust xml, xpath 1.0, oxml, zero code unsafe, schema xml, webassembly xml, mcp xml"
author: "Sebastien Rousseau"
date: "2026-10-04"
layout: "doc"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "wasm"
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
label_made_with: "Créé avec SSG"
label_docs_nav: "Sections de documentation"
label_crumbs: "Fil d'Ariane"
label_pager: "Page"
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
nav_cookbook: "Livre de recettes"
nav_playground: "Bac à sable"
nav_compare: "Comparatif des bibliothèques"
nav_benchmarks: "Benchmarks"
nav_security: "Sécurité"
footer_note: "Boîte à outils XML en pur Rust avec zéro code unsafe, sous licences MIT ou Apache-2.0."
copyright: "© 2026 Sebastien Rousseau. Sous licence MIT ou Apache-2.0."
eyebrow: "Documentation"
headline: "oxml-wasm — Moteur XML WebAssembly"
lead: "L'analyseur et le moteur XPath 1.0 d'oxml dans le navigateur et Node.js, compilés en WebAssembly depuis du Rust sûr."
prev_href: "/fr/mcp/"
prev_label: "Serveur MCP"
next_href: "/fr/lsp/"
next_label: "Serveur de langage"
toc_1: "Installation"
toc_1_id: "install"
toc_2: "Utilisation JavaScript"
toc_2_id: "usage"
toc_3: "Mémoire et Durée de Vie"
toc_3_id: "memory"
cur_install: ""
cur_cli: ""
cur_xpath: ""
cur_wasm: " aria-current=\"page\""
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
cur_security: ""
form_origin: "https://oxmllib.com"
screenshot_alt: "The oxml documentation website showing navigation, code examples, and architecture guides."
---

<h2 id="install">Installation</h2>

`oxml-wasm` n'est pas publié sur npm. Construisez le paquet avec `wasm-pack` dans un clone d'[oxml-wasm](https://github.com/sebastienrousseau/oxml-wasm) et installez-le depuis le répertoire produit :

```bash
wasm-pack build --target web      # ou nodejs, ou bundler
npm install ./pkg                 # le paquet généré s'appelle oxml-wasm
```

<h2 id="usage">Utilisation JavaScript</h2>

Utilisez `oxml-wasm` dans Node.js ou les modules ES du navigateur :

```javascript
import init, { parse } from 'oxml-wasm';

await init();

const xml = `
  <catalog>
    <product sku="A100"><name>Widget</name><price>19.99</price></product>
    <product sku="B200"><name>Gadget</name><price>29.99</price></product>
  </catalog>
`;

const doc = parse(xml);
const names = doc.queryText("//product[price < 25]/name");
console.log(names[0]); // Widget
doc.free();
```

<h2 id="memory">Mémoire et Durée de Vie</h2>

Un `Document` occupe de la mémoire dans l'instance WebAssembly, pas sur le tas JavaScript. Le ramasse-miettes JavaScript ne connaît pas sa taille et ne se déclenchera pas pour lui : appelez `free()` quand vous avez fini avec un grand document.
