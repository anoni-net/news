---
title: India's SIM binding requirement for messaging apps
short_title: India's SIM binding for messaging apps
description: India's Department of Telecommunications is requiring major messaging apps that register users by Indian mobile number, such as WhatsApp, Telegram and Signal, to confirm from 1 January 2027 that the SIM for the registered number is in the phone. Apps will check existing accounts themselves, and accounts that cannot complete binding may be restricted in phases and eventually logged out. Judging from that scope, accounts registered with numbers from elsewhere are not affected.
meta_description: From 1 January 2027, India requires WhatsApp, Telegram, Signal and other apps to check that the SIM for a registered Indian number is in the phone.
date: 2026-12-25T00:00:00+08:00
slug: india-sim-binding
categories: [mobile]
regions:
  - IN
sources:
  - title: SIM binding directions to messaging app providers effective from 1.1.2027
    url: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2348812
    publisher: Press Information Bureau
    date: 2026-12-12
  - title: DOT's directions for SIM binding for prevention of misuse of telecommunication identifiers for ensuring telecom cyber security
    url: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2197146
    publisher: Press Information Bureau
    date: 2025-12-01
  - title: sim-binding-walk-back-direction.txt
    url: https://www.medianama.com/wp-content/uploads/2026/12/sim-binding-walk-back-direction.txt
    publisher: MediaNama
  - title: SIM binding starts on 1 January 2027. DoT has not published the directions that require it.
    url: https://internetfreedom.in/sim-binding-starts-on-1-january-2027-dot-has-not-published-the-directions-that-require-it/
    publisher: Internet Freedom Foundation
    date: 2026-12-16
  - title: Exclusive-India backs down from SIM-binding rule for WhatsApp and others after industry pushback
    url: https://www.thestar.com.my/tech/tech-news/2026/12/10/india-drops-plan-mandating-whatsapp-other-apps-to-link-sim-card-or-app-will-stop-working
    publisher: Reuters (via The Star)
    date: 2026-12-10
  - title: WhatsApp's biggest market is becoming its toughest test
    url: https://techcrunch.com/2025/12/14/whatsapps-biggest-market-is-becoming-its-toughest-test
    publisher: TechCrunch
    date: 2025-12-14
  - title: SubscriptionManager
    url: https://developer.android.com/reference/android/telephony/SubscriptionManager
    publisher: Android Developers
  - title: Frequently Asked Questions
    url: https://getsession.org/faq
    publisher: Session
  - title: simplex-chat/simplex-chat
    url: https://github.com/simplex-chat/simplex-chat
    publisher: GitHub
  - title: 行動寬頻業務管理規則
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=K0060091
    publisher: 全國法規資料庫
  - title: Real-name Registration Programme for Subscriber Identification Module (SIM) Cards
    url: https://www.ofca.gov.hk/en/consumer_focus/guide/hot_topics/sim_registration/index.html
    publisher: Office of the Communications Authority
  - title: Services-Based Operations (Individual) Licence
    url: https://www.imda.gov.sg/-/media/imda/files/regulations-and-licensing/licensing/telecommunication/services-based-operations-licence/sbotemplate.pdf
    publisher: IMDA
    date: 2025-12-01
  - title: 전기통신사업법
    url: https://www.law.go.kr/법령/전기통신사업법
    publisher: 국가법령정보센터
  - title: Act on Identity Confirmation, etc. Performed by Mobile Voice Communications Carriers for their Subscribers, etc. and Prevention of Wrongful Use of Mobile Voice Communications Services
    url: https://www.japaneselawtranslation.go.jp/en/laws/view/3770
    publisher: Japanese Law Translation
  - title: 令和8年版情報通信白書
    url: https://www.soumu.go.jp/johotsusintokei/whitepaper/ja/r08/html/nd222640.html
    publisher: 総務省
authors:
  - anoni-net
---

Registering for a messaging app with a mobile number usually means entering one SMS verification code when the account is opened, and the account keeps working even if the SIM card is later replaced. India's Department of Telecommunications (DoT) is requiring apps to keep confirming that the SIM for the registered number is in the phone, with effect from 1 January 2027. The requirement covers major messaging apps that register users by Indian mobile number, such as WhatsApp, Telegram and Signal. Judging from that scope, accounts registered with numbers from Taiwan, Hong Kong or elsewhere are not affected.

From 1 January, new accounts can be created only with SIM binding, while accounts that already exist on 31 December will be checked automatically by the app. The requirement comes from directions DoT issued in November 2025, and the deadline has been extended since. Reuters reported on 10 December that India had backed down after industry objections, but what was relaxed is the handling of existing accounts, and the binding requirement itself has not been dropped.

Existing accounts will be dealt with step by step, and users may receive in-app notifications if their phone has two SIMs, no SIM or a different SIM. If an account still cannot be bound after assistance, the provider may restrict its use in phases and, "after adequate opportunity", log it out. Users who have been logged out can log in again once they meet the binding requirements.

:::figure SIM checks from 2027 for accounts on Indian mobile numbers
The requirement covers messaging app accounts registered with Indian mobile numbers, and numbers from elsewhere are outside its scope. An account can continue if the registered SIM is in the phone. One that still cannot be bound after assistance may be restricted in phases and finally logged out.
- `you` You
- `other` Number from elsewhere
- `exempt` Not covered
- `indian` Indian number
- `check` SIM in the phone
- `continue` Continue
- `unbound` Still not bound
- `limited` Limits, logout
:::

When changing phones, the SIM for the registered number has to move to the new phone too, judging from what the app checks. Travellers who leave that SIM in the phone and use roaming are not affected, according to DoT's 2025 press release. Those who switch to a local SIM may receive notifications, because the registered SIM is no longer in the phone. As of 22 December, DoT had not separately explained how such cases will be handled.

Web versions used on a computer can continue to be used after being linked to the phone with the SIM, and the computer does not need a SIM of its own. Earlier reports described web versions being logged out every six hours. According to the Internet Freedom Foundation (IFF), an Indian digital rights organisation, the government's April 2026 answer to Parliament had already replaced this with risk-based decisions.

It is still unclear whether several other measures, set out in a letter DoT sent to providers on 10 December, apply. The letter calls for a check at least once every 24 hours, further checks when an account is first registered outside India or logs in from a risky location, and immediate logout of web sessions based on the risk checks. Where checks and notifications bring no result, providers may have communications with such accounts "visibly and prominently identified to other app users" to alert them to the risks.

The 12 December press release does not mention these measures, and the account of the letter here is based on a transcription posted by MediaNama, made from a copy shared publicly by a journalist. IFF's article says that neither users nor the companies have been told whether the press release or the letter governs.

## Perspective {#perspective}

Once an Android app has permission to read the phone's state, it can ask the system which active SIM cards are in the device. Android's developer documentation cautions that the phone number the system provides may not be correct and needs additional verification before being used for security-related purposes. Confirming that the SIM in the phone is the one the account was registered with may therefore also take an SMS or help from the mobile operator. One app already uses SMS: according to IFF, Arattai, from the Indian company Zoho, asks users to send a text message from the number, which needs an active plan.

Mobile numbers have to be registered under a real name in many places, prepaid cards in Taiwan and Hong Kong included, so an account registered with a number is already indirectly tied to the person who registered it. Continuous checking confirms one more thing, namely which phone the SIM registered in someone's name is in right now. IFF is concerned that daily checks will create records, and the published documents do not say what is recorded, how long it is kept or which agencies may obtain it. The purpose given in DoT's 2025 press release is to tie every active account to "a live, KYC-verified SIM" (one whose holder's identity has been checked), restoring the traceability of numbers.

On fraud prevention, DoT's reasoning is that accounts keep working after the SIM is removed, deactivated or taken abroad, which lets people run scams with Indian numbers from outside the country. DoT puts cyber-fraud losses in 2024 at more than ₹22,800 crore (228 billion rupees). The Cellular Operators Association of India (COAI), an industry group of telecom operators, supports the requirement. IFF agrees that the fraud problem is real, but argues that a SIM obtained with forged papers stays in the fraudster's hands even after binding.

The industry group Broadband India Forum, whose members include WhatsApp's parent company Meta, argued that the directions could bring inconvenience and service disruption to ordinary users, and questioned whether they were technically feasible. TechCrunch quoted that statement in December 2025, when the directions still included the six-hour web logout. IFF considers travellers, families who share a phone and people whose number sits in a second handset the most likely to fail the check, and also notes that WhatsApp had proposed binding only accounts showing signs of risk. DoT's December press release, for its part, asks providers to take a "graded, non-intrusive approach" and to offer online assistance.

Messaging apps can also identify users without a phone number. Session requires neither a phone number nor an email address to register, and an account moves to a new device with a recovery password that users have to keep safe themselves. SimpleX assigns no identifiers to its users, and data about contacts and groups is stored only on their devices, with no user records on the servers. Without phone numbers, people cannot find each other through the numbers in their address books, so SimpleX users, for example, have to share an invitation link or scan a QR code.

In Singapore, South Korea and Japan, identity checks are likewise made when someone signs up for a mobile number. Singapore's licence template for operators requires them to register prepaid subscribers' names, addresses and identity document numbers. South Korea's Telecommunications Business Act requires designated operators to verify customers' identity when they sign a contract, and Japan's law on mobile voice contracts requires the same, with a 2026 amendment extending the duty to data SIMs. These rules, like those in Taiwan and Hong Kong, govern identity registration for the number itself, whereas India's requirement adds continued confirmation by the app.

Given the scope described above, people who registered with numbers from outside India do not need to change any settings. Those who registered with an Indian number can start by confirming that they still have that SIM and that it is in the phone they use the app on. Anyone who has already switched to a different SIM should watch for in-app notifications after 1 January. Completing the binding only keeps the account usable, and how records of the checks are kept still awaits an explanation from DoT or the providers.

Once the requirement takes effect, the things to look at are how each app carries out the checks, which functions it restricts, and whether DoT clarifies what happens when users travel abroad. Questions for assessing it include whether fraud using Indian numbers has fallen, how many ordinary users have been logged out, and how the records of the checks are kept.
