---
title: "Protocole de Contexte de Modèle (oxml-mcp) — oxml"
description: "Dotez les assistants IA d'outils natifs d'analyse XML, requêtes XPath et validation XSD."
keywords: "parseur rust xml, xpath 1.0, oxml, zero code unsafe, schema xml, webassembly xml, mcp xml"
date: "2026-10-04"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "mcp"
eyebrow: "Documentation"
headline: "oxml-mcp — Serveur Model Context Protocol"
lead: "Capacités XML transparentes pour Claude Desktop, Cursor, Gemini CLI et agents autonomes."
prev_href: "/fr/xpath/"
prev_label: "XPath 1.0"
next_href: "/fr/wasm/"
next_label: "WebAssembly"
toc_1: "Outils Agent"
toc_1_id: "tools"
toc_2: "Configuration"
toc_2_id: "config"
toc_3: "Transports"
toc_3_id: "transports"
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
side_5_cur: " aria-current=\"page\""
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

<h2 id="tools">Outils Agent</h2>

`oxml-mcp` expose cinq outils structurés pour les modèles de langage :

- **`xml_check`** : Indique si un document est bien formé, avec la ligne et la colonne s'il ne l'est pas.
- **`xml_format`** : Mise en forme avec indentation configurable (en espaces) et style des éléments vides (`self-closing`, `spaced`, `expanded`), ou minification.
- **`xml_inspect`** : Résume la forme d'un document : élément racine, profondeur maximale, chaque nom d'élément avec son nombre, et les espaces de noms utilisés.
- **`xml_query`** : Évalue une expression XPath 1.0, avec des liaisons d'espaces de noms facultatives, et renvoie les valeurs trouvées, ou le nombre, la chaîne ou le booléen calculé.
- **`xml_validate`** : Valide selon un schéma XML (XSD) et renvoie chaque violation avec le chemin de l'élément concerné.

<h2 id="config">Configuration</h2>

Ajoutez `oxml-mcp` à votre configuration `claude_desktop_config.json` :

```json
{
  "mcpServers": {
    "oxml": {
      "command": "oxml-mcp",
      "args": []
    }
  }
}
```

À partir de la version 0.0.23, `oxml-mcp --completions bash`, `zsh` ou `fish` affiche un script de complétion et `oxml-mcp --manpage` une page de manuel.

<h2 id="transports">Transports</h2>

`oxml-mcp` sert MCP `2026-07-28` (sans état, avec `server/discover`) et `2025-11-25`, ainsi que les révisions antérieures jusqu'à `2024-11-05` sur demande, par trois transports :

1. **Standard I/O (`stdio`) :** le mode par défaut (`oxml-mcp`), pour les clients qui lancent le serveur en sous-processus.
2. **Streamable HTTP :** `oxml-mcp --transport streamable-http --host 127.0.0.1 --port 8000`, servi sur `/mcp`.
3. **HTTP+SSE :** `oxml-mcp --transport sse --port 8001`, le transport `2024-11-05`, déprécié par la spécification et conservé pour les hôtes qui l'attendent encore.

Les transports HTTP écoutent sur l'interface de bouclage sauf si `--host` en décide autrement, et ils n'authentifient pas.

## Conformité

Chaque modification d'`oxml-mcp` est vérifiée en CI contre MCP `2026-07-28` par [passmcp](https://github.com/sebastienrousseau/passmcp), sur stdio et streamable HTTP.
