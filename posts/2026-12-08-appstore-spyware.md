---
title: App Store 上架約半年的間諜軟體 UltraMob 與 iPhone 的權限授權
description: 一款被研究者形容為偽裝成電信工具的間諜軟體，iOS 版從 4 月起在 App Store 上架，研究者通報後 Apple 在 10 月 7 日下架。散布對象是義大利的使用者，研究者沒有找到受害者。它用看似正常的功能要求麥克風、位置、聯絡人與相簿的權限，系統更新只能擋下其中讀取 WhatsApp 的一段，只裝需要的 App、檢查權限與向 Apple 檢舉是讀者這一端能做的事。
date: 2026-12-08T00:00:00+08:00
slug: appstore-spyware
categories: [mobile]
regions: [IT]
sources:
  - title: "UltraMob: Android and iOS Spyware framework"
    url: https://osservatorionessuno.org/blog/2026/11/ultramob-android-and-ios-spyware-framework/
    publisher: Osservatorio Nessuno
    date: 2026-11-30
  - title: Government Malware Was Just Sitting on the Apple App Store for Months
    url: https://www.404media.co/government-malware-was-just-sitting-on-the-apple-app-store-for-months/
    publisher: 404 Media
    date: 2026-11-30
  - title: Spyware From an Italian Surveillance Firm Sat on Apple’s App Store for Months
    url: https://gizmodo.com/spyware-from-an-italian-surveillance-firm-sat-on-apples-app-store-for-months-2000847468
    publisher: Gizmodo
    date: 2026-12-01
  - title: For months, malware stayed on Apple’s App Store
    url: https://freedom.press/digisec/blog/for-months-malware-stayed-on-apples-app-store/
    publisher: Freedom of the Press Foundation
    date: 2026-12-02
  - title: App Storeで見つかったスパイウェアUltraMobについてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/12/04/172241
    publisher: piyolog
    date: 2026-12-04
  - title: Maintaining a safe App Store experience
    url: https://support.apple.com/en-us/122712
    publisher: Apple
    date: 2026-09-17
  - title: About App Privacy Report
    url: https://support.apple.com/en-us/102188
    publisher: Apple
    date: 2025-12-19
authors:
  - anoni-net
related:
  - title: 手機隱私設定逐步指引
    url: https://anoni.net/docs/tools/phone-privacy-settings/
---

一款被研究者形容為偽裝成電信工具的間諜軟體在 App Store 上架約半年，它用看似正常的功能向使用者要求麥克風、聯絡人與相簿等權限。義大利數位權利團體 Osservatorio Nessuno 的報告把它命名為 UltraMob，iOS 版的 App 叫「MySupport」，研究者通報之後已由 Apple 下架。App 與釣魚頁都對應義大利的電信業者，研究者把它歸因於一家義大利的間諜軟體廠商，其他地方的讀者要留意它取得權限的手法。

依研究者的描述，MySupport 號稱能檢查基地台訊號、通話品質與網速，再用幾項看似正常的功能要求權限。「音訊測試」播放一段念出數字的聲音、請使用者複述，藉此取得麥克風，「清除重複的聯絡人」與「清除重複的照片」則用來取得聯絡人與相簿。App 裡的間諜程式要等使用者輸入「Pro」版的兌換碼並執行一個 iOS 捷徑（「捷徑」App 裡由一連串動作組成的自動化流程），才會啟動並連上營運者的伺服器。研究者認為這個機制是為了避免每個下載的人都被感染，只對特定對象啟動，兌換碼可能由營運者用電話或簡訊另外交給對方。

間諜程式收到營運者的指令後開始錄音，App 退到背景或手機鎖定時繼續錄。手機解鎖時錄音停止，Gizmodo 的報導寫到，解鎖時停止錄音是為了不讓使用者看到橘色的麥克風指示燈。間諜程式也持續記錄位置，並把全部聯絡人與相簿裡的照片與影片傳回營運者。最後一版加入讀取 WhatsApp 聊天資料庫的程式，利用的是一個已經公開的 iOS 漏洞，Gizmodo 的報導寫到更新到最新版的 iPhone 不受這段漏洞利用影響。

:::figure 系統更新後 UltraMob 仍可取得的資料
更新到最新版的 iPhone 可以擋下讀取 WhatsApp 的漏洞利用。使用者已經同意權限、App 也被啟用時，錄音、位置、聯絡人與相簿仍會被取得，所以更新之外還要檢查權限。
- `chats` WhatsApp 對話
- `blocked` 更新系統後擋下
- `granted` 你同意的權限
- `mic` 麥克風
- `place` 位置
- `contacts` 聯絡人
- `photos` 相簿
- `spyware` 間諜軟體
:::

## 導讀觀點 {#perspective}

兌換碼與捷徑缺其中一項，間諜程式就不會啟動，所以下架後仍留在手機裡的 App 沒有營運者另外給的兌換碼就沒有作用。Gizmodo 引用的市場估計是下載次數少於 5,000 次，對多數讀者來說風險較低。研究者沒有找到受害者，是否有人被監控目前並不清楚。

新聞自由組織 Freedom of the Press Foundation（FPF）給每個人的建議是只裝需要的 App、把不使用的 App 刪掉、看過一次 App 的權限，並盡快安裝系統更新。系統更新修補的是漏洞，使用者按下同意的權限不在修補的範圍內，所以更新只能擋下讀取 WhatsApp 資料的那一段。使用者已經授權、App 也被啟用的話，錄音、位置、聯絡人與相簿仍會被取得。

研究者給擔心自己成為目標的人列出的檢查，是「設定」的「隱私權與安全性」裡哪些 App 取得麥克風、聯絡人、照片與位置，以及「捷徑」App 裡有沒有不是自己建立的捷徑。同一頁的 App Privacy Report 從 iOS 15.2 起內建，開啟之後會記錄各 App 存取麥克風、位置等資料的次數與時間。我們依研究者描述的錄音方式推想，在背景存取麥克風的 App 可能會出現在紀錄裡，Apple 與研究者都沒有提過這個用法。紀錄要開啟之後才開始，開啟之前的存取無法查到。

依研究者的描述，單看 App Store 上的截圖可能無法看出 MySupport 的異狀。照這點推想，審查人員試用時看到的也可能只是一款工具 App。依 Gizmodo 轉述 Apple 給 404 Media 的回覆，Apple 查出 App 含有未揭露就蒐集使用者資料的隱藏程式碼，在 10 月 7 日以違反規範為由下架。營運者以仿冒電信業者、樂透等網站的釣魚頁誘導使用者手動安裝 UltraMob 的 Android 版，沒有經過 Google Play，iOS 版則通過了審查。

檢查時發現可疑跡象，或曾被要求輸入兌換碼、執行來路不明捷徑的人，研究者建議可以的話先不要刪掉 App。保留手機能讓專業人員做鑑識，也能留下濫用的紀錄。可以聯絡的支援組織包括非營利組織 Access Now 的數位安全求助專線，本站介紹 [Apple 威脅通知](https://anoni.net/news/2026/10/apple-threat-notifications/){target="_blank"}時提到過。在 App Store 遇到可疑的 App，也可以到 `reportaproblem.apple.com` 向 Apple 檢舉，Apple 的說明頁寫到查出是惡意的 App 會被下架。
