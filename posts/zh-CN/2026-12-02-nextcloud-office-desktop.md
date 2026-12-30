---
title: Nextcloud Office 桌面版的离线编辑与授权争议
description: Nextcloud 11 月 13 日开放下载免费开源的 Nextcloud Office 桌面版。不联网也能编辑电脑里的文件，需要协作时再连上 Nextcloud。到 11 月 30 日，macOS 只有 Apple Silicon 的版本。编辑器 Euro-Office 是 ONLYOFFICE 的分支，Nextcloud 与 ONLYOFFICE 对授权条款的解读不同。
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
  - title: Is https://nextcloud.com blocked in mainland China?
    url: https://en.greatfire.org/https/nextcloud.com
    publisher: GreatFire
  - title: Is https://github.com blocked in mainland China?
    url: https://en.greatfire.org/https/github.com
    publisher: GreatFire
related:
  - title: 什么是 CryptPad
    url: https://anoni.net/docs/zh-cn/tools/what-is-cryptpad/
authors:
  - anoni-net
---

想把文件留在自己电脑上的人，多了一套免费、不联网也能编辑的开源办公软件。Nextcloud 在 11 月 13 日开放下载 Nextcloud Office 桌面版，内置文档、电子表格、演示文稿与 PDF 四种编辑器，要跟别人一起改时再连上 Nextcloud（可以自建的云端文件平台）。安装包有 Windows（x64 与 ARM64）与 Debian、Ubuntu、Fedora 的版本。Mac 只支持 Apple Silicon（M 系列芯片），到 11 月 30 日，GitHub 的发布页也没有 Intel 处理器 Mac 的安装包。

编辑本机文件不需要网络，断线或在线服务停摆时仍可运作，哪些文件放上云端由用户决定。要跟别人一起改时，在 App 里添加 Nextcloud 服务器的网址并登录，就能打开服务器上的文件实时协同编辑。一个 App 可以同时连上好几台 Nextcloud，项目在 GitHub 的说明也列出 ownCloud、Seafile 与 Moodle 等其他平台。

:::figure Nextcloud Office 桌面版的文件去向
编辑自己电脑里的文件不需要网络。要跟别人一起编辑时，才自行连上 Nextcloud 服务器，服务器的管理员能读取放上去的文件。
- `computer` 你的电脑
- `file` 本机文件
- `offline` 不需联网
- `optional` 你决定连接
- `server` 服务器
- `coauthor` 合作者
- `admin` 管理员能读取
:::

桌面版使用电脑上安装的字体，公告里写，合作者没有同一套字体时会看到替代字体。用特定中文字体排好的文件，到了别人的电脑上版面可能改变。

Nextcloud 安装页提供的是经过数字签名、给正式使用的版本，需要专业支持的组织可以另外向 Nextcloud 付费订阅。GitHub 上没有签名的社区版本，定位在测试与贡献。

桌面版的编辑器来自 Euro-Office，这个项目由 IONOS、Nextcloud 等欧洲厂商发起，第一个正式版在 6 月 9 日推出。Euro-Office 原本是嵌在 Nextcloud 这类文件平台里的网页编辑器，桌面版由同一个项目另外开发。Euro-Office 是 ONLYOFFICE 开源版本的分支（fork，复制一份源代码另外开发），沿用 AGPL v3 授权，这种授权要求分发或通过网络提供修改版的人公开源代码。Euro-Office 项目首页写的分支原因是跟 ONLYOFFICE 无法公开协作，ONLYOFFICE 的博客则回应，在合法的授权框架内合作才是协作的基础。

## 导读观点 {#perspective}

双方的分歧在修改版要如何标示来源，ONLYOFFICE 要的是署名与品牌区隔，Nextcloud 则主张相关条件可以依 AGPL 移除。ONLYOFFICE 在 3 月公开主张 Euro-Office 违反授权，依据是它在 2021 年依 AGPL v3 第 7 条加进授权的条件：分发程序时保留原产品的标志、不授予使用商标的权利。Nextcloud 主张两项条件互相矛盾（要求放上没有权利使用的商标标志），AGPL v3 允许移除这类“进一步的限制”，Euro-Office 因此移除了标志条款。ONLYOFFICE 的商务总监表示这件事关乎技术来源的透明与对原开发者的尊重，该公司 5 月的授权说明列出的条件是界面标明 ONLYOFFICE 是原开发者、修改版用自己的品牌。

只在自己电脑上使用的人看不出需要处理这场争议，因为 ONLYOFFICE 的条款写明在分发时适用，AGPL 给用户的自由也包含运行软件。对于是否已经谈妥，Nextcloud 首席执行官在 5 月底的 Computerworld 报道表示冲突已经解决，ONLYOFFICE 的商务总监则否认双方达成任何协议。Nextcloud 8 月更新文章，写 ONLYOFFICE 提出了方案并修改授权，Euro-Office 会照新授权调整。到 11 月 30 日，这份方案只见于 Nextcloud 的文章，ONLYOFFICE 一方没有对应的公开文件。

到 11 月 30 日，Euro-Office 的指导委员会还在筹备，目前采“谁写代码谁决定”的做法。要长期采用的团队，可以把委员会的成立时间列进评估。

同样能离线编辑的开源选择，还有以 LibreOffice 为基础的 Collabora Office，Nextcloud 的网页版 Nextcloud Office 也提供以 Collabora 为基础的既有版本。Collabora Office 26.04 版在 Windows、macOS 与 Linux 免费提供，Collabora 在博客里称它为预览版，还没有企业支持。依 ONLYOFFICE 5 月的授权说明，ONLYOFFICE 自己的 Desktop Editors 以 AGPL v3 免费提供。想要端到端加密的在线协作，CryptPad 在 10 月把办公文档编辑器从 ONLYOFFICE 换成 Euro-Office，本站在[第 43 周的短讯](https://anoni.net/news/zh-cn/2026/10/weekly-brief-2026-w43/)写过这次更换。

在中国大陆，Nextcloud 的安装页在 nextcloud.com，社区版本放在 github.com。长期量测防火长城的 GreatFire 9 月 23 日的测试结果是 nextcloud.com 受到干扰，但有结论的测试只有 1 次。github.com 到 10 月 11 日为止最近 90 天 56 次有结论的测试中，有 64% 受到干扰。这些都是主机名称的量测，安装页与 GitHub 的下载路径没有单独的数据，实际能否顺利下载要看用户所在的网络环境。

没有 Nextcloud 账号的人，从 Nextcloud 的安装页下载对应平台的版本，安装后即可编辑电脑里的 DOCX、XLSX、ODT 等文件。连上 Nextcloud 之后，服务器的管理者能读取文件。自建时是团队自己的管理员，租用时是服务商。需要服务器的管理者也无法读取内容的协作，要改用 CryptPad 这类端到端加密的工具。
