---
title: 伊朗断网时的同伴支持与卫星网络的限制
description: ASL19 与 Gazzetta 调查伊朗 2025 年 6 月的断网，受访者多半从亲友与线上群组得知规避工具，知道有工具的人约四分之三帮过别人。人权组织研究者的评论则认为，卫星网络一样会被政府与运营商限制，只能当补充。
date: 2026-12-10T00:05:00+08:00
slug: iran-shutdown-peer-support
categories:
  - censorship
regions:
  - IR
sources:
  - title: "Resilience runs through people: read the full report"
    url: https://www.gazzetta.xyz/iran-shutdown-report/
    publisher: Gazzetta
    date: 2026-06-01
  - title: Satellite internet is no safeguard against shutdowns
    url: https://restofworld.org/2026/satellite-internet-starlink-shutdown/
    publisher: Rest of World
    date: 2026-12-03
  - title: "Rising repression meets global resistance: Internet shutdowns in 2025"
    url: https://www.accessnow.org/wp-content/uploads/2026/03/KeepItOn-Internet-Shutdowns-2025-Annual-Report.pdf
    publisher: Access Now
  - title: About Us
    url: https://psiphon.ca/en/about.html
    publisher: Psiphon
  - title: Snowflake
    url: https://snowflake.torproject.org/
    publisher: Tor Project
  - title: How to bypass censorship and connect to Tor from different countries or regions
    url: https://support.torproject.org/tor-browser/circumvention/connecting-from-censored-regions/
    publisher: Tor Project
related:
  - title: 网络中断时的准备与应对
    url: https://anoni.net/docs/zh-cn/scenarios/shutdown/
  - title: Tor Snowflake 网桥
    url: https://anoni.net/docs/zh-cn/tools/tor-snowflake/
authors:
  - anoni-net
---

断网时，很多人是从身边的人那里知道该用什么工具。科技与流亡媒体组织 ASL19 与研究机构 Gazzetta 2026 年 6 月公布的报告调查伊朗 2025 年 6 月的断网，受访者得知规避工具的渠道有四成是朋友与家人，约四分之一是线上群组。人权组织的两位研究者 12 月 3 日在 Rest of World 发表评论，认为常被当成出路的卫星网络一样会被政府与运营商限制。报告的建议集中在断网之前，先装好原理不同的工具，也先认识能帮忙设置的人。

2025 年 6 月的断网切断了大部分的国际流量，政府在国际出口部署深度包检测（DPI，逐条分析连接、判断要不要放行的技术）等手段，国际流量在高峰时下降约 90%。银行、政府服务与主要国内平台所在的国家信息网络（只连国内服务的境内网络）则照常运作。报告的数据来自断网后的在线问卷，招募渠道与样本都有偏差，比例只描述断网中仍能断续上网的人。

在这份调查里，知道有规避工具的受访者有 76% 至少以一种方式帮过别人，最常见的是推荐工具。帮忙的人不一定懂技术，可能只是跟亲戚说「try this VPN」（试试这个 VPN），或转发一个自己不完全理解的配置文件。受访者也担心免费 VPN 是陷阱、工具被植入恶意软件，也因为担心被监控而限缩愿意考虑的工具。

实际设置时，成功设置工具的受访者有 71% 自行试错，看说明文档的只有 1% 到 3%。危机中的压力让设置更难完成，有受访者写「I don’t know how to set it up so I deleted it.」（不知道怎么设置，所以删掉了）。

卫星网络要用的频谱、牌照与网关（卫星与地面网络的连接点），依评论作者的分析都在下令或执行断网的人能施力的范围内。孟加拉的监管准则要求卫星流量经过境内的网关，评论的说法是，这项规定等于内置了切断开关。依 Access Now 的年度报告，2025 年在 7 个国家发生 14 次切断低轨卫星网络的事件。

卫星比较能发挥作用的是事故造成的中断，评论举的例子是 2022 年汤加火山喷发切断唯一的海底电缆后，卫星连接曾绕过损坏处。卫星连接的承载量则远小于损坏的电缆。运营商改变使用条款、更新软件或调整付费方案时，用户很难申诉，也不容易改用其他运营商。

:::figure 断网前先装好的工具与卫星网络的限制
趁网络正常时，先装好原理不同的工具，例如一种把流量伪装成网页连接，另一种经由志愿者的代理转送。工具仍可能被封锁，卫星网络同样可能被切断，只能当补充。
- `you` 你
- `ready` 断网前先装好
- `disguise` 流量伪装
- `volunteers` 志愿者转送
- `satellite` 卫星网络
- `cut` 也可能被切断
- `internet` 互联网
:::

## 导读观点 {#perspective}

住在可能断网地方的人可以趁网络正常时，先装好原理不同的工具并确认能连上。例如一类把流量伪装成普通的网页连接，另一类经由志愿者的代理转送。也可以先学会替家人设置，别人转发的配置文件则向认识的人确认来源。依报告的观察，保持连接的人通常装了不只一个工具并随情况切换。

做了这些准备，工具仍可能被封锁、服务器被撤下、新的协议被检测并限速。连上也不代表需求被满足，想联系家人朋友的受访者只有 38% 得到满足。报告的解释是同一个 VPN 能加载新闻页面，却无法维持需要持续低延迟的通话。

依报告出版前补写的段落，由人组成的协助网络比工具难瓦解，每次打压之后都会重新聚集。这种韧性也有限，会因性别、收入与居住地而分布不平均。

报告对开发者的建议是把协议之间的切换自动化，并加入一键导入配置、用 QR code 转移配置的功能，让帮忙的人容易转交。Psiphon 的官网写到，一种协议被封锁时软件会自动调整。

评论作者认为卫星网络只能当补充的渠道，无法取代开放而多元的网络基础设施，依据是频谱、网关与服务条款都由政府与运营商决定。伊朗政府干扰 Starlink 信号、没收设备的做法，本站 10 月在[伊朗网络过滤与 Starlink 的导读](https://anoni.net/news/zh-cn/2026/10/iran-filtering-starlink/)写过。

在中国大陆，平时连接 Tor 网络就需要网桥。Tor Project 支持页的建议是先让 Tor Browser 的连接辅助（Connection Assist）自动尝试网桥，无法连上时再改用 WebTunnel 网桥或 Snowflake。照前面提到的准备，这些设置也适合在网络正常时先确认能连上。

Tor Browser 连不上 Tor 网络时可以改用 Snowflake，经由不受审查地区的志愿者代理转送连接。所在网络不受审查的读者在浏览器装上 Snowflake 扩展并启用，就能成为其中一个代理，启用前先看文档站 Snowflake 页依所在地写的风险提醒。推荐工具、转交配置这一层的协助，仍要靠受影响的人身边认识的人。
