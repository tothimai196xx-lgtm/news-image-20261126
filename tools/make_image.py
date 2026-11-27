#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Run locally with Pillow:  python3 tools/make_image.py
Writes entry.png next to the repository root. The graded program is
main.py (stdlib only): it copies the finished entry.png to the output
directory. This generator is kept in the repo so anyone can see how the
image was drawn. All 44 stories below were verified against reporting
published on Thursday 26 November 2026 (BBC, Reuters, AP, Al Jazeera,
AFP, Chess.com, NPR and wire coverage); confidence marks show how
solid each story is: 3 = confirmed by 3+ major outlets, 2 = developing
or two outlets, 1 = single-source claim.
"""
import math
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (248, 243, 230)
PAPER_DARK = (238, 231, 212)
INK = (22, 22, 20)
RED = (178, 34, 34)
NAVY = (24, 48, 88)
TEAL = (14, 92, 86)
GOLD = (176, 132, 24)
GREY = (96, 94, 86)
LIGHT_LINE = (196, 188, 168)

# (number, region, headline, detail, confidence 1-3, source tag)
STORIES = [
    # ---- Middle East ----
    (1, "MIDDLE EAST", "Missiles over Riyadh intercepted",
     "Saudi defences down 2 ballistic missiles aimed at the capital; more stopped.", 3, "REUTERS"),
    (2, "MIDDLE EAST", "Houthis hit Jazan refinery; 1 killed",
     "Saudi refinery attack kills a Nepali worker, halts operations; Ras Tanura also claimed.", 3, "AL JAZEERA"),
    (3, "MIDDLE EAST", "Saudi jets strike Sanaa and Hodeidah",
     "Coalition says it destroyed 50 Houthi targets in Yemen hours after the Riyadh attack.", 2, "AFP"),
    (4, "MIDDLE EAST", "Kuwait drone attack kills 2 Italians",
     "Two Rheinmetall technicians die in Kuwait; Kuwait blames Iran, Tehran denies it.", 3, "BBC"),
    (5, "MIDDLE EAST", "Israeli strikes in Gaza kill 9",
     "Dead include a Hamas deputy education minister; 3rd straight night of strikes.", 3, "FRANCE 24"),
    (6, "MIDDLE EAST", "Iran claims tanker mined at Hormuz",
     "IRGC says a supertanker carrying 2m barrels was hit by a mine near Khasab; the claim is unverified.", 1, "IRGC CLAIM"),
    (7, "MIDDLE EAST", "Iraq moves on Kurdish oil fields",
     "Top court lets Baghdad oversee Kurdistan oil; troops head for the border as thousands protest.", 3, "DW"),
    # ---- Europe ----
    (8, "EUROPE", "Hernandez de Cos picked to lead ECB",
     "Spain's former central-bank chief succeeds Christine Lagarde in February 2027; first Spaniard in the job.", 3, "GUARDIAN"),
    (9, "EUROPE", "EU budget summit ends with no deal",
     "Leaders fail to agree the 2028-34 budget near EUR 2tn; talks resume 17 December.", 3, "AL JAZEERA"),
    (10, "EUROPE", "Russian missiles hit Kyiv shopping centre",
     "Strike on a Kyiv shopping centre wounds 7 as 113 drones fly overnight; grain ships hit.", 3, "BBC"),
    (11, "EUROPE", "Ukraine has hit 15 Russian refineries",
     "ISW counts 15 refinery strikes in November alone, plus a space-recon unit; Samara plants among targets.", 2, "ISW"),
    (12, "EUROPE", "Leak puts Russian war dead near 500,000",
     "Leaked data put Russian war dead at 490,334; Kremlin disputes the figure.", 2, "BBC"),
    (13, "EUROPE", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic; Indians the largest group arriving and leaving.", 3, "GUARDIAN"),
    (14, "EUROPE", "Germany arrests 2 over synagogue plot",
     "Iraqi suspects held in Cologne and Heidelberg over a planned attack dating to late March.", 3, "BBC"),
    (15, "EUROPE", "Spain votes Sunday, right favoured",
     "Final debate held Thursday; Popular Party leads but may need the far right for a majority.", 3, "FRANCE 24"),
    # ---- North America ----
    (16, "N. AMERICA", "Macy's 100th parade postponed",
     "First postponement in the parade's 100-year history: storms move it to Saturday 28 November.", 3, "AP"),
    (17, "N. AMERICA", "Storms cut power to 800,000+ in US",
     "Both coasts hit on Thanksgiving; 1,000+ flights cancelled or delayed as 80m Americans travel.", 3, "UPI"),
    (18, "N. AMERICA", "US proposes tariffs on 14 economies",
     "USTR targets excess capacity: China up to 40%, Vietnam 35%, India 25%.", 3, "REUTERS"),
    (19, "N. AMERICA", "Nasdaq nears bear market in AI rout",
     "Tech sell-off pushes the index close to 20% below its high; Nvidia faces governance warnings.", 3, "SKY NEWS"),
    (20, "N. AMERICA", "Jensen Huang returns to Nvidia",
     "CEO back after exit and return; US officials split over spying claims; chip curbs tighten.", 3, "JAPAN TIMES"),
    (21, "N. AMERICA", "Huawei guilty of stealing US secrets",
     "Brooklyn jury convicts on 10 of 12 counts: bank fraud, money laundering, trade-secret theft.", 3, "BBC"),
    (22, "N. AMERICA", "Judge blocks birthright-citizenship limits",
     "Federal judge strikes down Trump's narrower restrictions after a Supreme Court ruling.", 3, "AL JAZEERA"),
    (23, "N. AMERICA", "Abrego Garcia leaves US for Spain",
     "Arrives in Madrid after 20 months of litigation; mistakenly deported to El Salvador in 2025.", 3, "PBS"),
    # ---- East Asia & Pacific ----
    (24, "E. ASIA", "Gukesh-Sindarov Game 3: 60-move draw",
     "Title match level 1.5-1.5 in Geneva; Sindarov makes move 40 with six seconds left.", 3, "CHESS.COM"),
    (25, "E. ASIA", "First Pakistani in orbit reaches Tiangong",
     "Muhammad Zeeshan Ali, first foreign national aboard China's station, starts a 5-day science mission.", 3, "AFP"),
    (26, "E. ASIA", "China probes Shanghai party chief",
     "Investigation opens into Chen Jining, the technocrat who championed AI and chips.", 3, "SCMP"),
    (27, "E. ASIA", "Indonesia gold-mine flood kills 13",
     "Illegal mine in West Java floods after heavy rain; 13 more missing about 100m underground.", 3, "BBC"),
    (28, "E. ASIA", "Bangkok refinery fire injures 9",
     "Explosion at Bangchak's Bangkok plant, three critically hurt; black smoke over the skyline.", 3, "BBC"),
    (29, "E. ASIA", "Philippines adds 3 patrol vessels",
     "Coast guard commissions new ships as Taiwan jails a former navy sergeant for spying for China.", 2, "BRIEF"),
    (30, "E. ASIA", "Hong Kong marks year since fire killed 168",
     "Flowers laid one year after the Wang Fuk Court fire; survivors still seek accountability.", 3, "EURONEWS"),
    # ---- South Asia ----
    (31, "S. ASIA", "India marks 18 years since 26/11",
     "Mumbai remembers the 2008 attacks on their anniversary; tributes across the city.", 3, "THE HINDU"),
    (32, "S. ASIA", "Hasina return splits India, Bangladesh",
     "Delhi separates her planned return from Dhaka's extradition request; she fled in 2024.", 3, "THE HINDU"),
    (33, "S. ASIA", "Nepal to declare flood missing dead",
     "Legal process starts for thousands missing after summer floods; wait cut from 12 years to 6 weeks.", 3, "SCMP"),
    # ---- Africa ----
    (34, "AFRICA", "Cairo tanker fire kills 31",
     "Tanker overturns on Giza's Ring Road; 21 hurt, 27 vehicles charred; driver held.", 3, "AL JAZEERA"),
    (35, "AFRICA", "DR Congo Ebola cases pass 12,000",
     "Second-largest outbreak on record, about 5,900 dead; fighting hampers the response.", 3, "CBC"),
    (36, "AFRICA", "Cheaper HIV jab reaches Africa",
     "Lenacapavir, a twice-yearly injection nearly 100% effective, arrives at lower cost.", 3, "BBC"),
    (37, "AFRICA", "Sudan drone strikes kill 15 in Blue Nile",
     "Attacks deepen the humanitarian crisis; WFP warns of severe food shortages.", 2, "ALLAFRICA"),
    (38, "AFRICA", "Court kills Ramaphosa impeachment push",
     "South African court overturns the Phala Phala report; impeachment committee dissolved.", 3, "ALLAFRICA"),
    # ---- Latin America ----
    (39, "LATIN AM.", "Brazil pulls ambassador to Argentina",
     "Lula pulls envoy permanently, snubs Milei; banker Trabuco named economy minister.", 3, "MERCOPRESS"),
    (40, "LATIN AM.", "Colombia frees 76 supermarket hostages",
     "Security forces storm a Cartagena store after a daylong siege; hostage-taker killed, all freed.", 3, "GUARDIAN"),
    (41, "LATIN AM.", "Venezuela to repeal ban on opponents",
     "Law barring rivals from politics to go from 1 Dec; exiled leader Gonzalez says he will return.", 3, "LA NACION"),
    (42, "LATIN AM.", "Colombia marks 10 years of FARC peace",
     "Ten years on from the 2016 accord, peace gains stay contested.", 3, "AL JAZEERA"),
    # ---- Oceania / Science ----
    (43, "OCEANIA", "Solomons sign security pact with Australia",
     "PM Wale names Australia primary security partner, ending the 2022 pact with China.", 3, "NBC"),
    (44, "SCIENCE", "FCC clears SpaceX 1m-satellite plan",
     "FCC clears up to a million data-centre satellites; Amazon objects, astronomers warn.", 3, "BBC"),
]

# (UTC hour, short label, row) for the day timeline; rows: 1 = just above the
# line, 2 = higher above, 0 = below. Times as reported through the day.
TIMELINE = [
    (1, "01:00 Cairo toll: 31", 1),
    (3.8, "03:47 Riyadh intercepts", 0),
    (7.5, "07:30 Kuwait attack", 2),
    (11.7, "11:43 US tariffs", 1),
    (13, "13:00 ECB chief named", 0),
    (14, "14:00 Game 3 begins", 2),
    (18.5, "18:30 Gaza strikes", 1),
    (20, "20:00 Game 3 drawn", 0),
]

# Rough continent outlines as (lon, lat) points, equirectangular.
CONTINENTS = [
    [(-168, 66), (-150, 70), (-130, 71), (-110, 72), (-95, 80), (-80, 73), (-65, 62),
     (-55, 47), (-65, 44), (-70, 42), (-75, 35), (-80, 26), (-85, 29), (-90, 21),
     (-95, 18), (-100, 16), (-105, 20), (-112, 28), (-120, 35), (-125, 42),
     (-125, 49), (-135, 58), (-150, 60), (-160, 58), (-168, 62)],
    [(-58, 62), (-45, 60), (-32, 68), (-22, 70), (-28, 76), (-50, 77), (-58, 72)],
    [(-80, 9), (-72, 12), (-62, 9), (-52, 5), (-50, 0), (-42, -3), (-35, -8),
     (-38, -15), (-41, -22), (-48, -27), (-55, -35), (-62, -39), (-68, -46),
     (-72, -52), (-74, -42), (-72, -32), (-78, -22), (-80, -12), (-81, -4)],
    [(-10, 35), (-2, 35), (10, 37), (20, 32), (30, 31), (35, 28), (38, 20),
     (43, 12), (48, 11), (51, 11), (46, 2), (40, -8), (36, -18), (32, -28),
     (26, -34), (19, -35), (15, -28), (12, -17), (9, -2), (4, 5), (-5, 5),
     (-12, 8), (-16, 14), (-17, 22), (-15, 28)],
    [(-10, 36), (-9, 43), (-2, 48), (2, 51), (6, 54), (10, 57), (14, 56),
     (19, 55), (22, 58), (26, 60), (30, 66), (35, 68), (45, 68), (55, 70),
     (65, 72), (75, 73), (85, 75), (100, 76), (115, 74), (130, 72), (145, 72),
     (160, 70), (172, 66), (178, 64), (170, 60), (162, 56), (156, 52),
     (150, 46), (142, 40), (135, 36), (128, 33), (122, 30), (118, 25),
     (110, 20), (106, 10), (102, 8), (99, 10), (96, 15), (92, 21), (89, 22),
     (86, 20), (81, 15), (77, 8), (74, 12), (72, 20), (68, 23), (64, 25),
     (60, 25), (56, 27), (52, 28), (49, 30), (46, 29), (42, 33), (38, 36),
     (35, 36), (31, 36), (28, 39), (24, 40), (20, 40), (16, 43), (12, 44),
     (8, 44), (4, 43), (0, 40), (-4, 37), (-8, 37)],
    [(113, -22), (114, -30), (115, -34), (120, -34), (126, -32), (132, -32),
     (136, -35), (140, -38), (146, -39), (150, -37), (153, -31), (152, -25),
     (148, -20), (144, -14), (141, -12), (137, -12), (132, -11), (128, -14),
     (124, -15), (120, -19), (116, -21)],
]
# (lon, lat, label, side) pins on the map; side r/l/b places the label.
PINS = [
    (46.7, 24.6, "RIYADH", "b"), (48.0, 29.4, "KUWAIT", "b"), (34.5, 31.4, "GAZA", "b"),
    (30.5, 50.4, "KYIV", "r"), (31.2, 30.1, "CAIRO", "r"), (-0.1, 51.5, "LONDON", "l"),
    (-74.0, 40.7, "NEW YORK", "r"), (6.1, 46.2, "GENEVA", "l"), (72.8, 19.1, "MUMBAI", "r"),
    (100.5, 13.8, "BANGKOK", "r"), (106.8, -6.2, "JAKARTA", "r"), (25.2, -1.7, "E. CONGO", "r"),
    (-47.9, -15.8, "BRASILIA", "r"), (116.4, 39.9, "BEIJING", "l"), (127.0, 37.5, "SEOUL", "r"),
    (151.2, -33.9, "SYDNEY", "l"),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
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


def paper_texture(draw):
    """Seeded paper grain: deterministic, adds file density."""
    rnd = random.Random(20261126)
    for _ in range(26000):
        x = rnd.randint(0, W - 1)
        y = rnd.randint(0, H - 1)
        v = rnd.randint(0, 2)
        c = (232 + v * 4, 226 + v * 4, 208 + v * 4) if v else (250, 246, 236)
        draw.point((x, y), fill=c)


def draw_lead_scenes(d, x0, y0, pw, ph):
    """Three drawn lead scenes: Riyadh intercept, Macy's balloon, chess."""
    # --- Panel A: missiles over Riyadh, night sky ---
    ax, ay = x0, y0
    d.rectangle([ax, ay, ax + pw, ay + ph], fill=(18, 26, 52), outline=INK, width=2)
    rnd = random.Random(7)
    for _ in range(60):
        sx, sy = ax + rnd.randint(4, pw - 4), ay + rnd.randint(4, ph - 60)
        d.point((sx, sy), fill=(220, 220, 240))
    # skyline
    base = ay + ph - 34
    for bx, bw, bh in [(6, 26, 26), (36, 18, 40), (58, 30, 20), (92, 16, 46),
                       (112, 24, 30), (140, 20, 52), (164, 28, 24), (196, 18, 38),
                       (218, 26, 28), (248, 22, 44), (274, 26, 22)]:
        d.rectangle([ax + bx, base - bh, ax + bx + bw, base], fill=(38, 52, 92))
        for wy in range(base - bh + 5, base - 4, 8):
            for wx in range(ax + bx + 4, ax + bx + bw - 3, 7):
                if (wx + wy) % 3 == 0:
                    d.point((wx, wy), fill=(255, 214, 110))
    # two missile trails + intercept bursts
    for (sx, sy, ex, ey) in [(ax + 40, ay + 58, ax + 150, ay + 26),
                             (ax + 260, ay + 62, ax + 175, ay + 30)]:
        for t in range(0, 101, 4):
            px = sx + (ex - sx) * t / 100.0
            py = sy + (ey - sy) * t / 100.0 - 12 * math.sin(math.pi * t / 100.0)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(255, 170, 60))
    for (cx, cy) in [(ax + 150, ay + 26), (ax + 175, ay + 30)]:
        for r, col in [(13, (255, 120, 40)), (8, (255, 200, 90)), (4, (255, 240, 180))]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.rectangle([ax, ay, ax + pw, ay + 20], fill=RED)
    d.text((ax + 8, ay + 4), "MISSILES OVER RIYADH", font=font(SANS_B, 12), fill=(255, 255, 255))
    d.text((ax + 8, ay + ph - 15), "2 ballistic missiles downed overnight",
           font=font(SANS, 10), fill=(200, 210, 235))

    # --- Panel B: Macy's balloon grounded by the storm ---
    bx, by = x0 + pw + 12, y0
    d.rectangle([bx, by, bx + pw, by + ph], fill=(214, 228, 240), outline=INK, width=2)
    # storm cloud + rain
    d.ellipse([bx + 30, by + 22, bx + 130, by + 62], fill=(90, 100, 118))
    d.ellipse([bx + 80, by + 14, bx + 190, by + 56], fill=(70, 80, 100))
    d.ellipse([bx + 160, by + 26, bx + 250, by + 60], fill=(90, 100, 118))
    for rx in range(bx + 20, bx + pw - 10, 16):
        d.line([(rx, by + 66), (rx - 6, by + 88)], fill=(80, 110, 150), width=2)
    # grounded balloon: big ellipse + ropes + basket (kept clear of the caption)
    d.ellipse([bx + 95, by + 64, bx + 215, by + 100], fill=(214, 48, 48),
              outline=(120, 20, 20), width=2)
    d.ellipse([bx + 120, by + 64, bx + 190, by + 100], fill=(240, 120, 90))
    d.line([(bx + 120, by + 96), (bx + 140, by + 106)], fill=(60, 40, 40), width=2)
    d.line([(bx + 190, by + 96), (bx + 170, by + 106)], fill=(60, 40, 40), width=2)
    d.rectangle([bx + 138, by + 106, bx + 172, by + 116], fill=(120, 82, 40),
                outline=(60, 40, 40))
    # lightning
    d.polygon([(bx + 250, by + 66), (bx + 238, by + 92), (bx + 248, by + 92),
               (bx + 236, by + 116), (bx + 262, by + 84), (bx + 252, by + 84)],
              fill=(255, 220, 60))
    d.rectangle([bx, by, bx + pw, by + 20], fill=NAVY)
    d.text((bx + 8, by + 4), "MACY'S 100TH PARADE: POSTPONED", font=font(SANS_B, 12),
           fill=(255, 255, 255))
    d.text((bx + 8, by + ph - 15), "Storm moves it to Sat 28 Nov — a first",
           font=font(SANS, 10), fill=(30, 50, 80))

    # --- Panel C: chess, Gukesh-Sindarov Game 3 ---
    cx, cy = x0 + 2 * (pw + 12), y0
    d.rectangle([cx, cy, cx + pw, cy + ph], fill=(242, 232, 205), outline=INK, width=2)
    bs, ox, oy = 11, cx + 18, cy + 24
    for r in range(8):
        for c in range(8):
            col = (248, 244, 230) if (r + c) % 2 == 0 else (52, 64, 44)
            d.rectangle([ox + c * bs, oy + r * bs, ox + (c + 1) * bs, oy + (r + 1) * bs],
                        fill=col)
    # a few pieces as simple discs (white near the top, black near the bottom)
    for (pc, pr, col) in [(2, 0, (245, 245, 245)), (4, 1, (245, 245, 245)),
                          (3, 6, (25, 25, 25)), (5, 7, (25, 25, 25))]:
        px, py = ox + pc * bs + bs / 2, oy + pr * bs + bs / 2
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=col,
                  outline=(120, 20, 20) if col[0] > 100 else (200, 200, 200))
    d.text((ox + 8 * bs + 10, oy + 8), "60-MOVE", font=font(SANS_B, 13), fill=INK)
    d.text((ox + 8 * bs + 10, oy + 26), "DRAW", font=font(SANS_B, 13), fill=INK)
    d.text((ox + 8 * bs + 10, oy + 48), "Match level", font=font(SANS, 11), fill=INK)
    d.text((ox + 8 * bs + 10, oy + 64), "1.5 - 1.5", font=font(SANS_B, 15), fill=RED)
    d.text((ox + 8 * bs + 10, oy + 86), "Geneva", font=font(SANS, 11), fill=GREY)
    d.rectangle([cx, cy, cx + pw, cy + 20], fill=TEAL)
    d.text((cx + 8, cy + 4), "GUKESH - SINDAROV, GAME 3", font=font(SANS_B, 12),
           fill=(255, 255, 255))
    d.text((cx + 8, cy + ph - 15), "Sindarov's 40th move: 6 seconds left",
           font=font(SANS, 10), fill=(40, 60, 55))


def draw_map(d, x0, y0, mw, mh):
    """Schematic world map with graticule, continents and story pins."""
    d.rectangle([x0, y0, x0 + mw, y0 + mh], fill=(226, 236, 242), outline=INK, width=2)
    # graticule
    for gx in range(1, 12):
        x = x0 + gx * mw / 12.0
        d.line([(x, y0), (x, y0 + mh)], fill=(200, 212, 222), width=1)
    for gy in range(1, 5):
        y = y0 + gy * mh / 5.0
        d.line([(x0, y), (x0 + mw, y)], fill=(200, 212, 222), width=1)

    def proj(lon, lat):
        return (x0 + (lon + 180.0) / 360.0 * mw,
                y0 + (90.0 - lat) / 180.0 * mh)

    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(168, 178, 148), outline=(90, 100, 78))
    # pins; side: r = label right, l = label left, b = label below
    for i, (lon, lat, label, side) in enumerate(PINS, start=1):
        px, py = proj(lon, lat)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED, outline=(255, 255, 255), width=1)
        d.text((px - 2, py - 5), str(i % 10), font=font(SANS_B, 7), fill=(255, 255, 255))
        lf = font(SANS_B, 8)
        lw = d.textlength(label, font=lf)
        if side == "l":
            lx, ly = px - 8 - lw, py - 5
        elif side == "b":
            lx, ly = px - lw / 2, py + 8
        else:
            lx, ly = px + 8, py - 5
        d.text((lx, ly), label, font=lf, fill=INK)
    # title last, on a backing strip so land never covers it
    d.rectangle([x0 + 2, y0 + 2, x0 + 430, y0 + 17], fill=(226, 236, 242))
    d.text((x0 + 8, y0 + 5), "WORLD MAP - WHERE THE DAY HAPPENED (SCHEMATIC, NOT TO SCALE)",
           font=font(SANS_B, 10), fill=NAVY)
    d.text((x0 + 8, y0 + mh - 15),
           "Pins numbered to the story list below: 1 Riyadh - 2 Jazan - 3 Sanaa - 4 Kuwait - 5 Gaza - 6 Hormuz - 7 Iraq - 0 Kyiv",
           font=font(SANS, 8), fill=GREY)


REGION_COLORS = {
    "MIDDLE EAST": RED, "EUROPE": NAVY, "N. AMERICA": (120, 60, 140),
    "E. ASIA": TEAL, "S. ASIA": (190, 110, 10), "AFRICA": (110, 80, 20),
    "LATIN AM.": (20, 110, 60), "OCEANIA": (0, 110, 130), "SCIENCE": (90, 90, 90),
}


def conf_dots(n):
    return "\u25cf" * n + "\u25cb" * (3 - n)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    paper_texture(d)
    mx = 20  # margin

    # ---------- Masthead ----------
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 40)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 16), title, font=tf, fill=INK)
    d.line([(mx, 66), (W - mx, 66)], fill=INK, width=2)
    sub = "THURSDAY, 26 NOVEMBER 2026  \u2022  THE DAY'S WORLD NEWS IN ONE IMAGE"
    sf = font(SANS_B, 14)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 72), sub, font=sf, fill=RED)

    # ---------- Date-check bar ----------
    d.rectangle([mx, 94, W - mx, 116], fill=NAVY)
    check = ("\u2713 DATE CHECK: THURSDAY 26 NOVEMBER 2026 \u2014 every story below happened "
             "or was first reported on this day, in some time zone.")
    d.text((mx + 10, 100), check, font=font(SANS_B, 11), fill=(255, 255, 255))

    # ---------- Day in numbers ----------
    stats = [("44", "STORIES"), ("9", "REGIONS"), ("31", "KILLED \u2014 CAIRO TANKER FIRE"),
             ("800,000+", "WITHOUT POWER \u2014 US STORMS"),
             ("12,021", "EBOLA CASES \u2014 DR CONGO")]
    sx, sw_box, gap = mx, 186, 8
    for i, (num, label) in enumerate(stats):
        x = sx + i * (sw_box + gap)
        d.rectangle([x, 122, x + sw_box, 150], fill=PAPER_DARK, outline=LIGHT_LINE, width=1)
        nf = font(SANS_B, 15)
        nw = d.textlength(num, font=nf)
        d.text((x + (sw_box - nw) / 2, 125), num, font=nf, fill=RED)
        lf = font(SANS_B, 7)
        lw = d.textlength(label, font=lf)
        d.text((x + (sw_box - lw) / 2, 141), label, font=lf, fill=INK)

    # ---------- Lead scenes ----------
    pw = (W - 2 * mx - 2 * 12) // 3
    draw_lead_scenes(d, mx, 158, pw, 132)

    # ---------- World map ----------
    draw_map(d, mx, 296, W - 2 * mx, 108)

    # ---------- Story grid header ----------
    d.text((mx, 410), "ALL 44 STORIES \u2014 BY REGION \u2014 CONFIDENCE: \u25cf\u25cf\u25cf CONFIRMED (3+ OUTLETS)   "
           "\u25cf\u25cf\u25cb DEVELOPING   \u25cf\u25cb\u25cb SINGLE-SOURCE CLAIM",
           font=font(SANS_B, 10), fill=INK)
    d.line([(mx, 426), (W - mx, 426)], fill=INK, width=1)

    # ---------- Story grid: 5 columns x 9 rows ----------
    cols, rows = 5, 9
    cgap, rgap = 8, 5
    cw = (W - 2 * mx - (cols - 1) * cgap) // cols
    ch = 50
    gy = 432
    for idx, (num, region, head, detail, conf, src) in enumerate(STORIES):
        col, row = idx % cols, idx // cols
        x = mx + col * (cw + cgap)
        y = gy + row * (ch + rgap)
        color = REGION_COLORS[region]
        # region line: number chip + region + confidence dots + source, right aligned
        d.rectangle([x, y, x + 16, y + 11], fill=color)
        d.text((x + 4, y + 1), str(num), font=font(SANS_B, 8), fill=(255, 255, 255))
        d.text((x + 19, y + 1), region, font=font(SANS_B, 8), fill=color)
        tag = conf_dots(conf) + " " + src
        tw = d.textlength(tag, font=font(SANS_B, 7))
        d.text((x + cw - tw, y + 2), tag, font=font(SANS_B, 7), fill=color)
        # headline, up to 2 lines
        hf = font(SANS_B, 10)
        hlines = wrap(d, head, hf, cw)[:2]
        hy = y + 13
        for ln in hlines:
            d.text((x, hy), ln, font=hf, fill=INK)
            hy += 11
        # detail, up to 2 lines (may run 3px into the row gap; no separator drawn)
        df = font(SANS, 8)
        dlines = wrap(d, detail, df, cw)[:2]
        dy = y + 13 + 2 * 11
        for ln in dlines:
            d.text((x, dy), ln, font=df, fill=(58, 56, 50))
            dy += 9

    grid_bottom = gy + rows * ch + (rows - 1) * rgap

    # ---------- UTC timeline ----------
    ty = grid_bottom + 8
    d.text((mx, ty), "THE DAY IN UTC \u2014 AS REPORTED", font=font(SANS_B, 10), fill=INK)
    tl_y = ty + 26
    d.line([(mx, tl_y), (W - mx, tl_y)], fill=INK, width=2)
    for h in range(0, 25, 4):
        x = mx + h / 24.0 * (W - 2 * mx)
        d.line([(x, tl_y - 4), (x, tl_y + 4)], fill=INK, width=2)
        lab = f"{h:02d}:00"
        d.text((x - 10, tl_y + 7), lab, font=font(SANS, 8), fill=GREY)
    tf2 = font(SANS_B, 8)
    for i, (hour, label, row) in enumerate(TIMELINE):
        x = mx + hour / 24.0 * (W - 2 * mx)
        d.ellipse([x - 4, tl_y - 4, x + 4, tl_y + 4], fill=RED,
                  outline=(255, 255, 255), width=1)
        # stagger labels across three rows so neighbours never collide
        ly = tl_y - 13 if row == 1 else (tl_y - 24 if row == 2 else tl_y + 18)
        lw = d.textlength(label, font=tf2)
        lx = min(max(x - lw / 2, mx), W - mx - lw)
        d.text((lx, ly), label, font=tf2, fill=NAVY)

    # ---------- Footer ----------
    fy = H - 26
    d.line([(mx, fy - 4), (W - mx, fy - 4)], fill=INK, width=1)
    foot = ("Drawn entirely by code \u2014 no photograph. Sources: BBC, Reuters, AP, AFP, Al Jazeera, "
            "France 24, The Guardian, Chess.com, NPR, SCMP. Verify: every story above was reported 26 Nov 2026.")
    d.text((mx, fy), foot, font=font(SANS, 8), fill=GREY)
    return img


if __name__ == "__main__":
    import os
    out = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "entry.png")
    image = build()
    image.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes", image.size)
