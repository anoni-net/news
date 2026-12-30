---
title: Photoshop 2027 的 AI 標記與紐約時報給接案攝影師的限制
description: 紐約時報要求替它接案的攝影師暫時不要使用 Photoshop 2027，紐時的理由是 AI 功能可能讓照片的中繼資料出現 AI 生成的標記。依 Adobe 的說明，使用符合條件的生成式 AI 工具時，軟體會依法規自動寫入不能關閉的 C2PA 標記。
date: 2026-12-04T00:00:00+08:00
slug: nyt-photoshop-ai-update
categories: [press]
regions: [US]
sources:
  - title: The New York Times warns photographers not to update Photoshop over AI features
    url: https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features
    publisher: The Verge
    date: 2026-11-24
  - title: Generative AI content labeling FAQ
    url: https://helpx.adobe.com/creative-cloud/apps/generative-ai/ai-content-labeling-faq.html
    publisher: Adobe
  - title: Adobe Photoshop on desktop release notes
    url: https://helpx.adobe.com/photoshop/desktop/whats-new/photoshop-on-desktop-release-notes.html
    publisher: Adobe
  - title: Content Credentials in Adobe Photoshop
    url: https://helpx.adobe.com/photoshop/using/content-credentials.html
    publisher: Adobe
  - title: C2PA AI Metadata Persisting Despite Content Credentials Being Disabled
    url: https://community.adobe.com/questions-680/c2pa-ai-metadata-persisting-despite-content-credentials-being-disabled-1652317
    publisher: Adobe Community
  - title: Install older versions of Creative Cloud apps
    url: https://helpx.adobe.com/download-install/using/install-previous-version.html
    publisher: Adobe
  - title: contentauth/c2pa-rs
    url: https://github.com/contentauth/c2pa-rs
    publisher: GitHub
related:
  - title: 查證檔案裡的中繼資料與 C2PA 標記
    url: https://anoni.net/gears/verify/
watch:
  - date: 2027-01-04
    note: Adobe 是否說明 Photoshop 28.0 哪些功能會寫入 AI 標記，紐約時報是否調整或解除對接案攝影師的要求
authors:
  - anoni-net
---

修圖軟體用到 AI 功能時，照片檔案可能被寫入 AI 生成的標記，新聞機構因此開始限制攝影師使用的版本。紐約時報（紐時）以電子郵件要求替它接案的攝影師在執行紐時的任務時，避免使用 Photoshop 2027 與之後的更新，紐時的發言人也向 The Verge 確認了這項要求。郵件裡寫，這一版的功能用到 AI 的方式使用者不一定察覺，可能讓照片的中繼資料（檔案裡記錄拍攝與編修資訊的欄位）出現 AI 生成的標記。要求只約束替紐時接案的攝影師，其他 Photoshop 使用者用到 Adobe 所說符合條件的生成式工具時，檔案同樣會被寫入 AI 標記。

報導裡沒有寫明是哪些功能，到 The Verge 11 月 24 日報導時，Adobe 也還沒有回覆詢問。Photoshop 2027 是 Adobe 在 2026 年 11 月推出的 28.0 版，前一個年度版本 Photoshop 2026 是 27 開頭的版本。28.0 加入了多項生成式功能，例如用提示詞編輯影像、生成式的重新構圖與放大，原本的移除工具也升級成會一併偵測並移除陰影與倒影。

紐時對照片的原則是不修飾、也不以數位方式竄改，可能為了忠實重現影像做最小幅度的色彩調整，這段說明出自 The Verge 引述的紐時 2025 年說明。The Verge 的解讀是紐時的要求是為了避免 AI 標記在不經意間出現在它的照片上，因為用一個 AI 標記描述後製經過很粗略。在 The Verge 的看法裡，對紐時這類編修維持在最少的新聞機構，這樣的標記可能讓讀者失去信任。

:::figure Photoshop 生成式工具的自動 AI 標記
照片用過符合條件的生成式工具後，檔案會自動寫入 AI 標記，Adobe 的說明寫明不能關閉。平台可以讀取這個標記。內容憑證是另一項設定，關掉也不影響標記。
- `auto` 自動寫入
- `same` 標記仍在
- `photo` 照片
- `tool` 生成式工具
- `tagged` 帶 AI 標記
- `platform` 平台可讀取
- `setting` 關閉內容憑證
:::

## 導讀觀點 {#perspective}

Adobe 寫進檔案的 C2PA 標記出自一項記錄內容來源與編修歷程的開放標準，標記嵌在檔案裡，不改變畫面。C2PA 的用意是讓收到檔案的人可以查到內容從哪裡來、經過哪些編修，社群平台這類第三方網站也可以讀取這些資料，自行決定要不要顯示標示。Adobe 的標示說明寫明自動標記源自加州的《AI 透明法》（California AI Transparency Act）與歐盟的《人工智慧法》（AI Act），兩部法律要求生成式 AI 工具的提供者替相關內容附上機器可讀的中繼資料。在 Adobe 的軟體裡用到符合條件的生成式 AI 工具時，標記會在背景自動寫進檔案，依 Adobe 的說明不能關閉。

標記裡可能有使用的軟體與模型、使用的時間，以及內容是整張生成還是經過修改。使用者能自行開關的是另一層，也就是 Photoshop 選用的內容憑證（Content Credentials），要在設定裡開啟才會記錄編修過程。Adobe 社群的版主回覆過一則 Adobe 另一套修圖軟體 Lightroom 的回報，用過生成式移除（Generative Remove）的照片在匯出時即使關掉內容憑證，仍然帶著 AI 標記。版主表示這是設計上的行為。

自動標記只套用在生成式 AI 工具，傳統的 AI 功能不包含在內。The Verge 的報導裡寫，Adobe 軟體裡哪些工具用了 AI 並不總是清楚，連自動選取這類較舊的功能也可能被歸進 AI。照這個描述，攝影師在修圖當下不容易判斷哪一個動作會留下標記。紐時要求避開的也是整個版本，沒有只列出幾項功能。

Adobe 的標示說明寫的是使用生成式工具時才附上標記。所以修圖時不用生成式工具是減少標記的做法，降回舊版不保證沒有標記。只是照 The Verge 的描述，連較舊的功能也可能被歸進 AI，哪些工具不會留下標記仍不容易確定。Lightroom 的社群版主建議修小瑕疵時改用非生成式的修復工具（Heal），這項建議是否適用 Photoshop 2027，來源裡沒有寫。

替紐時接案的攝影師留在 Photoshop 2026 就符合這次的要求。Adobe 的 Creative Cloud 桌面程式安裝新版時預設會移除舊版，要讓 2026 版跟新版並存，在自動更新的進階設定裡取消勾選 Remove older versions。已經更新的人可以從 app 圖示的更多選項（More actions）安裝舊版。Adobe 從 8 月起就陸續在旗下軟體加入 C2PA 中繼資料，2026 版裡的生成式工具同樣可能寫入標記。

交出檔案之前，可以用社群的[檔案驗證工具](https://anoni.net/gears/verify/){target="_blank"}檢查檔案有沒有 C2PA 標記。這個工具在瀏覽器裡執行。檔案帶有標記時，工具以 C2PA 官方的開源函式庫 c2pa-rs 驗證簽章，並檢查內容在簽署之後是否被改過。
