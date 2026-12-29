---
title: 1Password 入侵事件里的假招聘测验与发布流程缺口
description: 与 1Password 用户、正在求职的工程师，以及维护代码的人有关。1Password 12 月 17 日公布 11 月入侵事件的根本原因报告，起点是一份假招聘的编程测验。被下载的是美国区 1Password.com 部分账号的数据，报告没有公布受影响的人数。1Password 写没有找到保险库数据被取走的证据，外部的验证到报告发布时还没完成。
date: 2026-12-28T00:00:00+08:00
slug: 1password-root-cause
categories:
  - security
follows:
  - 2026-12-01-1password-backend-incident
related:
  - title: 网络钓鱼的辨识与防范
    url: https://anoni.net/docs/zh-cn/tools/phishing/
  - title: 密码管理器入门
    url: https://anoni.net/docs/zh-cn/tools/password-manager/
sources:
  - title: "November 2026 security incident: Root cause and remediation"
    url: https://1password.com/blog/security-incident-root-cause-remediation-nov-2026
    publisher: 1Password
    date: 2026-12-17
  - title: Technical analysis of the November 2026 security incident
    url: https://1password.com/blog/security-incident-technical-analysis-nov-2026
    publisher: 1Password
    date: 2026-12-17
  - title: Update on a security incident involving 1Password's backend systems
    url: https://1password.com/blog/update-on-nov-2026-security-incident
    publisher: 1Password
    date: 2026-11-25
  - title: 1Password in your region
    url: https://support.1password.com/regions
    publisher: 1Password
  - title: If you can't sign in to your 1Password account
    url: https://support.1password.com/sign-in-troubleshooting/
    publisher: 1Password
  - title: "From fake interviews to malicious repositories: Disrupting Contagious Interview"
    url: https://www.atlassian.com/blog/how-we-build/disrupting-contagious-interview
    publisher: Atlassian
    date: 2026-09-21
  - title: How to use disposables
    url: https://doc.qubes-os.org/en/latest/user/how-to-guides/how-to-use-disposables.html
    publisher: Qubes OS
  - title: 网络数据安全管理条例
    url: https://www.gov.cn/zhengce/content/202409/content_6977766.htm
    publisher: 中国政府网
    date: 2024-09-30
authors:
  - anoni-net
---

1Password 12 月 17 日公布 11 月入侵事件的根本原因报告，攻击从一份假招聘的编程测验开始。一名开发者在个人电脑上完成测验，里面夹带的恶意代码让攻击者逐步进入公司的正式服务，下载了一部分用户的账号数据。被下载的都是美国区 1Password.com 的账号，加拿大区（1Password.ca）与欧洲区（1Password.eu）不受影响。报告没有公布受影响的人数。

账号属于哪一区由注册时的选择决定，住在亚洲的人也可能用美国区的账号。登录网址的结尾是 .com、.ca 或 .eu，可以用来分辨，忘记时可以查 Emergency Kit（注册时取得的备份文档）。

1Password 在 12 月 1 日通知完受影响的客户，跟报告同一天发布的技术分析也写数据被下载的账号都收到了 email。照这个说法推论，没收到信的账号应该不在范围内，但报告没有直接这样写。美国区的用户可以再找一次 11 月底前后的邮件与垃圾邮件箱，账号设置则不必更改，这是 1Password 11 月公告的说法。

被下载的数据包含姓名、email 与账号的管理数据，还有服务器用来核对登录的参数，以及部分邀请信与账号恢复信链接附带的 token（凭证）。1Password 写单靠 token 无法进入账号，取走的数据也无法用来登录账号或读取保险库。1Password 检视访问记录之后，没有找到保险库数据被访问或下载的证据。安全公司 CrowdStrike 对调查结果的验证到报告发布时还没完成，结论有变动时会更新报告。

恶意代码能从个人电脑进入正式服务，是因为中间有几道防线没有发挥作用，第一道是公司电脑的远程连接。1Password 的调查判断，攻击者先经由个人电脑连到公司电脑的 SSH 连接（从远程操作另一台电脑的加密连接）进入公司电脑。公司的政策禁止这种连接，当时却没有技术措施拦下。攻击者接着取走 GitHub 命令行工具的令牌（代替密码证明身份的凭证），令牌复制到任何网络都能使用，攻击者用它下载了公司不公开的源代码，也能推送新的代码。

最后一道是上线前的审查，1Password 规定代码要经过他人审查才能合并，发布标签（标记某个版本可以发布的记号）的保护规则却设置有误。攻击者给没有审查过的代码加上标签，部署流程就自动让它上线。恶意版本 24 分钟后被撤下，1Password 写用户安装的 App 与浏览器扩展都没有被改动。

:::figure 1Password 未审查代码的上线与数据外泄
1Password 规定代码要经过他人审查，发布标签的保护规则却设置有误。攻击者给没有审查过的代码加上标签后，部署流程就自动让它上线。攻击者从正式服务下载了美国区一部分用户的账号数据，1Password 写这些数据无法用来登录。
- `code` 代码
- `review` 他人审查
- `tag` 发布标签
- `service` 正式服务
- `data` 部分账号数据
- `unusable` 无法用来登录
- `attacker` 攻击者
:::

## 导读观点 {#perspective}

维护代码的人可以检查，有没有其他途径能绕过审查直接发布。在 GitHub 上，能给仓库贡献代码的写入权限也能用来创建标签，所以只保护主分支并不够。1Password 的合并审查由整个组织统一强制，标签保护却由各个仓库分别设置，宽严因此不一。1Password 写事件之后只有核准的自动化程序能创建发布标签，规则也改在组织层级设置。

自动化流程使用的机密（密钥、令牌这类凭证）是另一个要检查的地方。1Password 原本让未审查分支上的流程也能读取仓库里的机密，攻击者因此取得其他密钥。报告写发布用的凭证已经改成每次任务各自签发，而且只发给审查过的代码。规模小的开源项目可以先在 GitHub 的规则集（rulesets）限制谁能创建发布标签，再把发布用的密钥从整个仓库共用的机密移到受保护的环境（protected environments）。

求职时收到要下载运行的编程测验，跟防范其他诈骗一样，先从公司官网自行查到联系方式，确认真的有这个职位与测验。要运行时，Atlassian 的建议是在专用的隔离环境里运行，不要用存有工作凭证的公司电脑。Atlassian 写的是另一起假招聘行动，没有提到 1Password，1Password 的报告也没有指明攻击者的身份。

在个人电脑上做测验也不够，从这次的经过来看，只要那台电脑还能连进公司，恶意代码就可能跟着进去。不换系统的人，可以在现有电脑上用虚拟机软件另外建一台虚拟的电脑，测验做完就删除。愿意换系统的人，可以用开源操作系统 Qubes OS 里用完就清空的一次性虚拟机。虚拟机无法保护放入其中的数据，所以不要在虚拟机里登录平常使用的账号、复制 SSH 密钥或共享文件夹。

已经运行过可疑测验的人，Atlassian 建议先让电脑断网并通知所在公司的安全团队，再保留仓库网址、聊天记录与运行过的命令。接着用另一台确定干净的设备退出所有会话，更换密码、令牌与 SSH 密钥，最后重装原本的电脑。只删掉测验文件或杀毒，可能无法清除后续植入的恶意程序。

1Password 只有美国、加拿大、欧洲三个区，没有亚洲区，中国大陆用户的账号也在这三区之一。可以先看登录网址的结尾，再到注册时用的邮箱确认有没有收到通知。遇到其他服务泄露数据时，没有收到通知代表什么，要看该服务适用哪里的法律。中国大陆的《网络数据安全管理条例》第 11 条要求网络数据处理者在事件危害个人合法权益时及时通知利害关系人，条文没有写天数。

1Password 的用户要留意不是自己发起的邀请与账号恢复请求，以及提到 1Password 的邮件、短信与电话。受影响的客户在 12 月 1 日就已经通知完，照这个时间推论，之后才收到、自称要通知这起事件的信更需要怀疑。1Password 不会主动索取账号密码或 Secret Key，两者只在自行打开的官方 App 或自行输入网址的官网上输入。已经外流的姓名与 email 无法收回，收到钓鱼信的风险会持续。
