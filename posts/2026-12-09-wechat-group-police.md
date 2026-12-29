---
title: 海外 WeChat 群組成員遭中國警方聯繫事件與研究員的監控推測
description: 在中國以外使用 WeChat 的人，群組裡只要有一位成員用中國大陸號碼註冊，整個群組的對話就可能被中國當局監控。Citizen Lab 的研究員接受《衛報》訪問時提出這項推測，起因是一個海外群組有成員被中國警方聯繫。Citizen Lab 過去的實驗證實 +86 帳號收發的訊息會被過濾關鍵字，海外帳號之間傳送的檔案也會被分析、用來擴充審查，這些研究沒有證明資料被交給警方。
date: 2026-12-09T00:05:00+08:00
slug: wechat-group-police
categories: [surveillance]
regions: [AU, CN]
sources:
  - title: Chinese Police Contacted Members of WeChat Group Discussing Melbourne Vigil
    url: https://citizenlab.ca/chinese-police-contacted-members-of-wechat-group-discussing-melbourne-vigil/
    publisher: Citizen Lab
    date: 2026-12-02
  - title: "One App, Two Systems: How WeChat uses one censorship policy in China and another internationally"
    url: https://citizenlab.ca/2016/11/wechat-china-censorship-one-app-two-systems/
    publisher: Citizen Lab
    date: 2016-11-30
  - title: "We Chat, They Watch: How International Users Unwittingly Build up WeChat’s Chinese Censorship Apparatus"
    url: https://citizenlab.ca/2020/05/we-chat-they-watch/
    publisher: Citizen Lab
    date: 2020-05-07
  - title: WECHAT PRIVACY POLICY
    url: https://www.wechat.com/en/privacy_policy.html
    publisher: WeChat
    date: 2026-08-06
  - title: Terms of Service & Privacy Policy
    url: https://signal.org/legal/
    publisher: Signal
  - title: SimpleX Privacy Policy
    url: https://simplex.chat/privacy/
    publisher: SimpleX Chat
  - title: Communicating With Others
    url: https://ssd.eff.org/module/communicating-others
    publisher: EFF Surveillance Self-Defense
authors:
  - anoni-net
related:
  - title: 端對端加密的保護範圍
    url: https://anoni.net/docs/basics/e2ee/
  - title: 匿名通訊工具比較
    url: https://anoni.net/docs/tools/messaging-comparison/
---

在中國以外使用 WeChat 的人，群組裡只要有一位成員用中國大陸號碼（國碼 +86）註冊，整個群組的對話就可能被中國當局監控。Citizen Lab 在 12 月 2 日發布的頁面整理了研究員接受《衛報》訪問時的這項推測，起因是一個討論悼念活動的海外 WeChat 群組有成員被中國警方聯繫。群組裡其他成員即使都是用中國大陸以外的手機號碼註冊的海外帳號，也在這項推測的範圍內。

研究員推測的經過是，WeChat 可能把這個群組通報給中國的某個政府單位，再由該單位查出成員的資料、指示地方的公安機關聯繫他們。

WeChat 的隱私政策寫明，海外帳號的資料存放在新加坡與馬來西亞的伺服器，香港與澳門使用者的資料存放在香港。海外帳號與 +86 帳號聊天時，資訊會分享給中國大陸版的微信並在中國大陸處理，範圍以兩邊互通所需為限。政策也寫到，WeChat 在法院或機關指示、或依法被強制時，可能把資料提供給具有管轄權的機關。

+86 帳號收發的訊息會在 WeChat 的伺服器上比對關鍵字，含封鎖關鍵字的訊息送不出去，使用者不會收到通知。這種過濾寫在 Citizen Lab 那一頁引用的一份報告裡，帳號之後改綁國際號碼仍然會被過濾。同一份報告的測試發現，群組對話擋下的關鍵字比一對一的對話多。

群組裡全是海外帳號時，傳送的文件與圖片仍會被分析。Citizen Lab 在另一份報告的實驗裡，先在只有海外帳號的群組傳送從沒出現過的敏感文件。之後把同一份文件傳給 +86 帳號，文件當場被擋下，沒先在海外帳號之間傳過的文件則不會被即時擋下。報告的結論是先前那次傳送時文件已被分析並列進用來攔截 +86 帳號的審查清單，海外帳號之間的傳送本身則沒有被攔截。

:::figure 海外帳號傳送的文件與 WeChat 審查清單
依 Citizen Lab 實驗的結論，海外帳號之間傳送的敏感文件沒有被攔截，但在過程中已被分析並列進審查清單。同一份文件之後傳給 +86 帳號時當場被擋下。
- `between` 海外帳號之間
- `you` 你
- `server` WeChat
- `member` 對方
- `analysed` 文件被分析
- `list` 審查清單
- `blocked` 之後傳送被擋下
- `mainland` +86 帳號
:::

## 導讀觀點 {#perspective}

從兩份報告的範圍來看，研究員的推測裡有實驗依據的部分是 +86 帳號收發的訊息會在伺服器端比對關鍵字，以及海外帳號之間傳送的檔案會被分析。另一份報告的實驗只測了檔案，沒有測海外帳號之間的文字訊息。兩份報告也都沒有證明資料被交給執法機關，從群組被通報到公安機關聯繫成員的那一段不在報告的範圍內。

海外帳號之間傳送的檔案會被列進用來攔截 +86 帳號的審查清單，從這一點推想，海外帳號的檔案在經過 WeChat 的伺服器時沒有受到端對端加密的保護。端對端加密只在收發雙方的裝置上加密與解密，負責轉送的伺服器上只有加密過的資料，營運者無法讀取內容。

Signal 與 SimpleX 都是採用端對端加密的通訊 App，兩者的隱私政策都寫明營運者無法讀取訊息內容。註冊 Signal 帳號需要手機號碼，SimpleX 傳送訊息時則不使用電話號碼、電子郵件或使用者名稱這類識別資料。

EFF 的數位安全指南 Surveillance Self-Defense 寫到，端對端加密只保護內容，跟誰聯絡、在什麼時候聯絡這類中繼資料（metadata）不在保護範圍內。群組的對話會完整出現在每位成員的裝置上，任何一位成員都能截圖或轉傳。成員的手機或帳號被他人取得時，對話也會跟著外流。

需要在群組裡討論可能被中國當局視為敏感話題的人，可以跟成員商量改用端對端加密的通訊軟體，門檻是每位成員都要安裝同一個 App。換了軟體之後，營運者無法讀取訊息內容，中繼資料與成員端的外流則是換軟體也無法避免的風險。
