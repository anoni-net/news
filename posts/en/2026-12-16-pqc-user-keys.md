---
title: The post-quantum transition for SSH keys
description: Since the NSA called for a faster move to post-quantum cryptography, much of the software behind browser and SSH connections already handles connection encryption by default, and what users need to watch is the signing keys SSH uses to prove identity. What can be done now is to take stock of SSH and PGP keys, and to switch an SSH key to a post-quantum signature where the services it logs in to support one, or at least to P-384 where they do not. As of 12 December, the OpenSSH change that makes P-384 the default had not been released.
meta_description: After the NSA's post-quantum call, much software already protects connections, and the SSH signing key is what users should check.
date: 2026-12-16T00:00:00+08:00
slug: pqc-user-keys
categories: [encryption]
follows:
  - 2026-12-07-nsa-pqc-lattice
sources:
  - title: "OpenSSH: Post-Quantum Cryptography"
    url: https://www.openssh.org/pq.html
    publisher: OpenSSH
  - title: "OpenSSH: Release Notes"
    url: https://www.openssh.com/releasenotes.html
    publisher: OpenSSH
  - title: "upstream: switch default key type generated to ECDSA NISTP384; ok"
    url: https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8
    publisher: OpenSSH
    date: 2026-12-03
  - title: "upstream: Add support for composite ML-DSA 87 / ECDSA p384"
    url: https://github.com/openssh/openssh-portable/commit/fc6f265302adcbf88c5b4273e9cc9f4e5f81ab94
    publisher: OpenSSH
    date: 2026-12-05
  - title: Keeping HTTPS Connections Safe in Chrome
    url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
    publisher: Google
    date: 2026-12-03
  - title: What This Week's Cryptography News Means for You
    url: https://www.eff.org/deeplinks/2026/12/what-weeks-cryptography-news-means-you
    publisher: EFF
    date: 2026-12-03
  - title: How EFF and Certbot Are Working to Protect Websites
    url: https://www.eff.org/deeplinks/2026/12/how-eff-and-certbot-are-working-protect-websites
    publisher: EFF
    date: 2026-12-04
  - title: Releases
    url: https://grapheneos.org/releases
    publisher: GrapheneOS
  - title: "Project Quantum Leap: Cloudflare will be fully post-quantum in 2027"
    url: https://blog.cloudflare.com/project-quantum-leap/
    publisher: Cloudflare
    date: 2026-12-03
  - title: "[Announce] GnuPG 2.5.20 released"
    url: https://lists.gnupg.org/pipermail/gnupg-users/2026-May/068326.html
    publisher: GnuPG
    date: 2026-05-13
  - title: "RFC 9980: Post-Quantum Cryptography in OpenPGP"
    url: https://www.rfc-editor.org/info/rfc9980
    publisher: RFC Editor
    date: 2026-06-30
  - title: How to find and upgrade SSH and PGP keys using P‑256, ED25519, and Curve25519
    url: https://sethmlarson.dev/how-to-find-and-upgrade-256-bit-curve-keys
    publisher: sethmlarson.dev
    date: 2026-12-04
  - title: 日本政府、2035年までに耐量子計算機暗号（PQC）に移行する方針　重要インフラ・民間事業者にも波及か：内閣官房国家サイバー統括室の中間とりまとめ (Japanese government plans to move to post-quantum cryptography by 2035)
    url: https://atmarkit.itmedia.co.jp/ait/articles/2512/08/news045.html
    publisher: ＠IT
    date: 2025-12-08
  - title: 強化金融機構量子風險整備 金管會發布相關指引 (FSC issues guidelines to strengthen financial institutions' preparedness for quantum risk)
    url: https://udn.com/news/story/7239/9575116
    publisher: United Daily News
    date: 2026-06-18
  - title: HKMA launches quantum preparedness whitepaper and index to support banking sector’s readiness for quantum era
    url: https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/
    publisher: Hong Kong Monetary Authority
    date: 2026-07-27
authors:
  - anoni-net
---

AI labs have privately disclosed findings that affect some of the encryption in use today, according to accounts quoted by Cloudflare and others. In early December the US National Security Agency (NSA) asked for national security systems to speed up their move to post-quantum cryptography (algorithms designed to resist future quantum computers). For users, this transition mostly comes down to SSH keys, such as those used to log in to servers or to push code to GitHub, and people who sign email with a PGP key can take stock of theirs at the same time. As of 5 December, there was no public record of any encryption in use actually being broken (see our [previous article](https://anoni.net/news/en/2026/12/nsa-pqc-lattice/)), and the joint statement from the NSA and two other federal agencies, as quoted by Cloudflare, says the findings "do not present an immediate and widespread threat."

Connection encryption rests on key exchange, and someone who records a connection today could decrypt its contents if they later break that key exchange. Browsers and OpenSSH have therefore switched this layer to hybrid algorithms first, so a connection stays secure as long as either the post-quantum or the classical algorithm remains unbroken. Signatures prove identity, and OpenSSH's explanatory page notes that they carry no risk of being recorded now and decrypted later. As far as the quantum threat goes, a signing key only has to be replaced before a quantum computer able to break it exists.

Signing keys are coming up now because there are separate doubts about 256-bit curves. In the article by the Electronic Frontier Foundation (EFF) introducing Certbot's changes, the joint recommendation from governments and industry for website certificates is to move to post-quantum algorithms, or at least to P-384. Ed25519 and P-256, both common in SSH and PGP keys, are 256-bit curves and fall short of that recommendation too. From the NSA's advice, the EFF infers that the attack, whose details have not been made public, may be possible on ordinary computers and may target certain elliptic curves or RSA.

The encryption handshake between many websites and browsers is already post-quantum, so people browsing the web only need to keep their browser up to date. On phones, GrapheneOS releases from early December also have apps use post-quantum key exchange by default. From 15 March 2027, Chrome plans to stop trusting certificate authorities (the organisations that issue websites' certificates) in its built-in list that use P-256 keys, so websites will need new certificates from authorities that have replaced their keys. The EFF wrote that certificate authorities are expected to contact site administrators when a certificate chain needs updating.

Certbot's change is unrelated to Chrome's and concerns the key of the website's own certificate, in line with the joint recommendation above. The EFF wrote on 4 December that Certbot is switching its default from P-256 to P-384, and that configurations which explicitly set a curve or key type will not change with it. Website administrators using Certbot who do not want to wait can request a P-384 certificate now by adding the `--elliptic-curve secp384r1` option.

A post-quantum signature for SSH shipped in OpenSSH 10.6 in October. `ssh-mldsa44-ed25519` is a composite signature combining post-quantum ML-DSA with classical Ed25519, with both signatures used together in one key. In early December, OpenSSH developers changed `ssh-keygen` upstream to generate P-384 keys by default and added another composite signature combining ML-DSA with P-384, and neither had been released as of 12 December. Whether the released signature can be used depends on the services you log in to and the OpenSSH version shipped with your system.

:::figure The order of the post-quantum switch for SSH keys
Where both the service you log in to and your system's OpenSSH support post-quantum signatures, switch the SSH key to a post-quantum composite key. Where they do not yet, switch to P-384 first and replace the key again once they do.
- `yes` Supported
- `no` Not yet
- `later` Switch later
- `key` Your SSH key
- `service` Service
- `pq` Post-quantum
- `p384` P-384 key
:::

## Perspective {#perspective}

A developer set out how to take stock of keys in a blog post on 4 December. `ssh-add -L` lists the keys in the SSH agent (the program that holds unlocked keys in memory), and keys that are not loaded do not appear, while PGP keys are listed with `gpg -k`. A key type whose name contains `nistp256` or `25519` is a 256-bit curve, and one whose name also contains `mldsa` is a post-quantum composite key and does not count. The post-quantum algorithm ML-KEM added in the GnuPG 2.5 series is used only for encryption.

OpenSSH has used post-quantum key exchange by default since version 9.0, and from 10.1 it shows a warning when connecting to a server that does not support it. If you connect with the `-v` option and the `kex: algorithm` line in the output names an algorithm containing `mlkem` or `sntrup`, the key exchange is post-quantum. The same developer's 4 December post says connections to GitHub already support this kind of key exchange.

The developer recommends using `ssh-mldsa44-ed25519` where a service supports it and switching to P-384 otherwise, which matches the lower bound of the joint recommendation cited by the EFF. As of 4 December, GitHub did not support ML-DSA for the SSH keys used to prove identity. The OpenSSH shipped with Ubuntu 26.04.1 is also only 10.2p1, which cannot generate such keys yet.

P-384 is still a classical algorithm, and once services support post-quantum signatures the key will need replacing again. As of 4 December, Bitwarden supported only Ed25519 and RSA SSH keys, and the developer also writes that RSA-4096 is an acceptable interim option. RSA-4096 is not in the joint recommendation cited by the EFF, and RSA also falls within what the EFF infers might be affected, so people who keep their keys in Bitwarden will have to weigh this themselves. People using FIDO hardware keys (key types `ecdsa-sk` and `ed25519-sk`) cannot switch to P-384 with the `-b` option and should check the actual key type after generating one.

An interim report published in November 2025 by Japan's National Cybersecurity Office in the Cabinet Secretariat sets 2035 as the target, in principle, for moving government agencies to post-quantum cryptography, according to the Japanese IT news site ＠IT. According to the Taiwanese newspaper United Daily News, reference guidelines issued by Taiwan's Financial Supervisory Commission (FSC) in June 2026 lay out a cryptographic inventory for financial institutions in 2026–27 and migration of high-risk, high-criticality systems first by 2035. The Hong Kong Monetary Authority (HKMA) put the banking sector's quantum preparedness at 2.3 out of 10 in July 2026 and aims for a score of 10 by 2030.

Before switching, check which key types your hardware keys, password manager and the services you log in to support, so that the new key can actually log in, and remove the old public key from each service once you have switched. Dealing with this within three months is the developer's personal suggestion rather than an official deadline, and he sees no need to drop everything and switch right away.
