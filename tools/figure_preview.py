"""畫圖解時的預覽：三個語系的截圖、文字重疊的檢查，以及盲測用的無標題版本。流程見 guides/figures.md。

    uv run tools/figure_preview.py posts/2026-12-24-icloud-private-relay-ios-27-3.md

只畫圖解這一塊，不建置整個網站。輸出在 .cache/figures/<檔名>/：
- sheet.png：三個語系的手機寬度，加上 zh-TW 的深色模式與列印
- blind.png：zh-TW，沒有標題，盲測時只給這一張
文字超出圖框、互相重疊、壓到圖示，或線上的小圖示貼近一端時列出來，並以 1 結束。
"""
from __future__ import annotations

import asyncio
import base64
import io
import json
import sys
import tempfile
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import build  # noqa: E402
import figures  # noqa: E402
import layout_check  # noqa: E402

OVERLAPS = """(() => {
  const art = document.querySelector(".diagram__art"), frame = art.getBoundingClientRect(), found = [];
  const box = e => e.getBoundingClientRect();
  const hit = (a, b, gap) => a.left < b.right - 1 && b.left < a.right - 1 && a.top < b.bottom - gap && b.top < a.bottom - gap;
  const texts = [...art.querySelectorAll("text")];
  texts.forEach((t, i) => {
    const r = box(t);
    if (r.left < frame.left - 1 || r.right > frame.right + 1 || r.top < frame.top - 1 || r.bottom > frame.bottom + 1)
      found.push("超出圖框：" + t.textContent);
    // 同一個標籤折成兩行時行距比字框小，不算重疊
    texts.slice(i + 1).forEach(o => {
      const twoLines = o === t.nextElementSibling && o.getAttribute("x") === t.getAttribute("x");
      if (!twoLines && hit(r, box(o), 3)) found.push("重疊：" + t.textContent + "、" + o.textContent);
    });
    art.querySelectorAll(".d-node").forEach(n => { if (hit(r, box(n), 4)) found.push("壓到圖示：" + t.textContent); });
  });
  // 線上的小圖示離兩端的圖框太近，看起來像黏在一邊。刻意疊在圖示角落的不算
  const unit = frame.width / 360;
  art.querySelectorAll(".d-badge").forEach(b => {
    const r = box(b);
    art.querySelectorAll(".d-node, .d-box").forEach(n => {
      const q = box(n);
      const gap = Math.hypot(Math.max(q.left - r.right, r.left - q.right, 0), Math.max(q.top - r.bottom, r.top - q.bottom, 0)) / unit;
      if (gap > 0 && gap < 8) found.push("線上的圖示離圖框太近，只有 " + gap.toFixed(1) + "，要 8 以上");
    });
  });
  return found;
})()"""


def markup(path: Path) -> tuple[dict[str, str], list[str]]:
    """三個語系的圖解 HTML 與問題。缺少的語系略過，先畫 zh-TW 時也能預覽。"""
    pages, problems = {}, []
    source = figures.Figure(ROOT / "figures" / f"{path.stem}.xml", build.icon_path)
    problems += source.problems
    for lang in build.LANGS:
        post = build.lang_dir(ROOT / "posts", lang) / path.name
        block = figures.BLOCK_RE.search(post.read_text(encoding="utf-8")) if post.exists() else None
        if not block:
            continue
        where = str(post.relative_to(ROOT))
        title, alt, labels, found = figures.parse_block(block["title"], block["body"], lang.code == "en", where)
        if set(labels) != set(source.labels):
            found.append(f"{where}：標籤跟構圖檔不同，多了 {sorted(set(labels) - set(source.labels))}，"
                         f"少了 {sorted(set(source.labels) - set(labels))}")
        problems += found
        if not found and not source.problems:
            css = (ROOT / "static" / "css" / "news.css").as_uri()
            pages[lang.code] = (f'<!doctype html><html lang="{lang.html}"><meta charset="utf-8">'
                                f'<meta name="viewport" content="width=device-width"><link rel="stylesheet" href="{css}">'
                                f'<body><div class="content" style="padding:1rem">{figures.render(title, alt, source.svg(labels))}'
                                "</div>")
    return pages, problems


async def shoot(ws_url: str, pages: dict[str, str], tmp: Path) -> tuple[list[Image.Image], Image.Image, list[str]]:
    import websockets
    async with websockets.connect(ws_url, max_size=None) as ws:
        counter = 0

        async def call(method, **params):
            nonlocal counter
            counter += 1
            await ws.send(json.dumps({"id": counter, "method": method, "params": params}))
            while True:
                reply = json.loads(await ws.recv())
                if reply.get("id") == counter:
                    if "error" in reply:
                        raise RuntimeError(f"{method}：{reply['error']}")
                    return reply.get("result", {})

        async def evaluate(expression):
            result = await call("Runtime.evaluate", expression=expression, returnByValue=True, awaitPromise=True)
            return result["result"].get("value")

        async def picture():
            x, y, w, h = await evaluate("(() => { const r = document.querySelector('.content').getBoundingClientRect();"
                                        " return [r.x, r.y, r.width, r.height]; })()")
            shot = await call("Page.captureScreenshot", format="png", captureBeyondViewport=True,
                              clip={"x": x, "y": y, "width": w, "height": h, "scale": 1})
            return Image.open(io.BytesIO(base64.b64decode(shot["data"]))).convert("RGB")

        await call("Page.enable")
        images, problems, blind = [], [], None
        views = [(code, "", "light") for code in pages] + [("zh-TW", "", "dark"), ("zh-TW", "print", "light")]
        for code, media, scheme in views:
            if code not in pages:
                continue
            page = tmp / f"{code}.html"
            page.write_text(pages[code], encoding="utf-8")
            await call("Emulation.setDeviceMetricsOverride", width=390, height=700, deviceScaleFactor=2, mobile=True)
            await call("Emulation.setEmulatedMedia", media=media, features=[{"name": "prefers-color-scheme", "value": scheme}])
            await call("Page.navigate", url=page.as_uri())
            for _ in range(50):
                if await evaluate("document.readyState === 'complete' && !!document.querySelector('.diagram__art')"):
                    break
                await asyncio.sleep(0.1)
            images.append(await picture())
            if scheme == "light" and not media:
                problems += [f"{code}：{item}" for item in await evaluate(OVERLAPS)]
                if code == "zh-TW":
                    await evaluate("document.querySelector('figcaption').remove()")
                    blind = await picture()
        return images, blind, problems


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    path = Path(sys.argv[1])
    pages, problems = markup(path)
    if problems or not pages:
        print("\n".join(problems) or f"{path} 沒有 :::figure")
        return 1
    chrome = layout_check.find_chrome()
    if not chrome:
        print("找不到 Chrome，無法預覽")
        return 1
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        process, ws_url = layout_check.launch(chrome, Path(tmp) / "profile")
        try:
            images, blind, problems = asyncio.run(asyncio.wait_for(shoot(ws_url, pages, Path(tmp)), 50))
        finally:
            process.terminate()
            process.wait(timeout=10)
    out = ROOT / ".cache" / "figures" / path.stem
    out.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGB", (sum(i.width + 24 for i in images) + 24, max(i.height for i in images) + 48), (140, 140, 140))
    left = 24
    for image in images:
        sheet.paste(image, (left, 24))
        left += image.width + 24
    sheet.save(out / "sheet.png")
    if blind:
        blind.save(out / "blind.png")
    print("\n".join(problems) if problems else "文字沒有重疊或超出圖框，線上的圖示間距正常")
    print(f"預覽：{out / 'sheet.png'}\n盲測：{out / 'blind.png'}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
