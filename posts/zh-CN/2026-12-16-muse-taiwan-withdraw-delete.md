---
title: Meta Muse 在台湾上线后的撤回与删除
description: Meta 的 AI 代理 Muse 12 月 10 日在台湾推出，也有不少人讨论如何退出或缩小授权，例如删 App、关闭 AI 训练或贴一段文字要 AI 忘记。这些动作收回的多半是之后的授权与使用，已经读取或整理成记忆的数据要另外删除，Meta 公开的设置也都在用户的账号里。
date: 2026-12-16T11:55:00+08:00
slug: muse-taiwan-withdraw-delete
categories: [tracking]
regions:
  - TW
follows:
  - 2026-10-09-muse-dots-agent-memory-permissions
related:
  - title: 用 AI 工作时怎么避免数据外泄
    url: https://anoni.net/docs/zh-cn/tools/ai-privacy/
sources:
  - title: Muse是什麼？Meta個人AI代理　可串接在地服務、連結IG整理資訊
    url: https://www.cna.com.tw/news/ait/202612100045.aspx
    publisher: 中央社
    date: 2026-12-10
  - title: Meta's Muse enters Korea as AI agent race heats up
    url: https://www.koreatimes.co.kr/business/tech-science/20261210/metas-muse-enters-korea-as-ai-agent-race-heats-up
    publisher: The Korea Times
    date: 2026-12-10
  - title: Meta Muse攻港  私隱署提醒代理式AI洩密風險較高
    url: https://www.stheadline.com/daily-hongkong/3646712/
    publisher: 星島日報
    date: 2026-12-11
  - title: Meta 官方公開 5 招 Muse 保障個人隱私安全的設定
    url: https://tw.news.yahoo.com/5-privacy-and-security-settings-for-muse-officially-043740138.html
    publisher: 壹哥的科技生活
    date: 2026-12-15
  - title: How to Delete Muse Chat History, Reset Muse or Delete Your Account
    url: https://smartscope.blog/en/blog/meta-muse-data-deletion-steps-stopping-use-reset-2026/
    publisher: SmartScope
    date: 2026-10-25
  - title: Meta Muse登台掀試用潮！一天清掉961封信 資安專家示警：別急著交出所有權限
    url: https://newtalk.tw/news/view/2026-12-11/1076529
    publisher: 新頭殼
    date: 2026-12-11
  - title: 台人瘋Muse！他戒慎恐懼「免費商品就是本人」 曝「遺忘咒」讓AI忘掉一切
    url: https://tech.udn.com/tech/story/123454/9933647
    publisher: 聯合新聞網
    date: 2026-12-11
  - title: Meta AI助理MUSE登台 立委憂個資遭看光 國科會回應了
    url: https://tw.news.yahoo.com/meta-ai%E5%8A%A9%E7%90%86muse%E7%99%BB%E5%8F%B0-%E7%AB%8B%E5%A7%94%E6%86%82%E5%80%8B%E8%B3%87%E9%81%AD%E7%9C%8B%E5%85%89-%E5%9C%8B%E7%A7%91%E6%9C%83%E5%9B%9E%E6%87%89%E4%BA%86-024519492.html
    publisher: 中時新聞網
    date: 2026-12-14
  - title: Meta AI 代理 Muse 涉隱私疑慮　佛州發出傳票加入跨州調查
    url: https://news.tvbs.com.tw/tech/4065349
    publisher: TVBS 新聞
    date: 2026-12-15
  - title: 管理 Google 帳戶與第三方應用程式之間的連結
    url: https://support.google.com/accounts/answer/13533235?hl=zh-Hant
    publisher: Google
  - title: Opinion 28/2024 on certain data protection aspects related to the processing of personal data in the context of AI models
    url: https://edpb.europa.eu/system/files/2024-12/edpb_opinion_202428_ai-models_en.pdf
    publisher: EDPB
    date: 2024-12-17
  - title: Is http://facebook.com blocked in mainland China?
    url: https://en.greatfire.org/facebook.com
    publisher: GreatFire
    date: 2026-11-15
authors:
  - anoni-net
---

Meta 的个人 AI 代理 Muse 继美国、日本、欧盟等地之后，12 月 10 日在台湾推出，同一天也在香港与韩国上线。依中央社转述 Meta 的新闻稿，Muse 在每位用户专属的云端虚拟环境里运行，关闭 App 之后仍会处理耗时的任务。上线后也有不少人讨论如何退出或缩小授权：删掉 App、关闭 AI 训练、把 Gmail 设成只读（只让 Muse 读信、不能代为发信），或在对话框贴上一段要 AI 忘记一切的「遗忘咒」。Muse 连上邮箱之后，给用户发信的人即使自己没用 Muse，邮件内容也可能被读到。

删掉手机上的 App 不在 Meta 说明页列出的删除方式里，也不会取消付费订阅。依博客 SmartScope 的整理（12 月 10 日更新），说明页里列有三种删除方式：删除个别消息与其他数据、重置 Muse 与删除 Meta 账号。

连接器是让 Muse 连上 Gmail、日历等其他服务的授权。依 SmartScope 的整理，断开连接器之后 Muse 不再跟那些服务交换数据，断开之前读取的信息则可能留在记忆或对话记录里。已经发出的信无法撤回。

:::figure 断开邮箱连接之后可能仍在 Muse 的数据
依 SmartScope 的整理，断开连接之后，Muse 不再跟邮箱交换数据。先前读取的信息可能留在记忆或对话记录里，需要另外删除。
- `unlink` 连接已断开
- `left` Muse 可能留着
- `memory` 记忆
- `chat` 对话记录
- `mailbox` 你的邮箱
- `delete` 另外删除
:::

依 Meta 公开、台湾媒体转载的设置说明，关闭「协助改善我们的 AI 模型」（AI 训练的开关）之后，先前与日后的互动都不会用于未来的模型训练。SmartScope 整理的日本版说明页里写，这个开关第一次使用时默认开启。

Muse 的记忆可以由用户查看、编辑或删除，设置说明也列有在聊天中请 Muse 忘记特定主题或人物的做法。SmartScope 整理的说明页里另外写，删掉内容之后 Muse 的记忆里仍可能留着从中学到的信息，对要求忘记的说法只到尽可能清除。

「遗忘咒」由一位网络意见领袖在 Threads 分享，让用户贴进对话框宣告撤回同意。内容要求 Muse 永久删除对话记录、记忆等个人数据，并停止用于模型训练。

邮件里可能包含亲友、同事与客户的数据。依 Meta 的设置说明，Muse 关联邮箱后不会在未收到请求的情况下下载整个收件箱，也会过滤邮件里的一次性验证码与密码重置链接。一位立法委员 12 月 14 日在立法院提出邮件里亲友、同事与客户数据的风险，国科会主委回应相关部会正加紧制定给民众的使用指引。到当天为止，指引还没发布。

蒙大拿州检察长关切 Muse 是否收集从未注册者的联系人信息，以及替用户身边的人建立个人档案（把一个人的信息整理在一起的记录）。蒙大拿在 11 月宣布主导跨州调查，佛州检察长也在 12 月 14 日表示已向 Meta 发出传票、加入调查。Meta 发言人回应安全与网络安全是公司的优先事项，已通过员工测试、红队测试（模拟攻击者找漏洞）与非公开的漏洞悬赏计划强化 Muse。

## 导读观点 {#perspective}

邮箱只给读信的授权，可以避免 Muse 代为发信，但读信本身就会读到邮件内容。

关闭 AI 训练的开关之后，已经用于训练的数据不一定能收回，因为 Meta 的设置说明里只写了不用于「未来的」模型训练。欧洲数据保护委员会（EDPB，欧盟各国数据保护机构的合作组织）2024 年 12 月针对 AI 模型发表意见书。意见书谈训练后移除或抑制个人数据的技术时，用的动词是 attempt（尝试），也就是不保证能移除。

遗忘咒要求的删除与停止训练，在 Meta 的设置说明里分属两处：聊天中请 Muse 忘记特定主题或人物，以及「数据控制项」里的 AI 训练开关与重置。

Meta 公开的设置说明里，可操作的项目都在用户的账号底下，没用 Muse 的人在这些设置里没有对应的项目。寄来的信或信里提到的数据，在这些设置里要由使用 Muse 的那一方删除记忆、重置或删账号。

Muse 已知的上线地区包括美国、日本、欧盟、台湾、香港与韩国，从这些地区推论，中国大陆不在其中。长期量测防火长城的 GreatFire 对 facebook.com 的结论是无法从中国大陆打开，最近 61 次有结论的测试全部失败（截至 2026 年 11 月 15 日）。在已上线的地区使用 Muse 的海外简体中文用户，前面写的设置与删除方式同样适用。

想继续用、但要减少暴露的人，可以照 Meta 公开、台湾媒体转载的设置说明调整几处，设置从左上角菜单、左下角的齿轮进入。在「数据控制项」关闭「协助改善我们的 AI 模型」，在「连接器」对不需要的服务选「取消链接」，已关联服务的个别权限也要逐一检查。「权限」里的「连接器默认权限」与「网络访问默认权限」改成「始终询问」之后，Muse 通过连接器读取数据或用浏览器查看网站前，会弹出窗口询问是否允许。记忆在个人 AI 代理图标的「身份」→「记忆」里，可以搜索、编辑或删除。

SmartScope 整理的退出流程是先在设置的「数据控制项」下载数据（英文界面的项目是 Download your Muse data）。接着断开连接器、重置 Muse（Reset Muse），最后关闭 AI 训练的开关。重置会永久删除聊天记录、文件与进行中的任务，无法恢复。说明页没写删 App 之后数据如何处理，SmartScope 因此建议先完成这些删除，最后才移除 App。

Meta 的说明也没写重置是否会撤销 Google 的授权，可以另外到 Google 账号里列出第三方应用的页面确认，有 Muse 就移除访问权限。需要整个删除时才删 Meta 账号，Facebook 与 Instagram 也会一起受影响。已经发出的信不会因为这些步骤撤回，已经用于训练的数据也不一定能收回。
