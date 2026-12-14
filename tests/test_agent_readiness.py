"""Checks the built blog (blog/public) for the agent-readiness features.

Run after `make build`:
    python3 -m unittest discover -s tests -v
Set PUBLIC_DIR to test a different build directory.

Stdlib only, so it runs on a bare CI runner.
"""

import json
import os
import re
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUBLIC = os.environ.get("PUBLIC_DIR", os.path.join(ROOT, "blog", "public"))
BASE = "https://mottaquikarim.github.io/dev/"
SM_NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def read(rel):
    with open(os.path.join(PUBLIC, rel), encoding="utf-8") as f:
        return f.read()


def local_path(url):
    """Map an absolute /dev/ URL to its file in the build directory."""
    assert url.startswith(BASE), url
    rel = urlparse(url).path[len("/dev/"):]
    if rel == "" or rel.endswith("/"):
        rel += "index.html"
    return os.path.join(PUBLIC, rel)


class Head(HTMLParser):
    """Collects the bits of <head> the checks care about."""

    def __init__(self):
        super().__init__()
        self.lang = None
        self.links = []
        self.meta = {}
        self.jsonld = []
        self.anchors = []
        self._in_ld = False
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "link":
            self.links.append(a)
        elif tag == "meta":
            key = a.get("property") or a.get("name")
            if key:
                self.meta[key] = a.get("content")
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, []
        elif tag == "a" and a.get("href"):
            self.anchors.append(a["href"])

    def handle_data(self, data):
        if self._in_ld:
            self._buf.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self.jsonld.append(json.loads("".join(self._buf)))
            self._in_ld = False


def parse(rel):
    p = Head()
    p.feed(read(rel))
    return p


def sitemap_urls():
    tree = ET.parse(os.path.join(PUBLIC, "sitemap.xml"))
    return [
        (u.findtext("sm:loc", namespaces=SM_NS), u.findtext("sm:lastmod", namespaces=SM_NS))
        for u in tree.getroot().findall("sm:url", SM_NS)
    ]


def post_url(title_prefix):
    """URL of the post whose <title> starts with title_prefix (permalinks come from titles)."""
    for loc, _ in sitemap_urls():
        if re.search(r"/dev/posts/[^/]+/$", loc):
            if "<title>" + title_prefix in read(os.path.relpath(local_path(loc), PUBLIC)):
                return loc
    raise AssertionError("no post titled " + title_prefix)


def md_alternate(head):
    for link in head.links:
        if link.get("rel") == "alternate" and link.get("type") == "text/markdown":
            return link["href"]
    return None


class SitemapTest(unittest.TestCase):
    def test_sitemap_is_valid_and_dated(self):
        urls = sitemap_urls()
        self.assertGreater(len(urls), 20)
        for loc, lastmod in urls:
            self.assertTrue(loc.startswith(BASE), loc)
            self.assertTrue(os.path.exists(local_path(loc)), "sitemap URL has no page: " + loc)
            self.assertRegex(lastmod or "", r"^\d{4}-\d{2}-\d{2}", "missing lastmod: " + loc)


class MarkdownCopiesTest(unittest.TestCase):
    def test_home_and_every_post_advertise_an_existing_markdown_copy(self):
        # Field guides are redirects to standalone sites, so they have no Markdown copy of their own.
        pages = [loc for loc, _ in sitemap_urls() if re.search(r"/dev/(posts|digests)/[^/]+/$", loc)]
        pages += [BASE, BASE + "about/", BASE + "press/", BASE + "games/"]
        self.assertGreater(len(pages), 30)
        for loc in pages:
            rel = os.path.relpath(local_path(loc), PUBLIC)
            href = md_alternate(parse(rel))
            self.assertEqual(href, loc + "index.md", "no text/markdown alternate on " + loc)
            title = next(l.get("title") for l in parse(rel).links if l.get("type") == "text/markdown")
            self.assertRegex(title, r"^\S.* \(Markdown\)$", loc)
            body = read(os.path.relpath(local_path(href), PUBLIC))
            self.assertTrue(body.startswith("# "), "Markdown copy must start with an H1: " + href)
            self.assertNotIn("{{", body, "unrendered template in " + href)
            self.assertIn(loc, body, "Markdown copy must cite its canonical URL: " + href)
            self.assertGreater(len(body), 200, href)

    def test_post_markdown_keeps_source_text(self):
        body = read("posts/the-semiprime-sandwich/index.md")
        self.assertIn("# The Semiprime Sandwich", body)
        self.assertIn("Lol, wut?", body)
        self.assertNotIn("> Table of Contents", body)
        self.assertNotIn("<html", body)

    def test_shortcodes_are_resolved_in_markdown(self):
        twin = read("posts/twin-semiprime-square-sandwiches/index.md")
        self.assertNotIn("{{<", twin)
        self.assertIn("(" + BASE + "posts/the-semiprime-sandwich/)", twin)
        code = read(os.path.relpath(local_path(post_url("Extending Python") + "index.md"), PUBLIC))
        self.assertNotIn("{{<", code)
        self.assertIn("```c\n", code)


class LlmsTxtTest(unittest.TestCase):
    """Format: https://llmstxt.org (H1, blockquote, prose, H2 link lists)."""

    def setUp(self):
        self.text = read("llms.txt")
        self.lines = self.text.splitlines()

    def test_structure(self):
        self.assertTrue(self.lines[0].startswith("# "), "first line must be the H1")
        self.assertEqual(sum(1 for l in self.lines if l.startswith("# ")), 1, "exactly one H1")
        first_content = next(l for l in self.lines[1:] if l.strip())
        self.assertTrue(first_content.startswith("> "), "H1 must be followed by a blockquote summary")
        self.assertNotRegex(self.text, r"\n#{3,} ", "only H1 and H2 headings are allowed")
        self.assertNotIn("{{", self.text)

    def test_when_to_use_section(self):
        self.assertIn("\n## When to use this site\n", self.text)
        section = self.text.split("## When to use this site", 1)[1].split("\n## ", 1)[0]
        self.assertGreaterEqual(section.count("\n- ["), 4)
        self.assertIn("Use for", section)

    def test_every_link_resolves_to_a_built_file(self):
        links = re.findall(r"^- \[[^\]]+\]\(([^)]+)\)", self.text, re.M)
        self.assertGreater(len(links), 30)
        for url in links:
            self.assertTrue(url.startswith("https://"), url)
            if url.startswith(BASE):
                self.assertFalse(url.endswith("/"), "llms.txt should link the Markdown copy, not the HTML page: " + url)
                self.assertTrue(os.path.exists(local_path(url)), "llms.txt links to a missing file: " + url)

    def test_has_optional_section_last(self):
        h2 = [l for l in self.lines if l.startswith("## ")]
        self.assertEqual(h2[-1], "## Optional")


class HomepageTest(unittest.TestCase):
    def setUp(self):
        self.head = parse("index.html")

    def test_metadata_signals(self):
        self.assertTrue(self.head.lang)
        canonical = [l["href"] for l in self.head.links if l.get("rel") == "canonical"]
        self.assertEqual(canonical, [BASE])
        self.assertTrue(self.head.meta.get("og:image", "").startswith("https://"))
        self.assertEqual(self.head.meta.get("og:type"), "website")
        self.assertIn("Platform engineering", self.head.meta.get("keywords", ""))

    def test_person_jsonld(self):
        self.assertEqual(len(self.head.jsonld), 1)
        graph = self.head.jsonld[0]["@graph"]
        person = next(n for n in graph if n["@type"] == "Person")
        site = next(n for n in graph if n["@type"] == "WebSite")
        self.assertEqual(site["author"], {"@id": person["@id"]})
        for key in ("name", "url", "description", "jobTitle", "sameAs", "knowsAbout"):
            self.assertTrue(person.get(key), key)
        self.assertEqual(person["address"]["@type"], "PostalAddress")
        self.assertEqual(person["contactPoint"]["@type"], "ContactPoint")
        self.assertIn("https://github.com/mottaquikarim", person["sameAs"])
        self.assertIn("Peloton", person["description"])

    def test_footer_links_trust_pages(self):
        for href in (
            "https://mottaquikarim.github.io/contact/",
            "https://mottaquikarim.github.io/privacy/",
            BASE + "llms.txt",
            BASE + "sitemap.xml",
        ):
            self.assertIn(href, self.head.anchors)


class PostTest(unittest.TestCase):
    def test_post_keeps_article_metadata(self):
        head = parse("posts/the-semiprime-sandwich/index.html")
        self.assertEqual(head.meta.get("og:type"), "article")
        self.assertEqual(head.jsonld[0]["@type"], "BlogPosting")
        self.assertEqual(head.jsonld[0]["author"]["name"], "Taq Karim")


class NotFoundTest(unittest.TestCase):
    def test_404_page_explains_and_links_out(self):
        head = parse("404.html")
        html = read("404.html")
        self.assertIn("page not found", html)
        self.assertEqual(head.meta.get("robots"), "noindex, follow")
        for href in (BASE + "llms.txt", BASE + "sitemap.xml"):
            self.assertIn(href, head.anchors)


if __name__ == "__main__":
    unittest.main()
