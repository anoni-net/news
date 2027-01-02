# 亞洲各地的後量子密碼遷移政策

範圍是各地政府與金融監理機關對後量子密碼（PQC）遷移的公告、指引與時程。第一次整理是寫 2026-12-07 導讀（AI 找到的格密碼攻擊與 NSA 加速後量子轉換的要求）zh-CN 版的區域段落，查證日期 2026-12-04。同一篇的 en 版區域段落用了日本、南韓與中國大陸，日本與南韓的完整條目在同一天補上。2027-01-06 導讀（NIST 停用 P-256 與 Ed25519 的新時程）的 en 版補上 JP-2。這些政策都針對機關或金融機構，沒有規定個人用戶要做什麼。

## 中國大陸

### CN-1　商用密碼標準研究院徵集新一代商用密碼算法

- 事實：商用密碼標準研究院在 2025 年 2 月 5 日發布《關於開展新一代商用密碼算法徵集活動的公告》，目的是應對量子計算的威脅，推動新一代商用密碼算法標準的制定，將面向全球陸續徵集新一代公鑰密碼算法、密碼雜湊算法與分組密碼算法，評估後遴選優勝算法開展標準化工作
- 照錄：「为应对量子计算威胁，推动新一代商用密码算法标准制定，按照密码行业标准化技术委员会工作安排，商用密码标准研究院将面向全球陆续开展新一代公钥密码算法、密码杂凑算法、分组密码算法征集活动，从安全性、性能、特点等方面组织评估，遴选出优胜算法开展标准化工作。」
- 來源：IT之家，2025-02-09 報導，<https://www.ithome.com/0/829/621.htm>（二手，公告原文沒有查到）。報導頁面日期 2025/2/9，內文寫「2 月 5 日发布」，年份由此確定為 2025
- 查證日期：2026-12-04

### CN-2　徵集的提交期（二手，未確認）

- 事實：公鑰與雜湊算法的提交期為 2025-10-09 至 2026-06-30，其中 2026-05-01 起只能更新既有提案
- 來源：IETF 125 SAAG 簡報「Introduction to the next generation commercial cryptographic algorithms program」，<https://datatracker.ietf.org/meeting/125/materials/slides-125-saag-introduction-to-the-next-generation-commercial-cryptographic-algorithms-program-01>。二手，頁面內容沒有存副本，引用前先回原文確認
- 查證日期：2026-12-04

### CN-3　對 NSA 事件與 X25519MLKEM768 的官方反應

- 查不到。國家密碼管理局官網的原始公告也沒有查到（2026-12-04）

## 香港

### HK-1　金管局的量子準備度指數與白皮書

- 事實：香港金融管理局 2026 年 7 月 27 日公布《香港銀行業量子準備度白皮書》與首次的量子準備度指數（QPI），初始分數為 10 分制的 2.3 分，代表業界處於準備的早期。調查在 2026 年初進行，約一半受訪銀行沒有正式的後量子規劃，約 68% 已有認知或進入規劃、試辦階段，32% 尚未開始。金管局的目標是在 2030 年達到整體準備度 10 分
- 照錄：「The initial QPI score is 2.3 on a 10-point scale」、「around half of the banks surveyed having no formal post-quantum planning in place」
- 來源：HKMA 新聞稿〈HKMA launches quantum preparedness whitepaper and index to support banking sector's readiness for quantum era〉，2026-07-27，<https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/>
- 查證日期：2026-12-04

### HK-2　金管局與香港科技大學的 PQC 工具包

- 事實：2026 年 11 月 2 日推出，協助銀行建立治理與責任、評估密碼暴露面、盤點密碼資產與依賴、訂定轉換優先順序與時程。工具包放在金管局網站的金融科技知識中心
- 來源：HKMA 新聞稿〈HKMA and HKUST launch PQC Toolkit to support banks' quantum preparedness〉，2026-11-02，<https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-6/>
- 查證日期：2026-12-04

## 新加坡

### SG-1　MAS 的量子網路安全風險通告

- 事實：新加坡金融管理局（MAS）在 2024 年 2 月發出通告，建議金融機構保持採用後量子密碼與量子金鑰分發的彈性，留意量子計算的發展，盤點使用中的密碼方案、找出易受攻擊而需要更換的，並評估系統能否升級
- 照錄（The Register 引 MAS）：「Leading experts forecast that cyber security risks associated with quantum will materialize in the coming decade」
- 來源：The Register，2024-02-21，<https://www.theregister.com/2024/02/21/mas_warns_quantum_computing/>（二手）。MAS 原文頁面抓取後沒有可讀內容（需要 JavaScript），沒有取得原文
- 日期與編號沒有確定：搜尋摘要寫通告日期為 2024-02-20、編號 MAS/TCRS/2024/01，但 The Register 寫「advised on Monday」，2024-02-21 往前的星期一是 2 月 19 日，兩者不一致。引用時只寫「2024 年 2 月」
- 查證日期：2026-12-04

## 台灣

- 台灣：數位發展部數位產業署與後量子資安產業聯盟（PQC-CIA）2025-04-16 發表《後量子密碼遷移指引》1.0 版（iThome <https://www.ithome.com.tw/news/168481>）。金管會 2026-06-18 發布《金融業後量子密碼遷移參考指引》，2026 至 2027 建立治理與密碼清冊，2027 至 2029 試辦與共同測試，至 2035 優先遷移高風險、高關鍵系統（聯合新聞網〈強化金融機構量子風險整備 金管會發布相關指引〉，2026-06-18，<https://udn.com/news/story/7239/9575116>，二手，指引原文沒有查。報導標題與日期 2026-12-12 補查）。對 NSA 事件的官方反應查不到
- 查證日期：2026-12-04

## 日本

### JP-1　內閣官房國家網路安全統括室的政府機關 PQC 遷移中間彙整

- 事實：內閣官房國家網路安全統括室在 2025 年 11 月 20 日公布〈政府機関等における耐量子計算機暗号（PQC）への移行について（中間とりまとめ）〉，以政府機關為對象，原則上在 2035 年前完成移轉到後量子密碼，並在 2026 年度訂定工程表（路線圖）
- 照錄：「原則2035年までにPQCに移行することを目標とする内容だ」、「原則2035年までの移行完了を目指し、2026年度に工程表（ロードマップ）を策定する」
- 來源：＠IT〈日本政府、2035年までに耐量子計算機暗号（PQC）に移行する方針　重要インフラ・民間事業者にも波及か：内閣官房国家サイバー統括室の中間とりまとめ〉，2025-12-08，<https://atmarkit.itmedia.co.jp/ait/articles/2512/08/news045.html>（二手，中間彙整原文沒有查）。公布日期 2025-11-20 照原始 HTML 以 cp932 解碼後的內文核對（「内閣官房国家サイバー統括室は2025年11月20日、」），資料目錄的純文字副本轉碼已經出錯，不能拿來核對
- 2026 年度的工程表是否已經公布：查不到。金融廳另有 PQC 報告（<https://www.fsa.go.jp/singi/pqc/houkokusyo.pdf>），只出現在搜尋結果，內容沒有查
- 對 NSA 2026-12-02 聲明的官方反應：沒有查
- 查證日期：2026-12-04

### JP-2　CRYPTREC 密碼清單 2026 年 12 月的改定

- 事實：日本數位廳、總務省與經濟產業省在 2026 年 12 月 25 日改定《電子政府採購應參照的密碼清單》（CRYPTREC 暗号リスト），其中的電子政府推薦密碼清單在現行密碼的表列出 ECDSA、EdDSA 與 ECDH，同時在後量子密碼的表列出 ML-DSA、SLH-DSA 與 ML-KEM。對象是電子政府的採購。改定日比 NIST 2026 年 12 月 30 日公布的新時程早 5 天
- 照錄：「電子政府における調達のために参照すべき暗号のリスト（CRYPTREC暗号リスト）」、「令和８年12月25日」、「デジタル庁・総務省・経済産業省」
- 照錄（電子政府推奨暗号リスト的定義）：「安全性（セキュリティ）及び実装性能が確認された暗号技術について、市場における利用実績が十分であるか今後の普及が見込まれると判断され、当該技術の利用を推奨するもののリスト。」
- 來源：CRYPTREC LS-0001-2026〈電子政府における調達のために参照すべき暗号のリスト（CRYPTREC暗号リスト）〉，2026-12-25，<https://www.cryptrec.go.jp/list/cryptrec-ls-0001-2026.pdf>（一手）
- 查不到：清單只列演算法、不列曲線，不能推論它涵蓋 P-256 或 Ed25519。CRYPTREC 對這兩種曲線的注意喚起也沒有查到
- 查證日期：2027-01-01

## 南韓

### KR-1　國家情報院的加密安全標準草案與 PQC 遷移指南

- 事實：國家情報院（NIS）與國家安全研究所在 2026 年 11 月 16 日公布加密安全標準草案與給政府機關、公共機構的 PQC 遷移指南，把處理國家機密、關鍵基礎設施等關鍵系統的遷移目標由 2035 年提前到 2031 年。兩份都是徵求機關意見的草案，最終版預計 2027 年上半年公布。標準草案依演算法訂出允許、限制與禁止使用的期間，金鑰管理指南另外在 2026 年底前公布
- 照錄：「On Nov. 16, South Korea’s National Intelligence Service (NIS) and the National Security Research Institute published draft cryptographic safety standards and a post-quantum cryptography (PQC) transition guidebook for government agencies and public institutions.」
- 照錄：「The NIS also said the government had moved its PQC target for critical systems, such as those handling state secrets and key infrastructure, from 2035 to 2031.」
- 照錄：「Final versions: Scheduled for the first half of 2027.」
- 來源：eWeek〈South Korea Moves Quantum-Safe Encryption Deadline Up to 2031〉，2026-11-20，<https://www.eweek.com/news/south-korea-post-quantum-cryptography-2031-apac/>（二手，NIS 原始公告沒有查）
- 不確定：2031 年只涵蓋關鍵系統，其餘公共部門是否仍是 2035 年，報導寫明 NIS 的公告沒有交代（「The NIS announcement does not say whether 2035 still applies to the rest of the public sector.」）。2025 年 1 月選出的 KpqC 演算法（AIMer、SMAUG-T、HAETAE 等）與 NIST 標準在草案裡的關係，報導也沒有寫，KpqC 的選出名單只來自搜尋摘要
- 查證日期：2026-12-04
