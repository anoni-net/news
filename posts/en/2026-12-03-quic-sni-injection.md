---
title: Site names in QUIC connections and a report of forged-packet blocking in China
short_title: Reported forged QUIC packets against x.com
description: Readers outside China are not affected by this blocking, but an encrypted connection can still let equipment along the network path read the name of the site being visited. On 23 November a user reported that HTTP/3 connections to x.com from China were failing and attributed this to two forged packets, and as of 30 November it was the only report. ECH, which can encrypt the site name, still depends on support from the website and on encrypted DNS.
meta_description: A user in China reported HTTP/3 connections to x.com failing because of forged packets. QUIC still exposes site names, and ECH can hide them only in part.
date: 2026-12-03T00:05:00+08:00
slug: quic-sni-injection
categories:
  - censorship
regions:
  - CN
sources:
  - title: Forged packet injection against QUIC SNI x.com, China, since 2026-11-17
    url: https://github.com/net4people/bbs/issues/689
    publisher: GitHub
    date: 2026-11-23
  - title: Exposing and Circumventing SNI-based QUIC Censorship of the Great Firewall of China
    url: https://gfw.report/publications/usenixsecurity25/en/
    publisher: GFW Report
    date: 2025-07-31
  - title: Using TLS to Secure QUIC
    url: https://www.rfc-editor.org/rfc/rfc9001.html
    publisher: RFC Editor
  - title: TLS Encrypted Client Hello
    url: https://www.rfc-editor.org/rfc/rfc9849.html
    publisher: RFC Editor
  - title: ECH Protocol
    url: https://developers.cloudflare.com/ssl/edge-certificates/ech/
    publisher: Cloudflare
  - title: Encrypted Client Hello (ECH) in Censorship Circumvention
    url: https://petsymposium.org/foci/2025/foci-2025-0016.php
    publisher: FOCI
  - title: Firefox 119.0, See All New Features, Updates and Fixes
    url: https://www.firefox.com/en-US/firefox/119.0/releasenotes/
    publisher: Mozilla
    date: 2023-10-24
  - title: "CircumVolve: Automated Discovery of Censorship Evasion Strategies Using Large Language Models"
    url: https://gfw.report/publications/ccs26/en/
    publisher: GFW Report
    date: 2026-11-16
  - title: Measuring HTTP/3 censorship with OONI Probe
    url: https://ooni.org/post/2022-http3-measurements-paper/
    publisher: OONI
    date: 2022-01-19
related:
  - title: How to choose encrypted DNS, and how to check it actually works
    url: https://anoni.net/docs/en/tools/encrypted-dns/
authors:
  - anoni-net
---

Encrypting a connection with HTTPS or HTTP/3 (the newest version of the protocol that carries web pages) can still leave the name of the website visible to equipment along the network path. On 23 November a user posted on net4people, a forum for discussing internet censorship, that HTTP/3 connections to `x.com` from China kept failing. From packet captures, the poster concluded that the Great Firewall (GFW, China's internet censorship system) had sent forged packets. The report concerns only networks in China, and readers elsewhere are not affected by this blocking.

When TLS (the encryption protocol behind HTTPS) sets up an encrypted connection, it sends the site's name, the Server Name Indication (SNI), in plaintext, and our piece on [the TLS Middlebox experiment in OONI Probe](https://anoni.net/news/en/2026/11/ooni-tls-middlebox/) covered equipment that intercepts connections based on SNI. HTTP/3 runs on a transport protocol called QUIC, which encrypts traffic from the very first packet, and that packet carries the SNI as well. Under RFC 9001, the QUIC standard, the keys for the first packet are derived from the connection ID and a fixed value published in the standard. Because the connection ID sits in an unencrypted field at the start of the packet, anyone passively watching the network can derive the keys and decrypt the packet's contents.

:::figure The site name still readable in an encrypted connection
HTTPS and HTTP/3 encrypt the contents of a connection, but equipment in the middle of the network may still read the name of the site from the packets that open it.
- `content` Encrypted
- `you` You
- `middle` Network equipment
- `site` Website
- `name` Readable site name
:::

Since April 2024 Chinese censorship equipment has decrypted the first QUIC packet of connections at scale, read the site name and applied filtering rules to it, as researchers documented in a paper at USENIX Security 2025. When that packet names a domain on the blocklist, the equipment drops the client's subsequent packets to the server for three minutes, for the same combination of client address, server address and server port.

According to the poster, this time the censorship equipment injects two forged QUIC packets. One is a `CONNECTION_CLOSE`, which asks for the connection to be closed, and the other is a Version Negotiation packet, which a server normally sends only when it does not support the QUIC version the client is using. The poster also observed the forged packets arriving before the server's genuine response, and described them as a newly added blocking method. As of 30 November this was the only report, with no other replies in the thread and no public independent measurements yet.

## Perspective {#perspective}

The site name can be encrypted with ECH (Encrypted Client Hello), a published standard, which uses the website's public key to encrypt messages in the handshake (the exchange of settings before an encrypted connection is set up). According to Cloudflare's documentation, when a browser connects to a site on Cloudflare with ECH enabled, the name visible in the handshake is always `cloudflare-ech.com`. Anyone watching from the middle of the network can therefore only work out that the user is connecting to Cloudflare, and as of 30 November ECH is on by default on Cloudflare's free plan. The poster did not test whether ECH avoids this round of forged packets.

The authors of a study presented at FOCI 2025 concluded that ECH's contribution to censorship circumvention was limited in 2025, when Cloudflare was the only major provider supporting it. Browsers obtain a site's ECH key through DNS (the lookup that turns domain names into IP addresses), and the authors considered ECH's dependence on encrypted DNS an especially difficult part. They also observed that China and Iran, by blocking encrypted DNS, were indirectly blocking ECH. According to Cloudflare's documentation, network administrators can also stop browsers such as Chrome and Firefox from using ECH from the DNS resolver side.

Public measurements elsewhere in Asia point in different directions. In a 2026 ACM CCS paper published by GFW Report, the paper's authors describe equipment in Kazakhstan and Pakistan that drops the first QUIC packet carrying a blocked site name and then blocks the connection, unlike in China, where that first packet gets through. According to the USENIX Security 2025 paper, which cites a forum report, Uzbekistan blocked QUIC connections carrying ECH in December 2024, and as of June 2025 that paper's authors knew of no country other than China blocking QUIC based on SNI. In measurements from 2021 (reported in January 2022), OONI found no sign of HTTP/3 censorship at its vantage point in Kazakhstan or on two networks in India, while on one network in Iran it found blocking aimed at HTTP/3 that OONI's researchers assumed to be a filter on UDP endpoints.

Firefox has offered ECH since version 119 in October 2023, but if DNS lookups are not encrypted, the site name is already exposed at the lookup stage. People who want to stop their network provider from reading site names can turn on encrypted DNS (DNS over HTTPS) in their browser, and how to choose a service and check that it is actually working is covered on the docs site's [encrypted DNS page](https://anoni.net/docs/en/tools/encrypted-dns/){target="_blank"}. If a site is not hosted with a provider that supports ECH, or the network blocks encrypted DNS, the site name can still be read. Even with ECH, the IP address and the provider being connected to remain visible to equipment along the path.
