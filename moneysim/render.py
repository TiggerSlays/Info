"""Render a finished simulation as a 1080p video: a living pixel town plus a live
financial dashboard. Frames are drawn with Pillow and piped straight into ffmpeg."""
from __future__ import annotations

import math
import subprocess
from functools import lru_cache

from PIL import Image, ImageDraw, ImageFont

from .world import ARCHETYPES, BANK, EXCHANGE, FACTORY, MAP_H, MAP_W, World

W, H = 1920, 1080
TILE = 20
MAP_X, MAP_Y = 30, 20
PANEL_X = MAP_X + MAP_W * TILE + 30          # 1150
BG = (20, 22, 28)
PANEL_BG = (27, 30, 38)
GRID = (44, 48, 60)
TEXT = (235, 237, 242)
MUTED = (150, 156, 170)
GREEN = (80, 210, 120)
RED = (235, 85, 85)
GOLD = (245, 200, 70)
KIND_COLORS = {"Bakery": (232, 170, 110), "Cafe": (170, 120, 90), "Market": (110, 180, 110),
               "Workshop": (130, 140, 160), "Diner": (220, 100, 100), "Tailor": (180, 120, 200),
               "Books": (100, 140, 210), "Garage": (150, 150, 120)}

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


@lru_cache(maxsize=None)
def font(size: int, bold: bool = False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(FONT_DIR + name, size)
    except OSError:
        return ImageFont.load_default()


def tile_center(pos):
    x, y = pos
    return MAP_X + x * TILE + TILE // 2, MAP_Y + y * TILE + TILE // 2


def money(x: float) -> str:
    sign = "-" if x < 0 else ""
    x = abs(x)
    if x >= 1e6:
        return f"{sign}${x / 1e6:.2f}M"
    if x >= 1e4:
        return f"{sign}${x / 1e3:.1f}K"
    return f"{sign}${x:,.0f}"


def ease(t: float) -> float:
    return t * t * (3 - 2 * t)


class Renderer:
    def __init__(self, world: World, title: str = ""):
        self.w = world
        self.title = title or f"{len(world.agents)} AIs · ${world.cfg.start_cash:,.0f} each"
        self.background = self._draw_background()
        self.banners = {}
        for e in world.events:
            if e["importance"] >= 3:
                self.banners.setdefault(e["day"], e)
        # per-agent jitter so agents don't stack on top of each other
        import random
        r = random.Random(1)
        self.jitter = [(r.uniform(-7, 7), r.uniform(-7, 7)) for _ in world.agents]
        # spread crowds around big buildings instead of stacking them on one tile
        self.yard = [(r.uniform(-120, 120), r.uniform(50, 85)) for _ in world.agents]
        self.queue = [(r.uniform(-75, 75), r.uniform(48, 70)) for _ in world.agents]
        self.shop_pick = [r.random() for _ in world.agents]

    # ---------- static town ----------
    def _draw_background(self) -> Image.Image:
        img = Image.new("RGB", (W, H), BG)
        d = ImageDraw.Draw(img)
        # grass
        for y in range(MAP_H):
            for x in range(MAP_W):
                shade = 58 + ((x * 7 + y * 13) % 5) * 3
                d.rectangle([MAP_X + x * TILE, MAP_Y + y * TILE,
                             MAP_X + (x + 1) * TILE - 1, MAP_Y + (y + 1) * TILE - 1],
                            fill=(shade - 18, shade + 40, shade - 20))
        road = (70, 72, 80)
        line = (120, 122, 130)
        for ry in (10, 14, 19):
            d.rectangle([MAP_X, MAP_Y + ry * TILE + 4, MAP_X + MAP_W * TILE, MAP_Y + ry * TILE + TILE - 4], fill=road)
            for x in range(0, MAP_W * TILE, 24):
                d.line([MAP_X + x, MAP_Y + ry * TILE + TILE // 2, MAP_X + x + 10, MAP_Y + ry * TILE + TILE // 2], fill=line)
        for rx in (1, 27, 54):
            d.rectangle([MAP_X + rx * TILE + 4, MAP_Y + 2 * TILE, MAP_X + rx * TILE + TILE - 4, MAP_Y + MAP_H * TILE - TILE],
                        fill=road)
        # housing district
        for y in range(22, MAP_H - 2, 3):
            for x in range(3, MAP_W - 2, 3):
                cx, cy = tile_center((x, y))
                d.rectangle([cx - 7, cy - 4, cx + 7, cy + 8], fill=(214, 200, 176))
                d.polygon([(cx - 9, cy - 3), (cx, cy - 11), (cx + 9, cy - 3)], fill=(170, 80, 70))
        # landmarks
        self._landmark(d, FACTORY, "FACTORY", (120, 124, 136), chimney=True)
        self._landmark(d, BANK, "BANK", (200, 196, 180), columns=True)
        self._landmark(d, EXCHANGE, "EXCHANGE", (60, 90, 80), board=True)
        # empty shop lots
        for y in (12, 16):
            for x in range(4, MAP_W - 3, 4):
                cx, cy = tile_center((x, y))
                d.rectangle([cx - 14, cy - 11, cx + 14, cy + 11], fill=(120, 100, 70))
        # panel
        d.rectangle([PANEL_X, 0, W, H], fill=PANEL_BG)
        return img

    def _landmark(self, d, pos, label, color, chimney=False, columns=False, board=False):
        cx, cy = tile_center(pos)
        x0, y0, x1, y1 = cx - 70, cy - 50, cx + 70, cy + 40
        d.rectangle([x0, y0, x1, y1], fill=color, outline=(30, 30, 30), width=2)
        if chimney:
            d.rectangle([x1 - 30, y0 - 40, x1 - 14, y0], fill=(90, 90, 100))
        if columns:
            d.polygon([(x0 - 8, y0), (cx, y0 - 30), (x1 + 8, y0)], fill=(220, 216, 200), outline=(30, 30, 30))
            for i in range(5):
                px = x0 + 14 + i * 28
                d.rectangle([px, y0 + 12, px + 8, y1 - 6], fill=(240, 236, 220))
        if board:
            d.rectangle([x0 + 14, y0 + 10, x1 - 14, y0 + 40], fill=(10, 20, 15))
        d.text((cx, y1 - 14), label, font=font(15, True), fill=(250, 250, 250), anchor="mm",
               stroke_width=2, stroke_fill=(20, 20, 20))

    # ---------- agents ----------
    def _places(self, day_idx: int, i: int):
        snap = self.w.daily[day_idx]
        a = self.w.agents[i]
        home = tile_center(a.home)
        emp = snap["employer"][i]
        open_biz = [b for b in snap["biz"] if b[4]]
        def near(pos, off):
            cx, cy = tile_center(pos)
            return cx + off[0], cy + off[1]
        if emp == -1:
            work = near(FACTORY, self.yard[i])
        elif emp is not None and emp < len(snap["biz"]):
            work = tile_center(snap["biz"][emp][1])
        else:
            work = home
        if snap["traded"][i]:
            errand = near(EXCHANGE, self.queue[i])
        elif snap["action"][i] in ("take_loan", "repay_loan"):
            errand = near(BANK, self.queue[i])
        elif open_biz:
            errand = tile_center(open_biz[int(self.shop_pick[i] * len(open_biz))][1])
        else:
            errand = home
        return home, work, errand

    def _agent_pos(self, day_idx: int, i: int, t: float):
        home, work, errand = self._places(day_idx, i)
        jx, jy = self.jitter[i]
        if t < 0.3:
            a, b, f = home, work, ease(t / 0.3)
        elif t < 0.55:
            a, b, f = work, work, 0
        elif t < 0.75:
            a, b, f = work, errand, ease((t - 0.55) / 0.2)
        else:
            a, b, f = errand, home, ease((t - 0.75) / 0.25)
        return a[0] + (b[0] - a[0]) * f + jx, a[1] + (b[1] - a[1]) * f + jy

    # ---------- a frame ----------
    def frame(self, day_idx: int, t: float) -> Image.Image:
        snap = self.w.daily[day_idx]
        img = self.background.copy()
        d = ImageDraw.Draw(img)
        # open shops
        for bid, pos, kind, owner, is_open in snap["biz"]:
            if not is_open:
                continue
            cx, cy = tile_center(pos)
            col = KIND_COLORS.get(kind, (200, 200, 200))
            d.rectangle([cx - 14, cy - 11, cx + 14, cy + 11], fill=col, outline=(30, 30, 30), width=2)
            d.rectangle([cx - 14, cy - 11, cx + 14, cy - 5], fill=(240, 240, 240))
            d.text((cx, cy + 3), kind[0], font=font(12, True), fill=(20, 20, 20), anchor="mm")
        # agents (smallest first so the rich are drawn on top)
        nws = snap["nw"]
        order = sorted(range(len(nws)), key=lambda i: nws[i])
        top = sorted(range(len(nws)), key=lambda i: -nws[i])[:3]
        for i in order:
            x, y = self._agent_pos(day_idx, i, t)
            nw = nws[i]
            r = max(3.0, min(13.0, 4 + 2.6 * math.log10(max(nw, 100) / 1000 + 1e-9) + 2))
            col = ARCHETYPES[self.w.agents[i].archetype]["color"] if nw > 50 else (110, 110, 110)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=(20, 20, 20), width=2)
            if i in top:
                d.polygon([(x - 7, y - r - 2), (x - 7, y - r - 10), (x - 3, y - r - 6), (x, y - r - 12),
                           (x + 3, y - r - 6), (x + 7, y - r - 10), (x + 7, y - r - 2)], fill=GOLD,
                          outline=(80, 60, 0))
                d.text((x, y + r + 9), self.w.agents[i].name, font=font(13, True), fill=TEXT,
                       anchor="mm", stroke_width=3, stroke_fill=(20, 20, 20))
        self._thought_bubble(d, day_idx, t)
        self._panel(d, day_idx)
        self._banner(d, day_idx)
        return img

    def _thought_bubble(self, d, day_idx, t):
        snap = self.w.daily[day_idx]
        # spotlight: the agent named in the most recent big event, else the richest
        spot = None
        for k in range(day_idx, max(-1, day_idx - 12), -1):
            e = self.banners.get(self.w.daily[k]["day"])
            if e and e["agents"]:
                spot = e["agents"][0]
                break
        if spot is None:
            spot = max(range(len(snap["nw"])), key=lambda i: snap["nw"][i])
        text = snap["thought"][spot]
        if not text:
            return
        x, y = self._agent_pos(day_idx, spot, t)
        f = font(16)
        tw = d.textlength(text, font=f)
        bx0, by1 = x - tw / 2 - 12, y - 26
        bx0 = max(MAP_X + 4, min(bx0, PANEL_X - tw - 40))
        box = [bx0, by1 - 34, bx0 + tw + 24, by1]
        d.rounded_rectangle(box, radius=10, fill=(250, 250, 250), outline=(30, 30, 30), width=2)
        d.polygon([(x - 6, by1), (x + 6, by1), (x, by1 + 10)], fill=(250, 250, 250))
        d.text((box[0] + 12, by1 - 17), text, font=f, fill=(20, 20, 20), anchor="lm")

    def _panel(self, d, day_idx):
        w, snap = self.w, self.w.daily[day_idx]
        x0 = PANEL_X + 30
        d.text((x0, 30), self.title.upper(), font=font(20, True), fill=MUTED)
        d.text((x0, 58), f"DAY {snap['day']}", font=font(64, True), fill=TEXT)
        # ticker chart
        prices = [s["price"] for s in w.daily[: day_idx + 1]]
        p0 = w.price_history[0]
        p = prices[-1]
        up = p >= p0
        col = GREEN if up else RED
        d.text((x0, 160), "TOWN INDEX", font=font(18, True), fill=MUTED)
        d.text((x0, 184), f"{p:,.1f}", font=font(44, True), fill=TEXT)
        d.text((x0 + 220, 200), f"{'▲' if up else '▼'} {p / p0 - 1:+.1%}", font=font(26, True), fill=col)
        cx0, cy0, cw, ch = x0, 250, W - x0 - 40, 200
        d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], fill=(22, 25, 32), outline=GRID)
        window = prices[-240:]
        lo, hi = min(window + [p0]) * 0.97, max(window + [p0]) * 1.03
        if len(window) > 1:
            pts = [(cx0 + k * cw / (len(window) - 1), cy0 + ch - (v - lo) / (hi - lo) * ch)
                   for k, v in enumerate(window)]
            d.polygon(pts + [(cx0 + cw, cy0 + ch), (cx0, cy0 + ch)], fill=(col[0] // 5, col[1] // 5, col[2] // 5))
            d.line(pts, fill=col, width=3)
        base_y = cy0 + ch - (p0 - lo) / (hi - lo) * ch
        for xx in range(int(cx0), int(cx0 + cw), 14):
            d.line([xx, base_y, xx + 6, base_y], fill=MUTED)
        # leaderboard
        d.text((x0, 480), "RICHEST AIs", font=font(18, True), fill=MUTED)
        nws = snap["nw"]
        ranked = sorted(range(len(nws)), key=lambda i: -nws[i])[:8]
        top_nw = max(1.0, nws[ranked[0]])
        for k, i in enumerate(ranked):
            y = 512 + k * 38
            a = w.agents[i]
            ac = ARCHETYPES[a.archetype]["color"]
            d.text((x0, y + 12), f"{k + 1}", font=font(18, True), fill=GOLD if k < 3 else MUTED, anchor="lm")
            d.ellipse([x0 + 26, y + 4, x0 + 42, y + 20], fill=ac)
            d.text((x0 + 52, y + 12), a.name, font=font(18, True), fill=TEXT, anchor="lm")
            d.text((x0 + 140, y + 12), a.archetype, font=font(14), fill=MUTED, anchor="lm")
            bar_x = x0 + 270
            bar_w = (W - 160 - bar_x) * max(0.0, nws[i]) / top_nw
            d.rounded_rectangle([bar_x, y + 3, bar_x + max(4, bar_w), y + 21], radius=5, fill=ac)
            d.text((W - 50, y + 12), money(nws[i]), font=font(18, True), fill=TEXT, anchor="rm")
        # stats
        y = 830
        open_now = sum(1 for b in snap["biz"] if b[4])
        bankrupt = sum(1 for e in w.events if e["kind"] == "bankruptcy" and e["day"] <= snap["day"])
        positive = sorted(max(0, v) for v in nws)
        total = max(1.0, sum(positive))
        top10 = sum(positive[-len(positive) // 10:]) / total
        median = sorted(nws)[len(nws) // 2]
        stats = [("SHOPS OPEN", str(open_now)), ("BANKRUPT", str(bankrupt)),
                 ("TOP 10% OWN", f"{top10:.0%}"), ("MEDIAN AI", money(median))]
        sw = (W - x0 - 40) / 4
        for k, (label, val) in enumerate(stats):
            sx = x0 + k * sw
            d.rounded_rectangle([sx, y, sx + sw - 12, y + 80], radius=10, fill=(22, 25, 32), outline=GRID)
            d.text((sx + 14, y + 12), label, font=font(13, True), fill=MUTED)
            d.text((sx + 14, y + 34), val, font=font(28, True), fill=TEXT)
        # event feed
        feed = [e for e in w.events if e["importance"] >= 2 and e["day"] <= snap["day"]][-3:]
        for k, e in enumerate(reversed(feed)):
            txt = e["text"]
            if d.textlength(txt, font=font(15)) > W - x0 - 120:
                while d.textlength(txt + "…", font=font(15)) > W - x0 - 120:
                    txt = txt[:-1]
                txt += "…"
            d.text((x0, 940 + k * 34), f"Day {e['day']}", font=font(15, True), fill=GOLD)
            d.text((x0 + 80, 940 + k * 34), txt, font=font(15), fill=TEXT if k == 0 else MUTED)

    def _banner(self, d, day_idx):
        # show big events for ~10 days after they happen
        for k in range(day_idx, max(-1, day_idx - 10), -1):
            e = self.banners.get(self.w.daily[k]["day"])
            if e:
                txt = e["text"]
                f = font(30, True)
                tw = d.textlength(txt, font=f)
                cx = MAP_X + MAP_W * TILE / 2
                box = [cx - tw / 2 - 28, 880, cx + tw / 2 + 28, 940]
                color = RED if e["kind"] in ("crash", "bankruptcy") else (40, 120, 70) if e["kind"] != "bubble" else (200, 120, 30)
                d.rounded_rectangle(box, radius=14, fill=color, outline=(15, 15, 15), width=3)
                d.text((cx, 910), txt, font=f, fill=(255, 255, 255), anchor="mm")
                return


def render_video(world: World, out_path: str, fps: int = 30, frames_per_day: int = 6,
                 start_day: int = 1, end_day: int | None = None, title: str = "") -> str:
    r = Renderer(world, title)
    end_day = end_day or world.day
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p",
           "-preset", "veryfast", "-crf", "20", out_path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    try:
        for day_idx in range(start_day - 1, end_day):
            for f in range(frames_per_day):
                proc.stdin.write(r.frame(day_idx, f / frames_per_day).tobytes())
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode:
        raise RuntimeError(f"ffmpeg exited with {proc.returncode}")
    return out_path


def render_still(world: World, out_path: str, day: int, t: float = 0.4, title: str = "") -> str:
    Renderer(world, title).frame(day - 1, t).save(out_path)
    return out_path
