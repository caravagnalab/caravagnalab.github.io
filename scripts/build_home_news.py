#!/usr/bin/env python3
"""Build the homepage news list from Markdown."""
from html import escape
from pathlib import Path

from content_records import read_record

ROOT = Path(__file__).resolve().parents[1]
items = read_record(ROOT / "content/home/news.md")["items"]
rows = ['```{=html}']
for item in items:
    date = escape(item["date"])
    title = escape(item["title"])
    href = escape(item["href"])
    rows.append(
        f'<div class="index-row"><span class="record-type">{date}</span>'
        f'<a href="{href}">{title}</a></div>'
    )
rows.append('```')
output = ROOT / "includes/latest-news.md"
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text("\n".join(rows) + "\n", encoding="utf-8")
