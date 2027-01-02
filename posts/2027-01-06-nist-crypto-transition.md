---
title: NIST 停用 P-256 與 Ed25519 的新時程
description: NIST 把美國聯邦機關停用 P-256 與 Ed25519 的期限，從 2035 年底提前到 2027 年底。網站憑證常用 P-256，SSH 金鑰常用 Ed25519。兩者在期限之前都還可以使用，但可能有安全風險。OpenSSH 與 Certbot 在 2026 年 12 月已先把預設值改成 P-384。
date: 2027-01-06T00:00:00+08:00
slug: nist-crypto-transition
categories: [encryption]
regions: [US]
follows:
  - 2026-12-16-pqc-user-keys
sources:
  - title: Accelerating Cryptographic Algorithm Transition Timelines
    url: https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
    publisher: NIST
    date: 2026-12-30
  - title: Transition Timelines
    url: https://csrc.nist.gov/projects/crypto-transitions/timelines
    publisher: NIST
    date: 2026-12-30
  - title: USG Follow-Up Joint Statement on Post Quantum Cryptography
    url: https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
    publisher: NIST
    date: 2026-12-30
  - title: Transition to Post-Quantum Cryptography Standards
    url: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
    publisher: NIST
    date: 2026-10-27
  - title: Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities
    url: https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf
    publisher: The White House
    date: 2026-12-02
  - title: "OpenSSH: Release Notes"
    url: https://www.openssh.com/releasenotes.html
    publisher: OpenSSH
    date: 2026-12-28
  - title: Certbot change log
    url: https://github.com/certbot/certbot/blob/main/certbot/CHANGELOG.md
    publisher: Certbot
  - title: GitLab.com now supports post-quantum SSH keys
    url: https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/
    publisher: GitLab
    date: 2026-12-18
  - title: Why Passkeys Remain Essential as Cryptography Evolves
    url: https://fidoalliance.org/why-passkeys-remain-essential-as-cryptography-evolves/
    publisher: FIDO Alliance
    date: 2026-12-14
  - title: Joint statement from Anthropic and OpenAI on recent advances in cryptography
    url: https://www.anthropic.com/news/joint-statement-cryptography
    publisher: Anthropic
    date: 2026-12-05
watch:
  - date: 2027-02-03
    note: 官方、Anthropic 或 OpenAI 是否公開弱點的內容與受影響的演算法，或給出公開的時間
  - date: 2027-02-10
    note: GitHub 是否支援 ML-DSA 的 SSH 金鑰
  - date: 2027-03-16
    note: Chrome 是否如期停止信任 P-256 的根與中繼憑證機構
  - date: 2027-04-01
    note: NIST 時程頁的狀態與日期是否再改
authors:
  - anoni-net
---

美國聯邦機關在 2027 年底之後要停用 P-256 與 Ed25519，這是美國國家標準與技術研究院（NIST）2026 年 12 月 30 日公布的新時程。兩者都是 256 位元的橢圓曲線演算法，網站憑證常用 P-256，SSH 金鑰常用 Ed25519。時程沒有直接約束一般民間組織，美國政府則在同一天的聲明裡強烈鼓勵民間在保護敏感資訊與系統時加速更換。期限之前兩者都還可以使用，但可能有一定程度的安全風險，NIST 建議現在就開始更換。

前一版時程 2026 年 10 月底才定稿，期限是 2035 年底，隔兩個月就提前了 8 年。NIST 寫的理由是量子電腦持續進展，以及美國的 AI 實驗室揭露了會影響傳統公開金鑰加密的發現。Anthropic 與 OpenAI 在 12 月初的聯合聲明裡寫，已向美國政府通報發現的弱點。美國國家安全局（NSA）當時已要求國家安全系統加速轉換到[後量子密碼](https://anoni.net/news/2026/12/nsa-pqc-lattice/)（設計來抵抗未來量子電腦的演算法）。

2028 年起，聯邦機關產生新的簽章（用來證明身分與內容沒有被竄改）時，不能再只使用 P-256 或 Ed25519。P-256 也用在連線時協商加密用的金鑰，同樣不能再單獨使用，要跟核可的演算法搭配。舊的簽章仍可以驗證，以前加密的資料，持有金鑰的人也仍可以繼續解讀。還不能換成後量子演算法的系統，可以先用期限較晚的 P-384 或 2048 位元以上的 RSA 過渡。

:::figure NIST 2026 年 12 月時程的簽章與金鑰建立期限
P-256 的簽章與金鑰建立、Ed25519 的簽章，現在可用但可能有風險，2028 年起不得使用。2048 位元以上的 RSA 與 P-384、P-521 在 2028 年底前可以使用，2029 年起可用但可能有風險，2033 年起預計不得使用。後量子演算法沒有期限。
- `curves` P-256、Ed25519
- `classical` RSA、P-384、P-521
- `pq` 後量子演算法
- `end-first` 2028 年起不得使用
- `end-second` 2029 年起
- `end-third` 2033 年起（預計）
- `ok` 可以使用
- `risky` 可用但可能有風險
- `no` 不得使用
:::

日期提前不代表這兩種演算法已經被破解，美國政府 12 月 2 日的聲明裡寫，當時評估 AI 近期的進展「do not present an immediate and widespread threat」（不構成立即而廣泛的威脅）。12 月 30 日的聲明裡寫，評估沒有改變，但轉換要更加緊急。同一份聲明裡也寫，最脆弱的幾類演算法應該立即處理，例如較舊的簽章演算法 DSA。P-256 與 Ed25519 則應該盡快轉換。

有些常用的軟體在 NIST 公布日期之前就先改了預設值，OpenSSH 在 2026 年 12 月 28 日釋出的 10.7 版，把 `ssh-keygen` 預設產生的金鑰從 Ed25519 改成 P-384。版本說明裡寫，這一版是對傳統密碼學不確定性增加的初步回應，其中特別提到 256 位元的橢圓曲線。替網站申請憑證的 Certbot 更早，2026 年 12 月 8 日的 5.11.0 版就依 NSA 的公告把預設從 P-256 改成 P-384。

NIST 允許 Ed25519 在停用之後繼續當雙重簽章的其中一個，只要另一個是核可的演算法。`ssh-mldsa44-ed25519` 這種 SSH 金鑰同時使用 Ed25519 與後量子的 ML-DSA 兩種簽章，而 ML-DSA 在時程裡沒有停用日期。照這項規定，已經照[前一篇導讀](https://anoni.net/news/2026/12/pqc-user-keys/)換成這種金鑰的人，不必因為新時程再換一次。GitLab.com 也已支援這種金鑰，使用者的電腦需要 OpenSSH 10.6 以上。

用 Certbot 的網站更新到 5.11.0 以上之後，多數使用者的憑證會在續期時自動改用 P-384，設定成續期時沿用舊金鑰（`--reuse-key`）的要自行更換。

通行金鑰（passkey）也有許多實作使用 P-256。推動通行金鑰的 FIDO 聯盟在新時程公布之前的 12 月 14 日寫到，依當時公開的資訊沒有看到通行金鑰遭到破解，建議繼續使用。

## 導讀觀點 {#perspective}

NIST 訂了明確的期限，理由卻只寫到量子電腦與 AI 實驗室的發現兩項，沒有說明這些發現如何影響判斷。到 2027 年 1 月 1 日，官方與 Anthropic、OpenAI 都還沒有公開弱點的內容。從官方的文件可以知道哪些演算法要先換，但無法知道它們各自是否被削弱、程度多大，以及攻擊需要量子電腦還是一般電腦就能執行。

Anthropic 與 OpenAI 在聯合聲明裡寫，兩家公司不公開方法，要公開什麼、何時公開都跟美國政府密切商量。我們認為攻擊的方法可以延後公開，因為金鑰與憑證要由各個系統的管理者分別更換，太早公開會讓還沒換完的系統先承受風險。影響的程度寫得太細，也可能替攻擊者提供線索，所以我們只期待概略的說明。

我們認為，要求機關在期限內更換、又鼓勵民間跟進，就應該說明判斷的依據。不公開方法，仍然可以先說明 P-256 與 Ed25519 是否直接受這些發現影響、影響大致有多大，以及何時會公開更多。12 月 30 日的聲明裡列了最脆弱的幾類，但沒有寫依什麼判斷。

我們擔心缺少說明的代價會落在要更換的人身上，因為 P-384 從 2029 年起也會被列為可能有風險，現在換成它的人之後還要再換成後量子演算法。官方建議現在就換，必要時先用仍核可的演算法過渡。不受時程約束的人不知道風險多高，難以判斷是否值得為此換兩次。我們希望 NIST 下一次調整日期時能一起寫出依據，開源專案與一般使用者才能自行判斷。
