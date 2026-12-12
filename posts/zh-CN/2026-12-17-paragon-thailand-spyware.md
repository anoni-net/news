---
title: 泰国反对党领袖 iPhone 上的 Paragon 间谍软件与五次入侵
description: Citizen Lab 12 月 10 日公布，泰国反对党领袖的 iPhone 被 Paragon 的间谍软件入侵，间谍软件的部分功能设定成在重启与 iOS 更新之后继续运行。多数人从未成为这类攻击的目标，收到 Apple 威胁通知的人可以开启锁定模式并寻求专业协助。
date: 2026-12-17T00:00:00+08:00
slug: paragon-thailand-spyware
categories: [surveillance]
regions: [TH]
sources:
  - title: Thai Opposition Leader Hacked With Paragon Spyware During 2026 Elections
    url: https://citizenlab.ca/research/thai-opposition-leader-hacked-with-paragon-spyware-during-2026-elections/
    publisher: The Citizen Lab
    date: 2026-12-10
  - title: "Researchers find novel Paragon spyware allowing unique ‘persistent’ snooping"
    url: https://therecord.media/researchers-find-novel-paragon-spyware-persistent-snooping-thailand
    publisher: The Record
    date: 2026-12-10
  - title: '"Paragon Solutions" ผู้ผลิตสปายแวร์ตัวล่าสุดที่ใช้เจาะข้อมูลผู้นำฝ่ายค้าน'
    url: https://www.ilaw.or.th/articles/60206
    publisher: iLaw
    date: 2026-12-10
  - title: Italian prosecutors confirm journalist was hacked with Paragon spyware
    url: https://techcrunch.com/2026/03/05/italian-prosecutors-confirm-journalist-was-hacked-with-paragon-spyware/
    publisher: TechCrunch
    date: 2026-03-05
  - title: About Apple threat notifications and protecting against mercenary spyware
    url: https://support.apple.com/en-us/102174
    publisher: Apple
    date: 2026-08-13
  - title: About Lockdown Mode
    url: https://support.apple.com/en-us/105120
    publisher: Apple
    date: 2026-09-14
  - title: 關於「封閉模式」
    url: https://support.apple.com/zh-tw/105120
    publisher: Apple
    date: 2026-09-18
  - title: Digital Security Helpline
    url: https://www.accessnow.org/help/
    publisher: Access Now
  - title: mvt-project/mvt
    url: https://github.com/mvt-project/mvt
    publisher: GitHub
  - title: 关于“锁定模式”
    url: https://support.apple.com/zh-cn/105120
    publisher: Apple（中国）
    date: 2026-09-18
  - title: Improve device security with Advanced Protection for Android
    url: https://support.google.com/android/answer/16339980?hl=en
    publisher: Google
authors:
  - anoni-net
related:
  - title: 恶意软件的防范与处理
    url: https://anoni.net/docs/zh-cn/tools/malware/
  - title: 手机隐私设置逐步指引
    url: https://anoni.net/docs/zh-cn/tools/phone-privacy-settings/
---

担心手机被装了间谍软件时，最常听到的建议是更新系统、重启手机。多伦多大学的研究机构 Citizen Lab 在 12 月 10 日公布，泰国反对党领袖的 iPhone 在 2026 年被间谍软件公司 Paragon 的产品入侵，外发消息等部分功能设定成在重启与 iOS 更新之后继续运行。Apple 的说明页写多数人从未成为这类攻击的目标，iPhone 的锁定模式（Lockdown Mode，iOS 16 起提供的强化防护）是为因身份或工作而可能被个别锁定的极少数人设计。其他人仍应持续更新系统，更新会修补攻击者用来入侵的已知漏洞。

当事人的手机在 2 月大选前后被入侵两次，之后到 6 月又有三次，时间都贴近选举、国会开议这类政治时刻。Citizen Lab 研判 2 月最初的入侵经由一项 Apple 的服务，Apple 之后的修改已经缓解了这条入侵途径。Citizen Lab 应当事人的要求分析手机，并在他同意之后公开结果。

3 月到 6 月的三次入侵，都利用了 2 月的感染在操作系统文件里留下的改动。报告的解读是，间谍软件可能修改了操作系统，方便日后再次入侵。Citizen Lab 也研判，攻击者可能从 2 月起一直对手机保有某种程度的访问，直到 Citizen Lab 在 11 月开始收集取证数据为止。收集之后，手机也可能仍在感染。

Citizen Lab 不指认是哪一个 Paragon 客户发动攻击。辨识这次感染的迹象，先前在意大利的案件里已经被 Citizen Lab 判定出自 Paragon。Paragon 的母公司 RedLattice，没有回复 The Record 的询问。

## 导读观点 {#perspective}

系统更新修补攻击者用来进入手机的漏洞，重启则会清掉只在内存里运行的程序。从报告的描述来看，Paragon 的间谍软件有部分功能设定成在这两个步骤之后继续运行。所以更新能补上入口，已经留在手机上的部分却可能还在。数字权利组织 Access Now 的法律顾问向 The Record 表示，这些常见做法可能不足以清除 Paragon 的间谍软件，报告本身则没有对手机能否清除下结论。

Paragon 的间谍软件能利用 iOS 内置的功能，持续上传通话记录与端到端加密通讯软件的消息。端到端加密保护的是传送途中的消息，消息到了手机上就会解密显示。手机本身被入侵时，间谍软件可以在这一端读取内容。

Apple 的威胁通知是个别用户被这类间谍软件锁定时发出的警示，不会要求点任何链接。说明页列出的步骤包括开启锁定模式，以及向 Access Now 全年无休的数字安全求助专线寻求协助。开启锁定模式之后多数消息附件会被拦下、部分网站可能无法正常运行，但能否防住这次的攻击，到我们查证的 12 月 12 日还没有公开的数据。Access Now 的专线支持十种语言，其中没有中文，需要改用英文或其他支持的语言联系。

国际特赦组织的 Security Lab 发布的取证工具 MVT（Mobile Verification Toolkit），用来在当事人同意下检查手机上有没有已知间谍软件的迹象。MVT 的说明里也写到，只靠公开的入侵迹象无法判定一部手机是干净的。自行扫描没有发现异常，不代表手机没有被入侵。

Apple 中国官网的“锁定模式”说明页与 Android 进阶保护的说明页都没有注明地区限制，进阶保护的功能包括封锁未知来源的安装，以及手机锁定超过 72 小时后自动重启。在中国大陆购买的手机能否开启，可以直接到手机设置里查看有没有这些选项。

Citizen Lab 的调查到 12 月 10 日仍在进行。之后若 Apple 在 iOS 更新的说明里列出对应的漏洞，读者可以对照自己手机的版本。
