# Caravagna Lab website — content guide

This repository contains the Caravagna Lab website. Contributors edit Markdown
files under `content/`; the website itself is generated automatically.

When an approved change reaches `master`, the GitHub Action in
`.github/workflows/publish.yml` reads the Markdown, regenerates the pages and
external-data catalogues, checks the build, and publishes the result to
<https://caravagnalab.github.io/>.

Do not edit HTML, generated `.qmd` pages, JSON catalogues or `_site/`.

## How to update the website

1. Find the relevant Markdown file using the map below.
2. Edit only the content or metadata required for the change.
3. Add images to the appropriate `content/.../images/` folder.
4. Commit the changes on a branch and open a pull request.
5. Ask another lab member to check names, links, dates and images.
6. Merge the pull request. The GitHub Action builds and publishes the site.

The **Actions** tab on GitHub reports whether publication succeeded.

## Optional local preview on macOS

Run the executable helper from the repository root:

```bash
./preview-site.sh
```

It builds the complete website, stops and reports the error if the build fails,
and opens the local preview only after a successful build. Press `Ctrl+C` in the
terminal to stop the preview server.

## Content map

```text
content/
├── home/
│   ├── index.md
│   └── news.md
├── images/
├── research/
│   ├── overview/page.md
│   └── projects/
│       ├── page.md
│       └── items/*.md
├── outputs/
│   ├── publications/
│   │   ├── page.md
│   │   └── sources.md
│   └── software/
│       ├── page.md
│       └── packages.md
├── talks-outreach/
│   ├── page.md
│   └── items/*.md
├── team/
│   ├── page.md
│   ├── profiles/*.md
│   └── images/
└── join/
    ├── page.md
    └── opportunities/*.md
```

## `content/home/`

### `index.md`

Contains all static landing-page content: main statement, buttons, contact
details, map, research pillars, funders and the “Work with us” banner. Change
existing text and links without renaming CSS classes or `data-*` attributes.

### `news.md`

Contains every item in the rotating “News from the lab” banner.

```toml
+++
heading = "News from the lab"
interval_seconds = 6

[[items]]
date = "June 2026"
title = "Short news title"
text = "One short paragraph."
image = "content/images/news-image.png"
image_alt = "Accessible description of the image"
href = "publications.html"

[[items]]
date = "July 2026"
title = "Another news item"
text = "Another short paragraph."
image = "content/images/another-image.png"
image_alt = "Accessible description of the second image"
href = "projects.html"
+++
```

Every item requires `date`, `title`, `text`, `image`, `image_alt` and `href`.
Add another `[[items]]` block for every new item. `interval_seconds` controls
automatic rotation. Links inside `text` can use normal Markdown syntax:
`[link label](https://example.org/)`.

## `content/images/`

Contains shared illustrations, logos and funder artwork. Use lowercase
filenames without spaces. Prefer SVG for logos and PNG/JPG for illustrations.
Always supply alternative text where the image is referenced.

## `content/research/overview/`

### `page.md`

Contains the complete Research Overview: mission, technical programme, research
areas, workflow and collaborator logos. Preserve the existing layout classes.

## `content/research/projects/`

### `page.md`

Contains Projects page metadata and introductory text:

```toml
+++
page_title = "Projects"
page_description = "Short metadata description"
+++
```

### `items/*.md`

One file per funded project:

```toml
+++
order = 1
grant = "PROGRAMME · 2026–29"
title = "Project title"
image = "content/images/project.png"
image_alt = "Accessible description"
lead = "One-sentence objective."
open = true
facts = [
  { label = "Funding", value = "Funding information" },
  { label = "Programme", value = "Programme name" },
  { label = "Leadership", value = "Name · role" },
  { label = "Partners", value = "Partner institutions" }
]
+++

<p>One short project description.</p>
```

`order` controls position. `open` controls whether the card starts expanded.

## `content/outputs/publications/`

### `page.md`

Contains the visible Publications page, Featured/All-papers switch and complete
catalogue controls. Preserve IDs, classes and `data-*` attributes.

### `sources.md`

Contains exactly one line: the public Google Scholar profile URL.

Featured publications are chosen in the lab publication-control Google Sheet.
The maintainer synchronizes that selection to
`content/outputs/publications-control.json`; do not edit that JSON manually.

## `content/outputs/software/`

### `page.md`

Contains the visible Software page introduction and catalogue container.
Preserve IDs and classes.

### `packages.md`

Contains one package website URL per line:

```text
https://caravagnalab.github.io/revolver/
https://caravagnalab.github.io/mobster/
```

Descriptions, logos, papers and GitHub statistics are collected automatically.

## `content/talks-outreach/`

### `page.md`

Defines page metadata, banner and visible sections:

```toml
+++
page_title = "Talks & Outreach"
page_description = "Short metadata description"
hero_image = "content/images/talks-outreach-hero.png"
sections = [
  {
    category = "scientific",
    eyebrow = "Scientific presentations",
    title = "Section title",
    description = "Section description"
  }
]
+++
```

### `items/*.md`

One file per talk or outreach activity:

```toml
+++
order = 1
category = "scientific"
year = 2026
title = "Talk title"
venue = "Event or institution"
url = "https://..."
thumbnail = "https://..."
badge = "Lecture"
+++

<p>One short description.</p>
```

`thumbnail` is optional. `badge` defaults to “Watch”.

## `content/team/`

### `page.md`

Defines metadata, banner and displayed groups:

```toml
+++
page_title = "Team"
page_description = "Short metadata description"
hero_image = "content/images/team-hero.png"
sections = [
  {
    category = "phd",
    eyebrow = "Researchers in training",
    title = "PhD researchers",
    tinted = false
  }
]
+++
```

Profile categories are `leadership`, `postdoctoral`, `phd`, `student`,
`visiting` and `alumni`.

### `profiles/*.md`

Every profile requires only:

```toml
+++
name = "Name Surname"
category = "phd"
order = 20
+++
```

Add only fields relevant to that person:

```toml
role = "PhD programme · 2025–2028"
photo = "content/team/images/name-surname.jpg"
email = "name.surname@units.it"
research_interests = ["Topic one", "Topic two"]
summary = "Role in the lab · current institution"
featured = true
meeting = "https://booking-link"
positions = ["Current position"]
training = ["Degree or training item"]
thesis_title = "Official thesis title"
thesis_url = "https://official-thesis-record"
```

- `role` is shown above the name and determines PhD/alumni sorting.
- `summary` is required for visitors and alumni.
- `featured`, `meeting`, `positions` and `training` are normally PI-only.
- Both thesis fields are required to show the thesis button.
- The optional Markdown body is background information for active members.

Do not add a “Background” or “Training” heading: the site supplies that label.
Portraits belong in `content/team/images/`.

## `content/join/`

### `page.md`

Contains the complete Join-us page and enquiry form. Visible copy can change;
form IDs, field names, classes and `data-*` attributes must remain stable.

### `opportunities/*.md`

One file per route into the lab:

```toml
+++
order = 1
title = "Project-funded postdoc"
label = "Research position"
+++

<p>One short description.</p>
```

An optional external link uses `link_label`, `link_url` and `link_icon`.

## Generated files — do not edit

The GitHub Action recreates:

```text
people.qmd
projects.qmd
talks.qmd
includes/home-news.html
includes/join-opportunities.html
includes/publications-featured.html
assets/scholar-publications.json
assets/software-catalog.json
assets/software-build.json
_site/
```

If generated output is wrong, edit its Markdown source or ask the maintainer to
update the builder under `scripts/`.

## Pull-request checklist

- Names, roles, dates, affiliations and funding values are correct.
- New links open the intended destination.
- Images exist and have useful alternative text.
- News and project descriptions are short.
- No generated file was edited manually.
- No `.DS_Store`, temporary file or private document was committed.
- The GitHub Action finishes successfully after merge.
