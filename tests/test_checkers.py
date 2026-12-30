# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Each checker that guards CI reports the fault it exists for."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from test_scripts import ROOT, load

links = load("check-doc-links")
readme = load("check-readme")
gate = load("dependency-gate")
llms = load("generate_llms")
versions = load("check_asset_versions")
brand = load("brand_keys")
seo = load("check-seo")


def quietly(function, *args):
    """The return value and what was printed."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        return function(*args), out.getvalue()


class Links(unittest.TestCase):
    def test_a_link_to_nothing_is_reported(self):
        here = ROOT / "README.md"
        heads = {here: links.headings("# One\n\n## `Two` words\n")}
        self.assertEqual(links.broken(here, "#two-words", heads), "")
        self.assertEqual(links.broken(here, "https://example.com/x", heads), "")
        self.assertIn("no heading", links.broken(here, "#three", heads))
        self.assertIn("does not exist", links.broken(here, "docs/none.md", heads))
        self.assertEqual(links.broken(here, "docs/ARCHITECTURE.md", heads), "")

    def test_a_link_to_a_missing_heading_of_another_file_is_reported(self):
        here, there = ROOT / "README.md", ROOT / "docs" / "ARCHITECTURE.md"
        heads = {here: set(), there: {"known"}}
        target = "docs/ARCHITECTURE.md#unknown"
        self.assertIn("has no heading", links.broken(here, target, heads))

    def test_every_link_in_this_repository_resolves(self):
        code, printed = quietly(links.main)
        self.assertEqual(code, 0, printed)


class Readme(unittest.TestCase):
    TEXT = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_this_readme_follows_the_template(self):
        self.assertEqual(readme.problems(self.TEXT), [])

    def test_a_renamed_moved_or_unfilled_part_is_reported(self):
        renamed = readme.problems(self.TEXT.replace("## Install\n", "## Setup\n"))
        self.assertIn("missing heading: Install", renamed)
        self.assertIn("unexpected heading: Setup", renamed)
        swapped = self.TEXT.replace("## Install\n", "## X\n")
        swapped = swapped.replace("## Requirements\n", "## Install\n")
        swapped = swapped.replace("## X\n", "## Requirements\n")
        self.assertEqual(
            readme.problems(swapped), ["headings are out of the template's order"]
        )
        token = readme.problems(self.TEXT + "\n{{PROJECT}}\n")
        self.assertEqual(token, ["unresolved token {{PROJECT}}"])
        self.assertIn("centred project <h1> missing", readme.problems("# x"))


class Dependencies(unittest.TestCase):
    def test_a_dependency_outside_the_baseline_fails(self):
        now, base = {"tools": {"ruff", "left-pad"}}, {"tools": ["ruff"]}
        added = gate.additions(now, base)
        self.assertEqual(added, ["tools: left-pad"])
        code, printed = quietly(gate.report, added, now, base)
        self.assertEqual(code, 1)
        self.assertIn("left-pad", printed)

    def test_versions_are_left_out_of_names(self):
        for given, name in (
            ("ruff==0.15.0", "ruff"),
            ("wrangler@4.168.0", "wrangler"),
            ("@scope/tool@1.0.0", "@scope/tool"),
        ):
            self.assertEqual(gate.unversioned(given), name)

    def test_tools_are_found_however_they_are_installed(self):
        workflow = (
            "      - run: npx --yes -q markdownlint-cli2@0.24.1 '**/*.md'\n"
            "      - run: cargo install --locked ssg@0.0.77\n"
            "      - run: pipx run --spec reuse reuse==5.0.2 lint\n"
            "        with:\n          tool: cargo-deny@0.18.0, cargo-audit\n"
            "      # - run: npx commented-out\n"
        )
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / ".github").mkdir()
            (root / ".github" / "ci.yml").write_text(workflow, encoding="utf-8")
            with mock.patch.object(gate, "ROOT", root):
                found = gate.tools()
        for name in ("markdownlint-cli2", "ssg", "cargo-deny", "cargo-audit"):
            self.assertIn(name, found)
        self.assertNotIn("commented-out", found)

    def test_a_long_run_of_dashes_is_read_at_once(self):
        # The old pattern doubled its time with every "--- ": 40 took hours.
        self.assertEqual(gate.NPX.findall("npx " + "--- " * 40 + "!"), [])

    def test_a_new_baseline_holds_what_was_found(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "baseline.json"
            with mock.patch.object(gate, "BASELINE", target):
                code, printed = quietly(gate.update, {"tools": {"b", "a"}})
            self.assertEqual(code, 0)
            self.assertIn("tools 2", printed)
            self.assertEqual(
                target.read_text(encoding="utf-8"),
                '{\n  "tools": [\n    "a",\n    "b"\n  ]\n}\n',
            )

    def test_this_repository_is_within_its_baseline(self):
        code, printed = quietly(gate.main, [])
        self.assertEqual(code, 0, printed)


class AgentFiles(unittest.TestCase):
    def test_every_page_stands_under_its_own_heading(self):
        text = llms.build_llms_txt()
        guides = text.split("## Comparison & Migration Guides")[1].split("\n## ")[0]
        core = text.split("## Core Capabilities")[1].split("\n## ")[0]
        for address in ("/json/", "/lsp/", "/wasm/", "/mcp/"):
            self.assertIn(f"oxmllib.com{address}", core)
        for address in ("/compare/", "/migrate-lxml/", "/migrate-roxmltree/"):
            self.assertIn(f"oxmllib.com{address}", guides)

    def test_every_listed_page_has_a_source(self):
        for entry in llms.PAGES:
            self.assertTrue((ROOT / "content" / entry["file"]).is_file(), entry)
        full = llms.build_llms_full_txt()
        self.assertEqual(full.count("# Document: "), len(llms.PAGES))

    def test_html_headings_become_markdown(self):
        text = '---\na: 1\n---\n<h2 id="x">Two</h2><p><code>c</code></p>'
        self.assertEqual(llms.clean_markdown(text), "## Two`c`")


class Versions(unittest.TestCase):
    def test_an_engine_address_without_the_version_fails(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            script = root / versions.PLAYGROUND
            script.parent.mkdir(parents=True)
            (root / "VERSION").write_text("1.2.3\n")
            good = "\n".join(f"'{url}?v=1.2.3'" for url in versions.URLS)
            with mock.patch.object(versions, "ROOT", root):
                script.write_text(good)
                self.assertEqual(quietly(versions.main)[0], 0)
                script.write_text(good.replace("?v=1.2.3", "", 1))
                self.assertEqual(quietly(versions.main)[0], 1)


class Commands(unittest.TestCase):
    def test_a_stale_page_fails_the_brand_check_until_it_is_rewritten(self):
        with tempfile.TemporaryDirectory() as folder:
            content = Path(folder)
            (content / "a.md").write_text('---\ntitle: "A"\nsite: "old"\n---\nBody\n')
            brands = {"en": [("site", 'site: "oxml"')]}
            arguments = (content, brands, "en")
            self.assertEqual(len(brand.sync(*arguments, True)), 1)
            self.assertEqual(len(brand.sync(*arguments, False)), 1)
            self.assertEqual(brand.sync(*arguments, True), [])

    def test_the_site_check_exits_with_1_on_a_defect(self):
        with tempfile.TemporaryDirectory() as folder:
            site = Path(folder)
            (site / "sitemap.xml").write_text("<loc>https://oxmllib.com/gone/</loc>")
            code, printed = quietly(seo.main, ["check-seo", folder])
            self.assertEqual(code, 1)
            self.assertIn("/gone/", printed)


if __name__ == "__main__":
    unittest.main()
