"""tools/bluesky_post.py 的測試。只測不連網的部分：哪些文章要發、貼文的內容、怎麼判斷發過了。"""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build  # noqa: E402
import bluesky_post  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
BASE = "https://anoni.net/news/"


@pytest.fixture
def posts(monkeypatch):
    # 固定現在的時間，fixtures 的文章都算已發布
    monkeypatch.setattr(build, "current_time", lambda: datetime(2026, 9, 30, 12, 0, tzinfo=build.TZ))
    return build.load_site(FIXTURES / "posts", build.load_authors(FIXTURES / "authors.yml"),
                           build.AssetStore(FIXTURES / "assets"))


def at(text: str) -> datetime:
    return datetime.fromisoformat(text)


def test_only_posts_from_the_last_24_hours(posts):
    """9/18 發布的兩篇在 9/18 12:00 要發，zh-TW 與 en 各一則，zh-CN 不發。一天之後就不再列出。"""
    items = bluesky_post.plan(posts, BASE, at("2026-09-18T12:00:00+08:00"))
    assert sorted((i.post.slug, i.tag) for i in items) == [
        ("layout-stress-test", "en"), ("layout-stress-test", "zh"),
        ("zkp-age-verification", "en"), ("zkp-age-verification", "zh")]
    assert not any("/zh-cn/" in i.url for i in items)
    assert bluesky_post.plan(posts, BASE, at("2026-09-19T00:00:01+08:00")) == []


def test_scheduled_posts_are_not_posted(posts):
    """發布時間還沒到的文章不發。9/17 23:00 時 9/18 的兩篇還在排程中，只剩 9/17 之前一天內的文章。"""
    items = bluesky_post.plan(posts, BASE, at("2026-09-17T23:00:00+08:00"))
    assert items == []


def test_item_content(posts):
    items = {(i.post.slug, i.tag): i for i in bluesky_post.plan(posts, BASE, at("2026-09-18T12:00:00+08:00"))}
    zh = items[("zkp-age-verification", "zh")]
    assert zh.url == "https://anoni.net/news/2026/09/zkp-age-verification/"
    assert zh.link == zh.url + "?utm_source=bluesky&utm_medium=social"
    assert zh.text == f"{zh.post.title}\n\n{zh.post.description}"
    # 文章自己的預覽圖優先，沒有時用該語系的共用預覽圖
    assert zh.thumb == zh.post.image
    assert items[("layout-stress-test", "en")].thumb == "og-en.png"
    # 後續稿引用同語系前一篇的貼文
    assert zh.quote_url == "https://anoni.net/news/2026/09/age-verification-roundup/"
    assert items[("zkp-age-verification", "en")].quote_url == "https://anoni.net/news/en/2026/09/age-verification-roundup/"
    assert items[("layout-stress-test", "zh")].quote_url is None


def test_items_are_ordered_oldest_first(posts):
    """由舊到新排，同一篇 zh-TW 在前。前一篇先發，同一輪裡的後續稿才找得到它的貼文。"""
    items = bluesky_post.plan(posts, BASE, at("2026-09-18T12:00:00+08:00"))
    assert [(i.post.slug, i.tag) for i in items] == [
        ("layout-stress-test", "zh"), ("layout-stress-test", "en"),
        ("zkp-age-verification", "zh"), ("zkp-age-verification", "en")]


def test_long_text_uses_a_shorter_summary():
    """整段放不下時依序用較短的摘要、放得下的完整句子，都沒有才只放標題。"""
    text = bluesky_post.post_text
    assert text("標題", ["短的描述。"]) == "標題\n\n短的描述。"
    long = "First sentence. " + "Another long sentence here. " * 20
    assert text("Title", [long, "Short summary."], ["privacy"]) == "Title\n\nShort summary.\n\n#privacy"
    cut = text("Title", [long], ["privacy"])
    assert cut.startswith("Title\n\nFirst sentence.") and cut.endswith("sentence here.\n\n#privacy")
    assert len(cut) <= bluesky_post.MAX_TEXT
    assert text("標題", ["字" * 400]) == "標題"
    assert len(text("字" * 400, ["描述。"], ["privacy"])) == bluesky_post.MAX_TEXT


CONFIG = {"hashtags": {"default": ["privacy"], "encryption": ["encryption", "privacy"]},
          "topics": {"Signal": "Signal", "Tor": "Tor"}}


def test_hashtags_are_english_only_and_capped():
    pick = bluesky_post.pick_hashtags
    assert pick(CONFIG, "en", "Signal adds a feature", "encryption") == ["Signal", "encryption"]
    assert pick(CONFIG, "en", "Directors and signals", "mobile") == ["privacy"]
    assert pick(CONFIG, "zh", "Signal 的新功能", "encryption") == []
    assert pick({}, "en", "Anything", "encryption") == []


def test_hashtag_facets_use_utf8_byte_offsets():
    text = "標題 #privacy\n\n說明。\n\n#privacy #Tor"
    facets = bluesky_post.hashtag_facets(text, ["privacy", "Tor"])
    raw = text.encode()
    assert [raw[f["index"]["byteStart"]:f["index"]["byteEnd"]].decode() for f in facets] == ["#privacy", "#Tor"]
    assert facets[0]["index"]["byteStart"] == raw.rfind(b"#privacy")


def test_community_pages():
    sitemap = '''<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
      <url><loc>https://anoni.net/articles/new/</loc><lastmod>2026-12-13</lastmod></url>
      <url><loc>https://anoni.net/en/updates/2026/12/new/</loc><lastmod>2026-12-14</lastmod></url>
      <url><loc>https://anoni.net/zh-cn/articles/new/</loc><lastmod>2026-12-13</lastmod></url>
      <url><loc>https://anoni.net/articles/old/</loc><lastmod>2026-11-01</lastmod></url>
      <url><loc>https://anoni.net/articles/</loc><lastmod>2026-12-14</lastmod></url>
      <url><loc>https://anoni.net/join/new/</loc><lastmod>2026-12-14</lastmod></url></urlset>'''
    now = at("2026-12-14T12:00:00+08:00")
    assert bluesky_post.community_candidates(sitemap, now) == [
        "https://anoni.net/articles/new/", "https://anoni.net/en/updates/2026/12/new/"]
    # 舊文章改過也會出現在 sitemap，發布日期決定要不要發
    assert bluesky_post.is_new_page("2026-12-12", now)
    assert not bluesky_post.is_new_page("2026-05-01", now)
    assert not bluesky_post.is_new_page("2026-12-15", now)
    assert not bluesky_post.is_new_page(None, now)


def test_page_item_reads_open_graph():
    page = bluesky_post.PageMeta('''<meta property="og:title" content="The &#34;AI&#34; and Tor">
      <meta property="og:description" content="Summary."><meta property="og:image" content="https://x.test/a.png">
      <script type="application/ld+json">{"@graph": [{"@type": "WebSite"}, {"@type": "Article", "datePublished": "2026-12-08"}]}</script>''')
    assert page.published == "2026-12-08"
    item = bluesky_post.page_item("https://anoni.net/en/articles/a/", page, CONFIG)
    assert (item.tag, item.text, item.thumb) == ("en", 'The "AI" and Tor\n\nSummary.\n\n#Tor #privacy', "https://x.test/a.png")
    assert bluesky_post.page_item("https://anoni.net/articles/a/", page, CONFIG).tag == "zh"


def test_extra_posts_wait_for_their_time(tmp_path):
    path = tmp_path / "extra.toml"
    path.write_text('[[post]]\nurl = "https://anoni.net/events/a/"\nat = 2026-12-15T08:00:00+08:00\n')
    load = bluesky_post.load_extra
    assert load(path, at("2026-12-15T07:59:00+08:00")) == []
    assert load(path, at("2026-12-15T16:00:00+08:00")) == ["https://anoni.net/events/a/"]
    assert load(path, at("2026-12-16T08:01:00+08:00")) == []
    assert load(tmp_path / "missing.toml", at("2026-12-15T16:00:00+08:00")) == []


def test_posted_links_reads_both_embed_types():
    records = [
        {"uri": "at://a/1", "cid": "c1", "value": {"embed": {
            "$type": "app.bsky.embed.external",
            "external": {"uri": "https://anoni.net/news/2026/09/a/?utm_source=bluesky&utm_medium=social"}}}},
        {"uri": "at://a/2", "cid": "c2", "value": {"embed": {
            "$type": "app.bsky.embed.recordWithMedia",
            "media": {"$type": "app.bsky.embed.external", "external": {"uri": "https://anoni.net/news/en/2026/09/b/"}}}}},
        {"uri": "at://a/3", "cid": "c3", "value": {"text": "沒有連結卡片"}},
    ]
    assert bluesky_post.posted_links(records) == {
        "https://anoni.net/news/2026/09/a/": {"uri": "at://a/1", "cid": "c1"},
        "https://anoni.net/news/en/2026/09/b/": {"uri": "at://a/2", "cid": "c2"},
    }


def test_make_record(posts):
    items = {(i.post.slug, i.tag): i for i in bluesky_post.plan(posts, BASE, at("2026-09-18T12:00:00+08:00"))}
    item = items[("zkp-age-verification", "en")]
    blob = {"$type": "blob", "ref": {"$link": "bafy"}, "mimeType": "image/webp", "size": 1}
    now = at("2026-09-18T12:00:00+08:00")

    plain = bluesky_post.make_record(item, blob, None, now)
    assert plain["langs"] == ["en"]
    assert plain["createdAt"] == "2026-09-18T04:00:00.000Z"
    assert plain["embed"]["$type"] == "app.bsky.embed.external"
    assert plain["embed"]["external"] == {"uri": item.link, "title": item.post.title,
                                          "description": item.post.description, "thumb": blob}

    quote = {"uri": "at://did/app.bsky.feed.post/1", "cid": "bafyq"}
    quoted = bluesky_post.make_record(item, blob, quote, now)
    assert quoted["embed"]["$type"] == "app.bsky.embed.recordWithMedia"
    assert quoted["embed"]["record"] == {"$type": "app.bsky.embed.record", "record": quote}
    assert quoted["embed"]["media"] == plain["embed"]
