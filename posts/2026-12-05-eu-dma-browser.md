---
title: iOS 瀏覽器引擎在歐盟的開放條件與聯署信
description: Apple 以安全與隱私為由，為歐盟訂了開放其他瀏覽器引擎的條件。倡議組織 Open Web Advocacy 發起、Mozilla 與 Tor Project 等聯署的公開信在 11 月 23 日發出，要求歐盟執委會依《數位市場法》啟動正式執法。依 11 月下旬的轉述，執委會稱正與 Apple 對話，尚未說明是否啟動正式程序。到 12 月 1 日，Apple 沒有公開回應，執委會的說法也沒有帶來新的規定。
date: 2026-12-05T00:05:00+08:00
slug: eu-dma-browser
categories:
  - mobile
regions:
  - EU
follows:
  - 2026-11-26-ios-browser-engines
sources:
  - title: Commission Responds, Declares Browser Competition a Digital Markets Act Priority
    url: https://open-web-advocacy.org/blog/commission-responds-declares-browser-competition-a-dma-priority/
    publisher: Open Web Advocacy
    date: 2026-11-27
  - title: A more open web · Sign the Joint Letter
    url: https://action.open-web-advocacy.org/
    publisher: Open Web Advocacy
  - title: Apple Faces EU Talks Over iPhone Browser Engine Rules
    url: https://www.ithinkdiff.com/eu-apple-iphone-browser-engine-rules-talks/
    publisher: iThinkDifferent
    date: 2026-11-24
  - title: Coalition of 55,000 EU Businesses Challenges Apple
    url: https://www.macrumors.com/2026/11/23/coalition-of-eu-businesses-challenges-apple/
    publisher: MacRumors
    date: 2026-11-23
  - title: Using alternative browser engines in the European Union
    url: https://developer.apple.com/support/alternative-browser-engines/
    publisher: Apple
  - title: Why there are still no non-WebKit browsers on iOS
    url: https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/
    publisher: Mozilla
    date: 2026-11-20
watch:
  - date: 2027-01-05
    note: 歐盟執委會是否從與 Apple 對話轉為啟動 DMA 正式程序，歐盟是否出現第一款使用 WebKit 以外引擎的 iOS 瀏覽器，既有的使用者能否直接更新換過去
authors:
  - anoni-net
---
倡議組織 Open Web Advocacy（OWA）在 11 月 23 日發起一封公開信，要求歐盟執委會對 iOS 瀏覽器啟動正式的執法程序，聯署者包括 Mozilla、Brave 與 Tor Project 等瀏覽器業者與數位權利團體。依轉述，執委會表示正與 Apple 對話。歐盟《數位市場法》（Digital Markets Act，DMA）要求 Apple 在歐盟的 iPhone 與 iPad 上開放 WebKit 以外的瀏覽器引擎（解析與顯示網頁的核心元件），Apple 以安全與隱私為由訂了條件（見本站[先前的導讀](https://anoni.net/news/2026/11/ios-browser-engines/)）。

公開信裡寫，DMA 生效兩年半多，沒有任何瀏覽器業者能把歐盟既有的使用者從 WebKit 換到自家的引擎。依 Mozilla 11 月 20 日的文章，到那時沒有任何開發者推出非 WebKit 的 iOS 瀏覽器。Mozilla 提到受保密條件限制而無法公開細節，舉的例子是已經在用 Firefox 的人無法靠更新原本的 App 改用 Gecko（Mozilla 開發的瀏覽器引擎），需要另裝第二個 Firefox。使用者因此要重新下載 App，再搬移書籤與密碼。

OWA 在 11 月 27 日轉述執委會對 Politico 的說法，執委會稱「browser competition is one of the priorities of the Digital Markets Act」（瀏覽器競爭是 DMA 的優先事項之一）。OWA 在同一篇文章要求執委會「move beyond dialogue」（不要停在對話）並啟動正式的執法程序，公開信裡也寫了不要求新的立法或額外的義務。依 iThinkDifferent 轉述 Politico 的 Fair Play 電子報，執委會正向聯署的團體詢問其他瀏覽器要如何跟 Safari 競爭，尚未表示是否對 Apple 啟動正式程序。到 12 月 1 日，執委會的說法沒有帶來新的規定，Apple 對公開信也沒有公開回應。

:::figure iPhone 瀏覽器共用的 WebKit 引擎（2026/12）
到 2026 年 12 月，iPhone 上的 Safari、Firefox 與其他瀏覽器都用同一個 WebKit 引擎處理網頁，換瀏覽器時換到的是介面與設定。
- `differ` 介面與設定不同
- `safari` Safari
- `firefox` Firefox
- `others` 其他瀏覽器
- `webkit` WebKit 引擎
- `page` 你看的網頁
:::

## 導讀觀點 {#perspective}

依 Mozilla 的文章，Firefox 的許多功能實作在 Gecko 裡，所以 Mozilla 很難把完整的 Firefox 帶到 iPhone。iOS 上換一款瀏覽器，換到的是介面與設定，網頁仍然交給 WebKit 處理。本站 [11 月 14 日的導讀](https://anoni.net/news/2026/11/ios-full-tor-browser/)整理過，以 Gecko 為基礎的 Tor Browser 沒有 iOS 版。依同一篇的整理，iPhone 上的 Onion Browser（經 Tor 連線的開源瀏覽器）受 WebKit 限制，瀏覽器指紋（網站用裝置與瀏覽器的細節辨識訪客的手法）能調整的地方很少。

聯署者以兩年半沒有業者能把使用者換到自家引擎為例，認為 Apple 設下的技術與法律障礙，讓瀏覽器業者改用自家引擎的權利無法實際行使。Apple 的開發者文件寫的理由是瀏覽器引擎經常處理不受信任、可能惡意的內容並接觸使用者的敏感資料，是最常見的攻擊途徑之一。Apple 因此只授權符合標準的開發者，要求包括及時修補已遭利用的漏洞。處理網頁內容的程式也要使用記憶體安全的語言（在設計上避免越界讀寫這類記憶體錯誤的程式語言），或在其他語言裡使用提高記憶體安全的功能。

讀者這一端目前沒有要做的事，在 iPhone 上用 Safari、Firefox 或其他瀏覽器的人不必調整設定。需要 Tor Browser 的完整防護，或想用 Firefox 擴充套件的人，仍要改用電腦或 Android 裝置。

依 Apple 的條件，使用替代引擎的瀏覽器只能在歐盟發行，日本另有一份條件。即使歐盟之後出現這類瀏覽器，台灣、香港這些歐盟與日本以外地區的使用者，從 App Store 取得的仍會是 WebKit 瀏覽器。

之後可以留意執委會是否從對話轉為正式程序，以及歐盟是否出現第一款使用 WebKit 以外引擎的 iOS 瀏覽器、既有的使用者能否直接更新換過去。
