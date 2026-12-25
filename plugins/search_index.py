"""Write the content of all pages and articles to search_index.js

The search page loads this file and lunr searches in it, see
static/js/lunr-search-result.js. Based on the plugin tipue_search by Talha Mansoor.
"""
import json
from pathlib import Path

from bs4 import BeautifulSoup

from pelican import signals

SIMPLE_QUOTES = str.maketrans({"“": '"', "”": '"', "’": "'"})


def plain_text(html):
    text = BeautifulSoup(html, "html.parser").get_text(" ", strip=True)
    return " ".join(text.translate(SIMPLE_QUOTES).split())


class SearchIndexGenerator:
    def __init__(self, context, settings, path, theme, output_path, **kwargs):
        self.context = context
        self.output_path = output_path
        self.prefix = "" if settings["RELATIVE_URLS"] else settings["SITEURL"] + "/"

    def entry(self, page):
        return {
            "title": plain_text(page.title),
            "text": plain_text(page.content),
            "tags": page.category.name if hasattr(page, "category") else "",
            "url": self.prefix + page.url,
        }

    def generate_output(self, writer):
        entries = [self.entry(page) for page in self.context["pages"] + self.context["articles"]]
        data = json.dumps(entries, separators=(",", ":"), ensure_ascii=False)
        Path(self.output_path, "search_index.js").write_text(f"var search_index = {data};", encoding="utf-8")


def get_generators(generators):
    return SearchIndexGenerator


def register():
    signals.get_generators.connect(get_generators)
