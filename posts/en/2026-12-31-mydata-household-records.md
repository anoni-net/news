---
title: Bypassed identity checks on Taiwan's MyData platform and the possible leak of 458,986 households' records
short_title: MyData identity check bypass in Taiwan
description: Identity checks on MyData, the Taiwanese government's platform for downloading personal data, were bypassed, and the household registration records of 458,986 households may have been improperly downloaded or read. People can check whether they are affected by typing check.moda.gov.tw into a browser themselves. Tests by news outlets found that the lookup asks for a national ID number, name and date of birth. On 31 December the Ministry of Digital Affairs said it would notify those affected by paper letter. It does not use text messages, email or messaging apps, so do not click links in messages that claim to be such a notice.
meta_description: Records of 458,986 households in Taiwan may have been improperly downloaded or read via MyData. How to check if you are affected, and what to ignore.
date: {created: 2026-12-31T00:05:00+08:00, updated: 2027-01-02T19:33:00+08:00}
slug: mydata-household-records
categories: [security]
regions:
  - TW
related:
  - title: Recognizing and preventing phishing
    url: https://anoni.net/docs/en/tools/phishing/
  - title: ID number or household registration data leaked
    url: https://anoni.net/docs/en/help/#identity-data-leak
sources:
  - title: 因應AI新型態資安風險 數發部籲強化API驗證及系統安全管理
    url: https://moda.gov.tw/press/press-releases/21940
    publisher: 數位發展部
    date: 2026-12-29
  - title: 因應AI新型態資安風險 數發部籲強化API驗證及系統安全管理
    url: https://mydata.nat.gov.tw/article/news/detail/3666d529-5c25-4abf-b018-653dc25061b2
    publisher: MyData
    date: 2026-12-30
  - title: 數位發展部公告MyData平臺資安事件之受影響當事人可至戶所申請變更國民身分證字號
    url: https://www.ris.gov.tw/app/portal/2121?sn=26364299
    publisher: 內政部戶政司
    date: 2026-12-30
  - title: 今10點查個資外洩有你嗎？數發部MyData遭駭45.8萬戶 查詢網址曝
    url: https://www.nownews.com/news/6904736
    publisher: NOWnews
    date: 2026-12-30
  - title: MyData查詢個資打錯也顯示沒外流！數發部解釋「故意設計」
    url: https://www.nownews.com/news/6904938
    publisher: NOWnews
    date: 2026-12-30
  - title: MyData資安事件 內政部：個資外洩民眾可變更身分證字號
    url: https://www.cna.com.tw/news/aipl/202612300198.aspx
    publisher: 中央社
    date: 2026-12-30
  - title: 【MyData遭駭】延遲13天公布挨轟、在野喊國賠　數發部回應了
    url: https://www.taisounds.com/news/content/76/318195
    publisher: 太報
    date: 2026-12-30
  - title: 數發部MyData平台遭入侵 全台逾45萬戶個資疑似外洩
    url: https://news.pts.org.tw/article/842169
    publisher: 公視新聞網
    date: 2026-12-29
  - title: 隱私權保護政策
    url: https://mydata.nat.gov.tw/sp/privacypolicy
    publisher: MyData
  - title: 個人資料保護法（修正前條文）
    url: https://law.moj.gov.tw/LawClass/LawOldVer.aspx?pcode=I0050021
    publisher: 全國法規資料庫
  - title: 個人資料保護法
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=I0050021
    publisher: 全國法規資料庫
  - title: 個人資料保護法施行細則
    url: https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=I0050022
    publisher: 全國法規資料庫
  - title: 預告訂定「個人資料事故通知通報及應變辦法」草案
    url: https://www.pdpc.gov.tw/News_Content/20/1099
    publisher: 個人資料保護委員會籌備處
    date: 2026-01-22
  - title: 개인정보 보호법
    url: https://www.law.go.kr/LSW/lsInfoP.do?lsId=011357
    publisher: 국가법령정보센터
  - title: 개인정보 보호법 시행령
    url: https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=289537
    publisher: 국가법령정보센터
  - title: Personal Data Protection Act
    url: https://www.pdpc.gov.sg/overview-of-pdpa/the-legislation/personal-data-protection-act
    publisher: PDPC
  - title: Personal Data Protection Act 2012, Part 6A
    url: https://sso.agc.gov.sg/Act/PDPA2012?ProvIds=P16A-
    publisher: Singapore Statutes Online
  - title: MyData事件波及45.8萬戶 數發部：寄紙本通知當事人
    url: https://www.cna.com.tw/news/aipl/202612310160.aspx
    publisher: 中央社
    date: 2026-12-31
  - title: MyData個資外洩將主動寄發紙本通知信，卓榮泰要求全面檢討資安防護
    url: https://www.ithome.com.tw/news/181838
    publisher: iThome
    date: 2026-12-31
  - title: 假檢警以「清查鈔票流水號」手法誘騙被害人自證清白
    url: https://www.cib.npa.gov.tw/ch/app/news/view?module=news&id=1887&serno=819e2d4c-1a9c-4f37-8065-af82fcb23196
    publisher: 刑事警察局
    date: 2026-12-25
authors:
  - anoni-net
---

Taiwan's Ministry of Digital Affairs (MODA) announced on 29 December that the identity verification program on MyData had been bypassed, and that the household registration records of 458,986 households may have been improperly downloaded or read. That is about 4.6% of household registration records nationwide, counted by household. MyData is a government platform where people who verify their identity and give consent can download the personal data that agencies hold on them, or pass it to an agency for an application. Since 10:00 on 30 December, people have been able to check whether they are affected by typing `check.moda.gov.tw` into a browser themselves, or by following the notice on the MyData website to the lookup page.

The lookup asks for a national ID number, a name and a date of birth, with the year in Taiwan's Minguo calendar (2026 is year 115), according to tests by news outlets. Check the entries before submitting them, because if any of the three is wrong the system will say it found no record of a leak.

On 31 December MODA said it would send paper letters to those affected. It has not said when, but the lookup is already open. Notices by text message, email or messaging app should still not be trusted. If a paper letter arrives, do not give your details through a phone number or web address printed on it, and go to the lookup site yourself to check.

People whose lookup shows that their data was leaked can apply to change their national ID number at the household registration office where they are registered. The Ministry of the Interior's Department of Household Registration announced on 30 December that there is no charge. Applicants need to bring their national ID card and household certificate, and can either supply a photo or reuse the image the office has on file. Once the office confirms that nothing bars the change, it issues a new ID card and household certificate at the same time.

If the lookup shows a leak of "戶政國民身分證資料" (national ID card data held by household registration offices), people can also keep their number and take their ID card to any household registration office for a free replacement.

People who have never used MyData, and other members of a household, can each use the lookup too, since it only needs the three items above. As of 30 December, officials had not said whether people who never used MyData are also affected, or whether one person's result applies to the whole household. The Ministry of the Interior says the incident involves the records of entire households. MODA says the data suspected of leaking consists of the fields on a household registration transcript, such as the national ID number, and does not include credit cards, bank accounts, mobile numbers or email addresses.

A scammer who obtained the leaked records could call you and recite your name, birthday and address. On 25 December Taiwan's Criminal Investigation Bureau published a case that used a similar method. Someone posing as MODA called to say that the victim's details had been used to apply for a phone number. The call was passed to a fake police officer and a fake prosecutor, and the victim ended up handing over NT$800,000 in cash. When the bureau published the case, the MyData incident had not yet been made public.

We adapted five lines from that case so that you can practise with your family. Tell them it is a drill before you begin. One person reads the lines. When something sounds suspicious, the other hangs up, then says where they would look up a number to call back. If you get a real call like this in Taiwan, you can also check with the 165 anti-fraud hotline.

| The caller says | What to notice |
|---|---|
| "Hello, this is the Ministry of Digital Affairs. Am I speaking to (name)?" | MODA said it would notify people by paper letter, so you can hang up here |
| "Let me verify your details. Your birthday is (date) and your registered address is (address), correct?" | Correct details only prove that the caller has a copy of the data. You do not have to answer |
| "Someone used your details to apply for a phone number, and that number is involved in fraud." | Being tied to a case makes people anxious. If you are worried, hang up and ask your carrier |
| "I'll transfer you to the police so you can explain directly." | The next person is part of the same scam. The bureau advises against accepting a transfer |
| "This is the police. We need to examine your assets. Withdraw your savings and give them to the person we send." | Police and prosecutors do not ask people to withdraw cash, transfer money or hand over valuables |

The bypassed program went into use in July 2026, and MODA believes the attackers began reading data in early November. On 16 December MODA found an abnormal rise in activity on the system, reported it within an hour to the Administration for Cyber Security and the Executive Yuan (Taiwan's cabinet), and took steps to block the attack. The bypassed program has since been taken out of service, and MODA says the verification programs now available are working normally. MODA told the public only at a press conference on 29 December, with the lookup opening a day later.

On the evening of 30 December, MODA responded to questions about the 13-day gap. It said MyData does not store people's personal data, so it first had to assess whether there had been a leak and how far it reached. Once it found that household registration data might have leaked, it also had to compare records with the agency that holds the data to establish who was affected and how they could be notified.

On 31 December the premier told a cabinet meeting that those affected should be notified individually. At the press conference afterwards, the digital affairs minister said MODA would work with the Ministry of the Interior to send them paper letters. Letters were not sent at the outset because they take time to prepare, the minister said, so the lookup site was opened first.

:::figure The 13 days between discovery and disclosure in the MyData incident
The Ministry of Digital Affairs found the anomaly on 16 December and reported it within an hour to the Administration for Cyber Security and the Executive Yuan. It told the public 13 days later, on 29 December, and opened a lookup on 30 December for people to check whether they are affected.
- `found` Found and reported
- `gap` 13 days
- `public` Made public
- `public-date` 29 Dec
- `found-date` 16 Dec
- `lookup` 30 Dec lookup
:::

## Perspective {#perspective}

MyData is convenient because it is connected to other agencies, and can fetch data from them through an application programming interface (API, a channel for systems to exchange data). MODA believes that neither MyData nor the Ministry of the Interior's household registration system was directly broken into, and that the attackers, once past the verification program, obtained household registration and national ID card data through the API. If that is right, data can still leak from the other end of a connection even when the system that keeps it has not been breached. The failure was in a verification program the government had commissioned, and what concerns us is that people who did nothing wrong now have to find out for themselves whether they were harmed.

MODA initially gave two reasons for not notifying people individually: the data suspected of leaking contains no contact details such as mobile numbers or email addresses, and it wants to prevent scams. We think the second has merit, because if officials also sent texts with links, people would find it harder to tell which ones were fake. But with only a notice and a lookup site, people who miss the news will not know there is anything to check. In the [passport photo leak at Taiwan's Bureau of Consular Affairs](https://anoni.net/news/en/2026/11/boca-passport-leak/), too, the only public channels as of 15 November were an announcement and a hotline.

When this article went online on 31 December, we, a community based in Taiwan, suggested that those affected be told by letter. MODA announced paper letters the same day, and we welcome the change. Letters still have limits: they can be imitated, and some may never arrive because a registered address is not always where someone lives. Before the letters go out, we hope the government will publish when they will be sent and what they look like, and state that they contain no links and ask for no information, so that recipients can tell real ones from fake ones.

Establishing who was affected takes time, and we understand that reason. But MODA already suspected a leak on 16 December and reported it to the cabinet that day. We think it could have told the public what it knew then and warned people about impersonation scams, and opened the lookup once it had confirmed who was affected.

Under Taiwan's current Personal Data Protection Act, the duty to notify applies only when an agency has violated the Act, and only after the facts have been established. The Act's enforcement rules require prompt notification in writing or by similar means but set no number of days, and allow a notice online or in the news media instead when the cost would be too high.

South Korea's Personal Information Protection Act comes with a fixed deadline: its enforcement decree, as amended with effect from 11 September 2026, requires personal information controllers to notify the people concerned, in writing or by similar means, within 72 hours of learning of a leak. The notice may wait if urgent action is needed to stop the leak spreading, or if a natural disaster or other unavoidable circumstance makes it impossible, but it must follow immediately afterwards. Controllers with good reason, such as having no contact details, can instead post a notice on their website for at least 30 days. Singapore's Personal Data Protection Act generally does not apply to public agencies' collection, use or disclosure of personal data, so by our reading its breach notification duties would generally not cover a leak at a government ministry.

In Taiwan, amendments promulgated in November 2025 would require agencies to notify people once they learn of a leak, but as of 30 December they had not taken effect. A draft of the notification rules, published in January 2026 by the Preparatory Office of the Personal Data Protection Commission, would require agencies to notify each person within 72 hours of learning of a leak, but would allow a public notice instead when they have no contact details or the cost would be too high. The sooner people know, the sooner they can guard against impersonation scams. We hope the amendments take effect soon, and that the final rules keep the 72-hour limit.
