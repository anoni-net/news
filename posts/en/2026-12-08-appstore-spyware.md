---
title: UltraMob, spyware listed on the App Store for about six months, and the permissions it obtained on iPhones
short_title: UltraMob spyware on Apple's App Store
description: A piece of spyware that researchers describe as disguised as a telecom utility was on the App Store from April until Apple removed it on 7 October, after the researchers reported it. It targeted users in Italy, and the researchers found no victims. It asked for access to the microphone, location, contacts and photos through features that looked ordinary, and a system update only blocks the part that read WhatsApp data, so installing only the apps you need, reviewing permissions and reporting apps to Apple are what readers can do on their side.
meta_description: UltraMob spyware sat on the App Store for six months, getting microphone, contacts and photo access through ordinary-looking features. What you can check.
date: 2026-12-08T00:00:00+08:00
slug: appstore-spyware
categories: [mobile]
regions: [IT]
sources:
  - title: "UltraMob: Android and iOS Spyware framework"
    url: https://osservatorionessuno.org/blog/2026/11/ultramob-android-and-ios-spyware-framework/
    publisher: Osservatorio Nessuno
    date: 2026-11-30
  - title: Government Malware Was Just Sitting on the Apple App Store for Months
    url: https://www.404media.co/government-malware-was-just-sitting-on-the-apple-app-store-for-months/
    publisher: 404 Media
    date: 2026-11-30
  - title: Spyware From an Italian Surveillance Firm Sat on Apple’s App Store for Months
    url: https://gizmodo.com/spyware-from-an-italian-surveillance-firm-sat-on-apples-app-store-for-months-2000847468
    publisher: Gizmodo
    date: 2026-12-01
  - title: For months, malware stayed on Apple’s App Store
    url: https://freedom.press/digisec/blog/for-months-malware-stayed-on-apples-app-store/
    publisher: Freedom of the Press Foundation
    date: 2026-12-02
  - title: App Storeで見つかったスパイウェアUltraMobについてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/12/04/172241
    publisher: piyolog
    date: 2026-12-04
  - title: Maintaining a safe App Store experience
    url: https://support.apple.com/en-us/122712
    publisher: Apple
    date: 2026-09-17
  - title: About App Privacy Report
    url: https://support.apple.com/en-us/102188
    publisher: Apple
    date: 2025-12-19
  - title: 公安部网安局：警惕仿冒教育培训类App的手机木马病毒
    url: https://m.bjnews.com.cn/detail/1783669220169821.html
    publisher: 新京报
    date: 2026-07-10
  - title: Major retail banks in Singapore have enhanced their security measures against malware scams
    url: https://www.abs.org.sg/docs/library/major-retail-banks-in-singapore-have-enhanced-their-security-measures-against-malware-scams.pdf
    publisher: The Association of Banks in Singapore
    date: 2023-09-18
authors:
  - anoni-net
related:
  - title: Phone privacy settings, step by step
    url: https://anoni.net/docs/en/tools/phone-privacy-settings/
---

A piece of spyware that researchers describe as disguised as a telecom utility was available on the App Store for about six months, asking users for access to the microphone, contacts, photos and more through features that looked ordinary. Osservatorio Nessuno, an Italian digital rights group, named it UltraMob in its report. Its iOS app, called MySupport, was removed by Apple after the researchers reported it. Both the app and the phishing pages were built around Italian mobile carriers, and the researchers attribute the spyware to an Italian spyware vendor, so readers elsewhere should watch for how it obtained permissions.

According to the researchers, MySupport claimed to check cell tower signal, call quality and network speed, and used several ordinary-looking features to ask for permissions. An "audio test" played a recording of spoken numbers and asked the user to repeat them, which gave the app the microphone, while features for removing duplicate contacts and duplicate photos were used to obtain access to contacts and the photo library. The spyware inside the app only started and connected to the operator's server after the user entered a redemption code for a "Pro" version and ran an iOS shortcut (an automated sequence of actions in the Shortcuts app). The researchers believe this mechanism was meant to keep the spyware from activating for everyone who downloaded the app and to switch it on only for specific targets, and that the operator may have given the code to the target separately by phone or text message.

Once the spyware received a command from the operator, it began recording, and kept recording while the app was in the background or the phone was locked. Recording stopped when the phone was unlocked, which Gizmodo reported was to keep the user from seeing the orange microphone indicator. The spyware also tracked location continuously and sent all contacts, along with the photos and videos in the photo library, back to the operator. The final version added code to read the WhatsApp chat database using an iOS vulnerability that was already public, and Gizmodo reported that iPhones updated to the latest version were not affected by this exploit.

:::figure Data UltraMob can still take after a system update
An iPhone on the latest version blocks the exploit that read WhatsApp data. If the user has granted the permissions and the app has been activated, recordings, location, contacts and photos can still be taken, so permissions need checking as well as updates.
- `chats` WhatsApp chats
- `blocked` Blocked by updating
- `granted` Permissions you granted
- `mic` Mic
- `place` Location
- `contacts` Contacts
- `photos` Photos
- `spyware` Spyware
:::

## Perspective {#perspective}

Without either the redemption code or the shortcut, the spyware does not start, so an app left on a phone after the store removal does nothing unless the operator supplies a code separately. Gizmodo cites a market estimate of fewer than 5,000 downloads, which puts the risk for most readers on the low side. The researchers found no victims, and it is not known whether anyone was actually monitored.

The Freedom of the Press Foundation (FPF), a press freedom organisation, advises everyone to install only the apps they need, delete the ones they do not use, look through app permissions once, and install system updates promptly. System updates fix vulnerabilities, but permissions the user has agreed to are outside what an update changes, so an update only blocks the part that read WhatsApp data. If the user has already granted the permissions and the app has been activated, the recordings, location, contacts and photos can still be taken.

For people worried that they might be targeted, the researchers list two checks: which apps have access to the microphone, contacts, photos and location under Settings > Privacy & Security, and whether the Shortcuts app contains any shortcut you did not create yourself. On the same screen, App Privacy Report, built in since iOS 15.2, records how many times and when each app accessed data such as the microphone and location once you turn it on. Going by the way the researchers describe the recording, we would expect an app using the microphone in the background to show up in that record, though neither Apple nor the researchers mention this use. The record starts only when you turn it on, so access from before that point cannot be found.

According to the researchers, MySupport's screenshots on the App Store may not have revealed anything unusual. By the same reasoning, the reviewers who tried the app may also have seen only a utility. Going by Gizmodo's account of Apple's reply to 404 Media, Apple found hidden code in the app that collected user data without disclosing it, and removed it on 7 October for breaking its rules. The operators used phishing pages imitating carriers, lottery sites and others to lure people into installing the Android version of UltraMob manually; it never went through Google Play, while the iOS version passed review.

In July 2026 the Beijing News reported a warning from mainland China's Ministry of Public Security cybersecurity bureau about Android trojans posing as education and training apps, advising people to refuse requests for device administrator, background running or accessibility permissions during installation. The same report quoted China's National Computer Virus Emergency Response Center advising people to install apps only from official websites or regular app stores, and a 2023 Association of Banks in Singapore release quoted Singapore police advising against downloading suspicious APK files from third-party or dubious sites. Both warnings deal with Android apps installed from outside the official stores and would not have covered MySupport, which came through the App Store and asked for permissions through ordinary-looking features. On iPhones, the permission check described above applies even to apps from the official store.

If a check turns up anything suspicious, or if you have been asked to enter a redemption code or run a shortcut from an unknown source, the researchers recommend not deleting the app if you can avoid it. Keeping the phone as it is allows specialists to carry out a forensic analysis and helps document the abuse. Support organisations you can contact include the Digital Security Helpline run by the non-profit Access Now, which we mentioned in our article on [Apple threat notifications](https://anoni.net/news/en/2026/10/apple-threat-notifications/){target="_blank"}. If you come across a suspicious app on the App Store, you can also report it to Apple at `reportaproblem.apple.com`, and according to Apple's help page, apps found to be malicious will be removed.
