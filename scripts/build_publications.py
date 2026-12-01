"""Build the prototype's publication views from local bibliographic snapshots."""

from calendar import monthrange
from datetime import date
from html import escape
import json
from pathlib import Path

from content_records import read_record

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "content" / "publications"
LENSES = ("Computational", "Biology and clinical")


def read(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def is_preprint(venue):
    return any(server in venue.casefold() for server in
               ("biorxiv", "medrxiv", "arxiv", "research square", "chemrxiv", "preprints.org"))


def catalogue(*, use_preprint_status=True):
    headers, *rows = read("publications-control.json")["values"]
    scholar = read("scholar-publications.json")["publications"]
    snapshots = {}
    for item in scholar:
        if doi := item.get("doi"):
            snapshots.setdefault(doi.casefold(), item)
    annotations = read("editorial.json")
    for path in sorted((DATA / "items").glob("*.md")):
        editorial = read_record(path)
        doi = editorial.pop("doi").strip().casefold()
        annotations[doi] = {**annotations.get(doi, {}), **editorial}
    records = {}
    for row in rows:
        record = dict(zip(headers, row))
        if not record.get("doi"):
            continue
        doi = record["doi"].casefold()
        snapshot = snapshots.get(doi, {})
        if snapshot.get("published_doi"):
            record["published_doi"] = snapshot["published_doi"]
        record.update(annotations.get(doi, {}))
        record.update(doi=doi, authors=record.get("authors") or snapshot.get("authors", ""))
        if not record.get("website"):
            continue
        record["preprint"] = is_preprint(record["journal"])
        records[doi] = record
    for item in scholar:
        if not item.get("year") or not is_preprint(item.get("venue", "")):
            continue
        doi = (item.get("doi") or "").casefold()
        key = doi or item["url"]
        if key in records:
            continue
        annotation = annotations.get(doi, {})
        records[key] = {
            "doi": doi, "url": item["url"], "title": item["title"],
            "journal": item["venue"], "year": int(item["year"]),
            "authors": item.get("authors", ""), "preprint": True,
            "published_doi": item.get("published_doi"), **annotation,
        }
    if use_preprint_status and (DATA / "preprint-status.json").exists():
        for doi, status in read("preprint-status.json").items():
            if doi in records:
                records[doi].update(status)
    return records


def ranking(item):
    lead = bool(item.get("first / joint first") or item.get("last / joint last"))
    return (bool(item.get("pin")), 2 * lead + bool(item.get("corresponding")),
            bool(item.get("topic")), int(item["year"]), bool(item.get("output")), item["title"])


def select(records):
    highlights = [item for item in records if not item["preprint"] and item.get("highlight_order")]
    if highlights:
        return sorted(highlights, key=lambda item: item["highlight_order"])[:5]

    candidates = sorted((item for item in records if item.get("featured") and not item["preprint"]
                         and item.get("kind") != "review"), key=ranking, reverse=True)
    picked = [item for lens in LENSES for item in [p for p in candidates if p.get("lens") == lens][:2]]
    return sorted(picked, key=ranking, reverse=True)


def metadata(item):
    if item["preprint"] and item.get("first_posted"):
        posted = date.fromisoformat(item["first_posted"]).strftime("%d %b %Y").lstrip("0")
        return f'{escape(item["journal"])} · Preprint · {posted}'
    volume = f' {escape(item["citation_details"])}' if item.get("citation_details") else ""
    return f'<cite>{escape(item["journal"])}</cite>{volume} ({item["year"]})'


def title_link(item, tag="h3"):
    url = f'https://doi.org/{item["doi"]}' if item["doi"] else item["url"]
    return f'<{tag}><a href="{escape(url)}">{escape(item["title"])}</a></{tag}>'


def figure(item):
    f = item.get("figure")
    if not f or not (ROOT / f["asset"]).exists():
        return ""
    source = f.get("source") or f'https://doi.org/{item["doi"]}'
    return (
        f'<figure class="paper-figure"><a href="{escape(source)}"><img src="{escape(f["asset"])}" '
        f'alt="{escape(f.get("alt", ""))}"></a></figure>'
    )


def figure_credits(items):
    credits = []
    for item in items:
        f = item.get("figure", {})
        if not f.get("credit") or not figure(item):
            continue
        source = f.get("source") or f'https://doi.org/{item["doi"]}'
        licence = f' · <a href="{escape(f["license_url"])}">{escape(f["license"])}</a>' if f.get("license_url") else ""
        label = f.get("label") or item["title"]
        credits.append(f'<li><a href="{escape(source)}">{escape(label)}</a> · {escape(f["credit"])}{licence}</li>')
    if not credits:
        return ""
    return f'<details class="publication-credits"><summary>Figure credits</summary><ul>{"".join(credits)}</ul></details>'



def publish(item):
    anchor = ' id="population-genetics-review"' if item.get("kind") == "review" else ""
    return (
        f'<article class="selected-paper" lang="en"{anchor}>'
        f'<div>{title_link(item)}'
        f'<p class="paper-authors">{escape(item["authors"])}</p>'
        f'<p class="paper-meta">{metadata(item)}</p></div>'
        f'{figure(item)}</article>'
    )


def plain(item):
    authors = f'<p class="archive-authors">{escape(item["authors"])}</p>'
    return (f'<article class="archive-paper" data-year="{item["year"]}" data-authors="{escape(item["authors"])}" lang="en">'
            f'<p class="paper-meta">{metadata(item)}{" · Preprint" if item["preprint"] and not item.get("first_posted") else ""}</p>'
            f'{title_link(item, "h4")}{authors}</article>')


def main():
    records = catalogue()
    visible = [item for item in records.values()
               if not item["preprint"] or not item.get("published_doi")]
    selected = select(visible)
    ordered = sorted(visible, key=lambda p: (-int(p["year"]), p["title"].casefold()))
    today = date.today()
    cutoff_year = today.year - 2
    cutoff = today.replace(year=cutoff_year, day=min(today.day, monthrange(cutoff_year, today.month)[1]))
    preprints = sorted((item for item in ordered if item["preprint"]
                        and cutoff.isoformat() <= (item.get("first_posted") or "") <= today.isoformat()),
                       key=lambda item: item["first_posted"], reverse=True)
    years = sorted({int(item["year"]) for item in ordered},reverse=True)
    year_options = "".join(f"<option>{year}</option>" for year in years)
    html = f"""<!-- Generated from content/publications. -->
```{{=html}}
<div class="publication-controls">
<div class="publication-views" role="group" aria-label="Publication view" hidden>
<button type="button" data-paper-view="paper-preprints" aria-controls="paper-preprints" aria-pressed="true">Preprints</button>
<button type="button" data-paper-view="paper-highlights" aria-controls="paper-highlights" aria-pressed="false">Highlights</button>
<button type="button" data-paper-view="paper-all" aria-controls="paper-all" aria-pressed="false">Whole papers</button>
</div>
<a class="publication-scholar" href="https://scholar.google.com/citations?user=iktXWosAAAAJ&amp;hl=en"><i class="bi bi-mortarboard" aria-hidden="true"></i> PI’s Google Scholar</a>
</div>
<section class="publication-section" id="paper-preprints" aria-label="Preprints">
{''.join(map(plain, preprints)) or '<p>No active preprints listed.</p>'}
</section>
<section class="publication-section" id="paper-highlights" aria-label="Highlights">
{''.join(map(publish, selected))}
{figure_credits(selected)}
</section>
<section class="publication-section" id="paper-all" aria-label="Whole papers">
<div class="publication-filters" hidden>
<label>Search publications <input type="search" id="paper-search" placeholder="Title, author or journal"></label>
<label>Year <select id="paper-year"><option value="">All years</option>{year_options}</select></label>
</div>
<p class="paper-count" role="status">{len(ordered)} works</p>
{''.join(map(plain,ordered))}
</section>
```
"""
    (ROOT/"includes"/"publications.md").write_text(html,encoding="utf-8")
    print("Selected papers:", " | ".join(p["title"] for p in selected))
    print(f"Preprints: {len(preprints)} · Whole papers: {len(ordered)}")


if __name__ == "__main__":
    main()
