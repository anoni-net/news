---
title: Revoking access and deleting data after Meta Muse's launch in Taiwan
short_title: Revoking access and deleting Meta Muse data
description: Meta's AI agent Muse launched in Taiwan on 10 December. Many people have since discussed how to opt out or narrow what it can access, for example by deleting the app, switching off AI training or pasting in a block of text telling the AI to forget. Most of these steps only withdraw permission for future use. Data that Muse has already read or turned into memories has to be deleted separately, and every setting Meta has published sits in the user's own account.
meta_description: Deleting the Muse app or switching off AI training mostly affects future use. Data Muse has already read or remembered has to be deleted separately.
date: 2026-12-16T11:55:00+08:00
slug: muse-taiwan-withdraw-delete
categories: [tracking]
regions:
  - TW
follows:
  - 2026-10-09-muse-dots-agent-memory-permissions
related:
  - title: Using AI at work without leaking data
    url: https://anoni.net/docs/en/tools/ai-privacy/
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
authors:
  - anoni-net
---

Meta's personal AI agent Muse launched in Taiwan on 10 December, after the United States, Japan, the European Union and other places, and went live in Hong Kong and South Korea on the same day. According to Meta's press release as reported by Taiwan's Central News Agency (CNA), Muse runs in a cloud virtual environment dedicated to each user, and keeps working on time-consuming tasks after the app is closed. Since the launch, many people have discussed how to opt out or narrow what Muse can access: deleting the app, switching off AI training, setting Gmail to read-only, or pasting a "forgetting spell" into the chat box that tells the AI to forget everything. With read-only access Muse can read mail but cannot send it on the user's behalf, so the contents of mail sent to the user may still be read even if the sender does not use Muse.

Deleting the app from a phone is not among the deletion methods listed on Meta's help pages, and it does not cancel a paid subscription. According to a summary by the blog SmartScope (updated on 10 December), the help pages list three ways to delete data: deleting individual messages and other data, resetting Muse, and deleting the Meta account.

Connectors are the permissions that let Muse link up with other services such as Gmail and calendars. In SmartScope's summary, disconnecting a connector stops Muse from exchanging data with that service, but information Muse retrieved before the disconnection may remain in its memory or chat history. Mail that has already been sent cannot be recalled.

:::figure Data Muse may still hold after a mailbox is disconnected
According to SmartScope's summary, disconnecting the mailbox stops Muse from exchanging data with it. Information it retrieved earlier may remain in its memory or chat history and has to be deleted separately.
- `unlink` Disconnected
- `left` May remain in Muse
- `memory` Memory
- `chat` Chat history
- `mailbox` Mailbox
- `delete` Delete separately
:::

According to Meta's published settings guide, as carried by Taiwanese media, once "Help improve our AI models" (the AI training setting) is switched off, past and future interactions will not be used for future model training. According to SmartScope's summary of the Japanese help page, the setting is on by default when Muse is first used.

Users can view, edit or delete what is in Muse's memory, and according to the settings guide they can also ask Muse in a chat to forget information about a particular topic or person. SmartScope's summary of the help pages also says that information learned from deleted content may remain in Muse's memory, and describes a request to forget only as clearing information as far as possible.

The "forgetting spell" was shared on Threads by an online influencer, for users to paste into the chat box as a declaration withdrawing their consent. It asks Muse to permanently delete personal data, including chat history and memories, and to stop using it for model training.

Mail can contain information about family, friends, colleagues and clients. According to Meta's settings guide, once a mailbox is connected Muse does not download the entire inbox unless asked to, and it filters out one-time verification codes and password reset links in mail. The risk to this information in mail was a concern a legislator raised on 14 December in Taiwan's Legislative Yuan, and the Minister of the National Science and Technology Council (NSTC) replied that the relevant ministries were speeding up work on usage guidance for the public. As of 14 December, that guidance had not been published.

Montana's attorney general is concerned about whether Muse collects contact information about people who never signed up, and about Muse building profiles (records that gather information about one person in one place) of the people around its users. TVBS, citing Reuters, reported that Montana announced in November that it was leading a multistate investigation, and that Florida's attorney general said on 14 December that the office had served Meta with a subpoena and joined the investigation. A Meta spokesperson responded that safety and security are the company's priorities, and that Muse has been strengthened through employee testing, red teaming (simulating attackers to find weaknesses) and a private bug bounty programme.

## Perspective {#perspective}

Giving Muse read-only access to a mailbox keeps it from sending mail on the user's behalf, but reading mail still means reading what the mail says.

Switching off the AI training setting does not necessarily take back data already used for training, because the wording of Meta's settings guide, as carried by Taiwanese media, covers only future model training. In December 2024 the European Data Protection Board (EDPB, the body through which EU data protection authorities cooperate) adopted an opinion on AI models. Where the opinion describes post-training techniques that "attempt to remove or suppress personal data", the verb is attempt, which does not guarantee that the data is removed.

The deletion and the end to training that the forgetting spell asks for fall under two separate places in Meta's settings guide: asking Muse in a chat to forget a particular topic or person, and the AI training setting and the reset under Data Controls.

In Meta's published settings guide, every item a person can act on sits under the user's own account, and people who do not use Muse have no corresponding item in these settings. For mail they send, or data mentioned in that mail, deleting memories, resetting Muse or deleting the account is left to the person who uses Muse, as far as these settings go.

In Hong Kong, where Muse launched on the same day as in Taiwan, the public has been advised to understand the risks before using AI agents and to keep the data given to AI to a minimum, according to a reminder from the Office of the Privacy Commissioner for Personal Data (PCPD) reported by Sing Tao Daily. The PCPD considers agentic AI (AI that carries out multi-step tasks on its own) to carry higher privacy risks than ordinary AI chatbots, citing system security, excessive access permissions and personal data being used for a different purpose. The risks the PCPD listed also include a greater chance of third parties viewing, copying or leaking personal data without authorisation. Its advice on data minimisation includes avoiding excessive or indiscriminate collection of data for AI use and setting a maximum period for keeping personal data, along with using the latest version of software obtained from official channels.

People who want to keep using Muse with less exposure can adjust a few settings described in Meta's published settings guide, as carried by Taiwanese media, reaching Settings through the menu at the top left and then the gear icon at the bottom left. Under Data Controls, switch off "Help improve our AI models", and under Connectors, disconnect any service that is not needed and go through the individual permissions of each connected service. In Permissions, once the default permissions for connectors and for internet access are set to ask every time, Muse shows a prompt asking for approval before it reads data through a connector or uses its browser to view a website. Memories can be searched, edited or deleted in the memory section reached through the personal AI agent icon.

SmartScope's suggested sequence for leaving Muse starts with downloading your data under Data Controls in Settings (Download your Muse data). Next come disconnecting connectors and resetting Muse (Reset Muse), and last of all switching off the AI training setting. A reset permanently deletes chat history, files and tasks in progress, and cannot be undone. Since the help pages give no account of what happens to data after the app is deleted, SmartScope recommends completing these deletions first and removing the app last.

Meta's help pages also contain nothing on whether a reset revokes the authorisation granted on Google's side, so it is worth checking separately on the Google Account page that lists connected third-party apps, and removing access if Muse appears there. Delete the Meta account only when everything needs to go, since Facebook and Instagram are affected as well. None of these steps recalls mail that has already been sent, and data already used for training cannot necessarily be taken back.
