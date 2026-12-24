# 晶片的位置驗證與遠端停用

範圍是出口晶片的位置回報、遠端停用或後門相關的各地政府行動與規定。第一次整理是寫導讀「美國出口晶片的位置回報與遠端停用」（`posts/2026-12-31-chip-location-verification.md`）的時候。

## 中國大陸

- 事實：國家網信辦 2025 年 7 月 31 日約談 Nvidia，要求該公司就對華銷售的 H20 算力晶片漏洞後門安全風險問題進行說明並提交相關證明材料，依據是《網絡安全法》、《數據安全法》、《個人信息保護法》
    - 照錄：「依据《网络安全法》《数据安全法》《个人信息保护法》有关规定，国家互联网信息办公室于2025年7月31日约谈了英伟达公司，要求英伟达公司就对华销售的H20算力芯片漏洞后门安全风险问题进行说明并提交相关证明材料。」
    - 通報前段照錄：「美人工智能领域专家透露，英伟达算力芯片“追踪定位”“远程关闭”技术已成熟。」這是通報轉述的說法，Nvidia 2025 年 8 月 5 日的部落格寫它的 GPU 沒有、也不應該有遠端關閉功能與後門（<https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/>）
    - 來源（二手，澎湃新聞轉載通報）：《国家网信办就H20算力芯片漏洞后门安全风险约谈英伟达公司》，<https://www.thepaper.cn/newsDetail_forward_31271551>，2025-07-31
    - 查證日期：2026-12-24
- 查不到：約談之後的調查結論。網信辦（cac.gov.cn）的原公告頁無法取得

## 東南亞（印尼、馬來西亞、新加坡、泰國）

- 事實：美國 2026 年 11 月 19 日公布並生效的暫行最終規則，要求出口、再出口或在境內移轉特定的先進晶片到印尼、馬來西亞、新加坡、泰國與巴西時需要許可，理由是轉運風險。總部或最終母公司設在美國的收貨人或最終使用者，在出口方符合申報要求時不適用。規則只及於列名管制編號的先進運算品項，不是所有晶片
    - 原文：「a license is required for exports, reexports, or transfers (in-country) to or within Indonesia, Malaysia, Singapore, Brazil, and Thailand」
    - 原文（理由）：「countries which present a higher-than-normal risk of diversion」
    - 原文（例外）：「do not apply to exports, reexports, and transfers (in-country) to an ultimate consignee or end user headquartered in, or whose ultimate parent company is headquartered in, the United States, provided the reporting requirements of new Sec. 743.10 ... are met by the exporter, reexporter, or transferor」
    - 來源：Addressing Remote Access to Advanced Semiconductors，Federal Register，91 FR 74970，<https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors>，2026-11-19，一手來源，查證日期 2026-12-24
    - 注意：意見期到 2027-01-19，之後可能修改。商務部長可以再指定其他國家

查不到：馬來西亞官方的許可規定文件，查證日期 2026-12-24

## 新加坡

- 事實：新加坡副總理 2026 年 11 月 27 日表示，政府正在接洽當地業者，了解美國收緊晶片出口管制的影響，也表示無法證實 Nvidia 停止出貨伺服器到新加坡、馬來西亞、泰國與印尼的報導
    - 原文：「We are in the process of engaging our businesses, to reach out to them to see how this impacts their businesses」
    - 來源：Singapore 'engaging' with local firms over US chip restrictions，The Korea Times（AFP），<https://koreatimes.co.kr/world/20261127/singapore-engaging-with-local-firms-over-us-chip-restrictions>，2026-11-27，二手來源，查證日期 2026-12-24
- 事實：新加坡 2025 年起訴三人，指控他們向伺服器供應商謊報設備的最終去向，伺服器可能含受美國出口規定限制的 Nvidia 晶片。三人在 3 月獲准交保，屬於指控，不是定罪
    - 原文：「A judge in Singapore granted bail to three men suspected of deceiving suppliers of server computers that may contain Nvidia chips affected by U.S. export rules」
    - 來源：Singapore grants bail for Nvidia chip smugglers in alleged $390M fraud，TechCrunch，<https://techcrunch.com/2025/03/13/singapore-grants-bail-for-nvidia-chip-smugglers-in-alleged-390m-fraud>，2025-03-13，二手來源，查證日期 2026-12-24
    - 注意：2026-12-31 的 en 版沒有引用這一條

查不到：上述起訴案在 2025 年 3 月之後的進度，查證日期 2026-12-24
