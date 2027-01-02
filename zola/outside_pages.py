#!/usr/bin/env python3
"""Count pages from outside this repo, like the explainers, as blog pages.

usage: outside_pages.py <built site> <back-links.json> [--saved]  (backlinks.sh)
       outside_pages.py --update                 (after adding a line)

outside_pages.txt lists the addresses. Title, description and words come from
each page itself (its og: tags), and "last changed" from its Last-Modified
header. Each one gets:

* an entry in back-links.json, so recents, title lookups and backlinks see it.
  Backlinks go both ways: posts that link to it, and posts it links to.
* a line in search-titles.json.
* a stub at /<name>/index.html that holds its words for Pagefind and sends a
  reader on to the real page. For a page under idvork.in the real one is
  served at that address, so the stub is only ever seen in a preview.

When a fetch fails, or with --saved (a preview's rebuild), the values in
outside_pages.json are used.
"""

import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
LIST = HERE / "outside_pages.txt"
SAVED = HERE / "outside_pages.json"
SITE = "https://idvork.in"
# Index pages link to nearly everything: the same two the back-links builder skips.
NOT_SOURCES = {"/changelog", "/subjects"}

STUB = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="canonical" href="{url}">
<meta name="robots" content="noindex">
<script>if (location.origin + location.pathname !== "{url}") location.replace("{url}" + location.search + location.hash)</script>
</head>
<body>
<main data-pagefind-body>
<h1>{title}</h1>
<p>{description}</p>
<p><a href="{url}">Open {title}</a></p>
<div hidden data-pagefind-weight="0.5">{text}</div>
</main>
</body>
</html>
"""


class Reader(HTMLParser):
    """A page's og: tags, links and visible words."""

    SKIP = {"script", "style", "noscript", "svg", "template"}

    def __init__(self) -> None:
        super().__init__()
        self.meta: dict[str, str] = {}
        self.links: list[str] = []
        self.words: list[str] = []
        self.skipping = 0
        self.in_body = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = {k: v or "" for k, v in attrs}
        if tag == "body":
            self.in_body = True
        elif tag == "meta" and a.get("property", "").startswith("og:"):
            self.meta.setdefault(a["property"], a.get("content", ""))
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag in self.SKIP:
            self.skipping += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in self.SKIP and self.skipping:
            self.skipping -= 1

    def handle_data(self, data: str) -> None:
        if self.in_body and not self.skipping and data.strip():
            self.words.append(data.strip())


def same(url: str) -> str:
    """One spelling per address: no #part, no ?query, no last slash."""
    return re.sub(r"[?#].*$", "", url).removesuffix("index.html").rstrip("/")


def key(url: str) -> str:
    """Where it lives on the blog: /<last part of the address>/."""
    return f"/{urlsplit(url).path.strip('/').split('/')[-1]}/"


def read(url: str, html: str, modified: str) -> dict:
    r = Reader()
    r.feed(html)
    if not r.meta.get("og:title") or not r.meta.get("og:description"):
        raise ValueError(f"{url} has no og:title or og:description")
    return {
        "title": r.meta["og:title"],
        "description": r.meta["og:description"],
        "last_modified": modified,
        "links": sorted(
            {same(x)[len(SITE) :] for x in r.links if same(x).startswith(SITE + "/")}
        ),
        "text": " ".join(r.words),
    }


def fetch(url: str) -> dict | None:
    try:
        with urllib.request.urlopen(url, timeout=8) as r:  # noqa: S310 (our own list)
            when = parsedate_to_datetime(r.headers["Last-Modified"]).isoformat()
            return read(url, r.read().decode("utf-8"), when)
    except (OSError, ValueError, TypeError) as e:
        print(f"outside_pages: {url}: {e}", file=sys.stderr)
        return None


def addresses() -> list[str]:
    lines = (x.strip() for x in LIST.read_text().splitlines())
    return [x for x in lines if x and not x.startswith("#")]


def load(urls: list[str], online: bool = True) -> dict[str, dict]:
    saved = json.loads(SAVED.read_text()) if SAVED.exists() else {}
    got: dict[str, dict | None] = dict.fromkeys(urls)
    if online:
        with ThreadPoolExecutor(8) as pool:
            got = dict(zip(urls, pool.map(fetch, urls), strict=True))
    pages = {u: p or saved.get(u) for u, p in got.items()}
    missing = [u for u, p in pages.items() if not p]
    if missing:
        raise SystemExit(f"outside_pages: no values, fetched or saved, for {missing}")
    return {u: p for u, p in pages.items() if p}


def add(pages: dict[str, dict], out: Path, index: dict) -> None:
    """Put the pages into the built site and into back-links.json's data."""
    info, redirects = index["url_info"], index["redirects"]
    keys = {same(u): key(u) for u in pages}
    titles_file = out / "search-titles.json"
    titles = json.loads(titles_file.read_text()) if titles_file.exists() else []

    incoming: dict[str, set[str]] = {k: set() for k in keys.values()}
    for url, page in info.items():
        # file_path says _site/…, wherever the site was built.
        file = out / page["file_path"].removeprefix("_site/")
        if not page["file_path"] or not file.is_file():
            continue
        hrefs = {
            same(h) for h in re.findall(r'<a\b[^>]*?\bhref="([^"]+)"', file.read_text())
        }
        hits = {keys[h] for h in hrefs if h in keys}
        page["outgoing_links"] = sorted({*page["outgoing_links"], *hits})
        if url not in NOT_SOURCES:
            for k in hits:
                incoming[k].add(url)

    for url, p in pages.items():
        k = key(url)
        if k in info and not info[k]["file_path"]:
            del info[k]  # ours, from this index's last build
        if k in info or k.rstrip("/") in info:
            raise SystemExit(
                f"outside_pages: {url} would take the address of the post {k}"
            )
        outgoing = {redirects.get(x, x) for x in p["links"]}
        outgoing = sorted(x for x in outgoing if x in info)
        for x in outgoing:
            info[x]["incoming_links"] = sorted({*info[x]["incoming_links"], k})
        info[k] = {
            "url": k,
            "title": p["title"],
            "description": p["description"],
            "file_path": "",
            "outgoing_links": outgoing,
            "incoming_links": sorted(incoming[k]),
            "redirect_url": "",
            "markdown_path": "",
            "doc_size": len(p["text"]) // 1000 * 1000,
            "last_modified": p["last_modified"],
            "topics": [],
        }
        if not any(t["u"] == k for t in titles):
            titles.append({"t": p["title"], "u": k})
        stub = out / k.strip("/") / "index.html"
        stub.parent.mkdir(parents=True, exist_ok=True)
        values = {x: escape(p[x]) for x in ("title", "description", "text")}
        stub.write_text(STUB.format(url=escape(url), **values))
    if titles_file.exists():
        titles_file.unlink()  # may be a hard link into the staging dir
        titles_file.write_text(json.dumps(titles, ensure_ascii=False))


def main() -> None:
    pages = load(addresses(), online="--saved" not in sys.argv)
    if sys.argv[1:] == ["--update"]:
        # Not their words: too long to keep here, and search can miss them once.
        pages = {u: {**p, "text": ""} for u, p in pages.items()}
        SAVED.write_text(json.dumps(pages, indent=2, ensure_ascii=False) + "\n")
        print(f"outside_pages: saved {len(pages)}")
        return
    out, links = Path(sys.argv[1]), Path(sys.argv[2])
    index = json.loads(links.read_text())
    add(pages, out, index)
    links.write_text(json.dumps(index, indent=4, ensure_ascii=False, sort_keys=True))
    print(f"outside_pages: added {len(pages)}")


if __name__ == "__main__":
    main()
