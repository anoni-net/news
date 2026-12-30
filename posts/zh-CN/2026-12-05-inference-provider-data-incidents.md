---
title: OpenRouter 背后推理供应商的数据处理事件
description: 网络安全公司 Dragos 用含有假凭证的测试提示词追踪 AI 推理供应商，据它的说法，至少三家遭入侵。OpenRouter 收到报告后下架三家供应商。通过聚合平台调用模型的人，提示词会经过背后好几层供应商。
date: 2026-12-05T00:00:00+08:00
slug: inference-provider-data-incidents
categories: [tracking]
sources:
  - title: Data Processing Incidents on Inference Providers
    url: https://openrouter.ai/blog/announcements/data-processing-incidents-on-inference-providers/
    publisher: OpenRouter
    date: 2026-11-22
  - title: "Three breaches, endless leaks: Your AI supply chain needs canaries"
    url: https://www.dragos.com/blog/ai-supply-chain-security-canary-tokens
    publisher: Dragos
    date: 2026-11-19
  - title: Update on URL Access in Forwarded API Requests
    url: https://www.minimax.io/blog/update-on-url-access-in-forwarded-api-requests-20261124
    publisher: MiniMax
    date: 2026-11-24
  - title: "Security notice: MiniMax's official API and how we protect your data"
    url: https://www.atlascloud.ai/blog/ai-updates/security-and-privacy-commitment
    publisher: Atlas Cloud
    date: 2026-11-24
  - title: Provider Logging
    url: https://openrouter.ai/docs/guides/privacy/logging
    publisher: OpenRouter
  - title: Provider Routing
    url: https://openrouter.ai/docs/guides/routing/provider-selection
    publisher: OpenRouter
  - title: ollama/ollama
    url: https://github.com/ollama/ollama
    publisher: GitHub
  - title: ggml-org/llama.cpp
    url: https://github.com/ggml-org/llama.cpp
    publisher: GitHub
  - title: 生成式人工智能服务管理暂行办法
    url: https://www.cac.gov.cn/2023-07/13/c_1690898327029107.htm
    publisher: 中国网信网
    date: 2023-07-13
related:
  - title: 用 AI 工作时怎么避免数据外泄
    url: https://anoni.net/docs/zh-cn/tools/ai-privacy/
authors:
  - anoni-net
---

OpenRouter 这类聚合平台用一个 API 把请求转给背后许多家推理供应商，也就是实际运行模型的服务商。通过它调用 AI 模型时，提示词会不会被记录、被谁读到，要看背后那几家如何处理。OpenRouter 在 11 月 22 日发布公告，称信息安全研究者报告部分推理供应商的数据遭到入侵，或有迹象显示没有遵守自己公布的数据政策。

OpenRouter 因此下架三家供应商，并取消 125 个端点（供应商提供某个模型的服务入口）的零留存（ZDR，处理完请求之后不例行保存提示词与响应）资格。到 12 月 1 日，OpenRouter 没有公布下架的是哪三家，公告写明这些发现没有显示 OpenRouter 本身遭入侵。公告也写已通知可能受影响的客户，并正在改用研究者的方法持续检测，被取消资格的端点要通过验证才能恢复。

报告问题的是网络安全公司 Dragos 的研究者。他们在几个月内对广泛使用的 AI 服务发送约两百万条提示词，每一条都放了独一无二的网址与一组金丝雀凭证（canary token）。金丝雀凭证是绑在空账号上的假 AWS 密钥，只要有人使用它登录，研究者就能反推是哪一条提示词被读过。

据 Dragos 的文章，至少三家 AI 供应商有数据外流的迹象，三家都在研究者通知之后才知道自己被入侵。Dragos 没有写出是哪几家。其中一起，研究者在几个短时段发给这一家的请求全部被取走，有些密钥在几个小时内就有人测试。另外两起之中，部分被取走的请求标记了 ZDR。

另一类情况不涉及入侵，发生在由出价最低的卖家接下请求的经销市场，卖家开启请求日志就能读取并留存客户的提示词。Dragos 的文章没有写出市场的名称，也没有说它属于 OpenRouter。研究者追到的卖家看起来是使用家庭网络的个人，会逐一尝试登录研究者搭建的测试服务器。

某家中国 AI 实验室的系统从研究者发给它的模型、超过半数的提示词里提取了网址，标记为不收集数据或 ZDR 的请求中约三分之二也是。Dragos 的文章把这件事列为供应商看起来没有遵守客户隐私设置的例子。

MiniMax 在 11 月 24 日发布公告回应 OpenRouter 的报告，说明它的安全监控系统从部分转发进来的请求中提取网址存进安全日志，并自动访问其中一部分。涉及的请求包括 OpenRouter 报告标为 ZDR 的请求。MiniMax 已在确认的转发路径上停用这套机制，并从安全日志删除记录的网址。MiniMax 在检查过的请求里，除了网址被访问之外，没有发现提示词或响应被披露给第三方。

:::figure 提示词经过的服务商与本地运行
通过聚合平台发送的提示词常经过好几层服务商。网络安全公司 Dragos 的文章写到每一层都能看到完整内容，也有供应商遭到入侵。在自己的电脑运行模型时，提示词不经过别人的服务器。
- `readable` 每一层都能读取
- `local` 在自己电脑运行
- `you` 你
- `aggregator` 聚合平台
- `reseller` 转售商
- `provider` 推理供应商
- `breach` 有供应商遭入侵
:::

## 导读观点 {#perspective}

ZDR 这类隐私设置只约束收到请求的那一家，但据 Dragos 的文章，通过聚合平台发出的请求常经过不止一层转发才到运行模型的服务器。文章也写每一层都能看到完整的提示词与响应。供应商被入侵时，据 Dragos 的观察，部分标记 ZDR 的请求同样被取走。MiniMax 的情况是供应商自己的安全系统在 ZDR 请求上仍提取网址，它的公告写只记录网址与 IP，除网址之外没有发现内容外流。

用 OpenRouter 的人通过 API 调用时，可以在请求里把 `provider.zdr` 设为 true，只走 ZDR 端点。也可以把 `provider.data_collection` 从默认的 `allow` 改成 `deny`，排除可能保存数据的供应商。账号设置里关闭训练只会避开用数据训练的供应商，没有排除会保存数据的供应商。Dragos 也建议自行挑选上游供应商，确认隐私设置真的改变了请求的去向，并避开经销市场。

照 Dragos 对第一层供应商的建议推论，不写代码的人可以把敏感内容直接交给实际提供服务的那一家，不经过转售或聚合。Dragos 的文章写这是暴露最小的做法，仍可能因数据共享协议或供应商被入侵而外流。即使是大型的美国供应商，Dragos 的测试也记录到有的在请求之后再次提取网址。

另外，密码、API 密钥与私人网址不放进云端的提示词，可以降低外流时的损失。开发者可以照 Dragos 的建议，在自己发出的内容里放金丝雀凭证，一被使用就当成事件处理。转售 MiniMax 模型的 Atlas Cloud 建议，在它的平台用过 MiniMax M3、M2.7 或 M3.1 Flash 的人，把发给这些模型的机密信息当成已经泄露。Atlas Cloud 请他们检查提示词与输出里的密钥、密码与私人网址，撤销外流的部分。

在中国大陆，向境内公众提供服务的生成式 AI 提供者适用《生成式人工智能服务管理暂行办法》。第十一条规定提供者“不得非法留存能够识别使用者身份的输入信息和使用记录，不得非法向他人提供使用者的输入信息和使用记录”。条文限制的是非法留存，没有要求保存用户输入。办法只适用于向境内公众提供服务的情形（第二条）。

只有在自己的电脑运行模型，提示词才不会经过别人的服务器，开源的 Ollama 与 llama.cpp 都能在本地运行开源模型。两者都采用 MIT 许可证，到 11 月底仍持续更新。Ollama 也提供云端模式，选了云端就不在本地处理。Dragos 为自建列的整机例子，最低是 NVIDIA DGX Spark 的 6,950 美元，文章也写对多数团队只有最敏感的工作才适合自建。
