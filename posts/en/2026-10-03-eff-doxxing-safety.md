---
title: Doxxing prevention and incident response
description: "EFF published a two-part doxxing safety guide in late August: audit your own footprint, then log incidents, harden accounts and lock your phone number. It is written for US readers, but the footprint audit and account hardening work anywhere."
date: 2026-10-03T00:00:00+08:00
slug: eff-doxxing-safety
categories:
  - civil-society
related:
  - title: Getting Started with Password Managers
    url: https://anoni.net/docs/en/tools/password-manager/
  - title: Social media privacy settings
    url: https://anoni.net/docs/en/tools/social-media-settings/
sources:
  - title: "Doxxing Safety Pt I: Prevention and Footprint Management"
    url: https://www.eff.org/deeplinks/2026/08/doxxing-safety-pt-i-prevention-and-footprint-management
    publisher: Electronic Frontier Foundation
    date: 2026-08-31
  - title: "Doxxing Safety Part II: Incident Response"
    url: https://www.eff.org/deeplinks/2026/08/doxxing-safety-part-ii-incident-response
    publisher: Electronic Frontier Foundation
    date: 2026-08-31
  - title: The Personal Data (Privacy) (Amendment) Ordinance 2021
    url: https://www.pcpd.org.hk/english/data_privacy_law/amendments_2021/amendment_2021.html
    publisher: Office of the Privacy Commissioner for Personal Data, Hong Kong
    date: 2021-10-08
  - title: 個人資料保護法
    url: https://law.moj.gov.tw/LawClass/LawOldVer.aspx?pcode=I0050021
    publisher: 全國法規資料庫
    date: 2023-05-31
  - title: 最高人民法院 最高人民检察院 公安部印发《关于依法惩治网络暴力违法犯罪的指导意见》的通知
    url: http://gongbao.court.gov.cn/Details/12dfb372281fcfc26a1489d012108b.html
    publisher: 最高人民法院公报
    date: 2023-09-20
  - title: "Have I Been Pwned: Check if your email address has been exposed in a data breach"
    url: https://haveibeenpwned.com/
    publisher: Have I Been Pwned
  - title: FAQs - Have I Been Pwned
    url: https://haveibeenpwned.com/FAQs
    publisher: Have I Been Pwned
  - title: DROP for data brokers
    url: https://privacy.ca.gov/data-brokers
    publisher: California Privacy Protection Agency
  - title: Connecting to Tor from censored regions
    url: https://support.torproject.org/tor-browser/circumvention/connecting-from-censored-regions/
    publisher: Tor Project
  - title: Is http://www.torproject.org blocked in mainland China?
    url: https://en.greatfire.org/www.torproject.org
    publisher: GreatFire
  - title: Is https://haveibeenpwned.com blocked in mainland China?
    url: https://en.greatfire.org/https/haveibeenpwned.com
    publisher: GreatFire
authors:
  - anoni-net
---

On 31 August the Electronic Frontier Foundation (EFF), a US digital rights group, published a two-part guide to doxxing, which it defines as "the deliberate disclosure of personal information" to bully, harass or intimidate someone. Part I is about prevention, Part II about response. The guide is written for US readers, but auditing your footprint and hardening accounts work anywhere.

Prevention starts with auditing yourself: check breach databases, list the sites where your usernames are registered (EFF notes the results may not be entirely accurate) and set social media accounts to private. EFF names data brokers as a frequent source of doxxing material and cites a study finding DIY removal requests more effective than paid services, though slower; paid services can suit those who would rather delegate.

Once an incident starts, keep a log of times, places, people and what you saw. To check forums where harassers gather, EFF recommends Tor Browser (a browser that hides where you connect from) and no engagement. Turn on two-factor authentication, consider shutting down targeted accounts and, where providers offer them, add security passwords or PINs to phone and bank accounts to block SIM swapping, where an attacker impersonates you to take over your number and then the accounts tied to it. Friends can share the monitoring, and Part II suggests a PACE plan (primary, alternate, contingency, escape/emergency).

:::figure Doxxing preparation and response
Before anything happens, check whether your data has leaked, ask data brokers to delete it and set social accounts to private. Once an incident starts, log it first, then turn on two-factor authentication and, where your carrier offers it, a security password against SIM swapping.
- `before` Before
- `check` Check for leaks
- `remove` Request deletion
- `private` Private accounts
- `after` During an incident
- `log` Keep a log first
- `twofa` Two-factor login
- `pin` Carrier password
:::

## Perspective {#perspective}

Doxxers piece together scraps from breach databases, data brokers and public records into a dossier. Some remedies exist only in the US: address confidentiality programmes in some states, which substitute a proxy address in public records, and California's DROP, which lets residents send one deletion request to all active data brokers. Following EFF's Tor Browser advice takes an extra step in mainland China, where GreatFire's tests show torproject.org blocked (checked 29 September). The Tor Project recommends on its support page that users there get the browser through GetTor and connect with bridges (unlisted entry points to the Tor network).

Hong Kong made doxxing a specific offence in October 2021, punishable by up to HK$1,000,000 and five years in prison where specified harm is caused. The Privacy Commissioner for Personal Data, head of the city's privacy regulator, can also serve cessation notices to have doxxing content removed.

In mainland China, under 2023 guidelines on cyber violence from the Supreme People's Court, the Supreme People's Procuratorate and the Ministry of Public Security, organising a "human flesh search" to illegally collect citizens' personal information and publish it to the public at large is punished as the crime of infringing citizens' personal information in serious cases. Victims who can show an infringement is under way or imminent, and that delay would cause irreparable harm, can also seek an injunction under Article 997 of the Civil Code.

In Taiwan, unlawfully collecting or using personal data in a way liable to cause damage can bring up to five years in prison under Article 41 of the Personal Data Protection Act, to which a fine of up to NT$1 million may be added. The offence requires intent to obtain an unlawful gain for oneself or a third party, or to damage another person's interests.

Any complaint needs evidence, so keep screenshots and links in the incident log from the first message. Going to the police is a judgement call: EFF writes that "for many, talking to law enforcement will only make things worse."

The first step today is to enter your email address at Have I Been Pwned, a breach search site, to see whether it appears in any known data breach. When we checked on 29 September the search was free, needed no account and the site was English-only. GreatFire's last test, on 9 February 2026, found it reachable from mainland China, and it has not been retested since. If your address appears, EFF lists changing the address or phone number as an option, while calling it "extremely inconvenient".
