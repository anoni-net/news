# 亞洲各地 5G SA 的換卡與 SUCI

範圍是 5G SA（獨立組網）要不要換 SIM 卡，以及 SUCI（訂閱隱藏識別碼）加密的採用情形。第一次整理是寫 anoni-net/news 的台灣 5G SA 換卡條件、費用與差別（`2026-12-30-tw-5g-sa-sim-swap`）那篇的時候。中國大陸一節都是 2020 年的資料，日本與新加坡各只有一家業者。

## 中國大陸

- 事實：2020 年 5 月 13 日中國電信發布《5G SA安全增強SIM卡白皮書》，內容寫到現有 4G 卡缺少 5G 標準定義的新功能、用戶身份資料在通信過程中以明文傳輸，被解讀為 4G 用戶要換卡。中國電信 2020 年 5 月 14 日對媒體回應，現有 4G 用戶不必換卡，換成 5G 手機就能在 5G 訊號已覆蓋的區域使用 5G 業務
    - 照錄：「中国电信现有4G用户无需换卡，只要更换成5G手机就能在5G信号已覆盖的区域使用5G业务。」
    - 來源：5G无需换卡！三大运营商都回应了！，鳳凰網財經，2020-05-14，<https://finance.ifeng.com/c/7wTCNaPSgpE>，查證日期 2026-12-22
- 事實：三大業者在 2019 年 6 月 6 日工信部發 5G 牌照時，宣布「不换卡，不换号，就可开通 5G 服务」的策略。中國聯通終端公司副總經理說 5G 卡「丝毫不会决定现有的 4G 卡必须要换这件事情」，中國電信的回應則說 5G 卡「主要面向有更高安全需求的行业应用场景」
    - 來源：用 5G，你不一定非要换卡，虎嗅（愛范兒經授權發布），2020-05-15，<https://www.ifanr.com/1336913>，查證日期 2026-12-22。二手轉載，虎嗅原文 <https://www.huxiu.com/article/356671.html> 未另外核對
- 查不到：中國移動的換卡政策、三家目前是否採用 SUCI 加密、SA 現行是否要換卡的官方現況。以上都是 2020 年的說法，不寫成現況（查證日期 2026-12-22）

## 日本

- 事實：NTT docomo 的 5G SA 服務要看 SIM 卡（docomo UIM 卡）的版本。Android 手機可以用 Ver.6、Ver.7、ahamo 的 UIM 卡或 eSIM，iPhone 與 iPad 要用 Ver.7 的 UIM 卡或 eSIM，系統要 iOS 18.0、iPadOS 18.0 以上。只限 docomo，不代表日本其他業者
    - 照錄（Android 手機與數據通訊產品）：「5G SAサービスのご利用にはVer.6、Ver.7、ahamoのドコモUIMカード、またはeSIMが必要です。」
    - 照錄（iPhone、iPad）：「5G SAサービスのご利用にはVer.7のドコモUIMカードまたはeSIMが必要です。」
    - 照錄（iPhone、iPad）：「5G SAサービスのご利用にはソフトウェアバージョンをiOS 18.0以上、iPad OS 18.0以上にアップデートする必要があります。」
    - 來源（一手）：5G | 通信・エリア | NTTドコモ，<https://www.docomo.ne.jp/special_contents/change/5g/service>，頁面沒有日期
    - 查證日期：2026-12-22
- 推論：已經持有符合版本的 UIM 卡或 eSIM 的 docomo 用戶，不必為了 5G SA 換卡。頁面沒有直接寫這一句
- 查不到：docomo 5G SA 的 SUCI 採用哪種保護方案。月費只有搜尋摘要，沒有在官方頁面核對，不引用

## 新加坡

- 事實：Singtel 的 5G+ 常見問題列出取得完整 5G+ 體驗的三個步驟，分別是使用支援 5G SA 的手機、使用 5G SIM 卡或 eSIM、在手機開啟 5G SA 設定。還在用 4G SIM 卡的用戶可以在自助服務機換成 5G SIM 卡，或在 MySingtel app 換成 5G+ eSIM。這一題的對象是 5G+ Enhanced 與 5G+ Priority 資費的用戶，只限 Singtel，不代表新加坡其他業者
    - 照錄：「Use a 5G Standalone (SA) ready handset」
    - 照錄：「Have a 5G SIM or eSIM. If you’re still using a 4G SIM card, simply swap to a 5G SIM card at our Self-serve kiosk near you or change to 5G+ eSIM via MySingtel app.」
    - 照錄：「Turn on 5G SA settings with our step by step guide.」
    - 來源（一手）：Singtel 5G+ Frequently Asked Questions，Singtel，<https://www.singtel.com/personal/products-services/mobile/5g-plus/faq>，頁面沒有日期
    - 查證日期：2026-12-22
- 查不到：換卡的費用，以及 Singtel 的 SUCI 採用哪種保護方案。2021 年新聞稿的內容只有搜尋摘要，不引用
