---
title: Authentication bypass in MediaTek's closed-source Wi-Fi driver mt_wifi, and the state of the fixes
short_title: MediaTek mt_wifi authentication bypass
description: A researcher has published a batch of vulnerabilities in mt_wifi, MediaTek's closed-source Wi-Fi driver, which ships in the stock firmware of many routers. In his tests, a device in range that did not know the password could join a WPA2 network, and a WPA3-only network as well. The problem is on the router side, and an attacker has to be within Wi-Fi range. As of 21 December, GL.iNet has released a fix for the MT6000 and other models first, and the researcher, after retesting, considers it only a partial fix.
meta_description: Flaws in MediaTek's router driver mt_wifi let nearby devices join WPA2 and WPA3 networks without the password. The researcher calls the first fix partial.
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

When the driver that handles Wi-Fi logins in a router's stock firmware is flawed, changing the password does not keep strangers off the home network. On 12 December a researcher published a batch of vulnerabilities in mt_wifi, MediaTek's closed-source access point driver, which runs on the side of a router that broadcasts the Wi-Fi signal. Testing on his own router, he found that a device in range that did not know the password could join both a WPA2 network and a WPA3-only network, without WPS being switched on. An attacker has to be within the router's Wi-Fi range, and the problem is confined to the router, so phones, laptops and other devices that connect to the network do not need updating because of it.

The affected routers are those with MediaTek chips whose stock firmware uses mt_wifi, and the researcher, having read firmware from GL.iNet, ASUS, Xiaomi, TP-Link, Cudy and other brands, says some models from each of them use it. His hands-on testing used only one GL.iNet router of his own, and as of 21 December ASUS, Xiaomi, TP-Link and Cudy had not published any notice about it.

Among the vendors, only GL.iNet has had staff list the affected models on its official forum: the MT6000 (Flint 2), MT3000 (Beryl AX), X3000 (Spitz AX), XE3000 (Puli AX) and MT300N-V2 (Mango) running firmware with the closed-source MediaTek driver. Newer models such as the Flint 4 and Slate 7 Pro should not be affected, in the staff member's view. For the MT6000 and MT3000, GL.iNet also offers op25 firmware, which is based on the open-source router system OpenWrt and uses the open-source Wi-Fi driver mt76, and GL.iNet currently assesses it as unaffected.

On 18 December GL.iNet released a fixed version, 4.11.5, for the MT6000 first, and staff later added a download page for the MT3000 to the same post; as of 21 December there was no word of fixes for the X3000, XE3000 or MT300N-V2. The researcher retested the same day and concluded that the update blocks only part of the problem: most of the attacks he had published no longer work, but a network offering WPA2 (WPA2 only, or mixed WPA2 and WPA3) can still be joined without the password. In his tests a WPA3-only network could still be joined by reusing another device's earlier WPA3 login, though under much stricter conditions than before. Anyone in range can also still make the router reboot or stop responding.

MediaTek updated its monthly security bulletin on 18 December, adding nine wlan vulnerabilities whose types include authentication bypass and predictable random numbers. Those types resemble the issues the researcher published, but the bulletin does not state how the two relate. On 21 December a GL.iNet staff member wrote on the forum that MediaTek had recently supplied a patch, which GL.iNet is validating. Owners of other brands' routers with MediaTek chips have no notice to check against; they can watch the release notes of firmware updates for their own model, bearing in mind that a model left unmentioned is not thereby shown to be unaffected.

## Perspective {#perspective}

Unlike the open-source driver mt76, mt_wifi handles Wi-Fi authentication and the four-way handshake (the step in which a connecting device and the router use the password to agree on encryption keys) inside the driver in the operating system kernel, rather than passing them to the open-source program hostapd, according to the researcher. The login vulnerabilities he published sit in that part of the driver, and the most serious one lets a device that does not know the password skip verification and complete the handshake. Once connected, that device is given a network address and can exchange traffic with the router in both directions. As the researcher describes it, on the firmware current when he published, a stronger password, a switch to WPA3 only, or turning off WPS would not have stopped it.

A fix for a closed-source driver has to be handed by MediaTek to the router makers and then built by each maker into the firmware for every model, and if any link in that chain is skipped, the user's router never gets the correction. The researcher notes that a vulnerability MediaTek had already fixed in its source code was missing from every older-driver (7.6.x) firmware he looked at, whichever vendor it came from. Having compared the two, he believes GL.iNet's 4.11.5 was most likely taken from a patch the community released the day after his disclosure, and that it repeats that patch's mistakes. GL.iNet's own account is also that 4.11.5 incorporates the community patch.

The details were public from 12 December, six days before the first vendor fix, and on 21 December MediaTek's patch was still being validated by GL.iNet; several places in Asia have standing schemes for how the timing of disclosure relates to fixes. In Japan, vulnerabilities in software products used in the country can be reported to the Information-technology Promotion Agency (IPA), with JPCERT/CC (Japan Computer Emergency Response Team Coordination Center) contacting developers, and the two aim to publish 45 days after the first attempt to reach the developer, although IPA does not require the finder to keep the information confidential. TWCERT/CC (Taiwan Computer Emergency Response Team/Coordination Center) publishes a report's basic details within 90 calendar days of confirming it is complete, and puts the full details on its Taiwan Vulnerability Note platform only once the reporter, the vendor and TWCERT/CC all confirm a fix or mitigation is in place. Mainland China's Regulations on the Management of Network Product Security Vulnerabilities, in force since September 2021, prohibit organisations and individuals within their scope from publishing vulnerability information before the product provider offers a fix, unless they consult the provider and report to the Ministry of Industry and Information Technology and the Ministry of Public Security, which assess the case before publication, and they require a fix or mitigation to be published at the same time.

Switching to firmware that uses mt76 avoids this particular batch of mt_wifi problems, and both the researcher and GL.iNet consider mt76 unaffected by the authentication bypasses. None of the login attacks he published work against hostapd, though from reading the code and in a test environment he separately found a way in OpenWrt's hostapd to disconnect devices that are already connected, which he has not verified on real hardware. The firmware running on the Wi-Fi chip itself is still MediaTek's closed-source code, and the researcher found problems there as well, while the author of a reply on the oss-security mailing list wrote that they had not checked whether the version bundled with OpenWrt is affected.

GL.iNet's release notes state that 4.11.5 fixes the mt_wifi vulnerabilities, while the researcher, after retesting, considers the fix partial, and on 18 December he advised on the forum against installing 4.11.5. Another forum user replied that 4.11.5 already blocks several of the attacks the researcher listed, and that staying on 4.11.4 leaves those vulnerabilities open. As of 21 December GL.iNet had not publicly responded to the retest results. The researcher's advice is unchanged, to move as soon as possible to firmware such as OpenWrt that uses an open-source driver, while those staying on stock firmware can watch for the next version GL.iNet releases once it has validated MediaTek's patch.

Changing firmware has its own costs, and on 21 December a GL.iNet staff member said mt76's wireless performance still falls a little short, suggesting that people for whom the performance is good enough try op25. The researcher also notes that op25 has not yet fixed another vulnerability he found in GL.iNet's firmware, which is in GL.iNet's code for handling the names of connected devices and has nothing to do with the Wi-Fi driver. Users on the forum have also reported that after switching they lost stock features such as EasyMesh (which lets several routers form a single Wi-Fi network) and that the signal through walls became weaker.
