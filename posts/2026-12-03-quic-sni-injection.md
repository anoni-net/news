---
title: QUIC 連線的網站名稱與中國以偽造封包封鎖的回報
description: 中國以外的讀者不受這次的封鎖影響，但加密連線仍可能讓網路中間的設備讀出要連的網站名稱。11 月 23 日有使用者回報在中國用 HTTP/3 連線 x.com 失敗，判斷是收到兩個偽造封包，到 11 月 30 日只有這一則回報。能把網站名稱加密的 ECH，仍受網站與加密 DNS 兩端的限制。
date: 2026-12-03T00:05:00+08:00
slug: quic-sni-injection
categories:
  - censorship
regions:
  - CN
sources:
  - title: Forged packet injection against QUIC SNI x.com, China, since 2026-11-17
    url: https://github.com/net4people/bbs/issues/689
    publisher: GitHub
    date: 2026-11-23
  - title: Exposing and Circumventing SNI-based QUIC Censorship of the Great Firewall of China
    url: https://gfw.report/publications/usenixsecurity25/en/
    publisher: GFW Report
    date: 2025-07-31
  - title: Using TLS to Secure QUIC
    url: https://www.rfc-editor.org/rfc/rfc9001.html
    publisher: RFC Editor
  - title: TLS Encrypted Client Hello
    url: https://www.rfc-editor.org/rfc/rfc9849.html
    publisher: RFC Editor
  - title: ECH Protocol
    url: https://developers.cloudflare.com/ssl/edge-certificates/ech/
    publisher: Cloudflare
  - title: Encrypted Client Hello (ECH) in Censorship Circumvention
    url: https://petsymposium.org/foci/2025/foci-2025-0016.php
    publisher: FOCI
  - title: Firefox 119.0, See All New Features, Updates and Fixes
    url: https://www.firefox.com/en-US/firefox/119.0/releasenotes/
    publisher: Mozilla
    date: 2023-10-24
related:
  - title: 加密 DNS 怎麼選、怎麼確認真的生效
    url: https://anoni.net/docs/tools/encrypted-dns/
authors:
  - anoni-net
---

連線用了 HTTPS 或 HTTP/3（新一代的網頁傳輸協定）加密，網路中間的設備仍可能讀出使用者要連的網站名稱。一位使用者 11 月 23 日在討論網路審查的論壇 net4people 回報，在中國用 HTTP/3 連線 `x.com` 一再失敗。回報者從封包擷取判斷，是防火長城（GFW，中國的網路審查系統）送來偽造的封包。回報只涉及中國的網路，其他地方的讀者不受這次的封鎖影響。

TLS（HTTPS 使用的加密協定）建立加密連線時以明文送出網站名稱 SNI（Server Name Indication），本站介紹 [OONI Probe 的 TLS Middlebox 實驗](https://anoni.net/news/2026/11/ooni-tls-middlebox/)時寫過依 SNI 攔截連線的設備。HTTP/3 建立在 QUIC 這個傳輸協定上，QUIC 從第一個封包就加密，這個封包同樣帶著 SNI。依 QUIC 的標準 RFC 9001，第一個封包的金鑰由連線編號與標準公開的固定值算出。連線編號放在封包開頭不加密的欄位，被動觀察網路的人就能推導出金鑰、解開封包內容。

:::figure 加密連線中仍可讀出的網站名稱
HTTPS 與 HTTP/3 會加密連線的內容，網路中間的設備仍可能從連線開頭的封包讀出使用者要連的網站名稱。
- `content` 內容已加密
- `you` 你
- `middle` 網路中間的設備
- `site` 網站
- `name` 讀出網站名稱
:::

中國的審查設備從 2024 年 4 月起大規模解開 QUIC 的第一個封包，讀出網站名稱再套用過濾規則，研究者在 USENIX Security 2025 的論文記錄了這套做法。讀出封鎖清單上的網域之後，設備會把同一組用戶端位址、伺服器位址與伺服器連接埠之間，用戶端送往伺服器的後續封包丟棄 3 分鐘。

依回報者的描述，這次審查設備會插入兩個偽造的 QUIC 封包。一個是要求關閉連線的 `CONNECTION_CLOSE`，另一個是版本協商（Version Negotiation）封包，正常情況下由伺服器在不支援用戶端所用的 QUIC 版本時送出。回報者也觀察到偽造的封包比伺服器真正的回應更早抵達，並把這次的偽造封包稱為新增的封鎖方式。到 11 月 30 日只有這一則回報，討論串沒有其他人回覆，也還沒有看到公開的獨立量測。

## 導讀觀點 {#perspective}

能把網站名稱加密的是 ECH（Encrypted Client Hello，加密的用戶端問候），它用網站的公開金鑰加密握手（建立加密連線前雙方交換設定的步驟）裡的訊息，已經是正式標準。依 Cloudflare 的說明頁，連往 Cloudflare 上啟用 ECH 的網站時，握手裡公開的名稱都是 `cloudflare-ech.com`。網路中間的設備因此只能分辨出使用者連到 Cloudflare，而 Cloudflare 的免費方案到 11 月 30 日預設啟用 ECH。這則回報沒有測試 ECH 能否避開這次的偽造封包。

研討會 FOCI 2025 一篇研究的作者認為，ECH 在 2025 年對規避審查的幫助有限，當時大型服務商之中只有 Cloudflare 支援 ECH。瀏覽器要透過 DNS（把網域名稱轉成 IP 位址的查詢）取得網站的 ECH 金鑰，作者把 ECH 對加密 DNS 的依賴視為特別困難的一環。他們也觀察到中國與伊朗封鎖加密的 DNS，間接擋下了 ECH。依 Cloudflare 的說明頁，網路管理者也可以從 DNS 解析器這一端，讓 Chrome、Firefox 這類瀏覽器不使用 ECH。

Firefox 從 2023 年 10 月的 119 版起提供 ECH，但 DNS 查詢沒有加密時，網站名稱在查詢這一步就已經公開。想讓網路業者無法讀出網站名稱的人，可以開啟瀏覽器的加密 DNS（DNS over HTTPS），選擇服務與確認是否真的生效的方式寫在文件站的[加密 DNS 頁](https://anoni.net/docs/tools/encrypted-dns/){target="_blank"}。網站不在支援 ECH 的服務商上，或所在的網路封鎖加密 DNS 時，網站名稱仍會被讀出。即使用上了 ECH，連線的 IP 位址與服務商仍能被網路中間的設備讀出。
