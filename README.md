This is a heavy modified fork of [Elegant - a theme for Pelican](http://oncrashreboot.com/pelican-elegant).

In your `pelican.conf` you need to do

```python
from themes.purepelican.settings import *
```

This also sets `THEME`, `PLUGIN_PATHS` and further defaults, see [`settings.py`](settings.py).
The theme expects at least the plugin `theme_assets` from [`plugins/`](plugins/) and the package `pelican-i18n-subsites`
and needs the packages `libsass`, `rjsmin`, `typogrify`, `beautifulsoup4` and `pillow`.

The theme has two variants:

* a blog with categories, tags, archive and search (default)
* a portfolio on a single page, with a list of publications and a timeline. Set in your `pelicanconf.py`, after the import:

```python
SINGLE_PAGE = True
DIRECT_TEMPLATES = ('index', '404')
```

The strings in the templates are English, the translations are in `translations/`, see [`babel.md`](babel.md).
