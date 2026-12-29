---
title: Google 搜尋避開 AI 摘要的幾種做法
description: 到 12 月 19 日，Google 的說明頁仍寫搜尋結果上方的 AI 摘要無法關閉。想只看連結的人可以在搜尋後選「網頁」篩選、把帶 udm=14 參數的網址設成預設搜尋引擎，或安裝 EFF 開源的擴充功能 Just the Links，各自的門檻與保護不到的地方不同。
date: 2026-12-21T00:00:00+08:00
slug: google-ai-overviews
categories: [tracking]
watch:
  - date: 2027-01-21
    note: FTC 與 Google 的合意命令是否經北加州聯邦地方法院核准，學校與 Family Link 的無 AI 搜尋版本是否已推出，Google 說明頁對一般使用者的寫法有沒有改變
sources:
  - title: "Just the Links: Giving You Control Over AI Overviews"
    url: https://www.eff.org/deeplinks/2026/12/just-links-giving-you-control-over-ai-overviews
    publisher: EFF
    date: 2026-12-14
  - title: Google 搜尋提供 AI 摘要，查資料更快更輕鬆
    url: https://support.google.com/websearch/answer/14901683?hl=zh-Hant
    publisher: Google
  - title: EFF Launches Tool to Help People Take Control of AI
    url: https://www.eff.org/press/releases/eff-launches-tool-help-people-take-control-ai
    publisher: EFF
    date: 2026-12-14
  - title: Just the Links – EFF's AI Overview Blocker
    url: https://eff.org/jtl
    publisher: EFF
  - title: Just the Links — EFF's AI Overview Blocker
    url: https://github.com/EFForg/just-the-links
    publisher: GitHub
  - title: Providing schools and parents controls for AI products
    url: https://blog.google/products-and-platforms/products/education/ai-products-controls/
    publisher: Google
    date: 2026-12-16
  - title: FTC Will Require Google to Pay Record $1 Billion to Settle Charges it Violated Children’s Privacy Law by Turning its Gemini Service on by Default for Children
    url: https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law
    publisher: Federal Trade Commission
  - title: Google, Don’t Stop with Schools. Give Everyone a Choice Over AI in Search.
    url: https://www.eff.org/deeplinks/2026/12/google-dont-stop-schools-give-everyone-choice-over-ai-search
    publisher: EFF
    date: 2026-12-17
  - title: Get AI-powered responses with AI Mode in Google Search
    url: https://support.google.com/websearch/answer/16011537?hl=en
    publisher: Google
  - title: EFF drops an AI summary blocking extension
    url: https://freedom.press/digisec/blog/eff-drops-an-ai-summary-blocking-extension/
    publisher: Freedom of the Press Foundation
    date: 2026-12-16
  - title: How to Turn Off Google AI Overview and Set "Web" as Default
    url: https://tenbluelinks.org/
    publisher: tenbluelinks.org
  - title: "&udm=14 | the disenshittification Konami code"
    url: https://udm14.com/
    publisher: Tedium
  - title: About noai.duckduckgo.com
    url: https://duckduckgo.com/duckduckgo-help-pages/ai-features/about-noaiduckduckgocom
    publisher: DuckDuckGo
  - title: Opting Out of DuckDuckGo AI Features
    url: https://duckduckgo.com/duckduckgo-help-pages/ai-features/opting-out-of-ai
    publisher: DuckDuckGo
  - title: Google Limits Search For Logged-Out Users
    url: https://www.privacyguides.org/news/2026/12/18/google-limits-search-for-logged-out-users/
    publisher: Privacy Guides
    date: 2026-12-18
  - title: Google Search Now Forcing Login After 30 Results - Breaking More Tools
    url: https://www.seroundtable.com/google-search-login-30-results-42783.html
    publisher: Search Engine Roundtable
    date: 2026-12-16
authors:
  - anoni-net
---

在 Google 搜尋問問題時，結果最上方常會先出現一段由生成式 AI 整理的回答，叫做 AI 摘要（AI Overviews）。到 12 月 19 日，Google 的說明頁仍寫 AI 摘要無法關閉，提供範圍包含台灣與正體中文。想只看連結的人，說明頁列出的做法是在搜尋後選「網頁」篩選。同一週 EFF（美國的數位權利組織電子前哨基金會）發布開源的瀏覽器擴充功能 Just the Links，Google 則宣布學校與家長之後可以選擇沒有 AI 功能的搜尋版本。

AI 摘要與 AI 模式（AI Mode）是兩個功能，前者出現在一般搜尋結果的最上方，後者是另一個用對話方式回答問題的分頁。網頁篩選與 Just the Links 都只去除 AI 摘要。

網頁篩選也可以直接寫在網址裡，`udm=14` 是加在 Google 搜尋網址後面、讓 Google 直接顯示「網頁」篩選結果的參數。把帶這個參數的網址設成瀏覽器的預設搜尋引擎，每次搜尋就不必再手動切換，查詢仍直接送到 Google。Just the Links 安裝後會讀取並變更 Google 與 Bing 搜尋頁面的內容，改寫搜尋網址讓 AI 摘要不出現。它支援主要的桌面瀏覽器、Android 的 Firefox 與 iOS 的 Safari，介面只有英文，EFF 的說明頁寫擴充功能不蒐集、也不分享任何資料。

:::figure 避開 AI 摘要之後仍在的部分
網頁篩選、udm=14 與 Just the Links 都只去除 AI 摘要。查詢仍然送到 Google，AI 模式的分頁也仍然存在。
- `search` 你的搜尋
- `overview` AI 摘要
- `removed` 已避開
- `left` 仍然存在
- `query` Google 收到查詢
- `mode` AI 模式分頁
:::

中小學的管理員之後可以替校內的帳戶選擇沒有 AI 摘要、AI 模式與 Lens（用相機或圖片搜尋的功能）的搜尋版本，家長則透過 Family Link（Google 的家長監護工具）替孩子的帳戶選擇。美國聯邦貿易委員會（FTC）指控 Google 在沒有充分通知家長、也沒有取得同意的情況下，替 13 歲以下兒童預設開啟 Gemini 聊天機器人與搜尋裡的聊天功能，Google 以 10 億美元和解。Google 的部落格寫這些選項會在接下來幾個月推出，和解的命令則要經北加州聯邦地方法院核准才生效。

## 導讀觀點 {#perspective}

AI 摘要在 Google 的設定裡沒有開關，Google 的說明頁寫它是搜尋的核心功能。網頁篩選是說明頁列出的做法，其他做法則是換一種方式向 Google 送出搜尋，或改用別的搜尋引擎。把 `udm=14` 設成預設搜尋引擎、安裝 Just the Links 這兩種做法都依賴 Google 對網址參數的處理，udm14.com 的說明也寫 Google 有時會做出破壞既有用法的變更。Just the Links 只移除連結上方的 AI 摘要，EFF 的說明頁寫搜尋結果本身仍可能是 AI 生成的內容。

家長與學校的選項來自 FTC 提議的命令，命令只處理 13 歲以下的使用者，一般使用者不在範圍內。EFF 在 12 月 17 日的文章裡主張讓每個人都能在不登入、不安裝擴充功能的情況下選擇，也寫只導向網頁檢視還不夠，因為計算機與地圖預覽會一起被移除。Google 在部落格寫它仍相信設計得當、適合學生的 AI 功能可以對學習帶來正面的影響，啟用與否則交給學校決定。

改用其他搜尋引擎也是一個選項，DuckDuckGo 的說明頁寫它的 AI 功能都可以在設定裡關閉，另一個網址 `noai.duckduckgo.com` 預設全部關掉。登出時的 Google 搜尋不和帳戶關聯，但仍可能用於訓練生成式 AI 模型，DuckDuckGo 的隱私權政策則寫明不儲存搜尋記錄。兩者在搜尋記錄上的差別，本站在[Google 陸續推出的搜尋服務記錄 AI 訓練核取方塊](https://anoni.net/news/2026/12/google-search-history/){target="_blank"}寫過。

在 Google 搜尋上用這幾種做法，查詢仍然送到 Google，AI 模式的分頁仍然存在。`udm=14` 與 Just the Links 這類改寫網址的做法，還可能因 Google 調整搜尋而失效。依 Privacy Guides 等網站的紀錄，不登入的人從 12 月 16 日起在桌面版翻到第 4 頁以後會被要求登入，Google 沒有公開說明原因。偶爾想看連結的人，搜尋後點「網頁」篩選即可，不必安裝任何東西。

每次都想避開 AI 摘要的人，可以照 tenbluelinks.org 等頁面列出的步驟把 `udm=14` 設成預設搜尋引擎。另一個選擇是安裝 Just the Links，依 EFF 的說明，它只改寫搜尋網址、不改動搜尋的其他部分。代價是瀏覽器多了一個能讀取並變更搜尋頁面的擴充功能。
