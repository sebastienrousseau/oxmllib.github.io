---
title: "Architecture Zéro Unsafe — oxml"
description: "Sous le capot : comment oxml garantit la sécurité mémoire, l'arène générationnelle et l'accélération SWAR."
keywords: "parseur rust xml, xpath 1.0, oxml, zero code unsafe, schema xml, webassembly xml, mcp xml"
date: "2026-10-04"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "architecture"
eyebrow: "Documentation"
headline: "Architecture Zéro Unsafe"
lead: "Conçu pour la sécurité mémoire maximale : `#![forbid(unsafe_code)]`, arène DOM et balayage SWAR."
prev_href: "/fr/schema/"
prev_label: "Schéma XML"
next_href: "/fr/compare/"
next_label: "Comparatif des bibliothèques"
toc_1: "Règle Zéro Unsafe"
toc_1_id: "zero-unsafe"
toc_2: "Allocation en Arène"
toc_2_id: "arena"
toc_3: "Accélération SWAR"
toc_3_id: "swar"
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
side_9_cur: " aria-current=\"page\""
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

<h2 id="zero-unsafe">Règle Zéro Unsafe</h2>

`oxml` applique strictement `#![forbid(unsafe_code)]` à la racine de tous les crates de l'espace de travail. Zéro exception :

- Zéro arithmétique de pointeurs bruts
- Zéro transmute non vérifié
- Zéro accès non contrôlé aux tranches

Toutes les vérifications de bornes sont garanties au niveau du compilateur.

<h2 id="arena">Allocation en Arène</h2>

`oxml::Document` repose sur une arène de nœuds à recyclage générationnel :

- **Accès O(1) :** Les nœuds sont référencés par des identifiants `NodeId` compacts et copiables.
- **Recyclage Générationnel :** Les suppressions incrémentent un compteur de génération, évitant toute corruption de mémoire.
- **Localité de Cache :** Stockage contigu en mémoire maximisant l'efficacité des caches L1/L2 du processeur.

<h2 id="swar">Accélération SWAR</h2>

Le balayage rapide de délimiteurs s'appuie sur la technique SWAR (SIMD Within A Register) par blocs de 8 octets, doublant le débit sans aucune instruction unsafe.

## Architecture de l'Écosystème

L'écosystème `oxml` est articulé en crates découplés partageant le même cœur sécurisé :

<figure class="diagram-card">
  <svg viewBox="0 0 800 400" width="800" height="400" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="arch-diag1-fr-title arch-diag1-fr-desc">
    <title id="arch-diag1-fr-title">Diagramme d'Architecture de l'Écosystème oxml</title>
    <desc id="arch-diag1-fr-desc">Diagramme illustrant le moteur central oxml (Analyseur, DOM, XPath 1.0) se ramifiant en cinq crates d'intégrations et outils : oxml-cli, oxml-wasm, oxml-mcp, oxml-lsp et xmlschema ; oxml-json, une valeur et un analyseur JSON sans dépendance, sert oxml-lsp.</desc>
    <defs>
      <marker id="arrow-fr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ink-soft)" />
      </marker>
    </defs>
    <!-- Background Frame for Toolchain -->
    <rect x="20" y="160" width="760" height="220" rx="12" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="40" y="188" font-family="var(--sans)" font-size="12" font-weight="700" letter-spacing="0.06em" fill="var(--ink-muted)">INTÉGRATIONS &amp; OUTILS</text>
    <!-- Core Engine Box -->
    <rect x="250" y="24" width="300" height="84" rx="10" fill="var(--surface)" stroke="var(--accent)" stroke-width="2" />
    <text x="400" y="50" font-family="var(--sans)" font-size="11" font-weight="700" letter-spacing="0.08em" fill="var(--accent)" text-anchor="middle">CŒUR SÉCURISÉ</text>
    <text x="400" y="74" font-family="var(--mono)" font-size="18" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml</text>
    <text x="400" y="94" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Analyseur · DOM Générationnel · XPath 1.0</text>
    <!-- Trunk Line & Distributor -->
    <line x1="400" y1="108" x2="400" y2="135" stroke="var(--ink-soft)" stroke-width="2" />
    <line x1="150" y1="135" x2="650" y2="135" stroke="var(--ink-soft)" stroke-width="2" />
    <!-- Drops to Row 1 -->
    <line x1="150" y1="135" x2="150" y2="204" stroke="var(--ink-soft)" stroke-width="2" marker-end="url(#arrow-fr)" />
    <line x1="400" y1="135" x2="400" y2="204" stroke="var(--ink-soft)" stroke-width="2" marker-end="url(#arrow-fr)" />
    <line x1="650" y1="135" x2="650" y2="204" stroke="var(--ink-soft)" stroke-width="2" marker-end="url(#arrow-fr)" />
    <!-- Drop lines to Row 2 -->
    <line x1="150" y1="265" x2="150" y2="294" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="3 3" marker-end="url(#arrow-fr)" />
    <line x1="400" y1="265" x2="400" y2="294" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="3 3" marker-end="url(#arrow-fr)" />
    <line x1="650" y1="265" x2="650" y2="294" stroke="var(--ink-soft)" stroke-width="2" stroke-dasharray="3 3" marker-end="url(#arrow-fr)" />
    <!-- Row 1 Cards -->
    <rect x="40" y="205" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="150" y="228" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-cli</text>
    <text x="150" y="248" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Terminal &amp; CI/CD</text>
    <rect x="290" y="205" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="400" y="228" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-wasm</text>
    <text x="400" y="248" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">WebAssembly Navigateur</text>
    <rect x="540" y="205" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="650" y="228" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-mcp</text>
    <text x="650" y="248" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">JSON-RPC Agents IA</text>
    <!-- Row 2 Cards -->
    <rect x="40" y="295" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="150" y="318" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-lsp</text>
    <text x="150" y="338" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Serveur de Langage IDE</text>
    <rect x="290" y="295" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="400" y="318" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">oxml-json</text>
    <text x="400" y="338" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Valeur et analyseur JSON-RPC</text>
    <rect x="540" y="295" width="220" height="60" rx="8" fill="var(--surface)" stroke="var(--line)" stroke-width="1" />
    <text x="650" y="318" font-family="var(--mono)" font-size="14" font-weight="700" fill="var(--ink)" text-anchor="middle">xmlschema</text>
    <text x="650" y="338" font-family="var(--sans)" font-size="12" fill="var(--ink-soft)" text-anchor="middle">Validation XSD W3C</text>
  </svg>
  <figcaption class="diagram-caption">Figure 1 : Architecture modulaire partageant le cœur sécurisé zéro-unsafe.</figcaption>
  <details class="diagram-details"><summary>Voir le code Mermaid</summary><pre class="highlight language-mermaid"><code class="language-mermaid">graph TD
  subgraph Core["Cœur Sécurisé"]
    OXML["oxml&lt;br/&gt;(Analyseur, DOM, XPath 1.0)"]
  end
  subgraph Toolchain["Intégrations &amp; Outils"]
    CLI["oxml-cli&lt;br/&gt;(Terminal &amp; CI/CD)"]
    WASM["oxml-wasm&lt;br/&gt;(WebAssembly Navigateur)"]
    MCP["oxml-mcp&lt;br/&gt;(JSON-RPC Agents IA)"]
    LSP["oxml-lsp&lt;br/&gt;(Serveur de Langage IDE)"]
    JSON["oxml-json&lt;br/&gt;(Valeur et analyseur JSON-RPC)"]
    XSD["xmlschema&lt;br/&gt;(Validation XSD W3C)"]
  end
  OXML --&gt; CLI
  OXML --&gt; WASM
  OXML --&gt; MCP
  OXML --&gt; LSP
  JSON --&gt; LSP
  OXML --&gt; XSD</code></pre></details>
</figure>

## Lecture en Flux par Événements Empruntés

Pour les traitements où la mémoire compte plus que la vitesse. Lire des événements n'est pas plus rapide que construire un arbre ; c'est un échange de temps contre de la mémoire :

- `Reader::from_reader` lit un `std::io::BufRead` tampon par tampon et ne conserve que la construction en cours de lecture et ce qui reste ouvert autour, si bien qu'un document plus grand que la mémoire reste lisible. La mémoire est bornée par la plus grande construction, plafonnée par `Limits::max_construct_bytes` ; depuis la version 0.0.22, le lecteur vide aussi sa table de noms et son cache d'entités entre les événements au-delà de 4 096 entrées, si bien que les documents aux nombreux noms distincts restent bornés (GHSA-jxm2-mmgm-ggm5).
- `Reader::next_borrowed()` produit des événements `BorrowedEvent<'a>` dont le texte, les valeurs d'attributs, les commentaires et les instructions de traitement empruntent le tampon du lecteur quand l'entrée les contient tels quels. Une entité développée ou une section `CDATA` fusionnée est possédée, et les noms le sont toujours, car ils sont résolus selon les espaces de noms en vigueur.
- Mesuré sur un document de 185 Ko et un de 1 929 Ko, le lecteur a conservé 34 722 octets dans les deux cas.

<figure class="diagram-card">
  <svg viewBox="0 0 800 370" width="800" height="370" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="arch-diag2-fr-title arch-diag2-fr-desc">
    <title id="arch-diag2-fr-title">Diagramme de Séquence de la Lecture en Flux</title>
    <desc id="arch-diag2-fr-desc">Diagramme de séquence de la lecture en flux : une source d'octets remplit le tampon du lecteur, qui ne conserve que la construction en cours ; un BorrowedEvent emprunte le texte présent tel quel ; l'application l'inspecte ; libérer l'événement permet au lecteur de passer à la construction suivante.</desc>
    <defs>
      <marker id="seq-arrow-fr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)" />
      </marker>
      <marker id="ret-arrow-fr" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
        <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--ink-muted)" />
      </marker>
    </defs>
    <!-- Lifelines -->
    <line x1="110" y1="70" x2="110" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <line x1="300" y1="70" x2="300" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <line x1="500" y1="70" x2="500" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <line x1="690" y1="70" x2="690" y2="300" stroke="var(--line)" stroke-width="1.5" stroke-dasharray="4 4" />
    <!-- Participant Boxes -->
    <rect x="25" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="110" y="42" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Flux d'Entrée</text>
    <text x="110" y="58" font-family="var(--mono)" font-size="11" fill="var(--ink-muted)" text-anchor="middle">Source BufRead</text>
    <rect x="215" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--accent)" stroke-width="1.5" />
    <text x="300" y="42" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Tampon du Lecteur</text>
    <text x="300" y="58" font-family="var(--mono)" font-size="11" fill="var(--accent)" text-anchor="middle">Une construction</text>
    <rect x="415" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="500" y="42" font-family="var(--mono)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">BorrowedEvent&lt;&apos;a&gt;</text>
    <text x="500" y="58" font-family="var(--sans)" font-size="11" fill="var(--ink-muted)" text-anchor="middle">texte Cow&lt;str&gt;</text>
    <rect x="605" y="20" width="170" height="50" rx="8" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="690" y="42" font-family="var(--sans)" font-size="13" font-weight="700" fill="var(--ink)" text-anchor="middle">Application</text>
    <text x="690" y="58" font-family="var(--sans)" font-size="11" fill="var(--ink-muted)" text-anchor="middle">Logique Métier</text>
    <!-- Step 1: Stream -> Reader Buffer -->
    <circle cx="110" cy="115" r="10" fill="var(--accent)" />
    <text x="110" y="119" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--accent-ink)" text-anchor="middle">1</text>
    <line x1="125" y1="115" x2="294" y2="115" stroke="var(--accent)" stroke-width="2" marker-end="url(#seq-arrow-fr)" />
    <text x="210" y="107" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Lecture du tampon suivant</text>
    <!-- Step 2: Reader Buffer -> BorrowedEvent -->
    <circle cx="300" cy="165" r="10" fill="var(--accent)" />
    <text x="300" y="169" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--accent-ink)" text-anchor="middle">2</text>
    <line x1="315" y1="165" x2="494" y2="165" stroke="var(--accent)" stroke-width="2" marker-end="url(#seq-arrow-fr)" />
    <text x="405" y="157" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Emprunt du texte tel quel</text>
    <!-- Step 3: BorrowedEvent -> Application -->
    <circle cx="500" cy="215" r="10" fill="var(--accent)" />
    <text x="500" y="219" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--accent-ink)" text-anchor="middle">3</text>
    <line x1="515" y1="215" x2="684" y2="215" stroke="var(--accent)" stroke-width="2" marker-end="url(#seq-arrow-fr)" />
    <text x="600" y="207" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Inspection Balise / Attribut / Texte</text>
    <!-- Step 4: Application -> Reader Buffer -->
    <circle cx="690" cy="265" r="10" fill="var(--ink-muted)" />
    <text x="690" y="269" font-family="var(--sans)" font-size="11" font-weight="700" fill="var(--bg)" text-anchor="middle">4</text>
    <line x1="675" y1="265" x2="306" y2="265" stroke="var(--ink-muted)" stroke-width="2" stroke-dasharray="4 4" marker-end="url(#ret-arrow-fr)" />
    <text x="490" y="257" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink-muted)" text-anchor="middle">Libération, construction suivante</text>
    <!-- Memory Cap Banner -->
    <rect x="180" y="315" width="440" height="34" rx="6" fill="var(--surface-soft)" stroke="var(--line)" stroke-width="1" />
    <text x="400" y="337" font-family="var(--sans)" font-size="12" font-weight="600" fill="var(--ink)" text-anchor="middle">Mesuré : 34 722 octets pour 185 Ko comme pour 1 929 Ko</text>
  </svg>
  <figcaption class="diagram-caption">Figure 2 : Lecture en flux par événements empruntés ; la mémoire est bornée par la plus grande construction.</figcaption>
  <details class="diagram-details"><summary>Voir le code Mermaid</summary><pre class="highlight language-mermaid"><code class="language-mermaid">sequenceDiagram
  autonumber
  participant Stream as Flux d'Entrée (BufRead)
  participant Ring as Tampon du Lecteur
  participant Event as BorrowedEvent (Cow&lt;str&gt;)
  participant App as Logique Applicative
  Stream-&gt;&gt;Ring: Lecture du tampon suivant
  Ring-&gt;&gt;Event: Emprunt du texte tel quel
  Event-&gt;&gt;App: Inspection Balise / Attribut / Texte
  App--&gt;&gt;Ring: Libération, construction suivante</code></pre></details>
</figure>

