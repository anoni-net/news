"""畫圖解時的預覽：三個語系的截圖、文字重疊的檢查，以及盲測用的無標題版本。流程見 guides/figures.md。

    uv run tools/figure_preview.py posts/2026-12-24-icloud-private-relay-ios-27-3.md

只畫圖解這一塊，不建置整個網站。一篇有好幾張時逐張輸出，在 .cache/figures/<構圖檔名>/：
- sheet.png：三個語系的手機寬度，加上 zh-TW 的深色模式與列印
- blind.png：zh-TW，沒有標題，盲測時只給這一張
三個語系都量文字的筆畫範圍，標籤彼此太近、壓到圖示、貼到框線、連線或箭頭，以及超出圖框時列出來，並以 1 結束。
線上小圖示的間距由 figures.py 檢查。只差一點的、標題斷行切開詞的列成提醒，不影響結束的狀態，看過預覽再決定要不要改。
可以一次給好幾篇。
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
from tools import make_cards  # noqa: E402

# 兩個標籤並排與上下、標籤跟框線、連線與箭頭至少隔多遠，單位是構圖檔的座標。不到 NEAR 算問題，
# 不到 CLOSE 只提醒：讀者的字型常比這裡的寬，看起來會更近
NEAR = {"x": 6, "y": 2, "line": 2}
CLOSE = {"x": 8, "y": 3, "line": 4}
# 文字用實際的筆畫範圍量，不用字框，字框上下各多出好幾個單位
OVERLAPS = """((gap) => {
  const art = document.querySelector(".diagram__art"), frame = art.viewBox.baseVal, found = new Set();
  const pen = document.createElement("canvas").getContext("2d");
  const ink = t => {
    const css = getComputedStyle(t), x = +t.getAttribute("x"), y = +t.getAttribute("y");
    pen.font = `${css.fontWeight} ${css.fontSize} ${css.fontFamily}`;
    pen.textAlign = css.textAnchor === "middle" ? "center" : "left";
    const m = pen.measureText(t.textContent);
    return { left: x - m.actualBoundingBoxLeft, right: x + m.actualBoundingBoxRight,
             top: y - m.actualBoundingBoxAscent, bottom: y + m.actualBoundingBoxDescent };
  };
  // 圖示、箭頭與圓框的範圍，換回構圖檔的座標
  const box = e => {
    const r = e.getBoundingClientRect(), o = art.getBoundingClientRect(), k = o.width / frame.width;
    return { left: (r.left - o.left) / k, right: (r.right - o.left) / k, top: (r.top - o.top) / k, bottom: (r.bottom - o.top) / k };
  };
  const apart = (a, b) => [Math.max(a.left - b.right, b.left - a.right), Math.max(a.top - b.bottom, b.top - a.bottom)];
  const near = (a, b, x, y) => { const [dx, dy] = apart(a, b); return dx < x && dy < y; };
  const stroke = e => parseFloat(getComputedStyle(e).strokeWidth) / 2 || 0;
  const later = (a, b) => a.compareDocumentPosition(b) & Node.DOCUMENT_POSITION_FOLLOWING;
  const inside = (p, r) => p.x > r.left && p.x < r.right && p.y > r.top && p.y < r.bottom;
  const covers = [...art.querySelectorAll(".d-box, .d-node")].map(e => [e, box(e)]);
  // 線上看得見的點，被後面的圖框蓋住的不算
  const paths = [...art.querySelectorAll(".d-line, .d-bar")].map(e => {
    const points = [], over = covers.filter(([c]) => later(e, c));
    for (let at = 0, end = e.getTotalLength(); at <= end; at += 2) {
      const p = e.getPointAtLength(at);
      if (!over.some(([, r]) => inside(p, r))) points.push(p);
    }
    return [stroke(e), points];
  });
  const edges = [...art.querySelectorAll(".d-box")].map(e => {
    const x = e.x.baseVal.value, y = e.y.baseVal.value, w = e.width.baseVal.value, h = e.height.baseVal.value;
    return [stroke(e), [[x, y, x + w, y], [x, y + h, x + w, y + h], [x, y, x, y + h], [x + w, y, x + w, y + h]]
      .map(([left, top, right, bottom]) => ({ left, top, right, bottom }))];
  });
  const texts = [...art.querySelectorAll("text")].map(t => [t, ink(t)]);
  texts.forEach(([t, r], i) => {
    const name = t.textContent;
    if (r.left < 0 || r.right > frame.width || r.top < 0 || r.bottom > frame.height) found.add("超出圖框：" + name);
    texts.slice(i + 1).forEach(([o, s]) => {
      // 同一個標籤折成的兩行，行距固定是 16
      const twoLines = o === t.nextElementSibling && o.getAttribute("x") === t.getAttribute("x") &&
        o.getAttribute("y") - t.getAttribute("y") === 16;
      if (!twoLines && near(r, s, gap.x, gap.y)) found.add("標籤太近：" + name + "、" + o.textContent);
    });
    art.querySelectorAll(".d-icon").forEach(n => { if (near(r, box(n), 1, 1)) found.add("壓到圖示：" + name); });
    art.querySelectorAll("circle:not(.d-gap)").forEach(n => {
      const x = n.cx.baseVal.value, y = n.cy.baseVal.value;
      const dx = Math.max(r.left - x, 0, x - r.right), dy = Math.max(r.top - y, 0, y - r.bottom);
      if (Math.hypot(dx, dy) < n.r.baseVal.value + stroke(n) + 1.5) found.add("壓到圖示：" + name);
    });
    if (edges.some(([w, sides]) => sides.some(side => near(r, side, gap.line + w, gap.line + w)))) found.add("貼到框線：" + name);
    if (paths.some(([w, points]) => points.some(p =>
        near(r, { left: p.x, right: p.x, top: p.y, bottom: p.y }, gap.line + w, gap.line + w)))) found.add("貼到連線：" + name);
    art.querySelectorAll(".d-head").forEach(n => { if (near(r, box(n), gap.line, gap.line)) found.add("貼到箭頭：" + name); });
  });
  return [...found];
})"""
# 標題每一行開頭是第幾個字
TITLE_LINES = """(() => {
  const text = document.querySelector("figcaption").firstChild, range = document.createRange(), starts = [];
  let bottom = null;
  for (let i = 0; i < text.length; i++) {
    range.setStart(text, i); range.setEnd(text, i + 1);
    const r = range.getBoundingClientRect();
    if (bottom !== null && r.width && r.top >= bottom - 2) starts.push(i);
    if (r.width) bottom = r.bottom;
  }
  return starts;
})()"""


def split_words(title: str, starts: list[int]) -> list[str]:
    """標題換行切開的詞，照 jieba 的斷詞。jieba 會斷錯，所以只提醒。正式建置沒有 jieba，不能在那裡處理。"""
    cuts = make_cards.title_cuts({"html_lang": "zh", "title": title})
    return [f"標題的「{title[max(c for c in cuts if c < at):min([c for c in cuts if c > at] + [len(title)])]}」"
            f"斷成兩行（{title[:at][-6:]}／{title[at:][:6]}）" for at in starts if at not in cuts]


def blocks_of(post: Path) -> list:
    return list(figures.BLOCK_RE.finditer(post.read_text(encoding="utf-8"))) if post.exists() else []


def markup(path: Path, index: int) -> tuple[dict[str, str], list[str]]:
    """第 index 張圖解三個語系的 HTML 與問題。缺少的語系略過，先畫 zh-TW 時也能預覽。"""
    pages, problems = {}, []
    source = figures.Figure(ROOT / "figures" / figures.composition_names(path.stem)[index], build.icon_path)
    problems += source.problems
    for lang in build.LANGS:
        post = build.lang_dir(ROOT / "posts", lang) / path.name
        if len(blocks := blocks_of(post)) <= index:
            continue
        block = blocks[index]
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


async def shoot(ws_url: str, pages: dict[str, str], tmp: Path) -> tuple[list[Image.Image], Image.Image, list[str], list[str]]:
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
        images, problems, notes, blind = [], [], [], None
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
                found = await evaluate(f"{OVERLAPS}({json.dumps(NEAR)})")
                problems += [f"{code}：{item}" for item in found]
                notes += [f"{code}：{item}" for item in await evaluate(f"{OVERLAPS}({json.dumps(CLOSE)})") if item not in found]
                if code != "en":
                    title = await evaluate("document.querySelector('figcaption').textContent")
                    notes += [f"{code}：{item}" for item in split_words(title, await evaluate(TITLE_LINES))]
                if code == "zh-TW":
                    # 上框線是文章版面的一部分，單獨看圖的讀者會當成圖裡的線
                    await evaluate("document.querySelector('figcaption').remove();"
                                   "document.querySelector('.diagram').style.borderTop = '0'")
                    blind = await picture()
        return images, blind, problems, notes


def preview(path: Path, index: int, chrome: str) -> bool:
    """輸出一張圖解的預覽與盲測圖，回傳有沒有問題。"""
    name = Path(figures.composition_names(path.stem)[index]).stem
    if not (ROOT / "figures" / f"{name}.xml").exists():
        print(f"{name}：缺少構圖檔 figures/{name}.xml")
        return True
    pages, problems = markup(path, index)
    if problems:
        print("\n".join(problems))
        return True
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        process, ws_url = layout_check.launch(chrome, Path(tmp) / "profile")
        try:
            images, blind, problems, notes = asyncio.run(asyncio.wait_for(shoot(ws_url, pages, Path(tmp)), 50))
        finally:
            process.terminate()
            process.wait(timeout=10)
    out = ROOT / ".cache" / "figures" / name
    out.mkdir(parents=True, exist_ok=True)
    sheet = Image.new("RGB", (sum(i.width + 24 for i in images) + 24, max(i.height for i in images) + 48), (140, 140, 140))
    left = 24
    for image in images:
        sheet.paste(image, (left, 24))
        left += image.width + 24
    sheet.save(out / "sheet.png")
    if blind:
        blind.save(out / "blind.png")
    print(f"{name}：" + ("、".join(problems) if problems else "文字沒有重疊，也沒有超出圖框，線上的圖示間距正常"))
    if notes:
        print("  提醒：" + "、".join(notes))
    print(f"  預覽：{out / 'sheet.png'}\n  盲測：{out / 'blind.png'}")
    return bool(problems)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    chrome = layout_check.find_chrome()
    if not chrome:
        print("找不到 Chrome，無法預覽")
        return 1
    failed = False
    for path in map(Path, sys.argv[1:]):
        count = len(blocks_of(path))
        if not 1 <= count <= figures.MAX_FIGURES:
            print(f"{path} 有 {count} 張圖解，要 1 到 {figures.MAX_FIGURES} 張")
            failed = True
            continue
        failed |= any([preview(path, index, chrome) for index in range(count)])
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
