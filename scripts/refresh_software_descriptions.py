"""Update the offline Software catalogue from R package DESCRIPTION files."""

from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
from urllib.parse import quote
from urllib.request import Request, urlopen

CONTENT = Path(__file__).resolve().parents[1] / "content" / "software"
CACHE = CONTENT / "descriptions.json"
DESCRIPTION_FIELD = re.compile(r"^Description:[ \t]*(.*(?:\n[ \t].*)*)", re.MULTILINE)


def refresh(item, overrides, previous):
    repo = item["repo"]
    name = repo["name"]
    docs_url = previous.get(name, {}).get("url") or (item.get("site") or {}).get("url")
    if name in overrides:
        return name, {"url": docs_url, "source": "editorial", **overrides[name]}

    branch = quote(repo["default_branch"], safe="")
    source_url = f"https://raw.githubusercontent.com/{repo['full_name']}/{branch}/DESCRIPTION"
    try:
        request = Request(source_url, headers={"User-Agent": "Caravagna Lab software catalogue"})
        with urlopen(request, timeout=12) as response:
            content = response.read().decode("utf-8-sig")
        match = DESCRIPTION_FIELD.search(content)
        if not match or not match[1].strip():
            raise ValueError("Description field missing or empty")
    except (OSError, ValueError) as error:
        cached = previous.get(name, {})
        if cached.get("source") == "package-description":
            print(f"{name}: retaining cached DESCRIPTION ({error})")
            return name, cached
        raise RuntimeError(f"{name}: cannot read package DESCRIPTION") from error

    return name, {
        "url": docs_url,
        "source": "package-description",
        "source_url": source_url,
        "description": " ".join(match[1].split()),
    }


def main():
    items = json.loads((CONTENT / "catalog.json").read_text())
    overrides = json.loads((CONTENT / "description-overrides.json").read_text())
    previous = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    with ThreadPoolExecutor(max_workers=5) as pool:
        result = dict(pool.map(lambda item: refresh(item, overrides, previous), items))
    CACHE.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(f"Cached {len(result)} software descriptions")


if __name__ == "__main__":
    main()
