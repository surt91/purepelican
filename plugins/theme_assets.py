"""Compile the SCSS of the theme and bundle its CSS and JS files

Pelican copies the files in static/ on its own. This plugin adds the generated ones:

THEME_SCSS = {"css/blog.css": "sass/blog.scss"}         # paths relative to the theme
THEME_BUNDLES = {"js/all.js": ["js/a.js", "js/b.js"]}   # paths relative to static/
"""
from pathlib import Path

import rjsmin
import sass

from pelican import signals


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def bundle(files):
    parts = [f.read_text(encoding="utf-8") for f in files]
    if files[0].suffix == ".js":
        # a file may end without a semicolon
        return ";\n".join(rjsmin.jsmin(part) for part in parts)
    return "\n".join(parts)


def build_assets(pelican):
    settings = pelican.settings
    # the translated subsites use the files of the main site
    if not settings["THEME_STATIC_PATHS"]:
        return

    theme = Path(settings["THEME"])
    target = Path(settings["OUTPUT_PATH"]) / settings["THEME_STATIC_DIR"]

    for output, source in settings["THEME_SCSS"].items():
        write(target / output, sass.compile(filename=str(theme / source), output_style="compressed"))

    for output, sources in settings["THEME_BUNDLES"].items():
        write(target / output, bundle([theme / "static" / source for source in sources]))


def register():
    signals.finalized.connect(build_assets)
