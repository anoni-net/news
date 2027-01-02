---
title: NIST 停用 P-256 与 Ed25519 的新时间表
description: NIST 把美国联邦机构停用 P-256 与 Ed25519 的期限，从 2035 年底提前到 2027 年底。网站证书常用 P-256，SSH 密钥常用 Ed25519。两者在期限之前都还可以使用，但可能有安全风险。OpenSSH 与 Certbot 在 2026 年 12 月已先把默认值改成 P-384。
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
  - title: 为应对量子计算威胁，我国征集新一代商用密码算法
    url: https://www.ithome.com/0/829/621.htm
    publisher: IT之家
    date: 2025-02-09
  - title: HKMA launches quantum preparedness whitepaper and index to support banking sector's readiness for quantum era
    url: https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/
    publisher: HKMA
    date: 2026-07-27
authors:
  - anoni-net
---

美国联邦机构在 2027 年底之后要停用 P-256 与 Ed25519，这是美国国家标准与技术研究院（NIST）2026 年 12 月 30 日公布的新时间表。两者都是 256 位的椭圆曲线算法，网站证书常用 P-256，SSH 密钥常用 Ed25519。时间表没有直接约束民间机构与企业，美国政府则在同一天的声明里强烈鼓励民间在保护敏感信息与系统时加速更换。期限之前两者都还可以使用，但可能有一定程度的安全风险，NIST 建议现在就开始更换。

前一版时间表 2026 年 10 月底才定稿，期限是 2035 年底，隔两个月就提前了 8 年。NIST 写的理由是量子计算机持续进展，以及美国的 AI 实验室披露了会影响传统公钥加密的发现。Anthropic 与 OpenAI 在 12 月初的联合声明里写，已向美国政府通报发现的弱点。美国国家安全局（NSA）当时已要求国家安全系统加速转换到[后量子密码](https://anoni.net/news/zh-cn/2026/12/nsa-pqc-lattice/)（设计来抵抗未来量子计算机的算法）。

2028 年起，联邦机构生成新的签名（用来证明身份与内容没有被篡改）时，不能再只使用 P-256 或 Ed25519。P-256 也用在连接时协商加密用的密钥，同样不能再单独使用，要跟认可的算法搭配。旧的签名仍可以验证，以前加密的数据，持有密钥的人也仍可以继续解读。还不能换成后量子算法的系统，可以先用期限较晚的 P-384 或 2048 位以上的 RSA 过渡。

:::figure NIST 2026 年 12 月时间表的签名与密钥建立期限
P-256 的签名与密钥建立、Ed25519 的签名，现在可用但可能有风险，2028 年起不得使用。2048 位以上的 RSA 与 P-384、P-521 在 2028 年底前可以使用，2029 年起可用但可能有风险，2033 年起预计不得使用。后量子算法没有期限。
- `curves` P-256、Ed25519
- `classical` RSA、P-384、P-521
- `pq` 后量子算法
- `end-first` 2028 年起不得使用
- `end-second` 2029 年起
- `end-third` 2033 年起（预计）
- `ok` 可以使用
- `risky` 可用但可能有风险
- `no` 不得使用
:::

日期提前不代表这两种算法已经被破解，美国政府 12 月 2 日的声明里写，当时评估 AI 近期的进展“do not present an immediate and widespread threat”（不构成立即而广泛的威胁）。12 月 30 日的声明里写，评估没有改变，但转换要更加紧急。同一份声明里也写，最脆弱的几类算法应该立即处理，例如较旧的签名算法 DSA。P-256 与 Ed25519 则应该尽快转换。

有些常用的软件在 NIST 公布日期之前就先改了默认值，OpenSSH 在 2026 年 12 月 28 日发布的 10.7 版，把 `ssh-keygen` 默认生成的密钥从 Ed25519 改成 P-384。版本说明里写，这一版是对传统密码学不确定性增加的初步回应，其中特别提到 256 位的椭圆曲线。替网站申请证书的 Certbot 更早，2026 年 12 月 8 日的 5.11.0 版就依 NSA 的公告把默认从 P-256 改成 P-384。

NIST 允许 Ed25519 在停用之后继续当双重签名的其中一个，只要另一个是认可的算法。`ssh-mldsa44-ed25519` 这种 SSH 密钥同时使用 Ed25519 与后量子的 ML-DSA 两种签名，而 ML-DSA 在时间表里没有停用日期。照这项规定，已经照[前一篇导读](https://anoni.net/news/zh-cn/2026/12/pqc-user-keys/)换成这种密钥的人，不必因为新时间表再换一次。GitLab.com 也已支持这种密钥，用户的电脑需要 OpenSSH 10.6 以上。

用 Certbot 的网站更新到 5.11.0 以上之后，多数用户的证书会在续期时自动改用 P-384，设置成续期时沿用旧密钥（`--reuse-key`）的要自行更换。

通行密钥（passkey）也有许多实现使用 P-256。推动通行密钥的 FIDO 联盟在新时间表公布之前的 12 月 14 日写到，依当时公开的信息没有看到通行密钥遭到破解，建议继续使用。

## 导读观点 {#perspective}

NIST 定了明确的期限，理由却只写到量子计算机与 AI 实验室的发现两项，没有说明这些发现如何影响判断。到 2027 年 1 月 1 日，官方与 Anthropic、OpenAI 都还没有公开弱点的内容。从官方的文件可以知道哪些算法要先换，但无法知道它们各自是否被削弱、程度多大，以及攻击需要量子计算机还是普通计算机就能执行。

Anthropic 与 OpenAI 在联合声明里写，两家公司不公开方法，要公开什么、何时公开都跟美国政府密切商量。我们认为攻击的方法可以延后公开，因为密钥与证书要由各个系统的管理者分别更换，太早公开会让还没换完的系统先承受风险。影响的程度写得太细，也可能替攻击者提供线索，所以我们只期待概略的说明。

我们认为，要求机构在期限内更换、又鼓励民间跟进，就应该说明判断的依据。不公开方法，仍然可以先说明 P-256 与 Ed25519 是否直接受这些发现影响、影响大致有多大，以及何时会公开更多。12 月 30 日的声明里列了最脆弱的几类，但没有写依什么判断。

NIST 这份时间表对中国大陆与香港没有直接约束力，中国大陆为应对量子计算威胁，在新算法上另有自己的进程。据 IT之家报道，商用密码标准研究院在 2025 年 2 月公告将面向全球征集新一代公钥密码、密码杂凑与分组密码算法，计划评估选出优胜算法后再制定标准。香港金融管理局 2026 年 7 月公布首次的银行业量子准备度指数，初始分数是 10 分制的 2.3 分，目标是 2030 年达到整体准备度 10 分。我们认为，NIST 说明依据，也有助于其他地方判断自己的进程是否需要调整。

我们担心缺少说明的代价会落在要更换的人身上，因为 P-384 从 2029 年起也会被列为可能有风险，现在换成它的人之后还要再换成后量子算法。官方建议现在就换，必要时先用仍认可的算法过渡。不受时间表约束的人不知道风险多高，难以判断是否值得为此换两次。我们希望 NIST 下一次调整日期时能一起写出依据，开源项目与一般用户才能自行判断。
