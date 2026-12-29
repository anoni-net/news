"""圖解：把 figures/ 裡的構圖與稿件裡的文字組成內嵌的 SVG。規格見 SPEC.md「圖解」。

構圖檔只收下面列出的元素與屬性，SVG 由這裡產生。稿件與構圖檔都寫不進 <script>、外部網址、
樣式與顏色，所以不受「不收 SVG 檔」那條限制（SPEC.md「圖片」）。
"""

from __future__ import annotations

import html
import math
import re
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Callable

WIDTH = 360
KINDS = ("flow", "decision", "scope", "timeline")
TONES = ("", "key", "risk", "off")

# 元素：（必填屬性, 選填屬性）
ELEMENTS = {
    "node": ({"icon", "x", "y"}, {"r", "tone", "label", "at", "wrap"}),
    "badge": ({"icon", "x", "y"}, {"tone"}),
    "icon": ({"icon", "x", "y", "size"}, {"tone", "gap"}),
    "line": ({"d"}, {"tone", "dash", "arrow"}),
    "dot": ({"x", "y"}, {"tone", "hollow"}),
    "box": ({"x", "y", "w", "h"}, {"tone", "dash"}),
    "bar": ({"x1", "x2", "y"}, {"tone"}),
    "axis": ({"x", "y", "w", "from", "to"}, set()),
    "label": ({"text", "x", "y"}, {"scale", "align", "tone", "wrap"}),
}
CHOICES = {"tone": TONES[1:], "at": ("above", "below"), "dash": ("yes",), "hollow": ("yes",), "gap": ("yes",),
           "arrow": ("end", "both"), "scale": ("small", "large"), "align": ("start", "middle")}
NAMES = {"icon", "label", "text"}
# 線上的小圖示跟兩側的圖框、箭頭與線的端點至少留這麼多。那段線上只有一個小圖示時要置中，容許相差這麼多
MIN_GAP, MAX_SKEW = 8, 4
# 一篇最多幾張圖解
MAX_FIGURES = 3
PATH_RE = re.compile(r"[MLHVCQ\d.,\s-]+")
TOKEN_RE = re.compile(r"[MLHVCQ]|-?\d+(?:\.\d+)?")
NAME_RE = re.compile(r"[a-z][a-z0-9-]*")

BLOCK_RE = re.compile(r"^:::figure(?P<title>[^\n]*)\n(?P<body>.*?)^:::[ \t]*$", re.M | re.S)
LABEL_RE = re.compile(r"^- `([^`]+)` (.+)$")
MARKUP_RE = re.compile(r"[`\[\]<>*]|→|->|=>")
# 顯示寬度的上限，中文字算 2、半形字元算 1
LIMITS = {"zh": {"標題": 48, "標籤": 18, "說明": 240}, "en": {"標題": 70, "標籤": 28, "說明": 360}}


def composition_names(stem: str) -> list[str]:
    """一篇文章的構圖檔名稱，依圖解在內文裡的順序：<檔名>.xml、<檔名>-2.xml、<檔名>-3.xml。"""
    return [f"{stem}{'' if n == 1 else f'-{n}'}.xml" for n in range(1, MAX_FIGURES + 1)]


def text_width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def num(value: float) -> str:
    return f"{value:.1f}".rstrip("0").rstrip(".")


def wrap_label(text: str, width: int | None) -> list[str]:
    """超過寬度時在空白處折成兩行，兩行盡量等長。中文標籤沒有空白，不會折行。"""
    if width is None or text_width(text) <= width or " " not in text:
        return [text]
    cuts = [i for i, ch in enumerate(text) if ch == " "]
    cut = min(cuts, key=lambda i: abs(text_width(text[:i]) - text_width(text[i + 1:])))
    return [text[:cut], text[cut + 1:]]


def path_points(d: str) -> list[tuple[tuple[float, float], bool]]:
    """路徑上的點，附上從前一點到這裡是不是直線。曲線的控制點也算一點。只用絕對座標的 M、L、H、V、C、Q。"""
    tokens = TOKEN_RE.findall(d)
    points: list[tuple[tuple[float, float], bool]] = []
    command, i = "", 0
    while i < len(tokens):
        if tokens[i].isalpha():
            command, i = tokens[i], i + 1
        size = {"H": 1, "V": 1, "C": 6, "Q": 4}.get(command, 2)
        values = [float(v) for v in tokens[i:i + size]]
        if len(values) < size or not command or (not points and command != "M"):
            raise ValueError(d)
        i += size
        if command == "H":
            points.append(((values[0], points[-1][0][1]), True))
        elif command == "V":
            points.append(((points[-1][0][0], values[0]), True))
        else:
            points += [(point, command == "L") for point in zip(values[::2], values[1::2])]
    if len(points) < 2:
        raise ValueError(d)
    return points


def path_ends(d: str) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    """路徑起點與終點的位置，各附一個決定方向的鄰近點。"""
    points = [point for point, _ in path_points(d)]
    return [(points[0], points[1]), (points[-1], points[-2])]


class Figure:
    """一份構圖檔。labels 是稿件要提供文字的標籤。"""

    def __init__(self, path: Path, icon_path: Callable[[str], str | None]):
        self.where = f"figures/{path.name}"
        self.problems: list[str] = []
        self.labels: list[str] = []
        self.icon_path = icon_path
        self.axis: tuple[float, float, float, float] | None = None
        self.items: list[tuple[str, dict[str, str]]] = []
        self.height = 0
        raw = path.read_text(encoding="utf-8")
        if "<!DOCTYPE" in raw or "<!ENTITY" in raw:
            self.problems.append(f"{self.where}：不能有 DOCTYPE 或 ENTITY")
            return
        try:
            root = ET.fromstring(raw)
        except ET.ParseError as error:
            self.problems.append(f"{self.where}：XML 無法解析（{error}）")
            return
        if root.tag != "figure" or set(root.attrib) != {"kind", "height"} or root.get("kind") not in KINDS:
            self.problems.append(f"{self.where}：最外層要寫 <figure kind=\"{'|'.join(KINDS)}\" height=\"高度\">")
            return
        self.kind = root.get("kind")
        self.height = int(root.get("height")) if root.get("height").isdigit() else 0
        if not 80 <= self.height <= 360:
            self.problems.append(f"{self.where}：height 要在 80 到 360 之間，寬度固定 {WIDTH}")
        # 軸要先讀，其他元素才能用 @年份 換算位置
        for child in sorted(root, key=lambda e: e.tag != "axis"):
            self.add(child)
        if (self.kind == "timeline") != (self.axis is not None):
            self.problems.append(f"{self.where}：timeline 要有一個 axis，其他類型不能有")
        # 畫的順序照檔案，後面的蓋在前面上
        order = {id(child): i for i, child in enumerate(root)}
        self.items.sort(key=lambda item: order[item[2]])
        if not self.problems:
            self.check_spacing()

    def add(self, element: ET.Element) -> None:
        tag, attrs = element.tag, dict(element.attrib)
        if tag not in ELEMENTS:
            self.problems.append(f"{self.where}：不認得的元素 <{tag}>，可用的有 {list(ELEMENTS)}")
            return
        required, optional = ELEMENTS[tag]
        if missing := required - set(attrs):
            self.problems.append(f"{self.where}：<{tag}> 缺少 {sorted(missing)}")
            return
        if extra := set(attrs) - required - optional:
            self.problems.append(f"{self.where}：<{tag}> 有不認得的屬性 {sorted(extra)}")
            return
        if tag == "axis" and self.axis:
            self.problems.append(f"{self.where}：axis 只能有一個")
            return
        for key, value in attrs.items():
            if self.axis and "@" in value:
                value = attrs[key] = re.sub(r"@(\d{4}(?:\.\d+)?)", lambda m: num(self.at_year(float(m.group(1)))), value)
            if key in CHOICES:
                ok = value in CHOICES[key]
            elif key in NAMES:
                ok = bool(NAME_RE.fullmatch(value))
            elif key == "d":
                ok = bool(PATH_RE.fullmatch(value))
                try:
                    path_ends(value)
                except ValueError:
                    ok = False
            else:
                ok = bool(re.fullmatch(r"-?\d+(\.\d+)?", value))
            if not ok:
                self.problems.append(f"{self.where}：<{tag}> 的 {key}=\"{value}\" 不符合格式")
                return
        if "icon" in attrs and not self.icon_path(attrs["icon"]):
            self.problems.append(f"{self.where}：templates/icons/ 沒有 {attrs['icon']}.svg")
            return
        if tag == "axis":
            x, w, start, end = (float(attrs[k]) for k in ("x", "w", "from", "to"))
            if end <= start:
                self.problems.append(f"{self.where}：axis 的 to 要晚於 from")
                return
            self.axis = (x, w, start, end)
        if name := attrs.get("label") or attrs.get("text"):
            if name not in self.labels:
                self.labels.append(name)
        self.items.append((tag, attrs, id(element)))

    def at_year(self, year: float) -> float:
        x, w, start, end = self.axis
        return x + (year - start) * w / (end - start)

    # ---- 線上的小圖示

    @staticmethod
    def marker(tag: str, a: dict[str, str]) -> tuple[float, float, float] | None:
        """壓在線上的小圖示：圓心與半徑。"""
        if tag == "badge":
            return float(a["x"]), float(a["y"]), 9
        if tag == "dot":
            return float(a["x"]), float(a["y"]), 6 if "hollow" in a else 7
        if tag == "icon" and "gap" in a:
            return float(a["x"]), float(a["y"]), float(a["size"]) * 0.68
        return None

    def check_spacing(self) -> None:
        """小圖示要在看得見的那段線中間。只看水平與垂直的線段，曲線上的不檢查。見 guides/figures.md「畫法」。"""
        markers = [(tag, *found) for tag, a, _ in self.items if (found := self.marker(tag, a))]
        for tag, a, _ in self.items:
            if tag != "line":
                continue
            points = path_points(a["d"])
            for (start, _), (end, straight) in zip(points, points[1:]):
                if straight and (start[0] == end[0]) != (start[1] == end[1]):
                    self.check_segment(start, end, markers)

    def check_segment(self, start, end, markers) -> None:
        along = 0 if start[1] == end[1] else 1
        level, low, high = start[1 - along], *sorted((start[along], end[along]))
        # 端點上的圓點是終點的標記，不是壓在線上的圖示
        on_line = [(name, m[along], m[2]) for name, *m in markers
                   if abs(m[1 - along] - level) < m[2] and low + 1 < m[along] < high - 1]
        # 擋住這條線的範圍：圓框圖示、範圍框的邊線
        blocks: list[tuple[float, float]] = []
        for tag, a, _ in self.items:
            if tag == "node":
                center, r = (float(a["x"]), float(a["y"])), float(a.get("r", 25))
                if (offset := abs(center[1 - along] - level)) < r:
                    half = math.sqrt(r * r - offset * offset)
                    blocks.append((center[along] - half, center[along] + half))
            elif tag == "box":
                corner, size = (float(a["x"]), float(a["y"])), (float(a["w"]), float(a["h"]))
                if corner[1 - along] < level < corner[1 - along] + size[1 - along]:
                    blocks += [(corner[along],) * 2, (corner[along] + size[along],) * 2]
        for i, (name, at, r) in enumerate(on_line):
            others = [(at2 - r2, at2 + r2) for j, (_, at2, r2) in enumerate(on_line) if j != i]
            before = at - r - max([low] + [b for _, b in blocks + others if b <= at])
            after = min([high] + [b for b, _ in blocks + others if b >= at]) - at - r
            where = f"{self.where}：<{name}> 在 {num(at)}，兩側的線剩 {num(before)} 與 {num(after)}"
            if min(before, after) < MIN_GAP:
                self.problems.append(f"{where}，至少要 {MIN_GAP}，移動兩端的圖示留出空間")
            elif len(on_line) == 1 and abs(before - after) > MAX_SKEW:
                self.problems.append(f"{where}，沒有置中，移到 {num(at + (after - before) / 2)}")

    # ---- 產生 SVG

    def svg(self, texts: dict[str, str]) -> str:
        body = "".join(getattr(self, f"draw_{tag}")(attrs, texts) for tag, attrs, _ in self.items)
        return (f'<svg class="diagram__art" viewBox="0 0 {WIDTH} {self.height}" aria-hidden="true" '
                f'focusable="false">{body}</svg>')

    def glyph(self, name: str, x: float, y: float, size: float, tone: str = "") -> str:
        return (f'<path class="d-icon{tone}" transform="translate({num(x - size / 2)} {num(y - size / 2)}) '
                f'scale({size / 24:.3f})" d="{self.icon_path(name)}"/>')

    @staticmethod
    def tone(attrs: dict[str, str]) -> str:
        return f" is-{attrs['tone']}" if "tone" in attrs else ""

    def text(self, value: str, x: float, y: float, cls: str = "", wrap: int | None = None, up: bool = False) -> str:
        lines = wrap_label(value, wrap)
        if up:
            y -= 16 * (len(lines) - 1)
        return "".join(f'<text class="d-text{cls}" x="{num(x)}" y="{num(y + 16 * i)}">{html.escape(line)}</text>'
                       for i, line in enumerate(lines))

    def draw_node(self, a, texts):
        x, y, r = float(a["x"]), float(a["y"]), float(a.get("r", 25))
        tone = self.tone(a)
        out = f'<circle class="d-node{tone}" cx="{num(x)}" cy="{num(y)}" r="{num(r)}"/>'
        out += self.glyph(a["icon"], x, y, 28, tone)
        if "label" in a:
            above = a.get("at") == "above"
            out += self.text(texts[a["label"]], x, y - r - 13 if above else y + r + 17,
                             wrap=int(float(a.get("wrap", 14))), up=above)
        return out

    def draw_badge(self, a, texts):
        x, y, tone = float(a["x"]), float(a["y"]), self.tone(a)
        return (f'<circle class="d-badge{tone}" cx="{num(x)}" cy="{num(y)}" r="9"/>'
                + self.glyph(a["icon"], x, y, 13, tone or " is-off"))

    def draw_icon(self, a, texts):
        x, y, size = float(a["x"]), float(a["y"]), float(a["size"])
        # gap 在底下墊一塊背景色，圖示壓在線上時線會斷開
        gap = f'<circle class="d-gap" cx="{num(x)}" cy="{num(y)}" r="{num(size * 0.68)}"/>' if "gap" in a else ""
        return gap + self.glyph(a["icon"], x, y, size, self.tone(a))

    def draw_line(self, a, texts):
        tone = self.tone(a)
        out = f'<path class="d-line{tone}{" is-dash" if "dash" in a else ""}" d="{a["d"]}"/>'
        if arrow := a.get("arrow"):
            for (x, y), (px, py) in path_ends(a["d"])[0 if arrow == "both" else 1:]:
                angle = math.atan2(y - py, x - px)
                tip = f"translate({num(x + 9 * math.cos(angle))} {num(y + 9 * math.sin(angle))})"
                out += (f'<path class="d-head{tone}" transform="{tip} rotate({num(math.degrees(angle))})" '
                        'd="M0 0L-9 -5.5V5.5Z"/>')
        return out

    def draw_dot(self, a, texts):
        hollow = " is-hollow" if "hollow" in a else ""
        return f'<circle class="d-dot{self.tone(a)}{hollow}" cx="{a["x"]}" cy="{a["y"]}" r="{6 if hollow else 7}"/>'

    def draw_box(self, a, texts):
        return (f'<rect class="d-box{self.tone(a)}{" is-dash" if "dash" in a else ""}" x="{a["x"]}" y="{a["y"]}" '
                f'width="{a["w"]}" height="{a["h"]}" rx="10"/>')

    def draw_bar(self, a, texts):
        return f'<path class="d-bar{self.tone(a)}" d="M{a["x1"]} {a["y"]}H{a["x2"]}"/>'

    def draw_axis(self, a, texts):
        x, w, start, end = self.axis
        y = float(a["y"])
        out = f'<path class="d-line" d="M{num(x)} {num(y)}H{num(x + w)}"/>'
        years = range(math.ceil(start), math.floor(end) + 1)
        step = max(1, math.ceil(len(years) / 5))
        for i, year in enumerate(years):
            at = num(self.at_year(year))
            out += f'<path class="d-line" d="M{at} {num(y - 5)}V{num(y + 5)}"/>'
            if i % step == 0:
                out += f'<text class="d-text is-small" x="{at}" y="{num(y + 22)}">{year}</text>'
        return out

    def draw_label(self, a, texts):
        cls = "".join(f" is-{a[k]}" for k in ("scale", "align") if k in a) + self.tone(a)
        return self.text(texts[a["text"]], float(a["x"]), float(a["y"]), cls,
                         int(float(a["wrap"])) if "wrap" in a else None)


def parse_block(title: str, body: str, english: bool, where: str) -> tuple[str, str, dict[str, str], list[str]]:
    """稿件裡的一段 :::figure，回傳標題、說明、標籤與問題。"""
    problems: list[str] = []
    labels: dict[str, str] = {}
    prose: list[str] = []
    for line in body.split("\n"):
        if not line.strip():
            continue
        if match := LABEL_RE.match(line):
            if match.group(1) in labels:
                problems.append(f"{where}：圖解的標籤 `{match.group(1)}` 重複")
            labels[match.group(1)] = match.group(2).strip()
        elif line.startswith("-"):
            problems.append(f"{where}：圖解的標籤要寫成「- `名稱` 文字」：{line.strip()}")
        else:
            prose.append(line.strip())
    title, alt = title.strip(), " ".join(prose)
    limits = LIMITS["en" if english else "zh"]
    for what, value in [("標題", title), ("說明", alt), *(("標籤", text) for text in labels.values())]:
        if not value:
            problems.append(f"{where}：圖解沒有寫{what}")
            continue
        if MARKUP_RE.search(value):
            problems.append(f"{where}：圖解的{what}「{value}」只收純文字，不放連結、程式碼與箭頭字元")
        if text_width(value) > limits[what]:
            size = f"{text_width(value)} 個字元，上限 {limits[what]}" if english else \
                f"約 {text_width(value) / 2:g} 個字，上限 {limits[what] // 2}"
            problems.append(f"{where}：圖解的{what}「{value}」太長（{size}）")
        # 標題是名詞片語，不寫成句子，見寫作風格規範「標題句構」
        if what != "說明" and re.search(r"[。；：！？]|: |[.!?;]$", value):
            problems.append(f"{where}：圖解的{what}「{value}」是名詞片語，不用冒號，也不用句尾的標點")
    return title, alt, labels, problems


def render(title: str, alt: str, svg: str) -> str:
    # 說明在畫面上隱藏，給朗讀、螢幕閱讀器與 RSS。整段寫成一行，Markdown 才會原樣留下
    return (f'<figure class="diagram"><figcaption>{html.escape(title)}</figcaption>{svg}'
            f'<p class="diagram__alt">{html.escape(alt)}</p></figure>')


ART_RE = re.compile(r'<svg class="diagram__art".*?</svg>', re.S)


def without_art(text: str) -> str:
    """RSS 閱讀器多半會拿掉 SVG，只留下零散的標籤文字，所以整張拿掉，留標題與說明。"""
    return ART_RE.sub("", text)
