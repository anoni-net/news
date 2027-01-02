---
title: 伊朗网络过滤的效果与政府对 Starlink 的反制
description: 关注伊朗网络的监测组织 Filterwatch 10 月的报告写到，伊朗政府担心过滤对卫星网络失效，因此转向干扰信号、没收设备与外交施压。网络空间最高委员会秘书宣称已能让 Starlink 终端失效，兼任通信部副部长的基础设施公司首席执行官则表示，通信部的正式立场是现行的过滤政策没有成效。依 2025 年的法律，个人使用未经许可的卫星网络设备可处徒刑。
date: 2026-10-30T00:05:00+08:00
slug: iran-filtering-starlink
categories:
  - censorship
regions:
  - IR
sources:
  - title: "Iran’s Government Fears Its Filtering Is Failing: From the “Blackout” to Declaring War on Starlink"
    url: https://filter.watch/english/2026/10/14/network-monitoring-september-2026-regime-fear-of-filtering-failure/
    publisher: Filterwatch
    date: 2026-10-14
  - title: "AI in the Service of Repression: From Targeted Phishing to Gender-Based Harassment"
    url: https://filter.watch/english/2026/10/15/cyber-threat-intelligence-report-march-to-september-2026/
    publisher: Filterwatch
    date: 2026-10-15
  - title: "برای از کار انداختن استارلینک فقط یکی از فناوری‌هایمان را به کار گرفتیم؛ فناوری‌های دیگری هم داریم"
    url: https://www.zoomit.ir/iran-news/468503-iran-starlink-terminals-shutdown-technology-aghamiri/
    publisher: Zoomit
    date: 2026-10-05
  - title: "اعتراض رسمی ایران به نروژ: برای جلوگیری از ارسال‌های غیرمجاز استارلینک هیچ اقدام موثری نکردید"
    url: https://www.zoomit.ir/iran-news/468499-iran-protests-norway-starlink-activities/
    publisher: Zoomit
    date: 2026-10-05
  - title: Iran protests Norway's inaction over unauthorized Starlink operations
    url: https://www.tehrantimes.com/news/530789/Iran-protests-Norway-s-inaction-over-unauthorized-Starlink-operations
    publisher: Tehran Times
    date: 2026-10-05
  - title: Iran develops countermeasures against Starlink
    url: https://www.tehrantimes.com/news/531050/Iran-develops-countermeasures-against-Starlink
    publisher: Tehran Times
    date: 2026-10-13
  - title: "بازگشت ۹۰ درصد اینترنت بین‌الملل به حالت قبل؛ جزئیات تحریم‌های سایبری"
    url: https://www.mehrnews.com/news/6946660/
    publisher: Mehr News Agency
    date: 2026-09-14
  - title: "معاون وزیر ارتباطات: با فراگیر شدن استارلینک، در بحران بعدی باید برق را قطع کنیم!"
    url: https://gadgetnews.net/1213107/as-starlink-becomes-widespread-we-will-have-cut-off-electricity-next-crisis/
    publisher: Gadgetnews
    date: 2026-10-02
  - title: "دو روایت از استارلینک؛ اختلاف کارشناسی یا تقابل جناحی؟"
    url: https://digiato.com/iran-technology-news/starlink-governance-debate
    publisher: Digiato
    date: 2026-10-07
  - title: "جرم استفاده از استارلینک چیست؟ | چرا نباید استارلینک داشته باشید؟"
    url: https://www.hamshahrionline.ir/news/1010728/
    publisher: Hamshahri Online
    date: 2026-01-17
  - title: Provision of Starlink satellite services in the territory of the Islamic Republic of Iran
    url: https://www.itu.int/en/ITU-R/conferences/RRB/Pages/Starlink.aspx
    publisher: ITU
  - title: Iran
    url: https://radar.cloudflare.com/traffic/ir
    publisher: Cloudflare Radar
  - title: 星鏈Starlink能無痛落地？台灣海纜被切斷成孤島有解？電信管理法三讀通過、外資持股放寬影響多大
    url: https://www.businesstoday.com.tw/article/category/183015/post/202607210017/
    publisher: 今周刊
    date: 2026-07-23
  - title: China Begins Enforcing its Ban on Shipboard Starlink
    url: https://maritime-executive.com/article/china-begins-enforcing-its-ban-on-shipboard-starlink
    publisher: The Maritime Executive
    date: 2026-01-13
  - title: Fines for use of Starlink in Chinese Waters
    url: https://www.steamshipmutual.com/publications/articles/fines-use-starlink-chinese-waters
    publisher: Steamship Mutual
    date: 2026-01-09
authors:
  - anoni-net
---

关注伊朗网络的监测组织 Filterwatch 10 月 14 日的报告写到，伊朗政府担心过滤对卫星网络逐渐失效（Filterwatch 2012 年由伦敦的数字权利团体 Small Media 发起，现在属于 Miaan Group）。依报告的分析，一般的过滤在国内运营商的网络与国际出口执行。Starlink 的终端则直接连上卫星，流量不经过这些地方。政府的回应因此转向干扰信号、没收设备、处罚用户与外交施压，这些罚则与干扰都发生在伊朗境内。

:::figure 政府过滤范围外的卫星连接与处罚风险
依监测组织的分析，一般连接在国内运营商的网络与国际出口受到过滤，卫星连接不经过这些地方。分析认为政府因此转向干扰信号、没收设备与处罚用户。
- `user` 用户
- `filter` 国内网络过滤
- `satellite` 卫星网络
- `internet` 互联网
- `response` 干扰、没收与处罚
:::

伊朗科技媒体 Zoomit 报道，网络空间最高委员会秘书 10 月 5 日宣称，伊朗在伊朗历 Dey 月（约 2025 年 12 月下旬到 2026 年 1 月中旬）的动荡与 1 月全国断网期间以「受控的方式」让 Starlink 终端失效。秘书引用西方网站的报道佐证，也表示伊朗还有其他技术可用。前一天，伊朗外交部召见挪威大使，抗议挪威没有依国际电信联盟（ITU）无线电规则委员会的决定阻止 Starlink 在伊朗境内的未经授权传输。

伊朗官员对成效的说法并不一致。依半官方通讯社 Mehr 9 月 14 日的报道，兼任通信部副部长的基础设施通信公司首席执行官表示通信部的正式立场是现行的过滤政策没有成效，决策也不只在一个部门手中。首席执行官估计 Starlink 在伊朗流量里约 1 Tbps（每秒 1 万亿比特），但占全国流量的份额仍然偏低，国内机构也没有精确的用户数字。首席执行官另说国际流量已回到过去水平的约 90%。

科技媒体 Digiato 转述另一位通信部副部长的警告，持续限制性的政策会把用户推向不依赖国内网络的工具。Gadgetnews 与 Digiato 也引述这位副部长在会议上的话，照这个趋势下一次危机只好断电，因为 Starlink 不再依赖伊朗的网络。

伊朗 2025 年通过《加重间谍与对以色列政权及敌对国家合作危害国家安全与利益的处罚法》，同年 10 月通过宪法监护委员会审查。依 Hamshahri Online 转述的第 5 条，为个人使用而使用、携带、持有、购买、出售或输入未经许可的卫星网络设备（例如 Starlink），处第 6 级徒刑并没收设备（各报道写的刑期年限不一致）。供应、生产、分销与安装属第 5 级徒刑，以对抗体制或间谍为目的且行为人被视为敌对力量时可处死刑。到 10 月 29 日为止，我们查不到依这一条起诉的案例。

## 导读观点 {#perspective}

Digiato 转述的副部长也提到，卫星直连手机的技术若普及，连手机的设备登记（政府验证身份最基本的机制）都会失效。依 Tehran Times 报道的网络空间最高委员会秘书说法，动荡期间约 80% 的 Starlink 数据包被干扰，其余的流量也大多失去作用。秘书也提到 Starlink 在乌克兰等冲突中的使用，表示卫星通信可支持军事指挥与情报搜集。

Filterwatch 访问的一位 NasNet 技术人员（报告把 NasNet 链接到一个以 Starlink 连接为使用场景的路由器配置工具网站）表示，1 月部分地区的丢包率曾高达约 80%，Starlink 更新后降到约 10%。这位技术人员也表示伊朗从未能让 Starlink 在全国完全失效。报告的关键发现引用技术评估，认为全国性的关闭在技术上不可行，正文的依据是这位技术人员的说法。技术人员说的是丢包率，秘书说的是被干扰的数据包比例，两组 80% 的口径未必相同（本文的判断）。

依 ITU《无线电规则》第 18 条与相关决议，发射地球站要取得所在国主管部门的授权。ITU 网站上的委员会页面写到，委员会 3 月认定挪威（Starlink 系统的通知主管部门）的作为不符合义务，但没有权限因此暂停卫星系统的频率指配。6 月底到 7 月初的第 102 次会议再强烈敦促挪威与美国，让运营商立即停止伊朗境内未经授权的发射，也请伊朗尽力识别并停用境内未经授权的终端。

同一页转述，挪威认为规则框架没有明文要求时不愿执行委员会先前的决定，美国则认为委员会逾越了《国际电联组织法》给它的权限。委员会 10 月 26 到 30 日开第 103 次会议，到 10 月 29 日还查不到结果。依 Tehran Times 引述伊朗外交部的说法，伊朗官员在召见挪威大使时提到美国与以色列利用 Starlink 支持干预伊朗的活动。这是伊朗官方的说法，我们没有独立查证，也查不到 SpaceX 与挪威政府对这次召见的公开回应。

Cloudflare Radar 记录的伊朗 HTTP 请求在 10 月 4 日出现一笔流量异常，之后的每日高峰约为 10 月 3 日傍晚高点的四成，再逐日回升到 10 月 17 到 19 日的六到七成（本文在 10 月 29 日查询的约略读数）。Filterwatch 写到同期用户反映 VPN 失效，并提出跟针对规避工具的干扰有关的假设。依 Filterwatch 的记述（附 X 帖子链接），网络分析公司 Kentik 的互联网分析主任确认这次下降只限于 Cloudflare 的网络，分析主任对 Filterwatch 则表示伊朗整体流量约为 1 月 8 日之前的 60%（1 月曾全国断网）。Filterwatch 认为这跟首席执行官 9 月 14 日说的 90% 不一致，不过两者的基准与口径可能不同（本文的推论）。

Filterwatch 同期的另一份报告分析了三个 Android 恶意软件案例，都从一则 Telegram 消息开始，其中一个伪装成 Starlink 与 VPN 工具。报告写到攻击的关键一环是说服对象从官方应用商店以外安装。消息若来自朋友的账号，可能代表账号被盗，但证据不足以确认。

中国大陆查到的规定与执法集中在船舶，依航运媒体 The Maritime Executive 1 月的报道，《海上交通安全法》要求中国管辖范围内的船舶经主管部门许可的岸站或卫星关口站传输数字通信。Starlink 不在核准的运营商名单上。报道写到情节严重的罚款最高 10 万元，并可暂停证照最多三个月。另一组无线电规定最高罚 5 万元，无线电设备用于违法活动时最高 50 万元。

同一篇报道引述船东互保协会的通讯代理 Oasis，宁波港的海事主管部门 2025 年 12 月展开已知第一起针对船舶联网方式的调查。船东互保协会 Steamship Mutual 1 月 9 日的通知也提到，中国主管部门已开始处罚在中国管辖水域使用 Starlink 的船舶。这些是航运业的二手整理，法规原文我们没有核对。陆上个人持有或使用终端的规定与案例我们查不到，也没有找到允许境外低轨卫星服务供个人或企业直接使用的许可。

台湾的修法则以运营商为对象。依今周刊的报道，立法院 7 月 21 日三读通过的《电信管理法》第 36 条修正案规定以卫星通信技术设置公众电信网络的运营商经主管机关审酌国家安全等事项核准后，可以不受外资持股上限等限制。台湾个人持有或使用终端的规定，我们同样查不到，到 10 月 29 日为止也查不到 SpaceX 是否已提出申请。数字发展部部长在审查时则转述 Starlink 曾表示对台湾市场的兴趣不高。

中国境内与海外的读者不需要因为这件事调整使用习惯。Filterwatch 分析的是 Android 的案例，引导对象从官方应用商店以外安装的手法在其他地方也可能出现，好友传来的链接与安装包不一定可信（本文的推论）。

比较各地的做法，可以看卫星网络由谁核准、个人持有终端是否需要许可。政府要求运营商在境内停用终端时，依据的是国内法、ITU 的规则还是运营商的服务条款，也是各地的差别所在。政策想达成的效果也要一起看，过滤与断网的成效有没有独立的测量可以对照官方的说法。
