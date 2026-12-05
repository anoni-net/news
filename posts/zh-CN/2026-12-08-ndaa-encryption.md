---
title: 美国国防授权法案协商中的 STOP CSAM Act 与端到端加密
description: 美国参议院版国防授权法案（NDAA）拟议的主席修正案收进 STOP CSAM Act，让儿童性剥削的受害人可以对网络服务提起民事诉讼，截至 2026 年 12 月 5 日两院协商的版本还没公布。诉讼在美国联邦法院提起，美国以外的用户会不会受影响，要看服务商是否因此调整端到端加密的设计。
date: 2026-12-08T00:05:00+08:00
slug: ndaa-encryption
categories: [encryption]
regions: [US]
sources:
  - title: TEXT OF AMENDMENTS
    url: https://www.govinfo.gov/link/crec/172/s/2940
    publisher: Congressional Record
    date: 2026-06-18
  - title: "S. 1829 (RS) - Strengthening Transparency and Obligations to Protect Children Suffering from Abuse and Mistreatment Act of 2025"
    url: https://www.govinfo.gov/app/details/BILLS-119s1829rs
    publisher: U.S. Government Publishing Office
    date: 2025-06-26
  - title: Congress Could Put Encrypted Messaging at Risk in Next Week’s Defense Vote
    url: https://www.eff.org/deeplinks/2026/12/congress-could-put-encrypted-messaging-risk-next-weeks-defense-vote
    publisher: EFF
    date: 2026-12-04
  - title: Online exploitation bill backers gear up for lame-duck push
    url: https://www.rollcall.com/2026/10/29/online-exploitation-bill-backers-gear-up-for-lame-duck-push
    publisher: Roll Call
    date: 2026-10-29
  - title: Senators still see NDAA as chance for online safety legislation
    url: https://rollcall.com/2026/11/17/senators-still-see-ndaa-as-chance-for-online-safety-legislation
    publisher: Roll Call
    date: 2026-11-17
  - title: 中华人民共和国反恐怖主义法
    url: http://www.npc.gov.cn/zgrdw/npc/xinwen/2018-06/12/content_2055871.htm
    publisher: 中国人大网
    date: 2018-06-12
related:
  - title: 端对端加密的保护范围
    url: https://anoni.net/docs/zh-cn/basics/e2ee/
authors:
  - anoni-net
---

参议院版国防授权法案（NDAA）拟议的主席修正案（主管委员会整合多项修正后一次提出的修正案）收进了 STOP CSAM Act。法案其中一部分让儿童性剥削的受害人可以对网络服务与 App 商店提起民事诉讼。支持团体期待诉讼让服务商改变做法，EFF 等公民自由与隐私倡议团体则担心服务商会为了降低被起诉的风险而削弱端到端加密。众议院通过的版本没有这部分，两院协商的最终版本截至 2026 年 12 月 5 日还没公布。

诉讼在美国联邦法院提起，被告是提供网络服务或 App 商店的服务商，条文没有限定服务商所在的国家。如果服务商在各地用同一套加密设计，因诉讼风险调整时，美国以外的用户也会受影响。

依提案人 6 月公开的修正案文本，受害人可以在两种情况下起诉服务商：一是故意、明知或轻率地促进或协助儿童性剥削犯罪，二是故意、明知或轻率地托管、存储儿童性侵害材料（CSAM）或提供给他人。轻率（reckless）在法律上通常指知道有重大风险却不理会，门槛低于明知。赔偿在实际损害与 30 万美元的法定赔偿之间择一，另可请求律师费，法院也可以加判惩罚性赔偿。起诉没有时效限制，最后通过的文字也可能跟这份文本不同。

条文针对加密另有规定，规定法院不能只凭下列任何一项就判定服务商要负责：使用端到端加密或设备加密、未持有解密所需的信息、没有采取会削弱加密的措施。不过在符合联邦证据规则的前提下，这些情形仍可以当成证据，用来证明动机、意图或反驳对方的主张。指控明知或轻率地托管材料的诉讼另列了三项抗辩：知情后在期限内移除、已善意努力但无法移除，以及不损及加密技术就无法移除。抗辩要由服务商在审判中以证据优势证明。

支持方的重点是让受害人可以直接向平台求偿，条文也写明美国平台对用户内容的免责规定（《通信规范法》第 230 条）不能用来限制这类诉讼。超过 100 个打击儿童剥削与人口贩运的组织 10 月底写信给两院领袖，要求把法案保留在国防授权法案里。一个反人口贩运非营利组织的政策主管受访时表示，科技企业不太愿意看到任何要求服务商正视自身业务问题（包括儿童性剥削）的做法往前推进。共和党籍提案人的发言人回应媒体时引用一则先前的帖子，写国会需要通过这项法案，让父母与受害人有能力追究大型科技公司的责任。

## 导读观点 {#perspective}

端到端加密的消息只在收发双方的设备上解开，服务商手上只有无法读取的密文。服务商因此无法在服务器上扫描内容，也无从得知里面有没有违法材料。依 EFF 的解读，争议在于这类服务是否会因此在“轻率”的标准下被告。

EFF 从上一版法案的轻率标准推论，法院可能判定服务商即使不知道材料存在也要为托管材料负责，加密通信 App 也包括在内。照这个解读，加密通信 App 可能因为自己无法读取的消息被告，服务商也可能为了扫描私人消息而削弱或放弃加密。ACLU 与 CDT 在 2025 年 6 月也曾跟 EFF 一起去信表达疑虑。提案的条文则明定，使用加密不能单独成为判定责任的理由。

依 EFF 的文章，技术上无法移除的抗辩保护不足，因为服务商要到被起诉之后才能提出。小型服务尤其可能在说明加密之前，就因诉讼费用与声誉损失而降低保护。支持团体在信中写道，打开法院的大门能让受害人通过判决取得正义，共谋的公司也终于会改变行为。

EFF 主张国会不该通过目前的版本，放进国防法案更会大幅限制辩论与修改。民主党籍的主要共同提案人则在 10 月与 11 月先后表示，欢迎任何让法案在跛脚会期（中期选举之后、新国会就任之前）通过的渠道，并以保护儿童为由鼓励国会在会期最后几天通过国防授权法案。

STOP CSAM Act 的民事求偿条款若通过，服务商的责任要由受害人在美国联邦法院起诉才成立。中国大陆的《反恐怖主义法》第十八条则在法律里直接要求电信业务经营者、互联网服务提供者，为公安机关、国家安全机关防范和调查恐怖活动“提供技术接口和解密等技术支持和协助”。《反恐怖主义法》第十八条直接写出解密，STOP CSAM Act 的条文则把使用加密排除在单独的责任依据之外。

读者这一端目前不必调整任何设置。依 EFF 12 月 4 日的文章，国会在 12 月 7 日起的那一周可能表决。届时可以留意协商版本有没有收进 STOP CSAM Act，加密的排除与抗辩的文字有没有改变。如果成为法律，再看提供端到端加密的服务有没有公告调整加密。

看待 STOP CSAM Act 时，受害人这一端可以问民事诉讼是否能让求偿更容易，以及平台是否会因此更快处理材料。加密这一端可以问无法读取内容的服务在什么情况下会被认定轻率，以及只能在审判时提出的抗辩对小型服务的负担有多大。
