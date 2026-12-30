---
title: "Migration depuis Python lxml vers oxml — oxml"
description: "Guide étape par étape pour migrer de Python lxml et libxml2 vers la sécurité mémoire de Rust, la lecture en flux et XPath 1.0."
keywords: "migration lxml rust, alternative lxml rust, python xml vers rust, oxml vs lxml, xml pur rust, libxml2 rust"
date: "2026-10-05"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "migrate-lxml"
eyebrow: "Guide de Migration"
headline: "Migration depuis Python lxml vers oxml"
lead: "Faites évoluer vos flux XML du wrapper C libxml2 vers la sécurité mémoire du Rust pur, la lecture en flux et un parallélisme sans GIL."
prev_href: "/fr/security/"
prev_label: "Sécurité"
next_href: "/fr/migrate-roxmltree/"
next_label: "Migration depuis roxmltree"
toc_1: "Pourquoi migrer ?"
toc_1_id: "pourquoi-migrer"
toc_2: "Correspondance des Concepts"
toc_2_id: "correspondance-concepts"
toc_3: "Comparaisons de Code"
toc_3_id: "comparaisons-code"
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
side_14_cur: " aria-current=\"page\""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="pourquoi-migrer">Pourquoi migrer ?</h2>

En Python, `lxml` a longtemps dominé en encapsulant les bibliothèques C `libxml2` et `libxslt`. Cependant, les exigences modernes de production ont évolué :

1. **Sécurité Mémoire :** `libxml2` a subi de nombreuses failles CVE (dépassements de tampon, use-after-free). `oxml` applique `#![forbid(unsafe_code)]` en Rust pur sans compromis, ce qui exclut cette classe de bogues ; l'épuisement de ressources est borné par `Limits`, et les avis corrigés à ce jour figurent sur la [page sécurité](/fr/security/#advisories).
2. **Parallélisme Réel (Sans GIL) :** `lxml` est restreint par le Global Interpreter Lock de Python. Les structures d'`oxml` (`Document`, `XPath`) implémentent `Send` et `Sync`, permettant un traitement multi-cœur fluide avec Rayon ou Tokio.
3. **Compilation Croisée Sans Dépendance C :** Aucun en-tête C requis (`libxml2-dev`), aucun compilateur externe, fonctionnement identique sous macOS, Linux (glibc/musl) et Windows.
4. **Prise en Charge WebAssembly :** `oxml` compile directement en WebAssembly (`oxml-wasm`), assurant la parité d'exécution sur le web et dans Cloudflare Workers.

<h2 id="correspondance-concepts">Correspondance des Concepts</h2>

| Python `lxml.etree` | Écosystème Rust `oxml` | Avantage Clé |
| :--- | :--- | :--- |
| `etree.fromstring(xml)` | `oxml::parse(xml)` | Arène générationnelle rapide et compacte |
| `etree.parse(file)` | `oxml::stream::Reader::from_reader(f)` | Mémoire bornée par la plus grande construction (34 722 octets mesurés sur un document de 1,9 Mo) |
| `tree.xpath("//book/text()")` | `XPath::compile("//book/text()")?.evaluate(&doc)` | Moteur XPath 1.0 complet avec raccourci entier $O(1)$ |
| `XPath(expr)(tree)` | `oxml::XPath::compile(expr)?` | Expression précompilée partageable entre threads |
| `etree.iterparse(...)` | `reader.next_borrowed()` | Texte emprunté au tampon du lecteur quand il y figure tel quel |
| `etree.tostring(el)` | `doc.to_xml_with(SerialiseOptions { .. })` | Indentation, minification et balises vides personnalisables |
| `etree.XMLSchema(xsd).validate(doc)` | `xmlschema::validate(&doc, &schema)` | Validateur XSD en Rust pur (96,1 % conformité W3C) |
| Scripts d'agents LLM sur mesure | `oxml-mcp` | 5 outils MCP natifs pour Claude, Cursor et agents IA |

<h2 id="comparaisons-code">Comparaisons de Code</h2>

### 1. Analyse et Requêtes XPath

En Python avec `lxml` :

```python
from lxml import etree

xml = """<catalog>
    <book id="bk101"><title>Dune</title><price>19.95</price></book>
    <book id="bk102"><title>Fondation</title><price>15.95</price></book>
</catalog>"""

root = etree.fromstring(xml.encode("utf-8"))
titles = root.xpath("//book[price > 18]/title/text()")
print(titles)  # ['Dune']
```

En Rust avec `oxml` :

```rust
use oxml::{parse, XPath};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let xml = r#"<catalog>
        <book id="bk101"><title>Dune</title><price>19.95</price></book>
        <book id="bk102"><title>Fondation</title><price>15.95</price></book>
    </catalog>"#;

    let doc = parse(xml)?;
    let xpath = XPath::compile("//book[price > 18]/title/text()")?;
    let titles = xpath.evaluate(&doc);
    assert_eq!(titles.to_str(&doc), "Dune");
    Ok(())
}
```

### 2. Flux à Haute Performance et Mémoire Bornée

En Python, `iterparse` impose un appel systématique à `elem.clear()` pour éviter les fuites mémoire :

```python
for event, elem in etree.iterparse(file_obj, tag="item"):
    process(elem)
    elem.clear()  # Requis pour libérer la mémoire en C
```

En Rust avec `oxml`, aucun arbre n'est construit, il n'y a donc rien à libérer ; la mémoire est bornée par la plus grande construction (et, depuis la version 0.0.22, par une table de noms vidée au-delà de 4 096 entrées) :

```rust
use oxml::stream::{BorrowedEvent, Reader};
use std::{fs::File, io::BufReader};

let file = BufReader::new(File::open("feed.xml")?);
let mut reader = Reader::from_reader(file)?;
while let Some(event) = reader.next_borrowed()? {
    if let BorrowedEvent::StartElement { name, .. } = event {
        if name.local == "item" {
            // Aucun arbre n'est construit : rien à libérer.
        }
    }
}
```

### 3. Validation de Schémas XML (XSD)

En Python avec `lxml` :

```python
schema = etree.XMLSchema(etree.parse("schema.xsd"))
doc = etree.parse("document.xml")
is_valid = schema.validate(doc)
if not is_valid:
    print(schema.error_log)
```

En Rust avec `xmlschema` :

```rust
use xmlschema::{parse_schema, validate};

let schema = parse_schema(&std::fs::read_to_string("schema.xsd")?)?;
let doc = oxml::parse(&std::fs::read_to_string("document.xml")?)?;
let report = validate(&doc, &schema);

if report.is_valid() {
    println!("Document strictement valide !");
} else {
    for violation in &report.violations {
        eprintln!("{violation}");
    }
}
```
