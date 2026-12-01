"""Check the publication status of candidates in the local Scholar catalogue."""
import json
from datetime import date
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from build_publications import DATA, catalogue

OUTPUT = DATA / "preprint-status.json"


def fetch(url):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "CaravagnaLabPublications/1.0"})
    try:
        with urlopen(request, timeout=15) as response:
            return json.load(response)
    except HTTPError as error:
        if error.code == 404:
            return {}
        raise


def status(paper):
    encoded = quote(paper["doi"], safe="/")
    venue = paper["journal"].casefold()
    server = next((name for name in ("biorxiv", "medrxiv") if name in venue), None)
    if server:
        versions = fetch(f"https://api.biorxiv.org/details/{server}/{encoded}/na/json").get("collection", [])
        if versions:
            published = next((v["published"] for v in versions if (v.get("published") or "").startswith("10.")), None)
            if published:
                return {"published_doi": published}
    else:
        versions = []
    work = fetch(f"https://api.crossref.org/works/{encoded}").get("message", {})
    relations = work.get("relation", {}).get("is-preprint-of", [])
    if relations:
        return {"published_doi": relations[0]["id"]}
    posted = work.get("posted", {}).get("date-parts", [[]])[0]
    if versions:
        first_posted = min(v["date"] for v in versions)
    elif len(posted) == 3 and work.get("type") == "posted-content":
        first_posted = date(*posted).isoformat()
    else:
        return None
    return {"first_posted": first_posted}


def main():
    saved = json.loads(OUTPUT.read_text()) if OUTPUT.exists() else {}
    errors = 0
    for paper in catalogue(use_preprint_status=False).values():
        doi = paper["doi"]
        if not doi or not paper["preprint"] or int(paper["year"]) < date.today().year - 2:
            continue
        if paper.get("published_doi") or saved.get(doi, {}).get("published_doi"):
            continue
        try:
            result = status(paper)
        except (URLError, TimeoutError, ValueError) as error:
            print(f"{doi}: {error}")
            errors += 1
            continue
        if result:
            saved[doi] = result
            print(f"{doi}: {result}")
    temporary = OUTPUT.with_suffix(".tmp")
    temporary.write_text(json.dumps(saved, indent=2, sort_keys=True) + "\n")
    temporary.replace(OUTPUT)
    if errors:
        raise SystemExit(f"{errors} lookup failures. Saved successful results and kept previous records.")


if __name__ == "__main__":
    main()
