---
title: 海外 WeChat 群组成员遭中国警方联系事件与研究员的监控推测
description: 在中国以外使用 WeChat 的人，群组里只要有一位成员用中国大陆号码注册，整个群组的对话就可能被中国当局监控。Citizen Lab 的研究员接受《卫报》采访时提出这项推测，起因是一个海外群组有成员被中国警方联系。Citizen Lab 过去的实验证实 +86 账号收发的消息会被过滤关键词，海外账号之间传送的文件也会被分析、用来扩充审查，这些研究没有证明数据被交给警方。
date: 2026-12-09T00:05:00+08:00
slug: wechat-group-police
categories: [surveillance]
regions: [AU, CN]
sources:
  - title: Chinese Police Contacted Members of WeChat Group Discussing Melbourne Vigil
    url: https://citizenlab.ca/chinese-police-contacted-members-of-wechat-group-discussing-melbourne-vigil/
    publisher: Citizen Lab
    date: 2026-12-02
  - title: "One App, Two Systems: How WeChat uses one censorship policy in China and another internationally"
    url: https://citizenlab.ca/2016/11/wechat-china-censorship-one-app-two-systems/
    publisher: Citizen Lab
    date: 2016-11-30
  - title: "We Chat, They Watch: How International Users Unwittingly Build up WeChat’s Chinese Censorship Apparatus"
    url: https://citizenlab.ca/2020/05/we-chat-they-watch/
    publisher: Citizen Lab
    date: 2020-05-07
  - title: WECHAT PRIVACY POLICY
    url: https://www.wechat.com/en/privacy_policy.html
    publisher: WeChat
    date: 2026-08-06
  - title: Terms of Service & Privacy Policy
    url: https://signal.org/legal/
    publisher: Signal
  - title: SimpleX Privacy Policy
    url: https://simplex.chat/privacy/
    publisher: SimpleX Chat
  - title: Communicating With Others
    url: https://ssd.eff.org/module/communicating-others
    publisher: EFF Surveillance Self-Defense
  - title: 中华人民共和国网络安全法（根据2025年10月28日修改决定修正）
    url: https://www.cac.gov.cn/2025-12/29/c_1768735112911946.htm
    publisher: 国家互联网信息办公室
    date: 2025-12-29
  - title: Is https://signal.org blocked in mainland China?
    url: https://en.greatfire.org/https/signal.org
    publisher: GreatFire
    date: 2026-10-11
  - title: Is https://simplex.chat blocked in mainland China?
    url: https://en.greatfire.org/https/simplex.chat
    publisher: GreatFire
    date: 2026-11-17
authors:
  - anoni-net
related:
  - title: 端到端加密的保护范围
    url: https://anoni.net/docs/zh-cn/basics/e2ee/
  - title: 匿名通信工具比较
    url: https://anoni.net/docs/zh-cn/tools/messaging-comparison/
---

在中国以外使用 WeChat 的人，群组里只要有一位成员用中国大陆号码（国际区号 +86）注册，整个群组的对话就可能被中国当局监控。Citizen Lab 在 12 月 2 日发布的页面整理了研究员接受《卫报》采访时的这项推测，起因是一个讨论悼念活动的海外 WeChat 群组有成员被中国警方联系。群组里其他成员即使都是用中国大陆以外的手机号码注册的海外账号，也在这项推测的范围内。

研究员推测的经过是，WeChat 可能把这个群组通报给中国的某个政府单位，再由该单位查出成员的资料、指示地方的公安机关联系他们。

WeChat 的隐私政策写明，海外账号的数据存放在新加坡与马来西亚的服务器，香港与澳门用户的数据存放在香港。海外账号与 +86 账号聊天时，信息会分享给中国大陆版的微信（Weixin）并在中国大陆处理，范围以两边互通所需为限。政策也写到，WeChat 在法院或机关指示、或依法被强制时，可能把数据提供给具有管辖权的机关。

+86 账号收发的消息会在 WeChat 的服务器上比对关键词，含封锁关键词的消息发不出去，用户不会收到通知。这种过滤写在 Citizen Lab 那一页引用的一份报告里，账号之后改绑国际号码仍然会被过滤。同一份报告的测试发现，群组对话挡下的关键词比一对一的对话多。

群组里全是海外账号时，传送的文件与图片仍会被分析。Citizen Lab 在另一份报告的实验里，先在只有海外账号的群组传送从没出现过的敏感文件。之后把同一份文件传给 +86 账号，文件当场被挡下，没先在海外账号之间传过的文件则不会被即时挡下。报告的结论是先前那次传送时文件已被分析并列进用来拦截 +86 账号的审查清单，海外账号之间的传送本身则没有被拦截。

:::figure 海外账号传送的文件与 WeChat 审查清单
依 Citizen Lab 实验的结论，海外账号之间传送的敏感文件没有被拦截，但在过程中已被分析并列进审查清单。同一份文件之后传给 +86 账号时当场被挡下。
- `between` 海外账号之间
- `you` 你
- `server` WeChat
- `member` 对方
- `analysed` 文件被分析
- `list` 审查清单
- `blocked` 之后传送被挡下
- `mainland` +86 账号
:::

## 导读观点 {#perspective}

从两份报告的范围来看，研究员的推测里有实验依据的部分是 +86 账号收发的消息会在服务器端比对关键词，以及海外账号之间传送的文件会被分析。另一份报告的实验只测了文件，没有测海外账号之间的文字消息。两份报告也都没有证明数据被交给执法机关，从群组被通报到公安机关联系成员的那一段不在报告的范围内。

《网络安全法》2025 年修正后的第三十条规定，网络运营者应当为公安机关、国家安全机关依法维护国家安全和侦查犯罪的活动提供技术支持和协助。这是对网络运营者的一般义务，条文本身没有写到这次联系或海外账号。下文提到的 Signal 与 SimpleX 的官网在中国大陆都无法直接连上，GreatFire 只检测网址能否连接，没有检测 App 的消息。signal.org 在 2026 年 10 月 11 日、simplex.chat 在 2026 年 11 月 17 日最近一次有结论的测试都失败，simplex.chat 只有 1 次有结论的测试。

从海外账号之间传送的文件会被列进用来拦截 +86 账号的审查清单这一点推想，海外账号的文件在经过 WeChat 的服务器时没有受到端到端加密的保护。端到端加密只在收发双方的设备上加密与解密，负责转送的服务器上只有加密过的数据，运营者无法读取内容。

Signal 与 SimpleX 都是采用端到端加密的通信 App，两者的隐私政策都写明运营者无法读取消息内容。注册 Signal 账号需要手机号码，SimpleX 传送消息时则不使用电话号码、电子邮件或用户名这类识别数据。

EFF 的数字安全指南 Surveillance Self-Defense 写到，端到端加密只保护内容，跟谁联系、在什么时候联系这类元数据（metadata）不在保护范围内。群组的对话会完整出现在每位成员的设备上，任何一位成员都能截图或转发。成员的手机或账号被他人获取时，对话也会跟着外泄。

需要在群组里讨论可能被中国当局视为敏感话题的人，可以跟成员商量改用端到端加密的通信软件，门槛是每位成员都要安装同一个 App。换了软件之后，运营者无法读取消息内容，元数据与成员端的外泄则是换软件也无法避免的风险。
