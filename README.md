<a id="zh-tw"></a>

# anoni.net 新聞導讀

**正體中文** | [English](#en)

`anoni.net/news` 的文章與網站原始碼。整理國際上隱私、匿名網路與網路審查的新聞，一則寫成一篇導讀。我們從科技與開源生態的角度讀新聞，介紹背後有哪些專案與技術，可以成為保護隱私的解決方案，或讓需要它們的人把工作做得更有效率。每篇附原文連結、來源與日期、用自己的話寫的摘要，以及導讀觀點，篇幅控制在幾分鐘讀得完。

由[匿名網路社群 anoni.net](https://anoni.net/) 維護，是 anoni.net 底下的產品之一。

## 選題

主軸是隱私、匿名網路與網路審查。在這個範圍裡，優先選能帶出具體專案或技術的新聞，例如開源工具的新發布或重大功能、附上方法與程式碼的研究、開放資料集與 API、數位安全的工具與流程。其次是會讓既有做法需要調整的變化，例如常用工具改變使用方式、加密與匿名工具面臨的政策變動、新的監控手法與檢測方式。

金融隱私與新聞自由這兩類的新聞，科技不一定是主角，例如帳戶被凍結、記者被要求交出消息來源。這類新聞要跟隱私、匿名或審查有關才選，例如誰能調取交易紀錄、誰能取得記者的裝置與通訊。

跟隱私、匿名與審查無關的科技新聞、版本公告、沒有技術面可談的政策聲明與閉源產品的行銷文不選。主要用途是追查特定個人的工具也不選，導讀容易成為濫用的操作說明。

工具類的文章寫稿前先看過專案頁面，確認授權、最近一次發布的時間、使用門檻與介面語言。最近一年沒有發布的專案不選，除非文章本身就在說明它停止維護。導讀寫工具能做什麼、誰在維護、如何取得，不寫哪個地區、哪個族群的人在用它。

## 導讀歷史

導讀的支線專欄，每天一則，回看隱私、匿名網路與網路審查在同一天發生過的事。每年到了同一天加一則新的快照，舊的保留原樣，查證以寫稿當下查得到的資料為準。格式見 [`SPEC.md`](./SPEC.md) 的「導讀歷史」，寫法見 [`guides/history.md`](./guides/history.md)。

## 專欄

導讀寫社群對一則新聞的看法，專欄是作者署名的評論文章，從一個主題整理好幾則新聞，觀點屬於作者，不代表社群的立場。歡迎投稿，署名可以是本名或固定的筆名，題目與投稿的管道見網站上的[投稿專欄](https://anoni.net/news/contribute/)。格式見 [`SPEC.md`](./SPEC.md) 的「專欄」，寫法見 [`guides/column.md`](./guides/column.md)。

## 語系

每篇都有正體中文、簡體中文與英文三個版本，同時發布。三個版本的事實相同，導讀觀點依各自的讀者重寫，英文版多寫同一件事在亞洲各地的情況。

## 跟其他網站的分工

| 內容 | 放在哪裡 |
|---|---|
| 新聞導讀（摘要與評註） | 本 repo |
| 外部長篇報告與指引的全文翻譯 | 社群首頁的[報告與指引中譯](https://anoni.net/library/) |
| 寫給技術讀者的文章 | 社群首頁的[技術文章](https://anoni.net/articles/) |
| 軟體更新日誌 | 文件站的[更新日誌](https://anoni.net/docs/changelog/) |
| 社群公告與活動 | 社群首頁的[動態](https://anoni.net/updates/)與[活動](https://anoni.net/events/) |

導讀只寫摘要與評註，不整篇翻譯。原文的著作權屬於原作者，每一則都附上原文連結。

## 狀態

網站在 2026-09-26 上線，由本 repo 的 `build.py` 產生，不採用現成的靜態網站產生器，理由、內容格式、網址規則與第一版不做的功能寫在 [`SPEC.md`](./SPEC.md)。開發指令與寫稿步驟在 [`AGENTS.md`](./AGENTS.md)，寫作指南在 [`guides/`](./guides/)。想加入維護的夥伴先讀 [`guides/maintenance.md`](./guides/maintenance.md)。

## 寫作規則

照社群首頁的[寫作風格規範](https://anoni.net/join/writing-style/)，本 repo 不另外寫一份。給 AI 協作工具的說明在 [`AGENTS.md`](./AGENTS.md)。

## 授權

文章內容以 [CC-BY 4.0](./LICENSE) 授權。之後加入的程式碼另外標示授權。

---

<a id="en"></a>

# anoni.net News

[正體中文](#zh-tw) | **English**

Articles and site source for `anoni.net/news`. We gather international news on privacy, anonymity networks and internet censorship and write each item up as a short briefing. We read the news from a technology and open-source angle, introducing the projects and tools behind it that can protect privacy or help the people who need them work more effectively. Each briefing links to the original, gives its source and date, summarises it in our own words and adds our perspective, and takes a few minutes to read.

It is maintained by [anoni.net](https://anoni.net/), a community based in Taiwan, as one of the projects under anoni.net.

## Story selection

The focus is privacy, anonymity networks and internet censorship. Within that scope we prefer news that leads to a concrete project or technology: a new release or major feature of an open-source tool, research published with its methods and code, open datasets and APIs, and digital security tools and practices. Next come changes that mean existing practice has to adapt, such as a widely used tool changing how it works, policy shifts affecting encryption and anonymity tools, and new surveillance techniques and ways to detect them.

In financial privacy and press freedom stories, technology is not always at the centre, as when an account is frozen or a journalist is ordered to reveal a source. We pick these when they bear on privacy, anonymity or censorship, such as who can obtain transaction records, or who can get at a journalist's devices and communications.

We skip technology news unrelated to privacy, anonymity or censorship, release announcements, policy statements with no technical side to discuss, and marketing for closed-source products. We also skip tools whose main use is tracking down particular individuals, since a briefing on one could easily serve as a how-to for abuse.

Before writing about a tool we read its project page and check its license, the date of its latest release, how hard it is to use and which languages its interface supports. A project with no release in the past year is left out, unless the article is about it being unmaintained. A briefing covers what a tool does, who maintains it and how to get it, and never which region or group of people uses it.

## On this day

A side column of the briefings, one entry a day, looking back at what happened on the same date in privacy, anonymity networks and internet censorship. Each year a new snapshot is added on the same date and the older ones stay as they were, fact-checked against what could be verified when they were written. The format is under "導讀歷史" in [`SPEC.md`](./SPEC.md) and the writing guide is [`guides/history.md`](./guides/history.md) (both in Chinese).

## Columns

Briefings give the community's view of a single story. Columns are signed opinion pieces that draw several stories together around one theme, and the views are the author's own, not the community's. Submissions are welcome, signed with a real name or a consistent pen name; see [Write a column](https://anoni.net/news/en/contribute/) on the site for topics and how to submit. The format is under "專欄" in [`SPEC.md`](./SPEC.md) and the writing guide is [`guides/column.md`](./guides/column.md) (both in Chinese).

## Languages

Every briefing is published in Traditional Chinese, Simplified Chinese and English at the same time. The facts are the same in all three, and the perspective is rewritten for each audience, with the English version adding how the same story plays out across Asia.

## Division of work with the other sites

| Content | Where it goes |
|---|---|
| News briefings (summaries and commentary) | This repository |
| Full translations of long outside reports and guidance | [Translated Reports and Guidance](https://anoni.net/en/library/) on the community site |
| Articles for technical readers | [Articles](https://anoni.net/en/articles/) on the community site |
| Software changelogs | [Changelogs](https://anoni.net/docs/en/changelog/) on the docs site |
| Community announcements and events | [Updates](https://anoni.net/en/updates/) and [events](https://anoni.net/en/events/) on the community site |

Briefings contain summaries and commentary only, never full translations. Copyright in the original belongs to its author, and every briefing links to it.

## Status

The site went live on 26 September 2026. It is generated by `build.py` in this repository rather than an off-the-shelf static site generator. The reasons, content format, URL rules and the features left out of the first version are in [`SPEC.md`](./SPEC.md). Development commands and the steps for writing a briefing are in [`AGENTS.md`](./AGENTS.md), and the writing guides are in [`guides/`](./guides/). If you would like to help maintain the site, start with [`guides/maintenance.md`](./guides/maintenance.md). These files are in Chinese.

## Writing style

We follow the community's [writing style guide](https://anoni.net/en/join/writing-style/) rather than keeping a separate copy here. Notes for AI coding assistants are in [`AGENTS.md`](./AGENTS.md).

## License

Articles are licensed under [CC-BY 4.0](./LICENSE). Code added later will carry its own license notice.
