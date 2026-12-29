---
title: 一批中国护照签发证书的弱 RSA 密钥
description: 一名研究者发现，中国用来签发护照的证书里有数十张的 RSA 密钥很弱，可以轻易算出私钥。这些密钥属于签发机关，护照芯片里的数字签名依赖它们，一把密钥可能关系到很多本护照。依研究者 2026 年 12 月 28 日的文章，国际民航组织（ICAO）回复受影响的证书已列入吊销列表，也请他考虑不要公开。2013 年发表的一篇论文也写到，台湾的自然人凭证 IC 卡出现过共用质数的弱点。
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
  - title: ICAO PKD - frequently asked questions
    url: https://www.icao.int/icao-pkd/frequently-asked-questions
    publisher: ICAO
authors:
  - anoni-net
---

一名研究者 2026 年 12 月 28 日在博客公开，中国用来签发护照的证书里有数十张的 RSA 密钥很弱，可以轻易算出私钥。这些密钥属于签发机关，护照芯片里的数字签名依赖它们，一把密钥可能关系到很多本护照。哪些护照受影响、总共有多少本，研究者的文章没有写。

芯片护照存有持有人的数据，以及签发机关用私钥加上的数字签名。查验的系统先确认公钥属于签发国，再用它核对签名，借此确认数据出自签发机关、没有被改过。公钥可以公开，国际民航组织（ICAO）就在网页上发布护照签发证书的清单。

这套做法的前提之一是外人无法从公钥算出私钥。私钥一旦被别人算出来，只凭签名就不能再证明数据出自签发机关。研究者找到两种让这个前提失效的弱点，都跟 RSA 使用的质数有关。

RSA 的公钥包含一个由两个大质数相乘得到的数，安全依赖外人很难把它分解回原本的两个质数。有 20 张证书的两个质数太接近，用费马分解法很快就能分解。另外 38 张跟别的密钥共用了同一个质数，求两个数的最大公约数就能找出来。

:::figure 两把 RSA 密钥共用质数的后果
每把 RSA 公钥都由两个质数相乘而来。两把密钥用到同一个质数时，求两个数的最大公约数就能找出它，两把的私钥也都能算出来。
- `a` 公钥甲
- `b` 公钥乙
- `left` 质数
- `right` 质数
- `shared` 共用的质数
- `broken` 私钥都会被算出
:::

研究者在 2026 年 10 月 24 日与 26 日通报 ICAO 与中国的网络安全应急机构 CNCERT。依他的转述，ICAO 在 12 月 18 日回复，受影响的证书已经列入吊销列表（签发国公布的名单，上面的证书不应该再信任）。ICAO 也请他考虑不要公开这件事，他拒绝了。这段经过只有研究者单方的说法，他没有交代 ICAO 的理由，我们到 2026 年 12 月 29 日也没有查到 ICAO 与 CNCERT 的公开说明。

吊销列表要由查验的系统核对才有作用，核对之后，签名依赖这些证书的护照就不会通过电子查验。护照本身不会因此失效，依 ICAO 的护照规范，查验的一方可以改用非电子的防伪机制判断真伪。

## 导读观点 {#perspective}

主张先不公开的一方，最主要的理由是先留时间处理。没有证据显示弱点已经公开或遭到利用时，网络安全事件应急组织 FIRST 在指引里建议给厂商一段合理的保密期。从吊销列表的作用推想，如果各地的查验系统还没核对新的列表，这时公开可能增加风险。

即使如此，我们仍然支持公开这类弱点，理由之一是从第一次通报到公开已经隔了约 65 天。依研究者的转述，ICAO 也已经回复证书列入吊销列表。美国的漏洞协调机构 CERT/CC 通常在通报 45 天后公开，不论厂商有没有修补，遇到要改动标准这类困难的情况才会延后。

列入列表不等于各地都已经核对，公开确实仍有风险。但查验的单位也要知道有这件事，才会去确认自己使用的列表是否为最新。如果弱点只有研究者与收到通报的机关知道，外界也无法追问密钥为什么会弱，或同一套设备生成的其他密钥是否一起检查。

同一套设备生成的其他密钥也要检查，台湾自然人凭证（在网络上证明身份与签名的 IC 卡，跟国民身份证不同）就是一例。研究团队分析了两百多万把公钥，分解出 184 把密钥，结果写在 2013 年发表的论文里。其中 103 把共用质数，另外 81 把没有共用质数，要先分析前一批质数的规律才能破解。

论文的作者批评，主管机关起初只吊销共用质数的证书，也只替这些持卡人换卡。他们认为出现重复的质数，代表生成随机数的系统已经故障，应该吊销同一代硬件生成的全部密钥。研究团队在 2013 年 6 月交出扩充的清单，主管机关确认之后才开始联系全台的户政事务所，追查并更换同一批次的卡片。

中国的护照签发分内地、香港、澳门三处，各有自己的证书与吊销列表。研究者的文章只写中国，没有区分是哪一处。

检查密钥的工具是公开的，研究者自行开发的 badkeys 就是一套开源工具，用途是检查公钥是否有已知的弱点。依他的说明，两个质数太接近的密钥都能测出。共用质数则要工具已经收录那个质数才能测出，或像台湾的研究那样，把大量公钥放在一起比对。只靠审计也可能漏掉，[证书机构 eMudhra 的弱私钥](https://anoni.net/news/zh-cn/2026/10/emudhra-weak-ca-keys/)就经过两次独立审计都没有被发现，最后由外部研究者通报。

我们认为发证机关应该在证书启用之前先做这类检查，也要把生成过的密钥放在一起，比对是否共用质数。这名研究者不知道中国的密钥出自哪一套软件或产品，发证机关则知道自己用了什么设备，发现弱密钥时比较容易追查同一批证书。护照的持有人无法选择签发端用哪一把密钥，也无法自行更换，所以这项责任应该由发证机关承担。
