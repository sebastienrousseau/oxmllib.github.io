---
title: "Migration depuis roxmltree vers oxml — oxml"
description: "Comment évoluer de roxmltree vers oxml : XPath 1.0 complet, DOM en arène mutable et validation W3C XML Schema."
keywords: "migration roxmltree oxml, alternative roxmltree rust, xml mutable rust, xpath rust, xml pur rust"
date: "2026-10-05"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "migrate-roxmltree"
eyebrow: "Guide de Migration"
headline: "Migration depuis roxmltree vers oxml"
lead: "Conservez une sécurité 100% Rust tout en débloquant XPath 1.0, les mutations du DOM, la validation XSD et un écosystème d'outils unifié."
prev_href: "/fr/migrate-lxml/"
prev_label: "Migration depuis lxml"
next_href: "/fr/accessibility/"
next_label: "Accessibilité"
toc_1: "Pourquoi évoluer ?"
toc_1_id: "pourquoi-evoluer"
toc_2: "Comparatif des Capacités"
toc_2_id: "comparatif-capacites"
toc_3: "Migration du Code"
toc_3_id: "migration-code"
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
side_11_cur: ""
side_12_cur: ""
side_13_cur: ""
side_14_cur: ""
side_15_cur: " aria-current=\"page\""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="pourquoi-evoluer">Pourquoi évoluer ?</h2>

`roxmltree` est un analyseur XML en lecture seule très apprécié dans la communauté Rust pour son strict respect de `#![forbid(unsafe_code)]`. Cependant, de nombreux projets se heurtent à ses limites fonctionnelles :

1. **La Limite du Lecture-Seule :** `roxmltree` ne permet pas de modifier des nœuds, d'insérer des éléments enfants, de mettre à jour des attributs ou de sérialiser du XML. `oxml` propose un DOM en arène générationnelle entièrement mutable.
2. **Absence de XPath 1.0 :** `roxmltree` impose un parcours d'arbre récursif manuel. `oxml` inclut un moteur XPath 1.0 complet avec fonctions standard et raccourci entier $O(1)$.
3. **Zéro Validation de Schéma :** `roxmltree` vérifie uniquement la bonne formation syntaxique. L'écosystème `oxml` intègre `xmlschema` avec 96,1 % de conformité W3C XSD.
4. **Un Véritable Écosystème :** `oxml` propose un binaire CLI (`oxml-cli`), des liaisons WebAssembly (`oxml-wasm`), un serveur de langage (`oxml-lsp`) et un serveur Model Context Protocol pour agents IA (`oxml-mcp`).

<h2 id="comparatif-capacites">Comparatif des Capacités</h2>

| Fonctionnalité | `roxmltree` | Écosystème `oxml` | Avantage |
| :--- | :---: | :---: | :--- |
| **Sécurité (`#![forbid(unsafe_code)]`)** | Oui | Oui | Garantie identique : zéro bloc unsafe |
| **Mutation de l'Arbre DOM** | Non (Lecture seule) | Oui | Arène à recyclage générationnel d'emplacements |
| **Sérialisation et Formatage XML** | Non | Oui | Contrôle fin de l'indentation et des balises vides |
| **Moteur XPath 1.0** | Non | Oui | 13 axes de navigation + fonctions standard |
| **Conformité W3C XML Schema (XSD)** | Non | Oui | 96,1 % de réussite sur 35 963 tests tranchés |
| **Lecture en flux (sans arbre)** | Non | Oui | Événements `Reader::next_borrowed()`, texte emprunté quand il figure tel quel |
| **Outil en Ligne de Commande (CLI)** | Non | Oui | Traitement en flux via `oxml-cli` |
| **Outils pour Agents IA (MCP)** | Non | Oui | 5 outils MCP pour Claude et Cursor |

<h2 id="migration-code">Migration du Code</h2>

### 1. Analyse du Document et Accès aux Nœuds

Avec `roxmltree` :

```rust
use roxmltree::Document;

let text = "<library><book id='b1'>Dune</book></library>";
let doc = Document::parse(text)?;

// Parcours manuel obligatoire
for node in doc.descendants() {
    if node.tag_name().name() == "book" {
        assert_eq!(node.attribute("id"), Some("b1"));
        assert_eq!(node.text(), Some("Dune"));
    }
}
```

Avec `oxml` :

```rust
use oxml::{parse, XPath};

let text = "<library><book id='b1'>Dune</book></library>";
let doc = parse(text)?;

// Parcours direct ou requête XPath déclarative
let root = doc.root_element().unwrap();
let book = doc.children(root)[0];

assert_eq!(doc.attribute(book, "id"), Some("b1"));
assert_eq!(doc.text(book), "Dune");

// Ou directement avec XPath 1.0 :
let titles = XPath::compile("//book[@id='b1']/text()")?;
assert_eq!(titles.evaluate(&doc).to_str(&doc), "Dune");
```

### 2. Modification de Nœuds et Sérialisation (Impossible avec roxmltree)

`roxmltree` ne permet aucune modification. Avec `oxml` :

```rust
use oxml::parse;

let mut doc = parse("<library/>")?;
let root = doc.root_element().unwrap();

// Création et ajout d'un élément livre
let book = doc.append_element(root, None, "book")?;
doc.set_attribute(book, None, "id", "b2")?;

// Ajout du contenu textuel
doc.append_text(book, "Neuromancien")?;

// Sérialisation
let output = doc.to_xml();
assert_eq!(output, r#"<library><book id="b2">Neuromancien</book></library>"#);
```

### 3. Lecture en Flux Sans Arbre

`roxmltree` construit toujours un arbre. Avec `oxml`, `Reader::next_borrowed()` produit des `BorrowedEvent<'a>` sans en construire ; le texte et les valeurs d'attributs empruntent l'entrée quand elle les contient tels quels :

```rust
use oxml::stream::{BorrowedEvent, Reader};

let mut reader = Reader::new("<items><item id='1'>Data</item></items>")?;
while let Some(event) = reader.next_borrowed()? {
    if let BorrowedEvent::StartElement { name, .. } = event {
        println!("Élément : {}", name.local);
    }
}
```
