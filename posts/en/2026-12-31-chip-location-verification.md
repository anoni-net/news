---
title: Location reporting and remote shutdown for exported US AI chips
short_title: US AI chip location and shutdown rules
description: AI chips designed for data centres and exported outside the United States may all eventually need a way to be checked for smuggling. Graphics cards in personal computers are not affected under the text of the bill. The US commerce secretary also wants controlled chips to stop working as soon as they enter China. The US president says he will not sign the bill Congress passed but will let it become law automatically. As of 29 December the Commerce Department had not published its rules.
date: 2026-12-31T00:00:00+08:00
slug: chip-location-verification
categories:
  - surveillance
regions:
  - US
sources:
  - title: S. 6088 Enrolled Bill (ENR)
    url: https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm
    publisher: U.S. Government Publishing Office
  - title: Senate and House pass bill to curb AI chip exports amid China concerns
    url: https://engadget.com/2352041/senate-unanimously-passes-bill-to-curb-ai-chip-exports-amid-china-concerns/
    publisher: Engadget
    date: 2026-12-21
  - title: "Trump says he won't sign AI chip export bill unanimously passed by Congress"
    url: https://www.nbcnews.com/politics/white-house/trump-wont-sign-ai-chip-export-bill-unanimously-passed-cong-rcna616142
    publisher: NBC News
    date: 2026-12-27
  - title: Three Charged with Conspiring to Unlawfully Divert Cutting Edge U.S. Artificial Intelligence Technology to China
    url: https://www.justice.gov/opa/pr/three-charged-conspiring-unlawfully-divert-cutting-edge-us-artificial-intelligence
    publisher: U.S. Department of Justice
    date: 2026-03-19
  - title: Taiwan vows to fight illegal chip transshipments
    url: https://www.taipeitimes.com/News/front/archives/2026/12/20/2003869774
    publisher: Taipei Times
    date: 2026-12-20
  - title: Additions and Revisions to the Entity List
    url: https://www.federalregister.gov/documents/2026/12/22/2026-26009/additions-and-revisions-to-the-entity-list
    publisher: Federal Register
    date: 2026-12-22
  - title: Tracking AI Chips
    url: https://cset.georgetown.edu/publication/tracking-ai-chips/
    publisher: CSET
    date: 2026-09-29
  - title: Lutnick says he will require tech to ‘brick’ chips and GPUs smuggled into China
    url: https://techcrunch.com/2026/12/17/lutnick-says-he-will-require-tech-to-brick-chips-and-gpus-smuggled-into-China
    publisher: TechCrunch
    date: 2026-12-17
  - title: Senators drill in on Lutnick over Nvidia chip smuggling
    url: https://rollcall.com/2026/12/17/senators-drill-in-on-lutnick-over-nvidia-chip-smuggling
    publisher: Roll Call
    date: 2026-12-17
  - title: NVIDIA Announces Expanded National Security and Export Controls Compliance Programs
    url: https://nvidianews.nvidia.com/news/nvidia-announces-expanded-national-security-and-export-controls-compliance-programs
    publisher: NVIDIA
    date: 2026-11-30
  - title: No Backdoors. No Kill Switches. No Spyware.
    url: https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/
    publisher: NVIDIA
    date: 2025-08-05
  - title: US Congress Holds Back as Commerce Pushes Chip Kill Switches
    url: https://www.govinfosecurity.com/us-congress-holds-back-as-commerce-pushes-chip-kill-switches-a-33782
    publisher: GovInfoSecurity
    date: 2026-12-21
  - title: Addressing Remote Access to Advanced Semiconductors
    url: https://www.federalregister.gov/documents/2026/11/19/2026-23529/addressing-remote-access-to-advanced-semiconductors
    publisher: Federal Register
    date: 2026-11-19
  - title: Singapore 'engaging' with local firms over US chip restrictions
    url: https://koreatimes.co.kr/world/20261127/singapore-engaging-with-local-firms-over-us-chip-restrictions
    publisher: The Korea Times
    date: 2026-11-27
  - title: 国家网信办就H20算力芯片漏洞后门安全风险约谈英伟达公司
    url: https://www.thepaper.cn/newsDetail_forward_31271551
    publisher: 澎湃新闻
    date: 2025-07-31
authors:
  - anoni-net
---

The US Congress passed a bill on 21 December requiring that AI chips designed for data centres and exported to places outside the United States come with a way to check whether they have been smuggled to China or other restricted destinations. The US president said on 27 December that he would not sign the bill but would let it become law. NBC reports that this will happen automatically if it has been neither signed nor vetoed by 1 January.

Once it is law, the Commerce Department will have one year to put the requirement into effect, and chips of this kind exported to Taiwan will be covered. Graphics cards in ordinary personal computers are not affected under the text of the bill.

In a smuggling case brought in March, US prosecutors allege that at least about $510 million worth of servers were illegally diverted to China in the spring of 2025. No one has been convicted in the case. In December the United States also added 10 companies and two people in Taiwan to the Entity List, which it uses for export controls. The US government determined that most of them were involved in diverting advanced chips.

The ways of checking listed in the bill include sending people to take inventory on site and having the chips report their location. For location reporting, a chip exchanges signals with servers whose locations are known, and the round-trip time is used to estimate the distance. The Center for Security and Emerging Technology (CSET), a research centre at Georgetown University in the United States, assesses that with such servers in the major data centre hubs, the method could likely tell which country the vast majority of chips are in. Even in the best case, though, the accuracy would very likely be no better than about 32 kilometres (20 miles).

This method can only provide leads after a chip has been moved, and how useful they are depends on how many staff the Commerce Department has to pursue them, which is also CSET's assessment. The bill separately authorises the department to keep a record of where these exported chips are and who their current end users are.

Nvidia announced on 30 November that cloud providers outside the United States that rent out AI computing power will be required to use Fleet Intelligence to verify the identity and location of their chips in Commerce Department audits. When this management tool was introduced in 2025, providers could decide for themselves whether to use it.

The US commerce secretary told a Senate hearing on 17 December that the department was working on two rules. One would require chip companies to add location verification software, and the other would make controlled chips stop working as soon as they enter China. In the secretary's description, the shutdown software would work like GPS to determine whether a chip has entered China. The secretary's reasoning was that smuggling is happening, that the department does not have the resources to catch all of it, and that chip companies should take on more of the responsibility.

Neither rule had been published as of 29 December. The bill Congress passed does not require a remote shutdown function, and does not prohibit one either.

:::figure Different effects of location reporting and remote shutdown on chips
Both approaches start by working out where a chip is. Location reporting provides leads after a chip has been moved, while remote shutdown would make a controlled chip stop working as soon as it enters China. The shutdown rule had not been published as of 29 December 2026.
- `chip` Data centre chip
- `locate` Location check
- `report` Location reporting
- `lead` After-the-fact leads
- `disable` Remote shutdown
- `pending` No rule yet
- `stop` Stops working
:::

## Perspective {#perspective}

The strongest argument for remote shutdown is that a smuggled chip would be useless once it reached China, whereas location reporting can only provide leads after the fact. We, a community based in Taiwan, also think there are legitimate reasons to go after smuggling, but the two approaches need to be considered separately, because the consequences of an error are different. If location reporting gets it wrong, investigators can still check on site while the machines keep running. If a shutdown is triggered by mistake, the machines stop first, and a law-abiding data centre may have to wait until the cause is found before it can resume work.

Shutdown software also has to determine where a chip is first, and a wrong answer could stop the machines of a law-abiding operator. In its assessment of location reporting, CSET notes that the limits on accuracy may be a particular problem in border regions near China. CSET also considers that well-resourced adversaries could make a smuggled chip appear to be still in a permitted location. Smugglers able to fake a location might avoid the shutdown, while law-abiding operators have no way to avoid a false positive.

A shutdown function could also be controlled by someone without authorisation. A think tank researcher raised this risk in GovInfoSecurity's report and argued that any shutdown mechanism needs independent security testing. In August 2025 Nvidia also opposed building remote shutdown into chip hardware, on the grounds that it would benefit hackers and hostile actors. Nvidia itself sells the controlled chips, and a shutdown requirement could affect its business.

US concern about diversion has already brought new controls that reach several Asian countries. Under an interim final rule that took effect on 19 November, exporting certain advanced chips to Indonesia, Malaysia, Singapore or Thailand, as well as to Brazil, requires a US licence, with an exemption for companies whose headquarters or ultimate parent company is in the United States if reporting requirements are met. Singapore's deputy prime minister said on 27 November that the government was contacting businesses to see how the tighter controls affect them. China's regulator has raised a different concern, about the chips themselves: on 31 July 2025 the Cyberspace Administration of China summoned Nvidia to explain alleged vulnerability and backdoor security risks in the H20 chips it sold in China, and to submit supporting material.

We oppose making remote shutdown a mandatory requirement for exported chips, because law-abiding data centres that buy the chips would also have to bear the risk of false positives and of the function being abused. Nvidia has announced that Fleet Intelligence, previously optional, will be required for some providers. Once a shutdown function is added to chips, who it applies to and under what conditions could also change after the chips are sold.
