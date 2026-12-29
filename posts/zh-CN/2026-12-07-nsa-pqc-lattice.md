---
title: AI 找到的格密码攻击与 NSA 加速后量子转换的要求
description: Anthropic 公开 AI 模型找到的格密码攻击，NSA 要求国家安全系统加速转换到后量子密码，各种加密都不安全的传言跟着出现。Anthropic 与 OpenAI 的联合声明写明 NSA 提到的发现是两家公司的研究人员另外找到的，与论文无关。到 12 月 5 日，公开资料里没有任何在用的加密被实际破解的记录，普通用户可以先保持浏览器、Signal 与 Tor Browser 更新。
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
  - title: 为应对量子计算威胁，我国征集新一代商用密码算法
    url: https://www.ithome.com/0/829/621.htm
    publisher: IT之家
    date: 2025-02-09
  - title: HKMA launches quantum preparedness whitepaper and index to support banking sector’s readiness for quantum era
    url: https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/
    publisher: 香港金融管理局
    date: 2026-07-27
  - title: HKMA and HKUST launch PQC Toolkit to support banks’ quantum preparedness
    url: https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/11/20261102-6/
    publisher: 香港金融管理局
    date: 2026-11-02
  - title: Singapore's monetary authority advises banks to get busy protecting against quantum decryption
    url: https://www.theregister.com/2024/02/21/mas_warns_quantum_computing/
    publisher: The Register
    date: 2024-02-21
related:
  - title: 端对端加密的保护范围
    url: https://anoni.net/docs/zh-cn/basics/e2ee/
  - title: age 文件加密
    url: https://anoni.net/docs/zh-cn/utils/age/
authors:
  - anoni-net
---

11 月 30 日 Anthropic 公开四篇格密码（lattice cryptography）的数学论文，两天后美国国家安全局（NSA）要求国家安全系统加速转换到后量子密码。CNBC 在报道里把两件事写在一起，用“crack”（破解）形容模型找到的方法，各种加密都不安全的传言跟着出现。根据 12 月 5 日 Anthropic 与 OpenAI 的联合声明，NSA 提到的发现是两家的研究人员另外找到的弱点，与这几篇论文无关。到 12 月 5 日，公开资料里仍没有任何在用的加密被实际破解的记录。

普通用户要留意今天的加密连接被录下、日后才被解密的风险。手边的 Signal 与浏览器多半已经用上对应的保护。

后量子密码是设计来抵抗未来量子计算机的加密，格密码是其中主要的一类，美国国家标准与技术研究院（NIST）的后量子标准 ML-KEM 与 ML-DSA 都以它为基础。依 Anthropic 公开的说明，四篇论文的结果由内部一个研究用的 Claude 模型找到。

Anthropic 事先把结果交给审查密码学事件的团体 CIRG（Cryptography Incident Review Group）的几位成员。在 CIRG 的评估里，Anthropic 最主要的结果是一个攻击部分格问题的量子算法，执行它需要大规模的量子计算机。套用到两项标准时，它需要的计算量远多于既有的最佳攻击，而既有的攻击本来就远远无法实际执行。CIRG 也预期新攻击会再被改进。

Cloudflare 在 12 月 1 日的文章里估算，新算法需要至少数十亿个经过纠错、能稳定运算的逻辑量子比特，而当时的量子计算机只有约数千个量子比特。Cloudflare 的结论是 Anthropic 的研究纯属理论，不影响已经部署的加密系统。

NSA 在 12 月 2 日要求国家安全系统的拥有者、运营者与供应商立即加速转换，Bitsight 整理了这份要求的内容。同一天 NSA 也发布新闻稿，并与另外两个联邦机关发表联合声明。根据 Tailscale 与 Cloudflare 的引述，AI 实验室私下披露了会影响部分现行加密的发现，官方目前的评估是不构成立即而广泛的威胁。

Anthropic 与 OpenAI 的联合声明里写，两家的研究人员测试未发布的模型时，各自发现部分保护互联网的密码学有弱点。弱点在底层数学里一直存在，不影响 NIST 的后量子标准，对公众也不是立即的威胁。两家不公开方法与发现的确切时间，并把自己系统的转换从数年后提前到 2027 年上半年，关键系统更早完成。

:::figure 混合密钥交换的双重保护
新版浏览器连到支持混合密钥交换的网站时，同时用 X25519 与后量子的 ML-KEM 生成密钥。今天的连接即使被录下，也要两种都被破解才会解开。
- `you` 你的浏览器
- `hybrid` 更新后的混合保护
- `classical` X25519
- `pq` ML-KEM
- `site` 网站
- `recorded` 被他人录下
- `both` 两种都破解才解开
:::

## 导读观点 {#perspective}

一位密码学家与信息安全公司 Bitsight 都从 NSA 要求盘点的算法清单推测受影响的范围。清单要检查的椭圆曲线不含 P-384、P-521，另外加上 EdDSA，浏览器与 SSH 常用的 P-256、X25519 都落在这个范围。密码学家在一篇注明匆忙写成的文章里推论，X25519 等 256 位的椭圆曲线很可能已被破解，或比原本认为的弱得多。

他的依据是 NSA 在过渡期仍允许 P-384 与 RSA，被要求离开的只有 256 位的曲线。发现又是由 AI 公司披露，他因此判断这是经典计算机（普通的计算机，相对于量子计算机）的攻击。Bitsight 对同一份清单的读法不同，认为那是盘点用的检查表，不代表清单上的算法已被破解。Anthropic 与 OpenAI 的联合声明也没有指名算法，密码学家与 Bitsight 的读法都还是推论。

普通用户这端能处理“现在收集、未来解密”（harvest now, decrypt later）的风险，也就是有人今天录下加密的连接，等找到方法再解开。浏览器采用的 X25519MLKEM768 是混合密钥交换，同时用经典的 X25519 与格密码的 ML-KEM 生成密钥。依 Bitsight 的说明，混合的做法只要其中一种算法仍然安全，连接就仍然安全。

密码学家担心 X25519 那一半，根据 Anthropic 与 OpenAI 的联合声明，另一半的 ML-KEM 不受这些发现影响。Signal 的 PQXDH 同样并用 X25519 与后量子算法。依 Bitsight 与 Signal 的说明，用上混合密钥交换的连接要两半都被破解，录下的内容才会被解开。

混合密钥交换保护连接内容不被读取。网站证书与签名等身份验证多半还没换成后量子算法，密码学家也建议身份验证提早转换。

2027 年 3 月 15 日后，网站没换证书，Chrome 用户会看到整页的警告。Chrome 在 12 月 3 日公告，届时不再信任使用 P-256 密钥的证书颁发机构。

Chrome 与 Edge 从 131 版、桌面版 Firefox 从 132 版、Safari 从 26 版、Tor Browser 从 15.0 版起，都默认使用 X25519MLKEM768。浏览器要连到也支持的网站才会用上。新版的 Signal 支持新协议，保持 Signal 更新就会用上。

Tor 网络本身的中继节点（relay，转发 Tor 流量的服务器）在 TLS 连接上也支持同一种混合密钥交换，依 Tor 开发者在论坛的说明，2026 年 6 月约有四成五支持。Tor Browser 连进 Tor 网络的这一段也已支持，连到的入口中继节点支持时才会用上。论坛文章把它描述为 Tor 协议最外层的加密，依这个描述推论，负责匿名的各层加密当时仍用传统的密钥交换。

中国大陆的商用密码标准研究院在 2025 年 2 月 5 日发布公告，IT之家报道了公告的内容。为应对量子计算的威胁，研究院当时宣布将面向全球陆续征集新一代公钥密码算法、密码杂凑算法与分组密码算法，再评估遴选优胜算法并开展标准化工作。

香港金融管理局（金管局）在 2026 年 7 月 27 日公布银行业的量子准备度指数，首次评分是满分 10 分里的 2.3 分，受访的银行约有一半还没有正式的后量子规划。金管局的目标是 2030 年让整体准备度达到 10 分，11 月 2 日又与香港科技大学推出协助银行规划转换的工具包。

新加坡金融管理局（MAS）在 2024 年 2 月通告金融机构，依 The Register 的报道，内容包括盘点使用中的加密方案、保持日后采用后量子密码的弹性。这些要求针对金融机构，个人用户的做法不变。

前面提到的密码学家给普通读者的建议是确保手边的东西都能更新。普通用户保持浏览器、操作系统、Signal 与 Tor Browser 更新，之后的连接就会用上这些保护。不必因为这波新闻换掉手边的工具。

用 age（开源的文件加密工具）保存长期文件的人，可以更新到 1.4.0 版，`age-keygen` 默认会生成后量子的接收者密钥。旧文件用新密钥重新加密才有同样的保护。
