---
title: Google's staged rollout of an AI training checkbox for Search Services History
short_title: Google Search history AI training opt-out
description: Google has announced a checkbox in Search Services History that lets users keep their history while keeping future activity out of generative AI model training. The setting is rolling out globally over the coming months. According to the help page checked on 6 December, people who have Search Services History but do not yet see the checkbox can turn the history off, after which new activity is not used for training (except where they provide feedback or it is necessary for safety purposes). The new setting covers only future activity, and data already selected for training datasets is retained for up to 4 years.
meta_description: A new checkbox in Search Services History lets Google users keep their history while excluding future activity from generative AI model training.
date: 2026-12-09T00:00:00+08:00
slug: google-search-history
categories: [tracking]
sources:
  - title: Opt out of AI training for Google Search history
    url: https://blog.google/products-and-platforms/products/search/search-services-history-controls/
    publisher: Google
    date: 2026-11-30
  - title: Manage how your Search Services History is used to train Google generative AI models
    url: https://support.google.com/websearch/answer/18989250?hl=en
    publisher: Google
  - title: Find & manage Search Services History
    url: https://support.google.com/websearch/answer/17024959?hl=en
    publisher: Google
  - title: 尋找及管理搜尋服務記錄
    url: https://support.google.com/websearch/answer/17024959?hl=zh-Hant
    publisher: Google
  - title: Privacy Policy – Privacy & Terms – Google
    url: https://policies.google.com/privacy?hl=en
    publisher: Google
    date: 2026-11-30
  - title: Get started with Search Services History & Search Services Personalization
    url: https://support.google.com/websearch/answer/17025248?hl=en
    publisher: Google
  - title: Google to stop blocking search history for users who opt not to share it for AI training
    url: https://therecord.media/google-allows-search-history-users-opt-out-ai-training
    publisher: The Record
    date: 2026-11-30
  - title: "If you use Google, you're training its AI. Here's how to opt out."
    url: https://techcrunch.com/2026/07/06/if-you-use-google-youre-training-its-ai-heres-how-to-opt-out/
    publisher: TechCrunch
    date: 2026-07-06
  - title: DuckDuckGo Privacy Policy
    url: https://duckduckgo.com/privacy
    publisher: DuckDuckGo
  - title: About SearXNG
    url: https://docs.searxng.org/user/about.html
    publisher: SearXNG
  - title: Advisory Guidelines on Use of Personal Data in Generative AI
    url: https://www.pdpc.gov.sg/assets/143cb9d4-532e-4cca-9a77-bcc0415ca294
    publisher: Personal Data Protection Commission, Singapore
    date: 2026-07-20
  - title: 個人資料保護法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=I0050021
    publisher: Laws & Regulations Database of the Republic of China (Taiwan)
  - title: 안전한 인공지능 개발을 위한 개인정보 활용 특례 신설 「개인정보 보호법」 개정안 국회 본회의 통과
    url: https://www.pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=C020010000&nttId=12391
    publisher: Personal Information Protection Commission, South Korea
    date: 2026-08-20
authors:
  - anoni-net
---

While Search Services History is on, activity in Google Search, Maps or Shopping may be used to train Google's generative AI models, and the only way to opt out has been to turn the history off altogether. On 30 November Google announced a new setting that lets users keep the history while keeping future activity out of training. The announcement says the setting will roll out globally over the coming months without giving a date for any region, and according to the English help page it may not have reached a given account yet.

Search Services History, a setting Google split off from Web & App Activity, controls whether activity in seven services, namely Search, Maps, Shopping, Flights, Hotels, Translate and News, is saved to the Google Account. With it on, users can look back at past searches and resume earlier conversations in AI Mode (the AI feature in Google Search that answers questions conversationally). According to the help page, turning it off means new activity is neither saved to the account nor used to train generative AI models, unless the user provides feedback or it is necessary for safety purposes. Features that rely on past activity may become less personalized or stop working.

Until now, users had to choose between keeping their history and opting out of training. In June Google emailed users that Search Services History and saved media such as images and audio recordings would be used to develop and improve its services, including AI models; the contents of the email come from a TechCrunch report in July. The Record reported that many people missed the email, whose subject line did not mention AI.

The new setting is on the Search Services History page in My Google Activity, and the training checkbox is labelled "Allow model training with your Search Services History". As of 6 December, the Traditional Chinese version of the help page did not yet include this checkbox. With it unchecked, future history is not used to train Google's generative AI models, except where the user submits feedback or it is necessary for safety purposes. A second checkbox, which is off unless the user turns it on, covers human review of saved images and audio; with it off, that material may still be used for training but is not passed to human reviewers.

Both checkboxes apply only to the seven services above, and activity in Gemini and YouTube is managed by their own settings (for Gemini, see our [Scope and opt-out of model training on Gemini personal account chats](https://anoni.net/news/en/2026/11/gemini-chat-training/){target="_blank"}). The new setting covers future activity only, so history saved while the box was checked can still be used for training unless the user deletes it from Search Services History. Anything already selected for a training dataset stays there even if the history is deleted, because, according to the help page, it is no longer connected to the account.

:::figure Keeping Google search history out of AI training, December 2026
People who already see the checkbox can uncheck it and keep their history, and future history is not used to train generative AI models. Those who do not see it yet have to turn the history off for now. Feedback you submit and use necessary for safety purposes are exceptions.
- `you` You
- `goal` Opting out of AI training
- `shown` Checkbox available
- `uncheck` Uncheck it
- `kept` History stays
- `missing` No checkbox yet
- `off` History off
:::

## Perspective {#perspective}

People who already see the checkbox can confirm that the history is still on and then uncheck it, and for those who do not see it yet, turning the history off is the only option until it appears. According to the help page, accounts still on the older Web & App Activity setting are governed by that setting. Deleting an item that the timeline marks "This activity is eligible for model training" keeps it from being selected for training later, though anything already in a training dataset is retained for up to 4 years. Search Services History on Google Accounts obtained through a school is not used to train generative AI models in the first place, and work account users should first check whether an administrator has already disabled training.

The checkbox covers generative AI models, meaning models that produce new content. According to the help page, history can still be used outside training to respond to feedback, debug issues, keep Google safe and comply with legal obligations. Traditional machine learning models that do not generate new content, such as those for spell check and search ranking, are also outside the checkbox's scope. History used for training may be reviewed by humans, and Google describes two safeguards: disconnecting the data from the account before training or review, and filters designed to automatically remove a broad range of identifying information and sensitive personal information.

People who do not want their searches kept in their Google Account can sign out before searching; according to Google's help page, signed-out activity is not associated with any account but may still be used to train Google's generative AI models. For people who switch to DuckDuckGo, search history is not saved under its privacy policy, and the only queries kept are anonymous ones disconnected from identifiers such as IP addresses. SearXNG is an open-source metasearch engine (a tool that passes queries on to other search engines and combines the results), and people concerned about logs can take its source code and run it themselves. On a public instance run by someone else, queries pass through that operator's server, and whether logs are kept is up to the operator.

Google lists no exclusions from the rollout and gives no date for any region, and the rules on training with users' personal data differ across Asia. Under guidance that Singapore's Personal Data Protection Commission (PDPC) issued on 20 July 2026, organisations relying on consent to train generative AI models on users' personal data may not use a general notice and are encouraged to offer an easily accessible opt-out where practicable. As of 23 October 2026, Taiwan's Personal Data Protection Act had no provision on AI training, and its Article 20 confined private-sector use of personal data to the specific purpose of collection, so training beyond the purpose people were told about would need another legal basis. South Korea's amendment for AI development, passed on 20 August 2026, permits using personal information only where pseudonymised or anonymised data would not suffice, there is a public or social need and the Personal Information Protection Commission approves; taking effect six months after promulgation, it was not yet in force as of 23 October 2026.

For people who rely on their search history but do not want it used for generative AI training, the new checkbox is the most direct option, at the cost of the history staying in the account. For those who do not need the history, turning it off or switching to another search engine keeps future activity out of the Google Account.
