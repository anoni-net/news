"""把 Bluesky 帳號 @news.anoni.net 的頭像與橫幅換成 tools/ 裡的圖檔。規則見 SPEC.md「Bluesky」。

    uv run tools/bluesky_profile.py --dry-run                            # 比對線上的圖，不登入也不更新
    BLUESKY_APP_PASSWORD=<app password> uv run tools/bluesky_profile.py  # 實際更新，bluesky-profile workflow 用

只上傳跟線上不同的圖，可以重複執行。顯示名稱、簡介等其他欄位照原樣寫回去。
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import os
import sys
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build  # noqa: E402
from bluesky_post import request, resolve_pds  # noqa: E402

# 個人資料的欄位：（名稱，圖檔）
IMAGES = {
    "avatar": ("頭像", ROOT / "tools" / "bluesky_avatar.png"),
    "banner": ("橫幅", ROOT / "tools" / "bluesky_banner.png"),
}
# app.bsky.actor.profile 的 avatar 與 banner 上限相同
MAX_BYTES = 1_000_000
COLLECTION = "app.bsky.actor.profile"


def blob_cid(data: bytes) -> str:
    """檔案在 AT Protocol 的識別碼（CIDv1、raw、sha2-256），用來比對線上的圖是不是同一張。"""
    raw = b"\x01\x55\x12\x20" + hashlib.sha256(data).digest()
    return "b" + base64.b32encode(raw).decode().lower().rstrip("=")


def image_cid(profile: dict, field: str) -> str | None:
    """個人資料裡目前那張圖的識別碼，沒有設定時是 None。"""
    return ((profile.get(field) or {}).get("ref") or {}).get("$link")


def get_profile(pds: str, did: str) -> dict:
    """直接讀 PDS 上的紀錄，不受 public.api.bsky.app 的快取影響。"""
    return request(f"{pds}/xrpc/com.atproto.repo.getRecord?" + urllib.parse.urlencode(
        {"repo": did, "collection": COLLECTION, "rkey": "self"}))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--dry-run", action="store_true", help="只比對線上的圖，不登入也不更新")
    args = parser.parse_args()

    files = {field: path.read_bytes() for field, (_, path) in IMAGES.items()}
    for field, data in files.items():
        if len(data) > MAX_BYTES:
            print(f"{IMAGES[field][1].name} 有 {len(data):,} bytes，超過上限 {MAX_BYTES:,}")
            return 1
    config, _ = build.load_config(ROOT / "site.toml")
    handle = config["bluesky"]["handle"]
    did, pds = resolve_pds(handle)
    current = get_profile(pds, did)
    changed = {}
    for field, data in files.items():
        label, path = IMAGES[field]
        old, new = image_cid(current["value"], field), blob_cid(data)
        if old == new:
            print(f"@{handle} 的{label}已經是 {path.name}")
        else:
            print(f"@{handle} 的{label}：{old or '沒有設定'} → {new}（{len(data):,} bytes）")
            changed[field] = new
    if args.dry_run or not changed:
        return 0

    password = os.environ.get("BLUESKY_APP_PASSWORD")
    if not password:
        print("沒有設定 BLUESKY_APP_PASSWORD，無法更新")
        return 1
    token = request(f"{pds}/xrpc/com.atproto.server.createSession",
                    {"identifier": handle, "password": password})["accessJwt"]
    blobs = {field: request(f"{pds}/xrpc/com.atproto.repo.uploadBlob", files[field], token, "image/png")["blob"]
             for field in changed}
    # putRecord 會覆寫整筆資料，所以帶上原本的欄位。swapRecord 是讀到的版本，中間被別人改過時伺服器會拒絕
    request(f"{pds}/xrpc/com.atproto.repo.putRecord",
            {"repo": did, "collection": COLLECTION, "rkey": "self",
             "record": current["value"] | blobs, "swapRecord": current["cid"]}, token)

    after = get_profile(pds, did)["value"]
    rest = {k: v for k, v in current["value"].items() if k not in changed}
    if any(image_cid(after, field) != new for field, new in changed.items()) \
            or {k: v for k, v in after.items() if k not in changed} != rest:
        print("更新後的資料跟預期不同，請到帳號的個人頁確認")
        return 1
    print("已更新，其他欄位沒有變動")
    return 0


if __name__ == "__main__":
    sys.exit(main())
