---
title: An Android trojan in fake short-drama apps and online banking theft
short_title: Android trojan in fake short-drama apps
description: Taiwan's Criminal Investigation Bureau announced on 26 November that it had found an Android trojan, spread through fake short-drama apps, on the phones of some victims of online banking theft. Once given the Accessibility permission, the trojan can control the phone remotely, record passwords, and read and delete text messages. Android users can protect themselves at two points, where apps are installed from and which apps get the Accessibility permission.
meta_description: Taiwan police found an Android trojan in fake short-drama apps that abuses the Accessibility permission to control phones remotely and move money out.
date: 2026-12-03T00:00:00+08:00
slug: android-drama-trojan
categories: [finance]
regions:
  - TW
sources:
  - title: 假追劇App藏木馬 遙控手機盜轉存款！刑事局拆解手法 籲民眾牢記「防盜三二一」
    url: https://www.moi.gov.tw/News_Content.aspx?n=4&s=343530
    publisher: 內政部警政署
    date: 2026-11-26
  - title: 建立無障礙服務
    url: https://developer.android.com/guide/topics/ui/accessibility/service?hl=zh-tw
    publisher: Google
  - title: 瞭解受限制的設定
    url: https://support.google.com/android/answer/12623953?hl=zh-Hant
    publisher: Google
  - title: Major retail banks in Singapore have enhanced their security measures against malware scams
    url: https://www.abs.org.sg/docs/library/major-retail-banks-in-singapore-have-enhanced-their-security-measures-against-malware-scams.pdf
    publisher: The Association of Banks in Singapore
    date: 2023-09-18
  - title: Enhancement measures for online payment card transactions
    url: https://brdr.hkma.gov.hk/eng/doc-ldg/docId/getPdf/20241101-1-EN/20241101-1-EN.pdf
    publisher: Hong Kong Monetary Authority
    date: 2024-10-10
  - title: Google launches enhanced protection in Google Play Protect to better protect Android mobile users from scams
    url: https://blog.google/intl/en-my/company-news/technology/google-launches-enhanced-protection-in-google/
    publisher: Google
    date: 2026-04-14
authors:
  - anoni-net
---

A mobile banking app may ask for a password and a transfer may need a one-time code sent by text, but both checks can fail once someone else is operating the phone remotely. Since September, the 165 anti-fraud hotline run by Taiwan's Criminal Investigation Bureau (CIB), the criminal investigation arm of the National Police Agency, has been taking reports of money moved out of online banking accounts without the owners' knowledge, and by 21 November it had received more than 100 such reports with losses of over NT$17.42 million. Some of the people reporting said they had downloaded an unknown app or clicked an ad link, most of them on Android, while in other cases the accounts had been logged into from unknown devices and used for transfers. After examining the phones of some of the victims, the CIB found APK files (Android app installation files) disguised as a video app for short dramas, and its assessment is that the criminals used a trojan installed by that app to control the phones remotely and move the money out.

According to the CIB's announcement of 26 November, the installation files for the fake app are spread through websites and links outside the official app stores. When opened, the fake app shows a fake "Google Play update" screen and asks to set up a VPN connection, which the announcement says is meant to block checks by the phone's built-in security protection. The fake app then installs a separate trojan that shows no icon, after which tutorial screens keep popping up asking the user to turn on the Accessibility permission.

Once that permission is on, the trojan covers the screen with an overlay and grants itself a number of other permissions, including SMS and device admin (system management rights that can lock or wipe the phone). Through the trojan, the criminals can then watch and operate the phone remotely, record passwords as they are typed, read one-time codes sent by text, delete text messages, and stop the user from uninstalling the program. Some of the people reporting said the transfers from their accounts happened between late at night and the early morning, and that they received no OTP (one-time password) texts during that time. The announcement does not say whether this is connected to the trojan's ability to delete text messages.

:::figure A fake app's Accessibility request and how to get help
After the fake app installs a trojan, screens keep asking for the Accessibility permission. Once it is on, the criminals can record passwords and read codes sent by text. If you find such an app, do not delete it, leave the phone as it is, and call your bank and the 165 hotline from another phone.
- `permission` Asks for Accessibility
- `data` Passwords, texts
- `found` If found
- `fake` Fake app
- `you` Your phone
- `thief` Criminals
- `call` Use another phone
- `keep` Do not delete the app
:::

## Perspective {#perspective}

Accessibility services were designed to help people with disabilities, or people who temporarily cannot fully operate a device, through tools such as screen readers and voice control. According to the Android developer documentation, these services run in the background, can inspect what is on the screen and can interact with apps on the user's behalf. These are the permissions the criminals get users to grant through the trojan, and the CIB's assessment is that the criminals use the trojan to control the victim's own phone remotely and then operate the mobile banking app on it. [Our 29 November article](https://anoni.net/news/en/2026/11/android-sim-relay/) covered scam rings using phones they held themselves as equipment to relay calls; this time the phone under someone else's control is the victim's own, so prevention comes down to what gets installed and which permissions it is given.

When an app is installed, the system may restrict some settings to guard against harmful apps, and the user has to lift the restriction before those settings can be changed (according to Google's Android help, where some of the steps apply only to Android 13 and later). The legitimate example Google gives is an app designed for people with disabilities, which may ask for accessibility settings to be turned on. The signs of a scam listed on the same page include an app pressing hard for changes to the device's settings.

The CIB recommends three things: do not install apps from websites, links or groups outside the official app stores, cancel any unfamiliar VPN connection request that appears while installing or opening an app, and do not follow someone else's instructions to turn on the Accessibility permission for an app of unknown origin. The CIB's advice covers every source outside the official stores, third-party stores included; F-Droid, for example, which we described in [our article on F-Droid 2.0 and Google's developer verification](https://anoni.net/news/en/2026/10/fdroid-2-android-developer-verification/), only accepts open-source apps, and its team reviews the source code before building and publishing them itself. When you cannot be sure an app is safe, Google's help page lists checking the official website of the company or organisation, or searching for the app in a trusted store such as Google Play. The CIB also recommends using fingerprint or face recognition for logins and transaction verification where possible, so that there are fewer chances for a typed password to be recorded.

Banks and Google have added protections against malware that targets banking apps in several Asian markets. In Singapore, major retail banks added anti-malware measures to their apps in September 2023 that can block access to the app or prompt a call from the bank when malware is detected on the device, although the Association of Banks in Singapore (ABS) states that the measures do not monitor customers' devices or collect personal data. In Hong Kong, retail banks introduced a measure in February 2024 that restricts access to mobile banking apps on devices with suspicious apps, and according to an October 2024 letter from the Hong Kong Monetary Authority (HKMA), banks reported no new cases of malware manipulating banking apps after that, against more than 30 in 2023. In Malaysia, Google extended the enhanced fraud protection in Google Play Protect to all Android users in April 2026, blocking the installation of apps sideloaded from browsers, messaging apps or file managers that request permissions commonly abused for financial fraud.

The CIB's announcement also recommends checking two places: Accessibility in the phone's settings (the menu name varies between manufacturers), to see whether any app you do not recognise has been turned on there, and "Device admin apps" together with the app list, to look for programs that do not appear on the home screen. Going by the legitimate example Google gives, an app you installed yourself from a trusted source and know the reason for, such as a screen reader, does not need to be switched off. If you find an app you do not recognise, the phone may already be compromised, and we suggest contacting the bank from a different phone, calling 165 if you are in Taiwan, and leaving the phone as it is.

If the phone's screen starts operating by itself or is covered by a screen you do not recognise, the CIB advises cutting the phone off from the network immediately, by turning it off or by switching on airplane mode and turning off Wi-Fi. If the screen no longer responds, you can take out the SIM card and switch off the power to your Wi-Fi router, then use another phone to contact the bank's customer service and suspend online and mobile banking, and call 165 or report it to the police. The announcement also asks people to leave the phone as it is, without deleting programs or restoring factory settings themselves, so that the police can collect evidence.
