---
title: Apple's conditions for other iOS browser engines in the EU and an open letter to the Commission
short_title: EU open letter on iOS browser engines
description: Apple has set conditions, on security and privacy grounds, for allowing other browser engines on iOS in the EU. An open letter started by the advocacy group Open Web Advocacy and co-signed by Mozilla, the Tor Project and others went out on 23 November, asking the European Commission to begin formal enforcement under the Digital Markets Act. According to reports in late November, the Commission said it was in talks with Apple, without saying whether it would open formal proceedings. As of 1 December, Apple had not responded publicly, and the Commission's statement had brought no new rules.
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
  - title: Outline of the Act on Promotion of Competition for Specified Smartphone Software (Mobile Software Competition Act (MSCA))
    url: https://www.japaneselawtranslation.go.jp/en/outlines/view/154
    publisher: Japan Fair Trade Commission
authors:
  - anoni-net
---
In an open letter launched on 23 November by the advocacy group Open Web Advocacy (OWA), browser makers and digital rights groups including Mozilla, Brave and the Tor Project ask the European Commission to begin formal enforcement proceedings over browsers on iOS. According to reports of its response, the Commission says it is in talks with Apple. The EU's Digital Markets Act (DMA) requires Apple to allow browser engines other than WebKit (the core component that parses and displays web pages) on iPhones and iPads in the EU, and Apple has set conditions for this on security and privacy grounds, as covered in [our earlier article](https://anoni.net/news/en/2026/11/ios-browser-engines/).

The signatories write that more than two and a half years after the DMA took effect, not a single browser vendor has been able to move its existing EU users from WebKit to its own engine. According to Mozilla's post of 20 November, no developer had launched a non-WebKit browser on iOS by then. Mozilla writes that one of Apple's conditions keeps it from disclosing non-public details, and the example it gives is that people already using Firefox could not switch to Gecko (the browser engine Mozilla develops) by updating their current app, but would need to install a second Firefox. Users would then have to download a new app and move their bookmarks and passwords across.

On 27 November OWA relayed what the Commission had told Politico, that "browser competition is one of the priorities of the Digital Markets Act", and that it is in talks with Apple. In the same post OWA asks the Commission to "move beyond dialogue" and begin formal enforcement proceedings, and the open letter states that the signatories are "not asking for new legislation or additional obligations". According to iThinkDifferent's account of Politico's Fair Play newsletter, the Commission is asking the signatory groups how rival browsers can compete with Safari, and has not said whether it will open formal proceedings against Apple. As of 1 December, the Commission's statement had brought no new rules, and Apple had not responded publicly to the letter.

:::figure The WebKit engine shared by iPhone browsers (Dec 2026)
As of December 2026, Safari, Firefox and other browsers on the iPhone all use the same WebKit engine to handle web pages. Switching browsers changes the interface and the settings.
- `differ` Own interface and settings
- `safari` Safari
- `firefox` Firefox
- `others` Others
- `webkit` WebKit engine
- `page` Page you view
:::

## Perspective {#perspective}

Mozilla's post says many of Firefox's features are built into Gecko, which is why Mozilla cannot easily bring the full Firefox to the iPhone. Switching to another browser on iOS changes the interface and the settings, while web pages are still handled by WebKit. As our [14 November article](https://anoni.net/news/en/2026/11/ios-full-tor-browser/) set out, Tor Browser is built on Gecko and has no iOS version. According to the same article, Onion Browser on the iPhone (an open-source browser that connects through the Tor onion routing network) is limited by WebKit, leaving little that can be adjusted against browser fingerprinting (identifying visitors from details of their device and browser).

Pointing to the two and a half years in which no vendor has moved its users to its own engine, the signatories argue that Apple's technical and legal barriers make the right to switch to their own engines impossible to exercise in practice. The reason given in Apple's developer documentation is that browser engines constantly handle untrusted and potentially malicious content and have visibility of sensitive user data, which makes them "one of the most common attack vectors for bad actors". Apple therefore authorises only developers who meet its criteria, with requirements that include mitigating vulnerabilities that are being exploited in a timely manner. Code that processes web content must also use memory-safe programming languages (languages designed to prevent memory errors such as out-of-bounds reads and writes), or features in other languages that improve memory safety.

Readers have nothing to do for now, and people using Safari, Firefox or another browser on an iPhone do not need to change any settings. Anyone who needs the full protection of Tor Browser, or wants Firefox extensions, still has to use a computer or an Android device.

Under Apple's conditions, browsers using an alternative engine can only be distributed in the EU, and Japan has a separate set of conditions. Even if such browsers appear in the EU later, iPhone users outside the EU and Japan, in places such as Taiwan and Hong Kong, would still get WebKit browsers from the App Store.

Japan is the only place in Asia where Apple allows other engines, from iOS 26.2 onwards, under conditions that match the EU page item by item apart from a few differences such as covering iOS only. Japan's Mobile Software Competition Act (MSCA) bars designated providers from preventing developers from using other browser engines, with exemptions allowed for justifiable reasons such as security and privacy. According to Mozilla's post, almost a year after Apple published its Japan conditions, no developer had launched a non-WebKit iOS browser there either. As of 22 November, Apple's App Review Guidelines, which require WebKit, listed exceptions only for the EU and Japan, with no separate exception for mainland China, Taiwan or Hong Kong.

From here, the things to watch are whether the Commission moves from talks to formal proceedings, whether the first iOS browser using an engine other than WebKit appears in the EU, and whether existing users can switch to it with a simple update.
