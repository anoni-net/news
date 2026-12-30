---
title: AI labels in Photoshop 2027 and The New York Times' restriction on its freelance photographers
short_title: NYT limits on Photoshop 2027 over AI labels
description: The New York Times is requiring the freelance photographers it works with not to use Photoshop 2027 for now, on the grounds that its AI features may leave labels in the photos' metadata identifying them as AI-generated. According to Adobe, when qualifying generative AI tools are used, its apps automatically write C2PA labels required by law, and these labels cannot be turned off.
meta_description: The New York Times told its freelance photographers to avoid Photoshop 2027, whose AI features may leave AI-generated labels in photo metadata.
date: 2026-12-04T00:00:00+08:00
slug: nyt-photoshop-ai-update
categories: [press]
regions: [US]
sources:
  - title: The New York Times warns photographers not to update Photoshop over AI features
    url: https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features
    publisher: The Verge
    date: 2026-11-24
  - title: Generative AI content labeling FAQ
    url: https://helpx.adobe.com/creative-cloud/apps/generative-ai/ai-content-labeling-faq.html
    publisher: Adobe
  - title: Adobe Photoshop on desktop release notes
    url: https://helpx.adobe.com/photoshop/desktop/whats-new/photoshop-on-desktop-release-notes.html
    publisher: Adobe
  - title: Content Credentials in Adobe Photoshop
    url: https://helpx.adobe.com/photoshop/using/content-credentials.html
    publisher: Adobe
  - title: C2PA AI Metadata Persisting Despite Content Credentials Being Disabled
    url: https://community.adobe.com/questions-680/c2pa-ai-metadata-persisting-despite-content-credentials-being-disabled-1652317
    publisher: Adobe Community
  - title: Install older versions of Creative Cloud apps
    url: https://helpx.adobe.com/download-install/using/install-previous-version.html
    publisher: Adobe
  - title: contentauth/c2pa-rs
    url: https://github.com/contentauth/c2pa-rs
    publisher: GitHub
  - title: 关于印发《人工智能生成合成内容标识办法》的通知
    url: https://www.gov.cn/zhengce/zhengceku/202503/content_7014286.htm
    publisher: 中国政府网
  - title: Framework Act on the Development of Artificial Intelligence and the Creation of a Foundation for Trust
    url: https://elaw.klri.re.kr/eng_mobile/viewer.do?hseq=71019&key=&type=new
    publisher: Korea Legislation Research Institute
    date: 2025-01-21
  - title: MSIT Releases Guidelines on Ensuring AI Transparency
    url: https://www.msit.go.kr/eng/bbs/view.do?sCode=eng&mId=4&bbsSeqNo=42&nttSeqNo=1215
    publisher: Ministry of Science and ICT, South Korea
related:
  - title: Checking a file's metadata and C2PA labels
    url: https://anoni.net/gears/en/verify/
authors:
  - anoni-net
---

When photo-editing software uses AI features, it may write a label into the image file saying the picture is AI-generated, and news organizations have started restricting which versions their photographers may use. The New York Times has emailed the freelance photographers it works with, requiring them to avoid Photoshop 2027 and later updates when working on assignment for the paper, and a Times spokesperson confirmed the requirement to The Verge. According to the email, features in this version use AI "in ways that may not be apparent to users" and can result in the photos' metadata (the fields in a file that record how it was taken and edited) identifying them as AI-generated. The requirement binds only photographers working for the Times, but any other Photoshop user's files get AI labels too when what Adobe calls qualifying generative AI tools are used.

The report does not say which features are involved, and Adobe had not answered The Verge's questions by the time of its report on 24 November. Photoshop 2027 is version 28.0, released by Adobe in November 2026, while the previous annual release, Photoshop 2026, has version numbers beginning with 27. Version 28.0 adds several generative features, such as editing images with text prompts and generative recomposition and upscaling, and the existing Remove tool has been upgraded to detect and remove shadows and reflections along with the object.

The Verge quotes a 2025 explanation in which the Times says it does not "retouch or digitally manipulate" photos but may "make minimal adjustments to color to ensure we are accurately reproducing the image." In The Verge's reading, the requirement is meant to keep AI labels from inadvertently appearing on the Times' photos, because a single AI label is a blunt way of describing what happened in post-production. The Verge also argues that for a newsroom like the Times, where photo editing is kept to a minimum, labels like these risk losing readers' trust.

:::figure Automatic AI labels from generative tools in Photoshop
According to Adobe, after a qualifying generative tool is used on a photo, an AI label that cannot be turned off is written into the file, where platforms can read it. Content Credentials is a separate setting, and turning it off does not affect this label.
- `auto` Automatic
- `same` Label stays
- `photo` Photo
- `tool` Generative tool
- `tagged` AI label
- `platform` Platforms can read
- `setting` Content Credentials off
:::

## Perspective {#perspective}

The C2PA labels Adobe writes into files come from an open standard for recording where content came from and how it was edited, and the label is embedded in the file without changing the image. C2PA is meant to let anyone who receives a file see where the content came from and what edits it went through, and third-party sites such as social media platforms can also read this data and decide for themselves whether to display a label. According to Adobe's labeling FAQ, the automatic labels stem from the California AI Transparency Act and the EU AI Act, which require providers of generative AI tools to attach machine-readable metadata to the content concerned. When qualifying generative AI tools are used in Adobe's apps, the label is written into the file automatically in the background, and according to Adobe it cannot be turned off.

The label may include the app and model used, when generative AI was used, and whether the content was wholly generated or modified. The layer users can switch on and off themselves is a separate one, Photoshop's optional Content Credentials, which record the editing history only once enabled in the settings. A moderator in the Adobe community replied to a report about Lightroom, another Adobe photo editor, in which photos edited with Generative Remove still carried the AI label on export even with Content Credentials turned off. The moderator explained that this is by design.

The automatic labels apply only to generative AI tools, not to traditional AI features. The Verge reports that it is not always clear which tools in Adobe's apps use AI, and that even older options such as automated selection may now count as part of the AI suite. Going by that description, photographers cannot easily tell while editing which action will leave a label. The Times' requirement also covers the whole version instead of listing a few features.

According to Adobe's labeling FAQ, the label is attached only when generative tools are used. Not using generative tools while editing is therefore a way to reduce labels, and rolling back to an older version does not guarantee a file without them. Going by The Verge's description, though, even older features may count as AI, so it is still hard to be sure which tools leave no label. The Lightroom moderator suggested using the non-generative Heal tool instead for minor retouching, and the sources do not say whether this advice applies to Photoshop 2027.

Photographers on Times assignments who stay on Photoshop 2026 meet this requirement. By default, installing a new version through Adobe's Creative Cloud desktop app removes the older one, and to keep the 2026 version alongside the new one, deselect Remove older versions in the advanced auto-update settings. Those who have already updated can install the older version from More actions on the app's icon. Adobe has been adding C2PA metadata to its apps since August, and generative tools in the 2026 version may write labels as well.

In mainland China, writing an AI label into file metadata has been a legal duty for service providers since 1 September 2025. The Measures for Labeling AI-Generated and Synthetic Content, issued by the Cyberspace Administration of China and three other agencies, require covered providers to add an implicit label to the metadata of all generated or synthetic content. Platforms that distribute content must check for this label and show a notice, and no organization or individual may maliciously remove, alter, forge or conceal it. South Korea's AI Framework Act also requires a label on generative AI output, though the law and the ministry's guidance do not say whether the label goes into file metadata.

Before handing in files, you can check whether they carry C2PA labels with our [file verification tool](https://anoni.net/gears/en/verify/){target="_blank"}. The tool runs in the browser, and when a file carries a label, it verifies the signature with c2pa-rs, the official open-source C2PA library, and checks whether the content has been changed since it was signed.
