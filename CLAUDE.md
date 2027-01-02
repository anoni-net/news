@AGENTS.md

## Claude Code 專屬的設定

共用的內容都在上面引入的 `AGENTS.md`，這裡只放 Claude Code 才讀得到的部分。

### `.claude/agents/`

七個 subagent 對應 `guides/ai-workflow.md` 裡的角色。做法與回報格式寫在 `guides/ai-workflow.md`，agent 檔只掛上工具與模型，要調整角色先改那份。`news-reader` 刻意不讀 `AGENTS.md` 與 `guides/`，問題清單在 agent 檔另存一份，改 `guides/posts.md`「模擬讀者」時要一起改。

| agent | 角色 | 模型 | 時機 | 呼叫時要給 |
|---|---|---|---|---|
| `news-research` | 資料蒐集 | Sonnet | 寫稿前 | 題目、原文網址、檔名的 slug、暫定的主線與想帶出的技術或開源專案 |
| `news-writer` | 寫 zh-TW 初稿與 `map.md`，修改審稿意見 | Opus | 資料蒐集之後 | 題目、稿件類型、`/tmp/news-<slug>/` 目錄、檔名與時段、維護者已決定的事 |
| `news-reviewer` | 第一輪審稿 | Opus | zh-TW 的第一輪 | 成稿路徑、稿件類型、`/tmp/news-<slug>/` 目錄、維護者已決定的事 |
| `news-rereviewer` | 第二輪、第三輪 | Sonnet | 之後的兩輪、zh-CN 與 en 的第一輪，以及開 PR 前的寫作風格收尾 | 成稿路徑、稿件類型、第幾輪、前一輪的意見清單、改了什麼、相關副本摘錄。收尾只給三個語系的成稿路徑 |
| `news-reader` | 模擬讀者 | Sonnet | 每篇導讀，第一輪審稿修完之後 | 只給成稿路徑 |
| `news-zhcn` | 寫 zh-CN 版 | Sonnet | zh-TW 審完之後 | zh-TW 成稿路徑、`/tmp/news-<slug>/` 目錄 |
| `news-en` | 寫 en 版 | Opus | zh-TW 審完之後 | zh-TW 成稿路徑、`/tmp/news-<slug>/` 目錄 |

派這些角色時用 agent 名稱，不要用通用的 subagent。通用的 subagent 沒有指定模型時，會沿用主對話的模型。

從工作區或其他目錄開的 session 讀不到這裡的 `.claude/agents/`。這時改用通用的 subagent，明確指定表上的模型，並把對應 agent 檔的內文放進指示，不要另外寫一份更長的指示。

### `.claude/skills/`

五個 skill 對應選題到上線的流程，只寫步驟順序、停點與指示的模板。規則仍在 `guides/`、`SPEC.md` 與維護者工作區的選題規則，要改規則時改那幾份，skill 裡不另外抄。

| skill | 時機 | 產出 |
|---|---|---|
| `news-plan-week` | 每週一次，需要維護者的工作區 | 候選匯入編輯台並回填，維護者選定的七天題目 |
| `news-dispatch-day` | 每個發布日一次，在週規劃的對話裡 | 維護者要求開新的 session 時是一段新的 session，沒有指定時是一個子代理，指示裡只有這一天特有的事 |
| `news-write-day` | 每個發布日一次，在新的對話裡 | 當天全部稿件的 PR，合併與編輯台的狀態 |
| `news-daily-check` | 每天傍晚，由排程在新的 session 執行 | 隔天稿件的重查、可以合併的 PR，以及沒有人接手的工作 |
| `news-recheck` | 上線前一晚，或事件有結果的日期之後 | 有變動的句子與建議改法，或下一次的提醒 |

### 從本 repo 開 session

寫稿從本 repo 的主 clone 開 session，`.claude/agents/` 的七個 agent 與 `.claude/skills/` 才能載入，派出的子代理也只帶本 repo 的說明。每一篇、每一則各開一個分支，從主 clone 開 worktree，起點寫 `origin/main`，例如 `git fetch origin main && git worktree add -b <分支> .claude/worktrees/<分支> origin/main`。`.claude/worktrees/` 已經寫進 `.gitignore`。

### 主對話的工作目錄

session 從 anoni-net/news 的上層目錄或其他 repo 開啟、再進來工作時，盡量不要把主對話的工作目錄切進本 repo 或它的 worktree。Claude Code 在工作目錄改變時會自動載入本檔與它引入的 `AGENTS.md`，之後一直留在對話裡。`guides/` 底下的寫作指南不會自動載入，2026-10 拆檔之前 `AGENTS.md` 約 1.5 萬 token。已載入的內容會走 prompt cache，每回合重讀的成本不高，主要的影響是對話變長、比較早被壓縮。

執行建置、lint 或 `prose_check.py` 時可以用子 shell，例如 `(cd <repo 路徑> && uv run build.py --check)`。讀取子目錄裡的檔案也可能觸發載入，這個做法只能減少，不能保證不載入。

沒有自動載入不代表可以略過規則。寫稿或改規則之前，主對話仍要照 `AGENTS.md` 的索引讀 `guides/` 裡對應的檔案，例如寫導讀先讀 `guides/posts.md` 與 `guides/ai-workflow.md`。直接在本 repo 開 session 的不受影響，本檔與 `AGENTS.md` 開場就會載入。
