#!/usr/bin/env python3
"""Render news-image-20261129 entry.png — 1024x1024, deterministic.
Fixed-slot layout (no dynamic overflow): masthead 80, stat strip 52,
region bar 24, 3 leads x128, UTC timeline 48, grid header 24 + 4x50,
index header 18 + 8x22, footer 18. All scenes drawn with Pillow
primitives (no photos, no network). Run: python3 render.py -> entry.png
"""
import math
from PIL import Image, ImageDraw, ImageFont
from stories import (EDITION, TITLE, SUBTITLE, LEADS, GRID, INDEX,
                     STAT_STRIP, REGIONS, TIMELINE, COUNTS)

W = H = 1024
M = 28  # margin
FONT_DIR = "/usr/share/fonts/truetype/"

# palette
PAPER = (247, 242, 231)
INK = (20, 20, 20)
NAVY = (15, 31, 56)
NAVY2 = (27, 48, 82)
RED = (179, 35, 42)
GOLD = (212, 160, 23)
TEAL = (14, 90, 90)
GREY = (90, 90, 88)
LIGHT = (233, 226, 210)
RULE = (180, 172, 152)
WHITE = (255, 255, 255)
CONF_BG = (22, 90, 44)
REP_BG = (146, 96, 10)


def f_serif(size, bold=False):
    return ImageFont.truetype(FONT_DIR + ("dejavu/DejaVuSerif-Bold.ttf" if bold else "dejavu/DejaVuSerif.ttf"), size)


def f_sans(size, bold=False):
    return ImageFont.truetype(FONT_DIR + ("dejavu/DejaVuSans-Bold.ttf" if bold else "dejavu/DejaVuSans.ttf"), size)


def wrap(draw, text, font, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, font, max_w, max_lines, ellipsis="…"):
    """Wrap then truncate to max_lines with ellipsis on the last line."""
    lines = wrap(draw, text, font, max_w)
    if len(lines) <= max_lines:
        return lines
    out = lines[:max_lines]
    last = out[-1]
    while last and draw.textlength(last + ellipsis, font=font) > max_w:
        last = last[:-1]
    out[-1] = last + ellipsis
    return out


def tag_chip(draw, x, y, text, font, bg, fg=WHITE):
    w = int(draw.textlength(text, font=font)) + 12
    h = font.size + 8
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    draw.text((x + 6, y + 4), text, font=font, fill=fg)
    return w


def draw_scene_spain(d, x, y, w, h):
    """Ballot box + seat bars (PP 132 / PSOE 116 / Vox 52 of 350)."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 58, 96))
    # Spanish flag stripes top
    d.rectangle([x, y, x + w, y + 10], fill=(170, 21, 27))
    d.rectangle([x, y + 10, x + w, y + 20], fill=(241, 191, 0))
    d.rectangle([x, y + 20, x + w, y + 30], fill=(170, 21, 27))
    # ballot box
    bx, by, bw, bh = x + 16, y + 52, 74, 52
    d.rectangle([bx, by, bx + bw, by + bh], fill=(247, 242, 231))
    d.rectangle([bx, by, bx + bw, by + 12], fill=(212, 160, 23))
    d.rectangle([bx + 22, by + 4, bx + 52, by + 8], fill=(20, 20, 20))
    d.rectangle([bx + 30, by - 16, bx + 44, by + 2], fill=(255, 255, 255), outline=(20, 20, 20))
    d.text((bx + 4, by + 18), "VOTO", font=f_sans(13, True), fill=(20, 20, 20))
    # seat bars (scaled: 176 seats = 110 px, fits the 300 px scene)
    bars = [("PP 132", 132, (52, 101, 164)), ("PSOE 116", 116, (179, 35, 42)), ("VOX 52", 52, (46, 125, 50))]
    bx0, by0 = x + 108, y + 36
    for i, (lab, seats, col) in enumerate(bars):
        yy = by0 + i * 24
        d.text((bx0, yy - 2), lab, font=f_sans(11, True), fill=(255, 255, 255))
        bw = int(seats * 110 / 176)
        d.rectangle([bx0 + 78, yy + 2, bx0 + 78 + bw, yy + 12], fill=col)
        d.rectangle([bx0 + 78, yy + 2, bx0 + 78 + 110, yy + 12], outline=(255, 255, 255))
    d.text((x + 108, y + 36 + 3 * 24 + 2), "of 350 seats · majority 176", font=f_sans(10), fill=(200, 205, 215))


def draw_scene_gulf(d, x, y, w, h):
    """Night sea, tanker silhouette, spiked mine with dashed claim ring."""
    d.rectangle([x, y, x + w, y + h], fill=(10, 42, 52))
    # moon + stars
    d.ellipse([x + w - 52, y + 12, x + w - 22, y + 42], fill=(241, 224, 160))
    for sx, sy in [(24, 18), (70, 10), (120, 22), (170, 12), (210, 26)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # sea waves (above the label strip)
    for i in range(3):
        yy = y + h - 34 + i * 8
        for wx in range(0, w, 34):
            d.arc([x + wx, yy, x + wx + 34, yy + 12], 180, 360, fill=(60, 130, 140), width=2)
    # label strip at the bottom
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(8, 32, 40))
    d.text((x + 14, y + h - 14), "MINE CLAIM: UNVERIFIED", font=f_sans(9, True), fill=(241, 191, 0))
    # tanker hull + superstructure
    hx, hy = x + 30, y + h - 58
    d.polygon([(hx, hy), (hx + 150, hy), (hx + 168, hy + 22), (hx - 6, hy + 22)], fill=(24, 24, 24))
    d.rectangle([hx + 96, hy - 26, hx + 138, hy], fill=(40, 40, 40))
    d.rectangle([hx + 118, hy - 40, hx + 130, hy - 26], fill=(179, 35, 42))
    for px in range(hx + 12, hx + 92, 18):
        d.rectangle([px, hy + 4, px + 8, hy + 12], fill=(241, 191, 0))
    # spiked mine: dark steel, gold spikes, dashed white ring (not a sun)
    mx, my, mr = x + w - 70, y + 58, 13
    for a in range(0, 360, 45):
        rad = math.radians(a)
        d.line([mx + int(mr * math.cos(rad)), my + int(mr * math.sin(rad)),
                mx + int((mr + 8) * math.cos(rad)), my + int((mr + 8) * math.sin(rad))],
               fill=(212, 160, 23), width=3)
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(40, 40, 40), outline=(212, 160, 23), width=2)
    for a in range(0, 360, 20):
        rad = math.radians(a)
        d.point([mx + int((mr + 14) * math.cos(rad)), my + int((mr + 14) * math.sin(rad))], fill=(255, 255, 255))
    d.text((x + 14, y + 8), "STRAIT OF HORMUZ", font=f_sans(11, True), fill=(255, 255, 255))


def draw_scene_ukraine(d, x, y, w, h):
    """Night sky, three drones on dashed paths, white flag of truce."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 24, 52))
    for sx, sy in [(20, 14), (60, 30), (110, 12), (160, 24), (220, 14), (260, 28)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # dashed flight paths
    for (x0, y0, x1, y1) in [(30, 96, 150, 46), (90, 108, 210, 58), (170, 100, 280, 40)]:
        steps = 14
        for i in range(steps):
            t0, t1 = i / steps, (i + 0.5) / steps
            d.line([x + x0 + (x1 - x0) * t0, y + y0 + (y1 - y0) * t0,
                    x + x0 + (x1 - x0) * t1, y + y0 + (y1 - y0) * t1], fill=(150, 160, 190), width=1)
    # drones: small quadcopter glyphs
    for (dx, dy) in [(150, 46), (210, 58), (280, 40)]:
        cx, cy = x + dx, y + dy
        d.ellipse([cx - 12, cy - 4, cx + 12, cy + 4], fill=(200, 205, 215))
        d.ellipse([cx - 16, cy - 8, cx - 8, cy], fill=(120, 130, 150))
        d.ellipse([cx + 8, cy - 8, cx + 16, cy], fill=(120, 130, 150))
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(179, 35, 42))
    # white flag of truce, bottom-left
    fx, fy = x + 18, y + h - 52
    d.line([fx, fy, fx, fy + 44], fill=(255, 255, 255), width=3)
    d.polygon([(fx, fy), (fx + 34, fy + 8), (fx, fy + 16)], fill=(255, 255, 255))
    d.text((fx + 42, fy + 22), "FREEZE OFFER", font=f_sans(10, True), fill=(255, 255, 255))
    d.text((x + 14, y + 8), "NIGHT SKY OVER UKRAINE", font=f_sans(11, True), fill=(255, 255, 255))

SCENES = {"spain": draw_scene_spain, "gulf": draw_scene_gulf, "ukraine": draw_scene_ukraine}


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    y = 0

    # ---- masthead (0..80) ----
    d.rectangle([0, 0, W, 80], fill=NAVY)
    d.rectangle([0, 80, W, 83], fill=GOLD)
    d.text((M, 10), TITLE, font=f_serif(34, True), fill=WHITE)
    d.text((M, 52), EDITION.upper() + "  ·  " + SUBTITLE, font=f_sans(13), fill=(200, 205, 215))
    d.text((W - M - 150, 14), "46 STORIES", font=f_sans(13, True), fill=GOLD)
    d.text((W - M - 150, 34), "12 REGIONS", font=f_sans(13, True), fill=GOLD)
    d.text((W - M - 150, 54), "29 NOV 2026", font=f_sans(13, True), fill=(200, 205, 215))
    y = 83

    # ---- stat strip (83..135) ----
    cw = (W - 2 * M) // 6
    for i, (num, label, tag) in enumerate(STAT_STRIP):
        x0 = M + i * cw
        d.line([x0, y + 6, x0, y + 46], fill=RULE, width=1) if i else None
        d.text((x0 + 6, y + 4), num, font=f_sans(19, True), fill=NAVY)
        for j, ln in enumerate(fit(d, label, f_sans(10), cw - 12, 2)):
            d.text((x0 + 6, y + 27 + j * 12), ln, font=f_sans(10), fill=GREY)
    d.line([M, y + 52, W - M, y + 52], fill=RULE, width=1)
    y = 135

    # ---- region bar (135..159) ----
    d.text((M, y + 5), "REGIONS:", font=f_sans(10, True), fill=NAVY)
    rx = M + 62
    for r in REGIONS:
        wch = int(d.textlength(r, font=f_sans(10, True))) + 12
        d.rounded_rectangle([rx, y + 3, rx + wch, y + 20], radius=9, outline=NAVY, width=1)
        d.text((rx + 6, y + 6), r, font=f_sans(10, True), fill=NAVY)
        rx += wch + 5
    y = 159

    # ---- leads (159..543), 3 x 128 ----
    for lead in LEADS:
        ly = y
        d.line([M, ly, W - M, ly], fill=RULE, width=1)
        # scene left 300x128
        SCENES[lead["scene"]](d, M, ly + 4, 300, 120)
        tx = M + 312
        tw = W - M - tx
        # kicker left, source right, tag chip far right
        d.text((tx, ly + 6), lead["kicker"], font=f_sans(10, True), fill=RED)
        tagcol = CONF_BG if lead["tag"] == "CONFIRMED" else REP_BG
        tag_chip(d, tx + tw - 96, ly + 4, lead["tag"], f_sans(9, True), tagcol)
        src = fit(d, lead["source"], f_sans(9), tw - 220, 1)[0]
        d.text((tx + tw - 104 - int(d.textlength(src, font=f_sans(9))) - 8, ly + 6), src, font=f_sans(9), fill=GREY)
        # headline
        d.text((tx, ly + 22), lead["headline"], font=f_serif(23, True), fill=INK)
        # deck 2 lines
        for j, ln in enumerate(fit(d, lead["deck"], f_sans(13), tw, 2)):
            d.text((tx, ly + 52 + j * 16), ln, font=f_sans(13), fill=(40, 40, 40))
        # body 2 lines
        for j, ln in enumerate(fit(d, lead["body"], f_sans(11), tw, 2)):
            d.text((tx, ly + 86 + j * 14), ln, font=f_sans(11), fill=(70, 70, 70))
        # why + numbers, one line each
        d.text((tx, ly + 114), "WHY IT MATTERS: " + lead["why"], font=f_sans(10), fill=NAVY)
        y += 127
    d.line([M, y, W - M, y], fill=RULE, width=1)

    # ---- UTC timeline (543..591) ----
    d.rectangle([M, y + 2, W - M, y + 46], fill=NAVY2)
    d.text((M + 8, y + 4), "UTC TIMELINE — 29 NOV", font=f_sans(10, True), fill=GOLD)
    cols = 3
    per = 3
    for ci in range(cols):
        cx = M + 8 + ci * 316
        for ri in range(per):
            idx = ci * per + ri
            if idx >= len(TIMELINE):
                break
            t, ev = TIMELINE[idx]
            yy = y + 15 + ri * 10
            d.text((cx, yy), t, font=f_sans(9, True), fill=GOLD)
            evl = fit(d, ev, f_sans(9), 316 - 78, 1)
            d.text((cx + 78, yy), evl[0] if evl else "", font=f_sans(9), fill=WHITE)
    y += 48

    # ---- grid header (591..615) + grid 4x50 (615..815) ----
    d.text((M, y + 4), "AROUND THE WORLD — 12 MORE STORIES", font=f_sans(11, True), fill=NAVY)
    d.text((W - M - 210, y + 4), "ALL DATED 29 NOV 2026", font=f_sans(10, True), fill=GREY)
    y += 24
    gw = (W - 2 * M) // 3
    for gi, (gid, region, head, summ, src, tag) in enumerate(GRID):
        r, c = divmod(gi, 3)
        gx, gy = M + c * gw, y + r * 50
        if r:
            d.line([M, gy, W - M, gy], fill=LIGHT, width=1)
        d.text((gx, gy + 2), gid, font=f_sans(10, True), fill=RED)
        d.text((gx + 24, gy + 2), region, font=f_sans(10, True), fill=NAVY)
        tagcol = CONF_BG if tag == "CONFIRMED" else REP_BG
        d.text((gx + gw - 66, gy + 2), tag, font=f_sans(8, True), fill=tagcol)
        for j, ln in enumerate(fit(d, head, f_sans(12, True), gw - 10, 1)):
            d.text((gx, gy + 15), ln, font=f_sans(12, True), fill=INK)
        for j, ln in enumerate(fit(d, summ, f_sans(10), gw - 10, 1)):
            d.text((gx, gy + 31), ln, font=f_sans(10), fill=(70, 70, 70))
    y += 200

    # ---- index header (815..833) + index 4 cols x 8 rows (833..1009) ----
    d.line([M, y, W - M, y], fill=RULE, width=1)
    d.text((M, y + 3), "THE INDEX — 31 MORE STORIES IN BRIEF", font=f_sans(11, True), fill=NAVY)
    d.text((W - M - 260, y + 3), "HEADLINE + ONE LINE EACH", font=f_sans(10), fill=GREY)
    y += 18
    iw = (W - 2 * M) // 4
    for ii, (iid, region, head, summ, src, tag) in enumerate(INDEX):
        r, c = divmod(ii, 4)
        ix, iy = M + c * iw, y + r * 22
        d.text((ix, iy), iid, font=f_sans(9, True), fill=RED)
        hl = fit(d, head, f_sans(10, True), iw - 30, 1)[0]
        d.text((ix + 26, iy), hl, font=f_sans(10, True), fill=INK)
        sl = fit(d, summ, f_sans(9), iw - 10, 1)[0]
        d.text((ix, iy + 11), sl, font=f_sans(9), fill=(90, 90, 88))
    y += 176

    # ---- footer (1009..1024) ----
    d.line([M, y, W - M, y], fill=RULE, width=1)
    d.text((M, y + 3), "CONFIRMED = ≥2 wires or official source  ·  REPORTED = single wire or claim  ·  *Lead 2: deployment & sea-drone strike confirmed; IRGC mine claim UNVERIFIED",
           font=f_sans(9), fill=GREY)

    img.save("entry.png")
    print("saved entry.png", img.size)


if __name__ == "__main__":
    render()
