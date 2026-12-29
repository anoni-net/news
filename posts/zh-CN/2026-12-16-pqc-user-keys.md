---
title: SSH 密钥的后量子转换进度
description: NSA 要求加速后量子转换之后，浏览器与 SSH 的连接加密已有不少软件默认处理，用户要留意的是 SSH 用来证明身份的签名密钥。现在能做的是盘点 SSH 与 PGP 密钥，SSH 密钥要登录的服务支持后量子签名时就换成它，否则至少换成 P-384。OpenSSH 默认改用 P-384 的修改，到 12 月 12 日还没有发布。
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
  - title: Is https://github.com blocked in mainland China?
    url: https://en.greatfire.org/https/github.com
    publisher: GreatFire
    date: 2026-10-11
  - title: Is https://vault.bitwarden.com blocked in mainland China?
    url: https://en.greatfire.org/https/vault.bitwarden.com
    publisher: GreatFire
    date: 2026-11-15
  - title: Server Regions
    url: https://bitwarden.com/help/server-geographies/
    publisher: Bitwarden
  - title: 为应对量子计算威胁，我国征集新一代商用密码算法
    url: https://www.ithome.com/0/829/621.htm
    publisher: IT之家
    date: 2025-02-09
authors:
  - anoni-net
---

依 Cloudflare 等的引述，AI 实验室私下披露了会影响部分现行加密的发现，美国国家安全局（NSA）在 12 月初要求国家安全系统加速转换到后量子密码（设计来抵抗未来量子计算机的算法）。这波转换落到用户身上的主要是 SSH 密钥，例如用 SSH 密钥登录服务器、连到 GitHub 推送代码的人，用 PGP 密钥签署邮件的人也可以一起盘点。到 12 月 5 日，公开资料里没有任何在用的加密被实际破解的记录（见[前一篇导读](https://anoni.net/news/zh-cn/2026/12/nsa-pqc-lattice/)）。Cloudflare 引述的 NSA 与另外两个联邦机关的联合声明，写这些发现“do not present an immediate and widespread threat”（不构成立即而广泛的威胁）。

连接的加密靠密钥交换，有人今天录下连接，日后破解了密钥交换就能解开内容。浏览器与 OpenSSH 因此先把这一层换成混合算法，只要后量子与经典两种算法其中一种没被破解，连接就仍然安全。签名用来证明身份，OpenSSH 的说明页里写到它没有先录下、日后再解的风险。就量子计算机的威胁而言，签名密钥在能破解它的量子计算机出现前换掉即可。

签名密钥现在就被提起，是因为 256 位的曲线另有疑虑。依美国电子前哨基金会（EFF）介绍 Certbot 的文章，政府与业界对网站证书的联合建议是换成后量子算法，或至少用 P-384。SSH 与 PGP 密钥常用的 Ed25519、P-256 都是 256 位的曲线，照这个建议的标准也不在内。EFF 从 NSA 的建议推论，细节没有公开的那项攻击可能用普通计算机就做得到，对象是某些椭圆曲线或 RSA。

许多网站与浏览器之间的加密握手已经是后量子的，浏览网页的人保持浏览器更新即可。手机上，GrapheneOS 12 月初的版本也让 App 默认使用后量子的密钥交换。Chrome 预定从 2027 年 3 月 15 日起，不再信任内置列表里使用 P-256 密钥的证书颁发机构（替网站签发证书的单位），网站要向换过密钥的证书颁发机构获取新证书。EFF 写到证书链需要更新时，证书颁发机构应该会联系网站管理者。

Certbot 的调整跟 Chrome 的变更无关，改的是网站自己证书的密钥，对应前面的联合建议。EFF 在 12 月 4 日写到 Certbot 正在把默认从 P-256 改成 P-384，手动指定过曲线或密钥类型的设置不会跟着改。用 Certbot 的网站管理者不想等，现在就能加上 `--elliptic-curve secp384r1` 参数申请 P-384 的证书。

SSH 的后量子签名已经在 OpenSSH 10 月的 10.6 版发布，`ssh-mldsa44-ed25519` 是结合后量子的 ML-DSA 与经典 Ed25519 的复合签名，同一把密钥里两种签名一起使用。OpenSSH 开发者 12 月初在上游把 `ssh-keygen` 默认生成的密钥改成 P-384，也加入另一种结合 ML-DSA 与 P-384 的复合签名，到 12 月 12 日都还没发布。已发布的后量子签名是否可用，要看登录的服务与系统附的 OpenSSH 版本。

:::figure SSH 密钥的后量子转换顺序
要登录的服务与系统附的 OpenSSH 都支持后量子签名时，SSH 密钥换成后量子的复合密钥。还不支持时先换成 P-384，等支持之后再换一次。
- `yes` 已支持
- `no` 未支持
- `later` 支持后再换
- `key` 你的 SSH 密钥
- `service` 登录的服务
- `pq` 后量子密钥
- `p384` P-384 密钥
:::

## 导读观点 {#perspective}

一位开发者 12 月 4 日在博客整理了盘点的做法。`ssh-add -L` 会列出 SSH agent（暂存已解锁密钥的程序）里的密钥，没加载的不会列出，PGP 密钥则用 `gpg -k` 列出。类型名称带 `nistp256` 或 `25519` 的就是 256 位的曲线，名称另外带 `mldsa` 的是后量子的复合密钥，不在此列。GnuPG 的 2.5 系列加入的后量子算法 ML-KEM 只用在加密。

OpenSSH 从 9.0 版起就默认使用后量子的密钥交换，10.1 版起连到不支持的服务器会显示警告。连接时加上 `-v` 参数，输出里 `kex: algorithm` 那一行的名称含 `mlkem` 或 `sntrup`，就是后量子的密钥交换。那位开发者 12 月 4 日的文章里写，GitHub 的连接已经支持这种密钥交换。

那位开发者建议服务支持 `ssh-mldsa44-ed25519` 时就用它，否则换成 P-384，与 EFF 引述的联合建议的下限一致。到 12 月 4 日，GitHub 用来证明身份的 SSH 密钥还不支持 ML-DSA。Ubuntu 26.04.1 附的 OpenSSH 也只到 10.2p1，还不能生成这种密钥。

P-384 仍是经典算法，服务端支持后量子签名之后还要再换一次。到 12 月 4 日，Bitwarden 只支持 Ed25519 与 RSA 的 SSH 密钥，那位开发者也写到 RSA-4096 是可以接受的过渡做法。RSA-4096 不在 EFF 引述的联合建议里，RSA 也在 EFF 推论可能受影响的范围，把密钥存在 Bitwarden 的人要自行衡量。用 FIDO 硬件密钥（`ecdsa-sk`、`ed25519-sk`）的人无法用 `-b` 参数换成 P-384，生成之后要确认实际的类型。

在中国大陆连 GitHub 推送代码的人，可以参考长期量测防火长城的 GreatFire。到 10 月 11 日的最后一次测试，`github.com` 近 90 天 56 次有结论的测试里有 64% 受到干扰（量的是网址能否打开，不等于 SSH 连接的状况）。Bitwarden 官方云端只有美国与欧盟两个数据存放区域，`vault.bitwarden.com` 到 11 月 15 日最近 5 次有结论的测试都正常连接，同样不等于 App 能同步。中国大陆的商用密码标准研究院在 2025 年 2 月 5 日发布公告征集新一代商用密码算法。

换之前先确认硬件密钥、密码管理器与要登录的服务支持哪些类型，换好的密钥才能登录，换完之后再到各个服务删掉旧的公钥。三个月内处理是那位开发者个人的建议，不是官方期限，他认为不必放下一切马上换。
