---
title: 20 款隱藏攝影機偵測 App 的實測結果
description: 電子前哨基金會（EFF）用兩支隱藏攝影機測試 20 款標榜能偵測的手機 App，能找到兩支的很少，EFF 一款都不推薦。受測的 App 在測試當時多半有四顆星以上的評分，多數功能要訂閱才能使用。
date: 2027-01-09T00:00:00+08:00
slug: hidden-camera-apps
categories: [security]
sources:
  - title: "We Tested 20 Apps That Claim to Find Hidden Cameras: They Were Confusing, Often Unreliable, and Sometimes Useless"
    url: https://www.eff.org/deeplinks/2026/12/we-tested-20-apps-claim-find-hidden-cameras-they-were-confusing-often-unreliable
    publisher: EFF
    date: 2026-12-06
  - title: "Apps for Detecting Hidden Cameras Generally Don't Work, EFF Report Finds"
    url: https://www.eff.org/press/releases/apps-detecting-hidden-cameras-generally-dont-work-eff-report-finds
    publisher: EFF
    date: 2026-12-07
  - title: "All Devices Detector finder - Apps on Google Play"
    url: https://play.google.com/store/apps/details?id=com.monystudio.detectorhiddendevices&hl=en
    publisher: Google Play
  - title: "Deceptive Behavior - Play Console Help"
    url: https://support.google.com/googleplay/android-developer/answer/9888077
    publisher: Google
  - title: App Review Guidelines
    url: https://developer.apple.com/app-store/review/guidelines/
    publisher: Apple
    date: 2026-10-16
  - title: 機關安全維護宣導-防針孔攝影機偷拍有撇步
    url: https://www.sanchong.police.ntpc.gov.tw/cp-440-24568-17.html
    publisher: 新北市政府警察局三重分局
    date: 2016-06-09
  - title: 反偷拍預防
    url: https://www.2spc.npa.gov.tw/ch/app/data/view?module=publicizearea&id=2073&serno=78025fcd-2bea-4381-9cc5-6d48670c0613
    publisher: 內政部警政署保安警察第二總隊
    date: 2020-11-06
  - title: Information For Survivors
    url: https://stopstalkerware.org/stalkerware-detection-removal-and-prevention/
    publisher: Coalition Against Stalkerware
authors:
  - anoni-net
---

擔心旅館或租屋處有隱藏攝影機的人，在 App 商店可以找到不少標榜能偵測的 App。美國的數位權利組織電子前哨基金會（EFF）2026 年 12 月公布實測結果，用兩支隱藏攝影機測試 Android 與 iOS 各 10 款熱門的 App，能找到兩支的很少。因為表現太不穩定，EFF 一款都不推薦。

有 App 在兩支攝影機都插電運作時，畫面上仍明確顯示沒有找到。這兩支攝影機分別藏在電源延長座與鬧鐘裡，EFF 在自己的辦公室測試全部的 App，iOS 的 10 款另外在一處住家重測。測試只用了兩支攝影機，換成其他型號或環境，結果可能不同。

受測的 App 幾乎都會掃描 Wi-Fi 或藍牙上的裝置，有些另外用手機鏡頭或紅外線尋找，也有幾款使用磁力計（手機裡量測磁場的感測器）。多數 App 只是把連線中的裝置列出來，哪一個是攝影機仍要使用者自行判斷。

| 偵測方式 | EFF 測試的結果 |
|---|---|
| Wi-Fi 掃描 | 有些 App 把幾乎每台裝置標成不明或可疑，兩款 iOS App 曾明確指出攝影機 |
| 藍牙掃描 | 列出數十台裝置，數量每幾秒變動，拔插攝影機時也沒有穩定的變化 |
| 鏡頭與紅外線 | 三款在關燈後穩定找到其中一支，也有 App 把鍵盤上的數字 6 標成可能的攝影機 |
| 磁力計 | 受測的 App 全部無效，讀數跟房內其他電器無法區分 |

EFF 認定兩支都偵測到的，只有一款 Android App，而且找到第二支時的畫面跟 App 自己的說明不同。一款 iOS App 兩支都至少找到過一次，但結果並不穩定。

商店的評分無法反映上述落差，測試當時 20 款裡有 17 款的評分在 4.0 以上，許多使用者卻在評論裡寫完全沒有用。App 多半可以免費下載，但多數功能要訂閱才能使用。有兩款 Android App 免費，其中一款也偵測到一支攝影機，可見付費的不一定比免費的有效。

## 導讀觀點 {#perspective}

還沒有檢查的人知道自己不確定，看到畫面顯示沒有找到的人可能就不再留意，所以我們認為付費買到的安心可能比沒有檢查更危險。EFF 也擔心，家裡有攝影機、App 卻沒有找到時，使用者可能因為虛假的安全感而陷入更糟的處境。

EFF 特別提到遭受親密伴侶暴力的人，攝影機可能就藏在自己家裡。我們在[伴侶與家人之間的數位暴力](https://anoni.net/news/2026/12/tech-abuse/)那篇導讀寫過，手機沒有收到不明追蹤器的通知，不代表身上沒有追蹤器。從 EFF 的結果來看，偵測攝影機的 App 也一樣，沒有找到不代表沒有。

Google Play 與 App Store 都禁止 App 誤導使用者，也要求說明準確反映實際的功能，Google Play 另外不允許 App 宣稱無法實作的功能。要用這些規定處理偵測攝影機的 App 並不容易，因為有幾款確實找到其中一支攝影機，開發者也可能在說明裡寫了限制。EFF 認定兩支都偵測到的那款，Google Play 頁面上寫著可以立即偵測隱藏的裝置，也寫著不保證結果、沒有警示不代表沒有隱藏的裝置（2026 年 12 月 30 日查證）。使用者付費之前，很難從這樣的說明判斷效果。

我們認為商店應該要求這類 App 證明效果，因為使用者能參考的評分也沒有反映 EFF 測到的問題。測試要用哪些攝影機與環境，需要商店先訂出標準。Apple 對健康量測已經有類似的要求，宣稱準確度的 App 要揭露資料與方法，無法驗證就會被退件。

投宿時想自行檢查，可以照新北市警方的提醒先看面對床位的設備與擺設，再看警政署保安警察第二總隊列為可能藏匿位置的時鐘、鏡子與冷氣孔等處。EFF 認為要把每件物品都用手機拍過一遍並不實際。即使自行檢查後沒有發現，也不能確定沒有攝影機。在住宿的地方發現攝影機時，保安警察第二總隊的建議是保持冷靜，立即報警並提供相關資料。

懷疑是伴侶或家人裝設時，先想好如何保障安全再處理。反跟蹤軟體聯盟（Coalition Against Stalkerware）提醒，移除手機裡的跟蹤軟體可能被對方察覺、讓暴力升高。依這個道理推想，拆除攝影機也可能有同樣的風險。
