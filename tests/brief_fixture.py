"""測試用的每週短訊，三個語系各一份。放在程式裡，不加進 fixtures/posts，其他測試的篇數與順序不受影響。"""

from pathlib import Path

BRIEF = """\
---
title: {title}
description: 兩則新聞的題目清單。
date: 2026-09-19
slug: weekly-brief-2026-w38
sources:
  - title: Source
    url: https://example.org/
authors:
  - anoni-net
categories:
  - brief
---

這一期收 2 則。

## 第一則 A&B {{#first}}

第一則的內容。

## 第二則 {{#second}}

第二則的內容。
"""


def add_brief(posts: Path) -> str:
    """寫進 posts 底下的三個語系，回傳正體中文版在網站裡的路徑。"""
    for folder in ("", "zh-CN", "en"):
        path = posts / folder / "2026-09-19-weekly-brief-2026-w38.md"
        path.write_text(BRIEF.format(title="每週短訊 2026 第 38 週"), encoding="utf-8")
    return "2026/09/weekly-brief-2026-w38/"
