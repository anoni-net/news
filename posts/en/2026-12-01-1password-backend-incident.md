---
title: The breach of 1Password's backend systems and the account data taken
short_title: 1Password backend breach and leaked data
description: Relevant to anyone who uses 1Password. On 25 November, 1Password announced that an attacker had used an employee's GitHub account to plant malicious code in its backend services and taken some users' names, email addresses and account administration data. The announcement says vault contents were not accessed and users do not need to change anything. As of 30 November the investigation is still under way, and neither how the account was compromised nor how many people were affected has been disclosed.
meta_description: An attacker used a 1Password employee's GitHub account to plant code in backend services and took some users' names, emails and account data.
date: 2026-12-01T00:00:00+08:00
slug: 1password-backend-incident
categories:
  - security
related:
  - title: Recognizing and preventing phishing
    url: https://anoni.net/docs/en/tools/phishing/
  - title: Getting Started with Password Managers
    url: https://anoni.net/docs/en/tools/password-manager/
sources:
  - title: Update on a security incident involving 1Password's backend systems
    url: https://1password.com/blog/update-on-nov-2026-security-incident
    publisher: 1Password
    date: 2026-11-25
  - title: About your Secret Key
    url: https://support.1password.com/secret-key-security/
    publisher: 1Password
  - title: 1Password Breach Exposes Customer Data, Internal Source Code
    url: https://www.securityweek.com/1password-breach-exposes-customer-data-internal-source-code/
    publisher: SecurityWeek
    date: 2026-11-26
  - title: Hackers help themselves to 1Password's source code and customer data
    url: https://www.theregister.com/security/2026/11/26/hackers-help-themselves-to-1passwords-source-code-and-customer-data/5312317
    publisher: The Register
    date: 2026-11-26
  - title: 1Passwordへの不正アクセスについてまとめてみた
    url: https://piyolog.hatenadiary.jp/entry/2026/11/26/153937
    publisher: piyolog
    date: 2026-11-26
  - title: Notice of Recent Security Incident
    url: https://blog.lastpass.com/posts/notice-of-recent-security-incident
    publisher: LastPass
  - title: KeePassXC Password Manager
    url: https://keepassxc.org/
    publisher: KeePassXC
  - title: 個人情報の保護に関する法律
    url: https://laws.e-gov.go.jp/law/415AC0000000057
    publisher: e-Gov 法令検索
  - title: Personal Data Protection Act 2012, Part 6A
    url: https://sso.agc.gov.sg/Act/PDPA2012?ProvIds=P16A-
    publisher: Singapore Statutes Online
  - title: Data Breach Notification
    url: https://www.pcpd.org.hk/english/enforcement/data_breach_notification/dbn.html
    publisher: 個人資料私隱專員公署
  - title: 個人資料保護法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=I0050021
    publisher: 全國法規資料庫
authors:
  - anoni-net
---

1Password announced on 25 November that an attacker had gained access to an employee's corporate GitHub account and used it to push malicious code to its backend services. The malicious code downloaded the names, email addresses and other account data of a subset of users. The announcement says the attacker at no time accessed vault contents, and that users do not need to change anything in their accounts. As of 30 November the full investigation is not finished, and how the account was compromised and how many people were affected have not been disclosed.

Of the data taken, names, email addresses and the tokens in invitation and account recovery emails matter most to readers. The attacker also took SRP parameters (data used to verify a user's identity at sign-in) and public keys. 1Password explains that the SRP parameters cannot be used to sign in to an account, and that public keys are public by design. According to replies from 1Password's official X account compiled by the security blog piyolog, 1Password was still emailing affected customers on 26 November.

A token is a credential attached to the link in an invitation or account recovery email, and the small number of users who were in the middle of either process during the incident have been notified separately. A token alone cannot get into an account; it has to be combined with single sign-on (SSO) through an organisation's account, or a code sent to the registered email address. 1Password's internal checks found no evidence of accounts being taken over with a leaked token. The codes have also been lengthened from six digits to ten letters and numbers, making them harder to guess.

The attacker also copied source code from private repositories and got into 1Password's CI/CD system (the pipeline that builds, tests and deploys software automatically). CI/CD holds internal credentials the products need to run, and all that may have been exposed have been rotated; the announcement says services and product security were not affected. The Register argues that the attacker's access to CI/CD may be the more troubling part. Its report notes that 1Password has not explained how an employee's GitHub account let the attacker deploy code to its backend services, nor how far the attacker's access to its software build and distribution infrastructure extended.

:::figure Checking an email that mentions 1Password
When an email mentions 1Password, do not enter your account password or Secret Key through a link in it. Open the official app yourself, or type in the address of the official website, and check there.
- `link` Link in the email
- `open` Open it yourself
- `mail` Email you get
- `page` Asks for password
- `app` Official app
:::

## Perspective {#perspective}

The keys that encrypt a vault are derived from the account password the user remembers together with the Secret Key, and 1Password's announcement and support page both say the company holds neither. The Secret Key is 34 letters and numbers, kept only on devices the user has signed in on and in the Emergency Kit (a backup document that contains the Secret Key), and the support page says that without it, a brute-force attack on 1Password's servers cannot decrypt the data. The SRP parameters taken in the breach are also derived from these two, and SecurityWeek cites a 1Password representative on the company's community forum explaining that the account password cannot be brute-forced from them without the Secret Key. All of these security explanations come from 1Password's own documents and staff, and the full investigation is not yet complete.

1Password's announcement says vault contents were not obtained this time, whereas in LastPass's 2022 incident, a backup of customer vault data was copied by the attacker. The Register writes that the breach resembles the first stage of the LastPass breach, when the attacker stole source code from the development environment. According to LastPass, the attacker then used that source code and technical information to target another employee, and only after that copied the backup. Fields such as website usernames and passwords in that backup were encrypted, and LastPass's notice said the attacker may attempt to brute-force master passwords to decrypt them.

Encryption cannot protect the data a provider has to keep on its servers anyway in order to send email and manage accounts, such as names, email addresses and sign-in times. That is mostly what was taken here, and The Register points out that a list of email addresses belonging to people known to use a particular password manager is useful to a phisher. The same report adds that a password manager that has just been breached gives the sender a plausible reason to get in touch.

KeePassXC, an open-source password manager, stores passwords in an encrypted file on the user's own device, and its website says no data is stored on remote servers and there is no cloud service or subscription. Keeping the file only on your own devices means not leaving a name and email address with a provider. The trade-off is that syncing and backing up the file across devices is up to the user.

1Password's announcement advises caution with unexpected emails, texts and calls that mention 1Password, invitations or account recovery. 1Password will never contact users to ask for their account password or Secret Key, and the announcement advises entering them only in the official app you opened yourself, or on the official website at an address you typed yourself. Per that advice, do not enter either on a page opened from a link in an email or text message that asks for them. Names and email addresses that have already leaked cannot be recalled by changing the account password, so when a message mentioning 1Password arrives later, it is safer to check through the app or an address you type yourself.

As of 9 October 2026, Japan's Act on the Protection of Personal Information and Singapore's Personal Data Protection Act required the organisations they cover to report certain breaches to the regulator. Reporting in Hong Kong was voluntary, and an amendment to Taiwan's Personal Data Protection Act adding a duty to report to a regulator had not yet taken effect. Notifying the people affected is not always required either, as Singapore's law requires it only where significant harm is likely. Not receiving a notice therefore does not in itself show that a person's data was untouched.

As of 30 November, 1Password has not explained how the GitHub account was compromised. An update note on the announcement says a root cause analysis (a report on how the incident started and unfolded) will be published in the coming weeks, once the full investigation is complete.
