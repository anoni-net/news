---
title: Data access settings for Siri AI in iOS 27
description: The new Siri in iOS 27 can read Notes, Messages and Mail by default, and requests may be processed on Apple's servers. EFF has listed the settings that narrow what it can read. For now Siri AI works only with Siri set to English.
date: 2026-09-27T03:21:00+08:00
slug: ios27-siri-ai-data-access
categories:
  - tracking
related:
  - title: Phone privacy settings, step by step
    url: https://anoni.net/docs/en/tools/phone-privacy-settings/
  - title: Using AI at work without leaking data
    url: https://anoni.net/docs/en/tools/ai-privacy/
sources:
  - title: How to Limit What Apple's New Siri AI Can Access in iOS 27
    url: https://www.eff.org/deeplinks/2026/09/how-limit-what-apples-new-siri-ai-can-access-ios-27
    publisher: EFF
    date: 2026-09-18
  - title: Turn off and restrict access to Apple Intelligence features on Mac
    url: https://support.apple.com/guide/mac-help/turn-restrict-access-apple-intelligence-mchlb2e44f94/mac
    publisher: Apple
  - title: How to get Siri AI
    url: https://support.apple.com/en-us/127893
    publisher: Apple
    date: 2026-09-22
  - title: How to get the next generation of Apple Intelligence
    url: https://support.apple.com/en-us/121115
    publisher: Apple
    date: 2026-09-14
authors:
  - anoni-net
---

iOS 27 brings a new Siri, Siri AI, merged with Spotlight into one interface, so swiping down on the Home Screen to search also opens Siri. It runs on the iPhone 15 Pro, 15 Pro Max and iPhone 16 or later. As of 27 September, Siri AI is in beta, supports only English, and is not yet available in every region.

By default Siri AI can read Apple's own apps such as Notes, Messages and Mail, and third-party apps once their developers add support. A request may be handled on the phone or sent to Apple's Private Cloud Compute servers, and nothing on screen says which. For people using Advanced Data Protection, whose iCloud data is end-to-end encrypted, EFF's post says cloud processing changes the risk assessment.

On-screen awareness lets you ask Siri about whatever is on screen. EFF's example is summarising an encrypted Signal group chat, whose content may then go to Private Cloud Compute. As of 27 September, neither users nor app developers can block it.

EFF's settings: to keep Siri AI out of an app, turn off Show Content in Search for that app in Settings. To return to the old Siri, set Allowed Siri Version to Siri Classic under Screen Time, Content & Privacy Restrictions. Siri AI does not train on your interactions by default, and consent given during setup can be withdrawn by turning off Improve Siri & Dictation under Privacy & Security, Analytics & Improvements. Apple's help page covers the Mac, where macOS 27 offers Siri Classic after Siri is turned off and each summary feature has its own switch.

:::figure App settings and on-screen awareness in iOS 27's Siri AI
With Show Content in Search turned off for an app, Siri AI no longer draws on its content when answering general questions. Whatever is on screen can still be read through on-screen awareness and may be sent to Apple's Private Cloud Compute servers.
- `phone` Your iPhone
- `app` App with access off
- `screen` Chat on screen
- `siri` Siri AI
- `maybe` May be sent
- `pcc` Apple servers
:::

## Perspective {#perspective}

According to EFF, the "Private" in Private Cloud Compute means the system is designed so that Apple cannot see or keep the data. It does not promise that the data stays encrypted or stays on the device. Using it means trusting that Apple's servers behave as designed, whereas end-to-end encryption only needs the keys to stay on your own devices.

Where you are in Asia decides whether any of this applies yet. Apple's support page says Siri AI does not work when the Apple Account region is mainland China, and Apple Intelligence features do not work on supported devices bought in mainland China. Apple Intelligence itself supports Chinese (simplified and traditional), Japanese, Korean and Vietnamese, but Siri AI needs both the device language and the Siri language set to a supported language, which today means English. For the iPhone, Apple's page names only two exclusions, the EU and Apple Accounts in mainland China, and adds that availability varies by region. Elsewhere in Asia, the practical requirement is running the iPhone and Siri in English. The per-app search settings exist on every iPhone and can be changed now, without waiting for Siri AI to support your language.

On-screen awareness cannot be blocked, so whether an encrypted conversation stays on devices depends on everyone in it. If any member of a group calls up Siri over the chat, the content may leave from that person's phone, and end-to-end encryption does not cover that step. People who discuss sensitive matters in group chats can agree with the other members not to use on-screen awareness on the conversation, and can consider switching back to Siri Classic themselves.

Because you cannot tell which requests left the phone, the only lever is limiting which apps Siri AI can read. Siri AI needs an iPhone 15 Pro or later with the device and Siri language set to English. If that describes your phone, you can turn off Show Content in Search for apps that hold work material or personal records, such as Notes and Mail, especially if you use Advanced Data Protection. With the setting off, Siri AI no longer draws on that app's content when answering general questions, but whatever is on screen can still be sent to Private Cloud Compute through on-screen awareness.
