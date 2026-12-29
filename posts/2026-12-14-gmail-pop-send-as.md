---
title: 2027 年 1 月起停用的 Gmail 第三方信箱功能
description: 網頁版 Gmail 的 POP 抓信與 Gmailify 會在 2027 年 1 月停用，原本也要停用的代寄功能「寄件地址」會保留（依 12 月 16 日更新的說明頁）。到 12 月 24 日，Google 還沒公布確切的停用日期。原信箱的轉寄設定，以及在 Gmail App 加入其他信箱，都仍可使用。
date: {created: 2026-12-14T00:00:00+08:00, updated: 2026-12-24}
slug: gmail-pop-send-as
categories:
  - security
watch:
  - date: 2027-01-08
    note: Google 是否公布 Gmailify 與網頁版 POP 抓信的確切停用日期，兩項是否已經移除，「寄件地址」是否維持保留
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

把公司、學校或 Yahoo、Outlook 的信箱都收進 Gmail，在同一個介面收信、回信，是不少人用了多年的做法。Google 原本公告 2027 年 1 月起移除支援這種做法的三項功能。依 12 月 16 日更新的說明頁，用第三方地址代寄的「寄件地址」（Send as）會保留，已經設好的人不必更動。仍會移除的兩項在網頁版 Gmail 的設定裡，一是用 POP（從伺服器下載信件的通訊協定）抓信的「查看其他帳戶的郵件」，二是替其他信箱套用 Gmail 垃圾郵件過濾的 Gmailify。

「寄件地址」在網頁版與 Gmail 行動 App 都可以繼續使用，寄件的地址可以是公司、學校或其他服務的信箱，也包括透過外部寄信伺服器代寄的自有網域。POP 抓信與 Gmailify 已經不開放新設定，原本設好的可以用到 2027 年 1 月（到 12 月 24 日，Google 還沒公布確切日期）。Android、iPhone 與 iPad 的 Gmail App 用 IMAP（郵件程式直接讀取伺服器上信件的通訊協定）加入其他信箱不受影響，已經匯入 Gmail 的舊信也會保留。

用 POP 抓信時，Gmail 要用那個信箱的帳號登入，才能把信取回來。公司、學校這類信箱設定代寄時也一樣，Gmail 要連上那個信箱的寄信伺服器才能寄出。依「寄件地址」的設定說明，使用者要在 Gmail 填入那台 SMTP 伺服器（負責寄信的主機）、使用者名稱與密碼。

:::figure Gmail 停用 POP 抓信之後的兩種收信方式
網頁版 Gmail 的 POP 抓信在 2027 年 1 月停用。之後可以由原信箱自動轉寄到 Gmail，或在自己的裝置上用郵件用戶端直接連到原信箱，登入資料存在裝置上。
- `pop` POP 抓信停用
- `forward` 自動轉寄
- `client` 郵件用戶端
- `login` 登入資料在裝置
- `origin` 原信箱
- `gmail` Gmail
- `device` 你的裝置
:::

## 導讀觀點 {#perspective}

要在同一個地方收發多個信箱，就要決定由誰登入那些信箱，POP 抓信停用之後的兩種做法就差在登入的一方。最簡便的是在原信箱設定自動轉寄到 Gmail，回信時仍可用「寄件地址」選擇原本的地址。轉寄由原信箱的服務商執行，收信不必再把登入資料交給 Gmail，用原地址代寄時則仍可能要填寫登入資料（公司、學校的信箱就需要）。iThome 的報導引述 TechRepublic 的建議，工作信箱轉寄前先確認公司是否允許。

第二種是在電腦上用郵件用戶端以 IMAP 與 SMTP 分別連到每個信箱，或在手機的 Gmail App 用 IMAP 加入其他信箱。用 Thunderbird 這類直接連線的用戶端時，登入資料存在自己的裝置上，寄信由用戶端連到原信箱的伺服器送出。代價是每台裝置都要逐一設定每個信箱，原本靠 Gmailify 的信箱也會少掉 Gmail 的垃圾郵件過濾、收件匣分類與進階搜尋。桌面版的 Thunderbird（Windows、macOS 與 Linux）、Thunderbird for Android（前身是 K-9 Mail）與 FairEmail 都是開源專案，也都有正體中文介面。

在 Gmail 網頁版設定過「查看其他帳戶的郵件」或連結過 Gmailify 的人，要在 2027 年 1 月前換做法。要繼續在 Gmail 集中收信的，可以在原信箱設定轉寄，再用「寄件地址」以原地址回信。不過在 Gmail 讀取或刪除信件，不會同步回原信箱。不想把登入資料交給 Gmail 的，可以用 Thunderbird 這類郵件用戶端逐一加入信箱。
