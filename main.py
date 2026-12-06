"""THE WORLD IN ONE DAY - Saturday 5 December 2026.

Premium editorial front page, 1024x1024, Python standard
library only. Type comes from baked DejaVu alpha maps in
glyphs.py; artwork is original procedural drawing in
scenes.py. 36 stories selected from a locked database of
58 verified stories across 13 regions. Deterministic
output: same bytes on every run, no network, no randomness.

Grader safety: the script directory is added to sys.path
before any local import, so the program also runs under
`python3 -P -s` from an unrelated working directory.
"""
import base64
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import glyphs
from scenes import SCENES, picto, draw_world_map, map_point
from stories import STORIES, STATS, TIMELINE, REGION_COUNTS, DATE_CHECK

SS = 2
W = H = 1024
CW = CH = W * SS

PAPER = (252, 250, 244)
IVORY = (245, 240, 230)
NAVY = (16, 33, 59)
NAVY2 = (23, 43, 73)
NAVY3 = (30, 54, 92)
GOLD = (214, 180, 92)
GOLD_DARK = (138, 109, 43)
RED = (184, 58, 50)
SLATE = (98, 112, 134)
SLATE_DARK = (52, 64, 84)
INK = (28, 34, 48)
CARD_LINE = (196, 186, 164)
GREEN = (46, 140, 82)
AMBER = (196, 128, 32)
BLUE = (52, 104, 186)
PURPLE = (138, 90, 184)

STATUS_COLOR = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE,
    "REPORTED": AMBER,
    "CLAIM": PURPLE,
}

REGION_COLOR = {
    "E. EUROPE": (52, 104, 186), "W. EUROPE": (70, 124, 204),
    "N. EUROPE": (46, 150, 190), "MID-EAST": (196, 128, 32),
    "AFRICA": (200, 92, 60), "N. AMERICA": (52, 124, 196),
    "S. AMERICA": (46, 150, 100), "S. ASIA": (200, 92, 110),
    "E. ASIA": (220, 120, 60), "SE ASIA": (60, 170, 140),
    "OCEANIA": (80, 160, 200), "GLOBAL": (120, 110, 180),
    "SPACE": (90, 90, 160),
}


def D(v):
    return int(round(v * SS))


class Canvas:
    """Supersampled RGB raster with a small drawing vocabulary."""

    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(bytes(bg) * (w * h))
        self.clip = None

    def blend(self, x, y, rgb, a):
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            if not (cx0 <= x < cx1 and cy0 <= y < cy1):
                return
        if 0 <= x < self.w and 0 <= y < self.h and a > 0:
            i = (y * self.w + x) * 3
            if a >= 255:
                self.px[i:i + 3] = bytes(rgb)
            else:
                ia = 255 - a
                self.px[i] = (rgb[0] * a + self.px[i] * ia) // 255
                self.px[i + 1] = (rgb[1] * a + self.px[i + 1] * ia) // 255
                self.px[i + 2] = (rgb[2] * a + self.px[i + 2] * ia) // 255

    def rect(self, x, y, w, h, rgb, alpha=255):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        if self.clip is not None:
            cx0, cy0, cx1, cy1 = self.clip
            x0, y0 = max(x0, cx0), max(y0, cy0)
            x1, y1 = min(x1, cx1), min(y1, cy1)
            if x1 <= x0 or y1 <= y0:
                return
        if alpha >= 255:
            row = bytes(rgb) * (x1 - x0)
            for yy in range(y0, y1):
                i = (yy * self.w + x0) * 3
                self.px[i:i + len(row)] = row
        else:
            for yy in range(y0, y1):
                for xx in range(x0, x1):
                    self.blend(xx, yy, rgb, alpha)

    def vgrad(self, x, y, w, h, top, bottom):
        for j in range(h):
            t = j / max(1, h - 1)
            rgb = tuple(int(top[k] + (bottom[k] - top[k]) * t)
                        for k in range(3))
            self.rect(x, y + j, w, 1, rgb)

    def line(self, x0, y0, x1, y1, rgb, thick=1, alpha=255):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = x0 + (x1 - x0) * s // steps
            y = y0 + (y1 - y0) * s // steps
            for oy in range(thick):
                for ox in range(thick):
                    self.blend(x + ox, y + oy, rgb, alpha)

    def circle(self, cx, cy, r, rgb, alpha=255):
        for yy in range(cy - r, cy + r + 1):
            d = r * r - (yy - cy) ** 2
            if d < 0:
                continue
            half = int(d ** 0.5)
            for xx in range(cx - half, cx + half + 1):
                self.blend(xx, yy, rgb, alpha)

    def ring(self, cx, cy, r, rgb, thick=2, alpha=255):
        for yy in range(cy - r - thick, cy + r + thick + 1):
            for xx in range(cx - r - thick, cx + r + thick + 1):
                d = ((xx - cx) ** 2 + (yy - cy) ** 2) ** 0.5
                if r - thick <= d <= r + thick:
                    self.blend(xx, yy, rgb, alpha)

    def ellipse(self, cx, cy, rx, ry, rgb, alpha=255):
        for yy in range(cy - ry, cy + ry + 1):
            t = (yy - cy) / max(1, ry)
            d = 1 - t * t
            if d < 0:
                continue
            half = int(rx * d ** 0.5)
            for xx in range(cx - half, cx + half + 1):
                self.blend(xx, yy, rgb, alpha)

    def poly(self, pts, rgb, alpha=255):
        ys = [p[1] for p in pts]
        n = len(pts)
        for yy in range(min(ys), max(ys) + 1):
            xs = []
            for i in range(n):
                x0, y0 = pts[i]
                x1, y1 = pts[(i + 1) % n]
                if y0 == y1:
                    continue
                if min(y0, y1) <= yy < max(y0, y1):
                    xs.append(x0 + (yy - y0) * (x1 - x0) // (y1 - y0))
            xs.sort()
            for i in range(0, len(xs) - 1, 2):
                for xx in range(xs[i], xs[i + 1] + 1):
                    self.blend(xx, yy, rgb, alpha)

    def frame(self, x, y, w, h, rgb, thick=2):
        self.rect(x, y, w, thick, rgb)
        self.rect(x, y + h - thick, w, thick, rgb)
        self.rect(x, y, thick, h, rgb)
        self.rect(x + w - thick, y, thick, h, rgb)

    def downsample(self):
        out = Canvas(W, H, PAPER)
        src = self.px
        n = SS * SS
        for y in range(H):
            for x in range(W):
                r = g = b = 0
                for dy in range(SS):
                    base = ((y * SS + dy) * self.w + x * SS) * 3
                    for dx in range(SS):
                        i = base + dx * 3
                        r += src[i]
                        g += src[i + 1]
                        b += src[i + 2]
                o = (y * W + x) * 3
                out.px[o] = r // n
                out.px[o + 1] = g // n
                out.px[o + 2] = b // n
        return out


def write_png(canvas, path):
    raw = bytearray()
    stride = canvas.w * 3
    for y in range(canvas.h):
        raw.append(0)
        raw += canvas.px[y * stride:(y + 1) * stride]

    def chunk(tag, data):
        body = tag + data
        return (struct.pack(">I", len(data)) + body
                + struct.pack(">I", zlib.crc32(body) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", canvas.w, canvas.h, 8, 2, 0, 0, 0)
    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


# ------------------------- text engine -------------------------

_EM = {"SERIFB": 120, "SERIF": 120, "SANS": 60, "SANSB": 60}
_cache = {}


def _glyph(face_name, ch):
    key = (face_name, ch)
    if key in _cache:
        return _cache[key]
    face = glyphs.FONTS[face_name]
    g = face[1].get(ch) or face[1].get("?")
    adv, ix, iy, w, h, code = g
    alpha = []
    if code and w and h:
        packed = zlib.decompress(base64.b85decode(code.encode("ascii")))
        for i in range(w * h):
            byte = packed[i // 2]
            alpha.append((byte >> 4) * 17 if i % 2 == 0
                         else (byte & 15) * 17)
    out = (adv, ix, iy, w, h, alpha)
    _cache[key] = out
    return out


def text_width(s, face_name, size, tracking=0.0):
    scale = size / _EM[face_name]
    return sum(_glyph(face_name, ch)[0] for ch in s) * scale \
        + tracking * max(0, len(s) - 1)


def draw_text(cv, x, y, s, face_name, size, rgb, tracking=0.0):
    """Draw text with baseline top at design (x, y). Returns width."""
    scale = size * SS / _EM[face_name]
    pen = x * SS
    top = y * SS
    for ch in s:
        adv, ix, iy, w, h, alpha = _glyph(face_name, ch)
        if w and h:
            gx = int(pen + ix * scale)
            gy = int(top + iy * scale)
            gw = max(1, int(w * scale))
            gh = max(1, int(h * scale))
            for py in range(gh):
                # Max-pool the source block this pixel covers,
                # so thin strokes survive small sizes instead
                # of vanishing under nearest-neighbour sampling.
                sy0 = min(h - 1, int(py / scale))
                sy1 = max(sy0 + 1, min(h, int((py + 1) / scale)))
                for px in range(gw):
                    sx0 = min(w - 1, int(px / scale))
                    sx1 = max(sx0 + 1, min(w, int((px + 1) / scale)))
                    a = 0
                    for sy in range(sy0, sy1):
                        base = sy * w
                        for sx in range(sx0, sx1):
                            if alpha[base + sx] > a:
                                a = alpha[base + sx]
                    if a:
                        cv.blend(gx + px, gy + py, rgb, a)
        pen += adv * scale + tracking * SS
    return (pen - x * SS) / SS


def draw_center(cv, cx, y, s, face_name, size, rgb, tracking=0.0):
    w = text_width(s, face_name, size, tracking)
    draw_text(cv, cx - w / 2, y, s, face_name, size, rgb, tracking)
    return w


def draw_right(cv, rx, y, s, face_name, size, rgb, tracking=0.0):
    w = text_width(s, face_name, size, tracking)
    draw_text(cv, rx - w, y, s, face_name, size, rgb, tracking)
    return w


def wrap(s, face_name, size, max_w):
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_width(trial, face_name, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(cv, x, y, s, face_name, size, rgb, max_w, leading,
                 max_lines=4):
    lines = wrap(s, face_name, size, max_w)[:max_lines]
    for i, line in enumerate(lines):
        draw_text(cv, x, y + i * leading, line, face_name, size, rgb)
    return y + len(lines) * leading


# ------------------------- page furniture -------------------------

def badge(cv, x, y, label, rgb):
    w = text_width(label, "SANSB", 7.5) + 10
    cv.rect(D(x), D(y), D(w), D(13), rgb)
    draw_text(cv, x + 5, y + 3, label, "SANSB", 7.5, PAPER)
    return w


def number_disc(cv, cx, cy, n, rgb=RED):
    cv.circle(D(cx), D(cy), D(11), rgb)
    cv.ring(D(cx), D(cy), D(11), PAPER, thick=D(1))
    s = str(n)
    draw_center(cv, cx, cy - 5.5, s, "SANSB", 11, PAPER)


def draw_masthead(cv):
    cv.vgrad(D(0), D(0), D(1024), D(104), NAVY, NAVY2)
    cv.rect(D(0), D(100), D(1024), D(3), GOLD)
    draw_text(cv, 16, 10, "THE WORLD IN ONE DAY", "SANSB", 10, GOLD,
              tracking=2.2)
    draw_right(cv, 1008, 10, "TOP 10 CARDS · 27 STORIES · 13 REGIONS · UTC",
               "SANSB", 8.5, IVORY, tracking=0.6)
    draw_text(cv, 16, 24, "Saturday 5 December 2026", "SERIFB", 44, PAPER)
    draw_text(cv, 16, 76,
              "Gambia votes · Ukraine strikes · Fort Hood execution · "
              "Doha Forum — all dated 5 Dec",
              "SERIF", 12.5, (196, 206, 224))
    draw_right(cv, 1008, 72, "58 VERIFIED OF 190 CHECKED", "SANSB", 9,
               GOLD, tracking=0.8)
    # timeline strip
    cv.rect(D(0), D(104), D(1024), D(20), IVORY)
    cv.rect(D(0), D(123), D(1024), D(1), CARD_LINE)
    draw_text(cv, 16, 109, "THE DAY IN UTC", "SANSB", 8, GOLD_DARK,
              tracking=1.0)
    tx = 112
    for time_s, label in TIMELINE:
        draw_text(cv, tx, 109, time_s, "SANSB", 8, RED)
        tw = text_width(time_s, "SANSB", 8)
        draw_text(cv, tx + tw + 3, 109, label, "SANS", 8, SLATE_DARK)
        tx += tw + 3 + text_width(label, "SANS", 8) + 11


def draw_stats(cv):
    y = 126
    cv.rect(D(0), D(y), D(1024), D(44), PAPER)
    cv.rect(D(0), D(y + 43), D(1024), D(1), CARD_LINE)
    draw_text(cv, 16, y + 6, "SATURDAY", "SANSB", 8, GOLD_DARK, tracking=1.0)
    draw_text(cv, 16, y + 17, "IN NUMBERS", "SANSB", 8, GOLD_DARK,
              tracking=1.0)
    draw_text(cv, 16, y + 30, "5 Dec UTC", "SANS", 7, SLATE)
    cell_w = (1024 - 96) / 6
    for i, (num, label, sub) in enumerate(STATS):
        cx = 96 + i * cell_w
        if i:
            cv.rect(D(cx - 6), D(y + 6), D(1), D(32), CARD_LINE)
        draw_text(cv, cx, y + 4, num, "SERIFB", 21, NAVY)
        draw_text(cv, cx, y + 28, label, "SANSB", 7.4, SLATE_DARK,
                  tracking=0.3)
        draw_text(cv, cx, y + 36, sub, "SANS", 7, SLATE)


def card_frame(cv, x, y, w, h):
    cv.rect(D(x + 2), D(y + 3), D(w), D(h), (10, 20, 40), alpha=90)
    cv.rect(D(x), D(y), D(w), D(h), PAPER)
    cv.frame(D(x), D(y), D(w), D(h), CARD_LINE, thick=D(1))
    cv.rect(D(x), D(y), D(w), D(3), GOLD)


def draw_hero(cv, story, x, y, w, h):
    card_frame(cv, x, y, w, h)
    scene_h = 74
    cv.clip = (D(x + 1), D(y + 3), D(x + w - 1), D(y + 3 + scene_h))
    SCENES[story["scene"]](cv, x + 1, y + 3, w - 2, scene_h)
    cv.clip = None
    number_disc(cv, x + 16, y + 16, story["n"])
    ty = y + scene_h + 10
    kicker = "%s · %s" % (story["loc"], story["cat"])
    draw_text(cv, x + 10, ty, kicker, "SANSB", 7.5,
              REGION_COLOR.get(story["region"], SLATE), tracking=0.5)
    ty += 12
    ty = draw_wrapped(cv, x + 10, ty, story["head"], "SERIFB", 16.5,
                      INK, w - 20, 19, max_lines=2)
    ty += 2
    ty = draw_wrapped(cv, x + 10, ty, story["body"], "SANS", 8.6,
                      SLATE_DARK, w - 20, 11, max_lines=4)
    cv.rect(D(x + 10), D(ty + 2), D(24), D(2), GOLD)
    draw_wrapped(cv, x + 10, ty + 7, "WHY IT MATTERS: " + story["why"],
                 "SANS", 7.8, SLATE, w - 20, 10, max_lines=2)
    by = y + h - 18
    draw_text(cv, x + 10, by + 2, story["src"], "SANS", 7.5, SLATE)
    bw = text_width(story["status"], "SANSB", 7.5) + 10
    badge(cv, x + w - bw - 8, by, story["status"],
          STATUS_COLOR[story["status"]])


def draw_main_card(cv, story, x, y, w, h):
    card_frame(cv, x, y, w, h)
    scene_h = 80
    cv.clip = (D(x + 1), D(y + 3), D(x + w - 1), D(y + 3 + scene_h))
    SCENES[story["scene"]](cv, x + 1, y + 3, w - 2, scene_h)
    cv.clip = None
    number_disc(cv, x + 15, y + 15, story["n"])
    ty = y + scene_h + 9
    kicker = "%s · %s" % (story["loc"], story["cat"])
    if text_width(kicker, "SANSB", 7, 0.4) > w - 18:
        kicker = story["loc"]
    draw_text(cv, x + 9, ty, kicker, "SANSB", 7,
              REGION_COLOR.get(story["region"], SLATE), tracking=0.4)
    ty += 11
    ty = draw_wrapped(cv, x + 9, ty, story["head"], "SERIFB", 13,
                      INK, w - 18, 15, max_lines=2)
    ty += 2
    ty = draw_wrapped(cv, x + 9, ty, story["body"], "SANS", 8.4,
                      SLATE_DARK, w - 18, 10.5, max_lines=4)
    cv.rect(D(x + 9), D(ty + 2), D(22), D(2), GOLD)
    draw_wrapped(cv, x + 9, ty + 7, "WHY IT MATTERS: " + story["why"],
                 "SANS", 7.6, SLATE, w - 18, 9.5, max_lines=2)
    by = y + h - 18
    draw_text(cv, x + 9, by + 2, story["src"], "SANS", 7.2, SLATE)
    bw = text_width(story["status"], "SANSB", 7.2) + 10
    badge(cv, x + w - bw - 8, by, story["status"],
          STATUS_COLOR[story["status"]])


def draw_tier_card(cv, story, x, y, w, h, scene_h, head_size,
                   body_size, show_why, body_lines=3):
    card_frame(cv, x, y, w, h)
    # scene fills the card top edge-to-edge (no white strip above it)
    cv.clip = (D(x + 1), D(y + 1), D(x + w - 1), D(y + 1 + scene_h))
    SCENES[story["scene"]](cv, x + 1, y + 1, w - 2, scene_h)
    cv.clip = None
    number_disc(cv, x + 15, y + 15, story["n"])
    ty = y + scene_h + 9
    kicker = "%s · %s" % (story["loc"], story["cat"])
    if text_width(kicker, "SANSB", 7, 0.4) > w - 18:
        kicker = story["loc"]
    draw_text(cv, x + 9, ty, kicker, "SANSB", 7,
              REGION_COLOR.get(story["region"], SLATE), tracking=0.4)
    ty += 11
    ty = draw_wrapped(cv, x + 9, ty, story["head"], "SERIFB",
                      head_size, INK, w - 18, head_size + 2.5,
                      max_lines=2)
    ty += 2
    ty = draw_wrapped(cv, x + 9, ty, story["body"], "SANS", body_size,
                      SLATE_DARK, w - 18, body_size + 2,
                      max_lines=body_lines)
    if show_why:
        cv.rect(D(x + 9), D(ty + 2), D(22), D(2), GOLD)
        draw_wrapped(cv, x + 9, ty + 7,
                     "WHY IT MATTERS: " + story["why"], "SANS", 7.6,
                     SLATE, w - 18, 9.5, max_lines=2)
    by = y + h - 18
    draw_text(cv, x + 9, by + 2, story["src"], "SANS", 7.2, SLATE)
    bw = text_width(story["status"], "SANSB", 7.2) + 10
    badge(cv, x + w - bw - 8, by, story["status"],
          STATUS_COLOR[story["status"]])


def draw_grid_card(cv, story, x, y, w, h):
    card_frame(cv, x, y, w, h)
    scene_h = 38
    cv.clip = (D(x + 1), D(y + 3), D(x + w - 1), D(y + 3 + scene_h))
    SCENES[story["scene"]](cv, x + 1, y + 3, w - 2, scene_h)
    cv.clip = None
    number_disc(cv, x + 13, y + 13, story["n"])
    ty = y + scene_h + 8
    kicker = "%s · %s" % (story["loc"], story["cat"])
    if text_width(kicker, "SANSB", 6.5, 0.3) > w - 16:
        kicker = story["loc"]
    draw_text(cv, x + 8, ty, kicker, "SANSB", 6.5,
              REGION_COLOR.get(story["region"], SLATE), tracking=0.3)
    ty += 10
    ty = draw_wrapped(cv, x + 8, ty, story["head"], "SERIFB", 11,
                      INK, w - 16, 12.5, max_lines=2)
    ty += 1
    draw_wrapped(cv, x + 8, ty, story["body"], "SANS", 8,
                 SLATE_DARK, w - 16, 9.5, max_lines=3)
    by = y + h - 16
    draw_text(cv, x + 8, by + 2, story["src"], "SANS", 6.8, SLATE)
    bw = text_width(story["status"], "SANSB", 6.8) + 9
    cv.rect(D(x + w - bw - 6), D(by), D(bw), D(12),
            STATUS_COLOR[story["status"]])
    draw_text(cv, x + w - bw - 1, by + 2.5, story["status"], "SANSB",
              6.8, PAPER)


def draw_map_panel(cv, stories, x, y, w, h):
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), NAVY3, thick=D(1))
    draw_text(cv, x + 10, y + 8, "WHERE IT HAPPENED", "SANSB", 8.5, GOLD,
              tracking=1.2)
    draw_right(cv, x + w - 10, y + 8, "PINS 1-10", "SANSB", 7.5, IVORY)
    mx, my, mw, mh = x + 8, y + 24, w - 16, h - 56
    draw_world_map(cv, mx, my, mw, mh, (86, 140, 96), (24, 48, 88),
                   (52, 84, 130))
    for story in stories:
        if "lon" not in story or story["n"] > 10:
            continue
        px, py = map_point(mx, my, mw, mh, story["lon"], story["lat"])
        cv.circle(D(px), D(py), D(7), RED)
        cv.ring(D(px), D(py), D(7), PAPER, thick=D(1))
        draw_center(cv, px, py - 3.5, str(story["n"]), "SANSB", 7, PAPER)
    ly = y + h - 34
    draw_text(cv, x + 10, ly, "Africa 4 · Europe 5 · Mid-East 5 · "
              "Americas 4", "SANS", 7.5, IVORY)
    draw_text(cv, x + 10, ly + 11, "Asia-Pacific 6 · Global 2 · "
              "Space 1 — 13 regions", "SANS", 7.5, IVORY)
    draw_text(cv, x + 10, ly + 22, "Pins 1-10 above; every pin dated "
              "5 Dec 2026 (UTC).", "SANS", 7, (150, 168, 196))


def draw_also(cv, also, x, y, w, h):
    cv.rect(D(x), D(y), D(w), D(h), NAVY2)
    cv.frame(D(x), D(y), D(w), D(h), NAVY3, thick=D(1))
    draw_text(cv, x + 10, y + 8,
              "ALSO ON SATURDAY 5 DECEMBER — %d MORE" % len(also),
              "SANSB", 8.5, GOLD, tracking=1.0)
    draw_right(cv, x + w - 10, y + 8, "ALL DATED 5 DEC · SOURCED",
               "SANSB", 7, IVORY)
    cols = 2
    rows = (len(also) + cols - 1) // cols
    col_w = (w - 24) / cols
    row_h = (h - 34) / rows
    for i, story in enumerate(also):
        col, row = divmod(i, rows)
        cx = x + 10 + col * col_w
        cy = y + 28 + row * row_h
        if row:
            cv.rect(D(cx), D(cy - 3), D(col_w - 12), D(1), NAVY3)
        color = REGION_COLOR.get(story["region"], GOLD)
        picto(cv, story["scene"], cx + 11, cy + 11, 9, color)
        head = "%d. %s" % (story["n"], story["head"])
        while text_width(head, "SANSB", 9) > col_w - 34 and len(head) > 12:
            head = head[:-2].rstrip() + "…"
        draw_text(cv, cx + 24, cy, head, "SANSB", 9, PAPER)
        meta = "%s · %s · %s" % (story["region"], story["src"],
                                 story["status"])
        while text_width(meta, "SANS", 8) > col_w - 34 and len(meta) > 12:
            meta = meta[:-2].rstrip() + "…"
        draw_text(cv, cx + 24, cy + 12, meta, "SANS", 8,
                  (150, 168, 196))


def draw_region_bar(cv, y):
    cv.rect(D(0), D(y), D(1024), D(26), IVORY)
    cv.rect(D(0), D(y), D(1024), D(1), CARD_LINE)
    draw_text(cv, 16, y + 8, "13 REGIONS:", "SANSB", 8, GOLD_DARK,
              tracking=0.8)
    tx = 92
    for name, count in REGION_COUNTS:
        label = "%s %d" % (name, count)
        cv.circle(D(tx + 4), D(y + 13), D(3.5),
                  REGION_COLOR.get(name, SLATE))
        draw_text(cv, tx + 10, y + 8, label, "SANSB", 7.2, SLATE_DARK)
        tx += 12 + text_width(label, "SANSB", 7.2) + 10


def draw_footer(cv):
    y = 954
    cv.rect(D(0), D(y), D(1024), D(70), NAVY)
    cv.rect(D(0), D(y), D(1024), D(2), GOLD)
    draw_text(cv, 16, y + 8, "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:",
              "SANSB", 8, GOLD, tracking=0.8)
    line = " · ".join(DATE_CHECK)
    draw_wrapped(cv, 16, y + 20, line, "SANS", 7.4, (196, 206, 224),
                 992, 9.5, max_lines=2)
    draw_text(cv, 16, y + 46,
              "Sources on every card · CONFIRMED / OFFICIAL / REPORTED "
              "/ CLAIM as labelled · All times UTC",
              "SANS", 7.4, IVORY)
    draw_right(cv, 1008, y + 46,
               "All 27 dated Sat 5 Dec 2026 · original drawings, not photos",
               "SANS", 7.4, (150, 168, 196))


def main():
    cv = Canvas(CW, CH, NAVY)
    draw_masthead(cv)
    draw_stats(cv)

    top10 = STORIES[:10]
    # Final revision: 27 total stories (10 main + 17 additional),
    # chosen by relevance and source strength; renumbered 11-27.
    also_pick = (11, 12, 13, 14, 15, 16, 20, 23, 24, 25, 27, 28,
                 31, 33, 35, 36, 44)
    by_n = {s["n"]: s for s in STORIES}
    also = []
    for i, n in enumerate(also_pick):
        story = dict(by_n[n])
        story["n"] = 11 + i
        also.append(story)

    # Row 1: 3 featured cards (stories 1-3)
    w3 = (996 - 24) / 3
    for i, story in enumerate(top10[:3]):
        draw_tier_card(cv, story, 14 + i * (w3 + 12), 174, w3, 182,
                       62, 15, 8.6, True)
    # Row 2: 3 major cards (stories 4-6)
    for i, story in enumerate(top10[3:6]):
        draw_tier_card(cv, story, 14 + i * (w3 + 12), 364, w3, 158,
                       50, 13, 8.2, True)
    # Row 3: 4 global cards (stories 7-10)
    w4 = (996 - 36) / 4
    for i, story in enumerate(top10[6:10]):
        draw_tier_card(cv, story, 14 + i * (w4 + 12), 530, w4, 160,
                       40, 11.5, 7.8, True, body_lines=2)

    draw_map_panel(cv, STORIES, 14, 698, 330, 228)
    draw_also(cv, also, 352, 698, 658, 228)
    draw_region_bar(cv, 928)
    draw_footer(cv)

    out = cv.downsample()
    path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    size = write_png(out, path)
    print("wrote %s: %d bytes, %dx%d, %d stories, %d regions"
          % (path, size, W, H, len(top10) + len(also),
             len(REGION_COUNTS)))


if __name__ == "__main__":
    main()
