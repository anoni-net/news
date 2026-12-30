---
title: 印度通讯 App 的 SIM 卡绑定要求
description: 印度电信部要求 WhatsApp、Telegram、Signal 等使用印度手机号注册的主要通讯 App，从 2027 年 1 月 1 日起确认注册手机号的 SIM 卡在手机里。既有账号由 App 检查，无法完成绑定的可能分阶段受到限制，最后被登出。照这个范围推论，用其他地方的手机号注册的账号不受影响。
date: 2026-12-25T00:00:00+08:00
slug: india-sim-binding
categories: [mobile]
regions:
  - IN
sources:
  - title: SIM binding directions to messaging app providers effective from 1.1.2027
    url: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2348812
    publisher: Press Information Bureau
    date: 2026-12-12
  - title: DOT's directions for SIM binding for prevention of misuse of telecommunication identifiers for ensuring telecom cyber security
    url: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2197146
    publisher: Press Information Bureau
    date: 2025-12-01
  - title: sim-binding-walk-back-direction.txt
    url: https://www.medianama.com/wp-content/uploads/2026/12/sim-binding-walk-back-direction.txt
    publisher: MediaNama
  - title: SIM binding starts on 1 January 2027. DoT has not published the directions that require it.
    url: https://internetfreedom.in/sim-binding-starts-on-1-january-2027-dot-has-not-published-the-directions-that-require-it/
    publisher: Internet Freedom Foundation
    date: 2026-12-16
  - title: Exclusive-India backs down from SIM-binding rule for WhatsApp and others after industry pushback
    url: https://www.thestar.com.my/tech/tech-news/2026/12/10/india-drops-plan-mandating-whatsapp-other-apps-to-link-sim-card-or-app-will-stop-working
    publisher: Reuters（The Star 转载）
    date: 2026-12-10
  - title: WhatsApp's biggest market is becoming its toughest test
    url: https://techcrunch.com/2025/12/14/whatsapps-biggest-market-is-becoming-its-toughest-test
    publisher: TechCrunch
    date: 2025-12-14
  - title: SubscriptionManager
    url: https://developer.android.com/reference/android/telephony/SubscriptionManager
    publisher: Android Developers
  - title: Frequently Asked Questions
    url: https://getsession.org/faq
    publisher: Session
  - title: simplex-chat/simplex-chat
    url: https://github.com/simplex-chat/simplex-chat
    publisher: GitHub
  - title: 行動寬頻業務管理規則
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=K0060091
    publisher: 全國法規資料庫
  - title: Real-name Registration Programme for Subscriber Identification Module (SIM) Cards
    url: https://www.ofca.gov.hk/en/consumer_focus/guide/hot_topics/sim_registration/index.html
    publisher: 通訊事務管理局辦公室
  - title: 互联网用户账号信息管理规定
    url: https://www.gov.cn/zhengce/zhengceku/2022-06/28/content_5698179.htm
    publisher: 中国政府网
    date: 2022-06-28
authors:
  - anoni-net
---

用手机号注册通讯 App 时，通常只在开设账号时收一次短信验证码，之后换掉 SIM 卡也能继续使用。印度电信部要求 App 改为持续确认注册手机号的 SIM 卡在手机里，从 2027 年 1 月 1 日起生效。要求的对象是 WhatsApp、Telegram、Signal 等使用印度手机号注册的主要通讯 App。照这个范围推论，用台湾、香港等其他地方的手机号注册的账号不受影响。

从 1 月 1 日起，新账号要完成 SIM 卡绑定才能创建，12 月 31 日以前已有的账号则由 App 自动检查。要求出自电信部 2025 年 11 月的指令，期限曾经延后。路透社 12 月 10 日报道印度在业界反对后退让，放宽的是既有账号的处理方式，绑定的要求没有取消。

既有账号会逐步处理，手机是双卡、没有插 SIM 卡或插着别张 SIM 卡时，用户可能会在 App 里收到通知。经过协助仍无法绑定的账号，服务商可以分阶段限制使用，给过充分机会后再登出。被登出的用户符合绑定条件后，可以重新登录。

:::figure 2027 年起印度手机号账号的 SIM 卡检查
要求的对象是通讯 App 上用印度手机号注册的账号，其他地方的手机号不在范围内。注册手机号的 SIM 卡在手机里就能继续使用，经过协助仍无法绑定的账号可能分阶段受到限制，最后被登出。
- `you` 你
- `other` 其他地方的手机号
- `exempt` 不在范围
- `indian` 印度手机号
- `check` SIM 卡在手机里
- `continue` 继续使用
- `unbound` 仍无法绑定
- `limited` 限制、登出
:::

换手机时，从检查的条件来看，注册手机号的 SIM 卡要跟着移到新手机。出国时 SIM 卡留在手机里漫游，依 2025 年的新闻稿不受影响。换上当地 SIM 卡的人可能会收到通知，因为手机里已经不是注册的那张卡。到 12 月 22 日，电信部没有另外说明这种情形如何处理。

电脑上的网页版连接到有 SIM 卡的手机后，可以继续使用，电脑不必有 SIM 卡。先前报道过的网页版每 6 小时登出一次，依印度的数字权利组织 Internet Freedom Foundation（IFF）转述，政府 2026 年 4 月答复国会时已改成依风险判断。

还不确定的是，电信部 12 月 10 日给服务商的函里另外几项做法是否适用。函里要求至少每 24 小时检查一次，在印度境外首次注册、从有风险的地点登录时另外检查，检查出风险时网页版要立即登出。检查与通知都没有结果时，服务商可以在其他用户的画面上明显标示与这类账号的往来，提醒对方留意风险。

12 月 12 日的新闻稿没有写到这些做法，函的内容则依 MediaNama 张贴的转录（来自一名记者公开的副本）。IFF 的文章写道，没有人告知用户与服务商，新闻稿与函以哪一份为准。

## 导读观点 {#perspective}

Android 的 App 取得读取手机状态的权限后，可以向系统查询手机里有哪些启用中的 SIM 卡。Android 的开发文档提醒，系统提供的手机号不一定正确，用在安全相关的用途时要另外验证。因此 App 要确认插着的就是注册的那一张，可能还要靠短信或电信运营商协助。已经有 App 采用短信，印度公司 Zoho 的 Arattai 要求用户从资费套餐仍有效的手机号发出一条短信，这是 IFF 的整理。

手机号在许多地方要实名登记，台湾与香港的预付费卡也一样，账号用手机号注册时就已经间接连到登记人。持续检查又多确认一件事，登记在某人名下的 SIM 卡此刻在哪一部手机里。IFF 担心每天检查会留下记录，已公布的文件没有交代记录什么、保存多久、哪些机关可以获取。电信部 2025 年的新闻稿写的目的，是让每个使用中的账号对应到经过身份核对的有效 SIM 卡，恢复手机号的可追查性。

在防诈的效果上，电信部的理由是 SIM 卡移除、停用或带出国后账号仍能使用，让人可以在境外用印度手机号行骗。电信部列出的 2024 年网络诈骗损失超过 2,280 亿卢比。印度的电信运营商团体 COAI 支持这项要求。IFF 认同诈骗的问题确实存在，但认为用伪造证件办理的 SIM 卡即使完成绑定，仍在诈骗者手上。

行业团体 Broadband India Forum（成员包含 WhatsApp 的母公司 Meta）认为，指令可能为普通用户带来不便与服务中断，技术上是否可行也有疑问。TechCrunch 在 2025 年 12 月引述这份声明时，指令还包含网页版每 6 小时登出。IFF 认为最可能无法通过检查的是旅客、共用手机的家庭，以及把手机号放在另一部手机的人，也提到 WhatsApp 曾提议只绑定出现风险迹象的账号。电信部 12 月的新闻稿则要求服务商采取渐进、不干扰用户的做法，并提供在线协助。

通讯软件也可以不用手机号识别用户。Session 注册时不需要手机号或 email，账号靠一组恢复密码迁移到新设备，这组密码要由用户自行保管。SimpleX 不给用户指派标识符，联系人与群组的数据只存在用户的设备上，服务器没有用户的记录。少了手机号，就无法用通讯录的号码找到对方，例如 SimpleX 要另外分享邀请链接或扫描 QR code。

中国境内的即时通讯账号在注册时也要做真实身份认证，用户不提供真实身份信息的，服务商不得为其提供服务。《互联网用户账号信息管理规定》第九条列出的认证方式有手机号码、身份证件号码或统一社会信用代码等。条文规范的是注册时的认证，印度的要求则是注册之后继续检查 SIM 卡是否在手机里。海外读者的账号是否受影响，要看注册时用的是否为印度手机号。

照前面的范围，用其他地方的手机号注册的人不需要更改设置。用印度手机号注册的人，可以先确认那张 SIM 卡还在自己手上，而且插在使用 App 的手机里。已经换用别张卡的人，1 月 1 日之后要留意 App 内的通知。完成绑定只是让账号能继续使用，检查留下的记录如何保存，仍要等电信部或服务商说明。

生效之后可以看各个 App 如何检查、限制哪些功能，以及电信部是否说明出国的情形。评估这项要求时，可以问用印度手机号的诈骗是否减少、有多少普通用户被登出，以及检查的记录如何保存。
