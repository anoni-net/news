---
title: 1Password 入侵事件裡的假招募測驗與發布流程缺口
description: 與 1Password 使用者、正在求職的工程師，以及維護程式碼的人有關。1Password 12 月 17 日公布 11 月入侵事件的根本原因報告，起點是一份假招募的程式測驗。被下載的是美國區 1Password.com 部分帳號的資料，報告沒有公布受影響的人數。1Password 寫沒有找到保管庫資料被取走的證據，外部的驗證到報告發布時還沒完成。
date: 2026-12-28T00:00:00+08:00
slug: 1password-root-cause
categories:
  - security
follows:
  - 2026-12-01-1password-backend-incident
related:
  - title: 網路釣魚的辨識與防範
    url: https://anoni.net/docs/tools/phishing/
  - title: 密碼管理器入門
    url: https://anoni.net/docs/tools/password-manager/
watch:
  - date: 2027-01-28
    note: CrowdStrike 對 1Password 調查的驗證是否完成，1Password 的根本原因報告與技術分析有沒有因此更新結論
sources:
  - title: "November 2026 security incident: Root cause and remediation"
    url: https://1password.com/blog/security-incident-root-cause-remediation-nov-2026
    publisher: 1Password
    date: 2026-12-17
  - title: Technical analysis of the November 2026 security incident
    url: https://1password.com/blog/security-incident-technical-analysis-nov-2026
    publisher: 1Password
    date: 2026-12-17
  - title: Update on a security incident involving 1Password's backend systems
    url: https://1password.com/blog/update-on-nov-2026-security-incident
    publisher: 1Password
    date: 2026-11-25
  - title: 1Password in your region
    url: https://support.1password.com/regions
    publisher: 1Password
  - title: If you can't sign in to your 1Password account
    url: https://support.1password.com/sign-in-troubleshooting/
    publisher: 1Password
  - title: "From fake interviews to malicious repositories: Disrupting Contagious Interview"
    url: https://www.atlassian.com/blog/how-we-build/disrupting-contagious-interview
    publisher: Atlassian
    date: 2026-09-21
  - title: How to use disposables
    url: https://doc.qubes-os.org/en/latest/user/how-to-guides/how-to-use-disposables.html
    publisher: Qubes OS
authors:
  - anoni-net
---

1Password 12 月 17 日公布 11 月入侵事件的根本原因報告，攻擊從一份假招募的程式測驗開始。一名開發者在個人電腦上完成測驗，裡面夾帶的惡意程式碼讓攻擊者逐步進入公司的正式服務，下載了一部分使用者的帳號資料。被下載的都是美國區 1Password.com 的帳號，加拿大區（1Password.ca）與歐洲區（1Password.eu）不受影響。報告沒有公布受影響的人數。

帳號屬於哪一區由註冊時的選擇決定，住在亞洲的人也可能用美國區的帳號。登入網址的結尾是 .com、.ca 或 .eu，可以用來分辨，忘記時可以查 Emergency Kit（註冊時取得的備份文件）。

1Password 在 12 月 1 日通知完受影響的客戶，跟報告同一天發布的技術分析也寫資料被下載的帳號都收到了 email。照這個說法推論，沒收到信的帳號應該不在範圍內，但報告沒有直接這樣寫。美國區的使用者可以再找一次 11 月底前後的信件與垃圾郵件匣，帳號設定則不必更改，這是 1Password 11 月公告的說法。

被下載的資料包含姓名、email 與帳號的管理資料，還有伺服器用來核對登入的參數，以及部分邀請信與帳號復原信連結附帶的 token（憑證）。1Password 寫單靠 token 無法進入帳號，取走的資料也無法用來登入帳號或讀取保管庫。1Password 檢視存取紀錄之後，沒有找到保管庫資料被存取或下載的證據。資安業者 CrowdStrike 對調查結果的驗證到報告發布時還沒完成，結論有變動時會更新報告。

惡意程式碼能從個人電腦進入正式服務，是因為中間有幾道防線沒有發揮作用，第一道是公司電腦的遠端連線。1Password 的調查判斷，攻擊者先經由個人電腦連到公司電腦的 SSH 連線（從遠端操作另一台電腦的加密連線）進入公司電腦。公司的政策禁止這種連線，當時卻沒有技術措施擋下。攻擊者接著取走 GitHub 命令列工具的權杖（代替密碼證明身分的憑證），權杖複製到任何網路都能使用，攻擊者用它下載了公司不公開的原始碼，也能推送新的程式碼。

最後一道是上線前的審查，1Password 規定程式碼要經過他人審查才能合併，發布標籤（標記某個版本可以發布的記號）的保護規則卻設定有誤。攻擊者替沒有審查過的程式碼加上標籤，部署流程就自動讓它上線。惡意版本 24 分鐘後被撤下，1Password 寫使用者安裝的 App 與瀏覽器擴充套件都沒有被更動。

:::figure 1Password 未審查程式碼的上線與資料外流
1Password 規定程式碼要經過他人審查，發布標籤的保護規則卻設定有誤。攻擊者替沒有審查過的程式碼加上標籤後，部署流程就自動讓它上線。攻擊者從正式服務下載了美國區一部分使用者的帳號資料，1Password 寫這些資料無法用來登入。
- `code` 程式碼
- `review` 他人審查
- `tag` 發布標籤
- `service` 正式服務
- `data` 部分帳號資料
- `unusable` 無法用來登入
- `attacker` 攻擊者
:::

## 導讀觀點 {#perspective}

維護程式碼的人可以檢查，有沒有其他途徑能繞過審查直接發布。在 GitHub 上，能替儲存庫貢獻程式碼的寫入權限也能用來建立標籤，所以只保護主要分支並不夠。1Password 的合併審查由整個組織統一強制，標籤保護卻由各個儲存庫分別設定，寬嚴因此不一。1Password 寫事件之後只有核准的自動化程式能建立發布標籤，規則也改在組織層級設定。

自動化流程使用的機密（金鑰、權杖這類憑證）是另一個要檢查的地方。1Password 原本讓未審查分支上的流程也能讀取儲存庫裡的機密，攻擊者因此取得其他金鑰。報告寫發布用的憑證已經改成每次工作各自核發，而且只發給審查過的程式碼。規模小的開源專案可以先在 GitHub 的規則集（rulesets）限制誰能建立發布標籤，再把發布用的金鑰從整個儲存庫共用的機密移到受保護的環境（protected environments）。

求職時收到要下載執行的程式測驗，跟防範其他詐騙一樣，先從公司官網自行查到聯絡方式，確認真的有這個職缺與測驗。要執行時，Atlassian 的建議是在專用的隔離環境裡執行，不要用存有工作憑證的公司電腦。Atlassian 寫的是另一起假招募行動，沒有提到 1Password，1Password 的報告也沒有指明攻擊者的身分。

在個人電腦上做測驗也不夠，從這次的經過來看，只要那台電腦還能連進公司，惡意程式碼就可能跟著進去。不換系統的人，可以在現有電腦上用虛擬機軟體另外建一台虛擬的電腦，測驗做完就刪除。願意換系統的人，可以用開源作業系統 Qubes OS 裡用完就清空的拋棄式虛擬機。虛擬機無法保護放入其中的資料，所以不要在虛擬機裡登入平常使用的帳號、複製 SSH 金鑰或共用資料夾。

已經執行過可疑測驗的人，Atlassian 建議先讓電腦離線並通知任職公司的資安團隊，再保留儲存庫網址、對話紀錄與執行過的指令。接著用另一台確定乾淨的裝置登出所有工作階段，更換密碼、權杖與 SSH 金鑰，最後重灌原本的電腦。只刪掉測驗檔案或掃毒，可能無法清除後續植入的惡意程式。

1Password 的使用者要留意不是自己發起的邀請與帳號復原請求，以及提到 1Password 的信件、簡訊與電話。受影響的客戶在 12 月 1 日就已經通知完，照這個時間推論，之後才收到、自稱要通知這起事件的信更需要懷疑。1Password 不會主動索取帳號密碼或 Secret Key，兩者只在自行打開的官方 App 或自行輸入網址的官網上輸入。已經外流的姓名與 email 無法收回，收到釣魚信的風險會持續。
