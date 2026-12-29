---
title: 記者替消息來源評估通訊管道的時機
description: 一位記者問如何幫消息來源保護自己，新聞自由組織的數位安全培訓者先談風險評估。培訓者建議記者在對方聯絡之前公開較安全的管道，並寫明不要用工作的帳號、裝置與網路。對方已經用一般電子郵件或電話聯絡時，換到安全的管道只能保護之後的對話，先前的聯絡紀錄不會因此消失。
date: 2026-12-22T00:00:00+08:00
slug: source-self-protection
categories: [press]
sources:
  - title: "Ask a security trainer: How to tell sources to protect themselves"
    url: https://freedom.press/digisec/blog/ask-a-security-trainer-how-to-tell-sources-to-protect-themselves/
    publisher: Freedom of the Press Foundation
    date: 2026-12-16
  - title: Share and accept documents securely
    url: https://securedrop.org/
    publisher: SecureDrop
  - title: Download — Tor
    url: https://www.torproject.org/download/
    publisher: Tor Project
related:
  - title: 什麼是 Tor
    url: https://anoni.net/docs/tools/what-is-tor/
  - title: 記者保護消息來源
    url: https://anoni.net/docs/scenarios/journalist/
authors:
  - anoni-net
---

記者能替消息來源做的保護，多半在對方第一次聯絡之前就要開始。一位記者寫信問，消息來源問起如何保護自己時能給哪些建議，新聞自由組織的數位安全培訓者在 12 月 16 日的專欄回覆。記者的第一步是在聯絡頁寫出偏好的安全管道，並寫明不要用工作的帳號、裝置與網路聯絡。考慮向媒體提供消息的人，也可以照同一句提醒避開這些管道。

消息來源用哪個管道聯絡，多半跟著記者事先公開的那一個走。公開電子郵件地址就會收到電子郵件，公開 Signal 的聯絡方式就會收到 Signal 訊息。雇主可能看見的管道都不適合，除了工作的帳號、裝置與網路，也不要用公開的社群媒體帳號聯絡。培訓者建議在任何人聯絡之前就把聯絡頁寫好，放在容易找到的地方。

選哪個管道要看風險評估，記者要防範的多半是消息來源的雇主。只要管道不在雇主的掌控之內，記者就還有選擇。有疑慮時盡量把消息來源移到較安全的管道，培訓者的理由是沒有人知道哪一段對話會變得敏感。

較安全的管道要有端對端加密，服務業者也無法讀取內容，Signal 與 WhatsApp 預設就有。加密保護的是內容，誰跟誰聯絡、什麼時候、談了多久這類中繼資料（metadata），許多有加密的平台並不保護。電子郵件的 metadata 在郵件存在期間都留在郵件服務那裡，通話紀錄可能在電信業者那裡保留數月到數年。依培訓者的說法，Signal 只保留帳號的註冊時間與最近一次登入的時間，業者手上的聯絡紀錄因此很少。

對方已經用一般電子郵件或電話聯絡時，服務業者能讀取這些對話，對話也已經在業者那裡留下 metadata 的軌跡。記者常為了讓對方自在而順著對方的管道，培訓者則會告訴對方「This is the easiest way to reach me.」（這是最容易聯絡到我的方式），不一定要提到安全。換管道的請求很多時候有效，但不是每次都有效。換管道之後，先前的軌跡仍可能顯示對方跟記者有聯繫，也可能影響記者如何使用對方的資訊來發表。

:::figure 改用安全管道之後仍在業者手上的聯絡紀錄
消息來源先前用一般電子郵件或電話聯絡記者時，聯絡紀錄已經留在業者那裡。改用安全管道之後，先前的紀錄仍可能顯示雙方有聯繫。
- `source` 消息來源
- `journalist` 記者
- `before` 先前的郵件、電話
- `records` 業者仍有紀錄
- `after` 之後的安全管道
:::

## 導讀觀點 {#perspective}

端對端加密只保護訊息內容，一般的郵件與電話裡誰在什麼時候聯絡了誰，仍由郵件服務與電信業者保存。這些紀錄在換管道之前就已經存在，雙方改用 Signal 也改變不了。

我們另外補充開源的投稿系統 SecureDrop，給連身分都要隱藏的消息來源參考，挑選與比對位址的方法見本站 12 月 11 日的[安全爆料管道導讀](https://anoni.net/news/2026/12/secure-tipline/)。SecureDrop 由媒體或非政府組織自行架設，接收匿名來源送來的文件，官網在一般瀏覽器開啟時會提示要改用 Tor Browser 才能匿名連線。Tor 讓接收端無法看到使用者的 IP，但沒有使用橋接（不公開的 Tor 入口）時，網路業者與公司的網管仍能知道有人連上了 Tor。在工作的網路上使用 Tor 本身就可能被雇主看見，跟避開工作網路是同一個道理。

技術上最安全的工具也不一定是對消息來源最好的選擇，培訓者舉的例子是在禁用 Signal 的國家，消息來源很可能不會跟著換過去。記者要找的是對對方最不糟的選項。

培訓者的建議是寫給記者的，沒有談消息來源自行避開工作管道能保護到什麼程度。要透過 SecureDrop 投稿的人，可以在個人的裝置與網路上，從 Tor Project 的下載頁取得 Tor Browser 再連線。
