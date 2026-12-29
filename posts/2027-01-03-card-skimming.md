---
title: 藏在購物網站程式裡的信用卡側錄
description: 在購物網站輸入的信用卡號，可能在按下付款之前就遭網頁裡暗藏的程式複製送走。資安公司在 2026 年 12 月查到，採用美國開店平台 RenCommerce 的 200 多家家具與家電店載入同一支受感染的檔案，憑證業者 DigiCert 的購物車也出現側錄程式。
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
watch:
  - date: 2027-01-25
    note: RenCommerce 是否換掉受感染的檔案、有沒有公開說明，RenCommerce 的店家與 DigiCert 是否公布卡號外流的規模
authors:
  - anoni-net
---

在購物網站輸入信用卡號時，藏在網頁裡的程式可能在按下付款之前就把卡號送走。這種手法叫網頁側錄，跟刷卡機上的側錄器不同。即使卡片一直在自己手上，卡號也可能被取走。

美國的開店平台 RenCommerce 有一支程式檔在 2026 年 11 月 25 日遭植入惡意程式，資安公司 Sansec 在 12 月 18 日公布這件事，到 12 月 20 日檔案裡的惡意程式還沒有清除。這個平台的客戶是家具與家電零售商。11 月 25 日以後在載入該檔案的店家結帳頁填過卡號的人可能受影響。

店家沒有改動任何程式，側錄程式就進了網站，因為採用平台舊版店面系統的店家都從平台的主機載入同一支檔案。Sansec 確認有 220 家店載入這支檔案，另一家資安公司 Report URI 查到 285 個店面，包含少數展示與開發用的網站。這些是載入檔案的店數，不是已確認卡號外流的店數，兩家也都販售監測這類網頁程式的服務。

植入 RenCommerce 檔案的側錄程式會等購物者填好卡號，滑鼠移到下單按鈕上時，就送出卡號、有效期限、安全碼、姓名、地址、電話與電子郵件。用手機或平板時，點下按鈕才會送出。資料用 WebRTC（瀏覽器的即時連線技術）傳送，只檢查一般網頁請求的監測工具不會留下紀錄，所以店家也可能不知情。

:::figure 付款前從結帳頁外流的信用卡資料
側錄程式藏在開店平台提供的檔案裡，跟著檔案進到店家的結帳頁。你填好卡片資料、還沒付款給店家時，側錄程式就可能把資料送給攻擊者。
- `platform` 開店平台
- `checkout` 結帳頁
- `skimmer` 側錄程式
- `unpaid` 尚未付款
- `you` 你
- `store` 店家
- `attacker` 攻擊者
:::

側錄程式也可能從店家採用的其他服務進入網頁，例如 Sansec 2026 年 12 月 22 日在憑證業者 DigiCert 的購物車發現的側錄程式，就來自一家翻譯服務替 DigiCert 代管的設定檔。DigiCert 的發言人向媒體表示已經移除這項服務，問題只限於購物車，憑證的簽發與驗證不受影響。在 12 月 24 日的報導裡，DigiCert 也建議過去 30 天內在它的網站輸入過卡片資料的人留意對帳單。

被改的檔案也可能放在業者自己的主機上，例如 Report URI 發現美國零售業者 Lowe's 自家主機上的檔案遭植入側錄程式。

付款時採用的技術，會影響側錄程式能取得什麼資料。

| 付款技術 | 遇到網頁側錄時的作用 |
|---|---|
| 行動支付（以 Apple Pay 為例） | 網站收到替代號碼與每筆不同的安全碼，通常不會取得實際卡號 |
| 虛擬卡號 | 被取走的通常不是實際卡號，但可重複使用的號碼在更換前仍可能被盜刷 |
| 3D 驗證 | 由發卡銀行驗證持卡人本人，例如輸入簡訊驗證碼，但不會遮住網頁上輸入的卡號 |

3D 驗證只能減少盜刷，無法完全防止。購物者填在網頁上的姓名、地址與電話，三種方式都無法保護。

## 導讀觀點 {#perspective}

網站可以用 Subresource Integrity 防止一部分的竄改，做法是事先記下檔案內容的雜湊值（用來核對內容有沒有變動的一串字），瀏覽器載入時比對不符就拒絕執行。RenCommerce 被改的 jQuery 是很多網站共用的程式，同一個版本的內容不會變動，適合這樣比對。但是 Sansec 檢查過的店家網站載入 jQuery 時都沒有這項設定。經常改版的程式就很難用同樣的方法保護，因為雜湊值會跟著每次改版改變。

店家自行管理結帳頁的腳本（在瀏覽器裡執行的網頁程式）有實際的困難，像 RenCommerce 被改的檔案放在平台的主機上，店家無法自行替換。信用卡產業的安全標準 PCI DSS 要求商家管理付款頁的腳本並偵測竄改，業界則反映實作太複雜。從 2025 年起，把卡片處理完全外包、只在網頁嵌入付款表單的商家不必逐項確認這兩項要求。這類商家自我評估時，改成確認網站不易受到腳本攻擊。

即使如此，我們認為防止檔案遭竄改的責任應該在網站這一端，因為結帳頁載入哪些程式由店家與平台決定。購物者無法分辨哪一支程式被改過，也不一定知道網站用了哪些供應商。例如在[日本行銷平台 KARTE 入侵事件](https://anoni.net/news/2026/11/karte-breach/){target="_blank"}裡，受影響網站的訪客就不一定知道網站用了 KARTE。我們把開店平台也算在網站這一端，因為 RenCommerce 被改的檔案由平台提供與管理。

台灣的《信用卡定型化契約範本》規定，網路交易遭冒用時，停卡與換卡之前的損失原則上由發卡機構負擔。銀行的契約對消費者的保障不得低於這份範本。持卡人若有因故意或重大過失讓他人知道交易密碼這類確認身分的資料、得知卡片遭冒用卻沒有立即通知、拒絕換卡或不配合調查等情形，仍要自行負擔。即使損失由銀行負擔，發現盜刷、通知銀行與換卡的工夫還是由購物者付出，所以我們更在意網站有沒有先防止竄改。

2026 年 11 月 25 日以後在受影響的店家輸入過卡號的人，Sansec 建議請銀行換一張卡，沒有完成訂單的人也包括在內。兩家資安公司都沒有公開店家名單，不確定時可以詢問店家是否採用 RenCommerce、有沒有載入受感染的檔案。對帳單上沒有陌生的交易不代表卡號沒有外流，仍可以聯絡發卡銀行。平常購物時網站若提供 Apple Pay 這類行動支付，可以優先選用，不必在網頁上輸入實際的卡號。
