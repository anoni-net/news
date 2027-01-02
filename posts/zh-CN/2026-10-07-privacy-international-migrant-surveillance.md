---
title: 移民与边境管理的监控技术与争议
description: Privacy International 9 月发布指南，整理各国移民与边境机关使用的 12 类技术，包括手机取证、无人机、GPS 追踪与算法决策。直接受影响的是移民与庇护申请者，普通旅客入境时的指纹与面部查验也属于其中一类。英国、德国、加拿大与欧盟机关的公开文件另外列出了用途与保障机制。
date: 2026-10-07T00:05:00+08:00
slug: privacy-international-migrant-surveillance
categories:
  - surveillance
sources:
  - title: "An Arsenal of Surveillance: A Guide to the Technologies Harming Migrants"
    url: https://privacyinternational.org/report/5866/arsenal-surveillance-guide-technologies-harming-migrants
    publisher: Privacy International
    date: 2026-09-21
  - title: An Arsenal of Surveillance (PDF)
    url: https://privacyinternational.org/sites/default/files/2026-09/An%20Arsenal%20of%20Surveillance_0.pdf
    publisher: Privacy International
  - title: Identitätsmanagement
    url: https://www.bamf.de/DE/Themen/Sicherheit/Identitaetsmanagement/identitaetsmanagement-node.html
    publisher: Bundesamt für Migration und Flüchtlinge
  - title: Search and Rescue
    url: https://www.frontex.europa.eu/what-we-do/operations/search-and-rescue/
    publisher: Frontex
  - title: Immigration bail (version 23.0)
    url: https://assets.publishing.service.gov.uk/media/68514c37f2ccfcfd2f823f5b/Immigration+bail.pdf
    publisher: Home Office
    date: 2026-09-18
  - title: ICO finds the Home Office's pilot of GPS electronic monitoring of migrants breached UK data protection law
    url: https://ico.org.uk/about-the-ico/media-centre/news-and-blogs/2024/03/ico-finds-the-home-office-s-pilot-of-gps-electronic-monitoring-of-migrants-breached-uk-data-protection-law/
    publisher: Information Commissioner's Office
    date: 2024-03-01
  - title: Advanced data analytics to help IRCC officers sort and process temporary resident visa applications
    url: https://www.canada.ca/en/immigration-refugees-citizenship/news/notices/analytics-help-process-trv-applications.html
    publisher: Immigration, Refugees and Citizenship Canada
    date: 2022-01-24
  - title: New Eurodac enters into operation
    url: https://www.eulisa.europa.eu/news-and-events/news/new-eurodac-enters-operation
    publisher: eu-LISA
    date: 2026-06-12
  - title: 为何外国人入境须留存指纹——规范管理 优化服务
    url: http://www.xinhuanet.com/world/2017-08/12/c_129679094.htm
    publisher: 新华网
    date: 2017-08-12
  - title: 入出國及移民法第 91 條
    url: https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=D0080132&flno=91
    publisher: 全國法規資料庫
  - title: 入国・帰国手続＜外国人の上陸手続（入管法第6・7・10・11条）＞
    url: https://www.moj.go.jp/isa/immigration/procedures/zyouriku_00001.html
    publisher: 出入国在留管理庁
  - title: OONI Explorer
    url: https://explorer.ooni.org/chart/mat?probe_cc=CN&since=2026-09-01&until=2026-10-01&time_grain=day&axis_x=measurement_start_day&test_name=web_connectivity&domain=www.privacyinternational.org
    publisher: OONI
  - title: Entry/Exit System (EES)
    url: https://home-affairs.ec.europa.eu/policies/schengen-borders-and-visa/smart-borders/entry-exit-system_en
    publisher: European Commission
authors:
  - anoni-net
---

英国的隐私倡导组织 Privacy International（PI）9 月 21 日发布一份指南，整理各国移民与边境机关使用的 12 类监控技术，从手机取证、无人机、人脸识别到 GPS 追踪与算法决策。内容来自 PI 在 2022 年对各地移民律师、倡导者与组织者做的问卷，报告提醒清单并不完整。直接受影响的是移民、庇护申请者与协助他们的人，普通旅客在各地入境时录的指纹与拍的面部照片，也属于报告整理的生物特征技术。

报告对每一类技术写出运作方式、风险、据报参与的厂商与各地的案例。手机取证是扣押手机后用专门的设备读取内容，照片、联系人与社交账号之外，已删除的内容与照片的拍摄地点也可能被读出来。依报告整理的问卷回复，读出的数据被用来审查庇护申请、评估个人的风险与起诉。报告点名的厂商包括 Cellebrite，引用的 Cellebrite 网站说明写到，它的手机数据提取设备 UFED 能突破加密与其他锁定。

:::figure 手机取证可能读出的数据与用途
移民机关扣押手机后，用专门的设备读取内容。照片、联系人之外，已删除的内容与照片的拍摄地点也可能被读出来。依报告整理的问卷回复，读出的数据用来审查庇护申请等。
- `phone` 被扣押的 手机
- `read` 可能被读出
- `photo` 照片
- `contacts` 联系人
- `deleted` 已删内容
- `place` 拍摄地点
- `review` 审查 庇护申请
:::

GPS 追踪是让当事人佩戴脚镣、智能手表，或随身携带定位设备，有些做法让移民机关随时可以查看佩戴者的位置。报告引用 PI 先前的研究，GPS 的精度看来只能到 10 米左右，卫星信号被高楼反射时误差可能超过 100 米。报告写到，行踪可能因定位误差被误读，当事人因此有被不当拘留或遣返的风险。

报告也写到，多数用在移民案件的算法工具并不公开，外界无法得知官员参与决策的程度。当事人能否有效提出异议也不清楚。

其他类别还包括识别方言以推断来源国的语言识别软件，以及判断年龄的骨骼与牙齿扫描。报告引用批评者的看法，方言的分布不一定与国界一致。报告也写到，骨骼与牙齿的成熟速度并不固定，用扫描判断年龄缺乏科学依据。误判可能让未成年人被当成成年人。

报告 PDF 的封面日期是 2 月，部分内容已经有新进展。报告里写的是欧盟比对庇护申请者指纹的数据库 Eurodac 计划加入面部图像。依运营单位 eu-LISA 的公告，新版 Eurodac 已在 6 月 12 日上线，同时处理指纹与面部图像。

## 导读观点 {#perspective}

PI 的报告写到，手机里的数据可能脱离语境或已经过时，二手或共用的手机甚至可能存着别人的数据。报告也写到，官员与当事人之间权力不对等，可能让当事人的同意失去实质意义。德国联邦移民与难民局（BAMF）的说明页提到，无法用出示证件这类侵扰较小的方式确认身份时，才会读取手机的元数据（metadata，例如拨往哪些国家与 App 的位置数据）找出来源地的线索。说明页也提醒，这些技术工具只是辅助，不取代申请者自己的陈述与专家对全部证据的判断。

根据欧盟边境管理局 Frontex 的说明页，飞机与无人机在欧盟外部边境以外的特定区域巡逻是为了建立预警机制，发现需要救援的船只时会通报负责的国家救援单位。PI 报告引用的研究则发现，空中监视除了吓阻越境，也让人改走更危险的区域与路线。报告也写到，无人机收集的信息可以用来把人推回边境外，妨碍他们申请庇护。

英国内政部 9 月更新的保释指引列出，保释条件要让内政部能与当事人保持联系、降低潜逃的风险，电子监控不得用在未满 18 岁的人身上。依指引，位置轨迹由承包商保管，内政部只在违反保释条件、当事人失联或执法机关提出具体请求等情况下调阅。指引也要求定期复核监控是否仍有必要。PI 的报告则依收到的反馈，写到受追踪的人有压力、失眠与焦虑的情况，设备有时也会造成瘀伤与水泡。

英国的数据保护监管机构 ICO 在 2024 年 3 月认定，内政部对最多 600 名入境者的 GPS 脚镣试点计划违反数据保护法。ICO 认定的问题是内政部没有充分评估侵扰程度，也无法说明试点的必要性。ICO 的公告同时提到，决定哪些措施有必要是内政部的职责。

PI 的报告写到，加拿大在签证申请的各个阶段使用自动化决策，判断的项目包括申请是否完整、申请人是否有风险与申请理由是否真实。加拿大移民部 2022 年 1 月的公告针对境外递交的临时居留签证，提到系统负责分流，让例行案件的处理速度快了 87%。依公告，系统可以认定申请符合资格，但不会拒绝或建议拒绝任何申请。官员也可以推翻系统的资格认定。

据新华网 2017 年 8 月的报道，公安部出入境管理局当年 2 月公告，边检机关分批在对外开放口岸对入境的 14 至 70 周岁外国人留存指纹。中国公民入境日本时，除了法令免除的人，都要提供指纹与面部照片。根据欧盟委员会的说明页，出入境系统（EES）从 2025 年 10 月分阶段启用、2026 年 4 月 10 日全面上线，在 29 个欧洲国家记录非欧盟短期旅客的指纹与面部图像。依台湾的《入出国及移民法》第 91 条，移民署可以在外国人、大陆居民与港澳居民等旅客入出境时收集生物特征，拒绝接受的人可能不获准入境。

多数读者没有需要调整的设置，协助移民或庇护申请者处理法律程序的人可以先读报告的 PDF。报告共 47 页、只有英文，不需要注册就能下载（版权页提到非商业用途可以转载与翻译，需注明出自 PI）。OONI（网络干扰观测项目）9 月 1 日至 30 日在中国境内测量 PI 网站 63 次，58 次未见干扰迹象，没有确认的封锁。报告依 PI 2022 年向移民律师与倡导者发出的问卷整理，列出的是最常见的技术，并不完整。

比较各地的做法时，隐私方面可以问数据保存多久、谁能调阅、当事人能否得知并提出异议。目的方面，可以对照各国机关公开的用途，问技术是否真的让身份核查与签证审查更快、更准。也可以问监控是否达成协助救援或降低潜逃的效果。
