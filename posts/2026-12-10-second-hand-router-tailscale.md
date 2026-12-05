---
title: 二手 5G 路由器裡登入他人 Tailscale 網路的設定
description: 一位研究者在部落格寫到，他買的二手 5G 路由器到貨時已經登入別人的 Tailscale 網路，設定上讓對方有機會經由它上網、連進他家的區域網路。是否有人實際用過，作者自己也不知道。內容只有作者單方的紀錄。依作者的判斷，出廠重設應該能清掉別人的登入，韌體內建的客戶端程式卻無法清除。用過這類服務的人賣出設備之前，也要把設備從自己的帳號移除。
date: 2026-12-10T00:00:00+08:00
slug: second-hand-router-tailscale
categories: [security]
sources:
  - title: My second-hand 5G router came with a Tailscale backdoor named after me
    url: https://blog.euhe.eu/posts/second-hand-router-backdoor/
    publisher: euhe.eu
    date: 2026-12-05
  - title: My second-hand 5G router came with a Tailscale backdoor named after me
    url: https://news.ycombinator.com/item?id=50772179
    publisher: Hacker News
    date: 2026-12-05
  - title: Exit nodes
    url: https://tailscale.com/docs/features/exit-nodes
    publisher: Tailscale
  - title: Subnet routers
    url: https://tailscale.com/docs/features/subnet-routers
    publisher: Tailscale
  - title: Key expiry
    url: https://tailscale.com/docs/features/access-control/key-expiry
    publisher: Tailscale
  - title: Tailscale CLI
    url: https://tailscale.com/docs/reference/tailscale-cli
    publisher: Tailscale
  - title: Remove a device
    url: https://tailscale.com/docs/features/access-control/device-management/how-to/remove
    publisher: Tailscale
  - title: Arcadyan / Astoria AW1000
    url: https://openwrt.org/toh/arcadyan/astoria/aw1000
    publisher: OpenWrt Wiki
authors:
  - anoni-net
watch:
  - date: 2027-01-06
    note: 原文有沒有更新或更正，Telstra、Arcadyan 或 Tailscale 有沒有公開回應，OpenWrt 是否開始支援 AW1000 Ultra
---

一位研究者 12 月 5 日在部落格寫到，他買的二手 5G 路由器到貨時已經登入一個陌生人的 Tailscale 網路，設定上讓那個網路裡的裝置有機會經由它上網、連進他家的區域網路。依作者的判斷，這台的出廠重設應該能清掉別人的登入，韌體內建的客戶端程式卻無法清除。用過這類遠端連線服務的人，賣出設備之前也要把設備從自己的帳號移除。紀錄只來自作者一人、沒有附截圖，Hacker News 討論區有人質疑內容的真實性，作者在討論串回覆內容屬實。

Tailscale 是把多台裝置連成私人網路（tailnet）的 VPN 服務，依作者從路由器讀出的設定，這台路由器被設成出口節點。出口節點讓網路裡的其他裝置經由它上網，作者寫那些流量會從他的 SIM 卡與行動網路的 IP 送出。路由器也被設成子網路由，經過核准之後，那些裝置就能連到作者家裡的其他設備。連線還設成不會因為金鑰到期而自動斷線，Tailscale 預設每 180 天要重新驗證一次。

作者認為 Tailscale 是賣家加上的，依據是路由器在網路裡的名稱被改成帶著他的姓氏，加入的日期也跟作者第一次向賣家詢問是同一天。賣家在回信中反問是什麼 Tailscale，也說那不是他的電子郵件。有沒有人實際用過這條連線，作者寫自己不知道，只有網路的擁有者能從 Tailscale 那一端查到。

路由器原本是澳洲電信商 Telstra 的 5G Modem 2（Arcadyan AW1000 Ultra），原文裡寫這款機器在二手市場常被裝上改過的韌體轉賣。韌體裡還有一個不需密碼就能取得最高權限的遠端登入服務（telnet），作者依防火牆規則判斷 tailnet 裡的人能直接連進來控制整台路由器。他也寫分不清哪些問題是賣家加的、哪些是改裝韌體原本就有的。

## 導讀觀點 {#perspective}

路由器位在家中所有裝置與網際網路之間，上面的遠端連線服務一旦由別人掌握，對方就有機會從家中網路的內側連到每一台設備。依作者的描述，Tailscale 程式內建在這款機器韌體裡不能改動的一塊，出廠重設之後仍在。登入資料存在另一塊可以寫入的區域，作者判斷重設應該會清掉。開機啟動 telnet 的設定同樣放在不能改動的那一塊，重設可能也無法清除 telnet。

作者給同款機器的買家列了一組用指令列檢查的步驟。發現登入的是別人的帳號時，他建議先保存設定的輸出，再登出、停用 Tailscale 與 telnet、更改管理者密碼。他也寫這些步驟只關掉他注意到的入口，真正的解法是換掉韌體。有些路由器可以換成 OpenWrt 這類開源韌體，但 AW1000 Ultra 到 12 月 6 日不在 OpenWrt 的支援範圍，作者也提醒這台更換韌體失敗時可能無法開機。

買方登出之後，路由器要重新驗證才能再連上那個 tailnet。節點要從 tailnet 移除則只有對方的管理者能操作，買方能做的是切斷自己這一端。從管理頁面移除的裝置會立刻失去連線，只解除安裝客戶端則不會讓裝置離開 tailnet。照這點推想，用過 Tailscale 的人賣出設備之前要先移除它，否則沒重設就賣出的設備可能讓買方連進賣方的 tailnet。

裝過來路不明韌體的二手路由器，韌體可能被改過，一般使用者也無法自行檢查。因此不建議直接把它當成家裡的主要路由器。打算自行換成開源韌體的人，買之前可以先查 OpenWrt 的支援清單。
