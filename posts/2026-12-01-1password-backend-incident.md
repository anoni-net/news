---
title: 1Password 後端系統的入侵事件與外流的帳號資料
description: 與使用 1Password 的人有關。1Password 11 月 25 日公告，攻擊者透過一名員工的 GitHub 帳號在後端服務植入惡意程式碼，取走一部分使用者的姓名、email 與帳號管理資料。公告寫保管庫的內容沒有被存取、使用者不必更改設定，到 11 月 30 日調查還沒結束，帳號被盜的經過與受影響的人數都還沒公布。
date: 2026-12-01T00:00:00+08:00
slug: 1password-backend-incident
categories:
  - security
related:
  - title: 網路釣魚的辨識與防範
    url: https://anoni.net/docs/tools/phishing/
  - title: 密碼管理器入門
    url: https://anoni.net/docs/tools/password-manager/
watch:
  - date: 2026-12-26
    note: 1Password 是否公布根本原因分析（RCA），交代 GitHub 帳號被盜的方式與惡意程式碼部署到後端的經過
sources:
  - title: Update on a security incident involving 1Password's backend systems
    url: https://1password.com/blog/update-on-nov-2026-security-incident
    publisher: 1Password
    date: 2026-11-25
  - title: About your Secret Key
    url: https://support.1password.com/secret-key-security/
    publisher: 1Password
  - title: 1Password Breach Exposes Customer Data, Internal Source Code
    url: https://www.securityweek.com/1password-breach-exposes-customer-data-internal-source-code/
    publisher: SecurityWeek
    date: 2026-11-26
  - title: Hackers help themselves to 1Password's source code and customer data
    url: https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317
    publisher: The Register
    date: 2026-11-26
  - title: 1Passwordへの不正アクセスについてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/11/26/153937
    publisher: piyolog
    date: 2026-11-26
  - title: Notice of Recent Security Incident
    url: https://blog.lastpass.com/posts/notice-of-recent-security-incident
    publisher: LastPass
  - title: KeePassXC Password Manager
    url: https://keepassxc.org/
    publisher: KeePassXC
authors:
  - anoni-net
---

1Password 11 月 25 日公告，攻擊者取得一名員工的公司 GitHub 帳號，把惡意程式碼推送到後端服務。惡意程式碼下載了一部分使用者的姓名、email 與其他帳號資料。公告寫攻擊者在任何時候都沒有存取保管庫的內容，使用者也不必更改帳號裡的任何設定。到 11 月 30 日，完整的調查還沒結束，帳號如何被盜與受影響的人數都還沒公布。

被取走的資料裡，姓名、email 與邀請和帳號復原信裡的 token 跟讀者最直接相關。同時被取走的還有 SRP 參數（登入時驗證身分用的資料）與公開金鑰，1Password 的說明是 SRP 參數無法用來登入帳號，公開金鑰本來就設計成公開的。依資安部落格 piyolog 整理的官方 X 帳號回覆，1Password 在 11 月 26 日仍在陸續以 email 通知受影響的客戶。

token 是邀請或帳號復原信裡連結附帶的憑證，事件期間正在進行這兩種流程的少數使用者已經另外收到通知。單靠 token 無法進入帳號，還要搭配組織帳號的單一登入（SSO），或寄到註冊信箱的驗證碼。1Password 的內部檢查沒有找到有人用外流 token 接管帳號的紀錄。驗證碼之後也從六位數字加長為十個英數字元，讓人更難靠猜測通過。

攻擊者也從不公開的程式碼庫複製了原始碼，並進入 1Password 的 CI/CD 系統（自動建置、測試與部署程式的流程）。CI/CD 裡存有讓產品運作的內部憑證，可能外洩的都已經更換，公告寫服務與產品安全沒有受到影響。The Register 認為攻擊者進入 CI/CD 這一點可能更令人擔心。報導提到 1Password 沒有說明員工的 GitHub 帳號如何讓攻擊者把程式碼部署到後端，也沒有交代攻擊者在軟體建置與發布系統裡能接觸到多少。

:::figure 收到 1Password 相關來信時的確認方式
提到 1Password 的信裡如果有連結，不要從連結輸入帳號密碼或 Secret Key。改為自行打開官方 App，或自行輸入官網網址確認。
- `link` 信裡的連結
- `open` 自行打開
- `mail` 你收到的信
- `page` 要求輸入密碼
- `app` 官方 App
:::

## 導讀觀點 {#perspective}

保管庫的加密金鑰由使用者記住的帳號密碼與 Secret Key 一起產生，1Password 的公告與說明頁都寫公司不持有這兩項。Secret Key 是 34 個英數字元，只存在使用者登入過的裝置與 Emergency Kit（存放 Secret Key 的備份文件）裡，說明頁寫沒有它就無法在伺服器上暴力破解出資料。被取走的 SRP 參數同樣用到這兩項，SecurityWeek 引述 1Password 代表在社群論壇的說明，沒有 Secret Key 就無法從參數暴力破解出帳號密碼。上面的安全說明都出自 1Password 自己的文件與員工，完整的調查也還沒結束。

公告寫這次保管庫的內容沒有被取得，同為密碼管理器的 LastPass 在 2022 年的事件裡，客戶保管庫的備份則被攻擊者複製。The Register 認為這次的經過讓人想起 LastPass 事件的第一階段，也就是攻擊者從開發環境取走原始碼的那一步。依 LastPass 的說明，攻擊者之後用這些原始碼與技術資料鎖定另一名員工，才進一步複製了備份。備份裡的帳號密碼等欄位經過加密，LastPass 的公告寫攻擊者可能嘗試暴力破解主密碼來解開。

加密保護不到服務商為了寄信、管理帳號，本來就要在伺服器上保存的資料，例如姓名、email 與登入時間。被取走的主要是這一類，The Register 提到一份已知使用某個密碼管理器的 email 清單對寄釣魚信的人很有用。報導也寫，寄信者能以密碼管理器剛發生入侵事件為由，寫出看似合理的聯絡信。

開源的 KeePassXC 把密碼存成本機的加密檔案，官網寫資料不存放在遠端伺服器，也不提供雲端服務與訂閱。只放在本機時，使用者不必在服務商那裡留下姓名與 email。代價是在多台裝置之間同步與備份檔案，要由使用者自行安排。

1Password 的公告建議留意意料之外、提到 1Password、邀請或帳號復原的 email、簡訊與電話。1Password 不會主動向使用者索取帳號密碼或 Secret Key，公告建議這兩項只在自行打開的官方 App，或自行輸入網址的官網上輸入。從信件或簡訊的連結開啟、要求輸入帳號密碼或 Secret Key 的頁面，照公告的建議都不要輸入。已經外流的姓名與 email 無法靠更換帳號密碼收回，之後收到提到 1Password 的信，改從 App 或自行輸入的網址確認比較安全。

到 11 月 30 日，1Password 還沒有交代 GitHub 帳號如何被盜。公告的更新註記寫，完整調查結束後會在接下來幾週公布根本原因分析（說明事件起因與經過的報告）。
