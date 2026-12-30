---
title: Nextcloud Office 桌面版的離線編輯與授權爭議
description: Nextcloud 11 月 13 日開放下載免費開源的 Nextcloud Office 桌面版。不連網也能編輯電腦裡的文件，需要協作時再連上 Nextcloud。到 11 月 30 日，macOS 只有 Apple Silicon 的版本。編輯器 Euro-Office 是 ONLYOFFICE 的分支，Nextcloud 與 ONLYOFFICE 對授權條款的解讀不同。
date: 2026-12-02T00:00:00+08:00
slug: nextcloud-office-desktop
categories: [civil-society]
sources:
  - title: Euro-Office comes to your desktop with the Nextcloud Office Desktop app
    url: https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/
    publisher: Nextcloud
    date: 2026-11-13
  - title: Euro-Office
    url: https://github.com/Euro-Office
    publisher: GitHub
  - title: Euro-Office/DesktopEditors
    url: https://github.com/Euro-Office/DesktopEditors
    publisher: GitHub
  - title: ONLYOFFICE flags license violations in “Euro-Office” project by Nextcloud and IONOS
    url: https://www.onlyoffice.com/blog/2026/03/onlyoffice-flags-license-violations-in-euro-office-project-by-nextcloud-and-ionos
    publisher: ONLYOFFICE
    date: 2026-03-30
  - title: "Euro-Office: License compliance and what open source means"
    url: https://nextcloud.com/blog/euro-office-license-compliance-and-what-open-source-means/
    publisher: Nextcloud
    date: 2026-04-17
  - title: Your guide to the ONLYOFFICE license and Trademark Policy
    url: https://www.onlyoffice.com/blog/2026/05/onlyoffice-license-and-trademark-policy
    publisher: ONLYOFFICE
    date: 2026-05-20
  - title: Open source Euro-Office productivity suite to launch June 9
    url: https://www.computerworld.com/article/4178807/open-source-euro-office-productivity-suite-to-launch-june-9.html
    publisher: Computerworld
    date: 2026-05-29
  - title: Collabora Office 26.04 is here – even more native on your desktop
    url: https://www.collaboraonline.com/blog/collabora-office-26-04-release/
    publisher: Collabora
    date: 2026-07-01
  - title: 🍂 Autumn Release (2026.10.0)
    url: https://github.com/cryptpad/cryptpad/releases/tag/2026.10.0
    publisher: GitHub
    date: 2026-10-21
related:
  - title: 什麼是 CryptPad
    url: https://anoni.net/docs/tools/what-is-cryptpad/
watch:
  - date: 2026-12-30
    note: ONLYOFFICE 是否公開回應 Nextcloud 8 月 18 日寫的授權方案，Euro-Office 是否成立指導委員會、是否推出 Intel Mac 的版本
authors:
  - anoni-net
---

想把文件留在自己電腦上的人，多了一套免費、不連網也能編輯的開源辦公軟體。Nextcloud 在 11 月 13 日開放下載 Nextcloud Office 桌面版，內建文件、試算表、簡報與 PDF 四種編輯器，要跟別人一起改時再連上 Nextcloud（可以自架的雲端檔案平台）。安裝檔有 Windows（x64 與 ARM64）與 Debian、Ubuntu、Fedora 的版本。Mac 只支援 Apple Silicon（M 系列晶片），到 11 月 30 日，GitHub 的發行頁也沒有 Intel 處理器 Mac 的安裝檔。

編輯本機檔案不需要網路，斷線或線上服務停擺時仍可運作，哪些檔案放上雲端由使用者決定。要跟別人一起改時，在 App 裡加入 Nextcloud 伺服器的網址並登入，就能開啟伺服器上的檔案即時共同編輯。一個 App 可以同時連上好幾台 Nextcloud，專案在 GitHub 的說明也列出 ownCloud、Seafile 與 Moodle 等其他平台。

:::figure Nextcloud Office 桌面版的檔案去向
編輯自己電腦裡的檔案不需要網路。要跟別人一起編輯時，才自行連上 Nextcloud 伺服器，伺服器的管理者能讀取放上去的檔案。
- `computer` 你的電腦
- `file` 本機檔案
- `offline` 不需連網
- `optional` 你決定連線
- `server` 伺服器
- `coauthor` 合作者
- `admin` 管理者能讀取
:::

桌面版使用電腦上安裝的字型，公告裡寫，合作者沒有同一套字型時會看到替代字型。用特定中文字型排好的文件，到了別人的電腦上版面可能改變。

Nextcloud 安裝頁提供的是經過數位簽章、給正式使用的版本，需要專業支援的組織可以另外向 Nextcloud 付費訂閱。GitHub 上沒有簽章的社群版本，定位在測試與貢獻。

桌面版的編輯器來自 Euro-Office，這個專案由 IONOS、Nextcloud 等歐洲業者發起，第一個正式版在 6 月 9 日推出。Euro-Office 原本是嵌在 Nextcloud 這類檔案平台裡的網頁編輯器，桌面版由同一個專案另外開發。Euro-Office 是 ONLYOFFICE 開源版本的分支（fork，複製一份原始碼另外開發），沿用 AGPL v3 授權，這種授權要求散布或透過網路提供修改版的人公開原始碼。Euro-Office 專案首頁寫的分支原因是跟 ONLYOFFICE 無法公開協作，ONLYOFFICE 的部落格則回應，在合法的授權框架內合作才是協作的基礎。

## 導讀觀點 {#perspective}

雙方的分歧在修改版要如何標示來源，ONLYOFFICE 要的是署名與品牌區隔，Nextcloud 則主張相關條件可以依 AGPL 移除。ONLYOFFICE 在 3 月公開主張 Euro-Office 違反授權，依據是它在 2021 年依 AGPL v3 第 7 條加進授權的條件：散布程式時保留原產品的標誌、不授予使用商標的權利。Nextcloud 主張兩項條件互相矛盾（要求放上沒有權利使用的商標標誌），AGPL v3 允許移除這類「進一步的限制」，Euro-Office 因此移除了標誌條款。ONLYOFFICE 的商務總監表示這件事關乎技術來源的透明與對原開發者的尊重，該公司 5 月的授權說明列出的條件是介面標明 ONLYOFFICE 是原開發者、修改版用自己的品牌。

只在自己電腦上使用的人看不出需要處理這場爭議，因為 ONLYOFFICE 的條款寫明在散布時適用，AGPL 給使用者的自由也包含執行軟體。對於是否已經談妥，Nextcloud 執行長在 5 月底的 Computerworld 報導表示衝突已經解決，ONLYOFFICE 的商務總監則否認雙方達成任何協議。Nextcloud 8 月更新文章，寫 ONLYOFFICE 提出了方案並修改授權，Euro-Office 會照新授權調整。到 11 月 30 日，這份方案只見於 Nextcloud 的文章，ONLYOFFICE 一方沒有對應的公開文件。

到 11 月 30 日，Euro-Office 的指導委員會還在籌備，目前採「誰寫程式誰決定」的做法。要長期採用的團體，可以把委員會的成立時間列進評估。

同樣能離線編輯的開源選擇，還有以 LibreOffice 為基礎的 Collabora Office，Nextcloud 的網頁版 Nextcloud Office 也提供以 Collabora 為基礎的既有版本。Collabora Office 26.04 版在 Windows、macOS 與 Linux 免費提供，Collabora 在部落格裡稱它為預覽版，還沒有企業支援。依 ONLYOFFICE 5 月的授權說明，ONLYOFFICE 自己的 Desktop Editors 以 AGPL v3 免費提供。想要端對端加密的線上協作，CryptPad 在 10 月把辦公文件編輯器從 ONLYOFFICE 換成 Euro-Office，本站在[第 43 週的短訊](https://anoni.net/news/2026/10/weekly-brief-2026-w43/)寫過這次更換。

沒有 Nextcloud 帳號的人，從 Nextcloud 的安裝頁下載對應平台的版本，安裝後即可編輯電腦裡的 DOCX、XLSX、ODT 等檔案。連上 Nextcloud 之後，伺服器的管理者能讀取檔案。自架時是團體自己的管理員，租用時是服務商。需要伺服器的管理者也無法讀取內容的協作，要改用 CryptPad 這類端對端加密的工具。
