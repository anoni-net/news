---
title: Google 陸續推出的搜尋服務記錄 AI 訓練核取方塊
description: Google 公告在搜尋服務記錄加上一個核取方塊，使用者可以保留記錄，同時讓日後的活動不用於訓練生成式 AI 模型。設定在接下來幾個月於全球陸續推出。依 12 月 6 日查閱的說明頁，已有搜尋服務記錄設定、還看不到核取方塊的人，關閉記錄後新的活動不會用於訓練（提供意見回饋或基於安全目的需要時除外）。新設定只管日後的活動，已選進訓練資料集的資料最多保留 4 年。
date: 2026-12-09T00:00:00+08:00
slug: google-search-history
categories: [tracking]
watch:
  - date: 2027-01-09
    note: 正體中文說明頁是否更新、模型訓練核取方塊的正體中文名稱，以及新設定是否已出現在台灣的個人帳戶
sources:
  - title: Opt out of AI training for Google Search history
    url: https://blog.google/products-and-platforms/products/search/search-services-history-controls/
    publisher: Google
    date: 2026-11-30
  - title: Manage how your Search Services History is used to train Google generative AI models
    url: https://support.google.com/websearch/answer/18989250?hl=en
    publisher: Google
  - title: Find & manage Search Services History
    url: https://support.google.com/websearch/answer/17024959?hl=en
    publisher: Google
  - title: 尋找及管理搜尋服務記錄
    url: https://support.google.com/websearch/answer/17024959?hl=zh-Hant
    publisher: Google
  - title: Privacy Policy – Privacy & Terms – Google
    url: https://policies.google.com/privacy?hl=en
    publisher: Google
    date: 2026-11-30
  - title: Get started with Search Services History & Search Services Personalization
    url: https://support.google.com/websearch/answer/17025248?hl=en
    publisher: Google
  - title: Google to stop blocking search history for users who opt not to share it for AI training
    url: https://therecord.media/google-allows-search-history-users-opt-out-ai-training
    publisher: The Record
    date: 2026-11-30
  - title: "If you use Google, you're training its AI. Here's how to opt out."
    url: https://techcrunch.com/2026/07/06/if-you-use-google-youre-training-its-ai-heres-how-to-opt-out/
    publisher: TechCrunch
    date: 2026-07-06
  - title: DuckDuckGo Privacy Policy
    url: https://duckduckgo.com/privacy
    publisher: DuckDuckGo
  - title: About SearXNG
    url: https://docs.searxng.org/user/about.html
    publisher: SearXNG
authors:
  - anoni-net
---

「搜尋服務記錄」開著時，在 Google 搜尋、地圖或購物留下的活動可能用於訓練 Google 的生成式 AI 模型，想退出只能把記錄整個關閉。Google 在 11 月 30 日公告新增一項設定，使用者可以保留記錄，同時讓日後的活動不用於訓練。公告寫的是接下來幾個月在全球陸續推出，沒有給各地的日期，英文說明頁也註明設定可能還沒推出到使用者的帳戶。

搜尋服務記錄（Search Services History）是 Google 從「網路和應用程式活動」拆出來的設定，管搜尋、地圖、購物、航班、飯店、翻譯與新聞這七項服務的活動是否存進 Google 帳戶。記錄開著時，使用者可以查看過去的搜尋，也可以接續之前在 AI Mode（Google 搜尋裡用對話方式回答問題的 AI 功能）的對話。依說明頁，關掉記錄之後新的活動不會存進帳戶，也不會用於訓練生成式 AI 模型（提供意見回饋或基於安全目的需要時除外）。依賴過去活動的功能則可能變得不那麼貼近個人，或無法使用。

在這次調整之前，使用者必須在保留記錄與退出訓練之間二選一。Google 在 6 月寄信通知使用者，搜尋服務記錄與儲存的圖片、錄音等媒體會用於開發與改善包括 AI 模型在內的服務，信的內容出自 TechCrunch 7 月的報導。The Record 的報導寫到許多人沒有注意到這封主旨不含 AI 的信。

新設定放在「我的 Google 活動」的搜尋服務記錄頁，管訓練的核取方塊叫「Allow model training with your Search Services History」（允許用搜尋服務記錄訓練模型）。正體中文的說明頁到 12 月 6 日還沒有這個核取方塊。取消勾選之後，日後的記錄不會用於訓練 Google 的生成式 AI 模型，提交意見回饋或基於安全目的需要時例外。另一個需要自行開啟的核取方塊管人工審查儲存的圖片與錄音，關著時這些媒體仍可能用於訓練，只是不交給人工審查。

兩個核取方塊只管上面七項服務，Gemini 與 YouTube 的活動由各自的設定管理（Gemini 的設定見本站的[Gemini 個人帳戶對話用於模型訓練的範圍與關閉方式](https://anoni.net/news/2026/11/gemini-chat-training/){target="_blank"}）。新設定只管日後的活動，核取方塊勾選期間存下的記錄之後仍可能用於訓練，除非使用者把它從搜尋服務記錄刪掉。已經被選進訓練資料集的部分，即使刪除記錄也不會從資料集移除，說明頁寫到這些資料已經和帳戶切開。

:::figure Google 搜尋記錄的 AI 訓練設定（2026/12）
已經看到核取方塊的人，可以保留記錄並取消勾選，日後的記錄不用於訓練生成式 AI 模型。還沒看到的人，目前只能關閉記錄。提交意見回饋或基於安全目的需要時例外。
- `you` 你
- `goal` 不想用於 AI 訓練
- `shown` 已有核取方塊
- `uncheck` 取消勾選
- `kept` 記錄可保留
- `missing` 還沒有核取方塊
- `off` 關閉記錄
:::

## 導讀觀點 {#perspective}

核取方塊已經出現的人，確認記錄維持開啟之後就可以取消勾選，還沒出現的人目前只有關閉記錄這個辦法。仍用舊版「網路和應用程式活動」的帳戶，依說明頁由該項設定控制。時間軸上個別活動的詳細資料會標出「This activity is eligible for model training」（這筆活動可以用於模型訓練），刪除單筆記錄可以避免它日後被選進訓練資料，已選進資料集的部分則仍會保留最多 4 年。透過學校取得的 Google 帳戶，搜尋服務記錄本來就不會用於訓練生成式 AI 模型，公司帳戶則先看管理員是否已經停用訓練。

核取方塊管的是生成式 AI 模型，也就是會產生新內容的模型。依說明頁，訓練以外，回應意見回饋、除錯、維護安全與遵守法律義務仍可使用記錄。拼字檢查、搜尋排序這類不產生新內容的傳統機器學習模型，也不在核取方塊的範圍。用於訓練的記錄可能由人工審查，Google 寫的保護措施是在訓練或交給審查人員之前把資料和帳戶切開，也使用設計用來自動移除多種識別資訊與敏感個資的過濾器。

不想讓搜尋留在 Google 帳戶的人可以登出再搜尋，Google 的說明寫到登出時的搜尋活動不和任何帳戶關聯，但仍可能用於訓練 Google 的生成式 AI 模型。改用 DuckDuckGo 時，它的隱私權政策寫明不儲存搜尋記錄，只保存和 IP 位址等識別碼切開的匿名查詢。開源的 SearXNG 是元搜尋引擎（把查詢轉給其他搜尋引擎、彙整結果的工具），在意日誌的人可以取得原始碼自行架設。用別人架設的公開網站時，查詢會經過那個網站的伺服器，是否留日誌由營運者決定。

依賴搜尋記錄、又不想讓它用於生成式 AI 訓練的人，新核取方塊是最直接的選項，取捨是記錄仍留在帳戶裡。不需要記錄的人，關閉記錄或改用其他搜尋引擎，都能讓日後的活動不進 Google 帳戶。
