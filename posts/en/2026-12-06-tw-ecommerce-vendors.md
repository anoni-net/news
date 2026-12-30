---
title: Security incidents at Taiwanese e-commerce and e-invoicing providers, and fake order scams carrying real order data
short_title: PayNow, 91APP and BVShop breaches in Taiwan
description: From October to late November, several Taiwanese online store platforms, order management and logistics integration services, and e-invoicing providers were hit by security incidents one after another, and over the same period scam emails appeared that impersonated brands and carried people's real names and order data. People who have shopped on Taiwanese brands' official websites and receive a notice about a problem with an order can check the order through the official app or a web address they type themselves, and then call 165 to verify.
meta_description: Several Taiwanese store platforms and e-invoicing providers were breached from October to November, and scam emails carrying real order data followed.
date: 2026-12-06T00:05:00+08:00
slug: tw-ecommerce-vendors
categories: [security]
regions:
  - TW
sources:
  - title: 香帥蛋糕、一事製菓揭露資安事件，電子發票服務商PayNow對外API遭異常存取，波及500商家
    url: https://www.ithome.com.tw/news/180833
    publisher: iThome
    date: 2026-11-26
  - title: 電商開店平臺BVShop揭露遭異常自動化存取，已通知多個品牌與主管機關
    url: https://www.ithome.com.tw/news/180724
    publisher: iThome
    date: 2026-11-23
  - title: 91APP遭駭事件查出ARTEX攻擊痕跡，顯示不只日韓，臺灣也出現相關攻擊案例
    url: https://www.ithome.com.tw/news/179923
    publisher: iThome
    date: 2026-10-23
  - title: 電商資訊服務業者再傳資安事件，立富康內部管理帳密遭盜用
    url: https://www.ithome.com.tw/news/180755
    publisher: iThome
    date: 2026-11-24
  - title: 【資安週報】1102～1106，電商服務供應鏈資安風波多家同時延燒、永豐銀行異常轉帳確認為資安事件
    url: https://www.ithome.com.tw/news/180291
    publisher: iThome
    date: 2026-11-06
  - title: 115 年第三季遭冒名之高風險業者排名 請消費者慎防詐騙
    url: https://www.ey.gov.tw/File/9EDBBCB7A596C225
    publisher: 內政部警政署刑事警察局
  - title: 逾800萬個資外流 政院令部會督促企業、機構通知受害人
    url: https://udn.com/news/story/6656/9886069
    publisher: 聯合報
    date: 2026-11-18
  - title: simple-login/app
    url: https://github.com/simple-login/app
    publisher: GitHub
  - title: anonaddy/anonaddy
    url: https://github.com/anonaddy/anonaddy
    publisher: GitHub
  - title: 個人情報の保護に関する法律
    url: https://laws.e-gov.go.jp/law/415AC0000000057
    publisher: e-Gov法令検索
  - title: Personal Data Protection Act 2012, Part 6A
    url: https://sso.agc.gov.sg/Act/PDPA2012?ProvIds=P16A-
    publisher: Singapore Statutes Online
related:
  - title: Recognizing and preventing phishing
    url: https://anoni.net/docs/en/tools/phishing/
  - title: Email check for phishing and fake notifications
    url: https://anoni.net/gears/en/email-check/
authors:
  - anoni-net
---

An order notice can show your real name, phone number and purchases and still be fake. From October to late November, several Taiwanese online store platforms, logistics integration services that handle orders and shipping for brands, and providers that issue e-invoices were hit by security incidents one after another. Brands using these services have been telling members that their personal data may have leaked, and over the same period scam emails appeared that impersonated the brands and carried real order data. Readers who have not bought online from Taiwanese brands, and have not requested e-invoices from these merchants, are less affected by this wave.

Merchants on the online store platform BVShop reported that customers had received scam emails using their order data the day after BVShop detected abnormal access, a day before BVShop began notifying merchants. According to iThome, BVShop began notifying merchants in stages when it published its announcement on 17 November. In the incident at PayNow, a provider that issues e-invoices on merchants' behalf, the brand 一事製菓, one of its users, found impersonation scam messages from 22 November onward. After the brand raised them with its store platform the next day, the source was traced to PayNow.

Every company that published the leaked fields said credit card numbers were not among them, but names, phone numbers, addresses and order contents are already enough to write an order notification that looks real. A single provider handles data for hundreds of merchants at once, so when it is breached, the customers of all those merchants can be affected. According to PayNow's preliminary investigation as explained to iThome, about 500 merchants were affected, and the leaked data includes buyers' names, addresses, mobile phone numbers and invoice details. iThome's weekly roundup of 6 November had already reported that the 91APP incident affected more than a thousand brands.

:::figure Order data leaked from service providers and fake order notices
Brands pass order data to store platforms, logistics companies and e-invoicing providers. After a provider is breached, scammers use the real order data to send fake order notices.
- `leak` Leak
- `fake` Fake order notice
- `order` Order data
- `you` You
- `brand` Brand
- `vendor` Provider
- `scammer` Scammers
:::

In these messages and calls, scammers claim that an order has a problem, a payment was taken twice or a refund is due, and then ask the recipient to use an ATM or online banking; these are the scam lines PayNow warned consumers to watch for in connection with this incident. When Taiwan's Criminal Investigation Bureau (CIB) compiled third-quarter cases of impersonated businesses in October, it called the tactic of posing as a company's customer service a "fake purchase anomaly" (假消費異常) scam, with lines that also include an instalment plan or recurring charge supposedly set up by mistake. The scammers then pose as bank staff and ask victims to transfer money through online banking or buy game points to cancel the setting. The Executive Yuan's (Taiwan's cabinet) Anti-Fraud Command Center has also advised people not to panic when a caller can recite their national ID number or address, and to hang up and call the 165 anti-fraud hotline to check.

## Perspective {#perspective}

LifeCOM (立富康), which provides order management and logistics integration for online shops, had a set of internal admin credentials stolen. According to iThome's account of the company's statement, the attacker logged in with these valid credentials, so the related activity looked like normal behaviour. What leaked at 91APP and PayNow were keys (strings of characters that systems use to prove who they are to each other and to retrieve data). At 91APP the attacker obtained them after entering the internal network through an unpatched vulnerability in a third-party tool, and at PayNow they came from a compromised invoicing server.

To find out whether you are affected, you need to watch for notices from the brands you have bought from, and the Executive Yuan has asked ministries to press companies to notify the people concerned and post notices on the home page of their official website or in their app. LifeCOM told iThome that, because of its contracts and confidentiality obligations, it will not publish the list of affected brands on their behalf. The company also said it is introducing de-identification of personal data after shipment, meaning that once the goods are sent out, the personal data in the order is processed into a form that no longer identifies the person.

Japan and Singapore both set out in law how a provider tells the businesses whose data it handles about a breach. Under Article 26 of Japan's Act on the Protection of Personal Information, as in force on 9 October 2026, a contractor that notifies the entrusting business as the Personal Information Protection Commission's rules require does not have to report the breach to the commission or notify the people affected. Under section 26C of Singapore's Personal Data Protection Act 2012, a data intermediary must notify the organisation it works for without undue delay, and that organisation then assesses whether the breach must be reported to the regulator.

Using a different email alias for each shop means that when a fake order email later arrives at one alias, you can tell which shop the leak came from. SimpleLogin and addy.io both provide such forwarding addresses, and their source code is public on GitHub. An alias only helps with orders placed after you set it up: an email address that has already leaked does not change, and the mobile number and home address also stay in the order.

People who have shopped on Taiwanese brands' official websites, or requested e-invoices from these merchants, can start by logging in through the brand's official app or a web address they type themselves to check the order whenever a notice about an order problem arrives. The Anti-Fraud Command Center advises watching for notices on brands' official home pages and apps. Several merchants that use BVShop have also reminded customers not to click unknown links in messages, not to add unfamiliar accounts on the messaging app LINE, and not to give out verification codes or payment details. If in doubt, calling 165 lets you check before transferring money or using an ATM as the other party instructs, though names, phone numbers and addresses that have already leaked cannot be taken back.
