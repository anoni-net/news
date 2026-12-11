---
title: Gmail's third-party mailbox features ending in January 2027
short_title: Gmail Send mail as and POP shutdown
description: Gmail's Send mail as, used to send from a work or other non-Gmail address, ends in January 2027, as do POP fetching and Gmailify on the web. As of 12 December, Google had not announced an exact date. Forwarding from the original mailbox and adding other accounts in the Gmail app will keep working.
date: 2026-12-14T00:00:00+08:00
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

Many people have pulled their work, school, Yahoo or Outlook mailboxes into Gmail for years, so they can read and reply to all of it in one place. Google has announced in the Gmail Help Center that it will remove the three features behind this setup in January 2027, and as of 12 December it had not given an exact date. The first is Send mail as, the Gmail setting for sending from a third-party address (Google calls the feature "Send as"). The other two sit in the settings of Gmail on the web: Check mail from other accounts, which fetches mail over POP (a protocol for downloading messages from a server), and Gmailify, which applies Gmail's spam filtering to another mailbox.

People who only use a Gmail address, or who send from other Gmail addresses, are not affected, and neither are aliases that a company or school has set up through Google Workspace. Send mail as will stop working both on the web and in the Gmail mobile apps. New setups of POP fetching and Gmailify are already restricted, while existing ones keep working until January 2027. Adding other mailboxes over IMAP (a protocol that lets a mail program read messages where they sit on the server) in the Gmail app for Android, iPhone and iPad is not affected, and mail already imported into Gmail stays in the mailbox.

When Gmail sends as a work or school address, it has to connect to that mailbox's outgoing mail server. According to the setup instructions for Send mail as, users enter that SMTP server (the host that sends the mail) in Gmail, along with the account's username and password. POP fetching works the same way, with Gmail signing in to the other mailbox's account to retrieve the messages.

## Perspective {#perspective}

Reading and sending from several mailboxes in one place means deciding who signs in to those mailboxes, and that is where the options after the shutdown differ. The simplest is to have the original mailbox forward automatically to Gmail, which Google's FAQ lists as unaffected. The original provider carries out the forwarding, so the login details never have to be given to Gmail. iThome reported that forwarding cannot replace sending from the other address, and quoted TechRepublic's reminder to check whether an employer allows work mail to be forwarded before setting it up.

The second option is one Google lists: on a computer, a mail client that connects to each mailbox over IMAP and SMTP, or on a phone, adding other mailboxes over IMAP in the Gmail app. With a client that connects directly, such as Thunderbird, the login details are stored on your own device, and the client sends mail by connecting to the original mailbox's server. The cost is setting up every mailbox on every device, and mailboxes that relied on Gmailify lose Gmail's spam filtering, inbox categories and advanced search. Thunderbird for desktop (Windows, macOS and Linux), Thunderbird for Android (formerly K-9 Mail) and FairEmail are all open-source projects, and all three offer Traditional and Simplified Chinese interfaces.

The third option, which is not on Google's list, is a third-party tool or browser extension that claims to reproduce Send mail as. Google's help page carries a warning that such services often require your email credentials or OAuth tokens (credentials that authorise a third party to access an account), and that Google cannot guarantee their safety or how they handle data. Set against the setup instructions above, these tools will in most cases also need permission to sign in to the mailbox in order to send from it, much as Gmail does today for work and school mailboxes. The difference is that the access sits with yet another company.

Some people use a forwarding-only service, which hosts no mailbox, to bring mail for their own domain into Gmail, then reply from that domain with Send mail as. Google's page limits the exemption to Google-hosted identities, and its FAQ recommends Google Workspace for custom domains, so going by those two points, an address on a domain not hosted on Workspace should also count as third-party. According to Google's timeline, every affected user will receive an in-product notification in Gmail, and anyone unsure whether they are in scope can watch for it.

A forwarding service has no mailbox that can be signed in to over IMAP, so a mail client has nothing to connect to. To keep sending and receiving on a custom domain, one route is Google Workspace, which Google recommends. The other is to move the domain's mail to a provider that offers IMAP and SMTP, after which a mail client can handle it as in the second option, and either route means switching services.

The mail-client route also depends on reaching each provider's servers, which cannot be assumed in mainland China. GreatFire's third-party measurements show `https://mail.google.com` 100% disrupted there as of 1 October 2026, though they test whether the web address loads rather than IMAP connections. When Gmail was blocked in December 2014, the Christian Science Monitor reported that it had become unreachable even through programs such as Microsoft Outlook and Apple Mail, while a VPN still worked. For mainland readers whose original mailbox is NetEase's 163 Mail, the mail-client route means switching on POP3/SMTP/IMAP in the web settings and signing in with a generated client authorization code, which the page shows only once.

Anyone who has added a third-party sending address in Gmail's web settings, set up Check mail from other accounts, or linked Gmailify on the web needs a different setup before January 2027. If all you need is to collect mail in one place, forwarding from the original mailbox is the simplest, with replies sent from your Gmail address or from the original mailbox. When you reply from Gmail, recipients will see your Gmail address as the sender instead of the work or other address they saw before. If you want to keep replying from the original address without handing your login details to a third-party tool, you can add each mailbox to a mail client one by one.
