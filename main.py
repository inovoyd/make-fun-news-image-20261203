#!/usr/bin/env python3
"""Deterministic renderer: 3 December 2026 world news, one image.

make.fun bounty: "Sum up 3 December's world news in one image"
Output: one 1024x1024 PNG (<= 1 MiB), no network, no AI image
generation, no system time (the date is hardcoded), byte-identical
across runs.

Layout: dark banner on top, 2x2 grid below. Each cell has one
program-drawn icon (burst / missile / waves / chip), a large
headline, a short subline and a city + source tag. All text is
large on purpose so nothing turns into small-print mush.

Stories (verified against public news sources on 2026-12-04;
full source list in sources.md):
  1. Kyiv mall struck - Russian missile kills 4, wounds 26 (AP/Reuters)
  2. Missile over Riyadh - Houthi missile debris injures 4 (AFP/AP)
  3. Nepal: 3,915 declared dead - August flood missing confirmed (ITV/AP)
  4. Huang faces Senate - Nvidia chief testifies; Bitcoin hits 2-year low
     (Reuters/Investopedia/CNBC)
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

# --- fixed constants: no time, no randomness, no network -------------------
DATE_LABEL = "THURSDAY, 3 DECEMBER 2026"
W, H = 1024, 1024
BANNER_H = 118
CELL_W, CELL_H = 512, 453
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news-2026-12-03.png")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (14, 30, 51)
GOLD = (232, 179, 60)
WHITE = (255, 255, 255)
INK = (24, 24, 24)
GREY = (84, 84, 84)

# (background, accent, headline, subline, tag, icon, location)
STORIES = [
    {
        "bg": (246, 227, 220), "accent": (179, 38, 30),
        "headline": "KYIV MALL STRUCK",
        "sub": "Russian missile kills 4, wounds 26",
        "tag": "KYIV  -  AP / REUTERS",
        "icon": "burst",
    },
    {
        "bg": (226, 235, 245), "accent": (20, 83, 155),
        "headline": "MISSILE OVER RIYADH",
        "sub": "Houthi missile debris injures 4",
        "tag": "RIYADH  -  AFP / AP",
        "icon": "missile",
    },
    {
        "bg": (224, 240, 234), "accent": (15, 118, 110),
        "headline": "NEPAL: 3,915 DECLARED DEAD",
        "sub": "August flood missing confirmed",
        "tag": "KATHMANDU  -  ITV / AP",
        "icon": "waves",
    },
    {
        "bg": (243, 233, 216), "accent": (63, 98, 18),
        "headline": "HUANG FACES SENATE",
        "sub": "Nvidia chief testifies; Bitcoin hits 2-year low",
        "tag": "WASHINGTON  -  REUTERS / CNBC",
        "icon": "chip",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_burst(d, cx, cy, r, color):
    pts = []
    for i in range(16):
        ang = math.pi * i / 8.0
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    d.polygon(pts, fill=color)
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=WHITE)


def draw_missile(d, x, y, color):
    # Diagonal missile, nose top-right, trail bottom-left. Fixed coords.
    body = [(x + 30, y + 78), (x + 78, y + 30), (x + 96, y + 48),
            (x + 48, y + 96)]
    d.polygon(body, fill=color)
    nose = [(x + 78, y + 30), (x + 118, y + 8), (x + 96, y + 48)]
    d.polygon(nose, fill=color)
    d.line([(x + 8, y + 100), (x - 18, y + 126)], fill=color, width=7)
    d.line([(x + 26, y + 104), (x + 6, y + 138)], fill=color, width=7)
    d.line([(x + 44, y + 100), (x + 32, y + 134)], fill=color, width=7)


def draw_waves(d, x, y, w, color):
    for k in range(3):
        yy = y + k * 26
        pts = [(x + i, yy + 10 * math.sin(i / 22.0)) for i in range(0, w, 6)]
        d.line(pts, fill=color, width=7, joint="curve")


def draw_chip(d, x, y, color):
    d.rounded_rectangle([x + 18, y + 14, x + 102, y + 98], radius=10,
                        outline=color, width=7)
    d.rectangle([x + 44, y + 40, x + 76, y + 72], fill=color)
    for i in range(3):
        px = x + 34 + i * 26
        d.rectangle([px, y, px + 10, y + 14], fill=color)
        d.rectangle([px, y + 98, px + 10, y + 112], fill=color)
        py = y + 30 + i * 26
        d.rectangle([x + 4, py, x + 18, py + 10], fill=color)
        d.rectangle([x + 102, py, x + 116, py + 10], fill=color)
    # small down-arrow for the market dip, fixed coords
    d.line([(x + 132, y + 30), (x + 152, y + 55), (x + 172, y + 40),
            (x + 196, y + 70)], fill=(179, 38, 30), width=7, joint="curve")
    d.polygon([(x + 186, y + 66), (x + 206, y + 66), (x + 196, y + 84)],
              fill=(179, 38, 30))


ICONS = {"burst": draw_burst, "missile": draw_missile,
         "waves": draw_waves, "chip": draw_chip}


def draw_cell(d, story, ox, oy):
    d.rectangle([ox, oy, ox + CELL_W, oy + CELL_H], fill=story["bg"])
    pad = 34
    accent = story["accent"]
    # icon row (fixed height 118)
    kind = story["icon"]
    if kind == "burst":
        draw_burst(d, ox + pad + 52, oy + 78, 52, accent)
    elif kind == "missile":
        draw_missile(d, ox + pad, oy + 22, accent)
    elif kind == "waves":
        draw_waves(d, ox + pad, oy + 48, 200, accent)
    elif kind == "chip":
        draw_chip(d, ox + pad, oy + 14, accent)
    # headline
    f_head = font(BOLD, 44)
    max_w = CELL_W - 2 * pad
    lines = wrap(d, story["headline"], f_head, max_w)
    y = oy + 168
    for ln in lines:
        d.text((ox + pad, y), ln, font=f_head, fill=INK)
        y += 52
    # subline
    f_sub = font(REG, 24)
    y += 10
    for ln in wrap(d, story["sub"], f_sub, max_w):
        d.text((ox + pad, y), ln, font=f_sub, fill=GREY)
        y += 32
    # tag, pinned to the bottom of the cell
    f_tag = font(BOLD, 20)
    d.text((ox + pad, oy + CELL_H - 42), story["tag"], font=f_tag,
           fill=accent)


def main():
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    # banner
    d.rectangle([0, 0, W, BANNER_H], fill=NAVY)
    d.rectangle([0, BANNER_H - 6, W, BANNER_H], fill=GOLD)
    f_title = font(BOLD, 62)
    d.text((W // 2, 16), "WORLD NEWS", font=f_title, fill=WHITE,
           anchor="ma")
    f_date = font(BOLD, 26)
    d.text((W // 2, 84), DATE_LABEL, font=f_date, fill=GOLD, anchor="ma")
    # 2x2 grid
    for i, story in enumerate(STORIES):
        ox = (i % 2) * CELL_W
        oy = BANNER_H + (i // 2) * CELL_H
        draw_cell(d, story, ox, oy)
    # gutters
    d.rectangle([CELL_W - 2, BANNER_H, CELL_W + 2, H], fill=WHITE)
    d.rectangle([0, BANNER_H + CELL_H - 2, W, BANNER_H + CELL_H + 2],
                fill=WHITE)
    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
