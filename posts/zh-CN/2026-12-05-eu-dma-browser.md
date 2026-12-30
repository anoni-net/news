---
title: iOS 浏览器引擎在欧盟的开放条件与联署信
description: Apple 以安全与隐私为由，为欧盟订了开放其他浏览器引擎的条件。倡议组织 Open Web Advocacy 发起、Mozilla 与 Tor Project 等联署的公开信在 11 月 23 日发出，要求欧盟执委会依《数字市场法》启动正式执法。依 11 月下旬的转述，执委会称正与 Apple 对话，尚未说明是否启动正式程序。到 12 月 1 日，Apple 没有公开回应，执委会的说法也没有带来新的规定。
date: 2026-12-05T00:05:00+08:00
slug: eu-dma-browser
categories:
  - mobile
regions:
  - EU
follows:
  - 2026-11-26-ios-browser-engines
sources:
  - title: Commission Responds, Declares Browser Competition a Digital Markets Act Priority
    url: https://open-web-advocacy.org/blog/commission-responds-declares-browser-competition-a-dma-priority/
    publisher: Open Web Advocacy
    date: 2026-11-27
  - title: A more open web · Sign the Joint Letter
    url: https://action.open-web-advocacy.org/
    publisher: Open Web Advocacy
  - title: Apple Faces EU Talks Over iPhone Browser Engine Rules
    url: https://www.ithinkdiff.com/eu-apple-iphone-browser-engine-rules-talks/
    publisher: iThinkDifferent
    date: 2026-11-24
  - title: Coalition of 55,000 EU Businesses Challenges Apple
    url: https://www.macrumors.com/2026/11/23/coalition-of-eu-businesses-challenges-apple/
    publisher: MacRumors
    date: 2026-11-23
  - title: Using alternative browser engines in the European Union
    url: https://developer.apple.com/support/alternative-browser-engines/
    publisher: Apple
  - title: Why there are still no non-WebKit browsers on iOS
    url: https://blog.mozilla.org/en/mozilla/internet-policy/apple-ios-browser-engine-rules/
    publisher: Mozilla
    date: 2026-11-20
  - title: Using alternative browser engines in Japan
    url: https://developer.apple.com/support/alternative-browser-engines-jp/
    publisher: Apple
  - title: App Review Guidelines
    url: https://developer.apple.com/app-store/review/guidelines/
    publisher: Apple
    date: 2026-10-16
  - title: Apple iTunes 查询接口，Chrome，中国大陆区
    url: https://itunes.apple.com/lookup?id=535886823&country=cn
    publisher: Apple
  - title: Apple iTunes 查询接口，Firefox，中国大陆区
    url: https://itunes.apple.com/lookup?id=989804926&country=cn
    publisher: Apple
authors:
  - anoni-net
---
倡议组织 Open Web Advocacy（OWA）在 11 月 23 日发起一封公开信，要求欧盟执委会对 iOS 浏览器启动正式的执法程序，联署者包括 Mozilla、Brave 与 Tor Project 等浏览器厂商与数字权利团体。依转述，执委会表示正与 Apple 对话。欧盟《数字市场法》（Digital Markets Act，DMA）要求 Apple 在欧盟的 iPhone 与 iPad 上开放 WebKit 以外的浏览器引擎（解析与显示网页的核心组件），Apple 以安全与隐私为由订了条件（见本站[先前的导读](https://anoni.net/news/2026/11/ios-browser-engines/)）。

公开信里写，DMA 生效两年半多，没有任何浏览器厂商能把欧盟既有的用户从 WebKit 换到自家的引擎。依 Mozilla 11 月 20 日的文章，到那时没有任何开发者推出非 WebKit 的 iOS 浏览器。Mozilla 提到受保密条件限制而无法公开细节，举的例子是已经在用 Firefox 的人无法靠更新原本的 App 改用 Gecko（Mozilla 开发的浏览器引擎），需要另装第二个 Firefox。用户因此要重新下载 App，再迁移书签与密码。

OWA 在 11 月 27 日转述执委会对 Politico 的说法，执委会称「browser competition is one of the priorities of the Digital Markets Act」（浏览器竞争是 DMA 的优先事项之一）。OWA 在同一篇文章要求执委会「move beyond dialogue」（不要停在对话）并启动正式的执法程序，公开信里也写了不要求新的立法或额外的义务。依 iThinkDifferent 转述 Politico 的 Fair Play 电子报，执委会正向联署的团体询问其他浏览器要如何跟 Safari 竞争，尚未表示是否对 Apple 启动正式程序。到 12 月 1 日，执委会的说法没有带来新的规定，Apple 对公开信也没有公开回应。

:::figure iPhone 浏览器共用的 WebKit 引擎（2026/12）
到 2026 年 12 月，iPhone 上的 Safari、Firefox 与其他浏览器都用同一个 WebKit 引擎处理网页，换浏览器时换到的是界面与设置。
- `differ` 界面与设置不同
- `safari` Safari
- `firefox` Firefox
- `others` 其他浏览器
- `webkit` WebKit 引擎
- `page` 你看的网页
:::

## 导读观点 {#perspective}

依 Mozilla 的文章，Firefox 的许多功能实现在 Gecko 里，所以 Mozilla 很难把完整的 Firefox 带到 iPhone。iOS 上换一款浏览器，换到的是界面与设置，网页仍然交给 WebKit 处理。本站 [11 月 14 日的导读](https://anoni.net/news/2026/11/ios-full-tor-browser/)整理过，以 Gecko 为基础的 Tor Browser 没有 iOS 版。依同一篇的整理，iPhone 上的 Onion Browser（经 Tor 连接的开源浏览器）受 WebKit 限制，浏览器指纹（网站用设备与浏览器的细节识别访客的手法）能调整的地方很少。

联署者以两年半没有厂商能把用户换到自家引擎为例，认为 Apple 设下的技术与法律障碍，让浏览器厂商改用自家引擎的权利无法实际行使。Apple 的开发者文档写的理由是浏览器引擎经常处理不受信任、可能恶意的内容并接触用户的敏感数据，是最常见的攻击途径之一。Apple 因此只授权符合标准的开发者，要求包括及时修补已遭利用的漏洞。处理网页内容的程序也要使用内存安全的语言（在设计上避免越界读写这类内存错误的编程语言），或在其他语言里使用提高内存安全的功能。

读者这一端目前没有要做的事，在 iPhone 上用 Safari、Firefox 或其他浏览器的人不必调整设置。需要 Tor Browser 的完整防护，或想用 Firefox 扩展的人，仍要改用电脑或 Android 设备。

依 Apple 的条件，使用替代引擎的浏览器只能在欧盟发行，日本另有一份条件。即使欧盟之后出现这类浏览器，中国大陆、台湾、香港这些欧盟与日本以外地区的用户，从 App Store 获取的仍会是 WebKit 浏览器。

Apple 的两份条件页只写了欧盟与日本，要求浏览网页的 App 使用 WebKit 的 App 审核指南，例外也只列了这两地。按指南的文字，中国大陆区 App Store 里的 Chrome 与 Firefox（10 月 23 日时有上架）应该仍是 WebKit 浏览器。

之后可以留意执委会是否从对话转为正式程序，以及欧盟是否出现第一款使用 WebKit 以外引擎的 iOS 浏览器、既有的用户能否直接更新换过去。
