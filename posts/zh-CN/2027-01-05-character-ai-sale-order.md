---
title: Character.AI 出售核准后的用户对话
description: 美国的破产法院核准出售聊天机器人平台 Character.AI，成年用户的旧对话可以转移给买家，不必另外取得本人同意。买家要隔离存放，本人选择保留之后，对话才能在平台上使用。交易完成前要求删除的数据不会转移，完成之后仍可要求删除。
date: 2027-01-05T00:00:00+08:00
slug: character-ai-sale-order
categories: [tracking]
regions: [US]
follows:
  - 2026-11-05-character-ai-chats-sale
sources:
  - title: "Order (A) Approving Sale of Certain of the Debtor’s Property Free and Clear of All Claims, Liens, Rights, Interests, and Encumbrances（Docket No. 405）"
    url: https://www.doj.state.or.us/wp-content/uploads/2026/12/Character-AI_Sale_Order_with_Exhibits_A-C_12-22-26.pdf
    publisher: United States Bankruptcy Court for the District of Delaware
    date: 2026-12-22
  - title: Character.ai Receives Court Approval for Sales to Smirks and Pangs and Disney
    url: https://blog.character.ai/character-ai-receives-court-approval-for-sales-to-smirks-and-pangs-and-disney/
    publisher: Character.AI
    date: 2026-12-17
  - title: Character.ai Announces Successful Completion of Section 363 Sales Auction
    url: https://blog.character.ai/character-ai-announces-successful-completion-of-section-363-sales-auction/
    publisher: Character.AI
    date: 2026-12-02
  - title: "Judge clears Character.AI's $24.7m sale, with 51 chaperones for the chats"
    url: https://ppc.land/judge-clears-character-ais-24-7m-sale-with-51-chaperones-for-the-chats/
    publisher: PPC Land
    date: 2026-12-23
  - title: "Ask first, sell later: Character.ai ombudsman wants opt-in for chats"
    url: https://ppc.land/ask-first-sell-later-character-ai-ombudsman-wants-opt-in-for-chats/
    publisher: PPC Land
    date: 2026-12-12
  - title: What is SillyTavern?
    url: https://docs.sillytavern.app/
    publisher: SillyTavern
  - title: SillyTavern/SillyTavern
    url: https://github.com/SillyTavern/SillyTavern
    publisher: GitHub
  - title: 《中华人民共和国个人信息保护法》
    url: http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html
    publisher: 中国人大网
    date: 2021-08-20
related:
  - title: 用 AI 工作时怎么避免数据外泄
    url: https://anoni.net/docs/zh-cn/tools/ai-privacy/
authors:
  - anoni-net
---

美国特拉华州的破产法院在 2026 年 12 月 22 日发出命令，核准出售聊天机器人平台 Character.AI。成年用户的旧对话可以转移给买家，不必另外取得本人同意。不过买家要等本人选择保留之后，才能让旧对话在平台上使用。在这个平台留有账号的人，住在美国以外也可能受影响。

买家是 Smirks and Pangs，预计沿用 Character.AI 的名称继续经营。平台的运营公司 2026 年 10 月申请破产，先前预计在 2026 年 12 月 31 日前后完成交易。到 2026 年 12 月 30 日，我们还没有看到完成的公告。完成前要求删除的数据不会转移，完成后仍可要求买家删除个人信息与对话（法律另有规定的除外），也可以下载完整的文字对话。

对话转移之后，买家要把成年用户的对话内容隔离存放，除了法律要求之外不得访问或使用。买家要告诉用户，旧对话可能含有敏感数据。用户拒绝保留，或在交易完成后 36 个月内没有做出选择，对话都要永久删除。账号与个人资料等其他数据，买家可以依公司既有的隐私政策使用，不必另外取得同意（一年多没有使用的账号另有隔离规定，见下表）。

:::figure 成年用户旧对话转移后的处理
买家要隔离存放成年用户的旧对话，除了法律要求之外不得使用。由本人决定是否保留，保留之后对话才能在平台上使用。不保留，或在交易完成后 36 个月内没有选择，对话要永久删除。
- `store` 买家保管旧对话
- `locked` 选择前不得使用
- `you` 由你决定
- `keep` 保留
- `use` 可以使用
- `refuse` 不保留
- `silent` 或 36 个月未选
- `delete` 永久删除
:::

账号能不能转移，要看用户的年龄与最后使用的时间。下表的年龄确认除了用户自行填写的年龄，也要用第三方验证或操作系统的年龄信号等方式核查。过渡期是交易完成后，公司协助买家接手平台的期间。有一类对话不论账号属于哪一种都不转移，也就是跟自称医生、心理咨询师、律师或理财顾问等专业人士的角色谈过的内容。

| 账号的情况 | 命令附件的处理方式 |
|---|---|
| 公司已知未满 18 岁 | 不转移 |
| 被系统标记可能未成年，或从未经过询问年龄的页面 | 过渡期内通过年龄确认，才会转移 |
| 自行申报已满 18 岁，公司没有相反的迹象 | 可以转移 |
| 自行申报已满 18 岁，但 2025 年 11 月 25 日以后没有使用 | 可以转移但要隔离，交易完成后 36 个月内没通过年龄确认，就删除全部个人信息 |
| 不论属于哪一类，2023 年 1 月 1 日以后都没有使用 | 不转移 |
| 交易完成前已删除，或已要求删除数据 | 不转移 |

公司要尽快发电子邮件给用户，并在网站张贴同样的通知，附上删除的说明与链接。

各州在 2026 年 11 月提出过更严格的要求，依 PPC Land 的报道，42 州与华盛顿特区当时要求法院不要让对话随平台出售。法院在破产案里也听取消费者隐私监察人的意见，监察人的职责是就用户的隐私向法院提出建议。依同一家媒体的报道，监察人建议先取得成年用户的主动同意，再转移他们的账号与对话。

命令采用的顺序是数据先转移，用户再决定要不要保留对话。条件由买家、公司与各州检察长的办公室自愿（voluntary）谈定，法院再列为核准出售的条件，对买家与之后的承接者都有约束力。可以执行这些条件的是命令列名的美国 50 州与华盛顿特区，比 11 月提出要求的州更多。个人并未因此另外取得起诉的权利。

## 导读观点 {#perspective}

公司在公告里强调，这笔交易不是把用户数据卖给专门收购数据的公司。理由是买家要继续经营平台，数据跟着转移，现有用户才能继续使用账号、角色与对话记录。法院也认定交易必须尽快完成，才能让破产公司的财产保有最大价值。

对仍在使用平台的人，账号与对话要跟着转移才能继续使用，我们认为这个理由可以成立。但一年多没有使用的账号也可以转移，数据虽然要隔离，仍会交由另一家公司保管。通知会发到账号留下的电子邮件，也会张贴在网站上，早已不用这个平台的人可能两处都没看到。我们认为这些账号应该先取得本人同意，再转移给买家。

法院认定这次出售符合公司既有的隐私政策，也不违反其他适用的法律。隐私政策里有一条写给美国用户，说明公司出售资产时如何处理数据。依 PPC Land 的引述，监察人认为这一条含糊又不足，条文写着公司「may disclose certain information」（可能披露某些信息）。我们认为只读这句话，用户无法判断对话是否包含在内、之后能不能拒绝。

对话记录在公司破产时成了可以出售的资产，隔离存放、由本人选择保留与 36 个月的删除期限，都是在破产、各州出面要求之后才谈定的。我们认为删除与同意的规则应该在收集数据时就定好，写明对话保存多久、公司出售时会不会转移、要不要先取得本人同意。规则先定好，用户开始聊天前就能判断，法院与买家也不必在赶着完成交易时才处理。

中国《个人信息保护法》第二十二条规定，个人信息处理者因合并、分立、解散、被宣告破产等原因需要转移个人信息的，应当向个人告知接收方的名称或者姓名和联系方式。接收方应当继续履行个人信息处理者的义务，变更原先的处理目的、处理方式时要重新取得个人同意。

对话没有交给公司保存，就不会在公司破产时跟着出售，在自己的电脑上运行模型是其中一种做法。开源的 SillyTavern 是安装在电脑上的角色对话界面，采用 AGPL-3.0 许可证，可以连接在本机运行的模型（本站写过[推理服务商的数据事件](https://anoni.net/news/zh-cn/2026/12/inference-provider-data-incidents/){target="_blank"}，也提到这种做法）。它本身不含模型，要在本机运行模型，需要显存较大的电脑。如果连到云端的模型，对话仍会发送出去，由另一家公司处理。
