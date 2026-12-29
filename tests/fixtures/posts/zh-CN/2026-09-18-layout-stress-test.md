---
title: 版面压力测试：超长的英文原文标题、长网址、表格与程序代码区块都放在同一篇里
description: 测试用的文章，刻意放进最容易撑破手机版面的内容。
date:
  created: 2026-09-18
  updated: 2026-09-20
slug: layout-stress-test
sources:
  - title: "Collateral Damage of IP-Based Blocking During Football Streaming: A Measurement Study Across Nine Point Two Million Domains"
    url: https://example.org/research/2026/very/long/path/that/keeps/going/without/any/natural/break/point/collateral-damage-of-ip-based-blocking.html?utm_source=none&ref=aVeryLongQueryStringValueWithoutSpaces
    publisher: Example Research Institute
  - title: Second source without date
    url: https://example.org/second
authors:
  - night-owl
  - named-example
categories:
  - mobile
---

原始網址直接貼在內文裡：https://example.org/research/2026/very/long/path/that/keeps/going/without/any/natural/break/point.html

也有寫成連結的長網址：[example.org/research/2026/very/long/path/that/keeps/going/without/any/natural/break/point.html](https://example.org/research/2026/very/long/path/that/keeps/going/without/any/natural/break/point.html)

![對角線穿過方框的示意圖](https://assets.anoni.net/news/2026/09/layout-stress-test/figure-1.webp "圖：anoni.net 社群，CC-BY 4.0。測試用的圖，比手機螢幕寬很多")

## 量測結果 {#results}

| 國家 | 測點數 | 受影響的網域 | 比例 | 備註 |
|---|---|---|---|---|
| Spain | 1,234 | 554,500 | 5.8% | Measured with TCP and TLS handshakes against a control vantage point |
| Germany | 987 | 0 | 0% | Control |

兩欄的整理表在手機上換行，不橫向捲動：

| 機型 | 到 9 月 18 日的狀況 |
|---|---|
| Example MT6000、MT3000、MT300N-V2 | 已有修補版，研究者重測後認為只修了一部分，另有改用開源驅動的韌體 |
| averyveryverylongidentifier_without_any_break_opportunity | 還沒有修補版 |

:::figure 两层中继与直接连接的差别
上方的连接经过两层中继，网站收到临时 IP。下方的连接直接到网站。
- `you` 你
- `site` 网站的标签文字
:::

## 重現方式 {#reproduce}

```bash
ooniprobe run websites --input-file ./a-very-long-file-name-for-testing-overflow-behaviour-on-small-screens.txt --no-collector
```

### 更小一層的小標 {#smaller-heading}

延伸閱讀：[什麼是 OONI](https://anoni.net/docs/tools/what-is-ooni/)、[OONI 網站檢測清單](https://anoni.net/docs/taiwan/ooni-checklist/)
