<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# 0003. What L3 means for this website

- **Status:** Accepted
- **Date:** 2026-12-30
- **Deciders:** maintainer

## Context

The maintainer asked for the whole oxml family to meet L3 of the portfolio
standard. That standard is written for software someone installs. This
repository publishes a website.

## Decision

What applies is checked in CI: the README's shape, Markdown, links, the
scripts' lint, format, tests and coverage floor, the Rust snippets, the dependency baseline, a
daily advisory check, the development container and the OpenSSF Scorecard.

These do not apply, because nothing here is installed or imported:

- shell completions, manual pages and an install target;
- static binaries, a container image, and system packages;
- a matrix of operating systems, API documentation, API-break checks and
  feature combinations;
- fuzzing: the site parses no input. The engine behind the playground is
  fuzzed in [oxml](https://github.com/sebastienrousseau/oxml).

What replaces them for a website: every deploy lists the SHA-256 of the files
it uploads and signs that list with SLSA build provenance, ssg writes an SBOM
into the build, and every release is a tag signed with a key in `KEYS.asc`.

## Consequences

- One action was added, approved by the maintainer on 2026-12-30:
  `actions/attest-build-provenance`, published by GitHub, pinned to a commit
  and run only after a production deploy. Writing signing code here would be
  riskier. ruff 0.15.0, already used across the portfolio, lints the scripts.
- `KEYS.asc` lists the two keys that signed this repository's tags.
- code-portfolio-compliance reads a static website this way from 0.0.7.
