---
title: 安全爆料管道的挑選與聯絡方式的比對
description: 新聞自由基金會（FPF）的數位安全講師回覆一間想設爆料管道的編輯台，列出挑選前要自問的 12 個問題。準備爆料的人能自行比對的是匿名投稿系統 SecureDrop 的位址與目錄紀錄是否相符，Signal 使用者名稱相符則不保證帳號仍在機構手上。
date: 2026-12-11T00:00:00+08:00
slug: secure-tipline
categories: [press]
sources:
  - title: "Ask a security trainer: Picking a secure tipline"
    url: https://freedom.press/digisec/blog/ask-a-security-trainer-picking-a-secure-tipline/
    publisher: Freedom of the Press Foundation
    date: 2026-11-30
  - title: Lessons from The Intercept’s Signal tipline username breach
    url: https://freedom.press/digisec/blog/lessons-from-the-intercepts-signal-tipline-username-breach/
    publisher: Freedom of the Press Foundation
    date: 2026-07-08
  - title: Security considerations for confidential tip pages
    url: https://freedom.press/digisec/blog/security-confidential-tip-pages/
    publisher: Freedom of the Press Foundation
    date: 2020-09-17
  - title: Directory
    url: https://securedrop.org/directory/
    publisher: SecureDrop
  - title: ProPublica
    url: https://securedrop.org/directory/propublica/
    publisher: SecureDrop
  - title: Hush Line
    url: https://hushline.app/
    publisher: Hush Line
related:
  - title: 什麼是 Tor
    url: https://anoni.net/docs/tools/what-is-tor/
  - title: 記者保護消息來源
    url: https://anoni.net/docs/scenarios/journalist/
authors:
  - anoni-net
---

想向媒體爆料的人手上只有機構公布的聯絡方式，收件的裝置放在哪裡、編輯台裡哪些人能讀取爆料，只有編輯台自己清楚。一間想設立安全爆料管道的編輯台寫信問如何挑選。新聞自由基金會（FPF）的數位安全講師在 11 月 30 日的專欄回覆，列出挑選前要先自問的 12 個問題，並寫明目前沒有簡單的答案。準備爆料的人能自行確認的，是機構公布的聯絡方式跟公開紀錄是否一致。

消息來源只要求內容保密時，端對端加密的聊天工具能讓服務業者也無法讀取訊息，許多編輯台用 Signal。消息來源連身分都要隱藏時，講師認為 SecureDrop 這類專門的投稿系統可能較適合，前提是有硬體預算與一定的技術能力。其他問題還包括收件的裝置放在哪裡、有多少人能讀到爆料，以及預算與收到法律請求的可能性。

爆料者這一側的風險出在聯絡方式本身，一家新聞網站列在爆料頁上的 Signal 使用者名稱落到別人手上，對方用它冒充那家網站。依 FPF 引述的 Drop Site News 報導，至少從 2 月起就有社群帳號以這個名稱徵求爆料。冒充期間，那家網站的爆料頁上仍列著同一個名稱。FPF 在 7 月整理這起事件時，也還不清楚帳號如何失守。

SecureDrop 的目錄裡，每個列入的機構各有一頁，記錄它那串 56 個字元、只能透過 Tor 連上的 onion 位址。機構自己爆料頁上的位址跟目錄的紀錄不符時，目錄裡該機構的頁面寫明不要聯絡這個 SecureDrop。

:::figure 送出爆料前的 SecureDrop 位址比對
準備爆料的人先比對機構爆料頁與 SecureDrop 目錄上的 onion 位址，兩處相符才送出，不相符就不要送出。
- `you` 你
- `compare` 比對 onion 位址
- `page` 爆料頁
- `directory` 目錄
- `same` 相符
- `different` 不相符
- `send` 可以送出
- `stop` 不要送出
:::

## 導讀觀點 {#perspective}

Signal 帳號 120 天沒有使用會被自動停用，使用者名稱隨之開放給別人註冊，這是 FPF 依 Signal 程式碼的推斷。帳號改名之後約一週，舊名稱同樣開放註冊。照這個機制，爆料者手上的名稱就算跟爆料頁上的一字不差，也不能確定帳號還在機構手上。onion 位址則由服務的公鑰算出，只有持有對應私鑰的人能架設同一個位址。

機構用 SecureDrop 收件、也列在目錄上時，準備爆料的人可以用 Tor Browser 打開機構的爆料頁與目錄裡該機構的頁面，比對那串 56 個字元的位址。位址不相符就不要送出。機構沒有列在目錄上，或只用 Signal 收件時，爆料者沒有這樣的公開紀錄可以對照。Signal 的長處在內容的保護，訊息端對端加密，使用者名稱也讓爆料者不必交出電話號碼。

開源的爆料平台 Hush Line 用的是另一種做法，官網到 12 月 7 日寫著營運方免費替機構與個人驗證帳號，讓爆料者知道訊息送到了正確的對象。

不論用哪種管道，FPF 都建議不要用工作的裝置、帳號、網路或雇主可能看見的管道聯絡。用 Tor 連上 SecureDrop 時，網路業者無法知道使用者在做什麼，但能知道使用者在使用 Tor。在 Tor 流量會引人注意的網路上，使用 Tor 本身就可能是問題。

設管道的編輯台可以先判斷消息來源需要的是內容保密，還是連身分都要隱藏，再對照預算與團隊的技術能力挑選工具。用 Signal 收件的，FPF 建議讓帳號保持活躍、盡量不改使用者名稱，並開啟註冊鎖定（Registration Lock）。開啟之後，別人即使取得門號，沒有帳號持有人自行設定的 PIN 也無法接手帳號。必須改名時，在爆料頁與社群帳號寫上新的聯絡方式。
