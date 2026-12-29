---
title: iCloud Private Relay 在 iOS 27.3 的 WebTransport 外洩回報與 27.3.1 的修補
description: 研究者回報，iOS 27.3 的 Safari 開著 iCloud Private Relay 時，使用 WebTransport 的網站又能取得真實 IP。Apple 12 月 21 日推出 iOS 27.3.1，修補一項開著 Private Relay 時網站可能取得使用者 IP 的 WebKit 問題，致謝的是回報的研究者。
date: 2026-12-24T00:00:00+08:00
slug: icloud-private-relay-ios-27-3
categories:
  - mobile
related:
  - title: VPN 的風險與選擇
    url: https://anoni.net/docs/tools/vpn-guide/
sources:
  - title: Private Relay Flaw Returns in iOS 27.3
    url: https://www.privacyguides.org/news/2026/12/15/private-relay-flaw-returns-in-ios-27-3/
    publisher: Privacy Guides
    date: 2026-12-15
  - title: IP and DNS Leaks in WebKit Affecting Proxy Browsers and Apple iCloud Private Relay
    url: https://mysk.blog/2026/08/04/webkit-proxy-icloud-private-relay-ip-leak/
    publisher: Mysk
    date: 2026-08-04
  - title: "Apple's Private Relay Leaks Your Real IP Address in Safari"
    url: https://www.privacyguides.org/news/2026/08/05/apples-private-relay-leaks-your-real-ip-address-in-safari/
    publisher: Privacy Guides
    date: 2026-08-05
  - title: About the security content of iOS 27.3.1 and iPadOS 27.3.1
    url: https://support.apple.com/en-us/150281
    publisher: Apple
    date: 2026-12-21
  - title: About the security content of iOS 27.3 and iPadOS 27.3
    url: https://support.apple.com/en-us/150141
    publisher: Apple
    date: 2026-12-14
  - title: About the security content of iOS 26.6.1 and iPadOS 26.6.1
    url: https://support.apple.com/en-us/148282
    publisher: Apple
    date: 2026-09-14
  - title: About iCloud Private Relay
    url: https://support.apple.com/en-us/102602
    publisher: Apple
  - title: Manage iCloud Private Relay for specific websites, networks or system settings
    url: https://support.apple.com/en-ie/102022
    publisher: Apple
  - title: iCloud Private Relay & Privacy
    url: https://www.apple.com/legal/privacy/data/en/icloud-relay/
    publisher: Apple
  - title: iOS and iPadOS 27 - Feature Availability
    url: https://www.apple.com/ios/feature-availability/
    publisher: Apple
  - title: How to install Tor Browser
    url: https://support.torproject.org/tormobile/tormobile-3/
    publisher: Tor Project
  - title: Free the internet. With Mullvad VPN.
    url: https://mullvad.net/en/vpn
    publisher: Mullvad
watch:
  - date: 2027-01-21
    note: 研究者或 Privacy Guides 是否確認 27.3.1 已修好 WebTransport
authors:
  - anoni-net
---

iPhone 的 Safari 開著 iCloud Private Relay（iCloud+ 付費方案的一部分）、系統更新到 iOS 27.3 的人，造訪的網站只要用 WebTransport 建立連線，就可能取得裝置的真實 IP。Apple 12 月 21 日推出 iOS 27.3.1，安全性內容頁列出一項 WebKit 的問題：開著 Private Relay 時，網站可能取得使用者的 IP 位址。致謝的正是回報這次問題的研究者，說明裡沒有寫到 WebTransport。依研究者的說法，26.6.1 到 27.2.1 沒有這個問題，26.6.1 之前的版本有 8 月揭露的外洩。

兩位研究者 12 月 14 日在 X 上回報這個問題，隱私資訊網站 Privacy Guides 隔天轉述。Privacy Guides 的文章作者用研究者自家產品 Psylo 的測試網站 `leaks.psylo.app` 自行測試，WebTransport 那一項似乎也顯示了真實 IP。

Private Relay 把 Safari 的連線分成兩層中繼，真實 IP 只交給 Apple 營運的第一層，第三方營運的第二層再產生一個臨時 IP 去連網站。Apple 的設計目標是任何一方都無法同時知道使用者是誰、造訪了哪些網站。WebTransport 是網頁跟伺服器另外開一條 HTTP/3 連線的功能。研究者 8 月的文章提到，WebKit（iOS 上的瀏覽器實際上都使用的網頁引擎）建立這條連線時不經過 Private Relay，網站收到的因此是真實 IP。

:::figure iOS 27.3 的 WebTransport 漏洞與真實 IP 外洩
Private Relay 把連線分成 Apple 與第三方營運的兩層中繼，網站只收到臨時 IP。WebTransport 建立的連線沒有經過這兩層中繼，網站收到的是真實 IP。
- `you` 你
- `relay` Private Relay
- `first` Apple
- `second` 第三方
- `site` 網站
- `flaw` WebTransport 漏洞
- `real` 真實 IP
- `temp` 臨時 IP
:::

WebTransport 在 8 月就出過同樣的問題，研究者當時公開 WebKit 有三個功能會繞過代理設定，另外兩個是 DNS 預先解析與一項 WebAuthn 登入驗證的功能。Apple 在 iOS 26.6.1 修補了開著 Private Relay 時外洩 IP 的部分，但 WebKit 建立 WebTransport 連線時仍不依照瀏覽器的代理設定。Privacy Guides 的說明是，27.3 修好了代理設定的問題，WebTransport 卻在同一次修改之後重新繞過 Private Relay。Privacy Guides 也轉述研究者的推測，可能是 Apple 程式碼裡各修一個問題的兩個分支合併時出錯。

## 導讀觀點 {#perspective}

開著 Private Relay 的人，可以更新到 27.3.1，再用前面提到的 Psylo 測試網站確認 WebTransport 那一項不再顯示真實 IP。到 12 月 23 日，我們沒有找到研究者或 Privacy Guides 確認修好的說明。27.3.1 也修補一個備份功能的漏洞，Apple 表示在 iOS 27.3 之前的版本上，這個漏洞可能已被用於針對特定對象的攻擊。

即使這次的缺口修好，Apple 列出的保護範圍也只有 Safari 的網頁連線、DNS 查詢與裝置送出的未加密流量。從 Apple 的兩份說明來看，其他 App 自己加密的連線不在這個範圍內。網路業者與第一層中繼仍會收到使用者的真實 IP，網站取得的臨時 IP 也對應到大略的地區。

Private Relay 在某些網路上需要關閉，到了不提供的地區也會自動關閉，關閉後網路業者與網站都能監看 Safari 的活動。前者例如公司、學校這類要稽核流量的網路。到 12 月 21 日，Apple 列出的可用地區有台灣、香港與澳門，清單上沒有中國大陸。

想用 Tor 的人，到 12 月 21 日 iOS 上沒有 Tor Browser，Tor Project 推薦的是開源的 Onion Browser。iOS 上的瀏覽器實際上都使用 WebKit，Onion Browser 因此無法提供跟 Tor Browser 相同的保護，8 月揭露的外洩當時也影響到它。

裝置層級的 VPN 在系統層把整台手機的流量送進加密通道，不使用瀏覽器的代理設定，研究者與 Privacy Guides 都提到 VPN 不受這幾個外洩影響。以 Mullvad 為例，流量與所有 DNS 查詢都會經加密通道先送到它的伺服器，再連往網站。從前面寫的兩層中繼推算，只經過一家 VPN 業者時，同一家就能同時看到真實 IP 與造訪的網站。Apple 把兩層交給不同業者，就是為了避開這種情況。
