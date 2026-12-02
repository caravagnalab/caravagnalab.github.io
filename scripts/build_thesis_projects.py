"""Generate the public catalogue from open thesis records."""
from html import escape
from pathlib import Path

from content_records import read_record, records_in

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "content/team/profiles"


def main():
    blocks = []
    pi = "Giulio Caravagna"
    for item in records_in(ROOT / "content/join/theses"):
        if item["status"] not in {"draft", "open", "taken", "archived"}:
            raise ValueError(f'{item["source"]}: invalid project status')
        if item["status"] != "open":
            continue
        slug = item.get("supervisor")
        supervisor_name = "To be confirmed"
        if slug:
            profile = PROFILES / (slug + ".md")
            if profile.parent != PROFILES or slug == "giulio-caravagna" or not profile.is_file():
                raise ValueError(f'{item["source"]}: select an internal supervisor other than the PI')
            supervisor = read_record(profile)
            if supervisor["category"] in {"alumni", "visiting"}:
                raise ValueError(f'{item["source"]}: supervisor must be a lab member')
            supervisor_name = escape(supervisor["name"])
        blocks.append(
            f'### {escape(item["title"])}\n\n'
            f'{item["body"]}\n\n'
            f'<p class="thesis-meta">{escape(item["level"])} · Lab supervisor: '
            f'{supervisor_name} · PI: {pi}<br>'
            f'Prerequisites: {escape(item["prerequisites"])}</p>'
        )
    output = "\n\n".join(blocks) or (
        "No thesis projects are currently advertised. You can still send your own idea "
        "or ask us to suggest a project."
    )
    (ROOT / "includes/thesis-projects.md").write_text(output + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
