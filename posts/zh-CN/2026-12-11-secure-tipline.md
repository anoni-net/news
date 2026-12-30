---
title: 安全爆料渠道的挑选与联系方式的比对
description: 新闻自由基金会（FPF）的数字安全讲师回复一家想设爆料渠道的编辑部，列出挑选前要自问的 12 个问题。准备爆料的人能自行比对的是匿名投稿系统 SecureDrop 的地址与目录记录是否相符，Signal 用户名相符则不保证账号仍在机构手上。
date: 2026-12-11T00:00:00+08:00
slug: secure-tipline
categories: [press]
sources:
  - title: "Ask a security trainer: Picking a secure tipline"
    url: https://freedom.press/digisec/blog/ask-a-security-trainer-picking-a-secure-tipline/
    publisher: Freedom of the Press Foundation
    date: 2026-11-30
  - title: Lessons from The Intercept’s Signal tipline username breach
    url: https://freedom.press/digisec/blog/lessons-from-the-intercepts-signal-tipline-username-breach/
    publisher: Freedom of the Press Foundation
    date: 2026-07-08
  - title: Security considerations for confidential tip pages
    url: https://freedom.press/digisec/blog/security-confidential-tip-pages/
    publisher: Freedom of the Press Foundation
    date: 2020-09-17
  - title: Directory
    url: https://securedrop.org/directory/
    publisher: SecureDrop
  - title: ProPublica
    url: https://securedrop.org/directory/propublica/
    publisher: SecureDrop
  - title: Hush Line
    url: https://hushline.app/
    publisher: Hush Line
  - title: How to bypass censorship and connect to Tor from different countries or regions
    url: https://support.torproject.org/tor-browser/circumvention/connecting-from-censored-regions/
    publisher: Tor Project
  - title: signal.org
    url: https://en.greatfire.org/https/signal.org
    publisher: GreatFire
  - title: OONI Measurement Aggregation API（Signal 测试）
    url: https://api.ooni.org/api/v1/aggregation?probe_cc=CN&test_name=signal&since=2026-07-18&until=2026-10-18
    publisher: OONI
related:
  - title: 什么是 Tor
    url: https://anoni.net/docs/zh-cn/tools/what-is-tor/
  - title: 记者保护消息来源
    url: https://anoni.net/docs/zh-cn/scenarios/journalist/
authors:
  - anoni-net
---

想向媒体爆料的人手上只有机构公布的联系方式，收件的设备放在哪里、编辑部里哪些人能读取爆料，只有编辑部自己清楚。一家想设立安全爆料渠道的编辑部写信问如何挑选。新闻自由基金会（FPF）的数字安全讲师在 11 月 30 日的专栏回复，列出挑选前要先自问的 12 个问题，并写明目前没有简单的答案。准备爆料的人能自行确认的，是机构公布的联系方式跟公开记录是否一致。

消息来源只要求内容保密时，端到端加密的聊天工具能让服务提供方也无法读取消息，许多编辑部用 Signal。消息来源连身份都要隐藏时，讲师认为 SecureDrop 这类专门的投稿系统可能更适合，前提是有硬件预算与一定的技术能力。其他问题还包括收件的设备放在哪里、有多少人能读到爆料，以及预算与收到法律请求的可能性。

爆料者这一侧的风险出在联系方式本身，一家新闻网站列在爆料页上的 Signal 用户名落到别人手上，对方用它冒充那家网站。依 FPF 引述的 Drop Site News 报道，至少从 2 月起就有社交账号以这个名称征集爆料。冒充期间，那家网站的爆料页上仍列着同一个名称。FPF 在 7 月整理这起事件时，也还不清楚账号如何失守。

SecureDrop 的目录里，每个列入的机构各有一页，记录它那串 56 个字符、只能通过 Tor 连上的 onion 地址。机构自己爆料页上的地址跟目录的记录不符时，目录里该机构的页面写明不要联系这个 SecureDrop。

:::figure 提交爆料前的 SecureDrop 地址比对
准备爆料的人先比对机构爆料页与 SecureDrop 目录上的 onion 地址，两处相符才提交，不相符就不要提交。
- `you` 你
- `compare` 比对 onion 地址
- `page` 爆料页
- `directory` 目录
- `same` 相符
- `different` 不相符
- `send` 可以提交
- `stop` 不要提交
:::

## 导读观点 {#perspective}

Signal 账号 120 天没有使用会被自动停用，用户名随之开放给别人注册，这是 FPF 依 Signal 代码的推断。账号改名之后约一周，旧名称同样开放注册。照这个机制，爆料者手上的名称就算跟爆料页上的一字不差，也不能确定账号还在机构手上。onion 地址则由服务的公钥算出，只有持有对应私钥的人能架设同一个地址。

机构用 SecureDrop 收件、也列在目录上时，准备爆料的人可以用 Tor Browser 打开机构的爆料页与目录里该机构的页面，比对那串 56 个字符的地址。地址不相符就不要提交。机构没有列在目录上，或只用 Signal 收件时，爆料者没有这样的公开记录可以对照。Signal 的长处在内容的保护，消息端到端加密，用户名也让爆料者不必交出手机号。

开源的爆料平台 Hush Line 用的是另一种做法，官网到 12 月 7 日写着运营方免费替机构与个人验证账号，让爆料者知道消息送到了正确的对象。

不论用哪种渠道，FPF 都建议不要用工作的设备、账号、网络或雇主可能看见的渠道联系。用 Tor 连上 SecureDrop 时，网络运营商无法知道用户在做什么，但能知道用户在使用 Tor。在 Tor 流量会引人注意的网络上，使用 Tor 本身就可能是问题。

Tor Project 的支持页面里写着部分国家的防火墙会封锁直接连上 Tor 网络，给中国大陆的建议是先用连接辅助，不行再用 WebTunnel 网桥。GreatFire 到 2026 年 10 月 11 日测的是 signal.org 网站能否连接，结果是 100% 被封锁。OONI 在 2026 年 7 月 18 日到 10 月 17 日的 Signal 测试多数标为异常，但确认封锁为 0。因此在中国大陆比对 SecureDrop 地址要先用 Tor Browser 连上 Tor 网络，用 Signal 联系机构时，网站被封锁也不等于 App 本身连不上。

设渠道的编辑部可以先判断消息来源需要的是内容保密，还是连身份都要隐藏，再对照预算与团队的技术能力挑选工具。用 Signal 收件的，FPF 建议让账号保持活跃、尽量不改用户名，并开启注册锁定（Registration Lock）。开启之后，别人即使取得号码，没有账号持有人自行设置的 PIN 也无法接手账号。必须改名时，在爆料页与社交账号写上新的联系方式。
