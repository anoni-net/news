"""tools/bluesky_avatar.py 的測試，用假的伺服器回應，不連網。"""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import bluesky_avatar  # noqa: E402

DATA = bluesky_avatar.AVATAR.read_bytes()
NEW = bluesky_avatar.blob_cid(DATA)


def blob(cid: str) -> dict:
    return {"$type": "blob", "ref": {"$link": cid}, "mimeType": "image/png", "size": 1}


@pytest.fixture
def server(monkeypatch):
    """帳號上原本是另一張頭像，另外有名稱、簡介與置頂貼文。calls 記下呼叫過的 API。"""
    state = {"calls": [], "put": None, "record": {
        "$type": "app.bsky.actor.profile", "displayName": "名稱", "description": "簡介",
        "pinnedPost": {"uri": "at://a/1", "cid": "c1"}, "avatar": blob("bafkold")}}

    def request(url, data=None, token=None, content_type="application/json"):
        method = url.split("?")[0].rsplit(".", 1)[-1]
        state["calls"].append(method)
        if method == "getRecord":
            return {"cid": "bafyrecord", "value": dict(state["record"])}
        if method == "createSession":
            return {"accessJwt": "token"}
        if method == "uploadBlob":
            return {"blob": blob(bluesky_avatar.blob_cid(data))}
        assert method == "putRecord"
        state["put"] = data
        state["record"] = data["record"]
        return {}

    monkeypatch.setattr(bluesky_avatar, "request", request)
    monkeypatch.setattr(bluesky_avatar, "resolve_pds", lambda handle: ("did:plc:x", "https://pds.example"))
    monkeypatch.setattr(sys, "argv", ["bluesky_avatar.py"])
    monkeypatch.setenv("BLUESKY_APP_PASSWORD", "secret")
    return state


def test_blob_cid():
    """內容是 hello world 的 raw block。算法另外用線上帳號的頭像與橫幅核對過。"""
    assert bluesky_avatar.blob_cid(b"hello world") == "bafkreifzjut3te2nhyekklss27nh3k72ysco7y32koao5eei66wof36n5e"


def test_only_the_avatar_changes(server):
    before = dict(server["record"])
    assert bluesky_avatar.main() == 0
    assert server["put"]["swapRecord"] == "bafyrecord"
    assert server["put"]["record"] == before | {"avatar": blob(NEW)}


def test_skips_when_already_current(server):
    server["record"]["avatar"] = blob(NEW)
    assert bluesky_avatar.main() == 0
    assert server["calls"] == ["getRecord"]


def test_dry_run_does_not_log_in(server, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["bluesky_avatar.py", "--dry-run"])
    assert bluesky_avatar.main() == 0
    assert server["calls"] == ["getRecord"]


def test_fails_without_password(server, monkeypatch):
    monkeypatch.delenv("BLUESKY_APP_PASSWORD")
    assert bluesky_avatar.main() == 1
    assert server["put"] is None
