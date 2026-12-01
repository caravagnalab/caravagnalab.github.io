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
    partners = item.get("partners", [])
    logos = " ".join(logo_link(partner, "project-partner") for partner in partners)
    collaborator_section = (
        f'<div class="project-partners"><p><strong>Collaborating institutions</strong></p><p>{logos}</p></div>'
        if partners else ""
    )
    grant_label = " · ".join(filter(None, (item["code"], item.get("programme"), period(item))))
    funding = escape(item["funding"])
    if item.get("funding_url"):
        funding = f'<a class="project-source" href="{escape(item["funding_url"])}">{funding}</a>'
    return f"""
::::::: {{#{item['anchor']} .funded-project}}

:::: {{.project-heading}}
### {item['title']}

[{grant_label}]{{.grant-label}}
::::

::::: {{.project-map-column}}
:::: {{.project-map-slot}}
::::

```{{=html}}
{collaborator_section}
```
:::::

::::: {{.project-details-column}}
:::: {{.project-description}}
{item['body']}
::::

```{{=html}}
<div class="project-facts">
<p><strong>Funding</strong></p>
<p>{funding}</p>
<div class="project-funder"><p><strong>Funder</strong></p>
<p>{logo_link(item["funder"], "institution-link")}</p></div>
<p><strong>Principal Investigator</strong></p>
<p>{escape(item["principal_investigator"])}</p>
</div>
```
:::::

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
