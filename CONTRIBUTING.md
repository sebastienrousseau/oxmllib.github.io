<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Contributing

Thank you for helping with oxmllib.com. A problem in the library or one of
its tools belongs in [that repository](https://github.com/sebastienrousseau/oxml/issues);
this one holds the website.

1. Open an issue before a substantial change.
2. Branch from `main` as `feat/v<next-version>`, one `0.0.1` above `VERSION`.
3. Change the English page in `content/` and its French twin in `content/fr/`
   together. `_layouts/` is a copy of the theme and changes only through
   `make theme-sync`.
4. Run `make verify`, then `make check`, and add a line to `CHANGELOG.md`.
5. Commit with a signature and a sign-off: `git commit -S -s`.
6. Open a pull request with the template filled in.
