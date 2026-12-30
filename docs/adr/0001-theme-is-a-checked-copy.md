<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# 0001. The theme is a copy, checked in CI

- **Status:** Accepted
- **Date:** 2026-12-11 (recorded 2026-12-30)
- **Deciders:** maintainer

## Context

The layouts come from the Lapis theme in ssg-themes.github.io, which other
sites can use. Fetching the theme on every build would make a build depend on
another repository's state.

## Decision

`_layouts/` holds a copy. CI checks the theme out at a pinned commit
(`THEME_SHA`) and fails when the copy differs.

## Consequences

- A build needs no network access to the theme.
- A layout change is made in the theme first, then copied with
  `make theme-sync`, and the pin moves in the same pull request.
