---
title: Photoshop 2027 的 AI 标记与纽约时报给承接任务的摄影师的限制
description: 纽约时报要求替它承接任务的摄影师暂时不要使用 Photoshop 2027，纽时的理由是 AI 功能可能让照片的元数据出现 AI 生成的标记。依 Adobe 的说明，使用符合条件的生成式 AI 工具时，软件会依法规自动写入不能关闭的 C2PA 标记。
date: 2026-12-04T00:00:00+08:00
slug: nyt-photoshop-ai-update
categories: [press]
regions: [US]
sources:
  - title: The New York Times warns photographers not to update Photoshop over AI features
    url: https://www.theverge.com/ai-artificial-intelligence/1041227/the-new-york-times-warns-photographers-not-to-update-photoshop-over-ai-features
    publisher: The Verge
    date: 2026-11-24
  - title: Generative AI content labeling FAQ
    url: https://helpx.adobe.com/creative-cloud/apps/generative-ai/ai-content-labeling-faq.html
    publisher: Adobe
  - title: Adobe Photoshop on desktop release notes
    url: https://helpx.adobe.com/photoshop/desktop/whats-new/photoshop-on-desktop-release-notes.html
    publisher: Adobe
  - title: Content Credentials in Adobe Photoshop
    url: https://helpx.adobe.com/photoshop/using/content-credentials.html
    publisher: Adobe
  - title: C2PA AI Metadata Persisting Despite Content Credentials Being Disabled
    url: https://community.adobe.com/questions-680/c2pa-ai-metadata-persisting-despite-content-credentials-being-disabled-1652317
    publisher: Adobe Community
  - title: Install older versions of Creative Cloud apps
    url: https://helpx.adobe.com/download-install/using/install-previous-version.html
    publisher: Adobe
  - title: contentauth/c2pa-rs
    url: https://github.com/contentauth/c2pa-rs
    publisher: GitHub
  - title: 关于印发《人工智能生成合成内容标识办法》的通知
    url: https://www.gov.cn/zhengce/zhengceku/202503/content_7014286.htm
    publisher: 中国政府网
    date: 2025-03-07
related:
  - title: 查证文件里的元数据与 C2PA 标记
    url: https://anoni.net/gears/zh-cn/verify/
authors:
  - anoni-net
---

修图软件用到 AI 功能时，照片文件可能被写入 AI 生成的标记，新闻机构因此开始限制摄影师使用的版本。纽约时报（纽时）以电子邮件要求替它承接任务的摄影师在执行纽时的任务时，避免使用 Photoshop 2027 与之后的更新，纽时的发言人也向 The Verge 确认了这项要求。邮件里写，这一版的功能用到 AI 的方式用户不一定察觉，可能让照片的元数据（文件里记录拍摄与编辑信息的字段）出现 AI 生成的标记。要求只约束替纽时承接任务的摄影师，其他 Photoshop 用户用到 Adobe 所说符合条件的生成式工具时，文件同样会被写入 AI 标记。

报道里没有写明是哪些功能，到 The Verge 11 月 24 日报道时，Adobe 也还没有回复询问。Photoshop 2027 是 Adobe 在 2026 年 11 月推出的 28.0 版，前一个年度版本 Photoshop 2026 是 27 开头的版本。28.0 加入了多项生成式功能，例如用提示词编辑图像、生成式的重新构图与放大，原本的移除工具也升级成会一并检测并移除阴影与倒影。

纽时对照片的原则是不修饰、也不以数字方式篡改，可能为了忠实还原图像做最小幅度的色彩调整，这段说明出自 The Verge 引述的纽时 2025 年说明。The Verge 的解读是纽时的要求是为了避免 AI 标记在不经意间出现在它的照片上，因为用一个 AI 标记描述后期制作的经过很粗略。在 The Verge 的看法里，对纽时这类编辑维持在最少的新闻机构，这样的标记可能让读者失去信任。

:::figure Photoshop 生成式工具的自动 AI 标记
照片用过符合条件的生成式工具后，文件会自动写入 AI 标记，Adobe 的说明写明不能关闭。平台可以读取这个标记。内容凭证是另一项设置，关掉也不影响标记。
- `auto` 自动写入
- `same` 标记仍在
- `photo` 照片
- `tool` 生成式工具
- `tagged` 带 AI 标记
- `platform` 平台可读取
- `setting` 关闭内容凭证
:::

## 导读观点 {#perspective}

Adobe 写进文件的 C2PA 标记出自一项记录内容来源与编辑历程的开放标准，标记嵌在文件里，不改变画面。C2PA 的用意是让收到文件的人可以查到内容从哪里来、经过哪些编辑，社交平台这类第三方网站也可以读取这些数据，自行决定要不要显示标示。Adobe 的标示说明写明自动标记源自加州的《AI 透明法》（California AI Transparency Act）与欧盟的《人工智能法》（AI Act），两部法律要求生成式 AI 工具的提供者替相关内容附上机器可读的元数据。在 Adobe 的软件里用到符合条件的生成式 AI 工具时，标记会在后台自动写进文件，依 Adobe 的说明不能关闭。

标记里可能有使用的软件与模型、使用的时间，以及内容是整张生成还是经过修改。用户能自行开关的是另一层，也就是 Photoshop 选用的内容凭证（Content Credentials），要在设置里开启才会记录编辑过程。Adobe 社区的版主回复过一则 Adobe 另一套修图软件 Lightroom 的反馈，用过生成式移除（Generative Remove）的照片在导出时即使关掉内容凭证，仍然带着 AI 标记。版主表示这是设计上的行为。

自动标记只适用于生成式 AI 工具，传统的 AI 功能不包含在内。The Verge 的报道里写，Adobe 软件里哪些工具用了 AI 并不总是清楚，连自动选择这类较旧的功能也可能被归进 AI。照这个描述，摄影师在修图当下不容易判断哪一个动作会留下标记。纽时要求避开的也是整个版本，没有只列出几项功能。

Adobe 的标示说明写的是使用生成式工具时才附上标记。所以修图时不用生成式工具是减少标记的做法，降回旧版不保证没有标记。只是照 The Verge 的描述，连较旧的功能也可能被归进 AI，哪些工具不会留下标记仍不容易确定。Lightroom 的社区版主建议修小瑕疵时改用非生成式的修复工具（Heal），这项建议是否适用 Photoshop 2027，来源里没有写。

替纽时承接任务的摄影师留在 Photoshop 2026 就符合这次的要求。Adobe 的 Creative Cloud 桌面应用安装新版时默认会移除旧版，要让 2026 版跟新版并存，在自动更新的高级设置里取消勾选 Remove older versions。已经更新的人可以从 app 图标的更多选项（More actions）安装旧版。Adobe 从 8 月起就陆续在旗下软件加入 C2PA 元数据，2026 版里的生成式工具同样可能写入标记。

中国也把 AI 标记写进了法规，与 Adobe 说明里提到的加州、欧盟法规同属一类做法。国家网信办、工信部、公安部与广电总局的《人工智能生成合成内容标识办法》自 2025 年 9 月 1 日起施行，要求生成合成服务的提供者在文件元数据里添加隐式标识。标识的内容包含生成合成内容的属性信息、服务提供者的名称或编码与内容编号。提供网络信息内容传播服务的平台要核验文件元数据里有没有隐式标识，并在发布的内容周边提示，办法也禁止恶意删除、篡改、伪造或隐匿这些标识。

交出文件之前，可以用社区的[文件验证工具](https://anoni.net/gears/zh-cn/verify/){target="_blank"}检查文件有没有 C2PA 标记。这个工具在浏览器里执行。文件带有标记时，工具以 C2PA 官方的开源函数库 c2pa-rs 验证签名，并检查内容在签署之后是否被改过。
