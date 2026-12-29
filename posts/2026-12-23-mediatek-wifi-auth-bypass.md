---
title: MediaTek 閉源 Wi-Fi 驅動 mt_wifi 的認證繞過與修補現況
description: 研究者在自己的路由器上實測，MediaTek 閉源 Wi-Fi 驅動 mt_wifi 的漏洞讓訊號範圍內不知道密碼的裝置也能加入 WPA2 網路與只開 WPA3 的網路。這個驅動裝在不少路由器的原廠韌體裡，問題出在路由器端。到 12 月 21 日，GL.iNet 先替 MT6000 等機型發布修補，研究者重測後認為只修了一部分。
date: 2026-12-23T00:00:00+08:00
slug: mediatek-wifi-auth-bypass
categories: [security]
sources:
  - title: "MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more"
    url: https://www.openwall.com/lists/oss-security/2026/12/12/5
    publisher: oss-security
    date: 2026-12-12
  - title: "SAEnguine: Wifi Auth Bypass (and more) on Mediatek Routers"
    url: https://subjective.work/blog/saenguine/en.html
    publisher: subjective.work
    date: 2026-12-12
  - title: "PiSKuit: WPA2/WPA3 Bypasses (and more) on GL.iNet's Fixed Mediatek Driver"
    url: https://subjective.work/blog/piskuit/en.html
    publisher: subjective.work
    date: 2026-12-18
  - title: Wifi auth bypass and other vulnerabilities in the Mediatek Wifi driver
    url: https://forum.gl-inet.com/t/wifi-auth-bypass-and-other-vulnerabilities-in-the-mediatek-wifi-driver/73842
    publisher: GL.iNet Forum
    date: 2026-12-12
  - title: "Re: MediaTek mt_wifi AP driver: WPA2/WPA3 authentication bypass, SAE key recovery, pre-auth DoS, and more"
    url: https://www.openwall.com/lists/oss-security/2026/12/14/1
    publisher: oss-security
    date: 2026-12-14
  - title: December 2026 MediaTek Security Bulletin
    url: https://corp.mediatek.com/product-security-bulletin/December-2026
    publisher: MediaTek
    date: 2026-12-18
  - title: "Security Advisory: Multiple Vulnerabilities in MediaTek SAEnguine mt_wifi Wireless Driver"
    url: https://www.tp-link.com/us/support/faq/5441/
    publisher: TP-Link
    date: 2026-12-19
  - title: MediaTek の Wi-Fi ドライバーの脆弱性「SAEnguine」についてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/12/17/015201
    publisher: piyolog
    date: 2026-12-17
authors:
  - anoni-net
watch:
  - date: 2027-01-06
    note: MediaTek 12 月公告新增的 CVE-2027-20593 到 20601 是否對應研究者公開的 mt_wifi 漏洞，GL.iNet 是否完成驗證 MediaTek 的修補並發布 X3000、XE3000、MT300N-V2 的修補版，TP-Link 的公告有沒有補上受影響機型與修補版韌體，ASUS、Xiaomi、Cudy 有沒有公告或韌體更新
---

路由器原廠韌體裡負責 Wi-Fi 登入的驅動程式出問題時，換一組密碼也無法阻止陌生人連進家裡的網路。一位研究者 12 月 12 日公開 MediaTek 閉源存取點（AP，路由器發出 Wi-Fi 訊號的那一端）驅動 mt_wifi 的一批漏洞。他在自己的路由器上實測，訊號範圍內不知道密碼的裝置可以加入 WPA2 網路與只開 WPA3 的網路，路由器也不必開啟 WPS（用按鈕或 PIN 碼快速連線的功能）。攻擊者必須在路由器的 Wi-Fi 訊號範圍內，問題也只在路由器端，手機與筆電等連上網路的裝置不必為此更新。

:::figure mt_wifi 漏洞與不需密碼的陌生裝置
你的裝置要輸入密碼才能連上路由器，但研究者在採用 mt_wifi 的路由器上實測，訊號範圍內的陌生裝置不知道密碼也能加入網路。更換密碼無法阻止這個漏洞。
- `yours` 你的裝置
- `password` 輸入密碼
- `stranger` 陌生裝置
- `none` 不需密碼
- `router` 路由器漏洞
- `home` 家裡的網路
:::

受影響的是用 MediaTek 晶片、原廠韌體又採用 mt_wifi 的路由器，研究者讀過 GL.iNet、ASUS、Xiaomi、TP-Link、Cudy 等品牌的韌體，提到這些品牌都有部分機型採用。他的實機測試只用了自己的一台 GL.iNet 路由器。廠商之中只有 GL.iNet 的員工在官方論壇列出受影響機型（各品牌的處理狀況見下表）。

| 機型或品牌 | 到 12 月 21 日的狀況 |
|---|---|
| GL.iNet MT6000（Flint 2） | 受影響，12 月 18 日發布修補版 4.11.5，研究者重測後認為只擋住一部分 |
| GL.iNet MT3000（Beryl AX） | 受影響，修補版的下載頁在 MT6000 之後補上 |
| GL.iNet X3000（Spitz AX）、XE3000（Puli AX）、MT300N-V2（Mango） | 受影響，還沒有修補版的消息 |
| GL.iNet Flint 4、Slate 7 Pro 等較新的機型 | GL.iNet 員工認為應該不受影響 |
| TP-Link | 12 月 19 日的公告寫正在評估哪些產品受影響 |
| ASUS、Xiaomi、Cudy | 到 12 月 22 日，公告頁還沒有相關公告 |

研究者在 4.11.5 發布當天重測，多數公開的攻擊已經無效。提供 WPA2 的網路（只開 WPA2 或 WPA2 與 WPA3 混用）仍能無需密碼加入。只開 WPA3 的網路在他的測試中仍能借用其他裝置先前的 WPA3 登入紀錄加入，但條件比之前嚴苛得多。訊號範圍內的人也仍能讓路由器重新開機或停止回應。

MT6000 與 MT3000 的使用者另有 GL.iNet 提供的 op25 版韌體可以選，它以開源路由器系統 OpenWrt 為基礎，Wi-Fi 改用開源驅動 mt76。GL.iNet 目前評估 op25 不受影響。

MediaTek 12 月 18 日更新當月的安全公告，新增九筆 wlan 漏洞，類型包含認證繞過與可預測的亂數。類型與研究者公開的項目相近，但公告沒有寫兩者的關係。GL.iNet 員工 12 月 21 日在論壇提到 MediaTek 最近提供了修補，GL.iNet 正在驗證。

TP-Link 的使用者可以留意公告之後補上的機型與韌體，公告寫到取得 MediaTek 的修補之後會發布韌體更新。其他品牌的使用者可以留意自家機型的韌體更新說明，說明未提及也不能當成不受影響。

## 導讀觀點 {#perspective}

研究者提到 mt_wifi 跟開源驅動 mt76 不同，Wi-Fi 的認證與四次交握（連線時用密碼協商出加密金鑰的步驟）都由驅動在系統核心裡處理，不交給開源程式 hostapd。他公開的登入漏洞就出在驅動的這段程式，最嚴重的一項讓不知道密碼的裝置繞過驗證完成交握。連上之後，那台裝置會取得網路位址，能跟路由器雙向傳輸。研究者的描述裡，他公開時的韌體上換更強的密碼、改成只開 WPA3、關掉 WPS 都無法阻止。

閉源驅動的修補要由 MediaTek 交給路由器廠商、再由廠商編進各機型的韌體，中間任何一環沒做，使用者的路由器就不會有修正。研究者提到，MediaTek 先前已在原始碼修補的一項漏洞，他查看的舊版驅動（7.6.x）韌體不論哪一家都沒有收進去。他比對後認為，GL.iNet 的 4.11.5 多半取自社群在他公開隔天發布的修補檔，修補檔錯的地方也跟著錯。GL.iNet 也提到 4.11.5 整合了社群的修補。

換成使用 mt76 的韌體，避開的是 mt_wifi 這批問題，研究者與 GL.iNet 都認為 mt76 不受這批認證繞過影響。研究者公開的登入手法在 hostapd 上都無效，他另外從程式碼與測試環境發現 OpenWrt 的 hostapd 有一處能讓已連線的裝置斷線，這項沒有在實機驗證。Wi-Fi 晶片上執行的韌體仍是 MediaTek 的閉源程式，研究者也在晶片韌體裡找到問題，oss-security 郵件列表上回信的人則寫到沒有核對 OpenWrt 內附的版本是否受影響。

GL.iNet 的更新說明寫 4.11.5 修補了 mt_wifi 的漏洞，研究者重測後認為只修了一部分，12 月 18 日在論壇勸人不要安裝 4.11.5。另一位論壇使用者回應，4.11.5 已經擋住研究者列出的多項攻擊，停在 4.11.4 等於讓這些漏洞繼續開著。GL.iNet 員工 12 月 19 日在論壇只提到正在重新檢視測試腳本，腳本看來更新過，已經不是原本的攻擊手法。研究者的建議沒有變，仍是盡快換成 OpenWrt 這類使用開源驅動的韌體，留在原廠韌體的人則可以留意 GL.iNet 驗證完 MediaTek 的修補之後推出的下一個版本。

換韌體也有代價，GL.iNet 員工 12 月 21 日提到 mt76 的無線效能還有一點不足，覺得效能夠用的人可以試用 op25。研究者另外提到 op25 還沒修補他在 GL.iNet 韌體裡找到的另一個漏洞，那個漏洞出在 GL.iNet 處理連線裝置名稱的程式，跟 Wi-Fi 驅動無關。論壇上也有使用者回報改用之後少了 EasyMesh（多台路由器組成同一個 Wi-Fi 網路的功能）等原廠功能、穿牆的訊號變弱。
