"""新文章上線時，在 Bluesky 的 @news.anoni.net 發一則貼文。規則見 SPEC.md「Bluesky」。

    uv run tools/bluesky_post.py --dry-run                              # 列出這一輪會發的貼文，不登入也不發文
    uv run tools/bluesky_post.py --dry-run --now 2026-10-05T07:10:00+08:00  # 預覽某個時間點會發什麼
    BLUESKY_APP_PASSWORD=<app password> uv run tools/bluesky_post.py    # 實際發文，deploy workflow 用

只處理已經發布、發布時間在 24 小時內的文章，zh-TW 與 en 各一則。帳號上已經有同一篇文章的貼文就略過，
帳號自己的貼文紀錄就是狀態，repo 裡不另存。發文前確認 clearnet 的文章網址回應 200，還沒上線就跳過，
下一輪重建時再試。

社群首頁（anoni.net）新上線的文章與社群動態也在這裡發，從 sitemap 與頁面的 datePublished 找出來。
活動頁沒有發布日期，提醒貼文寫在 bluesky_extra.toml，時間到了自動發。
"""

from __future__ import annotations

import argparse
import html.parser
import json
import os
import re
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402

# 發文的語系與貼文的 langs。zh-CN 不發，bsky.app 在中國大陸被封鎖
LANG_TAGS = {"zh-TW": "zh", "en": "en"}
# 只發這段時間內發布的文章，剛開始自動發文時不會把過去的文章一次補發
WINDOW = timedelta(hours=24)
# Bluesky 一則貼文的上限是 300 個字元（grapheme）。中文一個字就是一個，用字元數算不會超過
MAX_TEXT = 300
# 一則最多幾個 hashtag。多了像廣告，動態牆的過濾條件也常擋掉標籤太多的貼文
MAX_TAGS = 2
UTM = "utm_source=bluesky&utm_medium=social"
# 社群首頁的 sitemap，只看正體中文與英文的文章與社群動態
COMMUNITY_SITEMAP = "https://anoni.net/sitemap.xml"
COMMUNITY_PAGE_RE = re.compile(r"^https://anoni\.net/(en/)?(?:articles|updates)/.+/$")
# 社群首頁只寫日期、不寫時間，合併的時間可能晚一兩天，留三天
COMMUNITY_WINDOW = timedelta(days=3)
EXTRA_PATH = ROOT / "bluesky_extra.toml"
# 等文章上線：m6 每 5 分鐘拉一次，Cloudflare 快取 5 分鐘
LIVE_WAIT = timedelta(minutes=15)
LIVE_INTERVAL = 30
USER_AGENT = "anoni-net-news-bluesky/1 (+https://anoni.net/news/)"
IMAGE_TYPES = {".png": "image/png", ".webp": "image/webp", ".jpg": "image/jpeg", ".jpeg": "image/jpeg"}


@dataclass
class Item:
    """這一輪要發（或已經發過）的一則貼文。"""
    where: str        # 給紀錄看的來源：稿件的檔名，或社群首頁的網址
    title: str
    description: str
    tag: str
    url: str          # 文章的 clearnet 網址，不帶 query，用來比對是否發過
    text: str
    thumb: str        # 預覽圖：static/ 底下的檔名，或 assets.anoni.net 的網址
    quote_url: str | None = None  # follows 的前一篇在同語系的網址，找得到它的貼文就引用轉貼
    hashtags: list[str] = field(default_factory=list)  # 寫在 text 最後一行的標籤，不含 #
    post: build.Post | None = None  # 導讀的稿件，社群首頁的頁面沒有

    @property
    def link(self) -> str:
        return f"{self.url}?{UTM}"


def shorten(text: str, limit: int) -> str:
    """取上限內完整的句子。一句都放不下時回空字串，不把句子切一半。"""
    if len(text) <= limit:
        return text
    ends = [m.end() for pattern in (build.EN_SENTENCE_END_RE, build.CJK_SENTENCE_END_RE)
            for m in pattern.finditer(text)]
    return text[:max((end for end in ends if end <= limit), default=0)].rstrip()


def post_text(title: str, descriptions: list[str], hashtags: list[str] = ()) -> str:
    """標題、摘要、hashtag，各空一行。descriptions 依序試，用第一個整段放得下的，
    都放不下時從第一個取放得下的完整句子。"""
    tail = "\n\n" + " ".join(f"#{tag}" for tag in hashtags) if hashtags else ""
    room = MAX_TEXT - len(title) - len(tail) - 2
    if room < -2:
        return title[:MAX_TEXT]
    summary = next((d for d in descriptions if d and len(d) <= room), None)
    if summary is None:
        summary = next((s for d in descriptions if (s := shorten(d, room))), "")
    return title + (f"\n\n{summary}" if summary else "") + tail


def pick_hashtags(config: dict, tag: str, title: str, category: str | None = None) -> list[str]:
    """這則貼文的 hashtag。標題裡的產品名稱優先，其次是分類的標籤，最多 MAX_TAGS 個。
    只有英文加：Bluesky 上依標籤收文的隱私動態牆都是英文的，見 SPEC.md「Bluesky」。"""
    if tag != "en":
        return []
    topics = [name for word, name in config.get("topics", {}).items()
              if re.search(rf"\b{re.escape(word)}\b", title)]
    groups = config.get("hashtags", {})
    return list(dict.fromkeys(topics + groups.get(category, groups.get("default", []))))[:MAX_TAGS]


def hashtag_facets(text: str, hashtags: list[str]) -> list[dict]:
    """hashtag 在貼文裡的位置。Bluesky 用 UTF-8 的位元組計算，不是字元數。
    標籤都在最後一行，從那一行開始找，標題裡剛好有同樣的字也不會標錯。"""
    facets = []
    start = text.rfind("\n") + 1
    for tag in hashtags:
        at = text.find(f"#{tag}", start)
        if at < 0:
            continue
        begin = len(text[:at].encode())
        start = at + len(tag) + 1
        facets.append({
            "index": {"byteStart": begin, "byteEnd": begin + len(f"#{tag}".encode())},
            "features": [{"$type": "app.bsky.richtext.facet#tag", "tag": tag}],
        })
    return facets


def plan(posts: list[build.Post], base_url: str, now: datetime, config: dict | None = None) -> list[Item]:
    """這一輪該發的貼文，由舊到新排，前一篇先發，後續稿才找得到它的貼文。posts 是 zh-TW 的文章。"""
    items = []
    cards = build.load_cards()
    by_stem = {post.path.stem: post for post in posts}
    for post in sorted(posts, key=lambda p: (p.created, p.slug)):
        if post.created > now or now - post.created > WINDOW:
            continue
        for code, tag in LANG_TAGS.items():
            version = post.translations.get(code, post)
            earlier = by_stem.get(post.follows[0]) if post.follows else None
            quote_url = base_url + earlier.translations.get(code, earlier).rel if earlier else None
            hashtags = pick_hashtags(config or {}, tag, version.title, (version.categories or [None])[0])
            items.append(Item(
                where=version.where,
                title=version.title,
                description=version.description,
                tag=tag,
                url=base_url + version.rel,
                text=post_text(version.title, [version.description, version.head_description], hashtags),
                hashtags=hashtags,
                post=version,
                # 預覽圖跟頁面的 og:image 相同：指定的 image、這篇的預覽卡片，都沒有時用全站的預覽圖
                thumb=version.image or build.card_url(build.post_card(version), version.lang, cards) or version.lang.og_image,
                quote_url=quote_url,
            ))
    return items


class PageMeta(html.parser.HTMLParser):
    """頁面的 og:* 與 JSON-LD。"""

    def __init__(self, text: str):
        super().__init__()
        self.og: dict[str, str] = {}
        self._json: list[str] | None = None
        self.published: str | None = None
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "meta" and (values.get("property") or "").startswith("og:"):
            self.og.setdefault(values["property"], values.get("content") or "")
        elif tag == "script" and values.get("type") == "application/ld+json":
            self._json = []

    def handle_data(self, data):
        if self._json is not None:
            self._json.append(data)

    def handle_endtag(self, tag):
        if tag == "script" and self._json is not None:
            data = json.loads("".join(self._json))
            self._json = None
            for node in data.get("@graph", [data]):
                self.published = self.published or node.get("datePublished")


def page_item(url: str, page: PageMeta, config: dict) -> Item:
    """社群首頁的一頁，標題、摘要與預覽圖都取自頁面的 og:*。"""
    tag = "en" if url.startswith("https://anoni.net/en/") else "zh"
    title, description = page.og["og:title"], page.og.get("og:description", "")
    hashtags = pick_hashtags(config, tag, title)
    return Item(where=url, title=title, description=description, tag=tag, url=url,
                text=post_text(title, [description], hashtags), hashtags=hashtags, thumb=page.og["og:image"])


def community_candidates(sitemap: str, now: datetime) -> list[str]:
    """sitemap 裡最近改過的文章與社群動態。改過不代表新發布，還要看頁面的 datePublished。"""
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    since = (now.astimezone(build.TZ) - COMMUNITY_WINDOW).date().isoformat()
    urls = []
    for node in ET.fromstring(sitemap).iter(f"{ns}url"):
        url = node.findtext(f"{ns}loc", "")
        if COMMUNITY_PAGE_RE.match(url) and node.findtext(f"{ns}lastmod", "") >= since:
            urls.append(url)
    return urls


def is_new_page(published: str | None, now: datetime) -> bool:
    if not published:
        return False
    at = datetime.fromisoformat(published)
    at = at if at.tzinfo else at.replace(tzinfo=build.TZ)
    return at <= now and now - at <= COMMUNITY_WINDOW


def load_extra(path: Path, now: datetime) -> list[str]:
    """bluesky_extra.toml 裡時間到了、還在 24 小時內的網址。"""
    if not path.exists():
        return []
    entries = tomllib.loads(path.read_text(encoding="utf-8")).get("post", [])
    return [entry["url"] for entry in entries if timedelta(0) <= now - entry["at"] <= WINDOW]


def strip_query(url: str) -> str:
    return url.split("?", 1)[0].split("#", 1)[0]


def posted_links(records: list[dict]) -> dict[str, dict]:
    """帳號上每則貼文的連結卡片網址（不含 query）對應到貼文的 uri 與 cid。"""
    links = {}
    for record in records:
        embed = record.get("value", {}).get("embed") or {}
        external = embed.get("external") or (embed.get("media") or {}).get("external") or {}
        if external.get("uri"):
            links[strip_query(external["uri"])] = {"uri": record["uri"], "cid": record["cid"]}
    return links


def make_record(item: Item, thumb_blob: dict | None, quote: dict | None, now: datetime) -> dict:
    external = {
        "$type": "app.bsky.embed.external",
        "external": {"uri": item.link, "title": item.title, "description": item.description},
    }
    if thumb_blob:
        external["external"]["thumb"] = thumb_blob
    embed = external
    if quote:
        embed = {
            "$type": "app.bsky.embed.recordWithMedia",
            "record": {"$type": "app.bsky.embed.record", "record": quote},
            "media": external,
        }
    record = {
        "$type": "app.bsky.feed.post",
        "text": item.text,
        "langs": [item.tag],
        "embed": embed,
        "createdAt": now.astimezone(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z"),
    }
    if facets := hashtag_facets(item.text, item.hashtags):
        record["facets"] = facets
    return record


# ---------------------------------------------------------------- 網路

def request(url: str, data: bytes | dict | None = None, token: str | None = None,
            content_type: str = "application/json") -> dict:
    headers = {"User-Agent": USER_AGENT}
    if isinstance(data, dict):
        data = json.dumps(data).encode()
    if data is not None:
        headers["Content-Type"] = content_type
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def fetch_text(url: str) -> str:
    """頁面的內容。加上 query 避開 Cloudflare 快取的舊版。"""
    req = urllib.request.Request(f"{url}?bsky-live={int(time.time())}", headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode()


def community_items(config: dict, now: datetime) -> list[Item]:
    """社群首頁這一輪該發的貼文。讀不到時印出原因、回傳已經找到的，不影響導讀的貼文。"""
    items = []
    try:
        for url in community_candidates(fetch_text(COMMUNITY_SITEMAP), now):
            page = PageMeta(fetch_text(url))
            if is_new_page(page.published, now):
                items.append(page_item(url, page, config))
        for url in load_extra(EXTRA_PATH, now):
            items.append(page_item(url, PageMeta(fetch_text(url)), config))
    except (OSError, ET.ParseError, KeyError, ValueError) as error:
        print(f"讀取社群首頁失敗，這一輪只發找到的 {len(items)} 則：{error!r}")
    return items


def resolve_pds(handle: str) -> tuple[str, str]:
    """帳號名稱 → (DID, PDS 網址)。"""
    did = request("https://public.api.bsky.app/xrpc/com.atproto.identity.resolveHandle?"
                  + urllib.parse.urlencode({"handle": handle}))["did"]
    doc = request(f"https://plc.directory/{did}")
    pds = next(s["serviceEndpoint"] for s in doc["service"] if s["id"] == "#atproto_pds")
    return did, pds


def list_posts(pds: str, did: str) -> list[dict]:
    records, cursor = [], None
    while True:
        query = {"repo": did, "collection": "app.bsky.feed.post", "limit": 100}
        if cursor:
            query["cursor"] = cursor
        page = request(f"{pds}/xrpc/com.atproto.repo.listRecords?" + urllib.parse.urlencode(query))
        records += page.get("records", [])
        cursor = page.get("cursor")
        if not cursor or not page.get("records"):
            return records


def is_live(url: str) -> bool:
    """文章網址在 clearnet 回應 200。加上 query 避開 Cloudflare 快取的舊結果。"""
    try:
        req = urllib.request.Request(f"{url}?bsky-live={int(time.time())}", headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.status == 200
    except urllib.error.URLError:
        return False


def wait_live(url: str) -> bool:
    deadline = time.monotonic() + LIVE_WAIT.total_seconds()
    while True:
        if is_live(url):
            return True
        if time.monotonic() > deadline:
            return False
        time.sleep(LIVE_INTERVAL)


def thumb_bytes(thumb: str) -> tuple[bytes, str]:
    suffix = Path(urllib.parse.urlparse(thumb).path).suffix.lower()
    if thumb.startswith("https://"):
        req = urllib.request.Request(thumb, headers={"User-Agent": USER_AGENT})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return resp.read(), IMAGE_TYPES[suffix]
    return (ROOT / "static" / thumb).read_bytes(), IMAGE_TYPES[suffix]


# ---------------------------------------------------------------- 主程式

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="列出這一輪會發的貼文，不登入也不發文")
    parser.add_argument("--now", help="當下的時間（ISO 8601，例如 2026-10-05T07:10:00+08:00），預設是現在")
    parser.add_argument("--offline", action="store_true", help="跟 --dry-run 一起用，不讀帳號上的貼文紀錄")
    args = parser.parse_args()

    config, targets = build.load_config(ROOT / "site.toml")
    handle = config["bluesky"]["handle"]
    now = datetime.fromisoformat(args.now) if args.now else build.current_time()
    build.current_time = lambda: now  # 排程中的判斷跟著 --now
    posts = build.load_site(ROOT / "posts", build.load_authors(ROOT / "authors.yml"))
    items = plan(posts, targets["clearnet"].base_url, now, config["bluesky"])
    if not args.offline:
        items += community_items(config["bluesky"], now)

    if args.offline and not args.dry_run:
        parser.error("--offline 只能跟 --dry-run 一起用")
    password = os.environ.get("BLUESKY_APP_PASSWORD")
    if not args.dry_run and not password:
        print("沒有設定 BLUESKY_APP_PASSWORD，略過發文")
        return 0

    posted: dict[str, dict] = {}
    if not args.offline:
        did, pds = resolve_pds(handle)
        posted = posted_links(list_posts(pds, did))
    todo = [item for item in items if item.url not in posted]
    print(f"@{handle}：{now:%Y-%m-%d %H:%M} 這一輪範圍內的貼文 {len(items)} 則，已發過 {len(items) - len(todo)} 則，"
          f"這一輪要發 {len(todo)} 則")

    if args.dry_run:
        for item in items:
            state = "已發過" if item.url in posted else "要發"
            quote = item.quote_url and (f"引用 {item.quote_url}" + ("" if item.quote_url in posted or args.offline
                                                                     else "（找不到它的貼文，改發一般貼文）"))
            print(f"\n[{state}] {item.where}（langs={item.tag}，{len(item.text)} 字元）")
            print("  " + item.text.replace("\n", "\n  "))
            print(f"  連結：{item.link}")
            print(f"  預覽圖：{item.thumb}")
            if quote:
                print(f"  {quote}")
        return 0

    session = request(f"{pds}/xrpc/com.atproto.server.createSession", {"identifier": handle, "password": password})
    token = session["accessJwt"]
    failed = 0
    for item in todo:
        if not wait_live(item.url):
            print(f"略過 {item.url}：還沒上線，下一輪再試")
            continue
        try:
            data, mime = thumb_bytes(item.thumb)
            blob = request(f"{pds}/xrpc/com.atproto.repo.uploadBlob", data, token, mime)["blob"]
            quote = posted.get(item.quote_url) if item.quote_url else None
            record = make_record(item, blob, quote, datetime.now(timezone.utc))
            result = request(f"{pds}/xrpc/com.atproto.repo.createRecord",
                             {"repo": did, "collection": "app.bsky.feed.post", "record": record}, token)
        except (urllib.error.URLError, KeyError, OSError) as error:
            print(f"發文失敗 {item.url}：{error}")
            failed += 1
            continue
        # 同一輪裡的後續稿要引用這一則
        posted[item.url] = {"uri": result["uri"], "cid": result["cid"]}
        print(f"已發文 {item.url} → {result['uri']}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
