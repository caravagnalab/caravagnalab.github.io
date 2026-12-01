"""Render the existing GitHub software catalogue as static Quarto content."""

from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "software" / "catalog.json"


def topic_label(topic):
    return topic.replace("-", " ")


def card(item, descriptions):
    repo = item["repo"]
    site = item.get("site") or {}
    paper = item.get("paper") or {}
    name = repo["name"]
    entry = descriptions.get(name, {})
    links = []
    docs_url = entry.get("url") or site.get("url")
    if docs_url:
        label = entry.get("label", "Documentation")
        links.append(f'<a class="tool-docs" href="{escape(docs_url)}">{escape(label)}</a>')
    links.append(f'<a href="{escape(repo["html_url"])}">GitHub</a>')
    if paper.get("url"):
        options = {
            "incommon": ("https://doi.org/10.1038/s41588-026-02666-z", "Nature Genetics · 2026"),
        }
        url, reference = options.get(name.lower(), (paper["url"], " · ".join(str(paper[key]) for key in ("journal", "year") if paper.get(key))))
        detail = f' <span>{escape(reference)}</span>' if reference else ""
        links.append(f'<a href="{escape(url)}">Paper{detail}</a>')

    logo_path = Path("assets/software-logos") / f"{name}.png"
    mark = f'<img src="{logo_path}" alt="" loading="lazy">' if (ROOT / logo_path).is_file() else f'<span>{escape(name[:2].upper())}</span>'
    license_id = (repo.get("license") or {}).get("spdx_id")
    license_label = license_id if license_id and license_id != "NOASSERTION" else "License not declared"
    topics = repo.get("topics") or []
    tags = "".join(f'<li>{escape(topic_label(topic))}</li>' for topic in topics)
    description = entry.get("description") or site.get("description") or repo.get("description") or ""
    return f"""
<article class="tool-entry" data-name="{escape(name.casefold())}" data-topics="{escape(' '.join(topics))}">
<div class="tool-mark" aria-hidden="true">{mark}</div>
<div class="tool-content">
<h2>{escape(name)}</h2>
<p>{escape(description)}</p>
<ul class="tool-topics" aria-label="Topics">{tags}</ul>
<div class="tool-links">{''.join(links)}</div>
</div>
<div class="tool-repo" role="group" aria-label="Repository details">
<p><span data-metric="stargazers_count">{repo['stargazers_count']}</span> stars · <span data-metric="forks_count">{repo['forks_count']}</span> forks</p>
<p>{escape(license_label)}</p>
<p><a href="{escape(repo['html_url'])}/issues"><span data-metric="open_issues_count">{repo['open_issues_count']}</span> open issues</a></p>
</div>
</article>
"""


def main():
    items = json.loads(SOURCE.read_text())
    topics = sorted({topic for item in items for topic in item["repo"].get("topics", [])})
    options = "".join(f'<option value="{escape(topic)}">{escape(topic_label(topic))}</option>' for topic in topics)
    descriptions = json.loads(SOURCE.with_name("descriptions.json").read_text())
    parts = "".join(card(item, descriptions) for item in items)
    html = f"""<!-- Generated from content/software/catalog.json. -->
```{{=html}}
<section class="tool-catalog" aria-label="Software catalogue">
<div class="tool-controls" hidden>
<label>Find a tool <input type="search" id="tool-query" placeholder="Name, topic or method"></label>
<label>Topic <select id="tool-topic"><option value="">All topics</option>{options}</select></label>
</div>
<div class="tool-summary"><p id="tool-count" role="status">{len(items)} tools</p><p id="tool-data">Repository data from the saved GitHub catalogue</p></div>
<div id="tool-list">{parts}</div>
</section>
```
"""
    (ROOT / "includes" / "software.md").write_text(html, encoding="utf-8")
    print(f"Software: {len(items)} tools from the GitHub catalogue")


if __name__ == "__main__":
    main()
