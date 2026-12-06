---
title: The STOP CSAM Act in US defence bill negotiations and end-to-end encryption
short_title: STOP CSAM Act, the NDAA and encryption
description: A proposed manager's amendment to the Senate version of the US National Defense Authorization Act (NDAA) includes the STOP CSAM Act, which would let victims of child sexual exploitation bring civil lawsuits against online services, and as of 5 December 2026 the version negotiated by the two chambers had not been published. The lawsuits would be filed in US federal courts, and whether users outside the United States are affected depends on whether companies change the design of their end-to-end encryption as a result.
meta_description: The STOP CSAM Act, in a proposed Senate NDAA amendment, lets child exploitation victims sue platforms. As of 5 December the final text was unpublished.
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
  - title: Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021 (updated as on 6.4.2023)
    url: https://www.meity.gov.in/static/uploads/2024/02/Information-Technology-Intermediary-Guidelines-and-Digital-Media-Ethics-Code-Rules-2021-updated-06.04.2023-.pdf
    publisher: Ministry of Electronics and Information Technology, India
    date: 2023-04-06
  - title: 中华人民共和国反恐怖主义法 (Counter-Terrorism Law of the People's Republic of China)
    url: http://www.npc.gov.cn/zgrdw/npc/xinwen/2018-06/12/content_2055871.htm
    publisher: National People's Congress
    date: 2018-06-12
related:
  - title: The Scope of End-to-End Encryption
    url: https://anoni.net/docs/en/basics/e2ee/
authors:
  - anoni-net
---

A proposed manager's amendment to the Senate version of the US National Defense Authorization Act (NDAA), the amendment in which the committee in charge bundles several changes and offers them together, includes the STOP CSAM Act. One part of the bill would let victims of child sexual exploitation bring civil lawsuits against online services and app stores. Supporters expect lawsuits to make companies change their practices, while the Electronic Frontier Foundation (EFF) and other civil liberties and privacy advocacy groups worry that companies will weaken end-to-end encryption to reduce their risk of being sued. The version passed by the House of Representatives does not include this part, and as of 5 December 2026 the final version negotiated by the two chambers had not been published.

The lawsuits would be filed in US federal courts against companies that provide online services or app stores, and the text does not limit which country those companies are based in. If a company uses the same encryption design everywhere, any change it makes because of the litigation risk would affect users outside the United States as well.

Under the text of the amendment the sponsor released in June, victims could sue a company in two situations: when it intentionally, knowingly or recklessly promotes, or aids and abets, child sexual exploitation offences, and when it intentionally, knowingly or recklessly hosts or stores child sexual abuse material (CSAM) or makes it available to anyone. In law, recklessness usually means being aware of a substantial risk and disregarding it, a lower bar than knowledge. Victims would recover either their actual damages or $300,000 in liquidated damages, plus attorney fees, and the court may also award punitive damages. There would be no time limit for filing, and the text that finally passes may differ from this one.

The text deals with encryption directly, providing that a court cannot find a company liable on the basis of any of the following alone: using end-to-end or device encryption, not having the information needed to decrypt, or not taking steps that would weaken encryption. Where the Federal Rules of Evidence allow, these circumstances can still be admitted as evidence to prove motive or intent, or to rebut the other side's claims. Lawsuits alleging knowing or reckless hosting of the material come with three separate defences: removing it within a set time after learning of it, having made a good-faith effort but being unable to remove it, and removal being impossible without compromising encryption technologies. The company has to prove a defence at trial by a preponderance of the evidence.

Supporters emphasise that victims could seek compensation directly from platforms, and under the text, Section 230 of the Communications Decency Act, the US provision that shields platforms from liability for user content, cannot be used to limit these lawsuits. At the end of October more than 100 organisations working against child exploitation and human trafficking wrote to the leaders of both chambers, asking for the bill to be kept in the NDAA. In an interview, the policy director of an anti-trafficking nonprofit said that tech companies are "quite reticent" to see any effort move forward that addresses how they handle problems related to their business, child sexual exploitation included. Asked for comment, a spokesperson for the Republican sponsor shared an earlier social media post, which said that "Congress needs to pass this bill and give parents and victims the power to hold Big Tech Accountable."

## Perspective {#perspective}

End-to-end encrypted messages are decrypted only on the sender's and recipient's devices, so the company holds nothing but ciphertext it cannot read. It therefore cannot scan content on its servers, and has no way of knowing whether any illegal material is there. In EFF's reading, the dispute is over whether such services could be sued under the recklessness standard.

Drawing on the recklessness standard in the previous version of the bill, EFF infers that a court could find a company liable for hosting material even if it did not know the material was there, and that this includes encrypted messaging apps. On that reading, encrypted messaging apps could be sued over messages they cannot read, and companies could weaken or abandon encryption so that they can scan private messages. The American Civil Liberties Union (ACLU) and the Center for Democracy & Technology (CDT) also joined EFF in a letter raising concerns in June 2025. Under the proposed text, however, using encryption cannot on its own be the basis for liability.

According to EFF's post, the defence of technical impossibility is too weak, because a company can raise it only after it has already been sued. Smaller services in particular could lower their protections because of legal costs and reputational damage before they have a chance to explain their encryption. In their letter, the supporting groups wrote that "By opening the courthouse doors, not only will survivors receive justice through judgments, but companies that are complicit will finally change their behavior."

EFF argues that Congress should not pass the current version, and that putting it in a defence bill would sharply limit debate and changes. The lead Democratic co-sponsor, meanwhile, said in October that he welcomed every avenue for passing the bill in the lame-duck session (the period after the midterm elections and before the new Congress takes office), and in November encouraged Congress to pass the NDAA, citing the protection of children.

Readers do not need to change any settings for now. According to EFF's post of 4 December, Congress is likely to vote in the week starting 7 December. That week, readers can check whether the negotiated version includes the STOP CSAM Act and whether the wording of the encryption exclusion and defence has changed. If the bill becomes law, the next thing to look for is whether services offering end-to-end encryption announce changes to their encryption.

Under the civil remedy in the STOP CSAM Act, a company would become liable through a lawsuit that a victim brings in a US federal court. As of 7 November 2026, India and mainland China, by contrast, write obligations for providers directly into their rules and laws. Rule 4(2) of India's Information Technology (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021 requires significant social media intermediaries that mainly provide messaging to enable identification of the "first originator" of information on the order of a court or the competent authority, though not to disclose message contents. In mainland China, Article 18 of the Counter-Terrorism Law requires telecom operators and internet service providers to give public security and state security organs technical interfaces and decryption support for preventing and investigating terrorism, naming decryption in the law itself.

In weighing the STOP CSAM Act, those focused on victims can ask whether civil lawsuits make compensation easier to obtain, and whether platforms will deal with the material faster as a result. Those focused on encryption can ask in what circumstances a service that cannot read content would be judged reckless, and how heavy a burden a defence that can be raised only at trial places on small services.
