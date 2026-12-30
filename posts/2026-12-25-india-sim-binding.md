---
title: 印度通訊 App 的 SIM 卡綁定要求
description: 印度電信部要求 WhatsApp、Telegram、Signal 等使用印度門號註冊的主要通訊 App，從 2027 年 1 月 1 日起確認註冊門號的 SIM 卡在手機裡。既有帳號由 App 檢查，無法完成綁定的可能分階段受到限制，最後被登出。照這個範圍推論，用其他地方門號註冊的帳號不受影響。
date: 2026-12-25T00:00:00+08:00
slug: india-sim-binding
categories: [mobile]
regions:
  - IN
sources:
  - title: SIM binding directions to messaging app providers effective from 1.1.2027
    url: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2348812
    publisher: Press Information Bureau
    date: 2026-12-12
  - title: DOT's directions for SIM binding for prevention of misuse of telecommunication identifiers for ensuring telecom cyber security
    url: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2197146
    publisher: Press Information Bureau
    date: 2025-12-01
  - title: sim-binding-walk-back-direction.txt
    url: https://www.medianama.com/wp-content/uploads/2026/12/sim-binding-walk-back-direction.txt
    publisher: MediaNama
  - title: SIM binding starts on 1 January 2027. DoT has not published the directions that require it.
    url: https://internetfreedom.in/sim-binding-starts-on-1-january-2027-dot-has-not-published-the-directions-that-require-it/
    publisher: Internet Freedom Foundation
    date: 2026-12-16
  - title: Exclusive-India backs down from SIM-binding rule for WhatsApp and others after industry pushback
    url: https://www.thestar.com.my/tech/tech-news/2026/12/10/india-drops-plan-mandating-whatsapp-other-apps-to-link-sim-card-or-app-will-stop-working
    publisher: Reuters（The Star 轉載）
    date: 2026-12-10
  - title: WhatsApp's biggest market is becoming its toughest test
    url: https://techcrunch.com/2025/12/14/whatsapps-biggest-market-is-becoming-its-toughest-test
    publisher: TechCrunch
    date: 2025-12-14
  - title: SubscriptionManager
    url: https://developer.android.com/reference/android/telephony/SubscriptionManager
    publisher: Android Developers
  - title: Frequently Asked Questions
    url: https://getsession.org/faq
    publisher: Session
  - title: simplex-chat/simplex-chat
    url: https://github.com/simplex-chat/simplex-chat
    publisher: GitHub
  - title: 行動寬頻業務管理規則
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=K0060091
    publisher: 全國法規資料庫
  - title: Real-name Registration Programme for Subscriber Identification Module (SIM) Cards
    url: https://www.ofca.gov.hk/en/consumer_focus/guide/hot_topics/sim_registration/index.html
    publisher: 通訊事務管理局辦公室
watch:
  - date: 2027-01-05
    note: 1 月 1 日生效後各通訊 App 的檢查方式與限制的功能，電信部是否公布指令全文、延期或補充說明出國與多裝置的情形
authors:
  - anoni-net
---

用門號註冊通訊 App 時，通常只在開設帳號時收一次簡訊驗證碼，之後換掉 SIM 卡也能繼續使用。印度電信部要求 App 改為持續確認註冊門號的 SIM 卡在手機裡，從 2027 年 1 月 1 日起生效。要求的對象是 WhatsApp、Telegram、Signal 等使用印度門號註冊的主要通訊 App。照這個範圍推論，用台灣、香港等其他地方門號註冊的帳號不受影響。

從 1 月 1 日起，新帳號要完成 SIM 卡綁定才能建立，12 月 31 日以前已有的帳號則由 App 自動檢查。要求出自電信部 2025 年 11 月的指令，期限曾經延後。路透 12 月 10 日報導印度在業者反對後退讓，放寬的是既有帳號的處理方式，綁定的要求沒有取消。

既有帳號會逐步處理，手機是雙卡、沒有插 SIM 卡或插著別張 SIM 卡時，使用者可能會在 App 裡收到通知。經過協助仍無法綁定的帳號，業者可以分階段限制使用，給過充分機會後再登出。被登出的使用者符合綁定條件後，可以重新登入。

:::figure 2027 年起印度門號帳號的 SIM 卡檢查
要求的對象是通訊 App 上用印度門號註冊的帳號，其他地方的門號不在範圍內。註冊門號的 SIM 卡在手機裡就能繼續使用，經過協助仍無法綁定的帳號可能分階段受到限制，最後被登出。
- `you` 你
- `other` 其他地方的門號
- `exempt` 不在範圍
- `indian` 印度門號
- `check` SIM 卡在手機裡
- `continue` 繼續使用
- `unbound` 仍無法綁定
- `limited` 限制、登出
:::

換手機時，從檢查的條件來看，註冊門號的 SIM 卡要跟著移到新手機。出國時 SIM 卡留在手機裡漫遊，依 2025 年的新聞稿不受影響。換上當地 SIM 卡的人可能會收到通知，因為手機裡已經不是註冊的那張卡。到 12 月 22 日，電信部沒有另外說明這種情形如何處理。

電腦上的網頁版連結到有 SIM 卡的手機後，可以繼續使用，電腦不必有 SIM 卡。先前報導過的網頁版每 6 小時登出一次，依印度的數位權利組織 Internet Freedom Foundation（IFF）轉述，政府 2026 年 4 月答覆國會時已改成依風險判斷。

還不確定的是，電信部 12 月 10 日給業者的函裡另外幾項做法是否適用。函裡要求至少每 24 小時檢查一次，在印度境外首次註冊、從有風險的地點登入時另外檢查，檢查出風險時網頁版要立即登出。檢查與通知都沒有結果時，業者可以在其他使用者的畫面上明顯標示與這類帳號的往來，提醒對方留意風險。

12 月 12 日的新聞稿沒有寫到這些做法，函的內容則依 MediaNama 張貼的轉錄（來自一名記者公開的副本）。IFF 的文章寫道，沒有人告知使用者與業者，新聞稿與函以哪一份為準。

## 導讀觀點 {#perspective}

Android 的 App 取得讀取手機狀態的權限後，可以向系統查詢手機裡有哪些啟用中的 SIM 卡。Android 的開發文件提醒，系統提供的門號不一定正確，用在安全相關的用途時要另外驗證。因此 App 要確認插著的就是註冊的那一張，可能還要靠簡訊或電信業者協助。已經有 App 採用簡訊，印度公司 Zoho 的 Arattai 要求使用者從資費方案仍有效的門號傳出一則簡訊，這是 IFF 的整理。

手機門號在許多地方要實名登記，台灣與香港的預付卡也一樣，帳號用門號註冊時就已經間接連到登記人。持續檢查又多確認一件事，登記在某人名下的 SIM 卡此刻在哪一支手機裡。IFF 擔心每天檢查會留下紀錄，已公布的文件沒有交代記錄什麼、保存多久、哪些機關可以取得。電信部 2025 年的新聞稿寫的目的，是讓每個使用中的帳號對應到經過身分核對的有效 SIM 卡，恢復門號的可追查性。

在防詐的效果上，電信部的理由是 SIM 卡移除、停用或帶出國後帳號仍能使用，讓人可以在境外用印度門號行騙。電信部列出的 2024 年網路詐騙損失超過 2,280 億盧比。印度的電信業者團體 COAI 支持這項要求。IFF 認同詐騙的問題確實存在，但認為用偽造證件申辦的 SIM 卡即使完成綁定，仍在詐騙者手上。

業者團體 Broadband India Forum（成員包含 WhatsApp 的母公司 Meta）認為，指令可能為一般使用者帶來不便與服務中斷，技術上是否可行也有疑問。TechCrunch 在 2025 年 12 月引述這份聲明時，指令還包含網頁版每 6 小時登出。IFF 認為最可能無法通過檢查的是旅客、共用手機的家庭，以及把門號放在另一支手機的人，也提到 WhatsApp 曾提議只綁定出現風險跡象的帳號。電信部 12 月的新聞稿則要求業者採取漸進、不干擾使用者的做法，並提供線上協助。

通訊軟體也可以不用門號識別使用者。Session 註冊時不需要門號或 email，帳號靠一組恢復密碼移到新裝置，這組密碼要由使用者自行保管。SimpleX 不替使用者指派識別碼，聯絡人與群組的資料只存在使用者的裝置上，伺服器沒有使用者的紀錄。少了門號，就無法用通訊錄的號碼找到對方，例如 SimpleX 要另外分享邀請連結或掃描 QR code。

照前面的範圍，用其他地方門號註冊的人不需要更改設定。用印度門號註冊的人，可以先確認那張 SIM 卡還在自己手上，而且插在使用 App 的手機裡。已經換用別張卡的人，1 月 1 日之後要留意 App 內的通知。完成綁定只是讓帳號能繼續使用，檢查留下的紀錄如何保存，仍要等電信部或業者說明。

生效之後可以看各個 App 如何檢查、限制哪些功能，以及電信部是否說明出國的情形。評估這項要求時，可以問用印度門號的詐騙是否減少、有多少一般使用者被登出，以及檢查的紀錄如何保存。
