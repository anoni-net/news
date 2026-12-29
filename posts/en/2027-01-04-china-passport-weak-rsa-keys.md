---
title: Weak RSA keys in a batch of China's passport-issuing certificates
short_title: Weak RSA keys in China's passport certs
description: A researcher has found that dozens of the certificates China uses to issue passports have weak RSA keys, from which the private keys can easily be worked out. The keys belong to the issuing authority, and the digital signatures in passport chips rely on them, so a single key may matter to a large number of passports. According to the researcher's post of 28 December 2026, the International Civil Aviation Organization (ICAO) replied that the affected certificates had been added to a revocation list, and also asked him to consider not going public. Taiwan's Citizen Digital Certificate smart cards had a similar weakness involving shared primes, described in a paper published in 2013.
meta_description: Dozens of the certificates China uses to issue passports have weak RSA keys, a researcher found, and the private keys can easily be worked out.
date: 2027-01-04T00:00:00+08:00
slug: china-passport-weak-rsa-keys
categories: [encryption]
regions: [CN]
sources:
  - title: "Insecure RSA Keys in China's Passport-issuing certificates"
    url: https://blog.hboeck.de/archives/911-Insecure-RSA-Keys-in-Chinas-Passport-issuing-certificates.html
    publisher: blog.hboeck.de
    date: 2026-12-28
  - title: ePassport Basics
    url: https://www.icao.int/icao-pkd/epassport-basics
    publisher: ICAO
  - title: "Doc 9303, Machine Readable Travel Documents, Part 12: Public Key Infrastructure for MRTDs"
    url: https://www.icao.int/sites/default/files/publications/DocSeries/9303_p12_cons_en.pdf
    publisher: ICAO
  - title: Guidelines and Practices for Multi-Party Vulnerability Coordination and Disclosure
    url: https://www.first.org/global/sigs/vulnerability-coordination/multiparty/guidelines-v1.1
    publisher: FIRST
  - title: Vulnerability Disclosure Policy
    url: https://certcc.github.io/certcc_disclosure_policy/
    publisher: CERT/CC
  - title: "Factoring RSA keys from certified smart cards: Coppersmith in the wild"
    url: https://smartfacts.cr.yp.to/smartfacts-20130916.pdf
    publisher: SmartFacts
    date: 2013-09-16
  - title: badkeys
    url: https://badkeys.info/
    publisher: badkeys
  - title: "badkeys/badkeys: Tool to find common vulnerabilities in cryptographic public keys"
    url: https://github.com/badkeys/badkeys
    publisher: GitHub
  - title: ICAO PKD - participants
    url: https://www.icao.int/icao-pkd/participants
    publisher: ICAO
  - title: ICAO PKD - frequently asked questions
    url: https://www.icao.int/icao-pkd/frequently-asked-questions
    publisher: ICAO
authors:
  - anoni-net
---

Dozens of the certificates China uses to issue passports have weak RSA keys, from which the private keys can easily be worked out, a researcher disclosed on his blog on 28 December 2026. The keys belong to the issuing authority, and the digital signatures in passport chips rely on them, so a single key may matter to a large number of passports. Which passports are affected, and how many there are in total, is not stated in the researcher's post.

A chip passport stores the holder's data together with a digital signature that the issuing authority adds using its private key. An inspection system first confirms that the public key belongs to the issuing country, then uses it to check the signature, which shows that the data came from the issuing authority and has not been altered. Public keys can be shared openly, and the International Civil Aviation Organization (ICAO) publishes lists of passport-issuing certificates on its website.

One of the conditions this depends on is that nobody outside can work out the private key from the public key. Once someone else has done so, the signature alone no longer proves that the data came from the issuing authority. The researcher found two weaknesses that break this condition, both involving the prime numbers RSA uses.

An RSA public key contains a number made by multiplying two large primes, and its security rests on how hard it is for anyone else to split that number back into the original two. In 20 of the certificates the two primes are too close together, and Fermat's factorization method separates them quickly. Another 38 share a prime with another key, and computing the greatest common divisor of the two numbers reveals it.

:::figure Two RSA keys that share a prime
Each RSA public key contains the product of two primes. When two keys use the same prime, the greatest common divisor of the two numbers reveals it, and the private keys of both can then be worked out.
- `a` Key A
- `b` Key B
- `left` Prime
- `right` Prime
- `shared` Shared prime
- `broken` Both private keys exposed
:::

The researcher reported the weaknesses to ICAO and to China's national cybersecurity response team (CNCERT) on 24 and 26 October 2026. By his account, ICAO replied on 18 December that the affected certificates had been added to a certificate revocation list (a list published by the issuing country of certificates that should no longer be trusted). ICAO also asked him to consider not disclosing the matter publicly, and he declined. This is only the researcher's account, which does not give ICAO's reasons, and as of 29 December 2026 we had found no public statement from ICAO or CNCERT.

A revocation list only has an effect if inspection systems check it, and once they do, passports whose signatures rely on these certificates will not pass electronic verification. That does not in itself make the passports invalid. Under ICAO's passport specifications, the inspecting side can turn to non-electronic security features to judge whether a passport is genuine.

## Perspective {#perspective}

The main argument for holding off on disclosure is to leave time for a response first. Where there is no evidence that a weakness is already public or being exploited, FIRST, the Forum of Incident Response and Security Teams, recommends in its guidelines giving vendors a reasonable embargo period. Given how revocation lists work, publication could add to the risk if inspection systems in some places have not yet checked the new list.

Even so, we, a community based in Taiwan, support making weaknesses of this kind public, partly because about 65 days had passed between the first report and publication. By the researcher's account ICAO had already replied that the certificates were on a revocation list. The CERT Coordination Center (CERT/CC), a vulnerability coordination center in the United States, normally publishes 45 days after a report whether or not the vendor has a fix, and extends that only for difficult cases such as those that require changing a standard.

Being on a revocation list does not mean that it has been checked everywhere, and publication does still carry a risk. But inspection authorities also need to know that this has happened before they will confirm that the list they use is up to date. If only the researcher and the bodies he notified knew about the weakness, nobody else could ask why the keys were weak, or whether other keys generated by the same equipment had been checked as well.

Taiwan's Citizen Digital Certificate, a smart card for proving identity and signing online that is separate from the national ID card, shows why other keys from the same equipment need checking too. A research team analyzed more than two million public keys and factored 184 of them, as described in a paper published in 2013. Of those, 103 shared primes, while the other 81 did not and could be broken only after the team had studied the patterns in the first batch of primes.

The paper's authors criticized the authorities for at first revoking only the certificates that shared primes, and replacing cards only for those holders. In their view, repeated primes meant that the system generating the random numbers had failed, and every key generated by the same generation of hardware should have been revoked. The team handed over an expanded list in June 2013, and only after confirming it did the authorities begin contacting household registration offices across Taiwan to trace and replace cards from the same batch.

ICAO's Public Key Directory (PKD) is the central platform through which countries exchange these certificates and revocation lists, and China, Hong Kong and Macau are all participants. Chinese passports are issued in three places (the mainland, Hong Kong and Macau), each with its own certificates and revocation list. The researcher's post says only "China" and does not say which of the three the affected certificates belong to.

Tools for checking keys are publicly available, and badkeys, developed by the researcher who reported the Chinese certificates, is an open-source one that checks public keys for known weaknesses. By his description, it can detect any key whose two primes are too close together. Shared primes are detected only if the tool already has the prime on record, or if large numbers of public keys are compared with one another, as in the research on Taiwan's cards. Relying on audits alone can also miss problems, as with [the weak private keys at the certificate authority eMudhra](https://anoni.net/news/en/2026/10/emudhra-weak-ca-keys/), which went undetected through two independent audits and were eventually reported by an outside researcher.

We think issuing authorities should run checks like these before a certificate goes into use, and should also compare all the keys they have generated with one another to look for shared primes. The researcher does not know which software or product China's keys came from, whereas an issuing authority knows what equipment it used and is better placed to trace the rest of a batch when it finds a weak key. Passport holders cannot choose which key the issuer uses, nor can they replace it themselves, so the responsibility should rest with the issuing authority.
