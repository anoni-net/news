---
title: 家人之間確認身分的固定暗號與共用驗證碼
description: AI 能模仿親人的聲音之後，一位部落客提議全家共用一組會變動的驗證碼，通話時兩邊各念一半。FBI 與刑事局建議的是固定暗號。兩種做法都只能證明對方知道約好的秘密，答不出或覺得不對勁時，先掛斷再改撥原本的號碼或問其他家人。
date: 2026-12-07T00:05:00+08:00
slug: family-safe-word
categories: [security]
sources:
  - title: Your family should have a shared two-factor authentication code
    url: https://shkspr.mobi/blog/2026/11/your-family-should-have-a-shared-two-factor-authentication-code/
    publisher: shkspr.mobi
    date: 2026-11-29
  - title: Criminals Use Generative Artificial Intelligence to Facilitate Financial Fraud
    url: https://www.ic3.gov/PSA/2024/PSA241203
    publisher: FBI IC3
    date: 2024-12-03
  - title: "兒子來電稱因換手機號碼要重加LINE?小心AI世代「猜猜我是誰」詐騙老哏"
    url: https://www.moi.gov.tw/News_Content.aspx?n=4&s=330123
    publisher: 內政部
    date: 2025-07-20
  - title: AI voice scams are on the rise. Here's how to protect yourself.
    url: https://www.cbsnews.com/news/elder-scams-family-safe-word
    publisher: CBS News
    date: 2024-12-16
  - title: "TOTP: Time-Based One-Time Password Algorithm"
    url: https://www.rfc-editor.org/rfc/rfc6238.txt
    publisher: IETF
  - title: Aegis v3.4.3
    url: https://github.com/beemdevelopment/Aegis/releases/tag/v3.4.3
    publisher: GitHub
    date: 2026-09-06
  - title: 2FAS Android 6.1.0
    url: https://github.com/twofas/2fas-android/releases/tag/6.1.0
    publisher: GitHub
    date: 2026-10-19
  - title: 2FAS iOS 6.0.1
    url: https://github.com/twofas/2fas-ios/releases/tag/vv6.0.1
    publisher: GitHub
    date: 2026-10-22
authors:
  - anoni-net
related:
  - title: 密碼管理器入門
    url: https://anoni.net/docs/tools/password-manager/
---

接到家人說換了手機號碼、急著要錢的電話，聲音聽起來像家人，已經不足以證明是本人。FBI 網路犯罪申訴中心（IC3）的公告裡寫，詐騙者會用生成式 AI 製作親人聲音的短片段，冒充陷入危機的親屬要求匯款或贖金。FBI 建議與家人約好一個秘密的字詞或句子，刑事警察局（刑事局）也提醒平時應與親友建立「通關密語」。一位部落客則提議全家共用一組會變動的驗證碼，通話時兩邊各念出一半，前提是每個人先在手機裝好產生登入驗證碼的驗證器 app。

這位部落客小時候家裡也有一組只在緊急時使用的密語，他提到人會忘記，密語也可能被陌生人偷聽或被信任的朋友洩漏。作者因此提議改用 TOTP（以時間計算的一次性密碼），也就是驗證器 app 上每 30 秒換一次、平常用來登入網站的那組數字。全家人用各自的驗證器 app 掃描同一個 QR code，裡面存著全家共用的一把密鑰，每支手機都用這把密鑰與當下的時間算出同一組六位數字。產生 QR code 的網頁是作者自己寫的，依他的說明只在瀏覽器裡執行、不送出任何資料。

要確認對方身分時，先請對方念出當下這組碼的前三位，對方再反過來請你念後三位。作者要求雙向確認，是因為詐騙者不知道正確的碼，也能隨口宣稱對方答對了。兩邊各念一半，雙向確認就能用同一組碼完成，不必等 30 秒後的下一組。代價是三位數只有 1,000 種可能，詐騙者有千分之一的機率猜中，作者認為這個風險可以接受。

:::figure 全家共用驗證碼的雙向確認
每支手機用全家共用的密鑰與當下的時間算出同一組六位數字。先請對方念前三位，你再念後三位，兩邊都能確認對方知道同一組碼。
- `key` 共用密鑰
- `you` 你
- `family` 家人
- `first` 先念共用碼前三位
- `last` 再念後三位
:::

作者列出的限制裡，手機被偷、被解鎖或被入侵時，取得手機的人能念出正確的碼。作者的說法是這時驗證到了碼，沒有驗證到人。有人脅迫家人，或有人躲在兩人中間轉述雙方念的數字時，這套做法也擋不住。

:::figure 答不出暗號時的掛斷與查證
對方答不出暗號或你覺得不對勁時，先掛斷，再改撥原本的號碼或問其他家人。對方答對了，也只證明對方知道約好的秘密。
- `you` 你
- `wrong` 對方答不出暗號
- `hangup` 先掛斷
- `number` 改撥原號碼
- `others` 問其他家人
- `right` 對方答對暗號
- `secret` 只證明知道暗號
:::

## 導讀觀點 {#perspective}

兩種做法都改用對方是否知道一個事先約好的秘密來確認身分，不再靠聲音判斷。作者列的脅迫與中間人轉述，換成固定暗號也一樣擋不住。固定暗號說出口一次，聽到的人之後都能再用。CBS 新聞引述身分盜竊資源中心（Identity Theft Resource Center）執行長的說法，曾有受害者在對方開口前自己先說出暗號。

TOTP 的碼每 30 秒換一次，說出口的數字在下一組出現後就失效，被偷聽或自己先說出口的影響比較小。密鑰則存在每個家人的手機裡，共用的家人越多，其中一支被偷或被解鎖的機會也越大。作者提到用平常的驗證器 app 就可以掃描，原始碼公開在 GitHub 的有 Android 的 Aegis，以及 Android 與 iOS 都有的 2FAS。

作者也提到，全家共用同一把密鑰時，兄弟也能冒充姊妹。每個人各設一組可以避免，只是家人多時可能要花不少工夫。

家裡有長輩或容易分心的孩子時，可以先約好一句固定暗號，作者也提醒要把確認變成平常通話的習慣。依 CBS 報導的提醒，也要讓家人知道暗號由對方先說，自己不先說出口。想要每次都不同的碼，就讓全家在各自的手機裝好驗證器 app、聚在一起掃描同一個 QR code，門檻是每個人都要會打開 app 找到那組數字。

接到親人聲稱換號碼、要求匯款的訊息時，刑事局建議改用舊手機號碼或聯絡其他親友再次確認。通話中覺得不對勁就先掛斷，在台灣可以撥 165 反詐騙諮詢專線查證。對方答不出暗號時，也可以先掛斷，再改撥原本的號碼或問其他家人。家人真的遺失手機、原本的號碼聯絡不到人時，詢問其他家人仍然可行，也不需要事先約定。
