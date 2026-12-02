---
name: "oxml"
short_name: "OXML"
title: "Protocole de Contexte de Modèle (oxml-mcp) — oxml"
description: "Dotez les assistants IA d'outils natifs d'analyse XML, requêtes XPath et validation XSD."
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
translation_key: "mcp"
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
cur_install: ""
cur_cli: ""
cur_xpath: ""
cur_wasm: ""
cur_mcp: " aria-current=\"page\""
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

<h2 id="transports">Transports</h2>

`oxml-mcp` sert MCP `2026-07-28` (sans état, avec `server/discover`) et `2025-11-25`, ainsi que les révisions antérieures jusqu'à `2024-11-05` sur demande, par trois transports :

1. **Standard I/O (`stdio`) :** le mode par défaut (`oxml-mcp`), pour les clients qui lancent le serveur en sous-processus.
2. **Streamable HTTP :** `oxml-mcp --transport streamable-http --host 127.0.0.1 --port 8000`, servi sur `/mcp`.
3. **HTTP+SSE :** `oxml-mcp --transport sse --port 8001`, le transport `2024-11-05`, déprécié par la spécification et conservé pour les hôtes qui l'attendent encore.

Les transports HTTP écoutent sur l'interface de bouclage sauf si `--host` en décide autrement, et ils n'authentifient pas.

## Conformité

Chaque modification d'`oxml-mcp` est vérifiée en CI contre MCP `2026-07-28` par [passmcp](https://github.com/sebastienrousseau/passmcp), sur stdio et streamable HTTP.
