---
title: "Moteur XPath 1.0 — oxml"
description: "Support complet de la spécification XPath 1.0 avec axes, fonctions et prédicats."
keywords: "parseur rust xml, xpath 1.0, oxml, zero code unsafe, schema xml, webassembly xml, mcp xml"
date: "2026-10-04"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "xpath"
eyebrow: "Documentation"
headline: "Moteur d'Évaluation XPath 1.0"
lead: "Interrogez et parcourez des arbres XML avec une conformité totale et une optimisation poussée."
prev_href: "/fr/cli/"
prev_label: "Outil CLI"
next_href: "/fr/mcp/"
next_label: "Serveur MCP"
toc_1: "Syntaxe & Axes"
toc_1_id: "syntax"
toc_2: "Fonctions Standard"
toc_2_id: "functions"
toc_3: "API Rust"
toc_3_id: "api"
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
side_3_cur: " aria-current=\"page\""
side_4_cur: ""
side_5_cur: ""
side_6_cur: ""
side_7_cur: ""
side_8_cur: ""
side_9_cur: ""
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

<h2 id="syntax">Syntaxe & Axes</h2>

`oxml` implémente l'intégralité de la spécification W3C XPath 1.0, y compris les 13 axes de navigation :

- `child::`, `descendant::` et `descendant-or-self::` (ou `//`)
- `parent::` (ou `..`), `ancestor::` et `ancestor-or-self::`
- `following-sibling::`, `preceding-sibling::`, `following::` et `preceding::`
- `attribute::` (ou `@attr`), `namespace::` et `self::` (ou `.`)

<h2 id="functions">Fonctions Standard</h2>

Les 27 fonctions de la bibliothèque de base XPath 1.0 :

- **Fonctions de nœuds :** `last()`, `position()`, `count()`, `id()`, `local-name()`, `namespace-uri()`, `name()`
- **Fonctions de chaînes :** `string()`, `concat()`, `starts-with()`, `contains()`, `substring-before()`, `substring-after()`, `substring()`, `string-length()`, `normalize-space()`, `translate()`
- **Fonctions booléennes :** `boolean()`, `not()`, `true()`, `false()`, `lang()`
- **Fonctions numériques :** `number()`, `sum()`, `floor()`, `ceiling()`, `round()`

L'évaluation est bornée par défaut pour les requêtes non fiables : depuis la version 0.0.22, `Document::xpath_one`, `Document::xpath_all` et `EvalContext::new()` évaluent sous les `EvalLimits` par défaut et échouent avec `QueryError::LimitExceeded` au-delà. `XPath::evaluate`, utilisé ci-dessous, reste non borné : réservez-le aux expressions de confiance, et utilisez `EvalContext::unbounded()` ou les variantes `_with` pour lever les limites.

<h2 id="api">API Rust</h2>

Évaluez des requêtes directement en Rust :

```rust
use oxml::{parse, XPath};

let xml = r#"<store><book price="20"/><book price="40"/></store>"#;
let doc = parse(xml)?;

let books = XPath::compile("//book[@price > 25]")?.evaluate(&doc);
assert_eq!(books.nodes().map(<[_]>::len), Some(1));

let total = XPath::compile("sum(//book/@price)")?.evaluate(&doc).to_number(&doc);
assert_eq!(total, 60.0);
```

## Optimisations de Performance

- **Prédicats Entiers O(1) :** Évaluation instantanée en temps constant pour les prédicats numériques indexés (ex. `//item[1]`, `//row[5]`), évitant l'évaluation complète d'arbres d'expressions.
- **Parcours d'Axes Optimisé :** Itération directe au sein de l'arène pour les axes usuels (`child::`, `descendant-or-self::` / `//`), réduisant les allocations et les défauts de prédiction de branchement.
