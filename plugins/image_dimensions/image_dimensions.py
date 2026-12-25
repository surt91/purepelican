import os
import re
import logging
from functools import lru_cache
from urllib.parse import unquote, urlparse
from xml.etree import ElementTree

from bs4 import BeautifulSoup
from PIL import Image
from pelican import signals


logger = logging.getLogger(__name__)


# in px, as defined by CSS
SVG_UNITS = {"": 1, "px": 1, "pt": 96 / 72, "pc": 16, "in": 96, "cm": 96 / 2.54, "mm": 96 / 25.4}

# attribute values may contain a ">"
IMG_TAG = re.compile(r"""<img\b(?:"[^"]*"|'[^']*'|[^'">])*>""", re.IGNORECASE)


def start_postprocess(path, context):
    with open(path, 'r+', encoding='utf-8') as f:
        res = add_dimensions(f.read(), context)
        f.seek(0)
        f.truncate()
        f.write(res)


def add_dimensions(html, settings):
    # only touch the img tags: parsing and serializing the whole document with
    # BeautifulSoup leads to invalid closing tags like </meta> or </link>
    seen = set()

    def replace(match):
        tag = add_dimensions_to_tag(match.group(0), settings)
        # the first image is probably visible immediately
        if seen and "loading=" not in tag:
            tag = tag.replace("<img", '<img loading="lazy"', 1)
        seen.add(tag)
        return tag

    return IMG_TAG.sub(replace, html)


def local_path(image_source, settings):
    """Path of the image in the content directory, None for external images"""
    url = urlparse(image_source)
    if url.scheme == "data" or not url.path:
        return None
    if url.netloc and url.netloc != urlparse(settings['SITEURL']).netloc:
        return None

    # resolve relative paths, but do not leave the content directory
    path = os.path.normpath("/" + unquote(url.path)).lstrip("/")
    return os.path.join(settings['PATH'], path)


def add_dimensions_to_tag(tag, settings):
    img = BeautifulSoup(tag, "html.parser").img
    # do not overwrite explicitly set dimensions
    if img is None or not img.get("src") or img.get("width") or img.get("height"):
        return tag

    image_local = local_path(img["src"], settings)
    if image_local is None:
        return tag

    # the information of the original image is saved under the thumbnail
    try:
        img["width"], img["height"] = get_image_size(image_local)
    except (OSError, ValueError, ElementTree.ParseError):
        logger.warning(f"could not determine geometry of {img['src']}")
        return tag

    return str(img)


@lru_cache(None)
def get_image_size(image_file):
    if image_file.endswith(".svg"):
        return get_svg_size(image_file)
    with Image.open(image_file) as image:
        return image.size


def get_svg_size(image_file):
    svg = ElementTree.parse(image_file).getroot()
    try:
        return svg_length(svg.get("width")), svg_length(svg.get("height"))
    except ValueError:
        # without an absolute size the viewBox is used
        _, _, width, height = re.split(r"[\s,]+", svg.get("viewBox", "").strip())
        return round(float(width)), round(float(height))


def svg_length(length):
    match = re.fullmatch(r"([\d.]+)\s*(\w*)", (length or "").strip())
    if match is None or match.group(2) not in SVG_UNITS:
        raise ValueError(f"no absolute length: {length}")
    return round(float(match.group(1)) * SVG_UNITS[match.group(2)])


def register():
    signals.content_written.connect(start_postprocess)
