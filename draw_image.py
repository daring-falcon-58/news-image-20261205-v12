#!/usr/bin/env python3
"""news-image-20261205 v12 — THE SATURDAY FRONT PAGE.

Fresh build: a newspaper front page for Saturday 5 December 2026.
Hero-led (Ukraine), two second stories (Fort Hood, Gambia), three third
stories (Farasan, Reko Diq, South China Sea), a schematic world map with
numbered pins, a UTC timeline, a numbers band, and a short large-type
list of 16 more stories. 24 dated stories in total, every one first
reported Saturday 5 December 2026 (see README.md verdict table).

Deterministic: fixed colours, fixed fonts, fixed JPEG quality, no
randomness, no timestamps. Two runs write byte-identical files.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 229)
INK = (25, 25, 25)
RED = (166, 30, 34)
NAVY = (22, 50, 79)
MUTED = (90, 82, 72)
RULE = (25, 25, 25)
SEA = (191, 211, 230)
LAND = (217, 201, 163)
SKY_NIGHT = (16, 28, 52)
SKY_DAWN = (232, 150, 80)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)      # noqa: E731
SERIF = lambda s: font("DejaVuSerif.ttf", s)             # noqa: E731
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)         # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)               # noqa: E731


def wrap(text, fnt, width, draw):
    """Greedy word wrap to pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(d, x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def centre(d, cx, y, s, fnt, fill=INK):
    d.text((cx, y), s, font=fnt, fill=fill, anchor="ma")


def hline(d, x0, x1, y, fill=RULE, width=1):
    d.line([(x0, y), (x1, y)], fill=fill, width=width)


def num_chip(d, cx, cy, n, r=11):
    """Red numbered circle used on the map and in kickers."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=(255, 255, 255), width=1)
    d.text((cx, cy - 1), str(n), font=SANS_B(13), fill=(255, 255, 255), anchor="mm")


def kicker(d, x, y, n, place):
    num_chip(d, x + 11, y + 8, n, r=10)
    text(d, x + 26, y, place, SANS_B(13), fill=RED)


def scene_frame(d, box):
    d.rectangle(box, outline=INK, width=2)


# ---------------------------------------------------------------- masthead
def draw_masthead(d):
    centre(d, 512, 2, "THE WORLD IN ONE DAY", SERIF_B(56), fill=INK)
    hline(d, 20, 1004, 70, width=3)
    hline(d, 20, 1004, 74, width=1)
    centre(d, 512, 78, "SATURDAY 5 DECEMBER 2026  ·  24 dated stories  ·  every story first reported today  ·  sources named",
           SANS_B(15), fill=NAVY)


# ---------------------------------------------------------------- hero: Ukraine
def scene_kyiv(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # night sky in horizontal bands
    bands = [(16, 28, 52), (22, 38, 68), (30, 50, 84), (38, 62, 98)]
    bh = h // 4
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=c)
    # stars
    for sx, sy in [(40, 18), (120, 10), (210, 24), (330, 12), (430, 20), (520, 8),
                   (80, 34), (280, 32), (470, 34), (560, 28)]:
        d.ellipse([x0 + sx - 1, y0 + sy - 1, x0 + sx + 1, y0 + sy + 1], fill=(255, 255, 220))
    # skyline silhouettes (heights capped so tops stay inside the scene)
    base = y1 - 52
    buildings = [(0, 60, 96), (70, 44, 118), (160, 78, 118), (250, 52, 118),
                 (330, 88, 108), (420, 58, 118), (500, 70, 100)]
    for bx, bw, bhgt in buildings:
        d.rectangle([x0 + bx, base - bhgt, x0 + bx + bw, base], fill=(10, 16, 30))
        # lit windows
        for wy in range(base - bhgt + 8, base - 6, 14):
            for wx in range(bx + 8, bx + bw - 6, 14):
                if (wx * 7 + wy * 3) % 5 == 0:
                    d.rectangle([x0 + wx, wy, x0 + wx + 4, wy + 5], fill=(255, 214, 120))
    # church dome
    d.ellipse([x0 + 545, base - 108, x0 + 575, base - 78], fill=(10, 16, 30))
    d.rectangle([x0 + 557, base - 122, x0 + 563, base - 106], fill=(10, 16, 30))
    # missile arcs (white-orange trails with bright heads)
    for (ax, ay, bx, by, cx, cy) in [(60, 30, 300, 4, 520, 44),
                                     (180, 44, 380, 14, 560, 66),
                                     (20, 52, 220, 26, 430, 80)]:
        pts = []
        for t in range(0, 101, 5):
            tt = t / 100.0
            px = (1 - tt) ** 2 * ax + 2 * (1 - tt) * tt * bx + tt ** 2 * cx
            py = (1 - tt) ** 2 * ay + 2 * (1 - tt) * tt * by + tt ** 2 * cy
            pts.append((x0 + px, y0 + py))
        d.line(pts, fill=(255, 170, 60), width=3)
        d.ellipse([x0 + cx - 4, y0 + cy - 4, x0 + cx + 4, y0 + cy + 4], fill=(255, 240, 180))
    # fire bursts on the skyline (absolute y: base is already absolute)
    import math
    for fx, fy, fr in [(140, base - 10, 16), (470, base - 6, 20)]:
        for k in range(8):
            ang = k * math.pi / 4
            ex = fx + int(fr * 1.7 * math.cos(ang))
            ey = fy + int(fr * 1.7 * math.sin(ang))
            d.line([(x0 + fx, fy), (x0 + ex, ey)], fill=(255, 120, 30), width=3)
        d.ellipse([x0 + fx - fr // 2, fy - fr // 2, x0 + fx + fr // 2, fy + fr // 2],
                  fill=(255, 150, 40))
    # Kaniv dam + river at the bottom
    d.rectangle([x0, y1 - 52, x1, y1 - 30], fill=(120, 125, 130))
    for ax in range(20, w - 20, 46):
        d.arc([x0 + ax, y1 - 52, x0 + ax + 34, y1 - 18], 180, 360, fill=(70, 75, 80), width=3)
    d.rectangle([x0, y1 - 30, x1, y1], fill=(52, 96, 140))
    for wx in range(10, w - 10, 52):
        d.line([(x0 + wx, y1 - 14), (x0 + wx + 26, y1 - 14)], fill=(200, 225, 245), width=2)
    scene_frame(d, box)


def draw_hero(d):
    kicker(d, 20, 96, 1, "UKRAINE — KYIV & KANIV")
    text(d, 20, 114, "RUSSIAN STRIKES KILL 12", SERIF_B(38))
    text(d, 20, 152, "AS MISSILES HIT KYIV AND A DAM", SERIF_B(31), fill=RED)
    scene_kyiv(d, (20, 192, 620, 382))
    # facts column, right of the scene
    fx = 640
    facts = [("12", "killed across Ukraine"),
             ("25", "cruise missiles shot down"),
             ("123", "long-range drones — most downed"),
             ("1 DAM", "Kaniv hydroelectric station hit")]
    fy = 196
    for big, small in facts:
        text(d, fx, fy, big, SERIF_B(34), fill=NAVY)
        for i, ln in enumerate(wrap(small, SANS(15), 1004 - fx - 120, d)):
            text(d, fx + 128, fy + 6 + i * 18, ln, SANS(15))
        fy += 45


# ---------------------------------------------------------------- row 2 scenes
def scene_forthood(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    # dawn sky bands
    bands = [(240, 170, 100), (232, 140, 80), (220, 110, 70), (200, 90, 70)]
    bh = h // 4
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=c)
    # low sun
    d.ellipse([x0 + w - 70, y0 + 8, x0 + w - 34, y0 + 44], fill=(255, 236, 180))
    # ground
    d.rectangle([x0, y1 - 18, x1, y1], fill=(74, 84, 60))
    # fence: posts + two rails
    for px in range(14, w - 10, 34):
        d.rectangle([x0 + px, y1 - 44, x0 + px + 5, y1 - 18], fill=(60, 45, 30))
    d.rectangle([x0, y1 - 40, x1, y1 - 36], fill=(60, 45, 30))
    d.rectangle([x0, y1 - 28, x1, y1 - 24], fill=(60, 45, 30))
    # flag on a pole, left
    fx, fy = x0 + 26, y0 + 10
    d.rectangle([fx, fy, fx + 4, y1 - 18], fill=(40, 40, 40))
    for i in range(7):
        d.rectangle([fx + 4, fy + i * 5, fx + 74, fy + (i + 1) * 5],
                    fill=(178, 34, 52) if i % 2 == 0 else (255, 255, 255))
    d.rectangle([fx + 4, fy, fx + 32, fy + 20], fill=(30, 50, 90))
    scene_frame(d, box)


def scene_gambia(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(214, 232, 240))
    # ground
    d.rectangle([x0, y1 - 14, x1, y1], fill=(222, 196, 140))
    # a row of three voting drums (party colours) at a polling station
    cols = [(34, 139, 80), (200, 170, 40), (30, 90, 160)]
    dw, gap = 86, 20
    total = 3 * dw + 2 * gap
    sx = x0 + (w - total) // 2
    for i, col in enumerate(cols):
        dx = sx + i * (dw + gap)
        d.rectangle([dx, y0 + 16, dx + dw, y1 - 10], fill=col)
        d.ellipse([dx, y0 + 8, dx + dw, y0 + 24], fill=(255, 255, 255))
        d.ellipse([dx + 7, y0 + 11, dx + dw - 7, y0 + 21], fill=(60, 60, 60))
        # candidate photo dot on each drum
        d.ellipse([dx + 33, y0 + 28, dx + 53, y0 + 40], fill=(255, 220, 180))
    # marble dropping into the middle drum, with a dashed drop path + bell chime
    mx = sx + dw + gap + dw // 2
    d.ellipse([mx - 7, y0 + 1, mx + 7, y0 + 15], fill=(255, 255, 255), outline=INK, width=1)
    d.arc([mx + 12, y0 + 2, mx + 28, y0 + 18], -60, 60, fill=INK, width=2)
    d.arc([mx + 18, y0 - 2, mx + 36, y0 + 22], -60, 60, fill=INK, width=1)
    scene_frame(d, box)


def story_block(d, x, y, w, n, place, headline, deck, scene_fn, scene_h, head_size):
    """Kicker + scene + headline (up to 2 lines) + one deck line."""
    kicker(d, x, y, n, place)
    sy = y + 22
    scene_fn(d, (x, sy, x + w, sy + scene_h))
    hy = sy + scene_h + 6
    lines = wrap(headline, SERIF_B(head_size), w, d)
    for i, ln in enumerate(lines[:2]):
        text(d, x, hy + i * (head_size + 3), ln, SERIF_B(head_size))
    dy = hy + len(lines[:2]) * (head_size + 3) + 2
    for ln in wrap(deck, SANS(12), w, d)[:1]:
        text(d, x, dy, ln, SANS(12), fill=MUTED)


def draw_row2(d):
    y = 390
    story_block(d, 20, y, 482, 2, "FORT HOOD, TEXAS",
                "FIRST U.S. MILITARY EXECUTION IN 65 YEARS",
                "Hasan, the 2009 gunman, dies by firing squad, 1:17 p.m.",
                scene_forthood, 52, 16)
    story_block(d, 522, y, 482, 3, "BANJUL, THE GAMBIA",
                "GAMBIA VOTES WITH MARBLES",
                "Barrow seeks a third term; 1.15m voters, polls 8–5.",
                scene_gambia, 52, 16)


# ---------------------------------------------------------------- row 3 scenes
def scene_farasan(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(168, 200, 224))
    # sea
    d.rectangle([x0, y1 - 22, x1, y1], fill=(52, 96, 140))
    for wx in range(8, w - 8, 40):
        d.line([(x0 + wx, y1 - 12), (x0 + wx + 22, y1 - 12)], fill=(200, 225, 245), width=2)
    # pier: deck + posts
    d.rectangle([x0 + 20, y0 + h - 40, x0 + w - 60, y0 + h - 32], fill=(120, 85, 50))
    for px in range(30, w - 70, 30):
        d.rectangle([x0 + px, y0 + h - 32, x0 + px + 5, y1 - 20], fill=(90, 62, 36))
    # missile arc + burst at the pier end
    pts = []
    for t in range(0, 101, 5):
        tt = t / 100.0
        px = (1 - tt) ** 2 * 20 + 2 * (1 - tt) * tt * 150 + tt ** 2 * (w - 70)
        py = (1 - tt) ** 2 * 6 + 2 * (1 - tt) * tt * 2 + tt ** 2 * (h - 40)
        pts.append((x0 + px, y0 + py))
    d.line(pts, fill=(255, 255, 255), width=2)
    bx, by = x0 + w - 70, y0 + h - 40
    for k in range(8):
        ang = k * 3.14159 / 4
        import math
        ex = bx + int(16 * math.cos(ang))
        ey = by + int(16 * math.sin(ang))
        d.line([(bx, by), (ex, ey)], fill=(255, 120, 30), width=3)
    d.ellipse([bx - 8, by - 8, bx + 8, by + 8], fill=(255, 150, 40))
    scene_frame(d, box)


def scene_rekodiq(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 222, 180))
    # sun + mountains
    d.ellipse([x0 + w - 52, y0 + 6, x0 + w - 24, y0 + 34], fill=(255, 200, 90))
    d.polygon([(x0, y1 - 26), (x0 + 70, y0 + 18), (x0 + 140, y1 - 26)], fill=(190, 160, 110))
    d.polygon([(x0 + 110, y1 - 26), (x0 + 190, y0 + 26), (x0 + 260, y1 - 26)], fill=(175, 145, 100))
    # desert ground
    d.rectangle([x0, y1 - 26, x1, y1], fill=(214, 178, 120))
    # mine headframe
    hx = x0 + 24
    d.polygon([(hx, y1 - 26), (hx + 16, y0 + 12), (hx + 32, y1 - 26)], outline=INK, width=2)
    d.line([(hx + 4, y0 + 34), (hx + 28, y0 + 34)], fill=INK, width=2)
    d.line([(hx + 8, y0 + 20), (hx + 24, y0 + 20)], fill=INK, width=2)
    # dump truck
    tx, ty = x0 + w - 150, y1 - 44
    d.rectangle([tx, ty, tx + 96, ty + 18], fill=(200, 90, 30))
    d.rectangle([tx + 96, ty + 4, tx + 128, ty + 18], fill=(220, 110, 40))
    d.rectangle([tx + 102, ty + 7, tx + 118, ty + 14], fill=(180, 225, 245))
    for wx in (tx + 16, tx + 72, tx + 112):
        d.ellipse([wx, ty + 16, wx + 16, ty + 32], fill=(30, 30, 30))
        d.ellipse([wx + 5, ty + 21, wx + 11, ty + 27], fill=(150, 150, 150))
    scene_frame(d, box)


def scene_sea(d, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(178, 206, 228))
    d.rectangle([x0, y1 - 24, x1, y1], fill=(52, 96, 140))
    for wx in range(8, w - 8, 44):
        d.line([(x0 + wx, y1 - 12), (x0 + wx + 24, y1 - 12)], fill=(200, 225, 245), width=2)
    # Chinese coast guard ship (grey, red stripe) left
    sx = x0 + 16
    d.polygon([(sx, y1 - 24), (sx + 110, y1 - 24), (sx + 100, y1 - 8), (sx + 8, y1 - 8)], fill=(120, 125, 130))
    d.rectangle([sx + 30, y1 - 44, sx + 80, y1 - 24], fill=(200, 200, 200))
    d.rectangle([sx + 8, y1 - 14, sx + 102, y1 - 11], fill=(178, 34, 52))
    # Philippine flagship (white) right
    px = x0 + w - 140
    d.polygon([(px, y1 - 24), (px + 116, y1 - 24), (px + 106, y1 - 8), (px + 10, y1 - 8)], fill=(240, 240, 240))
    d.rectangle([px + 34, y1 - 42, px + 78, y1 - 24], fill=(255, 255, 255), outline=INK, width=1)
    # water-cannon arc from the grey ship to the white one
    pts = []
    for t in range(0, 101, 5):
        tt = t / 100.0
        qx = (1 - tt) ** 2 * (sx + 104) + 2 * (1 - tt) * tt * (sx + 190) + tt ** 2 * (px + 20)
        qy = (1 - tt) ** 2 * (y1 - 40) + 2 * (1 - tt) * tt * (y0 + 2) + tt ** 2 * (y1 - 36)
        pts.append((qx, qy))
    d.line(pts, fill=(110, 175, 225), width=5)
    for dx, dy in [(px + 8, y1 - 44), (px + 16, y1 - 50), (px + 2, y1 - 36)]:
        d.ellipse([dx, dy, dx + 6, dy + 6], fill=(110, 175, 225))
    scene_frame(d, box)


def draw_row3(d):
    y = 528
    story_block(d, 20, y, 320, 4, "RED SEA",
                "HOUTHI MISSILE HITS FARASAN",
                "Missile hits Farasan pier; Riyadh one downed.",
                scene_farasan, 46, 15)
    story_block(d, 352, y, 320, 5, "BALOCHISTAN, PAKISTAN",
                "REKO DIQ SIEGE ENDS",
                "8 dead, 7 gunmen killed, 1,000+ workers freed.",
                scene_rekodiq, 46, 15)
    story_block(d, 684, y, 320, 6, "SOUTH CHINA SEA",
                "WATER CANNON AT SEA",
                "China fires twice at BRP Teresa Magbanua.",
                scene_sea, 46, 15)


# ---------------------------------------------------------------- map + timeline
def _lonlat_to_xy(lon, lat, x0, y0, w, h):
    # equirectangular, lon -170..190, lat 75..-55
    return (x0 + (lon + 170) / 360.0 * w, y0 + (75 - lat) / 130.0 * h)


CONTINENTS = {
    "NA": [(-168, 66), (-140, 70), (-120, 71), (-100, 69), (-85, 68), (-80, 62),
           (-76, 58), (-70, 45), (-74, 38), (-80, 32), (-84, 28), (-90, 21),
           (-96, 18), (-102, 20), (-108, 23), (-115, 28), (-124, 40), (-124, 50),
           (-140, 60), (-162, 60)],
    "SA": [(-80, 10), (-70, 12), (-60, 5), (-50, 0), (-40, -5), (-35, -10),
           (-40, -20), (-50, -30), (-60, -38), (-68, -45), (-73, -50), (-70, -35),
           (-75, -20), (-80, -10), (-82, 0)],
    "AF": [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
           (40, 15), (48, 11), (51, 12), (43, 0), (40, -10), (35, -20), (30, -30),
           (20, -35), (15, -28), (12, -18), (13, -5), (9, 4), (0, 5), (-8, 5), (-15, 10)],
    "EU": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
           (18, 56), (20, 54), (25, 60), (30, 65), (35, 68), (40, 68), (45, 60),
           (40, 55), (35, 50), (30, 46), (28, 42), (23, 40), (18, 40), (12, 44),
           (8, 44), (3, 42), (0, 39), (-2, 37), (-6, 36)],
    "AS": [(40, 68), (60, 70), (80, 73), (100, 77), (120, 73), (140, 72), (160, 70),
           (178, 66), (170, 60), (160, 55), (150, 60), (140, 50), (135, 43),
           (130, 38), (127, 35), (122, 32), (120, 25), (115, 22), (108, 18),
           (105, 10), (100, 8), (98, 15), (95, 20), (90, 22), (85, 20), (80, 15),
           (75, 10), (70, 23), (65, 25), (60, 25), (55, 26), (50, 30), (48, 30),
           (44, 29), (40, 36), (38, 42), (40, 55), (42, 65)],
    "OC": [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
           (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
           (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
           (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
}

PINS = [(1, 30.5, 50.5, "KYIV"), (2, -99, 31, "TEXAS"), (3, -16.6, 13.5, "BANJUL"),
        (4, 42, 16.7, "FARASAN"), (5, 62.3, 29, "REKO DIQ"), (6, 118, 18, "S. CHINA SEA")]


def draw_map(d):
    x0, y0, x1, y1 = 20, 646, 556, 746
    d.rectangle([x0, y0, x1, y1], fill=SEA, outline=INK, width=1)
    text(d, x0 + 8, y0 + 4, "WHERE IT HAPPENED", SANS_B(12), fill=NAVY)
    mx0, my0, mw, mh = x0 + 8, y0 + 20, x1 - x0 - 16, y1 - y0 - 28
    for pts in CONTINENTS.values():
        xy = [_lonlat_to_xy(lon, lat, mx0, my0, mw, mh) for lon, lat in pts]
        d.polygon(xy, fill=LAND, outline=(120, 105, 70))
    for n, lon, lat, label in PINS:
        px, py = _lonlat_to_xy(lon, lat, mx0, my0, mw, mh)
        num_chip(d, int(px), int(py), n, r=9)
        if n == 4:      # Farasan: label below the pin (Reko Diq sits right of it)
            text(d, int(px) - 24, int(py) + 11, label, SANS_B(10), fill=INK)
        elif n == 5:    # Reko Diq: label above the pin
            text(d, int(px) + 12, int(py) - 17, label, SANS_B(10), fill=INK)
        else:
            lx = int(px) + 12
            if lx + 70 > x1:
                lx = int(px) - 78
            text(d, lx, int(py) - 6, label, SANS_B(10), fill=INK)


TIMELINE = [("04:00", "Farasan pier hit; Riyadh missile downed"),
            ("08:00", "Gambia polls open"),
            ("13:05", "Bitcoin $41,399, down 13.8%"),
            ("17:00", "Reko Diq siege ends"),
            ("17:25", "Water cannon in the South China Sea"),
            ("19:17", "Fort Hood execution, 1:17 p.m. CT")]


def draw_timeline(d):
    x0, y0, x1, y1 = 572, 646, 1004, 746
    d.rectangle([x0, y0, x1, y1], outline=INK, width=1)
    text(d, x0 + 8, y0 + 4, "THE DAY IN UTC", SANS_B(12), fill=NAVY)
    ry = y0 + 24
    for i, (t, ev) in enumerate(TIMELINE):
        yy = ry + i * 13
        text(d, x0 + 8, yy, t, SANS_B(12), fill=RED)
        text(d, x0 + 62, yy, ev, SANS(12))


# ---------------------------------------------------------------- numbers + list
def draw_numbers(d):
    y0, y1 = 752, 780
    d.rectangle([20, y0, 1004, y1], fill=NAVY)
    text(d, 32, y0 + 7, "BY THE NUMBERS", SANS_B(14), fill=(255, 214, 120))
    items = [("12", "killed in Ukraine"), ("$41,399", "Bitcoin, −13.8%"),
             ("1,146,474", "registered in Gambia"), ("2,862,400", "registered in South Sudan")]
    x = 200
    for big, small in items:
        text(d, x, y0 + 6, big, SERIF_B(16), fill=(255, 255, 255))
        bw = d.textlength(big, font=SERIF_B(16))
        text(d, x + bw + 6, y0 + 9, small, SANS(11), fill=(210, 220, 235))
        x += bw + 6 + d.textlength(small, font=SANS(11)) + 18


LIST_A = [
    ("INDIA", "IOC approves $1.8B green-ammonia projects"),
    ("DOHA", "Forum opens: “Redefining Global Trust”"),
    ("INDIA", "SpiceJet grounds scheduled flights, Dec 5–10"),
    ("INDIAN OCEAN", "MH370 search resumes Sunday, families say"),
    ("NEW YORK", "Dow −0.8%, S&P −1.5%, Nasdaq −2.4%"),
    ("CALIFORNIA", "Trump speaks at the Reagan Library"),
    ("SPACE", "China's Tianwen-2 samples asteroid Kamo'oalewa"),
    ("ABU DHABI", "Hadjar takes first F1 pole, 1:23.956"),
]
LIST_B = [
    ("SWIMMING", "Marchand 400m medley world record, 3:52.23"),
    ("FUJIAN", "Tunnel fire kills 26"),
    ("NIGERIA", "50+ killed in Plateau villages"),
    ("AFRICA", "Ebola passes 12,500 cases, 6,166 dead"),
    ("LONDON", "MI6 chief warns of “catastrophic” AI risks"),
    ("NEW ZEALAND", "Labour wins second recount in Wairarapa"),
    ("SOUTH SUDAN", "Warrap drought: 736,000 face acute hunger"),
    ("GERMANY", "AfD seeks first state premier in Saxony-Anhalt"),
]


def draw_list(d):
    text(d, 20, 786, "THE REST OF THE DAY", SERIF_B(16))
    hline(d, 210, 1004, 796, width=1)
    y = 806
    for col, items in ((20, LIST_A), (522, LIST_B)):
        yy = y
        for place, item in items:
            text(d, col, yy, place, SANS_B(12), fill=RED)
            pw = d.textlength(place, font=SANS_B(12))
            text(d, col + pw + 6, yy, "— " + item, SANS(12))
            yy += 20


# ---------------------------------------------------------------- footer
def draw_footer(d):
    y = 972
    hline(d, 20, 1004, y - 4, width=1)
    lines = wrap("DATE CHECK — Every story first reported Saturday 5 December 2026. "
                 "NOT today: Yoon's sentence cut (Seoul, Fri Dec 4) · generic lenacapavir reached "
                 "Zambia Nov 25 · Gaza meningitis warning (WHO, Fri Dec 4) · RBI rate hike (Fri Dec 4).",
                 SANS(12), 984, d)
    for i, ln in enumerate(lines):
        text(d, 20, y + i * 15, ln, SANS(12), fill=MUTED)
    fy = y + len(lines) * 15 + 2
    text(d, 20, fy, "Sources: Reuters, AP, CNN, Xinhua, SPA, BBC, QNA, FIA, Global Fund, NEC.  All scenes drawn; no photographs.",
         SANS(12), fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_hero(d)
    draw_row2(d)
    draw_row3(d)
    draw_map(d)
    draw_timeline(d)
    draw_numbers(d)
    draw_list(d)
    draw_footer(d)
    img.save(OUT, "JPEG", quality=88)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
