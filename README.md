# Cancer Data Science Lab website

Quarto sources for the lab website. Use `./preview-site.sh` for a local preview.
Quarto runs the generators in `scripts/` before rendering. Edit the source
pages and the data in `content/` rather than the generated pages in `_site/`.

Publications use the snapshots in `content/publications/`. The GitHub Pages
workflow refreshes the Scholar catalogue and checks preprint publication links
before rendering. The workflow publishes from `master`, with push, weekly,
and manual triggers. Development branches do not publish.
