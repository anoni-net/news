---
title: Google 陆续推出的搜索服务记录 AI 训练复选框
description: Google 公告在搜索服务记录加上一个复选框，用户可以保留记录，同时让日后的活动不用于训练生成式 AI 模型。设置在接下来几个月于全球陆续推出。依 12 月 6 日查阅的说明页，已有搜索服务记录设置、还看不到复选框的人，关闭记录后新的活动不会用于训练（提供意见反馈或基于安全目的需要时除外）。新设置只管日后的活动，已选进训练数据集的数据最多保留 4 年。
date: 2026-12-09T00:00:00+08:00
slug: google-search-history
categories: [tracking]
sources:
  - title: Opt out of AI training for Google Search history
    url: https://blog.google/products-and-platforms/products/search/search-services-history-controls/
    publisher: Google
    date: 2026-11-30
  - title: Manage how your Search Services History is used to train Google generative AI models
    url: https://support.google.com/websearch/answer/18989250?hl=en
    publisher: Google
  - title: Find & manage Search Services History
    url: https://support.google.com/websearch/answer/17024959?hl=en
    publisher: Google
  - title: 尋找及管理搜尋服務記錄
    url: https://support.google.com/websearch/answer/17024959?hl=zh-Hant
    publisher: Google
  - title: Privacy Policy – Privacy & Terms – Google
    url: https://policies.google.com/privacy?hl=en
    publisher: Google
    date: 2026-11-30
  - title: Get started with Search Services History & Search Services Personalization
    url: https://support.google.com/websearch/answer/17025248?hl=en
    publisher: Google
  - title: Google to stop blocking search history for users who opt not to share it for AI training
    url: https://therecord.media/google-allows-search-history-users-opt-out-ai-training
    publisher: The Record
    date: 2026-11-30
  - title: "If you use Google, you're training its AI. Here's how to opt out."
    url: https://techcrunch.com/2026/07/06/if-you-use-google-youre-training-its-ai-heres-how-to-opt-out/
    publisher: TechCrunch
    date: 2026-07-06
  - title: DuckDuckGo Privacy Policy
    url: https://duckduckgo.com/privacy
    publisher: DuckDuckGo
  - title: About SearXNG
    url: https://docs.searxng.org/user/about.html
    publisher: SearXNG
  - title: Is https://www.google.com blocked in mainland China?
    url: https://en.greatfire.org/https/www.google.com
    publisher: GreatFire
authors:
  - anoni-net
---

“搜索服务记录”开着时，在 Google 搜索、地图或购物留下的活动可能用于训练 Google 的生成式 AI 模型，想退出只能把记录整个关闭。Google 在 11 月 30 日公告新增一项设置，用户可以保留记录，同时让日后的活动不用于训练。公告写的是接下来几个月在全球陆续推出，没有给各地的日期，英文说明页也注明设置可能还没推出到用户的账号。

搜索服务记录（Search Services History）是 Google 从“网络和应用活动”拆出来的设置，管搜索、地图、购物、航班、酒店、翻译与新闻这七项服务的活动是否存进 Google 账号。记录开着时，用户可以查看过去的搜索，也可以接续之前在 AI Mode（Google 搜索里用对话方式回答问题的 AI 功能）的对话。依说明页，关掉记录之后新的活动不会存进账号，也不会用于训练生成式 AI 模型（提供意见反馈或基于安全目的需要时除外）。依赖过去活动的功能则可能变得不那么贴近个人，或无法使用。

在这次调整之前，用户必须在保留记录与退出训练之间二选一。Google 在 6 月发信通知用户，搜索服务记录与保存的图片、录音等媒体会用于开发与改善包括 AI 模型在内的服务，信的内容出自 TechCrunch 7 月的报道。The Record 的报道写到许多人没有注意到这封主题不含 AI 的信。

新设置放在“我的 Google 活动”的搜索服务记录页，管训练的复选框叫“Allow model training with your Search Services History”（允许用搜索服务记录训练模型）。正体中文的说明页到 12 月 6 日还没有这个复选框。取消勾选之后，日后的记录不会用于训练 Google 的生成式 AI 模型，提交意见反馈或基于安全目的需要时例外。另一个需要自行开启的复选框管人工审查保存的图片与录音，关着时这些媒体仍可能用于训练，只是不交给人工审查。

两个复选框只管上面七项服务，Gemini 与 YouTube 的活动由各自的设置管理（Gemini 的设置见本站的[Gemini 个人账号对话用于模型训练的范围与关闭方式](https://anoni.net/news/zh-cn/2026/11/gemini-chat-training/){target="_blank"}）。新设置只管日后的活动，复选框勾选期间存下的记录之后仍可能用于训练，除非用户把它从搜索服务记录删掉。已经被选进训练数据集的部分，即使删除记录也不会从数据集移除，说明页写到这些数据已经和账号切开。

:::figure Google 搜索记录的 AI 训练设置（2026/12）
已经看到复选框的人，可以保留记录并取消勾选，日后的记录不用于训练生成式 AI 模型。还没看到的人，目前只能关闭记录。提交意见反馈或基于安全目的需要时例外。
- `you` 你
- `goal` 不想用于 AI 训练
- `shown` 已有复选框
- `uncheck` 取消勾选
- `kept` 记录可保留
- `missing` 还没有复选框
- `off` 关闭记录
:::

## 导读观点 {#perspective}

复选框已经出现的人，确认记录保持开启之后就可以取消勾选，还没出现的人目前只有关闭记录这个办法。仍用旧版“网络和应用活动”的账号，依说明页由该项设置控制。时间轴上个别活动的详细信息会标出“This activity is eligible for model training”（这条活动可以用于模型训练），删除单条记录可以避免它日后被选进训练数据，已选进数据集的部分则仍会保留最多 4 年。通过学校取得的 Google 账号，搜索服务记录本来就不会用于训练生成式 AI 模型，公司账号则先看管理员是否已经停用训练。

复选框管的是生成式 AI 模型，也就是会产生新内容的模型。依说明页，训练以外，回应意见反馈、调试、维护安全与遵守法律义务仍可使用记录。拼写检查、搜索排序这类不产生新内容的传统机器学习模型，也不在复选框的范围。用于训练的记录可能由人工审查，Google 写的保护措施是在训练或交给审查人员之前把数据和账号切开，也使用设计用来自动移除多种识别信息与敏感个人信息的过滤器。

不想让搜索留在 Google 账号的人可以退出登录再搜索，Google 的说明写到退出登录时的搜索活动不和任何账号关联，但仍可能用于训练 Google 的生成式 AI 模型。改用 DuckDuckGo 时，它的隐私政策写明不保存搜索记录，只保存和 IP 地址等标识符切开的匿名查询。开源的 SearXNG 是元搜索引擎（把查询转给其他搜索引擎、汇总结果的工具），在意日志的人可以取得源代码自行架设。用别人架设的公开网站时，查询会经过那个网站的服务器，是否留日志由运营者决定。

第三方监测机构 GreatFire 对 `https://www.google.com` 的最后一次测试在 2026 年 11 月 20 日，结果是 100% 被封锁，自 2017 年 8 月 1 日起就有干扰记录（检测的是网址能否连接）。Google 搜索在中国大陆无法直接使用。身在海外的读者照上文的做法即可，复选框还没出现时可以先关闭记录。

依赖搜索记录、又不想让它用于生成式 AI 训练的人，新复选框是最直接的选项，取舍是记录仍留在账号里。不需要记录的人，关闭记录或改用其他搜索引擎，都能让日后的活动不进 Google 账号。
