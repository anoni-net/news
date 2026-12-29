---
title: 一批中國護照簽發憑證的弱 RSA 金鑰
description: 一名研究者發現，中國用來簽發護照的憑證裡有數十張的 RSA 金鑰很弱，可以輕易算出私鑰。這些金鑰屬於簽發機關，護照晶片裡的數位簽章仰賴它們，一把金鑰可能關係到很多本護照。依研究者 2026 年 12 月 28 日的文章，國際民航組織（ICAO）回覆受影響的憑證已列入撤銷清單，也請他考慮不要公開。2013 年發表的一篇論文也寫到，台灣的自然人憑證 IC 卡出現過共用質數的弱點。
date: 2027-01-04T00:00:00+08:00
slug: china-passport-weak-rsa-keys
categories: [encryption]
regions: [CN]
sources:
  - title: "Insecure RSA Keys in China's Passport-issuing certificates"
    url: https://blog.hboeck.de/archives/911-Insecure-RSA-Keys-in-Chinas-Passport-issuing-certificates.html
    publisher: blog.hboeck.de
    date: 2026-12-28
  - title: ePassport Basics
    url: https://www.icao.int/icao-pkd/epassport-basics
    publisher: ICAO
  - title: "Doc 9303, Machine Readable Travel Documents, Part 12: Public Key Infrastructure for MRTDs"
    url: https://www.icao.int/sites/default/files/publications/DocSeries/9303_p12_cons_en.pdf
    publisher: ICAO
  - title: Guidelines and Practices for Multi-Party Vulnerability Coordination and Disclosure
    url: https://www.first.org/global/sigs/vulnerability-coordination/multiparty/guidelines-v1.1
    publisher: FIRST
  - title: Vulnerability Disclosure Policy
    url: https://certcc.github.io/certcc_disclosure_policy/
    publisher: CERT/CC
  - title: "Factoring RSA keys from certified smart cards: Coppersmith in the wild"
    url: https://smartfacts.cr.yp.to/smartfacts-20130916.pdf
    publisher: SmartFacts
    date: 2013-09-16
  - title: badkeys
    url: https://badkeys.info/
    publisher: badkeys
  - title: "badkeys/badkeys: Tool to find common vulnerabilities in cryptographic public keys"
    url: https://github.com/badkeys/badkeys
    publisher: GitHub
watch:
  - date: 2027-02-04
    note: ICAO 或中國官方是否公開說明受影響的護照範圍、撤銷與換發的處理
authors:
  - anoni-net
---

一名研究者 2026 年 12 月 28 日在部落格公開，中國用來簽發護照的憑證裡有數十張的 RSA 金鑰很弱，可以輕易算出私鑰。這些金鑰屬於簽發機關，護照晶片裡的數位簽章仰賴它們，一把金鑰可能關係到很多本護照。哪些護照受影響、總共有多少本，研究者的文章沒有寫。

晶片護照存有持有人的資料，以及簽發機關用私鑰加上的數位簽章。查驗的系統先確認公鑰屬於簽發國，再用它核對簽章，藉此確認資料出自簽發機關、沒有被改過。公鑰可以公開，國際民航組織（ICAO）就在網頁上發布護照簽發憑證的清單。

這套做法的前提之一是外人無法從公鑰算出私鑰。私鑰一旦被別人算出來，只憑簽章就不能再證明資料出自簽發機關。研究者找到兩種讓這個前提失效的弱點，都跟 RSA 使用的質數有關。

RSA 的公鑰包含一個由兩個大質數相乘得到的數，安全仰賴外人很難把它分解回原本的兩個質數。有 20 張憑證的兩個質數太接近，用費馬分解法很快就能分解。另外 38 張跟別的金鑰共用了同一個質數，求兩個數的最大公因數就能找出來。

:::figure 兩把 RSA 金鑰共用質數的後果
每把 RSA 公鑰都由兩個質數相乘而來。兩把金鑰用到同一個質數時，求兩個數的最大公因數就能找出它，兩把的私鑰也都能算出來。
- `a` 公鑰甲
- `b` 公鑰乙
- `left` 質數
- `right` 質數
- `shared` 共用的質數
- `broken` 私鑰都會被算出
:::

研究者在 2026 年 10 月 24 日與 26 日通報 ICAO 與中國的網路安全應變單位 CNCERT。依他的轉述，ICAO 在 12 月 18 日回覆，受影響的憑證已經列入撤銷清單（簽發國公布的名單，上面的憑證不應該再信任）。ICAO 也請他考慮不要公開這件事，他拒絕了。這段經過只有研究者單方的說法，他沒有交代 ICAO 的理由，我們到 2026 年 12 月 29 日也沒有查到 ICAO 與 CNCERT 的公開說明。

撤銷清單要由查驗的系統核對才有作用，核對之後，簽章仰賴這些憑證的護照就不會通過電子查驗。護照本身不會因此失效，依 ICAO 的護照規範，查驗的一方可以改用非電子的防偽機制判斷真偽。

## 導讀觀點 {#perspective}

主張先不公開的一方，最主要的理由是先留時間處理。沒有證據顯示弱點已經公開或遭到利用時，資安事件應變組織 FIRST 在指引裡建議給廠商一段合理的保密期。從撤銷清單的作用推想，如果各地的查驗系統還沒核對新的清單，這時公開可能增加風險。

即使如此，我們仍然支持公開這類弱點，理由之一是從第一次通報到公開已經隔了約 65 天。依研究者的轉述，ICAO 也已經回覆憑證列入撤銷清單。美國的漏洞協調單位 CERT/CC 通常在通報 45 天後公開，不論廠商有沒有修補，遇到要更動標準這類困難的情況才會延後。

列入清單不等於各地都已經核對，公開確實仍有風險。但查驗的單位也要知道有這件事，才會去確認自己使用的清單是否為最新。如果弱點只有研究者與收到通報的機關知道，外界也無法追問金鑰為什麼會弱，或同一套設備產生的其他金鑰是否一起檢查。

同一套設備產生的其他金鑰也要檢查，台灣自然人憑證（在網路上證明身分與簽章的 IC 卡，跟國民身分證不同）就是一例。研究團隊分析了兩百多萬把公鑰，分解出 184 把金鑰，結果寫在 2013 年發表的論文裡。其中 103 把共用質數，另外 81 把沒有共用質數，要先分析前一批質數的規律才能破解。

論文的作者批評，主管機關起初只撤銷共用質數的憑證，也只替這些持卡人換卡。他們認為出現重複的質數，代表產生亂數的系統已經故障，應該撤銷同一代硬體產生的全部金鑰。研究團隊在 2013 年 6 月交出擴充的清單，主管機關確認之後才開始聯繫全台的戶政事務所，追查並更換同一批次的卡片。

檢查金鑰的工具是公開的，研究者自行開發的 badkeys 就是一套開源工具，用途是檢查公鑰是否有已知的弱點。依他的說明，兩個質數太接近的金鑰都能測出。共用質數則要工具已經收錄那個質數才能測出，或像台灣的研究那樣，把大量公鑰放在一起比對。只靠稽核也可能漏掉，[憑證機構 eMudhra 的弱私鑰](https://anoni.net/news/2026/10/emudhra-weak-ca-keys/)就經過兩次獨立稽核都沒有被發現，最後由外部研究者通報。

我們認為發證機關應該在憑證啟用之前先做這類檢查，也要把產生過的金鑰放在一起，比對是否共用質數。這名研究者不知道中國的金鑰出自哪一套軟體或產品，發證機關則知道自己用了什麼設備，發現弱金鑰時比較容易追查同一批憑證。護照的持有人無法選擇簽發端用哪一把金鑰，也無法自行更換，所以這項責任應該由發證機關承擔。
