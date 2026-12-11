---
title: 2027 年 1 月起停用的 Gmail 第三方邮箱功能
description: 在 Gmail 以公司或其他邮箱地址发信的「Send as」，以及网页版的 POP 抓信与 Gmailify，都会在 2027 年 1 月停用。到 12 月 12 日 Google 还没公布确切日期。在原邮箱设置转发、在 Gmail App 加入其他邮箱仍可使用。
date: 2026-12-14T00:00:00+08:00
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

把公司、学校或 Yahoo、Outlook 的邮箱都收进 Gmail，在同一个界面收信、回信，是不少人用了多年的做法。Google 在 Gmail 帮助中心公告，2027 年 1 月起移除支持这种做法的三项功能，到 12 月 12 日还没公布确切日期。第一项是 Gmail 设置里用第三方地址代发的「Send as」。另外两项在网页版 Gmail 的设置里，一是用 POP（从服务器下载邮件的协议）抓信的「Check mail from other accounts」，二是给其他邮箱套用 Gmail 垃圾邮件过滤的 Gmailify。

只用 Gmail 地址或从其他 Gmail 地址发信的人不受影响，公司、学校用 Google Workspace 设置的别名也一样。「Send as」在网页版与 Gmail 移动 App 都会停用。POP 抓信与 Gmailify 的新设置已经开始受限，原本设好的可以用到 2027 年 1 月。Android、iPhone 与 iPad 的 Gmail App 用 IMAP（邮件客户端直接读取服务器上邮件的协议）加入其他邮箱不受影响，已经导入 Gmail 的旧邮件也会保留。

公司、学校这类邮箱设置代发时，Gmail 要连上那个邮箱的发信服务器才能发出。依「Send as」的设置说明，用户要在 Gmail 填入那台 SMTP 服务器（负责发信的主机）、用户名与密码。POP 抓信也一样，Gmail 要用那个邮箱的账号登录，才能把邮件取回来。

## 导读观点 {#perspective}

要在同一个地方收发多个邮箱，就要决定由谁登录那些邮箱，停用之后的几种做法差别就在这里。最简单的是在原邮箱设置自动转发到 Gmail，依 Google 的常见问题，这种转发不受影响。转发由原邮箱的服务商执行，登录资料不必交给 Gmail。iThome 的报道写到这种做法无法取代代发，也引述 TechRepublic 提醒工作邮箱转发前先确认公司是否允许。

第二种是 Google 列出的做法，在电脑上用邮件客户端以 IMAP 与 SMTP 分别连到每个邮箱，或在手机的 Gmail App 用 IMAP 加入其他邮箱。用 Thunderbird 这类直接连接的客户端时，登录资料存在自己的设备上，发信由客户端连到原邮箱的服务器送出。代价是每台设备都要逐一设置每个邮箱，原本靠 Gmailify 的邮箱也会少掉 Gmail 的垃圾邮件过滤、收件箱分类与高级搜索。桌面版的 Thunderbird（Windows、macOS 与 Linux）、Thunderbird for Android（前身是 K-9 Mail）与 FairEmail 都是开源项目，也都有简体中文界面。

第三种不在 Google 列的做法里，是标榜能重现代发功能的第三方工具或浏览器扩展。Google 的说明页写了这类服务通常要取得邮箱的凭证或 OAuth 令牌（授权第三方访问账号的凭据），Google 无法保证它们的安全与数据处理方式。对照前面的设置说明，这类工具代发时多半也要取得登录邮箱的权限，跟 Gmail 替公司、学校邮箱代发的做法相近。差别在握有权限的换成另一家公司。

有些人用只转发、不托管邮箱的服务，把自有域名的信收进 Gmail，再用「Send as」以自有域名回信。照 Google 写明不受影响的范围（Google 托管的身份），加上 Google 在常见问题里建议自有域名改用 Google Workspace，域名没有交给 Workspace 托管的地址应该也算第三方地址。Google 写明受影响的用户都会在 Gmail 收到产品内通知，不确定自己在不在范围内时，可以留意有没有这则通知。

转发服务没有可以用 IMAP 登录的邮箱，邮件客户端也无从连接。要继续用自有域名收发，一条路是 Google 建议的 Google Workspace。另一条是把域名的邮箱搬到提供 IMAP 与 SMTP 的邮件服务，搬过去之后就能照第二种做法用邮件客户端收发，两种都要更换服务。

在中国大陆，Gmail 本身就不容易连上。GreatFire 对防火长城的测量显示，`https://mail.google.com` 到 2026 年 10 月 1 日的最后一次测试仍 100% 受到干扰（测的是网址能否连通，不分浏览器或 IMAP）。CSMonitor 在 2014 年底的报道提到当时 Gmail 流量降到接近零，连 Outlook、Apple Mail 这类程序也无法收信，用 VPN 仍可连上。前面第二种做法让客户端直接连原邮箱，原邮箱是网易 163 时需先在网页版邮箱开启客户端协议，登录用的是在设置里生成的「客户端授权码」。

在 Gmail 网页版设置里加过第三方发件地址、设置过「Check mail from other accounts」，或在网页版连接过 Gmailify 的人，要在 2027 年 1 月前换做法。只需要集中收信的，在原邮箱设置转发最简便，回信改从 Gmail 地址或原邮箱发出。从 Gmail 回信时，收件人看到的发件地址会从原本的公司或其他邮箱换成 Gmail 地址。要用原地址回信、又不想把登录资料交给第三方工具的，可以用邮件客户端逐一加入邮箱。
