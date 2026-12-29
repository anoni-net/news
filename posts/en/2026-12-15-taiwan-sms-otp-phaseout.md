---
title: Taiwan's planned phase-out of SMS OTPs for online banking transfers to non-designated accounts
short_title: Taiwan's online banking SMS OTP phase-out
description: In a press release on 7 December, Taiwan's Financial Supervisory Commission said it expects SMS one-time passwords for transfers to non-designated accounts in online and mobile banking to be phased out by the end of the first quarter of 2027. As of 12 December, the verification methods that will replace them were still under study. The methods mentioned so far, biometrics and a bound phone, both complete verification on the phone itself.
meta_description: Taiwan's FSC expects SMS one-time passwords for online banking transfers to non-designated accounts to be phased out by the end of Q1 2027.
date: 2026-12-15T00:00:00+08:00
slug: taiwan-sms-otp-phaseout
categories: [finance]
regions:
  - TW
follows:
  - 2026-12-03-android-drama-trojan
sources:
  - title: 因應近期金融資安事件，金管會督促業者加速檢視防護並加快應變步調
    url: https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0&mcustomize=news_view.jsp&dataserno=202612070004&dtable=News
    publisher: 金融監督管理委員會
    date: 2026-12-07
  - title: 金管會督促金融業加快資安防護及應變步調，明年第1季底逐步汰除網銀非約定轉帳簡訊OTP
    url: https://www.ithome.com.tw/news/181094
    publisher: iThome
    date: 2026-12-08
  - title: 網銀盜轉案　金管會：檢討OTP驗證、公會明年首季提報告
    url: https://cna.com.tw/news/afe/202611300069.aspx
    publisher: 中央社
    date: 2026-11-30
  - title: 網銀簡訊OTP明年退場！非約定轉帳替代方式、免換機條件與防盜整理
    url: https://news.tvbs.com.tw/life/4062917
    publisher: TVBS 新聞
    date: 2026-12-09
  - title: 假追劇App藏木馬 遙控手機盜轉存款！刑事局拆解手法 籲民眾牢記「防盜三二一」
    url: https://www.moi.gov.tw/News_Content.aspx?n=4&s=343530
    publisher: 內政部警政署
    date: 2026-11-26
  - title: Authenticators
    url: https://pages.nist.gov/800-63-4/sp800-63b/authenticators/
    publisher: NIST
    date: 2025-07-31
  - title: "New Anti-Digital Fraud Measures: “E-Banking Security ABC”"
    url: https://brdr.hkma.gov.hk/eng/doc-ldg/docId/getPdf/20250411-3-EN/20250411-3-EN.pdf
    publisher: Hong Kong Monetary Authority
  - title: Banks in Singapore to Strengthen Resilience Against Phishing Scams
    url: https://www.mas.gov.sg/news/media-releases/2024/banks-in-singapore-to-strengthen-resilience-against-phishing-scams
    publisher: Monetary Authority of Singapore
    date: 2024-07-09
  - title: Governor's Speech at the Launching of Financial Crime Exhibition
    url: https://www.bnm.gov.my/-/financial-crime-exhibition-speech-en
    publisher: Bank Negara Malaysia
    date: 2022-09-26
authors:
  - anoni-net
---

The one-time code a bank sends by text for an online transfer is stored in the phone's message inbox, where an app on an Android phone that has been given the SMS permission may be able to read it. In a press release on 7 December, Taiwan's Financial Supervisory Commission (FSC) said it expects SMS OTPs (one-time passwords) for "non-designated transfers" in online and mobile banking to be phased out gradually by the end of the first quarter of 2027, without saying whether that is when the phase-out starts or when it is complete. A non-designated transfer is one to an account the customer has not registered with the bank in advance, and it is the only item the press release lists for the phase-out; a summary by the broadcaster TVBS also notes that SMS OTPs for online credit card payments are not included. Readers who bank outside Taiwan are not affected.

The press release opens with abnormal or unauthorised transfers from the accounts of online banking customers at domestic banks, and lists the SMS OTP phase-out among the supporting measures in response. According to an announcement from the Criminal Investigation Bureau (CIB), by 21 November it had received more than 100 reports of such transfers, with losses of over NT$17.42 million. The CIB found a fake short-drama app on the phones of some victims, and its assessment is that the criminals used an Android trojan installed through it, which can read and delete text messages and operate the phone remotely.

:::figure Possible Android trojan access to SMS verification codes
The bank's SMS code is stored in the phone's message inbox. The Criminal Investigation Bureau's assessment is that the Android trojan that criminals installed through a fake app can read and delete text messages and operate the phone remotely.
- `phone` Your phone
- `read` Reads
- `remote` Remote control
- `bank` Bank
- `code` SMS code
- `trojan` Trojan
- `criminal` Criminals
:::

What will replace the text messages is still under study. In the press release, the FSC only says it is studying how to strengthen verification for transfers, with face and fingerprint recognition as its examples. According to TVBS's account of an FSC press conference, a deputy director-general of the FSC's Banking Bureau said any design that meets the current security control rules can be used, for example a bound phone combined with a transfer password. TVBS's summary also says that a phone without biometric features does not necessarily have to be replaced.

The Bankers Association is studying two further options, and neither had been settled as of 12 December. One pairs the OTP with shaking the phone, and TVBS's report notes that this does not mean every bank will adopt it. As TVBS relays the deputy director-general's explanation, only the person who receives the text knows to shake the phone, so when criminals are operating it remotely, the user gets no prompt and does not shake it. The other option is to have banking apps detect abnormal programs or trojans on the phone.

Whether OTPs are dropped entirely or retired step by step depends on a report the Bankers Association expects to submit in February 2027. According to the Central News Agency, the director-general of the Banking Bureau said the association had discussed two considerations: OTPs are more convenient for some low-risk services, and not everyone's phone may support face or fingerprint recognition.

## Perspective {#perspective}

In SP 800-63B-4, the digital identity guidelines of the US National Institute of Standards and Technology (NIST), codes sent by text or voice call over the telephone network were the only "restricted" authenticator at the time the guidelines were published. An organisation that uses this method has to assess and accept its risks, offer at least one alternative that is not restricted while informing users of the risks, and plan in advance how to migrate if the method can no longer be used.

The biometrics named in the press release and the bound phone mentioned by the deputy director-general both complete verification on the reader's own phone, just as SMS OTPs do. The trojan described in [our 3 December article](https://anoni.net/news/en/2026/12/android-drama-trojan/){target="_blank"} also operated the victims' own phones. Judging by the two designs the Bankers Association is studying, whether a new method can stop remote control depends on whether the one finally adopted requires the account holder to be physically operating the phone. The other condition is whether a banking app can detect that the phone is being controlled remotely.

SMS OTPs remain in use until they are phased out, and the CIB's advice against this kind of trojan focuses on where apps are installed from and on the Accessibility permission. The CIB says not to install apps from websites, links or groups outside the official app stores, and not to follow someone else's instructions to turn on the Accessibility permission for an app of unknown origin. The CIB also recommends checking Accessibility in the phone's settings (some manufacturers use a different name for this menu) to see whether any app you do not recognise has been turned on there.

In an annex issued in April 2025, the Hong Kong Monetary Authority (HKMA) expected banks, by the fourth quarter of 2025, to let customers who have a mobile banking app confirm internet banking logins and high-risk transactions through a bound device by default instead of SMS OTPs. SMS OTPs can still be used where customers have a legitimate need, for example because they have no mobile banking app, or where they explicitly choose them. In every case where SMS OTPs are still allowed, banks are expected to apply risk-management measures to high-risk transactions, including a "cooling-off" period so that customers have time to review and report unauthorised activity. The FSC's press release does not mention any exception or alternative for customers in Taiwan who do not use a mobile banking app.

Elsewhere in Asia, earlier moves away from SMS codes covered logins in Singapore and transfers and payments in Malaysia. In July 2024, the Monetary Authority of Singapore (MAS) and the Association of Banks in Singapore announced that major retail banks would progressively phase out OTPs for account login by customers using digital tokens within three months. In Malaysia, the governor of Bank Negara Malaysia announced in September 2022 that financial institutions must migrate from SMS OTPs to more secure authentication for online activities or transactions relating to account opening, fund transfers and payments, and changes to personal information and account settings, and said that the major banks had already begun migrating at that time.

The replacement methods are still under study, and readers do not need to change phones or settings in advance of the phase-out. In February 2027, watch for the Bankers Association's report and for the replacement verification methods announced by your own bank.
