---
title: Cloudflare 1.1.1.1 在比利时的停用与公共 DNS 封锁命令
description: 2027 年 1 月 9 日起，在比利时把 DNS 设成 Cloudflare 1.1.1.1 的设备可能无法打开网站与应用。法院要求 Cloudflare、Google 与 Cisco 的公共 DNS 解析服务封锁盗播网站，Cloudflare 公告将在比利时停用整个服务。比利时以外的用户照常使用，邻近地区的 IP 地址可能因定位误差受影响。
date: 2027-01-02T00:00:00+08:00
slug: cloudflare-1111-belgium
categories:
  - censorship
regions:
  - BE
related:
  - title: 加密 DNS 怎么选、怎么确认真的生效
    url: https://anoni.net/docs/zh-cn/tools/encrypted-dns/
sources:
  - title: Cloudflare’s forced withdrawal of 1.1.1.1 from Belgium
    url: https://blog.cloudflare.com/1111-withdrawal-from-belgium/
    publisher: Cloudflare
    date: 2026-12-10
  - title: Cloudflare 被迫在比利时关停 1.1.1.1 服务
    url: https://blog.cloudflare.com/zh-cn/1111-withdrawal-from-belgium/
    publisher: Cloudflare
    date: 2026-12-21
  - title: "Quad9’s withdrawal from France: A canary in the coal mine"
    url: https://blog.cloudflare.com/quad9-withdrawal-from-france/
    publisher: Cloudflare
    date: 2026-11-17
  - title: DECISION OF THE DEPARTMENT FOR COMBATING INFRINGEMENTS OF COPYRIGHT AND RELATED RIGHTS COMMITTED ONLINE AND THE ILLEGAL EXPLOITATION OF ONLINE GAMES OF CHANCE
    url: https://torrentfreak.com/images/260907-BAPO-D-FR-025-EN.pdf
    publisher: FPS Economy
    date: 2026-09-07
  - title: "Lutte contre l’IPTV et les sites de streaming illégaux : faut-il s’attendre à des perturbations dans l’accès à Internet ?"
    url: https://www.rtbf.be/article/lutte-contre-l-iptv-et-les-sites-de-streaming-illegaux-faut-il-s-attendre-a-des-perturbations-dans-l-acces-a-internet-11828718
    publisher: RTBF
    date: 2026-12-12
  - title: Google Appeals Belgian Pirate DNS Blocking Order, Keeps 8.8.8.8 Online
    url: https://torrentfreak.com/google-appeals-belgian-pirate-dns-blocking-order-keeps-8-8-8-8-online/
    publisher: TorrentFreak
    date: 2026-12-16
  - title: Blocking Behavior
    url: https://developers.google.com/speed/public-dns/blocking
    publisher: Google for Developers
    date: 2026-12-14
  - title: DNS Belgium warns of disruptions following Cloudflare’s departure
    url: https://www.techzine.com/news/infrastructure/146684/dns-belgium-warns-of-disruptions-following-cloudflares-departure/
    publisher: Techzine
    date: 2026-12-18
  - title: Quad9 Service Deactivation in France
    url: https://quad9.net/news/blog/quad9-service-deactivation-in-france/
    publisher: Quad9
    date: 2026-11-24
  - title: Is https://cloudflare-dns.com blocked in mainland China?
    url: https://en.greatfire.org/https/cloudflare-dns.com
    publisher: GreatFire
  - title: Is https://one.one.one.one blocked in mainland China?
    url: https://en.greatfire.org/https/one.one.one.one
    publisher: GreatFire
authors:
  - anoni-net
---

在比利时把 DNS 设成 Cloudflare 1.1.1.1 的设备，2027 年 1 月 9 日起可能无法打开网站与应用，因为 Cloudflare 将从这一天起停止为比利时 IP 地址解析域名。1.1.1.1 是免费的公共 DNS 解析服务，负责把域名翻译成服务器的 IP 地址，用户可以用它取代网络运营商默认的解析服务。比利时以外的读者照常使用，但法国北部、荷兰南部这些邻近地区的 IP 地址可能被误判成比利时。Cloudflare 的连接工具 WARP 与企业用的 Zero Trust 不受影响。

停用的起因是一道封锁盗播网站的法院命令，由体育转播商 DAZN 等权利人提出请求。依比利时经济部反盗版部门 2026 年 9 月 7 日的决定，布鲁塞尔法语商事法院 2025 年 3 月要求比利时五家网络运营商与 Cloudflare、Google、Cisco，在各自的解析服务里封锁一份清单所列的网站。封锁的范围限于从比利时境内的访问。法院 2026 年 8 月听取双方意见后，维持这道临时性命令的大部分内容，只取消对三家公共解析服务提供方导向警示页的要求。

法院给这三家公司的实施期是 2026 年 8 月的命令送达后 3 个月。期满仍不遵守的公司，在 DAZN 有权转播的比赛直播日每天要罚 10 万欧元，每家上限 2,000 万欧元。三家公司都已上诉，上诉期间的做法不同。依 TorrentFreak 引述的比利时通讯社 Belga 报道，Google 有能力也愿意配合封锁，Cloudflare 与 Cisco 则选择停用：

| 公共解析服务 | 到 2026 年 12 月 28 日的做法 |
|---|---|
| Cloudflare 1.1.1.1 | 公告 2027 年 1 月 9 日起在比利时停用 |
| Cisco OpenDNS | 2026 年 12 月 17 日起在比利时停用 |
| Google Public DNS（8.8.8.8） | 继续服务，Google 的说明页列出比利时为依命令封锁的地区 |

:::figure 清单封锁与整国停用对一般网站的影响
在比利时，Google 依命令封锁清单上的盗播网站，其他网站照常打开。Cloudflare 从 2027 年 1 月 9 日起整个停用，只设置 1.1.1.1 的设备连其他网站也无法打开。
- `you` 在比利时
- `google` Google DNS
- `block` 只挡盗播网站
- `cloudflare` Cloudflare DNS
- `stop` 1/9 起停用
- `listed` 盗播网站
- `other` 其他网站
- `all` 所有网站
:::

法院要求公共解析服务也执行封锁，理由是这样可以补强对网络运营商的封锁。法院认定公共解析服务在技术上可以封锁，这些公司也没有证明执行成本与对服务质量的影响不合比例。每场比赛开始前 1.5 小时才启动封锁，用意是让人较难事先规避。法院也认为，定位误差只会影响在边境一带、又想连上清单网站的少数人。

DAZN 向比利时广电媒体 RTBF 表示，停用是 Cloudflare 自己的选择，DAZN 与法院都没有这样要求。DAZN 也说明，法院要求的是针对大规模盗播网站的封锁，并认为盗播对消费者、体育与靠转播权收入的俱乐部和赛事造成重大损害。

Cloudflare 认为按国家封锁个别网站既行不通也有严重问题，因为必须根本改动 1.1.1.1，会损及性能与用户的隐私。它认同权利人防止盗版有正当利益，但认为解析服务只能封锁整个域名、连带影响合法的内容，也几乎无法阻止盗版。Cloudflare 的公告写到罚款将从 2027 年 1 月起算，早于上诉开庭，Cloudflare 因此把停用视为避免高额罚款的唯一可行选项。Cisco 的理由相近，认为全球共用的架构无法照命令做到选择性、依地理位置又随时更新的封锁。

比利时多数个人用户自动使用网络运营商的解析服务，RTBF 引述比利时网络安全中心的评估，认为他们应该不致直接受到影响。Techzine 引述管理 .be 域名的 DNS Belgium，依 .be 域名的查询粗估，约 9.4% 的比利时网络用户用 Cloudflare 的解析服务（OpenDNS 不到 1%）。Cloudflare 的公告也写到，有些路由器与传感器出厂时就固定使用 1.1.1.1 这类公共解析服务，持有人可能无法更改。

## 导读观点 {#perspective}

命令列出的三家公共解析服务，在比利时的做法分成依命令封锁与停用两种。我们在意的是，不论哪一种，代价都落在没有参与这场诉讼的用户身上。依命令封锁时，用户少了一个不依命令过滤的选项，被封锁的域名里如果有合法内容也无法打开。停用的影响更广，不看盗播的 1.1.1.1 用户也要更换设置，有些人甚至不知道设备用的是哪一家的解析服务。

不论是只封锁清单上的网站，或在整个国家停用，这些公司都要先从 IP 地址判断查询来自哪个国家。只封锁清单上的网站时，解析服务不返回那些域名的 IP 地址，其他网站照常打开。整国停用时，所有查询都会收到错误响应，只设置 1.1.1.1、没有备用解析服务的设备连跟盗播无关的网站也无法打开。

Google 愿意配合封锁，法院也认定技术上可行。Cloudflare 在公告里不只谈技术，也反对在公共解析服务封锁网站。我们因此认为，停用 1.1.1.1 也包含 Cloudflare 的取舍。

Quad9 也做过类似的取舍，这家公共解析服务已在 2026 年 11 月 24 日停止服务法国的用户（见[此前的导读](https://anoni.net/news/zh-cn/2026/10/quad9-exit-france/){target="_blank"}）。Quad9 在公告里写到，识别法国用户的 IP 定位数据也可以用来只封锁清单上的网站。它没有这样做，因为它认为 DNS 不该用来执行封锁，定位也不精确、会影响其他国家的用户。

在中国大陆，第三方测量项目 GreatFire 把 `https://cloudflare-dns.com`（Cloudflare 加密 DNS 的主机名）判定为被封锁，同一主机名供查询用的 `/dns-query` 网址则标为时好时坏。1.1.1.1 的说明页网址 `https://one.one.one.one` 同样判定为被封锁，但有结论的测试只有 1 次，最后一次测试在 2026 年 11 月 16 日。以上为 2026 年 12 月 28 日的状态，测的是网址，不能用来判断 1.1.1.1 的一般 DNS 查询是否受阻。比利时的情况不同，是解析服务停用或依法院命令封锁。

在比利时、不确定是否正在使用 1.1.1.1 的读者，可以在 2027 年 1 月 9 日之前用浏览器打开 `one.one.one.one/help`，查看“Connected to 1.1.1.1”这一项。检查结果只代表当前的浏览器，路由器、电视与其他联网设备要另外确认。显示 Yes、又没有使用 WARP 或 Zero Trust 的人需要更换 DNS，设置可能在路由器或公司网络。

DNS Belgium 建议改用网络运营商的解析服务，并另外设置一组备用解析服务。代价是查询改由网络运营商处理，五家网络运营商也要依 2025 年 3 月的命令封锁，清单上的网站在封锁期间一样无法打开。
