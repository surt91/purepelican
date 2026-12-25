The plugins which are used by the theme and the sites based on it.

* `theme_assets`: compiles the SCSS of the theme and bundles CSS and JS files
* `search_index`: writes the content of all articles for the search with lunr
* `sitemap`: writes a sitemap for every language
* `german_quotes`: „German“ instead of “English” quotation marks on German pages
* `doi_details`: fetches (and caches) the details of publications
* `image_dimensions`: adds `width`, `height` and `loading="lazy"` to images

`search_index` and `sitemap` are based on plugins from
[pelican-plugins](https://github.com/getpelican/pelican-plugins), see
[`LICENSE`](LICENSE). Their history is in
[surt91/pelican-plugins](https://github.com/surt91/pelican-plugins).

The other plugins are installed as Python packages, which the sites list in their
`pyproject.toml`: `pelican-i18n-subsites`, `pelican-neighbors` and `pelican-render-math`.
