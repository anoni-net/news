---
title: Peer support during Iran's internet shutdown and the limits of satellite internet
short_title: Peer support in Iran's internet shutdown
description: A survey by ASL19 and Gazzetta of Iran's June 2025 internet shutdown found that most respondents learned about circumvention tools from friends, family and online groups, and that about three quarters of those who knew of such tools had helped someone else. A commentary by two human rights researchers argues that satellite internet can be restricted by governments and operators just the same, and can only serve as a supplement.
meta_description: In Iran's 2025 shutdown, most people learned about circumvention tools from friends and online groups. Satellite internet can be restricted just the same.
date: 2026-12-10T00:05:00+08:00
slug: iran-shutdown-peer-support
categories:
  - censorship
regions:
  - IR
sources:
  - title: "Resilience runs through people: read the full report"
    url: https://www.gazzetta.xyz/iran-shutdown-report/
    publisher: Gazzetta
    date: 2026-06-01
  - title: Satellite internet is no safeguard against shutdowns
    url: https://restofworld.org/2026/satellite-internet-starlink-shutdown/
    publisher: Rest of World
    date: 2026-12-03
  - title: "Rising repression meets global resistance: Internet shutdowns in 2025"
    url: https://www.accessnow.org/wp-content/uploads/2026/03/KeepItOn-Internet-Shutdowns-2025-Annual-Report.pdf
    publisher: Access Now
  - title: About Us
    url: https://psiphon.ca/en/about.html
    publisher: Psiphon
  - title: Snowflake
    url: https://snowflake.torproject.org/
    publisher: Tor Project
  - title: Starlink establishes four local gateways
    url: https://www.thedailystar.net/business/news/starlink-establishes-four-local-gateways-3982116
    publisher: The Daily Star
    date: 2025-09-09
  - title: 星鏈Starlink能無痛落地？台灣海纜被切斷成孤島有解？電信管理法三讀通過、外資持股放寬影響多大
    url: https://www.businesstoday.com.tw/article/category/183015/post/202607210017/
    publisher: 今周刊
    date: 2026-07-23
  - title: Confusion over Starlink in India
    url: https://www.advanced-television.com/2026/06/11/confusion-over-starlink-in-india/
    publisher: Advanced Television
    date: 2026-06-11
related:
  - title: Preparing for and responding to a network shutdown
    url: https://anoni.net/docs/en/scenarios/shutdown/
  - title: Tor Snowflake
    url: https://anoni.net/docs/en/tools/tor-snowflake/
authors:
  - anoni-net
---

During an internet shutdown, many people find out which tools to use from the people around them. ASL19, a technology and exiled media organisation, and the research lab Gazzetta published a report in June 2026 on Iran's June 2025 shutdown, in which four in ten respondents said they had learned about circumvention tools from friends and family, about a quarter from online groups. In a commentary published in Rest of World on 3 December, two researchers at a human rights organisation argue that satellite internet, often presented as a way out, can be restricted by governments and operators just the same. The report's recommendations centre on the time before a shutdown, when people can install tools that work in different ways and get to know someone who can help set them up.

The shutdown cut off most international traffic. The government deployed deep packet inspection (DPI, which analyses connections one by one to decide whether to let them through) and other measures at the international gateways, and international traffic fell by about 90% at its peak. The National Information Network, a domestic network that connects only to services inside the country and hosts banks, government services and the main domestic platforms, kept running. The report's data come from an online survey conducted after the shutdown, and both recruitment and the sample are skewed, so its percentages describe only people who could still get online intermittently during the shutdown.

In the survey, 76% of respondents who knew about circumvention tools had helped someone else in at least one way, most commonly by recommending a tool. The people helping were not necessarily technical; it might be someone telling a relative to "try this VPN", or forwarding a configuration file they did not fully understand. Respondents also worried that free VPNs were traps or that tools had been planted with malware, and their fear of surveillance shaped which tools they were willing to consider.

When it came to setting tools up, 71% of respondents who succeeded did so by trial and error on their own, and only 1% to 3% read documentation. The pressure of the crisis made setup harder still; one respondent wrote, "I don't know how to set it up so I deleted it."

Satellite internet depends on spectrum, licences and gateways (the points where satellites connect to terrestrial networks), and in the commentary's analysis all of these are within reach of the people who order or carry out shutdowns. In Bangladesh, the regulator's guidelines require satellite traffic to pass through gateways inside the country, which in the authors' words means satellite internet arrived "with a built-in kill switch". According to Access Now's annual report, low Earth orbit satellite internet was shut down 14 times in 7 countries in 2025.

Satellites are of more use when an outage is caused by an accident. The commentary's example is the 2022 volcanic eruption in Tonga, which severed the country's only undersea cable; a satellite link was able to route around the damage. That link, however, carried far less than the damaged cable had. Users also have little recourse and no easy way to switch when an operator changes its terms of access, updates its software or adjusts its payment plans.

:::figure Tools installed before a shutdown and the limits of satellite internet
While the internet still works, install tools that work in different ways, such as one that disguises traffic as a web connection and one that relays it through volunteers' proxies. Tools can still be blocked, and satellite internet can be cut off too, so it is only a supplement.
- `you` You
- `ready` Installed beforehand
- `disguise` Disguised traffic
- `volunteers` Volunteer proxies
- `satellite` Satellite
- `cut` Can be cut off too
- `internet` Internet
:::

## Perspective {#perspective}

People living where shutdowns may happen can use the time while the internet still works to install tools that work in different ways and check that they connect. One kind disguises traffic as an ordinary web connection, for example, while another relays it through volunteers' proxies. It also helps to learn how to set tools up for family members, and to check with someone you know where a configuration file forwarded by others came from. In the report's observations, people who stayed connected usually had more than one tool installed and switched between them as conditions changed.

Even with these preparations, tools can still be blocked, servers taken down, and new protocols detected and throttled. Getting connected does not mean needs are met either: only 38% of respondents who wanted to reach family and friends said that need was met. The report's explanation is that the same VPN can load a news page but cannot sustain a call, which needs a continuous low-latency connection.

According to a section the authors added before publication, the networks of people who help each other are harder to break up than any tool and regroup after each round of repression. That resilience has limits too, and it is unevenly distributed by gender, income and where people live.

The report's recommendations to developers also include automating the switch between protocols and adding one-tap configuration import and QR code transfer of settings, so that helpers can pass configurations on more easily. According to Psiphon's website, the software adapts automatically when one protocol is blocked.

The commentary's authors conclude that satellite internet can only be a "supplementary channel", and cannot replace open and pluralistic internet infrastructure. Their reasoning is that spectrum, gateways and terms of service are all decided by governments and operators. We covered the Iranian government's jamming of Starlink signals and confiscation of equipment in [our October article on Iran's internet filtering and Starlink](https://anoni.net/news/en/2026/10/iran-filtering-starlink/).

In several places in Asia, the gateways and licences that satellite internet relies on are likewise in the hands of governments. Bangladesh's licensing guidelines require at least one local gateway before service starts, and Starlink had set up four by September 2025. In Taiwan, an amendment to the Telecommunications Management Act passed in July 2026 allows operators building satellite-based public telecom networks to be exempted from the chairperson-nationality requirement and the foreign-ownership cap, but only with approval from the competent authority after it weighs national security and other matters. In India, Starlink received a Unified License in June 2025, but as of June 2026 SpaceX said its final licence had still not been granted.

When Tor Browser cannot connect to the Tor network, you can switch to Snowflake, which relays the connection through volunteer proxies in uncensored countries. Readers whose own connection is not censored can become one of these proxies by installing and enabling the Snowflake browser extension; before doing so, read the risk notes for different locations on the docs site's Snowflake page. Help at the level of recommending tools and passing on configurations still depends on people the affected users know.
