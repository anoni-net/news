---
title: Card skimmers hidden in the code of shopping websites
short_title: Card skimmers in online store code
description: Card numbers typed into a shopping website can be copied and sent away by code hidden in the page, possibly before the shopper has pressed the pay button. In December 2026, security firms found more than 200 furniture and appliance stores on the US e-commerce platform RenCommerce loading the same infected file, and a skimmer also turned up in the shopping cart of the certificate authority DigiCert.
meta_description: Code hidden in a checkout page can copy card details before the order is placed. More than 200 RenCommerce stores loaded the same infected file.
date: 2027-01-03T00:00:00+08:00
slug: card-skimming
categories: [finance]
sources:
  - title: WebRTC card skimmer targets furniture stores through RenCommerce's CDN
    url: https://sansec.io/research/rencommerce-webrtc-skimmer
    publisher: Sansec
    date: 2026-12-18
  - title: "One jQuery File, 285 Stores: The RenCommerce Card Skimmer"
    url: https://blog.report-uri.com/one-jquery-file-285-stores-the-rencommerce-card-skimmer/
    publisher: Report URI
    date: 2026-12-19
  - title: QuickFetch supply chain attacks hit DigiCert and Barnes & Noble
    url: https://sansec.io/research/quickfetch-supply-chain-attacks
    publisher: Sansec
    date: 2026-12-22
  - title: "Breach Roundup: DigiCert Falls to Digital Skimming Attack"
    url: https://www.bankinfosecurity.com/breach-roundup-digicert-falls-to-digital-skimming-attack-a-33819
    publisher: BankInfoSecurity
    date: 2026-12-24
  - title: "Magecart Hits the Fortune 100: Lowe's Infected With a Payment Card Skimmer"
    url: https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/
    publisher: Report URI
    date: 2026-12-16
  - title: "Magecart Supply Chain Attack: UserWay Accessibility Widget Compromised"
    url: https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/
    publisher: Report URI
    date: 2026-12-17
  - title: Retail technology. Experienced people.
    url: https://rencomgroup.com/pages/about-renaissance
    publisher: Renaissance
  - title: Important Updates Announced for Merchants Validating to Self-Assessment Questionnaire A
    url: https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a
    publisher: PCI Security Standards Council
    date: 2025-01-30
  - title: FAQ Clarifies New SAQ A Eligibility Criteria for E-Commerce Merchants
    url: https://blog.pcisecuritystandards.org/faq-clarifies-new-saq-a-eligibility-criteria-for-e-commerce-merchants
    publisher: PCI Security Standards Council
    date: 2025-02-28
  - title: "New Information Supplement: Payment Page Security and Preventing E-Skimming"
    url: https://blog.pcisecuritystandards.org/new-information-supplement-payment-page-security-and-preventing-e-skimming
    publisher: PCI Security Standards Council
    date: 2025-03-10
  - title: Apple Pay security and privacy overview
    url: https://support.apple.com/en-us/101554
    publisher: Apple
  - title: How virtual credit card numbers protect your information
    url: https://chase.com/personal/credit-cards/education/basics/how-virtual-credit-card-numbers-protect-information
    publisher: Chase
  - title: EMV® 3-D Secure
    url: https://www.emvco.com/emv-technologies/3-d-secure/
    publisher: EMVCo
  - title: 信用卡定型化契約範本
    url: https://law.banking.gov.tw/Chi/FLAW/PrintFLAW02.aspx?lsid=FL006555
    publisher: 金融監督管理委員會銀行局
  - title: 信用卡業務機構管理辦法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0380055
    publisher: 全國法規資料庫
  - title: "LCQ16: Fraudulent use of credit cards for online purchases"
    url: https://www.info.gov.hk/gia/general/202212/07/P2022120600325.htm
    publisher: Hong Kong Government
    date: 2022-12-07
  - title: 中国人民银行公告（〔2015〕第43号）非银行支付机构网络支付业务管理办法
    url: https://www.gov.cn/gongbao/content/2016/content_5061699.htm
    publisher: 中国政府网
    date: 2015-12-28
authors:
  - anoni-net
---

When a shopper types a credit card number into a shopping website, code hidden in the page may send the number away before the pay button is pressed. This is known as web skimming, and it is different from a skimming device attached to a card reader. The card number can be taken even if the card never leaves its owner's hands.

Malicious code was added on 25 November 2026 to a script file belonging to RenCommerce, a US e-commerce platform. The security firm Sansec reported it on 18 December, and the file had still not been cleaned up by 20 December. The platform's customers are furniture and appliance retailers. People who have filled in a card number since 25 November on the checkout page of a store that loads the file may be affected.

The skimmer got into the stores' websites without the stores changing any code, because every store on the older version of the platform's storefront loads the same file from the platform's servers. Sansec has confirmed 220 stores that load it, and another security firm, Report URI, found 285 storefronts, including a small number of demonstration and development sites. These figures count stores that load the file, not stores where card numbers are confirmed to have been stolen, and both firms sell services that monitor this kind of web code.

The skimmer planted in the RenCommerce file waits until the shopper has filled in the card details, and sends them when the mouse pointer moves over the order button. It takes the card number, expiry date, security code, name, address, phone number and email address. On a phone or tablet, they are sent only when the button is tapped. The data travels over WebRTC, a browser technology for real-time connections, and leaves no trace in monitoring tools that check only ordinary web requests, so the store may not know.

:::figure Card details leaving the checkout page before payment
The skimmer sits in a file supplied by the e-commerce platform and reaches the checkout page along with that file. Once you have filled in your card details, and before you pay the store, the skimmer may already send them to the attacker.
- `platform` Platform
- `checkout` Checkout page
- `skimmer` Skimmer
- `unpaid` Not yet paid
- `you` You
- `store` Store
- `attacker` Attacker
:::

A skimmer can also reach a page through another service the store uses. The one Sansec found in the shopping cart of the certificate authority DigiCert on 22 December 2026 came from a settings file that a translation service hosts for the company. A DigiCert spokesperson told the media that the service had been removed, that the problem was limited to the shopping cart, and that the issuing and validation of certificates were not affected. In comments reported on 24 December, DigiCert also advised people who had entered card details on its website in the past 30 days to watch their statements.

The altered file may also sit on a company's own servers. Report URI, for example, found that a skimmer had been added to a file on servers run by the US retailer Lowe's itself.

The technology used to pay affects what a skimmer can obtain.

| Payment technology | What it does against web skimming |
|---|---|
| Mobile payment (Apple Pay as the example) | The website receives a substitute number and a security code that differs for each transaction, and usually does not obtain the actual card number |
| Virtual card number | What is taken is usually not the actual card number, but a reusable virtual number may still be used fraudulently until it is replaced |
| 3-D Secure | The card issuer verifies the cardholder, for example with a code sent by text message, but the card number typed into the page is not hidden |

3-D Secure can only reduce fraudulent charges, not prevent them entirely. None of the three protects the name, address and phone number a shopper fills in on the page.

## Perspective {#perspective}

Websites can prevent some of this tampering with Subresource Integrity: the site records a hash of the file in advance, a string used to check whether the contents have changed, and the browser refuses to run the file if the hash does not match. The file altered at RenCommerce was jQuery, a library shared by many websites. Its contents do not change within a given version, which makes it well suited to this check, but none of the store websites Sansec checked had set it up for jQuery. Code that is updated often is hard to protect in the same way, because the hash changes with every release.

Stores face practical difficulties in managing the scripts on their checkout pages, meaning the code that runs in the shopper's browser. The file altered at RenCommerce, for example, sits on the platform's servers, and stores cannot replace it themselves. The card industry's security standard, PCI DSS, requires merchants to manage the scripts on payment pages and detect tampering, while feedback from the industry has been that this is too complex to implement. Since 2025, merchants that fully outsource card processing and only embed a payment form in their page have instead confirmed in their self-assessment that their site is not susceptible to script attacks, without having to confirm the two requirements one by one.

Even so, we think the responsibility for keeping files from being tampered with should rest on the website's side, because the store and the platform decide what code the checkout page loads. Shoppers cannot tell which script has been altered, and may not know which suppliers a website uses. Visitors to the websites involved in [the breach of the Japanese marketing platform KARTE](https://anoni.net/news/en/2026/11/karte-breach/){target="_blank"}, for example, did not necessarily know that those websites used KARTE. We count the e-commerce platform as part of the website's side too, because the file altered at RenCommerce is provided and managed by the platform.

In Taiwan, the Financial Supervisory Commission (FSC) publishes a model credit card contract, and banks' terms must not give consumers less protection than the model does. Under the model, losses from fraudulent online transactions before the card is suspended and replaced are in principle borne by the card issuer. Cardholders still bear the loss themselves in some cases, such as when they let others learn a transaction password or similar proof of identity intentionally or through gross negligence, fail to notify the issuer immediately after learning of the fraud, refuse to replace the card, or do not cooperate with the investigation. Even when the bank bears the loss, it is the shopper who has to spot the charge, notify the bank and replace the card, so we care more about whether the website prevented the tampering in the first place.

In Hong Kong, a merchant choosing not to adopt additional authentication for an online card transaction, such as a one-time password, would be liable for the loss if the transaction was disputed, the government told the Legislative Council in December 2022. In mainland China, rules the central bank issued in 2015 require non-bank payment institutions to prohibit merchants, by agreement, from storing sensitive card data, including security codes and expiry dates. That limits what can leak from a merchant's records, but it would not stop a web skimmer, which reads the details straight from the checkout page and does not rely on the merchant having stored them.

Anyone who has entered a card number at an affected store since 25 November 2026 should, on Sansec's advice, ask their bank for a replacement card, and that includes people who did not complete an order. Neither security firm has published a list of the stores, so shoppers who are unsure can ask a store whether it uses RenCommerce and whether it loaded the infected file. A statement with no unfamiliar transactions does not mean the card number was not stolen, and shoppers can still contact the card issuer. For everyday shopping, where a website offers a mobile payment option such as Apple Pay, it can be the first choice, because the actual card number does not have to be typed into the page.
