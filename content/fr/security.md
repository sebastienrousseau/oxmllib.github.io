---
title: "Architecture de sécurité & Modèle de menaces — oxml"
description: "Zéro code unsafe, limites d'expansion d'entités W3C, protection contre XXE et fuzzing continu."
keywords: "sécurité rust xml, xxe rust, billion laughs rust, forbid unsafe code, sécurité parseur xml"
date: "2026-10-06"
layout: "doc"
language: "fr"
schema: "page"
changefreq: "weekly"
translation_key: "security"
eyebrow: "Assurance & Durcissement"
headline: "Architecture de sécurité & Modèle de menaces"
lead: "Conçu dès l'origine pour la sécurité mémoire : #![forbid(unsafe_code)], protections actives contre XXE et attaques Billion Laughs, et fuzzing continu automatisé."
prev_href: "/fr/conformance/"
prev_label: "Conformité W3C"
next_href: "/fr/migrate-lxml/"
next_label: "Migration depuis lxml"
toc_1: "Garanties de sécurité mémoire"
toc_1_id: "memory-safety"
toc_2: "Attaques XML & Atténuation"
toc_2_id: "threat-model"
toc_3: "Fuzzing & Divulgation responsable"
toc_3_id: "fuzzing-policy"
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
favicon: "https://cloudcdn.pro/oxml/v1/favicon.ico"
logo: "https://cloudcdn.pro/oxml/v1/logos/oxml.svg"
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
software_version: "0.0.20"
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
side_7_label: "Schéma XML"
side_7_url: "/fr/schema/"
side_8_label: "Architecture"
side_8_url: "/fr/architecture/"
side_9_label: "Comparatif des bibliothèques"
side_9_url: "/fr/compare/"
side_10_label: "Benchmarks"
side_10_url: "/fr/benchmarks/"
side_11_label: "Conformité"
side_11_url: "/fr/conformance/"
side_12_label: "Sécurité"
side_12_url: "/fr/security/"
side_13_label: "Migration depuis lxml"
side_13_url: "/fr/migrate-lxml/"
side_14_label: "Migration depuis roxmltree"
side_14_url: "/fr/migrate-roxmltree/"
side_15_label: "Livre de recettes"
side_15_url: "/fr/cookbook/"
side_16_label: "Bac à sable"
side_16_url: "/fr/playground/"
side_17_label: "Accessibilité"
side_17_url: "/fr/accessibility/"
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
side_12_cur: " aria-current=\"page\""
side_13_cur: ""
side_14_cur: ""
side_15_cur: ""
side_16_cur: ""
side_17_cur: ""
---

<h2 id="memory-safety">Garanties de sécurité mémoire : Zéro code unsafe</h2>

<p>Historiquement, les bibliothèques XML écrites en C/C++ (notamment <code>libxml2</code> et <code>Expat</code>) ont été exposées à des vulnérabilités de corruption mémoire : dépassements de tampon, utilisation après libération (use-after-free) et calculs de pointeurs invalides.</p>

<p><code>oxml</code> garantit la sécurité mémoire à la compilation :</p>

<ul>
  <li><strong><code>#![forbid(unsafe_code)]</code> :</strong> Règle absolue déclarée à la racine de chacun des crates. L'insertion d'un bloc <code>unsafe</code> bloque immédiatement la compilation.</li>
  <li><strong>Arène générationnelle sécurisée :</strong> Les durées de vie des nœuds sont encapsulées dans le conteneur du document. Les relations entre nœuds reposent sur des index générationnels sans pointeurs bruts.</li>
  <li><strong>Aucune dépendance tierce par défaut :</strong> Avec ses fonctionnalités par défaut, <code>oxml</code> ne dépend que de la bibliothèque standard de Rust (et de <code>core</code>/<code>alloc</code> en <code>no_std</code>). Les fonctionnalités optionnelles <code>async</code>, <code>tracing</code> et <code>libm</code> ajoutent chacune une dépendance.</li>
</ul>

<h2 id="threat-model">Atténuation des attaques XML & Modèle de menaces</h2>

<p>Des documents XML malveillants peuvent tenter de saturer le processeur ou d'exfiltrer des fichiers système. <code>oxml</code> intègre des défenses déterministes par défaut :</p>

<div class="matrix-table-wrapper">
  <table class="matrix-table">
    <thead>
      <tr>
        <th scope="col">Type de vulnérabilité</th>
        <th scope="col">Vecteur d'attaque</th>
        <th scope="col">Stratégie d'atténuation dans oxml</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row"><strong>Injection XXE (CWE-611)</strong></th>
        <td>DTD externes et entités <code>SYSTEM</code> tentant de lire des fichiers locaux (<code>/etc/passwd</code>) ou d'émettre des requêtes SSRF.</td>
        <td class="matrix-badge-pass"><strong>Désactivé par défaut.</strong> Aucun accès réseau ni lecture de système de fichiers n'est exécuté durant le parsing.</td>
      </tr>
      <tr>
        <th scope="row"><strong>Attaque Billion Laughs (CWE-776)</strong></th>
        <td>Expansion exponentielle d'entités internes récursives saturant la mémoire vive.</td>
        <td class="matrix-badge-pass"><strong>Profondeur bornée.</strong> L'expansion d'entités peut s'imbriquer sur 10 niveaux (<code>Limits::max_entity_depth</code>), et un document peut produire au plus 10 000 000 caractères d'expansion (<code>Limits::max_entity_expansion</code>). Le dépassement de l'une ou l'autre limite arrête l'analyse avec <code>ErrorKind::EntityLimitExceeded</code>.</td>
      </tr>
      <tr>
        <th scope="row"><strong>Dépassement de pile</strong></th>
        <td>Documents XML contenant des milliers de balises imbriquées pour saturer la pile d'exécution.</td>
        <td class="matrix-badge-pass"><strong>Profondeur maximale fixée.</strong> La profondeur d'imbrication des éléments est bornée par <code>Limits::max_depth</code> (256 par défaut), et son dépassement renvoie <code>ErrorKind::DepthLimitExceeded</code>.</td>
      </tr>
    </tbody>
  </table>
</div>

<h2 id="fuzzing-policy">Fuzzing continu & Politique de divulgation</h2>

<h3>Bancs de tests automatisés (Fuzzing)</h3>
<p>Le parseur, le lecteur en flux, le moteur XPath et le validateur de schémas sont soumis au fuzzing avec <code>cargo-fuzz</code> (LLVM libFuzzer) à chaque pull request et à chaque push sur <code>main</code> : huit cibles de 300 secondes chacune dans <code>oxml</code> (analyse, analyse sous limites, lecteur en flux sur entrée complète et découpée, parcours de l'arbre, mutation, compilation et évaluation XPath), et l'analyse et la validation de schémas dans <code>xmlschema</code>. Chaque cible part de graines versionnées, dont les entrées sur lesquelles elle a déjà échoué, avec un dictionnaire XML, et la CI conserve le corpus d'une exécution à l'autre.</p>

<h3>Divulgation responsable des vulnérabilités</h3>
<p>Pour signaler une anomalie de sécurité ou un cas d'épuisement de ressources :</p>

<ol>
  <li><strong>Signalement privé :</strong> Déposez un signalement de vulnérabilité privé via <a href="https://github.com/sebastienrousseau/oxml/security/advisories/new">GitHub Security Advisories</a>, le canal que donne <a href="https://github.com/sebastienrousseau/oxml/blob/main/SECURITY.md"><code>SECURITY.md</code></a>. N'ouvrez pas de ticket public.</li>
  <li><strong>Délais :</strong> Accusé de réception sous <strong>72 heures</strong>, puis un correctif ou une évaluation écrite sous <strong>90 jours</strong>. Un signalement fondé est crédité dans l'avis de sécurité, sauf demande contraire.</li>
</ol>
