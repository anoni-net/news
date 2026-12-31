#!/bin/sh
# 從 tools/bluesky_banner.html 產生 Bluesky 帳號的橫幅 tools/bluesky_banner.png（3000×1000）。
# 需要 Chrome。產生之後照 SPEC.md「Bluesky」更新到帳號上。
set -eu
cd "$(dirname "$0")/.."
"${CHROME:-google-chrome}" --headless=new --no-sandbox --disable-gpu --hide-scrollbars --password-store=basic \
  --window-size=3000,1000 --screenshot="$PWD/tools/bluesky_banner.png" "file://$PWD/tools/bluesky_banner.html"
