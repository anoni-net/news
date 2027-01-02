---
title: 美国警方的车牌识别与一起逮捕案
description: 美国警方使用的 Flock 车牌识别摄像头 8、9 月接连有新进展。Flock 缩短默认的数据保存期限，参议院小组委员会举行听证，佛罗里达州与得州也限制使用。一位被捕后获不起诉的女性则对州警提起诉讼。做法都在美国境内，其他地方的读者不受直接影响。
date: 2026-10-07T00:00:00+08:00
slug: us-flock-alpr-arrest
categories:
  - surveillance
sources:
  - title: "Engineering and Operations Memorandum No. 26-01: Revocation of General Use Permits for Automated License Plate Readers"
    url: https://fdotwww.blob.core.windows.net/sitefinity/docs/default-source/design/bulletins/eom26-01.pdf
    publisher: Florida Department of Transportation
    date: 2026-08-31
  - title: Joint Statement on Automated License Plate Recognition (ALPR) Technology
    url: https://www.sheriffs.org/wp-content/uploads/2026/08/Final-Joint-Law-Enforcement-Statement-on-ALPR-August-25-2026.pdf
    publisher: National Sheriffs' Association
    date: 2026-08-25
  - title: Flock Updates Privacy, Accountability, Security, and Transparency Safeguards
    url: https://www.flocksafety.com/blog/flock-guardrails-address-lpr-privacy-concerns-and-police-transparency
    publisher: Flock Safety
    date: 2026-08-13
  - title: Complaint, Case No. 6:26-cv-01263 (M.D. Fla.)
    url: https://storage.courtlistener.com/recap/gov.uscourts.flmd.461176/gov.uscourts.flmd.461176.1.0.pdf
    publisher: CourtListener
    date: 2026-06-08
  - title: "The High Crime of “LMAO”: How Cops Are Treating Flock's Mass Surveillance As a Joke"
    url: https://www.eff.org/deeplinks/2026/09/high-crime-lmao-how-cops-are-treating-mass-surveillance-joke
    publisher: EFF
    date: 2026-09-14
  - title: Texas and Florida Step Back from ALPRs
    url: https://www.eff.org/deeplinks/2026/09/texas-and-florida-step-back-alprs
    publisher: EFF
    date: 2026-09-02
  - title: Innocent woman says police use of Flock camera led to 13 days in jail
    url: https://www.foxnews.com/tech/innocent-woman-says-police-use-flock-camera-led-13-days-jail
    publisher: Fox News
    date: 2026-09-09
  - title: Abbott blocks state agencies from spending money on Flock cameras
    url: https://www.texastribune.org/2026/08/28/texas-greg-abbott-flock-cameras-order-state-money/
    publisher: The Texas Tribune
    date: 2026-08-28
  - title: Flock cameras draw bipartisan concerns at Senate hearing
    url: https://rollcall.com/2026/09/23/flock-cameras-draw-bipartisan-concerns-at-senate-hearing/
    publisher: Roll Call
    date: 2026-09-23
  - title: Pinal County sheriff accuses Flock of ‘dishonesty’ about its cameras
    url: https://cronkitenews.azpbs.org/2026/09/24/flock-dishonesty-pinal-sheriff/
    publisher: Cronkite News
    date: 2026-09-24
  - title: 警察職權行使法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0080145
    publisher: 全國法規資料庫
  - title: 運用科技執法查扣車輛之問題探討
    url: https://www.ly.gov.tw/Pages/Detail.aspx?nodeid=6590&pid=217015
    publisher: 立法院
    date: 2022-01-26
  - title: 中华人民共和国个人信息保护法
    url: http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html
    publisher: 中国人大网
    date: 2021-08-20
regions:
  - US
authors:
  - anoni-net
---

美国参议院的一个小组委员会 9 月 23 日针对 Flock Safety 的车牌识别网络举行听证。出席作证的一位女性曾被逮捕，案情涉及车牌识别的记录，后来检方决定不起诉。车牌识别摄像头（ALPR）会自动拍下经过的车辆，记下车牌、时间和地点，警察之后可以查某辆车去过哪里。中国的《个人信息保护法》限定公共场所的图像采集设备只能用于维护公共安全，台湾的交通执法也用车牌识别系统，台湾立法院 2022 年的一份研究报告讨论过这些数据能不能挪作他用。

美国的数字权利组织 EFF 向各地机关申请公开 Flock 系统的查询记录，9 月 14 日发表分析。警察查询时应该填写原因，EFF 找到的记录里有 `LOL`（大笑）、`idk`（不知道）、`TBD`（待定）或乱按键盘的字符串。其中 30 多个机关以 `TBD` 为原因查询了 6,300 多次。

:::figure 美国车牌识别记录的警方查询与填写原因
摄像头自动记下经过车辆的车牌、时间和地点，警察之后可以查询。警察查询时应该填写原因，EFF 找到的记录里，部分只填 TBD（待定）。
- `car` 你的车
- `camera` 车牌识别 摄像头
- `log` 车牌、时间 和地点
- `police` 警察查询
- `reason` 部分原因 只填待定
:::

据 Texas Tribune 报道，得州州长 8 月 27 日晚间下令州政府机关暂停资助 Flock 摄像头。佛罗里达州交通部 8 月 31 日发出备忘录，要求 30 天内拆除州公路上的车牌识别器，之后也不再核发设置许可。据 EFF 的整理，佛州市区道路和私人土地上的摄像头不在范围内，得州的地方机关也仍可用其他经费设置。

出席听证会的女性，是因 2025 年 10 月佛州州际公路 I-4 的一起肇事逃逸被捕，事故造成三人死亡。据她向联邦法院提交的起诉状，Flock 摄像头在事故前两分钟拍到她的黑色 Dodge Durango 往东行驶，位置在事故地点西边约三英里。按起诉状以时间和距离的推算，事故发生时她已经往东开过事故路段。州警扣押她的车，2026 年 4 月以包括三项车祸致死罪在内的八项重罪逮捕她，她在看守所待了 13 天。

检方 5 月 22 日决定不起诉她，执法机关随后逮捕另一位女性，检方指控这位女性驾驶的是一辆暗红色的 Durango。当事人 6 月对两位负责调查的州警提起联邦民权诉讼，指控州警在逮捕令的宣誓书和出庭证词声称她的车有损伤。她也指控州警在宣誓书里没有提到一通 911 报警电话，报警人描述的是暗红色的 Durango，还报出部分车牌。截至 10 月 1 日，读不到两位州警对这些指控的回应，佛州公路巡逻队也没有回复 Fox News 的询问。

## 导读观点 {#perspective}

据 Flock 8 月 13 日的公告，系统用机器学习模型识别各州的车牌样式，每条结果附上可信度的分数。可信度低的结果不会向警察发出警报。据 Texas Tribune 报道，Flock 的摄像头除了车牌也记录品牌、车型和颜色，加入 Flock 全国查询计划的机关可以从各地查询彼此的数据。Flock 在同一份公告把建议和默认的保存期限从 30 天改为 7 天，现有客户可以维持原来的设置。

十个执法团体 8 月 25 日的联合声明提到，车牌识别提供调查线索但不确立有罪，采取执法行动前必须先核实。据 Flock 给 Fox News 的声明，摄像头不负责指认加害者或决定逮捕，这起案子的记录也准确显示当事人的车在事故前两分钟位于三英里外。佛州公路巡逻队的专责小组后来应检方要求检查她的车，没有发现碰撞痕迹。当事人受访时把问题归到警方如何解读摄像头的数据。

EFF 的文章提到，Flock 在 2025 年底把查询原因从自由填写改成下拉菜单，选了哪个选项也不必证明与实际用途相符。EFF 询问的机关里，有的回复已告诫警员或改为要求填写案号，也有警长办公室回复以 `idk` 为原因的查询都对应到正在进行的调查。据 Flock 的公告，年底前每次查询都要填写案件编号。系统也会自动找出异常的查询，交给各机关的管理员检查。

据执法团体的联合声明，跨辖区共享和查询对找人、找嫌犯很重要，应该用访问控制、审计和问责来规范。Flock 在给亚利桑那州一位县警长的信里主张，固定式摄像头在特定时刻拍下公共道路上清晰可见的车辆，不违反宪法第四修正案（禁止不合理搜查和扣押的条款）。EFF 的文章则提到，警察查询手机位置记录要向法官申请令状（warrant），查询车牌识别数据库则不需要。公益律师事务所 Institute for Justice 9 月发布修订的示范法案（供各州立法参考的条文范本），多数情况下要先取得令状才能查询历史位置数据，事务所出席听证会的法律顾问表示这不会妨碍寻找失踪儿童或被盗车辆。

佛州交通部的备忘录把撤除的理由写成部署数量急剧增加，加上滥用的报告、数据隐私的疑虑和监控计划。据 Flock 给 Texas Tribune 的声明，这项技术协助侦破重大犯罪、寻找失踪者和找回被盗车辆，Flock 的公告也提到 7 月检测到超过 1,000 名失踪者和 2 万多辆被盗车辆。亚利桑那州一位县警长 8 月终止了与 Flock 的合同，在听证会作证时表示，公司对新机型有没有使用 AI 的说明与实际不符。县里反走私小组的车辆和拖车仍使用非 Flock 的车牌识别器。

中国的《个人信息保护法》把行踪轨迹列为敏感个人信息，只有在具有特定目的和充分必要性时才能处理。在公共场所安装图像采集、身份识别设备须为维护公共安全所必需，收集的信息只能用于维护公共安全。国家机关履行法定职责时要依照法定权限和程序处理个人信息，并负有告知义务，但告知会妨碍履行职责时除外。美国的争论集中在查询前要不要由法官核准，这部法律则从用途限制与法定权限着手。

台湾的《警察职权行使法》允许警察在犯罪常发生或可能发生的公共场所用监视器或其他科技工具收集数据，除了调查需要保存的以外，最晚一年内销毁。台湾立法院 2022 年 1 月的一份研究报告把车牌号码列为可间接识别的个人数据，并检讨行政执行署与警察合作、在苏花改公路用车牌识别系统拦截查扣欠缴罚款车辆的试点。报告的结论是，交通执法的系统要改作其他用途，应该先修法写明目的与要件。和美国的令状之争相比，这份报告着重在数据能不能挪作他用。

在美国生活的读者可以查所在地的警察机关有没有公开 Flock 的透明度页面。据 Flock 的公告，已有超过 1,500 个机关公开，页面以机关自己的说明列出政策、保存期限、共享对象和查询活动。页面由各机关自行决定是否公开，没有公开的机关就查不到。

中国境内和其他地方的读者没有需要调整的设置。之后可以留意佛州民事诉讼的调解与审理进展、参议院小组委员会主席 8 月宣布的调查，以及 Flock 承诺年底前强制采用的案件编号与异常查询检测是否落实。

比较各地的做法时，隐私方面可以问查询是否需要法官核准、记录保存多久。问责方面可以问查询记录有没有人审计、滥用能不能被发现。治安方面可以问系统实际协助找到多少失踪者和被盗车辆，以及撤除之后的破案情况有没有改变。
