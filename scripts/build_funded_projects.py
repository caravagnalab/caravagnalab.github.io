"""Generate the Quarto project timeline and panels from Markdown records."""

from html import escape
from pathlib import Path
import re

from content_records import read_record

ROOT = Path(__file__).resolve().parents[1]
ITEMS = ROOT / "content" / "research" / "projects" / "items"
OUTPUT = ROOT / "includes" / "funded-projects.md"


def period(project):
    start, end = project["start_year"], project["end_year"]
    if start == end:
        return str(start)
    return f"{start}–{end % 100:02d}" if start // 100 == end // 100 else f"{start}–{end}"


def timeline(projects):
    first_year = min(item["start_year"] for item in projects)
    last_year = max(item["end_year"] for item in projects)
    years = "".join(f"<span>{year}</span>" for year in range(first_year, last_year + 1))
    tracks = []
    for item in projects:
        first_column = item["start_year"] - first_year + 1
        end_column = item["end_year"] - first_year + 2
        tracks.append(f"""
<button type="button" class="grant-track" aria-expanded="false" aria-controls="{item['anchor']}" style="--start:{first_column};--end:{end_column}">
  <span class="grant-track-name"><small>{escape(item['code'])} · {period(item)}</small><span class="grant-track-title">{escape(item['title'])}</span></span>
  <span class="grant-plot" aria-hidden="true"><span class="grant-bar"></span></span>
</button>""")
    return f"""
```{{=html}}
<div class="grant-timeline" style="--grant-years:{last_year - first_year + 1}" hidden>
<div class="grant-timeline-axis">
<strong>Project timeline</strong>
<div class="grant-timeline-years" aria-hidden="true">{years}</div>
</div>
{''.join(tracks)}
</div>
```
"""


def logo_link(institution, css_class):
    if not institution.get("url"):
        return (f'<span class="{css_class}">'
                f'<img src="{escape(institution["logo"])}" alt="{escape(institution["name"])}"></span>')
    attributes = ""
    if all(key in institution for key in ("city", "lon", "lat")):
        fields = {"city": institution["city"], "lon": institution["lon"], "lat": institution["lat"],
                  "label-position": institution.get("label_position", "below")}
        attributes = "".join(f' data-{key}="{escape(str(value))}"' for key, value in fields.items())
    return (
        f'<a href="{escape(institution["url"])}" class="{css_class}" '
        f'aria-label="{escape(institution["name"])}"{attributes}>'
        f'<img src="{escape(institution["logo"])}" alt=""></a>'
    )


def panel(item):
    units = {"name": "University of Trieste", "logo": "assets/units-research.svg",
             "url": "https://www.units.it/"}
    host_logo = logo_link(units, "project-partner")
    logos = " ".join(logo_link(partner, "project-partner") for partner in item.get("partners", []))
    grant_label = " · ".join(filter(None, (item["code"], item.get("programme"), period(item))))
    funding = escape(item["funding"])
    lab_funding = item.get("lab_funding")
    funding_share = f'<span class="project-funding-share">Lab share: {escape(lab_funding)}</span>' if lab_funding else ""
    announcement = item.get("announcement_url")
    source = (f'<a class="project-source" href="{escape(announcement)}">UniTS funding announcement</a>'
              if announcement else "")
    co_pi = item.get("co_principal_investigator")
    co_pi_fact = (f'<div><dt>Co-Principal Investigator</dt><dd>{escape(co_pi)}</dd></div>'
                  if co_pi else "")
    funder = {key: item["funder"][key] for key in ("name", "logo")}
    return f"""
::::::: {{#{item['anchor']} .funded-project}}

:::: {{.project-heading}}
### {item['title']}

[{grant_label}]{{.grant-label}}
::::

::::: {{.project-details-column}}
:::: {{.project-description}}
{item['body']}
::::

```{{=html}}
<dl class="project-facts project-facts-grid">
<div><dt>Funding</dt><dd>{funding}{funding_share}</dd>{source}</div>
<div><dt>Principal Investigator</dt><dd>{escape(item["principal_investigator"])}</dd></div>
{co_pi_fact}
<div class="project-funder-fact"><dt>Funder</dt><dd>{logo_link(funder, "institution-link")}</dd></div>
</dl>
```
:::::

::::: {{.project-map-column}}
:::: {{.project-map-slot}}
::::

:::::

```{{=html}}
<div class="project-partners project-institutions"><p><strong>Collaborating institutions</strong></p><div class="project-institution-logos"><div class="project-host">{host_logo}<span>Host institution</span></div>{logos}</div></div>
```

:::::::
"""


def main():
    projects = []
    for file in sorted(ITEMS.glob("*.md")):
        item = read_record(file)
        if item["start_year"] > item["end_year"]:
            raise ValueError(f"{file.name}: start_year exceeds end_year")
        slug = re.sub(r"^\d+-", "", file.stem)
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", slug):
            raise ValueError(f"{file.name}: use a lowercase filename with hyphens")
        item["anchor"] = f"project-{slug}"
        if any(project["anchor"] == item["anchor"] for project in projects):
            raise ValueError(f"{file.name}: duplicate project slug")
        projects.append(item)
    projects.sort(key=lambda project: (project["start_year"], project["end_year"]), reverse=True)
    sections = timeline(projects) + "".join(map(panel, projects)) if projects else ""
    rendered = "<!-- Generated from content/research/projects/items. -->\n" + sections
    if not OUTPUT.exists() or OUTPUT.read_text() != rendered:
        OUTPUT.write_text(rendered, encoding="utf-8")
    print(f"Funded projects: {len(projects)} Markdown records")


if __name__ == "__main__":
    main()
