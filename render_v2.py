#!/usr/bin/env python3
"""THE GLOBAL LEDGER v2 — Sunday, November 29, 2026. Renders entry.png (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (245, 239, 224)      # krim
NAVY = (21, 34, 62)
RED = (178, 34, 38)
INK = (32, 32, 32)
DOTC = (90, 90, 90)
LINEC = (150, 140, 120)

S = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(S + name, size)
serif_b = lambda s: F("DejaVuSerif-Bold.ttf", s)
serif = lambda s: F("DejaVuSerif.ttf", s)
sans_b = lambda s: F("DejaVuSans-Bold.ttf", s)
sans = lambda s: F("DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def ctext(x, y, s, f, c):
    w = d.textlength(s, font=f)
    d.text((x - w / 2, y), s, font=f, fill=c)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

M = 16  # margin

# ---------- masthead ----------
d.rectangle([0, 0, W, 8], fill=NAVY)
d.text((M, 14), "THE GLOBAL LEDGER", font=serif_b(52), fill=NAVY)
d.text((W - M - d.textlength("No. 215", font=serif(20)), 26), "No. 215", font=serif(20), fill=INK)
y = 76
d.line([M, y, W - M, y], fill=NAVY, width=2)
d.text((M, y + 4), "SUNDAY, NOVEMBER 29, 2026  ·  WORLD EDITION  ·  46 DATED STORIES  ·  13 REGIONS", font=sans_b(15), fill=RED)
y += 28
d.line([M, y, W - M, y], fill=NAVY, width=2)

# ---------- hero cards (3 across) ----------
def card(x0, y0, w_, h_, num, region, head, sub, icon, hero=False):
    d.rectangle([x0, y0, x0 + w_, y0 + h_], outline=NAVY, width=2)
    d.text((x0 + 8, y0 + 4), str(num), font=sans_b(14), fill=RED)
    d.text((x0 + 24, y0 + 6), region, font=sans_b(11), fill=RED)
    hl = wrap(head, serif_b(17), w_ - 18)[:2]
    ty = y0 + 22
    for ln in hl:
        d.text((x0 + 8, ty), ln, font=serif_b(17), fill=NAVY)
        ty += 21
    ty += 2
    if hero:
        icon(d, x0 + w_ // 2 - 34, ty)
        sy = y0 + h_ - 36
        for ln in wrap(sub, sans(12), w_ - 18)[:2]:
            d.text((x0 + 8, sy), ln, font=sans(12), fill=INK)
            sy += 16
    else:
        icon(d, x0 + 12, ty)
        sy = ty
        for ln in wrap(sub, sans(11), w_ - 78)[:3]:
            d.text((x0 + 58, sy), ln, font=sans(11), fill=INK)
            sy += 14

def hero_icon_boxiel(d, x, y):  # ballot box
    d.rectangle([x + 6, y + 14, x + 58, y + 52], fill=NAVY)
    d.rectangle([x + 22, y + 4, x + 42, y + 14], fill=RED)
    d.text((x + 12, y + 22), "186", font=sans_b(20), fill=(245, 239, 224))
def hero_icon_tanker(d, x, y):  # tanker + mine burst
    d.ellipse([x, y + 18, x + 62, y + 50], outline=NAVY, width=4)
    d.line([x + 10, y + 34, x + 52, y + 34], fill=NAVY, width=3)
    d.ellipse([x + 44, y + 6, x + 66, y + 28], fill=RED)
    d.line([x + 49, y + 11, x + 61, y + 23], fill=PAPER, width=3)
    d.line([x + 61, y + 11, x + 49, y + 23], fill=PAPER, width=3)
def hero_icon_ceasefire(d, x, y):  # crossed swords with dove bar
    d.line([x, y + 10, x + 66, y + 56], fill=NAVY, width=5)
    d.line([x + 66, y + 10, x, y + 56], fill=NAVY, width=5)
    d.line([x + 4, y + 33, x + 62, y + 33], fill=RED, width=7)

hy, hh, hw = 112, 150, 325
xs = [M, M + 331, M + 662]
card(xs[0], hy, hw, hh, 1, "SPAIN · ELECTION", "Spain's right wins 186 of 350", "PP+Vox absolute majority; Sánchez concedes and quits Socialist leadership.", hero_icon_boxiel, True)
card(xs[1], hy, hw, hh, 2, "IRAN · GULF", "Third tanker hit near Hormuz", "IRGC says 3 tankers struck mines in a day; tanker burns east of the strait.", hero_icon_tanker, True)
card(xs[2], hy, hw, hh, 3, "UKRAINE · WAR", "Zelensky offers front-line truce", "'Very big compromise'; Rubicon drone base hit in Berdiansk, 30+ killed.", hero_icon_ceasefire, True)

# ---------- 2x3 grid ----------
gy, gh, gw = 268, 100, 325
def grid_icon_ballot(d, x, y):
    d.ellipse([x, y + 4, x + 26, y + 30], outline=NAVY, width=3)
    d.line([x + 6, y + 17, x + 20, y + 17], fill=NAVY, width=3)
def grid_icon_rio(d, x, y):
    d.polygon([(x + 13, y + 2), (x + 26, y + 30), (x, y + 30)], fill=RED)
    d.line([x + 2, y + 30, x + 24, y + 30], fill=NAVY, width=4)
def grid_icon_virus(d, x, y):
    d.ellipse([x + 4, y + 4, x + 28, y + 28], fill=RED)
    for a in range(0, 360, 60):
        import math
        r = 18; cx, cy = x + 16, y + 16
        d.line([cx, cy, cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))], fill=RED, width=3)
def grid_icon_chart(d, x, y):
    d.line([x + 2, y + 28, x + 30, y + 4], fill=RED, width=4)
    d.line([x, y + 30, x + 32, y + 30], fill=NAVY, width=3)
    d.text((x + 4, y + 2), "-26%", font=sans_b(11), fill=RED)
def grid_icon_rocket(d, x, y):
    d.polygon([(x + 14, y), (x + 24, y + 16), (x + 24, y + 30), (x + 4, y + 30), (x + 4, y + 16)], fill=NAVY)
    d.polygon([(x + 4, y + 16), (x, y + 30), (x + 6, y + 28)], fill=RED)
    d.polygon([(x + 24, y + 16), (x + 28, y + 30), (x + 22, y + 28)], fill=RED)
def grid_icon_diet(d, x, y):
    d.rectangle([x + 2, y + 6, x + 30, y + 26], outline=NAVY, width=3)
    d.line([x + 8, y + 16, x + 24, y + 16], fill=RED, width=3)
    d.circle = None

grid = [
    (4, "TAIWAN", "Nuclear vote passes, 7.4M yes", "Voters scrap nuclear-free homeland policy; DPP doubles local wins.", grid_icon_ballot),
    (5, "YEMEN · SAUDI", "Houthis fire on Riyadh, refinery", "Pakistan to send troops to bolster Saudi defences, minister says.", grid_icon_rio),
    (6, "DR CONGO · EBOLA", "Ebola cases pass 12,000", "17th Ebola outbreak spreads across health zones in the east.", grid_icon_virus),
    (7, "MARKETS", "Nvidia's worst month", "Stock sheds 26% in November; $2.3tn tech rout deepens.", grid_icon_chart),
    (8, "SPACE", "Cygnus XL launched to ISS", "Falcon 9 lifts 4,990 kg of cargo on NG-25 resupply flight.", grid_icon_rocket),
    (9, "JAPAN", "Minister escapes censure by 4", "Seki survives motion as Takaichi's senate lobbying pays off.", grid_icon_diet),
]
for i, (num, reg, head, sub, icon) in enumerate(grid):
    r_, c_ = divmod(i, 3)
    card(xs[c_], gy + r_ * (gh + 8), gw, gh, num, reg, head, sub, icon)

# ---------- map ----------
my = 262 + 2 * (gh + 8) + 6  # ~468
d.text((M, my), "THE WORLD ON SUNDAY — pin numbers mark the stories", font=sans_b(13), fill=NAVY)
my += 20
# dotted world map rows (coarse bitmap)
rows = [
    "                                                            ",
    "    ####      ##### ###    ####### ####  ##        ####     ",
    "  ########    ###################### ######      #########  ",
    " #########   ######################### ######   ########### ",
    "  ########    ######   #####  #######  ####       ########  ",
    "   #####      ######    ####   #####   ###        ######    ",
    "    ###       #######   ####    ####            ## ####     ",
    "     ## #      ######    ###    ####            ######      ",
    "      ##        #####     ##     ###            #### ##     ",
    "               ##  ##      #     ##              ###        ",
    "               ##   ##      #    #                #         ",
    "                #    #      #                               ",
    "                    ##      #     #                         ",
]
pins = {1: (23, 5), 2: (27, 5), 3: (30, 3), 4: (45, 4), 5: (28, 8), 6: (36, 5), 7: (24, 8), 8: (9, 5), 9: (40, 4)}
# pin coords scaled later
cell = 7
ox, oy = M, my
px = []
for r_i, row in enumerate(rows):
    for c_i, ch in enumerate(row):
        if ch == "#":
            px.append((ox + c_i * cell, oy + r_i * cell))
for (x_, y_) in px:
    d.rectangle([x_, y_, x_ + 3, y_ + 3], fill=DOTC)
map_h = len(rows) * cell
# red pins
def place(num, c_i, r_i):
    x_, y_ = ox + c_i * cell - 4, oy + r_i * cell - 6
    d.ellipse([x_, y_, x_ + 16, y_ + 16], fill=RED, outline=PAPER, width=1)
    ctext(x_ + 8, y_ + 1, str(num), sans_b(11), PAPER)
for n, (c_i, r_i) in pins.items():
    place(n, c_i, r_i)
# legend right of map
lx = ox + 62 * cell + 4
regions = [("AMERICAS", "1 8 12"), ("EUROPE", "4 9 11"), ("MIDEAST", "2 5 6 10"), ("ASIA", "3 4 6 7"), ("AFRICA", "6 10"), ("OCEANIA", "12")]
d.text((lx, oy), "13 REGIONS", font=sans_b(12), fill=NAVY)
ly = oy + 18
for name, nums in regions:
    d.ellipse([lx, ly, lx + 10, ly + 10], fill=RED)
    d.text((lx + 14, ly - 2), name + "  " + nums, font=sans(11), fill=INK)
    ly += 14

# ---------- ALSO ----------
ay = my + map_h + 32
d.line([M, ay, W - M, ay], fill=NAVY, width=2)
d.text((M, ay + 4), "ALSO ON SUNDAY, NOVEMBER 29, 2026", font=sans_b(14), fill=NAVY)
ay += 24

also = [
    ("SPACE", "Falcon 9 launches Cygnus XL NG-25 to ISS"),
    ("US", "Black Friday record: $13.1bn spent online"),
    ("FED", "Core PCE hits 3.3%; January hike odds rise"),
    ("US", "Adobe sees Cyber Monday at $15.1bn"),
    ("UKRAINE", "Kyiv restricts reporting of strike damage"),
    ("RUSSIA", "Kremlin: next US-Ukraine-Russia talks soon"),
    ("UKRAINE", "Zelensky rejects deal that makes Ukraine pay"),
    ("EUROPE", "EU summit ends early; budget deal fails"),
    ("EUROPE", "€45bn Ukraine loan for 2027 still stalled"),
    ("GERMANY", "Berlin warns Ukraine on Baltic Sea strikes"),
    ("UK", "Energy operator issues power-use warning"),
    ("FRANCE", "S&P lowers outlook on sovereign rating"),
    ("TAIWAN", "KMT holds Taichung as final count lands"),
    ("JAPAN", "A-bomb survivors head to US treaty review"),
    ("CHINA", "Japan-China experts hold direct dialogue"),
    ("BANGLADESH", "Ousted-leader supporters hold rallies"),
    ("INDIA", "8.35M vote in Andhra panchayat polls"),
    ("INDIA", "Hazarika centenary finale in Delhi"),
    ("PHILIPPINES", "Malacañang lights 34-foot Christmas tree"),
    ("MYANMAR", "Junta airstrikes kill dozens in Rakhine"),
    ("KUWAIT", "Two Italians killed in drone strike"),
    ("IRAN", "Gas deal with Turkey extended to 2032"),
    ("ISRAEL", "Minister threatens to disarm 1M Gazans"),
    ("GAZA", "Strike kills two MSF workers at clinic"),
    ("YEMEN", "Saudi official: war can end 'tomorrow'"),
    ("SUDAN", "Army destroys 150 RSF vehicles in a week"),
    ("SUDAN", "Top commanders defect from RSF"),
    ("TURKEY", "Lira demand holds as reserves decline"),
    ("PERU", "Helicopter crash in VRAEM kills 8"),
    ("ECUADOR", "Niño floods kill 34; Peru on alert"),
    ("VENEZUELA", "Law jailing opponents 30 years to be repealed"),
    ("ARGENTINA", "Senate caps central-bank funding"),
    ("BOLIVIA", "Paz pitches Pacific-Atlantic corridors"),
    ("BRAZIL", "Lula apologises to FHC family"),
    ("AUSTRALIA", "Coalition wins Victoria in landslide"),
    ("HUNGARY", "Hunger to worsen in 16 countries — UN"),
    ("EU·CHINA", "Probe opens into aviation-fuel exports"),
]
assert len(also) == 37, len(also)
colw = (W - 2 * M - 20) // 2
fs_item, fs_num = sans(11.5), sans_b(11)
rowh = 15
import math
for i, (reg, txt) in enumerate(also):
    col = i // 19
    row = i % 19
    x0 = M + col * (colw + 20)
    y0 = ay + row * rowh
    d.text((x0, y0), str(10 + i), font=sans_b(10), fill=RED)
    d.text((x0 + 20, y0), reg, font=fs_num, fill=NAVY)
    d.text((x0 + 20 + d.textlength(reg + "  ", font=fs_num), y0), txt, font=fs_item, fill=INK)

# ---------- day in numbers ----------
ny = ay + 19 * rowh + 6
d.line([M, ny, W - M, ny], fill=NAVY, width=2)
d.text((M, ny + 4), "THE DAY IN NUMBERS", font=sans_b(13), fill=NAVY)
ny += 22
nums = [("186/350", "Spain's right-wing seats"), ("7.43M", "Taiwan yes votes"), ("30+", "killed at Rubicon base"), ("3", "tankers hit near Hormuz"),
        ("$13.1bn", "Black Friday online"), ("-26%", "Nvidia in November"), ("12,000", "Ebola cases in DR Congo"), ("4,990kg", "Cygnus XL cargo")]
step = (W - 2 * M) // len(nums)
for i, (big, small) in enumerate(nums):
    x0 = M + i * step
    d.text((x0, ny), big, font=serif_b(18), fill=RED)
    for j, ln in enumerate(wrap(small, sans(9), step - 8)[:2]):
        d.text((x0, ny + 22 + j * 11), ln, font=sans(9), fill=INK)

# ---------- footer ----------
fy = H - 18
d.line([M, fy - 4, W - M, fy - 4], fill=NAVY, width=1)
d.text((M, fy), "Sources: Reuters, AP, BBC, Al Jazeera, The Guardian, The Hindu, DW, ABC, UPI, NASA  ·  Compiled Sunday, November 29, 2026", font=sans(9), fill=INK)
d.text((W - M - d.textlength("THE GLOBAL LEDGER", font=sans_b(9)), fy), "THE GLOBAL LEDGER", font=sans_b(9), fill=NAVY)

img.save("/root/makefun/news-image-20261129/v2/entry.png")
print("saved", img.size)
