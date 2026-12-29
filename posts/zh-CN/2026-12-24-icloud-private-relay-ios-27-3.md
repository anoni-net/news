---
title: iCloud Private Relay 在 iOS 27.3 的 WebTransport 泄露报告与 27.3.1 的修复
description: 研究者报告，iOS 27.3 的 Safari 开着 iCloud Private Relay 时，使用 WebTransport 的网站又能获取真实 IP。Apple 12 月 21 日推出 iOS 27.3.1，修复一项开着 Private Relay 时网站可能获取用户 IP 的 WebKit 问题，致谢的是报告的研究者。
date: 2026-12-24T00:00:00+08:00
slug: icloud-private-relay-ios-27-3
categories:
  - mobile
related:
  - title: VPN 的风险与选择
    url: https://anoni.net/docs/zh-cn/tools/vpn-guide/
sources:
  - title: Private Relay Flaw Returns in iOS 27.3
    url: https://www.privacyguides.org/news/2026/12/15/private-relay-flaw-returns-in-ios-27-3/
    publisher: Privacy Guides
    date: 2026-12-15
  - title: IP and DNS Leaks in WebKit Affecting Proxy Browsers and Apple iCloud Private Relay
    url: https://mysk.blog/2026/08/04/webkit-proxy-icloud-private-relay-ip-leak/
    publisher: Mysk
    date: 2026-08-04
  - title: "Apple's Private Relay Leaks Your Real IP Address in Safari"
    url: https://www.privacyguides.org/news/2026/08/05/apples-private-relay-leaks-your-real-ip-address-in-safari/
    publisher: Privacy Guides
    date: 2026-08-05
  - title: About the security content of iOS 27.3.1 and iPadOS 27.3.1
    url: https://support.apple.com/en-us/150281
    publisher: Apple
    date: 2026-12-21
  - title: About the security content of iOS 27.3 and iPadOS 27.3
    url: https://support.apple.com/en-us/150141
    publisher: Apple
    date: 2026-12-14
  - title: About the security content of iOS 26.6.1 and iPadOS 26.6.1
    url: https://support.apple.com/en-us/148282
    publisher: Apple
    date: 2026-09-14
  - title: About iCloud Private Relay
    url: https://support.apple.com/en-us/102602
    publisher: Apple
  - title: Manage iCloud Private Relay for specific websites, networks or system settings
    url: https://support.apple.com/en-ie/102022
    publisher: Apple
  - title: iCloud Private Relay & Privacy
    url: https://www.apple.com/legal/privacy/data/en/icloud-relay/
    publisher: Apple
  - title: iOS and iPadOS 27 - Feature Availability
    url: https://www.apple.com/ios/feature-availability/
    publisher: Apple
  - title: How to install Tor Browser
    url: https://support.torproject.org/tormobile/tormobile-3/
    publisher: Tor Project
  - title: Free the internet. With Mullvad VPN.
    url: https://mullvad.net/en/vpn
    publisher: Mullvad
  - title: 中华人民共和国计算机信息网络国际联网管理暂行规定
    url: https://www.cac.gov.cn/1996-02/02/c_126468621.htm
    publisher: 国家互联网信息办公室
    date: 1997-05-20
authors:
  - anoni-net
---

iPhone 的 Safari 开着 iCloud Private Relay（iCloud+ 付费方案的一部分）、系统更新到 iOS 27.3 的人，访问的网站只要用 WebTransport 建立连接，就可能获取设备的真实 IP。Apple 12 月 21 日推出 iOS 27.3.1，安全性内容页列出一项 WebKit 的问题：开着 Private Relay 时，网站可能获取用户的 IP 地址。致谢的正是报告这次问题的研究者，说明里没有写到 WebTransport。依研究者的说法，26.6.1 到 27.2.1 没有这个问题，26.6.1 之前的版本有 8 月披露的泄露。

两位研究者 12 月 14 日在 X 上报告这个问题，隐私信息网站 Privacy Guides 隔天转述。Privacy Guides 的文章作者用研究者自家产品 Psylo 的测试网站 `leaks.psylo.app` 自行测试，WebTransport 那一项似乎也显示了真实 IP。

Private Relay 把 Safari 的连接分成两层中继，真实 IP 只交给 Apple 运营的第一层，第三方运营的第二层再生成一个临时 IP 去连网站。Apple 的设计目标是任何一方都无法同时知道用户是谁、访问了哪些网站。WebTransport 是网页跟服务器另外开一条 HTTP/3 连接的功能。研究者 8 月的文章提到，WebKit（iOS 上的浏览器实际上都使用的网页引擎）建立这条连接时不经过 Private Relay，网站收到的因此是真实 IP。

:::figure iOS 27.3 的 WebTransport 漏洞与真实 IP 泄露
Private Relay 把连接分成 Apple 与第三方运营的两层中继，网站只收到临时 IP。WebTransport 建立的连接没有经过这两层中继，网站收到的是真实 IP。
- `you` 你
- `relay` Private Relay
- `first` Apple
- `second` 第三方
- `site` 网站
- `flaw` WebTransport 漏洞
- `real` 真实 IP
- `temp` 临时 IP
:::

WebTransport 在 8 月就出过同样的问题，研究者当时公开 WebKit 有三个功能会绕过代理设置，另外两个是 DNS 预解析与一项 WebAuthn 登录验证的功能。Apple 在 iOS 26.6.1 修复了开着 Private Relay 时泄露 IP 的部分，但 WebKit 建立 WebTransport 连接时仍不依照浏览器的代理设置。Privacy Guides 的说明是，27.3 修好了代理设置的问题，WebTransport 却在同一次修改之后重新绕过 Private Relay。Privacy Guides 也转述研究者的推测，可能是 Apple 代码里各修一个问题的两个分支合并时出错。

## 导读观点 {#perspective}

开着 Private Relay 的人，可以更新到 27.3.1，再用前面提到的 Psylo 测试网站确认 WebTransport 那一项不再显示真实 IP。到 12 月 23 日，我们没有找到研究者或 Privacy Guides 确认修好的说明。27.3.1 也修复一个备份功能的漏洞，Apple 表示在 iOS 27.3 之前的版本上，这个漏洞可能已被用于针对特定对象的攻击。

即使这次的缺口修好，Apple 列出的保护范围也只有 Safari 的网页连接、DNS 查询与设备发出的未加密流量。从 Apple 的两份说明来看，其他 App 自己加密的连接不在这个范围内。网络运营商与第一层中继仍会收到用户的真实 IP，网站获取的临时 IP 也对应到大致的地区。

Private Relay 在某些网络上需要关闭，到了不提供的地区也会自动关闭，关闭后网络运营商与网站都能监看 Safari 的活动。前者例如公司、学校这类要审计流量的网络。到 12 月 21 日，Apple 列出的可用地区有台湾、香港与澳门，清单上没有中国大陆。

想用 Tor 的人，到 12 月 21 日 iOS 上没有 Tor Browser，Tor Project 推荐的是开源的 Onion Browser。iOS 上的浏览器实际上都使用 WebKit，Onion Browser 因此无法提供跟 Tor Browser 相同的保护，8 月披露的泄露当时也影响到它。

如果清单上没有就代表不提供，Private Relay 依 Apple 的说明会在中国大陆境内自动关闭，网站本来就能看到 Safari 的真实 IP。人在海外、所在地列在可用清单上的读者，前面的检测与建议都适用。境内要用设备层级 VPN 前，可以先读《中华人民共和国计算机信息网络国际联网管理暂行规定》（1997 年修正），第六条规定直接国际联网必须使用国家公用电信网提供的国际出入口信道。违反时依第十四条由公安机关责令停止联网，可以并处 15000 元以下罚款。

设备层级的 VPN 在系统层把整台手机的流量送进加密通道，不使用浏览器的代理设置，研究者与 Privacy Guides 都提到 VPN 不受这几个泄露影响。以 Mullvad 为例，流量与所有 DNS 查询都会经加密通道先送到它的服务器，再连往网站。从前面写的两层中继推算，只经过一家 VPN 运营商时，同一家就能同时看到真实 IP 与访问的网站。Apple 把两层交给不同运营商，就是为了避开这种情况。
