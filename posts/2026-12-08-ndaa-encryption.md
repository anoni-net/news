---
title: 美國國防授權法案協商中的 STOP CSAM Act 與端對端加密
description: 美國參議院版國防授權法案（NDAA）擬議的主席修正案收進 STOP CSAM Act，讓兒少性剝削的被害人可以對網路服務提起民事訴訟，截至 2026 年 12 月 5 日兩院協商的版本還沒公布。訴訟在美國聯邦法院提起，美國以外的使用者會不會受影響，要看業者是否因此調整端對端加密的設計。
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
watch:
  - date: 2026-12-20
    note: 國防授權法案的兩院協商版本是否收進 STOP CSAM Act，加密的排除與抗辯的文字是否與 SA 5864 相同，以及兩院的表決結果
related:
  - title: 端對端加密的保護範圍
    url: https://anoni.net/docs/basics/e2ee/
authors:
  - anoni-net
---

參議院版國防授權法案（NDAA）擬議的主席修正案（主管委員會整合多項修正後一次提出的修正案）收進了 STOP CSAM Act。法案其中一部分讓兒少性剝削的被害人可以對網路服務與 App 商店提起民事訴訟。支持團體期待訴訟讓業者改變做法，EFF 等公民自由與隱私倡議團體則擔心業者會為了降低被起訴的風險而削弱端對端加密。眾議院通過的版本沒有這部分，兩院協商的最終版本截至 2026 年 12 月 5 日還沒公布。

訴訟在美國聯邦法院提起，被告是提供網路服務或 App 商店的業者，條文沒有限定業者所在的國家。如果業者在各地用同一套加密設計，因訴訟風險調整時，美國以外的使用者也會受影響。

依提案人 6 月公開的修正案文本，被害人可以在兩種情況下起訴業者：一是業者故意、明知或輕率地促進或協助兒少性剝削犯罪，二是故意、明知或輕率地託管、儲存兒少性侵害素材（CSAM）或提供給他人。輕率（reckless）在法律上通常指知道有重大風險卻不理會，門檻低於明知。賠償在實際損害與 30 萬美元的法定賠償之間擇一，另可請求律師費，法院也可以加判懲罰性賠償。起訴沒有時效限制，最後通過的文字也可能跟這份文本不同。

條文針對加密另有規定，法院不能只憑下列任何一項就判定業者要負責：使用端對端加密或裝置加密、未持有解密所需的資訊、沒有採取會削弱加密的措施。不過在符合聯邦證據規則的前提下，這些情形仍可以當成證據，用來證明動機、意圖或反駁對方的主張。指控明知或輕率地託管素材的訴訟另列了三項抗辯：知情後在期限內移除、已善意努力但無法移除，以及不損及加密技術就無法移除。抗辯要由業者在審判中以證據優勢證明。

支持方的重點是讓被害人可以直接向平台求償，條文也寫明美國平台對使用者內容的免責規定（《通訊端正法》第 230 條）不能用來限制這類訴訟。超過 100 個打擊兒少剝削與人口販運的組織 10 月底寫信給兩院領袖，要求把法案保留在國防授權法案裡。一個反人口販運非營利組織的政策主管受訪時表示，科技業者不太願意看到任何要求業者正視自身業務問題（包括兒少性剝削）的做法往前推進。共和黨籍提案人的發言人回應媒體時引用一則先前的貼文，寫國會需要通過這項法案，讓父母與被害人有能力追究大型科技公司的責任。

## 導讀觀點 {#perspective}

端對端加密的訊息只在收發雙方的裝置上解開，業者手上只有無法讀取的密文。業者因此無法在伺服器上掃描內容，也無從得知裡面有沒有違法素材。依 EFF 的解讀，爭議在於這類服務是否會因此在「輕率」的標準下被告。

EFF 從上一版法案的輕率標準推論，法院可能判定業者即使不知道素材存在也要為託管素材負責，加密通訊 App 也包括在內。照這個解讀，加密通訊 App 可能因為自己無法讀取的訊息被告，業者也可能為了掃描私人訊息而削弱或放棄加密。ACLU 與 CDT 在 2025 年 6 月也曾跟 EFF 一起去信表達疑慮。提案的條文則明定，使用加密不能單獨成為判定責任的理由。

依 EFF 的文章，技術上無法移除的抗辯保護不足，因為業者要到被起訴之後才能提出。小型服務尤其可能在說明加密之前，就因訴訟費用與聲譽損失而降低保護。支持團體在信中寫道，打開法院的大門能讓被害人透過判決取得正義，共謀的公司也終於會改變行為。

EFF 主張國會不該通過目前的版本，放進國防法案更會大幅限制辯論與修改。民主黨籍的主要共同提案人則在 10 月與 11 月先後表示，歡迎任何讓法案在跛腳會期（期中選舉之後、新國會就任之前）通過的管道，並以保護兒童為由鼓勵國會在會期最後幾天通過國防授權法案。

讀者這一端目前不必調整任何設定。依 EFF 12 月 4 日的文章，國會在 12 月 7 日起的那一週可能表決。屆時可以留意協商版本有沒有收進 STOP CSAM Act，加密的排除與抗辯的文字有沒有改變。如果成為法律，再看提供端對端加密的服務有沒有公告調整加密。

看待 STOP CSAM Act 時，被害人這一端可以問民事訴訟是否能讓求償更容易，以及平台是否會因此更快處理素材。加密這一端可以問無法讀取內容的服務在什麼情況下會被認定輕率，以及只能在審判時提出的抗辯對小型服務的負擔有多大。
