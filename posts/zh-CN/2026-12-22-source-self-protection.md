---
title: 记者替消息来源评估通信渠道的时机
description: 一位记者问如何帮消息来源保护自己，新闻自由组织的数字安全培训者先谈风险评估。培训者建议记者在对方联系之前公开较安全的渠道，并写明不要用工作的账号、设备与网络。对方已经用普通电子邮件或电话联系时，换到安全的渠道只能保护之后的对话，先前的联系记录不会因此消失。
date: 2026-12-22T00:00:00+08:00
slug: source-self-protection
categories: [press]
sources:
  - title: "Ask a security trainer: How to tell sources to protect themselves"
    url: https://freedom.press/digisec/blog/ask-a-security-trainer-how-to-tell-sources-to-protect-themselves/
    publisher: Freedom of the Press Foundation
    date: 2026-12-16
  - title: Share and accept documents securely
    url: https://securedrop.org/
    publisher: SecureDrop
  - title: Download — Tor
    url: https://www.torproject.org/download/
    publisher: Tor Project
  - title: signal.org
    url: https://en.greatfire.org/https/signal.org
    publisher: GreatFire
  - title: How to bypass censorship and connect to Tor from different countries or regions
    url: https://support.torproject.org/tor-browser/circumvention/connecting-from-censored-regions/
    publisher: Tor Project
related:
  - title: 什么是 Tor
    url: https://anoni.net/docs/zh-cn/tools/what-is-tor/
  - title: 记者保护消息来源
    url: https://anoni.net/docs/zh-cn/scenarios/journalist/
authors:
  - anoni-net
---

记者能替消息来源做的保护，多半在对方第一次联系之前就要开始。一位记者写信问，消息来源问起如何保护自己时能给哪些建议，新闻自由组织的数字安全培训者在 12 月 16 日的专栏回复。记者的第一步是在联系页写出偏好的安全渠道，并写明不要用工作的账号、设备与网络联系。考虑向媒体提供消息的人，也可以照同一句提醒避开这些渠道。

消息来源用哪个渠道联系，多半跟着记者事先公开的那一个走。公开电子邮件地址就会收到电子邮件，公开 Signal 的联系方式就会收到 Signal 消息。雇主可能看见的渠道都不适合，除了工作的账号、设备与网络，也不要用公开的社交媒体账号联系。培训者建议在任何人联系之前就把联系页写好，放在容易找到的地方。

选哪个渠道要看风险评估，记者要防范的多半是消息来源的雇主。只要渠道不在雇主的掌控之内，记者就还有选择。有疑虑时尽量把消息来源移到较安全的渠道，培训者的理由是没有人知道哪一段对话会变得敏感。

较安全的渠道要有端到端加密，服务提供方也无法读取内容，Signal 与 WhatsApp 默认就有。加密保护的是内容，谁跟谁联系、什么时候、谈了多久这类元数据（metadata），许多有加密的平台并不保护。电子邮件的元数据在邮件存在期间都留在邮件服务那里，通话记录可能在电信运营商那里保留数月到数年。依培训者的说法，Signal 只保留账号的注册时间与最近一次登录的时间，服务提供方手上的联系记录因此很少。

对方已经用普通电子邮件或电话联系时，服务提供方能读取这些对话，对话也已经在服务提供方那里留下元数据的轨迹。记者常为了让对方自在而顺着对方的渠道，培训者则会告诉对方「This is the easiest way to reach me.」（这是最容易联系到我的方式），不一定要提到安全。换渠道的请求很多时候有效，但不是每次都有效。换渠道之后，先前的轨迹仍可能显示对方跟记者有联系，也可能影响记者如何使用对方的信息来发表。

:::figure 改用安全渠道之后仍在服务提供方手上的联系记录
消息来源先前用普通电子邮件或电话联系记者时，联系记录已经留在服务提供方那里。改用安全渠道之后，先前的记录仍可能显示双方有联系。
- `source` 消息来源
- `journalist` 记者
- `before` 先前的邮件、电话
- `records` 服务提供方有记录
- `after` 之后的安全渠道
:::

## 导读观点 {#perspective}

端到端加密只保护消息内容，普通的邮件与电话里谁在什么时候联系了谁，仍由邮件服务与电信运营商保存。这些记录在换渠道之前就已经存在，双方改用 Signal 也改变不了。

我们另外补充开源的投稿系统 SecureDrop，给连身份都要隐藏的消息来源参考，挑选与比对地址的方法见本站 12 月 11 日的[安全爆料渠道导读](https://anoni.net/news/zh-cn/2026/12/secure-tipline/)。SecureDrop 由媒体或非政府组织自行架设，接收匿名来源送来的文件，官网在普通浏览器打开时会提示要改用 Tor Browser 才能匿名连接。Tor 让接收端看不到用户的 IP，但没有使用网桥（不公开的 Tor 入口）时，网络服务商与公司的网管仍能知道有人连上了 Tor。在工作的网络上使用 Tor 本身就可能被雇主看见，跟避开工作网络是同一个道理。

技术上最安全的工具也不一定是对消息来源最好的选择，培训者举的例子是在禁用 Signal 的国家，消息来源很可能不会跟着换过去。记者要找的是对对方最不糟的选项。

培训者没有点名是哪些国家，中国大陆的情况是 GreatFire 到 2026 年 10 月 11 日的测量显示 signal.org 被 100% 封锁，自 2017 年 7 月起就有干扰记录。support.signal.org 与 updates.signal.org 同样列为封锁，但测的是网址是否能连接，不能直接当作 App 被禁。部分国家的网络服务商或国家防火墙会封锁直接连上 Tor 网络，Tor Project 的支持页（有简体中文版）对中国大陆的建议是先让 Tor Browser 的连接辅助自动尝试，不行再改用网桥。

培训者的建议是写给记者的，没有谈消息来源自行避开工作渠道能保护到什么程度。要通过 SecureDrop 投稿的人，可以在个人的设备与网络上，从 Tor Project 的下载页获取 Tor Browser 再连接。
