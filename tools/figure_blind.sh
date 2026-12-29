#!/usr/bin/env bash
# 圖解的盲測：找一位沒有專案背景的模擬讀者看圖，見 guides/figures.md「流程」。
#
#   tools/figure_blind.sh .cache/figures/<檔名>/blind.png ...
#
# 圖複製到空資料夾、換成看不出主題的檔名，再用 Claude Code 另開一段不載入專案設定的對話。
# 不要改用子代理：子代理帶著 CLAUDE.md 與記憶，檔名也透露主題，2026-12-29 就這樣測錯過。
# 好幾張時同時執行，一張約 20 秒。
set -uo pipefail

if [[ $# -eq 0 ]]; then
  echo "用法：tools/figure_blind.sh <blind.png> ..." >&2
  exit 2
fi

ASK='用 Read 打開目前資料夾的 a.png。你是一位關心隱私、不寫程式的台灣讀者，這張圖從一篇新聞裡單獨拿出來，沒有標題也沒有內文。用正體中文回答，每題一句話，不要客氣，也不要猜作者的用意：1. 這張圖想說什麼，看不懂就直說 2. 第一眼看到哪裡 3. 看完之後你會怎麼做，或怎麼想 4. 哪個圖示、線條或文字會誤會成別的意思，沒有就寫沒有'
DIR=$(mktemp -d)
trap 'rm -rf "$DIR"' EXIT

n=0
for image in "$@"; do
  n=$((n + 1))
  mkdir "$DIR/$n"
  cp "$image" "$DIR/$n/a.png" || exit 1
  (cd "$DIR/$n" && timeout 120 claude -p "$ASK" --model sonnet --tools Read --allowedTools Read --strict-mcp-config \
    --setting-sources "" --max-turns 4 --no-session-persistence < /dev/null > answer.txt 2>&1) &
done
wait

n=0
for image in "$@"; do
  n=$((n + 1))
  echo "== $image"
  cat "$DIR/$n/answer.txt"
done
