"""Збирає назви статей Simple English Wikipedia з категорії та її підкатегорій.

Використання:
    python -m src.ingest.collect_titles --root "Category:Birds" --depth 4 \
        --out data/meta/birds_titles.json

Скрипт обходить дерево категорій через MediaWiki API (list=categorymembers) пошириною,
відкидає статті з категорій, що не стосуються біології птахів (художні твори, кулінарія,
списки), та зберігає відсортований перелік назв.
"""
import argparse
import json
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://simple.wikipedia.org/w/api.php"
USER_AGENT = "BirdRAG-study/0.1 (educational project, low volume)"

EXCLUDED = [
    "Animated television series about birds", "Animated television series about penguins",
    "Fictional birds", "Fictional chickens", "Fictional ducks", "Fictional owls",
    "Fictional parrots", "Fictional penguins", "Madagascar (franchise)", "Movies about birds",
    "Movies about penguins", "Rio (franchise)", "Television series about birds",
    "Television series about chickens", "Television series about penguins",
    "Chicken as food", "Lists of birds",
]


def api_get(params: dict) -> dict:
    params = {**params, "format": "json"}
    url = API + "?" + urllib.parse.urlencode(params)
    for attempt in range(6):
        try:
            time.sleep(1.0)  # ввічлива пауза між запитами
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            return json.load(urllib.request.urlopen(req))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(15 * (attempt + 1))
                continue
            raise
    raise RuntimeError("API rate limit: too many retries")


def members(category: str, kinds: str = "page|subcat"):
    cont = {}
    while True:
        r = api_get(dict(action="query", list="categorymembers", cmtitle=category,
                         cmlimit=500, cmtype=kinds, **cont))
        yield from r["query"]["categorymembers"]
        if "continue" not in r:
            return
        cont = r["continue"]


def collect(root: str, depth: int) -> tuple[set[str], set[str]]:
    seen, pages, queue = set(), set(), [(root, 0)]
    while queue:
        cat, d = queue.pop(0)
        if cat in seen:
            continue
        seen.add(cat)
        for m in members(cat):
            if m["ns"] == 14 and d < depth:
                queue.append((m["title"], d + 1))
            elif m["ns"] == 0:
                pages.add(m["title"])
    return seen, pages


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="Category:Birds")
    ap.add_argument("--depth", type=int, default=4)
    ap.add_argument("--out", default="data/meta/birds_titles.json")
    args = ap.parse_args()

    cats, pages = collect(args.root, args.depth)
    excluded = set()
    for c in EXCLUDED:
        excluded |= {m["title"] for m in members("Category:" + c, "page")}
    keep = sorted(pages - excluded)
    print(f"categories: {len(cats)}, pages: {len(pages)}, "
          f"excluded: {len(pages & excluded)}, kept: {len(keep)}")
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(keep, f, ensure_ascii=False, indent=0)


if __name__ == "__main__":
    main()
