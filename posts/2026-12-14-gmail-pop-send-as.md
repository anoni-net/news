---
title: 2027 年 1 月起停用的 Gmail 第三方信箱功能
description: 在 Gmail 以公司或其他信箱地址寄信的「選擇寄件地址」，以及網頁版的 POP 抓信與 Gmailify，都會在 2027 年 1 月停用。到 12 月 12 日 Google 還沒公布確切日期。在原信箱設定轉寄、在 Gmail App 加入其他信箱仍可使用。
date: 2026-12-14T00:00:00+08:00
slug: gmail-pop-send-as
categories:
  - security
watch:
  - date: 2027-01-08
    note: Google 是否公布第三方帳戶的「選擇寄件地址」、Gmailify 與 POP 抓信的確切停用日期，三項是否已經移除
sources:
  - title: Learn about changes to third-party email account support in Gmail
    url: https://support.google.com/mail/answer/17101213?hl=en
    publisher: Gmail Help
  - title: Learn about upcoming changes to Gmailify & POP in Gmail
    url: https://support.google.com/mail/answer/16604719?hl=en
    publisher: Gmail Help
  - title: Send emails from a different address or alias
    url: https://support.google.com/mail/answer/22370?hl=en
    publisher: Gmail Help
  - title: Gmail將於2027年1月停用第三方帳戶代寄功能，Google示警替代工具資安風險
    url: https://www.ithome.com.tw/news/181011
    publisher: iThome
    date: 2026-12-04
  - title: Download
    url: https://www.thunderbird.net/en-US/thunderbird/all/
    publisher: Thunderbird
  - title: thunderbird/thunderbird-android
    url: https://github.com/thunderbird/thunderbird-android
    publisher: GitHub
  - title: M66B/FairEmail
    url: https://github.com/M66B/FairEmail
    publisher: GitHub
authors:
  - anoni-net
---

把公司、學校或 Yahoo、Outlook 的信箱都收進 Gmail，在同一個介面收信、回信，是不少人用了多年的做法。Google 在 Gmail 說明中心公告，2027 年 1 月起移除支援這種做法的三項功能，到 12 月 12 日還沒公布確切日期。第一項是 Gmail 設定裡用第三方地址代寄的「選擇寄件地址」（Send as）。另外兩項在網頁版 Gmail 的設定裡，一是用 POP（從伺服器下載信件的通訊協定）抓信的「查看其他帳戶的郵件」，二是替其他信箱套用 Gmail 垃圾郵件過濾的 Gmailify。

只用 Gmail 地址或從其他 Gmail 地址寄信的人不受影響，公司、學校用 Google Workspace 設定的別名也一樣。「選擇寄件地址」在網頁版與 Gmail 行動 App 都會停用。POP 抓信與 Gmailify 的新設定已經開始受限，原本設好的可以用到 2027 年 1 月。Android、iPhone 與 iPad 的 Gmail App 用 IMAP（郵件程式直接讀取伺服器上信件的通訊協定）加入其他信箱不受影響，已經匯入 Gmail 的舊信也會保留。

公司、學校這類信箱設定代寄時，Gmail 要連上那個信箱的寄信伺服器才能寄出。依「選擇寄件地址」的設定說明，使用者要在 Gmail 填入那台 SMTP 伺服器（負責寄信的主機）、使用者名稱與密碼。POP 抓信也一樣，Gmail 要用那個信箱的帳號登入，才能把信取回來。

## 導讀觀點 {#perspective}

要在同一個地方收發多個信箱，就要決定由誰登入那些信箱，停用之後的幾種做法差別就在這裡。最簡單的是在原信箱設定自動轉寄到 Gmail，依 Google 的常見問題，這種轉寄不受影響。轉寄由原信箱的服務商執行，登入資料不必交給 Gmail。iThome 的報導寫到這種做法無法取代代寄，也引述 TechRepublic 提醒工作信箱轉寄前先確認公司是否允許。

第二種是 Google 列出的做法，在電腦上用郵件用戶端以 IMAP 與 SMTP 分別連到每個信箱，或在手機的 Gmail App 用 IMAP 加入其他信箱。用 Thunderbird 這類直接連線的用戶端時，登入資料存在自己的裝置上，寄信由用戶端連到原信箱的伺服器送出。代價是每台裝置都要逐一設定每個信箱，原本靠 Gmailify 的信箱也會少掉 Gmail 的垃圾郵件過濾、收件匣分類與進階搜尋。桌面版的 Thunderbird（Windows、macOS 與 Linux）、Thunderbird for Android（前身是 K-9 Mail）與 FairEmail 都是開源專案，也都有正體中文介面。

第三種不在 Google 列的做法裡，是標榜能重現代寄功能的第三方工具或瀏覽器擴充功能。Google 的說明頁寫了這類服務通常要取得信箱的憑證或 OAuth 權杖（授權第三方存取帳號的憑據），Google 無法保證它們的安全與資料處理方式。對照前面的設定說明，這類工具代寄時多半也要取得登入信箱的權限，跟 Gmail 替公司、學校信箱代寄的做法相近。差別在握有權限的換成另一家公司。

有些人用只轉寄、不代管信箱的服務，把自有網域的信收進 Gmail，再用「選擇寄件地址」以自有網域回信。照 Google 寫明不受影響的範圍（Google 代管的身分），加上 Google 在常見問題裡建議自有網域改用 Google Workspace，網域沒有交給 Workspace 代管的地址應該也算第三方地址。Google 寫明受影響的使用者都會在 Gmail 收到產品內通知，不確定自己在不在範圍內時，可以留意有沒有這則通知。

轉寄服務沒有可以用 IMAP 登入的信箱，郵件用戶端也無從連線。要繼續用自有網域收發，一條路是 Google 建議的 Google Workspace。另一條是把網域的信箱搬到提供 IMAP 與 SMTP 的郵件服務，搬過去之後就能照第二種做法用郵件用戶端收發，兩種都要更換服務。

在 Gmail 網頁版設定裡加過第三方寄件地址、設定過「查看其他帳戶的郵件」，或在網頁版連結過 Gmailify 的人，要在 2027 年 1 月前換做法。只需要集中收信的，在原信箱設定轉寄最簡便，回信改從 Gmail 地址或原信箱寄出。從 Gmail 回信時，收件人看到的寄件地址會從原本的公司或其他信箱換成 Gmail 地址。要用原地址回信、又不想把登入資料交給第三方工具的，可以用郵件用戶端逐一加入信箱。
