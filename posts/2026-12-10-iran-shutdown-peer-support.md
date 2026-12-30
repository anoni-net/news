---
title: 伊朗斷網時的同儕支援與衛星網路的限制
description: ASL19 與 Gazzetta 調查伊朗 2025 年 6 月的斷網，受訪者多半從親友與線上群組得知規避工具，知道有工具的人約四分之三幫過別人。人權組織研究者的評論則認為，衛星網路一樣會被政府與業者限制，只能當補充。
date: 2026-12-10T00:05:00+08:00
slug: iran-shutdown-peer-support
categories:
  - censorship
regions:
  - IR
sources:
  - title: "Resilience runs through people: read the full report"
    url: https://www.gazzetta.xyz/iran-shutdown-report/
    publisher: Gazzetta
    date: 2026-06-01
  - title: Satellite internet is no safeguard against shutdowns
    url: https://restofworld.org/2026/satellite-internet-starlink-shutdown/
    publisher: Rest of World
    date: 2026-12-03
  - title: "Rising repression meets global resistance: Internet shutdowns in 2025"
    url: https://www.accessnow.org/wp-content/uploads/2026/03/KeepItOn-Internet-Shutdowns-2025-Annual-Report.pdf
    publisher: Access Now
  - title: About Us
    url: https://psiphon.ca/en/about.html
    publisher: Psiphon
  - title: Snowflake
    url: https://snowflake.torproject.org/
    publisher: Tor Project
related:
  - title: 網路中斷時的準備與應對
    url: https://anoni.net/docs/scenarios/shutdown/
  - title: Tor Snowflake 橋接點
    url: https://anoni.net/docs/tools/tor-snowflake/
authors:
  - anoni-net
---

斷網時，很多人是從身邊的人那裡知道該用什麼工具。科技與流亡媒體組織 ASL19 與研究機構 Gazzetta 2026 年 6 月公布的報告調查伊朗 2025 年 6 月的斷網，受訪者得知規避工具的管道有四成是朋友與家人，約四分之一是線上群組。人權組織的兩位研究者 12 月 3 日在 Rest of World 發表評論，認為常被當成出路的衛星網路一樣會被政府與業者限制。報告的建議集中在斷網之前，先裝好原理不同的工具，也先認識能幫忙設定的人。

2025 年 6 月的斷網切斷了大部分的國際流量，政府在國際出口部署深度封包檢測（DPI，逐筆分析連線、判斷要不要放行的技術）等手段，國際流量在高峰時下降約 90%。銀行、政府服務與主要國內平台所在的國家資訊網路（只連國內服務的境內網路）則照常運作。報告的資料來自斷網後的線上問卷，招募管道與樣本都有偏誤，比例只描述斷網中仍能斷續上網的人。

在這份調查裡，知道有規避工具的受訪者有 76% 至少以一種方式幫過別人，最常見的是推薦工具。幫忙的人不一定懂技術，可能只是跟親戚說「try this VPN」（試試這個 VPN），或轉發一個自己不完全理解的設定檔。受訪者也擔心免費 VPN 是陷阱、工具被植入惡意程式，也因為擔心被監控而限縮願意考慮的工具。

實際設定時，成功設定工具的受訪者有 71% 自行試錯，看說明文件的只有 1% 到 3%。危機中的壓力讓設定更難完成，有受訪者寫「I don’t know how to set it up so I deleted it.」（不知道怎麼設定，所以刪掉了）。

衛星網路要用的頻譜、執照與閘道（衛星與地面網路的連接點），依評論作者的分析都在下令或執行斷網的人能控制的範圍內。孟加拉的監管準則要求衛星流量經過境內的閘道，評論的說法是，這項規定等於內建了切斷開關。依 Access Now 的年度報告，2025 年在 7 個國家發生 14 次切斷低軌衛星網路的事件。

衛星比較能發揮作用的是事故造成的中斷，評論舉的例子是 2022 年東加火山噴發切斷唯一的海底電纜後，衛星連線曾繞過損壞處。衛星連線的承載量則遠小於損壞的電纜。業者改變使用條款、更新軟體或調整付費方案時，使用者很難申訴，也不容易改用其他業者。

:::figure 斷網前先裝好的工具與衛星網路的限制
趁網路正常時，先裝好原理不同的工具，例如一種把流量偽裝成網頁連線，另一種經由志工的代理轉送。工具仍可能被封鎖，衛星網路同樣可能被切斷，只能當補充。
- `you` 你
- `ready` 斷網前先裝好
- `disguise` 流量偽裝
- `volunteers` 志工轉送
- `satellite` 衛星網路
- `cut` 也可能被切斷
- `internet` 網際網路
:::

## 導讀觀點 {#perspective}

住在可能斷網地方的人可以趁網路正常時，先裝好原理不同的工具並確認能連上。例如一類把流量偽裝成一般的網頁連線，另一類經由志工的代理轉送。也可以先學會替家人設定，別人轉傳的設定檔，則要向認識的人確認來源。依報告的觀察，保持連線的人通常裝了不只一個工具並隨情況切換。

做了這些準備，工具仍可能被封鎖、伺服器被撤下、新的協定被偵測並限速。連上也不代表需求被滿足，想聯絡家人朋友的受訪者只有 38% 得到滿足。報告的解釋是同一個 VPN 能載入新聞頁面，卻無法維持需要持續低延遲的通話。

依報告出版前補寫的段落，由人組成的協助網路比工具難瓦解，每次打壓之後都會重新聚集。這種韌性也有限，會因性別、收入與居住地而分布不平均。

報告對開發者的建議是把協定之間的切換自動化，並加入一鍵匯入設定、用 QR code 轉移設定的功能，讓幫忙的人容易轉交。Psiphon 的官網寫到，一種協定被封鎖時軟體會自動調整。

評論作者認為衛星網路只能當補充的管道，無法取代開放而多元的網路基礎設施，依據是頻譜、閘道與服務條款都由政府與業者決定。伊朗政府干擾 Starlink 訊號、沒收設備的做法，本站 10 月在[伊朗網路過濾與 Starlink 的導讀](https://anoni.net/news/2026/10/iran-filtering-starlink/)寫過。

Tor Browser 連不上 Tor 網路時可以改用 Snowflake，經由不受審查地區的志工代理轉送連線。所在網路不受審查的讀者在瀏覽器裝上 Snowflake 擴充功能並啟用，就能成為其中一個代理，啟用前先看文件站 Snowflake 頁依所在地寫的風險提醒。推薦工具、轉交設定這一層的協助，仍要靠受影響的人身邊認識的人。
