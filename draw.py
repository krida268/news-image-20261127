#!/usr/bin/env python3
"""Draw 'THE WORLD TODAY' front page for Friday 27 November 2026.
Original programmatic artwork: masthead, headlines, and simple drawn
illustrations (skyline/explosion, storm, chess board). No photos used.
Output: 1024x1024 PNG."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (40, 40, 40)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for ln in wrap(draw, text, fnt, max_w):
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def hline(draw, x0, x1, y, w=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ----
hline(d, 36, 988, 28, 3)
d.text((512, 44), "THE WORLD TODAY", font=font(SERIF_B, 66),
       fill=INK, anchor="ma")
d.text((512, 118), "FRIDAY, 27 NOVEMBER 2026  ·  THE DAY'S WORLD NEWS IN ONE PAGE",
       font=font(SANS_B, 19), fill=RED, anchor="ma")
hline(d, 36, 988, 152, 4)

# ---- Lead story: Kuwait drone strike ----
# Left text block
d.text((40, 168), "MIDDLE EAST  —  LEAD STORY", font=font(SANS_B, 18), fill=RED)
y = para(d, 40, 196, "Drone strike in Kuwait kills two Italians; Iran denies role",
         font(SERIF_B, 40), 520, 48)
y = para(d, 40, y + 8,
         "Officials say an Iranian drone hit a site in Kuwait, killing two "
         "Italian workers. Tehran denies responsibility as tensions rise "
         "across the Gulf.",
         font(SERIF, 19), 520, 26)
d.text((40, y + 10), "Reports: NYT · BBC · NDTV",
       font=font(SANS, 15), fill=GREY)

# Right illustration panel: night skyline + blast
px0, py0, px1, py1 = 590, 168, 984, 452
d.rectangle([px0, py0, px1, py1], fill=(24, 32, 54))
d.rectangle([px0, py0, px1, py1], outline=INK, width=3)
# stars
for sx, sy in [(620, 190), (700, 210), (780, 185), (880, 205), (950, 185),
               (660, 240), (830, 235), (920, 250)]:
    d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 220))
# buildings
import random
random.seed(7)
bx = px0 + 8
while bx < px1 - 30:
    bw = random.randint(34, 62)
    bh = random.randint(90, 190)
    d.rectangle([bx, py1 - bh, bx + bw, py1], fill=(12, 18, 34))
    for wy in range(py1 - bh + 12, py1 - 12, 22):
        for wx in range(bx + 8, bx + bw - 8, 16):
            if random.random() < 0.5:
                d.rectangle([wx, wy, wx + 6, wy + 9], fill=(255, 214, 120))
    bx += bw + 6
# explosion burst
cx, cy = 800, 310
for r, col in [(68, (255, 140, 40)), (50, (255, 190, 60)),
               (33, (255, 230, 130)), (17, (255, 250, 220))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
for ang in range(0, 360, 30):
    import math
    x2 = cx + 86 * math.cos(math.radians(ang))
    y2 = cy + 86 * math.sin(math.radians(ang))
    d.line([(cx, cy), (x2, y2)], fill=(255, 170, 60), width=5)
# smoke
for sx, sy, sr in [(720, 240, 24), (770, 218, 30), (850, 232, 26), (900, 255, 20)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 120, 125))
d.text((787, 415), "KUWAIT", font=font(SANS_B, 20), fill=(255, 255, 255), anchor="ma")

hline(d, 36, 988, 478, 2)

# ---- Row 2: two stories ----
# Left: Thanksgiving storm
d.text((40, 496), "UNITED STATES", font=font(SANS_B, 17), fill=RED)
y = para(d, 40, 522, "Thanksgiving storm batters East Coast",
         font(SERIF_B, 27), 450, 33)
y = para(d, 40, y + 6,
         "The 100th Macy's parade is postponed; 800,000+ homes lose "
         "power and 1,000+ flights are cancelled.",
         font(SERIF, 17), 450, 23)
# storm mini-illustration (below the deck text)
for cx0, cy0, cr in [(90, 688, 30), (140, 680, 38), (190, 690, 30)]:
    d.ellipse([cx0 - cr, cy0 - cr, cx0 + cr, cy0 + cr], fill=(110, 115, 130))
d.polygon([(150, 716), (130, 750), (152, 750), (134, 782), (166, 730)],
          fill=(255, 200, 40))
for rx in range(70, 230, 22):
    d.line([(rx, 766), (rx - 8, 790)], fill=(90, 120, 180), width=3)

# divider
d.line([(512, 496), (512, 800)], fill=RULE, width=2)

# Right: Zelenskyy
d.text((536, 496), "UKRAINE", font=font(SANS_B, 17), fill=RED)
y = para(d, 536, 522, "Zelenskyy warns Russia may hit the power grid again",
         font(SERIF_B, 27), 448, 33)
y = para(d, 536, y + 6,
         "Kyiv braces for fresh strikes on energy sites. EU leaders stay "
         "split over a proposed €45bn loan to fund Ukraine next year.",
         font(SERIF, 17), 448, 23)
d.text((536, 668), "“The grid is the target.”", font=font(SERIF, 20), fill=INK)
d.text((536, 700), "— President Zelenskyy, BBC interview",
       font=font(SANS, 15), fill=GREY)
# power pylon mini-drawing (right side, clear of the quote)
d.line([(900, 800), (900, 730)], fill=INK, width=4)
d.line([(868, 748), (932, 748)], fill=INK, width=4)
d.line([(900, 730), (872, 700)], fill=INK, width=3)
d.line([(900, 730), (928, 700)], fill=INK, width=3)
d.line([(868, 748), (836, 782)], fill=INK, width=2)
d.line([(932, 748), (964, 782)], fill=INK, width=2)

hline(d, 36, 988, 812, 2)

# ---- Row 3: three columns ----
cols = [
    (40, "GAZA", "Israel kills 10 in Gaza; Hamas weighs reply",
     "Ten people are killed in Gaza as Hamas weighs its response. "
     "Sixteen schoolchildren have died there this month."),
    (360, "SPORT", "Gukesh, Sindarov draw marathon Game 3",
     "Nothing separates the two in the World Chess Championship "
     "after three games — the longest of the match so far."),
    (680, "BRITAIN", "UK net migration falls to lowest since 1997",
     "Net migration to Britain drops to its lowest level since 1997, "
     "outside the pandemic years, new figures show."),
]
for x0, kick, head, deck in cols:
    d.text((x0, 824), kick, font=font(SANS_B, 16), fill=RED)
    y = para(d, x0, 848, head, font(SERIF_B, 21), 296, 26)
    para(d, x0, y + 4, deck, font(SERIF, 14), 296, 19)
d.line([(344, 824), (344, 964)], fill=RULE, width=1)
d.line([(664, 824), (664, 964)], fill=RULE, width=1)

hline(d, 36, 988, 978, 3)
d.text((512, 986), "BLACK FRIDAY: shoppers hunt deals as discounts deepen  ·  Tanker capsizes off Ibiza, one dead  ·  Depardieu to stand trial",
       font=font(SANS_B, 14), fill=INK, anchor="ma")

img.save("/home/hatch/workspace/projects-gratis/news-image-20261127/entry.png",
         optimize=True)
print("saved")
