---
title: App Store 上架约半年的间谍软件 UltraMob 与 iPhone 的权限授权
description: 一款被研究者形容为伪装成电信工具的间谍软件，iOS 版从 4 月起在 App Store 上架，研究者通报后 Apple 在 10 月 7 日下架。传播对象是意大利的用户，研究者没有找到受害者。它用看似正常的功能请求麦克风、位置、联系人与相册的权限，系统更新只能挡下其中读取 WhatsApp 的一段，只装需要的 App、检查权限与向 Apple 举报是读者这一端能做的事。
date: 2026-12-08T00:00:00+08:00
slug: appstore-spyware
categories: [mobile]
regions: [IT]
sources:
  - title: "UltraMob: Android and iOS Spyware framework"
    url: https://osservatorionessuno.org/blog/2026/11/ultramob-android-and-ios-spyware-framework/
    publisher: Osservatorio Nessuno
    date: 2026-11-30
  - title: Government Malware Was Just Sitting on the Apple App Store for Months
    url: https://www.404media.co/government-malware-was-just-sitting-on-the-apple-app-store-for-months/
    publisher: 404 Media
    date: 2026-11-30
  - title: Spyware From an Italian Surveillance Firm Sat on Apple’s App Store for Months
    url: https://gizmodo.com/spyware-from-an-italian-surveillance-firm-sat-on-apples-app-store-for-months-2000847468
    publisher: Gizmodo
    date: 2026-12-01
  - title: For months, malware stayed on Apple’s App Store
    url: https://freedom.press/digisec/blog/for-months-malware-stayed-on-apples-app-store/
    publisher: Freedom of the Press Foundation
    date: 2026-12-02
  - title: App Storeで見つかったスパイウェアUltraMobについてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/12/04/172241
    publisher: piyolog
    date: 2026-12-04
  - title: Maintaining a safe App Store experience
    url: https://support.apple.com/en-us/122712
    publisher: Apple
    date: 2026-09-17
  - title: About App Privacy Report
    url: https://support.apple.com/en-us/102188
    publisher: Apple
    date: 2025-12-19
  - title: 公安部网安局：警惕仿冒教育培训类App的手机木马病毒
    url: https://m.bjnews.com.cn/detail/1783669220169821.html
    publisher: 新京报
    date: 2026-07-10
authors:
  - anoni-net
related:
  - title: 手机隐私设置逐步指引
    url: https://anoni.net/docs/zh-cn/tools/phone-privacy-settings/
---

一款被研究者形容为伪装成电信工具的间谍软件在 App Store 上架约半年，它用看似正常的功能向用户请求麦克风、联系人与相册等权限。意大利数字权利团体 Osservatorio Nessuno 的报告把它命名为 UltraMob，iOS 版的 App 叫“MySupport”，研究者通报之后已由 Apple 下架。App 与钓鱼页都对应意大利的电信运营商，研究者把它归因于一家意大利的间谍软件厂商，其他地方的读者要留意它取得权限的手法。

依研究者的描述，MySupport 号称能检查基站信号、通话质量与网速，再用几项看似正常的功能请求权限。“音频测试”播放一段念出数字的声音、请用户复述，借此取得麦克风，“清除重复的联系人”与“清除重复的照片”则用来取得联系人与相册。App 里的间谍程序要等用户输入“Pro”版的兑换码并运行一个 iOS 快捷指令（Shortcuts，由一连串动作组成的自动化流程），才会启动并连上运营者的服务器。研究者认为这个机制是为了避免每个下载的人都被感染，只对特定对象启动，兑换码可能由运营者用电话或短信另外交给对方。

间谍程序收到运营者的指令后开始录音，App 退到后台或手机锁定时继续录。手机解锁时录音停止，Gizmodo 的报道写到，解锁时停止录音是为了不让用户看到橙色的麦克风指示灯。间谍程序也持续记录位置，并把全部联系人与相册里的照片与视频传回运营者。最后一版加入读取 WhatsApp 聊天数据库的程序，利用的是一个已经公开的 iOS 漏洞，Gizmodo 的报道写到更新到最新版的 iPhone 不受这段漏洞利用影响。

:::figure 系统更新后 UltraMob 仍可取得的数据
更新到最新版的 iPhone 可以挡下读取 WhatsApp 的漏洞利用。用户已经同意权限、App 也被启用时，录音、位置、联系人与相册仍会被取得，所以更新之外还要检查权限。
- `chats` WhatsApp 对话
- `blocked` 更新系统后挡下
- `granted` 你同意的权限
- `mic` 麦克风
- `place` 位置
- `contacts` 联系人
- `photos` 相册
- `spyware` 间谍软件
:::

## 导读观点 {#perspective}

兑换码与快捷指令缺其中一项，间谍程序就不会启动，所以下架后仍留在手机里的 App 没有运营者另外给的兑换码就没有作用。Gizmodo 引用的市场估计是下载次数少于 5,000 次，对多数读者来说风险较低。研究者没有找到受害者，是否有人被监控目前并不清楚。

新闻自由组织 Freedom of the Press Foundation（FPF）给每个人的建议是只装需要的 App、把不使用的 App 删掉、看过一次 App 的权限，并尽快安装系统更新。系统更新修补的是漏洞，用户按下同意的权限不在修补的范围内，所以更新只能挡下读取 WhatsApp 数据的那一段。用户已经授权、App 也被启用的话，录音、位置、联系人与相册仍会被取得。

研究者给担心自己成为目标的人列出的检查，是“设置”中的“隐私与安全性”里哪些 App 取得麦克风、联系人、照片与位置，以及“快捷指令”App 里有没有不是自己创建的快捷指令。同一页的 App Privacy Report 从 iOS 15.2 起内置，开启之后会记录各 App 访问麦克风、位置等数据的次数与时间。我们依研究者描述的录音方式推想，在后台访问麦克风的 App 可能会出现在记录里，Apple 与研究者都没有提过这个用法。记录要开启之后才开始，开启之前的访问无法查到。

依研究者的描述，单看 App Store 上的截图可能无法看出 MySupport 的异状。照这点推想，审核人员试用时看到的也可能只是一款工具 App。依 Gizmodo 转述 Apple 给 404 Media 的回复，Apple 查出 App 含有未披露就收集用户数据的隐藏代码，在 10 月 7 日以违反规范为由下架。运营者以仿冒电信运营商、乐透等网站的钓鱼页诱导用户手动安装 UltraMob 的 Android 版，没有经过 Google Play，iOS 版则通过了审核。

拒绝来路不明 App 的高风险权限请求，中国大陆的预警也是这个建议。新京报 7 月 10 日报道了公安部网络安全保卫局的预警，预警的内容是请民众一律拒绝仿冒教育培训类 App 的 Android 木马提出的设备管理器、后台运行与无障碍功能权限请求。MySupport 的 iOS 版则是从 App Store 安装，iPhone 用户同样适用上文的权限检查。

检查时发现可疑迹象，或曾被要求输入兑换码、运行来路不明的快捷指令的人，研究者建议可以的话先不要删掉 App。保留手机能让专业人员做取证，也能留下滥用的记录。可以联系的支持组织包括非营利组织 Access Now 的数字安全求助专线，本站介绍 [Apple 威胁通知](https://anoni.net/news/zh-cn/2026/10/apple-threat-notifications/){target="_blank"}时提到过。在 App Store 遇到可疑的 App，也可以到 `reportaproblem.apple.com` 向 Apple 举报，Apple 的说明页写到查出是恶意的 App 会被下架。
