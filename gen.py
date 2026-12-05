#!/usr/bin/env python3
"""Plum Terrace Two - Friday 4 December 2026 front page, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
BG = (29, 11, 38)
PLUM = (91, 35, 72)
PLUM2 = (122, 47, 92)
CREAM = (247, 234, 217)
PAPER = (252, 246, 233)
INK = (36, 18, 40)
GOLD = (232, 163, 61)
TEAL = (42, 157, 143)
RED = (192, 57, 43)
GREY = (105, 88, 110)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
def bold(s): return F("DejaVuSans-Bold.ttf", s)
def reg(s): return F("DejaVuSans.ttf", s)
def serif(s): return F("DejaVuSerif-Bold.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# terrace steps behind everything: stepped plum bands rising to the right
for i, col in enumerate([(43, 18, 56), (56, 23, 66), (70, 29, 76), (84, 34, 86)]):
    y0 = 210 + i * 205
    d.polygon([(0, y0 + 120), (1024, y0 - 60), (1024, y0 + 40), (0, y0 + 220)], fill=col)
for i in range(9):  # step ticks on right edge
    y = 120 + i * 108
    d.rectangle([1006 - i * 4, y, 1024, y + 46], fill=GOLD if i % 3 == 0 else PLUM2)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text_block(x, y, text, font, width, fill, leading=None, max_lines=9):
    leading = leading or int(font.size * 1.22)
    for ln in wrap(text, font, width)[:max_lines]:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

# ---------- timeline strip (top) ----------
d.rectangle([0, 0, 1024, 38], fill=GOLD)
d.text((12, 8), "TIMELINE", font=bold(15), fill=INK)
d.line([(104, 30), (1008, 30)], fill=INK, width=2)
for cx in (150, 470, 790):
    d.ellipse([cx - 5, 25, cx + 5, 35], fill=RED, outline=INK)
d.text((164, 6), "1-2 DEC Papua riots", font=bold(13), fill=INK)
d.text((484, 6), "THU 3 DEC Sarov blast, disclosed Fri", font=bold(13), fill=INK)
d.text((804, 6), "FRI 4 DEC today", font=bold(13), fill=INK)

# ---------- world map (left) ----------
mx0, my0, mx1, my1 = 12, 48, 408, 220
d.rounded_rectangle([mx0, my0, mx1, my1], 10, fill=(34, 64, 60), outline=GOLD, width=3)
# schematic continents
land = (196, 214, 170)
d.polygon([(30, 78), (96, 62), (128, 84), (112, 122), (78, 128), (44, 112)], fill=land)          # N America
d.polygon([(96, 136), (128, 140), (122, 190), (102, 208), (90, 166)], fill=land)                  # S America
d.polygon([(176, 76), (214, 66), (228, 88), (206, 104), (182, 98)], fill=land)                    # Europe
d.polygon([(188, 112), (232, 108), (244, 150), (220, 196), (196, 168), (184, 136)], fill=land)    # Africa
d.polygon([(232, 70), (330, 58), (372, 84), (348, 118), (300, 126), (258, 104), (234, 92)], fill=land)  # Asia
d.polygon([(330, 158), (378, 152), (392, 184), (352, 198), (332, 182)], fill=land)                # Oceania
d.text((mx0 + 10, my0 + 6), "WORLD MAP - pins = story numbers", font=bold(12), fill=CREAM)
pins = [(66, 96, "7"), (196, 84, "6"), (252, 92, "2"), (268, 122, "5"), (238, 118, "4"),
        (286, 138, "8"), (344, 108, "11"), (386, 176, "1"), (252, 140, "13"), (330, 96, "12")]
for px, py, lab in pins:
    d.ellipse([px - 10, py - 10, px + 10, py + 10], fill=RED, outline=(255, 255, 255), width=2)
    tw = d.textlength(lab, font=bold(11))
    d.text((px - tw / 2, py - 7), lab, font=bold(11), fill=(255, 255, 255))
d.text((mx0 + 10, my1 - 22), "Papua 1 - Sarov 2 - Hormuz 5 - Gaza 4 - USA 7 - India 8", font=bold(11), fill=CREAM)

# ---------- masthead (top right) ----------
hx0, hy0, hx1, hy1 = 420, 48, 1000, 220
d.rounded_rectangle([hx0, hy0, hx1, hy1], 10, fill=CREAM, outline=GOLD, width=3)
d.text((hx0 + 22, hy0 + 8), "FRIDAY", font=serif(76), fill=PLUM)
d.text((hx0 + 24, hy0 + 92), "4 DECEMBER 2026", font=bold(42), fill=RED)
d.text((hx0 + 24, hy0 + 142), "THE WORLD IN ONE DAY - 41 STORIES - 13 LEADS", font=bold(16), fill=INK)

# ---------- mini scenes ----------
def scene(kind, x, y, s=56):
    """tiny pictogram in a s x 42 box at x,y"""
    if kind == "mountain":
        d.polygon([(x, y + 40), (x + 20, y + 8), (x + 34, y + 40)], fill=TEAL)
        d.polygon([(x + 22, y + 40), (x + 42, y + 14), (x + s, y + 40)], fill=PLUM2)
        d.ellipse([x + 24, y, x + 34, y + 10], fill=RED)
    elif kind == "blast":
        d.rectangle([x + 4, y + 24, x + 34, y + 42], fill=GREY)
        d.rectangle([x + 38, y + 14, x + 46, y + 42], fill=GREY)
        for dx, dy in [(18, 4), (30, 0), (8, 10), (42, 6)]:
            d.ellipse([x + dx, y + dy, x + dx + 12, y + dy + 12], fill=GOLD)
        d.polygon([(x + 16, y + 26), (x + 24, y + 8), (x + 32, y + 26)], fill=RED)
    elif kind == "tanker":
        d.polygon([(x + 2, y + 30), (x + s - 2, y + 30), (x + s - 10, y + 42), (x + 10, y + 42)], fill=INK)
        d.rectangle([x + 12, y + 20, x + 40, y + 30], fill=RED)
        d.rectangle([x + 42, y + 14, x + 50, y + 30], fill=GREY)
        d.polygon([(x + 20, y + 20), (x + 27, y + 2), (x + 34, y + 20)], fill=GOLD)
    elif kind == "drone":
        d.rectangle([x + 4, y + 28, x + 40, y + 42], fill=GREY)
        d.polygon([(x + 4, y + 28), (x + 22, y + 16), (x + 40, y + 28)], fill=PLUM2)
        d.ellipse([x + 38, y + 2, x + 50, y + 10], fill=INK)
        d.line([(x + 44, y + 10), (x + 30, y + 24)], fill=RED, width=3)
    elif kind == "tents":
        for i, c in enumerate([TEAL, GOLD, PLUM2]):
            bx = x + i * 19
            d.polygon([(bx, y + 42), (bx + 10, y + 18), (bx + 20, y + 42)], fill=c)
        d.line([(x, y + 34), (x + s, y + 30)], fill=(70, 130, 200), width=4)
    elif kind == "speech":
        d.rounded_rectangle([x + 2, y + 4, x + 34, y + 26], 6, fill=TEAL)
        d.rounded_rectangle([x + 24, y + 20, x + s, y + 42], 6, fill=RED)
        d.text((x + 8, y + 8), "?", font=bold(15), fill=(255, 255, 255))
        d.text((x + 36, y + 24), "!", font=bold(15), fill=(255, 255, 255))
    elif kind == "chart":
        d.line([(x + 4, y + 4), (x + 4, y + 42), (x + s, y + 42)], fill=INK, width=3)
        d.line([(x + 8, y + 14), (x + 24, y + 22), (x + 38, y + 34), (x + 52, y + 38)], fill=RED, width=4)
    elif kind == "bank":
        d.polygon([(x + 4, y + 16), (x + 28, y + 2), (x + 52, y + 16)], fill=GOLD)
        for i in range(4):
            d.rectangle([x + 8 + i * 13, y + 18, x + 14 + i * 13, y + 38], fill=GREY)
        d.rectangle([x + 2, y + 38, x + 54, y + 43], fill=INK)
    elif kind == "coin":
        d.ellipse([x + 10, y + 2, x + 48, y + 40], fill=GOLD, outline=INK, width=2)
        d.text((x + 21, y + 9), "B", font=bold(22), fill=INK)
        d.line([(x + 2, y + 8), (x + 54, y + 36)], fill=RED, width=3)
    elif kind == "chip":
        d.rectangle([x + 14, y + 8, x + 44, y + 38], fill=INK)
        d.rectangle([x + 22, y + 16, x + 36, y + 30], fill=TEAL)
        for i in range(4):
            d.line([(x + 18 + i * 8, y + 2), (x + 18 + i * 8, y + 8)], fill=GREY, width=3)
            d.line([(x + 18 + i * 8, y + 38), (x + 18 + i * 8, y + 44)], fill=GREY, width=3)
    elif kind == "gavel":
        d.rectangle([x + 8, y + 6, x + 36, y + 16], fill=(140, 90, 40))
        d.line([(x + 30, y + 14), (x + 50, y + 36)], fill=(140, 90, 40), width=6)
        d.rectangle([x + 4, y + 40, x + 44, y + 45], fill=INK)
    elif kind == "sub":
        d.ellipse([x + 2, y + 18, x + 54, y + 38], fill=INK)
        d.rectangle([x + 24, y + 8, x + 36, y + 20], fill=INK)
        d.line([(x, y + 44), (x + s, y + 44)], fill=(70, 130, 200), width=4)
    elif kind == "missile":
        d.line([(x + 4, y + 42), (x + 40, y + 8)], fill=RED, width=5)
        d.polygon([(x + 40, y + 2), (x + 52, y + 14), (x + 36, y + 16)], fill=GOLD)
        d.ellipse([x + 30, y + 18, x + 48, y + 34], fill=GOLD, outline=RED, width=2)

# ---------- terrace cards ----------
def card(x, y, w, h, num, kicker, head, body, src, kind, accent, head_size=17, body_size=12):
    d.rounded_rectangle([x, y, x + w, y + h], 9, fill=PAPER, outline=accent, width=3)
    d.rectangle([x, y, x + w, y + 7], fill=accent)
    d.ellipse([x + 8, y + 12, x + 36, y + 40], fill=accent)
    tw = d.textlength(str(num), font=bold(15))
    d.text((x + 22 - tw / 2, y + 17), str(num), font=bold(15), fill=(255, 255, 255))
    d.text((x + 42, y + 17), kicker, font=bold(11), fill=accent)
    scene(kind, x + w - 62, y + 10)
    yy = text_block(x + 10, y + 44, head, bold(head_size), w - 82, INK, leading=int(head_size * 1.18), max_lines=3)
    yy = max(yy, y + 44 + int(head_size * 1.18) * 2)
    yy = text_block(x + 10, yy + 1, body, reg(body_size), w - 20, (52, 38, 58), leading=12, max_lines=5)
    d.text((x + 10, y + h - 15), src, font=bold(10), fill=GREY)

# row A: three leads, stepped
card(12, 230, 344, 158, 1, "INDONESIA - PAPUA - OFFICIAL", "62 + 2 = 64 DEAD",
     "Police Fri: 62 killed in Papua + 2 in Kendari = 64; 69 injured, 11,111 displaced. Wamena 39 dead. Riots mainly 1-2 Dec.",
     "Reuters - AP", "mountain", RED, 21, 13)
card(364, 240, 324, 148, 2, "RUSSIA - SAROV - OFFICIAL", "5 DEAD AT NUCLEAR-ARMS SITE",
     "Thu night 3 Dec, disclosed Fri: powder charge exploded in conventional (non-nuclear) ammo plant. Fire out, radiation normal.",
     "Reuters - AP - no public threat", "blast", PLUM2, 19, 12)
card(696, 250, 304, 138, 5, "IRAN - HORMUZ - CLAIM", "IRGC: 3 TANKERS HIT MINES",
     "CLAIM Fri: 3 tankers hit mines overnight, burned - 2 N of Khasab, 1 nr Musandam.",
     "AP - Arab News - CLAIM, NOT verified", "tanker", RED, 18, 12)

# row B
row_b = [
    (3, "UKRAINE", "EXPLOSIVES PLANT HIT", "Kyiv: struck Sverdlov plant overnight into Fri; also 53rd GRAU Arsenal.", "Reuters - Ukraine Staff", "drone", TEAL),
    (4, "GAZA", "'DISASTER ZONES'", "Committee Fri urges move to higher ground. 22,500 tents hit (Thu).", "Anadolu - ANTARA", "tents", (38, 110, 160)),
    (6, "RUSSIA/UK/FR", "TRANSCRIPT ROW", "UK envoy Casey Fri: transcript fake. France summons Russian.", "Reuters - AP", "speech", PLUM2),
    (7, "USA JOBS", "PAYROLLS -6,000 IN NOV", "Out Fri: -6,000 vs +90,000 expected; jobless 4.1% to 4.0%.", "Reuters - BLS OFFICIAL", "chart", RED),
    (8, "INDIA RATES", "RBI +50bp TO 6.00%", "Fri: repo 5.50% to 6.00%, MPC 5-1. Inflation 6.09% > 6% cap.", "RBI - Reuters OFFICIAL", "bank", (180, 110, 20)),
]
for i, (num, kick, head, body, src, kind, acc) in enumerate(row_b):
    card(12 + i * 198, 398, 190, 128, num, kick, head, body, src, kind, acc, 13, 11)

# row C
row_c = [
    (9, "CRYPTO", "BITCOIN TESTS $50K", "Fri ~$51,100, lowest since Aug 2024. BTC ETFs -$715.6m Thu.", "CoinDesk - Reuters", "coin", (180, 110, 20)),
    (10, "OPENAI", "~$50BN, FLAT", "WSJ Fri: ~$50bn annualised to end-Nov, flat ~2 months.", "WSJ - Investopedia", "chip", TEAL),
    (11, "S. KOREA", "YOON: 30 TO 23 YEARS", "Seoul appeals Fri cuts Yoon term; Kim 23 yrs, Yeo 10.", "Reuters - Yonhap", "gavel", PLUM2),
    (12, "N. KOREA", "8,700-TON NUCLEAR SUB", "Intel Fri: exterior in final build; reactor unclear.", "Reuters - Yonhap", "sub", INK),
    (13, "SAUDI", "MISSILE STOPPED", "Defence Fri intercepts Houthi missile toward Riyadh.", "Al Jazeera - SPA", "missile", RED),
]
for i, (num, kick, head, body, src, kind, acc) in enumerate(row_c):
    card(12 + i * 198, 532, 190, 124, num, kick, head, body, src, kind, acc, 13, 11)

# ---------- ticker strip ----------
d.rectangle([0, 660, 1024, 690], fill=INK)
d.text((12, 666), "TICKER FRI:", font=bold(13), fill=GOLD)
d.text((108, 667), "BTC ~$51,100 tests $50k  |  Brent ~$93  |  Gold ~$3,735/oz  |  Sensex +429.57 to 83,796.94  |  STOXX 600 -0.25% to 654.91",
       font=bold(12), fill=CREAM)

# ---------- ALSO 14-41 (bottom) ----------
also = [
    "14 OECD lifts world growth f'cast: 3.2% 2026, 3.3% 2027-28 (Fri) - OECD/Reuters",
    "15 EU anti-subsidy duties Fri: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs - Reuters",
    "16 Mercosur leaders meet Montevideo Fri; Milei-Lula tension, trade talks row - Reuters",
    "17 Abby Choi ex-husband + 2 ex-in-laws guilty Fri, HK, life sentences - AP/BBC",
    "18 Ethiopia parliament Fri: amended constitution effective 8 Dec - Abay Times/Fana",
    "19 France/UK lead Paris conf. Fri, ~40 states, Russia 'shadow fleet' sanctions - Reuters",
    "20 Estonia FM warns Fri: would close Baltic Sea to Russia if it attacks EU/NATO - RND/DW",
    "21 Kyiv mayor Fri: day of mourning; city sometimes 700MW of 1,600MW needed - Reuters",
    "22 Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi - SANA/MEE",
    "23 Trump Fri: Putin not expected at G20 Florida 14-15 Dec; Russia sends senior official - AP",
    "24 John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m fine - Reuters/AP",
    "25 Japan weighs ~Y70tn ($439bn) 5-yr defence budget vs Y43tn plan; undecided - Reuters",
    "26 France Fri backs EU authorisation of Tesla assisted driving; vote 15 Dec - Reuters",
    "27 Six EU public banks plan defence infra funds, at least EUR500m, two funds, 2027 - Reuters",
    "28 Tesla starts assisted-driving upgrade rollout to some China models Fri - Reuters",
    "29 Kioxia files draft US listing Fri; buyback up to 25%, Y2.2tn - Reuters/Morningstar",
    "30 AirAsia Fri: mandatory carbon surcharge RM2-RM15 intl from 15 Jan - Reuters/AFP",
    "31 Sensex closes Fri +429.57 (+0.52%) 83,796.94; Nifty +50.40 to 25,698.90 - HBL",
    "32 Europe opens weaker Fri: STOXX 600 -0.25% to 654.91 08:00 GMT, after 6 up sessions - Reuters",
    "33 Brent ~$93, gold ~$3,735/oz Fri snapshot amid US-Iran tension - Moneycontrol/HBL",
    "34 Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 - BBC/F1i",
    "35 Real Madrid Fri extend captain Fede Valverde to 30 June 2031 - Real Madrid/Reuters",
    "36 Andhra chase 204/5 beat Punjab 203/8, first Syed Mushtaq Ali final Fri - IANS",
    "37 BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain v Sri Lanka - Reuters",
    "38 Captain Amarinder Singh quits BJP, returns to Congress Fri after 5 yrs - HBL",
    "39 Esther Wanja Muthoni back in Kenya Fri with baby; Saudi lashes verdict overturned 28 Nov - People Daily",
    "40 M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is., 10km deep - USGS",
    "41 Baroda beat Vidarbha by 7 wkts, 167/3 chase 162 Fri; final v Andhra Sun - Hollywoodbets",
]
d.text((12, 696), "ALSO FRIDAY - 28 MORE STORIES (14-41)", font=bold(15), fill=GOLD)
for i, item in enumerate(also):
    col, row = divmod(i, 7)
    x = 12 + col * 252
    y = 718 + row * 34
    d.rectangle([x, y, x + 244, y + 32], fill=(43, 18, 56), outline=(122, 47, 92))
    text_block(x + 5, y + 2, item, reg(9), 236, CREAM, leading=10, max_lines=3)

# ---------- DATE CHECK footer ----------
d.rectangle([0, 962, 1024, 1024], fill=CREAM)
d.text((12, 966), "DATE CHECK - NOT FRIDAY NEWS:", font=bold(13), fill=RED)
text_block(12, 986,
           "Thu 3 Dec: Kyiv mall strike (4 dead), Nepal 3,915 missing declared dead, WMO El Nino warning, Kim Jong Un ends China visit, UBS billionaires report, Europa Clipper flyby, 1-tanker Hormuz claim, Houthi debris injures 4, Gaza 22,500 tents announced. Wed 2 Dec: Khan Younis child drowned. Sources named on every story; CLAIM = unverified.",
           reg(11), 1000, INK, leading=14, max_lines=3)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
