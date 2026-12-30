---
title: Tests of 20 hidden camera detector apps
description: The Electronic Frontier Foundation (EFF) used two hidden cameras to test 20 phone apps that claim to detect them. Few found both, and EFF does not recommend any of the apps. Most of them had ratings of four stars or higher at the time of testing, and most of their features require a subscription.
meta_description: EFF used two hidden cameras to test 20 phone apps that claim to detect them. Few found both, and EFF does not recommend any of the apps.
date: 2027-01-09T00:00:00+08:00
slug: hidden-camera-apps
categories: [security]
sources:
  - title: "We Tested 20 Apps That Claim to Find Hidden Cameras: They Were Confusing, Often Unreliable, and Sometimes Useless"
    url: https://www.eff.org/deeplinks/2026/12/we-tested-20-apps-claim-find-hidden-cameras-they-were-confusing-often-unreliable
    publisher: EFF
    date: 2026-12-06
  - title: "Apps for Detecting Hidden Cameras Generally Don't Work, EFF Report Finds"
    url: https://www.eff.org/press/releases/apps-detecting-hidden-cameras-generally-dont-work-eff-report-finds
    publisher: EFF
    date: 2026-12-07
  - title: "All Devices Detector finder - Apps on Google Play"
    url: https://play.google.com/store/apps/details?id=com.monystudio.detectorhiddendevices&hl=en
    publisher: Google Play
  - title: "Deceptive Behavior - Play Console Help"
    url: https://support.google.com/googleplay/android-developer/answer/9888077
    publisher: Google
  - title: App Review Guidelines
    url: https://developer.apple.com/app-store/review/guidelines/
    publisher: Apple
    date: 2026-10-16
  - title: 機關安全維護宣導-防針孔攝影機偷拍有撇步
    url: https://www.sanchong.police.ntpc.gov.tw/cp-440-24568-17.html
    publisher: 新北市政府警察局三重分局
    date: 2016-06-09
  - title: 反偷拍預防
    url: https://www.2spc.npa.gov.tw/ch/app/data/view?module=publicizearea&id=2073&serno=78025fcd-2bea-4381-9cc5-6d48670c0613
    publisher: 內政部警政署保安警察第二總隊
    date: 2020-11-06
  - title: Information For Survivors
    url: https://stopstalkerware.org/stalkerware-detection-removal-and-prevention/
    publisher: Coalition Against Stalkerware
  - title: Man To Be Charged With Voyeurism And Obstructing The Course Of Justice On Board An Aircraft
    url: https://www.police.gov.sg/media-hub/news/2026/11/20261104_man_to_be_charged_with_voyeurism_and_obstructing_the_course_of_justice_on_board_an_aircraft
    publisher: Singapore Police Force
    date: 2026-11-04
authors:
  - anoni-net
---

Anyone worried about a hidden camera in a hotel room or rented home can find plenty of apps in the app stores that claim to detect one. In December 2026 the Electronic Frontier Foundation (EFF), a US digital rights group, published the results of testing 10 popular apps on Android and 10 on iOS against two hidden cameras, and few of them found both. The apps worked so inconsistently that EFF does not recommend any of them.

With both cameras plugged in and working, one app's screen still clearly showed that nothing had been found. The cameras were hidden in a power strip and an alarm clock. EFF tested all of the apps in its own office, and retested the 10 iOS apps in a home. Only two cameras were used, so results could differ with other models or in other surroundings.

Almost all of the apps scan for devices on Wi-Fi or Bluetooth. Some also search with the phone's camera or with infrared, and several use the magnetometer, the sensor in a phone that measures magnetic fields. Most only list the connected devices, leaving users to work out for themselves which one is a camera.

| Detection method | Results in EFF's tests |
|---|---|
| Wi-Fi scan | Some apps marked almost every device as unknown or suspicious; two iOS apps did explicitly identify a camera |
| Bluetooth scan | Dozens of devices listed, with the number shifting every few seconds and no consistent change when the cameras were unplugged and replugged |
| Lens and infrared | Three apps consistently found one of the two cameras with the lights off; another marked the number 6 on a keyboard as a possible camera |
| Magnetometer | Ineffective in every app tested, with readings indistinguishable from those of other electronics in the room |

EFF credited only one app, on Android, with detecting both cameras, and what it showed on screen for the second did not match the app's own instructions. One iOS app found each camera at least once, but not consistently.

The store ratings give no hint of these problems. At the time of testing, 17 of the 20 apps were rated 4.0 or higher, although many users wrote in reviews that the apps did not work at all. Most are free to download, but most features require a subscription. Two of the Android apps were free, and one of those also detected one camera, so paying does not necessarily get you a more effective app.

## Perspective {#perspective}

People who have not checked know that they are unsure, while people told that nothing was found may stop looking. That is why we, a community based in Taiwan, think the reassurance people pay for may be more dangerous than not checking at all. EFF raises a similar concern: if an app misses a camera that is in someone's home, they "could find themselves in an even worse situation because the app gave them a false sense of security".

EFF specifically mentions people experiencing intimate partner violence, who may have a camera hidden in their own home. In our earlier briefing on [digital abuse by partners and family members](https://anoni.net/news/en/2026/12/tech-abuse/), we wrote that not getting an unknown tracker alert on your phone does not mean there is no tracker on you. Going by EFF's results, the same goes for camera detector apps: finding nothing does not mean there is nothing there.

Google Play and the App Store both prohibit apps from misleading users and require descriptions to reflect accurately what an app does, and Google Play also bans apps whose claimed functions are impossible to implement. Applying these rules to camera detectors is not easy, because several did find one of the cameras, and developers may also state the limits in their descriptions. On the Google Play page of the app that EFF credited with detecting both, one line reads "Detect hidden devices instantly!", while the disclaimer states that results are not guaranteed and that "no alert does not guarantee that an area is free of hidden devices" (checked on 30 December 2026). It is hard to judge from a description like that whether an app works before paying for it.

We think the stores should require apps of this kind to prove that they work, because the ratings users have to go on do not reflect the problems EFF found either. The stores would first need to set a standard for which cameras and surroundings to test with. Apple already has a similar requirement for health measurements: apps that make accuracy claims must disclose their data and methodology, and are rejected if these cannot be validated.

For travelers who want to check a room themselves, police in New Taipei City, Taiwan, advise starting with the fixtures and objects that face the bed, and the Special Police Second Headquarters of Taiwan's National Police Agency also lists clocks, mirrors and air conditioning vents among the places where a camera may be hidden. EFF considers it unrealistic to expect people to photograph every object in a room with their phone. Even if you check and find nothing, you cannot be sure that there is no camera. If you do find one where you are staying, the Second Headquarters advises you to keep calm, call the police immediately and give them the relevant information.

Singapore's police also ask the public to report voyeurism immediately, whether they witness it or learn that someone else is a victim. The offense falls under Section 377BB of Singapore's Penal Code 1871. In November 2026, announcing a charge over a case on board an aircraft, the police said the offense carries up to two years in prison, a fine, caning, or any combination of these.

If you suspect that a partner or family member installed the camera, plan for your safety before doing anything about it. The Coalition Against Stalkerware warns that an abuser may notice when stalkerware (apps secretly installed to monitor a phone's user) is removed, and that the violence could escalate. By the same reasoning, removing a camera may carry similar risks.
