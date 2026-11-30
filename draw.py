#!/usr/bin/env python3
"""Render news-29 b30 entry.png 1024x1024 (inverted layout: cards on top, hero at bottom).
Deterministic: fixed palette, fixed geometry, no randomness, no network.
Run: python3 draw.py  -> writes entry.png beside this file."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

NAVY = (16, 34, 64)
NAVY2 = (24, 48, 88)
CREAM = (250, 246, 236)
PAPER = (255, 253, 247)
INK = (18, 22, 30)
MUTED = (90, 92, 100)
RED = (196, 30, 30)
RED_DK = (220, 38, 38)
GREEN = (22, 138, 74)
BLUE = (28, 96, 196)
ORANGE = (214, 110, 20)
GOLD = (176, 132, 20)
SKY = (178, 214, 235)
LINE = (200, 192, 176)

BADGE = {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": ORANGE, "CLAIM": RED}


def font(size, bold=False, italic=False):
    cands = []
    if bold and italic:
        cands = ["DejaVuSans-BoldOblique.ttf", "DejaVuSans-Bold.ttf"]
    elif bold:
        cands = ["DejaVuSans-Bold.ttf"]
    elif italic:
        cands = ["DejaVuSans-Oblique.ttf"]
    else:
        cands = ["DejaVuSans.ttf"]
    for name in cands:
        for base in ("/usr/share/fonts/truetype/dejavu",
                     "/usr/share/fonts/TTF", "/usr/share/fonts"):
            p = os.path.join(base, name)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(d, text, fnt, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def txt(d, x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- data
CARDS = [
    dict(n=2, place="Strait of Hormuz", region="Middle East", topic="CONFLICT",
         badge="CLAIM", head="Iran's Guards say 3 tankers hit mines in Hormuz",
         body="Not verified: US says main lanes are clear. Sun 29 Nov.",
         src="Tasnim · Al Jazeera · CENTCOM", call="3 TANKERS, IRAN SAYS", scene="tanker"),
    dict(n=3, place="Kyiv", region="Eastern Europe", topic="DIPLOMACY",
         badge="CONFIRMED", head="Zelensky offers a ceasefire on the current front line",
         body="\u201cA very careful compromise,\u201d he says. About 08:00 UTC report.",
         src="Al Jazeera · Kyiv Post", call="CEASEFIRE OFFER", scene="dove"),
    dict(n=4, place="Inner Mongolia", region="Asia-Pacific", topic="SPACE",
         badge="OFFICIAL", head="Shenzhou-23 lands with Pakistan's first astronaut",
         body="189 days in orbit for two of the three crew. 21:21 UTC landing.",
         src="Xinhua · CMSA · RTHK", call="LANDED 21:21 UTC", scene="rocket"),
    dict(n=5, place="Bern", region="Europe", topic="REFERENDUM",
         badge="OFFICIAL", head="Swiss voters ease limits on arms exports",
         body="54.3% yes in the national referendum. 11:00 UTC polls close.",
         src="swissinfo · AFP", call="54.3% YES", scene="ballot"),
    dict(n=6, place="Jerusalem", region="Middle East", topic="SECURITY",
         badge="OFFICIAL", head="Israel backs pilot deployment of Gaza stabilisation force",
         body="Its task: disarm Hamas. Ben-Gvir votes no. Sun 29 Nov.",
         src="France 24 · CNBC · Arab News", call="PILOT APPROVED", scene="gaza"),
    dict(n=7, place="Kohlu, Pakistan", region="South Asia", topic="ATTACK",
         badge="CONFIRMED", head="Gunmen kill 11 coal miners in Balochistan",
         body="11 dead, taken from two trucks, police say. Sun 29 Nov.",
         src="Reuters · Dawn · Arab News", call="11 MINERS KILLED", scene="miners"),
    dict(n=8, place="West Kordofan, Sudan", region="Africa", topic="CONFLICT",
         badge="REPORTED", head="Drone strikes kill 14 civilians in Sudan",
         body="14 dead: 8 in a car, 6 in a restaurant. Sun 29 Nov.",
         src="AFP · Sudan Tribune", call="14 KILLED", scene="drone"),
    dict(n=9, place="Crete, Greece", region="Europe", topic="MIGRATION",
         badge="OFFICIAL", head="Crete sees 2,027 migrant arrivals in one day",
         body="2,027 in 24 h, most this year, minister says. Sun 29 Nov.",
         src="Kathimerini · AA · Greek Herald", call="2,027 ARRIVALS", scene="boat"),
    dict(n=10, place="Shariatpur, Bangladesh", region="South Asia", topic="UNREST",
         badge="CONFIRMED", head="Lockdown clashes kill 2 in Bangladesh",
         body="2 dead as Awami League lockdown begins. Sun 29 Nov.",
         src="Dhaka Tribune · TBS · ANI", call="2 KILLED", scene="protest"),
    dict(n=11, place="Bologna, Italy", region="Europe", topic="SPORT",
         badge="OFFICIAL", head="Italy beat Spain to win a 4th straight Davis Cup",
         body="Italy 2-1 Spain, their 4th title in a row. About 22:00 UTC title won.",
         src="ITF · Tennis Majors", call="ITALY 2-1 SPAIN", scene="tennis"),
    dict(n=12, place="Quito, Ecuador", region="Latin America", topic="ELECTION",
         badge="CONFIRMED", head="Ecuador votes early for mayors; Quito mayor Mu\u00f1oz leads",
         body="39.9% for Mu\u00f1oz; 79% of tallies counted. 22:00 UTC polls close.",
         src="Primicias · Vistazo · Extra", call="PARTIAL COUNT", scene="vote"),
    dict(n=13, place="Cape Canaveral, USA", region="North America", topic="SPACE",
         badge="OFFICIAL", head="SpaceX launches Cygnus XL cargo ship to the ISS",
         body="About 11,000 lb of cargo; due at ISS 1 Dec. 15:47 UTC launch.",
         src="NASA · SpaceX · Space.com", call="LAUNCHED 15:47 UTC", scene="launch"),
]

BRIEFS = [
    (14, "Kyiv: 101 of 140 Russian drones downed", "Air Force"),
    (15, "Ukraine: Russian strikes kill at least 3", "AP"),
    (16, "Moscow: says it downed 1,017 drones", "MoD — CLAIM"),
    (17, "Russia: drones hit a rubber factory", "Kyiv Independent"),
    (18, "Albania: second day of street clashes", "Euronews"),
    (19, "Moldova: Gagauzia elects a governor", "Moldova 1"),
    (20, "Vatican: Pope Leo XIV opens Advent", "Vatican News"),
    (21, "Football: Arsenal 2-2 Man City", "Premier League"),
    (22, "Rugby: France beat South Africa 40-34", "AP"),
    (23, "MotoGP: Fernandez wins in Valencia", "MotoGP"),
    (24, "Chess: Sindarov leads Gukesh 3-2 in Geneva", "FIDE"),
    (25, "Israel: Netanyahu-Eisenkot talks fail", "Reuters"),
    (26, "Riyadh: says it downed 3 missiles", "Coalition — CLAIM"),
    (27, "Pakistan: to send troops to Saudi Arabia", "AP"),
    (28, "Gulf: US says it hit Iran mine boat", "CENTCOM — CLAIM"),
    (29, "Iran: says US drone hit a fishing boat", "Xinhua — CLAIM"),
    (30, "Jordan: church attack toll rises to 10", "Petra"),
    (31, "OPEC+: puts off 2027 quotas until June", "OPEC"),
    (32, "Formula 1: Antonelli wins Qatar Grand Prix", "F1"),
    (33, "Kazakhstan: council elections, 58.6% turnout", "CEC"),
    (34, "Libya: recalls its ambassador to Ukraine", "AA"),
    (35, "Algeria: FLN leads local election results", "ANIE"),
    (36, "DR Congo: Ebola deaths pass 6,000", "AFP"),
    (37, "Karachi: building collapse toll rises to 16", "Dawn"),
    (38, "India: highway crash kills 13 pilgrims", "Police"),
    (39, "Seoul: Kim-Xi summit not confirmed", "Korea Times"),
    (40, "China: rocket puts 4 satellites in orbit", "Xinhua"),
    (41, "Cricket: NZ lead India by 243 runs", "Cricinfo"),
    (42, "United States: storms delay over 5,000 flights", "AP"),
    (43, "Skiing: Shiffrin's 100th slalom podium", "AP"),
]

PILLS = [("Europe", 11), ("Middle East", 9), ("Eastern Europe", 5),
         ("South Asia", 4), ("Africa", 4), ("North America", 3),
         ("East Asia", 2), ("Asia-Pacific", 1), ("Latin America", 1),
         ("Central Asia", 1), ("Global", 1), ("Oceania", 1)]

KPI = [("186", "seats, Spain right"), ("3", "tankers, Hormuz"),
       ("1,246", "drones claimed"), ("2,027", "arrivals, Crete"),
       ("54.3%", "Swiss yes vote"), ("6,000", "Ebola deaths")]

UTC = [("08:00", "Zelensky ceasefire offer"), ("11:00", "Swiss polls shut"),
       ("15:47", "Cygnus launch"), ("19:00", "Spain polls shut"),
       ("21:21", "Shenzhou lands"), ("22:00", "Italy win Davis Cup")]

PINS = [(1, "Madrid", -3.7, 40.4), (2, "Hormuz", 56.0, 26.5),
        (3, "Kyiv", 30.5, 50.4), (4, "Inner Mongolia", 112.0, 42.0),
        (5, "Bern", 7.4, 46.9), (6, "Jerusalem", 35.2, 31.8),
        (7, "Kohlu", 69.5, 29.9), (8, "W Kordofan", 28.0, 12.0),
        (9, "Crete", 25.0, 35.2), (10, "Shariatpur", 90.4, 23.2),
        (11, "Bologna", 11.3, 44.5), (12, "Quito", -78.5, -0.2),
        (13, "Cape Canaveral", -80.5, 28.4)]


# ---------------------------------------------------------------- scenes
def scene(d, kind, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=SKY)
    d.rectangle([x0, y0 + h - 9, x0 + w, y0 + h], fill=(196, 178, 140))
    cx, cy = x0 + w // 2, y0 + h // 2
    if kind == "tanker":
        d.rectangle([x0, y0 + h - 16, x0 + w, y0 + h - 9], fill=(38, 90, 140))
        d.rectangle([x0 + 14, y0 + 12, x0 + w - 14, y0 + 22], fill=(40, 40, 44))
        d.rectangle([x0 + 30, y0 + 4, x0 + 44, y0 + 12], fill=(40, 40, 44))
        d.ellipse([x0 + w - 60, y0 + 24, x0 + w - 48, y0 + 36], fill=(255, 200, 60))
        d.polygon([(x0 + w - 54, y0 + 24), (x0 + w - 66, y0 + 14),
                   (x0 + w - 42, y0 + 14)], fill=(255, 120, 40))
    elif kind == "dove":
        d.ellipse([x0 + 8, y0 + 4, x0 + 40, y0 + 16], fill=(255, 255, 255))
        d.polygon([(x0 + 14, y0 + 8), (x0 + 44, y0 + 2), (x0 + 44, y0 + 14)],
                  fill=(255, 255, 255))
        d.polygon([(x0 + 34, y0 + 14), (x0 + 62, y0 + 8), (x0 + 62, y0 + 20)],
                  fill=(235, 235, 235))
        d.ellipse([x0 + 30, y0 + 7, x0 + 34, y0 + 11], fill=INK)
        d.line([x0 + 66, y0 + 12, x0 + 84, y0 + 18], fill=(22, 138, 74), width=2)
        d.ellipse([x0 + 84, y0 + 15, x0 + 90, y0 + 21], fill=(22, 138, 74))
    elif kind == "rocket":
        d.polygon([(cx, y0 + 2), (cx - 7, y0 + 18), (cx + 7, y0 + 18)],
                  fill=(220, 40, 40))
        d.rectangle([cx - 7, y0 + 16, cx + 7, y0 + 28], fill=(240, 240, 240))
        d.polygon([(cx - 7, y0 + 24), (cx - 13, y0 + 30), (cx - 7, y0 + 30)],
                  fill=(220, 40, 40))
        d.polygon([(cx + 7, y0 + 24), (cx + 13, y0 + 30), (cx + 7, y0 + 30)],
                  fill=(220, 40, 40))
        d.polygon([(cx - 3, y0 + 30), (cx + 3, y0 + 30), (cx, y0 + h - 10)],
                  fill=(255, 170, 40))
        d.ellipse([x0 + 6, y0 + 5, x0 + 10, y0 + 9], fill=(255, 255, 255))
        d.ellipse([x0 + w - 12, y0 + 8, x0 + w - 8, y0 + 12], fill=(255, 255, 255))
    elif kind == "ballot":
        d.rectangle([x0 + 12, y0 + 12, x0 + w - 12, y0 + h - 8], fill=(235, 225, 200))
        d.rectangle([x0 + w // 2 - 8, y0 + 12, x0 + w // 2 + 8, y0 + 17],
                    fill=(60, 60, 60))
        d.rectangle([x0 + w - 34, y0 + 2, x0 + w - 12, y0 + 12], fill=(255, 255, 255),
                    outline=NAVY)
        d.line([x0 + w - 31, y0 + 7, x0 + w - 25, y0 + 11, x0 + w - 15, y0 + 3],
               fill=GREEN, width=2)
    elif kind == "gaza":
        for i, col in enumerate([(120, 130, 150), (150, 150, 150), (110, 120, 140)]):
            bx = x0 + 10 + i * 26
            d.rectangle([bx, y0 + 12, bx + 20, y0 + h - 9], fill=col)
            d.rectangle([bx + 4, y0 + 16, bx + 8, y0 + 20], fill=(255, 230, 150))
            d.rectangle([bx + 12, y0 + 22, bx + 16, y0 + 26], fill=(255, 230, 150))
    elif kind == "miners":
        d.polygon([(x0 + 6, y0 + h - 9), (x0 + 26, y0 + 6), (x0 + 46, y0 + h - 9)],
                  fill=(90, 80, 70))
        d.rectangle([x0 + w - 52, y0 + 12, x0 + w - 10, y0 + h - 12], fill=(200, 60, 40))
        d.rectangle([x0 + w - 48, y0 + 16, x0 + w - 30, y0 + 22], fill=(255, 255, 255))
        d.ellipse([x0 + w - 46, y0 + h - 16, x0 + w - 40, y0 + h - 10], fill=INK)
        d.ellipse([x0 + w - 22, y0 + h - 16, x0 + w - 16, y0 + h - 10], fill=INK)
    elif kind == "drone":
        d.ellipse([cx - 12, y0 + 8, cx + 12, y0 + 18], fill=(60, 60, 66))
        d.line([cx - 20, y0 + 8, cx - 26, y0 + 4], fill=INK, width=2)
        d.line([cx + 20, y0 + 8, cx + 26, y0 + 4], fill=INK, width=2)
        d.ellipse([cx - 30, y0 + 1, cx - 22, y0 + 7], fill=(150, 150, 150))
        d.ellipse([cx + 22, y0 + 1, cx + 30, y0 + 7], fill=(150, 150, 150))
        d.polygon([(cx - 4, y0 + 18), (cx + 4, y0 + 18), (cx, y0 + h - 12)],
                  fill=(255, 150, 40))
    elif kind == "boat":
        d.rectangle([x0, y0 + h - 16, x0 + w, y0 + h - 9], fill=(38, 90, 140))
        d.polygon([(x0 + 16, y0 + h - 16), (x0 + w - 16, y0 + h - 16),
                   (x0 + w - 26, y0 + h - 26), (x0 + 26, y0 + h - 26)],
                  fill=(150, 90, 50))
        for i in range(5):
            px = x0 + 30 + i * 12
            d.ellipse([px, y0 + h - 32, px + 6, y0 + h - 26], fill=(40, 40, 44))
    elif kind == "protest":
        for i, col in enumerate([(200, 60, 40), (40, 90, 180), (220, 160, 40)]):
            px = x0 + 16 + i * 26
            d.ellipse([px, y0 + 8, px + 10, y0 + 18], fill=col)
            d.rectangle([px + 2, y0 + 18, px + 8, y0 + h - 10], fill=col)
        d.rectangle([x0 + w - 46, y0 + 4, x0 + w - 8, y0 + 14], fill=(255, 255, 255),
                    outline=INK)
        d.text((x0 + w - 43, y0 + 5), "NO", font=font(8, True), fill=RED)
    elif kind == "tennis":
        d.ellipse([cx - 8, y0 + 4, cx + 8, y0 + 20], fill=(190, 230, 60),
                  outline=(255, 255, 255))
        d.arc([cx - 8, y0 + 4, cx + 8, y0 + 20], 200, 340, fill=(255, 255, 255))
        d.line([x0 + 8, y0 + h - 12, x0 + w - 8, y0 + h - 12], fill=(255, 255, 255),
               width=2)
    elif kind == "vote":
        d.rectangle([x0 + 12, y0 + 10, x0 + w - 12, y0 + h - 8], fill=(235, 225, 200))
        d.rectangle([x0 + 18, y0 + 14, x0 + w - 40, y0 + 20], fill=(255, 255, 255),
                    outline=NAVY)
        d.line([x0 + 22, y0 + 17, x0 + 27, y0 + 20, x0 + 34, y0 + 13],
               fill=GREEN, width=2)
    elif kind == "launch":
        d.rectangle([cx - 6, y0 + 2, cx + 6, y0 + 22], fill=(240, 240, 240))
        d.polygon([(cx, y0 - 2), (cx - 6, y0 + 6), (cx + 6, y0 + 6)],
                  fill=(220, 40, 40))
        d.polygon([(cx - 3, y0 + 22), (cx + 3, y0 + 22), (cx, y0 + h - 10)],
                  fill=(255, 170, 40))
        d.rectangle([x0 + 8, y0 + h - 14, x0 + 22, y0 + h - 9], fill=(120, 120, 120))
        d.rectangle([x0 + w - 22, y0 + h - 14, x0 + w - 8, y0 + h - 9],
                    fill=(120, 120, 120))


def draw_map(d, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 232, 240))
    land = (232, 220, 190)
    # rough continents as polygons (lon/lat -> box)
    def P(lon, lat):
        return (x0 + (lon + 170) / 360.0 * w, y0 + (75 - lat) / 130.0 * h)
    conts = [
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 60),
         (-55, 47), (-70, 42), (-80, 32), (-85, 29), (-97, 26), (-105, 20),
         (-95, 16), (-83, 9), (-90, 14), (-105, 20), (-117, 33), (-125, 40),
         (-125, 49), (-140, 60), (-155, 58), (-168, 66)],
        [(-75, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -8), (-40, -20),
         (-48, -28), (-58, -35), (-65, -45), (-70, -52), (-73, -35),
         (-72, -20), (-80, -5), (-80, 5), (-75, 10)],
        [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (18, 56),
         (21, 55), (24, 58), (28, 60), (30, 62), (28, 70), (20, 70), (12, 65),
         (5, 60), (5, 58), (-2, 50), (-5, 43), (-9, 37), (-10, 36)],
        [(30, 36), (36, 36), (43, 41), (48, 41), (50, 46), (48, 52), (40, 55),
         (32, 60), (30, 66), (35, 68), (45, 68), (55, 69), (65, 68), (75, 72),
         (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65),
         (170, 60), (160, 60), (155, 52), (142, 50), (140, 42), (135, 35),
         (127, 35), (122, 30), (120, 23), (110, 20), (105, 10), (100, 8),
         (97, 16), (92, 21), (89, 22), (80, 13), (77, 8), (75, 20), (72, 20),
         (66, 25), (61, 25), (57, 26), (52, 26), (50, 29), (48, 30), (44, 29),
         (40, 31), (36, 36), (30, 36)],
        [(17, 32), (20, 32), (30, 31), (33, 28), (35, 15), (38, 12), (43, 11),
         (48, 11), (51, 12), (44, 13), (40, 15), (39, 21), (35, 28), (32, 31),
         (29, 33), (20, 34), (17, 32)],
        [(114, -22), (120, -20), (130, -12), (135, -12), (142, -11), (146, -19),
         (150, -22), (153, -27), (150, -37), (140, -38), (132, -32), (124, -33),
         (115, -35), (114, -22)],
    ]
    for c in conts:
        d.polygon([P(lo, la) for lo, la in c], fill=land, outline=(190, 175, 140))
    for n, name, lon, lat in PINS:
        px, py = P(lon, lat)
        # stagger the dense Europe / Middle East cluster so pins stay readable
        dy = {1: -9, 3: 9, 5: -9, 6: 9, 8: 9, 9: -9, 11: 9}.get(n, 0)
        if dy:
            d.line([px, py, px, py + dy], fill=(120, 120, 120), width=1)
            py += dy
        r = 5
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255))
        d.text((px, py - 1), str(n), font=font(6.5, True), fill=(255, 255, 255),
               anchor="mm")


def card(d, c, x0, y0, w, h):
    rrect(d, [x0, y0, x0 + w, y0 + h], 3, fill=PAPER, outline=LINE)
    scene(d, c["scene"], x0 + 1, y0 + 1, w - 2, 34)
    # number chip + badge chip on scene
    d.ellipse([x0 + 5, y0 + 5, x0 + 21, y0 + 21], fill=NAVY)
    d.text((x0 + 13, y0 + 12), str(c["n"]), font=font(10, True),
           fill=(255, 255, 255), anchor="mm")
    bc = BADGE[c["badge"]]
    bw = d.textlength(c["badge"], font=font(8, True)) + 10
    d.rectangle([x0 + 24, y0 + 6, x0 + 24 + bw, y0 + 20], fill=bc)
    d.text((x0 + 29, y0 + 13), c["badge"], font=font(8, True),
           fill=(255, 255, 255), anchor="lm")
    cw = d.textlength(c["call"], font=font(8, True)) + 10
    d.rectangle([x0 + w - cw - 4, y0 + 6, x0 + w - 4, y0 + 20], fill=(20, 20, 24))
    d.text((x0 + w - cw + 1, y0 + 13), c["call"], font=font(8, True),
           fill=(255, 255, 255), anchor="lm")
    y = y0 + 38
    txt(d, x0 + 6, y, "%s · %s · %s" % (c["place"].upper(), c["region"].upper(),
                                       c["topic"]), font(7, True), fill=RED)
    y += 10
    for ln in wrap(d, c["head"], font(11, True), w - 12)[:2]:
        txt(d, x0 + 6, y, ln, font(11, True))
        y += 13
    for ln in wrap(d, c["body"], font(9), w - 12)[:2]:
        txt(d, x0 + 6, y, ln, font(9), fill=MUTED)
        y += 11
    txt(d, x0 + 6, y0 + h - 11, c["src"], font(7.5), fill=MUTED)


def render():
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    # utility bar
    d.rectangle([0, 0, W, 24], fill=NAVY)
    txt(d, 10, 5, "THE WORLD IN ONE DAY", font(11, True), fill=(255, 255, 255))
    s = "43 STORIES · 12 REGIONS · 13 DRAWN SCENES · SUN 29 NOV 2026"
    txt(d, W - 10, 5, s, font(11, True), fill=(255, 210, 90), anchor="ra")
    # masthead title + deck (left), map (right)
    txt(d, 12, 30, "Sunday 29 November 2026", font(36, True), fill=NAVY)
    txt(d, 14, 74,
        "Spain swings right, Iran claims 3 tankers hit Hormuz mines, Zelensky offers a ceasefire",
        font(13, False, True), fill=(70, 40, 40))
    # region pills row
    px = 14
    py = 102
    f7 = font(7, True)
    for name, n in PILLS:
        label = "%s %d" % (name, n)
        wpx = d.textlength(label, font=f7) + 8
        rrect(d, [px, py, px + wpx, py + 14], 7, fill=(255, 255, 255), outline=LINE)
        d.text((px + 4, py + 7), label, font=f7, fill=NAVY, anchor="lm")
        px += wpx + 3
    # map box top-right of masthead
    mx0, my0, mw = 740, 28, 274
    rrect(d, [mx0, my0, mx0 + mw, my0 + 96], 3, fill=(255, 255, 255), outline=LINE)
    txt(d, mx0 + 6, my0 + 3, "WHERE IT HAPPENED", font(8, True), fill=NAVY)
    txt(d, mx0 + mw - 6, my0 + 3, "pins = picture numbers", font(7),
        fill=MUTED, anchor="ra")
    draw_map(d, mx0 + 4, my0 + 16, mw - 8, 50)
    leg = ["1 Madrid  2 Hormuz  3 Kyiv  4 Inner Mongolia  5 Bern",
           "6 Jerusalem  7 Kohlu  8 W Kordofan  9 Crete  10 Shariatpur",
           "11 Bologna  12 Quito  13 Cape Canaveral"]
    ly = my0 + 69
    for ln in leg:
        txt(d, mx0 + 6, ly, ln, font(7), fill=MUTED)
        ly += 9
    # UTC strip
    d.rectangle([0, 126, W, 144], fill=(255, 255, 255), outline=LINE)
    txt(d, 10, 130, "SUNDAY IN UTC", font(9, True), fill=NAVY)
    ux = 118
    for t, label in UTC:
        txt(d, ux, 130, t, font(9, True), fill=RED)
        ux += d.textlength(t, font=font(9, True)) + 5
        txt(d, ux, 130, label, font(9), fill=INK)
        ux += d.textlength(label, font=font(9)) + 16
    # cards 2-13 grid 3x4
    gx, gy, cw, ch, gap = 10, 148, 328, 96, 6
    for i, c in enumerate(CARDS):
        row, col = divmod(i, 3)
        card(d, c, gx + col * (cw + gap), gy + row * (ch + gap), cw, ch)
    # KPI strip
    ky = 148 + 4 * 96 + 3 * 6 + 8
    d.rectangle([0, ky, W, ky + 40], fill=NAVY2)
    cellw = W / 6.0
    for i, (num, lab) in enumerate(KPI):
        cx = cellw * i + cellw / 2
        txt(d, cx, ky + 4, num, font(20, True), fill=(255, 210, 90), anchor="ma")
        txt(d, cx, ky + 28, lab, font(8), fill=(220, 225, 235), anchor="ma")
        if i:
            d.line([cellw * i, ky + 6, cellw * i, ky + 36], fill=(90, 110, 150))
    # HERO (bottom third, dark navy band)
    hy = ky + 40 + 8
    hh = 150
    d.rectangle([0, hy, W, hy + hh], fill=NAVY)
    # seat semicircle dots (each dot = 5 seats)
    seats = [("PP", 132, (60, 130, 220)), ("UPN", 2, (140, 180, 240)),
             ("Vox", 52, (40, 170, 90)), ("PSOE", 116, (220, 60, 60)),
             ("Others", 48, (160, 160, 160))]
    dots = []
    for name, n, col in seats:
        dots += [col] * (n // 5)
    import math
    scx, scy, R = 120, hy + hh - 16, 88
    for i, col in enumerate(dots):
        frac = (i + 0.5) / len(dots)
        ang = math.pi * (1 - frac)
        rr = R - (i % 3) * 13
        px = scx + rr * math.cos(ang)
        py = scy - rr * math.sin(ang) * 0.62
        d.ellipse([px - 3.4, py - 3.4, px + 3.4, py + 3.4], fill=col)
    txt(d, scx, scy - 34, "186", font(24, True), fill=(255, 255, 255),
        anchor="ma")
    txt(d, scx, hy + 8, "SEATS IN CONGRESS", font(8, True),
        fill=(255, 210, 90), anchor="ma")
    # hero text right
    hx = 250
    txt(d, hx, hy + 8, "MADRID · EUROPE · ELECTION  —  OFFICIAL",
        font(10, True), fill=(255, 210, 90))
    txt(d, W - 10, hy + 8, "Interior Ministry · RTÉ · CNN · France 24",
        font(8), fill=(180, 190, 205), anchor="ra")
    txt(d, hx, hy + 26, "Spain's right wins 186 of 350 seats;", font(23, True),
        fill=(255, 255, 255))
    txt(d, hx, hy + 52, "Sánchez concedes", font(23, True), fill=(255, 255, 255))
    # seat bars
    bx = hx
    by = hy + 76
    total = 350
    bw_total = 560
    x = bx
    for name, n, col in seats:
        wseg = bw_total * n / total
        d.rectangle([x, by, x + wseg, by + 16], fill=col)
        x += wseg
    d.rectangle([bx, by, bx + bw_total, by + 16], outline=(255, 255, 255))
    labels = "PP 132  +  UPN 2  ·  Vox 52  ·  Others 48  ·  PSOE 116"
    txt(d, hx, by + 18, labels, font(10, True), fill=(255, 255, 255))
    txt(d, hx, by + 31, "PP + ally UPN + Vox = 186 of 350 seats; a majority is 176.",
        font(10), fill=(225, 230, 240))
    txt(d, hx, by + 44, "WHY IT MATTERS: Ends Sánchez's 8 years in power. Congress meets 23 Dec.",
        font(10), fill=(225, 230, 240))
    txt(d, hx, by + 57, "Reports: turnout over 79%, highest since 1982 · 19:00 UTC polls close.",
        font(10), fill=(225, 230, 240))
    # ALSO list
    ay = hy + hh + 8
    txt(d, 12, ay, "ALSO ON SUNDAY 29 NOVEMBER", font(11, True), fill=RED)
    txt(d, 250, ay, "30 more stories, each with its source", font(10),
        fill=MUTED)
    d.line([10, ay + 16, W - 10, ay + 16], fill=LINE)
    ry = ay + 22
    f9 = font(9)
    for col in range(2):
        for r in range(15):
            n, head, src = BRIEFS[col * 15 + r]
            y = ry + r * 11.5
            txt(d, 12 + col * 512, y, "%d" % n, font(9, True), fill=RED)
            txt(d, 36 + col * 512, y, head, f9)
            txt(d, 506 + col * 512, y, "(%s)" % src, font(8.5), fill=MUTED,
                anchor="ra")
    # bottom band: HOW SURE left (two rows), DATE CHECK right
    byy = 964
    d.rectangle([0, byy, W, H], fill=(255, 255, 255), outline=LINE)
    txt(d, 12, byy + 6, "HOW SURE", font(9, True), fill=NAVY)
    lx = 84
    for name, desc in [("OFFICIAL", "an authority's word"),
                       ("CONFIRMED", "2+ outlets")]:
        wlab = d.textlength(name, font=font(8, True)) + 8
        d.rectangle([lx, byy + 6, lx + wlab, byy + 18], fill=BADGE[name])
        d.text((lx + 4, byy + 12), name, font=font(8, True),
               fill=(255, 255, 255), anchor="lm")
        lx += wlab + 4
        d.text((lx, byy + 12), desc, font=font(8), fill=MUTED, anchor="lm")
        lx += d.textlength(desc, font=font(8)) + 14
    lx = 84
    for name, desc in [("REPORTED", "witnesses or one outlet"),
                       ("CLAIM", "one side, unverified")]:
        wlab = d.textlength(name, font=font(8, True)) + 8
        d.rectangle([lx, byy + 22, lx + wlab, byy + 34], fill=BADGE[name])
        d.text((lx + 4, byy + 28), name, font=font(8, True),
               fill=(255, 255, 255), anchor="lm")
        lx += wlab + 4
        d.text((lx, byy + 28), desc, font=font(8), fill=MUTED, anchor="lm")
        lx += d.textlength(desc, font=font(8)) + 14
    txt(d, 12, byy + 42,
        "Times are UTC. \u2018Sun 29 Nov\u2019 = hour not reported · all scenes are drawn.",
        font(8.5), fill=MUTED)
    # DATE CHECK red box bottom-right
    dx0 = 640
    rrect(d, [dx0, byy + 4, W - 10, byy + 52], 3, outline=RED_DK, width=2)
    txt(d, dx0 + 8, byy + 7, "DATE CHECK", font(9, True), fill=RED)
    txt(d, dx0 + 8, byy + 20,
        "Not Sunday's news — Sat 28: Taiwan votes · Kunar blast · LA quake.",
        font(8.5))
    txt(d, dx0 + 8, byy + 31,
        "Myanmar strikes · Libertadores final · Falklands ruling.",
        font(8.5))
    txt(d, dx0 + 8, byy + 42,
        "Not yet happened — Mon 30: Duterte ICC trial opens.",
        font(8.5))
    im.save(os.path.join(HERE, "entry.png"), optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    render()
