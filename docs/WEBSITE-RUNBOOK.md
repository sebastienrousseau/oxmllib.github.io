# oxmllib.com Website Runbook

Domain: oxmllib.com · Repository: sebastienrousseau/oxmllib.github.io · Worker: oxmllib
Last verified: 2026-12-08

Part 2 of `WEBSITE-STANDARD.md`, filled for this site. Output directory:
`public`. Security contact:
`https://github.com/sebastienrousseau/oxml/security/advisories/new`.
Policy: `https://oxmllib.com/security/`. Retired paths: none.
Preview: `https://oxmllib-preview.team-rousseau-account.workers.dev/`.

## 1. Hosting and deploy
- [x] Workers named by product and type
  (2026-12-29: `oxmllib` is now `oxmllib-site` and `oxmllib-preview` is now
  `oxmllib-site-preview`; earlier entries use the old names.)
- [x] wrangler config: preview and env.production, route oxmllib.com/*
  (2026-12-08: `wrangler@4.168.0 deploy --dry-run` for `--env=""` and
  `--env=production` both read 145 files from `public/` and exit 0)
- [x] not_found_handling 404-page; html_handling auto-trailing-slash
  (2026-12-08, preview: `/no-such-page` 404 with "Page not found",
  `/404` and `/404/` 404 through `worker/notFound.js`, `/xpath` 307 to
  `/xpath/`)
- [x] Deploy workflow: dry run and preview on every pull request from
  this repository, production from main (2026-12-08: Deploy Cloudflare
  run 1 on `feat/v0.0.21` deployed the preview; `/` answers 200.
  2026-12-10: the preview moved from `feat/**` pushes to pull requests,
  as section 1 asks; forks and Dependabot get the dry run only, having
  no secrets. `public/` is built by CI, not committed, so the deploy
  job logs the SHA-256 of every file it uploads, all but
  `sbom.cdx.json`, in the list the pull request's Checksums record)
- [x] Deploy token created by the owner and stored as a secret
  (2026-12-08: the preview deploy authenticated with
  `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`; values never read)
- [ ] GitHub Pages retired. No workflow deploys to Pages (the
  owner's rule: every site is on Workers, not GitHub Pages). Until the
  Worker route binds, the Pages site still serves the apex at 0.0.20
  (2026-12-10, `x-github-request-id` present). Once production answers
  from the Worker, the owner unpublishes the Pages site in the
  repository settings.

## 2. Cloudflare zone
- [ ] DNSSEC on, DS at registrar, AD returned. Pending: owner zone
  script (2026-12-08: `dig +dnssec oxmllib.com @1.1.1.1` has no `ad`
  flag)
- [x] Apex and www proxied; verification records DNS-only (2026-12-08:
  both resolve to Cloudflare, 104.21.26.228 and 172.67.139.127; the
  Google verification record is a TXT record)
- [x] SPF -all, DMARC reject, null MX, empty DKIM (2026-12-08: `v=spf1
  -all`, `p=reject; sp=reject`, MX `0 .`, `*._domainkey` `v=DKIM1; p=`)
- [x] CAA (2026-12-08: issue and issuewild for letsencrypt.org,
  pki.goog, digicert.com, comodoca.com, ssl.com)
- [ ] Full (strict), TLS >= 1.2, TLS 1.3, Always HTTPS, HTTPS rewrites.
  Pending: owner zone script (2026-12-08: `http://oxmllib.com/`
  answers 301 to `https://`; the other settings need a token)
- [x] HSTS 12 months, includeSubDomains, preload; preload list submitted
  (2026-12-08: `max-age=31536000; includeSubDomains; preload`;
  hstspreload.org status `preloaded`)
- [x] Redirect 1: retired paths. Not applicable: the site has no retired
  paths; the zone script keeps any existing non-www rule first.
- [ ] Redirect 2: www to apex, one hop, both schemes. Pending: owner zone
  script (2026-12-08: `https://www.oxmllib.com/xpath/?q=1` 301 to
  `https://oxmllib.com/xpath/?q=1`, but `http://www` takes two hops)
- [ ] Redirect 3: /index.html to directory. Pending: owner zone script
  (2026-12-08: `/xpath/index.html` answers 200 from Pages; the Worker
  answers 307)
- [ ] Redirect 4: trailing slash. Pending: owner zone script (the Worker
  answers `/xpath` with a 307; the rule makes it one 301)
- [ ] Security headers rule, CSP covering every third-party host.
  Pending: owner zone script (2026-12-08: the zone sets nosniff,
  `Referrer-Policy`, `Permissions-Policy` and `X-Frame-Options: DENY`;
  the CSP comes from each page's meta tag and the Worker's `_headers`,
  both allowing images from cloudcdn.pro only besides `'self'`)
- [ ] Cache rule for fingerprinted assets. Pending: owner zone script
- [ ] WAF managed rules and the scanner/method block rule. Pending:
  owner zone script
- [ ] Rate limit, log read after one week. Pending: owner zone script
- [ ] Bot Fight Mode off, no AI-crawler block, Email Obfuscation off.
  Pending: owner zone script
- [ ] security.txt: Contact, Policy, Expires. Pending: owner zone script
  (the build publishes the RFC 9116 file at both paths; on the live
  domain Cloudflare's managed security.txt still answers
  `/.well-known/security.txt` with a mail contact and another policy)

## 3. Build
- [x] ssg at the latest release, pinned in mise (2026-12-08:
  `releases/latest` redirects to v0.0.77; `mise.toml` pins
  `"cargo:ssg" = "0.0.77"`; the CI archive matches SSG_SHA256
  `4e2633b0...5a55452`)
- [x] Post-build script idempotent; drops unpublished outputs
  (2026-12-08: a second `scripts/prune-output.py public` run leaves the
  SHA-256 of every file unchanged)
- [x] No development host in the output (2026-12-08: no `127.0.0.1` or
  `localhost` outside the oxml-mcp `--host 127.0.0.1` command examples)

## 4. Pages and SEO
- [x] Canonical, og:url, hreflang, sitemap and links use /x/ (2026-12-08:
  no `href` ending in `index.html` in the build)
- [ ] Titles <= 60, descriptions 110 to 160, unique (2026-12-08: all
  unique; 2 French titles over 60, `/fr/` and `/fr/cookbook/`; 26
  descriptions outside 110 to 160, from 74 to 205 characters)
- [x] One h1 per page (2026-12-08: 36 of 36 pages)
- [x] noindex on 404, thank-you and retired pages; not in the sitemap
  (2026-12-08: `404.html` has `noindex, follow`; the sitemap lists 36
  pages, no 404)
- [x] JSON-LD valid (2026-12-08: `ssg audit` jsonld gate OK)
- [x] llms.txt (2026-12-08: preview `/llms.txt` 200)
- [x] Every external link 200; forms post to real endpoints (2026-12-08:
  `ssg audit --gate links` with network OK; the site has no forms)
- [x] Image alt, width and height; social cards (2026-12-08: every
  `img` has all three; `og:image` is
  `https://cloudcdn.pro/oxml/v1/og/home.png`, 200)

## 5. Search consoles
- [ ] Google Search Console verified; sitemap submitted; old ones
  removed. Pending: owner (a Google verification TXT record exists)
- [ ] Bing Webmaster Tools verified; sitemap submitted. Pending: owner
- [ ] Ahrefs Webmaster Tools verified; site audit run. Pending: owner
- [ ] Fixed issues sent for validation after the release. Pending: owner

## 6. Release
- [ ] feat/v0.0.21 pull request (oxmllib.com 0.0.22), preview checked,
  merged. Preview checked
  2026-12-08 (36 sitemap URLs 200 with no noindex, 404 page 404, images
  from cloudcdn.pro only); the pull request and merge are pending

## 7. Verification (live domain, after deploy)
- [ ] Every check in WEBSITE-STANDARD.md section 7 passes. Pending:
  production deploy and the owner zone script

## Log
- 2026-12-08: moved from GitHub Pages to Workers static assets on
  `feat/v0.0.21`; preview verified as above. Live domain still on
  Pages (`x-github-request-id` present).
