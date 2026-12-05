#!/usr/bin/env python3
"""Draw one 1024x1024 newspaper front page summing up Friday 4 December 2026.

Deterministic: same story data -> same PNG bytes. No network, no randomness.
Every story below was reported on 4 December 2026; each is attributed on the page.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (185, 28, 28)
TEAL = (15, 118, 110)
AMBER = (217, 119, 6)
GREY = (90, 90, 90)
RULE = (60, 60, 60)
CARD = (255, 252, 245)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, max_w, leading, fill=INK, max_lines=None):
    lines = wrap(s, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        text(x, y, ln, font, fill)
        y += leading
    return y

def hline(x0, x1, y, fill=RULE, wdt=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

M = 28
R = W - M

# ---------- Masthead ----------
text(W // 2, 14, "THE WORLD IN ONE DAY", F(SERIF_B, 58), anchor="ma")
text(W // 2, 84, "Friday, 4 December 2026", F(SERIF_I, 26), RED, anchor="ma")
hline(M, R, 122, INK, 3)
hline(M, R, 128, INK, 1)

kicker = ("BLAST AT RUSSIA NUCLEAR CENTRE KILLS 5  ·  IRAN: 3 TANKERS HIT HORMUZ MINES  ·  "
          "TRUMP DEFENDS NVIDIA CHIEF")
text(W // 2, 136, kicker, F(SANS_B, 15), RED, anchor="ma")
hline(M, R, 160, INK, 1)

# ---------- Region bar ----------
regions = [("EUROPE", 7), ("MIDDLE EAST", 5), ("ASIA-PACIFIC", 5),
           ("AMERICAS", 5), ("AFRICA", 1), ("GLOBAL", 3)]
total = sum(c for _, c in regions)
text(M, 168, f"{total} STORIES · 6 REGIONS · EVERY ONE DATED 4 DEC 2026", F(SANS_B, 14), TEAL)
rx = M
for name, c in regions:
    label = f"{name} {c}"
    wdt = d.textlength(label, font=F(SANS_B, 13)) + 18
    d.rounded_rectangle([rx, 190, rx + wdt, 214], 6, fill=TEAL)
    text(rx + wdt / 2, 195, label, F(SANS_B, 13), (255, 255, 255), anchor="ma")
    rx += wdt + 8
hline(M, R, 224, INK, 1)

# ---------- Stats strip ----------
stats = [("62", "dead in Indonesia's\nPapua unrest (police)"),
         ("5", "killed in blast at Sarov\nnuclear centre, Russia"),
         ("€1.79bn", "EU defence funding\nreported for Ukraine"),
         ("$471M", "spent by Trump super PAC\nin the midterms (filings)")]
sx = M
sw = (R - M) // 4
for num, lab in stats:
    text(sx + sw // 2, 232, num, F(SERIF_B, 30), RED, anchor="ma")
    yy = 268
    for ln in lab.split("\n"):
        text(sx + sw // 2, yy, ln, F(SANS, 11), GREY, anchor="ma")
        yy += 13
    sx += sw
hline(M, R, 302, INK, 1)

# ---------- Lead scenes ----------
def scene_sarov(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 213, 225))
    # lab buildings
    d.rectangle([x + 14, y + 34, x + 70, y + h - 10], fill=(100, 116, 139))
    d.rectangle([x + 78, y + 22, x + w - 14, y + h - 10], fill=(71, 85, 105))
    for i in range(3):
        for j in range(2):
            d.rectangle([x + 84 + i * 22, y + 30 + j * 18,
                         x + 96 + i * 22, y + 40 + j * 18], fill=(226, 232, 240))
    # blast star + smoke
    cx, cy = x + 42, y + 30
    for dx, dy in [(0, -18), (14, -10), (18, 4), (8, 14), (-8, 14), (-18, 4), (-14, -10)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=AMBER, width=4)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
    for i in range(3):
        d.ellipse([x + 60 + i * 16, y + 2 + i * 3, x + 78 + i * 16, y + 16 + i * 3],
                  fill=(148, 163, 184))
    # atom mark
    ax, ay = x + w - 34, y + h - 26
    d.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=(255, 255, 255))
    d.ellipse([ax - 14, ay - 6, ax + 14, ay + 6], outline=(255, 255, 255), width=2)
    d.ellipse([ax - 6, ay - 14, ax + 6, ay + 14], outline=(255, 255, 255), width=2)

def scene_hormuz3(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 230, 253))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(14, 116, 144))
    # three tankers
    for k, (tx, tw, col) in enumerate([(x + 10, 52, (185, 28, 28)),
                                       (x + 70, 56, (51, 65, 85)),
                                       (x + 134, 48, (217, 119, 6))]):
        d.polygon([(tx, y + h - 30), (tx + tw, y + h - 30),
                   (tx + tw - 8, y + h - 16), (tx + 8, y + h - 16)], fill=col)
        d.rectangle([tx + 6, y + h - 42, tx + 20, y + h - 30], fill=(100, 116, 139))
        d.ellipse([tx + 16, y + 4 + k * 3, tx + 32, y + 18 + k * 3], fill=(148, 163, 184))
    # mines
    for mx in (x + 44, x + 104, x + 156):
        my = y + h - 12
        d.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=INK)
        for dx, dy in [(0, -10), (8, -5), (8, 5), (0, 10), (-8, 5), (-8, -5)]:
            d.line([(mx, my), (mx + dx, my + dy)], fill=INK, width=2)

def scene_trump_nvidia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 252, 231))
    # white house columns
    for i in range(5):
        cx = x + 24 + i * 30
        d.rectangle([cx, y + 26, cx + 12, y + h - 18], fill=(100, 116, 139))
    d.polygon([(x + 12, y + 26), (x + w - 12, y + 26), (x + w // 2, y + 6)],
              fill=(51, 65, 85))
    # shield over chip
    cx, cy = x + w // 2 - 16, y + h - 46
    d.rectangle([cx, cy, cx + 32, cy + 26], fill=(22, 163, 74))
    for i in range(4):
        d.line([(cx + 4 + i * 8, cy), (cx + 4 + i * 8, cy - 6)], fill=INK, width=2)
        d.line([(cx + 4 + i * 8, cy + 26), (cx + 4 + i * 8, cy + 32)], fill=INK, width=2)
    text(cx + 16, cy + 6, "AI", F(SANS_B, 12), (255, 255, 255), anchor="ma")
    d.polygon([(x + w - 34, y + 30), (x + w - 18, y + 30), (x + w - 18, y + 44),
               (x + w - 26, y + 52), (x + w - 34, y + 44)], fill=AMBER, outline=INK)

leads = [
    ("SAROV, RUSSIA", "Blast at nuclear centre kills five",
     "A powder charge self-detonated at the Federal Nuclear Centre in Sarov, "
     "officials say. Five staff died; radiation is normal, no threat to the public.",
     "Reuters · BBC", scene_sarov),
    ("STRAIT OF HORMUZ", "Iran: three tankers hit mines",
     "The IRGC Navy says three oil tankers caught fire and exploded after striking "
     "mines in the strait. The claim awaits independent confirmation.",
     "AP", scene_hormuz3),
    ("WASHINGTON, USA", "Trump defends Nvidia chief",
     "After Senate grilling over China chip smuggling, Trump backs CEO Jensen "
     "Huang, who acknowledged Nvidia products have been smuggled abroad.",
     "Open Chronicle · Axios", scene_trump_nvidia),
]

ly = 312
lw = (R - M - 16) // 3
for i, (place, head, deck, src, scene) in enumerate(leads):
    x = M + i * (lw + 8)
    d.rectangle([x, ly, x + lw, ly + 236], fill=CARD, outline=RULE, width=1)
    scene(x + 8, ly + 8, lw - 16, 92)
    text(x + 8, ly + 106, place, F(SANS_B, 11), TEAL)
    yy = para(x + 8, ly + 122, head, F(SERIF_B, 17), lw - 16, 20, max_lines=3)
    yy = para(x + 8, yy + 2, deck, F(SANS, 11), lw - 16, 14, GREY, max_lines=4)
    text(x + 8, ly + 218, src, F(SANS, 10), GREY)

# ---------- Secondary cards ----------
cards = [
    ("LONDON · PARIS", "UK–France reject 'fake' transcript",
     "Moscow's Macron–Burnham call record branded fake; envoys summoned.", "AP"),
    ("SAUDI ARABIA", "Houthi strike kills navy chief",
     "Syria's navy commander + 3 officers killed at a Saudi base, officials say.", "AP"),
    ("BRUSSELS", "EU sends €1.79bn for Ukraine",
     "Reported new defence funding, expected for air defence and priorities.", "Open Chronicle"),
    ("WEST PAPUA", "Papua unrest toll rises to 62",
     "Police say deaths rose after independence-anniversary unrest.", "AP"),
    ("CARACAS", "González returns from exile",
     "Widely recognised election winner back after two years away.", "AP"),
    ("MANILA", "VP testifies in impeachment trial",
     "Philippine vice president faces unexplained-wealth charge.", "AP"),
    ("BEIRUT", "Hezbollah blocks Beirut roads",
     "Supporters protest as tension rises over weapons case.", "AP"),
    ("BEIJING", "Kim wraps rare China visit",
     "North Korean leader tours urban development, heads home.", "AP"),
]

cy0 = 560
cw = (R - M - 24) // 4
ch = 118
for i, (place, head, deck, src) in enumerate(cards):
    x = M + (i % 4) * (cw + 8)
    y = cy0 + (i // 4) * (ch + 8)
    d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=RULE, width=1)
    d.rectangle([x, y, x + cw, y + 18], fill=TEAL)
    text(x + 7, y + 3, place, F(SANS_B, 11), (255, 255, 255))
    yy = para(x + 7, y + 23, head, F(SERIF_B, 14), cw - 14, 16, max_lines=2)
    yy = para(x + 7, yy + 1, deck, F(SANS, 10), cw - 14, 12, GREY, max_lines=3)
    text(x + 7, y + ch - 15, src, F(SANS, 9), GREY)

# ---------- Briefs ----------
by = cy0 + 2 * ch + 16 + 8
text(M, by, "IN BRIEF — ALSO ON 4 DECEMBER", F(SANS_B, 14), RED)
hline(M, R, by + 20, INK, 1)
briefs = [
    "Ex-adviser John Bolton sentenced to 6 months (classified documents).",
    "U.S. reportedly lost 6,000 jobs in November.",
    "Nobel Peace Prize committee head won't get a second term.",
    "After 134 years, 6 Indigenous remains from Paris 'human zoo' head home.",
    "Satellites: Russia expands 5 bases near Finland, Norway (Reuters).",
    "Poland warns NATO air defence short after missile incursion.",
    "Rubio tells NATO: Russia isn't serious on peace (WSJ).",
    "TikTok removes Senegal boat-crossing content (Reuters).",
    "Salvadoran troops help secure Haiti coast-guard base.",
    "Canada's Carney: climate plan — plus a new oil pipeline (WSJ).",
    "IMO shipping carbon-price talks deadlock to 2029 (Reuters).",
    "Democrats win 260th House seat — biggest majority since 1990 (AP).",
    "Trump super PAC spent $471M in midterms, filings show (NYT).",
    "Bill Gates: major cyberattacks in headlines every week (Axios).",
    "Italy general strike disrupts transport and healthcare.",
]
cols = 3
colw = (R - M - 16) // cols
per = (len(briefs) + cols - 1) // cols
for ci in range(cols):
    x = M + ci * (colw + 8)
    yy = by + 28
    for b in briefs[ci * per:(ci + 1) * per]:
        d.ellipse([x, yy + 4, x + 5, yy + 9], fill=RED)
        yy = para(x + 11, yy, b, F(SANS, 10), colw - 11, 12, max_lines=3)
        yy += 2

# ---------- Date check + footer ----------
fy = H - 64
d.rectangle([M, fy, R, fy + 30], fill=(254, 243, 199), outline=AMBER, width=1)
text(W // 2, fy + 7,
     "DATE CHECK: every story above is dated Friday 4 Dec 2026 — 3 Dec and 5 Dec items left out on purpose.",
     F(SANS_B, 11), (146, 64, 14), anchor="ma")
text(W // 2, fy + 36,
     "Sources: Reuters · AP · BBC · WSJ · NYT · Axios · Just Security · Open Chronicle — checked 5 Dec 2026",
     F(SANS, 10), GREY, anchor="ma")
text(W // 2, fy + 50, "Drawn entirely in code (Python + Pillow). No photos, no network. Entry for make.fun news-image bounty.",
     F(SANS, 10), GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("entry.png written", img.size)
