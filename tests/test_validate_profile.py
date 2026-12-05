from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.validate_profile import MARKERS, validate


class ProfileValidationTests(unittest.TestCase):
    def setUp(self):
        self.workspace = TemporaryDirectory()
        self.addCleanup(self.workspace.cleanup)
        self.root = Path(self.workspace.name)
        for name in ("README.md", "README.en.md"):
            self.write(
                name, '<img src="assets/brand/banner.svg" alt="Banner">\n'
                + "\n".join(MARKERS) + "\n",
            )
        self.write("README.pt-BR.md", "[Português](README.md)")
        self.write("README.es.md", "[English](README.en.md)")
        self.write(
            "assets/brand/banner.svg",
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
            '<title>Banner</title><path id="mark" /></svg>',
        )

    def write(self, filepath, source):
        path = self.root / filepath
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")

    def assert_issue(self, text):
        errors, _ = validate(self.root)
        self.assertTrue(any(text in error for error in errors), errors)

    def test_current_profile_and_legacy_pointers_pass(self):
        errors, count = validate(self.root)
        self.assertEqual([], errors)
        self.assertEqual(5, count)

    def test_markdown_urls_with_local_relative_root_and_unicode_fragments(self):
        self.write("docs/case.md", """
# Decisão técnica
## Decisão técnica
[repeat heading](#decis%C3%A3o-t%C3%A9cnica-1)
[custom](#custom)
<a name="custom"></a>
[reference image][brand]
[brand]: </assets/brand/banner.svg#mark> "Brand"
![literal parentheses](../assets/figure(1).svg)
[query](../README.md?view=1)
""")
        self.write("assets/figure(1).svg", "<svg/>")
        self.assertEqual([], validate(self.root)[0])

    def test_ignores_externals_comments_and_code_samples(self):
        self.write("docs/example.md", """
[external](https://invalid.example.invalid/no-such-file)
![external](//invalid.example.invalid/no-such-file)
[mail](mailto:team@example.invalid)
<!-- [ignored](bogus.html) -->
[real](/README.md)
"""+ "~~~md\n[code](no.html)\n~~~\n" + " \x60<img src='example.svg'>\x60")
        self.assertEqual([], validate(self.root)[0])

    def test_missing_markdown_file_fails(self):
        self.write("docs/case.md", "[missing](../deleted.md)")
        self.assert_issue("docs/case.md: missing local reference: ../deleted.md")

    def test_missing_markdown_anchor_fails(self):
        self.write("docs/case.md", "# Available\n[missing](#unavailable)")
        self.assert_issue("docs/case.md: missing local anchor: #unavailable")

    def test_html_references_and_fragments_pass(self):
        self.write("site/index.html", """
<main id="about"><a href="#about">About</a><a href="help/#usage">Help</a></main>
<img src="../assets/brand/banner.svg" srcset="../assets/brand/banner.svg 1x, /assets/brand/banner.svg 2x">
""")
        self.write("site/help/index.html", '<h1 id="usage">Help</h1>')
        self.assertEqual([], validate(self.root)[0])

    def test_missing_html_asset_and_anchor_fail(self):
        self.write("site/index.html", '<source srcset="missing.png 2x"><a href="#unknown">Link</a>')
        self.assert_issue("site/index.html: missing local reference: missing.png")
        self.assert_issue("site/index.html: missing local anchor: #unknown")

    def test_svg_reference_and_paint_server_pass(self):
        self.write("assets/card.svg", """
<svg xmlns:xlink="http://www.w3.org/1999/xlink">
<linearGradient id="gradient"/><path fill="url(#gradient)"/>
<use xlink:href="brand/banner.svg#mark"/>
</svg>
""")
        self.assertEqual([], validate(self.root)[0])

    def test_broken_svg_resource_and_paint_server_fail(self):
        self.write("assets/card.svg", '<svg><use href="missing.svg#shape"/><path fill="url(#no-gradient)"/></svg>')
        self.assert_issue("assets/card.svg: missing local reference: missing.svg#shape")
        self.assert_issue("assets/card.svg: missing local anchor: #no-gradient")

    def test_invalid_svg_and_missing_accessible_brand_title_fail(self):
        self.write("assets/icon.svg", '<svg')
        self.write("assets/brand/icon.svg", '<svg viewBox="0 0 10 10"/>')
        self.assert_issue("assets/icon.svg: invalid SVG/XML")
        self.assert_issue("assets/brand/icon.svg: missing accessible title")

    def test_reference_cannot_escape_repository(self):
        self.write("docs/case.md", "[escape](../../outside.md)")
        self.assert_issue("docs/case.md: reference escapes repository")

    def test_canonical_banner_and_metrics_markers_are_required(self):
        self.write("README.en.md", "<!-- assets/brand/banner.svg -->\n" + MARKERS[1] + "\n" + MARKERS[0])
        self.assert_issue("README.en.md: missing banner reference")
        self.assert_issue("README.en.md: metrics markers must appear once, in order")


if __name__ == "__main__":
    unittest.main()
