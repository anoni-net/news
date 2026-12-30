---
title: QUIC 连接的网站名称与中国以伪造数据包封锁的报告
description: 中国以外的读者不受这次的封锁影响，但加密连接仍可能让网络中间的设备读出要连的网站名称。11 月 23 日有用户报告在中国用 HTTP/3 连接 x.com 失败，判断是收到两个伪造数据包，到 11 月 30 日只有这一则报告。能把网站名称加密的 ECH，仍受网站与加密 DNS 两端的限制。
date: 2026-12-03T00:05:00+08:00
slug: quic-sni-injection
categories:
  - censorship
regions:
  - CN
sources:
  - title: Forged packet injection against QUIC SNI x.com, China, since 2026-11-17
    url: https://github.com/net4people/bbs/issues/689
    publisher: GitHub
    date: 2026-11-23
  - title: Exposing and Circumventing SNI-based QUIC Censorship of the Great Firewall of China
    url: https://gfw.report/publications/usenixsecurity25/en/
    publisher: GFW Report
    date: 2025-07-31
  - title: Using TLS to Secure QUIC
    url: https://www.rfc-editor.org/rfc/rfc9001.html
    publisher: RFC Editor
  - title: TLS Encrypted Client Hello
    url: https://www.rfc-editor.org/rfc/rfc9849.html
    publisher: RFC Editor
  - title: ECH Protocol
    url: https://developers.cloudflare.com/ssl/edge-certificates/ech/
    publisher: Cloudflare
  - title: Encrypted Client Hello (ECH) in Censorship Circumvention
    url: https://petsymposium.org/foci/2025/foci-2025-0016.php
    publisher: FOCI
  - title: Firefox 119.0, See All New Features, Updates and Fixes
    url: https://www.firefox.com/en-US/firefox/119.0/releasenotes/
    publisher: Mozilla
    date: 2023-10-24
related:
  - title: 加密 DNS 怎么选、怎么确认真的生效
    url: https://anoni.net/docs/zh-cn/tools/encrypted-dns/
authors:
  - anoni-net
---

连接用了 HTTPS 或 HTTP/3（新一代的网页传输协议）加密，网络中间的设备仍可能读出用户要连的网站名称。一位用户 11 月 23 日在讨论网络审查的论坛 net4people 报告，在中国用 HTTP/3 连接 `x.com` 一再失败。报告者从抓包判断，是防火长城（GFW，中国的网络审查系统）送来伪造的数据包。报告只涉及中国的网络，其他地方的读者不受这次的封锁影响。

TLS（HTTPS 使用的加密协议）建立加密连接时以明文发送网站名称 SNI（Server Name Indication），本站介绍 [OONI Probe 的 TLS Middlebox 实验](https://anoni.net/news/zh-cn/2026/11/ooni-tls-middlebox/)时写过依 SNI 拦截连接的设备。HTTP/3 建立在 QUIC 这个传输协议上，QUIC 从第一个数据包就加密，这个数据包同样带着 SNI。依 QUIC 的标准 RFC 9001，第一个数据包的密钥由连接编号与标准公开的固定值算出。连接编号放在数据包开头不加密的字段，被动观察网络的人就能推导出密钥、解开数据包内容。

:::figure 加密连接中仍可读出的网站名称
HTTPS 与 HTTP/3 会加密连接的内容，网络中间的设备仍可能从连接开头的数据包读出用户要连的网站名称。
- `content` 内容已加密
- `you` 你
- `middle` 网络中间的设备
- `site` 网站
- `name` 读出网站名称
:::

中国的审查设备从 2024 年 4 月起大规模解开 QUIC 的第一个数据包，读出网站名称再套用过滤规则，研究者在 USENIX Security 2025 的论文记录了这套做法。读出封锁清单上的域名之后，设备会把同一组客户端地址、服务器地址与服务器端口之间，客户端发往服务器的后续数据包丢弃 3 分钟。

依报告者的描述，这次审查设备会插入两个伪造的 QUIC 数据包。一个是要求关闭连接的 `CONNECTION_CLOSE`，另一个是版本协商（Version Negotiation）数据包，正常情况下由服务器在不支持客户端所用的 QUIC 版本时发出。报告者也观察到伪造的数据包比服务器真正的响应更早到达，并把这次的伪造数据包称为新增的封锁方式。到 11 月 30 日只有这一则报告，帖子下没有其他人回复，也还没有看到公开的独立测量。

## 导读观点 {#perspective}

能把网站名称加密的是 ECH（Encrypted Client Hello，加密的客户端问候），它用网站的公钥加密握手（建立加密连接前双方交换设置的步骤）里的消息，已经是正式标准。依 Cloudflare 的说明页，连往 Cloudflare 上启用 ECH 的网站时，握手里公开的名称都是 `cloudflare-ech.com`。网络中间的设备因此只能分辨出用户连到 Cloudflare，而 Cloudflare 的免费方案到 11 月 30 日默认启用 ECH。这则报告没有测试 ECH 能否避开这次的伪造数据包。

研讨会 FOCI 2025 一篇研究的作者认为，ECH 在 2025 年对规避审查的帮助有限，当时大型服务商之中只有 Cloudflare 支持 ECH。浏览器要通过 DNS（把域名转成 IP 地址的查询）取得网站的 ECH 密钥，作者把 ECH 对加密 DNS 的依赖视为特别困难的一环。他们也观察到中国与伊朗封锁加密的 DNS，间接挡下了 ECH。依 Cloudflare 的说明页，网络管理者也可以从 DNS 解析器这一端，让 Chrome、Firefox 这类浏览器不使用 ECH。

中国 QUIC 封锁清单的域名数量约为 DNS 封锁清单的六成，清单里也有不少域名本身并不支持 QUIC。依 Cloudflare 2024 年的估计，QUIC 占全球网页请求的 30% 以上。

Firefox 从 2023 年 10 月的 119 版起提供 ECH，但 DNS 查询没有加密时，网站名称在查询这一步就已经公开。想让网络运营商无法读出网站名称的人，可以开启浏览器的加密 DNS（DNS over HTTPS），选择服务与确认是否真的生效的方式写在文档站的[加密 DNS 页](https://anoni.net/docs/zh-cn/tools/encrypted-dns/){target="_blank"}。网站不在支持 ECH 的服务商上，或所在的网络封锁加密 DNS 时，网站名称仍会被读出。即使用上了 ECH，连接的 IP 地址与服务商仍能被网络中间的设备读出。
