import tempfile
import unittest
from pathlib import Path

from check_internal_links import resolve_target, scan


class ResolveTargetTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "index.html").write_text("<a href='/guides/'>Guides</a>")
        (self.root / "guides").mkdir()
        (self.root / "guides" / "index.html").write_text("<a href='/'>Home</a>")
        (self.root / "assets").mkdir()
        (self.root / "assets" / "app.js").write_text("")

    def tearDown(self):
        self.tmp.cleanup()

    def test_absolute_path_resolves_to_root_index(self):
        self.assertEqual(resolve_target(self.root / "index.html", "/", self.root), self.root / "index.html")

    def test_directory_path_resolves_to_index(self):
        self.assertEqual(
            resolve_target(self.root / "index.html", "/guides/", self.root),
            self.root / "guides" / "index.html",
        )

    def test_relative_path_resolves_against_page(self):
        page = self.root / "guides" / "index.html"
        self.assertEqual(resolve_target(page, "../assets/app.js", self.root), self.root / "assets" / "app.js")

    def test_external_and_anchor_links_are_skipped(self):
        for raw in ("https://example.com", "mailto:a@example.com", "#section", "//cdn.example.com/x.js"):
            self.assertIsNone(resolve_target(self.root / "index.html", raw, self.root))

    def test_scan_reports_missing_file(self):
        (self.root / "index.html").write_text("<a href='/missing/'>Missing</a>")
        broken = scan(self.root)
        self.assertEqual(len(broken), 1)
        self.assertEqual(broken[0][1], "/missing/")


if __name__ == "__main__":
    unittest.main()
