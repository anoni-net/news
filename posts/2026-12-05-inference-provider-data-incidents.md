---
title: OpenRouter 背後推論供應商的資料處理事件
description: 資安公司 Dragos 用含有假憑證的測試提示詞追蹤 AI 推論供應商，依它的說法，至少三家遭入侵。OpenRouter 收到回報後下架三家供應商。透過聚合平台呼叫模型的人，提示詞會經過背後好幾層供應商。
date: 2026-12-05T00:00:00+08:00
slug: inference-provider-data-incidents
categories: [tracking]
sources:
  - title: Data Processing Incidents on Inference Providers
    url: https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/
    publisher: OpenRouter
    date: 2026-11-22
  - title: "Three breaches, endless leaks: Your AI supply chain needs canaries"
    url: https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens
    publisher: Dragos
    date: 2026-11-19
  - title: Update on URL Access in Forwarded API Requests
    url: https://www.minimax.io/blog/update-on-url-access-in-forwarded-api-requests-20261124
    publisher: MiniMax
    date: 2026-11-24
  - title: "Security notice: MiniMax's official API and how we protect your data"
    url: https://www.atlascloud.ai/blog/ai-updates/security-and-privacy-commitment
    publisher: Atlas Cloud
    date: 2026-11-24
  - title: Provider Logging
    url: https://openrouter.ai/docs/guides/privacy/logging
    publisher: OpenRouter
  - title: Provider Routing
    url: https://openrouter.ai/docs/guides/routing/provider-selection
    publisher: OpenRouter
  - title: ollama/ollama
    url: https://github.com/ollama/ollama
    publisher: GitHub
  - title: ggml-org/llama.cpp
    url: https://github.com/ggml-org/llama.cpp
    publisher: GitHub
related:
  - title: 用 AI 工作時怎麼避免資料外洩
    url: https://anoni.net/docs/tools/ai-privacy/
watch:
  - date: 2027-01-05
    note: OpenRouter 是否公布下架的三家供應商、恢復 ZDR 資格的條件，以及改用研究者方法的持續檢測結果
authors:
  - anoni-net
---

OpenRouter 這類聚合平台用一個 API 把請求轉給背後許多家推論供應商，也就是實際執行模型的業者。透過它呼叫 AI 模型時，提示詞會不會被記錄、被誰讀到，要看背後那幾家如何處理。OpenRouter 在 11 月 22 日公告，資安研究者回報部分推論供應商的資料遭到入侵，或有跡象顯示沒有遵守自己公布的資料政策。

OpenRouter 因此下架三家供應商，並取消 125 個端點（供應商提供某個模型的服務入口）的零保存（ZDR，處理完請求之後不例行保存提示詞與回應）資格。到 12 月 1 日，OpenRouter 沒有公布下架的是哪三家，公告寫明這些發現沒有顯示 OpenRouter 本身遭入侵。公告也寫已通知可能受影響的客戶，並正在改用研究者的方法持續檢測，被取消資格的端點要通過驗證才能恢復。

回報問題的是資安公司 Dragos 的研究者。他們在幾個月內對廣泛使用的 AI 服務送出約兩百萬筆提示詞，每一筆都放了獨一無二的網址與一組金絲雀憑證（canary token）。金絲雀憑證是綁在空帳號上的假 AWS 金鑰，只要有人使用它登入，研究者就能回推是哪一筆提示詞被讀過。

依 Dragos 的文章，至少三家 AI 供應商有資料外流的跡象，三家都在研究者通知之後才知道自己被入侵。Dragos 沒有寫出是哪幾家。其中一起，研究者在幾個短時段送給這一家的請求全部被取走，有些金鑰在幾個小時內就有人測試。另外兩起之中，部分被取走的請求標記了 ZDR。

另一類情況不涉及入侵，發生在由出價最低的賣家接下請求的經銷市集，賣家開啟請求日誌就能讀取並留存客戶的提示詞。Dragos 的文章沒有寫出市集的名稱，也沒有說它屬於 OpenRouter。研究者追到的賣家看起來是用家用網路的個人，會逐一嘗試登入研究者架設的測試伺服器。

某家中國 AI 實驗室的系統從研究者送給它的模型、超過半數的提示詞裡擷取了網址，標記為不蒐集資料或 ZDR 的請求中約三分之二也是。Dragos 的文章把這件事列為供應商看起來沒有遵守客戶隱私設定的例子。

MiniMax 在 11 月 24 日發布公告回應 OpenRouter 的報告，說明它的資安監控系統從部分轉送進來的請求擷取網址存進資安日誌，並自動存取其中一部分。涉及的請求包括 OpenRouter 報告標為 ZDR 的請求。MiniMax 已在確認的轉送路徑上停用這套機制，並從資安日誌刪除記錄的網址。MiniMax 在檢查過的請求裡，除了網址被存取之外，沒有發現提示詞或回應被揭露給第三方。

:::figure 提示詞經過的業者與本機執行
透過聚合平台送出的提示詞常經過好幾層業者。資安公司 Dragos 的文章寫到每一層都能看到完整內容，也有供應商遭到入侵。在自己的電腦執行模型時，提示詞不經過別人的伺服器。
- `readable` 每一層都能讀取
- `local` 在自己電腦執行
- `you` 你
- `aggregator` 聚合平台
- `reseller` 轉售業者
- `provider` 推論供應商
- `breach` 有業者遭入侵
:::

## 導讀觀點 {#perspective}

ZDR 這類隱私設定只約束收到請求的那一家，但依 Dragos 的文章，透過聚合平台送出的請求常經過不只一層轉送才到執行模型的伺服器。文章也寫每一層都能看到完整的提示詞與回應。供應商被入侵時，依 Dragos 的觀察，部分標記 ZDR 的請求同樣被取走。MiniMax 的情況是供應商自己的資安系統在 ZDR 請求上仍擷取網址，它的公告寫只記錄網址與 IP，除網址之外沒有發現內容外流。

用 OpenRouter 的人透過 API 呼叫時，可以在請求裡把 `provider.zdr` 設為 true，只走 ZDR 端點。也可以把 `provider.data_collection` 從預設的 `allow` 改成 `deny`，排除可能保存資料的供應商。帳號設定裡關閉訓練只會避開用資料訓練的供應商，沒有排除會保存資料的供應商。Dragos 也建議自行挑選上游供應商，確認隱私設定真的改變了請求的去向，並避開經銷市集。

照 Dragos 對第一層供應商的建議推論，不寫程式的人可以把敏感內容直接交給實際提供服務的那一家，不經過轉售或聚合。Dragos 的文章寫這是暴露最小的做法，仍可能因資料共享協議或供應商被入侵而外流。即使是大型的美國供應商，Dragos 的測試也記錄到有的在請求之後再次擷取網址。

另外，密碼、API 金鑰與私人網址不放進雲端的提示詞，可以降低外流時的損失。開發者可以照 Dragos 的建議，在自己送出的內容裡放金絲雀憑證，一被使用就當成事件處理。轉售 MiniMax 模型的 Atlas Cloud 建議，在它的平台用過 MiniMax M3、M2.7 或 M3.1 Flash 的人，把送給這些模型的機密資訊當成已經外洩。Atlas Cloud 請他們檢查提示詞與輸出裡的金鑰、密碼與私人網址，撤銷外流的部分。

只有在自己的電腦執行模型，提示詞才不會經過別人的伺服器，開源的 Ollama 與 llama.cpp 都能在本機執行開源模型。兩者都採 MIT 授權，到 11 月底仍持續更新。Ollama 也提供雲端模式，選了雲端就不在本機處理。Dragos 為自架列的整機例子，最低是 NVIDIA DGX Spark 的 6,950 美元，文章也寫對多數團隊只有最敏感的工作才適合自架。
