#!/usr/bin/env python3
"""Build the People directory from the lab profiles."""

from __future__ import annotations

import html
import re
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PEOPLE_DIR = ROOT / "content" / "team" / "profiles"
OUTPUT = ROOT / "includes" / "people-directory.md"


def start_year(person: dict) -> int:
    """Return the first four-digit year in a profile role."""
    match = re.search(r"\b(20\d{2})\b", person.get("role", ""))
    return int(match.group(1)) if match else 0


def alumni_status(person: dict) -> tuple[int, str]:
    """Group alumni by the status displayed above their name."""
    status = person.get("role", "").casefold()
    if "phd" in status:
        rank = 0
    elif "postdoc" in status or "research associate" in status:
        rank = 1
    elif "student" in status:
        rank = 2
    else:
        rank = 3
    return rank, status


def section_sort_key(person: dict) -> tuple:
    if person["category"] == "phd":
        return (-start_year(person), person["order"], person["name"])
    if person["category"] == "alumni":
        return (*alumni_status(person), person["order"], person["name"])
    return person["order"], person["name"]


def read_record(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^\+\+\+\n(.*?)\n\+\+\+\n?(.*)$", text, re.S)
    if not match:
        raise ValueError(f"{path}: expected TOML front matter delimited by +++")
    try:
        data = tomllib.loads(match.group(1))
    except tomllib.TOMLDecodeError as error:
        raise ValueError(f"{path}: invalid TOML front matter: {error}") from error
    data["background"] = match.group(2).strip()
    data["source"] = path.name
    return data


def inline_md(text: str) -> str:
    escaped = html.escape(text)
    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escaped)
    return escaped


def markdown_fragment(text: str) -> str:
    if not text:
        return ""
    chunks: list[str] = []
    list_open = False
    for raw in text.splitlines():
        line = raw.strip()
        if line in {
            "**Training**",
            "**Current positions**",
            "**Background**",
        }:
            continue
        if line.startswith("- "):
            if not list_open:
                chunks.append("<ul>")
                list_open = True
            chunks.append(f"<li>{inline_md(line[2:])}</li>")
        else:
            if list_open:
                chunks.append("</ul>")
                list_open = False
            if line:
                chunks.append(f"<p>{inline_md(line)}</p>")
    if list_open:
        chunks.append("</ul>")
    return "".join(chunks)


def card(person: dict) -> str:
    links = []
    if person.get("pi_email"):
        links.append(
            '<a href="mailto:gcaravagna@units.it?subject=Caravagna%20Lab%20enquiry">'
            '<i class="bi bi-envelope" aria-hidden="true"></i> Email</a>'
        )
    elif person.get("email"):
        links.append(
            f'<a href="mailto:{html.escape(person["email"])}">'
            '<i class="bi bi-envelope" aria-hidden="true"></i> Email</a>'
        )
    if person.get("meeting"):
        links.append(
            f'<a href="{html.escape(person["meeting"])}" target="_blank" rel="noopener">'
            '<i class="bi bi-calendar3"></i> Meet Giulio</a>'
        )
    if person.get("thesis_title") and person.get("thesis_url"):
        thesis_title = html.escape(person["thesis_title"])
        links.append(
            f'<a class="team-thesis" href="{html.escape(person["thesis_url"])}" '
            f'target="_blank" rel="noopener" title="{thesis_title}" '
            f'aria-label="PhD thesis: {thesis_title}">'
            '<i class="bi bi-mortarboard"></i> PhD thesis</a>'
        )
    links_html = f'<div class="team-links">{"".join(links)}</div>' if links else ""
    details = []
    interests = person.get("research_interests", [])
    if interests and person["category"] not in {"visiting", "alumni"}:
        interests_html = "<ul>" + "".join(
            f"<li>{inline_md(interest)}</li>" for interest in interests
        ) + "</ul>"
        details.append(
            '<section class="people-profile-section"><h3>Research interests</h3>'
            f'<div class="team-background-content">{interests_html}</div></section>'
        )
    for field, label in (("positions", "Positions"), ("training", "Training")):
        entries = person.get(field, [])
        if entries:
            entries_html = "<ul>" + "".join(
                f"<li>{inline_md(entry)}</li>" for entry in entries
            ) + "</ul>"
            details.append(
                f'<section class="people-profile-section"><h3>{label}</h3>'
                f'<div class="team-background-content">{entries_html}</div></section>'
            )
    if person["background"] and person["category"] not in {"visiting", "alumni"}:
        details.append(
            '<section class="people-profile-section"><h3>Background</h3>'
            f'<div class="team-background-content">{markdown_fragment(person["background"])}</div>'
            "</section>"
        )
    name = html.escape(person["name"])
    portrait = (
        f'<img src="{html.escape(person["photo"])}" alt="" loading="lazy">'
        if person.get("photo") else '<i class="bi bi-person-fill people-avatar" aria-hidden="true"></i>'
    )
    role = html.escape(person.get("role", ""))
    lead_class = " people-profile-lead" if person["category"] == "leadership" else ""
    summary = f'<p>{html.escape(person["summary"])}</p>' if person.get("summary") else ""
    return (
        f'<li class="people-profile{lead_class}">'
        '<button type="button" class="people-trigger" aria-haspopup="dialog">'
        f'<span class="people-portrait">{portrait}</span><span>{name}</span></button>'
        f'<template><div class="people-profile-layout">'
        f'<div class="people-profile-sidebar"><span class="people-portrait">{portrait}</span>{links_html}</div>'
        f'<div class="people-profile-main"><h2 id="people-dialog-name">{name}</h2>'
        f'<p class="people-role">{role}</p>{summary}{"".join(details)}</div></div></template></li>'
    )


def alumni_entry(person: dict, show_period: bool) -> str:
    name = html.escape(person["name"])
    role = html.escape(person["role"])
    context = person.get("thesis_context", "")
    thesis = ""
    thesis_label = html.escape(context.split(" thesis", 1)[0] + " thesis") if context else "Thesis"
    if person.get("thesis_url"):
        url = html.escape(person["thesis_url"])
        title = html.escape(person.get("thesis_title", ""))
        thesis = (
            f'<a class="alumni-thesis" href="{url}" title="{title}" '
            f'aria-label="{thesis_label} by {name}"><i class="bi bi-mortarboard" '
            f'aria-hidden="true"></i> {thesis_label}</a>'
        )
    elif context:
        thesis = (
            f'<span class="alumni-thesis alumni-thesis-pending" title="Link pending">'
            f'<i class="bi bi-mortarboard" aria-hidden="true"></i> {thesis_label}'
            '<span class="visually-hidden"> (link pending)</span></span>'
        )
    position = html.escape(person.get("next_position") or "TBD")
    period = html.escape(str(person.get("period") or "—"))
    period_cell = f'<td class="people-period">{period}</td>' if show_period else ""
    return (
        f'<tr><th scope="row">{name}</th><td>{role}</td><td class="alumni-thesis-cell">{thesis}</td>'
        f'{period_cell}<td class="alumni-next">{position}</td></tr>'
    )


def visiting_entry(person: dict) -> str:
    name = html.escape(person["name"])
    period = html.escape(str(person.get("period") or person.get("role") or "—"))
    affiliation = html.escape(person.get("home_affiliation") or person.get("summary") or "—")
    return (
        f'<tr><th scope="row">{name}</th><td class="people-period">{period}</td>'
        f'<td>{affiliation}</td></tr>'
    )


def history_table(category: str, title: str, members: list[dict]) -> str:
    if category == "alumni":
        show_period = any(person.get("period") for person in members)
        labels = ["Name", "Role", '<span class="visually-hidden">Thesis</span>']
        if show_period:
            labels.append("Years in the lab")
        labels.append("Next Position")
        rows = "".join(alumni_entry(person, show_period) for person in members)
    else:
        labels = ["Name", "Visit", "Home group and institution"]
        rows = "".join(visiting_entry(person) for person in members)
    title = html.escape(title)
    headings = "".join(f'<th scope="col">{label}</th>' for label in labels)
    return (
        f'<div class="people-history-scroll" role="region" aria-label="{title}" tabindex="0">'
        f'<table class="people-history-table" aria-label="{title}"><thead><tr>{headings}</tr></thead>'
        f'<tbody>{rows}</tbody></table></div>'
    )


def main() -> None:
    page = read_record(ROOT / "content" / "team" / "page.md")
    records = [read_record(path) for path in PEOPLE_DIR.glob("*.md")]
    parts = ["```{=html}", '<div class="people-directory">']
    for section in page["sections"]:
        members = sorted(
            (person for person in records if person["category"] == section["category"]),
            key=section_sort_key,
        )
        if not members:
            continue
        category = section["category"]
        title = section["title"]
        history = category in {"alumni", "visiting"}
        group_class = f"people-group people-history people-{category}" if history else "people-group"
        parts.append(f'<section class="{group_class}"><h2>{html.escape(title)}</h2>')
        if history:
            parts.append(history_table(category, title, members))
        else:
            parts.extend(('<ul class="people-grid">', *(card(person) for person in members), '</ul>'))
        parts.append("</section>")
    parts.extend((
        '</div><dialog class="people-dialog" aria-labelledby="people-dialog-name">',
        '<form method="dialog"><button class="people-close" aria-label="Close profile" autofocus>×</button></form>',
        '<div class="people-dialog-content"></div></dialog>',
        "```",
    ))
    OUTPUT.write_text("\n".join(parts) + "\n", encoding="utf-8")
    print(f"People directory: {len(records)} profiles")


if __name__ == "__main__":
    main()
