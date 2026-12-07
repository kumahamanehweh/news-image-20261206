"""Sunday 6 December 2026 in one picture -- page renderer.

Builds the whole front page with Pillow and saves it as entry.png next
to this file. The page is a dense one-page newspaper: a navy masthead,
a numbers strip, three lead stories with painted scenes, ten small
stories with thumbnail sketches, a world map with numbered pins, the
briefs list, a date-check box, sources and a footer.

All facts (headlines, dates, numbers, sources, statuses) come from the
story file for 6 December 2026. This file only decides how they look:
colours are RGB tuples, every section is drawn by a small renderer
that takes a box, and the story tables at the bottom drive the layout.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

PAGE_W, PAGE_H = 1024, 1024

# --- palette (RGB tuples) -------------------------------------------------
NAVY = (18, 28, 68)
INK = (22, 22, 22)
PAPER = (250, 243, 226)
CREAM = (246, 236, 210)
RED = (178, 34, 34)
DARKRED = (148, 20, 20)
GOLD = (198, 160, 40)
GREEN = (34, 139, 34)
BLUE = (36, 84, 160)
ORANGE = (205, 110, 10)
PURPLE = (122, 62, 160)
GREY = (112, 106, 96)
TAN = (214, 186, 138)
TAN_DARK = (188, 158, 108)
LINE = (70, 58, 44)
SKY = (58, 84, 120)
SAND = (226, 198, 150)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def face(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, max_w):
    """Split text into lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, font, fill, leading):
    for line in lines:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


TAG_FILL = {
    "CONFIRMED": GREEN,
    "OFFICIAL": BLUE,
    "REPORTED": ORANGE,
    "CLAIM": PURPLE,
}


def tag_chip(d, x, y, label, size=10):
    """Draw a status badge; returns its width."""
    font = face(SANS_B, size)
    w = int(d.textlength(label, font=font)) + 12
    h = size + 7
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=TAG_FILL[label])
    d.text((x + 6, y + 3), label, font=font, fill=(255, 255, 255))
    return w


# --- painted scenes for the three leads -----------------------------------
def scene_tunnel(d, box):
    """Night tunnel mouth, flames, a trapped bus."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(24, 26, 40))
    d.ellipse([x0 + w * 0.10, y0 + h * 0.05, x1 - w * 0.30, y1 - h * 0.07],
              fill=(52, 54, 70))
    d.ellipse([x0 + w * 0.17, y0 + h * 0.20, x1 - w * 0.37, y1 - h * 0.07],
              fill=(12, 12, 20))
    for fx, fy, fs, col in (
        (0.50, 0.70, 0.30, (255, 122, 0)),
        (0.62, 0.60, 0.42, (255, 176, 32)),
        (0.74, 0.72, 0.27, (255, 122, 0)),
        (0.66, 0.80, 0.20, (255, 220, 90)),
    ):
        cx, cy, s = x0 + w * fx, y0 + h * fy, h * fs
        d.polygon([(cx - s / 2, cy), (cx, cy - s), (cx + s / 2, cy)], fill=col)
    for fx, fy, fr in ((0.40, 0.20, 0.11), (0.50, 0.11, 0.14),
                       (0.62, 0.16, 0.10)):
        cx, cy, r = x0 + w * fx, y0 + h * fy, h * fr
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 118, 112))
    d.rectangle([x0 + w * 0.06, y1 - h * 0.30, x0 + w * 0.49, y1 - h * 0.10],
                fill=(16, 16, 16))
    for i in range(5):
        wx = x0 + w * 0.085 + i * w * 0.08
        d.rectangle([wx, y1 - h * 0.27, wx + w * 0.05, y1 - h * 0.15],
                    fill=(255, 214, 90))
    d.rectangle([x0, y1 - h * 0.09, x1, y1 - h * 0.04], fill=(90, 70, 40))
    d.rectangle([x0, y1 - h * 0.04, x1, y1], fill=(40, 40, 48))


def scene_mine(d, box):
    """Desert mine camp: headframe, white sheds, red roofs."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    ground = y1 - h * 0.34
    d.rectangle(box, fill=(238, 214, 160))
    d.ellipse([x1 - w * 0.17, y0 + h * 0.07, x1 - w * 0.05, y0 + h * 0.38],
              fill=(255, 214, 120))
    d.polygon([(x0 + w * 0.06, ground), (x0 + w * 0.15, y0 + h * 0.16),
               (x0 + w * 0.23, ground)], fill=(96, 84, 70))
    d.line([x0 + w * 0.15, y0 + h * 0.16, x0 + w * 0.15, ground],
           fill=(60, 52, 44), width=3)
    d.line([x0 + w * 0.09, ground, x0 + w * 0.21, ground],
           fill=(60, 52, 44), width=3)
    for bx in (x0 + w * 0.31, x0 + w * 0.57):
        bw = w * 0.22
        d.rectangle([bx, y0 + h * 0.46, bx + bw, ground],
                    fill=(250, 246, 238))
        d.polygon([(bx - 3, y0 + h * 0.46), (bx + bw / 2, y0 + h * 0.24),
                   (bx + bw + 3, y0 + h * 0.46)], fill=RED)
        d.rectangle([bx + bw * 0.12, y0 + h * 0.58, bx + bw * 0.36, ground],
                    fill=(120, 90, 70))
    d.rectangle([x0, ground, x1, y1 - h * 0.24], fill=(214, 178, 120))
    d.rectangle([x0, y1 - h * 0.24, x1, y1], fill=(190, 150, 96))


def scene_fort(d, box):
    """US flag beside a courthouse -- bold shapes that read at 300px."""
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(226, 228, 232))
    # Flag: left half, full height, five thick stripes.
    fx1 = x0 + w * 0.46
    stripe_h = (y1 - y0 - 8) / 5
    for i in range(5):
        col = (178, 34, 34) if i % 2 == 0 else (250, 250, 250)
        d.rectangle([x0 + 4, y0 + 4 + i * stripe_h,
                     fx1, y0 + 4 + (i + 1) * stripe_h], fill=col)
    d.rectangle([x0 + 4, y0 + 4, x0 + 4 + (fx1 - x0 - 4) * 0.45,
                 y0 + 4 + 3 * stripe_h], fill=(36, 54, 120))
    for sx in (0.07, 0.13, 0.19):
        for sy in (0.16, 0.34):
            d.ellipse([x0 + w * sx, y0 + h * sy, x0 + w * sx + 4,
                       y0 + h * sy + 4], fill=(255, 255, 255))
    # Courthouse: right half, dark roof, white columns on stone.
    cx0 = x0 + w * 0.52
    base = y1 - h * 0.16
    d.rectangle([cx0, base, x1 - 4, y1 - 4], fill=(120, 104, 84))
    d.rectangle([cx0, base - h * 0.52, x1 - 4, base], fill=(210, 196, 168))
    d.polygon([(cx0 - 2, base - h * 0.52), (x0 + w * 0.74, y0 + 6),
               (x1 - 2, base - h * 0.52)], fill=(96, 84, 70))
    col_x = cx0 + w * 0.03
    while col_x < x1 - w * 0.10:
        d.rectangle([col_x, base - h * 0.48, col_x + w * 0.045, base - 2],
                    fill=(250, 244, 230))
        col_x += w * 0.105


SCENES = {"tunnel": scene_tunnel, "mine": scene_mine, "fort": scene_fort}


# --- thumbnail sketches for the small stories ----------------------------
def thumb(d, kind, box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    d.rectangle(box, fill=(238, 230, 210), outline=LINE)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "plane":
        d.polygon([(x0 + 6, cy + 4), (x1 - 8, cy - 10), (x1 - 4, cy - 2),
                   (x0 + 14, cy + 8)], fill=(40, 48, 70))
        d.polygon([(cx - 4, cy + 2), (cx + 8, cy + 12), (cx + 12, cy + 10)],
                  fill=(40, 48, 70))
    elif kind == "podium":
        d.rectangle([x0 + 10, y1 - 14, x1 - 10, y1 - 4], fill=(96, 70, 44))
        d.ellipse([cx - 5, y0 + 6, cx + 5, y0 + 16], fill=(40, 40, 40))
        d.line([cx, y0 + 16, cx, y1 - 14], fill=(40, 40, 40), width=2)
    elif kind == "missile":
        d.polygon([(x0 + 8, y1 - 8), (x1 - 14, y0 + 6), (x1 - 6, y0 + 12),
                   (x0 + 16, y1 - 4)], fill=(90, 90, 96))
        d.polygon([(x0 + 4, y1 - 6), (x0 + 12, y1 - 14), (x0 + 14, y1 - 4)],
                  fill=(255, 150, 30))
    elif kind == "tent":
        d.polygon([(x0 + 8, y1 - 8), (cx, y0 + 8), (x1 - 8, y1 - 8)],
                  fill=(36, 84, 160))
        d.polygon([(cx - 6, y1 - 8), (cx, y1 - 18), (cx + 6, y1 - 8)],
                  fill=(250, 250, 250))
        d.line([x0 + 6, y1 - 4, x1 - 6, y1 - 4], fill=BLUE, width=2)
    elif kind == "flag":
        for i in range(5):
            col = RED if i % 2 == 0 else (250, 250, 250)
            d.rectangle([x0 + 8, y0 + 6 + i * 5, x1 - 8, y0 + 11 + i * 5], fill=col)
        d.rectangle([x0 + 8, y0 + 6, x0 + 22, y0 + 18], fill=NAVY)
    elif kind == "car":
        d.rectangle([x0 + 6, cy - 2, x1 - 6, cy + 8], fill=RED)
        d.polygon([(x0 + 14, cy - 2), (x0 + 20, cy - 10), (x1 - 18, cy - 10),
                   (x1 - 12, cy - 2)], fill=RED)
        for wx in (x0 + 13, x1 - 19):
            d.ellipse([wx, cy + 6, wx + 8, cy + 14], fill=(20, 20, 20))
    elif kind == "ballot":
        d.rectangle([x0 + 10, y0 + 12, x1 - 10, y1 - 6], fill=(210, 196, 168))
        d.rectangle([cx - 8, y0 + 6, cx + 8, y0 + 14], fill=(250, 250, 250),
                    outline=INK)
        d.line([cx, y0 + 14, cx, y0 + 20], fill=RED, width=2)
    elif kind == "gavel":
        d.line([x0 + 8, y1 - 8, x1 - 8, y0 + 10], fill=(120, 84, 44), width=4)
        d.rectangle([x1 - 20, y0 + 4, x1 - 6, y0 + 14], fill=(90, 60, 30))
    elif kind == "lock":
        d.arc([cx - 9, y0 + 4, cx + 9, y0 + 20], 180, 360, fill=(200, 160, 40),
              width=3)
        d.rectangle([cx - 11, y0 + 16, cx + 11, y1 - 6], fill=(212, 175, 55))
        d.ellipse([cx - 2, y0 + 20, cx + 2, y0 + 24], fill=(90, 70, 20))
    elif kind == "chess":
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x0 + 6 + c * 9, y0 + 4 + r * 8,
                                 x0 + 15 + c * 9, y0 + 12 + r * 8],
                                fill=(30, 30, 30))
    else:
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=GREY)


# --- world map ------------------------------------------------------------
LAND = [
    [(22, 42), (88, 24), (150, 30), (162, 58), (128, 78), (96, 96),
     (44, 86), (16, 62)],                                     # N America
    [(112, 110), (142, 104), (156, 130), (136, 172), (116, 150)],  # S America
    [(232, 28), (282, 18), (302, 44), (272, 60), (236, 54)],  # Europe
    [(230, 70), (292, 64), (312, 100), (286, 152), (246, 140),
     (226, 100)],                                              # Africa
    [(302, 24), (424, 14), (472, 40), (452, 92), (402, 112),
     (352, 96), (312, 60)],                                    # Asia
    [(402, 140), (452, 134), (462, 160), (412, 166)],         # Australia
]

PINS = [  # (story number, x, y) in the map's 500x190 space
    (1, 420, 56), (2, 354, 68), (3, 78, 72), (4, 330, 74),
    (5, 316, 86), (6, 304, 100), (7, 282, 86), (8, 92, 48),
    (9, 344, 96), (10, 276, 70), (11, 116, 44), (12, 236, 100),
    (13, 256, 56),
]


def paint_map(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(250, 243, 226), outline=LINE)
    for poly in LAND:
        pts = [(x0 + px, y0 + py) for px, py in poly]
        d.polygon(pts, fill=TAN, outline=TAN_DARK)
    for num, px, py in PINS:
        cx, cy = x0 + px, y0 + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=(255, 255, 255))
        label = str(num)
        f = face(SANS_B, 9 if num < 10 else 8)
        tw = d.textlength(label, font=f)
        d.text((cx - tw / 2, cy - 6), label, font=f, fill=(255, 255, 255))


# --- story tables ---------------------------------------------------------
LEADS = [
    {
        "n": 1, "kick": "CHINA · DISASTER", "tag": "CONFIRMED",
        "head": "26 die in tunnel fire", "art": "tunnel",
        "body": ("A truck tyre caught fire just before midnight Friday in the "
                 "Jikeng tunnel, Fujian, trapping a bus behind it in thick "
                 "smoke. 22 died at the scene, 4 more in hospital; 10 hurt. "
                 "Five detained, including the driver; Beijing will oversee "
                 "the probe."),
        "why": ("the deadliest road tunnel fire in years — a routine night "
                "drive became a trap with no way out."),
        "src": "CCTV, Xinhua, AFP",
    },
    {
        "n": 2, "kick": "PAKISTAN · TERROR", "tag": "CONFIRMED",
        "head": "8 hostages executed at mine", "art": "mine",
        "body": ("Gunmen stormed Barrick's Reko Diq copper-gold camp on Friday "
                 "night, seizing about 30 workers. 8 were executed on "
                 "Saturday — 1 Australian, 2 South African, 5 Pakistani — "
                 "and a soldier died retaking the camp. 1,251 evacuated; "
                 "all 7 gunmen killed."),
        "why": ("the deadliest strike yet on Pakistan's flagship foreign "
                "mine."),
        "src": "CNN, BBC",
    },
    {
        "n": 3, "kick": "USA · JUSTICE", "tag": "CONFIRMED",
        "head": "Fort Hood execution ends 65-year pause", "art": "fort",
        "body": ("Nidal Hasan, 56, was shot by a 14-soldier firing squad on "
                 "Saturday at Fort Hood, where he killed 13 people in 2009. "
                 "Pronounced dead 1:17 p.m. CST. First US military execution "
                 "since 1961."),
        "why": ("the 2009 attack killed 13; the case ran 17 years, and no "
                "US service member had been executed since 1961."),
        "src": "US Army, AP",
    },
]

SMALLS = [
    {"n": 4, "kick": "THE GULF · WAR", "tag": "REPORTED",
     "head": "F-16 down at Hormuz; pilot rescued", "icon": "plane",
     "body": ("F-16 down Fri near Hormuz; pilot rescued. Friendly-fire "
              "claim Sat."),
     "src": "WSJ, CBS, BBC"},
    {"n": 5, "kick": "DOHA · UKRAINE WAR", "tag": "OFFICIAL",
     "head": "MI6: 600,000+ Russians killed", "icon": "podium",
     "body": ("MI6 chief, Doha Forum Sat: 600,000+ Russians killed; "
              "1.6m+ casualties."),
     "src": "AP, CNN"},
    {"n": 6, "kick": "RIYADH · YEMEN", "tag": "CONFIRMED",
     "head": "Missile at Riyadh downed", "icon": "missile",
     "body": ("Saudi coalition downed a ballistic missile aimed at Riyadh "
              "early Sat."),
     "src": "Reuters, SPA"},
    {"n": 7, "kick": "GAZA · AID", "tag": "REPORTED",
     "head": "Storm floods 22,500 tents", "icon": "tent",
     "body": ("Storm of 3–4 Dec flooded 22,500 tents in Gaza; a boy, 5, "
              "drowned."),
     "src": "Gaza officials, Save the Children"},
    {"n": 8, "kick": "WASHINGTON · POLITICS", "tag": "CONFIRMED",
     "head": "Trump picks Waltz as press secretary", "icon": "flag",
     "body": ("UN envoy Mike Waltz, ex-national security adviser, named "
              "Friday."),
     "src": "AP, WSJ"},
    {"n": 9, "kick": "ABU DHABI · F1", "tag": "CONFIRMED",
     "head": "Hadjar takes maiden pole", "icon": "car",
     "body": ("1:23.856 on Saturday; Antonelli 2nd by 0.117. Race today, "
              "13:00 UTC."),
     "src": "Reuters, AP"},
    {"n": 10, "kick": "NICOSIA · ELECTION", "tag": "CONFIRMED",
     "head": "Turkish Cyprus votes today", "icon": "ballot",
     "body": ("227,642 vote for 50 MPs and mayors; polls 08:00–18:00."),
     "src": "Anadolu, CNA"},
    {"n": 11, "kick": "NEW YORK · COURTS", "tag": "REPORTED",
     "head": "Mangione: “I am not a hero”", "icon": "gavel",
     "body": ("Court filing Sat: he apologised to the Thompson family."),
     "src": "CNN"},
    {"n": 12, "kick": "BANJUL · ELECTION", "tag": "REPORTED",
     "head": "Barrow leads Gambia count", "icon": "ballot",
     "body": ("Early count Sun: Barrow 49%, Darboe 30%; 19% of votes "
              "tallied. Results due tonight."),
     "src": "The Alkamba Times"},
    {"n": 13, "kick": "GENEVA · CHESS", "tag": "CONFIRMED",
     "head": "Sindarov leads Gukesh 5½–3½", "icon": "chess",
     "body": ("Game 9 drawn Friday; Game 10 today. Gukesh plays White."),
     "src": "FIDE"},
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
    "00:00 UTC — Turkish Cyprus polls open",
    "03:00 UTC — Gambia count: Barrow leads, 19% in",
    "06:00 UTC — Gaza storm damage assessed",
    "09:00 UTC — Doha Forum continues",
    "13:00 UTC — F1 Abu Dhabi Grand Prix starts",
    "17:00 UTC — Sindarov–Gukesh Game 10",
]

SUBMAST = ("Fujian tunnel fire kills 26 · Reko Diq hostages executed · "
           "Fort Hood execution · F-16 down at Hormuz")

BRIEFS = [
    (14, "US destroys 2nd Iran sea drone", "Axios"),
    (15, "Fujian driver held; Beijing runs probe", "CCTV"),
    (16, "Reko Diq shut; victims unnamed", "Barrick"),
    (17, "BLF wants swap, end to mining", "BLF"),
    (18, "Hasan case cost $4.7m; 55 watched", "NY Post"),
    (19, "Top court refused to halt execution", "AP"),
    (20, "3,000+ civilians killed in Ukraine in 2026", "MI6"),
    (21, "Houthi debris hurt 4 in Riyadh on Thu", "Reuters"),
    (22, "Houthis claim Riyadh airport strike", "al-Masirah"),
    (23, "200,000 Gaza children at flood risk", "SCF"),
    (24, "Waltz starts 1 Jan, before new Congress", "CNN"),
    (25, "Youngest F1 front row ever, avg age 21", "Sky"),
    (26, "N. Cyprus: CTP near 26 seats to rule", "polls"),
    (27, "AI models found flaws in web crypto", "Engadget"),
    (28, "Jobs −6,000 in Nov; Nasdaq −2.4% Fri", "BLS"),
    (29, "F-16 loss seen as likely shoot-down", "WaPo"),
]

DATE_CHECK = (
    "29 NOV: Spain's PP wins the election; Sánchez quits as Socialist "
    "leader · 4 DEC: Bitcoin falls under $50,000 · 3 DEC: Houthi missile "
    "debris injures 4 in Riyadh · 1–4 DEC: Papua riots kill 64; 11,000 flee "
    "· 1 DEC: Houthis fire 2 cruise missiles at Riyadh · 24 NOV: Dow first "
    "tops 50,000"
)

SOURCES_LINE = ("Sources: CCTV, Xinhua, AFP, CNN, BBC, AP, Reuters, WSJ, "
                "US Army, SPA, Anadolu, CNA, FIDE, Formula1.com, "
                "Save the Children, Engadget, The Alkamba Times · Original drawings")

FOOTER = ("All 29 stories occurred or broke on Sunday 6 December 2026 "
          "(any time zone). Illustrations are drawn editorial artwork.")


# --- section painters -----------------------------------------------------
def paint_topbar(d):
    d.rectangle([0, 0, PAGE_W, 22], fill=NAVY)
    d.text((10, 5), "THE WORLD ON ONE PAGE", font=face(SANS_B, 11),
           fill=(255, 255, 255))
    right = "29 STORIES · EARLY EDITION"
    f = face(SANS_B, 11)
    d.text((PAGE_W - 10 - d.textlength(right, font=f), 5), right, font=f,
           fill=GOLD)


def paint_masthead(d):
    d.rectangle([0, 22, PAGE_W, 86], fill=NAVY)
    title = "SUNDAY 6 DECEMBER 2026"
    f = face(SERIF_B, 46)
    d.text(((PAGE_W - d.textlength(title, font=f)) / 2, 25), title, font=f,
           fill=(255, 255, 255))
    sub = "EARLY EDITION · OVERNIGHT INTO SUNDAY · REPORTED BY 04:30 UTC"
    fs = face(SANS_B, 11)
    d.text(((PAGE_W - d.textlength(sub, font=fs)) / 2, 71), sub, font=fs,
           fill=GOLD)


def paint_submast(d, y):
    f = face(SANS_B, 15)
    d.text(((PAGE_W - d.textlength(SUBMAST, font=f)) / 2, y + 4), SUBMAST,
           font=f, fill=DARKRED)
    return y + 22


def paint_utcbar(d, y):
    d.rectangle([0, y, PAGE_W, y + 36], fill=NAVY)
    d.text((10, y + 11), "THE DAY IN UTC", font=face(SANS_B, 11), fill=GOLD)
    f = face(SANS, 11)
    d.text((118, y + 4), " · ".join(TIMELINE[:3]), font=f,
           fill=(255, 255, 255))
    d.text((118, y + 20), " · ".join(TIMELINE[3:]), font=f,
           fill=(255, 255, 255))
    return y + 36


def paint_numbers(d, y):
    x0, gap = 8, 4
    box_w = (PAGE_W - 2 * x0 - 5 * gap) // 6
    for i, (value, label) in enumerate(NUMBERS):
        x = x0 + i * (box_w + gap)
        d.rectangle([x, y, x + box_w, y + 50], outline=LINE, width=1)
        fv = face(SANS_B, 24)
        d.text((x + (box_w - d.textlength(value, font=fv)) / 2, y + 3),
               value, font=fv, fill=RED)
        fl = face(SANS_B, 9)
        for j, line in enumerate(wrap(d, label, fl, box_w - 8)):
            tw = d.textlength(line, font=fl)
            d.text((x + (box_w - tw) / 2, y + 30 + j * 11), line, font=fl,
                   fill=INK)
    return y + 54


def paint_lead_full(d, y, story):
    d.rectangle([8, y, PAGE_W - 8, y + 128], outline=LINE, width=1)
    d.text((16, y + 6), story["kick"], font=face(SANS_B, 12), fill=RED)
    tag_chip(d, 168, y + 5, story["tag"], size=10)
    fh = face(SERIF_B, 30)
    d.text((16, y + 24), story["head"], font=fh, fill=INK)
    body = wrap(d, story["body"] + " — " + story["src"],
                face(SANS, 13), 648)
    text_block(d, 16, y + 62, body, face(SANS, 13), INK, 16)
    why = wrap(d, "WHY IT MATTERS: " + story["why"], face(SERIF_I, 13), 648)
    text_block(d, 16, y + 62 + len(body) * 16 + 3, why, face(SERIF_I, 13),
               INK, 16)
    SCENES[story["art"]](d, (688, y + 8, PAGE_W - 16, y + 120))
    return y + 132


def paint_lead_half(d, y, x, w, story):
    d.text((x + 8, y + 6), story["kick"], font=face(SANS_B, 12), fill=RED)
    tag_chip(d, x + w - 92, y + 5, story["tag"], size=10)
    fh = face(SERIF_B, 23)
    head = wrap(d, story["head"], fh, w - 178)
    text_block(d, x + 8, y + 24, head, fh, INK, 26)
    SCENES[story["art"]](d, (x + w - 162, y + 24, x + w - 8, y + 88))
    body = wrap(d, story["body"] + " — " + story["src"], face(SANS, 12),
                w - 16)
    yy = text_block(d, x + 8, y + 92, body, face(SANS, 12), INK, 14)
    why = wrap(d, "WHY IT MATTERS: " + story["why"], face(SERIF_I, 12),
               w - 16)
    text_block(d, x + 8, yy + 3, why, face(SERIF_I, 12), INK, 14)
    return y


def paint_small_grid(d, y):
    cols, rows = 5, 2
    x0, gap_x, gap_y = 8, 6, 2
    cell_w = (PAGE_W - 2 * x0 - (cols - 1) * gap_x) // cols
    cell_h = 84
    for idx, story in enumerate(SMALLS):
        r, c = divmod(idx, cols)
        x = x0 + c * (cell_w + gap_x)
        yy = y + r * (cell_h + gap_y)
        d.rectangle([x, yy, x + cell_w, yy + cell_h], outline=LINE, width=1)
        d.text((x + 6, yy + 3), story["kick"], font=face(SANS_B, 9),
               fill=RED)
        fh = face(SERIF_B, 13)
        head = wrap(d, story["head"], fh, cell_w - 58)
        text_block(d, x + 6, yy + 16, head[:2], fh, INK, 15)
        thumb(d, story["icon"], (x + cell_w - 50, yy + 16,
                                 x + cell_w - 5, yy + 50))
        body = wrap(d, story["body"], face(SANS, 9), cell_w - 12)
        text_block(d, x + 6, yy + 46, body[:2], face(SANS, 9), INK, 11)
        tag_chip(d, x + 6, yy + cell_h - 15, story["tag"], size=8)
    return y + rows * cell_h + (rows - 1) * gap_y


def paint_legend(d, y):
    d.text((8, y + 3), "HOW TO READ THE TAGS:", font=face(SANS_B, 11),
           fill=RED)
    x = 172
    for label, note in (("CONFIRMED", "2+ outlets"),
                        ("OFFICIAL", "agency / official data"),
                        ("REPORTED", "said or local tally"),
                        ("CLAIM", "unverified claim")):
        x += tag_chip(d, x, y + 2, label, size=9) + 5
        f = face(SANS, 10)
        d.text((x, y + 4), note, font=f, fill=GREY)
        x += int(d.textlength(note, font=f)) + 18
    return y + 20


def paint_map_briefs(d, y):
    h = 218
    d.rectangle([8, y, 508, y + h], outline=LINE, width=1)
    d.text((16, y + 5), "WHERE IT HAPPENED", font=face(SANS_B, 12),
           fill=RED)
    f = face(SANS, 10)
    note = "pins = story numbers"
    d.text((508 - 10 - d.textlength(note, font=f), y + 6), note, font=f,
           fill=GREY)
    paint_map(d, (16, y + 26, 500, y + h - 8))
    d.rectangle([516, y, PAGE_W - 8, y + h], outline=LINE, width=1)
    d.text((524, y + 5), "ALSO IN TODAY'S PAPER — STORIES 14 TO 29",
           font=face(SANS_B, 12), fill=RED)
    fb = face(SANS, 11)
    fbn = face(SANS_B, 11)
    col_w = 238
    for idx, (num, text, src) in enumerate(BRIEFS):
        col, row = divmod(idx, 8)
        bx = 524 + col * (col_w + 8)
        by = y + 26 + row * 24
        d.text((bx, by), str(num), font=fbn, fill=RED)
        lines = wrap(d, text + " — " + src, fb, col_w - 24)
        text_block(d, bx + 24, by, lines[:2], fb, INK, 12)
    return y + h


def paint_datecheck(d, y):
    h = 52
    d.rectangle([8, y, PAGE_W - 8, y + h], outline=RED, width=2)
    title = "DATE CHECK — NOT SUNDAY'S NEWS — LEFT OUT ON PURPOSE:"
    d.text((16, y + 5), title, font=face(SANS_B, 12), fill=RED)
    body = wrap(d, DATE_CHECK, face(SANS, 11), PAGE_W - 32)
    text_block(d, 16, y + 23, body, face(SANS, 11), INK, 14)
    return y + h


def paint_footer(d, y):
    f = face(SANS, 10)
    tw = d.textlength(SOURCES_LINE, font=f)
    d.text(((PAGE_W - tw) / 2, y + 6), SOURCES_LINE, font=f, fill=GREY)
    ff = face(SANS_B, 12)
    tw = d.textlength(FOOTER, font=ff)
    d.text(((PAGE_W - tw) / 2, y + 24), FOOTER, font=ff, fill=INK)
    return y + 40


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    paint_topbar(d)
    paint_masthead(d)
    y = paint_submast(d, 86)
    y = paint_utcbar(d, y)
    y = paint_numbers(d, y + 4)
    y = paint_lead_full(d, y + 4, LEADS[0])
    y1 = y
    paint_lead_half(d, y1, 8, 500, LEADS[1])
    d.line([512, y1, 512, y1 + 164], fill=LINE, width=1)
    paint_lead_half(d, y1, 516, 500, LEADS[2])
    y = y1 + 168
    y = paint_small_grid(d, y + 4)
    y = paint_legend(d, y + 4)
    y = paint_map_briefs(d, y + 4)
    y = paint_datecheck(d, y + 4)
    paint_footer(d, y + 4)
    img.save(os.path.join(HERE, "entry.png"), optimize=True)


if __name__ == "__main__":
    build()
