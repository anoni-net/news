---
title: Paragon spyware and five intrusions on a Thai opposition leader's iPhone
short_title: Paragon spyware on a Thai opposition iPhone
description: Citizen Lab reported on 10 December that the iPhone of Thailand's opposition leader was compromised with Paragon spyware. Some of the spyware's functions were configured to keep running after restarts and iOS updates. Most people are never targeted by attacks like this, and anyone who receives an Apple threat notification can turn on Lockdown Mode and seek expert help.
date: 2026-12-17T00:00:00+08:00
slug: paragon-thailand-spyware
categories: [surveillance]
regions: [TH]
sources:
  - title: Thai Opposition Leader Hacked With Paragon Spyware During 2026 Elections
    url: https://citizenlab.ca/research/thai-opposition-leader-hacked-with-paragon-spyware-during-2026-elections/
    publisher: The Citizen Lab
    date: 2026-12-10
  - title: "Researchers find novel Paragon spyware allowing unique ‘persistent’ snooping"
    url: https://therecord.media/researchers-find-novel-paragon-spyware-persistent-snooping-thailand
    publisher: The Record
    date: 2026-12-10
  - title: '"Paragon Solutions" ผู้ผลิตสปายแวร์ตัวล่าสุดที่ใช้เจาะข้อมูลผู้นำฝ่ายค้าน'
    url: https://www.ilaw.or.th/articles/60206
    publisher: iLaw
    date: 2026-12-10
  - title: Italian prosecutors confirm journalist was hacked with Paragon spyware
    url: https://techcrunch.com/2026/03/05/italian-prosecutors-confirm-journalist-was-hacked-with-paragon-spyware/
    publisher: TechCrunch
    date: 2026-03-05
  - title: About Apple threat notifications and protecting against mercenary spyware
    url: https://support.apple.com/en-us/102174
    publisher: Apple
    date: 2026-08-13
  - title: About Lockdown Mode
    url: https://support.apple.com/en-us/105120
    publisher: Apple
    date: 2026-09-14
  - title: 關於「封閉模式」
    url: https://support.apple.com/zh-tw/105120
    publisher: Apple
    date: 2026-09-18
  - title: Digital Security Helpline
    url: https://www.accessnow.org/help/
    publisher: Access Now
  - title: mvt-project/mvt
    url: https://github.com/mvt-project/mvt
    publisher: GitHub
  - title: "GeckoSpy: Pegasus Spyware Used against Thailand's Pro-Democracy Movement"
    url: https://citizenlab.ca/2022/07/geckospy-pegasus-spyware-used-against-thailands-pro-democracy-movement/
    publisher: The Citizen Lab
    date: 2022-07-17
authors:
  - anoni-net
related:
  - title: Preventing and handling malware
    url: https://anoni.net/docs/en/tools/malware/
  - title: Phone privacy settings, step by step
    url: https://anoni.net/docs/en/tools/phone-privacy-settings/
---

When people worry that spyware has been installed on their phone, the advice they hear most often is to update the system and restart. On 10 December, Citizen Lab, a research lab at the University of Toronto, reported that the iPhone of Thailand's opposition leader had been compromised in 2026 with a product from the spyware company Paragon, and that some of its functions, including sending messages off the phone, were configured to keep running after restarts and iOS updates. According to Apple's support page, most people are never targeted by attacks like this, and Lockdown Mode (a hardened protection available on iPhone since iOS 16) is designed for the very few people who might be individually targeted because of who they are or what they do. Everyone else should keep their system updated, since updates fix the known flaws that attackers use to get in.

The phone was compromised twice around the general election in February, and three more times up to June, each time close to a political moment such as the election or the opening of parliament. Citizen Lab assesses that the initial intrusion in February came through an Apple service, and that changes Apple made later have mitigated this route. Citizen Lab analysed the phone at the owner's request and published its findings with his consent.

The three intrusions between March and June all made use of changes that the February infection had left in operating system files. According to the report, the spyware may have modified the operating system to make it easier to get back in later. Citizen Lab also assesses that the attacker may have kept some degree of access to the phone from February until Citizen Lab began collecting forensic data in November, and the phone may still have been infected after that collection.

Citizen Lab does not attribute the attack to any particular Paragon customer. The traces used to identify this infection had already been attributed to Paragon by Citizen Lab in an earlier case in Italy. RedLattice, Paragon's parent company, did not respond to questions from The Record.

## Perspective {#perspective}

A system update patches the flaws an attacker uses to get into a phone, and a restart clears out programs that run only in memory. As the report describes it, some functions of Paragon's spyware were configured to keep running after both steps, so an update can close the way in while whatever is already on the phone may stay. A legal counsel at the digital rights group Access Now told The Record that these common steps may not be enough to remove Paragon's spyware. There is no conclusion in the report on whether the phone can be cleaned.

Paragon's spyware can use built-in iOS functions to keep uploading call history and messages from end-to-end encrypted messaging apps. End-to-end encryption protects messages while they travel, and they are decrypted for display once they reach the phone. When the phone itself is compromised, spyware can read the content at that end.

Apple's threat notifications are alerts sent when an individual user has been targeted by this kind of spyware, and they never contain a link to click. The steps on Apple's page include turning on Lockdown Mode and contacting Access Now's round-the-clock Digital Security Helpline. With Lockdown Mode on, most message attachments are blocked and some websites may not work properly, but when we checked on 12 December there was no public information on whether it would stop this attack. The helpline's ten supported languages do not include Chinese, so Chinese speakers need to get in touch in English or another supported language.

MVT (Mobile Verification Toolkit), a forensic tool released by Amnesty International's Security Lab, is used to check a phone for traces of known spyware with the owner's consent. According to MVT's documentation, public indicators of compromise (published lists of known spyware traces) alone cannot establish that a phone is clean. A scan you run yourself that finds nothing does not mean the phone has not been compromised.

Citizen Lab documented an earlier Thai case in 2022, working with iLaw and DigitalReach, the two Thai organisations also involved in the current investigation. That investigation forensically confirmed that at least 30 people were infected with NSO Group's Pegasus spyware between October 2020 and November 2021. The Access Now helpline's ten languages do not include Thai.

Citizen Lab's investigation was still under way as of 10 December. If Apple later lists the corresponding flaw in the notes for an iOS update, readers can compare it with the version on their own phone.
