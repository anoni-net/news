---
title: Ways around AI Overviews in Google Search
description: As of 19 December, Google's help page still says AI Overviews, the AI-generated answers above search results, cannot be turned off. People who want only links can pick the Web filter after searching, set a search URL with the udm=14 parameter as the default search engine, or install Just the Links, an open-source extension from EFF. Each option differs in effort and in what it leaves uncovered.
date: 2026-12-21T00:00:00+08:00
slug: google-ai-overviews
categories: [tracking]
sources:
  - title: "Just the Links: Giving You Control Over AI Overviews"
    url: https://www.eff.org/deeplinks/2026/12/just-links-giving-you-control-over-ai-overviews
    publisher: EFF
    date: 2026-12-14
  - title: Google 搜尋提供 AI 摘要，查資料更快更輕鬆
    url: https://support.google.com/websearch/answer/14901683?hl=zh-Hant
    publisher: Google
  - title: Find information in faster & easier ways with AI Overviews in Google Search
    url: https://support.google.com/websearch/answer/14901683?hl=en
    publisher: Google
  - title: EFF Launches Tool to Help People Take Control of AI
    url: https://www.eff.org/press/releases/eff-launches-tool-help-people-take-control-ai
    publisher: EFF
    date: 2026-12-14
  - title: Just the Links – EFF's AI Overview Blocker
    url: https://eff.org/jtl
    publisher: EFF
  - title: Just the Links — EFF's AI Overview Blocker
    url: https://github.com/EFForg/just-the-links
    publisher: GitHub
  - title: Providing schools and parents controls for AI products
    url: https://blog.google/products-and-platforms/products/education/ai-products-controls/
    publisher: Google
    date: 2026-12-16
  - title: FTC Will Require Google to Pay Record $1 Billion to Settle Charges it Violated Children’s Privacy Law by Turning its Gemini Service on by Default for Children
    url: https://www.ftc.gov/news-events/news/press-releases/2026/12/ftc-will-require-google-pay-record-1-billion-settle-charges-it-violated-childrens-privacy-law
    publisher: Federal Trade Commission
  - title: Google, Don’t Stop with Schools. Give Everyone a Choice Over AI in Search.
    url: https://www.eff.org/deeplinks/2026/12/google-dont-stop-schools-give-everyone-choice-over-ai-search
    publisher: EFF
    date: 2026-12-17
  - title: Get AI-powered responses with AI Mode in Google Search
    url: https://support.google.com/websearch/answer/16011537?hl=en
    publisher: Google
  - title: EFF drops an AI summary blocking extension
    url: https://freedom.press/digisec/blog/eff-drops-an-ai-summary-blocking-extension/
    publisher: Freedom of the Press Foundation
    date: 2026-12-16
  - title: How to Turn Off Google AI Overview and Set "Web" as Default
    url: https://tenbluelinks.org/
    publisher: tenbluelinks.org
  - title: "&udm=14 | the disenshittification Konami code"
    url: https://udm14.com/
    publisher: Tedium
  - title: About noai.duckduckgo.com
    url: https://duckduckgo.com/duckduckgo-help-pages/ai-features/about-noaiduckduckgocom
    publisher: DuckDuckGo
  - title: Opting Out of DuckDuckGo AI Features
    url: https://duckduckgo.com/duckduckgo-help-pages/ai-features/opting-out-of-ai
    publisher: DuckDuckGo
  - title: Google Limits Search For Logged-Out Users
    url: https://www.privacyguides.org/news/2026/12/18/google-limits-search-for-logged-out-users/
    publisher: Privacy Guides
    date: 2026-12-18
  - title: Google Search Now Forcing Login After 30 Results - Breaking More Tools
    url: https://www.seroundtable.com/google-search-login-30-results-42783.html
    publisher: Search Engine Roundtable
    date: 2026-12-16
  - title: Is https://www.google.com blocked in mainland China?
    url: https://en.greatfire.org/https/www.google.com
    publisher: GreatFire
authors:
  - anoni-net
---

Ask Google Search a question and the top of the results often opens with an answer compiled by generative AI, which Google calls AI Overviews. As of 19 December, Google's help page still says AI Overviews cannot be turned off, and the places where they are offered include Taiwan, with Traditional Chinese among the languages. For people who want only links, the help page points to the Web filter after a search. In the same week EFF (the Electronic Frontier Foundation, a US digital rights organisation) released Just the Links, an open-source browser extension, and Google announced that schools and parents will be able to choose a version of Search without AI features.

AI Overviews and AI Mode are two separate features. The first appears at the top of ordinary search results, and the second is a separate tab that answers questions conversationally. The Web filter and Just the Links remove AI Overviews.

The Web filter can also be requested through the address with `udm=14`, a parameter added to the end of a Google search URL that makes Google show the Web filter results straight away. Setting a URL with this parameter as the browser's default search engine saves switching by hand on every search, and queries still go directly to Google. Once installed, Just the Links reads and changes the content of Google and Bing search pages, rewriting the search URL so that AI Overviews do not appear. It supports the major desktop browsers, Firefox on Android and Safari on iOS, and its interface is in English only, while EFF says it does not collect or share any data.

:::figure What remains after avoiding AI Overviews
The Web filter, udm=14 and Just the Links remove only AI Overviews. Queries still go to Google, and the AI Mode tab is still there.
- `search` Your search
- `overview` AI Overviews
- `removed` Avoided
- `left` Still there
- `query` Query to Google
- `mode` AI Mode tab
:::

Administrators at K-12 schools will be able to choose, for accounts in their schools, a version of Search without AI Overviews, AI Mode and Lens (searching with the camera or an image), and parents will be able to make the same choice for their children's accounts through Family Link, Google's parental control tool. The US Federal Trade Commission (FTC) alleged that Google turned on the Gemini chatbot and the chat feature in Search by default for children under 13 without adequately notifying parents or obtaining their consent, and Google agreed to pay $1 billion to settle. Google's blog says these options will roll out over the coming months, and the settlement order takes effect only once the US District Court for the Northern District of California approves it.

## Perspective {#perspective}

AI Overviews have no switch in Google's settings, and Google's help page describes them as a core Search feature. The Web filter is the method listed on the help page, and the other options either send the search to Google in a different way or use another search engine. Setting `udm=14` as the default search engine and installing Just the Links both depend on how Google handles URL parameters, and according to the FAQ on udm14.com, Google sometimes introduces breaking changes. Just the Links blocks only the AI Overview above the links, and according to EFF's page for the extension, the results themselves may still be AI-generated content.

The options for parents and schools come from the order the FTC proposed, which covers only users under 13 and leaves general users outside its scope. In a post on 17 December, EFF called for everyone to be able to make this choice without signing in or installing an extension, and wrote that simply sending users to the web view is not enough because it also strips out features such as the calculator and map previews. Google wrote on its blog that it continues to believe responsibly designed, student-appropriate AI features in Search can have a positive impact on learning, and leaves the decision to enable them to schools.

Switching to another search engine is also an option, and DuckDuckGo's help pages say all its AI features can be turned off in settings, while a separate address, `noai.duckduckgo.com`, has them all off by default. Signed-out Google searches are not associated with an account but may still be used to train generative AI models, whereas DuckDuckGo's privacy policy states that it does not save search history. We covered how the two differ on search history in [Google's staged rollout of an AI training checkbox for Search Services History](https://anoni.net/news/en/2026/12/google-search-history/){target="_blank"}.

As of 19 December, the regions that Google's help pages list for both AI Overviews and AI Mode include Hong Kong, Macao, Taiwan, Japan, South Korea, Singapore and India, with Simplified Chinese, Traditional Chinese, Japanese, Korean and Hindi among the supported languages. Mainland China appears on neither list even though Simplified Chinese does, so the language list says nothing about availability there. A third-party measurement by GreatFire found `www.google.com` 100% blocked in mainland China as of its last test on 20 November 2026, though it only tests whether that address can be reached.

With any of these methods on Google Search, queries still go to Google and the AI Mode tab is still there. Methods that rewrite the URL, such as `udm=14` and Just the Links, may also stop working if Google changes Search. From 16 December, according to Privacy Guides and other sites, the desktop version asks people who are not signed in to do so from the fourth page of results onward, and Google has not publicly explained why. For people who only occasionally want links, clicking the Web filter after a search is enough, with nothing to install.

People who want to avoid AI Overviews on every search can follow the steps on pages such as tenbluelinks.org to set `udm=14` as their default search engine. The other choice is to install Just the Links, which, according to EFF, only changes the search URL and leaves the rest of the search untouched. The cost is one more extension in the browser that can read and change search pages.
