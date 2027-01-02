---
title: Gemini 个人账号对话用于模型训练的范围与关闭方式
description: 年满 18 岁的 Gemini 个人账号默认开启“历史记录”与用对话训练生成式 AI 模型的选项，部分对话经人工审查（依 Google 说明页，12 月 24 日查阅）。用户可以保留历史记录、只退出训练，也可以关闭历史记录或改用临时对话（Temporary Chat），之后的对话都不用于训练（前两种做法提供意见反馈时例外）。关闭历史记录后的对话与临时对话保留约两个月，经人工审查的对话最多保留三年。说明页没有区分付费与免费方案。
date: {created: 2026-11-14T00:05:00+08:00, updated: 2026-12-24T09:06:00+08:00}
slug: gemini-chat-training
categories:
  - tracking
related:
  - title: 用 AI 工作时怎么避免数据外泄
    url: https://anoni.net/docs/zh-cn/tools/ai-privacy/
sources:
  - title: Gemini Apps Privacy Hub
    url: https://support.google.com/gemini/answer/13594961?hl=en
    publisher: Google
    date: 2026-12-14
  - title: Gemini 系列應用程式隱私權專區
    url: https://support.google.com/gemini/answer/13594961?hl=zh-Hant
    publisher: Google
    date: 2026-12-14
  - title: 管理及刪除 Gemini 系列應用程式記錄
    url: https://support.google.com/gemini/answer/13278892?hl=zh-Hant
    publisher: Google
  - title: 使用 Gemini 系列應用程式
    url: https://support.google.com/gemini/answer/13275745?hl=zh-Hant
    publisher: Google
  - title: 關於透過「連結的應用程式」享有的個人化體驗
    url: https://support.google.com/gemini/answer/16836988?hl=zh-Hant
    publisher: Google
  - title: 和 Gemini Live 自然對話
    url: https://support.google.com/gemini/answer/15274899?hl=zh-Hant
    publisher: Google
  - title: Generative AI in Google Workspace Privacy Hub
    url: https://support.google.com/a/answer/15706919?hl=en
    publisher: Google
    date: 2026-12-10
  - title: "Tell HN: Gemini trains on chat history, even for subscribers (personal accounts)"
    url: https://news.ycombinator.com/item?id=50363461
    publisher: Hacker News
    date: 2026-11-04
  - title: Where you can use the Gemini web app
    url: https://support.google.com/gemini/answer/13575153?hl=en
    publisher: Google
  - title: Gemini mobile app availability
    url: https://support.google.com/gemini/answer/14579026?hl=en
    publisher: Google
  - title: 中华人民共和国个人信息保护法
    url: http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html
    publisher: 中国人大网
    date: 2021-08-20
  - title: 生成式人工智能服务管理暂行办法
    url: https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm
    publisher: 中国网信网
    date: 2023-07-13
  - title: 管理和删除 Gemini 应用历史记录
    url: https://support.google.com/gemini/answer/13278892?hl=zh-Hans
    publisher: Google
  - title: Gemini 应用隐私信息中心
    url: https://support.google.com/gemini/answer/13594961?hl=zh-Hans
    publisher: Google
    date: 2026-12-14
authors:
  - anoni-net
---

年满 18 岁的用户登录个人 Google 账号使用 Gemini 时，“历史记录”（History）设置默认为开启。允许 Google 用对话训练生成式 AI 模型的“对话内容，包括文本及附件”复选框也默认勾选。两者都开启期间，Google 会用 Gemini 历史记录改进服务与训练生成式 AI 模型，其中一部分对话会经过人工审查。

Google 的说明页在我们 11 月 8 日查阅之后改过，本文依 12 月 24 日查阅的内容更正。“历史记录”原本叫“保留活动记录”（Keep Activity），当时的说明页没有列出只退出训练的选项，也写着关闭设置后的对话保留 72 小时。

默认值写在“管理和删除 Gemini 应用历史记录”说明页，用途写在 Gemini 帮助中心的隐私权专区（简体页面名为“Gemini 应用隐私信息中心”），工作或学校账号可能适用其他条款。11 月 4 日 Hacker News 上一则帖子引起讨论，主题是付费订阅者的对话同样会用于训练。下文的规则出自 Google 的现行文件，推论处另行标明。

依隐私权专区（隐私权声明 2026 年 11 月 16 日版、问答 12 月 14 日版），Google 列出的 Gemini 历史记录用途是提供、开发及改进服务，以及保护 Google、用户和一般大众。是否用于训练生成式 AI 模型，则依用户的设置。同一页提到系统默认不会使用 Gemini 对话作为展示广告的依据（日后调整会提供清楚说明），Google 也不会出售个人信息。页面另外列出一项即将推出的功能，符合条件的用户选择在搜索服务的 AI 模式关联 Gemini 对话之后，对话数据可能用于展示广告。

“历史记录”开启时，对话、上传的文件与共享的屏幕画面都会存进 Gemini 历史记录，关联应用（Connected Apps，让 Gemini 调用其他 Google 应用与第三方服务数据的功能）的数据与从其他 AI 平台导入的对话同样用于改进服务。Gemini 历史记录默认 18 个月后自动删除，可以改成 3 个月、36 个月或不自动删除。音频、Gemini Live（以语音与 Gemini 自然对话的功能）的视频与屏幕共享默认不用于改进服务，需要另外勾选，Live 对话的转录稿与分享给 Live 的附件则在“对话内容”复选框勾选时用于训练生成式 AI 模型。

隐私权专区提到 Google AI 方案（Google 的付费订阅方案）时，只把订阅相关信息列为收集项目，训练与人工审查的段落没有区分付费与免费。本文据此推论两者适用同一份声明，Google 没有明文写出这句话，到 11 月 8 日也查不到 Google AI 方案专属的隐私文件。

工作与学校账号的 Gemini 历史记录设置由 Google Workspace 管理员控制，适用的规则可能不同。Workspace 的生成式 AI 隐私权专区（12 月 10 日版）只适用符合资格的 Workspace 版本，未经 Workspace 客户（订阅的组织）事先许可或指示，客户数据不会用于训练模型。这些版本的 Gemini 应用里，对话与上传文件未经许可不会在组织域之外由人工审查，也不用于训练生成式 AI 模型。

依隐私权专区，人工审查员会评估回复是否质量低下、不准确或有害，并提出更好的回复。对话也会为了维护安全、处理违反服务条款的行为而接受审查。页面只写“部分对话”，没有公布比例。

对话送交受过专业训练的服务提供商审查之前，会先解除与账号的关联。审查过的对话与相关数据（例如使用语言、设备类型、位置信息）最多保留三年，页面没有区分审查原因，用户删除历史记录时也不会一并删除。关闭历史记录之后的对话如果经过审查，同样最多保留三年。用户在对话里写下的姓名或地址仍在文字之中，这是本文的推论。

:::figure Gemini 对话的训练选项与人工审查（2026/12）
年满 18 岁的个人账号默认勾选“对话内容”，“历史记录”开启时对话会用于训练 AI 模型。取消选中可以只退出训练，提供意见反馈时例外。部分对话仍会经过人工审查，审查过的对话最多保留三年。
- `chat` 你的对话
- `box` 默认勾选
- `untick` 可以取消选中
- `train` 训练 AI 模型
- `human` 部分经人工审查
- `years` 审查后 最多留三年
:::

## 导读观点 {#perspective}

“历史记录”与“对话内容”复选框都维持开启时，一般对话默认保留 18 个月。这些对话会用于训练，其中一部分经过人工审查。只取消选中“对话内容”时，历史记录继续保留，日后的对话除提供意见反馈的情况外不用于训练。Google 仍会审查这些对话，并以其他方式用于改进服务。

关闭“历史记录”后，日后的对话除提供意见反馈的情况外不用于训练，保留约两个月。临时对话（Temporary Chat，逐次使用、不显示在 Gemini 历史记录与近期对话、离开后无法再访问的对话模式）同样保留约两个月，不用于训练。

四种做法都不影响为保护 Google、用户和一般大众而处理对话（“这些工作也会有人工审核员协助完成”），审查过的对话最多保留三年。Gemini 设置也无法控制把对话处理成去标识化数据、借以改进 Google 服务的流程。

对话的存储与模型训练现在由两个选项分别控制，想保留过去对话的人可以只退出训练。取消选中或关闭只影响日后的对话，之前经过人工审核的对话与相关数据仍最多保留三年。关闭历史记录之后的短期保留，隐私权专区列出的用途是回复用户、处理意见反馈与保护 Google、用户和一般大众，例如系统发生故障时数据可以访问。

隐私权专区写到 Gemini 设置无法控制去标识化处理，也写到关闭历史记录且不提供意见反馈时，日后的对话不会用于训练生成式 AI 模型。两句的关系页面没有说明。

历史记录关闭时提交意见反馈，Google 会收集反馈内容、过去 24 小时内的对话，以及对话里的上传项目与关联应用的数据。反馈与相关对话会交由受过训练的团队审查，并依 Google 隐私权政策用于改进产品与机器学习技术。

依设置说明页，关闭历史记录之后可用的关联应用有设备协助（Device assistance）、Gemini Notebook（存放笔记本来源文件的服务）、信息（Messages）、电话与 WhatsApp。关闭期间的对话不会显示在 Gemini 历史记录中。

不想更改设置的人可以逐次使用临时对话。Google Messages 与 Chrome 里的 Gemini 没有这项功能，工作与学校账号也不能用。对话中无法使用 Gem（用户自定义并保存的 Gemini 版本）、需要开启“历史记录”的关联应用与个性化回复，也无法提供意见反馈。

对话能否用于训练，牵涉用户对自己数据的控制与产品改进两种考量。Google 在隐私权专区的说明是审查员的建议会用来改善模型日后的回复，并请用户不要输入不想让审查员看到、或不愿供 Google 改进服务的机密信息。到 11 月 8 日，查不到 Google 对 Hacker News 帖子的公开回应，也查不到消费者团体或数据保护机构针对 Gemini 个人对话训练的正式文件。本文呈现的只有 Google 这一方的文件。

Gemini 网页版的服务地区清单里，中国大陆标注为“仅限 Workspace”，移动 App 的清单不含中国大陆（12 月 24 日查阅，说明页没有标日期）。隐私权专区说明的是个人账号的 Gemini 应用，个人账号的说明如何适用于大陆境内，本文没有查到 Google 的说明。中国大陆《个人信息保护法》第十三条把取得个人同意列为处理个人信息的合法情形之一，第四十四条赋予个人限制或拒绝他人处理其个人信息的权利。《生成式人工智能服务管理暂行办法》第七条要求涉及个人信息的训练数据取得个人同意或符合法律、行政法规规定的其他情形，依第二条第三款该办法只适用于向境内公众提供的服务，这些条文是否涵盖 Gemini 个人账号的对话本文没有查到解释。

电脑版的设置在 `gemini.google.com` 页面底部的“设置”、“Gemini 历史记录”。只退出训练时，取消选中“对话内容，包括文本及上传内容”旁边的复选框并点“关闭”。这个“关闭”只停止用于训练，历史记录仍会保留。要关闭整个历史记录，则在页面顶部附近点“开启”，选“关闭”或“关闭并删除历史记录”。

手机 App 两项设置的步骤不同，Android 与 iOS 相同。训练的复选框在顶部“菜单”、底部“设置”的“数据和隐私设置”下，点“历史记录”就能找到。关闭整个历史记录时，从左侧的“菜单”点个人资料照片或账号名称首字母，再点“Gemini 历史记录”。之后的步骤与电脑版相同。

不希望对话用于训练的人可以取消选中“对话内容”、关闭历史记录，或每次改用临时对话。需要长期保留对话、或在个人账号关联 Google Workspace 这类应用的人可以维持开启历史记录、只取消选中，敏感内容改用临时对话。机密内容能否输入，需要依各种做法留下的保留期与审查范围自行评估。
