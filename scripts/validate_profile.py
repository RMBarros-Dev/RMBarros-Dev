"""Offline validation of the portfolio's local Markdown, HTML and SVG links.

This is a repository check, not a full GitHub renderer or browser test.
External URLs are deliberately not requested.
"""
from __future__ import annotations

import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
READMES = ("README.md", "README.en.md", "README.pt-BR.md", "README.es.md")
CANONICAL = READMES[:2]
BANNER = "assets/brand/banner.svg"
MARKERS = ("<!-- REPOSITORY_METRICS_START -->", "<!-- REPOSITORY_METRICS_END -->")
FORMATS = {".md", ".html", ".htm", ".svg"}
SKIP = {".git", ".venv", "venv", "node_modules", "__pycache__"}
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})")
COMMENT = re.compile(r"<!--.*?-->", re.S)
INLINE_CODE = re.compile(r"(?<!\x60)(\x60+)(?!\x60)(.+?)\1(?!\x60)", re.S)
ATX = re.compile(r"^ {0,3}#{1,6}[ \t]+(.+?)\s*$")
SETEXT = re.compile(r"^ {0,3}(?:=+|-+)\s*$")
LABEL = r"\[(?:\\.|[^\[\]\\\n]|\[[^\[\]\n]*\])*\]"
DESTINATION = r"""(?:<([^<>\n]+)>|((?:\\.|[^\s()\\]|\([^()\n]*\))+))"""
MARKDOWN_LINK = re.compile(
    r"(?<!\\)!?" + LABEL + r"\(\s*" + DESTINATION
    + r"""(?:[ \t]+(?:"[^"\n]*"|'[^'\n]*'|\([^()\n]*\)))?\s*\)"""
)
LINK_DEFINITION = re.compile(r"^ {0,3}" + LABEL + r":[ \t]*" + DESTINATION)
CSS_URL = re.compile(r"""url\(\s*(?:['"]([^'"]+)['"]|([^'")\s]+))\s*\)""")
SVG_URL_ATTRIBUTES = {
    "clip-path", "cursor", "fill", "filter", "marker", "marker-start",
    "marker-mid", "marker-end", "mask", "stroke", "style",
}
HTML_URL_ATTRIBUTES = {"href", "src", "poster", "data", "xlink:href"}


@dataclass
class Document:
    links: set[str] = field(default_factory=set)
    anchors: set[str] = field(default_factory=set)
    errors: list[str] = field(default_factory=list)


def strip_fences(source: str) -> str:
    lines: list[str] = []
    fence: str | None = None
    for line in source.splitlines():
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{" + str(len(fence)) + ",}[ \t]*", line):
                fence = None
            lines.append("")
        elif match := FENCE.match(line):
            fence = match[1]
            lines.append("")
        elif line.startswith(("    ", "\t")):
            # Indented code is not rendered as links.
            lines.append("")
        else:
            lines.append(line)
    return "\n".join(lines)


def css_urls(value: str) -> set[str]:
    return {quoted or bare for quoted, bare in CSS_URL.findall(value)}


def srcset_urls(value: str) -> set[str]:
    # A candidate URL can contain a comma (notably data URLs), so collect
    # through the next space before skipping density or width descriptors.
    results: set[str] = set()
    while value := value.lstrip(" ,\t\n\r\f"):
        match = re.match(r"\S+", value)
        assert match is not None
        url = match[0]
        results.add(url.rstrip(","))
        value = value[match.end():]
        if not url.endswith(","):
            _, _, value = value.partition(",")
    return results


class PortfolioHTMLParser(HTMLParser):
    def __init__(self, document: Document) -> None:
        super().__init__(convert_charrefs=True)
        self.document = document

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if value is None:
                continue
            if key == "id" or (tag == "a" and key == "name"):
                self.document.anchors.add(value)
            if key in HTML_URL_ATTRIBUTES and (key != "data" or tag == "object"):
                self.document.links.add(value)
            elif key == "srcset":
                self.document.links.update(srcset_urls(value))
            elif key in SVG_URL_ATTRIBUTES:
                self.document.links.update(css_urls(value))


def markdown_slug(heading: str) -> str:
    # Reproduce the documented GitHub rules for ordinary headings: strip
    # presentation markup, preserve Unicode letters, and separate spaces.
    heading = re.sub(r"""!?\[([^\]]+)\](?:\([^\n]*?\)|\[[^\]]*\])""", r"\1", heading)
    heading = re.sub(r"</?[A-Za-z][^>]*>", "", heading)
    heading = re.sub(r"(?<!\w)(_+)(.+?)\1(?!\w)", r"\2", heading)
    heading = unescape(heading).strip().lower().replace(" ", "-")
    return "".join(
        c for c in heading if c in "-_" or unicodedata.category(c)[0] in "LMN"
    )


def parse_markdown(source: str, result: Document) -> None:
    source = strip_fences(COMMENT.sub("", source))
    previous = ""
    slugs: set[str] = set()
    for line in source.splitlines():
        heading = ""
        if match := ATX.match(line):
            heading = re.sub(r"[ \t]+#+$", "", match[1])
        elif SETEXT.fullmatch(line) and previous and not ATX.match(previous):
            if not re.match(r" {0,3}(?:[>#*+]|\d+[.)]\s|-\s|\[)", previous):
                heading = previous
        if heading and (base := markdown_slug(heading)):
            slug = base
            number = 1
            while slug in slugs:
                slug = f"{base}-{number}"
                number += 1
            slugs.add(slug)
        previous = "" if heading else line
    result.anchors.update(slugs)

    visible = INLINE_CODE.sub("", source)
    parser = PortfolioHTMLParser(result)
    parser.feed(visible)
    parser.close()
    for pattern in (MARKDOWN_LINK, LINK_DEFINITION):
        lines = (visible,) if pattern == MARKDOWN_LINK else visible.splitlines()
        for line in lines:
            for angle, bare in pattern.findall(line):
                result.links.add(unescape(re.sub(r"\\([\\()])", r"\1", angle or bare)))


def parse_document(path: Path, source: str, *, brand_svg: bool = False) -> Document:
    result = Document()
    suffix = path.suffix.lower()
    if suffix == ".md":
        parse_markdown(source, result)
    elif suffix in {".html", ".htm"}:
        parser = PortfolioHTMLParser(result)
        parser.feed(source)
        parser.close()
    elif suffix == ".svg":
        try:
            svg = ET.fromstring(source)
        except ET.ParseError as exc:
            result.errors.append(f"invalid SVG/XML: {exc}")
            return result
        if svg.tag.rsplit("}", 1)[-1] != "svg":
            result.errors.append("root element is not SVG")
        if brand_svg:
            if not svg.attrib.get("viewBox"):
                result.errors.append("missing viewBox")
            if not any(
                node.tag.rsplit("}", 1)[-1] == "title" and (node.text or "").strip()
                for node in svg.iter()
            ):
                result.errors.append("missing accessible title")
        for node in svg.iter():
            if anchor := node.get("id"):
                result.anchors.add(anchor)
            for key, value in node.attrib.items():
                localname = key.rsplit("}", 1)[-1]
                if localname == "href":
                    result.links.add(value)
                elif localname in SVG_URL_ATTRIBUTES:
                    result.links.update(css_urls(value))
            if node.tag.rsplit("}", 1)[-1] == "style":
                result.links.update(css_urls(node.text or ""))
    return result


def resolve_reference(root: Path, source: Path, raw: str) -> tuple[Path, str] | None:
    value = raw.strip()
    if not value or value.startswith("//"):
        return None
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc:
        return None
    path = unquote(parsed.path)
    if "\\" in path or "\0" in path:
        raise ValueError("invalid path separator or null character")
    if not path:
        target = source
    elif path.startswith("/"):
        target = root / path.lstrip("/")
    else:
        target = source.parent / path
    # Validate the URL's spelling on disk before following symlinks.
    candidate = target.resolve()
    if not candidate.is_relative_to(root):
        raise ValueError("reference escapes repository")
    return target, unquote(parsed.fragment)


def validate(root: Path) -> tuple[list[str], int]:
    root = root.resolve()
    errors: list[str] = []
    docs: dict[Path, Document] = {}
    for path in sorted(root.rglob("*")):
        relative = path.relative_to(root)
        if SKIP.intersection(relative.parts) or path.suffix.lower() not in FORMATS:
            continue
        if not path.is_file():
            continue
        if not path.resolve().is_relative_to(root):
            errors.append(f"{relative}: document escapes repository")
            continue
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{relative}: could not read UTF-8 document: {exc}")
            continue
        document = parse_document(path, source, brand_svg=relative.parts[:2] == ("assets", "brand"))
        docs[path] = document
        errors.extend(f"{relative}: {issue}" for issue in document.errors)
        if relative.as_posix() in CANONICAL:
            if not any(
                ref.split("#", 1)[0].split("?", 1)[0].removeprefix("./").lstrip("/") == BANNER
                for ref in document.links
            ):
                errors.append(f"{relative}: missing banner reference {BANNER}")
            if any(source.count(marker) != 1 for marker in MARKERS) or source.find(MARKERS[0]) > source.find(MARKERS[1]):
                errors.append(f"{relative}: metrics markers must appear once, in order")

    for name in READMES:
        if root / name not in docs:
            errors.append(f"Missing required document: {name}")
    if not any(p.relative_to(root).parts[:2] == ("assets", "brand") and p.suffix.lower() == ".svg" for p in docs):
        errors.append("No SVG files found in assets/brand/")

    for path, document in docs.items():
        relative = path.relative_to(root)
        for raw in sorted(document.links):
            try:
                resolved = resolve_reference(root, path, raw)
            except (ValueError, OSError, RuntimeError) as exc:
                errors.append(f"{relative}: {exc}: {raw}")
                continue
            if resolved is None:
                continue
            target, fragment = resolved
            if not target.exists():
                errors.append(f"{relative}: missing local reference: {raw}")
                continue
            if target.is_dir() and path.suffix.lower() in {".html", ".htm"}:
                target = target / "index.html"
                if not target.is_file() or not target.resolve().is_relative_to(root):
                    errors.append(f"{relative}: HTML directory has no local index.html: {raw}")
                    continue
            elif target.is_dir() and fragment:
                target = target / "README.md"
            if fragment:
                if path.suffix.lower() in {".html", ".htm"} and fragment.lower() == "top":
                    continue
                target_doc = docs.get(target.resolve()) or docs.get(target)
                if target_doc is None or fragment not in target_doc.anchors:
                    errors.append(f"{relative}: missing local anchor: {raw}")
    return errors, len(docs)


def main() -> int:
    errors, count = validate(ROOT)
    if errors:
        print("Profile validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Profile validation passed: {count} Markdown, HTML and SVG files checked; external URLs not requested.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
