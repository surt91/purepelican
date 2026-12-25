"""Write a sitemap.xml for every language

SITEMAP = {
    "exclude": [r"404\\.html"],              # regular expressions, matched with the start of the URL
    "priorities": {"articles": 0.5},        # for articles, pages and indexes
    "changefreqs": {"articles": "monthly"},
}

Based on the plugin of the pelican-plugins collection. Its successor, the package
pelican-sitemap (1.2.2), does not work with i18n_subsites: translated articles are
missing and the links to the translations are invalid.
"""
import re
from datetime import datetime
from pathlib import Path

from pelican import contents, signals

HEADER = """<?xml version="1.0" encoding="utf-8"?>
<urlset xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
xsi:schemaLocation="http://www.sitemaps.org/schemas/sitemap/0.9 http://www.sitemaps.org/schemas/sitemap/0.9/sitemap.xsd"
xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
"""

URL = """
<url>
<loc>{}/{}</loc>
<lastmod>{}</lastmod>
<changefreq>{}</changefreq>
<priority>{}</priority>
</url>
"""

FOOTER = """
</urlset>
"""


def last_modified(content):
    return getattr(content, "modified", content.date)


class SitemapGenerator:
    def __init__(self, context, settings, path, theme, output_path, **kwargs):
        config = settings.get("SITEMAP", {})
        self.context = context
        self.output_path = Path(output_path)
        self.siteurl = settings["SITEURL"]
        self.exclude = config.get("exclude", [])
        self.priorities = {"articles": 0.5, "pages": 0.5, "indexes": 0.5, **config.get("priorities", {})}
        self.changefreqs = {"articles": "monthly", "pages": "monthly", "indexes": "daily",
                            **config.get("changefreqs", {})}

    def entries(self):
        """Tuples of the kind, the URL, the path of the file and the date"""
        now = datetime.now().astimezone()
        for name in self.context["DIRECT_TEMPLATES"]:
            default = f"{name}.html"
            yield ("indexes", self.context.get(f"{name.upper()}_URL") or default,
                   self.context.get(f"{name.upper()}_SAVE_AS") or default, now)

        articles = self.context["articles"]
        translations = [translation for article in articles for translation in article.translations]
        for content in self.context["pages"] + articles + translations:
            if content.status == "published":
                kind = "articles" if isinstance(content, contents.Article) else "pages"
                yield kind, content.url, content.save_as, last_modified(content)

        for group in ("categories", "tags", "authors"):
            for index, members in self.context[group]:
                yield "indexes", index.url, index.save_as, max(map(last_modified, members), default=now)

    def generate_output(self, writer):
        with open(self.output_path / "sitemap.xml", "w", encoding="utf-8") as f:
            f.write(HEADER)
            for kind, url, save_as, date in self.entries():
                url = "" if url == "index.html" else url
                # pages can be disabled by an empty path
                if not save_as or not (self.output_path / save_as).exists():
                    continue
                if any(re.match(pattern, url) for pattern in self.exclude):
                    continue
                f.write(URL.format(self.siteurl, url, date.isoformat(timespec="seconds"),
                                   self.changefreqs[kind], self.priorities[kind]))
            f.write(FOOTER)


def get_generators(generators):
    return SitemapGenerator


def register():
    signals.get_generators.connect(get_generators)
