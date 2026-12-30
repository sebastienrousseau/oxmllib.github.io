---
title: "Livre de Recettes XML pour la Production — Modèles & Bonnes Pratiques"
description: "Recettes pour le traitement XML : lecture en flux de grands documents, protection contre Billion Laughs et résolution d'espaces de noms."
keywords: "recettes xml rust, streaming xml rust, billion laughs rust, espaces de noms xpath, modeles oxml"
date: "2026-10-05"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "cookbook"
eyebrow: "Modèles de Production"
headline: "Livre de Recettes XML de Production"
lead: "Modèles architecturaux testés sur le terrain pour le streaming haute performance, la mémoire bornée et la sécurité."
prev_href: "/fr/migrate-roxmltree/"
prev_label: "Migration depuis roxmltree"
next_href: "/fr/playground/"
next_label: "Bac à sable"
toc_1: "Lecture en Flux de Grands Documents"
toc_1_id: "streaming"
toc_2: "Protection Déni de Service"
toc_2_id: "security"
toc_3: "Traversée d'Espaces de Noms"
toc_3_id: "namespaces"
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
side_15_cur: ""
side_16_cur: " aria-current=\"page\""
side_17_cur: ""
side_18_cur: ""
---

<h2 id="streaming">Lecture en Flux de Grands Documents</h2>

Lors du traitement de jeux de données XML de plusieurs gigaoctets (dumps Wikipédia, flux OpenStreetMap ou journaux de transactions financières), construire un arbre en mémoire coûte une mémoire proportionnelle au document.

`oxml` propose `Reader::from_reader`, qui lit un `std::io::BufRead` tampon par tampon et ne conserve que la construction en cours, et `next_borrowed()`, qui produit des événements dont le texte et les valeurs d'attributs empruntent ce tampon quand l'entrée les contient tels quels. Les noms sont résolus et possédés. Lire en flux n'est pas plus rapide qu'analyser ; c'est un échange de temps contre de la mémoire.

### Modèle : Compter des Enregistrements en Flux

```rust
use oxml::stream::{BorrowedEvent, Reader};
use std::fs::File;
use std::io::BufReader;

fn process_large_dump(path: &str) -> Result<usize, Box<dyn std::error::Error>> {
    let file = BufReader::with_capacity(64 * 1024, File::open(path)?);
    let mut reader = Reader::from_reader(file)?;
    let mut total_records = 0;
    let mut in_record = false;

    while let Some(event) = reader.next_borrowed()? {
        match event {
            BorrowedEvent::StartElement { name, .. } if name.local == "record" => {
                in_record = true;
                total_records += 1;
            }
            BorrowedEvent::Text(content) if in_record => {
                // `content` emprunte le tampon du lecteur, sauf si une
                // entité ou une section CDATA l'a réécrit.
                if content.contains("CRITICAL_ALERT") {
                    println!("Alerte détectée dans l'enregistrement #{total_records}");
                }
            }
            BorrowedEvent::EndElement { name, .. } if name.local == "record" => {
                in_record = false;
            }
            _ => {}
        }
    }

    Ok(total_records)
}
```

<h2 id="security">Protection Déni de Service</h2>

Les attaques par expansion d'entités XML (« Billion Laughs » et explosion quadratique) imbriquent des entités DTD pour que quelques centaines d'octets d'entrée se développent jusqu'à épuiser la mémoire de l'hôte.

### Atténuation Billion Laughs

`oxml` neutralise les attaques par déni de service par conception :

1. **Budget d'expansion des entités :** l'expansion est bornée par document (`Limits::max_entity_expansion`) et en imbrication (`Limits::max_entity_depth`) ; un dépassement échoue avec `ErrorKind::EntityLimitExceeded`.
2. **Plafond de profondeur :** l'imbrication des éléments est bornée (`Limits::max_depth`, 256 par défaut), si bien qu'un document profond ne peut pas faire déborder la pile.

```rust
use oxml::{parse, ErrorKind};

// Charge utile malveillante : « Billion Laughs », neuf niveaux d'expansion par dix
let attack_xml = r#"<?xml version="1.0"?>
<!DOCTYPE lolz [
 <!ENTITY lol "lol">
 <!ENTITY lol2 "&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;&lol;">
 <!ENTITY lol3 "&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;&lol2;">
 <!ENTITY lol4 "&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;&lol3;">
 <!ENTITY lol5 "&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;&lol4;">
 <!ENTITY lol6 "&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;&lol5;">
 <!ENTITY lol7 "&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;&lol6;">
 <!ENTITY lol8 "&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;&lol7;">
 <!ENTITY lol9 "&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;&lol8;">
]>
<root>&lol9;</root>"#;

// Le budget d'expansion de `Limits` l'arrête par une erreur, sans emballement mémoire.
let err = parse(attack_xml).unwrap_err();
assert_eq!(err.kind, ErrorKind::EntityLimitExceeded);
```

<h2 id="namespaces">Traversée d'Espaces de Noms</h2>

En XML 1.0, les éléments sans préfixe d'un document avec espace de noms appartiennent à l'espace par défaut (`xmlns="http://example.com/ns"`). Selon la spécification W3C XPath 1.0, les noms non préfixés dans une expression XPath ne correspondent **qu'aux** éléments sans espace de noms.

### Le Problème dans les Outils Hérités

Avec `lxml` ou les outils standards, interroger un document ayant un espace de noms par défaut avec `//entry` retourne 0 résultat, déroutant les développeurs :

```xml
<feed xmlns="http://www.w3.org/2005/Atom">
  <entry><title>Hello</title></entry>
</feed>
```

### La Solution oxml

Liez un préfixe explicite à l'URI de l'espace de noms. L'outil `oxml-cli` ainsi que l'API Rust permettent de lier des préfixes stables :

#### Approche CLI :
```bash
oxml query -n atom=http://www.w3.org/2005/Atom \
  -t '//atom:entry/atom:title' feed.xml
```

#### Approche API Rust :
```rust
use oxml::{parse, XPath};

let xml = r#"<feed xmlns="http://www.w3.org/2005/Atom"><title>Release</title></feed>"#;
let doc = parse(xml)?;

let atom = [("atom", "http://www.w3.org/2005/Atom")];
let title = XPath::compile_with_namespaces("//atom:title", &atom)?;
assert_eq!(title.evaluate(&doc).to_str(&doc), "Release");

// Sans préfixe, `title` ne correspond qu'aux éléments sans espace de noms :
assert_eq!(XPath::compile("count(//title)")?.evaluate(&doc).to_number(&doc), 0.0);
```

## Validation avec Schéma XML (XSD)

Validez vos documents par rapport aux définitions d'entreprise XSD dans vos flux CI/CD :

```rust
use xmlschema::{parse_schema, validate};

let schema = parse_schema(&std::fs::read_to_string("schema.xsd")?)?;
let doc = oxml::parse(&std::fs::read_to_string("incoming.xml")?)?;

let report = validate(&doc, &schema);
if report.is_valid() {
    println!("Le document est conforme au schéma.");
} else {
    for violation in &report.violations {
        eprintln!("Erreur de validation en {} : {}", violation.path, violation.message);
    }
}
```
