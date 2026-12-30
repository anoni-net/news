---
title: 家人之间确认身份的固定暗号与共用验证码
description: AI 能模仿亲人的声音之后，一位博主提议全家共用一组会变动的验证码，通话时两边各念一半。FBI 与台湾刑事警察局建议的是固定暗号。两种做法都只能证明对方知道约好的秘密，答不出或觉得不对劲时，先挂断再改拨原本的号码或问其他家人。
date: 2026-12-07T00:05:00+08:00
slug: family-safe-word
categories: [security]
sources:
  - title: Your family should have a shared two-factor authentication code
    url: https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/
    publisher: shkspr.mobi
    date: 2026-11-29
  - title: Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud
    url: https://www.ic3.gov/PSA/2024/PSA241203
    publisher: FBI IC3
    date: 2024-12-03
  - title: "兒子來電稱因換手機號碼要重加LINE?小心AI世代「猜猜我是誰」詐騙老哏"
    url: https://www.moi.gov.tw/News_Content.aspx?n=4&s=330123
    publisher: 台湾内政部
    date: 2025-07-20
  - title: AI voice scams are on the rise. Here's how to protect yourself.
    url: https://www.cbsnews.com/news/elder-scams-family-safe-word
    publisher: CBS News
    date: 2024-12-16
  - title: "TOTP: Time-Based One-Time Password Algorithm"
    url: https://www.rfc-editor.org/rfc/rfc6238.txt
    publisher: IETF
  - title: Aegis v3.4.3
    url: https://github.com/beemdevelopment/Aegis/releases/tag/v3.4.3
    publisher: GitHub
    date: 2026-09-06
  - title: 2FAS Android 6.1.0
    url: https://github.com/twofas/2fas-android/releases/tag/6.1.0
    publisher: GitHub
    date: 2026-10-19
  - title: 2FAS iOS 6.0.1
    url: https://github.com/twofas/2fas-ios/releases/tag/vv6.0.1
    publisher: GitHub
    date: 2026-10-22
  - title: 以假乱真的AI诈骗，如何防范？
    url: https://www.news.cn/20250408/17669ed978814a8bb5a07dcec831002f/c.html
    publisher: 新华网（转载人民日报）
    date: 2025-04-08
authors:
  - anoni-net
related:
  - title: 密码管理器入门
    url: https://anoni.net/docs/zh-cn/tools/password-manager/
---

接到家人说换了手机号码、急着要钱的电话，声音听起来像家人，已经不足以证明是本人。FBI 网络犯罪投诉中心（IC3）的公告里写，诈骗者会用生成式 AI 制作亲人声音的短音频，冒充陷入危机的亲属要求汇款或赎金。FBI 建议与家人约好一个秘密的字词或句子，台湾刑事警察局（刑事局）也提醒平时应与亲友建立“通关密语”。一位博主则提议全家共用一组会变动的验证码，通话时两边各念出一半，前提是每个人先在手机装好生成登录验证码的验证器 App。

这位博主小时候家里也有一组只在紧急时使用的密语，他提到人会忘记，密语也可能被陌生人偷听或被信任的朋友泄露。作者因此提议改用 TOTP（基于时间的一次性密码），也就是验证器 App 上每 30 秒换一次、平常用来登录网站的那组数字。全家人用各自的验证器 App 扫描同一个二维码，里面存着全家共用的一把密钥，每部手机都用这把密钥与当下的时间算出同一组六位数字。生成二维码的网页是作者自己写的，依他的说明只在浏览器里运行、不发送任何数据。

要确认对方身份时，先请对方念出当下这组码的前三位，对方再反过来请你念后三位。作者要求双向确认，是因为诈骗者不知道正确的码，也能随口声称对方答对了。两边各念一半，双向确认就能用同一组码完成，不必等 30 秒后的下一组。代价是三位数只有 1,000 种可能，诈骗者有千分之一的概率猜中，作者认为这个风险可以接受。

:::figure 全家共用验证码的双向确认
每部手机用全家共用的密钥与当下的时间算出同一组六位数字。先请对方念前三位，你再念后三位，两边都能确认对方知道同一组码。
- `key` 共用密钥
- `you` 你
- `family` 家人
- `first` 先念共用码前三位
- `last` 再念后三位
:::

作者列出的限制里，手机被偷、被解锁或被入侵时，取得手机的人能念出正确的码。作者的说法是这时验证到了码，没有验证到人。有人胁迫家人，或有人躲在两人中间转述双方念的数字时，这套做法也挡不住。

:::figure 答不出暗号时的挂断与核实
对方答不出暗号或你觉得不对劲时，先挂断，再改拨原本的号码或问其他家人。对方答对了，也只证明对方知道约好的秘密。
- `you` 你
- `wrong` 对方答不出暗号
- `hangup` 先挂断
- `number` 改拨原号码
- `others` 问其他家人
- `right` 对方答对暗号
- `secret` 只证明知道暗号
:::

## 导读观点 {#perspective}

两种做法都改用对方是否知道一个事先约好的秘密来确认身份，不再靠声音判断。作者列的胁迫与中间人转述，换成固定暗号也一样挡不住。固定暗号说出口一次，听到的人之后都能再用。CBS 新闻引述身份盗窃资源中心（Identity Theft Resource Center）首席执行官的说法，曾有受害者在对方开口前自己先说出暗号。

TOTP 的码每 30 秒换一次，说出口的数字在下一组出现后就失效，被偷听或自己先说出口的影响比较小。密钥则存在每个家人的手机里，共用的家人越多，其中一部被偷或被解锁的机会也越大。作者提到用平常的验证器 App 就可以扫描，源代码公开在 GitHub 的有 Android 的 Aegis，以及 Android 与 iOS 都有的 2FAS。

作者也提到，全家共用同一把密钥时，兄弟也能冒充姐妹。每个人各设一组可以避免，只是家人多时可能要花不少工夫。

家里有长辈或容易分心的孩子时，可以先约好一句固定暗号，作者也提醒要把确认变成平常通话的习惯。依 CBS 报道的提醒，也要让家人知道暗号由对方先说，自己不先说出口。想要每次都不同的码，就让全家在各自的手机装好验证器 App、聚在一起扫描同一个二维码，门槛是每个人都要会打开 App 找到那组数字。

按人民日报的说法，不法分子会用 AI 合成亲友或熟人的声音冒充对方求助。视频通话遇到 AI 换脸时，可以让对方做出眨眼 3 次、摸摸鼻子等指定动作，也可以问生日、电话号码、喜好这类只有对方知道的事。这类问题用的是对方本来就知道的信息，不需要事先约好。

接到亲人声称换号码、要求汇款的消息时，刑事局建议改用旧手机号码或联系其他亲友再次确认。通话中觉得不对劲就先挂断，在台湾可以拨 165 反诈骗咨询专线查证。对方答不出暗号时，也可以先挂断，再改拨原本的号码或问其他家人。家人真的丢失手机、原本的号码联系不到人时，询问其他家人仍然可行，也不需要事先约定。
