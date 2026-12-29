---
title: Google 搜索避开 AI 概览的几种做法
description: 到 12 月 19 日，Google 的帮助页仍写搜索结果上方的 AI 概览无法关闭。想只看链接的人可以在搜索后选“网页”过滤条件、把带 udm=14 参数的网址设成默认搜索引擎，或安装 EFF 开源的扩展程序 Just the Links，各自的门槛与保护不到的地方不同。
date: 2026-12-21T00:00:00+08:00
slug: google-ai-overviews
categories: [tracking]
sources:
  - title: "Just the Links: Giving You Control Over AI Overviews"
    url: https://www.eff.org/deeplinks/2026/12/just-links-giving-you-control-over-ai-overviews
    publisher: EFF
    date: 2026-12-14
  - title: Google 搜尋提供 AI 摘要，查資料更快更輕鬆
    url: https://support.google.com/websearch/answer/14901683?hl=zh-Hant
    publisher: Google
  - title: EFF Launches Tool to Help People Take Control of AI
    url: https://www.eff.org/press/releases/eff-launches-tool-help-people-take-control-ai
    publisher: EFF
    date: 2026-12-14
  - title: Just the Links – EFF's AI Overview Blocker
    url: https://eff.org/jtl
    publisher: EFF
  - title: Just the Links — EFF's AI Overview Blocker
    url: https://github.com/EFForg/just-the-links
    publisher: GitHub
  - title: Providing schools and parents controls for AI products
    url: https://blog.google/products-and-platforms/products/education/ai-products-controls/
    publisher: Google
    date: 2026-12-16
  - title: FTC Will Require Google to Pay Record $1 Billion to Settle Charges it Violated Children’s Privacy Law by Turning its Gemini Service on by Default for Children
    url: https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law
    publisher: Federal Trade Commission
  - title: Google, Don’t Stop with Schools. Give Everyone a Choice Over AI in Search.
    url: https://www.eff.org/deeplinks/2026/12/google-dont-stop-schools-give-everyone-choice-over-ai-search
    publisher: EFF
    date: 2026-12-17
  - title: Get AI-powered responses with AI Mode in Google Search
    url: https://support.google.com/websearch/answer/16011537?hl=en
    publisher: Google
  - title: EFF drops an AI summary blocking extension
    url: https://freedom.press/digisec/blog/eff-drops-an-ai-summary-blocking-extension/
    publisher: Freedom of the Press Foundation
    date: 2026-12-16
  - title: How to Turn Off Google AI Overview and Set "Web" as Default
    url: https://tenbluelinks.org/
    publisher: tenbluelinks.org
  - title: "&udm=14 | the disenshittification Konami code"
    url: https://udm14.com/
    publisher: Tedium
  - title: About noai.duckduckgo.com
    url: https://duckduckgo.com/duckduckgo-help-pages/ai-features/about-noaiduckduckgocom
    publisher: DuckDuckGo
  - title: Opting Out of DuckDuckGo AI Features
    url: https://duckduckgo.com/duckduckgo-help-pages/ai-features/opting-out-of-ai
    publisher: DuckDuckGo
  - title: Google Limits Search For Logged-Out Users
    url: https://www.privacyguides.org/news/2026/12/18/google-limits-search-for-logged-out-users/
    publisher: Privacy Guides
    date: 2026-12-18
  - title: Google Search Now Forcing Login After 30 Results - Breaking More Tools
    url: https://www.seroundtable.com/google-search-login-30-results-42783.html
    publisher: Search Engine Roundtable
    date: 2026-12-16
  - title: AI 概览更快捷地查找信息
    url: https://support.google.com/websearch/answer/14901683?hl=zh-Hans
    publisher: Google
  - title: www.google.com 在中国大陆的封锁量测
    url: https://en.greatfire.org/https/www.google.com
    publisher: GreatFire
authors:
  - anoni-net
---

在 Google 搜索里提问时，结果最上方常会先出现一段由生成式 AI 整理的回答，叫做 AI 概览（AI Overviews）。到 12 月 19 日，Google 的帮助页仍写 AI 概览无法关闭，提供范围包含台湾与繁体中文。想只看链接的人，帮助页列出的做法是在搜索后选“网页”过滤条件。同一周 EFF（美国的数字权利组织电子前哨基金会）发布开源的浏览器扩展程序 Just the Links，Google 则宣布学校与家长之后可以选择没有 AI 功能的搜索版本。

AI 概览与 AI 模式（AI Mode）是两个功能，前者出现在一般搜索结果的最上方，后者是另一个用对话方式回答问题的标签页。网页过滤条件与 Just the Links 都只去除 AI 概览。

网页过滤条件也可以直接写在网址里，`udm=14` 是加在 Google 搜索网址后面、让 Google 直接显示“网页”过滤结果的参数。把带这个参数的网址设成浏览器的默认搜索引擎，每次搜索就不必再手动切换，查询仍直接发送到 Google。Just the Links 安装后会读取并变更 Google 与 Bing 搜索页面的内容，改写搜索网址让 AI 概览不出现。它支持主要的桌面浏览器、Android 的 Firefox 与 iOS 的 Safari，界面只有英文，EFF 的说明页写扩展程序不收集、也不分享任何数据。

:::figure 避开 AI 概览之后仍在的部分
网页过滤条件、udm=14 与 Just the Links 都只去除 AI 概览。查询仍然发送到 Google，AI 模式的标签页也仍然存在。
- `search` 你的搜索
- `overview` AI 概览
- `removed` 已避开
- `left` 仍然存在
- `query` Google 收到查询
- `mode` AI 模式标签页
:::

中小学的管理员之后可以替校内的账号选择没有 AI 概览、AI 模式与 Lens（用相机或图片搜索的功能）的搜索版本，家长则通过 Family Link（Google 的家长监护工具）替孩子的账号选择。美国联邦贸易委员会（FTC）指控 Google 在没有充分通知家长、也没有取得同意的情况下，替 13 岁以下儿童默认开启 Gemini 聊天机器人与搜索里的聊天功能，Google 以 10 亿美元和解。Google 的博客写这些选项会在接下来几个月推出，和解的命令则要经北加州联邦地方法院批准才生效。

## 导读观点 {#perspective}

AI 概览在 Google 的设置里没有开关，Google 的帮助页写它是搜索的核心功能。网页过滤条件是帮助页列出的做法，其他做法则是换一种方式向 Google 发出搜索，或改用别的搜索引擎。把 `udm=14` 设成默认搜索引擎、安装 Just the Links 这两种做法都依赖 Google 对网址参数的处理，udm14.com 的说明也写 Google 有时会做出破坏既有用法的变更。Just the Links 只移除链接上方的 AI 概览，EFF 的说明页写搜索结果本身仍可能是 AI 生成的内容。

家长与学校的选项来自 FTC 提议的命令，命令只处理 13 岁以下的用户，一般用户不在范围内。EFF 在 12 月 17 日的文章里主张让每个人都能在不登录、不安装扩展程序的情况下选择，也写只导向网页视图还不够，因为计算器与地图预览会一起被移除。Google 在博客写它仍相信设计得当、适合学生的 AI 功能可以对学习带来正面的影响，启用与否则交给学校决定。

改用其他搜索引擎也是一个选项，DuckDuckGo 的帮助页写它的 AI 功能都可以在设置里关闭，另一个网址 `noai.duckduckgo.com` 默认全部关掉。未登录时的 Google 搜索不和账号关联，但仍可能用于训练生成式 AI 模型，DuckDuckGo 的隐私政策则写明不保存搜索记录。两者在搜索记录上的差别，本站在[Google 陆续推出的搜索服务记录 AI 训练复选框](https://anoni.net/news/zh-cn/2026/12/google-search-history/){target="_blank"}写过。

在 Google 搜索上用这几种做法，查询仍然发送到 Google，AI 模式的标签页也仍然存在。`udm=14` 与 Just the Links 这类改写网址的做法，还可能因 Google 调整搜索而失效。依 Privacy Guides 等网站的记录，不登录的人从 12 月 16 日起在桌面版翻到第 4 页以后会被要求登录，Google 没有公开说明原因。偶尔想看链接的人，搜索后点“网页”过滤条件即可，不必安装任何东西。

Google 帮助页列出的 AI 概览与 AI 模式提供地区，语言清单有中文（简体），国家与地区清单没有中国。语言清单里的简体中文不能用来推断中国境内可以使用。GreatFire 最后一次测试（2026 年 11 月 20 日）的结果是 `https://www.google.com` 在中国大陆境内 100% 被封锁，这项测试只看网址能否连线。在海外使用简体中文界面的读者，同样可以照简体版帮助页选“网页”过滤条件。

每次都想避开 AI 概览的人，可以照 tenbluelinks.org 等页面列出的步骤把 `udm=14` 设成默认搜索引擎。另一个选择是安装 Just the Links，依 EFF 的说明，它只改写搜索网址、不改动搜索的其他部分。代价是浏览器多了一个能读取并变更搜索页面的扩展程序。
