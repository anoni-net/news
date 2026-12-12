---
title: 泰國反對黨領袖 iPhone 上的 Paragon 間諜軟體與五次入侵
description: Citizen Lab 12 月 10 日公布，泰國反對黨領袖的 iPhone 被 Paragon 的間諜軟體入侵，間諜軟體的部分功能設定成在重新開機與 iOS 更新之後繼續運作。多數人從未成為這類攻擊的目標，收到 Apple 威脅通知的人可以開啟封閉模式並尋求專業協助。
date: 2026-12-17T00:00:00+08:00
slug: paragon-thailand-spyware
categories: [surveillance]
regions: [TH]
sources:
  - title: Thai Opposition Leader Hacked With Paragon Spyware During 2026 Elections
    url: https://citizenlab.ca/research/thai-opposition-leader-hacked-with-paragon-spyware-during-2026-elections/
    publisher: The Citizen Lab
    date: 2026-12-10
  - title: "Researchers find novel Paragon spyware allowing unique ‘persistent’ snooping"
    url: https://therecord.media/researchers-find-novel-paragon-spyware-persistent-snooping-thailand
    publisher: The Record
    date: 2026-12-10
  - title: '"Paragon Solutions" ผู้ผลิตสปายแวร์ตัวล่าสุดที่ใช้เจาะข้อมูลผู้นำฝ่ายค้าน'
    url: https://www.ilaw.or.th/articles/60206
    publisher: iLaw
    date: 2026-12-10
  - title: Italian prosecutors confirm journalist was hacked with Paragon spyware
    url: https://techcrunch.com/2026/03/05/italian-prosecutors-confirm-journalist-was-hacked-with-paragon-spyware/
    publisher: TechCrunch
    date: 2026-03-05
  - title: About Apple threat notifications and protecting against mercenary spyware
    url: https://support.apple.com/en-us/102174
    publisher: Apple
    date: 2026-08-13
  - title: About Lockdown Mode
    url: https://support.apple.com/en-us/105120
    publisher: Apple
    date: 2026-09-14
  - title: 關於「封閉模式」
    url: https://support.apple.com/zh-tw/105120
    publisher: Apple
    date: 2026-09-18
  - title: Digital Security Helpline
    url: https://www.accessnow.org/help/
    publisher: Access Now
  - title: mvt-project/mvt
    url: https://github.com/mvt-project/mvt
    publisher: GitHub
watch:
  - date: 2027-01-12
    note: Citizen Lab 是否補充調查結果，例如最初入侵用的 Apple 服務與攻擊者的身分，Apple 是否公布對應的漏洞編號
authors:
  - anoni-net
related:
  - title: 惡意軟體的防範與處理
    url: https://anoni.net/docs/tools/malware/
  - title: 手機隱私設定逐步指引
    url: https://anoni.net/docs/tools/phone-privacy-settings/
---

擔心手機被裝了間諜軟體時，最常聽到的建議是更新系統、重新開機。多倫多大學的研究機構 Citizen Lab 在 12 月 10 日公布，泰國反對黨領袖的 iPhone 在 2026 年被間諜軟體公司 Paragon 的產品入侵，外傳訊息等部分功能設定成在重新開機與 iOS 更新之後繼續運作。Apple 的說明頁寫多數人從未成為這類攻擊的目標，iPhone 的封閉模式（Lockdown Mode，iOS 16 起提供的強化防護）是為因身分或工作而可能被個別鎖定的極少數人設計。其他人仍應持續更新系統，更新會修補攻擊者用來入侵的已知漏洞。

當事人的手機在 2 月大選前後被入侵兩次，之後到 6 月又有三次，時間都貼近選舉、國會開議這類政治時刻。Citizen Lab 研判 2 月最初的入侵經由一項 Apple 的服務，Apple 之後的修改已經緩解了這條入侵途徑。Citizen Lab 應當事人的要求分析手機，並在他同意之後公開結果。

3 月到 6 月的三次入侵，都利用了 2 月的感染在作業系統檔案裡留下的改動。報告的解讀是，間諜軟體可能修改了作業系統，方便日後再次入侵。Citizen Lab 也研判，攻擊者可能從 2 月起一直對手機保有某種程度的存取，直到 Citizen Lab 在 11 月開始收集鑑識資料為止。收集之後，手機也可能仍在感染。

Citizen Lab 不指認是哪一個 Paragon 客戶發動攻擊。辨識這次感染的跡象，先前在義大利的案件裡已經被 Citizen Lab 判定出自 Paragon。Paragon 的母公司 RedLattice，沒有回覆 The Record 的詢問。

## 導讀觀點 {#perspective}

系統更新修補攻擊者用來進入手機的漏洞，重新開機則會清掉只在記憶體裡執行的程式。從報告的描述來看，Paragon 的間諜軟體有部分功能設定成在這兩個步驟之後繼續運作。所以更新能補上入口，已經留在手機上的部分卻可能還在。數位權利組織 Access Now 的法律顧問向 The Record 表示，這些常見做法可能不足以清除 Paragon 的間諜軟體，報告本身則沒有對手機能否清除下結論。

Paragon 的間諜軟體能利用 iOS 內建的功能，持續上傳通話紀錄與端對端加密通訊軟體的訊息。端對端加密保護的是傳送途中的訊息，訊息到了手機上就會解密顯示。手機本身被入侵時，間諜軟體可以在這一端讀取內容。

Apple 的威脅通知是個別使用者被這類間諜軟體鎖定時發出的警示，不會要求點任何連結。說明頁列出的步驟包括開啟封閉模式，以及向 Access Now 全年無休的數位安全求助專線尋求協助。開啟封閉模式之後多數訊息附件會被擋下、部分網站可能無法正常運作，但能否防住這次的攻擊，到我們查證的 12 月 12 日還沒有公開的資料。Access Now 的專線支援十種語言，其中沒有中文，需要改用英文或其他支援的語言聯絡。

國際特赦組織的 Security Lab 發布的鑑識工具 MVT（Mobile Verification Toolkit），用來在當事人同意下檢查手機上有沒有已知間諜軟體的跡象。MVT 的說明裡也寫到，只靠公開的入侵跡象無法判定一支手機是乾淨的。自行掃描沒有發現異狀，不代表手機沒有被入侵。

Citizen Lab 的調查到 12 月 10 日仍在進行。之後若 Apple 在 iOS 更新的說明裡列出對應的漏洞，讀者可以對照自己手機的版本。
