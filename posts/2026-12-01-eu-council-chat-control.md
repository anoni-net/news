---
title: 歐盟 Chat Control 協商裡的加密與自願掃描範圍
description: 歐盟《預防與打擊兒少性侵害規則》（通稱 Chat Control）的協商已暫時把端對端加密的內容排出範圍，業者自願掃描未加密內容的永久法律依據還在談。到 11 月底，爭點是自願掃描能否擴大到新的素材與誘騙，以及偵測是否限於特定對象並經法官核准。依德國常駐代表處的外交電報，輪值主席國愛爾蘭打算在更高的政治層級繼續協商。常駐代表委員會預定 12 月 2 日討論授權，三方協商預定 12 月 8 日舉行。
date: 2026-12-01T00:05:00+08:00
slug: eu-council-chat-control
categories: [encryption]
sources:
  - title: "Outcome of the trilogue on 29 June 2026 and next steps (ST 11501/26)"
    url: https://data.consilium.europa.eu/doc/document/ST-11501-2026-INIT/en/pdf
    publisher: Council of the European Union
    date: 2026-07-07
  - title: "Child sexual abuse online: effective measures, no mass surveillance"
    url: https://www.europarl.europa.eu/news/en/press-room/20231110IPR10118/child-sexual-abuse-online-effective-measures-no-mass-surveillance
    publisher: European Parliament
    date: 2023-11-14
  - title: "Chatkontrolle-Verhandlungen: EU-Rat will für mehr Überwachung offenbar tricksen"
    url: https://netzpolitik.org/2026/chatkontrolle-verhandlungen-eu-rat-will-fuer-mehr-ueberwachung-offenbar-tricksen/
    publisher: netzpolitik.org
    date: 2026-11-26
  - title: "Sitzung der JI - Referent*innen (CSA - VO) am 13. November 2026"
    url: https://cdn.netzpolitik.org/wp-upload/2026/11/Chatkontrolle-Staendige-Vertretung-Deutschlands-VS.pdf
    publisher: Ständige Vertretung Deutschlands bei der EU（netzpolitik.org 公開的副本）
    date: 2026-11-18
  - title: "Interne Dokumente: Trilog zur Chatkontrolle geht in entscheidende Phase"
    url: https://netzpolitik.org/2026/interne-dokumente-trilog-zur-chatkontrolle-geht-in-entscheidende-phase/
    publisher: netzpolitik.org
    date: 2026-06-12
  - title: "EU-Parlament: Freiwillige Chatkontrolle geht mit Verfahrenstrick durch"
    url: https://netzpolitik.org/2026/eu-parlament-freiwillige-chatkontrolle-geht-mit-verfahrenstrick-durch/
    publisher: netzpolitik.org
    date: 2026-07-09
  - title: Interim Rules on Voluntary CSAM Detection Reinstated Until 2028
    url: https://eucrim.eu/news/interim-rules-on-voluntary-csam-detection-reinstated-until-2028/
    publisher: eucrim
    date: 2026-08-10
  - title: "CSAM Regulation: Council Position Reached"
    url: https://eucrim.eu/news/csa-regulation-council-position-reached/
    publisher: eucrim
    date: 2025-12-22
  - title: IWF urges ambition as Denmark moves to close CSAM detection gap
    url: https://www.iwf.org.uk/news-media/statements/iwf-welcomes-danish-presidency-efforts-to-prevent-legal-gap-in-csam-detection-but-calls-for-greater-ambition-as-negotiations-move-forward/
    publisher: IWF
    date: 2025-11-11
  - title: Eurochild reacts to the Council’s position on the Regulation to Prevent and Combat Child Sexual Abuse
    url: https://eurochild.org/news/eurochild-reacts-to-the-councils-position-on-the-regulation-to-prevent-and-combat-child-sexual-abuse/
    publisher: Eurochild
    date: 2025-12-08
  - title: "Bugs in our Pockets: The Risks of Client-Side Scanning"
    url: https://arxiv.org/abs/2110.07450
    publisher: arXiv
    date: 2021-10-14
watch:
  - date: 2026-12-10
    note: 12 月 8 日的三方協商是否結束，自願掃描的範圍是否含未知素材與誘騙，偵測是否限於特定對象並經法官核准，加密內容的排除是否寫進條文
regions:
  - EU
related:
  - title: 端對端加密的保護範圍
    url: https://anoni.net/docs/basics/e2ee/
  - title: 匿名通訊工具比較
    url: https://anoni.net/docs/tools/messaging-comparison/
authors:
  - anoni-net
---

提到 Chat Control，不少人想到的是政府要求通訊軟體掃描端對端加密的訊息。Chat Control 是歐盟《預防與打擊兒少性侵害規則》（CSA Regulation）的通稱。執委會 2022 年的原始提案包含掃描加密內容，但依 2026 年的報導與外流的協商紀錄，加密內容已暫時排出範圍。到 11 月底，業者自願掃描的權限要多大、偵測要不要限定對象並經法官核准，都還沒談定。

業者現在就可以自願掃描沒有端對端加密的內容，也就是自行決定在自家服務上比對兒少性侵害素材，不必等主管機關下令。法律依據是 7 月通過的臨時規範 Regulation (EU) 2026/1881，效期到 2028 年 4 月 3 日，讓永久的規則談定之前這種掃描仍有依據。eucrim 與 netzpolitik 對條文的整理都寫明，這份臨時規範明文不適用於端對端加密的通訊。這場協商要決定永久規則裡這項權限能否擴大到新的素材與誘騙。

對使用 Signal 這類加密通訊軟體的人來說，訊息在 11 月底暫時不在協商的掃描範圍裡。netzpolitik 6 月整理外流的內部文件，寫執委會、理事會與議會在三方協商（三個機構把各自的版本談成一份條文的程序）中「暫時同意」排除加密內容，最終條文出來之前仍可能變動。理事會 7 月的文件也記錄，議會把保護端對端加密的通訊列為討論偵測的條件。

:::figure 歐盟訊息掃描協商的暫定範圍（2026/11）
到 2026 年 11 月底，端對端加密的對話暫時排除在協商的掃描範圍外。沒有端對端加密的對話，業者現在就可以自願掃描。
- `excluded` 暫不掃描
- `voluntary` 業者可自願掃描
- `you` 你
- `encrypted` 端對端加密對話
- `plain` 沒有端對端加密
- `scan` 掃描
:::

範圍的三種主張記錄在德國駐歐盟常駐代表處 11 月 18 日的外交電報，這份內部報告由法國付費媒體 Contexte 先報導，netzpolitik.org 之後公開全文。電報列出至少 9 國主張「完整範圍」，業者可以自願搜尋已知素材（已經確認、可以比對的影像）與新的素材（資料庫裡還沒有的影像），也能偵測誘騙（grooming，成年人在網路上接近兒童、意圖性侵的對話）。另有幾國支持已知與新的素材，也有幾國主張只限已知素材。

議會主張搜尋要針對特定使用者、事先經過核准並只限已知素材，這是電報裡主席國的轉述，netzpolitik 寫的是法官核准。偵測命令是主管機關要求特定服務進行偵測，跟業者自行決定的自願掃描不同。議會 2023 年的立場要求這類命令由司法機關核准、有期限，並且是最後手段。理事會 7 月的紀錄也寫，議會在針對特定對象並有必要保障的前提下，可以接受偵測命令與自願搜尋並存。

## 導讀觀點 {#perspective}

加密內容排出之後，依 netzpolitik 的整理，用戶端掃描（直接在裝置上比對加密前或解密後的內容）應該也不在規則裡。2021 年一群密碼學與資安研究者的論文結論是，用戶端掃描實際上是分散在每台裝置上的大量攔截。兒少保護團體 IWF 在 2025 年 11 月寫，比對已知影像的技術有效、已在使用，而且保護隱私。

電報記錄了主張完整範圍的成員國與執委會舉的理由，西班牙代表提到西班牙的民間組織在 TikTok 上找到超過 1,000 支兒少性侵害影片。執委會代表則說因為法律不確定，目前不是所有業者都在全歐盟大規模搜尋。法國代表把放棄掃描加密內容當成成員國對議會的讓步，法國與匈牙利也把誘騙列為紅線。Eurochild 在 2025 年 12 月引述的兒少倡議聯盟聲明，同樣主張讓包含誘騙在內的各種兒少性侵害都有自願偵測的永久法律依據。

綠黨團負責協商的議員認為，允許大規模監控的條文難以通過法院審查。德國公民團體 Digitale Gesellschaft 的代表引用執委會對自願掃描的評估，指它沒有明確回答大規模掃描是否合乎比例。

輪值主席國愛爾蘭打算在「更高」的政治層級繼續協商、讓歐洲議會各黨團的主席加入談話，電報裡主席國的理由是影子報告人（各黨團負責這份法案協商的議員）立場「強硬」。netzpolitik 的報導寫，主席國看來在考慮繞過議會的談判代表。同一篇報導也轉述 Contexte 的消息，愛爾蘭主席國否認已經和黨團領袖接觸。

使用端對端加密通訊軟體的讀者目前不必調整設定。從臨時規範的排除條款來看，業者自願掃描的對象是沒有端對端加密的內容，在意的人可以確認常用的對話是否預設端對端加密。電報裡主席國轉述，議會計畫最晚在預定 12 月 8 日的三方協商結束談判，主席國會先在 12 月 2 日的常駐代表委員會（Coreper，各成員國駐歐盟大使的會議）徵求授權。沒有談定的話，臨時規範仍適用到 2028 年 4 月 3 日。

比較各方的方案時，隱私方面可以問掃描是否只針對有具體嫌疑的人、由法官還是其他機關核准，以及加密內容的排除會不會寫進最終條文。兒少保護方面可以問只比對已知素材能找到多少案件、擴大到新素材與誘騙之後能多找到多少，以及業者因法律不確定而沒有全面搜尋的情況能否改善。
