#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Fresh code written for the news-image-20261204 bounty. Every headline
below was verified against real reporting of 4 December 2026 (SCMP,
Just Security Early Edition, AP, WSJ/Reuters via Times Now, AFP).
Run: python3 draw_news_image.py  -> writes entry.png next to this script.
Deterministic: no network, no clock, no randomness; same bytes every run.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (22, 22, 22)
NAVY = (20, 48, 74)
NAVY2 = (31, 78, 121)
DARK = (12, 24, 38)
RED = (180, 35, 24)
GOLD = (201, 162, 39)
GREY = (90, 90, 90)
WHITE = (255, 255, 255)
ORANGE = (232, 126, 32)
YELLOW = (245, 200, 60)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_DATE = font("DejaVuSans-Bold.ttf", 36)
F_KICK = font("DejaVuSans-Bold.ttf", 24)
F_HEAD = font("DejaVuSans-Bold.ttf", 40)
F_HEAD_SM = font("DejaVuSans-Bold.ttf", 33)
F_DECK = font("DejaVuSans.ttf", 26)
F_DECK_SM = font("DejaVuSans.ttf", 24)
F_CAP = font("DejaVuSans-Bold.ttf", 22)
F_FOOT = font("DejaVuSans.ttf", 21)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def wrap(text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(x, y, max_w, lines, fnt, fill=INK, leading=None):
    if leading is None:
        leading = int(fnt.size * 1.22)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


# ---------- masthead ----------
d.rectangle([0, 0, W, 140], fill=NAVY)
d.text((32, 18), "THE DAY IN ONE IMAGE", font=F_TITLE, fill=WHITE)
d.text((32, 84), "Friday, 4 December 2026", font=F_DATE, fill=GOLD)
d.rectangle([0, 140, W, 146], fill=GOLD)

# ---------- lead visual: blast at the Sarov nuclear centre ----------
VX, VY, VW, VH = 32, 160, 960, 240
d.rectangle([VX, VY, VX + VW, VY + VH], fill=DARK)
# night sky stars
for sx, sy in [(90, 185), (200, 175), (330, 195), (700, 180), (820, 200),
               (920, 175), (480, 185), (600, 205)]:
    d.ellipse([VX + sx - 2, VY + sy - 172, VX + sx + 2, VY + sy - 168],
              fill=(200, 200, 200))
# facility blocks
d.rectangle([VX + 60, VY + 150, VX + 300, VY + 206], fill=(40, 58, 80))
d.rectangle([VX + 330, VY + 120, VX + 520, VY + 206], fill=(52, 74, 100))
d.rectangle([VX + 560, VY + 165, VX + 760, VY + 206], fill=(40, 58, 80))
d.rectangle([VX + 790, VY + 140, VX + 920, VY + 206], fill=(52, 74, 100))
# lit windows
for wx in range(VX + 80, VX + 280, 34):
    d.rectangle([wx, VY + 168, wx + 14, VY + 182], fill=(240, 214, 130))
for wx in range(VX + 350, VX + 500, 34):
    d.rectangle([wx, VY + 140, wx + 14, VY + 154], fill=(240, 214, 130))
# explosion burst over the main block
cx, cy = VX + 425, VY + 95
pts = []
for k in range(16):
    ang = math.pi * 2 * k / 16
    r = 58 if k % 2 == 0 else 26
    pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.85))
d.polygon(pts, fill=ORANGE)
d.ellipse([cx - 22, cy - 20, cx + 22, cy + 20], fill=YELLOW)
# smoke wisps
for ox, oy, r in [(330, 60, 16), (300, 42, 12), (520, 58, 14), (545, 40, 10)]:
    d.ellipse([VX + ox - r, VY + oy - r, VX + ox + r, VY + oy + r],
              fill=(120, 120, 120))
# ground line + caption bar
d.rectangle([VX, VY + VH - 34, VX + VW, VY + VH], fill=(0, 0, 0))
d.text((VX + 14, VY + VH - 29),
       "SAROV, RUSSIA  —  BLAST AT THE NUCLEAR ARMS CENTRE",
       font=F_CAP, fill=WHITE)

# ---------- lead headline ----------
y = 416
d.text((32, y), "RUSSIA", font=F_KICK, fill=RED)
y = text_block(32, y + 32, 960,
               wrap("Blast kills 5 at Russia's nuclear arms centre",
                    F_HEAD, 960), F_HEAD)
y = text_block(32, y + 6, 960,
               wrap("Fire erupts during testing at the Sarov Federal Nuclear "
                    "Centre; Moscow says radiation is normal.",
                    F_DECK, 960), F_DECK)
d.line([32, y + 12, W - 32, y + 12], fill=GREY, width=2)

# ---------- 2x2 story grid ----------
stories = [
    ("UKRAINE", "Kyiv hit again",
     "Deadly strikes rock Kyiv; Moscow summons UK and French envoys."),
    ("IRAN WAR", "F-16 down near Hormuz",
     "US jet down near the Strait of Hormuz; pilot rescued by drone boat."),
    ("VENEZUELA", "Gonz\u00e1lez comes home",
     "Opposition leader Gonz\u00e1lez returns to Caracas after two years away."),
    ("ISRAEL", "Eisenkot nears power",
     "Israel\u2019s PM-elect nears ousting Netanyahu as allied MPs break ranks."),
]
gx0, gy0 = 32, y + 30
col_w, row_h = 472, 148
for i, (kick, head, deck) in enumerate(stories):
    x = gx0 + (i % 2) * (col_w + 16)
    yy = gy0 + (i // 2) * row_h
    d.text((x, yy), kick, font=F_KICK, fill=RED)
    d.text((x, yy + 30), head, font=F_HEAD_SM, fill=INK)
    text_block(x, yy + 72, col_w, wrap(deck, F_DECK_SM, col_w), F_DECK_SM,
               leading=29)

# ---------- footer strip ----------
fy = 954
d.rectangle([0, fy, W, H], fill=NAVY)
foot = ("ALSO  \u2022  Nobel chief ousted \u2014 Trump cheers  \u2022  Huang grilled "
        "by Senate  \u2022  El Ni\u00f1o into 2027  \u2022  US sheds 6,000 jobs "
        " \u2022  Kim wraps up China visit  \u2022  Haiti raid breaches gang "
        "stronghold")
text_block(32, fy + 9, 960, wrap(foot, F_FOOT, 960), F_FOOT, fill=WHITE,
           leading=26)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(f"wrote {out} ({os.path.getsize(out)} bytes, {img.size})")
