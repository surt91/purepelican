#!/usr/bin/env python
"""Prepare the static files of the theme in the output directory.

usage: python themes/purepelican/build_assets.py output

This has to run before pelican: the assets plugin in combination with
i18n_subsites expects the files to be in the output directory already.
"""
import shutil
import sys
from pathlib import Path

import sass

theme = Path(__file__).resolve().parent
target = Path(sys.argv[1]) / "theme"

shutil.copytree(theme / "static", target, dirs_exist_ok=True)
css = sass.compile(filename=str(theme / "sass" / "blog.scss"), output_style="compressed")
(target / "css" / "blog.css").write_text(css, encoding="utf-8")
