---
title: Cloudflare's withdrawal of 1.1.1.1 from Belgium and blocking orders for public DNS
short_title: Cloudflare 1.1.1.1 withdrawal from Belgium
description: From 9 January 2027, devices in Belgium that use Cloudflare's 1.1.1.1 for DNS may be unable to open websites and apps. A court ordered the public DNS resolvers of Cloudflare, Google and Cisco to block pirate streaming sites, and Cloudflare has announced that it will withdraw the whole service from Belgium. Users outside Belgium keep the service, though IP addresses in neighbouring areas may be affected by geolocation errors.
meta_description: From 9 January 2027, devices in Belgium set to Cloudflare's 1.1.1.1 may be unable to open websites, after a court ordered DNS blocking of pirate sites.
date: 2027-01-02T00:00:00+08:00
slug: cloudflare-1111-belgium
categories:
  - censorship
regions:
  - BE
related:
  - title: How to choose encrypted DNS, and how to check it actually works
    url: https://anoni.net/docs/en/tools/encrypted-dns/
sources:
  - title: Cloudflare’s forced withdrawal of 1.1.1.1 from Belgium
    url: https://blog.cloudflare.com/1111-withdrawal-from-belgium/
    publisher: Cloudflare
    date: 2026-12-10
  - title: "Quad9’s withdrawal from France: A canary in the coal mine"
    url: https://blog.cloudflare.com/quad9-withdrawal-from-france/
    publisher: Cloudflare
    date: 2026-11-17
  - title: DECISION OF THE DEPARTMENT FOR COMBATING INFRINGEMENTS OF COPYRIGHT AND RELATED RIGHTS COMMITTED ONLINE AND THE ILLEGAL EXPLOITATION OF ONLINE GAMES OF CHANCE
    url: https://torrentfreak.com/images/260907-BAPO-D-FR-025-EN.pdf
    publisher: FPS Economy
    date: 2026-09-07
  - title: "Lutte contre l’IPTV et les sites de streaming illégaux : faut-il s’attendre à des perturbations dans l’accès à Internet ?"
    url: https://www.rtbf.be/article/lutte-contre-l-iptv-et-les-sites-de-streaming-illegaux-faut-il-s-attendre-a-des-perturbations-dans-l-acces-a-internet-11828718
    publisher: RTBF
    date: 2026-12-12
  - title: Google Appeals Belgian Pirate DNS Blocking Order, Keeps 8.8.8.8 Online
    url: https://torrentfreak.com/google-appeals-belgian-pirate-dns-blocking-order-keeps-8-8-8-8-online/
    publisher: TorrentFreak
    date: 2026-12-16
  - title: Blocking Behavior
    url: https://developers.google.com/speed/public-dns/blocking
    publisher: Google for Developers
    date: 2026-12-14
  - title: DNS Belgium warns of disruptions following Cloudflare’s departure
    url: https://www.techzine.com/news/infrastructure/146684/dns-belgium-warns-of-disruptions-following-cloudflares-departure/
    publisher: Techzine
    date: 2026-12-18
  - title: Quad9 Service Deactivation in France
    url: https://quad9.net/news/blog/quad9-service-deactivation-in-france/
    publisher: Quad9
    date: 2026-11-24
  - title: 運用 DNS RPZ 自律機制停止解析違法網站處理參考程序
    url: https://www-api.moda.gov.tw/File/Get/moda/zh-tw/Qv1tZuiNEVfsLIl
    publisher: 數位發展部
    date: 2025-01-09
  - title: UTV Software Communication Ltd. v. 1337X.TO, CS(COMM) 724/2017
    url: https://globalfreedomofexpression.columbia.edu/wp-content/uploads/2019/07/UTV-Software-Communications-Ltd.-v.-1337X.TO_.pdf
    publisher: Delhi High Court
    date: 2019-04-10
authors:
  - anoni-net
---

Devices in Belgium that use Cloudflare's 1.1.1.1 for DNS may be unable to open websites and apps from 9 January 2027, the day Cloudflare stops resolving domain names for Belgian IP addresses. 1.1.1.1 is a free public DNS resolver, a service that translates domain names into the IP addresses of servers, and people can use it in place of the default resolver from their internet provider. Readers outside Belgium can keep using it, although IP addresses in neighbouring areas such as northern France and the southern Netherlands may be mistaken for Belgian ones. Cloudflare's connection tool WARP and its Zero Trust service for businesses are not affected.

The withdrawal stems from a court order to block pirate streaming sites, sought by rightsholders including the sports broadcaster DAZN. According to a decision of 7 September 2026 by the anti-piracy department of Belgium's Federal Public Service Economy, the French-speaking Commercial Court of Brussels ordered five Belgian internet providers, along with Cloudflare, Google and Cisco, in March 2025 to block a list of sites in their own resolvers. The blocking covers only access from Belgian territory. After hearing both sides, the court in August 2026 upheld most of this interim order, dropping only the requirement that the three public resolver operators redirect users to a warning page.

The court gave the three companies 3 months from service of the August 2026 order to put the blocks in place. After that, a company that still does not comply faces a penalty of €100,000 for each day on which matches DAZN has the rights to are broadcast live, up to €20 million per company. All three have appealed, and they are handling the period before the appeal is decided differently. According to TorrentFreak, citing the Belgian news agency Belga, Google is able and willing to comply with the blocking order, while Cloudflare and Cisco have chosen to withdraw:

| Public DNS resolver | Position as of 28 December 2026 |
|---|---|
| Cloudflare 1.1.1.1 | Withdrawal from Belgium announced for 9 January 2027 |
| Cisco OpenDNS | Withdrawn from Belgium since 17 December 2026 |
| Google Public DNS (8.8.8.8) | Still available, with Belgium listed on Google's help page as a place where it blocks under orders |

:::figure Effects of a blocklist and a nationwide shutdown on other websites
In Belgium, Google blocks the piracy sites named in the order and other websites still open. Cloudflare stops its service there on 9 January 2027, so devices that use only 1.1.1.1 cannot open other websites either.
- `you` Belgium
- `google` Google DNS
- `block` Blocks piracy only
- `cloudflare` Cloudflare DNS
- `stop` Off from 9 Jan
- `listed` Piracy sites
- `other` Other sites
- `all` All sites
:::

The court's reason for including public resolvers was that blocking there strengthens the blocks imposed on internet providers. It found that public resolvers are technically able to block, and that the companies had not shown the cost or the effect on service quality to be disproportionate. Blocking starts only an hour and a half before each match, which is meant to make it harder for people to plan around it in advance. The court also held that geolocation errors would affect only a small number of people near the border who were trying to reach the listed sites.

DAZN regards the withdrawal as Cloudflare's own choice, and told the Belgian broadcaster RTBF that neither DAZN nor the court had asked for it. Its statement to RTBF adds that the court had ordered targeted blocking of sites engaged in large-scale piracy, and that piracy causes considerable harm to consumers, to sport, and to the clubs and competitions that depend on income from broadcast rights.

Cloudflare considers country-specific blocking of individual sites both unworkable and deeply problematic, because it would require fundamental changes to 1.1.1.1 that would harm performance and user privacy. The company accepts that rightsholders have a legitimate interest in preventing piracy, but argues that a resolver can only block an entire domain, legal content included, and that doing so barely hinders piracy. Its announcement says penalties will begin to accrue in January 2027, before its appeal is heard, and Cloudflare therefore calls withdrawal its only viable option for avoiding substantial penalties. Cisco's reasons are similar, namely that an architecture shared worldwide cannot deliver the selective, geolocated and constantly updated blocking the order requires.

Most home users in Belgium automatically use their internet provider's resolver, and the Centre for Cybersecurity Belgium, quoted by RTBF, expects that they should not be directly affected. DNS Belgium, which manages the .be domain, estimates that about 9.4% of Belgian internet users use Cloudflare's resolver and less than 1% use OpenDNS, a rough figure based on queries for .be domains and reported by Techzine. Cloudflare's announcement also says that some routers and sensors ship with a public resolver such as 1.1.1.1 hardcoded, and their owners may have no way to change it.

## Perspective {#perspective}

In Belgium, the three public resolvers named in the order have chosen one of two approaches, blocking under it or withdrawing. What concerns us, a community based in Taiwan, is that in both cases the cost falls on users who had no part in the lawsuit. Where a resolver blocks, users lose an option that is not filtered under the order, and any legal content on a blocked domain becomes unreachable too. Withdrawal reaches further, because 1.1.1.1 users who never watch pirate streams also have to change their settings, and some do not even know which resolver their devices use.

Blocking the listed sites and withdrawing from a whole country both start with working out from the IP address which country a query comes from. When only the listed sites are blocked, the resolver does not return IP addresses for those domains, and other sites open as usual. When the service is withdrawn from the country, every query gets an error, and a device set only to 1.1.1.1 with no backup cannot open even sites that have nothing to do with piracy.

Google is willing to comply with the blocking, and the court found it technically possible. In its announcement, Cloudflare goes beyond the technical arguments and also opposes blocking sites through public resolvers. We therefore think the withdrawal of 1.1.1.1 also reflects a choice on Cloudflare's part.

Quad9, another public DNS resolver, made a similar choice and stopped serving users in France on 24 November 2026 (see [our earlier briefing](https://anoni.net/news/en/2026/10/quad9-exit-france/){target="_blank"}). Quad9's announcement says the IP geolocation data it uses to identify French users could also be used to block only the listed sites. It chose not to, because it believes DNS is not the right place to enforce blocking, and because geolocation is imprecise and would affect users in other countries.

Taiwan and India show two different situations for public resolvers. In Taiwan, a January 2025 procedure from the Ministry of Digital Affairs lets participating internet access providers stop resolving specific domains on the basis of a court ruling or a lawful administrative decision, for example under laws on fraud or child sexual exploitation, and it expressly leaves out public resolvers that users set up themselves. India is among the places where Google Public DNS blocks domains under court and government orders, according to Google's help page as of 28 December 2026. A 2019 Delhi High Court judgment on pirate sites, which allowed mirror sites to be added to the block without a new lawsuit, was directed at internet providers.

Readers in Belgium who are unsure whether they are using 1.1.1.1 can open `one.one.one.one/help` in a browser before 9 January 2027 and look at the "Connected to 1.1.1.1" line. The result applies only to the current browser, so routers, televisions and other connected devices need to be checked separately. Anyone who sees "Yes" and is not using WARP or Zero Trust needs to change DNS resolver, and the setting may be in the router or the company network.

DNS Belgium recommends switching to the internet provider's resolver and setting up a separate backup as well. The trade-off is that the provider then handles the queries, and the five internet providers must also block under the March 2025 order, so the listed sites will be just as unreachable while blocking is active.
