---
title: 新年可以整理的四項 Google 與 ChatGPT 隱私設定
description: Gemini、Google 搜尋服務與 ChatGPT 都能設定日後的內容不用於訓練或改善 AI 模型，提供意見回饋等情況除外，Android 手機則能關閉電話號碼的自動驗證。四項設定的名稱與位置，依 2026 年 12 月 25 日查閱的官方說明頁整理。
date: 2027-01-01T00:00:00+08:00
slug: new-year-privacy-settings
categories: [tracking]
related:
  - title: 用 AI 工作時怎麼避免資料外洩
    url: https://anoni.net/docs/tools/ai-privacy/
watch:
  - date: 2027-02-01
    note: Google 搜尋服務記錄的「允許使用搜尋服務記錄訓練模型」核取方塊是否已全面推出，說明頁有沒有寫預設是否勾選
  - date: 2027-03-01
    note: 四項設定的名稱、路徑與預設值是否改變（Gemini 的「記錄」、搜尋服務記錄、ChatGPT 的「為所有人改善模型」、Android 的「驗證電話號碼」）
sources:
  - title: 管理及刪除 Gemini 系列應用程式記錄
    url: https://support.google.com/gemini/answer/13278892?hl=zh-Hant
    publisher: Google
  - title: Gemini 系列應用程式隱私權專區
    url: https://support.google.com/gemini/answer/13594961?hl=zh-Hant
    publisher: Google
    date: 2026-12-14
  - title: 管理搜尋服務記錄如何用於訓練 Google 生成式 AI 模型
    url: https://support.google.com/websearch/answer/18989250?hl=zh-Hant
    publisher: Google
  - title: 尋找及管理搜尋服務記錄
    url: https://support.google.com/websearch/answer/17024959?hl=zh-Hant
    publisher: Google
  - title: 開始使用搜尋服務記錄和搜尋服務個人化
    url: https://support.google.com/websearch/answer/17025248?hl=zh-Hant
    publisher: Google
  - title: ChatGPT 中的資料控管
    url: https://help.openai.com/zh-hant/articles/7730893-data-controls-in-chatgpt
    publisher: OpenAI
  - title: 你的資料如何用於提高模型效能
    url: https://help.openai.com/zh-hant/articles/5722486-how-your-data-is-used-to-improve-model-performance
    publisher: OpenAI
  - title: ChatGPT 中的廣告與隱私權控制項
    url: https://help.openai.com/zh-hant/articles/20001047-ads-in-chatgpt
    publisher: OpenAI
  - title: 在裝置上管理電話號碼驗證
    url: https://support.google.com/android/answer/7521240?hl=zh-Hant
    publisher: Android 說明
  - title: 變更帳戶中的電話號碼與其用途
    url: https://support.google.com/accounts/answer/3463280?hl=zh-Hant
    publisher: Google 帳戶說明
authors:
  - anoni-net
---

用個人帳戶使用 Gemini 或 ChatGPT、登入 Google 帳戶搜尋，或使用 Android 手機的人，可以檢查下面四項設定。前三項決定對話與搜尋記錄能不能用於訓練生成式 AI 模型或改善模型，第四項決定手機的電話號碼會不會自動加進 Google 帳戶。Gemini（年滿 18 歲的使用者）、ChatGPT（免費版、Plus 與 Pro）與 Android 的設定都預設開啟，Google 搜尋用於訓練的方塊是否勾選，要打開設定確認。前三項的說明只適用個人帳戶，公司或學校的帳戶可以詢問管理員。

四項設定的位置與要做的動作整理如下。

| 設定 | 設定的位置（2026 年 12 月 25 日查證） |
|---|---|
| 用 Gemini 對話訓練生成式 AI 模型 | 手機 App 的「選單」、「設定」、「記錄」，取消勾選「對話內容」，再點「關閉」 |
| 用 Google 搜尋記錄訓練生成式 AI 模型 | 「我的 Google 活動」的「搜尋服務記錄」，取消勾選允許訓練模型的方塊 |
| 用 ChatGPT 對話改善模型 | 網頁版個人檔案選單的「設定」、「資料控管」，關閉「為所有人改善模型」 |
| Android 自動驗證電話號碼 | 系統「設定」的「Google」、「所有服務」、「驗證電話號碼」，選擇關閉 |

Gemini 的「關閉」有兩個，取消勾選「對話內容」之後點的那一個只停止用於訓練，頁面上方「開啟」選單裡的那一個會關閉整個記錄。只停止訓練時，記錄可以繼續保留，日後的對話不用於訓練生成式 AI 模型（提供意見回饋時例外）。Google 仍會審查對話（可能包括人工審查），也會以其他方式用於改良服務。電腦版從 `gemini.google.com` 的「設定」進入「Gemini 記錄」，可以找到相同的選項（保留期限與審查的細節見 [11 月的導讀](https://anoni.net/news/2026/11/gemini-chat-training/){target="_blank"}）。

Google 的搜尋服務記錄除了搜尋，也包含地圖、購物與翻譯等服務的活動（見 [12 月的導讀](https://anoni.net/news/2026/12/google-search-history/){target="_blank"}）。取消勾選「允許使用搜尋服務記錄訓練模型」之後，日後的記錄不用於訓練生成式 AI 模型，提交意見回饋或有安全需要時例外。先前勾選時存下的記錄仍可能用於訓練，不想提供的人要另外刪除。Google 也仍可能用記錄改良服務，以及訓練拼字檢查這類不產生新內容的傳統模型。

:::figure 取消勾選後仍可能用於訓練的搜尋記錄
取消勾選允許訓練模型的方塊之後，日後的搜尋服務記錄不用於訓練生成式 AI 模型，提交意見回饋或有安全需要時例外。先前勾選時存下的記錄仍可能用於訓練，不想提供的人要另外刪除。
- `past` 先前的記錄
- `possible` 仍可能使用
- `uncheck` 取消勾選
- `future` 日後的記錄
- `training` AI 訓練
:::

搜尋服務的方塊還在陸續推出，已經有「搜尋服務記錄」、但還沒有方塊的人，可以選擇關閉整個記錄。代價是部分功能可能不再依過去的活動調整，或無法使用。關閉同樣只影響日後的活動，想一併刪除過去的記錄，要選「關閉並刪除活動記錄」。連「搜尋服務記錄」都沒有的帳戶，搜尋的記錄仍由「網路和應用程式活動」控管，可以檢查它是否開啟。

ChatGPT 的設定關閉之後，聊天記錄仍會保留，新的對話不用於改善模型。不過對回應按讚或倒讚時，整段對話仍可能用於訓練，語音模式的訓練分享也要另外設定。手機 App 要先開啟側邊欄，再點個人檔案圖示，到「資料控管」關閉同一個選項。廣告是另一組設定，免費版與 Go 方案的使用者可以到同一處的「廣告控制功能」調整（見 [10 月的導讀](https://anoni.net/news/2026/10/chatgpt-ads-customer-lists/){target="_blank"}）。

Android 手機驗證電話號碼之後，會把號碼加進手機上所有已登入的 Google 帳戶，[同一支手機的多個帳戶因此有相同的號碼](https://anoni.net/news/2026/10/android-phone-number-verification/){target="_blank"}。Google 的說明頁寫到，驗證是為了確保用號碼登入、取回帳戶、緊急定位與尋找裝置等功能正常運作，所以關閉之後這些功能可能受影響。關閉之後可以到 Google 帳戶的「個人資訊」、「電話」檢查，已經加進去的號碼可以在那裡移除。

## 導讀觀點 {#perspective}

我們認為廠商使用這些資料有正當的理由，例如 Google 的說明是真實的查詢能幫助模型理解語言與各種提問方式。說明頁也寫到，搜尋服務的記錄會先與帳戶解除連結才用於訓練。OpenAI 則把改善模型的效能與安全列為用途。

不過預設值由廠商決定，不想提供資料的人要自行找到開關，Gemini、ChatGPT 與 Android 這三項都是如此。我們在意的是較晚發現的人要承擔代價，因為關閉多半只影響之後的資料。搜尋服務的記錄被選進訓練資料集之後，即使刪除記錄也不會從資料集移除，最長保留 4 年。Gemini 的對話如果經過人工審查，使用者刪除之後仍會保留，最長 3 年。

我們肯定 Google 與 OpenAI 把保留記錄與用於訓練拆成兩個選擇，使用者不必為了退出日後的訓練而放棄自己的記錄。常要查閱過去對話與搜尋的人，可以保留記錄、只退出日後的訓練。不需要 Gemini 與搜尋記錄的人，可以連記錄一起關閉。代價是 Gemini 能搭配使用的其他應用程式會變少，對話也仍會在帳戶裡保留約兩個月。

需要用電話號碼取回帳戶或尋找手機的人，可以讓驗證維持開啟。在同一支手機登入多個帳戶、不想讓帳戶之間有相同號碼的人，可以關閉驗證，再到各個帳戶檢查並移除號碼。
