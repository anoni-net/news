---
title: 美国出口芯片的位置上报与远程停用
description: 出口到美国境外、为数据中心设计的 AI 芯片，之后可能都要有办法让人核查是否被走私，普通人装在个人电脑里的显卡依条文不受影响。商务部长还想让受管制的芯片一进入中国就停止运作。美国总统表示不会签署国会通过的法案，但会让它自动成为法律。商务部的规则到 12 月 29 日还没公布。
date: 2026-12-31T00:00:00+08:00
slug: chip-location-verification
categories:
  - surveillance
regions:
  - US
sources:
  - title: S. 6088 Enrolled Bill (ENR)
    url: https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm
    publisher: U.S. Government Publishing Office
  - title: Senate and House pass bill to curb AI chip exports amid China concerns
    url: https://engadget.com/2352041/senate-unanimously-passes-bill-to-curb-ai-chip-exports-amid-china-concerns/
    publisher: Engadget
    date: 2026-12-21
  - title: "Trump says he won't sign AI chip export bill unanimously passed by Congress"
    url: https://www.nbcnews.com/politics/white-house/trump-wont-sign-ai-chip-export-bill-unanimously-passed-cong-rcna616142
    publisher: NBC News
    date: 2026-12-27
  - title: Three Charged with Conspiring to Unlawfully Divert Cutting Edge U.S. Artificial Intelligence Technology to China
    url: https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence
    publisher: U.S. Department of Justice
    date: 2026-03-19
  - title: Taiwan vows to fight illegal chip transshipments
    url: https://www.taipeitimes.com/News/front/archives/2026/12/20/2003869774
    publisher: Taipei Times
    date: 2026-12-20
  - title: Additions and Revisions to the Entity List
    url: https://www.federalregister.gov/documents/2026/12/22/2026-26009/additions-and-revisions-to-the-entity-list
    publisher: Federal Register
    date: 2026-12-22
  - title: Tracking AI Chips
    url: https://cset.georgetown.edu/publication/tracking-ai-chips/
    publisher: CSET
    date: 2026-09-29
  - title: Lutnick says he will require tech to ‘brick’ chips and GPUs smuggled into China
    url: https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-China
    publisher: TechCrunch
    date: 2026-12-17
  - title: Senators drill in on Lutnick over Nvidia chip smuggling
    url: https://rollcall.com/2026/12/17/senators-drill-in-on-lutnick-over-nvidia-chip-smuggling
    publisher: Roll Call
    date: 2026-12-17
  - title: NVIDIA Announces Expanded National Security and Export Controls Compliance Programs
    url: https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs
    publisher: NVIDIA
    date: 2026-11-30
  - title: No Backdoors. No Kill Switches. No Spyware.
    url: https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/
    publisher: NVIDIA
    date: 2025-08-05
  - title: US Congress Holds Back as Commerce Pushes Chip Kill Switches
    url: https://www.govinfosecurity.com/us-congress-holds-back-as-commerce-pushes-chip-kill-switches-a-33782
    publisher: GovInfoSecurity
    date: 2026-12-21
  - title: 国家网信办就H20算力芯片漏洞后门安全风险约谈英伟达公司
    url: https://www.thepaper.cn/newsDetail_forward_31271551
    publisher: 澎湃新闻
    date: 2025-07-31
authors:
  - anoni-net
---

美国国会 12 月 21 日通过法案，要求出口到美国境外、为数据中心设计的 AI 芯片，都要有办法让人核查是否被走私到中国等受管制的目的地。美国总统 12 月 27 日表示不会签署，但会让法案成为法律。依 NBC 的报道，总统到 1 月 1 日没有签署或否决，法案就自动成为法律。

成为法律之后，商务部要在一年内实施这项要求，出口到台湾的这类芯片也在范围内。普通人装在个人电脑里的显卡，依条文不受影响。

美国检方在 3 月起诉的一起走私案件里，指控至少约 5.1 亿美元的服务器在 2025 年春天被非法转运到中国，案件还没有定罪。美国 12 月也把台湾的 10 家公司与 2 人列入出口管制的实体清单，美方认定其中多数涉及转移先进芯片。

法案列出的核查方法包括派人到现场盘点，也包括让芯片上报位置。做法是由芯片与位置已知的服务器交换信号，再从信号往返的时间推估距离。美国乔治城大学的研究中心 CSET 评估，各地主要的数据中心聚集地都设有这种服务器时，可能足以分辨绝大多数芯片在哪个国家。不过即使在最好的情况下，准确度也很可能不会优于约 32 公里。

位置上报只能在芯片被运走之后提供线索，CSET 认为能发挥多少作用，要看商务部有多少人力追查。法案另外授权商务部，记录这类出口芯片的所在位置与目前的最终用户。

Nvidia 已经在 11 月 30 日宣布，美国以外出租 AI 算力的云服务商之后必须使用 Fleet Intelligence，在商务部审计时证明芯片的身份与位置。这套管理工具 2025 年推出时，服务商可以自行决定是否使用。

商务部长 12 月 17 日在参议院的听证会上表示，部里正在制定两项规则。一项要求芯片公司加上位置验证软件，另一项要让受管制的芯片一进入中国就停止运作。依部长的说法，远程停用的软件会像 GPS 一样判断芯片是否进入中国。部长的理由是走私正在发生，商务部的资源不足以全部查到，芯片公司应该承担更多责任。

两项规则到 12 月 29 日都还没公布。国会通过的法案没有要求加上远程停用的功能，也没有禁止。

:::figure 芯片位置上报与远程停用的不同作用
两种做法都要先判断芯片的位置，位置上报在芯片被运走之后提供追查的线索，远程停用的规则则是要让受管制的芯片一进入中国就停止运作。到 2026 年 12 月 29 日，远程停用的规则还没公布。
- `chip` 数据中心芯片
- `locate` 判断位置
- `report` 位置上报
- `lead` 事后的线索
- `disable` 远程停用
- `pending` 停用规则未公布
- `stop` 停止运作
:::

## 导读观点 {#perspective}

支持远程停用最有力的理由，是走私的芯片运到中国也无法使用，位置上报则只能事后提供线索。我们也认为追查走私有正当的理由，但两种做法要分开看，因为出错的后果不同。位置上报出错时，调查人员还可以到现场核查，机器照常运作。停用出错时，机器会先停止运作，守法的数据中心可能要等到查明原因才能恢复。

远程停用的软件同样要先判断芯片的位置，判断错误就可能让守法服务商的机器停止运作。CSET 评估位置上报时提到，准确度的限制在靠近中国的边境地区可能特别棘手。CSET 也认为，资源充足的对手可能让走私的芯片看起来仍在许可的地点。有能力造假的走私者可能避开停用，守法的服务商却没有办法避开误判。

远程停用的功能还可能被未经授权的人控制，一名智库研究员在 GovInfoSecurity 的报道里提到这项风险，认为远程停用的机制需要独立的安全测试。Nvidia 2025 年 8 月也反对在芯片硬件里内置远程停用的功能，认为会让黑客与敌对势力得利。Nvidia 本身销售受管制的芯片，远程停用的规定可能影响它的生意。

中国国家互联网信息办公室 2025 年 7 月 31 日约谈 Nvidia，要求它就对华销售的 H20 算力芯片的漏洞后门安全风险作出说明，并提交证明材料。网信办公布约谈时提到，有美国专家透露 Nvidia 芯片的追踪定位与远程关闭技术已经成熟。约谈几天之后，Nvidia 就发表了前面提到的那篇反对内置远程停用功能的博客。

我们反对把远程停用变成出口芯片的强制要求，因为守法的数据中心买下芯片之后，还要承担误判与功能被滥用的风险。Nvidia 已宣布，原本可以自行选用的 Fleet Intelligence，之后部分服务商必须使用。远程停用的功能一旦加进芯片，适用的对象与条件也可能在卖出之后改变。
