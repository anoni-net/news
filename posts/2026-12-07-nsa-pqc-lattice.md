---
title: AI 找到的格密碼攻擊與 NSA 加速後量子轉換的要求
description: Anthropic 公開 AI 模型找到的格密碼攻擊，NSA 要求國家安全系統加速轉換到後量子密碼，各種加密都不安全的傳言跟著出現。到 12 月 4 日，公開資料裡沒有任何在用的加密被實際破解的紀錄，一般使用者可以先保持瀏覽器、Signal 與 Tor Browser 更新。
date: 2026-12-07T00:00:00+08:00
slug: nsa-pqc-lattice
categories: [encryption]
sources:
  - title: formal-math/lattices
    url: https://github.com/anthropics/formal-math/tree/main/lattices
    publisher: Anthropic
  - title: Initial Assessment of Anthropic’s Findings on Lattice Cryptography
    url: https://cirg.org/statements/1/
    publisher: CIRG
    date: 2026-11-30
  - title: Post-quantum cryptography is still safe
    url: https://blog.cloudflare.com/pq-is-still-safe/
    publisher: Cloudflare
    date: 2026-12-01
  - title: NSA urges faster encryption upgrades as AI discovery raises security risks
    url: https://www.cnbc.com/2026/12/02/nsa-post-quantum-cryptography-ai-risk.html
    publisher: CNBC
    date: 2026-12-02
  - title: Post-quantum key exchange in Tailscale v1.106
    url: https://tailscale.com/blog/pqc-key-exchange
    publisher: Tailscale
    date: 2026-12-03
  - title: "The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't"
    url: https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams
    publisher: Bitsight
    date: 2026-12-03
  - title: What to Make of the NSA Advisory
    url: https://words.filippo.io/nsa-advisory/
    publisher: words.filippo.io
    date: 2026-12-02
  - title: PQC support
    url: https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/
    publisher: Cloudflare
  - title: Quantum Resistance and the Signal Protocol
    url: https://signal.org/blog/pqxdh/
    publisher: Signal
    date: 2023-09-19
  - title: Signal Protocol and Post-Quantum Ratchets
    url: https://signal.org/blog/spqr/
    publisher: Signal
    date: 2025-10-02
  - title: "[tor-relays] Post-Quantum Cryptography in Tor's TLS Layer: Help needed!"
    url: https://forum.torproject.org/t/tor-relays-post-quantum-cryptography-in-tors-tls-layer-help-needed/21288
    publisher: Tor Project Forum
    date: 2026-02-27
  - title: Keeping HTTPS connections safe in Chrome
    url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
    publisher: Google
    date: 2026-12-03
  - title: "age v1.3.0: post-quantum (and more)!"
    url: https://github.com/FiloSottile/age/releases/tag/v1.3.0
    publisher: GitHub
    date: 2025-12-27
related:
  - title: 端對端加密的保護範圍
    url: https://anoni.net/docs/basics/e2ee/
  - title: age 檔案加密
    url: https://anoni.net/docs/utils/age/
watch:
  - date: 2027-01-07
    note: NSA 是否公布 AI 實驗室揭露的發現內容與受影響的演算法，CIRG 是否對 Anthropic 的結果或後續改進發表新的聲明
authors:
  - anoni-net
---

11 月 30 日 Anthropic 公開四篇格密碼（lattice cryptography）的數學論文，兩天後美國國家安全局（NSA）要求國家安全系統加速轉換到後量子密碼。CNBC 在報導裡把兩件事寫在一起，用「crack」（破解）形容模型找到的方法，各種加密都不安全的傳言跟著出現。NSA 的聲明沒有交代它指的發現是否就是這幾篇論文，到 12 月 4 日，公開資料裡也沒有任何在用的加密被實際破解的紀錄。

一般使用者要留意今天的加密連線被錄下、日後才被解密的風險。手邊的 Signal 與瀏覽器多半已經用上對應的保護，瀏覽器要連到也支援的網站時才會生效。

後量子密碼是設計來抵抗未來量子電腦的加密，格密碼是其中主要的一類，美國國家標準與技術研究院（NIST）的後量子標準 ML-KEM 與 ML-DSA 都以它為基礎。依 Anthropic 公開的說明，四篇論文的結果由內部一個研究用的 Claude 模型找到。同一份說明寫明，論文裡的演算法在 ML-KEM 與 ML-DSA 實際使用的參數下並不實用。

Anthropic 事先把結果交給審查密碼學事件的團體 CIRG（Cryptography Incident Review Group）的幾位成員。在 CIRG 的評估裡，Anthropic 最主要的結果是一個攻擊部分格問題的量子演算法，執行它需要大規模的量子電腦。套用到兩項標準時，它需要的運算量遠多於既有的最佳攻擊，而既有的攻擊本來就遠遠無法實際執行。CIRG 也預期新攻擊會再被改進。

Cloudflare 在 12 月 1 日的文章裡估算，新演算法需要至少數十億個邏輯量子位元。邏輯量子位元是經過錯誤更正、能穩定運算的量子位元，由許多實體量子位元組成。同一篇文章寫當時的量子電腦約有數千個量子位元，差距至少在百萬倍的量級。Cloudflare 的結論是 Anthropic 的研究純屬理論，不影響已經部署的加密系統。

NSA 在 12 月 2 日要求國家安全系統的擁有者、營運者與供應商立即加速轉換，Bitsight 整理了這份要求的內容。同一天另有 NSA 的新聞稿，以及 NSA 與另外兩個聯邦機關的聯合聲明。依 Tailscale 與 Cloudflare 對兩份文件的引述，開發最先進模型的 AI 實驗室私下揭露了一些會影響部分現行加密的發現，目前的評估是不構成立即而廣泛的威脅。Bitsight 也寫到，官方沒有說明受影響的演算法。

## 導讀觀點 {#perspective}

一位密碼學家與資安公司 Bitsight 都從 NSA 要求盤點的演算法清單解讀聲明。清單要檢查的橢圓曲線不含 P-384、P-521，另外加上 EdDSA，瀏覽器與 SSH 常用的 P-256、X25519 都落在這個範圍。密碼學家在一篇註明匆忙寫成的文章裡推論，X25519 等 256 位元的橢圓曲線很可能已被破解，或比原本認為的弱得多。

他的依據是 NSA 在過渡期仍允許 P-384 與 RSA，被要求離開的只有 256 位元的曲線。發現又是由 AI 公司揭露，他因此判斷這是古典電腦（一般的電腦，相對於量子電腦）的攻擊。Bitsight 對同一份清單的讀法不同，認為那是盤點用的檢查表，不代表清單上的演算法已被破解。

一般使用者這端能處理「現在收集、未來解密」（harvest now, decrypt later）的風險，也就是有人今天錄下加密的連線，等找到方法再解開。瀏覽器採用的 X25519MLKEM768 是混合金鑰交換，同時用古典的 X25519 與格密碼的 ML-KEM 產生金鑰。依 Bitsight 的說明，混合的做法只要其中一種演算法仍然安全，連線就仍然安全。

密碼學家擔心 X25519 那一半，另一半的 ML-KEM 依 CIRG 的評估，破解它需要的運算量比原本就無法實際執行的攻擊還多。Signal 的 PQXDH 同樣並用 X25519 與後量子演算法。依 Bitsight 與 Signal 的說明，用上混合金鑰交換的連線要兩半都被破解，錄下的內容才會被解開。

混合金鑰交換保護連線內容不被讀取。網站憑證與簽章等身分驗證多半還沒換成後量子演算法，密碼學家也建議身分驗證提早轉換。

2027 年 3 月 15 日後，網站沒換憑證，Chrome 使用者會看到整頁的警告。Chrome 在 12 月 3 日公告，屆時不再信任使用 P-256 金鑰的憑證機構。後量子的身分驗證要靠 Merkle Tree Certificates，Chrome 預計 2027 年初提供。公告寫的理由是因應新出現的攻擊。

Chrome 與 Edge 從 131 版、桌面版 Firefox 從 132 版、Safari 從 26 版、Tor Browser 從 15.0 版起，都預設使用 X25519MLKEM768。瀏覽器要連到也支援的網站才會用上。新版的 Signal 支援新協定，保持 Signal 更新就會用上。

Tor 網路本身的中繼節點（relay，轉送 Tor 流量的伺服器）在 TLS 連線上也支援同一種混合金鑰交換，依 Tor 開發者在論壇的說明，2026 年 6 月約有四成五支援。Tor Browser 連進 Tor 網路的這一段也已支援，連到的入口中繼節點支援時才會用上。論壇文章把它描述為 Tor 協定最外層的加密，據此推論 Tor 網路當時只有最外層的 TLS 開始轉換、負責匿名的各層加密仍用傳統的金鑰交換。

那位密碼學家給一般讀者的建議是確保手邊的東西都能更新。一般使用者保持瀏覽器、作業系統、Signal 與 Tor Browser 更新，之後的連線就會用上這些保護。不必因為這波新聞換掉手邊的工具。

用 age（開源的檔案加密工具）保存長期檔案的人，可以更新到 1.3.0 版、用 `age-keygen -pq` 產生後量子的收件金鑰。舊檔案用新金鑰重新加密才有同樣的保護，沒在用 age 的人可以略過這一步。
