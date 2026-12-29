---
title: 藏在购物网站程序里的信用卡侧录
description: 在购物网站输入的信用卡号，可能在按下付款之前就遭网页里暗藏的程序复制送走。安全公司在 2026 年 12 月查到，采用美国开店平台 RenCommerce 的 200 多家家具与家电店加载同一个受感染的文件，证书颁发机构 DigiCert 的购物车也出现侧录程序。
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
  - title: 中国人民银行公告（〔2015〕第43号）非银行支付机构网络支付业务管理办法
    url: https://www.gov.cn/gongbao/content/2016/content_5061699.htm
    publisher: 中国政府网
    date: 2015-12-28
  - title: "LCQ16: Fraudulent use of credit cards for online purchases"
    url: https://www.info.gov.hk/gia/general/202212/07/P2022120600325.htm
    publisher: 香港特别行政区政府
    date: 2022-12-07
authors:
  - anoni-net
---

在购物网站输入信用卡号时，藏在网页里的程序可能在按下付款之前就把卡号送走。这种手法叫网页侧录，跟刷卡机上的侧录器不同。即使卡片一直在自己手上，卡号也可能被取走。

美国的开店平台 RenCommerce 有一个程序文件在 2026 年 11 月 25 日遭植入恶意代码，安全公司 Sansec 在 12 月 18 日公布这件事，到 12 月 20 日文件里的恶意代码还没有清除。这个平台的客户是家具与家电零售商。11 月 25 日以后在加载该文件的店家结账页填过卡号的人可能受影响。

店家没有改动任何程序，侧录程序就进了网站，因为采用平台旧版店面系统的店家都从平台的主机加载同一个文件。Sansec 确认有 220 家店加载这个文件，另一家安全公司 Report URI 查到 285 个店面，包含少数演示与开发用的网站。这些是加载文件的店数，不是已确认卡号泄露的店数，两家也都销售监测这类网页程序的服务。

植入 RenCommerce 文件的侧录程序会等购物者填好卡号，鼠标移到下单按钮上时，就送出卡号、有效期、安全码、姓名、地址、电话与电子邮件。用手机或平板时，点下按钮才会送出。数据用 WebRTC（浏览器的实时通信技术）传送，只检查一般网页请求的监测工具不会留下记录，所以店家也可能不知情。

:::figure 付款前从结账页外流的信用卡信息
侧录程序藏在开店平台提供的文件里，跟着文件进到店家的结账页。你填好卡片信息、还没付款给店家时，侧录程序就可能把信息送给攻击者。
- `platform` 开店平台
- `checkout` 结账页
- `skimmer` 侧录程序
- `unpaid` 尚未付款
- `you` 你
- `store` 店家
- `attacker` 攻击者
:::

侧录程序也可能从店家采用的其他服务进入网页，例如 Sansec 2026 年 12 月 22 日在证书颁发机构 DigiCert 的购物车发现的侧录程序，就来自一家翻译服务替 DigiCert 托管的配置文件。DigiCert 的发言人向媒体表示已经移除这项服务，问题只限于购物车，证书的签发与验证不受影响。在 12 月 24 日的报道里，DigiCert 也建议过去 30 天内在它的网站输入过卡片信息的人留意对账单。

被改的文件也可能放在企业自己的主机上，例如 Report URI 发现美国零售商 Lowe's 自家主机上的文件遭植入侧录程序。

付款时采用的技术，会影响侧录程序能取得什么数据。

| 付款技术 | 遇到网页侧录时的作用 |
|---|---|
| 移动支付（以 Apple Pay 为例） | 网站收到替代号码与每笔不同的安全码，通常不会取得实际卡号 |
| 虚拟卡号 | 被取走的通常不是实际卡号，但可重复使用的号码在更换前仍可能被盗刷 |
| 3D 验证 | 由发卡银行验证持卡人本人，例如输入短信验证码，但不会遮住网页上输入的卡号 |

3D 验证只能减少盗刷，无法完全防止。购物者填在网页上的姓名、地址与电话，三种方式都无法保护。

## 导读观点 {#perspective}

网站可以用 Subresource Integrity 防止一部分的篡改，做法是事先记下文件内容的哈希值（用来核对内容有没有变动的一串字符），浏览器加载时比对不符就拒绝执行。RenCommerce 被改的 jQuery 是很多网站共用的程序，同一个版本的内容不会变动，适合这样比对。但是 Sansec 检查过的店家网站加载 jQuery 时都没有这项设置。经常改版的程序就很难用同样的方法保护，因为哈希值会跟着每次改版改变。

店家自行管理结账页的脚本（在浏览器里执行的网页程序）有实际的困难，像 RenCommerce 被改的文件放在平台的主机上，店家无法自行替换。信用卡行业的安全标准 PCI DSS 要求商户管理付款页的脚本并检测篡改，业界则反映实现太复杂。从 2025 年起，把卡片处理完全外包、只在网页嵌入付款表单的商户不必逐项确认这两项要求。这类商户自我评估时，改成确认网站不易受到脚本攻击。

即使如此，我们认为防止文件遭篡改的责任应该在网站这一端，因为结账页加载哪些程序由店家与平台决定。购物者无法分辨哪一个程序被改过，也不一定知道网站用了哪些供应商。例如在[日本营销平台 KARTE 入侵事件](https://anoni.net/news/zh-cn/2026/11/karte-breach/){target="_blank"}里，受影响网站的访客就不一定知道网站用了 KARTE。我们把开店平台也算在网站这一端，因为 RenCommerce 被改的文件由平台提供与管理。

台湾的《信用卡定型化契约范本》规定，网络交易遭冒用时，停卡与换卡之前的损失原则上由发卡机构承担。银行的合同对消费者的保障不得低于这份范本。持卡人若有因故意或重大过失让他人知道交易密码这类确认身份的信息、得知卡片遭冒用却没有立即通知、拒绝换卡或不配合调查等情形，仍要自行承担。即使损失由银行承担，发现盗刷、通知银行与换卡的工夫还是由购物者付出，所以我们更在意网站有没有先防止篡改。

香港的商户若没有采用额外验证（由发卡银行发送一次性密码），网上信用卡交易发生争议时的损失由商户承担，这是香港政府 2022 年 12 月答复立法会时的说法。中国大陆 2015 年发布的《非银行支付机构网络支付业务管理办法》要求支付机构通过协议约定，禁止特约商户存储客户银行卡的磁道信息或芯片信息、验证码、有效期、密码等敏感信息。这项规定限制的是商户存储的数据。网页侧录程序直接从结账页读取购物者填写的内容，不需要商户事先存储，因此无法靠这项规定防止侧录。

2026 年 11 月 25 日以后在受影响的店家输入过卡号的人，Sansec 建议请银行换一张卡，没有完成订单的人也包括在内。两家安全公司都没有公开店家名单，不确定时可以询问店家是否采用 RenCommerce、有没有加载受感染的文件。对账单上没有陌生的交易不代表卡号没有泄露，仍可以联系发卡银行。平常购物时网站若提供 Apple Pay 这类移动支付，可以优先选用，不必在网页上输入实际的卡号。
