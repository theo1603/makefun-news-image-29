#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Original work: every shape and line of text below is drawn with Pillow.
Run:  python3 draw_poster.py   -> writes entry.png next to this file.

Layout grid (all bands reserved, text never overlaps a scene):
  masthead 18-156 | lead row 172-452 | row 2 468-712 | row 3 728-900
  ticker 912-988 | footer 994
"""
import math
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 244, 230)
INK = (24, 24, 28)
RED = (178, 34, 34)
NAVY = (28, 48, 92)
GOLD = (214, 164, 32)
TEAL = (18, 110, 105)
GREY = (96, 96, 100)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def para(draw, x, y, text, fnt, width, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, width)
    lh = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def panel(draw, x, y, w, h, fill=(255, 252, 245)):
    draw.rectangle([x, y, x + w, y + h], fill=fill, outline=INK, width=2)


def kicker(draw, x, y, text, color=RED, size=20):
    f = font(SANS_B, size)
    draw.text((x, y), text.upper(), font=f, fill=color)
    return y + size + 8


def headline(draw, x, y, text, size, width, fill=INK):
    f = font(SERIF, size)
    return para(draw, x, y, text, f, width, fill=fill, leading=1.05)


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


def draw_spain_scene(draw, x, y, w, h):
    """Crowd + ballot box, drawn strictly inside the given band."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 236, 248))
    draw.ellipse([x + w - 64, y + 8, x + w - 24, y + 48], fill=GOLD)
    # crowd heads + shoulders along the bottom
    for i, cx in enumerate(range(x + 14, x + w - 14, 44)):
        cy = y + h - 34
        col = NAVY if i % 2 == 0 else (96, 96, 116)
        draw.ellipse([cx, cy - 22, cx + 24, cy + 2], fill=col)
        draw.rectangle([cx - 3, cy + 2, cx + 27, y + h], fill=col)
    # ballot box, centred
    bw, bh = 170, 62
    bx, by = x + w // 2 - bw // 2, y + h - bh - 4
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(255, 252, 245),
                   outline=INK, width=3)
    draw.rectangle([bx + 52, by + 10, bx + bw - 52, by + 18], fill=INK)
    # ballot paper sticking out of the slot: red-yellow-red stripes
    px, py = bx + 58, by - 34
    draw.polygon([(px, py), (px + 54, py - 8), (px + 62, py + 34), (px + 8, py + 42)],
                 fill=(255, 255, 255), outline=INK)
    draw.polygon([(px + 2, py + 10), (px + 56, py + 2), (px + 58, py + 13), (px + 4, py + 21)],
                 fill=RED)
    draw.polygon([(px + 4, py + 21), (px + 58, py + 13), (px + 60, py + 25), (px + 6, py + 33)],
                 fill=GOLD)
    draw.polygon([(px + 6, py + 33), (px + 60, py + 25), (px + 62, py + 34), (px + 8, py + 42)],
                 fill=RED)
    draw.line([(bx + 14, by + 34), (bx + 28, by + 48), (bx + 50, by + 22)],
              fill=TEAL, width=6)
    draw.text((bx + 62, by + 30), "VOTA", font=font(SANS_B, 22), fill=INK)


def draw_taiwan_bars(draw, x, y, w, h):
    """Bar chart with a fixed value row above the bars: KMT 11, DPP 10, IND 1."""
    data = [("KMT", 11, (38, 90, 160)), ("DPP", 10, (30, 130, 70)),
            ("IND", 1, (120, 120, 120))]
    bw = 64
    gap = (w - 3 * bw) // 4
    val_h = 30
    bar_h = h - val_h - 26  # 26px for party labels below
    base = y + val_h + bar_h
    for i, (name, val, col) in enumerate(data):
        bx = x + gap + i * (bw + gap)
        bh = max(8, int(val / 11 * bar_h))
        # value label in the fixed row above the bars
        draw.text((bx + bw // 2, y + 2), str(val), font=font(SANS_B, 24),
                  fill=INK, anchor="ma")
        draw.rectangle([bx, base - bh, bx + bw, base], fill=col,
                       outline=INK, width=2)
        draw.text((bx + bw // 2, base + 4), name, font=font(SANS_B, 19),
                  fill=INK, anchor="ma")


def draw_afghan_scene(draw, x, y, w, h):
    """School building with a blast burst, strictly inside the band."""
    draw.rectangle([x, y, x + w, y + h], fill=(238, 226, 205))
    draw.rectangle([x, y + h - 16, x + w, y + h], fill=(150, 128, 96))
    sx, sy, sw, sh = x + 20, y + h - 58, 150, 42
    draw.rectangle([sx, sy, sx + sw, sy + sh], fill=(250, 246, 236),
                   outline=INK, width=3)
    draw.polygon([(sx - 6, sy), (sx + sw // 2, sy - 18), (sx + sw + 6, sy)],
                 fill=RED, outline=INK)
    for i in range(3):
        wx = sx + 14 + i * 46
        draw.rectangle([wx, sy + 10, wx + 26, sy + 28], fill=(140, 180, 210),
                       outline=INK, width=2)
    draw.rectangle([sx + sw // 2 - 11, sy + 24, sx + sw // 2 + 11, sy + sh],
                   fill=(120, 84, 50), outline=INK, width=2)
    cx, cy = x + w - 78, y + h // 2 + 2
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        r = 42 if i % 2 == 0 else 21
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    draw.polygon(pts, fill=(240, 140, 40), outline=(160, 40, 20))
    draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 210, 90))
    for ox, oy, r in [(x + w - 150, y + 12, 12), (x + w - 132, y + 44, 9)]:
        draw.ellipse([ox - r, oy - r, ox + r, oy + r], fill=(120, 115, 110))


def draw_ukraine_scene(draw, x, y, w, h):
    """Night skyline, drone crosses and searchlight beams."""
    draw.rectangle([x, y, x + w, y + h], fill=(26, 34, 58))
    for sx, sy in [(x + 30, y + 12), (x + 90, y + 26), (x + 170, y + 10),
                   (x + 240, y + 22), (x + 320, y + 12), (x + 400, y + 28)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    draw.polygon([(x + 60, y + h), (x + 42, y + 8), (x + 84, y + 8)],
                 fill=(200, 210, 240))
    draw.polygon([(x + w - 60, y + h), (x + w - 84, y + 12), (x + w - 36, y + 12)],
                 fill=(200, 210, 240))
    heights = [34, 50, 38, 60, 44, 54, 36]
    bw = w // len(heights)
    for i, hh in enumerate(heights):
        bx = x + i * bw
        draw.rectangle([bx + 4, y + h - hh, bx + bw - 4, y + h],
                       fill=(12, 16, 30), outline=(90, 100, 140))
        for wy in range(y + h - hh + 6, y + h - 6, 12):
            draw.rectangle([bx + 10, wy, bx + 16, wy + 6], fill=(255, 200, 90))
    for dx, dy in [(x + 120, y + 20), (x + 210, y + 34), (x + 300, y + 18)]:
        draw.line([(dx - 9, dy), (dx + 9, dy)], fill=(255, 255, 255), width=3)
        draw.line([(dx, dy - 9), (dx, dy + 9)], fill=(255, 255, 255), width=3)
        draw.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=RED)


def draw_quake_scene(draw, x, y, w, h):
    """Seismograph trace over cracked ground."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 228, 216), outline=INK, width=2)
    for gy in range(y + 12, y + h - 10, 18):
        draw.line([(x + 8, gy), (x + w - 8, gy)], fill=(205, 200, 188))
    mid = y + h // 2 - 6
    pts = [(x + 8, mid)]
    t = 0
    while t < w - 16:
        amp = 4 if t < w * 0.35 else (30 if t < w * 0.7 else 7)
        pts.append((x + 8 + t,
                    mid + amp * math.sin(t * 0.55) * (1 if (t // 9) % 2 == 0 else -1)))
        t += 5
    draw.line(pts, fill=RED, width=4)
    draw.line([(x + w // 2 - 36, y + h - 8), (x + w // 2 - 8, y + h - 24),
               (x + w // 2 + 16, y + h - 14), (x + w // 2 + 40, y + h - 26)],
              fill=INK, width=4)
    draw.text((x + 10, y + 8), "M 5.0", font=font(SANS_B, 22), fill=RED)


def draw_tennis_scene(draw, x, y, w, h):
    """Tennis court from above, ball on the line."""
    draw.rectangle([x, y, x + w, y + h], fill=(70, 130, 80), outline=INK, width=2)
    draw.rectangle([x + 22, y + 10, x + w - 22, y + h - 10], fill=(96, 160, 105),
                   outline=(255, 255, 255), width=3)
    draw.line([(x + w // 2, y + 10), (x + w // 2, y + h - 10)],
              fill=(255, 255, 255), width=3)
    draw.line([(x + 22, y + h // 2), (x + w - 22, y + h // 2)],
              fill=(255, 255, 255), width=3)
    bx, by = x + w - 62, y + h // 2
    draw.ellipse([bx - 15, by - 15, bx + 15, by + 15], fill=(210, 230, 60),
                 outline=INK, width=2)
    draw.arc([bx - 15, by - 15, bx + 15, by + 15], 300, 60,
             fill=(255, 255, 255), width=3)
    rx, ry = x + 36, y + h // 2 - 26
    draw.ellipse([rx, ry, rx + 30, ry + 40], outline=(240, 240, 240), width=4)
    draw.line([(rx + 15, ry + 40), (rx + 4, ry + 66)], fill=(200, 160, 90), width=6)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28

    # ---------- masthead ----------
    d.text((W // 2, 18), "THE WORLD TODAY", font=font(SERIF, 74),
           fill=INK, anchor="ma")
    rule(d, M, 108, W - 2 * M, width=4)
    d.text((M, 118), "SUNDAY 29 NOVEMBER 2026", font=font(SANS_B, 30), fill=RED)
    d.text((W - M, 118), "ONE DAY  •  ONE PAGE", font=font(SANS_B, 22),
           fill=GREY, anchor="ra")
    rule(d, M, 156, W - 2 * M, width=2)

    # ---------- lead: Spain (left, wide) ----------
    lx, ly, lw, lh = M, 172, 606, 280
    panel(d, lx, ly, lw, lh)
    y = kicker(d, lx + 16, ly + 12, "Lead  •  Europe")
    y = headline(d, lx + 16, y, "SPAIN VOTES TODAY", 44, lw - 32)
    y = para(d, lx + 16, y + 6,
             "38.7 million Spaniards vote in a snap general election. Polls put "
             "the People's Party ahead of PM Sanchez's Socialists, with Vox "
             "tipped to hand the right a majority.",
             font(SANS, 19), lw - 32)
    draw_spain_scene(d, lx + 16, ly + lh - 106, lw - 32, 92)

    # ---------- Taiwan (right) ----------
    tx, ty, tw, th = lx + lw + 16, 172, W - M - (lx + lw + 16), 280
    panel(d, tx, ty, tw, th)
    y = kicker(d, tx + 16, ty + 12, "Asia  •  Taiwan")
    y = headline(d, tx + 16, y, "KMT WINS TAIWAN VOTE", 30, tw - 32)
    y = para(d, tx + 16, y + 4,
             "All 22 mayoral races decided.",
             font(SANS, 19), tw - 32)
    draw_taiwan_bars(d, tx + 16, y + 6, tw - 32, 92)
    y = ty + th - 48
    d.text((tx + 16, y), "Nuclear referendum PASSES:", font=font(SANS_B, 17), fill=TEAL)
    d.text((tx + 16, y + 22), "62% voted YES", font=font(SANS_B, 17), fill=TEAL)

    # ---------- row 2: Afghanistan + Ukraine ----------
    ry, rh = 468, 244
    colw = (W - 2 * M - 16) // 2
    ax = M
    panel(d, ax, ry, colw, rh)
    y = kicker(d, ax + 16, ry + 12, "Asia  •  Afghanistan")
    y = headline(d, ax + 16, y, "SCHOOL BLAST KILLS 10", 32, colw - 32)
    y = para(d, ax + 16, y + 4,
             "A blast at an explosives depot beside a school in Asadabad, Kunar, "
             "wounds 110 — most of them children.",
             font(SANS, 20), colw - 32)
    draw_afghan_scene(d, ax + 16, ry + rh - 88, colw - 32, 76)
    ux = M + colw + 16
    panel(d, ux, ry, colw, rh)
    y = kicker(d, ux + 16, ry + 12, "Europe  •  Ukraine")
    y = headline(d, ux + 16, y, "DRONE RAIDS KILL 10", 32, colw - 32)
    y = para(d, ux + 16, y + 4,
             "Russian drone attacks kill at least ten civilians overnight, seven "
             "of them in Nizhyn, as the drone war grinds on.",
             font(SANS, 20), colw - 32)
    draw_ukraine_scene(d, ux + 16, ry + rh - 88, colw - 32, 76)

    # ---------- row 3: LA quake + Davis Cup (text left, scene right) ----------
    ry3, rh3 = 728, 172
    qx = M
    panel(d, qx, ry3, colw, rh3)
    y = kicker(d, qx + 16, ry3 + 10, "Americas  •  California", size=18)
    y = headline(d, qx + 16, y, "QUAKE RATTLES L.A.", 27, colw - 224)
    para(d, qx + 16, y + 4,
         "Magnitude 5.0 quake shakes Los Angeles. No major damage.",
         font(SANS, 18), colw - 224)
    draw_quake_scene(d, qx + colw - 196, ry3 + 12, 180, rh3 - 24)
    dx = M + colw + 16
    panel(d, dx, ry3, colw, rh3)
    y = kicker(d, dx + 16, ry3 + 10, "Sport  •  Davis Cup", size=18)
    y = headline(d, dx + 16, y, "SPAIN INTO DAVIS CUP FINAL", 27, colw - 224)
    para(d, dx + 16, y + 4,
         "Alcaraz powers Spain past Great Britain 2–0.",
         font(SANS, 18), colw - 224)
    draw_tennis_scene(d, dx + colw - 196, ry3 + 12, 180, rh3 - 24)

    # ---------- ticker ----------
    ty2 = 912
    d.rectangle([M, ty2, W - M, ty2 + 76], fill=NAVY)
    para(d, M + 14, ty2 + 10,
         "ALSO TODAY:  Myanmar air strikes kill about 60 in three days  •  Houthis "
         "claim missile attacks on Riyadh; Saudi Arabia intercepts  •  Netanyahu "
         "offers unity deal",
         font(SANS, 17), W - 2 * M - 28, fill=(255, 255, 255), leading=1.25)

    # ---------- footer ----------
    d.text((W // 2, 994),
           "All stories happened or were first reported on Sunday 29 November 2026  •  The World Today",
           font=font(SANS, 15), fill=GREY, anchor="ma")

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
