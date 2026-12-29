---
title: Authentication bypass in MediaTek's closed-source Wi-Fi driver mt_wifi, and the state of the fixes
short_title: MediaTek mt_wifi authentication bypass
description: In a researcher's tests on his own router, vulnerabilities in MediaTek's closed-source Wi-Fi driver mt_wifi let a device in range that did not know the password join both a WPA2 network and a WPA3-only network. The driver ships in the stock firmware of many routers, and the problem is on the router side. As of 21 December, GL.iNet has released fixes first for the MT6000 and MT3000, and the researcher, after retesting, considers it only a partial fix.
meta_description: In one researcher's tests, MediaTek's driver mt_wifi let devices join WPA2 and WPA3 networks without the password, and GL.iNet's first fix was partial.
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
  - title: 情報セキュリティ早期警戒パートナーシップガイドライン
    url: https://www.ipa.go.jp/security/guide/vuln/ug65p90000019by0-att/partnership_guideline.pdf
    publisher: IPA
    date: 2026-10-01
  - title: TWCERT/CC漏洞揭露政策
    url: https://www.twcert.org.tw/tw/cp-103-2924-7b930-1.html
    publisher: TWCERT/CC
    date: 2025-03-20
  - title: 三部门关于印发网络产品安全漏洞管理规定的通知
    url: https://www.gov.cn/zhengce/zhengceku/2021-07/14/content_5624965.htm
    publisher: 中国政府网
    date: 2021-07-14
authors:
  - anoni-net
---

When the driver that handles Wi-Fi logins in a router's stock firmware is flawed, changing the password does not keep strangers off the home network. On 12 December a researcher published a batch of vulnerabilities in mt_wifi, MediaTek's closed-source access point driver, which runs on the side of a router that broadcasts the Wi-Fi signal. Testing on his own router, he found that a device in range that did not know the password could join both a WPA2 network and a WPA3-only network, without WPS (quick setup by button or PIN) being switched on. An attacker has to be within the router's Wi-Fi range, and the problem is confined to the router, so phones, laptops and other devices that connect to the network do not need updating because of it.

:::figure The mt_wifi flaw and unknown devices joining without a password
Your device connects to the router with the password. In a researcher's tests, on a router with the flawed mt_wifi driver, an unknown device in range can join the home network without knowing the password, and changing the password does not stop it.
- `yours` Your device
- `password` Password
- `stranger` Unknown device
- `none` No password
- `router` Router flaw
- `home` Home network
:::

The affected routers are those with MediaTek chips whose stock firmware uses mt_wifi, and the researcher, having read firmware from GL.iNet, ASUS, Xiaomi, TP-Link, Cudy and other brands, says some models from each of them use it. His hands-on testing used only one GL.iNet router of his own. Among the vendors, only GL.iNet has had staff list the affected models on its official forum (see the table for where each brand stands).

| Model or brand | Status as of 21 December |
|---|---|
| GL.iNet MT6000 (Flint 2) | Affected; fixed version 4.11.5 released on 18 December, judged by the researcher after retesting to block only part of the problem |
| GL.iNet MT3000 (Beryl AX) | Affected; download page for the fix added after the MT6000 release |
| GL.iNet X3000 (Spitz AX), XE3000 (Puli AX), MT300N-V2 (Mango) | Affected, with no word of a fix |
| Newer GL.iNet models such as the Flint 4 and Slate 7 Pro | Should not be affected, according to GL.iNet staff |
| TP-Link | Its 19 December advisory says it is evaluating which products are affected |
| ASUS, Xiaomi, Cudy | As of 22 December, no mention of these vulnerabilities on their advisory pages |

When the researcher retested on the day 4.11.5 came out, most of the attacks he had published no longer worked, but a network offering WPA2 (WPA2 only, or mixed WPA2 and WPA3) could still be joined without the password. In his tests a WPA3-only network could still be joined by reusing another device's earlier WPA3 login, though under much stricter conditions than before. Anyone in range can also still make the router reboot or stop responding.

Owners of the MT6000 and MT3000 can also choose GL.iNet's op25 firmware, which is based on the open-source router system OpenWrt and uses the open-source Wi-Fi driver mt76. GL.iNet currently assesses it as unaffected.

MediaTek updated its monthly security bulletin on 18 December, adding nine wlan vulnerabilities whose types include authentication bypass and predictable random numbers. Those types resemble the issues the researcher published, but the bulletin does not state how the two relate. On 21 December a GL.iNet staff member wrote on the forum that MediaTek had recently supplied a patch, which GL.iNet is validating.

TP-Link owners can check the company's advisory for the affected models and firmware it says will be added, with firmware updates to follow once it has MediaTek's patches. Owners of other brands' routers with MediaTek chips can watch the release notes of firmware updates for their own model, bearing in mind that a model left unmentioned is not thereby shown to be unaffected.

## Perspective {#perspective}

Unlike the open-source driver mt76, mt_wifi handles Wi-Fi authentication and the four-way handshake (the step in which a connecting device and the router use the password to agree on encryption keys) inside the driver in the operating system kernel, rather than passing them to the open-source program hostapd, according to the researcher. The login vulnerabilities he published sit in that part of the driver, and the most serious one lets a device that does not know the password skip verification and complete the handshake. Once connected, that device is given a network address and can exchange traffic with the router in both directions. As the researcher describes it, on the firmware current when he published, a stronger password, a switch to WPA3 only, or turning off WPS would not have stopped it.

A fix for a closed-source driver has to be handed by MediaTek to the router makers and then built by each maker into the firmware for every model, and if any link in that chain is skipped, the user's router never gets the correction. The researcher notes that a vulnerability MediaTek had already fixed in its source code was missing from every firmware he looked at that uses the older 7.6.x driver, whichever vendor it came from. Having compared the two, he believes GL.iNet's 4.11.5 was most likely taken from a patch the community released the day after his disclosure, and that it repeats that patch's mistakes. GL.iNet's own account is also that 4.11.5 incorporates the community patch.

Disclosure timing is handled differently in Japan, Taiwan and mainland China, and only mainland China sets it by regulation. Japan relies on coordination, in which vulnerabilities in software products used in Japan can be reported to the Information-technology Promotion Agency (IPA), and JPCERT/CC (Japan Computer Emergency Response Team Coordination Center) contacts the developer and aims to publish 45 days after first trying to reach them, while IPA does not require finders to keep the information confidential. Under its own disclosure policy, TWCERT/CC (Taiwan Computer Emergency Response Team/Coordination Center) publishes a report's basic details within 90 days of confirming it is complete, may delay publication or limit detail after assessing the impact, and releases the full details once a fix or mitigation is confirmed. Mainland China's Regulations on the Management of Network Product Security Vulnerabilities, in force since September 2021, cover network product providers and operators within China and those who discover, collect or publish vulnerabilities, and bar publication before the provider offers a fix except after consulting the provider and reporting to two ministries.

Switching to firmware that uses mt76 avoids this particular batch of mt_wifi problems, and both the researcher and GL.iNet consider mt76 unaffected by the authentication bypasses. None of the login attacks he published work against hostapd, though from reading the code and in a test environment he separately found a way in OpenWrt's hostapd to disconnect devices that are already connected, which he has not verified on real hardware. The firmware running on the Wi-Fi chip itself is still MediaTek's closed-source code, and the researcher found problems there as well, while the author of a reply on the oss-security mailing list wrote that they had not checked whether the version bundled with OpenWrt is affected.

GL.iNet's release notes state that 4.11.5 fixes the mt_wifi vulnerabilities, while the researcher, after retesting, considers the fix partial, and on 18 December he advised on the forum against installing 4.11.5. Another forum user replied that 4.11.5 already blocks several of the attacks the researcher listed, and that staying on 4.11.4 leaves those vulnerabilities open. On 19 December a GL.iNet staff member wrote on the forum only that they were reviewing the test script again, and that it appeared to have been updated and was no longer the original attack method. The researcher's advice is unchanged, to move as soon as possible to firmware such as OpenWrt that uses an open-source driver, while those staying on stock firmware can watch for the next version GL.iNet releases once it has validated MediaTek's patch.

Changing firmware has its own costs, and on 21 December a GL.iNet staff member said mt76's wireless performance still falls a little short, suggesting that people for whom the performance is good enough try op25. The researcher also notes that op25 has not yet fixed another vulnerability he found in GL.iNet's firmware, which is in GL.iNet's code for handling the names of connected devices and has nothing to do with the Wi-Fi driver. Users on the forum have also reported that after switching they lost stock features such as EasyMesh (which lets several routers form a single Wi-Fi network) and that the signal through walls became weaker.
