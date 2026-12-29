---
title: Cloudflare 1.1.1.1 在比利時的停用與公共 DNS 封鎖命令
description: 2027 年 1 月 9 日起，在比利時把 DNS 設成 Cloudflare 1.1.1.1 的裝置可能無法開啟網站與 App。法院要求 Cloudflare、Google 與 Cisco 的公共 DNS 解析服務封鎖盜播網站，Cloudflare 公告將在比利時停用整個服務。比利時以外的使用者照常使用，鄰近地區的 IP 位址可能因定位誤差受影響。
date: 2027-01-02T00:00:00+08:00
slug: cloudflare-1111-belgium
categories:
  - censorship
regions:
  - BE
related:
  - title: 加密 DNS 怎麼選、怎麼確認真的生效
    url: https://anoni.net/docs/tools/encrypted-dns/
watch:
  - date: 2027-01-10
    note: Cloudflare 是否如期在 2027 年 1 月 9 日停止在比利時提供 1.1.1.1、有沒有再延期，三家業者的上訴與罰款有無進展，Google Public DNS 是否仍在比利時服務
sources:
  - title: Cloudflare’s forced withdrawal of 1.1.1.1 from Belgium
    url: https://blog.cloudflare.com/1111-withdrawal-from-belgium/
    publisher: Cloudflare
    date: 2026-12-10
  - title: "Quad9’s withdrawal from France: A canary in the coal mine"
    url: https://blog.cloudflare.com/quad9-withdrawal-from-france/
    publisher: Cloudflare
    date: 2026-11-17
  - title: DECISION OF THE DEPARTMENT FOR COMBATING INFRINGEMENTS OF COPYRIGHT AND RELATED RIGHTS COMMITTED ONLINE AND THE ILLEGAL EXPLOITATION OF ONLINE GAMES OF CHANCE
    url: https://torrentfreak.com/images/260907-BAPO-D-FR-025-EN.pdf
    publisher: FPS Economy
    date: 2026-09-07
  - title: "Lutte contre l’IPTV et les sites de streaming illégaux : faut-il s’attendre à des perturbations dans l’accès à Internet ?"
    url: https://www.rtbf.be/article/lutte-contre-l-iptv-et-les-sites-de-streaming-illegaux-faut-il-s-attendre-a-des-perturbations-dans-l-acces-a-internet-11828718
    publisher: RTBF
    date: 2026-12-12
  - title: Google Appeals Belgian Pirate DNS Blocking Order, Keeps 8.8.8.8 Online
    url: https://torrentfreak.com/google-appeals-belgian-pirate-dns-blocking-order-keeps-8-8-8-8-online/
    publisher: TorrentFreak
    date: 2026-12-16
  - title: Blocking Behavior
    url: https://developers.google.com/speed/public-dns/blocking
    publisher: Google for Developers
    date: 2026-12-14
  - title: DNS Belgium warns of disruptions following Cloudflare’s departure
    url: https://www.techzine.com/news/infrastructure/146684/dns-belgium-warns-of-disruptions-following-cloudflares-departure/
    publisher: Techzine
    date: 2026-12-18
  - title: Quad9 Service Deactivation in France
    url: https://quad9.net/news/blog/quad9-service-deactivation-in-france/
    publisher: Quad9
    date: 2026-11-24
authors:
  - anoni-net
---

在比利時把 DNS 設成 Cloudflare 1.1.1.1 的裝置，2027 年 1 月 9 日起可能無法開啟網站與 App，因為 Cloudflare 將從這一天起停止為比利時 IP 位址解析網域名稱。1.1.1.1 是免費的公共 DNS 解析服務，負責把網域名稱轉換成伺服器的 IP 位址，使用者可以用它取代網路業者預設的解析服務。比利時以外的讀者照常使用，但法國北部、荷蘭南部這些鄰近地區的 IP 位址可能被誤判成比利時。Cloudflare 的連線工具 WARP 與企業用的 Zero Trust 不受影響。

停用的起因是一道封鎖盜播網站的法院命令，由體育轉播業者 DAZN 等權利人聲請。依比利時經濟部反盜版部門 2026 年 9 月 7 日的決定，布魯塞爾法語商事法院 2025 年 3 月要求比利時五家網路業者與 Cloudflare、Google、Cisco，在各自的解析服務裡封鎖一份清單所列的網站。封鎖的範圍限於從比利時境內的存取。法院 2026 年 8 月聽取雙方意見後，維持這道暫時性命令的大部分內容，只取消對三家公共解析服務業者導向警示頁的要求。

法院給三家業者的實施期是 2026 年 8 月的命令送達後 3 個月。期滿仍不遵守的業者，在 DAZN 有權轉播的比賽直播日每天要罰 10 萬歐元，每家上限 2,000 萬歐元。三家業者都已上訴，上訴期間的做法不同。依 TorrentFreak 引述的比利時通訊社 Belga 報導，Google 有能力也願意配合封鎖，Cloudflare 與 Cisco 則選擇停用：

| 公共解析服務 | 到 2026 年 12 月 28 日的做法 |
|---|---|
| Cloudflare 1.1.1.1 | 公告 2027 年 1 月 9 日起在比利時停用 |
| Cisco OpenDNS | 2026 年 12 月 17 日起在比利時停用 |
| Google Public DNS（8.8.8.8） | 繼續服務，Google 的說明頁列出比利時為依命令封鎖的地區 |

:::figure 清單封鎖與整國停用對一般網站的影響
在比利時，Google 依命令封鎖清單上的盜播網站，其他網站照常開啟。Cloudflare 從 2027 年 1 月 9 日起整個停用，只設定 1.1.1.1 的裝置連其他網站也無法開啟。
- `you` 在比利時
- `google` Google DNS
- `block` 只擋盜播網站
- `cloudflare` Cloudflare DNS
- `stop` 1/9 起停用
- `listed` 盜播網站
- `other` 其他網站
- `all` 所有網站
:::

法院要求公共解析服務也執行封鎖，理由是這樣可以補強對網路業者的封鎖。法院認定公共解析服務在技術上可以封鎖，業者也沒有證明執行成本與對服務品質的影響不合比例。每場比賽開始前 1.5 小時才啟動封鎖，用意是讓人較難事先規避。法院也認為，定位誤差只會影響在邊境一帶、又想連上清單網站的少數人。

DAZN 向比利時廣電媒體 RTBF 表示，停用是 Cloudflare 自己的選擇，DAZN 與法院都沒有這樣要求。DAZN 也說明，法院要求的是針對大規模盜播網站的封鎖，並認為盜播對消費者、體育與靠轉播權收入的球會和賽事造成重大損害。

Cloudflare 認為按國家封鎖個別網站既行不通也有嚴重問題，因為必須根本改動 1.1.1.1，會損及效能與使用者的隱私。它認同權利人防止盜版有正當利益，但認為解析服務只能封鎖整個網域、連帶影響合法的內容，也幾乎無法阻止盜版。Cloudflare 的公告寫到罰款將從 2027 年 1 月起算，早於上訴開庭，Cloudflare 因此把停用視為避免高額罰款的唯一可行選項。Cisco 的理由相近，認為全球共用的架構無法照命令做到選擇性、依地理位置又隨時更新的封鎖。

比利時多數個人使用者自動使用網路業者的解析服務，RTBF 引述比利時網路安全中心的評估，認為他們應該不致直接受到影響。Techzine 引述管理 .be 網域的 DNS Belgium，依 .be 網域的查詢粗估，約 9.4% 的比利時網路使用者用 Cloudflare 的解析服務（OpenDNS 不到 1%）。Cloudflare 的公告也寫到，有些路由器與感測器出廠時就固定使用 1.1.1.1 這類公共解析服務，持有人可能無法更改。

## 導讀觀點 {#perspective}

命令列出的三家公共解析服務，在比利時的做法分成依命令封鎖與停用兩種。我們在意的是，不論哪一種，代價都落在沒有參與這場訴訟的使用者身上。依命令封鎖時，使用者少了一個不依命令過濾的選項，被封鎖的網域裡如果有合法內容也無法開啟。停用的影響更廣，不看盜播的 1.1.1.1 使用者也要更換設定，有些人甚至不知道裝置用的是哪一家的解析服務。

不論是只封鎖清單上的網站，或在整個國家停用，業者都要先從 IP 位址判斷查詢來自哪個國家。只封鎖清單上的網站時，解析服務不回傳那些網域的 IP 位址，其他網站照常開啟。整國停用時，所有查詢都會收到錯誤回應，只設定 1.1.1.1、沒有備援的裝置連跟盜播無關的網站也無法開啟。

Google 願意配合封鎖，法院也認定技術上可行。Cloudflare 在公告裡不只談技術，也反對在公共解析服務封鎖網站。我們因此認為，停用 1.1.1.1 也包含 Cloudflare 的取捨。

Quad9 也做過類似的取捨，這家公共解析服務已在 2026 年 11 月 24 日停止服務法國的使用者（見[先前的導讀](https://anoni.net/news/2026/10/quad9-exit-france/){target="_blank"}）。Quad9 在公告裡寫到，辨認法國使用者的 IP 定位資料也可以用來只封鎖清單上的網站。它沒有這樣做，因為它認為 DNS 不該用來執行封鎖，定位也不精確、會影響其他國家的使用者。

在比利時、不確定是否正在使用 1.1.1.1 的讀者，可以在 2027 年 1 月 9 日之前用瀏覽器打開 `one.one.one.one/help`，查看「Connected to 1.1.1.1」這一項。檢查結果只代表目前的瀏覽器，路由器、電視與其他連網裝置要另外確認。顯示 Yes、又沒有使用 WARP 或 Zero Trust 的人需要更換 DNS，設定可能在路由器或公司網路。

DNS Belgium 建議改用網路業者的解析服務，並另外設定一組備援。代價是查詢改由網路業者處理，五家網路業者也要依 2025 年 3 月的命令封鎖，清單上的網站在封鎖期間一樣無法開啟。
