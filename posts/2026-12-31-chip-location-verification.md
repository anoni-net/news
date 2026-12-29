---
title: 美國出口晶片的位置回報與遠端停用
description: 出口到美國境外、為資料中心設計的 AI 晶片，之後可能都要有辦法讓人查核是否被走私，一般人裝在個人電腦裡的顯示卡依條文不受影響。商務部長還想讓受管制的晶片一進入中國就停止運作。美國總統表示不會簽署國會通過的法案，但會讓它自動成為法律。商務部的規則到 12 月 29 日還沒公布。
date: 2026-12-31T00:00:00+08:00
slug: chip-location-verification
categories:
  - surveillance
regions:
  - US
watch:
  - date: 2027-01-05
    note: S.6088（Export Controls Modernization Act of 2026）是否在 1 月 1 日前後未經簽署自動成為法律（總統 12 月 27 日表示不簽署），記下成為法律的日期，第 4 節的一年期限從那天起算
  - date: 2027-01-18
    note: 美國商務部有沒有公布晶片位置驗證或進到中國就停用的規則，核對適用的晶片範圍、由誰下停用指令、誤判之後如何處理
sources:
  - title: S. 6088 Enrolled Bill (ENR)
    url: https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm
    publisher: U.S. Government Publishing Office
  - title: Senate and House pass bill to curb AI chip exports amid China concerns
    url: https://engadget.com/2352041/senate-unanimously-passes-bill-to-curb-ai-chip-exports-amid-china-concerns/
    publisher: Engadget
    date: 2026-12-21
  - title: "Trump says he won't sign AI chip export bill unanimously passed by Congress"
    url: https://www.nbcnews.com/politics/white-house/trump-wont-sign-ai-chip-export-bill-unanimously-passed-cong-rcna616142
    publisher: NBC News
    date: 2026-12-27
  - title: Three Charged with Conspiring to Unlawfully Divert Cutting Edge U.S. Artificial Intelligence Technology to China
    url: https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence
    publisher: U.S. Department of Justice
    date: 2026-03-19
  - title: Taiwan vows to fight illegal chip transshipments
    url: https://www.taipeitimes.com/News/front/archives/2026/12/20/2003869774
    publisher: Taipei Times
    date: 2026-12-20
  - title: Additions and Revisions to the Entity List
    url: https://www.federalregister.gov/documents/2026/12/22/2026-26009/additions-and-revisions-to-the-entity-list
    publisher: Federal Register
    date: 2026-12-22
  - title: Tracking AI Chips
    url: https://cset.georgetown.edu/publication/tracking-ai-chips/
    publisher: CSET
    date: 2026-09-29
  - title: Lutnick says he will require tech to ‘brick’ chips and GPUs smuggled into China
    url: https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-China
    publisher: TechCrunch
    date: 2026-12-17
  - title: Senators drill in on Lutnick over Nvidia chip smuggling
    url: https://rollcall.com/2026/12/17/senators-drill-in-on-lutnick-over-nvidia-chip-smuggling
    publisher: Roll Call
    date: 2026-12-17
  - title: NVIDIA Announces Expanded National Security and Export Controls Compliance Programs
    url: https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs
    publisher: NVIDIA
    date: 2026-11-30
  - title: No Backdoors. No Kill Switches. No Spyware.
    url: https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/
    publisher: NVIDIA
    date: 2025-08-05
  - title: US Congress Holds Back as Commerce Pushes Chip Kill Switches
    url: https://www.govinfosecurity.com/us-congress-holds-back-as-commerce-pushes-chip-kill-switches-a-33782
    publisher: GovInfoSecurity
    date: 2026-12-21
authors:
  - anoni-net
---

美國國會 12 月 21 日通過法案，要求出口到美國境外、為資料中心設計的 AI 晶片，都要有辦法讓人查核是否被走私到中國等受管制的目的地。美國總統 12 月 27 日表示不會簽署，但會讓法案成為法律。依 NBC 的報導，總統到 1 月 1 日沒有簽署或否決，法案就自動成為法律。

成為法律之後，商務部要在一年內實施這項要求，出口到台灣的這類晶片也在範圍內。一般人裝在個人電腦裡的顯示卡，依條文不受影響。

美國檢方在 3 月起訴的一起走私案件裡，指控至少約 5.1 億美元的伺服器在 2025 年春天被違法轉送中國，案件還沒有定罪。美國 12 月也把台灣的 10 家公司與 2 人列入出口管制的實體清單，美方認定其中多數涉及轉移先進晶片。

法案列出的查核方法包括派人到現場盤點，也包括讓晶片回報位置。做法是由晶片跟位置已知的伺服器交換訊號，再從訊號往返的時間推估距離。美國喬治城大學的研究中心 CSET 評估，各地主要的資料中心聚集地都設有這種伺服器時，可能足以分辨絕大多數晶片在哪個國家。不過即使在最好的情況下，準確度也很可能不會優於約 32 公里。

位置回報只能在晶片被運走之後提供線索，CSET 認為能發揮多少作用，要看商務部有多少人力追查。法案另外授權商務部，記錄這類出口晶片的所在位置與目前的最終使用者。

Nvidia 已經在 11 月 30 日宣布，美國以外出租 AI 算力的雲端業者之後必須使用 Fleet Intelligence，在商務部稽核時證明晶片的身分與位置。這套管理工具 2025 年推出時，業者可以自行決定是否使用。

商務部長 12 月 17 日在參議院的聽證會上表示，部裡正在制定兩項規則。一項要求晶片公司加上位置驗證軟體，另一項要讓受管制的晶片一進入中國就停止運作。依部長的說法，遠端停用的軟體會像 GPS 一樣判斷晶片是否進入中國。部長的理由是走私正在發生，商務部的資源不足以全部查到，晶片公司應該承擔更多責任。

兩項規則到 12 月 29 日都還沒公布。國會通過的法案沒有要求加上遠端停用的功能，也沒有禁止。

:::figure 晶片位置回報與遠端停用的不同作用
兩種做法都要先判斷晶片的位置，位置回報在晶片被運走之後提供追查的線索，遠端停用的規則則是要讓受管制的晶片一進入中國就停止運作。到 2026 年 12 月 29 日，遠端停用的規則還沒公布。
- `chip` 資料中心晶片
- `locate` 判斷位置
- `report` 位置回報
- `lead` 事後的線索
- `disable` 遠端停用
- `pending` 停用規則未公布
- `stop` 停止運作
:::

## 導讀觀點 {#perspective}

支持遠端停用最有力的理由，是走私的晶片運到中國也無法使用，位置回報則只能事後提供線索。我們也認為追查走私有正當的理由，但兩種做法要分開看，因為出錯的後果不同。位置回報出錯時，調查人員還可以到現場查核，機器照常運作。停用出錯時，機器會先停止運作，守法的資料中心可能要等到查明原因才能恢復。

遠端停用的軟體同樣要先判斷晶片的位置，判斷錯誤就可能讓守法業者的機器停止運作。CSET 評估位置回報時提到，準確度的限制在靠近中國的邊界地區可能特別棘手。CSET 也認為，資源充足的對手可能讓走私的晶片看起來仍在許可的地點。有能力造假的走私者可能避開停用，守法的業者卻沒有辦法避開誤判。

遠端停用的功能還可能被未經授權的人控制，一名智庫研究員在 GovInfoSecurity 的報導裡提到這項風險，認為遠端停用的機制需要獨立的安全測試。Nvidia 2025 年 8 月也反對在晶片硬體裡內建遠端停用的功能，認為會讓駭客與敵對勢力得利。Nvidia 本身銷售受管制的晶片，遠端停用的規定可能影響它的生意。

我們反對把遠端停用變成出口晶片的強制要求，因為守法的資料中心買下晶片之後，還要承擔誤判與功能被濫用的風險。Nvidia 已宣布，原本可以自行選用的 Fleet Intelligence，之後部分業者必須使用。遠端停用的功能一旦加進晶片，適用的對象與條件也可能在賣出之後改變。
