---
title: 20 款隐藏摄像头检测 App 的实测结果
description: 电子前哨基金会（EFF）用两个隐藏摄像头测试 20 款标榜能检测的手机 App，能找到两个的很少，EFF 一款都不推荐。受测的 App 在测试当时多半有四颗星以上的评分，多数功能要订阅才能使用。
date: 2027-01-09T00:00:00+08:00
slug: hidden-camera-apps
categories: [security]
sources:
  - title: "We Tested 20 Apps That Claim to Find Hidden Cameras: They Were Confusing, Often Unreliable, and Sometimes Useless"
    url: https://www.eff.org/deeplinks/2026/12/we-tested-20-apps-claim-find-hidden-cameras-they-were-confusing-often-unreliable
    publisher: EFF
    date: 2026-12-06
  - title: "Apps for Detecting Hidden Cameras Generally Don't Work, EFF Report Finds"
    url: https://www.eff.org/press/releases/apps-detecting-hidden-cameras-generally-dont-work-eff-report-finds
    publisher: EFF
    date: 2026-12-07
  - title: "All Devices Detector finder - Apps on Google Play"
    url: https://play.google.com/store/apps/details?id=com.monystudio.detectorhiddendevices&hl=en
    publisher: Google Play
  - title: "Deceptive Behavior - Play Console Help"
    url: https://support.google.com/googleplay/android-developer/answer/9888077
    publisher: Google
  - title: App Review Guidelines
    url: https://developer.apple.com/app-store/review/guidelines/
    publisher: Apple
    date: 2026-10-16
  - title: 機關安全維護宣導-防針孔攝影機偷拍有撇步
    url: https://www.sanchong.police.ntpc.gov.tw/cp-440-24568-17.html
    publisher: 新北市政府警察局三重分局
    date: 2016-06-09
  - title: 反偷拍預防
    url: https://www.2spc.npa.gov.tw/ch/app/data/view?module=publicizearea&id=2073&serno=78025fcd-2bea-4381-9cc5-6d48670c0613
    publisher: 內政部警政署保安警察第二總隊
    date: 2020-11-06
  - title: Information For Survivors
    url: https://stopstalkerware.org/stalkerware-detection-removal-and-prevention/
    publisher: Coalition Against Stalkerware
  - title: 公共安全视频图像信息系统管理条例
    url: https://www.gov.cn/gongbao/2025/issue_11866/202502/content_7004054.html
    publisher: 中国政府网
    date: 2025-01-13
authors:
  - anoni-net
---

担心旅馆或出租屋有隐藏摄像头的人，在 App 商店可以找到不少标榜能检测的 App。美国的数字权利组织电子前哨基金会（EFF）2026 年 12 月公布实测结果，用两个隐藏摄像头测试 Android 与 iOS 各 10 款热门的 App，能找到两个的很少。因为表现太不稳定，EFF 一款都不推荐。

有 App 在两个摄像头都通电运行时，画面上仍明确显示没有找到。这两个摄像头分别藏在电源插线板与闹钟里，EFF 在自己的办公室测试全部的 App，iOS 的 10 款另外在一处住宅重测。测试只用了两个摄像头，换成其他型号或环境，结果可能不同。

受测的 App 几乎都会扫描 Wi-Fi 或蓝牙上的设备，有些另外用手机镜头或红外线寻找，也有几款使用磁力计（手机里测量磁场的传感器）。多数 App 只是把连接中的设备列出来，哪一个是摄像头仍要用户自行判断。

| 检测方式 | EFF 测试的结果 |
|---|---|
| Wi-Fi 扫描 | 有些 App 把几乎每台设备标成不明或可疑，两款 iOS App 曾明确指出摄像头 |
| 蓝牙扫描 | 列出数十台设备，数量每几秒变动，插拔摄像头时也没有稳定的变化 |
| 镜头与红外线 | 三款在关灯后稳定找到其中一个，也有 App 把键盘上的数字 6 标成可能的摄像头 |
| 磁力计 | 受测的 App 全部无效，读数跟房内其他电器无法区分 |

EFF 认定两个都检测到的，只有一款 Android App，而且找到第二个时的画面跟 App 自己的说明不同。一款 iOS App 两个都至少找到过一次，但结果并不稳定。

商店的评分无法反映上述落差，测试当时 20 款里有 17 款的评分在 4.0 以上，许多用户却在评论里写完全没有用。App 多半可以免费下载，但多数功能要订阅才能使用。有两款 Android App 免费，其中一款也检测到一个摄像头，可见付费的不一定比免费的有效。

## 导读观点 {#perspective}

还没有检查的人知道自己不确定，看到画面显示没有找到的人可能就不再留意，所以我们认为付费买到的安心可能比没有检查更危险。EFF 也担心，家里有摄像头、App 却没有找到时，用户可能因为虚假的安全感而陷入更糟的处境。

EFF 特别提到遭受亲密伴侣暴力的人，摄像头可能就藏在自己家里。我们在[伴侣与家人之间的数字暴力](https://anoni.net/news/zh-cn/2026/12/tech-abuse/)那篇导读写过，手机没有收到不明追踪器的通知，不代表身上没有追踪器。从 EFF 的结果来看，检测摄像头的 App 也一样，没有找到不代表没有。

Google Play 与 App Store 都禁止 App 误导用户，也要求说明准确反映实际的功能，Google Play 另外不允许 App 宣称无法实现的功能。要用这些规定处理检测摄像头的 App 并不容易，因为有几款确实找到其中一个摄像头，开发者也可能在说明里写了限制。EFF 认定两个都检测到的那款，Google Play 页面上写着可以立即检测隐藏的设备，也写着不保证结果、没有警示不代表没有隐藏的设备（2026 年 12 月 30 日查证）。用户付费之前，很难从这样的说明判断效果。

我们认为商店应该要求这类 App 证明效果，因为用户能参考的评分也没有反映 EFF 测到的问题。测试要用哪些摄像头与环境，需要商店先制定标准。Apple 对健康测量已经有类似的要求，宣称准确度的 App 要披露数据与方法，无法验证就不予通过审核。

投宿时想自行检查，可以照台湾新北市警方的提醒先看面对床位的设备与摆设，再看台湾警政署保安警察第二总队列为可能藏匿位置的时钟、镜子与空调出风口等处。EFF 认为要把每件物品都用手机拍过一遍并不实际。即使自行检查后没有发现，也不能确定没有摄像头。在住宿的地方发现摄像头时，保安警察第二总队的建议是保持冷静，立即报警并提供相关资料。

在中国大陆，旅馆、宾馆、民宿等经营接待食宿场所的客房或者包间内部禁止安装图像采集设备，这是 2025 年 4 月 1 日起施行的《公共安全视频图像信息系统管理条例》的规定。对这些地方负有经营管理责任的单位或者个人应当加强日常管理和检查，发现这类设备要立即报告所在地公安机关处理。有关单位或者个人发现有人违规安装，也可以向公安机关举报。公安机关会没收违规安装的设备、删除收集的视频图像信息，对个人并处 5000 元以上 1 万元以下罚款，对单位则是 1 万元以上 2 万元以下。

怀疑是伴侣或家人安装时，先想好如何保障安全再处理。反跟踪软件联盟（Coalition Against Stalkerware）提醒，移除手机里的跟踪软件可能被对方察觉、让暴力升级。依这个道理推想，拆除摄像头也可能有同样的风险。
