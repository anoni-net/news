---
title: The Dutch data protection authority's tests of six AI camera glasses and a lawsuit in Germany
short_title: Dutch DPA tests of six AI camera glasses
description: In September and October the Dutch Data Protection Authority (AP) tested six AI camera glasses sold in the Netherlands. On most of them the recording light was not noticeable enough, recording continued after the light was covered, and the AI features sent data to external servers. AP advises consumers not to buy general-purpose models for now and has not named the brands tested. In November a German consumer organisation sued Ray-Ban and started proceedings against Meta.
meta_description: The Dutch data protection authority tested six AI camera glasses. Most had recording lights that were hard to notice and kept recording when covered.
date: 2026-12-02T00:05:00+08:00
slug: ai-smart-glasses-testing
categories: [surveillance]
regions:
  - NL
  - DE
sources:
  - title: "AP raadt aankoop AI-camerabrillen af: ernstige risico's voor gebruikers en omstanders"
    url: https://www.autoriteitpersoonsgegevens.nl/actueel/ap-raadt-aankoop-ai-camerabrillen-af-ernstige-risicos-voor-gebruikers-en-omstanders
    publisher: Autoriteit Persoonsgegevens
    date: 2026-11-19
  - title: "RAN special: AI-camerabrillen onder de loep"
    url: https://www.autoriteitpersoonsgegevens.nl/system/files?file=2026-11/RAN%20special%20AI-camerabrillen%20onder%20de%20loep.pdf
    publisher: Autoriteit Persoonsgegevens
    date: 2026-11-18
  - title: AP waarschuwt gebruikers camerabrillen dat filmen van anderen vrijwel altijd verboden is
    url: https://www.autoriteitpersoonsgegevens.nl/actueel/ap-waarschuwt-gebruikers-camerabrillen-dat-filmen-van-anderen-vrijwel-altijd-verboden-is
    publisher: Autoriteit Persoonsgegevens
    date: 2026-09-22
  - title: "Smart Glasses: Verbraucherzentrale verklagt Meta und Ray-Ban"
    url: https://www.vzbv.de/pressemitteilungen/smart-glasses-verbraucherzentrale-verklagt-meta-und-ray-ban
    publisher: Verbraucherzentrale Bundesverband
    date: 2026-11-24
  - title: "Stellungnahme des Bundesrates: Entwurf eines Gesetzes zur Stärkung des zivilrechtlichen und strafrechtlichen Schutzes vor digitaler Gewalt"
    url: https://dserver.bundestag.de/brd/2026/0590-26B.pdf
    publisher: Bundesrat
    date: 2026-11-20
  - title: "Gesetz gegen digitale Gewalt: Bundesrat will strengere Regeln für Smart Glasses"
    url: https://netzpolitik.org/2026/gesetz-gegen-digitale-gewalt-bundesrat-will-strengere-regeln-fuer-smart-glasses/
    publisher: netzpolitik.org
    date: 2026-11-23
  - title: Meta will disable the camera on AI smart glasses if you tamper or cover the indicator light
    url: https://www.digitaltrends.com/wearables/meta-will-disable-the-camera-on-ai-smart-glasses-if-you-tamper-or-cover-the-indicator-light
    publisher: Digital Trends
    date: 2026-07-08
  - title: yjeanrenaud/yj_nearbyglasses
    url: https://github.com/yjeanrenaud/yj_nearbyglasses
    publisher: GitHub
  - title: 中華民國刑法
    url: https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=C0000001&flno=315-1
    publisher: 全國法規資料庫
  - title: 個人資料保護法
    url: https://law.moj.gov.tw/LawClass/LawSingle.aspx?pcode=I0050021&flno=51
    publisher: 全國法規資料庫
  - title: "\"이러다 몰카 안경 될라\"…개인정보위, 삼성 'AI 글래스' 사생활 방지대책 요구"
    url: https://www.newsis.com/view/NISX20260803_0003734502
    publisher: Newsis
    date: 2026-08-03
  - title: 技术和法规双管齐下 防范智能眼镜偷拍
    url: https://www.news.cn/legal/20260626/08d2d0ba3e9e4f5883bf33c23def59bd/c.html
    publisher: Science and Technology Daily (via Xinhua)
    date: 2026-06-26
  - title: 当智能眼镜成为“行走的摄像头”，隐私边界如何守住？
    url: https://www.news.cn/legal/20260812/d5873938392b4a66836932d3d2dcf489/c.html
    publisher: Workers' Daily (via Xinhua)
    date: 2026-08-12
  - title: MDDI's Response to PQ on Regulating Smart Glasses and AI Wearables to Prevent Covert Recording and Unconsented Data Collection
    url: https://www.mddi.gov.sg/newsroom/mddi-s-response-to-pq-on-regulating-smart-glasses-and-ai-wearables-to-prevent-covert-recording-and-unconsented-data-collection/
    publisher: Ministry of Digital Development and Information, Singapore
    date: 2026-05-06
authors:
  - anoni-net
---

The Dutch Data Protection Authority (Autoriteit Persoonsgegevens, AP) advised consumers on 19 November not to buy general-purpose AI camera glasses for now. AP tested six pairs sold in the Netherlands in September and October and concluded that both the people filmed nearby and the wearers face serious risks. AP did not publish the brands or models, so readers cannot tell whether glasses they see around them were among those tested.

People nearby can hardly tell when the glasses are recording, and according to AP's report only one of the six has a recording light that stands out from some distance in everyday light. Most of the others use a white light, and some are too dim or do not blink. A sticker is enough to cover the light, and all but one pair kept recording once it was covered. AP's press release notes that, according to the manufacturers, recording should not be possible when the light is covered.

Wearers have a hard time finding out where their data goes. All the AI features AP tested process data on external servers, mostly outside the EU, and users are not told which AI models handle their data or which companies it ends up with. Those companies may use it to train new models. For one pair, traffic went to a server in China while the app's privacy statement named Singapore.

:::figure Covered recording lights and data flows in AI camera glasses
Five of the six pairs tested kept recording after the recording light was covered, which makes it hard for people nearby to notice. The AI features send data to external servers for processing.
- `recording` Records with light covered
- `feature` AI features
- `you` You, filmed
- `glasses` Someone's glasses
- `server` External server
:::

AP found a serious vulnerability in several of the glasses, through which someone nearby can connect to the glasses and take control without the user's login details. Whoever connects could use this to take photos and videos, or to retrieve photos and videos not yet imported to the phone. During testing one pair also made a recording without the user noticing, so wearers do not always know when their glasses are recording.

The Federation of German Consumer Organisations (vzbv) announced on 24 November that it had filed an injunction suit (a lawsuit demanding that specific conduct stop) against Ray-Ban (Luxottica) at the Kammergericht, Berlin's higher regional court. vzbv argues that Ray-Ban's online shop does not tell buyers before the sale is completed that, when the glasses collect data about other people, they themselves may be the party legally responsible. Proceedings against Meta have been initiated, with vzbv arguing that Meta's advertising is misleading and that a small blinking white light is not enough to let people in public spaces know their data is being collected. Neither company signed a cease-and-desist declaration after receiving a warning letter.

Germany's Telecommunications Digital Services Data Protection Act (TDDDG) bans devices that are especially suited to covert recording, judged by the device's design. As netzpolitik.org reports, the Federal Network Agency (Bundesnetzagentur), which oversees the market, considers glasses with an indicator light not to meet the conditions for a ban. The Bundesrat, made up of representatives of the state governments, commented on the federal government's draft law to strengthen protection against digital violence and asked for the ban to cover devices technically capable of recording unnoticed, while keeping their use as assistive technology for people with disabilities. The opinion is a request on the government's draft and not law in itself, and whether it is adopted will be decided later in the legislative process.

## Perspective {#perspective}

Whether recording stops once the light is covered depends on whether the manufacturer has the glasses detect that the light is blocked, and AP's report says this is technically possible. Digital Trends, quoting a Meta announcement from July, reports that Meta will have its smart glasses disable the camera when they detect that the light has been physically tampered with or destroyed. Digital Trends also writes that Meta will remove ads and accounts on its platforms that sell modification services.

AP's September guidance also says that a light alone is not enough to let people nearby know their personal data is being processed. vzbv wants the federal government to push, in the reform of the EU's General Data Protection Regulation (GDPR), for manufacturers to provide data-minimising defaults and clearly recognisable recording functions, so that responsibility for data protection is not shifted onto consumers.

One tool for people being filmed is Nearby Glasses, which is open source under the AGPL-3.0 licence and available for Android and iPhone, though the iPhone version cannot keep scanning in the background. According to the project's documentation, the app scans Bluetooth advertisements for manufacturer identifiers (numbers the Bluetooth standards body assigns to each company) and device names, and matches them against Meta, Luxottica, Snap and other manufacturers. Brands outside the list are not detected, and a VR headset from the same manufacturer may be mistaken for glasses. Apps like this can only show that glasses are nearby, not whether anyone is recording, and [ZuckOff](https://anoni.net/news/en/2026/09/zuckoff-smart-glasses-detector/), which we covered in September, has the same limitation.

Wearers in the EU can refer to AP's September explanation of the GDPR, under which filming other people is almost always prohibited. The possible exception is strictly personal or household use, and it no longer applies once the footage is published or widely shared.

In South Korea, Newsis reported in early August that the Personal Information Protection Commission (PIPC) had met Samsung staff in late July about a light or sound that lets people nearby notice when the camera on Samsung's upcoming AI glasses is on. Newsis also reported Samsung's claim that covering or damaging the LED stops the camera immediately. Workers' Daily reports that ten companies in mainland China signed a voluntary self-regulatory convention on AI glasses in June 2026 under the guidance of the Ministry of Industry and Information Technology, while Science and Technology Daily found stickers for covering the light sold online for 2 to 10 yuan. Singapore's Ministry of Digital Development and Information told parliament in May that photography and recording follow the same rules whatever the form of the device, and as of 29 October no indicator requirement had been announced (our [article on the EDPB statement](https://anoni.net/news/en/2026/10/edpb-smart-glasses/) covers Singapore, Taiwan and Japan in more detail).

The Bundesrat wants to shift the test from whether people nearby can notice the recording to whether a device is technically able to record covertly. Next, watch whether vzbv formally sues Meta, and whether Germany's draft adopts the Bundesrat's opinion.
