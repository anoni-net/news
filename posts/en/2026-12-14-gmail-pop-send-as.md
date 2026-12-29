---
title: Gmail's third-party mailbox features ending in January 2027
short_title: Gmailify and Gmail POP shutdown
description: POP fetching and Gmailify on the web version of Gmail end in January 2027, but a Google help page updated on 16 December says Send mail as will stay. As of 24 December, Google had not given an exact date for the shutdown. Forwarding from the original mailbox and adding other accounts in the Gmail app will keep working.
date: {created: 2026-12-14T00:00:00+08:00, updated: 2026-12-24}
slug: gmail-pop-send-as
categories:
  - security
sources:
  - title: Learn about changes to third-party email account support in Gmail
    url: https://support.google.com/mail/answer/17101213?hl=en
    publisher: Gmail Help
  - title: Learn about upcoming changes to Gmailify & POP in Gmail
    url: https://support.google.com/mail/answer/16604719?hl=en
    publisher: Gmail Help
  - title: Send emails from a different address or alias
    url: https://support.google.com/mail/answer/22370?hl=en
    publisher: Gmail Help
  - title: Gmail將於2027年1月停用第三方帳戶代寄功能，Google示警替代工具資安風險
    url: https://www.ithome.com.tw/news/181011
    publisher: iThome
    date: 2026-12-04
  - title: Download
    url: https://www.thunderbird.net/en-US/thunderbird/all/
    publisher: Thunderbird
  - title: thunderbird/thunderbird-android
    url: https://github.com/thunderbird/thunderbird-android
    publisher: GitHub
  - title: M66B/FairEmail
    url: https://github.com/M66B/FairEmail
    publisher: GitHub
  - title: mail.google.com
    url: https://en.greatfire.org/https/mail.google.com
    publisher: GreatFire
  - title: Gmail gets burned by China's 'Great Firewall'
    url: https://www.csmonitor.com/Technology/2014/1229/Gmail-gets-burned-by-China-s-Great-Firewall
    publisher: CSMonitor
    date: 2014-12-29
  - title: 帮助中心_常见问题
    url: https://help.mail.163.com/searchFAQ.do?m=search&word=%E5%AE%A2%E6%88%B7%E7%AB%AF%E6%8E%88%E6%9D%83%E7%A0%81
    publisher: NetEase Mail
authors:
  - anoni-net
---

Many people have pulled their work, school, Yahoo or Outlook mailboxes into Gmail for years, so they can read and reply to all of it in one place. Google originally announced that it would remove the three features behind this setup in January 2027, but according to a help page updated on 16 December, the setting for sending from a third-party address, Send mail as (also called "Send as"), is staying, and existing setups need no changes. The two still being removed sit in the settings of Gmail on the web: Check mail from other accounts, which fetches mail over POP (a protocol for downloading messages from a server), and Gmailify, which applies Gmail's spam filtering to another mailbox. As of 24 December, Google had given only the month, not an exact date.

Send mail as will keep working both on the web and in the Gmail mobile apps, for work, school and other third-party addresses, including custom domains that send through an external mail server. Gmailify and POP fetching are already closed to new setups, while existing ones keep working until January 2027. Adding other mailboxes over IMAP (a protocol that lets a mail program read messages where they sit on the server) in the Gmail app for Android, iPhone and iPad is not affected, and mail already imported into Gmail stays in the mailbox.

To fetch mail over POP, Gmail has to sign in to the other mailbox's account. Sending as a work or school address is similar, because Gmail has to connect to that mailbox's outgoing mail server. According to the setup instructions for Send mail as, users enter that SMTP server (the host that sends the mail) in Gmail, along with the account's username and password.

:::figure Two ways to receive mail after Gmail ends POP fetching
Gmail on the web stops fetching mail over POP in January 2027. After that, the original mailbox can forward mail to Gmail, or a mail client on your own device can connect to the original mailbox directly, with the login details stored on the device.
- `pop` POP fetching ends
- `forward` Automatic forwarding
- `client` Mail client
- `login` Login on device
- `origin` Original mailbox
- `gmail` Gmail
- `device` Your device
:::

## Perspective {#perspective}

Reading and sending from several mailboxes in one place means deciding who signs in to those mailboxes, and that is where the two options after the POP shutdown differ. The simplest is to have the original mailbox forward automatically to Gmail, where you can still reply from the original address with Send mail as. The original provider carries out the forwarding, so Gmail no longer needs your login details to receive the mail, though sending from the original address may still require them, as it does for work and school accounts. iThome quoted TechRepublic's reminder to check whether an employer allows work mail to be forwarded before setting it up.

The second option is a mail client on a computer that connects to each mailbox over IMAP and SMTP, or, on a phone, adding other mailboxes over IMAP in the Gmail app. With a client that connects directly, such as Thunderbird, the login details are stored on your own device, and the client sends mail by connecting to the original mailbox's server. The cost is setting up every mailbox on every device, and mailboxes that relied on Gmailify lose Gmail's spam filtering, inbox categories and advanced search. Thunderbird for desktop (Windows, macOS and Linux), Thunderbird for Android (formerly K-9 Mail) and FairEmail are all open-source projects, and all three offer Traditional and Simplified Chinese interfaces.

The mail-client route also depends on reaching each provider's servers, which cannot be assumed in mainland China. GreatFire's third-party measurements show `https://mail.google.com` 100% disrupted there as of 1 October 2026, though they test whether the web address loads rather than IMAP connections. When Gmail was blocked in December 2014, the Christian Science Monitor reported that it had become unreachable even through programs such as Microsoft Outlook and Apple Mail, while a VPN still worked. For mainland readers whose original mailbox is NetEase's 163 Mail, the mail-client route means switching on POP3/SMTP/IMAP in the web settings and signing in with a generated client authorization code, which the page shows only once.

Anyone who has set up Check mail from other accounts or linked Gmailify on the web needs a different setup before January 2027. To keep collecting mail in Gmail and replying from the original address, set up forwarding in the original mailbox and use Send mail as, bearing in mind that reading or deleting a message in Gmail will not sync back to the original mailbox. If you would rather not give Gmail your login details, you can add each mailbox to a mail client such as Thunderbird.
