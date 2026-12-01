# Cancer Data Science Lab website

The website is built with Quarto and deployed to [GitHub Pages](https://caravagnalab.github.io/) by the workflow in `.github/workflows/publish.yml`. Changes reaching `main` trigger a build and deploy. The scheduled build runs every Monday and refreshes the external catalogues. You can also run the workflow from the Actions tab.

## Update the content

| Page | Source |
| --- | --- |
| Home | `index.qmd` and `content/home/news.md` |
| Research | `research.qmd` and one Markdown file per grant under `content/research/projects/items/` |
| Publications | `content/publications/items/` for highlights and figures, with bibliography snapshots in `content/publications/` |
| Software | `content/software/catalog.json` for the package list and `description-overrides.json` for exceptions. Package introductions are refreshed from repository `DESCRIPTION` files. |
| People | `content/team/page.md` and one Markdown file per person under `content/team/profiles/` |
| Talks & Outreach | `content/outreach/talks-and-outreach.md` |
| Join us | `content/join/page.md` and `content/join/opportunities/` |

For each funded project, edit its grant title, code, years, funding, funder, investigator and collaborators in its Markdown file. The build uses those records to draw the timeline and populate the detail panels and maps.

For publication highlights, use the DOI and `highlight_order` in the paper’s Markdown. Place the selected figure in `assets/publication-figures/` and set the image fields in the record. Preprints are displayed separately.

For People, update the profile Markdown and set `photo` to an image path under `content/team/images/`. A profile without `photo` shows the standard placeholder. The optional `period` field supplies the Alumni years or the visiting year.

Treat `includes/` as generated output. Quarto expects those files to exist before the first render, so the repository carries copies. The pre-render scripts regenerate them from the sources. The rendered `_site/` is ignored.

## Preview locally

Install Quarto and Python 3.11 or newer, then run `quarto render` from the repository root. Open `_site/index.html`, or run `./preview-site.sh` to build and start a local preview server.
