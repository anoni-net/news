"""圖解的構圖檔與稿件文字。規則見 SPEC.md「圖解」。"""

from __future__ import annotations

import re
import shutil
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402
import figures  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
AUTHORS = build.load_authors(FIXTURES / "authors.yml")
NAME = "2026-09-18-layout-stress-test"
ART = '<figure kind="flow" height="120"><node icon="web" x="60" y="50" label="site"/></figure>'


def load(tmp_path: Path, xml: str) -> figures.Figure:
    path = tmp_path / "a.xml"
    path.write_text(xml, encoding="utf-8")
    return figures.Figure(path, build.icon_path)


def test_svg_uses_only_classes_and_text(tmp_path):
    figure = load(tmp_path, ART)
    assert figure.problems == [] and figure.labels == ["site"]
    svg = figure.svg({"site": "<b>網站&你</b>"})
    assert 'aria-hidden="true"' in svg and "&lt;b&gt;網站&amp;你&lt;/b&gt;" in svg
    assert not re.search(r"style=|fill=|href|<script|on\w+=", svg)


@pytest.mark.parametrize("xml, expected", [
    ("<svg><script>alert(1)</script></svg>", "最外層"),
    (ART.replace("<node", "<script>alert(1)</script><node"), "不認得的元素"),
    (ART.replace('x="60"', 'x="60" onload="a()"'), "不認得的屬性"),
    (ART.replace('x="60"', 'x="60" style="fill:red"'), "不認得的屬性"),
    (ART.replace('icon="web"', 'icon="../../site"'), "不符合格式"),
    (ART.replace('icon="web"', 'icon="no-such-icon"'), "沒有 no-such-icon.svg"),
    (ART.replace('x="60"', 'x="url(#a)"'), "不符合格式"),
    (ART.replace('label="site"', 'label="site" tone="red"'), "不符合格式"),
    (ART.replace("<node", '<line d="M0 0L url"/><node'), "不符合格式"),
    (ART.replace("<node", '<line d="m1 1l2 2"/><node'), "不符合格式"),
    (ART.replace(' y="50"', ""), "缺少"),
    (ART.replace('height="120"', 'height="900"'), "height"),
    (ART.replace('"flow"', '"timeline"'), "timeline 要有一個 axis"),
    ('<!DOCTYPE figure [<!ENTITY a "b">]>' + ART, "DOCTYPE"),
    ("<figure", "XML 無法解析"),
])
def test_bad_compositions_are_rejected(tmp_path, xml, expected):
    problems = load(tmp_path, xml).problems
    assert any(expected in problem for problem in problems), problems


def test_timeline_positions_follow_the_axis(tmp_path):
    figure = load(tmp_path, '<figure kind="timeline" height="100"><bar x1="@2020.5" x2="@2025" y="50"/>'
                            '<axis x="20" y="50" w="300" from="2020" to="2030"/></figure>')
    assert figure.problems == []
    svg = figure.svg({})
    assert 'd="M35 50H170"' in svg
    # 檔案裡先寫 bar，畫的順序照檔案
    assert svg.index("d-bar") < svg.index("d-line")


def test_arrow_points_along_the_line(tmp_path):
    figure = load(tmp_path, '<figure kind="flow" height="100"><line d="M10 20H50" arrow="both"/></figure>')
    svg = figure.svg({})
    assert "translate(59 20) rotate(0)" in svg and "translate(1 20) rotate(180)" in svg


def test_long_english_label_wraps_and_chinese_does_not():
    assert figures.wrap_label("Consider new SIM", 10) == ["Consider", "new SIM"]
    assert figures.wrap_label("違規處理個資", 4) == ["違規處理個資"]


BODY = "說明。\n- `site` 網站"


@pytest.mark.parametrize("title, body, expected", [
    ("", BODY, "沒有寫標題"),
    ("標題", "- `site` 網站", "沒有寫說明"),
    ("Brave：移除的識別碼", BODY, "名詞片語"),
    ("識別碼已經移除。", BODY, "名詞片語"),
    ("很長的標題" * 6, BODY, "太長"),
    ("標題", "說明。\n- `site` 超過長度上限的標籤文字", "太長"),
    ("標題", "說明。\n- `site` [網站](https://example.org/)", "只收純文字"),
    ("標題", "說明。\n- site：網站", "標籤要寫成"),
    ("標題", BODY + "\n- `site` 網站", "重複"),
])
def test_text_problems(title, body, expected):
    problems = figures.parse_block(title, body, False, "a.md")[3]
    assert any(expected in problem for problem in problems), problems


@pytest.fixture
def site(tmp_path):
    for name in ("posts", "figures", "assets"):
        shutil.copytree(FIXTURES / name, tmp_path / name)
    return tmp_path


def problems_of(site: Path) -> list[str]:
    with pytest.raises(build.BuildError) as error:
        build.load_site(site / "posts", AUTHORS, build.AssetStore(site / "assets"))
    return error.value.problems


def edit(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    assert old in text
    path.write_text(text.replace(old, new), encoding="utf-8")


@pytest.mark.parametrize("old, new, expected", [
    ("- `you` You\n", "", "缺少標籤 ['you']"),
    ("- `you` You\n", "- `you` You\n- `more` More\n", "['more'] 不在"),
    (":::figure A relayed", ":::diagram A relayed", "不是完整的圖解"),
])
def test_every_language_has_the_same_labels(site, old, new, expected):
    edit(site / "posts" / "en" / f"{NAME}.md", old, new)
    assert any(expected in problem for problem in problems_of(site))


def test_composition_and_post_need_each_other(site):
    source = site / "figures" / f"{NAME}.xml"
    source.rename(site / "figures" / "2026-01-01-nothing.xml")
    problems = problems_of(site)
    assert any("缺少構圖檔" in problem for problem in problems)
    assert any("找不到同檔名的文章" in problem for problem in problems)


def add_figures(site: Path, count: int, between: str = "\n中間的一段內文。\n") -> None:
    """在三個語系的內文後面再加 count 張圖解，構圖檔用同一份。"""
    source = site / "figures" / f"{NAME}.xml"
    for n in range(2, count + 2):
        shutil.copy(source, site / "figures" / f"{NAME}-{n}.xml")
    for path in (site / "posts").rglob(f"{NAME}.md"):
        block = "\n:::figure Figure\nText.\n- `you` You\n- `site` Site\n:::\n"
        path.write_text(path.read_text(encoding="utf-8") + (between + block) * count, encoding="utf-8")


def test_three_figures_use_their_own_compositions(site):
    add_figures(site, 2)
    edit(site / "figures" / f"{NAME}-3.xml", 'height="160"', 'height="200"')
    posts = build.load_site(site / "posts", AUTHORS, build.AssetStore(site / "assets"))
    page = next(p for p in posts if p.slug == "layout-stress-test").html
    assert re.findall(r'class="diagram__art" viewBox="0 0 360 (\d+)"', page) == ["160", "160", "200"]
    assert "中間的一段內文" in page


def test_four_figures_are_too_many(site):
    add_figures(site, 3)
    problems = problems_of(site)
    assert any("有 4 張圖解，一篇最多 3 張" in problem for problem in problems)


def test_figures_need_text_between_them(site):
    add_figures(site, 2, between="")
    assert any("至少要隔一段內文" in problem for problem in problems_of(site))


def test_composition_without_a_block(site):
    shutil.copy(site / "figures" / f"{NAME}.xml", site / "figures" / f"{NAME}-2.xml")
    assert any(f"有構圖檔 figures/{NAME}-2.xml，內文的 :::figure 只有 1 個" in problem for problem in problems_of(site))


def test_briefs_have_no_figures(site):
    for path in (site / "posts").rglob(f"{NAME}.md"):
        edit(path, "  - mobile", "  - brief")
    assert any("不放圖解" in problem for problem in problems_of(site))


def test_page_has_art_and_rss_has_only_text(tmp_path):
    targets, _, _ = build.build(FIXTURES / "posts", tmp_path, ["clearnet"])
    out = targets["clearnet"].out
    page = (out / "2026/09/layout-stress-test/index.html").read_text(encoding="utf-8")
    assert '<figure class="diagram"><figcaption>兩層中繼與直接連線的差別</figcaption><svg class="diagram__art"' in page
    feed = ET.parse(out / "feed.xml")
    text = "".join(item.text for item in feed.iter("{http://purl.org/rss/1.0/modules/content/}encoded"))
    assert "<figcaption>兩層中繼與直接連線的差別</figcaption><p class=\"diagram__alt\">上方的連線" in text
    assert "<svg" not in text


# 線從 60 到 160，兩端各有一個半徑 25 的圖示，箭頭畫在 160 之外
LINE = ('<figure kind="flow" height="120"><line d="M60 50H160" arrow="end"/>'
        '<node icon="web" x="35" y="50"/><node icon="web" x="194" y="50"/>{}</figure>')


@pytest.mark.parametrize("marks, expected", [
    ('<badge icon="check-bold" x="110" y="50"/>', None),
    ('<badge icon="check-bold" x="112" y="50"/>', None),
    ('<badge icon="check-bold" x="72" y="50"/>', "兩側的線剩 3 與 79，至少要 8"),
    ('<badge icon="check-bold" x="90" y="50"/>', "沒有置中，移到 110"),
    # 範圍框的邊線擋住一段，置中要看剩下的那一段
    ('<box x="100" y="20" w="200" h="60"/><dot x="80" y="50"/>', None),
    ('<box x="100" y="20" w="200" h="60"/><dot x="110" y="50" hollow="yes"/>', "至少要 8"),
    # 同一段線上有兩個小圖示時不必置中，彼此也要留空間
    ('<dot x="80" y="50"/><dot x="130" y="50"/>', None),
    ('<dot x="80" y="50"/><dot x="98" y="50"/>', "至少要 8"),
    # 不在線上、疊在圖示角落，或剛好在端點的都不算
    ('<badge icon="check-bold" x="52" y="33"/>', None),
    ('<dot x="160" y="50"/>', None),
])
def test_marks_on_a_line_are_centred(tmp_path, marks, expected):
    problems = load(tmp_path, LINE.format(marks)).problems
    assert (problems == []) if expected is None else any(expected in problem for problem in problems), problems


def test_marks_on_a_vertical_line(tmp_path):
    figure = load(tmp_path, '<figure kind="flow" height="200"><line d="M50 20V120"/><badge icon="close-thick" x="50" y="40"/></figure>')
    assert any("沒有置中，移到 70" in problem for problem in figure.problems), figure.problems
