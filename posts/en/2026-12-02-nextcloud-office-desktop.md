---
title: Offline editing in the Nextcloud Office desktop app and the licensing dispute behind it
short_title: Nextcloud Office desktop and Euro-Office
description: On 13 November Nextcloud made the free, open-source Nextcloud Office desktop app available for download. It edits files on your computer without a connection and connects to Nextcloud when you need to collaborate. As of 30 November, the only macOS build is for Apple Silicon. Its editors come from Euro-Office, a fork of ONLYOFFICE, and Nextcloud and ONLYOFFICE read the licence terms differently.
date: 2026-12-02T00:00:00+08:00
slug: nextcloud-office-desktop
categories: [civil-society]
sources:
  - title: Euro-Office comes to your desktop with the Nextcloud Office Desktop app
    url: https://nextcloud.com/blog/euro-office-comes-to-your-desktop-with-the-nextcloud-office-desktop-app/
    publisher: Nextcloud
    date: 2026-11-13
  - title: Euro-Office
    url: https://github.com/Euro-Office
    publisher: GitHub
  - title: Euro-Office/DesktopEditors
    url: https://github.com/Euro-Office/DesktopEditors
    publisher: GitHub
  - title: ONLYOFFICE flags license violations in “Euro-Office” project by Nextcloud and IONOS
    url: https://www.onlyoffice.com/blog/2026/03/onlyoffice-flags-license-violations-in-euro-office-project-by-nextcloud-and-ionos
    publisher: ONLYOFFICE
    date: 2026-03-30
  - title: "Euro-Office: License compliance and what open source means"
    url: https://nextcloud.com/blog/euro-office-license-compliance-and-what-open-source-means/
    publisher: Nextcloud
    date: 2026-04-17
  - title: Your guide to the ONLYOFFICE license and Trademark Policy
    url: https://www.onlyoffice.com/blog/2026/05/onlyoffice-license-and-trademark-policy
    publisher: ONLYOFFICE
    date: 2026-05-20
  - title: Open source Euro-Office productivity suite to launch June 9
    url: https://www.computerworld.com/article/4178807/open-source-euro-office-productivity-suite-to-launch-june-9.html
    publisher: Computerworld
    date: 2026-05-29
  - title: Collabora Office 26.04 is here – even more native on your desktop
    url: https://www.collaboraonline.com/blog/collabora-office-26-04-release/
    publisher: Collabora
    date: 2026-07-01
  - title: 🍂 Autumn Release (2026.10.0)
    url: https://github.com/cryptpad/cryptpad/releases/tag/2026.10.0
    publisher: GitHub
    date: 2026-10-21
  - title: Is https://nextcloud.com blocked in mainland China?
    url: https://en.greatfire.org/https/nextcloud.com
    publisher: GreatFire
  - title: Is https://github.com blocked in mainland China?
    url: https://en.greatfire.org/https/github.com
    publisher: GreatFire
related:
  - title: What Is CryptPad?
    url: https://anoni.net/docs/en/tools/what-is-cryptpad/
authors:
  - anoni-net
---

People who want to keep their documents on their own computers now have another free, open-source office suite that works without a connection. On 13 November Nextcloud made the Nextcloud Office desktop app available for download, with built-in editors for documents, spreadsheets, presentations and PDFs. To work on a file with others, users connect it to Nextcloud, a cloud file platform that can be self-hosted. Installers are available for Windows (x64 and ARM64), Debian, Ubuntu, Fedora and Apple Silicon Macs (M-series chips), and as of 30 November the GitHub releases page had no installer for Intel-based Macs.

Editing local files needs no network, so work can carry on when the connection drops or an online service goes down, and users decide which files go to the cloud. For real-time co-editing, users add a Nextcloud server's address in the app, sign in, and open files stored on that server. One app can connect to several Nextcloud servers at once, and ownCloud, Seafile and Moodle are among the other platforms listed in the project's description on GitHub.

:::figure Where files go in the Nextcloud Office desktop app
Editing files on your own computer needs no network. You connect to a Nextcloud server only when you want to edit with others, and the administrator of that server can read the files stored there.
- `computer` Your computer
- `file` Local file
- `offline` No network
- `optional` Opt in
- `server` Server
- `coauthor` Co-editors
- `admin` Admin can read
:::

The desktop app uses the fonts installed on the computer, and according to the announcement, collaborators who do not have the same fonts will see substitute fonts. A document laid out in a particular Chinese typeface may therefore look different on someone else's computer.

The Nextcloud install page offers digitally signed builds intended for production use, and organisations that need professional support can buy a separate subscription from Nextcloud. The unsigned community builds on GitHub are meant for testing and contributing.

The desktop app's editors come from Euro-Office, a project launched by European companies including IONOS and Nextcloud, whose first production-ready version came out on 9 June. Euro-Office started as a web editor embedded in file platforms such as Nextcloud, and the same project developed the desktop app separately. Euro-Office is a fork (a copy of the source code developed independently) of the open-source edition of ONLYOFFICE and keeps its AGPL v3 licence, which requires anyone who distributes a modified version, or offers one over a network, to publish its source code. The Euro-Office project page gives the reason for the fork as open collaboration with ONLYOFFICE not being possible, and ONLYOFFICE responded on its blog that working within a proper legal and licensing framework is the foundation of any real collaboration.

## Perspective {#perspective}

The two sides disagree over how a modified version should credit its origin, with ONLYOFFICE asking for attribution and separate branding, and Nextcloud arguing that the relevant conditions can be removed under the AGPL. In March ONLYOFFICE publicly asserted that Euro-Office violated its licence, citing conditions it had added in 2021 under section 7 of AGPL v3: distributions must keep the original product's logo, and no right to use its trademarks is granted. Nextcloud argues that the two conditions contradict each other, since they require displaying a logo that one has no right to use, and that AGPL v3 allows such "further restrictions" to be removed, which is why Euro-Office dropped the logo clause. ONLYOFFICE's commercial director said the matter is about transparency over where the technology comes from and respect for the original developer, and the company's May licence guide sets two conditions: the interface must name ONLYOFFICE as the original developer, and modified versions must carry their own branding.

People who only use the app on their own computer have no evident need to deal with the dispute, because ONLYOFFICE's terms are written to apply on distribution, and the freedoms the AGPL gives users include running the software. On whether the matter has been settled, Nextcloud's CEO told Computerworld in late May that the conflict was resolved, while ONLYOFFICE's commercial director denied that the two sides had reached any agreement. Nextcloud updated its article in August, writing that ONLYOFFICE had shared a proposal and changed its licence, and that Euro-Office would update its code to match the new licence. As of 30 November this proposal appears only in Nextcloud's article, with no corresponding public document from ONLYOFFICE.

As of 30 November, Euro-Office's steering committee was still being set up, and in the meantime the project follows a "who codes, decides" model. Groups considering long-term adoption can add the date the committee is formed to their evaluation.

Other open-source options that edit offline include Collabora Office, which is based on LibreOffice, and Nextcloud's web-based Nextcloud Office also offers its existing Collabora-based version. Collabora Office 26.04 is free on Windows, macOS and Linux, and Collabora describes it on its blog as a preview that does not yet come with enterprise support. According to ONLYOFFICE's May licence guide, ONLYOFFICE's own Desktop Editors are available free under AGPL v3. For end-to-end encrypted online collaboration, CryptPad switched its office document editors from ONLYOFFICE to Euro-Office in October, a change we covered in our [week 43 brief](https://anoni.net/news/en/2026/10/weekly-brief-2026-w43/).

In mainland China, GreatFire, a third-party monitor, found nextcloud.com, the domain of Nextcloud's install page, disrupted in its test on 23 September, though that was its only conclusive test of the site. The unsigned builds and the source code are on GitHub, where 64% of GreatFire's 56 conclusive tests of github.com in the 90 days to 11 October showed interference. Both figures are for hostnames, and GreatFire has no separate measurement of the install page or the GitHub download path.

People without a Nextcloud account can download the version for their platform from Nextcloud's install page and, once it is installed, edit DOCX, XLSX, ODT and other files on their computer. Once a user connects to Nextcloud, the server's administrator can read the files, which means the group's own administrator if it self-hosts, or the provider if it uses a hosted service. For collaboration where even the server's administrator cannot read the content, an end-to-end encrypted tool such as CryptPad is the alternative.
