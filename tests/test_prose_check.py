import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import prose_check  # noqa: E402

FRONT = "---\ntitle: 標題\ndescription: 甲，乙，丙，丁。\n---\n\n"


def write(tmp_path: Path, rel: str, body: str, front: str = FRONT) -> Path:
    path = tmp_path / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(front + body, encoding="utf-8")
    return path


def body_items(path: Path) -> list[str]:
    return [item for item in prose_check.check(path) if "front matter" not in item]


def test_long_zh_sentence_and_description(tmp_path):
    path = write(tmp_path, "posts/zh-CN/a.md", "一，二，三，四。短句。\n")
    found = prose_check.check(path)
    assert any("front matter：4 個逗號分句" in item for item in found)
    assert f"{path}:6：4 個逗號分句：一，二，三，四。" in found


def test_quotes_links_and_code_do_not_count_or_split(tmp_path):
    body = (
        "設定成「甲，乙。丙，丁」之後（例如，這樣），依[標題，副標，第三](https://example.com)的說明，"
        "`a，b，c` 的值變了。原文寫「甲。」乙。三。四。\n"
    )
    assert body_items(write(tmp_path, "posts/a.md", body)) == []


def test_paragraph_length_limits(tmp_path):
    body = "一。二。三。四。五。\n\n## 小標題\n\n一。二。\n"
    path = write(tmp_path, "posts/a.md", body)
    assert body_items(path) == [f"{path}:6：這一段有 5 句，超過 4 句"]
    assert body_items(write(tmp_path, "history/a.md", body)) == []


def test_fences_lists_and_admonitions_are_skipped(tmp_path):
    body = (
        "~~~\n一，二，三，四。\n~~~\n\n```\n一，二，三，四。\n```\n\n"
        "- 一，二，三，四。\n1. 一，二，三，四。\n!!! tip\n    一，二，三，四。\n"
    )
    assert body_items(write(tmp_path, "posts/a.md", body)) == []


def test_history_snapshot_texts_are_checked(tmp_path):
    front = (
        "---\nsnapshots:\n  - date: 2020-10-05\n    description: 甲，乙，丙，丁。\n"
        "    also:\n      - text: 一，二，三，四。\n---\n\n"
    )
    found = prose_check.check(write(tmp_path, "history/10-05.md", "短句。\n", front))
    assert len([item for item in found if "front matter" in item]) == 2


def test_english_checks_paragraph_length_only(tmp_path):
    body = "One, two, three, four, five. The U.S. Senate passed it. Three. Four.\n\nOne. Two. Three. Four. Five.\n"
    path = write(tmp_path, "posts/en/a.md", body)
    assert body_items(path) == [f"{path}:8：這一段有 5 句，超過 4 句"]


def test_file_without_front_matter_and_missing_file(tmp_path, capsys):
    path = write(tmp_path, "posts/a.md", "一，二，三，四。\n", front="")
    assert prose_check.check(path) == [f"{path}:1：4 個逗號分句：一，二，三，四。"]
    assert prose_check.main([str(tmp_path / "nope.md")]) == 2
    assert "找不到檔案" in capsys.readouterr().out


def test_english_quotes_lowercase_and_abbreviations(tmp_path):
    body = 'He said "stop." Then he left. iOS 27 ships soon. Sen. Smith of Washington, D.C. agreed. Inc. filings. Five.\n'
    path = write(tmp_path, "posts/en/a.md", body)
    # 6 句：引號後、小寫開頭都會切，Sen.、D.C.、Inc. 不切
    assert body_items(path) == [f"{path}:6：這一段有 6 句，超過 4 句"]


def test_main_exit_codes_and_broken_front_matter(tmp_path, capsys):
    assert prose_check.main([]) == 2
    assert "用法" in capsys.readouterr().out
    clean = write(tmp_path, "posts/clean.md", "短句。\n", front="---\ndescription: 短句。\n---\n\n")
    assert prose_check.main([str(clean)]) == 0
    broken = write(tmp_path, "posts/broken.md", "短句。\n", front="---\ndescription: x: y\n---\n\n")
    assert prose_check.main([str(broken)]) == 2
    assert "front matter 無法解析" in capsys.readouterr().out


def test_parent_folders_outside_the_site_are_ignored(tmp_path):
    path = write(tmp_path / "en" / "history", "posts/a.md", "一。二。三。四。五。\n")
    assert body_items(path) == [f"{path}:6：這一段有 5 句，超過 4 句"]


def test_english_abbreviations_before_lowercase_do_not_split(tmp_path):
    body = "Smith et al. found it, etc. and more. See Fig. 3 for approx. 5 percent... maybe. Four. Five.\n"
    path = write(tmp_path, "posts/en/a.md", body)
    assert body_items(path) == []


def test_transcription_counts(tmp_path):
    body = (
        "依甲的公告，一。\n\n依乙的說明，二。\n\n根據丙，三。\n\n"
        "本文查不到丁。本文沒有核對戊。己沒有寫庚（本文的推論）。\n"
    )
    path = write(tmp_path, "posts/a.md", body)
    found = body_items(path)
    assert f"{path}:12：括號標籤 （本文的推論），改在句子裡交代推論的依據" in found
    assert f"{path}：「本文」出現 3 次，一篇以 2 次為限" in found
    assert any("交代資料缺口的句子有 3 句" in item for item in found)
    for line in (6, 8, 10):
        assert f"{path}:{line}：段落用「依」或「根據」開頭，先寫這段的重點，出處放進句子裡" in found


def test_source_lead_skips_yiran(tmp_path):
    path = write(tmp_path, "posts/a.md", "依然可以使用。\n\n依舊沒有修正。\n")
    assert not any("出處" in item for item in body_items(path))


def test_length_only_for_zh_tw_posts(tmp_path):
    body = "\n\n".join("字" * 99 + "。" for _ in range(16)) + "\n"
    assert any("超過 1,500 字" in item for item in body_items(write(tmp_path, "posts/a.md", body)))
    for rel in ("posts/zh-CN/a.md", "posts/2026-11-21-weekly-brief-2026-w47.md", "history/10-05.md"):
        assert not any("超過 1,500 字" in item for item in body_items(write(tmp_path, rel, body)))


def test_long_sentence_counts_parentheses_and_source_parens(tmp_path):
    long = "甲" * 50 + "（" + "乙" * 40 + "）。"
    path = write(tmp_path, "history/11-20.md", long + "\n\n丙寫到丁（依某網站保存的說明頁）。\n")
    found = body_items(path)
    assert any("一句 90 字，超過 80 字" in item for item in found)
    assert any("出處寫在括號裡 （依某網站保存的說明頁）" in item for item in found)
    assert not any("出處寫在括號裡" in item for item in body_items(write(tmp_path, "posts/b.md", "甲（2026 年 11 月 8 日查閱）。\n")))


def test_gap_sentences_in_history_and_front_matter(tmp_path):
    # 2026-12-23 的導讀歷史，description 與內文各一句，舊的規則沒有攔到
    text = "台灣刑事訴訟法的緘默權與扣押條文都沒有寫到手機密碼。"
    front = f"---\nsnapshots:\n  - date: 2026-12-23\n    description: 這一天，船員獲釋。{text}\n---\n\n"
    for rel, body in (("history/12-23.md", text), ("history/zh-CN/12-23.md", "条文都没有写到手机密码。")):
        found = prose_check.check(write(tmp_path, rel, body + "\n", front))
        assert len([item for item in found if "資料缺口" in item]) == 2
    # 導讀的內文維持兩句的額度，description 沒有
    post = write(tmp_path, "posts/a.md", text + "\n", f"---\ndescription: {text}\n---\n\n")
    found = [item for item in prose_check.check(post) if "資料缺口" in item]
    assert len(found) == 1 and "front matter" in found[0]


def test_figure_title_should_be_a_noun_phrase(tmp_path):
    for title in ("WebTransport 會繞過兩層中繼", "四項都符合，才需要考慮換卡", "位置還在照片裡", "卡號就被送走"):
        path = write(tmp_path, "posts/a.md", f":::figure {title}\n說明。\n- `you` 你\n:::\n")
        assert any("像句子" in item for item in prose_check.check(path)), title
    for title in ("5G SA 換卡前的四項確認", "社會福利資料的流向", "被害人通報的四個管道", "Brave 移除後仍在照片裡的資訊"):
        path = write(tmp_path, "posts/a.md", f":::figure {title}\n說明。\n- `you` 你\n:::\n")
        assert not any("像句子" in item for item in prose_check.check(path)), title
