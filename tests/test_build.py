"""build.py 的測試。每一項檢查都放一個故意寫壞的例子，確認它真的會報錯。

檢查全部通過不代表內容沒問題，也可能是檢查本身失效。版面檢查就發生過：拿
scrollWidth 跟 window.innerWidth 比，手機模式下兩者一起被撐寬，永遠通過。
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
import textwrap
from datetime import date, datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
ONION_HOST = build.load_config(ROOT / "site.toml")[0]["onion_host"]
AUTHORS = build.load_authors(FIXTURES / "authors.yml")

def first_jsonld(scripts: str) -> dict:
    """jsonld() 回傳好幾段 <script>，第一段是 NewsArticle。"""
    import json as jsonlib
    return jsonlib.loads(re.search(r'<script type="application/ld\+json">\n(.*?)\n</script>', scripts, re.S).group(1))


GOOD = """\
---
title: 測試文章
description: 一句話的描述。
date: 2026-09-18
slug: test-post
sources:
  - title: Source
    url: https://example.org/
authors:
  - anoni-net
categories:
  - encryption
---

內文，延伸閱讀：[威脅模型](https://anoni.net/docs/basics/threat-model/)
"""


def write_post(tmp_path: Path, text: str, name: str = "2026-09-18-test-post.md") -> Path:
    path = tmp_path / name
    path.write_text(textwrap.dedent(text), encoding="utf-8")
    return path


def problems_of(tmp_path: Path, text: str, name: str = "2026-09-18-test-post.md") -> list[str]:
    try:
        build.load_post(write_post(tmp_path, text, name), AUTHORS)
    except build.BuildError as error:
        return error.problems
    return []


# ---------------------------------------------------------------- front matter

def test_good_post_loads(tmp_path):
    post = build.load_post(write_post(tmp_path, GOOD), AUTHORS)
    assert post.rel == "2026/09/test-post/"
    assert post.guid == "anoni-news:2026/09/test-post"


def test_draft_is_skipped(tmp_path):
    text = GOOD.replace("authors:", "draft: true\nauthors:")
    assert build.load_post(write_post(tmp_path, text), AUTHORS) is None


@pytest.mark.parametrize("old, new, expected", [
    ("title: 測試文章\n", "", "缺少必填欄位"),
    ("slug: test-post\n", "slug: test-post\nsubtitle: x\n", "不認得的欄位"),
    ("slug: test-post", "slug: Test_Post", "slug"),
    ("date: 2026-09-18", "date: 2026-09-19", "檔名的日期跟 date 不同"),
    ("  - anoni-net", "  - nobody", "不在 authors.yml"),
    ("sources:\n  - title: Source\n    url: https://example.org/\n", "sources: []\n", "sources 至少要有一筆"),
    ("    url: https://example.org/", "    url: example.org", "完整網址"),
    ("    url: https://example.org/", "    url: https://example.org/\n    lang: en", "不認得的欄位"),
])
def test_front_matter_problems(tmp_path, old, new, expected):
    problems = problems_of(tmp_path, GOOD.replace(old, new))
    assert any(expected in p for p in problems), problems


def test_filename_slug_must_match(tmp_path):
    problems = problems_of(tmp_path, GOOD, "2026-09-18-other-slug.md")
    assert any("檔名的 slug" in p for p in problems)


# ---------------------------------------------------------------- <title> 與 <meta name="description">

def test_meta_description_keeps_short_text():
    assert build.meta_description("一句話的描述。", "zh-TW") == "一句話的描述。"


def test_meta_description_cuts_at_sentence_end():
    text = "第一句寫誰受影響，" + "也" * 60 + "。第二句補充細節，" + "也" * 60 + "。"
    assert build.meta_description(text, "zh-TW") == "第一句寫誰受影響，" + "也" * 60 + "。"


def test_meta_description_english_sentences_and_abbreviations():
    first = "The U.S. court ordered Telegram to hand over data, e.g. phone numbers, for version 1.94 users."
    text = first + " " + "More detail follows here, " * 8 + "and the sentence ends."
    assert build.meta_description(text, "en") == first


def test_meta_description_keeps_closing_quote():
    first = 'Brave calls the feature "farbling." '
    text = first + "Another clause that pushes the text far beyond the limit, " * 4 + "and ends."
    assert build.meta_description(text, "en") == first.strip()


def test_meta_description_long_first_sentence_gets_ellipsis():
    text = "Android phones verify numbers, " + "and add them to every account " * 10 + "on the phone."
    out = build.meta_description(text, "en")
    assert len(out) <= 155 and out.endswith("…") and not out.endswith(",…")


def test_dek_keeps_first_sentence_only():
    first = "研究者公開一批路由器漏洞，" + "也" * 40 + "。"
    assert build.dek(first + "第二句寫修補的進度。", "zh-TW") == first
    assert build.dek("一句話的描述。", "zh-TW") == "一句話的描述。"


def test_dek_adds_next_sentence_when_first_is_short():
    text = "與使用密碼管理器的人有關。" + "業者公告" + "也" * 40 + "。第三句。"
    assert build.dek(text, "zh-TW") == text.removesuffix("第三句。")


def test_dek_english():
    first = "On 27 November the U.S. agency published version 2.0 of its tool, " + "and " * 15 + "that is all."
    assert build.dek(first + " The second sentence follows.", "en") == first
    assert build.dek("Relevant to anyone who uses it. " + first + " Third.", "en") == "Relevant to anyone who uses it. " + first


def test_dek_on_page_and_full_description_elsewhere(tmp_path):
    """文章頁的副標只有第一句，首頁、RSS 維持完整的 description。"""
    import shutil
    shutil.copytree(FIXTURES, tmp_path / "fixtures")
    posts = tmp_path / "fixtures" / "posts"
    path = posts / "2026-09-18-zkp-age-verification.md"
    first, second = "第一句寫發生什麼事，" + "也" * 40 + "。", "第二句寫後來的進展。"
    path.write_text(re.sub(r"^description: .*$", f"description: {first}{second}", path.read_text(encoding="utf-8"), flags=re.M),
                    encoding="utf-8")
    targets, _, _ = build.build(posts, tmp_path / "out", ["clearnet"])
    out = targets["clearnet"].out
    page = (out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert f'<p class="story__dek">{first}</p>' in page
    # 閱讀模式靠這個 id 收進標題區，見 SPEC.md「閱讀模式與朗讀」
    assert '<header class="story__head" id="story-head">' in page
    assert f'<p class="brief__dek">{first}{second}</p>' in (out / "index.html").read_text(encoding="utf-8")
    assert first + second in (out / "feed.xml").read_text(encoding="utf-8")


def test_brief_has_issue_contents(tmp_path):
    """每週短訊的本期目錄放在開頭那一句與第一則之間，不放副標，RSS 不放目錄。"""
    from brief_fixture import add_brief
    import shutil
    shutil.copytree(FIXTURES, tmp_path / "fixtures")
    posts = tmp_path / "fixtures" / "posts"
    rel = add_brief(posts)
    targets, _, _ = build.build(posts, tmp_path / "out")
    for name, target in targets.items():
        page = (target.out / rel / "index.html").read_text(encoding="utf-8")
        assert "story__dek" not in page, name
        nav = re.search(r'<nav class="issue" role="navigation".*?</nav>', page, re.S)
        assert re.findall(r'<a href="#([^"]+)">(.*?)</a>', nav.group(0)) == [("first", "第一則 A&amp;B"), ("second", "第二則")]
        assert page.index("這一期收 2 則。") < nav.start() < page.index('<h2 id="first">')
        assert 'class="issue"' not in (target.out / "feed.xml").read_text(encoding="utf-8")
        assert 'class="issue"' not in (target.out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")


def test_short_title_and_meta_description_override(tmp_path):
    text = GOOD.replace("authors:", "short_title: 短標\nmeta_description: 給搜尋結果的摘要。\nauthors:")
    post = build.load_post(write_post(tmp_path, text), AUTHORS)
    assert post.head_title == "短標" and post.title == "測試文章"
    assert post.head_description == "給搜尋結果的摘要。" and post.description == "一句話的描述。"


def test_head_falls_back_to_title_and_description(tmp_path):
    post = build.load_post(write_post(tmp_path, GOOD), AUTHORS)
    assert post.head_title == "測試文章" and post.head_description == "一句話的描述。"


@pytest.mark.parametrize("line, expected", [
    ("short_title: 測試文章的完整標題", "short_title 要比 title 短"),
    ("short_title: ''", "short_title 要是非空的文字"),
    ("meta_description: " + "長" * 101, "meta_description 有 101 個字"),
])
def test_short_title_and_meta_description_problems(tmp_path, line, expected):
    problems = problems_of(tmp_path, GOOD.replace("authors:", f"{line}\nauthors:"))
    assert any(expected in p for p in problems), problems


def test_head_uses_short_title_and_capped_description(tmp_path):
    """<title> 用 short_title、description 在上限內；og:title、<h1> 與 RSS 維持完整的 title 與 description。"""
    import shutil
    shutil.copytree(FIXTURES, tmp_path / "fixtures")
    posts = tmp_path / "fixtures" / "posts"
    en = posts / "en" / "2026-09-18-zkp-age-verification.md"
    long = "EFF finds that zero-knowledge proofs used for age verification still leave a single point of failure. " * 3
    text = en.read_text(encoding="utf-8").replace(
        "description: EFF finds that zero-knowledge proofs used for age verification still leave a single point of failure and a metadata trail.",
        f"short_title: Zero-knowledge proofs and age checks\ndescription: {long.strip()}")
    en.write_text(text, encoding="utf-8")
    targets, _, _ = build.build(posts, tmp_path / "out")
    out = targets["clearnet"].out
    page = (out / "en/2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert "<title>Zero-knowledge proofs and age checks | anoni.net News</title>" in page
    assert 'property="og:title" content="Limits of zero-knowledge proofs for age verification"' in page
    desc = re.search(r'name="description" content="(.*?)"', page).group(1)
    assert len(desc) <= 155 and desc.endswith("failure.")
    assert re.search(r'property="og:description" content="(.*?)"', page).group(1) == desc
    feed = (out / "en/feed.xml").read_text(encoding="utf-8")
    assert long.strip() in feed


RELATED_DOCS = "related:\n  - title: 威脅模型\n    url: https://anoni.net/docs/basics/threat-model/\n"


def test_related_pages_load(tmp_path):
    text = GOOD.replace("authors:", RELATED_DOCS + "  - title: 清除中繼資料\n    url: https://anoni.net/gears/strip-metadata/\nauthors:")
    post = build.load_post(write_post(tmp_path, text), AUTHORS)
    assert [(p.site, p.url) for p in post.related_pages] == [
        ("docs", "https://anoni.net/docs/basics/threat-model/"),
        ("gears", "https://anoni.net/gears/strip-metadata/"),
    ]


@pytest.mark.parametrize("block, expected", [
    ("related: []\n", "related 要是清單"),
    ("related:\n  - url: https://anoni.net/docs/basics/threat-model/\n", "要有 title（連結文字）與 url"),
    ("related:\n  - title: x\n    url: https://example.org/\n", "要連到文件站"),
    ("related:\n  - title: x\n    url: https://anoni.net/docs/en/basics/threat-model/\n", "要連到這個語系的版本"),
    ("related:\n  - title: x\n    url: https://anoni.net/gears/no-such-tool/\n", "不在 gears_pages.txt 裡"),
    ("related:\n" + "  - title: x\n    url: https://anoni.net/docs/basics/threat-model/\n" * 2, "related 有重複的網址"),
    ("related:\n" + "".join(f"  - title: x\n    url: https://anoni.net/docs/p{i}/\n" for i in range(3)), "related 最多 2 筆"),
])
def test_related_pages_problems(tmp_path, block, expected):
    problems = problems_of(tmp_path, GOOD.replace("authors:", block + "authors:"))
    assert any(expected in p for p in problems), problems


def test_related_pages_follow_the_language():
    lang = build.LANGS[2]  # en
    problems: list[str] = []
    pages = build.parse_related([{"title": "x", "url": "https://anoni.net/gears/en/strip-metadata/"},
                                 {"title": "y", "url": "https://anoni.net/docs/en/tools/rss/"}], lang, "en", problems)
    assert not problems and [p.site for p in pages] == ["gears", "docs"]
    build.parse_related([{"title": "x", "url": "https://anoni.net/docs/tools/rss/"}], lang, "en", problems)
    assert any("https://anoni.net/docs/en/ 開頭" in p for p in problems), problems


def test_related_docs_links_checked_against_contract(tmp_path):
    text = GOOD.replace("authors:", "related:\n  - title: x\n    url: https://anoni.net/docs/basics/no-such-page/\nauthors:")
    post = build.load_post(write_post(tmp_path, text), AUTHORS)
    problems, _ = build.check_docs_links([post], build.parse_docs_contract(DOCS_CONTRACT))
    assert any("related" in p for p in problems), problems


def test_related_block_on_post_page(tmp_path):
    """相關的文件與工具放在 <article> 外面，連結帶點擊事件；onion 改寫到各自的子網域，RSS 不收。"""
    shutil.copytree(FIXTURES, tmp_path / "fixtures")
    posts = tmp_path / "fixtures" / "posts"
    zh = posts / "2026-09-18-zkp-age-verification.md"
    text = zh.read_text(encoding="utf-8").replace(
        "\nauthors:", "\nrelated:\n  - title: 威脅模型的白話說明\n    url: https://anoni.net/docs/basics/threat-model/\n"
        "  - title: 清除照片的中繼資料\n    url: https://anoni.net/gears/strip-metadata/\nauthors:", 1)
    zh.write_text(text, encoding="utf-8")
    targets, _, _ = build.build(posts, tmp_path / "out")
    page = (targets["clearnet"].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    block = page[page.index('<nav class="tools"'):]
    block = block[:block.index("</nav>")]
    assert page.index("</article>") < page.index('<nav class="tools"')
    assert "相關的文件與工具" in block and "文件站" in block and "檔案工作台" in block
    assert 'href="https://anoni.net/gears/strip-metadata/" data-anoni-event="next-read-click" data-anoni-event-block="tools"' in block
    assert 'data-anoni-event-block="pager"' in page
    onion = (targets["onion"].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert f'href="http://gears.{ONION_HOST}/strip-metadata/"' in onion
    assert f'href="http://docs.{ONION_HOST}/basics/threat-model/"' in onion
    assert "威脅模型的白話說明" not in (targets["clearnet"].out / "feed.xml").read_text(encoding="utf-8")


def test_date_mapping(tmp_path):
    text = GOOD.replace("date: 2026-09-18", "date:\n  created: 2026-09-18\n  updated: 2026-09-20")
    post = build.load_post(write_post(tmp_path, text), AUTHORS)
    assert post.updated == datetime(2026, 9, 20, tzinfo=build.TZ)


# ---------------------------------------------------------------- 內文

@pytest.mark.parametrize("body, expected", [
    ("## 沒有錨點\n", "要用 {#id} 寫明錨點"),
    ("# 一級標題 {#h1}\n", "不能用一級標題"),
    ("## 大寫 {#Bad_Id}\n", "只能用小寫英文"),
    ("## 甲 {#same}\n\n## 乙 {#same}\n", "重複"),
])
def test_heading_problems(tmp_path, body, expected):
    problems = problems_of(tmp_path, GOOD + "\n" + body)
    assert any(expected in p for p in problems), problems


def test_heading_inside_fence_is_ignored(tmp_path):
    text = GOOD + "\n```\n# 這是程式碼\n```\n"
    assert problems_of(tmp_path, text) == []


def test_docs_link_is_optional(tmp_path):
    # 延伸閱讀是文件站有合適的頁面才放，沒有連到文件站也能建置
    posts = tmp_path / "posts"
    posts.mkdir()
    write_post(posts, GOOD.replace("內文，延伸閱讀：[威脅模型](https://anoni.net/docs/basics/threat-model/)", "內文。"))
    assert len(build.load_posts(posts, AUTHORS)) == 1


def test_slug_unique_within_month(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    write_post(posts, GOOD)
    write_post(posts, GOOD.replace("2026-09-18", "2026-09-20"), "2026-09-20-test-post.md")
    with pytest.raises(build.BuildError, match="網址相同"):
        build.load_posts(posts, AUTHORS)


# ---------------------------------------------------------------- 文件站的網址合約

DOCS_CONTRACT = """\
# comment
/
/basics/threat-model/
\t#三個基本問題
/old/ -> /basics/threat-model/
/tools/rss/
/zh-cn/tools/rss/
/en/tools/rss/
"""


@pytest.mark.parametrize("href, problem, notice", [
    ("https://anoni.net/docs/basics/threat-model/", False, False),
    ("https://anoni.net/docs/basics/threat-model/#%E4%B8%89%E5%80%8B%E5%9F%BA%E6%9C%AC%E5%95%8F%E9%A1%8C", False, False),
    ("https://anoni.net/docs/basics/threat-model/#不存在", True, False),
    ("https://anoni.net/docs/basics/no-such-page/", True, False),
    ("https://anoni.net/docs/old/", False, True),
])
def test_docs_links(tmp_path, href, problem, notice):
    post = build.load_post(write_post(tmp_path, GOOD), AUTHORS)
    post.html = f'<a href="{href}">x</a>'
    problems, notices = build.check_docs_links([post], build.parse_docs_contract(DOCS_CONTRACT))
    assert bool(problems) is problem
    assert bool(notices) is notice


def test_bluesky_links(fixture_site):
    """刊頭、頁尾與文章末的訂閱行都連到 @news.anoni.net，跟 RSS、電子報並列。"""
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    url = 'href="https://bsky.app/profile/news.anoni.net"'
    home = (out / "index.html").read_text(encoding="utf-8")
    assert home.count(url) == 2  # 刊頭與頁尾
    zh = (out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    line = zh[zh.index('<p class="subscribe">'):]
    line = line[:line.index("</p>")]
    assert "訂閱電子報</span></a>、<a " + url in line and "在 Bluesky 追蹤" in line
    en = (out / "en/2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    line = en[en.index('<p class="subscribe">'):]
    line = re.sub(r"<svg.*?</svg>", "", line[:line.index("</p>")])
    assert re.sub(r"<[^>]+>", "", line).split() == "Get new stories by RSS, newsletter or Bluesky".split()


def test_rss_links_point_to_the_subscribe_page(fixture_site):
    """頁面上的 RSS 連結指向同語系的訂閱頁，閱讀器用的自動探索仍然指向 feed。"""
    targets, _, _ = fixture_site
    for lang in ("", "zh-cn/", "en/"):
        page = (targets["clearnet"].out / lang / "index.html").read_text(encoding="utf-8")
        assert page.count(f'href="/news/{lang}subscribe/"') == 2  # 刊頭與頁尾
        assert f'type="application/rss+xml" title=' in page and f'href="https://anoni.net/news/{lang}feed.xml"' in page
    post = (targets["clearnet"].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert post.count('href="/news/subscribe/"') == 2  # 文章末與頁尾


def test_subscribe_page_shows_the_feed_of_each_target(fixture_site):
    """訂閱頁代入的 feed 網址跟著語系與輸出目標，onion 版顯示 onion 的網址。"""
    targets, _, _ = fixture_site
    for lang in ("", "zh-cn/", "en/"):
        clearnet = (targets["clearnet"].out / lang / "subscribe" / "index.html").read_text(encoding="utf-8")
        onion = (targets["onion"].out / lang / "subscribe" / "index.html").read_text(encoding="utf-8")
        assert f"https://anoni.net/news/{lang}feed.xml" in clearnet and build.FEED_URL_PLACEHOLDER not in clearnet
        assert f"http://news.{ONION_HOST}/{lang}feed.xml" in onion and "https://anoni.net/news/" not in onion


def test_site_page_docs_links_are_checked(tmp_path):
    contract = build.parse_docs_contract(DOCS_CONTRACT.replace("/en/tools/rss/\n", ""))
    pages = {"subscribe": {"en": {"html": '<a href="https://anoni.net/docs/en/tools/rss/">x</a>', "where": "pages/en/subscribe.md"}}}
    problems, _ = build.check_docs_links([], contract, pages)
    assert problems == ["pages/en/subscribe.md：https://anoni.net/docs/en/tools/rss/ 不在文件站的網址合約裡"]


# ---------------------------------------------------------------- onion 改寫

def onion_target():
    _, targets = build.load_config(ROOT / "site.toml")
    return targets["onion"]


@pytest.mark.parametrize("url, expected_host", [
    ("https://anoni.net/news/2026/09/x/", "http://news."),
    ("https://anoni.net/docs/tools/", "http://docs."),
    ("https://form.anoni.net/s/abc", "http://form."),
    ("https://anoni.net/gears/strip-metadata/", "http://gears."),
    ("https://anoni.net/", "http://anoninet"),
    ("https://example.org/", "https://example.org/"),
])
def test_onion_rewrite(url, expected_host):
    assert onion_target().rewrite(url).startswith(expected_host)


def test_rewrite_only_touches_href():
    text = '<a href="https://anoni.net/docs/">x</a><code>https://anoni.net/docs/</code>'
    out = onion_target().rewrite_html(text)
    assert 'href="http://docs.' in out
    assert "<code>https://anoni.net/docs/</code>" in out


# ---------------------------------------------------------------- IPFS 鏡像

def ipfs_target():
    _, targets = build.load_config(ROOT / "site.toml")
    return targets["ipfs"]


@pytest.mark.parametrize("url, expected", [
    ("https://anoni.net/news/2026/09/x/", "/news/2026/09/x/"),
    ("https://anoni.net/docs/tools/", "/docs/tools/"),
    ("https://anoni.net/", "/"),
    # 不在鏡像裡的網站維持 clearnet
    ("https://anoni.net/gears/", "https://anoni.net/gears/"),
    ("https://anoni.net/api/readme", "https://anoni.net/api/readme"),
    ("https://form.anoni.net/s/abc", "https://form.anoni.net/s/abc"),
])
def test_ipfs_rewrite(url, expected):
    assert ipfs_target().rewrite(url) == expected


def test_ipfs_rewrite_skips_head_and_fragments():
    """<head> 的 canonical 與 hreflang 維持完整網址。沒有 <body> 的片段（RSS 的全文）整段不改。"""
    page = ('<head><link rel="canonical" href="https://anoni.net/news/x/"></head>'
            '<body><a href="https://anoni.net/docs/">x</a></body>')
    out = ipfs_target().rewrite_html(page)
    assert '<link rel="canonical" href="https://anoni.net/news/x/">' in out
    assert '<a href="/docs/">' in out
    fragment = '<p><a href="https://anoni.net/docs/">x</a></p>'
    assert ipfs_target().rewrite_html(fragment) == fragment


def test_ipfs_output_keeps_absolute_urls_for_crawlers(fixture_site):
    targets, _, _ = fixture_site
    index = (targets["ipfs"].out / "index.html").read_text(encoding="utf-8")
    head, _, body = index.partition("<body")
    assert '<link rel="canonical" href="https://anoni.net/news/">' in head
    assert 'href="https://anoni.net/' not in body
    assert "aa.anoni.net" not in index
    feed = (targets["ipfs"].out / "feed.xml").read_text(encoding="utf-8")
    assert "<link>https://anoni.net/news/</link>" in feed
    assert not (targets["ipfs"].out / "robots.txt").exists()


@pytest.mark.parametrize("old, new, expected", [
    ("</header>", '<a href="https://anoni.net/join/">x</a></header>', "連結沒有改寫 https://anoni.net/join/"),
    ('<link rel="canonical" href="https://anoni.net/news/', '<link rel="canonical" href="https://ipfs.anoni.net/news/',
     "canonical 沒有指向"),
])
def test_ipfs_check_catches(tmp_path, old, new, expected):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["ipfs"])
    target = targets["ipfs"]
    tamper(target, "index.html", old, new)
    problems = build.check_output(target, pages["ipfs"])
    assert any(expected in p for p in problems), problems


# ---------------------------------------------------------------- 產物檢查

@pytest.fixture(scope="module")
def fixture_site(tmp_path_factory):
    out = tmp_path_factory.mktemp("site")
    targets, pages, posts = build.build(FIXTURES / "posts", out)
    return targets, pages, posts


def test_fixture_site_is_clean(fixture_site):
    targets, pages, _ = fixture_site
    for name, target in targets.items():
        assert build.check_output(target, pages[name]) == []


def test_fixture_pages_and_order(fixture_site):
    _, pages, posts = fixture_site
    assert [p.slug for p in posts] == ["layout-stress-test", "zkp-age-verification", "age-verification-roundup", "onion-link-rewrite"]
    rels = {p.rel for p in pages["clearnet"]}
    assert {"", "2026/", "2026/09/", "2026/08/", "404.html", "2026/09/zkp-age-verification/"} <= rels


def tamper(target, page_file, old, new):
    path = target.out / page_file
    path.write_text(path.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")


@pytest.mark.parametrize("old, new, expected", [
    ("</head>", "<script>alert(1)</script></head>", "可執行的 <script>"),
    ("</head>", '<script type="application/ld+json">{bad json</script></head>', "無法解析"),
    ("</head>", '<link rel="stylesheet" href="https://fonts.example.org/a.css"></head>', "站外資源"),
    ("</head>", '<img src="//cdn.example.org/x.png"></head>', "站外資源"),
    ('<meta property="og:image"', '<meta property="og:imagex"', "缺少 og:image"),
])
def test_output_check_catches(tmp_path, old, new, expected):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet"])
    target = targets["clearnet"]
    tamper(target, "index.html", old, new)
    problems = build.check_output(target, pages["clearnet"])
    assert any(expected in p for p in problems), problems


def test_analytics_only_on_clearnet(fixture_site):
    targets, _, _ = fixture_site
    clearnet = (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")
    onion = (targets["onion"].out / "index.html").read_text(encoding="utf-8")
    assert 'src="https://aa.anoni.net/script.js"' in clearnet
    assert 'data-domains="anoni.net"' in clearnet
    assert "Umami" in clearnet
    assert "aa.anoni.net" not in onion
    assert "anoniBeforeSend" not in onion
    assert "Umami" not in onion


@pytest.mark.parametrize("old, new", [
    # 換掉 Umami 的來源、網站 ID，或拿掉 domains 限制，都不再是允許的那一支
    ('src="https://aa.anoni.net/script.js"', 'src="https://evil.example.org/script.js"'),
    ('data-website-id="', 'data-website-id="x'),
    ('data-domains="anoni.net"', 'data-domains=""'),
    # 其他內嵌 script 不能借用過濾那一支的例外
    ("</body>", "<script>alert(1)</script></body>"),
])
def test_analytics_exception_is_narrow(tmp_path, old, new):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet"])
    target = targets["clearnet"]
    tamper(target, "index.html", old, new)
    problems = build.check_output(target, pages["clearnet"])
    assert any("可執行的 <script>" in p for p in problems), problems


def test_click_events_only_on_clearnet(fixture_site):
    targets, _, _ = fixture_site
    clearnet = (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")
    assert 'data-anoni-event="home-story-click" data-anoni-event-section="featured"' in clearnet
    assert 'data-anoni-event="home-story-click" data-anoni-event-section="timeline"' in clearnet
    assert 'data-anoni-event-channel="rss" data-anoni-event-where="masthead"' in clearnet
    post = (targets["clearnet"].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert 'data-anoni-event="source-click"' in post
    assert 'data-anoni-event-where="article"' in post
    # 首頁點擊來源只在首頁第一頁，封存頁的文章連結不送
    archive = (targets["clearnet"].out / "2026/09/index.html").read_text(encoding="utf-8")
    assert 'data-anoni-event="home-story-click"' not in archive
    assert "data-anoni-event" not in (targets["clearnet"].out / "feed.xml").read_text(encoding="utf-8")
    for page in targets["onion"].out.rglob("*.html"):
        assert "data-anoni-event" not in page.read_text(encoding="utf-8"), page


@pytest.mark.parametrize("target_name, old, new, expected", [
    ("clearnet", 'data-anoni-event="source-click"', 'data-anoni-event="outbound-click"', "outbound-click 不在"),
    ("clearnet", 'data-anoni-event-where="article"', 'data-anoni-event-where="https://example.org/"', "跟 ANALYTICS_EVENTS 的清單不符"),
    # 欄位要跟同一個元素的事件對得上，借用別的事件的欄位也不行
    ("clearnet", 'data-anoni-event="source-click"', 'data-anoni-event="source-click" data-anoni-event-section="featured"',
     "跟 ANALYTICS_EVENTS 的清單不符"),
    ("clearnet", 'data-anoni-event="source-click"', "DATA-ANONI-EVENT='outbound-click'", "outbound-click 不在"),
    # 不加引號、沒有值、引號裡有 > 的寫法，Markdown 的 raw HTML 都會原樣保留
    ("onion", '<a href="#sources">', '<a href="#sources" data-anoni-event=evil>', "沒有載入流量統計"),
    ("onion", '<a href="#sources">', '<a href="#sources" data-anoni-event>', "沒有載入流量統計"),
    ("onion", '<a href="#sources">', '<a href="#sources" title="a > b" data-anoni-event="evil">', "沒有載入流量統計"),
    ("clearnet", 'data-anoni-event="source-click"', 'data-anoni-event', "點擊事件  不在"),
    ("onion", '<a href="#sources">', '<a href="#sources" data-anoni-event="source-click">', "沒有載入流量統計"),
])
def test_check_rejects_unlisted_click_events(tmp_path, target_name, old, new, expected):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, [target_name])
    target = targets[target_name]
    tamper(target, "2026/09/zkp-age-verification/index.html", old, new)
    problems = build.check_output(target, pages[target_name])
    assert any(expected in p for p in problems), problems


def test_home_story_click_only_on_first_page(tmp_path, monkeypatch):
    load_config = build.load_config

    def one_per_page(path):
        config, targets = load_config(path)
        return {**config, "per_page": 1}, targets
    monkeypatch.setattr(build, "load_config", one_per_page)
    targets, _, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet"])
    out = targets["clearnet"].out
    assert 'data-anoni-event="home-story-click"' in (out / "index.html").read_text(encoding="utf-8")
    second = (out / "page" / "2" / "index.html").read_text(encoding="utf-8")
    assert 'data-anoni-event="home-story-click"' not in second


def test_inline_code_mentioning_events_is_not_flagged():
    # 內文用 inline code 寫到屬性時，角括號已經跳脫，不算標籤
    assert build.event_problems("<code>&lt;a data-anoni-event=\"x\"&gt;</code>", None) == []


def test_track_rejects_unlisted_fields():
    # 模板寫錯欄位時建置失敗，不必等到上線才發現事件被過濾掉
    with pytest.raises(ValueError, match="不在 ANALYTICS_EVENTS"):
        build.track({}, "subscribe-click", channel="rss")
    with pytest.raises(ValueError, match="不在 ANALYTICS_EVENTS"):
        build.track({}, "home-story-click", section="sidebar")


def test_before_send_uses_the_same_event_list(fixture_site):
    targets, _, _ = fixture_site
    text = (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")
    events = json.loads(re.search(r"var EVENTS = (.*?);\n", text).group(1))
    assert events == build.ANALYTICS_EVENTS


@pytest.mark.skipif(shutil.which("node") is None, reason="需要 node 執行送出前的過濾")
def test_before_send_filters_events(fixture_site, tmp_path):
    targets, _, _ = fixture_site
    text = (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")
    script = re.search(r'<script data-anoni="before-send">(.*?)</script>', text, re.S).group(1)
    cases = {
        "pageview": {"url": "https://anoni.net/news/?a=1&utm_source=x#h", "screen": "1234x987", "data": {"x": 1}},
        "source": {"name": "source-click", "url": "https://anoni.net/news/2026/09/x/"},
        "source_extra": {"name": "source-click", "data": {"href": "https://example.org/"}},
        "subscribe": {"name": "subscribe-click", "data": {"channel": "rss", "where": "footer"}},
        "subscribe_bad": {"name": "subscribe-click", "data": {"channel": "rss", "where": "sidebar"}},
        "subscribe_missing": {"name": "subscribe-click", "data": {"channel": "rss"}},
        "subscribe_extra": {"name": "subscribe-click", "data": {"channel": "rss", "where": "footer", "href": "x"}},
        "unknown": {"name": "outbound-click"},
        "proto": {"name": "__proto__"},
    }
    runner = tmp_path / "run.js"
    runner.write_text(
        "var listeners = []; var document = {addEventListener: function () { listeners.push(arguments); }};\n"
        "var window = {navigator: {}};\n" + script +
        "\nvar cases = " + json.dumps(cases) + ";\nvar out = {};\n"
        "for (var k in cases) out[k] = window.anoniBeforeSend('event', cases[k]);\n"
        "window.navigator.globalPrivacyControl = true;\n"
        "out.gpc = window.anoniBeforeSend('event', cases.source);\n"
        "out.listeners = listeners.length;\n"
        # 呼叫收集到的 click listener：track 收到的值、不擋換頁、umami 沒載入或 target 沒有 closest 時不丟例外
        "var handler = listeners[0][1], tracked = [], prevented = false;\n"
        "var link = {attributes: [{name: 'href', value: '/x/'}, {name: 'data-anoni-event', value: 'subscribe-click'},"
        " {name: 'data-anoni-event-channel', value: 'rss'}, {name: 'data-anoni-event-where', value: 'footer'}],"
        " getAttribute: function (n) { return n === 'data-anoni-event' ? 'subscribe-click' : null; }};\n"
        "var event = {target: {closest: function () { return link; }}, preventDefault: function () { prevented = true; }};\n"
        "handler(event);\n"
        "window.umami = {track: function (name, data) { tracked.push([name, data]); }};\n"
        "handler(event);\n"
        "handler({target: {}, preventDefault: event.preventDefault});\n"
        "out.tracked = tracked; out.prevented = prevented;\n"
        "console.log(JSON.stringify(out));\n", encoding="utf-8")
    result = json.loads(subprocess.run(["node", str(runner)], capture_output=True, text=True, check=True).stdout)
    assert result["pageview"] == {"url": "https://anoni.net/news/?utm_source=x", "screen": "1200x900"}
    assert result["source"] == {"name": "source-click", "url": "https://anoni.net/news/2026/09/x/"}
    assert result["subscribe"]["data"] == {"channel": "rss", "where": "footer"}
    for key in ("source_extra", "subscribe_bad", "subscribe_missing", "subscribe_extra", "unknown", "proto", "gpc"):
        assert result[key] is None, key
    assert result["listeners"] == 1
    assert result["tracked"] == [["subscribe-click", {"channel": "rss", "where": "footer"}]]
    assert result["prevented"] is False


def test_onion_rejects_analytics_script(tmp_path):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["onion"])
    target = targets["onion"]
    tamper(target, "index.html", "</head>",
           '<script defer src="https://aa.anoni.net/script.js" data-website-id="3790f14b-870c-4c29-83eb-dbb2977c65a9" '
           'data-domains="anoni.net" data-before-send="anoniBeforeSend"></script></head>')
    problems = build.check_output(target, pages["onion"])
    assert any("可執行的 <script>" in p for p in problems), problems
    assert any("clearnet 的連結" in p for p in problems), problems


def test_read_aloud_only_on_clearnet_posts(fixture_site):
    """朗讀按鈕只放在 clearnet 的文章頁，預設 hidden，腳本檔也只放進 clearnet 的產物。見 SPEC.md「朗讀按鈕」。"""
    targets, _, _ = fixture_site
    clearnet, onion = targets["clearnet"].out, targets["onion"].out
    post = (clearnet / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert re.search(r'<script defer src="/news/js/read-aloud\.js\?v=[0-9a-f]{10}" data-anoni="read-aloud">', post)
    assert '<aside class="listen" data-read-aloud hidden>' in post
    assert 'data-anoni-event="listen-click"' in post
    # 面板的說明連到閱讀說明頁的「朗讀」一節
    assert '<a href="/news/reading/#listening">' in post
    assert (clearnet / "js" / "read-aloud.js").exists()
    assert "read-aloud" not in (clearnet / "index.html").read_text(encoding="utf-8")
    onion_post = (onion / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert "read-aloud" not in onion_post
    assert not list(onion.rglob("*.js"))


@pytest.mark.parametrize("old, new", [
    # 版本號對不上內容、換成別的路徑，都不再是允許的那一支
    ("read-aloud.js?v=", "read-aloud.js?v=0"),
    ('src="/news/js/read-aloud.js', 'src="/news/js/other.js'),
    ('data-anoni="read-aloud"', 'data-anoni="before-send"'),
])
def test_read_aloud_exception_is_narrow(tmp_path, old, new):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet"])
    target = targets["clearnet"]
    tamper(target, "2026/09/zkp-age-verification/index.html", old, new)
    problems = build.check_output(target, pages["clearnet"])
    assert any("可執行的 <script>" in p for p in problems), problems


def test_onion_rejects_read_aloud(tmp_path):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet", "onion"])
    clearnet, target = targets["clearnet"], targets["onion"]
    tag = re.search(r'<script defer src="/news/js/read-aloud[^>]*></script>',
                    (clearnet.out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")).group(0)
    tamper(target, "index.html", "</head>", tag.replace("/news/", "/") + "</head>")
    (target.out / "js").mkdir()
    shutil.copy(clearnet.out / "js" / "read-aloud.js", target.out / "js" / "read-aloud.js")
    problems = build.check_output(target, pages["onion"])
    assert any("可執行的 <script>" in p for p in problems), problems
    assert any("不在清單上的腳本檔" in p for p in problems), problems


def test_read_aloud_uses_local_voices_only():
    """線上語音會把全文送到廠商的伺服器，腳本只能挑 localService 為 true 的語音。
    瀏覽器儲存只用 localStorage 的一個鍵，存讀者選的語音與速度，其他儲存與網路請求一律不用。"""
    script = (ROOT / "static" / "js" / "read-aloud.js").read_text(encoding="utf-8")
    # 註解裡會寫到這些名稱，只看程式碼
    script = re.sub(r"/\*.*?\*/|//[^\n]*", "", script, flags=re.S)
    assert "localService !== true" in script
    for banned in ("sessionStorage", "indexedDB", "document.cookie", "fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket"):
        assert banned not in script, banned
    assert re.search(r'var STORE_KEY = "anoni-news-listen";', script)
    uses = re.findall(r"localStorage\.(\w+)\(([^,)]*)", script)
    assert uses == [("getItem", "STORE_KEY"), ("setItem", "STORE_KEY")], uses
    assert script.count("localStorage") == 2


def test_onion_check_catches_clearnet_link(tmp_path):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["onion"])
    target = targets["onion"]
    tamper(target, "index.html", "</main>", '<a href="https://anoni.net/docs/">x</a></main>')
    problems = build.check_output(target, pages["onion"])
    assert any("clearnet 的連結" in p for p in problems), problems


def test_onion_feed_link_is_caught(tmp_path):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["onion"])
    target = targets["onion"]
    feed = target.out / "feed.xml"
    feed.write_text(feed.read_text(encoding="utf-8").replace("</channel>", "<item><link>https://anoni.net/news/x/</link></item></channel>"))
    assert any("feed.xml" in p for p in build.check_output(target, pages["onion"]))


def test_story_pager_links_neighbours(fixture_site):
    targets, _, posts = fixture_site
    out = targets["clearnet"].out
    order = [p.slug for p in posts]  # 由新到舊，跟首頁時間軸相同

    def pager(slug):
        post = next(p for p in posts if p.slug == slug)
        text = (out / post.rel / "index.html").read_text(encoding="utf-8")
        nav = text[text.index('class="pager pager--story"'):]
        nav = nav[:nav.index("</nav>")]
        return nav

    newest, middle, oldest = order[0], order[1], order[-1]
    assert "較新的一篇" not in pager(newest) and "較舊的一篇" in pager(newest)
    assert "較新的一篇" not in pager(newest)
    assert "較新的一篇" in pager(oldest) and "較舊的一篇" not in pager(oldest)
    nav = pager(middle)
    assert f"/news/{posts[0].rel}" in nav and f"/news/{posts[2].rel}" in nav
    assert posts[0].title in nav and posts[2].title in nav
    for slug in order:
        assert "所有文章" in pager(slug)


def test_icon_is_inline_and_hidden_from_screen_readers():
    svg = build.icon("rss")
    assert svg.startswith('<svg class="icon" viewBox="0 0 24 24"')
    assert 'aria-hidden="true"' in svg and 'focusable="false"' in svg
    assert 'fill="currentColor"' in svg
    # 來源檔的 title、id、xmlns 不帶進頁面
    assert "<title>" not in build.icon("torproject")
    assert "id=" not in svg and "xmlns" not in svg


def test_every_icon_file_is_recorded_with_its_license():
    readme = (build.ICON_DIR / "README.md").read_text(encoding="utf-8")
    for svg in build.ICON_DIR.glob("*.svg"):
        assert f"`{svg.name}`" in readme, svg.name


def test_icons_render_on_both_targets(fixture_site):
    targets, _, _ = fixture_site
    for name in ("clearnet", "onion"):
        index = (targets[name].out / "index.html").read_text(encoding="utf-8")
        assert index.count('<svg class="icon"') >= 4  # 刊頭兩個、頁尾至少兩個
    # onion 版本的連結只在 clearnet 出現，Tor 圖示也一樣
    tor = str(build.icon("torproject"))
    assert tor in (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")
    assert tor not in (targets["onion"].out / "index.html").read_text(encoding="utf-8")


def test_text_stays_separated_without_css(fixture_site):
    """閱讀器模式、複製文字與 RSS 閱讀器看不到 CSS，圖示與前後篇的標籤都要靠真正的空格跟文字分開。"""
    targets, _, posts = fixture_site
    page = (targets["clearnet"].out / posts[1].rel / "index.html").read_text(encoding="utf-8")
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", re.sub(r"<svg.*?</svg>", "", page, flags=re.S)))
    assert f"較新的一篇 {posts[0].title}" in text
    assert f"較舊的一篇 {posts[2].title}" in text
    assert re.search(r"</svg>[^ <]", page) is None, "圖示後面要接空格"


def test_noindex_expectations(fixture_site):
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    assert 'content="noindex' not in (out / "index.html").read_text(encoding="utf-8")
    assert 'content="noindex' in (out / "2026" / "index.html").read_text(encoding="utf-8")
    assert 'content="noindex' in (out / "404.html").read_text(encoding="utf-8")


def test_css_url_must_stay_local(tmp_path):
    targets, pages, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet"])
    target = targets["clearnet"]
    css = target.out / "css" / "news.css"
    css.write_text(css.read_text(encoding="utf-8") + "\nbody{background:url(https://example.org/x.png)}\n")
    assert any("url() 指向站外" in p for p in build.check_output(target, pages["clearnet"]))


# ---------------------------------------------------------------- RSS 與 JSON-LD

def test_feed(fixture_site):
    targets, _, _ = fixture_site
    feed = (targets["onion"].out / "feed.xml").read_text(encoding="utf-8")
    assert "<pubDate>Fri, 18 Sep 2026 00:00:00 +0800</pubDate>" in feed
    assert "<guid isPermaLink=\"false\">anoni-news:2026/09/zkp-age-verification</guid>" in feed
    assert "<dc:creator>夜梟</dc:creator>" in feed
    assert "@" not in feed.split("<item>")[1].split("</dc:creator>")[0]
    assert "anoni.net/news" not in feed


def test_jsonld_author_types(fixture_site):
    targets, _, posts = fixture_site
    post = next(p for p in posts if p.slug == "layout-stress-test")
    import json
    data = first_jsonld(build.jsonld(post, targets["clearnet"], {"homepage": "https://anoni.net/"}))
    assert [a["@type"] for a in data["author"]] == ["Person", "Person"]
    assert "url" not in data["author"][0]
    assert data["dateModified"].startswith("2026-09-20")


def test_jsonld_column_is_opinion(fixture_site, tmp_path):
    """專欄的結構化資料用 OpinionNewsArticle，其他分類維持 NewsArticle。見 SPEC.md「專欄」。"""
    targets, _, _ = fixture_site
    config = {"homepage": "https://anoni.net/"}
    text = GOOD.replace("  - encryption\n", "  - column\n").replace("  - anoni-net\n", "  - named-example\n")
    column = build.load_post(write_post(tmp_path, text), AUTHORS)
    assert first_jsonld(build.jsonld(column, targets["clearnet"], config))["@type"] == "OpinionNewsArticle"
    post = build.load_post(write_post(tmp_path, GOOD), AUTHORS)
    assert first_jsonld(build.jsonld(post, targets["clearnet"], config))["@type"] == "NewsArticle"


def test_column_needs_an_author_byline(tmp_path):
    """專欄寫的是作者的立場，不能用社群署名。"""
    text = GOOD.replace("  - encryption\n", "  - column\n")
    assert any("專欄要用作者的署名" in p for p in problems_of(tmp_path, text))


# ---------------------------------------------------------------- 網址合約

def test_contract_detects_removal(fixture_site):
    _, pages, _ = fixture_site
    current = build.parse_contract_lines(build.contract_lines(pages["clearnet"]))
    committed = current | {("/2026/09/removed/", "")}
    assert committed - current == {("/2026/09/removed/", "")}


def test_contract_includes_anchors(fixture_site):
    _, pages, _ = fixture_site
    lines = build.contract_lines(pages["clearnet"])
    assert "/2026/09/layout-stress-test/" in lines
    assert "\t#results" in lines


# ---------------------------------------------------------------- 對比度

def test_contrast_values():
    assert round(build.contrast("#006d99", "#ffffff"), 2) == 5.76
    assert round(build.contrast("#0089bf", "#ffffff"), 2) == 3.94


def test_contrast_check_passes_and_catches(tmp_path):
    css = ROOT / "static" / "css" / "news.css"
    assert build.check_contrast(css) == []
    bad = tmp_path / "bad.css"
    bad.write_text(css.read_text(encoding="utf-8").replace("--c-link: var(--brand-cyan-800);", "--c-link: var(--brand-cyan-500);"))
    assert any("--c-link" in p for p in build.check_contrast(bad))


# ---------------------------------------------------------------- 多篇原文

def source_post(tmp_path, sources_yaml: str):
    text = GOOD.replace("sources:\n  - title: Source\n    url: https://example.org/\n", sources_yaml)
    return build.load_post(write_post(tmp_path, text), AUTHORS)


@pytest.mark.parametrize("sources_yaml, expected", [
    ("sources:\n  - title: A\n    url: https://a.example/\n    publisher: EFF\n", "原文來自 EFF"),
    ("sources:\n  - title: A\n    url: https://a.example/\n", ""),
    ("sources:\n  - title: A\n    url: https://a.example/\n  - title: B\n    url: https://b.example/\n", "整理 2 篇原文"),
    ("sources:\n  - title: A\n    url: https://a.example/\n    publisher: EFF\n"
     "  - title: B\n    url: https://b.example/\n    publisher: EFF\n"
     "  - title: C\n    url: https://c.example/\n    publisher: OONI\n", "整理 3 篇原文，來自 EFF、OONI"),
    ("sources:\n" + "".join(f"  - title: {n}\n    url: https://{n}.example/\n    publisher: P{n}\n" for n in "abcd"),
     "整理 4 篇原文，來自 Pa、Pb、Pc 等 4 個出處"),
])
def test_source_line(tmp_path, sources_yaml, expected):
    assert build.source_line(source_post(tmp_path, sources_yaml)) == expected


def test_multi_source_post_renders(fixture_site):
    targets, _, posts = fixture_site
    out = targets["clearnet"].out
    page = (out / "2026" / "09" / "age-verification-roundup" / "index.html").read_text(encoding="utf-8")
    assert "原文（5 篇）" in page
    # 頂端一行出處連到文末的原文清單，清單排在內文之後
    # 行首是出處行列出的三個網站的圖示：EFF 有圖示，Access Now 與 OONI 在 example.org，登記成通用圖示
    stack = page[page.index('<a href="#sources"><span class="favicon-stack">'):page.index('整理 5 篇原文')]
    assert stack.count("<img ") == 1 and stack.count('<svg class="icon"') == 2, stack
    assert '</span> <span>整理 5 篇原文，來自 EFF、Access Now、OONI</span></a>' in page
    assert page.index('class="story__body content"') < page.index('id="sources"')
    assert page.count('class="source-slip__item"') == 5
    assert "整理 5 篇原文，來自 EFF、Access Now、OONI" in (out / "index.html").read_text(encoding="utf-8")
    import json
    post = next(p for p in posts if p.slug == "age-verification-roundup")
    data = first_jsonld(build.jsonld(post, targets["clearnet"], {"homepage": "https://anoni.net/"}))
    assert len(data["citation"]) == 5


def test_citation_rewritten_for_onion(tmp_path):
    # 原文是官網的頁面時，onion 產物的 JSON-LD 也要改寫成 onion 網址，否則 --check 會擋下 clearnet 連結
    post = source_post(tmp_path, "sources:\n  - title: Pulse\n    url: https://anoni.net/projects/pulse/sg/\n")
    _, targets = build.load_config(ROOT / "site.toml")
    onion = first_jsonld(build.jsonld(post, targets["onion"], {"homepage": "https://anoni.net/"}))
    assert onion["citation"][0]["url"] == f"http://{ONION_HOST}/projects/pulse/sg/"
    clearnet = first_jsonld(build.jsonld(post, targets["clearnet"], {"homepage": "https://anoni.net/"}))
    assert clearnet["citation"][0]["url"] == "https://anoni.net/projects/pulse/sg/"


# ---------------------------------------------------------------- 圖片

ASSET = "https://assets.anoni.net/news/2026/09/test-post/"


def make_image(path: Path, size=(400, 300), fmt="WEBP", exif: bool = False, noise: bool = False):
    from PIL import Image
    path.parent.mkdir(parents=True, exist_ok=True)
    if noise:
        import os
        image = Image.frombytes("RGB", size, os.urandom(size[0] * size[1] * 3))
    else:
        image = Image.new("RGB", size, "#003e57")
    kwargs = {}
    if exif:
        data = Image.Exif()
        data[0x010F] = "Example Camera"  # Make
        kwargs["exif"] = data
    image.save(path, fmt, **kwargs)


def image_problems(tmp_path, body: str, files: dict | None = None, front: str = "") -> list[str]:
    posts, assets = tmp_path / "posts", tmp_path / "assets"
    posts.mkdir()
    for rel, options in (files or {"2026/09/test-post/a.webp": {}}).items():
        make_image(assets / rel, **options)
    write_post(posts, GOOD.replace("authors:", front + "authors:") + "\n" + body)
    try:
        build.load_posts(posts, AUTHORS, build.AssetStore(assets))
    except build.BuildError as error:
        return error.problems
    return []


def test_good_image_passes(tmp_path):
    assert image_problems(tmp_path, f'![替代文字]({ASSET}a.webp "圖：anoni.net 社群")\n') == []


@pytest.mark.parametrize("body, expected", [
    ('![替代文字](https://example.org/a.png "圖：x")\n', "不在 assets.anoni.net"),
    (f'![]({ASSET}a.webp "圖：x")\n', "缺少替代文字"),
    (f'![替代文字]({ASSET}a.webp)\n', "缺少圖說"),
    (f'文字 ![替代文字]({ASSET}a.webp "圖：x") 文字\n', "要獨立成一段"),
    (f'![替代文字]({ASSET}a.svg "圖：x")\n', "只收 WebP、PNG、JPEG"),
    (f'![替代文字]({ASSET}missing.webp "圖：x")\n', "找不到圖片"),
])
def test_image_problems(tmp_path, body, expected):
    problems = image_problems(tmp_path, body)
    assert any(expected in p for p in problems), problems


def test_missing_caption_is_not_reported_twice(tmp_path):
    problems = image_problems(tmp_path, f'![替代文字]({ASSET}a.webp)\n')
    assert not any("要獨立成一段" in p for p in problems), problems


@pytest.mark.parametrize("options, expected", [
    ({"fmt": "JPEG", "exif": True}, "EXIF"),
    ({"size": (2400, 300)}, "長邊不能超過"),
    ({"size": (1000, 1000), "fmt": "PNG", "noise": True}, "單張不能超過"),
])
def test_image_file_checks(tmp_path, options, expected):
    name = "a.jpg" if options.get("fmt") == "JPEG" else ("a.png" if options.get("fmt") == "PNG" else "a.webp")
    problems = image_problems(tmp_path, f'![替代文字]({ASSET}{name} "圖：x")\n',
                              {f"2026/09/test-post/{name}": options})
    assert any(expected in p for p in problems), problems


def test_front_matter_image_must_be_on_assets(tmp_path):
    problems = image_problems(tmp_path, "", front="image: https://example.org/og.png\n")
    assert any("image 要是" in p for p in problems), problems


def test_figure_is_localized_per_target(fixture_site):
    targets, _, _ = fixture_site
    rel = "2026/09/layout-stress-test/figure-1.webp"
    clearnet = (targets["clearnet"].out / "2026/09/layout-stress-test/index.html").read_text(encoding="utf-8")
    assert f'<figure><img src="/news/assets/{rel}"' in clearnet
    assert 'width="1600" height="900" loading="lazy" decoding="async"' in clearnet
    assert "<figcaption>圖：anoni.net 社群" in clearnet
    onion = (targets["onion"].out / "2026/09/layout-stress-test/index.html").read_text(encoding="utf-8")
    assert f'<img src="/assets/{rel}"' in onion
    assert (targets["onion"].out / "assets" / rel).exists()
    feed = (targets["clearnet"].out / "feed.xml").read_text(encoding="utf-8")
    assert f"src=&#34;https://anoni.net/news/assets/{rel}&#34;" in feed


def test_og_image_from_front_matter(fixture_site):
    targets, _, _ = fixture_site
    page = (targets["onion"].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert "og:image\" content=\"http://news." in page and "/assets/2026/09/zkp-age-verification/og.webp" in page
    other = (targets["onion"].out / "2026/08/onion-link-rewrite/index.html").read_text(encoding="utf-8")
    assert "/og.png" in other


# ---------------------------------------------------------------- 焦點（pin）

@pytest.mark.parametrize("value", ["true", "yes please", "2026-10-01T00:00:00+08:00"])
def test_pin_must_be_a_date(tmp_path, value):
    problems = problems_of(tmp_path, GOOD.replace("authors:", f"pin: {value}\nauthors:"))
    assert any("pin 填焦點的最後一天" in p for p in problems), problems


def test_pin_not_before_publish_date(tmp_path):
    problems = problems_of(tmp_path, GOOD.replace("authors:", "pin: 2026-09-17\nauthors:"))
    assert any("早於發布日" in p for p in problems), problems
    assert problems_of(tmp_path, GOOD.replace("authors:", "pin: 2026-09-18\nauthors:")) == []


def test_featured_is_newest_unexpired_pin(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    write_post(posts, GOOD.replace("authors:", "pin: 2026-10-10\nauthors:"))
    write_post(posts, GOOD.replace("authors:", "pin: 2026-09-25\nauthors:").replace("2026-09-18", "2026-09-20")
               .replace("slug: test-post", "slug: other-post"), "2026-09-20-other-post.md")
    loaded = sorted(build.load_posts(posts, AUTHORS), key=lambda post: post.created, reverse=True)
    newer, older = loaded
    # 兩篇都在期限內時取最新發布的，不必先拿掉舊的那篇
    assert build.featured_post(loaded, date(2026, 9, 25)) is newer
    # 較新的那篇過期了，焦點換回還在期限內的舊文章
    assert build.featured_post(loaded, date(2026, 9, 26)) is older
    # 都過期了就沒有焦點
    assert build.featured_post(loaded, date(2026, 10, 11)) is None


def test_featured_on_front_page_and_still_in_timeline(fixture_site):
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    index = (out / "index.html").read_text(encoding="utf-8")
    featured = index.split('<section class="featured')[1].split("</section>")[0]
    assert "焦點" in featured and "零知識證明用在年齡驗證的限制" in featured
    assert '<img class="featured__image" src="/news/assets/2026/09/zkp-age-verification/og.webp"' in featured
    timeline = index.split("</section>", 1)[1]
    assert "/news/2026/09/zkp-age-verification/" in timeline
    # 焦點只在首頁，封存頁沒有
    assert 'class="featured' not in (out / "2026" / "09" / "index.html").read_text(encoding="utf-8")


def write_versions(posts: Path, text: str, name: str = "2026-09-18-test-post.md",
                   overrides: dict[str, tuple[str, str]] | None = None) -> None:
    """同一篇寫成三個語系。overrides 依語系代碼替換某一段文字，用來做出不一致的版本。"""
    for lang in build.LANGS:
        directory = posts / lang.dir if lang.dir else posts
        directory.mkdir(parents=True, exist_ok=True)
        version = text
        if overrides and lang.code in overrides:
            old, new = overrides[lang.code]
            assert old in version
            version = version.replace(old, new)
        write_post(directory, version, name)


def test_no_pin_no_featured(tmp_path):
    posts = tmp_path / "posts"
    write_versions(posts, GOOD)
    shutil.copy(FIXTURES / "authors.yml", tmp_path / "authors.yml")
    shutil.copytree(FIXTURES / "favicons", tmp_path / "favicons")
    targets, _, _ = build.build(posts, tmp_path / "out", ["clearnet"])
    assert 'class="featured' not in (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")


def test_column_page_marks_the_author_view(tmp_path):
    """專欄的署名寫「撰文」，標題區有一行說明觀點屬於作者，導讀維持原樣。見 SPEC.md「專欄」。"""
    posts = tmp_path / "posts"
    text = GOOD.replace("  - encryption\n", "  - column\n").replace("  - anoni-net\n", "  - named-example\n")
    write_versions(posts, text)
    shutil.copy(FIXTURES / "authors.yml", tmp_path / "authors.yml")
    shutil.copytree(FIXTURES / "favicons", tmp_path / "favicons")
    targets, _, _ = build.build(posts, tmp_path / "out", ["clearnet"])
    out = targets["clearnet"].out
    page = (out / "2026/09/test-post/index.html").read_text(encoding="utf-8")
    assert "<span>撰文：" in page and "<span>導讀：" not in page
    assert '<p class="story__note cat--column">' in page
    assert page.index('class="story__langs"') < page.index("story__note") < page.index('class="story__body')
    if 'data-read-aloud' in page:
        assert page.index("data-read-aloud") < page.index("story__note")
    en = (out / "en/2026/09/test-post/index.html").read_text(encoding="utf-8")
    assert "the author's own views" in en.replace("&#39;", "'")
    assert (out / "category/column/index.html").exists()


# ---------------------------------------------------------------- 多語系

def site_problems(tmp_path, overrides=None, text=GOOD) -> list[str]:
    posts = tmp_path / "posts"
    write_versions(posts, text, overrides=overrides)
    try:
        build.load_site(posts, AUTHORS)
    except build.BuildError as error:
        return error.problems
    return []


def test_three_versions_load_together(tmp_path):
    assert site_problems(tmp_path) == []
    posts = build.load_site(tmp_path / "posts", AUTHORS)
    versions = posts[0].translations
    assert [versions[code].rel for code in ("zh-TW", "zh-CN", "en")] == [
        "2026/09/test-post/", "zh-cn/2026/09/test-post/", "en/2026/09/test-post/"]
    assert versions["en"].guid == "anoni-news:en/2026/09/test-post"
    assert versions["zh-TW"].guid == "anoni-news:2026/09/test-post"


def test_missing_and_orphan_versions(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    write_post(posts, GOOD)
    (posts / "en").mkdir()
    write_post(posts / "en", GOOD, "2026-09-18-other.md")
    problems = build.check_translations(posts)
    assert any("缺少 zh-CN 版本" in p for p in problems), problems
    assert any("缺少 en 版本" in p for p in problems), problems
    assert any("en/2026-09-18-other.md：找不到對應的 zh-TW 版本" in p for p in problems), problems


@pytest.mark.parametrize("override, expected", [
    (("  - anoni-net", "  - night-owl"), "authors 跟 zh-TW 不同"),
    (("authors:", "pin: 2026-09-20\nauthors:"), "pin 跟 zh-TW 不同"),
    (("authors:", "draft: true\nauthors:"), "draft 跟 zh-TW 不同"),
    (("date: 2026-09-18", "date:\n  created: 2026-09-18\n  updated: 2026-09-19"), None),
    (("    url: https://example.org/", "    url: https://example.org/other"), "sources 少了 zh-TW 有的 https://example.org/"),
    (("內文，", "## Perspective {#perspective}\n\n內文，"), "錨點"),
])
def test_versions_must_agree(tmp_path, override, expected):
    problems = site_problems(tmp_path, {"en": override})
    if expected is None:
        assert problems == []  # 只有 updated 不同是允許的
    else:
        assert any(expected in p for p in problems), problems


FOLLOW_UP = GOOD.replace("date: 2026-09-18", "date: 2026-09-20").replace("slug: test-post", "slug: follow-up") \
    .replace("authors:", "follows:\n  - 2026-09-18-test-post\nauthors:")


@pytest.mark.parametrize("follows", ["follows: 2026-09-18-test-post", "follows:\n  - test-post", "follows:\n  - 2026-09-18-test-post.md"])
def test_follows_is_a_list_of_file_names(tmp_path, follows):
    text = GOOD.replace("authors:", follows + "\nauthors:")
    assert any("follows 要是清單" in p for p in problems_of(tmp_path, text)), problems_of(tmp_path, text)


@pytest.mark.parametrize("old, new, expected", [
    (None, None, None),
    ("  - 2026-09-18-test-post", "  - 2026-09-18-no-such-post", "找不到"),
    ("  - 2026-09-18-test-post", "  - 2026-09-20-follow-up", "沒有比這篇早發布"),
])
def test_follows_points_to_an_earlier_post(tmp_path, old, new, expected):
    """follows 指到的文章要存在、比較早發布。接續自己也算沒有比較早。"""
    posts = tmp_path / "posts"
    write_versions(posts, GOOD)
    write_versions(posts, FOLLOW_UP.replace(old, new) if old else FOLLOW_UP, "2026-09-20-follow-up.md")
    try:
        build.load_site(posts, AUTHORS)
        problems = []
    except build.BuildError as error:
        problems = error.problems
    if expected is None:
        assert problems == []
    else:
        assert any(expected in p for p in problems), problems


def test_follows_must_agree(tmp_path):
    override = ("authors:", "follows:\n  - 2026-09-18-test-post\nauthors:")
    assert any("follows 跟 zh-TW 不同" in p for p in site_problems(tmp_path, {"en": override}))


@pytest.mark.parametrize("watch, expected", [
    ("watch:\n  - date: 2026-10-01\n    note: 正式版是否推出", None),
    ("watch: 2026-10-01", "watch 要是清單"),
    ("watch:\n  - date: 2026-10-01", "watch 第 1 筆要有 date"),
    ("watch:\n  - date: 2026-10-01\n    note: ''", "watch 第 1 筆要有 date"),
    ("watch:\n  - date: 2026-10-01T07:00:00+08:00\n    note: x", "watch 第 1 筆要有 date"),
    ("watch:\n  - date: 2026-10-01\n    note: x\n    who: y", "watch 第 1 筆要有 date"),
    ("watch:\n  - date: 2026-09-18\n    note: x", "要晚於發布日"),
])
def test_watch_needs_a_date_and_a_note(tmp_path, watch, expected):
    text = GOOD.replace("authors:", watch + "\nauthors:")
    problems = problems_of(tmp_path, text)
    if expected is None:
        assert problems == []
        post = build.load_post(write_post(tmp_path, text), AUTHORS)
        assert [(w.due.isoformat(), w.note) for w in post.watch] == [("2026-10-01", "正式版是否推出")]
    else:
        assert any(expected in p for p in problems), problems


def test_watch_only_in_the_zh_tw_version(tmp_path):
    """watch 是編輯用的追蹤筆記，不翻譯，其他語系寫了就報錯。只有 zh-TW 寫是正常的寫法。"""
    watch = ("authors:", "watch:\n  - date: 2026-10-01\n    note: x\nauthors:")
    assert site_problems(tmp_path / "a", {"zh-TW": watch}) == []
    assert any("watch 只寫在 zh-TW" in p for p in site_problems(tmp_path / "b", {"en": watch}))


def test_due_watches(tmp_path):
    """快到期與過期的列出來，還沒到期的只算數量，已經有後續稿（包含排程中的）就不列。"""
    posts = tmp_path / "posts"
    watched = GOOD.replace("authors:", "watch:\n  - date: 2026-09-30\n    note: 過期的\n"
                                       "  - date: 2026-10-08\n    note: 七天內的\n"
                                       "  - date: 2026-10-20\n    note: 還沒到的\nauthors:")
    for lang in build.LANGS:
        directory = posts / lang.dir if lang.dir else posts
        directory.mkdir(parents=True, exist_ok=True)
        write_post(directory, watched if lang == build.DEFAULT_LANG else GOOD)
    other = GOOD.replace("date: 2026-09-18", "date: 2026-09-19").replace("slug: test-post", "slug: other-post") \
        .replace("authors:", "watch:\n  - date: 2026-10-02\n    note: 會被後續結案\nauthors:")
    for lang in build.LANGS:
        directory = posts / lang.dir if lang.dir else posts
        write_post(directory, other if lang == build.DEFAULT_LANG else other.replace("watch:\n  - date: 2026-10-02\n    note: 會被後續結案\n", ""),
                   "2026-09-19-other-post.md")
    loaded = build.load_site(posts, AUTHORS)
    today = datetime(2026, 10, 2).date()
    due, later = build.due_watches(loaded, today)
    assert [w.note for w, _ in due] == ["過期的", "會被後續結案", "七天內的"]
    assert [w.note for w, _ in later] == ["還沒到的"]

    follow_up = FOLLOW_UP.replace("2026-09-18-test-post", "2026-09-19-other-post")
    write_versions(posts, follow_up, "2026-09-20-follow-up.md")
    loaded = build.load_site(posts, AUTHORS)
    due, _ = build.due_watches(loaded, today)
    assert [w.note for w, _ in due] == ["過期的", "七天內的"]

    report = build.watch_report(loaded, today)
    assert "- [ ] 2026-09-30 測試文章：過期的 https://anoni.net/news/2026/09/test-post/（已過 2 天）" in report
    assert "- [ ] 2026-10-08 測試文章：七天內的 https://anoni.net/news/2026/09/test-post/\n" in report
    assert "另有 1 筆還沒到期，最早是 2026-10-20" in report


@pytest.mark.parametrize("regions, expected", [
    ("regions:\n  - ES", None),
    ("regions:\n  - EU\n  - TW", None),
    ("regions: ES", "regions 要是清單"),
    ("regions:\n  - es", "不是 ISO 3166-1 的兩碼代碼"),
    ("regions:\n  - UK", "英國是 GB"),
    ("regions:\n  - NO", "挪威的代碼要加引號"),
    ("regions:\n  - \"NO\"", None),
    ("regions:\n  - ESP", "不是 ISO 3166-1 的兩碼代碼"),
    ("regions:\n  - ES\n  - ES", "重複"),
])
def test_regions_are_iso_codes(tmp_path, regions, expected):
    text = GOOD.replace("authors:", regions + "\nauthors:")
    problems = problems_of(tmp_path, text)
    if expected is None:
        assert problems == []
        assert build.load_post(write_post(tmp_path, text), AUTHORS).regions == [r.strip('- "') for r in regions.splitlines()[1:]]
    else:
        assert any(expected in p for p in problems), problems


def test_regions_must_agree(tmp_path):
    override = ("authors:", "regions:\n  - ES\nauthors:")
    assert any("regions 跟 zh-TW 不同" in p for p in site_problems(tmp_path, {"en": override}))


def test_extra_sources_are_allowed(tmp_path):
    extra = ("authors:", "  - title: Regional source\n    url: https://example.org/region\nauthors:")
    assert site_problems(tmp_path, {"zh-CN": extra}) == []


def test_strings_must_have_same_keys(tmp_path):
    bad = tmp_path / "strings.toml"
    bad.write_text(build.STRINGS_PATH.read_text(encoding="utf-8").replace('other_langs = "Also in "\n', ""))
    with pytest.raises(build.BuildError, match=r"\[en\] 缺少 other_langs"):
        build.load_strings(bad)


def test_every_language_gets_its_pages(fixture_site):
    targets, pages, _ = fixture_site
    rels = {p.rel for p in pages["clearnet"]}
    for base in ("", "zh-cn/", "en/"):
        assert {base, base + "2026/", base + "2026/09/", base + "2026/09/zkp-age-verification/"} <= rels
    out = targets["clearnet"].out
    assert '<html lang="en">' in (out / "en" / "index.html").read_text(encoding="utf-8")
    assert '<html lang="zh-Hans">' in (out / "zh-cn" / "index.html").read_text(encoding="utf-8")
    assert '<html lang="zh-Hant">' in (out / "index.html").read_text(encoding="utf-8")
    assert "404.html" in rels and not any(r.endswith("/404.html") for r in rels)


def test_story_thread_links_earlier_and_later_coverage(fixture_site):
    """zkp-age-verification 接續 age-verification-roundup。兩篇都列出整條事件線，較舊的那篇在標題區提示後續。"""
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    old = (out / "2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    new = (out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")

    notice = old[old.index('<p class="story__followup">'):]
    notice = notice[:notice.index("</p>")]
    assert '後續發展：<a href="/news/2026/09/zkp-age-verification/">零知識證明用在年齡驗證的限制</a>（2026 年 9 月 18 日）' in notice
    assert old.index('class="story__langs"') < old.index('class="story__followup"') < old.index('class="story__body')
    assert "story__followup" not in new

    for page, current in ((old, "各國年齡驗證立法的共同問題"), (new, "零知識證明用在年齡驗證的限制")):
        # 放在 <article> 外面並標上 role，閱讀模式不會當成正文
        assert page.index("</article>") < page.index('<nav class="thread" role="navigation"') < page.index('class="subscribe"')
        thread = page[page.index('<nav class="thread"'):]
        thread = thread[:thread.index("</nav>")]
        assert thread.index("各國年齡驗證立法的共同問題") < thread.index("零知識證明用在年齡驗證的限制")
        assert f'<span class="thread__title">{current}</span> <span class="thread__here">本篇</span>' in thread
        assert f'">{current}</a>' not in thread
        assert thread.count("<li") == 2

    en = (out / "en/2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    assert 'Follow-up: <a href="/news/en/2026/09/zkp-age-verification/">' in en
    assert "Coverage of this story" in en and "This story" in en
    onion = (targets["onion"].out / "zh-cn/2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert '<a class="thread__title" href="/zh-cn/2026/09/age-verification-roundup/">' in onion

    alone = (out / "2026/09/layout-stress-test/index.html").read_text(encoding="utf-8")
    assert 'class="thread"' not in alone and "story__followup" not in alone
    # 事件線不進 RSS，前情由第一段交代
    assert "thread__" not in (out / "feed.xml").read_text(encoding="utf-8")


def test_watch_is_not_published(fixture_site):
    """watch 是編輯用的筆記，頁面、RSS 與 sitemap 都不出現。"""
    targets, _, _ = fixture_site
    for target in targets.values():
        for path in target.out.rglob("*"):
            if path.suffix in {".html", ".xml", ".json"}:
                assert "追蹤筆記" not in path.read_text(encoding="utf-8"), path


def test_alternates_and_language_switch(fixture_site):
    targets, _, _ = fixture_site
    page = (targets["clearnet"].out / "en/2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    for hreflang, url in (("zh-Hant", "2026"), ("zh-Hans", "zh-cn/2026"), ("en", "en/2026"), ("x-default", "2026")):
        assert f'<link rel="alternate" hreflang="{hreflang}" href="https://anoni.net/news/{url}/09/zkp-age-verification/">' in page
    # 頁首不放語系切換，文章頁在署名下方、每頁在頁尾列出另外兩個語系，不列目前的語系
    assert "site-header__langs" not in page
    for cls in ("story__langs", "site-footer__langs"):
        # role 跟 nav 重複，閱讀模式（Readability）只看 role 屬性，少了它朗讀會把這一行當成正文
        line = page[page.index(f'<nav class="{cls}" role="navigation"'):]
        line = line[:line.index("</nav>")]
        assert 'Also in <a href="/news/2026/09/zkp-age-verification/" hreflang="zh-Hant" lang="zh-Hant">正體中文</a>, ' \
            '<a href="/news/zh-cn/2026/09/zkp-age-verification/" hreflang="zh-Hans" lang="zh-Hans">简体中文</a>' in line
        assert "English" not in line
    assert page.index('class="story__byline"') < page.index('class="story__langs"') < page.index('class="story__body')
    zh = (targets["clearnet"].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert '其他語言：<a href="/news/zh-cn/2026/09/zkp-age-verification/"' in zh and ">正體中文</a>" not in zh
    onion = (targets["onion"].out / "en/2026/09/index.html").read_text(encoding="utf-8")
    assert '<a href="/zh-cn/2026/09/" hreflang="zh-Hans"' in onion
    assert 'hreflang="en" href="http://news.' in onion


def test_interface_text_follows_language(fixture_site):
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    en = (out / "en/2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    assert "Thursday, 10 September 2026" in en
    assert "Based on 5 sources from EFF, Access Now, OONI" in en
    assert "Sources (5)" in en and "Older story" in en and "All stories" in en
    assert "/news/og-en.png" in en and '"inLanguage": "en"' in en
    # 文章內容與頁尾列出的語言名稱之外，英文頁不能留中文
    chrome = re.sub(r'<(article|script)\b.*?</\1>|<nav class="site-footer__langs".*?</nav>', "", en, flags=re.S)
    assert not re.search(r"[\u4e00-\u9fff]", chrome), "英文頁的介面文字還有中文"
    cn = (out / "zh-cn/2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    assert "整理 5 篇原文，来自 EFF、Access Now、OONI" in cn and "较旧的一篇" in cn
    assert (out / "zh-cn" / "index.html").read_text(encoding="utf-8").count("新闻导读") >= 2


def test_feed_per_language(fixture_site):
    targets, _, _ = fixture_site
    out = targets["onion"].out
    en = (out / "en" / "feed.xml").read_text(encoding="utf-8")
    assert "<language>en</language>" in en and "<title>anoni.net News</title>" in en
    assert '<guid isPermaLink="false">anoni-news:en/2026/09/zkp-age-verification</guid>' in en
    assert "Limits of zero-knowledge proofs" in en and "零知識證明" not in en.split("<item>")[0]
    assert "<language>zh-CN</language>" in (out / "zh-cn" / "feed.xml").read_text(encoding="utf-8")


def test_sitemap_lists_every_version(fixture_site):
    targets, _, _ = fixture_site
    sitemap = (targets["clearnet"].out / "sitemap.xml").read_text(encoding="utf-8")
    assert "<loc>https://anoni.net/news/en/2026/09/zkp-age-verification/</loc>" in sitemap
    assert '<xhtml:link rel="alternate" hreflang="zh-Hans" href="https://anoni.net/news/zh-cn/2026/09/zkp-age-verification/"/>' in sitemap
    assert sitemap.index("<loc>https://anoni.net/news/</loc>") < sitemap.index("<loc>https://anoni.net/news/en/</loc>")



def test_news_sitemap_keeps_two_days_on_clearnet(tmp_path, monkeypatch):
    """News sitemap 只收 48 小時內發布的導讀，三個語系各一筆，onion 與 ipfs 不產生。見 SPEC.md「News sitemap」。"""
    import xml.etree.ElementTree as ET
    # 9/18 00:00 的兩篇剛好滿 48 小時，範圍含邊界。fixture 有一篇的 date.updated 是 9/20 00:00，不能更早
    monkeypatch.setattr(build, "current_time", lambda: datetime(2026, 9, 20, 0, 0, tzinfo=build.TZ))
    targets, _, _ = build.build(FIXTURES / "posts", tmp_path)
    assert not (targets["onion"].out / "news-sitemap.xml").exists()
    assert not (targets["ipfs"].out / "news-sitemap.xml").exists()
    text = (targets["clearnet"].out / "news-sitemap.xml").read_text(encoding="utf-8")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "n": "http://www.google.com/schemas/sitemap-news/0.9"}
    urls = ET.fromstring(text).findall("s:url", ns)
    entries = {u.findtext("s:loc", namespaces=ns): u for u in urls}
    assert len(entries) == 6, sorted(entries)  # 9/18 的兩篇，9/10 那篇已經超過兩天
    zkp_en = entries["https://anoni.net/news/en/2026/09/zkp-age-verification/"]
    assert zkp_en.findtext("n:news/n:publication/n:name", namespaces=ns) == "anoni.net"
    assert zkp_en.findtext("n:news/n:publication/n:language", namespaces=ns) == "en"
    assert zkp_en.findtext("n:news/n:title", namespaces=ns) == "Limits of zero-knowledge proofs for age verification"
    assert zkp_en.findtext("n:news/n:publication_date", namespaces=ns).startswith("2026-09-18T00:00:00+08:00")
    languages = {u.findtext("n:news/n:publication/n:language", namespaces=ns) for u in urls}
    assert languages == {"zh-tw", "zh-cn", "en"}
    assert not any("age-verification-roundup" in loc for loc in entries)

    monkeypatch.setattr(build, "current_time", lambda: datetime(2026, 9, 25, 12, 0, tzinfo=build.TZ))
    targets, _, _ = build.build(FIXTURES / "posts", tmp_path / "later", ["clearnet"])
    assert ET.fromstring((targets["clearnet"].out / "news-sitemap.xml").read_text(encoding="utf-8")).findall("s:url", ns) == []
    assert "/news-sitemap.xml" in build.contract_lines([])


def test_max_image_preview_only_on_indexable_pages(fixture_site):
    targets, _, _ = fixture_site
    for name in ("clearnet", "onion"):
        out = targets[name].out
        assert '<meta name="robots" content="max-image-preview:large">' in (out / "index.html").read_text(encoding="utf-8")
        assert "max-image-preview" not in (out / "2026" / "index.html").read_text(encoding="utf-8")
        assert "max-image-preview" not in (out / "404.html").read_text(encoding="utf-8")

def test_not_found_page_has_three_languages(fixture_site):
    targets, _, _ = fixture_site
    page = (targets["clearnet"].out / "404.html").read_text(encoding="utf-8")
    assert page.count("<h1>") == 1
    for lang, home in (("zh-Hant", "/news/"), ("zh-Hans", "/news/zh-cn/"), ("en", "/news/en/")):
        assert f'<section class="not-found" lang="{lang}">' in page
        assert f'href="{home}"' in page
    assert "hreflang" not in page


def test_about_page_per_language(fixture_site):
    targets, pages, _ = fixture_site
    rels = {page.rel for page in pages["clearnet"]}
    assert {"about/", "zh-cn/about/", "en/about/"} <= rels
    about = next(page for page in pages["clearnet"] if page.rel == "about/")
    assert not about.noindex and "report" in about.anchors
    sitemap = (targets["clearnet"].out / "sitemap.xml").read_text(encoding="utf-8")
    assert "https://anoni.net/news/en/about/" in sitemap
    # 頁尾連到同語系的關於頁與回報錯誤的 issue 表單
    for rel, home in (("", "/news/"), ("en/", "/news/en/")):
        page = (targets["clearnet"].out / rel / "index.html").read_text(encoding="utf-8")
        assert f'href="{home}about/"' in page and f'href="{home}reading/"' in page
        assert 'href="https://github.com/anoni-net/news/issues/new"' in page


def test_reading_page_and_about_pointers(fixture_site):
    """閱讀說明頁有字級與朗讀兩節。關於頁保留同名錨點，各用一句話連到閱讀說明頁，分享出去的舊連結仍接得上。"""
    targets, pages, _ = fixture_site
    for target in ("clearnet", "onion"):
        rels = {page.rel: page for page in pages[target]}
        for lang in ("", "zh-cn/", "en/"):
            assert {"display", "listening"} <= set(rels[lang + "reading/"].anchors)
            assert {"display", "listening"} <= set(rels[lang + "about/"].anchors)
            about = (targets[target].out / lang / "about" / "index.html").read_text(encoding="utf-8")
            assert 'href="../reading/#display"' in about and 'href="../reading/#listening"' in about
            assert (targets[target].out / lang / "reading" / "index.html").exists()


def test_site_page_problems(tmp_path):
    for lang in build.LANGS:
        d = build.lang_dir(tmp_path, lang)
        d.mkdir(parents=True, exist_ok=True)
        anchor = "report" if lang != build.LANGS[2] else "other"
        (d / "about.md").write_text(f"---\ntitle: t\ndescription: d\nextra: x\n---\n\n## 回報 {{#{anchor}}}\n", encoding="utf-8")
    (build.lang_dir(tmp_path, build.LANGS[1]) / "about.md").unlink()
    with pytest.raises(build.BuildError) as error:
        build.load_site_pages(tmp_path)
    text = "\n".join(error.value.problems)
    assert "缺少 zh-CN 版本" in text
    assert "多了不認得的欄位 extra" in text
    assert "錨點跟 zh-TW 版本不同" in text


def test_contract_includes_feeds_per_language(fixture_site):
    _, pages, _ = fixture_site
    lines = build.contract_lines(pages["clearnet"])
    assert {"/feed.xml", "/zh-cn/feed.xml", "/en/feed.xml", "/en/2026/09/layout-stress-test/"} <= set(lines)


def test_author_names_per_language(fixture_site):
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    assert "By anoni.net community" in (out / "en/2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    assert "导读：anoni.net 社区" in (out / "zh-cn/2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    # 筆名沒有寫 names，各語系都沿用 name
    assert "<dc:creator>夜梟</dc:creator>" in (out / "en" / "feed.xml").read_text(encoding="utf-8")


def test_author_names_keys_are_checked(tmp_path):
    path = tmp_path / "authors.yml"
    path.write_text("anoni-net:\n  name: x\n  names:\n    fr: y\n", encoding="utf-8")
    with pytest.raises(build.BuildError, match="names"):
        build.load_authors(path)


def test_traditional_chinese_is_called_zheng_ti(fixture_site):
    """社群用「正體中文」，見文件站的 community/zh-hant-naming。產物裡任何一頁都不該出現「繁體中文」。"""
    targets, _, _ = fixture_site
    for page in targets["clearnet"].out.rglob("*.html"):
        assert "繁體中文" not in page.read_text(encoding="utf-8"), page


def test_header_links_to_news_home(fixture_site):
    """左上角的標誌與「新聞導讀」回到該語系的 news 首頁，官網首頁的入口在頁尾。"""
    targets, _, _ = fixture_site
    for rel, home in (("2026/09/zkp-age-verification/", "/news/"), ("en/2026/", "/news/en/"),
                      ("zh-cn/2026/09/zkp-age-verification/", "/news/zh-cn/")):
        page = (targets["clearnet"].out / rel / "index.html").read_text(encoding="utf-8")
        header = page[page.index('<header class="site-header">'):page.index("</header>")]
        assert re.findall(r'class="site-header__home" href="([^"]+)"', header) == [home], header
        footer = page[page.index('<footer'):]
        assert 'href="https://anoni.net/"' in footer
    onion = (targets["onion"].out / "en" / "index.html").read_text(encoding="utf-8")
    assert '<a class="site-header__home" href="/en/">' in onion


def test_header_langs_only_where_story_has_none(fixture_site):
    """列表頁與封存頁的頁首右側有另外兩個語系的簡稱，文章頁在標題區已經有那一行，頁首不重複放。"""
    targets, _, _ = fixture_site
    out = targets["clearnet"].out

    def header(rel):
        page = (out / rel / "index.html").read_text(encoding="utf-8")
        return page[page.index('<header class="site-header">'):page.index("</header>")]

    assert re.findall(r'href="(/news/[^"]*)"[^>]*aria-label="([^"]+)">([^<]+)</a>', header("")) == [
        ("/news/zh-cn/", "简体中文", "简体"), ("/news/en/", "EN, English", "EN")]
    # 簡稱不在全名裡時 aria-label 兩個都寫，用語音說出畫面上的「EN」才點得到（WCAG 2.5.3）
    assert re.findall(r'aria-label="([^"]+)">([^<]+)</a>', header("en/2026/")) == [
        ("正體中文", "正體"), ("简体中文", "简体")]
    assert "site-header__langs" not in header("2026/09/zkp-age-verification/")


def test_static_files_carry_content_version(fixture_site):
    """樣式、圖示與預覽圖的網址帶內容雜湊，改了內容網址就變，讀者不必等快取過期。"""
    import hashlib
    targets, _, _ = fixture_site
    for name, prefix in (("clearnet", "/news/"), ("onion", "/")):
        out = targets[name].out
        page = (out / "en" / "index.html").read_text(encoding="utf-8")
        for rel in ("css/news.css", "favicon.svg", "logo-wordmark-white.svg"):
            digest = hashlib.sha256((out / rel).read_bytes()).hexdigest()[:10]
            assert f'"{prefix}{rel}?v={digest}"' in page, rel
        og = hashlib.sha256((out / "og-en.png").read_bytes()).hexdigest()[:10]
        assert f'og-en.png?v={og}"' in page


def test_newsletter_form_follows_language(fixture_site):
    """訂閱表單中文與英文各一份，onion 版本改寫成 form.<onion>。"""
    targets, _, _ = fixture_site
    zh_form = "https://form.anoni.net/s/cmc9ceju1000dlj017fiathzq"
    en_form = "https://form.anoni.net/s/w21855zpca072rvgp0s2govj"
    out = targets["clearnet"].out
    for rel, form, other in (("", zh_form, en_form), ("zh-cn/", zh_form, en_form), ("en/", en_form, zh_form)):
        page = (out / rel / "index.html").read_text(encoding="utf-8")
        assert page.count(f'href="{form}"') == 2 and other not in page  # 刊頭與頁尾
    post = (out / "en/2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
    assert post.count(f'href="{en_form}"') == 2 and "in Chinese" not in post  # 文末與頁尾
    onion = (targets["onion"].out / "en" / "index.html").read_text(encoding="utf-8")
    assert "http://form.anoninetru5tflukgfaehun7q6khowgmymcff3gtk5oyesqazhmfxtyd.onion/s/w21855zpca072rvgp0s2govj" in onion


NOW = datetime(2026, 9, 18, 12, 0, tzinfo=build.TZ)


@pytest.mark.parametrize("date_yaml, name, scheduled, problem", [
    ("date: 2026-09-18", "2026-09-18-test-post.md", False, None),
    ("date: 2026-09-18T10:00:00+08:00", "2026-09-18-test-post.md", False, None),
    ("date: 2026-09-18T12:30:00+08:00", "2026-09-18-test-post.md", True, None),
    ("date: 2026-09-25T07:00:00+08:00", "2026-09-25-test-post.md", True, None),
    ("date: 2026-09-25T12:30:00+08:00", "2026-09-25-test-post.md", None, "最多只能排到 7 天後"),
    ("date:\n  created: 2026-09-18\n  updated: 2026-09-20", "2026-09-18-test-post.md", None, "date.updated"),
])
def test_future_date_is_scheduled_up_to_seven_days(tmp_path, monkeypatch, date_yaml, name, scheduled, problem):
    """date 晚於現在就是排程中，最多排到 7 天後。更正日期不能在未來。現在固定成 2026-09-18 12:00（台北時間）。"""
    monkeypatch.setattr(build, "current_time", lambda: NOW)
    text = GOOD.replace("date: 2026-09-18", date_yaml)
    if problem:
        assert any(problem in p for p in problems_of(tmp_path, text, name)), problems_of(tmp_path, text, name)
    else:
        assert build.load_post(write_post(tmp_path, text, name), AUTHORS).scheduled is scheduled


def test_scheduled_post_is_left_out_until_its_time(tmp_path, monkeypatch):
    """排程中的文章不產出頁面，也不進首頁、RSS 與 sitemap，網址合約先收進去。到了時間重建就出現。"""
    posts = tmp_path / "posts"
    write_versions(posts, GOOD)
    # 排程中的後續接續已發布的文章，舊文章在後續上線以前不能露出它的標題與網址
    later = GOOD.replace("date: 2026-09-18", "date: 2026-09-19T07:00:00+08:00").replace("slug: test-post", "slug: next-post") \
        .replace("authors:", "follows:\n  - 2026-09-18-test-post\nauthors:")
    write_versions(posts, later, "2026-09-19-next-post.md")
    shutil.copy(FIXTURES / "authors.yml", tmp_path / "authors.yml")
    shutil.copytree(FIXTURES / "favicons", tmp_path / "favicons")

    monkeypatch.setattr(build, "current_time", lambda: NOW)
    targets, pages, all_posts = build.build(posts, tmp_path / "out", ["clearnet"])
    out = targets["clearnet"].out
    assert [p.slug for p in all_posts if p.scheduled] == ["next-post"]
    assert not (out / "2026/09/next-post").exists() and not (out / "en/2026/09/next-post").exists()
    for rel in ("index.html", "feed.xml", "sitemap.xml", "en/index.html", "2026/09/test-post/index.html"):
        assert "next-post" not in (out / rel).read_text(encoding="utf-8"), rel
    assert 'class="thread"' not in (out / "2026/09/test-post/index.html").read_text(encoding="utf-8")
    contract = build.contract_lines(build.contract_pages(posts))
    assert "/2026/09/next-post/" in contract and "/en/2026/09/next-post/" in contract

    monkeypatch.setattr(build, "current_time", lambda: datetime(2026, 9, 19, 7, 5, tzinfo=build.TZ))
    targets, _, _ = build.build(posts, tmp_path / "out", ["clearnet"])
    out = targets["clearnet"].out
    assert (out / "2026/09/next-post/index.html").exists()
    assert "next-post" in (out / "feed.xml").read_text(encoding="utf-8")
    earlier = (out / "2026/09/test-post/index.html").read_text(encoding="utf-8")
    assert '<p class="story__followup">後續發展：<a href="/news/2026/09/next-post/">' in earlier
    assert 'class="thread"' in earlier


def test_time_of_day_orders_posts_on_the_same_day(tmp_path):
    posts = tmp_path / "posts"
    posts.mkdir()
    write_post(posts, GOOD.replace("date: 2026-09-18", "date: 2026-09-18T09:00:00+08:00"))
    write_post(posts, GOOD.replace("date: 2026-09-18", "date: 2026-09-18T15:00:00+08:00").replace("slug: test-post", "slug: another-post"),
               "2026-09-18-another-post.md")
    assert [p.slug for p in build.load_posts(posts, AUTHORS)] == ["another-post", "test-post"]


# ---------------------------------------------------------------- 原文的網站圖示

FAVICON = "eff.org-512902b2.png"


def favicon_problems(tmp_path, hosts: dict, files: dict | None = None) -> list[str]:
    """GOOD 的原文在 example.org，hosts 是 favicons/ 登記檔的內容，files 是圖示主機上的檔案。"""
    posts, assets = tmp_path / "posts", tmp_path / "assets"
    write_versions(posts, GOOD)
    for name, options in (files or {}).items():
        make_image(assets / "favicons" / name, **{"size": (64, 64), "fmt": "PNG", **options})
    try:
        build.load_site(posts, AUTHORS, build.AssetStore(assets), hosts)
    except build.BuildError as error:
        return error.problems
    return []


def test_source_slip_shows_favicons(fixture_site):
    targets, _, _ = fixture_site
    for name, src in (("clearnet", f"/news/assets/favicons/{FAVICON}"), ("onion", f"/assets/favicons/{FAVICON}")):
        out = targets[name].out
        page = (out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
        assert f'<img class="source-slip__icon" src="{src}" width="16" height="16" alt=""' in page
        assert (out / "assets/favicons" / FAVICON).exists()
    # 登記成 none 的 example.org 用通用的地球圖示，不是空白
    page = (targets["clearnet"].out / "2026/09/age-verification-roundup/index.html").read_text(encoding="utf-8")
    slip = page[page.index('id="sources"'):]
    assert '<a href="https://example.org/' in slip and '<svg class="icon"' in slip


def test_feed_has_no_favicons(fixture_site):
    targets, _, _ = fixture_site
    for target in targets.values():
        for feed in target.out.rglob("feed.xml"):
            assert "favicons/" not in feed.read_text(encoding="utf-8"), feed


def test_unregistered_host_fails(tmp_path):
    problems = favicon_problems(tmp_path, {"eff.org": {"none": "x"}})
    assert len([p for p in problems if "example.org 沒有登記圖示（favicons/example.org.toml）" in p]) == 1, problems


def test_same_as_and_none_resolve(tmp_path):
    assert favicon_problems(tmp_path, {"example.org": {"same_as": "eff.org"}, "eff.org": {"icon": FAVICON}},
                            {FAVICON: {}}) == []
    assert favicon_problems(tmp_path / "none", {"example.org": {"none": "網站沒有提供"}}) == []


@pytest.mark.parametrize("entry, expected", [
    ({}, "icon、same_as、none 其中一個"),
    ({"icon": FAVICON, "none": "x"}, "icon、same_as、none 其中一個"),
    ({"icon": "eff.png"}, "<主機>-<8 碼雜湊>.png"),
    ({"none": ""}, "none 要寫理由"),
    ({"none": "x", "from": "https://example.org/favicon.ico"}, "from 只跟 icon 一起寫"),
    ({"icon": FAVICON, "size": 64}, "不認得的欄位"),
    ({"same_as": "missing.org"}, "不在登記表裡"),
])
def test_favicon_registry_problems(tmp_path, entry, expected):
    root = tmp_path / "favicons"
    root.mkdir()
    lines = [f'{key} = {value!r}' if isinstance(value, int) else f'{key} = "{value}"' for key, value in entry.items()]
    (root / "example.org.toml").write_text("\n".join(lines) + "\n", encoding="utf-8")
    with pytest.raises(build.BuildError) as error:
        build.load_favicons(root)
    assert any(expected in p for p in error.value.problems), error.value.problems


def test_same_as_cannot_chain(tmp_path):
    root = tmp_path / "favicons"
    root.mkdir()
    for host, line in (("a.org", 'same_as = "b.org"'), ("b.org", 'same_as = "c.org"'), ("c.org", 'none = "x"')):
        (root / f"{host}.toml").write_text(line + "\n", encoding="utf-8")
    with pytest.raises(build.BuildError) as error:
        build.load_favicons(root)
    assert any("本身也是 same_as" in p for p in error.value.problems), error.value.problems


@pytest.mark.parametrize("options, expected", [
    ({"size": (32, 32)}, "64×64 的 PNG"),
    ({"fmt": "WEBP"}, "64×64 的 PNG"),
    ({"noise": True}, "不能超過 8KB"),
])
def test_favicon_file_checks(tmp_path, options, expected):
    problems = favicon_problems(tmp_path, {"example.org": {"icon": FAVICON}}, {FAVICON: options})
    assert any(expected in p for p in problems), problems


def test_favicon_missing_on_assets(tmp_path):
    (tmp_path / "assets").mkdir()
    problems = favicon_problems(tmp_path, {"example.org": {"icon": FAVICON}})
    assert any("找不到圖片" in p for p in problems), problems


@pytest.mark.parametrize("url, host", [
    ("https://www.eff.org/deeplinks/x", "eff.org"),
    ("https://Support.Apple.com/en-us/1", "support.apple.com"),
    ("http://wwwexample.org/", "wwwexample.org"),
])
def test_source_host(url, host):
    assert build.source_host(url) == host


def test_byline_icons_follow_source_line(tmp_path):
    """署名旁的圖示對應出處行列出的網站，最多三個，同一個出處只算一次。都沒填 publisher 時沒有圖示。"""
    def icons_of(sources: str) -> list:
        post = build.load_post(write_post(tmp_path, GOOD.replace(
            "sources:\n  - title: Source\n    url: https://example.org/\n", "sources:\n" + sources)), AUTHORS)
        for source in post.sources:
            source.icon = f"favicons/{source.host}-00000000.png"
        return build.source_icons(post)

    item = "  - title: T\n    url: https://{host}/\n    publisher: {publisher}\n"
    many = "".join(item.format(host=f"s{i}.org", publisher=f"P{i}") for i in range(5))
    assert icons_of(many) == [f"favicons/s{i}.org-00000000.png" for i in range(3)]
    same = item.format(host="a.org", publisher="A") + item.format(host="b.org", publisher="A")
    assert icons_of(same) == ["favicons/a.org-00000000.png"]
    assert icons_of("  - title: T\n    url: https://a.org/\n") == []


def test_byline_icons_on_both_targets(fixture_site):
    targets, _, _ = fixture_site
    for name, src in (("clearnet", f"/news/assets/favicons/{FAVICON}"), ("onion", f"/assets/favicons/{FAVICON}")):
        page = (targets[name].out / "2026/09/zkp-age-verification/index.html").read_text(encoding="utf-8")
        assert f'<a href="#sources"><span class="favicon-stack"><img src="{src}" width="16" height="16" alt=""' in page


def test_front_matter_text_is_extracted_per_language(tmp_path):
    """linter 跳過 front matter，標題、description 與「同一天還有」要抽出來，目錄名稱帶語系才會套對規則。"""
    import importlib.util
    spec = importlib.util.spec_from_file_location("front_matter_text", ROOT / "tools" / "front_matter_text.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main(tmp_path)
    for lang in ("zh-TW", "zh-CN", "en"):
        text = (tmp_path / lang / "front-matter.md").read_text(encoding="utf-8")
        assert " title：" in text and " description：" in text
        assert " also 1：" in text


@pytest.mark.parametrize("replacement, expected", [
    ("", "categories 要寫一個分類"),
    ("categories:\n  - unknown\n", "不在 categories.toml 裡"),
    ("categories:\n  - encryption\n  - tracking\n", "categories 要寫一個分類"),
])
def test_category_rules(tmp_path, replacement, expected):
    """每篇一個分類，只能用 categories.toml 裡的鍵。"""
    text = GOOD.replace("categories:\n  - encryption\n", replacement)
    with pytest.raises(build.BuildError) as error:
        build.load_post(write_post(tmp_path, text), AUTHORS)
    assert any(expected in p for p in error.value.problems)


def test_category_label_and_page(fixture_site):
    """首頁的導讀標題上方有分類標籤，連到分類頁。分類頁只列那個分類的導讀，不放導讀歷史。"""
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    home = (out / "index.html").read_text(encoding="utf-8")
    assert '<a class="cat cat--censorship" href="/news/category/censorship/">審查與存取管制</a>' in home
    page = (out / "category" / "censorship" / "index.html").read_text(encoding="utf-8")
    assert "list-heading--category cat--censorship" in page
    assert "past__label" not in page
    assert not (out / "category" / "encryption").exists()
    en = (out / "en" / "category" / "mobile" / "index.html").read_text(encoding="utf-8")
    assert "Phones &amp; Apps" in en


def test_about_page_lists_every_category(fixture_site):
    """關於頁「報導範圍」照 categories.toml 列出每個分類與說明，有文章的連到分類頁，還沒有的只列名稱。"""
    targets, _, _ = fixture_site
    for target, prefix in ((targets["clearnet"], "/news/"), (targets["onion"], "/")):
        for lang in ("", "zh-cn/", "en/"):
            page = (target.out / lang / "about" / "index.html").read_text(encoding="utf-8")
            assert "%CATEGORIES%" not in page
            section = page[page.index('<dl class="coverage">'):page.index("</dl>", page.index('<dl class="coverage">'))]
            assert section.count("<dt>") == len(build.categories_table())
            assert f'<a class="cat cat--censorship" href="{prefix}{lang}category/censorship/">' in section
            assert '<span class="cat cat--encryption">' in section
    zh = (targets["clearnet"].out / "about" / "index.html").read_text(encoding="utf-8")
    assert build.categories_table()["encryption"]["description"]["zh-TW"] in zh


def test_related_posts_pick_the_nearest_in_the_same_category():
    """同分類的其他導讀：取發布時間最接近的三篇，跳過前後篇與同一事件已經列過的，由新到舊排。"""
    from types import SimpleNamespace
    from datetime import datetime as dt

    def post(day, cat="surveillance"):
        return SimpleNamespace(rel=f"2026/10/p{day}/", categories=[cat], created=dt(2026, 10, day, tzinfo=build.TZ))

    posts = sorted([post(d) for d in (1, 3, 5, 6, 7, 9, 20)] + [post(8, "mobile")],
                   key=lambda p: p.created, reverse=True)
    index = next(i for i, p in enumerate(posts) if p.rel == "2026/10/p6/")
    related = build.related_posts(posts, index, skip={"2026/10/p7/"})
    assert [p.rel for p in related] == ["2026/10/p9/", "2026/10/p5/", "2026/10/p3/"]


def test_card_url_only_when_registry_matches(tmp_path):
    """預覽卡片的檔名跟著內容變，登記表裡的檔名跟目前的內容對得上才引用，內容改過就退回全站的預覽圖。"""
    post = build.load_post(write_post(tmp_path, GOOD), AUTHORS)
    key, rel, data = build.post_card(post)
    assert key == "2026-09-18-test-post"
    assert rel.startswith("og/2026/09/test-post-zh-tw-") and rel.endswith(".png")
    assert data["label"] == "加密與通訊" and data["title"] == "測試文章"
    assert build.card_url(build.post_card(post), post.lang, {key: {"zh-TW": rel}}) == build.ASSETS_PREFIX + rel
    assert build.card_url(build.post_card(post), post.lang, {}) is None
    post.title = "改過的標題"
    assert build.post_card(post)[1] != rel
    assert build.card_url(build.post_card(post), post.lang, {key: {"zh-TW": rel}}) is None


def test_section_cards(tmp_path):
    """分類頁與導讀歷史首頁有自己的卡片，名稱當標題。"""
    zh, _, en = build.LANGS
    key, rel, data = build.section_card("finance", en)
    assert key == "category/finance" and rel.startswith("og/category/finance-en-")
    assert (data["theme"], data["title"], data["kind"]) == ("finance", build.categories_table()["finance"]["en"], "category")
    assert build.section_card("history", zh)[2]["title"] == "導讀歷史"


def test_category_page_uses_its_card(tmp_path, monkeypatch):
    card = build.section_card("censorship", build.DEFAULT_LANG)
    monkeypatch.setattr(build, "load_cards", lambda: {card[0]: {"zh-TW": card[1]}})
    targets, _, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet", "onion"])
    page = lambda name: (targets[name].out / "category/censorship/index.html").read_text(encoding="utf-8")
    assert f'property="og:image" content="{build.ASSETS_PREFIX}{card[1]}"' in page("clearnet")
    assert "assets.anoni.net/news/og/" not in page("onion")


def test_every_category_has_a_pattern():
    """模板裡每個分類都有自己的底色與圖案，沒有的會退回通用圖案。"""
    template = build.CARD_TEMPLATE.read_text(encoding="utf-8")
    themes = template[template.index("const THEMES"):template.index("const NS")]
    for key in [*build.categories_table(), "history"]:
        assert re.search(rf'(?<![\w-])"?{re.escape(key)}"?: \["#', themes), key


def test_onion_never_points_og_image_at_the_card_host(fixture_site):
    """卡片只放在圖片主機上，onion 產物的 og:image 維持站內的全站預覽圖。"""
    targets, _, _ = fixture_site
    page = (targets["onion"].out / "2026" / "09" / "zkp-age-verification" / "index.html").read_text(encoding="utf-8")
    assert "assets.anoni.net/news/og/" not in page


def test_structured_data_has_section_breadcrumb_and_logo(fixture_site):
    """文章頁的 JSON-LD 帶分類、發布者的 logo 與麵包屑，分類頁有說明與麵包屑。"""
    import json as jsonlib
    targets, _, _ = fixture_site
    out = targets["clearnet"].out
    page = (out / "2026" / "09" / "zkp-age-verification" / "index.html").read_text(encoding="utf-8")
    blocks = [jsonlib.loads(b) for b in re.findall(r'<script type="application/ld\+json">\n(.*?)\n</script>', page, re.S)]
    article, crumbs = blocks
    assert article["articleSection"] == "審查與存取管制"
    assert article["publisher"]["logo"]["url"] == "https://anoni.net/news/logo-512.png"
    assert [item["name"] for item in crumbs["itemListElement"]] == ["新聞導讀", "審查與存取管制", article["headline"]]
    assert crumbs["itemListElement"][1]["item"] == "https://anoni.net/news/category/censorship/"
    assert "item" not in crumbs["itemListElement"][-1]
    category = (out / "category" / "censorship" / "index.html").read_text(encoding="utf-8")
    assert '<p class="list-intro">' in category and '"@type": "BreadcrumbList"' in category
    assert (out / "logo-512.png").exists()


# ---------------------------------------------------------------- 預覽卡片的登記檔

def test_cards_one_file_per_page(tmp_path):
    """og_cards/ 底下一頁一個檔案，導讀歷史放在 history/ 子目錄，讀回來的鍵跟以前的登記表相同。"""
    entry = {"en": "og/2026/09/a-en-00000000.png", "zh-CN": "og/2026/09/a-zh-cn-00000000.png",
             "zh-TW": "og/2026/09/a-zh-tw-00000000.png"}
    for key in ("2026-09-18-test-post", "history/11-25"):
        path = build.card_file(key, tmp_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(build.dump_card(entry), encoding="utf-8")
    assert (tmp_path / "history" / "11-25.toml").exists()
    assert build.load_cards(tmp_path) == {"2026-09-18-test-post": entry, "history/11-25": entry}
    assert build.load_cards(tmp_path / "missing") == {}


def test_break_after_punct_marks_line_breaks():
    """首頁標語在標點後插入 <wbr>，句尾的標點後面不插，其他字元照常跳脫。
    2026-12 iPhone 的 Safari 在 keep-all 之下整句不換行，換行點改由建置標出"""
    out = str(build.break_after_punct("從科技與開源的角度，導讀國際隱私、匿名網路與審查新聞。"))
    assert out == "從科技與開源的角度，<wbr>導讀國際隱私、<wbr>匿名網路與審查新聞。"
    assert str(build.break_after_punct("A <b>，B")) == "A &lt;b&gt;，<wbr>B"
    assert "<wbr>" not in str(build.break_after_punct("Privacy, anonymity and censorship news."))


def test_front_page_masthead_lists_topics(fixture_site):
    """首頁刊頭列出有分類頁的分類，用短名稱。頁首不重複寫產品名，其他頁照舊。"""
    targets, _, _ = fixture_site
    table = build.categories_table()
    for name, target in targets.items():
        for code, base in (("zh-TW", ""), ("zh-CN", "zh-cn/"), ("en", "en/")):
            page = (target.out / base / "index.html").read_text(encoding="utf-8")
            nav = re.search(r'<nav class="topics".*?</nav>', page, re.S).group(0)
            links = re.findall(r'<a class="cat--[a-z-]+" href="[^"]*category/([a-z-]+)/"[^>]*>(.*?)</a>', nav)
            live = [key for key in table if (target.out / base / "category" / key).is_dir()]
            assert links == [(key, table[key]["short"][code]) for key in live] and links
            assert ('data-anoni-event="home-topic-click"' in nav) == (name == "clearnet")
            assert "site-header__product" not in page and page.count("<h1") == 1
            assert f'alt="{build.strings()[code]["site_name"]}"' in page
    other = (targets["clearnet"].out / "about/index.html").read_text(encoding="utf-8")
    assert "site-header__product" in other and 'class="topics"' not in other


def test_masthead_topic_colours_match_dark_mode():
    """刊頭的分類色塊跟深色模式的標籤同色，每個分類都有，對墨色底的對比至少 3:1（非文字元件的標準）。"""
    css = (ROOT / "static" / "css" / "news.css").read_text(encoding="utf-8")
    dark = dict(re.findall(r"^    \.cat--([a-z-]+) \{ --cat: (#\w+); \}", css, re.M))
    masthead = dict(re.findall(r"^\.topics \.cat--([a-z-]+) \{ --cat: (#\w+); \}", css, re.M))
    assert masthead == dark and set(masthead) == set(build.categories_table())
    assert all(build.contrast(colour, "#003e57") >= 3 for colour in masthead.values())


def test_category_short_names_are_required(tmp_path):
    path = tmp_path / "categories.toml"
    path.write_text(re.sub(r'\[press\.short\]\n.*\n.*\n.*\n', "", build.CATEGORIES_PATH.read_text(encoding="utf-8")),
                    encoding="utf-8")
    with pytest.raises(build.BuildError) as error:
        build.load_categories(path)
    assert any("[press.short]" in p for p in error.value.problems)


def test_front_page_tagline_has_break_points(fixture_site):
    targets, _, _ = fixture_site
    page = (targets["clearnet"].out / "index.html").read_text(encoding="utf-8")
    tagline = re.search(r'<p class="masthead__tagline">(.*?)</p>', page).group(1)
    assert "，<wbr>" in tagline
