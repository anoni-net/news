---
title: Assessing channels for sources before the first contact
short_title: Protecting sources before first contact
description: A journalist asked how to help sources protect themselves, and a digital security trainer at a press freedom organisation began with risk assessment. The trainer advises journalists to publish safer channels before anyone gets in touch, and to say plainly that sources should not use work accounts, devices or networks. When a source has already made contact by ordinary email or phone, moving to a safer channel protects only the conversations that follow, and the earlier contact records do not disappear.
date: 2026-12-22T00:00:00+08:00
slug: source-self-protection
categories: [press]
sources:
  - title: "Ask a security trainer: How to tell sources to protect themselves"
    url: https://freedom.press/digisec/blog/ask-a-security-trainer-how-to-tell-sources-to-protect-themselves/
    publisher: Freedom of the Press Foundation
    date: 2026-12-16
  - title: Share and accept documents securely
    url: https://securedrop.org/
    publisher: SecureDrop
  - title: Download — Tor
    url: https://www.torproject.org/download/
    publisher: Tor Project
  - title: 電信管理法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=K0060111
    publisher: 全國法規資料庫
  - title: 通訊保障及監察法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=K0060044
    publisher: 全國法規資料庫
  - title: 刑事訴訟法（昭和二十三年法律第百三十一号）
    url: https://laws.e-gov.go.jp/law/323AC0000000131
    publisher: e-Gov 法令検索
related:
  - title: What Is Tor?
    url: https://anoni.net/docs/en/tools/what-is-tor/
  - title: Journalists and source protection
    url: https://anoni.net/docs/en/scenarios/journalist/
authors:
  - anoni-net
---

Much of what a journalist can do to protect a source has to begin before the source first gets in touch. A journalist wrote in to ask what to tell sources who want to know how to protect themselves, and a digital security trainer at a press freedom organisation replied in a column on 16 December. The journalist's first step is to name a preferred secure channel on their contact page, and to say plainly that sources should not get in touch from a work account, device or network. People thinking of passing information to the press can follow the same reminder and keep away from those channels.

Sources tend to use whichever channel the journalist has published in advance. Publish an email address and tips arrive by email; publish Signal contact details and they arrive as Signal messages. Any channel an employer might be able to see is unsuitable, which rules out public social media accounts as well as work accounts, devices and networks. The trainer recommends writing the contact page before anyone gets in touch and putting it where it is easy to find.

Which channel to choose depends on a risk assessment, and the party a journalist is guarding against is most likely the source's employer. As long as the channel is outside the employer's control, the journalist still has options. When in doubt, move the source to a safer channel wherever possible; the trainer's reasoning is that no one knows which conversation will turn out to be sensitive.

A safer channel needs end-to-end encryption, so that even the service provider cannot read the content, and Signal and WhatsApp have it by default. Encryption protects content, while metadata, meaning who contacted whom, when and for how long, is not protected on many platforms that do encrypt. Email metadata stays with the mail provider for as long as the messages exist, and call records may be kept by phone companies for months or years. According to the trainer, Signal retains only when an account was registered and when it last logged in, so the provider holds very little record of who has been in touch with whom.

When a source has already made contact by ordinary email or phone, the provider can read those conversations, and they have already left a trail of metadata with the provider. Journalists often stay on the source's channel to put them at ease, whereas the trainer tells sources "This is the easiest way to reach me" without necessarily bringing up security. Asking someone to switch channels works a lot of the time, but not every time. Even after the switch, the earlier trail may still show that the source and the journalist were in contact, and that might affect how the journalist uses the source's information for publication.

:::figure Contact records left behind after switching to a safer channel
When a source has contacted a journalist by ordinary email or phone, the provider already holds records of that contact. After the switch to a safer channel, those records may still show that the two were in touch.
- `source` Source
- `journalist` Journalist
- `before` Earlier email, calls
- `records` Records remain
- `after` Safer channel later
:::

## Perspective {#perspective}

End-to-end encryption protects only the content of messages. With ordinary email and phone calls, the record of who contacted whom and when is kept by mail providers and phone companies. Those records exist before anyone switches channels, and moving to Signal afterwards does not change them.

We would add SecureDrop, an open-source submission system, for sources who need to hide even their identity; how to choose one and check its address is covered in our [11 December article on secure tiplines](https://anoni.net/news/en/2026/12/secure-tipline/). Media organisations or NGOs set up SecureDrop themselves to receive documents from anonymous sources, and the SecureDrop website, opened in an ordinary browser, displays a notice that Tor Browser is needed to connect anonymously. Tor (the onion routing network) keeps the receiving end from learning the user's IP address, but without a bridge (an unlisted entry point into Tor), the internet provider and a company's network administrators can still tell that someone has connected to Tor. Using Tor on a work network may itself be visible to the employer, for the same reason it is worth staying off work networks in the first place.

The technically most secure tool is not necessarily the best choice for a source, and the trainer's example is a country where Signal is banned, where a source quite likely will not follow the journalist over. What the journalist is looking for is the least bad option for the other person.

Switching to an encrypted app does not erase records a phone company already holds: in Taiwan, the Telecommunications Management Act requires carriers to keep communication and billing records for a set period. Under the Communications Security and Surveillance Act, prosecutors in criminal investigations normally apply in writing to a court for an order to retrieve such records. For offences carrying a minimum sentence of ten years or more and for listed crimes such as robbery and fraud, prosecutors can retrieve them on their own authority, and police officers can do so with a prosecutor's permission. In Japan, under the Code of Criminal Procedure, investigators preparing a seizure or a production order can ask a carrier in writing not to erase specified communication records for up to 30 days, which can be extended where especially necessary to 60 days in total.

The trainer's advice is written for journalists, and does not discuss how much protection sources gain by avoiding work channels on their own. Anyone planning to submit through SecureDrop can get Tor Browser from the Tor Project's download page on a personal device and network, and connect from there.
