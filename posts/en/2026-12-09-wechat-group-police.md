---
title: Chinese police contact with members of an overseas WeChat group and a researcher's surveillance hypothesis
short_title: Overseas WeChat group and Chinese police
description: For people using WeChat outside China, a single group member registered with a mainland Chinese number could put the whole group's conversations under the watch of Chinese authorities. A Citizen Lab researcher put forward this hypothesis in an interview with the Guardian, after members of an overseas group were contacted by Chinese police. Earlier Citizen Lab experiments confirmed that messages sent or received by +86 accounts are filtered for keywords, and that files passed between overseas accounts are analysed and used to extend censorship, but this research did not show that data was handed to the police.
meta_description: A Citizen Lab researcher suggests one +86 member could expose a whole overseas WeChat group to Chinese surveillance, after police contacted members.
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
  - title: 中华人民共和国网络安全法 (Cybersecurity Law of the People's Republic of China)
    url: https://www.cac.gov.cn/2025-12/29/c_1768735112911946.htm
    publisher: Cyberspace Administration of China
    date: 2025-12-29
authors:
  - anoni-net
related:
  - title: The Scope of End-to-End Encryption
    url: https://anoni.net/docs/en/basics/e2ee/
  - title: Secure messaging compared
    url: https://anoni.net/docs/en/tools/messaging-comparison/
---

For people using WeChat outside China, a single group member registered with a mainland Chinese phone number (country code +86) could put the whole group's conversations under the watch of Chinese authorities. Citizen Lab summarised this hypothesis on a page published on 2 December. One of its researchers put it forward in an interview with the Guardian after members of an overseas WeChat group discussing a vigil were contacted by Chinese police. The hypothesis also covers the other members of such a group, even when all of them use overseas accounts registered with phone numbers from outside mainland China.

In the sequence the researcher suggested, WeChat may have reported the group to some Chinese government body, which then identified the members and instructed local public security organs to contact them.

Under WeChat's privacy policy, data from overseas accounts is stored on servers in Singapore and Malaysia, and data from users in Hong Kong and Macao is stored in Hong Kong. When an overseas account chats with a +86 account, information is shared with Weixin, the mainland Chinese version of the app, and processed in mainland China to the extent needed for the two to work together. Under the same policy, WeChat may provide data to authorities with jurisdiction when directed by a court or an authority, or when compelled by law.

Messages sent or received by +86 accounts are checked against a keyword list on WeChat's servers, and a message containing a blocked keyword is never delivered, without the user being told. This filtering is documented in a report cited on that Citizen Lab page, and it still applies after such an account is switched to an international number. In the tests for that report, more keywords were blocked in group chats than in one-to-one chats.

Files and images sent in a group made up entirely of overseas accounts are still analysed. In an experiment for another report, Citizen Lab first sent sensitive documents that had never circulated before to a group containing only overseas accounts. When the same documents were later sent to a +86 account they were blocked on the spot, while documents that had not first passed between overseas accounts were not blocked in real time. The report's conclusion was that the documents had been analysed during the earlier transmission and added to the censorship list used to filter +86 accounts, while the transmission between overseas accounts was not itself blocked.

:::figure Files from overseas accounts and WeChat's censorship list
Citizen Lab concluded from an experiment that sensitive documents sent between overseas accounts were not blocked, but were analysed on the way and added to a censorship list. When the same documents were later sent to a +86 account, they were blocked on the spot.
- `between` Between overseas accounts
- `you` You
- `server` WeChat
- `member` Recipient
- `analysed` File analysed
- `list` Censorship list
- `blocked` Blocked later
- `mainland` +86 account
:::

## Perspective {#perspective}

Judging from the scope of the two reports, the parts of the researcher's hypothesis backed by experiments are that messages sent or received by +86 accounts are checked against keywords on the server, and that files passed between overseas accounts are analysed. The experiment in the second report tested only files, not text messages between overseas accounts. Neither report shows that data was handed to law enforcement, and the step from the group being reported to public security organs contacting its members lies outside what the reports covered.

Mainland Chinese law does place a general duty on platforms to assist public security and state security organs. Article 30 of the Cybersecurity Law, as amended in October 2025, requires network operators to provide technical support and assistance to these organs in their lawful work of safeguarding national security and investigating crime (text checked on 6 December 2026). The article sets out an obligation for operators in general, and does not refer to this case or to accounts registered outside mainland China.

Files passed between overseas accounts end up on the censorship list used to filter +86 accounts, and from this we infer that those files are not protected by end-to-end encryption while they pass through WeChat's servers. With end-to-end encryption, messages are encrypted and decrypted only on the sender's and recipient's devices, so the servers relaying them hold nothing but encrypted data and the operator cannot read the content.

Signal and SimpleX are both messaging apps that use end-to-end encryption, and under both apps' privacy policies the operator cannot read message content. Registering a Signal account requires a phone number, while SimpleX delivers messages without identifiers such as phone numbers, email addresses or usernames.

Surveillance Self-Defense, the digital security guide from the Electronic Frontier Foundation (EFF), says end-to-end encryption protects only content. Metadata such as who you are in contact with and when falls outside that protection. A group conversation appears in full on every member's device, and any member can take a screenshot or forward it. If someone else gets hold of a member's phone or account, the conversation goes with it.

A group that needs to discuss topics Chinese authorities might regard as sensitive can agree to move to an end-to-end encrypted messaging app. That requires every member to install the same app. Once the group has switched, the operator cannot read message content, but metadata and leaks from members' own devices remain risks that a change of app cannot remove.
