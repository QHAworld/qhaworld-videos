"""Reusable backgrounds + characters for Ahmed ki Kahani."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import art
from art import Canvas, LW, LH, hills, tree, mud_house, person, face, cloud, birds, SKIN, HAIR

WEAR = {
    "ahmed_kameez": dict(shirt=(250, 250, 250), trousers=(250, 250, 250)),
    "ahmed_uniform": dict(shirt=(250, 250, 250), trousers=(40, 70, 130)),
    "ahmed_casual": dict(shirt=(90, 150, 210), trousers=(70, 110, 170)),
    "father": dict(shirt=(236, 232, 220), trousers=(220, 214, 200), beard=True),
    "mother": dict(shirt=(176, 56, 74), trousers=(150, 40, 60), female=True, dupatta=(232, 160, 60)),
    "teacher": dict(shirt=(120, 110, 100), trousers=(90, 84, 76), beard=True),
    "friend": dict(shirt=(110, 160, 90), trousers=(80, 110, 70)),
    "clerk": dict(shirt=(84, 104, 140), trousers=(60, 66, 84)),
    "groom": dict(shirt=(236, 214, 150), trousers=(250, 250, 250)),
    "bride": dict(shirt=(190, 30, 50), trousers=(160, 24, 44), female=True, dupatta=(214, 40, 60)),
    "kid": dict(shirt=(250, 250, 250), trousers=(40, 70, 130)),
    "ahmed_site": dict(shirt=(90, 150, 210), trousers=(70, 110, 170), cap=(250, 196, 40)),
    "engineer": dict(shirt=(230, 120, 50), trousers=(70, 80, 96), cap=(250, 250, 250), beard=True),
    "boss": dict(shirt=(60, 70, 90), trousers=(50, 56, 70)),
    "partner": dict(shirt=(40, 46, 60), trousers=(36, 40, 52), beard=True),
    "ahmed_ihram": dict(shirt=(252, 252, 250), trousers=(252, 252, 250)),
    "father_ihram": dict(shirt=(252, 252, 250), trousers=(252, 252, 250), beard=True),
    "mother_umrah": dict(shirt=(245, 245, 240), trousers=(230, 230, 225), female=True, dupatta=(250, 250, 248)),
    "daughter": dict(shirt=(236, 120, 160), trousers=(200, 90, 130), female=True, dupatta=(250, 200, 220)),
    "wife": dict(shirt=(70, 120, 110), trousers=(50, 96, 88), female=True, dupatta=(236, 226, 200)),  # silent: narrator speaks for her
}


def put(c, who, x, y, h, wear=None, pose="down", mood="smile", look=0, name=None, bag=None, barefoot=False):
    w = dict(WEAR[wear or who])
    u = h / 10.0
    hy = y - h + u * .95
    sh = hy + u * 1.6
    if pose == "down":
        arms = [(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.8 * u, y - 4.6 * u))]
    elif pose == "hold":  # hands together in front (book/paper)
        arms = [(-1, (x - .8 * u, y - 5.0 * u)), (1, (x + .8 * u, y - 5.0 * u))]
    elif pose == "wave":
        arms = [(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 2.0 * u, sh - 2.2 * u))]
    elif pose == "cheer":
        arms = [(-1, (x - 2.0 * u, sh - 2.3 * u)), (1, (x + 2.0 * u, sh - 2.3 * u))]
    elif pose == "point":
        arms = [(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 3.0 * u, sh - .4 * u))]
    elif pose == "open":  # explaining, hands out
        arms = [(-1, (x - 2.4 * u, y - 5.4 * u)), (1, (x + 2.4 * u, y - 5.4 * u))]
    else:
        arms = pose
    person(c, x, y, h, arms=arms, mood=mood, look=look, name=name or who, bag=bag, barefoot=barefoot, **w)
    return u


def book(c, x, y, u, col=(230, 220, 190)):
    c.rect(x - 1.3 * u, y - .7 * u, x + 1.3 * u, y + .5 * u, col, r=.15 * u)
    c.line([(x, y - .68 * u), (x, y + .48 * u)], (150, 140, 120), max(2, .06 * u))


def paper(c, x, y, u):
    c.rect(x - .9 * u, y - 1.2 * u, x + .9 * u, y + .3 * u, (252, 252, 245), r=.08 * u)
    for i in range(4):
        c.line([(x - .6 * u, y - .9 * u + i * .3 * u), (x + .6 * u, y - .9 * u + i * .3 * u)], (120, 130, 160), max(2, .05 * u))


def lantern(c, x, y, glow=True):
    if glow:
        c.glow(x, y, 380, (255, 190, 100), 160)
    c.rect(x - 30, y - 55, x + 30, y + 55, (255, 220, 140), r=10)
    c.rect(x - 38, y - 75, x + 38, y - 51, (70, 60, 50)); c.rect(x - 38, y + 51, x + 38, y + 75, (70, 60, 50))


# ---------- backgrounds ----------

def village_path(tod="day", seed=1):
    c = Canvas()
    sky = {"dawn": ((90, 90, 150), (250, 180, 120)), "day": ((120, 185, 235), (235, 240, 240)),
           "noon": ((250, 200, 120), (255, 236, 190)), "evening": ((120, 80, 120), (250, 150, 90))}[tod]
    c.gradient(0, 1200, *sky)
    sun = {"dawn": (300, 1000, (255, 210, 140)), "day": (950, 330, (255, 236, 150)),
           "noon": (600, 300, (255, 230, 120)), "evening": (850, 980, (255, 180, 110))}[tod]
    c.glow(sun[0], sun[1], 300, sun[2], 140)
    c.ell(sun[0], sun[1], 95 if tod == "noon" else 80, 95 if tod == "noon" else 80, sun[2])
    if tod in ("day", "dawn"):
        birds(c, [(700, 520, 1.1), (760, 480, .9)])
    hills(c, 1130, (130, 160, 110) if tod != "evening" else (110, 90, 110), 30, seed)
    ground = (104, 156, 80) if tod != "noon" else (180, 150, 96)
    c.rect(0, 1180, LW, LH, ground)
    c.poly([(240, LH), (950, LH), (650, 1190), (560, 1190)], (204, 170, 120))
    tree(c, 110, 1360, 1.1); tree(c, 1080, 1300, .9)
    return c


def interior(tod="day"):
    c = Canvas()
    top, bot = {"day": ((150, 104, 70), (116, 78, 52)), "evening": ((130, 86, 58), (96, 62, 42)),
                "night": ((44, 36, 50), (62, 46, 40))}[tod]
    c.gradient(0, LH, top, bot)
    c.rect(0, 1500, LW, LH, tuple(int(v * .9) for v in bot))
    win = {"day": (255, 222, 160), "evening": (240, 150, 90), "night": (30, 40, 80)}[tod]
    c.rect(800, 520, 1060, 840, win)
    c.rect(923, 520, 937, 840, (90, 60, 40)); c.rect(800, 674, 1060, 688, (90, 60, 40))
    if tod == "night":
        c.ell(880, 590, 26, 26, (240, 240, 210))
    else:
        c.glow(930, 680, 300, win, 90)
    c.rect(90, 760, 400, 780, (84, 56, 38))
    c.ell(170, 700, 62, 66, (166, 90, 56)); c.ell(310, 716, 44, 48, (178, 100, 62))
    return c


def courtyard_night():
    c = Canvas()
    c.gradient(0, 1250, (16, 20, 48), (50, 50, 90))
    random.seed(3)
    for _ in range(70):
        c.ell(random.uniform(0, LW), random.uniform(0, 1000), 2.5, 2.5, (255, 255, 230))
    c.ell(900, 330, 70, 70, (245, 245, 220))
    mud_house(c, 60, 1350, 380, 260, wall=(110, 80, 60), roof=(80, 56, 40), door=(50, 36, 28))
    c.rect(0, 1300, LW, LH, (60, 52, 46))
    return c


def brick_school(gov=False):
    c = Canvas()
    c.gradient(0, 1260, (120, 185, 235), (225, 240, 250))
    cloud(c, 260, 450, 1.2, (255, 255, 255, 235))
    c.rect(0, 1240, LW, LH, (110, 160, 84))
    wall = (236, 232, 220) if gov else (186, 92, 70)
    c.rect(120, 720, 1070, 1300, wall)
    if not gov:
        for row in range(16):
            y = 735 + row * 35; off = 0 if row % 2 else 45
            for col in range(11):
                c.line([(120 + off + col * 90, y), (120 + off + col * 90, y + 30)], (160, 74, 56), 3)
            c.line([(120, y + 32), (1070, y + 32)], (160, 74, 56), 3)
    else:
        c.rect(120, 1180, 1070, 1300, (60, 130, 80))
    c.rect(100, 690, 1090, 730, (230, 225, 215) if not gov else (60, 130, 80))
    c.rect(340, 600, 850, 690, (30, 110, 60), r=10); c.rect(360, 618, 830, 672, (245, 245, 235), r=6)
    for wx in (180, 330, 760, 910):
        c.rect(wx, 820, wx + 100, 960, (150, 200, 230)); c.rect(wx, 1060, wx + 100, 1170, (150, 200, 230))
    c.rect(500, 1020, 690, 1300, (80, 60, 45))
    if gov:
        c.rect(1100, 450, 1108, 720, (90, 90, 90)); c.rect(1108, 450, 1180, 500, (30, 110, 60))
    return c


def classroom(exam=False):
    c = Canvas()
    c.gradient(0, LH, (230, 214, 178), (200, 180, 140))
    c.rect(0, 1450, LW, LH, (170, 130, 90))
    c.rect(150, 380, 1040, 900, (60, 48, 36), r=12); c.rect(175, 405, 1015, 875, (40, 80, 62))
    c.rect(1070, 450, LW, 950, (255, 236, 190)); c.glow(1120, 700, 300, (255, 230, 170), 100)
    if exam:
        for x, y in [(160, 1700), (440, 1720), (980, 1700), (300, 1980), (1000, 1990)]:
            c.rect(x - 110, y - 120, x + 110, y - 90, (140, 100, 60))
            c.ell(x, y - 190, 70, 80, (250, 250, 250)); c.ell(x, y - 290, 50, 52, HAIR)
    return c


def kids_backs(c, pts):
    for x, y in pts:
        c.ell(x, y + 30, 140, 30, (150, 60, 60)); c.ell(x, y - 40, 85, 95, (240, 240, 240)); c.ell(x, y - 160, 58, 60, HAIR)


def bus_stop():
    c = Canvas()
    c.gradient(0, 1150, (150, 200, 235), (250, 232, 200))
    c.glow(240, 560, 260, (255, 230, 160), 120); c.ell(240, 560, 80, 80, (255, 232, 160))
    hills(c, 1120, (140, 168, 120), 30, 14)
    c.rect(0, 1180, LW, LH, (110, 160, 84))
    c.rect(0, 1300, LW, 1480, (90, 90, 96))
    for x in range(0, LW, 160):
        c.rect(x + 20, 1385, x + 100, 1395, (240, 240, 230))
    # colourful bus
    c.rect(560, 980, 1180, 1340, (230, 120, 40), r=30)
    c.rect(560, 1100, 1180, 1140, (30, 120, 170))
    for wx in range(600, 1150, 120):
        c.rect(wx, 1010, wx + 90, 1090, (170, 210, 235), r=8)
    c.ell(680, 1345, 55, 55, (40, 40, 44)); c.ell(1060, 1345, 55, 55, (40, 40, 44))
    c.ell(680, 1345, 22, 22, (160, 160, 160)); c.ell(1060, 1345, 22, 22, (160, 160, 160))
    return c


def lahore():
    c = Canvas()
    c.gradient(0, 1300, (250, 160, 100), (255, 220, 170))
    c.glow(594, 1000, 350, (255, 200, 120), 140); c.ell(594, 1050, 100, 100, (255, 214, 140))
    birds(c, [(300, 500, 1.2), (360, 460, 1), (800, 560, 1.1)])
    # city skyline
    random.seed(8)
    x = 0
    while x < LW:
        w = random.randint(70, 140); h = random.randint(150, 420)
        c.rect(x, 1300 - h, x + w, 1300, (120, 80, 90))
        for wy in range(1300 - h + 30, 1280, 50):
            for wx in range(x + 15, x + w - 20, 35):
                c.rect(wx, wy, wx + 14, wy + 20, (255, 210, 150, 160))
        x += w + random.randint(5, 20)
    # tall minaret silhouette
    c.poly([(560, 1300), (628, 1300), (606, 640), (582, 640)], (90, 60, 70))
    c.rect(570, 620, 618, 650, (90, 60, 70)); c.poly([(576, 620), (612, 620), (594, 560)], (90, 60, 70))
    c.poly([(470, 1300), (718, 1300), (650, 1180), (538, 1180)], (100, 66, 76))
    c.rect(0, 1300, LW, LH, (80, 70, 80))
    c.rect(0, 1420, LW, 1600, (60, 60, 66))
    return c


def hostel(tod="day"):
    """Small student hostel room in the city: bed, fan, window with city lights, shelf of books."""
    c = Canvas()
    top, bot = {"day": ((176, 204, 196), (150, 180, 172)), "evening": ((190, 160, 140), (160, 128, 112)),
                "night": ((40, 48, 74), (56, 60, 84))}[tod]
    c.gradient(0, LH, top, bot)
    c.rect(0, 1520, LW, LH, tuple(int(v * .8) for v in bot))
    win = {"day": (200, 230, 245), "evening": (250, 180, 120), "night": (20, 26, 60)}[tod]
    c.rect(110, 560, 430, 960, (230, 226, 214)); c.rect(130, 580, 410, 940, win)
    random.seed(5); x = 130
    while x < 400:
        w = min(random.randint(36, 60), 410 - x); h = random.randint(90, 230)
        c.rect(x, 940 - h, x + w, 940, (110, 120, 140) if tod != "night" else (36, 40, 70))
        for wy in range(940 - h + 14, 925, 28):
            c.rect(x + 8, wy, x + 18, wy + 12, (255, 220, 140) if tod != "day" else (190, 210, 225))
        x += w + 4
    c.rect(263, 580, 277, 940, (230, 226, 214))
    c.rect(740, 820, 1090, 840, (110, 76, 52))
    for i, col in enumerate([(190, 70, 60), (60, 110, 160), (220, 170, 70), (80, 140, 90), (130, 90, 150), (200, 120, 70)]):
        c.rect(770 + i * 44, 700 + (i % 3) * 14, 806 + i * 44, 820, col)
    c.rect(588, 380, 600, 500, (90, 90, 96)); c.ell(594, 505, 34, 22, (90, 90, 96))
    c.poly([(594, 500), (330, 480), (330, 506)], (120, 120, 126)); c.poly([(594, 500), (858, 480), (858, 506)], (120, 120, 126))
    c.rect(640, 1560, 1188, 1600, (120, 80, 54)); c.rect(650, 1490, 1188, 1562, (90, 120, 170), r=20); c.rect(1020, 1450, 1180, 1510, (245, 245, 240), r=20)
    c.rect(660, 1600, 690, 1720, (120, 80, 54)); c.rect(1130, 1600, 1160, 1720, (120, 80, 54))
    if tod == "night":
        c.glow(594, 560, 420, (255, 220, 150), 90)
    return c


def phone_at_ear(c, x, y, h, side=1):
    """small mobile phone next to the head of a person drawn with put(c, who, x, y, h)"""
    u = h / 10.0; hy = y - h + u * .95
    c.rect(x + side * 1.0 * u - .22 * u, hy - .45 * u, x + side * 1.0 * u + .22 * u, hy + .55 * u, (30, 32, 40), r=.08 * u)


def office():
    """College admission office: notice board, file cabinet, window. Draw desk(c) after the person who sits behind it."""
    c = Canvas()
    c.gradient(0, LH, (214, 222, 214), (186, 198, 190))
    c.rect(0, 1520, LW, LH, (150, 128, 108))
    c.rect(0, 1500, LW, 1524, (120, 98, 80))
    c.rect(90, 620, 500, 940, (120, 80, 50), r=10); c.rect(110, 640, 480, 920, (206, 168, 116))
    for x, y, col in [(135, 665, (250, 250, 245)), (255, 680, (255, 236, 160)), (370, 662, (200, 226, 250)),
                      (150, 800, (250, 210, 200)), (270, 808, (250, 250, 245)), (378, 796, (210, 240, 200))]:
        c.rect(x, y, x + 88, y + 100, col); c.ell(x + 44, y + 8, 7, 7, (200, 60, 50))
        for i in range(3):
            c.line([(x + 14, y + 34 + i * 20), (x + 74, y + 34 + i * 20)], (140, 140, 150), 3)
    c.rect(720, 620, 1080, 940, (240, 238, 230)); c.rect(740, 640, 1060, 920, (190, 224, 242))
    c.rect(893, 640, 907, 920, (240, 238, 230)); c.glow(900, 780, 260, (255, 250, 220), 80)
    c.rect(560, 1120, 690, 1510, (130, 140, 150), r=8)
    for i in range(3):
        c.rect(572, 1135 + i * 125, 678, 1245 + i * 125, (156, 166, 176), r=6); c.rect(605, 1182 + i * 125, 645, 1194 + i * 125, (90, 96, 104))
    return c


def desk(c, x0=560, x1=1188, y=1600):
    c.rect(x0, y, x1, y + 36, (132, 86, 54), r=8); c.rect(x0 + 24, y + 36, x1 - 24, y + 330, (108, 70, 44))
    c.rect(x1 - 210, y - 44, x1 - 70, y - 22, (190, 70, 60)); c.rect(x1 - 200, y - 22, x1 - 60, y, (60, 110, 160))
    c.rect(x0 + 60, y - 8, x0 + 180, y + 2, (252, 252, 245))


def wedding_courtyard(tod="night"):
    """Simple village wedding: courtyard at night with string lights, marigold garlands, a decorated charpai stage."""
    c = courtyard_night()
    random.seed(11)
    cols = [(255, 214, 90), (255, 140, 90), (250, 250, 210), (140, 220, 255)]
    for row, (y0, sag) in enumerate([(560, 90), (700, 70)]):
        pts = [(x, y0 + sag * (1 - ((x - 594) / 594.0) ** 2)) for x in range(0, LW + 1, 40)]
        c.line(pts, (70, 60, 50), 3)
        for i, (x, y) in enumerate(pts[::2]):
            col = cols[(i + row) % 4]; c.glow(x, y + 10, 40, col, 70); c.ell(x, y + 10, 8, 8, col)
    for gx in range(80, LW, 150):
        for k in range(6):
            c.ell(gx, 1000 + k * 26, 14, 14, (255, 160, 30) if k % 2 == 0 else (255, 200, 40))
    c.rect(300, 1420, 900, 1470, (180, 40, 60), r=10)
    c.rect(300, 1470, 900, 1500, (120, 80, 54))
    for x in range(320, 900, 46):
        c.ell(x, 1430, 10, 10, (255, 190, 40))
    c.glow(594, 1200, 520, (255, 200, 120), 60)
    return c


def baby(c, x, y, u, col=(250, 246, 236)):
    """small swaddled baby held at (x, y) - use with put(..., pose="hold") and y = feet_y - 5.0*u"""
    c.ell(x, y - .1 * u, 1.25 * u, .62 * u, col)
    c.ell(x - .75 * u, y - .25 * u, .48 * u, .46 * u, SKIN)
    c.ell(x - .82 * u, y - .52 * u, .4 * u, .2 * u, HAIR)
    c.ell(x - .62 * u, y - .26 * u, .05 * u, .05 * u, (60, 40, 30)); c.ell(x - .9 * u, y - .26 * u, .05 * u, .05 * u, (60, 40, 30))
    c.line([(x - .3 * u, y - .55 * u), (x - .1 * u, y + .45 * u)], (220, 214, 200), max(2, .05 * u))


def hospital(tod="day"):
    """Small clinic room: pale walls, window, bed with white sheet, a cradle-side table."""
    c = Canvas()
    top, bot = ((214, 232, 236), (190, 212, 218)) if tod == "day" else ((150, 170, 190), (126, 146, 166))
    c.gradient(0, LH, top, bot)
    c.rect(0, 1520, LW, LH, (200, 204, 200)); c.rect(0, 1500, LW, 1524, (170, 176, 172))
    c.rect(110, 600, 470, 960, (240, 240, 236)); c.rect(130, 620, 450, 940, (196, 226, 244) if tod == "day" else (30, 40, 80))
    c.rect(283, 620, 297, 940, (240, 240, 236))
    c.rect(1000, 1060, 1060, 1100, (220, 70, 70), r=6); c.rect(1015, 1045, 1045, 1115, (220, 70, 70), r=6)
    c.rect(700, 1380, 1188, 1440, (250, 250, 250), r=16); c.rect(700, 1440, 1188, 1480, (150, 160, 170))
    c.rect(1050, 1300, 1180, 1390, (250, 250, 250), r=24)
    c.rect(720, 1480, 744, 1620, (150, 160, 170)); c.rect(1150, 1480, 1174, 1620, (150, 160, 170))
    c.glow(594, 700, 420, (255, 250, 230), 60)
    return c


def construction_site(tod="day"):
    """Building site on the edge of the city: half-built concrete frame, scaffolding, crane, sand and brick piles."""
    c = Canvas()
    sky = {"day": ((150, 200, 240), (220, 236, 245)), "evening": ((240, 150, 100), (255, 214, 160))}[tod]
    c.gradient(0, 1400, sky[0], sky[1])
    if tod == "day":
        cloud(c, 260, 360, 1.0, (255, 255, 255)); cloud(c, 700, 260, .8, (255, 255, 255))
    else:
        c.glow(900, 1000, 300, (255, 200, 120), 140); c.ell(900, 1040, 80, 80, (255, 214, 140))
    # crane
    gr = (230, 170, 40)
    c.rect(930, 420, 966, 1400, gr)
    for yy in range(440, 1400, 60):
        c.line([(930, yy), (966, yy + 60)], (190, 130, 30), 4)
    c.rect(520, 400, 1188, 430, gr); c.rect(1080, 430, 1140, 480, (120, 120, 130))
    c.line([(640, 430), (640, 760)], (60, 60, 66), 3); c.rect(615, 760, 665, 790, (120, 90, 60))
    # concrete frame of a building
    con = (176, 172, 166)
    for i in range(4):
        y = 1400 - i * 190
        c.rect(120, y - 22, 760, y, con)
    for x in (120, 330, 540, 740):
        c.rect(x, 830, x + 20, 1400, con)
    # unfinished brick walls on the lowest floor
    for x0 in (140, 350):
        for row in range(6):
            for k in range(5):
                bx = x0 + k * 38 + (19 if row % 2 else 0)
                if bx + 34 < x0 + 190:
                    c.rect(bx, 1370 - row * 26, bx + 34, 1392 - row * 26, (176, 92, 64))
    # scaffolding
    sc = (120, 126, 136)
    for x in (100, 780):
        c.rect(x, 760, x + 10, 1400, sc)
    for y in range(800, 1400, 120):
        c.line([(100, y), (790, y)], sc, 5)
    # ground, sand pile, bricks, barrier
    c.rect(0, 1400, LW, LH, (196, 170, 130))
    c.rect(0, 1400, LW, 1420, (170, 146, 110))
    c.poly([(820, 1560), (1188, 1560), (1188, 1440), (1060, 1380)], (222, 196, 140))
    for row in range(3):
        for k in range(4):
            c.rect(40 + k * 50, 1500 - row * 28, 86 + k * 50, 1524 - row * 28, (180, 90, 60))
    for k in range(8):
        c.rect(k * 150, 1580, k * 150 + 75, 1610, (250, 180, 40) if k % 2 == 0 else (40, 40, 40))
    return c


def files_stack(c, x, y, n=6):
    """pile of audit files / ledgers standing on a desk at (x, y) = bottom centre"""
    cols = [(200, 60, 60), (60, 110, 170), (230, 190, 70), (90, 150, 90), (150, 110, 180), (220, 140, 60)]
    for i in range(n):
        dx = (-1) ** i * 6
        c.rect(x - 70 + dx, y - 22 * (i + 1), x + 70 + dx, y - 22 * i - 3, cols[i % 6], r=3)
        c.rect(x - 60 + dx, y - 22 * (i + 1) + 6, x - 40 + dx, y - 22 * i - 9, (250, 250, 245))


def textile_mill(tod="day"):
    """Inside a textile mill: tall hall with high windows, rows of looms, colourful fabric rolls, cotton bales."""
    c = Canvas()
    c.gradient(0, LH, (206, 210, 214), (170, 176, 182))
    win = (196, 226, 244) if tod == "day" else (40, 50, 90)
    for x in range(60, LW, 230):
        c.rect(x, 360, x + 160, 640, (236, 236, 232)); c.rect(x + 12, 372, x + 148, 628, win)
        c.rect(x + 74, 372, x + 86, 628, (236, 236, 232))
    for x in range(0, LW, 300):
        c.rect(x, 720, x + 12, 1500, (140, 146, 152))
    c.rect(0, 700, LW, 724, (140, 146, 152))
    for x in (150, 450, 750, 1050):
        c.line([(x, 724), (x, 800)], (60, 60, 66), 3); c.poly([(x - 50, 840), (x + 50, 840), (x + 26, 800), (x - 26, 800)], (70, 76, 84))
        c.glow(x, 860, 90, (255, 250, 210), 70)
    # back row of looms
    for k in range(4):
        x0 = 40 + k * 290
        c.rect(x0, 1180, x0 + 240, 1440, (96, 130, 150), r=8); c.rect(x0 + 20, 1200, x0 + 220, 1290, (236, 232, 222))
        for j in range(9):
            c.line([(x0 + 30 + j * 21, 1210), (x0 + 30 + j * 21, 1280)], (180, 176, 168), 2)
        c.rect(x0 + 30, 1310, x0 + 210, 1340, (60, 70, 80), r=6)
    c.rect(0, 1500, LW, LH, (150, 150, 146)); c.rect(0, 1480, LW, 1504, (120, 120, 118))
    c.line([(0, 1700), (LW, 1700)], (240, 210, 60), 8)
    # fabric rolls and cotton bales
    for i, col in enumerate([(200, 60, 80), (60, 120, 190), (240, 200, 80), (90, 160, 110)]):
        c.ell(1010 + (i % 2) * 70, 1440 - (i // 2) * 70, 36, 36, col); c.ell(1010 + (i % 2) * 70, 1440 - (i // 2) * 70, 10, 10, (90, 70, 50))
    for i in range(2):
        c.rect(30 + i * 130, 1370, 150 + i * 130, 1480, (240, 238, 228), r=10)
        c.line([(30 + i * 130, 1410), (150 + i * 130, 1410)], (150, 120, 90), 4); c.line([(30 + i * 130, 1445), (150 + i * 130, 1445)], (150, 120, 90), 4)
    return c


def airport(tod="day"):
    """Airport departure hall: big glass wall with a plane outside, departure board, rows of seats."""
    c = Canvas()
    c.gradient(0, LH, (214, 220, 228), (188, 196, 206))
    sky0, sky1 = {"day": ((140, 196, 240), (220, 236, 248)), "night": ((16, 22, 54), (50, 56, 100))}[tod]
    c.rect(40, 420, LW - 40, 1180, (120, 130, 144))
    for y in range(440, 1160, 4):
        t = (y - 440) / 720.
        col = tuple(int(sky0[i] + (sky1[i] - sky0[i]) * t) for i in range(3))
        c.rect(60, y, LW - 60, y + 4, col)
    if tod == "night":
        random.seed(3)
        for _ in range(40):
            c.ell(random.randint(70, LW - 70), random.randint(450, 800), 2, 2, (255, 255, 230))
    c.rect(60, 1020, LW - 60, 1160, (90, 96, 104) if tod == "day" else (40, 44, 60))
    # plane on the tarmac
    pc = (246, 246, 250) if tod == "day" else (200, 204, 220)
    c.rect(240, 900, 960, 990, pc, r=45)
    c.poly([(960, 900), (1060, 930), (1060, 960), (960, 990)], pc)
    c.poly([(300, 900), (240, 780), (300, 780), (380, 900)], (40, 120, 90))
    c.poly([(520, 960), (700, 960), (560, 1060), (470, 1060)], (210, 214, 224))
    for wx in range(420, 920, 50):
        c.ell(wx, 930, 11, 12, (60, 90, 130))
    c.line([(240, 970), (1040, 970)], (40, 120, 90), 8)
    for x in range(60, LW, 270):
        c.rect(x - 8, 420, x + 8, 1180, (150, 158, 170))
    c.rect(40, 1160, LW - 40, 1190, (150, 158, 170))
    # departure board
    c.rect(720, 1230, 1130, 1390, (30, 36, 48), r=14)
    for i in range(4):
        c.rect(745, 1252 + i * 34, 900, 1272 + i * 34, (250, 200, 70)); c.rect(930, 1252 + i * 34, 1105, 1272 + i * 34, (120, 220, 140) if i == 0 else (200, 206, 214))
    c.rect(0, 1500, LW, LH, (176, 172, 164)); c.rect(0, 1480, LW, 1504, (150, 146, 140))
    for x in range(0, LW, 120):
        c.line([(x, 1504), (x - 200, LH)], (166, 162, 154), 3)
    # seats
    for k in range(5):
        x0 = 40 + k * 120
        c.rect(x0, 1340, x0 + 100, 1440, (40, 110, 170), r=14); c.rect(x0, 1430, x0 + 100, 1470, (30, 90, 150), r=8)
    c.rect(40, 1468, 640, 1480, (120, 126, 136))
    return c


def riyadh(tod="day"):
    """Modern desert city skyline: tall towers, palm trees, warm sky."""
    c = Canvas()
    top, bot = {"day": ((120, 180, 230), (250, 226, 180)), "evening": ((230, 130, 90), (255, 210, 150)),
                "night": ((14, 20, 52), (60, 52, 90))}[tod]
    c.gradient(0, 1320, top, bot)
    if tod == "day":
        c.glow(950, 420, 240, (255, 240, 180), 140); c.ell(950, 420, 80, 80, (255, 246, 200))
    elif tod == "night":
        c.ell(260, 380, 60, 60, (250, 246, 220)); c.ell(285, 365, 55, 55, top)
    bc = {"day": (150, 140, 150), "evening": (130, 90, 100), "night": (36, 40, 70)}[tod]
    wc = (255, 220, 140) if tod != "day" else (190, 214, 232)
    random.seed(21); x = 0
    while x < LW:
        w = random.randint(80, 140); h = random.randint(200, 460)
        c.rect(x, 1320 - h, x + w, 1320, bc)
        for wy in range(1320 - h + 30, 1300, 46):
            for wx in range(x + 14, x + w - 18, 32):
                c.rect(wx, wy, wx + 12, wy + 18, wc)
        x += w + random.randint(6, 24)
    # one tall tower with an opening near the top, and one slim spire tower (generic, no real logos)
    tc = tuple(max(0, v - 20) for v in bc)
    c.poly([(380, 1320), (560, 1320), (520, 520), (420, 520)], tc)
    c.ell(470, 560, 34, 60, top)
    c.poly([(760, 1320), (880, 1320), (836, 640), (804, 640)], tc); c.poly([(804, 640), (836, 640), (820, 470)], tc)
    c.rect(0, 1320, LW, LH, (226, 200, 160) if tod != "night" else (90, 80, 90))
    c.rect(0, 1420, LW, 1580, (80, 80, 86)); 
    for x in range(0, LW, 160):
        c.rect(x + 20, 1495, x + 100, 1505, (240, 240, 230))
    for px in (120, 1060):
        c.poly([(px - 10, 1420), (px + 10, 1420), (px + 6, 1080), (px - 6, 1080)], (120, 90, 60))
        for a in range(0, 360, 45):
            ex = px + 120 * math.cos(math.radians(a)); ey = 1080 + 60 * math.sin(math.radians(a)) - 20
            c.line([(px, 1080), ((px + ex) / 2, min(1080, ey) - 30), (ex, ey + 30)], (60, 130, 70), 16)
    return c


def mosque_night(green_dome=False):
    """Respectful distant view of a great mosque at night: minarets, arches and lights only, no people, no faces."""
    c = Canvas()
    c.gradient(0, 1400, (10, 16, 46), (60, 56, 100))
    random.seed(9)
    for _ in range(70):
        c.ell(random.randint(0, LW), random.randint(80, 900), 2, 2, (255, 255, 235))
    c.ell(920, 330, 55, 55, (250, 246, 220)); c.ell(945, 315, 50, 50, (14, 20, 50))
    c.glow(594, 1150, 600, (255, 230, 170), 110)
    wall = (236, 228, 210)
    for mx in (110, 330, 858, 1078):
        c.rect(mx - 22, 620, mx + 22, 1300, wall)
        for k in (760, 960): c.rect(mx - 34, k, mx + 34, k + 20, (220, 210, 190))
        c.poly([(mx - 22, 620), (mx + 22, 620), (mx, 520)], (210, 190, 120))
        c.glow(mx, 640, 40, (255, 240, 190), 120)
    if green_dome:
        c.rect(474, 980, 714, 1120, wall)
        c.ell(594, 980, 120, 120, (40, 140, 80)); c.rect(474, 980, 714, 1000, (40, 140, 80))
        c.rect(590, 830, 598, 870, (210, 190, 120)); c.ell(594, 832, 10, 10, (210, 190, 120))
    c.rect(0, 1100, LW, 1320, wall)
    for ax in range(30, LW, 96):
        c.rect(ax, 1160, ax + 66, 1320, (255, 222, 150))
        c.ell(ax + 33, 1160, 33, 33, (255, 222, 150))
    c.rect(0, 1300, LW, 1330, (210, 200, 180))
    c.rect(0, 1330, LW, LH, (240, 236, 228))
    for x in range(0, LW, 140):
        c.line([(x, 1330), (x - 260, LH)], (226, 222, 212), 3)
    for lx in (200, 594, 990):
        c.rect(lx - 6, 1200, lx + 6, 1480, (120, 110, 100)); c.glow(lx, 1200, 60, (255, 240, 200), 160); c.ell(lx, 1200, 16, 16, (255, 246, 214))
    return c
