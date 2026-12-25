#!/usr/bin/env python3
"""Robot, tree arm and a Christmas gift: a 14 s coloured ASCII animation.

    pip install numpy pillow pygame
    python robot_tree_arm_gift.py                    # window (safe smooth cache)
    python robot_tree_arm_gift.py --export out.mp4   # video file (needs ffmpeg)

Space pause, R restart, S screenshot, Esc quit
The title font is a subset of Great Vibes (SIL Open Font License).
"""
import base64
import io
import math
import random
import subprocess
import sys
import time

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

FPS, DURATION = 30, 14.0
CW, CH = 6, 11                       # one character cell
COLS, ROWS = 160, 98
W, H = COLS * CW, ROWS * CH

FONT_DATA = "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"


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def smooth(t, a, b):
    u = clamp((t - a) / (b - a))
    return u * u * (3 - 2 * u)


def mix(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def rgb(c, k=1.0):
    return tuple(int(clamp(v * k, 0, 255)) for v in c)


def mono_font(size):
    for name in ("consolab.ttf", "DejaVuSansMono-Bold.ttf", "Menlo.ttc",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default()


# ---------------------------------------------------------------- ASCII renderer (fast)
RAMP = " .,:;-=+*oxO#%8&@"
EDGES = "|/-\\_"
CHARS = RAMP + EDGES
BLOOM_LUT = [max(0, v - 90) for v in range(256)] * 3


def build_atlas():
    font = mono_font(10)
    out = np.zeros((len(CHARS), CH, CW), np.uint8)
    for i, ch in enumerate(CHARS):
        im = Image.new("L", (CW, CH), 0)
        ImageDraw.Draw(im).text((CW / 2, CH / 2), ch, 255, font=font, anchor="mm")
        out[i] = np.asarray(im)
    return out


ATLAS = build_atlas()
ATLAS_F = ATLAS.astype(np.float32) / 255.0
LUM_W = np.array([0.30, 0.55, 0.15], np.float32)


def to_ascii(img):
    """RGB picture (W x H) -> coloured glyphs with edge strokes."""
    cell = np.asarray(img.resize((COLS, ROWS), Image.BOX), np.float32)
    lum = (cell @ LUM_W) * (1.0 / 255.0)
    idx = np.clip((np.power(cell.max(2) * (1.0 / 255.0), 0.9) *
                  (len(RAMP) - 1)).astype(np.int32), 0, len(RAMP) - 1)

    p = np.pad(lum, 1, mode="edge")
    gx = (p[:-2, 2:] + 2.0 * p[1:-1, 2:] + p[2:, 2:]) - \
        (p[:-2, :-2] + 2.0 * p[1:-1, :-2] + p[2:, :-2])
    gy = (p[2:, :-2] + 2.0 * p[2:, 1:-1] + p[2:, 2:]) - \
        (p[:-2, :-2] + 2.0 * p[:-2, 1:-1] + p[:-2, 2:])
    mag = np.hypot(gx, gy)
    ang = np.degrees(np.arctan2(gy, gx)) % 180.0
    stroke = np.select([ang < 22.5, ang < 67.5, ang < 112.5, ang < 157.5], [0, 1, 2, 3], 0)
    stroke = np.where((stroke == 2) & (gy < 0), 4, stroke)
    edge = mag > 0.55
    idx = np.where(edge, len(RAMP) + stroke, idx)

    fg = np.clip(cell *
                 np.where(edge, 1.65, 1.38)[..., None] +
                 np.where(edge, 22.0, 6.0)[..., None], 0, 255)
    bg = cell * 0.46
    m = ATLAS_F[idx].transpose(0, 2, 1, 3).reshape(H, W, 1)
    fg_big = fg.repeat(CH, axis=0).repeat(CW, axis=1)
    bg_big = bg.repeat(CH, axis=0).repeat(CW, axis=1)
    return Image.fromarray((bg_big + (fg_big - bg_big) * m).astype(np.uint8))


def add_bloom(picture):
    small = picture.resize((W // 4, H // 4), Image.BOX).point(BLOOM_LUT)
    small = small.filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    return ImageChops.add(picture, small)


# ---------------------------------------------------------------- the room
WINDOW = (26, 164, 244, 482)
FLOOR = 884


def paint_static():
    rng = random.Random(11)
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(FLOOR):
        d.line([(0, y), (W, y)], fill=rgb(mix((24, 22, 46), (66, 40, 62), y / FLOOR)))
    for y in range(FLOOR, H):
        d.line([(0, y), (W, y)], fill=rgb(mix((92, 56, 40), (38, 24, 24), (y - FLOOR) / (H - FLOOR))))
    for y in (FLOOR, 918, 966, 1030):
        d.line([(0, y), (W, y)], fill=(130, 84, 56), width=3)
    for _ in range(28):
        x, y = rng.randrange(W), rng.choice((918, 966, 1030))
        d.line([(x, y), (x + (x - W / 2) * 0.08, y + 36)], fill=(56, 34, 28), width=3)

    x0, y0, x1, y1 = 34, 214, 262, 560
    town = img.copy()
    d = ImageDraw.Draw(town)
    for y in range(y0, y1):
        u = (y - y0) / (y1 - y0)
        c = mix((30, 44, 100), (196, 112, 118), u /
                0.7) if u < 0.7 else mix((196, 112, 118), (110, 120, 170), (u - 0.7) / 0.3)
        d.line([(x0, y), (x1, y)], fill=rgb(c))
    d.ellipse((188, 244, 222, 278), fill=(240, 232, 200))
    d.ellipse((179, 238, 209, 268), fill=(46, 58, 112))
    for hx, hw, hh, col in ((40, 58, 66, (70, 46, 72)), (100, 48, 94, (48, 50, 88)),
                            (150, 62, 58, (84, 50, 60)), (208, 40, 80, (56, 52, 84))):
        base = 516
        d.rectangle((hx, base - hh, hx + hw, base), fill=col)
        d.polygon([(hx - 7, base - hh), (hx + hw / 2, base - hh - 30),
                  (hx + hw + 7, base - hh)], fill=(222, 228, 248))
        for wx in range(hx + 9, hx + hw - 12, 20):
            for wy in range(base - hh + 14, base - 16, 24):
                if rng.random() < 0.75:
                    d.rectangle((wx, wy, wx + 9, wy + 11), fill=(255, 196, 92))
    d.pieslice((x0 - 60, 500, 190, 610), 180, 360, fill=(206, 214, 242))
    d.pieslice((110, 506, x1 + 80, 620), 180, 360, fill=(224, 230, 250))
    d.rectangle((x0, 540, x1, y1), fill=(214, 222, 246))
    x0, y0, x1, y1 = WINDOW
    img.paste(town.crop((34, 214, 34 + x1 - x0, 214 + y1 - y0)), (x0, y0))
    d = ImageDraw.Draw(img)
    d.rectangle((x0 - 10, y0 - 10, x1 + 10, y1 + 10), outline=(150, 104, 76), width=12)
    d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=(150, 104, 76), width=8)
    d.line([(x0, 380), (x1, 380)], fill=(150, 104, 76), width=8)
    d.rectangle((x0 - 24, y1 + 8, x1 + 24, y1 + 28), fill=(178, 128, 92))
    d.rounded_rectangle((x0 - 18, y1, x1 + 14, y1 + 12), 6, fill=(232, 238, 255))
    return img


BRANCHES = [
    ((990, 70), (680, 188), 30), ((990, 190), (746, 300), 34), ((990, 330), (692, 438), 40),
    ((990, 480), (770, 586), 34), ((990, 610), (722, 704), 40), ((990, 760), (806, 846), 30),
    ((900, 0), (720, 74), 16),
]
ORNAMENTS = [
    (0, 0.82, 34, 19, (228, 44, 58)), (1, 0.72, 62, 16,
                                       (250, 186, 52)), (2, 0.86, 40, 21, (70, 150, 235)),
    (3, 0.66, 36, 15, (214, 92, 190)), (4, 0.88, 38, 19,
                                        (228, 44, 58)), (2, 0.40, 74, 14, (90, 210, 160)),
    (6, 0.80, 44, 13, (250, 186, 52)),
]

TREE_NEEDLES = []
for _i in range(len(BRANCHES)):
    _rng = random.Random(100 + _i)
    _branch = []
    for _k in range(27):
        _size = 46 * (1 - _k / 34)
        _pair = []
        for _side in (-1, 1):
            _dx = -_size * _rng.uniform(0.3, 0.8)
            _dy = _side * _size * _rng.uniform(0.35, 0.95)
            _col = rgb((34, 128, 78), _rng.uniform(0.75, 1.2))
            _pair.append((_dx, _dy, _col))
        _branch.append(_pair)
    TREE_NEEDLES.append(_branch)

_wx0, _wy0, _wx1, _wy1 = WINDOW
SNOW_DATA = [
    (random.Random(5 + k).uniform(_wx0, _wx1),
     random.Random(50 + k).random(),
     random.Random(500 + k).uniform(28, 66))
    for k in range(70)
]
_hrng = random.Random(21)
HEARTS_DATA = [
    (
        _hrng.uniform(11.85, 13.3),
        _hrng.choice((_hrng.uniform(70, 260), _hrng.uniform(400, 600), _hrng.uniform(720, 880))),
        _hrng.uniform(780, 930),
        _hrng.uniform(15, 30),
        _hrng.uniform(150, 260),
        (255, _hrng.randint(90, 160), 176),
    )
    for _ in range(24)
]
BULBS = ((255, 214, 120), (255, 92, 92), (110, 200, 255), (130, 255, 160))


def tree_sway(t):
    return 7.0 * math.sin(t * 1.35) + 2.5 * math.sin(t * 2.9 + 1)


def branch_point(i, u, t):
    (ax, ay), (bx, by), droop = BRANCHES[i]
    s = tree_sway(t + i * 0.23) * u * u
    return ax + (bx - ax) * u + s * 0.6, ay + (by - ay) * u - \
        math.sin(u * math.pi) * droop * 0.4 + u * u * droop + s


def draw_tree(d, t, wake):
    d.polygon([(960, 0), (925, 300), (905, 900), (960, 900)], fill=(52, 34, 30))
    for i in range(len(BRANCHES)):
        pts = [branch_point(i, k / 26, t) for k in range(27)]
        needles = TREE_NEEDLES[i]
        for (x, y), pair in zip(pts, needles):
            for dx, dy, col in pair:
                d.line([(x, y), (x + dx, y + dy)], fill=col, width=6)
        d.line(pts, fill=(104, 70, 46), width=6)
    for i in range(len(BRANCHES)):
        for k, u in enumerate((0.2, 0.42, 0.64, 0.86, 1.0)):
            x, y = branch_point(i, u, t)
            y += 9 if k % 2 else -7
            on = (0.55 + 0.45 * math.sin(t * 4.2 + i * 1.9 + k * 2.4)) * wake
            c = BULBS[(i + k) % 4]
            if on > 0.6:
                d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=rgb(c, 0.42))
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=rgb(c, 0.35 + 0.75 * on))
    for n, (i, u, ln, r, c) in enumerate(ORNAMENTS):
        x, y = branch_point(i, u, t)
        a = 0.13 * math.sin(t * 2.0 + n * 1.7)
        ox, oy = x + math.sin(a) * (ln + r), y + math.cos(a) * (ln + r)
        d.line([(x, y), (ox, oy - r)], fill=(214, 180, 110), width=2)
        d.rectangle((ox - 5, oy - r - 6, ox + 5, oy - r + 2), fill=(232, 196, 100))
        d.ellipse((ox - r, oy - r, ox + r, oy + r), fill=rgb(c, 0.8))
        d.ellipse((ox - r * 0.75, oy - r * 0.8, ox + r * 0.55, oy + r * 0.45), fill=c)
        d.ellipse((ox - r * 0.5, oy - r * 0.55, ox - r * 0.1, oy - r * 0.18), fill=(255, 250, 240))


def draw_snow(d, t):
    x0, y0, x1, y1 = WINDOW
    span = y1 - y0 - 8
    for sx, sy, sp in SNOW_DATA:
        y = y0 + (sy * (y1 - y0) + t * sp) % span
        x = clamp(sx + math.sin(t * 1.4 + sy * 9) * 9, x0 + 3, x1 - 6)
        d.ellipse((x, y, x + 5, y + 5), fill=(245, 248, 255))


# ---------------------------------------------------------------- gifts on the floor + animated gift
FLOOR_GIFT = (626.0, 944.0)
LIFT_GIFT = (690.0, 540.0)
GRIP = 100.0
ARM_REST = (742.0, 600.0)

FLOOR_GIFTS = [
    (770, 962, 54, 40, (44, 118, 210), (66, 148, 238), (246, 206, 92)),
    (895, 976, 48, 34, (42, 156, 98), (64, 184, 122), (236, 74, 86)),
    (932, 916, 42, 30, (214, 168, 72), (236, 194, 98), (196, 46, 60)),
    (718, 902, 38, 28, (162, 82, 194), (188, 108, 218), (250, 216, 110)),
    (110, 976, 52, 36, (58, 108, 186), (82, 134, 210), (234, 82, 92)),
    (495, 982, 44, 30, (206, 146, 86), (226, 168, 108), (186, 44, 58)),
]


def draw_gift_box(d, x, y, hw, hh, box_col, lid_col, ribbon_col, shadow_y=None):
    if shadow_y is not None:
        d.ellipse((x - hw * 1.15, shadow_y - 10, x + hw * 1.15, shadow_y + 12), fill=(28, 16, 18))
    shade = rgb(box_col, 0.76)
    d.rounded_rectangle((x - hw, y - hh, x + hw, y + hh), 7, fill=box_col)
    d.rectangle((x + hw * 0.45, y - hh + 2, x + hw - 2, y + hh - 2), fill=shade)
    lid_h = max(14, hh * 0.34)
    d.rounded_rectangle(
        (x - hw - 8,
         y - hh - lid_h * 0.7,
         x + hw + 8,
         y - hh + lid_h * 0.55),
        5,
        fill=lid_col)
    rw = max(8, hw * 0.20)
    d.rectangle((x - rw / 2, y - hh - lid_h * 0.7, x + rw / 2, y + hh), fill=ribbon_col)
    d.rectangle((x - hw, y - rw * 0.4, x + hw, y + rw * 0.4), fill=ribbon_col)
    for s in (-1, 1):
        d.polygon([(x, y - hh - lid_h * 0.75),
                   (x + s * hw * 0.72, y - hh - lid_h * 1.85),
                   (x + s * hw * 0.80, y - hh - lid_h * 0.75)], fill=ribbon_col)
    d.ellipse(
        (x - 10,
         y - hh - lid_h * 1.25,
         x + 10,
         y - hh - lid_h * 0.55),
        fill=rgb(
            ribbon_col,
            1.08))


def draw_floor_gifts(d):
    for x, y, hw, hh, box_col, lid_col, ribbon_col in FLOOR_GIFTS:
        draw_gift_box(d, x, y, hw, hh, box_col, lid_col, ribbon_col, shadow_y=y + hh + 6)


def gift_position(t):
    if t < 4.2:
        return FLOOR_GIFT
    if t < 11.8:
        u = smooth(t, 4.2, 6.6)
        x = FLOOR_GIFT[0] + (LIFT_GIFT[0] - FLOOR_GIFT[0]) * u - math.sin(u * math.pi) * 50
        y = FLOOR_GIFT[1] + (LIFT_GIFT[1] - FLOOR_GIFT[1]) * u
        return x, y + math.sin((t - 6.6) * 2.6) * 9 * smooth(t, 6.6, 7.4)
    u = smooth(t, 11.8, 13.25)
    y_from = LIFT_GIFT[1] + math.sin(5.2 * 2.6) * 9
    x = LIFT_GIFT[0] + (FLOOR_GIFT[0] - LIFT_GIFT[0]) * u - math.sin(u * math.pi) * 40
    return x, y_from + (FLOOR_GIFT[1] - y_from) * u


def arm_state(t):
    gx, gy = gift_position(t)
    on_gift = (gx, gy - GRIP)
    idle = (ARM_REST[0], ARM_REST[1] + math.sin(t * 2.1) * 8)
    if t < 2.2:
        return idle, 0.0
    if t < 4.2:
        u = smooth(t, 2.2, 3.5)
        return mix(idle, on_gift, u), smooth(t, 3.55, 4.1)
    if t < 13.3:
        return on_gift, 1.0
    u = smooth(t, 13.45, 14.0)
    return mix(on_gift, ARM_REST, u), 1 - smooth(t, 13.3, 13.55)


def solve_ik(base, target, l1=232.0, l2=232.0):
    dx, dy = target[0] - base[0], target[1] - base[1]
    dist = clamp(math.hypot(dx, dy), abs(l1 - l2) + 1, l1 + l2 - 0.5)
    heading = math.atan2(dy, dx)
    a = math.acos(clamp((l1 * l1 + dist * dist - l2 * l2) / (2 * l1 * dist), -1, 1))
    e1 = (base[0] + l1 * math.cos(heading + a), base[1] + l1 * math.sin(heading + a))
    e2 = (base[0] + l1 * math.cos(heading - a), base[1] + l1 * math.sin(heading - a))
    elbow = e1 if e1[1] < e2[1] else e2
    return elbow, (base[0] + dist * math.cos(heading), base[1] + dist * math.sin(heading))


def draw_arm(d, t):
    base = (872 + tree_sway(t) * 0.9, 712 + tree_sway(t + 0.6) * 0.45)
    target, closed = arm_state(t)
    elbow, wrist = solve_ik(base, target)
    d.polygon([(base[0] - 16, base[1]), (base[0] + 90, base[1] - 30),
              (base[0] + 90, base[1] + 56)], fill=(70, 80, 110))
    for p, q, width in ((base, elbow, 34), (elbow, wrist, 26)):
        d.line([p, q], fill=(96, 110, 146), width=width + 8)
        d.line([p, q], fill=(172, 188, 222), width=width)
        d.line([p, q], fill=(236, 120, 48), width=7)
    for (x, y), r in ((base, 36), (elbow, 27), (wrist, 21)):
        d.ellipse((x - r, y - r, x + r, y + r), fill=(204, 216, 244))
        d.ellipse((x - r * 0.55, y - r * 0.55, x + r * 0.55, y + r * 0.55), fill=(46, 54, 86))
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(96, 232, 250))
    wx, wy = wrist
    half = 108 - 30 * closed
    for s in (-1, 1):
        claw = [(wx + s * 14, wy + 12), (wx + s * (half + 6), wy + 36),
                (wx + s * half, wy + 84), (wx + s * (half - 14), wy + 98)]
        d.line(claw, fill=(214, 226, 252), width=14, joint="curve")


def draw_gift(d, t):
    x, y = gift_position(t)
    lift = clamp((FLOOR_GIFT[1] - y) / 300)
    d.ellipse((x - 80 + 34 * lift, 992, x + 80 - 34 * lift, 1014), fill=(30, 18, 20))
    draw_gift_box(d, x, y + 8, 64, 50, (206, 34, 50), (236, 54, 66), (252, 198, 62))


# ---------------------------------------------------------------- the robot
def draw_robot(d, t):
    happy = smooth(t, 5.4, 6.2)
    bob = math.sin(t * 2.4) * 5 - abs(math.sin((t - 6.4) * 5.2)) * \
        16 * happy * (1 - smooth(t, 8.2, 9.2))
    cx, cy = 310.0, 770.0 + bob
    d.ellipse((cx - 160, 966, cx + 160, 994), fill=(30, 18, 22))
    for s in (-1, 1):
        fx = cx + s * 76
        d.rounded_rectangle((fx - 40, 930, fx + 40, 978), 22,
                            fill=(78, 88, 118), outline=(160, 174, 214), width=6)

    swing = math.sin(t * 3.1) * 0.20 + math.sin(t * 7.7) * 0.04 + \
        0.22 * math.exp(-t * 1.6) * math.sin(t * 14)
    root = (cx, cy - 172)
    tip = (root[0] + math.sin(swing) * 70, root[1] - math.cos(swing) * 70)
    d.line([root, tip], fill=(134, 148, 188), width=13)
    d.ellipse((tip[0] - 30, tip[1] - 30, tip[0] + 30, tip[1] + 30),
              fill=(255, 122, 44), outline=(255, 176, 104), width=4)
    d.ellipse((tip[0] - 17, tip[1] - 19, tip[0] + 1, tip[1] - 3), fill=(255, 224, 190))

    d.rounded_rectangle((cx - 188, cy - 176, cx + 188, cy + 170), 138,
                        fill=(68, 76, 102), outline=(172, 186, 226), width=9)
    d.rounded_rectangle((cx - 170, cy - 156, cx + 170, cy + 154), 122, fill=(48, 54, 76))
    d.arc((cx - 160, cy - 154, cx + 60, cy + 40), 196, 262, fill=(160, 174, 212), width=12)
    d.rounded_rectangle((cx - 140, cy - 108, cx + 140, cy + 98), 86,
                        fill=(14, 18, 30), outline=(100, 112, 150), width=7)

    gx, gy = gift_position(t)
    track = smooth(t, 2.4, 3.1) * (1 - smooth(t, 13.3, 13.9))
    lx = clamp((gx - cx) / 400, -1, 1) * 20 * track
    ly = clamp((gy - cy) / 260, -1, 1) * 13 * track
    blink = any(abs(t - b) < 0.08 for b in (1.3, 3.0, 5.0, 8.7, 11.1))
    cyan, white = (84, 226, 244), (240, 255, 255)
    for s in (-1, 1):
        ex, ey = cx + s * 68 + lx, cy - 30 + ly
        if blink:
            d.rounded_rectangle((ex - 31, ey - 6, ex + 31, ey + 6), 6, fill=cyan)
        elif 6.2 < t < 8.4 or t > 13.3:
            d.arc((ex - 36, ey - 24, ex + 36, ey + 48), 195, 345, fill=cyan, width=17)
        else:
            d.rounded_rectangle((ex - 31, ey - 46, ex + 31, ey + 46), 31, fill=cyan)
            d.ellipse((ex - 3, ey - 36, ex + 23, ey - 10), fill=white)
    mx, my = cx + lx * 0.6, cy + 45 + ly * 0.5
    wide, deep = 40 + 12 * happy, 40 + 12 * happy
    lip = [(mx - wide, my)] + [(mx + wide * math.cos(a), my + deep * math.sin(a) ** 1.3)
                               for a in (math.pi * (1 - k / 14) for k in range(1, 14))] + [(mx + wide, my)]
    d.polygon(lip, fill=(24, 76, 88))
    d.ellipse(
        (mx - wide * 0.45,
         my + deep * 0.52,
         mx + wide * 0.45,
         my + deep * 0.96),
        fill=(
            255,
            132,
            146))
    d.line(lip + [lip[0]], fill=cyan, width=9, joint="curve")


# ---------------------------------------------------------------- title, hearts, pulses
def title_layer():
    font = ImageFont.truetype(io.BytesIO(base64.b64decode(FONT_DATA)), 128)
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).text((W / 2, 96), "Merry Christmas", 255,
                              font=font, anchor="mm", stroke_width=2, stroke_fill=255)
    a = np.asarray(mask, np.float32) / 255.0
    glow = np.asarray(mask.filter(ImageFilter.GaussianBlur(7)), np.float32) / 255.0
    cols = np.nonzero(a.max(0) > 0.1)[0]
    band = slice(0, 200)
    gold = np.array((255, 202, 74), np.float32)
    grain = np.tile(ATLAS_F[CHARS.index("#")], (ROWS, COLS))[band][..., None]
    gold_grained = (gold * (0.78 + 0.40 * grain)).clip(0, 255)
    return a[band], glow[band], cols[0], cols[-1], gold, gold_grained


def draw_title(frame, t, layer):
    a, glow, x0, x1, gold, gold_grained = layer
    u = clamp((t - 11.8) / 1.5)
    if u <= 0:
        return
    head = x0 + (x1 - x0 + 40) * u
    reveal = np.clip((head - np.arange(W, dtype=np.float32)) / 24.0, 0.0, 1.0)[None, :]
    m = (a * reveal)[..., None]
    g = (glow * reveal)[..., None]
    out = frame[:200] * (1.0 - 0.35 * g) + gold * (g * 0.40)
    frame[:200] = (out * (1.0 - m) + gold_grained * m).astype(np.uint8)


def draw_heart(d, x, y, s, colour):
    pts = [
        (x + s * 16 * math.sin(a) ** 3 / 16,
         y - s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16)
        for k in range(24)
        for a in (k / 24 * math.tau,)
    ]
    d.polygon(pts, fill=colour)


def draw_hearts(d, t):
    if t < 11.85:
        return
    for born, x, y, s, v, col in HEARTS_DATA:
        age = t - born
        if age > 0:
            grow = smooth(age, 0, 0.25)
            draw_heart(d, x + math.sin(age * 3 + born * 7) * 20, y - v * age, s * grow, col)


def draw_pulse(d, t):
    for start in (0.15, 0.75):
        u = (t - start) / 1.3
        if 0 < u < 1:
            r = 60 + u * 1100
            d.ellipse((310 - r, 770 - r, 310 + r, 770 + r),
                      outline=rgb((150, 220, 255), 1 - u * 0.75), width=int(16 * (1 - u)) + 3)


# ---------------------------------------------------------------- scene
class Scene:
    def __init__(self):
        self.back = paint_static()
        self.title = title_layer()

    def frame(self, t):
        wake = smooth(t, 0.1, 1.7)
        img = self.back.copy()
        d = ImageDraw.Draw(img)
        draw_snow(d, t)
        draw_tree(d, t, wake)
        if wake < 1.0:
            k = 0.28 + 0.72 * wake
            img = img.point([int(v * k) for v in range(256)] * 3)
            d = ImageDraw.Draw(img)
        draw_pulse(d, t)
        draw_floor_gifts(d)
        draw_robot(d, t)
        draw_gift(d, t)
        draw_arm(d, t)
        draw_hearts(d, t)
        out = np.array(add_bloom(to_ascii(img)))
        draw_title(out, t, self.title)
        return out


def export(path):
    scene = Scene()
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "23", "-movflags", "+faststart", path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    start = time.time()
    n_frames = int(DURATION * FPS)
    for i in range(n_frames):
        p.stdin.write(scene.frame(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    print(f"saved {path} ({n_frames / (time.time() - start):.1f} frames/s)")


def main():
    if "--export" in sys.argv:
        i = sys.argv.index("--export")
        export(sys.argv[i + 1] if len(sys.argv) > i + 1 else "robot_tree_arm_gift.mp4")
        return
    import pygame
    pygame.init()
    info = pygame.display.Info()
    scale = min(1.0, (info.current_h - 90) / H, info.current_w / W)
    size = (int(W * scale), int(H * scale))
    screen = pygame.display.set_mode(size, pygame.RESIZABLE)
    pygame.display.set_caption("Robot · Tree Arm · Gift (Resizable)")
    clock, scene = pygame.time.Clock(), Scene()

    # Cache base full-resolution converted surfaces, then scale to current window size
    n_frames = int(DURATION * FPS)
    base_cache = {}
    scaled_cache = {}
    min_w, min_h = 320, 200
    t, paused, running, last_base_surf = 0.0, False, True, None
    clock.tick()
    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
                running = False
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                paused = not paused
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_r:
                t = 0.0
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_s and last_base_surf is not None:
                name = f"screenshot_{time.strftime('%Y%m%d_%H%M%S')}.png"
                pygame.image.save(last_base_surf, name)
                print("saved", name)
            elif e.type == pygame.VIDEORESIZE:
                new_w = max(min_w, e.w)
                new_h = max(min_h, e.h)
                size = (new_w, new_h)
                screen = pygame.display.set_mode(size, pygame.RESIZABLE)
                scaled_cache.clear()

        dt = clock.tick(FPS) / 1000.0
        if not paused:
            t = (t + min(dt, 0.1)) % DURATION

        idx = min(n_frames - 1, int((t / DURATION) * n_frames))
        base_surf = base_cache.get(idx)
        if base_surf is None:
            frame = scene.frame(idx / FPS)
            base_surf = pygame.image.frombuffer(frame.tobytes(), (W, H), "RGB").convert()
            base_cache[idx] = base_surf

        last_base_surf = base_surf

        win_w, win_h = size
        scale_fit = min(win_w / W, win_h / H)
        dst_w = max(1, int(W * scale_fit))
        dst_h = max(1, int(H * scale_fit))
        dst_size = (dst_w, dst_h)

        scaled_surf = scaled_cache.get(idx)
        if scaled_surf is None or scaled_surf.get_size() != dst_size:
            scaled_surf = base_surf if dst_size == (
                W, H) else pygame.transform.smoothscale(
                base_surf, dst_size)
            scaled_cache[idx] = scaled_surf

        screen.fill((12, 12, 20))
        offset_x = (win_w - dst_w) // 2
        offset_y = (win_h - dst_h) // 2
        screen.blit(scaled_surf, (offset_x, offset_y))
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
