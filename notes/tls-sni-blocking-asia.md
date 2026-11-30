# 亞洲的 TLS 與 SNI 封鎖量測

範圍是亞洲各地依 SNI（建立 TLS 連線時以明文送出的網站名稱）或 TLS 交握攔截連線的量測報告，以及審查設備位在網路的哪個位置。第一次整理是寫 anoni-net/news 的 OONI Probe TLS Middlebox 實驗那篇（2026-11-20），查證日期 2026-11-15。

量測報告都有年份，只代表當時的網路狀況，引用時寫出資料年份。

## 印度

### IN-1　OONI 與 CIS 的 TLS 封鎖報告（2020）

- 事實：OONI 與印度 Centre for Internet & Society（CIS）在 ACT Fibernet、Bharti Airtel、Reliance Jio 三家 ISP 的網路上做實驗，在 Bharti Airtel 與 Reliance Jio 都記錄到依 SNI 的封鎖。Reliance Jio 另外會依 TLS 交握涉及的網頁伺服器封鎖
    - 照錄：「We recorded SNI-based blocking on both Bharti Airtel and Reliance Jio.」
    - 照錄：「We also discovered that Reliance Jio blocks TLS traffic not just based on the SNI value, but also on the web server involved with the TLS handshake.」
- 事實：報告寫到印度的網站封鎖由政府機關依《資訊科技法》（Information Technology Act）第 69A 條與第 79 條命令 ISP 執行，政府沒有給技術規格，各家 ISP 自行決定封鎖方式。依第 69A 條發布的規則要求 ISP 對部分封鎖命令保密
    - 照錄：「State authorities draw these powers from Section 69A and Section 79 of the Information Technology (IT) Act. Since there are no technical specifications given by the government, each ISP is at the liberty to adopt their own method of blocking websites.」
    - 照錄：「regulations notified under Section 69A require ISPs to maintain confidentiality over certain website blocking orders.」
- 事實：報告引用一份以 OONI 資料研究印度一個邦的審查的研究，結論是封鎖的差異主要在 ISP 之間，不在地區之間
    - 照錄：「website blocking within the country varies primarily from ISP to ISP, rather than from region to region」
- 文件：Investigating TLS blocking in India，OONI，<https://ooni.org/post/2020-tls-blocking-india/>，2020-07-08
- 一手（OONI 與 CIS 的報告），查證日期 2026-11-15

## 中國、巴基斯坦、哈薩克

下面三條出自同一篇論文，寫 anoni-net/news 的 CircumVolve 那篇（2026-11-27）時補上。論文是作者團隊在四國資料中心 VPS 上的實測，各國審查的背景描述另外引用其他文獻，引用的文獻沒有讀過。

- 文件：CircumVolve: Automated Discovery of Censorship Evasion Strategies Using Large Language Models，GFW Report（ACM CCS 2026 論文），<https://gfw.report/publications/ccs26/en/>，2026-11-16
- 查證日期 2026-11-22

### CN-1　中國的 QUIC SNI 檢查（2024 年 4 月起）

- 事實：論文寫到中國自 2024 年 4 月起大規模解密 QUIC 連線的第一個封包並檢查其中的 SNI。依論文的描述，中國的做法混合旁路（on-path）與在路徑上（in-path）兩種，含有被封鎖 SNI 的封包會放行，之後同一組位址與連接埠的封包會被丟棄
    - 照錄：「China began decrypting and inspecting the SNI field of QUIC connections at scale in April 2024」
    - 照錄：「China's mechanism is a hybrid of on-path and in-path systems where the offending packet is allowed through, but subsequent packets on the same three-tuple (srcIP, dstIP, dstPort) are dropped.」
- 事實：論文在中國測試了五種協定（DNS、QUIC、HTTP、TLS、TCP/IP），HTTP 的部分把中國的審查設備描述成旁路注入重設封包（TCP RST）的方式
    - 照錄：「on-path resetters (e.g., China's GFW) observe traffic passively. When they detect forbidden content, they race to inject TCP RST packets to both sides of the connection.」
- 一手（論文的實測與描述），2024 年 4 月的時間點是論文引用的先前研究（論文參考文獻 [81]，未讀）

### PK-1　巴基斯坦的 QUIC SNI 與 HTTP 封鎖

- 事實：論文把巴基斯坦與哈薩克描述成中國審查設備的進口國，兩國都依 SNI 封鎖 QUIC 連線，設備位在路徑上，丟棄含有被封鎖 SNI 的 QUIC 封包，之後持續封鎖該連線
    - 照錄：「Kazakhstan and Pakistan [3], both consumers of China's censorship equipment exports, also deploy SNI-based QUIC connection blocking. Kazakhstan and Pakistan operate with in-path capabilities: they drop QUIC Initial packets containing forbidden SNIs, followed by residual blocking of the connection.」
    - 設備來源是二手：論文引用參考文獻 [3]「The Internet Coup: A Technical Analysis on How a Chinese Company is Exporting The Great Firewall to Autocratic Regimes」（2025-09），未讀
- 事實：HTTP 的部分，論文把巴基斯坦與伊朗的設備描述成在路徑上，偵測到被封鎖的 Host 標頭就丟棄封包並注入偽造的 TCP 重設封包
    - 照錄：「In-path middleboxes (e.g., in Iran and Pakistan) block connections immediately upon detecting a forbidden Host header; they drop the offending packets and inject forged TCP resets」
- 事實：論文在巴基斯坦測試了四種協定（QUIC、HTTP、TLS、TCP/IP）。各國對個別策略的結果不寫進筆記，等於標出哪一國的設備較弱（安全寫作）
- 一手（論文的實測與描述），設備來源見上方的二手標示

### KZ-1　哈薩克的 QUIC 與 TLS SNI 封鎖

- 事實：論文在哈薩克只測試了 QUIC 與 TLS 兩種協定，QUIC 依 SNI 封鎖的方式與巴基斯坦相同（見 PK-1 的照錄）
- 一手（論文的實測與描述）

## 中國與烏茲別克（USENIX Security 2025 論文）

下面兩條出自同一篇論文，寫 anoni-net/news 的 QUIC SNI 偽造封包那篇（2026-12-03）時補上。

- 文件：Exposing and Circumventing SNI-based QUIC Censorship of the Great Firewall of China，GFW Report（USENIX Security 2025 論文），<https://gfw.report/publications/usenixsecurity25/en/>，2025-07-31
- 查證日期 2026-11-30

### CN-2　依 SNI 封鎖 QUIC 的國家（到 2025 年 6 月）

- 事實：論文作者認為，到 2025 年 6 月為止，中國是第一個、也是唯一依 SNI 封鎖 QUIC 連線的國家，起點是 2024 年 4 月。哈薩克與巴基斯坦的情況見 PK-1、KZ-1（2026 年的論文）
    - 照錄：「To our best knowledge, China initiated the blocking of QUIC connections based on the SNI field in April 2024, making it the first and only country being able to do so as of June 2025.」
- 一手（論文作者的判斷）

### UZ-1　烏茲別克封鎖帶 ECH 的 QUIC 連線（2024 年 12 月）

- 事實：論文寫到烏茲別克在 2024 年 12 月封鎖帶有 ECH（Encrypted Client Hello）擴充的 QUIC 連線
    - 照錄：「In December 2024, Uzbekistan blocked QUIC connections with Encrypted Client Hello (ECH) extensions [16].」
- 二手：論文引用參考文獻 [16]，是 NTC Party 論壇 2024 年 12 月的一則回報（「QUIC streams with encrypted_client_hello extensions in QUIC initials are being blocked in Uzbekistan」，<https://ntc.party/t/13953>），回報本身沒有讀

## 印度、伊朗、哈薩克的 HTTP/3 量測（2021）

- 文件：Measuring HTTP/3 censorship with OONI Probe，OONI，<https://ooni.org/post/2022-http3-measurements-paper/>，2022-01-19。量測從 2021 年初開始，用 OONI Probe 的研究工具 urlgetter
- 一手（OONI 的量測報告），查證日期 2026-11-30。資料年份是 2021，只代表當時受測網路的狀況

### HTTP3-1　哈薩克與印度兩個網路沒有發現 HTTP/3 審查

- 事實：哈薩克的一個觀測點（VPN，AS9198）與印度的兩個網路（AS14061、AS38266）沒有發現 HTTP/3 審查
    - 照錄：「There was no indication of any HTTP/3 censorship at the vantage points in AS9198 (Kazakhstan), AS14061 and AS38266 (India).」
- 事實：印度另一個網路（AS55836）的 HTTP/3 受到 IP 封鎖的附帶影響，約 12% 的 HTTP/3 與 15% 的 HTTPS 請求失敗
    - 照錄：「In China (AS45090) and India (AS55836), we observed HTTP/3 impairment due to IP-blocklisting.」
- 同一節另有涉及繞過的結果，不收錄

### HTTP3-2　伊朗一個網路針對 HTTP/3 的封鎖

- 事實：伊朗 AS62442 有一種對 HTTP/3 與 HTTPS 處理方式不同的封鎖，作者推測是針對 UDP 端點的過濾
    - 照錄：「In Iran (AS62442), we identified the use of a blocking method which targets HTTP/3 traffic differently than HTTPS traffic. We assume that it is in fact a UDP endpoint filter.」

## 台灣、日本、新加坡、香港、南韓

- 查不到 OONI 針對這幾個地方的 TLS 中間設備（middlebox）專門報告（2026-11-15）

## 待查

- 中國大陸的區域性 SNI 審查：gfw.report 的「A Wall Behind A Wall: Emerging Regional Censorship in China」（IEEE S&P 2025），<https://gfw.report/publications/sp25/en>。只讀過搜尋摘要，沒有讀全文，引用前要讀原文（2026-11-15）
- 伊朗：OONI「Measuring SNI based blocking in Iran」（2020），<https://ooni.org/post/2020-iran-sni-blocking/>。只知道標題，沒有讀內文（2026-11-15）

## 中國的 QUIC SNI 封鎖清單與副作用（2026-12-03 補）

### CN-3　USENIX Security 2025 論文的清單規模與副作用

- 事實：論文的三個中國觀測點都觀察到 QUIC SNI 封鎖，QUIC 封鎖清單的網域數量約為 DNS 封鎖清單的 60%，清單裡有不少網域本身不支援 QUIC
    - 照錄：「blocklist is roughly 60% of the size of the DNS blocklist in terms of number of domains」、「a large number of these domains do not even support QUIC」
- 事實：論文指出同一機制可被用來封鎖中國境內任意主機與境外之間的 UDP 流量，作者已向相關方通報。論文引用 Cloudflare 2024 年的估計，QUIC 占全球網頁請求 30% 以上
- 文件：Exposing and Circumventing SNI-based QUIC Censorship of the Great Firewall of China，GFW Report，<https://gfw.report/publications/usenixsecurity25/en/>，2025-07-31
- 一手（論文的描述與測量），查證日期 2026-11-30（取自該篇導讀的資料蒐集）
