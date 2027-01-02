"""Tests for outside_pages.py, offline.

Run: uv run --with pytest pytest zola/test_outside_pages.py
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import outside_pages as op  # noqa: E402

MIC = "https://idvork.in/mic/"
ORG = "https://idvorkin-ai-tools.github.io/air/"
HTML = """<html><head><title>x</title><meta property="og:title" content="The &amp; mic">
<meta property="og:description" content="Three mics."></head><body><script>no()</script>
<p>Hear <b>them</b>.</p><a href="https://idvork.in/old#a">old</a>
<a href="https://idvork.in/gone">gone</a><a href="https://example.com/">out</a></body></html>"""


def page(url: str, file: str) -> dict:
    return {
        "url": url,
        "title": url,
        "file_path": file,
        "outgoing_links": [],
        "incoming_links": [],
    }


@pytest.fixture
def site(tmp_path: Path) -> tuple[Path, dict]:
    (tmp_path / "post.html").write_text(
        f'<a href="{MIC}#top">m</a> <a class="b" href="https://idvorkin-ai-tools.github.io/air">a</a>'
    )
    (tmp_path / "changelog.html").write_text(f'<a href="{MIC}">m</a>')
    (tmp_path / "search-titles.json").write_text('[{"t": "Post", "u": "/post"}]')
    info = {
        "/post": page("/post", "_site/post.html"),
        "/changelog": page("/changelog", "_site/changelog.html"),
    }
    return tmp_path, {"redirects": {"/old": "/post"}, "url_info": info}


def pages() -> dict[str, dict]:
    return {u: op.read(u, HTML, "2027-01-02T00:00:00+00:00") for u in (MIC, ORG)}


def test_reads_the_pages_own_tags() -> None:
    p = op.read(MIC, HTML, "2027-01-02T00:00:00+00:00")
    assert (p["title"], p["description"]) == ("The & mic", "Three mics.")
    assert p["links"] == ["/gone", "/old"]
    assert "Hear them ." in p["text"] and "no()" not in p["text"]


def test_backlinks_go_both_ways(site: tuple[Path, dict]) -> None:
    out, index = site
    op.add(pages(), out, index)
    info = index["url_info"]
    assert info["/mic/"]["incoming_links"] == ["/post"]  # not /changelog
    assert info["/air/"]["incoming_links"] == ["/post"]  # with no last slash
    assert info["/post"]["outgoing_links"] == ["/air/", "/mic/"]
    assert info["/mic/"]["outgoing_links"] == [
        "/post"
    ]  # through the redirect; /gone is dropped
    assert info["/post"]["incoming_links"] == ["/air/", "/mic/"]


def test_twice_is_the_same_as_once(site: tuple[Path, dict]) -> None:
    out, index = site
    op.add(pages(), out, index)
    once = json.dumps(index, sort_keys=True)
    op.add(pages(), out, index)
    assert json.dumps(index, sort_keys=True) == once
    assert len(json.loads((out / "search-titles.json").read_text())) == 3


def test_stub_has_the_words_and_leads_on(site: tuple[Path, dict]) -> None:
    out, index = site
    op.add(pages(), out, index)
    stub = (out / "air/index.html").read_text()
    assert (
        '<html lang="en">' in stub
    )  # as the posts: Pagefind splits its index by language
    assert (
        "data-pagefind-body" in stub
        and "Three mics." in stub
        and "The &amp; mic" in stub
    )
    assert f'location.replace("{ORG}"' in stub


def test_never_takes_a_posts_address(site: tuple[Path, dict]) -> None:
    out, index = site
    index["url_info"]["/mic"] = page("/mic", "_site/mic.html")
    with pytest.raises(SystemExit, match="would take the address"):
        op.add(pages(), out, index)


def test_a_failed_fetch_uses_the_saved_values(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    saved = tmp_path / "saved.json"
    saved.write_text(json.dumps({MIC: {"title": "saved"}}))
    monkeypatch.setattr(op, "SAVED", saved)
    monkeypatch.setattr(op, "fetch", lambda url: None)
    assert op.load([MIC]) == {MIC: {"title": "saved"}}
    with pytest.raises(SystemExit, match="no values"):
        op.load([ORG])


def test_every_listed_page_has_saved_values() -> None:
    assert set(op.addresses()) == set(json.loads(op.SAVED.read_text()))
