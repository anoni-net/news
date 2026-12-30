---
title: Character.AI 出售核准後的使用者對話
description: 美國的破產法院核准出售聊天機器人平台 Character.AI，成年使用者的舊對話可以移轉給買家，不必另外取得本人同意。買家要隔離存放，本人選擇保留之後，對話才能在平台上使用。交易完成前要求刪除的資料不會移轉，完成之後仍可要求刪除。
date: 2027-01-05T00:00:00+08:00
slug: character-ai-sale-order
categories: [tracking]
regions: [US]
follows:
  - 2026-11-05-character-ai-chats-sale
sources:
  - title: "Order (A) Approving Sale of Certain of the Debtor’s Property Free and Clear of All Claims, Liens, Rights, Interests, and Encumbrances（Docket No. 405）"
    url: https://www.doj.state.or.us/wp-content/uploads/2026/12/Character-AI_Sale_Order_with_Exhibits_A-C_12-22-26.pdf
    publisher: United States Bankruptcy Court for the District of Delaware
    date: 2026-12-22
  - title: Character.ai Receives Court Approval for Sales to Smirks and Pangs and Disney
    url: https://blog.character.ai/character-ai-receives-court-approval-for-sales-to-smirks-and-pangs-and-disney/
    publisher: Character.AI
    date: 2026-12-17
  - title: Character.ai Announces Successful Completion of Section 363 Sales Auction
    url: https://blog.character.ai/character-ai-announces-successful-completion-of-section-363-sales-auction/
    publisher: Character.AI
    date: 2026-12-02
  - title: "Judge clears Character.AI's $24.7m sale, with 51 chaperones for the chats"
    url: https://ppc.land/judge-clears-character-ais-24-7m-sale-with-51-chaperones-for-the-chats/
    publisher: PPC Land
    date: 2026-12-23
  - title: "Ask first, sell later: Character.ai ombudsman wants opt-in for chats"
    url: https://ppc.land/ask-first-sell-later-character-ai-ombudsman-wants-opt-in-for-chats/
    publisher: PPC Land
    date: 2026-12-12
  - title: What is SillyTavern?
    url: https://docs.sillytavern.app/
    publisher: SillyTavern
  - title: SillyTavern/SillyTavern
    url: https://github.com/SillyTavern/SillyTavern
    publisher: GitHub
related:
  - title: 用 AI 工作時怎麼避免資料外洩
    url: https://anoni.net/docs/tools/ai-privacy/
watch:
  - date: 2027-01-12
    note: 交易是否完成、完成的日期，給使用者的通知（Platform Transfer Notice）是否寄出與公告，以及使用者如何選擇保留舊對話
  - date: 2027-02-19
    note: 過渡期原訂 2 月 18 日結束，是否延長，被標記或沒有通過年齡詢問的帳號如何處理，買家的年齡確認是否上線
authors:
  - anoni-net
---

美國德拉瓦州的破產法院在 2026 年 12 月 22 日發出命令，核准出售聊天機器人平台 Character.AI。成年使用者的舊對話可以移轉給買家，不必另外取得本人同意。不過買家要等本人選擇保留之後，才能讓舊對話在平台上使用。在這個平台留有帳號的人，住在美國以外也可能受影響。

買家是 Smirks and Pangs，預計沿用 Character.AI 的名稱繼續經營。平台的營運公司 2026 年 10 月聲請破產，先前預計在 2026 年 12 月 31 日前後完成交易。到 2026 年 12 月 30 日，我們還沒有看到完成的公告。完成前要求刪除的資料不會移轉，完成後仍可要求買家刪除個資與對話（法律另有規定的除外），也可以下載完整的文字對話。

對話移轉之後，買家要把成年使用者的對話內容隔離存放，除了法律要求之外不得存取或使用。買家要告訴使用者，舊對話可能含有敏感資料。使用者拒絕保留，或在交易完成後 36 個月內沒有做出選擇，對話都要永久刪除。帳號與個人檔案等其他資料，買家可以依公司既有的隱私權政策使用，不必另外取得同意（一年多沒有使用的帳號另有隔離規定，見下表）。

:::figure 成年使用者舊對話移轉後的處理
買家要隔離存放成年使用者的舊對話，除了法律要求之外不得使用。由本人決定是否保留，保留之後對話才能在平台上使用。不保留，或在交易完成後 36 個月內沒有選擇，對話要永久刪除。
- `store` 買家保管舊對話
- `locked` 選擇前不得使用
- `you` 由你決定
- `keep` 保留
- `use` 可以使用
- `refuse` 不保留
- `silent` 或 36 個月未選
- `delete` 永久刪除
:::

帳號能不能移轉，要看使用者的年齡與最後使用的時間。下表的年齡確認除了使用者自行填寫的年齡，也要用第三方驗證或作業系統的年齡訊號等方式查核。過渡期是交易完成後，公司協助買家接手平台的期間。有一類對話不論帳號屬於哪一種都不移轉，也就是跟自稱醫師、心理師、律師或理財顧問等專業人士的角色談過的內容。

| 帳號的情況 | 命令附件的處理方式 |
|---|---|
| 公司已知未滿 18 歲 | 不移轉 |
| 被系統標記可能未成年，或從未經過詢問年齡的畫面 | 過渡期內通過年齡確認，才會移轉 |
| 自行申報已滿 18 歲，公司沒有相反的跡象 | 可以移轉 |
| 自行申報已滿 18 歲，但 2025 年 11 月 25 日以後沒有使用 | 可以移轉但要隔離，交易完成後 36 個月內沒通過年齡確認，就刪除全部個資 |
| 不論屬於哪一類，2023 年 1 月 1 日以後都沒有使用 | 不移轉 |
| 交易完成前已刪除，或已要求刪除資料 | 不移轉 |

公司要盡快寄電子郵件給使用者，並在網站張貼同樣的通知，附上刪除的說明與連結。

各州在 2026 年 11 月提出過更嚴格的要求，依 PPC Land 的報導，42 州與華盛頓特區當時要求法院不要讓對話隨平台出售。法院在破產案裡也聽取消費者隱私監察人的意見，監察人的職責是就使用者的隱私向法院提出建議。依同一家媒體的報導，監察人建議先取得成年使用者的主動同意，再移轉他們的帳號與對話。

命令採用的順序是資料先移轉，使用者再決定要不要保留對話。條件由買家、公司與各州檢察長的辦公室自願（voluntary）談定，法院再列為核准出售的條件，對買家與之後的承接者都有約束力。可以執行這些條件的是命令列名的美國 50 州與華盛頓特區，比 11 月提出要求的州更多。個人並未因此另外取得提告的權利。

## 導讀觀點 {#perspective}

公司在公告裡強調，這筆交易不是把使用者資料賣給專門收購資料的公司。理由是買家要繼續經營平台，資料跟著移轉，現有使用者才能繼續使用帳號、角色與對話紀錄。法院也認定交易必須盡快完成，才能讓破產公司的財產保有最大價值。

對仍在使用平台的人，帳號與對話要跟著移轉才能繼續使用，我們認為這個理由可以成立。但一年多沒有使用的帳號也可以移轉，資料雖然要隔離，仍會交由另一家公司保管。通知會寄到帳號留下的電子郵件，也會張貼在網站上，早已不用這個平台的人可能兩處都沒看到。我們認為這些帳號應該先取得本人同意，再移轉給買家。

法院認定這次出售符合公司既有的隱私權政策，也不違反其他適用的法律。隱私權政策裡有一條寫給美國使用者，說明公司出售資產時如何處理資料。依 PPC Land 的引述，監察人認為這一條含糊又不足，條文寫著公司「may disclose certain information」（可能揭露某些資訊）。我們認為只讀這句話，使用者無法判斷對話是否包含在內、之後能不能拒絕。

對話紀錄在公司破產時成了可以出售的資產，隔離存放、由本人選擇保留與 36 個月的刪除期限，都是在破產、各州出面要求之後才談定的。我們認為刪除與同意的規則應該在收集資料時就訂好，寫明對話保存多久、公司出售時會不會移轉、要不要先取得本人同意。規則先訂好，使用者開始聊天前就能判斷，法院與買家也不必在趕著完成交易時才處理。

對話沒有交給公司保存，就不會在公司破產時跟著出售，在自己的電腦上執行模型是其中一種做法。開源的 SillyTavern 是安裝在電腦上的角色對話介面，採 AGPL-3.0 授權，可以連接在本機執行的模型（本站寫過[推論服務商的資料事件](https://anoni.net/news/2026/12/inference-provider-data-incidents/){target="_blank"}，也提到這種做法）。它本身不含模型，要在本機執行模型，需要顯示記憶體較大的電腦。如果連到雲端的模型，對話仍會送出去，由另一家公司處理。
