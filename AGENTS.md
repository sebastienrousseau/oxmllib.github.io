<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# AGENTS.md: oxmllib.github.io

Rules for anyone, human or agent, changing this repository. The portfolio-wide
standards (`~/Code/AGENTS.md`, `~/Code/WEBSITE-STANDARD.md`) apply too; where
this file is more specific, it wins.

## What this repository is

The source of <https://oxmllib.com>: the manual, in English and French, and a
playground that runs oxml in the browser. Its core value is that what it says
about oxml is true. A figure without a source, or a snippet that does not
compile, is a defect.

## Rules

1. **Never edit generated output**: `public/` comes from `make build`.
2. **`_layouts/` is a copy** of `themes/lapis` in ssg-themes.github.io at the
   commit CI pins (`THEME_SHA`). Change the theme there first, then run
   `make theme-sync` and move the pin.
3. **Every page has two languages.** Change `content/x.md` and
   `content/fr/x.md` together.
4. **Brand keys live in `brand/<locale>.yml`.** Run `make brand`; never edit
   them in a page.
5. **The version is the family's.** `VERSION`, `examples/Cargo.toml` and the
   playground's engine URLs move together, after the crates are published.
6. **ssg stays at its latest release**, in `mise.toml`, the workflows and
   `.devcontainer/Dockerfile`.
7. **No new dependency** of any kind without the maintainer's approval of it by
   name; `scripts/dependency-gate.py` holds the baseline.
8. **Images** load only from cloudcdn.pro.
9. **Commits** are signed and signed off, `<type>: <subject>` in at most 50
   characters, with an `Assisted-by:` trailer when an agent helped.

## The commands

```bash
make verify   # seconds: README, links, dependencies, brand keys, script tests
make check    # the build, every audit on the output, and the snippets
```

## Leave alone

- `LICENSE*`, unless the task is about them.
- Cloudflare zone and DNS settings: the owner's. `docs/WEBSITE-RUNBOOK.md`
  lists what is pending.
