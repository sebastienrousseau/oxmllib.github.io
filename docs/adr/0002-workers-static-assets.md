<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# 0002. Host on Cloudflare Workers static assets

- **Status:** Accepted
- **Date:** 2026-12-08 (recorded 2026-12-30)
- **Deciders:** maintainer

## Context

The site was served by GitHub Pages, which cannot set response headers and has
no preview for a pull request. The portfolio's website standard asks for
Cloudflare Workers.

## Decision

`wrangler.jsonc` describes a preview Worker and a production Worker. CI builds
`public/` and deploys it; the built site is not committed.

## Consequences

- Every pull request from this repository can be read on a live address.
- Security headers come from the `_headers` file the build writes.
- Zone settings live in Cloudflare and are the maintainer's to change;
  [the runbook](../WEBSITE-RUNBOOK.md) lists them.
