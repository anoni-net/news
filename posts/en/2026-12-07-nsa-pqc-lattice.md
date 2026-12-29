---
title: An AI-found attack on lattice cryptography and the NSA's call to speed up the post-quantum transition
short_title: AI lattice attack and the NSA PQC advisory
description: Anthropic published attacks on lattice cryptography found by an AI model, the NSA asked those running US national security systems to speed up their move to post-quantum cryptography, and rumours followed that no encryption is safe. A joint statement from Anthropic and OpenAI says the discoveries the NSA referred to are separate from the papers. As of 5 December there is no public record of any encryption in use being broken in practice, and a first step for ordinary users is to keep their browser, Signal and Tor Browser up to date.
meta_description: Rumours that encryption is broken followed an AI-found lattice attack and an NSA advisory. As of 5 December, no practical break is on public record.
date: 2026-12-07T00:00:00+08:00
slug: nsa-pqc-lattice
categories: [encryption]
sources:
  - title: formal-math/lattices
    url: https://github.com/anthropics/formal-math/tree/main/lattices
    publisher: Anthropic
  - title: Initial Assessment of Anthropic’s Findings on Lattice Cryptography
    url: https://cirg.org/statements/1/
    publisher: CIRG
    date: 2026-11-30
  - title: Post-quantum cryptography is still safe
    url: https://blog.cloudflare.com/pq-is-still-safe/
    publisher: Cloudflare
    date: 2026-12-01
  - title: NSA urges faster encryption upgrades as AI discovery raises security risks
    url: https://www.cnbc.com/2026/12/02/nsa-post-quantum-cryptography-ai-risk.html
    publisher: CNBC
    date: 2026-12-02
  - title: Joint statement from Anthropic and OpenAI on recent advances in cryptography
    url: https://www.anthropic.com/news/joint-statement-cryptography
    publisher: Anthropic
    date: 2026-12-05
  - title: Post-quantum key exchange in Tailscale v1.106
    url: https://tailscale.com/blog/pqc-key-exchange
    publisher: Tailscale
    date: 2026-12-03
  - title: "The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't"
    url: https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams
    publisher: Bitsight
    date: 2026-12-03
  - title: What to Make of the NSA Advisory
    url: https://words.filippo.io/nsa-advisory/
    publisher: words.filippo.io
    date: 2026-12-02
  - title: PQC support
    url: https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/
    publisher: Cloudflare
  - title: Quantum Resistance and the Signal Protocol
    url: https://signal.org/blog/pqxdh/
    publisher: Signal
    date: 2023-09-19
  - title: Signal Protocol and Post-Quantum Ratchets
    url: https://signal.org/blog/spqr/
    publisher: Signal
    date: 2025-10-02
  - title: "[tor-relays] Post-Quantum Cryptography in Tor's TLS Layer: Help needed!"
    url: https://forum.torproject.org/t/tor-relays-post-quantum-cryptography-in-tors-tls-layer-help-needed/21288
    publisher: Tor Project Forum
    date: 2026-02-27
  - title: Keeping HTTPS connections safe in Chrome
    url: https://blog.google/security/keeping-https-connections-safe-in-chrome/
    publisher: Google
    date: 2026-12-03
  - title: "age v1.4.0: post-quantum by default"
    url: https://github.com/FiloSottile/age/releases/tag/v1.4.0
    publisher: GitHub
    date: 2026-12-01
  - title: 日本政府、2035年までに耐量子計算機暗号（PQC）に移行する方針　重要インフラ・民間事業者にも波及か：内閣官房国家サイバー統括室の中間とりまとめ (Japanese government plans to move to post-quantum cryptography by 2035)
    url: https://atmarkit.itmedia.co.jp/ait/articles/2512/08/news045.html
    publisher: ＠IT
    date: 2025-12-08
  - title: South Korea Moves Quantum-Safe Encryption Deadline Up to 2031
    url: https://www.eweek.com/news/south-korea-post-quantum-cryptography-2031-apac/
    publisher: eWeek
    date: 2026-11-20
  - title: 为应对量子计算威胁，我国征集新一代商用密码算法 (China calls for new-generation commercial cryptographic algorithms to counter the quantum computing threat)
    url: https://www.ithome.com/0/829/621.htm
    publisher: IT之家
    date: 2025-02-09
related:
  - title: The Scope of End-to-End Encryption
    url: https://anoni.net/docs/en/basics/e2ee/
  - title: Local file encryption with age
    url: https://anoni.net/docs/en/utils/age/
authors:
  - anoni-net
---

On 30 November Anthropic published four mathematical papers on lattice cryptography, and two days later the US National Security Agency (NSA) asked those running national security systems to speed up their move to post-quantum cryptography. CNBC reported the two together and used the word "crack" for the method Anthropic's model had found, and rumours followed that no form of encryption is safe. A joint statement from Anthropic and OpenAI on 5 December says the discoveries the NSA referred to are separate weaknesses found by researchers at the two companies, unrelated to these papers. As of 5 December there is still no public record of any encryption in use being broken in practice.

Ordinary users should watch for the risk of today's encrypted connections being recorded and decrypted later. The Signal app and the browsers they already use mostly protect against it.

Post-quantum cryptography is encryption designed to resist future quantum computers, and lattice cryptography is one of its main families. ML-KEM and ML-DSA, the post-quantum standards of the US National Institute of Standards and Technology (NIST), are both built on lattices. Anthropic's published description says the results in the four papers were found by an internal research Claude model.

Anthropic shared the results in advance with several members of the Cryptography Incident Review Group (CIRG), a group that reviews cryptographic incidents. In CIRG's assessment, Anthropic's most prominent result is a quantum algorithm for attacking certain lattice problems, and running it requires large-scale quantum computers. Applied to the two standards, it needs vastly more computation than the best previously known attacks, which were already far beyond practical reach. CIRG also expects the new attack to be improved.

Cloudflare estimated in a post on 1 December that the new algorithms need at least billions of logical qubits (error-corrected qubits that can compute reliably), while today's quantum computers have only around thousands of qubits. Cloudflare's conclusion is that Anthropic's research "is purely theoretical, and does not impact the security of deployed cryptosystems."

On 2 December the NSA advised owners, operators and vendors of national security systems to immediately accelerate their transition, according to a summary by Bitsight. The NSA also issued a press release the same day, and a joint statement with two other federal agencies. As Tailscale and Cloudflare quote them, frontier AI labs privately disclosed discoveries that affect some cryptography currently in use, and the current assessment is that they do not present an immediate and widespread threat.

In their joint statement, Anthropic and OpenAI say that researchers at the two companies, while testing unreleased models, separately found weaknesses in some of the cryptography that protects the internet. The weaknesses are in the underlying mathematics and have always existed, and according to the statement they do not affect NIST's post-quantum standards and are not an immediate threat to the public. The two companies are not publishing their methods or exact discovery timelines. Both are bringing forward the migration of their own systems from several years out to the first half of 2027, with critical systems finishing earlier.

:::figure Double protection in hybrid key exchange
When an up-to-date browser connects to a website that supports hybrid key exchange, keys are generated with both X25519 and the post-quantum ML-KEM. Even if today's connection is recorded, both have to be broken before it can be decrypted.
- `you` Your browser
- `hybrid` Hybrid, once updated
- `classical` X25519
- `pq` ML-KEM
- `site` Website
- `recorded` Recorded by others
- `both` Opens only if both break
:::

## Perspective {#perspective}

A cryptographer and the security firm Bitsight both looked to the list of algorithms the NSA wants inventoried to work out what might be affected. The list calls for checks on elliptic curves other than P-384 and P-521, and on EdDSA. That range takes in P-256 and X25519, both common in browsers and SSH. In a post he describes as "hastily drafted", the cryptographer infers that 256-bit elliptic curves, X25519 among them, are "likely broken or significantly weaker than we thought."

His reasoning is that the NSA still allows P-384 and RSA during the transition, and only 256-bit curves are being moved away from. Because the discovery was disclosed by AI companies, he reads it as a classical attack, one run on ordinary computers rather than quantum ones. Bitsight's post describes the same list differently, as "a checklist for the inventory, not a claim that any of them are broken." The joint statement from Anthropic and OpenAI does not name any algorithms either, so both readings remain inferences.

Ordinary users can deal with the "harvest now, decrypt later" risk, in which someone records encrypted connections today and decrypts them once they find a way. The X25519MLKEM768 key exchange used by browsers is a hybrid, generating keys with both the classical X25519 and the lattice-based ML-KEM. In Bitsight's explanation, with a hybrid "security holds as long as either one remains secure."

The cryptographer's concern is the X25519 half; the other half, ML-KEM, is unaffected by these discoveries according to the joint statement from Anthropic and OpenAI. Signal's PQXDH likewise pairs X25519 with a post-quantum algorithm. According to Bitsight and Signal, on a connection using a hybrid key exchange both halves have to be broken before recorded content can be decrypted. A hybrid key exchange protects the confidentiality of what is sent; authentication, such as website certificates and signatures, has mostly not moved to post-quantum algorithms yet, and the cryptographer counts it among the things to move sooner than planned.

From 15 March 2027, Chrome users visiting a site that has not replaced its certificate will see a full-page warning. Chrome announced on 3 December that from that date it will stop trusting certificate authorities that use ECDSA P-256 keys.

X25519MLKEM768 is the default in Chrome and Edge from version 131, desktop Firefox from 132, Safari from 26, and Tor Browser (the browser for the Tor onion routing network) from 15.0. The browser uses this key exchange only when the website it connects to supports it as well. The new protocol is supported in the latest versions of the Signal app, according to Signal, so keeping Signal updated is enough to use it.

Relays in the Tor network itself (servers that forward Tor traffic) also support the same hybrid key exchange on their TLS connections, and according to a Tor developer's updates in a thread on the project's forum, about 45 percent did as of June 2026. The link from Tor Browser into the Tor network is supported too, and is used when the entry relay it connects to supports it. In the thread's opening post, this is the outermost cryptographic layer of the Tor protocol, from which we infer that the layers of encryption that provide anonymity still used conventional key exchange at that point.

Several governments in Asia had already set post-quantum plans or targets before the NSA statement. According to the Japanese IT news site ＠IT, Japan's National Cybersecurity Office in the Cabinet Secretariat published an interim report on 20 November 2025 that sets 2035 as the target, in principle, for moving government agencies to post-quantum cryptography, with a roadmap due in fiscal 2026. eWeek reported that on 16 November 2026, South Korea's National Intelligence Service and National Security Research Institute published draft cryptographic standards and a migration guidebook, with final versions due in the first half of 2027. At the same time, the intelligence service announced that the government had moved the target for critical systems, such as those handling state secrets and key infrastructure, from 2035 to 2031.

In mainland China, the Commercial Cryptography Standards Research Institute opened a worldwide call in February 2025 for new-generation public-key, hash and block cipher algorithms, according to the Chinese tech site IT之家 (IThome). The aim is to standardise them in response to the threat from quantum computing. These plans concern government systems, critical infrastructure and national standards, and none of them asks individual users to do anything.

The cryptographer's advice for readers who are not cryptography engineers is, "as usual, make sure you can update things." Keeping your browser, operating system, Signal and Tor Browser up to date means later connections will use these protections. There is no need to replace the tools you use because of this news.

If you use age (an open-source file encryption tool) for files you keep long term, you can update to version 1.4.0, where `age-keygen` generates a post-quantum recipient key by default. Old files get the same protection only once they are re-encrypted to the new key.
