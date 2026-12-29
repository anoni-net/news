---
title: MediaTek 闭源 Wi-Fi 驱动 mt_wifi 的认证绕过与修补现状
description: 研究者在自己的路由器上实测，MediaTek 闭源 Wi-Fi 驱动 mt_wifi 的漏洞让信号范围内不知道密码的设备也能加入 WPA2 网络与只开 WPA3 的网络。这个驱动装在不少路由器的原厂固件里，问题出在路由器这一端。到 12 月 21 日，GL.iNet 先替 MT6000 等机型发布修补，研究者复测后认为只修了一部分。
date: 2026-12-23T00:00:00+08:00
slug: mediatek-wifi-auth-bypass
categories: [security]
sources:
  - title: "MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more"
    url: https://www.openwall.com/lists/oss-security/2026/12/12/5
    publisher: oss-security
    date: 2026-12-12
  - title: "SAEnguine: Wifi Auth Bypass (and more) on Mediatek Routers"
    url: https://subjective.work/blog/saenguine/en.html
    publisher: subjective.work
    date: 2026-12-12
  - title: "PiSKuit: WPA2/WPA3 Bypasses (and more) on GL.iNet's Fixed Mediatek Driver"
    url: https://subjective.work/blog/piskuit/en.html
    publisher: subjective.work
    date: 2026-12-18
  - title: Wifi auth bypass and other vulnerabilities in the Mediatek Wifi driver
    url: https://forum.gl-inet.com/t/wifi-auth-bypass-and-other-vulnerabilities-in-the-mediatek-wifi-driver/73842
    publisher: GL.iNet Forum
    date: 2026-12-12
  - title: "Re: MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more"
    url: https://www.openwall.com/lists/oss-security/2026/12/14/1
    publisher: oss-security
    date: 2026-12-14
  - title: December 2026 MediaTek Security Bulletin
    url: https://corp.mediatek.com/product-security-bulletin/December-2026
    publisher: MediaTek
    date: 2026-12-18
  - title: "Security Advisory: Multiple Vulnerabilities in MediaTek SAEnguine mt_wifi Wireless Driver"
    url: https://www.tp-link.com/us/support/faq/5441/
    publisher: TP-Link
    date: 2026-12-19
  - title: MediaTek の Wi-Fi ドライバーの脆弱性「SAEnguine」についてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/12/17/015201
    publisher: piyolog
    date: 2026-12-17
  - title: 网络产品安全漏洞管理规定
    url: https://www.gov.cn/zhengce/zhengceku/2021-07/14/content_5624965.htm
    publisher: 中国政府网
    date: 2021-07-12
  - title: 情報セキュリティ早期警戒パートナーシップガイドライン（2026 年版）
    url: https://www.ipa.go.jp/security/guide/vuln/ug65p90000019by0-att/partnership_guideline.pdf
    publisher: IPA、JPCERT/CC
    date: 2026-10-01
authors:
  - anoni-net
---

路由器原厂固件里负责 Wi-Fi 登录的驱动程序出问题时，换一组密码也无法阻止陌生人连进家里的网络。一位研究者 12 月 12 日公开 MediaTek 闭源接入点（AP，路由器发出 Wi-Fi 信号的那一端）驱动 mt_wifi 的一批漏洞。他在自己的路由器上实测，信号范围内不知道密码的设备可以加入 WPA2 网络与只开 WPA3 的网络，路由器也不必开启 WPS（用按钮或 PIN 码快速连接的功能）。攻击者必须在路由器的 Wi-Fi 信号范围内，问题也只在路由器端，手机与笔记本电脑等连上网络的设备不必为此更新。

:::figure mt_wifi 漏洞与无需密码的陌生设备
你的设备要输入密码才能连上路由器，但研究者在采用 mt_wifi 的路由器上实测，信号范围内的陌生设备不知道密码也能加入网络。更换密码无法阻止这个漏洞。
- `yours` 你的设备
- `password` 输入密码
- `stranger` 陌生设备
- `none` 无需密码
- `router` 路由器漏洞
- `home` 家里的网络
:::

受影响的是用 MediaTek 芯片、原厂固件又采用 mt_wifi 的路由器，研究者读过 GL.iNet、ASUS、Xiaomi、TP-Link、Cudy 等品牌的固件，提到这些品牌都有部分机型采用。他的实机测试只用了自己的一台 GL.iNet 路由器。厂商之中只有 GL.iNet 的员工在官方论坛列出受影响机型（各品牌的处理状况见下表）。

| 机型或品牌 | 到 12 月 21 日的状况 |
|---|---|
| GL.iNet MT6000（Flint 2） | 受影响，12 月 18 日发布修补版 4.11.5，研究者复测后认为只挡住一部分 |
| GL.iNet MT3000（Beryl AX） | 受影响，修补版的下载页在 MT6000 之后补上 |
| GL.iNet X3000（Spitz AX）、XE3000（Puli AX）、MT300N-V2（Mango） | 受影响，还没有修补版的消息 |
| GL.iNet Flint 4、Slate 7 Pro 等较新的机型 | GL.iNet 员工认为应该不受影响 |
| TP-Link | 12 月 19 日的公告写正在评估哪些产品受影响 |
| ASUS、Xiaomi、Cudy | 到 12 月 22 日，公告页还没有相关公告 |

研究者在 4.11.5 发布当天复测，多数公开的攻击已经无效。提供 WPA2 的网络（只开 WPA2 或 WPA2 与 WPA3 混用）仍能无需密码加入。只开 WPA3 的网络在他的测试中仍能借用其他设备先前的 WPA3 登录记录加入，但条件比之前严苛得多。信号范围内的人也仍能让路由器重新启动或停止响应。

MT6000 与 MT3000 的用户另有 GL.iNet 提供的 op25 版固件可以选，它以开源路由器系统 OpenWrt 为基础，Wi-Fi 改用开源驱动 mt76。GL.iNet 目前评估 op25 不受影响。

MediaTek 12 月 18 日更新当月的安全公告，新增九条 wlan 漏洞，类型包含认证绕过与可预测的随机数。类型与研究者公开的项目相近，但公告没有写两者的关系。GL.iNet 员工 12 月 21 日在论坛提到 MediaTek 最近提供了修补，GL.iNet 正在验证。

TP-Link 的用户可以留意公告之后补上的机型与固件，公告写到取得 MediaTek 的修补之后会发布固件更新。其他品牌的用户可以留意自家机型的固件更新说明，说明未提及也不能当成不受影响。

## 导读观点 {#perspective}

研究者提到 mt_wifi 跟开源驱动 mt76 不同，Wi-Fi 的认证与四次握手（连接时用密码协商出加密密钥的步骤）都由驱动在系统内核里处理，不交给开源程序 hostapd。他公开的登录漏洞就出在驱动的这段代码，最严重的一项让不知道密码的设备绕过验证完成握手。连上之后，那台设备会取得网络地址，能跟路由器双向传输。研究者的描述里，他公开时的固件上换更强的密码、改成只开 WPA3、关掉 WPS 都无法阻止。

闭源驱动的修补要由 MediaTek 交给路由器厂商、再由厂商编进各机型的固件，中间任何一环没做，用户的路由器就不会有修正。研究者提到，MediaTek 先前已在源代码修补的一项漏洞，他查看的旧版驱动（7.6.x）固件不论哪一家都没有收进去。他比对后认为，GL.iNet 的 4.11.5 多半取自社区在他公开隔天发布的补丁，补丁错的地方也跟着错。GL.iNet 也提到 4.11.5 整合了社区的补丁。

换成使用 mt76 的固件，避开的是 mt_wifi 这批问题，研究者与 GL.iNet 都认为 mt76 不受这批认证绕过影响。研究者公开的登录手法在 hostapd 上都无效，他另外从代码与测试环境发现 OpenWrt 的 hostapd 有一处能让已连接的设备断线，这项没有在实机验证。Wi-Fi 芯片上运行的固件仍是 MediaTek 的闭源程序，研究者也在芯片固件里找到问题，oss-security 邮件列表上回信的人则写到没有核对 OpenWrt 内附的版本是否受影响。

各地对漏洞公开时机的规定不同，中国大陆自 2021 年 9 月 1 日起施行的《网络产品安全漏洞管理规定》适用于第二条所列境内的网络产品提供者、网络运营者，以及从事漏洞发现、发布的组织或个人。第九条规定漏洞信息不得在提供者提供修补措施之前发布，提前发布需与提供者协商、报告工业和信息化部与公安部，并由两部组织评估后发布。第七条规定提供者在发现漏洞后 2 日内报送工信部的漏洞信息共享平台，并通知上游产品或组件的提供者。日本的协调制度以 JPCERT/CC 第一次尝试联系开发者的日期起算 45 天后为公开日的目标，IPA 不强制发现者保密。

GL.iNet 的更新说明写 4.11.5 修补了 mt_wifi 的漏洞，研究者复测后认为只修了一部分，12 月 18 日在论坛劝人不要安装 4.11.5。另一位论坛用户回应，4.11.5 已经挡住研究者列出的多项攻击，停在 4.11.4 等于让这些漏洞继续开着。GL.iNet 员工 12 月 19 日在论坛只提到正在重新检视测试脚本，脚本看来更新过，已经不是原本的攻击手法。研究者的建议没有变，仍是尽快换成 OpenWrt 这类使用开源驱动的固件，留在原厂固件的人则可以留意 GL.iNet 验证完 MediaTek 的修补之后推出的下一个版本。

换固件也有代价，GL.iNet 员工 12 月 21 日提到 mt76 的无线性能还有一点不足，觉得性能够用的人可以试用 op25。研究者另外提到 op25 还没修补他在 GL.iNet 固件里找到的另一个漏洞，那个漏洞出在 GL.iNet 处理连接设备名称的程序，跟 Wi-Fi 驱动无关。论坛上也有用户反馈改用之后少了 EasyMesh（多台路由器组成同一个 Wi-Fi 网络的功能）等原厂功能、信号穿过墙壁后变弱。
