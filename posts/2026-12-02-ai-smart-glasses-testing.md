---
title: 荷蘭個資機關對六款 AI 攝影眼鏡的測試與德國的訴訟
description: 荷蘭個人資料保護局（AP）9 到 10 月測試六款在荷蘭市面上販售的 AI 攝影眼鏡，多數的錄影燈不夠醒目、遮住後仍繼續錄影，AI 功能把資料送到外部伺服器處理。AP 建議消費者暫時不要購買一般用途的款式，沒有公布受測的品牌。德國消費者團體 11 月對 Ray-Ban 提起訴訟、對 Meta 啟動程序。
meta_description: 荷蘭個人資料保護局測試六款 AI 攝影眼鏡，多數的錄影燈不夠醒目、遮住後仍繼續錄影，建議消費者暫時不要購買。
date: 2026-12-02T00:05:00+08:00
slug: ai-smart-glasses-testing
categories: [surveillance]
regions:
  - NL
  - DE
sources:
  - title: "AP raadt aankoop AI-camerabrillen af: ernstige risico's voor gebruikers en omstanders"
    url: https://www.autoriteitpersoonsgegevens.nl/actueel/ap-raadt-aankoop-ai-camerabrillen-af-ernstige-risicos-voor-gebruikers-en-omstanders
    publisher: Autoriteit Persoonsgegevens
    date: 2026-11-19
  - title: "RAN special: AI-camerabrillen onder de loep"
    url: https://www.autoriteitpersoonsgegevens.nl/system/files?file=2026-11/RAN%20special%20AI-camerabrillen%20onder%20de%20loep.pdf
    publisher: Autoriteit Persoonsgegevens
    date: 2026-11-18
  - title: AP waarschuwt gebruikers camerabrillen dat filmen van anderen vrijwel altijd verboden is
    url: https://www.autoriteitpersoonsgegevens.nl/actueel/ap-waarschuwt-gebruikers-camerabrillen-dat-filmen-van-anderen-vrijwel-altijd-verboden-is
    publisher: Autoriteit Persoonsgegevens
    date: 2026-09-22
  - title: "Smart Glasses: Verbraucherzentrale verklagt Meta und Ray-Ban"
    url: https://www.vzbv.de/pressemitteilungen/smart-glasses-verbraucherzentrale-verklagt-meta-und-ray-ban
    publisher: Verbraucherzentrale Bundesverband
    date: 2026-11-24
  - title: "Stellungnahme des Bundesrates: Entwurf eines Gesetzes zur Stärkung des zivilrechtlichen und strafrechtlichen Schutzes vor digitaler Gewalt"
    url: https://dserver.bundestag.de/brd/2026/0590-26B.pdf
    publisher: Bundesrat
    date: 2026-11-20
  - title: "Gesetz gegen digitale Gewalt: Bundesrat will strengere Regeln für Smart Glasses"
    url: https://netzpolitik.org/2026/gesetz-gegen-digitale-gewalt-bundesrat-will-strengere-regeln-fuer-smart-glasses/
    publisher: netzpolitik.org
    date: 2026-11-23
  - title: Meta will disable the camera on AI smart glasses if you tamper or cover the indicator light
    url: https://www.digitaltrends.com/wearables/meta-will-disable-the-camera-on-ai-smart-glasses-if-you-tamper-or-cover-the-indicator-light
    publisher: Digital Trends
    date: 2026-07-08
  - title: yjeanrenaud/yj_nearbyglasses
    url: https://github.com/yjeanrenaud/yj_nearbyglasses
    publisher: GitHub
  - title: 中華民國刑法
    url: https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=C0000001&flno=315-1
    publisher: 全國法規資料庫
  - title: 個人資料保護法
    url: https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=I0050021&flno=51
    publisher: 全國法規資料庫
watch:
  - date: 2027-01-15
    note: vzbv 對 Meta 是否正式起訴、對 Ray-Ban 的訴訟進度，以及聯邦政府強化數位暴力防護的法律草案是否納入參議院對智慧眼鏡的意見
authors:
  - anoni-net
---

荷蘭個人資料保護局（Autoriteit Persoonsgegevens，AP）11 月 19 日建議消費者，現在不要購買一般用途的 AI 攝影眼鏡。AP 在 9 月與 10 月測試了六款在荷蘭市面上販售的眼鏡，AP 的結論是被拍的旁人與配戴者都面對嚴重的風險。AP 沒有公布品牌與型號，讀者無法得知身邊的眼鏡是否在受測之列。

被拍的旁人很難看出眼鏡正在錄影，依 AP 的報告，六款裡只有一款的錄影燈在一段距離外、日常光線下夠醒目。其他多半是白燈，有些亮度太低或不會閃爍。燈用貼紙就能遮住，除了一款以外，遮住之後都繼續錄影。AP 的新聞稿寫到，依廠商的說法，燈被遮住時應該無法錄影。

配戴者的資料送到哪裡，使用者不容易知道。AP 測的 AI 功能都透過外部的伺服器處理資料，多半在歐盟以外，使用者不知道是哪些 AI 模型處理、資料最後到了哪些公司。這些公司可能拿資料訓練新的模型，其中一款的流量送往中國的伺服器，App 的隱私聲明寫的卻是新加坡。

:::figure AI 攝影眼鏡遮燈後的錄影與資料去向
受測的六款眼鏡裡，五款在錄影燈被遮住之後仍繼續錄影，被拍的旁人不容易察覺。AI 功能的資料送到外部的伺服器處理。
- `recording` 遮住錄影燈仍在錄
- `feature` AI 功能
- `you` 被拍的你
- `glasses` 別人的眼鏡
- `server` 外部伺服器
:::

AP 在多款眼鏡發現嚴重的漏洞，附近的人不需要使用者的帳號密碼就能連上眼鏡並取得控制。連上的人可能藉此拍照錄影，或取走還沒匯入手機的照片與影片。測試期間也有一款在使用者沒有察覺時錄了一段，配戴者不一定知道眼鏡什麼時候在錄。

德國消費者中心聯邦總會（vzbv）11 月 24 日宣布，已向柏林高等法院對 Ray-Ban（Luxottica）提起不作為之訴（要求停止特定行為的訴訟）。vzbv 主張 Ray-Ban 的網路商店在成交前沒有向消費者說明，配戴眼鏡蒐集旁人的資料時，消費者自己可能就是須負法律責任的一方。對 Meta 的程序已經啟動，vzbv 主張 Meta 的廣告誤導，閃爍的小白燈也不足以讓公共空間裡的人知道自己的資料被蒐集。兩家在收到警告函之後，都沒有簽署不作為聲明。

德國的《電信與數位服務資料保護法》禁止特別適合暗中錄影的設備，判斷看的是設備的設計。依 netzpolitik.org 的報導，負責市場監督的聯邦網路署認為有燈號提示的眼鏡不符合禁止的要件。聯邦參議院（各邦政府的代表組成）對聯邦政府強化數位暴力防護的法律草案提出意見，請求擴大到技術上能暗中錄影的設備，同時保留身心障礙者把眼鏡當輔助工具的用途。這份意見是對政府草案的請求，本身不是法律，要在之後的立法程序才決定是否採納。

## 導讀觀點 {#perspective}

錄影燈遮住之後要不要停止錄影，取決於廠商有沒有讓眼鏡偵測燈被擋住，AP 的報告寫到這在技術上可行。依 Digital Trends 引述 Meta 7 月的公告，Meta 要讓旗下的智慧眼鏡在偵測到燈被實體竄改或破壞時停用相機。Digital Trends 也寫到，Meta 會移除平台上販售改裝服務的廣告與帳號。

AP 在 9 月的說明也寫到，光有一顆燈不足以讓旁人知道個人資料正被處理。vzbv 則要求聯邦政府在歐盟《一般資料保護規則》（GDPR）的改革中推動，讓製造商提供蒐集最少資料的預設與清楚可辨的錄影功能，不把資料保護的責任推給消費者。

被拍的旁人可以用的工具之一是原始碼公開、採 AGPL-3.0 授權的 Nearby Glasses，Android 與 iPhone 都有，iPhone 版無法在背景持續掃描。依專案的說明，App 掃描藍牙廣播裡的廠商識別碼（藍牙標準組織分配給各廠商的編號）與裝置名稱，比對 Meta、Luxottica、Snap 等廠商。名單以外的品牌不會被偵測，同一廠商的 VR 頭戴裝置則可能被誤判。這類 App 只能顯示附近有眼鏡，無法判斷對方是否正在錄影，本站 9 月介紹的 [ZuckOff](https://anoni.net/news/2026/09/zuckoff-smart-glasses-detector/) 也有同樣的限制。

依 AP 9 月對 GDPR 的說明，在歐盟配戴的人拍攝他人幾乎都被禁止。只有嚴格限於個人或家庭用途時可能例外，影像一旦公開或廣泛分享就不再適用。

台灣不在 GDPR 的範圍內，到 11 月 30 日，被智慧眼鏡拍到時適用的仍是既有的刑法與個資法。依《個人資料保護法》第 51 條，單純的個人或家庭活動與在公開場所拍到、沒有跟其他個資結合的影像都不適用個資法。影像若跟其他個資結合，例如用 AI 辨識出是誰，依本站對條文文字的理解就不在排除之列。《刑法》第 315 條之 1 處罰無故竊錄他人非公開的活動、言論、談話等，是否構成犯罪要看拍到的內容是否非公開、拍攝是否無故（條文的討論見本站[歐洲資料保護委員會（EDPB）聲明](https://anoni.net/news/2026/10/edpb-smart-glasses/)那篇）。

聯邦參議院的意見是把判準從旁人能否察覺錄影，改成技術上能不能暗中錄影。之後可以留意 vzbv 是否正式對 Meta 起訴，以及德國的草案是否採納參議院的意見。
