# Editing the website

Edit readable content here. Root `.qmd` files define page metadata and include the corresponding Markdown. Scripts listed in `_quarto.yml` read these sources and generate fragments in `includes/`. Some generated fragments are checked in because Quarto resolves includes before running the pre-render scripts. Edit their sources here. `_site/` contains the rendered site.

Paths in page text and asset fields are relative to the project root (for example `assets/example.webp` and `people.qmd`). The page bodies are `home/page.md`, `research/page.md`, `publications/page.md`, `software/page.md`, `team/directory.md`, `outreach/page.md`, `join/page.md` and `contacts/page.md`. The Outreach video entries are in `outreach/talks-and-outreach.md`. Team group names and ordering are in `team/page.md`.

## Add a person

Create `team/profiles/name-surname.md`. Use the category values in `team/page.md`; add the photo under `team/images/` and reference its project-relative path. Copy an existing profile for optional contacts, interests and training. Alumni profiles can use `thesis_context`, `thesis_title`, `thesis_url` and `next_position`. Leave the last field out when unknown.

```markdown
+++
name = "Name Surname"
category = "phd"
role = "PhD student"
order = 40
+++

A short background paragraph.
```

## Add a news item

Insert a new `[[items]]` block at the top of `home/news.md`. The carousel displays the first five entries in file order. Omit `image` and `image_alt` for text-only entries. For a new image, place it under `assets/` and ensure it is included in Quarto's project resources.

```toml
[[items]]
date = "December 2026"
title = "New release from the lab"
text = "One or two sentences describing the news."
```

## Add or highlight a paper

For **Whole papers**, the DOI must be in `publications/publications-control.json` with `website` set. That JSON is the local snapshot of the publication control table. The Scholar snapshot supplies bibliographic metadata and preprint candidates; `preprint-status.json` supplies deposit dates and links to published versions.

A file in `publications/items/` annotates a DOI already known to the catalogue. It can set the highlight order, citation details or figure and credits. The filename prefix is for organisation; `highlight_order` controls display order and the site shows at most five highlights. Copy `01-incommon.md` for a complete figure example.

```markdown
+++
doi = "10.1038/s41588-026-02666-z"
highlight_order = 1
citation_details = "58, 1906–1917"
+++
```

## Add a thesis project

Create one file per thesis in `join/theses/`. Only `open` records display; use `draft`, `taken` or `archived` to hide a record. The optional `supervisor` is the filename stem of an active People profile other than the PI. Omit it while the internal supervisor is to be confirmed.

```markdown
+++
title = "Example thesis topic"
level = "BSc/MSc"
status = "draft"
supervisor = "lucrezia-valeriani"
prerequisites = "Python and introductory genomics"
order = 10
+++

Describe the research question and the expected deliverable.
```
