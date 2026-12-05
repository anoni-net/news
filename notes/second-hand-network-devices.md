# 二手網路設備的官方指引與研究

範圍是買賣二手路由器這類網路設備時，各地主管機關或電腦緊急應變中心有沒有公開的指引，以及談前手資料殘留的研究。第一次整理是寫 anoni-net/news 二手 5G 路由器與 Tailscale 那篇的時候，查證日期 2026-12-06。英國不在亞洲，列在最後當對照。

## 台灣

- 查不到：數位發展部、資安署、TWCERT/CC 與刑事警察局針對二手路由器，或出售前清除設備的公開指引（2026-12-06 查）
- 事實（間接來源）：ESET 2023 年實際分析的 16 台二手企業路由器裡，有 9 台揭露完整的設定資料，這 9 台都含有 IPsec/VPN 憑證或雜湊密碼這類機密資訊。範圍限於思科 ASA 5500、Fortinet FortiGate 與 Juniper SRX 系列的企業設備。查證日期 2026-12-06
    - 照錄：「在真正執行分析的16臺二手路由器中，有9臺（56.25%）揭露了完整的配置資料，可用來取得先前用戶的機密資訊，例如它們全都含有一個或多個機密資訊，包括IPsec/VPN憑證，或是雜湊密碼」
    - 來源（間接來源）：ESET分析二手企業路由器，有56%仍含有前任用戶的配置與資料，iThome，<https://www.ithome.com.tw/news/156547>，2023-04-25。ESET 的原文頁面在查證時回應 404，沒有取得一手來源
- 事實：華碩與 TP-Link 的台灣說明頁都有出廠重設的步驟，華碩的頁面寫還原後全部設定都會清除，包括上網設定與無線網路帳密。範圍是兩家的一般無線路由器。查證日期 2026-12-06
    - 來源：華碩 FAQ 1039078（<https://www.asus.com/tw/support/FAQ/1039078>）、TP-Link FAQ 497（<https://www.tp-link.com/tw/faq-497.html>），頁面日期沒有記錄

## 香港

- 事實：HKCERT 2015 年的家用路由器保安調查，對使用者的建議包括更改出廠帳戶密碼、關閉不常用或不必要的服務（例子含 VPN），以及沒有足夠知識時不要安裝開放源碼的韌體。範圍是家用路由器的出廠設定與多餘的服務，沒有談二手路由器或出售前的重設。查證日期 2026-12-06
    - 照錄：「更改路由器的出廠帳戶密碼，檢查出廠設定是否安全。」
    - 照錄：「請關閉所有不常用或不必要的服務（如檔案傳輸，虛擬私人網絡，網頁伺服等）。」
    - 照錄：「在沒有足夠知識下，請不要安裝開放源碼組織所提供的靱體。」
    - 來源：香港家用路由器的保安問題，HKCERT，<https://www.hkcert.org/tc/blog/security-of-hong-kong-home-routers>，2015-05-29。英文版頁面沒有查證
- 事實：同一篇調研提到 DD-WRT 的某些版本預設向網際網路開啟 Telnet 或 SSH。查證日期 2026-12-06
    - 照錄：「DD-WRT 的某些版本預設向互聯網開啟 TCP 23 (Telnet) 或 TCP 22 (SSH)。」
    - 來源：同上
- 事實：HKCERT 的智能設備購買及安裝小貼士談選購與安裝，建議包括關閉路由器的 UPnP、管理介面不向網際網路開放，沒有二手或出售前重設的段落。查證日期 2026-12-06
    - 來源：智能設備購買及安裝小貼士，HKCERT，<https://www.hkcert.org/tc/blog/buying-and-installing-tips-for-smart-device>，2017-09-18
- 查不到：二手路由器的專門指引（2026-12-06 查）

## 新加坡、日本

- 查不到：CSA、IPA、JPCERT/CC 與總務省針對二手路由器的官方頁面，各搜尋一次（2026-12-06 查）
- 二手：日本媒體 2023 年 4 月的報導轉述的是同一份 ESET 研究，頁面沒有開啟確認

## 中國大陸

- 查不到：針對二手網路設備重設的官方指引（2026-12-06 查）

## 英國（對照）

- 事實：NCSC 的二手設備指引建議買到二手設備之後先清除資料或執行出廠重設，賣出前也要清除。範圍以手機與平板為主。查證日期 2026-12-06
    - 照錄：「Once you've received your second-hand device, it's a good idea to erase all the personal data on it, or perform a 'factory reset'」
    - 照錄：「This guidance is focussed on erasing the data on smartphones and tablets」
    - 來源：Buying, selling and donating second-hand devices，National Cyber Security Centre，<https://www.ncsc.gov.uk/guidance/buying-selling-second-hand-devices>，2020-12-28 發布，2022-11-07 檢視
