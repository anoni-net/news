---
title: 2027 年 1 月起停用的 Gmail 第三方邮箱功能
description: 网页版 Gmail 的 POP 抓信与 Gmailify 会在 2027 年 1 月停用，原本也要停用的代发功能「用这个地址发送邮件」会保留（依 12 月 16 日更新的说明页）。到 12 月 24 日，Google 还没公布确切的停用日期。原邮箱的转发设置，以及在 Gmail App 加入其他邮箱，都仍可使用。
date: {created: 2026-12-14T00:00:00+08:00, updated: 2026-12-24}
slug: gmail-pop-send-as
categories:
  - security
sources:
  - title: Learn about changes to third-party email account support in Gmail
    url: https://support.google.com/mail/answer/17101213?hl=en
    publisher: Gmail Help
  - title: Learn about upcoming changes to Gmailify & POP in Gmail
    url: https://support.google.com/mail/answer/16604719?hl=en
    publisher: Gmail Help
  - title: Send emails from a different address or alias
    url: https://support.google.com/mail/answer/22370?hl=en
    publisher: Gmail Help
  - title: Gmail將於2027年1月停用第三方帳戶代寄功能，Google示警替代工具資安風險
    url: https://www.ithome.com.tw/news/181011
    publisher: iThome
    date: 2026-12-04
  - title: Download
    url: https://www.thunderbird.net/en-US/thunderbird/all/
    publisher: Thunderbird
  - title: thunderbird/thunderbird-android
    url: https://github.com/thunderbird/thunderbird-android
    publisher: GitHub
  - title: M66B/FairEmail
    url: https://github.com/M66B/FairEmail
    publisher: GitHub
  - title: mail.google.com
    url: https://en.greatfire.org/https/mail.google.com
    publisher: GreatFire
  - title: Gmail gets burned by China's 'Great Firewall'
    url: https://www.csmonitor.com/Technology/2014/1229/Gmail-gets-burned-by-China-s-Great-Firewall
    publisher: CSMonitor
    date: 2014-12-29
  - title: 客户端授权码
    url: https://help.mail.163.com/searchFAQ.do?m=search&word=%E5%AE%A2%E6%88%B7%E7%AB%AF%E6%8E%88%E6%9D%83%E7%A0%81
    publisher: 网易邮箱帮助中心
authors:
  - anoni-net
---

把公司、学校或 Yahoo、Outlook 的邮箱都收进 Gmail，在同一个界面收信、回信，是不少人用了多年的做法。Google 原本公告 2027 年 1 月起移除支持这种做法的三项功能。依 12 月 16 日更新的说明页，用第三方地址代发的「用这个地址发送邮件」（Send as）会保留，已经设好的人不必更改。仍会移除的两项在网页版 Gmail 的设置里，一是用 POP（从服务器下载邮件的协议）抓信的「查收其他账号的邮件」，二是给其他邮箱套用 Gmail 垃圾邮件过滤的 Gmailify。

「用这个地址发送邮件」在网页版与 Gmail 移动 App 都可以继续使用，发件的地址可以是公司、学校或其他服务的邮箱，也包括通过外部发信服务器代发的自有域名。POP 抓信与 Gmailify 已经不开放新设置，原本设好的可以用到 2027 年 1 月（到 12 月 24 日，Google 还没公布确切日期）。Android、iPhone 与 iPad 的 Gmail App 用 IMAP（邮件客户端直接读取服务器上邮件的协议）加入其他邮箱不受影响，已经导入 Gmail 的旧邮件也会保留。

用 POP 抓信时，Gmail 要用那个邮箱的账号登录，才能把邮件取回来。公司、学校这类邮箱设置代发时也一样，Gmail 要连上那个邮箱的发信服务器才能发出。依「用这个地址发送邮件」的设置说明，用户要在 Gmail 填入那台 SMTP 服务器（负责发信的主机）、用户名与密码。

:::figure Gmail 停用 POP 抓信之后的两种收信方式
网页版 Gmail 的 POP 抓信在 2027 年 1 月停用。之后可以由原邮箱自动转发到 Gmail，或在自己的设备上用邮件客户端直接连到原邮箱，登录资料存在设备上。
- `pop` POP 抓信停用
- `forward` 自动转发
- `client` 邮件客户端
- `login` 登录资料在设备
- `origin` 原邮箱
- `gmail` Gmail
- `device` 你的设备
:::

## 导读观点 {#perspective}

要在同一个地方收发多个邮箱，就要决定由谁登录那些邮箱，POP 抓信停用之后的两种做法就差在登录的一方。最简便的是在原邮箱设置自动转发到 Gmail，回信时仍可用「用这个地址发送邮件」选择原本的地址。转发由原邮箱的服务商执行，收信不必再把登录资料交给 Gmail，用原地址代发时则仍可能要填写登录资料（公司、学校的邮箱就需要）。iThome 的报道引述 TechRepublic 的建议，工作邮箱转发前先确认公司是否允许。

第二种是在电脑上用邮件客户端以 IMAP 与 SMTP 分别连到每个邮箱，或在手机的 Gmail App 用 IMAP 加入其他邮箱。用 Thunderbird 这类直接连接的客户端时，登录资料存在自己的设备上，发信由客户端连到原邮箱的服务器送出。代价是每台设备都要逐一设置每个邮箱，原本靠 Gmailify 的邮箱也会少掉 Gmail 的垃圾邮件过滤、收件箱分类与高级搜索。桌面版的 Thunderbird（Windows、macOS 与 Linux）、Thunderbird for Android（前身是 K-9 Mail）与 FairEmail 都是开源项目，也都有简体中文界面。

在中国大陆，Gmail 本身就不容易连上。GreatFire 对防火长城的测量显示，`https://mail.google.com` 到 2026 年 10 月 1 日的最后一次测试仍 100% 受到干扰（测的是网址能否连通，不分浏览器或 IMAP）。CSMonitor 在 2014 年底的报道提到当时 Gmail 流量降到接近零，连 Outlook、Apple Mail 这类程序也无法收信，用 VPN 仍可连上。前面第二种做法让客户端直接连原邮箱，原邮箱是网易 163 时需先在网页版邮箱开启客户端协议，登录用的是在设置里生成的「客户端授权码」。

在 Gmail 网页版设置过「查收其他账号的邮件」或连接过 Gmailify 的人，要在 2027 年 1 月前换做法。要继续在 Gmail 集中收信的，可以在原邮箱设置转发，再用「用这个地址发送邮件」以原地址回信。不过在 Gmail 读取或删除邮件，不会同步回原邮箱。不想把登录资料交给 Gmail 的，可以用 Thunderbird 这类邮件客户端逐一加入邮箱。
