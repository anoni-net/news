"""tools/indexnow_submit.py 的測試。只測不連網的部分：哪些網址要送、送出的內容、金鑰檔。"""

from __future__ import annotations

import sys
from datetime import datetime
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build  # noqa: E402
import indexnow_submit  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures"
BASE = "https://anoni.net/news/"
HOMES = [BASE, BASE + "zh-cn/", BASE + "en/"]


@pytest.fixture
def posts(monkeypatch):
    monkeypatch.setattr(build, "current_time", lambda: datetime(2026, 9, 30, 12, 0, tzinfo=build.TZ))
    return build.load_site(FIXTURES / "posts", build.load_authors(FIXTURES / "authors.yml"),
                           build.AssetStore(FIXTURES / "assets"))


def at(text: str) -> datetime:
    return datetime.fromisoformat(text)


def test_new_posts_in_three_languages_and_homes(posts):
    """9/18 發布的兩篇，三個語系都送，最後加上三個語系的首頁。9/10 那篇已經超過兩天。"""
    urls = indexnow_submit.plan(posts, BASE, at("2026-09-18T12:00:00+08:00"))
    assert len(urls) == 9, urls
    assert urls[-3:] == HOMES
    for slug in ("zkp-age-verification", "layout-stress-test"):
        for lang in ("", "zh-cn/", "en/"):
            assert f"{BASE}{lang}2026/09/{slug}/" in urls
    assert not any("age-verification-roundup" in url for url in urls)


def test_scheduled_posts_are_not_sent(posts):
    assert indexnow_submit.plan(posts, BASE, at("2026-09-17T23:00:00+08:00")) == []


def test_updated_posts_are_sent_without_homes(posts):
    """9/20 更正的那篇在發布滿兩天之後仍然要送，首頁沒有新文章，不送。"""
    urls = indexnow_submit.plan(posts, BASE, at("2026-09-21T12:00:00+08:00"))
    assert sorted(urls) == sorted(f"{BASE}{lang}2026/09/layout-stress-test/" for lang in ("", "zh-cn/", "en/"))
    assert indexnow_submit.plan(posts, BASE, at("2026-09-23T00:00:01+08:00")) == []


def test_payload():
    body = indexnow_submit.payload([BASE], "abc123", BASE)
    assert body == {"host": "anoni.net", "key": "abc123", "keyLocation": "https://anoni.net/news/abc123.txt",
                    "urlList": [BASE]}


def test_key_file_only_on_clearnet(tmp_path, monkeypatch):
    """金鑰檔放在 clearnet 的根目錄，內容就是金鑰。onion 與 ipfs 不放。"""
    monkeypatch.setattr(build, "current_time", lambda: datetime(2026, 9, 30, 12, 0, tzinfo=build.TZ))
    config, _ = build.load_config(ROOT / "site.toml")
    key = config["indexnow"]["key"]
    targets, _, _ = build.build(FIXTURES / "posts", tmp_path)
    assert (targets["clearnet"].out / f"{key}.txt").read_text(encoding="utf-8") == key
    assert not (targets["onion"].out / f"{key}.txt").exists()
    assert not (targets["ipfs"].out / f"{key}.txt").exists()


class FakeResponse:
    def __init__(self, body: bytes, status: int = 200):
        self.body, self.status = body, status

    def read(self) -> bytes:
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


def test_key_live_checks_the_content(monkeypatch):
    """金鑰檔要回應 200 而且內容等於金鑰，讀到別的內容（例如 404 頁的快取）不算上線。"""
    import urllib.error
    monkeypatch.setattr(indexnow_submit.urllib.request, "urlopen", lambda req, timeout: FakeResponse(b"abc123\n"))
    assert indexnow_submit.key_live("abc123", BASE)
    monkeypatch.setattr(indexnow_submit.urllib.request, "urlopen", lambda req, timeout: FakeResponse(b"<html>"))
    assert not indexnow_submit.key_live("abc123", BASE)

    def not_found(req, timeout):
        raise urllib.error.HTTPError(req.full_url, 404, "Not Found", {}, None)
    monkeypatch.setattr(indexnow_submit.urllib.request, "urlopen", not_found)
    assert not indexnow_submit.key_live("abc123", BASE)
