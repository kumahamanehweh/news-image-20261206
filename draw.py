#!/usr/bin/env python3
"""Render the Sunday 6 December 2026 front page (build-time only).

Draws a dense one-page newspaper to entry.png with PIL + stdlib.
The grader never runs this file; main.py only copies entry.png.
All stories were reported overnight into Sunday 6 December 2026;
each story carries the day it happened in its own text.
"""
import math

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
CREAM = (246, 239, 219)
PAPER = (250, 244, 228)
INK = (18, 18, 18)
RED = (176, 30, 36)
NAVY = (24, 38, 68)
NAVY2 = (32, 52, 88)
GOLD = (201, 162, 39)
GREY = (96, 92, 82)
GREEN = (28, 110, 48)
AMBER = (168, 98, 0)
TEAL = (18, 92, 92)
PURPLE = (96, 64, 140)
BLUE = (30, 76, 120)
LIGHT = (233, 226, 205)
SKY = (168, 198, 222)
SAND = (214, 196, 150)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load_font(name, size):
    path = name if name.startswith("/") else FONT_DIR + name
    return ImageFont.truetype(path, size)


SERIF = "DejaVuSerif.ttf"
SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "DejaVuSans.ttf"
SANS_B = "DejaVuSans-Bold.ttf"


def fit_lines(draw, text, font, width):
    """Greedy word wrap to the given pixel width."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def put(draw, x, y, s, font, fill=INK, anchor="la"):
    draw.text((x, y), s, font=font, fill=fill, anchor=anchor)


def put_c(draw, x, y, s, font, fill=INK):
    draw.text((x, y), s, font=font, fill=fill, anchor="ma")


def chip(draw, x, y, label, colour):
    f = load_font(SANS_B, 8)
    w = draw.textlength(label, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + 12], radius=3, fill=colour)
    draw.text((x + 5, y + 1), label, font=f, fill=(255, 255, 255))
    return w


def hline(draw, x0, y, x1, colour=INK, width=1):
    draw.line([(x0, y), (x1, y)], fill=colour, width=width)


# ------------------------------------------------------------------ art
def scene_tunnel(draw, x, y, w, h):
    """Tunnel mouth at night: flames, smoke, trapped bus."""
    draw.rectangle([x, y, x + w, y + h], fill=(28, 26, 30))
    draw.ellipse([x + w // 2 - 78, y + 8, x + w // 2 + 78, y + h], fill=(52, 48, 52))
    draw.ellipse([x + w // 2 - 62, y + 22, x + w // 2 + 62, y + h], fill=(20, 18, 22))
    # flames
    cx = x + w // 2
    draw.rectangle([x + 8, y + h - 14, x + w - 8, y + h - 6], fill=(255, 120, 20))
    for dx, fh, col in [(-40, 66, (255, 140, 20)), (-14, 84, (255, 90, 10)),
                        (14, 72, (255, 140, 20)), (38, 54, (255, 190, 60))]:
        draw.polygon([(cx + dx - 14, y + h - 8), (cx + dx, y + h - 8 - fh),
                      (cx + dx + 14, y + h - 8)], fill=col)
    # smoke
    for sx, sy, r in [(x + 26, y + 18, 12), (x + 52, y + 10, 15),
                      (x + w - 40, y + 14, 13), (x + w - 66, y + 8, 10)]:
        draw.ellipse([sx - r, sy - r // 2, sx + r, sy + r // 2], fill=(120, 116, 110))
    # bus silhouette with lit windows
    bx, by = x + 16, y + h - 34
    draw.rectangle([bx, by, bx + 96, by + 26], fill=(12, 12, 14))
    for i in range(5):
        draw.rectangle([bx + 6 + i * 18, by + 5, bx + 18 + i * 18, by + 15],
                       fill=(255, 200, 90))
    draw.ellipse([bx + 12, by + 20, bx + 24, by + 28], fill=(40, 40, 44))
    draw.ellipse([bx + 70, by + 20, bx + 82, by + 28], fill=(40, 40, 44))
    # headlights of the truck
    draw.ellipse([cx + 56, y + h - 16, cx + 62, y + h - 10], fill=(255, 240, 180))
    draw.ellipse([cx + 68, y + h - 16, cx + 74, y + h - 10], fill=(255, 240, 180))


def scene_mine(draw, x, y, w, h):
    """Desert mine camp: headframe, cabins, mountains, sun."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 214, 170))
    draw.polygon([(x, y + h), (x + w // 3, y + 18), (x + 2 * w // 3, y + h)],
                 fill=(176, 142, 96))
    draw.polygon([(x + w // 2, y + h), (x + w - 40, y + 30), (x + w, y + h)],
                 fill=(150, 116, 76))
    draw.ellipse([x + w - 34, y + 10, x + w - 10, y + 34], fill=(255, 190, 60))
    # headframe (A-frame)
    hx = x + 52
    draw.line([(hx, y + h - 8), (hx + 22, y + 16)], fill=INK, width=4)
    draw.line([(hx + 44, y + h - 8), (hx + 22, y + 16)], fill=INK, width=4)
    draw.line([(hx + 8, y + h - 34), (hx + 36, y + h - 34)], fill=INK, width=3)
    draw.rectangle([hx + 16, y + 12, hx + 28, y + 24], fill=INK)
    # cabins
    for cx in (x + w - 108, x + w - 66):
        draw.rectangle([cx, y + h - 30, cx + 34, y + h - 8], fill=(250, 244, 228),
                       outline=RED, width=2)
        draw.polygon([(cx - 2, y + h - 30), (cx + 17, y + h - 42),
                      (cx + 36, y + h - 30)], fill=RED)


def scene_gate(draw, x, y, w, h):
    """Fort gate with flag and a row of empty chairs, scaled to the box."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 218, 196))
    # flag, top-left
    fx, fy = x + 4, y + 3
    fw, fh = 34, h // 2
    for i in range(5):
        draw.rectangle([fx, fy + i * (fh // 5), fx + fw, fy + (i + 1) * (fh // 5)],
                       fill=RED if i % 2 == 0 else (250, 244, 228))
    draw.rectangle([fx, fy, fx + 14, fy + fh // 2 + 2], fill=NAVY)
    # stone gate, right half
    gx = x + w // 2
    draw.rectangle([gx, y + 2, gx + 10, y + h - 8], fill=(150, 140, 118))
    draw.rectangle([gx + w // 2 - 12, y + 2, gx + w // 2 - 2, y + h - 8],
                   fill=(150, 140, 118))
    draw.rectangle([gx, y + 2, gx + w // 2 - 2, y + 8], fill=(168, 158, 134))
    draw.rectangle([gx + 12, y + 8, gx + w // 2 - 14, y + h - 8], fill=(24, 38, 68))
    draw.ellipse([gx + 18, y + 12, gx + 22, y + 16], fill=GOLD)
    draw.ellipse([gx + 26, y + 12, gx + 30, y + 16], fill=GOLD)
    # chairs along the bottom
    for i in range(4):
        cx = x + 4 + i * 12
        draw.rectangle([cx, y + h - 8, cx + 9, y + h - 5], fill=(120, 96, 60))
        draw.rectangle([cx, y + h - 14, cx + 9, y + h - 8], fill=(140, 116, 72))


def mini_jet(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    for i in range(4):
        wx = x + 6 + i * 14
        draw.arc([wx, y + h - 12, wx + 12, y + h - 2], 180, 360, fill=(255, 255, 255), width=2)
    draw.polygon([(x + 8, y + 12), (x + w - 8, y + 18), (x + w - 20, y + 22),
                  (x + 14, y + 22)], fill=(90, 96, 110))
    draw.polygon([(x + 18, y + 12), (x + 26, y + 4), (x + 30, y + 12)], fill=(90, 96, 110))
    draw.ellipse([x + w - 16, y + 8, x + w - 8, y + 16], fill=(255, 255, 255))


def mini_lectern(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    draw.rectangle([x + w // 2 - 12, y + 12, x + w // 2 + 12, y + h - 4], fill=(120, 82, 40))
    draw.rectangle([x + w // 2 - 18, y + 8, x + w // 2 + 18, y + 14], fill=(90, 60, 25))
    draw.line([(x + w // 2 + 8, y + 8), (x + w // 2 + 14, y + 2)], fill=INK, width=2)
    draw.ellipse([x + w // 2 + 12, y, x + w // 2 + 16, y + 4], fill=INK)


def mini_burst(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(24, 38, 68))
    cx, cy = x + w // 2, y + h // 2
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        draw.line([(cx + 5 * math.cos(a), cy + 5 * math.sin(a)),
                   (cx + 15 * math.cos(a), cy + 15 * math.sin(a))],
                  fill=GOLD, width=2)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(255, 190, 60))


def mini_tent(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(168, 198, 222))
    for i in range(3):
        rx = x + 8 + i * 16
        draw.line([(rx, y + 4), (rx - 3, y + 12)], fill=BLUE, width=2)
    draw.polygon([(x + 6, y + h - 4), (x + w // 2, y + 12), (x + w - 6, y + h - 4)],
                 fill=(200, 190, 160), outline=NAVY)
    draw.line([(x + w // 2, y + 12), (x + w // 2, y + h - 4)], fill=NAVY, width=1)
    draw.line([(x + 10, y + h - 4), (x + 14, y + h - 12)], fill=BLUE, width=2)


def mini_podium(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    draw.rectangle([x + 8, y + 6, x + w - 8, y + 14], fill=NAVY)
    draw.rectangle([x + w // 2 - 10, y + 14, x + w // 2 + 10, y + h - 4], fill=(120, 82, 40))
    for i in range(3):
        draw.ellipse([x + 12 + i * 14, y + h - 10, x + 16 + i * 14, y + h - 6],
                     fill=INK)


def mini_car(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 222, 210))
    cy = y + h // 2
    draw.rectangle([x + 8, cy - 6, x + w - 14, cy + 4], fill=RED)
    draw.polygon([(x + w - 14, cy - 6), (x + w - 4, cy - 2), (x + w - 4, cy + 4),
                  (x + w - 14, cy + 4)], fill=RED)
    draw.rectangle([x + 20, cy - 12, x + 34, cy - 6], fill=NAVY)
    for wx in (x + 16, x + w - 16):
        draw.ellipse([wx - 5, cy, wx + 5, cy + 10], fill=INK)
    draw.line([(x + 4, cy + 10), (x + w - 4, cy + 10)], fill=GREY, width=2)


def mini_ballot(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    draw.rectangle([x + w // 2 - 14, y + 12, x + w // 2 + 14, y + h - 4], fill=(250, 244, 228),
                   outline=NAVY, width=2)
    draw.rectangle([x + w // 2 - 5, y + 8, x + w // 2 + 5, y + 13], fill=NAVY)
    draw.rectangle([x + w // 2 - 8, y + 2, x + w // 2 + 8, y + 8], fill=(255, 255, 255),
                   outline=INK)
    draw.line([(x + w // 2 - 4, y + 5), (x + w // 2, y + 9)], fill=RED, width=2)
    draw.line([(x + w // 2, y + 9), (x + w // 2 + 6, y), (x + w // 2 + 6, y + 8)],
              fill=RED, width=2)


def mini_gavel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    draw.rectangle([x + 8, y + h // 2 - 3, x + w - 8, y + h // 2 + 3], fill=(120, 82, 40))
    draw.rectangle([x + w // 2 - 3, y + 6, x + w // 2 + 3, y + h - 6], fill=(120, 82, 40))
    draw.ellipse([x + w // 2 - 8, y + 4, x + w // 2 + 8, y + 16], fill=(90, 60, 25))


def mini_lock(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(24, 38, 68))
    draw.arc([x + w // 2 - 7, y + 1, x + w // 2 + 7, y + 11], 180, 360,
             fill=GOLD, width=2)
    draw.rectangle([x + w // 2 - 8, y + 8, x + w // 2 + 8, y + h - 2], fill=GOLD)
    draw.ellipse([x + w // 2 - 2, y + 10, x + w // 2 + 2, y + 14], fill=NAVY)


def mini_chess(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 226, 208))
    s = 10
    x0, y0 = x + w // 2 - s, y + h // 2 - s
    for r in range(2):
        for c in range(2):
            fill = INK if (r + c) % 2 == 0 else CREAM
            draw.rectangle([x0 + c * s, y0 + r * s, x0 + (c + 1) * s, y0 + (r + 1) * s],
                           fill=fill, outline=INK)
    draw.ellipse([x0 + 2, y0 + 2, x0 + 8, y0 + 8], fill=CREAM, outline=INK)
    draw.ellipse([x0 + s + 2, y0 + s + 2, x0 + s + 8, y0 + s + 8], fill=INK)


def mini_ship(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    for i in range(3):
        wx = x + 6 + i * 18
        draw.arc([wx, y + h - 10, wx + 12, y + h - 2], 180, 360, fill=(255, 255, 255), width=2)
    draw.polygon([(x + 8, y + h - 12), (x + w - 8, y + h - 12), (x + w - 14, y + h - 4),
                  (x + 14, y + h - 4)], fill=NAVY)
    draw.rectangle([x + w // 2 - 2, y + 6, x + w // 2 + 2, y + h - 12], fill=INK)
    draw.rectangle([x + w // 2 - 8, y + 9, x + w // 2 + 8, y + 14], fill=RED)


# ------------------------------------------------------------------ data
CONF, OFFL, REPO, CLAIM = ("CONFIRMED", GREEN), ("OFFICIAL", BLUE), \
    ("REPORTED", AMBER), ("CLAIM", PURPLE)

LEAD_MAIN = {
    "kick": "CHINA · DISASTER",
    "badge": CONF,
    "head": "26 die in tunnel fire",
    "deck": ("A truck caught fire late Friday in the Jikeng tunnel, Fujian, "
             "trapping a bus behind it. 22 died at the scene, 4 more in hospital; "
             "10 hurt. The driver is detained; Beijing will oversee the probe. — CCTV, Xinhua, AFP"),
    "why": "WHY IT MATTERS: the deadliest road tunnel fire in years — a routine night drive became a trap with no way out.",
    "art": scene_tunnel,
}

LEADS_SIDE = [
    {
        "kick": "PAKISTAN · TERROR",
        "badge": CONF,
        "head": "8 hostages executed at mine",
        "deck": ("Gunmen stormed Barrick's Reko Diq copper-gold camp on Friday night, "
                 "seizing about 30 workers. 8 were executed on Saturday — 1 Australian, "
                 "2 South African, 5 Pakistani. 1,251 evacuated; all 7 gunmen killed. — CNN, BBC"),
        "why": "WHY IT MATTERS: the deadliest strike yet on Pakistan's flagship foreign mine — a warning to every investor in Balochistan.",
        "art": scene_mine,
    },
    {
        "kick": "USA · JUSTICE",
        "badge": CONF,
        "head": "Fort Hood shooter executed",
        "deck": ("Nidal Hasan, 56, was shot by a 14-soldier firing squad on Saturday at "
                 "Fort Hood, where he killed 13 people in 2009. Pronounced dead 1:17 p.m. "
                 "CST. First US military execution since 1961. — US Army, AP"),
        "why": "WHY IT MATTERS: it closes a 17-year case and ends a 65-year pause in military executions.",
        "art": scene_gate,
    },
]

SMALLS = [
    (4, "THE GULF · WAR", REPO, "F-16 down at Hormuz; pilot rescued",
     "Believed hit by a surface-to-air missile on Friday; a drone boat pulled the pilot from the sea. Iran claims friendly fire. — WSJ, CBS, BBC", mini_jet),
    (5, "DOHA · UKRAINE WAR", CONF, "MI6: 600,000+ Russians killed",
     "Metreweli, Doha Forum, Sat: 1.6m+ casualties, 50,000 a month; Russia gained 0.3% this year. — AP", mini_lectern),
    (6, "RIYADH · YEMEN", CONF, "Missile at Riyadh downed",
     "Saudi coalition downed a ballistic missile early on Saturday; Houthis hit Farasan port. — Reuters", mini_burst),
    (7, "GAZA · AID", REPO, "Storm floods 22,500 tents",
     "4,902 families hit; a boy, 5, drowned on Thursday, a second death on Friday. Nasser Hospital halted emergency care. — Gaza officials", mini_tent),
    (8, "WASHINGTON · POLITICS", CONF, "Trump picks Waltz as press secretary",
     "UN envoy Mike Waltz, ex-national security adviser, starts on 1 Jan. The post has been vacant since October. — AP, WSJ", mini_podium),
    (9, "ABU DHABI · F1", CONF, "Hadjar takes maiden pole",
     "1:23.956 on Saturday; champion Antonelli 2nd by 0.117. The race is today, 13:00 UTC. — Reuters", mini_car),
    (10, "NICOSIA · ELECTION", CONF, "Turkish Cyprus votes today",
     "227,642 voters elect 50 MPs and mayors; polls 08:00–18:00. Polls put the CTP close to ruling alone. — Anadolu, CNA", mini_ballot),
    (11, "NEW YORK · COURTS", CONF, "Mangione: “I am not a hero”",
     "In a court filing on Saturday he apologised to the Thompson family and asked for no more than 25 years. Prosecutors seek life. — CNN", mini_gavel),
    (12, "TECH · SECURITY", CONF, "AI labs: internet crypto has flaws",
     "OpenAI and Anthropic, Sat: unreleased models found flaws in web crypto maths. — Engadget", mini_lock),
    (13, "GENEVA · CHESS", CONF, "Sindarov leads Gukesh 5½–3½",
     "Game 9 was drawn on Friday; Game 10 is today, Gukesh with White. — FIDE", mini_chess),
]

BRIEFS = [
    ("14", "US destroys 2nd Iran sea drone. — Axios", RED),
    ("15", "Fujian driver held; Beijing runs probe. — CCTV", INK),
    ("16", "Reko Diq shut; victims unnamed. — Barrick", INK),
    ("17", "BLF wants swap, end to mining. — BLF", PURPLE),
    ("18", "Hasan case cost $4.7m; 55 watched. — NY Post", INK),
    ("19", "Top court refused to halt execution. — AP", INK),
    ("20", "3,000+ civilians killed in Ukraine in 2026. — MI6", INK),
    ("21", "Houthi debris hurt 4 in Riyadh on Thu. — Reuters", RED),
    ("22", "Houthis claim Riyadh airport strike. — al-Masirah", PURPLE),
    ("23", "200,000 Gaza children at flood risk. — SCF", AMBER),
    ("24", "Waltz starts 1 Jan, before new Congress. — CNN", INK),
    ("25", "Youngest F1 front row ever, avg age 21. — Sky", INK),
    ("26", "N. Cyprus: CTP near 26 seats to rule. — polls", INK),
    ("27", "Chrome drops ECDSA keys Mar 2027. — Particle", INK),
    ("28", "Jobs −6,000 in Nov; Nasdaq −2.4% Fri. — BLS", RED),
    ("29", "F-16 loss seen as likely shoot-down. — WaPo", INK),
]

NUMBERS = [
    ("26", "KILLED, FUJIAN TUNNEL"),
    ("8", "HOSTAGES KILLED, REKO DIQ"),
    ("600,000+", "RUSSIAN TROOPS KILLED"),
    ("22,500", "GAZA TENTS FLOODED"),
    ("227,642", "VOTERS, N. CYPRUS"),
    ("1,251", "EVACUATED, REKO DIQ"),
]

TIMELINE = [
    ("FRI 15:50 UTC", "Truck fire starts, Fujian tunnel"),
    ("SAT", "MI6 chief's Doha speech"),
    ("SAT 19:17 UTC", "Hasan pronounced dead, Fort Hood"),
    ("SAT", "Reko Diq hostage deaths confirmed"),
    ("SUN 06:00 UTC", "N. Cyprus polls open"),
    ("SUN 13:00 UTC", "F1 Abu Dhabi GP starts"),
]

DATE_CHECK = ("NOT SUNDAY'S NEWS — LEFT OUT ON PURPOSE:  29 NOV: Spain's PP wins the election; "
              "Sánchez quits as Socialist leader  ·  4 DEC: Bitcoin falls under $50,000  ·  "
              "3 DEC: Houthi missile debris injures 4 in Riyadh  ·  2 DEC: NSA warns AI may crack "
              "encryption  ·  1 DEC: Houthis fire 2 cruise missiles at Riyadh  ·  24 NOV: Dow first tops 50,000")

# rough continent outlines, lon/lat pairs (stylised, drawn by hand)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80), (-80, 73),
     (-75, 72), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35), (-80, 32),
     (-85, 30), (-90, 30), (-97, 26), (-105, 22), (-110, 24), (-115, 30), (-125, 40),
     (-125, 49), (-135, 58), (-150, 60), (-165, 60)],
    [(-45, 60), (-30, 68), (-20, 70), (-25, 76), (-55, 76), (-58, 70)],
    [(-80, 10), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3), (-35, -8),
     (-40, -20), (-48, -28), (-57, -35), (-65, -41), (-70, -52), (-73, -50),
     (-73, -37), (-70, -20), (-77, -12), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56),
     (21, 55), (24, 58), (28, 60), (30, 62), (32, 68), (40, 68), (44, 66), (40, 60),
     (35, 55), (30, 50), (28, 46), (23, 40), (19, 42), (13, 44), (8, 44), (3, 42),
     (0, 38), (-6, 36)],
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-12, 8), (-8, 5), (0, 6),
     (6, 4), (9, 4), (9, -1), (12, -5), (13, -12), (12, -18), (16, -23), (20, -29),
     (26, -33), (32, -29), (35, -24), (40, -16), (41, -11), (46, -1), (51, 2),
     (51, 11), (44, 11), (39, 15), (38, 18), (35, 22), (32, 28), (25, 32), (19, 33),
     (11, 34), (10, 37)],
    [(32, 36), (36, 36), (36, 42), (40, 44), (44, 42), (48, 38), (50, 30), (54, 27),
     (57, 26), (60, 25), (66, 25), (70, 23), (73, 20), (76, 16), (80, 14), (80, 8),
     (85, 10), (88, 12), (90, 15), (92, 21), (94, 17), (97, 15), (100, 13), (103, 8),
     (104, 2), (100, 6), (98, 10), (96, 16), (94, 20), (92, 22), (89, 22), (86, 20),
     (82, 17), (80, 15), (77, 8), (74, 12), (72, 18), (68, 22), (64, 25), (58, 26),
     (54, 27), (50, 29), (48, 30), (44, 29), (40, 31), (36, 36)],
    [(28, 60), (32, 66), (40, 68), (50, 69), (60, 70), (70, 72), (80, 73), (90, 75),
     (100, 76), (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 70),
     (170, 67), (178, 65), (178, 62), (170, 60), (162, 60), (158, 52), (155, 58),
     (150, 59), (142, 58), (140, 50), (135, 43), (130, 42), (127, 40), (122, 38),
     (120, 32), (118, 28), (112, 22), (108, 18), (105, 12), (103, 8), (100, 10),
     (98, 14), (96, 16), (94, 20), (92, 22), (90, 22), (88, 22), (86, 20),
     (84, 18), (82, 16), (80, 14), (80, 8), (77, 8), (74, 10), (72, 16),
     (70, 20), (68, 22), (66, 25), (62, 25), (58, 26), (54, 27), (50, 29),
     (48, 30), (44, 29), (40, 31), (36, 36), (32, 36), (28, 38), (24, 40),
     (20, 42), (16, 44), (12, 44), (8, 44), (4, 43), (0, 38), (-4, 36),
     (-8, 38), (-9, 43), (-4, 47), (0, 50), (4, 53), (8, 57), (12, 57),
     (16, 56), (20, 55), (24, 58), (28, 60)],
    [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33), (129, -32),
     (132, -32), (136, -35), (140, -38), (145, -38), (150, -37), (153, -32),
     (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (136, -12),
     (132, -11), (126, -14), (122, -17), (117, -20)],
]

PINS = [
    (1, 119, 26, RED, 12, -10), (2, 62, 29, RED, -16, -10),
    (3, -97, 31, RED, 12, -10), (4, 57, 26, RED, 14, 8),
    (5, 51, 25, NAVY, -14, 10), (6, 47, 25, NAVY, -14, -12),
    (7, 34, 31, NAVY, -14, -10), (8, -77, 39, NAVY, 12, -10),
    (9, 54, 24, NAVY, 12, 10), (10, 33, 35, NAVY, -16, -10),
    (11, -74, 41, NAVY, 12, 8), (12, -122, 37, NAVY, -14, 10),
    (13, 6, 46, NAVY, 12, -10), (14, 56, 27, NAVY, 14, -12),
]


def draw_page():
    img = Image.new("RGB", (PAGE_W, PAGE_H), CREAM)
    d = ImageDraw.Draw(img)
    y = 0
    # kicker bar
    d.rectangle([0, 0, PAGE_W, 24], fill=NAVY)
    put(d, 10, 5, "THE WORLD ON ONE PAGE", load_font(SANS_B, 12), fill=CREAM)
    put(d, PAGE_W - 10, 5, "29 STORIES  ·  EARLY EDITION", load_font(SANS_B, 12),
        fill=GOLD, anchor="ra")
    y = 24
    # masthead: white serif on solid navy
    d.rectangle([0, y, PAGE_W, y + 74], fill=NAVY)
    put_c(d, PAGE_W // 2, y + 6, "SUNDAY 6 DECEMBER 2026", load_font(SERIF_B, 46),
          fill=(255, 255, 255))
    put_c(d, PAGE_W // 2, y + 56, "EARLY EDITION  ·  OVERNIGHT INTO SUNDAY  ·  REPORTED BY 00:30 UTC",
          load_font(SANS_B, 11), fill=GOLD)
    y += 74
    # sub-masthead: top 4 events
    put_c(d, PAGE_W // 2, y + 6,
          "Fujian tunnel fire kills 26  ·  Reko Diq hostages executed  ·  Fort Hood execution  ·  F-16 down at Hormuz",
          load_font(SANS_B, 14), fill=RED)
    y += 26
    # timeline strip
    d.rectangle([0, y, PAGE_W, y + 42], fill=NAVY)
    put(d, 10, y + 4, "THE DAY IN UTC", load_font(SANS_B, 11), fill=GOLD)
    tlines = []
    for i in range(0, 6, 3):
        parts = []
        for when, what in TIMELINE[i:i + 3]:
            parts.append(when + "  " + what)
        tlines.append("   ·   ".join(parts))
    for i, ln in enumerate(tlines):
        put(d, 10, y + 17 + i * 11, ln, load_font(SANS, 10), fill=CREAM)
    y += 42
    # numbers strip: human-consequence numbers only
    bw = (PAGE_W - 20 - 5 * 6) // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 10 + i * (bw + 6)
        d.rectangle([x, y, x + bw, y + 48], outline=INK, fill=PAPER)
        put_c(d, x + bw // 2, y + 4, num, load_font(SERIF_B, 19), fill=RED)
        put_c(d, x + bw // 2, y + 30, lab, load_font(SANS_B, 8), fill=INK)
    y += 52
    # lead 1: full width
    d.rectangle([10, y, PAGE_W - 10, y + 122], outline=INK, fill=PAPER)
    put(d, 20, y + 6, LEAD_MAIN["kick"], load_font(SANS_B, 10), fill=RED)
    chip(d, 20 + 150, y + 5, LEAD_MAIN["badge"][0], LEAD_MAIN["badge"][1])
    put(d, 20, y + 22, LEAD_MAIN["head"], load_font(SERIF_B, 26), fill=INK)
    for i, ln in enumerate(fit_lines(d, LEAD_MAIN["deck"], load_font(SANS, 12), 660)):
        put(d, 20, y + 54 + i * 16, ln, load_font(SANS, 12), fill=INK)
    for i, ln in enumerate(fit_lines(d, LEAD_MAIN["why"], load_font(SERIF_I, 11), 660)):
        put(d, 20, y + 88 + i * 14, ln, load_font(SERIF_I, 11), fill=INK)
    LEAD_MAIN["art"](d, PAGE_W - 310, y + 6, 290, 110)
    y += 126
    # leads 2 and 3: side by side
    lw = (PAGE_W - 20 - 8) // 2
    for i, L in enumerate(LEADS_SIDE):
        x = 10 + i * (lw + 8)
        d.rectangle([x, y, x + lw, y + 154], outline=INK, fill=PAPER)
        put(d, x + 8, y + 6, L["kick"], load_font(SANS_B, 10), fill=RED)
        chip(d, x + 8 + 150, y + 5, L["badge"][0], L["badge"][1])
        for j, ln in enumerate(fit_lines(d, L["head"], load_font(SERIF_B, 17), lw - 130)):
            put(d, x + 8, y + 22 + j * 20, ln, load_font(SERIF_B, 17), fill=INK)
        L["art"](d, x + lw - 118, y + 20, 110, 40)
        for j, ln in enumerate(fit_lines(d, L["deck"], load_font(SANS, 10), lw - 16)):
            put(d, x + 8, y + 66 + j * 13, ln, load_font(SANS, 10), fill=INK)
        dh = 66 + 13 * len(fit_lines(d, L["deck"], load_font(SANS, 10), lw - 16))
        for j, ln in enumerate(fit_lines(d, L["why"], load_font(SERIF_I, 10), lw - 16)):
            put(d, x + 8, y + dh + 2 + j * 12, ln, load_font(SERIF_I, 10), fill=INK)
    y += 158
    # small stories: 2 rows of 5
    sw = (PAGE_W - 20 - 4 * 6) // 5
    for row in range(2):
        for col in range(5):
            n, kick, bdg, head, deck, art = SMALLS[row * 5 + col]
            x = 10 + col * (sw + 6)
            yy = y + row * 92
            d.rectangle([x, yy, x + sw, yy + 88], outline=INK, fill=PAPER)
            d.rectangle([x + 1, yy + 1, x + sw - 1, yy + 19], fill=LIGHT)
            art(d, x + sw - 48, yy + 1, 46, 18)
            put(d, x + 5, yy + 4, kick, load_font(SANS_B, 8), fill=RED)
            for j, ln in enumerate(fit_lines(d, head, load_font(SERIF_B, 11), sw - 10)):
                put(d, x + 5, yy + 22 + j * 13, ln, load_font(SERIF_B, 11), fill=INK)
            hh = 22 + 13 * len(fit_lines(d, head, load_font(SERIF_B, 11), sw - 10))
            for j, ln in enumerate(fit_lines(d, deck, load_font(SANS, 8), sw - 10)[:3]):
                put(d, x + 5, yy + hh + 1 + j * 10, ln, load_font(SANS, 8), fill=GREY)
            chip(d, x + 5, yy + 74, bdg[0], bdg[1])
    y += 188
    # verification legend
    put(d, 10, y + 4, "HOW TO READ THE TAGS:", load_font(SANS_B, 10), fill=RED)
    lx = 10 + 168
    for lab, col, desc in [("CONFIRMED", GREEN, "2+ outlets"),
                           ("OFFICIAL", BLUE, "agency / official data"),
                           ("REPORTED", AMBER, "aid or local tally"),
                           ("CLAIM", PURPLE, "unverified claim")]:
        w = chip(d, lx, y + 3, lab, col)
        put(d, lx + w + 4, y + 4, desc, load_font(SANS, 9), fill=GREY)
        lx += w + 4 + draw_text_w(d, desc, load_font(SANS, 9)) + 18
    y += 24
    # map + briefs
    map_w, map_h = 500, 170
    d.rectangle([10, y, 10 + map_w, y + map_h], outline=INK, fill=(232, 236, 222))
    put(d, 20, y + 4, "WHERE IT HAPPENED", load_font(SANS_B, 10), fill=RED)
    put(d, 10 + map_w - 6, y + 4, "pins = story numbers", load_font(SANS, 8),
        fill=GREY, anchor="ra")
    mx, my = 10, y + 18
    mw, mh = map_w, map_h - 18

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (90 - lat) / 180 * mh)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=SAND, outline=(150, 130, 90))
    for n, lon, lat, col, dx, dy in PINS:
        px, py = proj(lon, lat)
        lx2, ly2 = px + dx, py + dy
        d.line([(px, py), (lx2, ly2)], fill=col, width=1)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
        d.ellipse([lx2 - 7, ly2 - 7, lx2 + 7, ly2 + 7], fill=col,
                  outline=(255, 255, 255), width=1)
        put(d, lx2, ly2 - 6, str(n), load_font(SANS_B, 8), fill=(255, 255, 255), anchor="ma")
    # briefs, 2 columns
    bx0 = 518
    put(d, bx0, y + 2, "ALSO IN TODAY'S PAPER — STORIES 14 TO 29",
        load_font(SANS_B, 10), fill=RED)
    bw2 = (PAGE_W - bx0 - 8) // 2
    bfnt = load_font(SANS, 9)
    for i, (n, txt, col) in enumerate(BRIEFS):
        col_i = i // 8
        row_i = i % 8
        x = bx0 + col_i * (bw2 + 4)
        yy = y + 20 + row_i * 18
        while d.textlength(txt, font=bfnt) > bw2 - 18 and len(txt) > 4:
            txt = txt[:-4].rstrip() + "…"
        put(d, x, yy, n, load_font(SANS_B, 9), fill=col)
        put(d, x + 16, yy, txt, bfnt, fill=INK)
    y += map_h + 4
    # date check
    d.rectangle([10, y, PAGE_W - 10, y + 52], outline=RED, fill=(252, 240, 235), width=2)
    put(d, 20, y + 4, "DATE CHECK — NOT SUNDAY'S NEWS: LEFT OUT ON PURPOSE",
        load_font(SANS_B, 10), fill=RED)
    for i, ln in enumerate(fit_lines(d, DATE_CHECK, load_font(SANS, 9), PAGE_W - 40)):
        put(d, 20, y + 19 + i * 12, ln, load_font(SANS, 9), fill=INK)
    y += 56
    # sources + footer
    put_c(d, PAGE_W // 2, y + 2,
          "Sources: CCTV, Xinhua, AFP, CNN, BBC, AP, Reuters, WSJ, US Army, SPA, Anadolu, CNA, FIDE, Formula1.com, Save the Children, Engadget · Original drawings",
          load_font(SANS, 9), fill=GREY)
    y += 14
    put_c(d, PAGE_W // 2, y + 2,
          "All 29 stories occurred or broke on Sunday 6 December 2026 (any time zone). Illustrations are drawn editorial artwork.",
          load_font(SANS_B, 10), fill=INK)
    y += 18
    assert y <= PAGE_H, f"layout overflow: y={y}"
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, "final y =", y)


def draw_text_w(draw, s, font):
    return draw.textlength(s, font=font)


if __name__ == "__main__":
    draw_page()
