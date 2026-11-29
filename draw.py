#!/usr/bin/env python3
"""Draw the news-image-20261129 front page from scratch.

Rebuilt independently: every story was transcribed from the shipped
entry.png (the picture itself) and the README.  No earlier generator
was consulted.  Run:  python3 draw.py   -> writes entry.png (1024x1024).
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (28, 26, 22)
RED = (178, 34, 28)
DARKRED = (140, 22, 18)
BLUE = (38, 84, 138)
SEA = (205, 224, 235)
LAND = (232, 220, 192)
YELLOW_BOX = (245, 230, 163)
GRAY = (110, 108, 100)

FONT_DIR = "/usr/share/fonts/truetype/liberation/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF = "LiberationSerif-Regular.ttf"
SERIF_B = "LiberationSerif-Bold.ttf"
SERIF_I = "LiberationSerif-Italic.ttf"
SANS = "LiberationSans-Regular.ttf"
SANS_B = "LiberationSans-Bold.ttf"
SANS_I = "LiberationSans-Italic.ttf"


# ---------------------------------------------------------------- data
TOP_NUMBERS = [
    ("10", "children killed in the Kunar school blast"),
    ("110", "wounded, most of them children"),
    ("62%", "back nuclear power in Taiwan's vote"),
    ("38.7M", "Spaniards eligible to vote today"),
    ("$13bn+", "Black Friday online sales (Adobe)"),
    ("4\u20130", "Brentford stun Man Utd at Old Trafford"),
]

HEADLINES = [
    {
        "region": "AFGHANISTAN", "badge": "OFFICIAL", "scene": "school",
        "title": "10 CHILDREN KILLED AS BLAST HITS SCHOOL",
        "deck": "A depot blast beside a school in Kunar kills 10 and "
                "wounds 110, most of them children.",
        "why": "WHY IT MATTERS: negligence, not war.",
    },
    {
        "region": "TAIWAN", "badge": "OFFICIAL", "scene": "vote",
        "title": "TAIWAN VOTES NUCLEAR BACK \u2014 62% SAY YES",
        "deck": "Referendum passes 7.43m to 4.56m; KMT takes 11 of 22 "
                "mayoral seats, DPP 10.",
        "why": "WHY IT MATTERS: nuclear power returns to Taiwan.",
    },
    {
        "region": "STRAIT OF HORMUZ", "badge": "CLAIM", "scene": "tankers",
        "title": "TWO MORE TANKERS EXPLODE ON MINES",
        "deck": "IRGC Navy says two tankers hit mines near Khasab; the US "
                "strikes an alleged blockade runner.",
        "why": "WHY IT MATTERS: a fifth of world oil sails here.",
    },
]

CHART_TITLE = "BY THE NUMBERS \u2014 CYBER WEEK ONLINE SALES, $BN (ADOBE FORECAST)"
CHART_NOTE = "Fri final $13.0\u201313.4bn expected"
CHART_ROWS = [
    ("Thanksgiving Thu", 6.9, False),
    ("Black Friday", 12.9, True),
    ("Saturday", 6.1, False),
    ("Sunday", 6.4, False),
    ("Cyber Monday", 15.1, True),
]

# (number, place, lon, lat)
MAP_PINS = [
    (1, "Kunar, Afghanistan", 70, 34),
    (2, "Strait of Hormuz", 56, 26),
    (3, "Gaza", 34, 31),
    (4, "Kuwait City", 48, 29),
    (5, "Madrid, Spain", -4, 40),
    (6, "Taipei, Taiwan", 121, 25),
    (7, "Tokyo, Japan", 139, 35),
    (8, "Los Angeles, USA", -118, 34),
    (9, "Manchester, England", -2, 53),
    (10, "Bologna, Italy", 11, 44),
]

REGION_COUNTS = [
    ("EUROPE", 11, (38, 84, 180)),
    ("MIDDLE EAST", 8, (170, 30, 80)),
    ("AMERICAS", 8, (40, 140, 80)),
    ("ASIA", 7, (200, 120, 30)),
    ("SPORT", 4, (70, 80, 100)),
    ("AFRICA", 3, (140, 80, 200)),
    ("BUSINESS", 1, (150, 100, 40)),
]

# (big number, region, region colour, title, deck, badge)
PANELS = [
    ("2", "MIDDLE EAST", (170, 30, 80), "Two tankers hit mines off Khasab",
     "IRGC Navy reports blasts; Hormuz stays shut.", "CLAIM"),
    ("38.7M", "EUROPE", (38, 84, 180), "Spain votes in snap election",
     "350 seats at stake; 176 for a majority.", "REPORTED"),
    ("100", "AMERICAS", (40, 140, 80), "100th Macy's parade, a day late",
     "Storm delayed it; 100 balloons, 2.5 miles.", "REPORTED"),
    ("89", "SPORT", (70, 80, 100), "Brentford win at Old Trafford",
     "First win there in 89 years; United 19th.", "OFFICIAL"),
    ("2\u20130", "SPORT", (70, 80, 100), "Spain reach Davis Cup final",
     "Jodar and Alcaraz beat Britain in Bologna.", "OFFICIAL"),
    ("17", "MIDDLE EAST", (170, 30, 80), "MSF dead in Gaza now 17",
     "Funerals held for two watchmen killed Friday.", "REPORTED"),
    ("3M", "MIDDLE EAST", (170, 30, 80), "Iran rial hits record low",
     "Near 3,000,000 rials to the dollar.", "REPORTED"),
    ("\u00a556.3tn", "ASIA", (200, 120, 30), "Japan plans \u00a556.3tn defence",
     "Five-year spend, up from \u00a543tn last plan.", "REPORTED"),
    ("5.0", "AMERICAS", (40, 140, 80), "M5.0 quake rattles Los Angeles",
     "Off Manhattan Beach, LAFD on quake mode.", "REPORTED"),
    ("121", "MIDDLE EAST", (170, 30, 80), "121 Houthis killed or hurt",
     "Yemeni forces report a day of strikes.", "CLAIM"),
    ("130+", "AFRICA", (140, 80, 200), "130+ migrants die at sea",
     "Boat disaster off the African coast: UN.", "REPORTED"),
    ("779", "MIDDLE EAST", (170, 30, 80), "779 strikes on Houthis",
     "Yemeni government forces' overnight toll.", "CLAIM"),
]

DATECHECK = [
    ("Thanksgiving Day itself \u2014 26 Nov, not today",
     "Kunar first toll: 7 killed, 97 hurt \u2014 early figure, now 10 / 110"),
    ("Black Friday $12.9bn forecast \u2014 28 Sep forecast, not the final",
     "Davis Cup final result \u2014 final not yet played"),
    ("RAF Lakenheath drone swarm \u2014 earlier this month, not today",
     "Riyadh airport strike report \u2014 date not verified in sources"),
]

BRIEFS = [
    ("UKRAINE", "Zelenskyy: sea-drone strike sank corvette Merkury on 22 No\u2026"),
    ("KUWAIT", "2 Italian technicians killed by drone debris; 2 hurt."),
    ("ISRAEL", "Netanyahu may let Eisenkot serve first in rotation."),
    ("RUGBY", "All Blacks take Nations Championship third place."),
    ("FOOTBALL", "Leeds sweep Coventry 3\u20130; Ipswich hold Villa 2\u20132."),
    ("BUSINESS", "Meituan swings to Q3 profit as delivery war cools."),
    ("CHINA", "Beijing calls latest US tariff regime \u2018disruptive\u2019."),
    ("CHINA", "Factory profits surge on tech; consumer sector lags."),
    ("GERMANY", "Mercedes to set up car-parts JV with BAIC."),
    ("SOMALIA", "Date set for delayed presidential election."),
    ("NETHERLANDS", "Dutch Covid jab lawsuit vs Bill Gates reaches court."),
    ("RUSSIA", "Putin meets Trump envoy in St. Petersburg."),
    ("EGYPT", "Cairo pledges military support for Saudi vs Houthis."),
    ("INDIA", "Delhi protest leaders detained ahead of rally."),
    ("USA", "Biden memoir flops; critics call it \u2018startlingly dull\u2019."),
    ("PAKISTAN", "School roof collapse kills at least 29."),
    ("USA", "Teen gunman kills four at US elementary school."),
    ("ITALY", "Protesters clash with police in downtown Milan."),
    ("FRANCE", "Cops accused of staging false flag at Metz protest."),
    ("USA", "Trump press secretary out after just five days."),
    ("USA", "Trump defies critics over Putin\u2019s G20 invitation."),
    ("RUSSIA", "Musk tech \u2018used in strike that killed students\u2019."),
    ("RUSSIA", "Ukraine drone attack sets St. Petersburg oil terminal alight."),
    ("USA", "US strikes alleged Iran blockade runner."),
    ("BRAZIL", "Diesel subsidy of 2.12 reais a litre extended a month."),
    ("QATAR", "PM discusses de-escalation with Lavrov by phone."),
    ("LEBANON", "Israeli shelling hits outskirts of Majdal Zoun."),
]


# ------------------------------------------------------------- helpers
class Page:
    def __init__(self):
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        rng = random.Random(20261129)
        for _ in range(9000):
            x = rng.randrange(W)
            y = rng.randrange(H)
            v = rng.randrange(-8, 9)
            self.d.point((x, y), (PAPER[0] + v, PAPER[1] + v, PAPER[2] + v))

    def wrap(self, text, fnt, width):
        lines, cur = [], ""
        for word in text.split(" "):
            trial = (cur + " " + word).strip()
            if self.d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
        return lines

    def para(self, text, fnt, x, y, width, fill=INK, leading=None):
        if leading is None:
            leading = fnt.size + 3
        for line in self.wrap(text, fnt, width):
            self.d.text((x, y), line, font=fnt, fill=fill)
            y += leading
        return y

    def spaced(self, text, fnt, x, y, fill=INK, tracking=2):
        cx = x
        for ch in text:
            self.d.text((cx, y), ch, font=fnt, fill=fill)
            cx += self.d.textlength(ch, font=fnt) + tracking
        return cx

    def hrule(self, y, color=RED, width=2):
        self.d.line([(14, y), (W - 14, y)], fill=color, width=width)

    def badge(self, text, x, y):
        fnt = font(SANS_B, 9)
        tw = self.d.textlength(text, font=fnt)
        self.d.rounded_rectangle([x, y, x + tw + 10, y + 15], radius=2, fill=(20, 20, 20))
        self.d.text((x + 5, y + 3), text, font=fnt, fill=(255, 255, 255))
        return tw + 10


def scene_school(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(216, 200, 168))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 100, 70))
    # school building
    bx, by, bw, bh = x + 30, y + 38, w - 90, h - 56
    d.rectangle([bx, by, bx + bw, by + bh], fill=(238, 228, 200))
    d.polygon([(bx - 8, by), (bx + bw + 8, by), (bx + bw - 6, by - 14),
               (bx + 6, by - 14)], fill=(122, 62, 40))
    for i in range(4):
        wx = bx + 12 + i * (bw - 24) // 3
        d.rectangle([wx, by + 12, wx + 22, by + 30], fill=(40, 60, 90))
    d.rectangle([bx + bw // 2 - 10, by + bh - 22, bx + bw // 2 + 10, by + bh],
                fill=(80, 50, 30))
    # smoke plume
    for cx, cy, r in [(x + w - 60, y + 18, 14), (x + w - 48, y + 8, 10),
                      (x + w - 72, y + 26, 9)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(105, 105, 100))
    # tiny figures
    for fx in (x + 60, x + 110, x + 170):
        d.ellipse([fx, y + h - 34, fx + 6, y + h - 28], fill=(150, 40, 30))
        d.rectangle([fx + 1, y + h - 28, fx + 5, y + h - 18], fill=(40, 40, 40))


def scene_vote(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 222, 235))
    # ballot box
    bx, by = x + w - 88, y + h - 46
    d.rectangle([bx, by, bx + 62, by + 34], fill=(38, 84, 180))
    d.rectangle([bx - 4, by - 8, bx + 66, by], fill=(28, 64, 140))
    d.rectangle([bx + 24, by - 8, bx + 38, by - 2], fill=(20, 20, 20))
    # voters
    for i, col in enumerate([(200, 60, 50), (60, 120, 60), (200, 160, 40)]):
        vx = x + 24 + i * 34
        d.ellipse([vx, y + 22, vx + 16, y + 38], fill=(230, 200, 170))
        d.rectangle([vx + 2, y + 38, vx + 14, y + 58], fill=col)
    # YES / NO bars
    fnt = font(SANS_B, 15)
    d.text((x + 130, y + 10), "YES 62%", font=fnt, fill=(30, 130, 50))
    d.rectangle([x + 130, y + 28, x + 130 + 100, y + 40], fill=(46, 160, 67))
    d.text((x + 130, y + 44), "NO 38%", font=fnt, fill=(178, 34, 28))
    d.rectangle([x + 130, y + 60, x + 130 + 62, y + 72], fill=(178, 34, 28))
    # check mark in a box
    d.rectangle([x + w - 40, y + 10, x + w - 14, y + 36], outline=(30, 30, 30), width=2)
    d.line([(x + w - 36, y + 24), (x + w - 29, y + 31), (x + w - 18, y + 15)],
           fill=RED, width=3)


def scene_tankers(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 190, 130))
    d.ellipse([x + w - 60, y + 8, x + w - 20, y + 48], fill=(200, 170, 90))
    # sea
    d.rectangle([x, y + 52, x + w, y + h], fill=(28, 68, 110))
    d.line([(x, y + 52), (x + w, y + 52)], fill=(200, 220, 235), width=2)
    # tanker hulls
    for hx in (x + 18, x + 150):
        d.rectangle([hx, y + 58, hx + 110, y + 76], fill=(120, 40, 30))
        d.rectangle([hx + 78, y + 46, hx + 100, y + 58], fill=(90, 30, 25))
        d.rectangle([hx + 10, y + 76, hx + 100, y + 79], fill=(60, 20, 15))
    # explosion flames
    for ex, ey, s in [(x + 70, y + 38, 13), (x + 205, y + 34, 15), (x + 135, y + 44, 9)]:
        d.polygon([(ex, ey - s), (ex + s * 0.6, ey), (ex, ey + s * 0.5),
                   (ex - s * 0.6, ey)], fill=(255, 190, 40))
        d.polygon([(ex, ey - s * 0.55), (ex + s * 0.35, ey),
                   (ex, ey + s * 0.3), (ex - s * 0.35, ey)], fill=(230, 90, 20))
    # mine spikes, kept inside the scene
    for mx, my in [(x + 135, y + 70), (x + 285, y + 72)]:
        d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(15, 15, 15))
        for ang in range(0, 360, 45):
            import math
            dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            d.line([(mx + dx * 5, my + dy * 5), (mx + dx * 10, my + dy * 10)],
                   fill=(15, 15, 15), width=2)


SCENES = {"school": scene_school, "vote": scene_vote, "tankers": scene_tankers}


def draw_masthead(pg):
    d = pg.d
    pg.spaced("THE WORLD IN ONE PICTURE", font(SERIF, 15), 330, 8, fill=INK, tracking=3)
    d.text((102, 26), "SUNDAY, 29 NOVEMBER 2026", font=font(SERIF_B, 52), fill=INK)
    pg.hrule(88, RED, 3)
    pg.hrule(92, RED, 1)
    sub = ("ONE DAY'S NEWS  \u00b7  ALL TIMES UTC  \u00b7  42 STORIES  \u00b7  "
           "15 PANELS  \u00b7  COMPILED FROM REPORTS FILED ON 29 NOV 2026")
    fnt = font(SANS, 11)
    d.text(((W - d.textlength(sub, font=fnt)) / 2, 98), sub, font=fnt, fill=GRAY)


def draw_top_numbers(pg, y):
    d = pg.d
    cell = (W - 28) / 6
    for i, (num, cap) in enumerate(TOP_NUMBERS):
        x = 14 + i * cell
        if i:
            d.line([(x - 3, y + 4), (x - 3, y + 44)], fill=(200, 195, 180), width=1)
        d.text((x + 8, y), num, font=font(SERIF_B, 30), fill=RED)
        pg.para(cap, font(SANS, 9), x + 8, y + 32, cell - 16, fill=INK, leading=11)
    return y + 48


def draw_headlines(pg, y):
    d = pg.d
    col_w = (W - 28 - 24) / 3
    max_y = y
    for i, item in enumerate(HEADLINES):
        x = 14 + i * (col_w + 12)
        SCENES[item["scene"]](d, int(x), y, int(col_w), 80)
        yy = y + 86
        d.text((x, yy), item["region"], font=font(SANS_B, 10), fill=INK)
        bw = pg.badge(item["badge"], int(x + col_w - 62), yy - 2)
        yy += 18
        yy = pg.para(item["title"], font(SERIF_B, 19), x, yy, col_w, leading=19)
        yy = pg.para(item["deck"], font(SANS, 11), x, yy + 3, col_w, leading=12)
        yy = pg.para(item["why"], font(SANS_I, 10), x, yy + 3, col_w, leading=11)
        max_y = max(max_y, yy)
    return max_y + 4


# ------------------------------------------------------------- chart/map
def draw_chart(pg, y):
    d = pg.d
    fnt_t = font(SANS_B, 11)
    d.text((14, y), CHART_TITLE, font=fnt_t, fill=INK)
    fnt_n = font(SANS_I, 9)
    d.text((W - 14 - d.textlength(CHART_NOTE, font=fnt_n), y + 1),
           CHART_NOTE, font=fnt_n, fill=GRAY)
    y += 16
    top_val = max(v for _, v, _ in CHART_ROWS)
    bar_x = 130
    bar_max = W - 14 - bar_x - 46
    for label, val, hot in CHART_ROWS:
        d.text((14, y), label, font=font(SANS, 9), fill=INK)
        bw = int(val / top_val * bar_max)
        d.rectangle([bar_x, y, bar_x + bw, y + 11],
                    fill=RED if hot else (150, 150, 145))
        d.text((bar_x + bw + 6, y - 1), f"{val:.1f}", font=font(SANS_B, 10), fill=INK)
        y += 13
    return y + 2


# rough continent outlines, lon/lat pairs, drawn by hand
CONTINENTS = [
    [(-168, 66), (-150, 70), (-130, 71), (-110, 72), (-95, 79), (-82, 73),
     (-76, 62), (-60, 58), (-55, 47), (-65, 44), (-75, 35), (-81, 26),
     (-90, 21), (-97, 16), (-104, 19), (-112, 26), (-122, 38), (-125, 49),
     (-140, 60), (-158, 58), (-166, 60)],
    [(-79, 9), (-72, 12), (-62, 6), (-51, 0), (-41, -6), (-35, -9),
     (-40, -20), (-48, -27), (-56, -35), (-66, -41), (-71, -50),
     (-74, -40), (-73, -28), (-80, -15), (-81, -4)],
    [(-17, 15), (-11, 28), (-6, 33), (10, 37), (20, 32), (30, 31),
     (36, 27), (43, 12), (51, 11), (44, 2), (40, -8), (36, -18),
     (32, -28), (26, -34), (19, -35), (15, -28), (12, -17), (9, -4),
     (9, 4), (-8, 4), (-15, 9)],
    [(0, 37), (8, 44), (15, 40), (22, 40), (28, 41), (30, 46), (38, 47),
     (45, 41), (48, 46), (55, 51), (62, 55), (68, 68), (80, 73), (95, 76),
     (110, 74), (125, 72), (140, 72), (155, 69), (170, 67), (178, 65),
     (170, 60), (162, 56), (156, 51), (142, 45), (138, 38), (130, 33),
     (122, 28), (115, 22), (108, 18), (104, 9), (100, 7), (97, 15),
     (92, 21), (88, 22), (80, 15), (76, 9), (73, 20), (68, 23),
     (61, 25), (57, 26), (52, 28), (49, 30), (44, 29), (40, 36),
     (36, 36), (30, 36), (26, 38), (22, 37), (19, 42), (12, 44),
     (8, 44), (3, 43), (0, 38)],
    [(114, -22), (122, -14), (130, -12), (136, -12), (142, -11),
     (146, -19), (150, -22), (153, -27), (150, -37), (146, -39),
     (140, -38), (135, -35), (129, -32), (124, -33), (118, -35),
     (115, -32), (113, -26)],
]


def draw_map_row(pg, y):
    d = pg.d
    box_x, box_y, box_w, box_h = 14, y, 330, 104
    d.rectangle([box_x, box_y, box_x + box_w, box_y + box_h], fill=SEA,
                outline=(150, 150, 140), width=1)

    def proj(lon, lat):
        px = box_x + (lon + 170) / 360 * box_w
        py = box_y + (85 - lat) / 140 * box_h
        return px, py

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
                  outline=(170, 155, 120))
    for num, place, lon, lat in MAP_PINS:
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255), width=1)
        fnt = font(SANS_B, 8)
        tw = d.textlength(str(num), font=fnt)
        d.text((px - tw / 2, py - 5), str(num), font=fnt, fill=(255, 255, 255))
    # place list, two columns
    lx = box_x + box_w + 16
    d.text((lx, y), "WHERE IT HAPPENED", font=font(SERIF_B, 14), fill=INK)
    yy = y + 20
    for col in range(2):
        for row in range(5):
            num, place, _, _ = MAP_PINS[col * 5 + row]
            xx = lx + col * 300
            r = 6
            d.ellipse([xx, yy + 2, xx + 12, yy + 14], fill=RED)
            fnt = font(SANS_B, 8)
            tw = d.textlength(str(num), font=fnt)
            d.text((xx + 6 - tw / 2, yy + 4), str(num), font=fnt,
                   fill=(255, 255, 255))
            d.text((xx + 16, yy + 2), place, font=font(SANS, 11), fill=INK)
            yy += 18 if row < 4 else 0
        yy = y + 20
    return y + box_h + 4


def draw_regions(pg, y):
    d = pg.d
    x = 14
    d.text((x, y), "REGIONS:", font=font(SANS_B, 11), fill=INK)
    x += d.textlength("REGIONS:  ", font=font(SANS_B, 11))
    for name, count, color in REGION_COUNTS:
        d.rectangle([x, y + 2, x + 10, y + 12], fill=color)
        x += 14
        label = f"{name} {count}"
        d.text((x, y), label, font=font(SANS_B, 11), fill=INK)
        x += d.textlength(label, font=font(SANS_B, 11)) + 16
    return y + 18


def draw_panels(pg, y):
    d = pg.d
    col_w = (W - 28 - 36) / 4
    row_h = 88
    for idx, (num, region, color, title, deck, badge) in enumerate(PANELS):
        r, c = divmod(idx, 4)
        x = 14 + c * (col_w + 12)
        yy = y + r * (row_h + 2)
        d.rectangle([x, yy, x + col_w, yy + 4], fill=color)
        d.rectangle([x, yy, x + col_w, yy + row_h], outline=(200, 195, 180), width=1)
        d.text((x + 6, yy + 8), num, font=font(SERIF_B, 30), fill=RED)
        bw = pg.badge(badge, int(x + col_w - 66), int(yy + 8))
        d.text((x + 6, yy + 42), region, font=font(SANS_B, 9), fill=color)
        # title on one line, shrinking the font until it fits
        size = 13
        while size > 9 and d.textlength(title, font=font(SERIF_B, size)) > col_w - 12:
            size -= 1
        d.text((x + 6, yy + 54), title, font=font(SERIF_B, size), fill=INK)
        d.text((x + 6, yy + row_h - 12), deck, font=font(SANS, 8), fill=GRAY)
    return y + 3 * row_h + 6


# ------------------------------------------------- date check / briefs
def draw_datecheck(pg, y):
    d = pg.d
    box_h = 60
    d.rectangle([14, y, W - 14, y + box_h], fill=YELLOW_BOX,
                outline=(190, 170, 90), width=1)
    d.text((22, y + 4),
           "DATE CHECK \u2014 DELIBERATELY EXCLUDED: real stories, "
           "but NOT 29 November news",
           font=font(SANS_B, 11), fill=INK)
    yy = y + 20
    for left, right in DATECHECK:
        d.text((22, yy), "\u00d7 " + left, font=font(SANS, 9), fill=INK)
        d.text((W / 2 + 8, yy), "\u00d7 " + right, font=font(SANS, 9), fill=INK)
        yy += 12
    return y + box_h + 4


def draw_briefs(pg, y):
    d = pg.d
    col_w = (W - 28 - 32) / 3
    fnt_tag = font(SANS_B, 9)
    fnt_txt = font(SANS, 9)
    for col in range(3):
        x = 14 + col * (col_w + 16)
        yy = y
        for row in range(9):
            tag, text = BRIEFS[col * 9 + row]
            d.text((x, yy), tag, font=fnt_tag, fill=INK)
            tx = x + d.textlength(tag + " ", font=fnt_tag)
            d.text((tx, yy), text, font=fnt_txt, fill=INK)
            yy += 11
    return y + 9 * 11 + 2


def draw_footer(pg, y):
    d = pg.d
    left = ("HOW SURE:  OFFICIAL = confirmed by authorities  \u00b7  "
            "REPORTED = reported by news services  \u00b7  "
            "CLAIM = one side's claim, unverified")
    d.text((14, y), left, font=font(SANS, 8), fill=GRAY)
    right = "Sources: Focus Taiwan/CNA \u00b7 Reuters \u00b7 CNA \u00b7 Al Jazeera \u00b7 Adobe Analytics"
    d.text((W - 14 - d.textlength(right, font=font(SANS, 8)), y),
           right, font=font(SANS, 8), fill=GRAY)
    return y + 12


def build():
    pg = Page()
    draw_masthead(pg)
    y = draw_top_numbers(pg, 112)
    y = draw_headlines(pg, y + 4)
    y = draw_chart(pg, y + 4)
    y = draw_map_row(pg, y + 4)
    y = draw_regions(pg, y + 4)
    y = draw_panels(pg, y + 4)
    y = draw_datecheck(pg, y + 4)
    y = draw_briefs(pg, y + 4)
    draw_footer(pg, y + 2)
    pg.img.save("entry.png")
    print("wrote entry.png", pg.img.size)


if __name__ == "__main__":
    build()
