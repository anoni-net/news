---
title: 1Password 后端系统的入侵事件与外流的账号数据
description: 与使用 1Password 的人有关。1Password 11 月 25 日公告，攻击者通过一名员工的 GitHub 账号在后端服务植入恶意代码，取走一部分用户的姓名、email 与账号管理数据。公告写保险库的内容没有被访问、用户不必更改设置，到 11 月 30 日调查还没结束，账号被盗的经过与受影响的人数都还没公布。
date: 2026-12-01T00:00:00+08:00
slug: 1password-backend-incident
categories:
  - security
related:
  - title: 网络钓鱼的辨识与防范
    url: https://anoni.net/docs/zh-cn/tools/phishing/
  - title: 密码管理器入门
    url: https://anoni.net/docs/zh-cn/tools/password-manager/
sources:
  - title: Update on a security incident involving 1Password's backend systems
    url: https://1password.com/blog/update-on-nov-2026-security-incident
    publisher: 1Password
    date: 2026-11-25
  - title: About your Secret Key
    url: https://support.1password.com/secret-key-security/
    publisher: 1Password
  - title: 1Password Breach Exposes Customer Data, Internal Source Code
    url: https://www.securityweek.com/1password-breach-exposes-customer-data-internal-source-code/
    publisher: SecurityWeek
    date: 2026-11-26
  - title: Hackers help themselves to 1Password's source code and customer data
    url: https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317
    publisher: The Register
    date: 2026-11-26
  - title: 1Passwordへの不正アクセスについてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/11/26/153937
    publisher: piyolog
    date: 2026-11-26
  - title: Notice of Recent Security Incident
    url: https://blog.lastpass.com/posts/notice-of-recent-security-incident
    publisher: LastPass
  - title: KeePassXC Password Manager
    url: https://keepassxc.org/
    publisher: KeePassXC
  - title: 中华人民共和国个人信息保护法
    url: http://www.npc.gov.cn/npc/c2/c30834/202108/t20210820_313088.html
    publisher: 中国人大网
    date: 2021-08-20
authors:
  - anoni-net
---

1Password 11 月 25 日公告，攻击者取得一名员工的公司 GitHub 账号，把恶意代码推送到后端服务。恶意代码下载了一部分用户的姓名、email 与其他账号数据。公告写攻击者在任何时候都没有访问保险库的内容，用户也不必更改账号里的任何设置。到 11 月 30 日，完整的调查还没结束，账号如何被盗与受影响的人数都还没公布。

被取走的数据里，姓名、email 与邀请和账号恢复邮件里的 token 跟读者最直接相关。同时被取走的还有 SRP 参数（登录时验证身份用的数据）与公钥，1Password 的说明是 SRP 参数无法用来登录账号，公钥本来就设计成公开的。依安全博客 piyolog 整理的官方 X 账号回复，1Password 在 11 月 26 日仍在陆续以 email 通知受影响的客户。

token 是邀请或账号恢复邮件里链接附带的凭证，事件期间正在进行这两种流程的少数用户已经另外收到通知。单靠 token 无法进入账号，还要搭配组织账号的单点登录（SSO），或寄到注册邮箱的验证码。1Password 的内部检查没有找到有人用外流 token 接管账号的记录。验证码之后也从六位数字加长为十个英数字符，让人更难靠猜测通过。

攻击者也从不公开的代码库复制了源代码，并进入 1Password 的 CI/CD 系统（自动构建、测试与部署程序的流程）。CI/CD 里存有让产品运作的内部凭证，可能外泄的都已经更换，公告写服务与产品安全没有受到影响。The Register 认为攻击者进入 CI/CD 这一点可能更令人担心。报道提到 1Password 没有说明员工的 GitHub 账号如何让攻击者把代码部署到后端，也没有交代攻击者在软件构建与发布系统里能接触到多少。

:::figure 收到 1Password 相关来信时的确认方式
提到 1Password 的信里如果有链接，不要从链接输入账号密码或 Secret Key。改为自行打开官方 App，或自行输入官网网址确认。
- `link` 信里的链接
- `open` 自行打开
- `mail` 你收到的信
- `page` 要求输入密码
- `app` 官方 App
:::

## 导读观点 {#perspective}

保险库的加密密钥由用户记住的账号密码与 Secret Key 一起生成，1Password 的公告与说明页都写公司不持有这两项。Secret Key 是 34 个英数字符，只存在用户登录过的设备与 Emergency Kit（存放 Secret Key 的备份文件）里，说明页写没有它就无法在服务器上暴力破解出数据。被取走的 SRP 参数同样用到这两项，SecurityWeek 引述 1Password 代表在社区论坛的说明，没有 Secret Key 就无法从参数暴力破解出账号密码。上面的安全说明都出自 1Password 自己的文档与员工，完整的调查也还没结束。

公告写这次保险库的内容没有被取得，同为密码管理器的 LastPass 在 2022 年的事件里，客户保险库的备份则被攻击者复制。The Register 认为这次的经过让人想起 LastPass 事件的第一阶段，也就是攻击者从开发环境取走源代码的那一步。依 LastPass 的说明，攻击者之后用这些源代码与技术数据锁定另一名员工，才进一步复制了备份。备份里的账号密码等字段经过加密，LastPass 的公告写攻击者可能尝试暴力破解主密码来解开。

加密保护不到服务商为了发信、管理账号，本来就要在服务器上保存的数据，例如姓名、email 与登录时间。被取走的主要是这一类，The Register 提到一份已知使用某个密码管理器的 email 清单对发钓鱼信的人很有用。报道也写，发信者能以密码管理器刚发生入侵事件为由，写出看似合理的联系信。

开源的 KeePassXC 把密码存成本机的加密文件，官网写数据不存放在远程服务器，也不提供云服务与订阅。只放在本机时，用户不必在服务商那里留下姓名与 email。代价是在多台设备之间同步与备份文件，要由用户自行安排。

1Password 的公告建议留意意料之外、提到 1Password、邀请或账号恢复的 email、短信与电话。1Password 不会主动向用户索取账号密码或 Secret Key，公告建议这两项只在自行打开的官方 App，或自行输入网址的官网上输入。从邮件或短信的链接打开、要求输入账号密码或 Secret Key 的页面，照公告的建议都不要输入。已经外流的姓名与 email 无法靠更换账号密码收回，之后收到提到 1Password 的信，改从 App 或自行输入的网址确认比较安全。

中国大陆《个人信息保护法》第 57 条要求适用该法的个人信息处理者在发生或可能发生信息泄露时立即采取补救措施，并通知主管部门和个人。

到 11 月 30 日，1Password 还没有交代 GitHub 账号如何被盗。公告的更新注记写，完整调查结束后会在接下来几周公布根本原因分析（说明事件起因与经过的报告）。
