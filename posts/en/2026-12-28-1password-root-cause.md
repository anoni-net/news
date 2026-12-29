---
title: The fake hiring test and release process gaps behind the 1Password breach
short_title: 1Password breach and a fake hiring test
description: Relevant to 1Password users, engineers looking for work, and anyone who maintains code. On 17 December, 1Password published its root cause report on the November breach, which began with a coding test from a fake recruiter. The data downloaded belonged to some accounts in the US region, 1Password.com, and the report does not give the number of people affected. 1Password says it found no evidence that vault data was taken, and outside validation was still unfinished when the report came out.
meta_description: 1Password's November breach began with a fake recruiter's coding test. What was taken, which accounts were in scope, and what users and developers can do.
date: 2026-12-28T00:00:00+08:00
slug: 1password-root-cause
categories:
  - security
follows:
  - 2026-12-01-1password-backend-incident
related:
  - title: Recognizing and preventing phishing
    url: https://anoni.net/docs/en/tools/phishing/
  - title: Getting Started with Password Managers
    url: https://anoni.net/docs/en/tools/password-manager/
sources:
  - title: "November 2026 security incident: Root cause and remediation"
    url: https://1password.com/blog/security-incident-root-cause-remediation-nov-2026
    publisher: 1Password
    date: 2026-12-17
  - title: Technical analysis of the November 2026 security incident
    url: https://1password.com/blog/security-incident-technical-analysis-nov-2026
    publisher: 1Password
    date: 2026-12-17
  - title: Update on a security incident involving 1Password's backend systems
    url: https://1password.com/blog/update-on-nov-2026-security-incident
    publisher: 1Password
    date: 2026-11-25
  - title: 1Password in your region
    url: https://support.1password.com/regions
    publisher: 1Password
  - title: If you can't sign in to your 1Password account
    url: https://support.1password.com/sign-in-troubleshooting/
    publisher: 1Password
  - title: "From fake interviews to malicious repositories: Disrupting Contagious Interview"
    url: https://www.atlassian.com/blog/how-we-build/disrupting-contagious-interview
    publisher: Atlassian
    date: 2026-09-21
  - title: How to use disposables
    url: https://doc.qubes-os.org/en/latest/user/how-to-guides/how-to-use-disposables.html
    publisher: Qubes OS
  - title: 개인정보 보호법
    url: https://www.law.go.kr/LSW/lsInfoP.do?lsId=011357
    publisher: 국가법령정보센터
  - title: 개인정보 보호법 시행령
    url: https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=289537
    publisher: 국가법령정보센터
  - title: 中华人民共和国个人信息保护法
    url: https://www.cac.gov.cn/2021-08/20/c_1631050028355286.htm
    publisher: 国家互联网信息办公室
    date: 2021-08-20
authors:
  - anoni-net
---

The November breach of 1Password began with a coding test from a fake recruiter, according to the root cause report the company published on 17 December. A developer completed the test on a personal computer, and malicious code hidden in it let the attacker work step by step into a production service and download the account data of some users. All of the data came from accounts in the US region, 1Password.com, and the Canadian (1Password.ca) and European (1Password.eu) regions were not affected. The report does not give the number of people affected.

An account's region is set by the choice made at sign-up, so someone living in Asia may also have a US account. The sign-in address shows which one it is, ending in .com, .ca or .eu. Anyone who has forgotten it can look in the Emergency Kit, the backup document provided at sign-up.

1Password finished notifying affected customers on 1 December, and the technical analysis published alongside the report says that every account whose data was downloaded has been sent an email. It would follow that an account that received no email was not included, though the report does not say so directly. Users in the US region can search their mail from around the end of November once more, including the spam folder. They do not need to change anything in their accounts, according to 1Password's November announcement.

The downloaded data includes names, email addresses and account administration data, along with the parameters the server uses to verify a sign-in and the tokens (credentials) attached to links in some invitation and account recovery emails. According to 1Password, a token alone cannot get into an account, and the data taken cannot be used to sign in or read a vault. After reviewing its access logs, 1Password found no evidence that vault data was accessed or downloaded. The security company CrowdStrike had not finished validating the investigation when the report was published, and 1Password says it will update the report if the conclusions change.

The malicious code reached a production service from a personal computer because several safeguards along the way failed, starting with the control on remote access to company computers. 1Password's investigation indicates that the attacker entered a company computer through an SSH connection (an encrypted link for operating another computer remotely) from the developer's personal one. Company policy prohibited such connections, but no technical control blocked them at the time. The attacker then took the token used by GitHub's command-line tool, a credential that stands in for a password and works from any network once copied. It was used to download the company's private source code, and it allowed new code to be pushed as well.

The last safeguard was the review before release. 1Password requires code to be approved by another person before it is merged, but the rules protecting release tags (markers showing that a version is ready to ship) were misconfigured. The attacker tagged code that had not been reviewed, and the deployment process put it live automatically. The malicious version was withdrawn after 24 minutes, and according to 1Password, the apps and browser extensions that users install were not altered.

:::figure Unreviewed code released at 1Password and the data taken
1Password requires code to be reviewed by another person, but the rules protecting release tags were misconfigured. The attacker tagged code that had not been reviewed, and it went live automatically. The attacker downloaded the account data of some US-region users, which 1Password says cannot be used to sign in.
- `code` Code
- `review` Code review
- `tag` Release tag
- `service` Production
- `data` Some account data
- `unusable` No use for sign-in
- `attacker` Attacker
:::

## Perspective {#perspective}

People who maintain code can check whether there is any other route to a release that skips review. On GitHub, the write permission that lets someone contribute code to a repository also lets them create tags, so protecting the main branch is not enough. 1Password enforced review before merging across the whole organisation but left tag protection to each repository, and the strictness varied as a result. Since the incident, only approved automation can create release tags, and the rule is set for the whole organisation, according to 1Password.

The secrets used by automated workflows (credentials such as keys and tokens) are the other thing to check. 1Password had allowed workflows on unreviewed branches to read the secrets stored in a repository, which is how the attacker obtained further keys. Publishing credentials are now issued separately for each job, and only to reviewed code, according to the report. A small open-source project can start by using GitHub's rulesets to limit who can create release tags, then move its publishing keys out of the secrets shared across the repository and into protected environments.

A job applicant asked to download and run a coding test can start with the same step that guards against other scams: find the contact details independently on the company's official website, and confirm that the position and the test are real. For running the test, Atlassian recommends a dedicated, isolated environment, and not a company computer that holds work credentials. Atlassian was writing about a separate fake recruitment campaign and does not mention 1Password, and 1Password's report does not identify the attacker.

Using a personal computer for the test is not enough either. Judging from this incident, as long as that computer can still connect to the company, malicious code may follow the same path in. Those who want to keep their current system can use virtual machine software to create a separate virtual computer for the test and delete it afterwards. Those willing to switch can use the disposable virtual machines in Qubes OS, an open-source operating system, which are wiped after use. A virtual machine cannot protect what is put inside it, so do not sign in to everyday accounts there, copy in SSH keys or share folders with it.

For anyone who has already run a suspicious test, Atlassian's advice is to take the computer offline and notify the security team at their employer, then preserve the repository address, the messages exchanged and the commands that were run. Next, from another device known to be clean, sign out of all sessions and change passwords, tokens and SSH keys, and finally reinstall the original computer. Deleting the test files or running an antivirus scan alone may not remove malware planted later.

1Password offers three regions, the United States, Canada and the European Union, and none in Asia, so readers there can check the sign-in address before reading anything into the lack of an email. In other breaches, what silence means depends partly on the law that applies to the organisation. As of 9 October 2026, South Korea generally required organisations to notify people within 72 hours of learning of a breach. Mainland China's Personal Information Protection Law also requires notice to individuals but gives no number of days, and an organisation may skip that notice if its measures effectively prevent harm, unless the authorities require it.

1Password users should watch for invitations and account recovery requests they did not start, and for emails, text messages and calls that mention 1Password. Affected customers had all been notified by 1 December, so a message that arrives later and claims to be a notice about this incident deserves more suspicion. 1Password will never contact users to ask for their account password or Secret Key, and both should be entered only in the official app you opened yourself or on the official website at an address you typed yourself. Names and email addresses that have already leaked cannot be recalled, so the risk of phishing messages will remain.
