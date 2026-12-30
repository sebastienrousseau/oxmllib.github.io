# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The build scripts do what their docstrings promise.

Run with `python3 -m unittest discover -s tests` (make verify).
"""

import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://oxmllib.com"


def load(name):
    """Import a script by file name; some hold a hyphen."""
    spec = importlib.util.spec_from_file_location(
        name.replace("-", "_"), ROOT / "scripts" / f"{name}.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


prune = load("prune-output")
seo = load("check-seo")
brand = load("brand_keys")


def page(url, body=""):
    return (
        f'<html><head><link rel="canonical" href="{url}">'
        f'<meta property="og:url" content="{url}">'
        f'<meta name="robots" content="index, follow"></head><body>{body}</body></html>'
    )


class Site(unittest.TestCase):
    """A two-page site on disk, as ssg leaves it."""

    def setUp(self):
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        self.out = Path(holder.name)
        link = f'<a href="{BASE}/a/index.html">a</a>'
        self.write("index.html", page(f"{BASE}/", link))
        self.write("a/index.html", page(f"{BASE}/a/"))
        self.write("a/robots.txt", "nested copy")
        self.write("404/index.html", page(f"{BASE}/404/"))
        self.write("CNAME", "oxmllib.com")
        self.write("assets/logo.abc.svg", "<svg/>")
        items = [{"url": f"{BASE}/a/"}, {"url": f"{BASE}/404/"}]
        self.write("feed.json", json.dumps({"items": items}))
        self.write("sitemap.xml", f"<loc>{BASE}/</loc><loc>{BASE}/a/</loc>")

    def write(self, name, text):
        path = self.out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def prune(self):
        with contextlib.redirect_stdout(io.StringIO()):
            prune.main(["prune-output", str(self.out)])

    def tree(self):
        files = (p for p in self.out.rglob("*") if p.is_file())
        return {p.relative_to(self.out).as_posix(): p.read_bytes() for p in files}


class PruneOutput(Site):
    def test_only_files_the_host_serves_are_left(self):
        self.prune()
        served = {"404.html", "index.html", "a/index.html", "feed.json"}
        served |= {"sitemap.xml", "security.txt", ".well-known/security.txt"}
        self.assertEqual(set(self.tree()), served)

    def test_the_404_page_is_not_indexed_and_names_no_url(self):
        self.prune()
        text = (self.out / "404.html").read_text(encoding="utf-8")
        self.assertIn('content="noindex, follow"', text)
        self.assertNotIn("/404/", text)
        feed = json.loads((self.out / "feed.json").read_text(encoding="utf-8"))
        self.assertEqual([i["url"] for i in feed["items"]], [f"{BASE}/a/"])

    def test_a_second_run_changes_nothing(self):
        self.prune()
        first = self.tree()
        self.prune()
        self.assertEqual(self.tree(), first)


class CheckSeo(Site):
    def test_a_pruned_site_is_clean(self):
        self.prune()
        self.assertEqual(seo.check(self.out, BASE), [])

    def test_each_defect_is_reported(self):
        self.prune()
        good = page(f"{BASE}/a/")
        cases = {
            "non-canonical internal links": page(
                f"{BASE}/a/", '<a href="/b/index.html">b</a>'
            ),
            "development host": page(
                f"{BASE}/a/", '<a href="http://localhost:8000/">x</a>'
            ),
            "is not canonical": good.replace(
                f'og:url" content="{BASE}/a/"', f'og:url" content="{BASE}/z/"'
            ),
            "is not the canonical URL of any page": page(f"{BASE}/other/"),
        }
        for message, html in cases.items():
            with self.subTest(message):
                self.write("a/index.html", html)
                errors = seo.check(self.out, BASE)
                self.assertTrue(any(message in e for e in errors), errors)


class BrandKeys(unittest.TestCase):
    BRAND = [
        ("site", 'site: "oxml"'),
        ("side_1_url", 'side_1_url: "/a/"'),
        ("side_2_url", 'side_2_url: "/b/"'),
    ]

    def test_the_current_page_is_marked_and_the_body_kept(self):
        text = '---\ntitle: "A"\nsite: "old"\n---\nBody\n'
        new = brand.rewrite(text, self.BRAND, "/a/", "a.md")
        self.assertIn('site: "oxml"', new)
        self.assertNotIn("old", new)
        self.assertIn('side_1_cur: " aria-current', new)
        self.assertIn('side_2_cur: ""', new)
        self.assertTrue(new.endswith("---\nBody\n"))
        self.assertEqual(brand.rewrite(new, self.BRAND, "/a/", "a.md"), new)

    def test_page_urls(self):
        for name, locale, url in (
            ("index.md", "en", "/"),
            ("xpath.md", "en", "/xpath/"),
            ("fr/index.md", "fr", "/fr/"),
            ("fr/xpath.md", "fr", "/fr/xpath/"),
        ):
            self.assertEqual(brand.page_url(Path(name), locale, "en"), url)


class Languages(unittest.TestCase):
    def test_every_page_exists_in_both_languages(self):
        content = ROOT / "content"
        english = {p.name for p in content.glob("*.md")}
        french = {p.name for p in (content / "fr").glob("*.md")}
        self.assertEqual(english, french)


if __name__ == "__main__":
    unittest.main()
