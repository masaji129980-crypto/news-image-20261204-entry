#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news summary image (build-time only).

Stories verified from wire/news reports dated Friday 4 December 2026:
  1. Kyiv: Russia's third straight day of strikes; shopping mall hit, 5 killed.
  2. Beijing: Kim Jong Un concludes his state visit to China after meeting Xi.
  3. New Delhi: India's Parliament passes women's reservation + delimitation bills.
  4. Sudan: UAE withdraws from the Quad working on the Sudan conflict.
  5. Horn of Africa: UN seeks $2.8bn to tackle hunger / famine risk.
  6. Washington: Nvidia CEO Jensen Huang grilled in public at the US Senate.
Footer: World Chess Championship Game 7 drawn (Gukesh-Sindarov, Geneva);
        UN: strongest El Nino on record set to peak in Dec-Jan.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 233)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
GOLD = (233, 196, 106)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FSB = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, cx, y, text, fnt, fill):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=4)

# ---- header ----
d.rectangle([4, 4, W - 5, 122], fill=NAVY)
draw_centered(d, W // 2, 18, "THE WORLD IN ONE DAY", font(FSB, 54), WHITE)
draw_centered(d, W // 2, 82, "FRIDAY  \u2022  4 DECEMBER 2026", font(FB, 30), GOLD)

# ---- panels ----
M, G = 16, 12
PW = (W - 2 * M - 2 * G) // 3          # 322
PH = 378
TOP = 134
ROWS = [TOP, TOP + PH + G]             # 134, 524

PANELS = [
    dict(tag="KYIV  \u2022  UKRAINE", accent=(142, 43, 37),
         head="Russia strikes Kyiv for a third day",
         sub="Shopping mall hit; five killed as attacks on cities go on.",
         pic="kyiv"),
    dict(tag="BEIJING  \u2022  CHINA", accent=(176, 58, 46),
         head="Kim ends state visit to China",
         sub="North Korea's leader meets Xi Jinping in Beijing.",
         pic="flags"),
    dict(tag="NEW DELHI  \u2022  INDIA", accent=(46, 107, 79),
         head="India passes women's reservation bills",
         sub="Parliament clears delimitation and quota laws.",
         pic="parliament"),
    dict(tag="SUDAN", accent=(192, 122, 26),
         head="UAE quits the Quad on Sudan",
         sub="Emirates leaves the group seeking peace in Sudan.",
         pic="quad"),
    dict(tag="HORN OF AFRICA", accent=(47, 93, 124),
         head="UN seeks $2.8bn to fight hunger",
         sub="Famine risk grows across the Horn of Africa.",
         pic="wheat"),
    dict(tag="WASHINGTON  \u2022  USA", accent=(91, 74, 138),
         head="Senate grills Nvidia chief Huang",
         sub="US senators question the AI chip boss in public.",
         pic="chip"),
]


def pic_kyiv(x0, y0, w, h):
    """City skyline with an explosion burst and smoke."""
    base = y0 + h - 28
    d.rectangle([x0, base, x0 + w, y0 + h], fill=(58, 58, 66))
    # buildings
    heights = [58, 92, 70, 110, 78, 98, 64]
    bw = w // 7
    for i, hh in enumerate(heights):
        bx = x0 + i * bw + 3
        d.rectangle([bx, base - hh, bx + bw - 6, base], fill=(38, 38, 46))
        for wy in range(base - hh + 10, base - 8, 18):
            d.rectangle([bx + 6, wy, bx + 12, wy + 8], fill=(233, 196, 106))
    # explosion burst top right
    cx, cy = x0 + w - 52, y0 + 42
    for r, col in [(44, (255, 176, 66)), (32, (255, 120, 40)), (20, (200, 40, 30))]:
        pts = []
        import math
        for k in range(12):
            ang = k * math.pi / 6
            rr = r if k % 2 == 0 else r * 0.55
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=col)
    # smoke puffs
    for sx, sy, sr in [(x0 + 40, y0 + 40, 18), (x0 + 66, y0 + 26, 14), (x0 + 90, y0 + 46, 12)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 150, 150))


def pic_flags(x0, y0, w, h):
    """Two crossed flags: China (red, yellow stars) and North Korea."""
    cy = y0 + h // 2
    # poles
    d.line([x0 + 60, y0 + 12, x0 + 150, cy + 40], fill=(120, 90, 40), width=6)
    d.line([x0 + w - 60, y0 + 12, x0 + w - 150, cy + 40], fill=(120, 90, 40), width=6)
    # China flag (left, red with stars)
    d.polygon([(x0 + 60, y0 + 14), (x0 + 150, y0 + 40), (x0 + 128, y0 + 96), (x0 + 48, y0 + 70)],
              fill=(222, 41, 16))
    d.ellipse([x0 + 74, y0 + 34, x0 + 88, y0 + 48], fill=(255, 222, 0))
    d.ellipse([x0 + 96, y0 + 44, x0 + 104, y0 + 52], fill=(255, 222, 0))
    d.ellipse([x0 + 108, y0 + 56, x0 + 116, y0 + 64], fill=(255, 222, 0))
    # North Korea flag (right, blue-white-red stripes with star)
    d.polygon([(x0 + w - 60, y0 + 14), (x0 + w - 150, y0 + 40), (x0 + w - 128, y0 + 96),
               (x0 + w - 48, y0 + 70)], fill=(200, 30, 40))
    d.polygon([(x0 + w - 62, y0 + 30), (x0 + w - 138, y0 + 50), (x0 + w - 130, y0 + 74),
               (x0 + w - 56, y0 + 54)], fill=(255, 255, 255))
    d.ellipse([x0 + w - 108, y0 + 42, x0 + w - 92, y0 + 58], fill=(255, 255, 255))
    d.ellipse([x0 + w - 104, y0 + 46, x0 + w - 96, y0 + 54], fill=(200, 30, 40))
    # handshake arc below
    d.arc([x0 + w // 2 - 46, cy + 8, x0 + w // 2 + 46, cy + 66], 0, 180, fill=INK, width=5)


def pic_parliament(x0, y0, w, h):
    """Parliament dome + columns, with a ballot box."""
    base = y0 + h - 24
    cx = x0 + w // 2
    d.rectangle([x0 + 30, base - 46, x0 + w - 30, base], fill=(210, 200, 170))
    # columns
    for i in range(6):
        colx = x0 + 44 + i * ((w - 88) // 5)
        d.rectangle([colx, base - 46, colx + 10, base], fill=(245, 240, 220))
    # dome
    d.pieslice([cx - 52, base - 108, cx + 52, base - 20], 180, 360, fill=(46, 107, 79))
    d.rectangle([cx - 4, base - 128, cx + 4, base - 104], fill=(46, 107, 79))
    d.ellipse([cx - 8, base - 134, cx + 8, base - 118], fill=(233, 196, 106))
    # ballot box with a paper slip in its slot
    bx, by = x0 + w - 92, base - 58
    d.rectangle([bx, by, bx + 46, by + 34], fill=(142, 43, 37))
    d.rectangle([bx + 4, by - 8, bx + 42, by], fill=(120, 30, 26))
    d.rectangle([bx + 16, by - 30, bx + 30, by - 8], fill=WHITE, outline=INK, width=2)


def pic_quad(x0, y0, w, h):
    """Four dots in a ring; one breaks away with an arrow."""
    cx, cy = x0 + w // 2 - 26, y0 + h // 2 + 6
    r = 46
    cols = [(47, 93, 124), (46, 107, 79), (142, 43, 37), (192, 122, 26)]
    import math
    for k, col in enumerate(cols[:3]):
        ang = math.pi / 2 + k * (2 * math.pi / 4)
        d.ellipse([cx + r * math.cos(ang) - 16, cy + r * math.sin(ang) - 16,
                   cx + r * math.cos(ang) + 16, cy + r * math.sin(ang) + 16], fill=col)
    # departing dot (4th) up-right with arrow
    ax, ay = cx + 104, cy - 58
    d.ellipse([ax - 16, ay - 16, ax + 16, ay + 16], fill=cols[3])
    d.line([cx + 42, cy - 30, ax - 20, ay + 14], fill=(192, 122, 26), width=5)
    d.polygon([(ax - 20, ay + 4), (ax - 4, ay + 24), (ax - 28, ay + 24)], fill=(192, 122, 26))


def pic_wheat(x0, y0, w, h):
    """Wheat stalk over dry cracked ground, with a rising sun."""
    cx = x0 + w // 2
    base = y0 + h - 22
    # sun
    d.ellipse([x0 + w - 84, y0 + 16, x0 + w - 28, y0 + 72], fill=(233, 150, 40))
    # ground
    d.rectangle([x0, base, x0 + w, y0 + h], fill=(196, 150, 96))
    d.line([x0 + 20, base + 8, x0 + 90, base + 2], fill=(150, 105, 60), width=3)
    d.line([x0 + 120, base + 10, x0 + 200, base + 4], fill=(150, 105, 60), width=3)
    # stalk
    d.line([cx, base, cx, y0 + 34], fill=(120, 90, 30), width=5)
    import math
    for k in range(5):
        gy = y0 + 44 + k * 18
        for s in (-1, 1):
            d.ellipse([cx + s * 26 - 12, gy - 7, cx + s * 26 + 12, gy + 7], fill=(222, 178, 60))
        d.ellipse([cx - 8, gy - 6, cx + 8, gy + 6], fill=(200, 150, 40))
    # leaves
    d.polygon([(cx, base - 30), (cx - 52, base - 6), (cx, base - 2)], fill=(120, 140, 60))
    d.polygon([(cx, base - 56), (cx + 52, base - 32), (cx, base - 28)], fill=(120, 140, 60))


def pic_chip(x0, y0, w, h):
    """A computer chip with a question mark, under a gavel bar."""
    cx, cy = x0 + w // 2, y0 + h // 2 + 4
    s = 74
    # pins
    for i in range(4):
        off = -42 + i * 28
        d.line([cx + off, cy - s // 2 - 18, cx + off, cy - s // 2], fill=INK, width=4)
        d.line([cx + off, cy + s // 2, cx + off, cy + s // 2 + 18], fill=INK, width=4)
        d.line([cx - s // 2 - 18, cy + off, cx - s // 2, cy + off], fill=INK, width=4)
        d.line([cx + s // 2, cy + off, cx + s // 2 + 18, cy + off], fill=INK, width=4)
    d.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2], fill=(30, 30, 40))
    d.rectangle([cx - s // 2 + 10, cy - s // 2 + 10, cx + s // 2 - 10, cy + s // 2 - 10],
                fill=(91, 74, 138))
    draw_centered(d, cx, cy - 24, "?", font(FB, 44), WHITE)
    # gavel above
    d.rectangle([cx - 62, y0 + 14, cx + 62, y0 + 26], fill=(120, 90, 40))
    d.rectangle([cx - 8, y0 + 26, cx + 8, y0 + 40], fill=(90, 65, 25))


PICS = {"kyiv": pic_kyiv, "flags": pic_flags, "parliament": pic_parliament,
        "quad": pic_quad, "wheat": pic_wheat, "chip": pic_chip}

for idx, p in enumerate(PANELS):
    col, row = idx % 3, idx // 3
    x0 = M + col * (PW + G)
    y0 = ROWS[row]
    # panel card
    d.rectangle([x0, y0, x0 + PW, y0 + PH], fill=WHITE, outline=INK, width=2)
    # tag bar
    d.rectangle([x0 + 2, y0 + 2, x0 + PW - 2, y0 + 36], fill=p["accent"])
    d.text((x0 + 12, y0 + 9), p["tag"], font=font(FB, 20), fill=WHITE)
    # pictogram
    pic_y0, pic_h = y0 + 36, 148
    d.rectangle([x0 + 2, pic_y0, x0 + PW - 2, pic_y0 + pic_h], fill=(238, 234, 220))
    PICS[p["pic"]](x0 + 14, pic_y0 + 4, PW - 28, pic_h - 8)
    # headline
    hx, hw = x0 + 12, PW - 24
    lines = wrap(d, p["head"], font(FB, 25), hw)
    hy = pic_y0 + pic_h + 12
    for ln in lines[:3]:
        d.text((hx, hy), ln, font=font(FB, 25), fill=INK)
        hy += 30
    # sub
    sub_lines = wrap(d, p["sub"], font(FR, 18), hw)
    sy = y0 + PH - 14 - len(sub_lines) * 22
    for ln in sub_lines:
        d.text((hx, sy), ln, font=font(FR, 18), fill=GREY)
        sy += 22

# ---- footer strip ----
fy = ROWS[1] + PH + G  # 914
d.rectangle([M, fy, W - M, fy + 92], fill=NAVY)
d.text((M + 14, fy + 10), "ALSO TODAY", font=font(FB, 20), fill=GOLD)
d.text((M + 14, fy + 38),
       "World Chess: Gukesh draws Game 7 with Sindarov in Geneva.",
       font=font(FR, 21), fill=WHITE)
d.text((M + 14, fy + 64),
       "UN: strongest El Ni\u00f1o on record set to peak in December\u2013January.",
       font=font(FR, 21), fill=WHITE)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, img.mode)
