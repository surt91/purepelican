"""Replace “English” by „German“ quotation marks on German pages

Typogrify only knows the English ones.
"""
from pathlib import Path

from pelican import signals

GERMAN = str.maketrans({"“": "„", "”": "“"})


def replace_quotes(path, context):
    if context["DEFAULT_LANG"] != "de" or not path.endswith(".html"):
        return
    file = Path(path)
    file.write_text(file.read_text(encoding="utf-8").translate(GERMAN), encoding="utf-8")


def register():
    signals.content_written.connect(replace_quotes)
