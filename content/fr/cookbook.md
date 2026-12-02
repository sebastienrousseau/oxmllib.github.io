---
name: "oxml"
short_name: "OXML"
title: "Livre de Recettes XML pour la Production — Modèles & Bonnes Pratiques"
description: "Recettes pour le traitement XML : lecture en flux de grands documents, protection contre Billion Laughs et résolution d'espaces de noms."
keywords: "recettes xml rust, streaming xml rust, billion laughs rust, espaces de noms xpath, modeles oxml"
author: "Sebastien Rousseau"
date: "2026-10-05"
layout: "doc"
language: "fr"
lang_code: "FR"
lang_change: "Changer de langue"
schema: "page"
changefreq: "weekly"
copyright_year: "2026"
translation_key: "cookbook"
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
label_nav: "Principal"
label_langs: "Langue"
label_theme: "Thème"
label_theme_system: "Système"
label_theme_light: "Clair"
label_theme_dark: "Sombre"
label_docs: "Documentation"
label_footer_nav: "Documentation"
label_made_with: "Créé avec SSG"
label_docs_nav: "Rubriques de la documentation"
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
cur_cookbook: " aria-current=\"page\""
cur_playground: ""
cur_compare: ""
cur_benchmarks: ""
cur_security: ""
form_origin: "https://oxmllib.com"
screenshot_alt: "Le livre de recettes oxml présentant des modèles en Rust pur sécurisé."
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

// Charge utile malveillante : « Billion Laughs », dix niveaux d'expansion par dix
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
