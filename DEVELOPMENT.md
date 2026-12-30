<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Development

| Command | What it does | Needs |
| :--- | :--- | :--- |
| `make verify` | README, links, dependencies, brand keys, script lint and tests, in seconds | Python 3.11, [ruff](https://docs.astral.sh/ruff/) 0.15.0 |
| `make check` | Builds the site, runs `ssg audit`, compiles and runs the homepage snippets | ssg 0.0.77, Rust |
| `make serve` | Builds, then serves <http://127.0.0.1:8000> | the same |
| `make demo` | Takes the README's screenshot from the built site | Google Chrome |

`mise install` provides ssg. The development container in `.devcontainer/`
holds ssg, Rust, Node and ruff; CI builds it and runs `make verify` inside.

CI runs both commands, plus the Markdown lint, a theme check, `cargo audit`
on `examples/Cargo.lock` and the OpenSSF Scorecard. Deployment is described in
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).
