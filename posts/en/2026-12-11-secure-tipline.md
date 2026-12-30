---
title: Choosing a secure tipline and checking its contact details
short_title: Choosing and checking a secure tipline
description: A digital security trainer at the Freedom of the Press Foundation (FPF), replying to a newsroom that wants to set up a tipline, lists 12 questions to ask before choosing one. People preparing to leak can check for themselves whether the address of the anonymous submission system SecureDrop matches the directory record, but a matching Signal username does not guarantee the account is still in the organisation's hands.
meta_description: An FPF trainer lists 12 questions for newsrooms choosing a tipline. Sources can check SecureDrop addresses, but a Signal username can change hands.
date: 2026-12-11T00:00:00+08:00
slug: secure-tipline
categories: [press]
sources:
  - title: "Ask a security trainer: Picking a secure tipline"
    url: https://freedom.press/digisec/blog/ask-a-security-trainer-picking-a-secure-tipline/
    publisher: Freedom of the Press Foundation
    date: 2026-11-30
  - title: Lessons from The Intercept’s Signal tipline username breach
    url: https://freedom.press/digisec/blog/lessons-from-the-intercepts-signal-tipline-username-breach/
    publisher: Freedom of the Press Foundation
    date: 2026-07-08
  - title: Security considerations for confidential tip pages
    url: https://freedom.press/digisec/blog/security-confidential-tip-pages/
    publisher: Freedom of the Press Foundation
    date: 2020-09-17
  - title: Directory
    url: https://securedrop.org/directory/
    publisher: SecureDrop
  - title: ProPublica
    url: https://securedrop.org/directory/propublica/
    publisher: SecureDrop
  - title: Hush Line
    url: https://hushline.app/
    publisher: Hush Line
  - title: 公益揭弊者保護法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=I0070012
    publisher: 全國法規資料庫
  - title: How to bypass censorship and connect to Tor from different countries or regions
    url: https://support.torproject.org/tor-browser/circumvention/connecting-from-censored-regions/
    publisher: Tor Project
related:
  - title: What Is Tor?
    url: https://anoni.net/docs/en/tools/what-is-tor/
  - title: Journalists and source protection
    url: https://anoni.net/docs/en/scenarios/journalist/
authors:
  - anoni-net
---

People who want to leak to the press have only the contact details an organisation publishes, and only the newsroom knows where the receiving device is kept and who inside can read the tips. A newsroom planning a secure tipline wrote in to ask how to choose one. In a column on 30 November, a digital security trainer at the Freedom of the Press Foundation (FPF) replied with 12 questions to ask before choosing, and wrote that there are no easy answers. What someone preparing to leak can check for themselves is whether the contact details an organisation publishes match the public record.

When a source only needs the content kept confidential, an end-to-end encrypted messaging app keeps even the service provider from reading the messages, and many newsrooms use Signal. When a source needs to hide their identity as well, the trainer considers that a dedicated submission system such as SecureDrop may be a better fit, provided the newsroom has a hardware budget and a certain level of technical skill. The other questions include where the receiving device is kept, how many people can read the tips, the budget, and how likely the newsroom is to receive legal requests.

On the leaker's side, the risk lies in the contact details themselves: the Signal username a news site listed on its tips page fell into someone else's hands, and that person used it to impersonate the site. According to the Drop Site News report cited by FPF, social media accounts had been soliciting tips under the username since at least February. Throughout the impersonation, the news site's tips page still listed the same username. When FPF wrote up the incident in July, it was still unclear how the account had been lost.

In the SecureDrop directory, each listed organisation has its own page recording its onion address, a 56-character string that can only be reached over Tor (the onion routing network). When the address on an organisation's own tips page does not match the directory record, the organisation's directory page carries a warning not to contact that SecureDrop.

:::figure SecureDrop address check before sending a tip
Before sending a tip, compare the onion address on the organisation's tips page with the one in the SecureDrop directory. Submit only if the two match, and do not submit anything if they differ.
- `you` You
- `compare` Compare addresses
- `page` Tips page
- `directory` Directory
- `same` Match
- `different` No match
- `send` OK to send
- `stop` Do not send
:::

## Perspective {#perspective}

A Signal account that goes unused for 120 days is deactivated automatically, and its username becomes available for anyone to register; this is FPF's inference from Signal's code. About a week after an account changes its username, the old one likewise becomes available. Under this mechanism, even a username that matches the tips page character for character does not show that the account is still in the organisation's hands. An onion address, by contrast, is derived from the service's public key, and only whoever holds the matching private key can run a service at that address.

When an organisation receives tips through SecureDrop and is listed in the directory, someone preparing to leak can open the organisation's tips page and its directory page in Tor Browser and compare the 56-character addresses. If they do not match, do not submit anything. When an organisation is not in the directory, or receives tips only through Signal, the leaker has no public record like this to check against. Signal's strength lies in protecting content: messages are end-to-end encrypted, and usernames mean a leaker does not have to hand over a phone number.

The open-source tip platform Hush Line takes a different approach. According to its website as of 7 December, the operators verify accounts for organisations and individuals free of charge, so that leakers know their messages are reaching the right recipient.

Whatever channel is used, FPF advises against making contact from a work device, account or network, or through any channel an employer might see. When someone connects to SecureDrop over Tor, their internet provider cannot tell what they are doing, but can tell that they are using Tor. On networks where Tor traffic draws attention, using Tor can itself be a problem.

As of 7 December, Taiwan's Public Interest Whistleblower Protection Act covers whistleblowers in the public sector and in state-owned enterprises and government-controlled businesses, organisations and institutions. It protects reports to registered media companies under conditions such as the receiving agency not giving notice of an investigation within 20 days, and on that route the whistleblower reports under their name. The Act's protection and an anonymous tipline are therefore two separate matters; the duty of confidentiality it imposes applies to the receiving agencies and the people handling the case. In mainland China, checking an onion address first requires reaching the Tor network, for which the Tor Project's support page recommends Tor Browser's Connection Assist and then WebTunnel bridges.

A newsroom setting up a tipline can first decide whether its sources need the content kept confidential or need their identity hidden as well, then weigh the budget and the team's technical skills when choosing tools. For newsrooms receiving tips on Signal, FPF recommends keeping the account active, changing the username as rarely as possible, and turning on Registration Lock. Once it is on, someone who obtains the phone number cannot take over the account without the PIN the owner set. If the username has to change, post the new contact details on the tips page and on social media accounts.
