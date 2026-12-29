---
title: SSH 金鑰的後量子轉換進度
description: NSA 要求加速後量子轉換之後，瀏覽器與 SSH 的連線加密已有不少軟體預設處理，使用者要留意的是 SSH 用來證明身分的簽章金鑰。現在能做的是盤點 SSH 與 PGP 金鑰，SSH 金鑰要登入的服務支援後量子簽章時就換成它，否則至少換成 P-384。OpenSSH 預設改用 P-384 的修改，到 12 月 12 日還沒有釋出。
date: 2026-12-16T00:00:00+08:00
slug: pqc-user-keys
categories: [encryption]
follows:
  - 2026-12-07-nsa-pqc-lattice
sources:
  - title: "OpenSSH: Post-Quantum Cryptography"
    url: https://www.openssh.org/pq.html
    publisher: OpenSSH
  - title: "OpenSSH: Release Notes"
    url: https://www.openssh.com/releasenotes.html
    publisher: OpenSSH
  - title: "upstream: switch default key type generated to ECDSA NISTP384; ok"
    url: https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8
    publisher: OpenSSH
    date: 2026-12-03
  - title: "upstream: Add support for composite ML-DSA 87 / ECDSA p384"
    url: https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94
    publisher: OpenSSH
    date: 2026-12-05
  - title: Keeping HTTPS Connections Safe in Chrome
    url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
    publisher: Google
    date: 2026-12-03
  - title: What This Week's Cryptography News Means for You
    url: https://www.eff.org/deeplinks/2026/12/what-weeks-cryptography-news-means-you
    publisher: EFF
    date: 2026-12-03
  - title: How EFF and Certbot Are Working to Protect Websites
    url: https://www.eff.org/deeplinks/2026/12/how-eff-and-certbot-are-working-protect-websites
    publisher: EFF
    date: 2026-12-04
  - title: Releases
    url: https://grapheneos.org/releases
    publisher: GrapheneOS
  - title: "Project Quantum Leap: Cloudflare will be fully post-quantum in 2027"
    url: https://blog.cloudflare.com/project-quantum-leap/
    publisher: Cloudflare
    date: 2026-12-03
  - title: "[Announce] GnuPG 2.5.20 released"
    url: https://lists.gnupg.org/pipermail/gnupg-users/2026-May/068326.html
    publisher: GnuPG
    date: 2026-05-13
  - title: "RFC 9980: Post-Quantum Cryptography in OpenPGP"
    url: https://www.rfc-editor.org/info/rfc9980
    publisher: RFC Editor
    date: 2026-06-30
  - title: How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519
    url: https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys
    publisher: sethmlarson.dev
    date: 2026-12-04
watch:
  - date: 2027-01-07
    note: NSA、Anthropic 或 OpenAI 是否公布發現的內容與受影響的演算法
  - date: 2027-01-12
    note: OpenSSH 是否釋出預設 P-384 與 ssh-mldsa87-p384 的版本，Certbot 是否釋出預設 P-384 的版本，GitHub 是否支援 ML-DSA 的 SSH 金鑰
  - date: 2027-03-16
    note: Chrome 是否如期停止信任 P-256 的根與中繼憑證機構
authors:
  - anoni-net
---

依 Cloudflare 等的引述，AI 實驗室私下揭露了會影響部分現行加密的發現，美國國家安全局（NSA）在 12 月初要求國家安全系統加速轉換到後量子密碼（設計來抵抗未來量子電腦的演算法）。這波轉換落到使用者身上的主要是 SSH 金鑰，例如用 SSH 金鑰登入伺服器、連到 GitHub 推送程式碼的人，用 PGP 金鑰簽署郵件的人也可以一起盤點。到 12 月 5 日，公開資料裡沒有任何在用的加密被實際破解的紀錄（見[前一篇導讀](https://anoni.net/news/2026/12/nsa-pqc-lattice/)）。Cloudflare 引述的 NSA 與另外兩個聯邦機關的聯合聲明，寫這些發現「do not present an immediate and widespread threat」（不構成立即而廣泛的威脅）。

連線的加密靠金鑰交換，有人今天錄下連線，日後破解了金鑰交換就能解開內容。瀏覽器與 OpenSSH 因此先把這一層換成混合演算法，只要後量子與古典兩種演算法其中一種沒被破解，連線就仍然安全。簽章用來證明身分，OpenSSH 的說明頁裡寫到它沒有先錄下、日後再解的風險。就量子電腦的威脅而言，簽章金鑰在能破解它的量子電腦出現前換掉即可。

簽章金鑰現在就被提起，是因為 256 位元的曲線另有疑慮。依美國電子前哨基金會（EFF）介紹 Certbot 的文章，政府與業界對網站憑證的聯合建議是換成後量子演算法，或至少用 P-384。SSH 與 PGP 金鑰常用的 Ed25519、P-256 都是 256 位元的曲線，照這個建議的標準也不在內。EFF 從 NSA 的建議推論，細節沒有公開的那項攻擊可能用一般電腦就做得到，對象是某些橢圓曲線或 RSA。

許多網站與瀏覽器之間的加密握手已經是後量子的，瀏覽網頁的人保持瀏覽器更新即可。手機上，GrapheneOS 12 月初的版本也讓 App 預設使用後量子的金鑰交換。Chrome 預定從 2027 年 3 月 15 日起，不再信任內建清單裡使用 P-256 金鑰的憑證機構（替網站簽發憑證的單位），網站要向換過金鑰的憑證機構取得新憑證。EFF 寫到憑證鏈需要更新時，憑證機構應該會聯絡網站管理者。

Certbot 的調整跟 Chrome 的變更無關，改的是網站自己憑證的金鑰，對應前面的聯合建議。EFF 在 12 月 4 日寫到 Certbot 正在把預設從 P-256 改成 P-384，手動指定過曲線或金鑰型別的設定不會跟著改。用 Certbot 的網站管理者不想等，現在就能加上 `--elliptic-curve secp384r1` 參數申請 P-384 的憑證。

SSH 的後量子簽章已經在 OpenSSH 10 月的 10.6 版釋出，`ssh-mldsa44-ed25519` 是結合後量子的 ML-DSA 與古典 Ed25519 的複合簽章，同一把金鑰裡兩種簽章一起使用。OpenSSH 開發者 12 月初在上游把 `ssh-keygen` 預設產生的金鑰改成 P-384，也加入另一種結合 ML-DSA 與 P-384 的複合簽章，到 12 月 12 日都還沒釋出。已釋出的後量子簽章是否可用，要看登入的服務與系統附的 OpenSSH 版本。

:::figure SSH 金鑰的後量子轉換順序
要登入的服務與系統附的 OpenSSH 都支援後量子簽章時，SSH 金鑰換成後量子的複合金鑰。還不支援時先換成 P-384，等支援之後再換一次。
- `yes` 已支援
- `no` 未支援
- `later` 支援後再換
- `key` 你的 SSH 金鑰
- `service` 登入的服務
- `pq` 後量子金鑰
- `p384` P-384 金鑰
:::

## 導讀觀點 {#perspective}

一位開發者 12 月 4 日在部落格整理了盤點的做法。`ssh-add -L` 會列出 SSH agent（暫存已解鎖金鑰的程式）裡的金鑰，沒載入的不會列出，PGP 金鑰則用 `gpg -k` 列出。型別名稱帶 `nistp256` 或 `25519` 的就是 256 位元的曲線，名稱另外帶 `mldsa` 的是後量子的複合金鑰，不在此列。GnuPG 的 2.5 系列加入的後量子演算法 ML-KEM 只用在加密。

OpenSSH 從 9.0 版起就預設使用後量子的金鑰交換，10.1 版起連到不支援的伺服器會顯示警告。連線時加上 `-v` 參數，輸出裡 `kex: algorithm` 那一行的名稱含 `mlkem` 或 `sntrup`，就是後量子的金鑰交換。那位開發者 12 月 4 日的文章裡寫，GitHub 的連線已經支援這種金鑰交換。

那位開發者建議服務支援 `ssh-mldsa44-ed25519` 時就用它，否則換成 P-384，與 EFF 引述的聯合建議的下限一致。到 12 月 4 日，GitHub 用來證明身分的 SSH 金鑰還不支援 ML-DSA。Ubuntu 26.04.1 附的 OpenSSH 也只到 10.2p1，還不能產生這種金鑰。

P-384 仍是古典演算法，服務端支援後量子簽章之後還要再換一次。到 12 月 4 日，Bitwarden 只支援 Ed25519 與 RSA 的 SSH 金鑰，那位開發者也寫到 RSA-4096 是可以接受的過渡做法。RSA-4096 不在 EFF 引述的聯合建議裡，RSA 也在 EFF 推論可能受影響的範圍，把金鑰存在 Bitwarden 的人要自行衡量。用 FIDO 硬體金鑰（`ecdsa-sk`、`ed25519-sk`）的人無法用 `-b` 參數換成 P-384，產生之後要確認實際的型別。

換之前先確認硬體金鑰、密碼管理器與要登入的服務支援哪些型別，換好的金鑰才能登入，換完之後再到各個服務刪掉舊的公鑰。三個月內處理是那位開發者個人的建議，不是官方期限，他認為不必放下一切馬上換。
