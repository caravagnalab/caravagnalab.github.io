#!/usr/bin/env python3
"""Build a compact carousel from the newest-first Markdown news list."""

import html
import re
from pathlib import Path

from content_records import read_record

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "content" / "home" / "news.md"
OUTPUT = ROOT / "includes" / "home-news.md"


def main() -> None:
    record = read_record(SOURCE)
    slides = []
    for index, item in enumerate(record["items"][:5]):
        title = html.escape(item["title"])
        date = html.escape(item["date"])
        text = html.escape(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", item["text"]))
        photo = ""
        if item.get("image"):
            image = html.escape(item["image"])
            alt = html.escape(item.get("image_alt", ""))
            photo = f'<img src="{image}" alt="{alt}">'
        hidden = " hidden" if index else ""
        slides.append(
            f'<li class="home-news-slide"{hidden}>{photo}'
            f'<div><p class="home-news-date">{date}</p><h3>{title}</h3><p>{text}</p></div></li>'
        )
    heading = html.escape(record["heading"])
    controls = (
        '<div class="home-news-navigation" role="group" aria-label="News navigation">'
        '<button type="button" data-news-step="-1" aria-label="Previous news"><span aria-hidden="true">◀</span></button>'
        '<button type="button" data-news-step="1" aria-label="Next news"><span aria-hidden="true">▶</span></button>'
        '</div>'
    ) if len(slides) > 1 else ""
    OUTPUT.write_text(
        '```{=html}\n<section class="home-index home-news" aria-labelledby="home-news-title">'
        f'<h2 id="home-news-title">{heading}</h2><ul class="home-news-stage" tabindex="0" '
        f'aria-label="Recent news. Rotation pauses while focused.">{"".join(slides)}</ul>{controls}</section>\n'
        '<script src="assets/home-news.js" defer></script>\n```\n',
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
