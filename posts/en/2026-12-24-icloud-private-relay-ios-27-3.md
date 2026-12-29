---
title: Reported WebTransport leak in iCloud Private Relay on iOS 27.3, and the patch in 27.3.1
short_title: iCloud Private Relay leak and the iOS 27.3.1 patch
description: Researchers report that in iOS 27.3, websites using WebTransport can again obtain the real IP address of an iPhone with iCloud Private Relay on in Safari. On 21 December Apple released iOS 27.3.1, which patches a WebKit issue that could let a website determine a user's IP address with Private Relay on, and credits the researchers who made the report.
date: 2026-12-24T00:00:00+08:00
slug: icloud-private-relay-ios-27-3
categories:
  - mobile
related:
  - title: "VPN: risks and how to choose"
    url: https://anoni.net/docs/en/tools/vpn-guide/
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
  - title: App Review Guidelines
    url: https://developer.apple.com/app-store/review/guidelines/
    publisher: Apple
  - title: Using alternative browser engines in Japan
    url: https://developer.apple.com/support/alternative-browser-engines-jp/
    publisher: Apple
authors:
  - anoni-net
---

On an iPhone updated to iOS 27.3 with iCloud Private Relay (part of the paid iCloud+ subscription) turned on in Safari, any website that sets up a connection using WebTransport may be able to obtain the device's real IP address. On 21 December Apple released iOS 27.3.1, whose security content page lists a WebKit issue in which a website may be able to determine a user's IP address with Private Relay turned on. The entry credits the same researchers who made this report, and does not mention WebTransport. According to the researchers, versions 26.6.1 through 27.2.1 do not have this problem, while versions before 26.6.1 have the leak disclosed in August.

Two researchers reported the problem on X on 14 December, and the privacy information site Privacy Guides relayed it the next day. The author of the Privacy Guides article ran their own test on `leaks.psylo.app`, the test site for Psylo, a product made by the researchers' own company, and the WebTransport check appeared to show the real IP address as well.

Private Relay routes Safari's connections through two relays: the real IP address goes only to the first, operated by Apple, and the second, operated by a third party, generates a temporary IP address to connect to the website. Private Relay is designed so that no single party can know both who the user is and which sites they visit. WebTransport is a feature that lets a web page open a separate HTTP/3 connection to a server. According to the researchers' August article, the connection that WebKit (the web engine that every browser on iOS in practice uses) builds for this does not go through Private Relay, so the website receives the real IP address.

:::figure The WebTransport flaw in iOS 27.3 and the exposed IP address
Private Relay sends connections through two relays, one run by Apple and one by a third party, so the website receives only a temporary IP address. A connection made with WebTransport skips both relays, and the website receives the real IP address.
- `you` You
- `relay` Private Relay
- `first` Apple
- `second` 3rd party
- `site` Website
- `flaw` WebTransport flaw
- `real` Real IP
- `temp` Temporary IP
:::

WebTransport had the same problem in August, when the researchers made public three WebKit features that bypass proxy settings, the other two being DNS prefetching and a WebAuthn feature used in sign-in verification. In iOS 26.6.1 Apple fixed the part that leaked the IP address with Private Relay turned on, but WebKit still ignored the browser's proxy settings when building WebTransport connections. Privacy Guides' explanation is that 27.3 fixed the proxy settings issue, yet after that same change WebTransport once again bypasses Private Relay. Privacy Guides also relays the researchers' theory that the error may have come from merging two branches of Apple's code, each of which fixed one of the problems.

## Perspective {#perspective}

People who have Private Relay on can update to 27.3.1, then use the Psylo test site mentioned above to check that the WebTransport item no longer shows their real IP address. As of 23 December, we had not found any statement from the researchers or Privacy Guides confirming the fix. The update also patches a vulnerability in the backup feature that, according to Apple, may have been exploited in an attack against specific targeted individuals on versions before iOS 27.3.

Even once this gap is fixed, the protection Apple lists covers only Safari's web browsing, DNS queries, and unencrypted traffic leaving the device. Judging from Apple's two explanations of the service, connections that other apps encrypt themselves fall outside that scope. The network provider and the first relay still receive the user's real IP address, and the temporary IP address that websites get still corresponds to an approximate region.

Private Relay has to be turned off on some networks, and it turns off automatically in places where it is not offered, after which network providers and websites can monitor activity in Safari. The first case covers networks that need to audit traffic, such as those of businesses and schools. As of 21 December, Taiwan, Hong Kong and Macao are among the places Apple lists as available, and mainland China is not on the list.

Elsewhere in Asia, Apple's iOS 27 feature availability page lists Private Relay for places such as Japan, South Korea and Singapore, while the Philippines and Thailand are not on the list. Apple's support page says Private Relay turns off automatically when a user travels somewhere it isn't available, which would apply in those two countries if their absence from the list means the service is not offered there. Every browser on iOS in practice has to use WebKit, which is why the August leaks also reached other browsers with proxy features. Apple's App Store Review Guidelines describe entitlements for other browser engines only for the EU and Japan, and Apple's page for Japan says they apply to iOS 26.2 and later.

For anyone who wants to use Tor (the onion routing network), as of 21 December there is no Tor Browser for iOS, and the Tor Project recommends the open-source Onion Browser instead. Because every browser on iOS in practice uses WebKit, Onion Browser cannot offer the same protection as Tor Browser, and the leak disclosed in August affected it at the time too.

A device-wide VPN sends the whole phone's traffic into an encrypted tunnel at the system level without using the browser's proxy settings, and both the researchers and Privacy Guides say VPNs are not affected by these leaks. With Mullvad, for example, traffic and all DNS queries pass through the encrypted tunnel to its server first and then on to the website. Given the two-relay design described earlier, a single VPN provider that carries all the traffic can see both the real IP address and the sites visited. Apple hands the two relays to different operators to avoid this.
