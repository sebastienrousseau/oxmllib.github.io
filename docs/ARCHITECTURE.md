<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Architecture

oxmllib.com is a static site. Every page is built ahead of time. The
playground runs oxml in the visitor's own browser, as WebAssembly.

## Build

```mermaid
flowchart TB
  C["Pages in content/"] --> K["Brand keys checked"]
  K --> B["ssg"]
  T["Lapis theme in _layouts/"] --> B
  P["Playground in static/assets/"] --> B
  B --> R["Post-build scripts"]
  R --> A["Audits"]
  A --> W["Cloudflare Workers"]
```

Figure 1. How the site is built. Arrows show the order of the steps. A failed
audit stops the build, so nothing is deployed.

Terms & units: ssg is the static site generator; brand keys are the names,
links and labels every page carries in its front matter; Workers are
Cloudflare's servers, which answer from the built files.

1. `scripts/brand_keys.py --check` fails if a page is out of step with
   `brand/en.yml` or `brand/fr.yml`.
2. `ssg` turns `content/` and `_layouts/` into `public/`.
3. `scripts/generate_llms.py` writes `llms.txt` and `llms-full.txt`, and
   `scripts/prune-output.py` removes what must not be published.
4. `ssg audit` and `scripts/check-seo.py` check the final files: accessibility
   rules, structured data, content security policy, links and addresses.

## The playground

`static/assets/playground.js` loads the oxml-wasm engine from
`static/assets/wasm/`. The engine is the published build, committed as it was
released. Its address carries `?v=<VERSION>`, so a cached copy of an old engine
is never used after a release. What a visitor types stays in the tab.

## Hosting

Cloudflare Workers serves `public/`. `worker/notFound.js` answers `/404` with a
404 status. A pull request from this repository deploys a preview, and `main`
deploys the live site. To roll back, redeploy an earlier commit of `main`.

## Decisions

The decisions that would otherwise be argued again are in [adr/](adr/README.md).
