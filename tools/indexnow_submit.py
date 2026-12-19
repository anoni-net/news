"""新文章上線後通知 IndexNow，讓 Bing 這類搜尋引擎早點來檢索。規則見 SPEC.md「IndexNow」。

    uv run tools/indexnow_submit.py --dry-run                              # 列出這一輪會送出的網址，不連網
    uv run tools/indexnow_submit.py --dry-run --now 2026-12-20T00:10:00+08:00
    uv run tools/indexnow_submit.py                                        # 實際送出，deploy workflow 用

送出兩天內發布或更正的導讀，三個語系都送，有新文章時連同三個語系的首頁。deploy workflow 只在
build 分支有新的 commit 時執行，同一篇在兩天內最多送出幾次。送出前確認金鑰檔與網址都已經上線，
還沒上線的略過，留給下一次重建。IndexNow 的搜尋引擎彼此共用收到的網址，送到 api.indexnow.org 一處就好。
Google 不參與 IndexNow。
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

ENDPOINT = "https://api.indexnow.org/indexnow"
# 跟 News sitemap 相同的範圍：兩天內發布或更正的導讀
WINDOW = timedelta(days=2)
# 等文章上線：m6 每 5 分鐘拉一次，Cloudflare 快取 5 分鐘
LIVE_WAIT = timedelta(minutes=15)
LIVE_INTERVAL = 30
USER_AGENT = "anoni-net-news-indexnow/1 (+https://anoni.net/news/)"


def recent(when: datetime | None, now: datetime) -> bool:
    return when is not None and now - WINDOW <= when <= now


def plan(posts: list[build.Post], base_url: str, now: datetime) -> list[str]:
    """這一輪要送出的網址，posts 是 zh-TW 的文章。新文章在前，有新文章時最後加上三個語系的首頁。"""
    urls = []
    new_post = False
    for post in sorted(posts, key=lambda p: (p.created, p.slug), reverse=True):
        if post.created > now:
            continue  # 排程中
        created, updated = recent(post.created, now), recent(post.updated, now)
        if not (created or updated):
            continue
        new_post = new_post or created
        for version in [post] + [v for code, v in post.translations.items() if v is not post]:
            url = base_url + version.rel
            if url not in urls:
                urls.append(url)
    if new_post:
        urls += [base_url + lang.path for lang in build.LANGS]
    return urls


def payload(urls: list[str], key: str, base_url: str) -> dict:
    host = urllib.parse.urlparse(base_url).netloc
    return {"host": host, "key": key, "keyLocation": f"{base_url}{key}.txt", "urlList": urls}


def is_live(url: str) -> bool:
    """網址在 clearnet 回應 200。加上 query 避開 Cloudflare 快取的舊結果。"""
    try:
        req = urllib.request.Request(f"{url}?indexnow-live={int(time.time())}", headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status == 200
    except urllib.error.URLError:
        return False


def key_live(key: str, base_url: str) -> bool:
    """金鑰檔已經上線、內容等於金鑰。搜尋引擎收到網址後會來讀它，讀不到就不採信這一次的送出。"""
    try:
        req = urllib.request.Request(f"{base_url}{key}.txt?indexnow-live={int(time.time())}",
                                     headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status == 200 and resp.read().decode("utf-8").strip() == key
    except (urllib.error.URLError, UnicodeDecodeError):
        return False


def wait_key(key: str, base_url: str) -> bool:
    deadline = time.monotonic() + LIVE_WAIT.total_seconds()
    while not key_live(key, base_url):
        if time.monotonic() > deadline:
            return False
        time.sleep(LIVE_INTERVAL)
    return True


def live_urls(urls: list[str]) -> list[str]:
    """等最新的一篇上線（最多 LIVE_WAIT），之後每個網址各確認一次。"""
    deadline = time.monotonic() + LIVE_WAIT.total_seconds()
    while not is_live(urls[0]) and time.monotonic() < deadline:
        time.sleep(LIVE_INTERVAL)
    return [url for url in urls if is_live(url)]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="列出這一輪會送出的網址，不連網")
    parser.add_argument("--now", help="當下的時間（ISO 8601），預設是現在")
    args = parser.parse_args()

    config, targets = build.load_config(ROOT / "site.toml")
    if "indexnow" not in config:
        print("site.toml 沒有 [indexnow]，略過")
        return 0
    key = config["indexnow"]["key"]
    base_url = targets["clearnet"].base_url
    now = datetime.fromisoformat(args.now) if args.now else build.current_time()
    build.current_time = lambda: now  # 排程中的判斷跟著 --now
    posts = build.load_site(ROOT / "posts", build.load_authors(ROOT / "authors.yml"))
    urls = plan(posts, base_url, now)
    print(f"IndexNow：{now:%Y-%m-%d %H:%M} 兩天內發布或更正的網址 {len(urls)} 個")
    if args.dry_run or not urls:
        for url in urls:
            print(f"  {url}")
        return 0

    if not wait_key(key, base_url):
        print(f"略過：{base_url}{key}.txt 還沒上線或內容不符，下一次重建再送")
        return 0
    live = live_urls(urls)
    for url in sorted(set(urls) - set(live)):
        print(f"略過 {url}：還沒上線，下一次重建再送")
    if not live:
        return 0
    body = json.dumps(payload(live, key, base_url)).encode("utf-8")
    req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            print(f"送出 {len(live)} 個網址：HTTP {resp.status}")
    except urllib.error.HTTPError as error:
        # 403：金鑰檔讀不到或內容不符。422：網址不在金鑰檔的範圍。429：送太多次
        print(f"送出失敗：HTTP {error.code} {error.read()[:200]!r}")
        return 1
    except urllib.error.URLError as error:
        print(f"送出失敗：{error}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
