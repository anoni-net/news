---
title: Fixed family code words and shared rotating codes for confirming who is calling
short_title: Family code words and shared TOTP codes
description: Now that AI can imitate a relative's voice, a blogger has proposed that the whole family share one changing verification code, with each side reading out half of it during a call. The FBI and Taiwan's Criminal Investigation Bureau recommend a fixed code word instead. Both only prove that the caller knows a secret agreed in advance. If the caller cannot answer or something feels wrong, hang up and call back on the usual number or ask another family member.
meta_description: Now that AI can mimic a relative's voice, a blogger suggests a shared rotating family code; the FBI and Taiwan's police advise a fixed code word.
date: 2026-12-07T00:05:00+08:00
slug: family-safe-word
categories: [security]
sources:
  - title: Your family should have a shared two-factor authentication code
    url: https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/
    publisher: shkspr.mobi
    date: 2026-11-29
  - title: Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud
    url: https://www.ic3.gov/PSA/2024/PSA241203
    publisher: FBI IC3
    date: 2024-12-03
  - title: "兒子來電稱因換手機號碼要重加LINE?小心AI世代「猜猜我是誰」詐騙老哏"
    url: https://www.moi.gov.tw/News_Content.aspx?n=4&s=330123
    publisher: 內政部
    date: 2025-07-20
  - title: AI voice scams are on the rise. Here's how to protect yourself.
    url: https://www.cbsnews.com/news/elder-scams-family-safe-word
    publisher: CBS News
    date: 2024-12-16
  - title: "TOTP: Time-Based One-Time Password Algorithm"
    url: https://www.rfc-editor.org/rfc/rfc6238.txt
    publisher: IETF
  - title: Aegis v3.4.3
    url: https://github.com/beemdevelopment/Aegis/releases/tag/v3.4.3
    publisher: GitHub
    date: 2026-09-06
  - title: 2FAS Android 6.1.0
    url: https://github.com/twofas/2fas-android/releases/tag/6.1.0
    publisher: GitHub
    date: 2026-10-19
  - title: 2FAS iOS 6.0.1
    url: https://github.com/twofas/2fas-ios/releases/tag/vv6.0.1
    publisher: GitHub
    date: 2026-10-22
  - title: Police Advisory- Resurgence Of Fake Friend Call Scams
    url: https://www.police.gov.sg/media-hub/news/2026/04/20260424_police_advisory_resurgence_of_fake_friend_call_scams
    publisher: Singapore Police Force
    date: 2026-04-24
  - title: "[AI Scams] What you see or hear may not be real!"
    url: https://ifec.org.hk/web/en/blog/2025/05/ai-scams.page
    publisher: IFEC
    date: 2025-05-20
  - title: オレオレ詐欺の手口と防犯対策
    url: https://www.pref.shizuoka.jp/police/kurashi/bohan/sagi/2006538/oreore.html
    publisher: Shizuoka Prefectural Police
    date: 2026-03-31
authors:
  - anoni-net
related:
  - title: Getting Started with Password Managers
    url: https://anoni.net/docs/en/tools/password-manager/
---

When a relative calls to say they have a new number and urgently need money, a voice that sounds like theirs no longer proves it is them. The FBI's Internet Crime Complaint Center (IC3) has warned that criminals use generative AI to make short audio clips of a loved one's voice and pose as a relative in a crisis to ask for money or a ransom. The FBI recommends agreeing on a secret word or phrase with your family, and Taiwan's Criminal Investigation Bureau likewise advises setting up a shared passphrase with family and friends in advance. A blogger has proposed that the whole family share one changing verification code, with each side reading out half of it during a call; for that, everyone first has to install an authenticator app, the kind that generates sign-in codes, on their phone.

When the author was a child, the family had a password of its own, kept for emergencies, and the author notes that people forget, that a stranger could eavesdrop on the password, and that a trusted friend might give it away. So the author proposes TOTP (time-based one-time passwords) instead: the six-digit numbers in an authenticator app that change every 30 seconds and are normally used to sign in to websites. Every family member scans the same QR code into their own authenticator app; the QR code holds one secret key shared by the whole family, and each phone combines that key with the current time to compute the same six digits. The author wrote the web page that generates the QR code, and according to the author it runs in the browser and doesn't send data to anyone.

To check who is on the line, you first ask the other person to read out the first three digits of the current code, and they then ask you for the last three. The author asks for checks in both directions because "it's very easy for a scammer to say 'Yes, that's the correct code' without knowing the actual code." Reading half each lets both checks use the same code, without waiting 30 seconds for the next one. The cost is that three digits allow only 1,000 combinations, so a scammer has a one-in-a-thousand chance of guessing right, which the author considers an acceptable risk.

:::figure Two-way check with a shared family code
Each phone combines the family's shared key with the current time to compute the same six digits. The other person reads out the first three digits and you read out the last three, so each side can check that the other knows the same code.
- `key` Shared key
- `you` You
- `family` Family
- `first` First 3 of the shared code
- `last` Then the last 3
:::

Among the limits the author lists, if a phone is stolen, unlocked or hacked, whoever holds it can read out the correct code. In the author's words, "You have verified the code, but not the person." The scheme also cannot stop someone coercing a family member, or someone sitting between the two people and relaying the numbers each side reads out.

:::figure Hanging up and checking when a caller has no code word
If the caller cannot give the code word or something feels wrong, hang up first, then call the number you already have or ask another family member. A correct answer only proves that the caller knows the agreed secret.
- `you` You
- `wrong` No code word
- `hangup` Hang up
- `number` Call known number
- `others` Ask a relative
- `right` Correct code word
- `secret` Only proves they know
:::

## Perspective {#perspective}

Both approaches rely on whether the caller knows a secret agreed in advance instead of on how the voice sounds. A fixed code word offers no more protection than TOTP against the coercion and relaying the author lists. Once a fixed code word is spoken, anyone who heard it can use it again later. CBS News quoted the chief executive of the Identity Theft Resource Center as saying there have been incidents where the victim said the code word before the other person did.

A TOTP code changes every 30 seconds, so a number that has been spoken stops working once the next code appears, and being overheard or saying it first does less harm. The key, however, sits on every family member's phone, so the more relatives share it, the greater the chance that one of those phones is stolen or unlocked. According to the post, an ordinary authenticator app can scan the code; those with source code public on GitHub include Aegis for Android and 2FAS, which is available on both Android and iOS.

The author also notes that when the whole family shares one key, a brother can pretend to be a sister. Setting up a separate code for each person avoids this, though in a large family that may be a lot of work.

For families with elderly parents or easily distracted children, a fixed code word can come first, and the author stresses making the check a habit in ordinary calls. Following the advice in the CBS report, family members also need to know that the caller says the code word first and they do not volunteer it. For a code that is different every time, everyone installs an authenticator app on their own phone and the family gathers to scan the same QR code, which assumes each person can open the app and find that number.

Authorities and groups elsewhere in Asia also advise checking identity through something other than the voice. Hong Kong's Investor and Financial Education Council (IFEC) recommends "a pre-agreed secret code word or question" and checking any request for money through multiple channels. Shizuoka Prefectural Police in Japan suggest that families agree on a code word against ore-ore fraud (オレオレ詐欺), in which callers pose as a son, grandchild or other relative. The Singapore Police Force's April 2026 advisory on "fake friend call" scams advises confirming the caller's identity "through other sources".

When a message claims to come from a relative who has changed numbers and asks for money, Taiwan's Criminal Investigation Bureau advises confirming through the old mobile number or by contacting other relatives and friends. If something feels wrong during a call, hang up first; in Taiwan you can call 165, the anti-fraud hotline, to check. If the caller cannot give the code word, you can also hang up and call back on the number you already have for them, or ask another family member. If a relative has lost their phone and cannot be reached on their usual number, asking other family members still works and needs no prior arrangement.
