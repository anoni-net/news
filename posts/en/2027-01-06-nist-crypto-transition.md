---
title: New NIST timeline for retiring P-256 and Ed25519
short_title: NIST's new P-256 and Ed25519 deadlines
description: NIST has moved up the date after which US federal agencies must stop using P-256 and Ed25519, from the end of 2035 to the end of 2027. P-256 is common in website certificates and Ed25519 in SSH keys. Both can still be used until then, but may carry security risk. OpenSSH and Certbot had already changed their defaults to P-384 in December 2026.
date: 2027-01-06T00:00:00+08:00
slug: nist-crypto-transition
categories: [encryption]
regions: [US]
follows:
  - 2026-12-16-pqc-user-keys
sources:
  - title: Accelerating Cryptographic Algorithm Transition Timelines
    url: https://csrc.nist.gov/News/2026/accelerating-cryptographic-algorithm-transition
    publisher: NIST
    date: 2026-12-30
  - title: Transition Timelines
    url: https://csrc.nist.gov/projects/crypto-transitions/timelines
    publisher: NIST
    date: 2026-12-30
  - title: USG Follow-Up Joint Statement on Post Quantum Cryptography
    url: https://www.nist.gov/news-events/news/2026/12/usg-follow-joint-statement-post-quantum-cryptography
    publisher: NIST
    date: 2026-12-30
  - title: Transition to Post-Quantum Cryptography Standards
    url: https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
    publisher: NIST
    date: 2026-10-27
  - title: Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities
    url: https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf
    publisher: The White House
    date: 2026-12-02
  - title: "OpenSSH: Release Notes"
    url: https://www.openssh.com/releasenotes.html
    publisher: OpenSSH
    date: 2026-12-28
  - title: Certbot change log
    url: https://github.com/certbot/certbot/blob/main/certbot/CHANGELOG.md
    publisher: Certbot
  - title: GitLab.com now supports post-quantum SSH keys
    url: https://about.gitlab.com/blog/gitlabcom-now-supports-post-quantum-ssh/
    publisher: GitLab
    date: 2026-12-18
  - title: Why Passkeys Remain Essential as Cryptography Evolves
    url: https://fidoalliance.org/why-passkeys-remain-essential-as-cryptography-evolves/
    publisher: FIDO Alliance
    date: 2026-12-14
  - title: Joint statement from Anthropic and OpenAI on recent advances in cryptography
    url: https://www.anthropic.com/news/joint-statement-cryptography
    publisher: Anthropic
    date: 2026-12-05
  - title: 電子政府における調達のために参照すべき暗号のリスト（CRYPTREC暗号リスト） (List of ciphers to be referred to in e-government procurement, the CRYPTREC Ciphers List)
    url: https://www.cryptrec.go.jp/list/cryptrec-ls-0001-2026.pdf
    publisher: CRYPTREC
    date: 2026-12-25
  - title: 日本政府、2035年までに耐量子計算機暗号（PQC）に移行する方針　重要インフラ・民間事業者にも波及か：内閣官房国家サイバー統括室の中間とりまとめ (Japanese government plans to move to post-quantum cryptography by 2035)
    url: https://atmarkit.itmedia.co.jp/ait/articles/2512/08/news045.html
    publisher: ＠IT
    date: 2025-12-08
  - title: South Korea Moves Quantum-Safe Encryption Deadline Up to 2031
    url: https://www.eweek.com/news/south-korea-post-quantum-cryptography-2031-apac/
    publisher: eWeek
    date: 2026-11-20
authors:
  - anoni-net
---

US federal agencies have to stop using P-256 and Ed25519 after the end of 2027, under a new timeline published on 30 December 2026 by the US National Institute of Standards and Technology (NIST). Both are 256-bit elliptic-curve algorithms, with P-256 common in website certificates and Ed25519 in SSH keys. The timeline does not directly bind private organisations in general, but the US government, in a statement issued the same day, strongly encourages the private sector to speed up its own move when protecting sensitive information and systems. Until the deadline both can still be used, though they may carry some level of security risk, and NIST recommends starting to replace them now.

The previous timeline was finalised only in late October 2026, with a deadline at the end of 2035, and two months later that date has moved up by eight years. The reasons NIST gives are continued progress in quantum computing and findings disclosed by US AI labs that affect traditional public-key cryptography. In a joint statement in early December, Anthropic and OpenAI wrote that they had reported the weaknesses they found to the US government. By then the US National Security Agency (NSA) had already asked for national security systems to speed up their move to [post-quantum cryptography](https://anoni.net/news/en/2026/12/nsa-pqc-lattice/) (algorithms designed to resist future quantum computers).

From 2028, federal agencies can no longer rely on P-256 or Ed25519 alone to generate new signatures, which prove identity and show that content has not been tampered with. P-256 is also used to agree on encryption keys when a connection is set up, and there too it can no longer be used on its own and has to be combined with an approved algorithm. Old signatures can still be verified, and whoever holds the keys can still decrypt data encrypted earlier. Systems that cannot yet move to post-quantum algorithms can use P-384, or RSA of 2048 bits or more, in the interim, as both have later deadlines.

:::figure NIST's December 2026 deadlines for signatures and key establishment
P-256 signatures and key establishment and Ed25519 signatures are usable now but may carry risk, and are disallowed from 2028. RSA of 2048 bits or more, P-384 and P-521 are usable through the end of 2028, may carry risk but stay usable from 2029, and are planned to be disallowed from 2033. Post-quantum algorithms have no end date.
- `curves` P-256, Ed25519
- `classical` RSA, P-384, P-521
- `pq` Post-quantum algorithms
- `end-first` Disallowed from 2028
- `end-second` From 2029
- `end-third` 2033 (planned)
- `ok` Usable
- `risky` Usable, may be risky
- `no` Disallowed
:::

The earlier date does not mean that either algorithm has been broken. In a statement on 2 December, the US government wrote that, by its assessment at the time, recent AI advances "do not present an immediate and widespread threat." The 30 December statement says the assessment has not changed but the move should be treated with more urgency. It says the most vulnerable types of algorithm, such as the older signature algorithm DSA, should be dealt with immediately, while P-256 and Ed25519 should be replaced quickly.

Some widely used software changed its defaults before NIST published the dates. OpenSSH 10.7, released on 28 December 2026, switched the default key type generated by `ssh-keygen` from Ed25519 to P-384. Its release notes describe the version as an initial response to growing uncertainty about classical cryptography, and mention 256-bit elliptic curves in particular. Certbot, which obtains certificates for websites, moved earlier, and its version 5.11.0 of 8 December 2026 changed the default from P-256 to P-384 on the basis of an NSA advisory.

NIST allows Ed25519 to remain one component of a dual signature after the cut-off, as long as another is an approved algorithm. SSH keys of the type `ssh-mldsa44-ed25519` sign with both Ed25519 and the post-quantum ML-DSA, and ML-DSA has no end date in the timeline. Under that provision, people who have already switched to this type of key after reading our [previous article](https://anoni.net/news/en/2026/12/pqc-user-keys/) do not need to switch again because of the new timeline. GitLab.com now supports these keys too, and users need OpenSSH 10.6 or later on their computers.

For websites that use Certbot, most certificates will switch to P-384 automatically at renewal once Certbot is updated to 5.11.0 or later. Those set to keep the same key at renewal (`--reuse-key`) have to be changed by hand.

Many passkey implementations also use P-256. On 14 December, before the new timeline was published, the FIDO Alliance, which promotes passkeys, wrote that it saw no compromise of passkeys based on the information public at the time, and recommended that people keep using them.

## Perspective {#perspective}

NIST has set specific deadlines, but the reasons it gives go no further than quantum computing and the AI labs' findings, with no explanation of how those findings shaped its decision. As of 1 January 2027, neither the US government nor Anthropic and OpenAI had published details of the weaknesses. The official documents show which algorithms to replace first, but not whether each one has been weakened, by how much, or whether an attack needs a quantum computer or could run on an ordinary one.

Anthropic and OpenAI wrote in their joint statement that they are not publishing their methods, and that they consult closely with the US government on what to disclose and when. We, a community based in Taiwan, think the attack methods can wait, because keys and certificates have to be replaced separately by whoever runs each system, and publishing too early would leave those who have not finished exposed first. Too much detail about the impact could also give attackers clues, so all we expect is a broad outline.

We think that requiring agencies to switch by a deadline, and encouraging the private sector to follow, comes with a duty to explain the basis for the decision. Without publishing the methods, it is still possible to say whether these findings directly affect P-256 and Ed25519, roughly how large the effect is, and when more will be made public. The 30 December statement lists the most vulnerable types but not the grounds for choosing them.

Japan's list of recommended ciphers for e-government, revised on 25 December 2026, is organised by algorithm rather than by curve, and has ECDSA, EdDSA and ECDH alongside the post-quantum ML-DSA, SLH-DSA and ML-KEM. According to the Japanese IT news site ＠IT, an interim report published in November 2025 by the National Cybersecurity Office in Japan's Cabinet Secretariat set 2035 as the target, in principle, for moving government agencies to post-quantum cryptography. In South Korea, eWeek reported that draft standards for government agencies and public institutions, published by the National Intelligence Service and the National Security Research Institute in November 2026, set out when each algorithm is allowed, restricted or prohibited, and that the post-quantum target for critical systems, such as those handling state secrets, had moved from 2035 to 2031. We think an explanation from NIST would also help governments elsewhere judge whether their own lists and dates need to change.

Our concern is that the cost of the missing explanation will fall on the people who have to switch, because P-384 will also be listed as potentially risky from 2029, and anyone who moves to it now will have to move again later to a post-quantum algorithm. The official advice is to switch now, using algorithms that are still approved as an interim step where necessary. People not bound by the timeline do not know how high the risk is, and can hardly judge whether it is worth switching twice. We hope that the next time NIST adjusts the dates it will publish its grounds as well, so that open-source projects and ordinary users can judge for themselves.
