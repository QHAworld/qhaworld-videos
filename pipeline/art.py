"""Flat illustrated scenes for Ahmed ki Kahani, episode 1.
Logical canvas 1188x2112 (10% bigger than 1080x1920 for slow zoom), drawn at 2x for smooth edges."""
from PIL import Image, ImageDraw, ImageFilter
import math, random

LW, LH = 1188, 2112
SS = 2

SKIN = (198, 140, 98)
SKIN_D = (170, 112, 76)
HAIR = (35, 28, 24)


class Canvas:
    def __init__(self):
        self.img = Image.new("RGBA", (LW * SS, LH * SS), (0, 0, 0, 255))
        self.d = ImageDraw.Draw(self.img, "RGBA")
        self.faces = {}

    def p(self, pts):
        return [(x * SS, y * SS) for x, y in pts]

    def rect(self, x0, y0, x1, y1, fill, r=0):
        if r:
            self.d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], r * SS, fill=fill)
        else:
            self.d.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], fill=fill)

    def ell(self, cx, cy, rx, ry, fill, outline=None, width=0):
        self.d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS],
                       fill=fill, outline=outline, width=width * SS)

    def poly(self, pts, fill):
        self.d.polygon(self.p(pts), fill=fill)

    def line(self, pts, fill, w):
        self.d.line(self.p(pts), fill=fill, width=int(w * SS), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.ell(x, y, w / 2, w / 2, fill)

    def arc(self, cx, cy, rx, ry, a0, a1, fill, w):
        self.d.arc([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], a0, a1,
                   fill=fill, width=int(w * SS))

    def gradient(self, y0, y1, c0, c1):
        for y in range(int(y0 * SS), int(y1 * SS)):
            t = (y - y0 * SS) / max(1, (y1 - y0) * SS)
            c = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
            self.d.line([(0, y), (LW * SS, y)], fill=c)

    def glow(self, cx, cy, r, color, strength=120):
        layer = Image.new("RGBA", self.img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=color + (strength,))
        layer = layer.filter(ImageFilter.GaussianBlur(r * SS * 0.45))
        self.img.alpha_composite(layer)
        self.d = ImageDraw.Draw(self.img, "RGBA")

    def final(self):
        global LAST_FACES
        LAST_FACES = dict(self.faces)
        return self.img.convert("RGB").resize((LW, LH), Image.LANCZOS)


# ---------- reusable pieces ----------

def hills(c, y, color, amp, seed, step=60):
    random.seed(seed)
    pts = [(0, LH)]
    x = 0
    while x <= LW + step:
        pts.append((x, y + math.sin(x / 210 + seed) * amp + random.uniform(-amp * .2, amp * .2)))
        x += step
    pts.append((LW, LH))
    c.poly(pts, color)


def tree(c, x, y, s=1.0, leaf=(58, 120, 62), leaf2=(78, 145, 74)):
    c.rect(x - 14 * s, y - 170 * s, x + 14 * s, y, (96, 64, 40))
    for dx, dy, r, col in [(-55, -200, 75, leaf), (55, -205, 72, leaf), (0, -260, 90, leaf2),
                           (-20, -190, 70, leaf2), (30, -300, 60, leaf2)]:
        c.ell(x + dx * s, y + dy * s, r * s, r * s * .9, col)


def mud_house(c, x, y, w, h, wall=(176, 120, 78), roof=(120, 80, 52), door=(84, 58, 40)):
    c.rect(x, y - h, x + w, y, wall)
    c.rect(x - 10, y - h - 18, x + w + 10, y - h, roof)
    for i in range(5):  # roof beam ends
        bx = x + 15 + i * (w - 30) / 4
        c.ell(bx, y - h - 9, 6, 6, (90, 60, 38))
    dw = w * .26
    c.rect(x + w * .37, y - h * .62, x + w * .37 + dw, y, door, r=dw / 2 if dw < 60 else 26)
    c.rect(x + w * .37, y - h * .62 + 30, x + w * .37 + dw, y, door)
    c.rect(x + w * .08, y - h * .7, x + w * .24, y - h * .45, (70, 50, 36))


def buffalo(c, x, y, s=1.0):
    col = (48, 44, 46)
    c.ell(x, y - 55 * s, 85 * s, 45 * s, col)
    c.ell(x - 85 * s, y - 70 * s, 30 * s, 24 * s, col)
    for lx in (-55, -30, 35, 60):
        c.rect(x + (lx - 7) * s, y - 30 * s, x + (lx + 7) * s, y, col)
    c.arc(x - 95 * s, y - 95 * s, 22 * s, 16 * s, 180, 300, col, 7 * s)
    c.arc(x - 72 * s, y - 95 * s, 22 * s, 16 * s, 240, 360, col, 7 * s)


def face(c, x, y, r, mood="smile", look=0):
    c.ell(x - r * .35 + look, y - r * .05, r * .09, r * .11, (30, 22, 20))
    c.ell(x + r * .35 + look, y - r * .05, r * .09, r * .11, (30, 22, 20))
    if mood == "smile":
        c.arc(x + look, y + r * .2, r * .32, r * .22, 20, 160, (110, 50, 40), max(2, r * .07))
    elif mood == "sad":
        c.arc(x + look, y + r * .52, r * .25, r * .16, 200, 340, (110, 50, 40), max(2, r * .07))
        c.line([(x - r * .52 + look, y - r * .3), (x - r * .2 + look, y - r * .38)], (40, 30, 25), max(2, r * .06))
        c.line([(x + r * .52 + look, y - r * .3), (x + r * .2 + look, y - r * .38)], (40, 30, 25), max(2, r * .06))
    elif mood == "wonder":
        c.ell(x + look, y + r * .38, r * .1, r * .12, (110, 50, 40))
    c.ell(x - r * .55 + look, y + r * .22, r * .12, r * .07, (215, 120, 100, 120))
    c.ell(x + r * .55 + look, y + r * .22, r * .12, r * .07, (215, 120, 100, 120))


def person(c, x, y, h, shirt, trousers, female=False, dupatta=None, mood="smile",
           arms=None, cap=None, look=0, bag=None, barefoot=False, beard=False, name=None):
    """Front-facing figure standing with feet at y; h = full height."""
    u = h / 10.0
    hr = u * 0.95  # head radius
    hy = y - h + hr
    # legs
    for dx in (-0.55, 0.55):
        c.rect(x + dx * u - .42 * u, y - 3.6 * u, x + dx * u + .42 * u, y - .15 * u, trousers, r=.35 * u)
        c.ell(x + dx * u, y - .15 * u, .55 * u, .22 * u, SKIN_D if barefoot else (60, 40, 30))
    # kameez
    c.poly([(x - 1.35 * u, hy + hr + .25 * u), (x + 1.35 * u, hy + hr + .25 * u),
            (x + 1.75 * u, y - 2.9 * u), (x - 1.75 * u, y - 2.9 * u)], shirt)
    c.ell(x, hy + hr + .55 * u, 1.38 * u, .55 * u, shirt)
    # arms (list of (start_side, end_point))
    if arms is None:
        arms = [(-1, (x - 1.8 * u, y - 4.6 * u)), (1, (x + 1.8 * u, y - 4.6 * u))]
    for side, end in arms:
        sx, sy = x + side * 1.2 * u, hy + hr + .6 * u
        c.line([(sx, sy), end], shirt, .62 * u)
        c.ell(end[0], end[1], .34 * u, .34 * u, SKIN)
    if bag:
        c.line([(x - 1.1 * u, hy + hr + .4 * u), (x + 1.3 * u, y - 4.8 * u)], (120, 80, 50), .22 * u)
        c.rect(x + .9 * u, y - 5.4 * u, x + 2.3 * u, y - 4.1 * u, bag, r=.25 * u)
    # neck + head
    c.rect(x - .32 * u, hy + hr * .6, x + .32 * u, hy + hr + .35 * u, SKIN_D)
    if female and dupatta:
        c.ell(x, hy + .05 * u, hr * 1.32, hr * 1.35, dupatta)
    c.ell(x, hy, hr, hr * 1.05, SKIN)
    if female and dupatta:
        c.d.chord([(x - hr * 1.32) * SS, (hy - hr * 1.38) * SS, (x + hr * 1.32) * SS, (hy + hr * 1.0) * SS],
                  180, 360, fill=dupatta)
        c.poly([(x - 1.45 * u, hy + hr * .6), (x - .3 * u, hy + hr + .9 * u), (x - 1.7 * u, y - 3.6 * u)], dupatta)
    else:
        c.d.chord([(x - hr * 1.04) * SS, (hy - hr * 1.12) * SS, (x + hr * 1.04) * SS, (hy + hr * .55) * SS],
                  180, 360, fill=HAIR)
        if cap:
            c.d.chord([(x - hr * .9) * SS, (hy - hr * 1.2) * SS, (x + hr * .9) * SS, (hy - hr * .1) * SS],
                      180, 360, fill=cap)
    if beard:
        c.d.chord([(x - hr * .95) * SS, (hy - hr * .2) * SS, (x + hr * .95) * SS, (hy + hr * 1.12) * SS],
                  0, 180, fill=HAIR)
    face(c, x, hy, hr, mood, look)
    if name:
        c.faces[name] = (x + look, hy, hr, beard)
    return hy, hr


def birds(c, pts, col=(60, 50, 60)):
    for x, y, s in pts:
        c.arc(x - 12 * s, y, 13 * s, 8 * s, 200, 340, col, 3 * s)
        c.arc(x + 12 * s, y, 13 * s, 8 * s, 200, 340, col, 3 * s)


def cloud(c, x, y, s, col):
    for dx, dy, r in [(-60, 0, 45), (0, -25, 60), (60, 0, 45), (-25, 10, 40), (25, 10, 40)]:
        c.ell(x + dx * s, y + dy * s, r * s, r * s * .85, col)


# ---------- scenes ----------

def scene1():  # village sunrise, birth
    c = Canvas()
    c.gradient(0, 1250, (64, 54, 110), (246, 168, 112))
    c.glow(594, 1060, 380, (255, 200, 120), 150)
    c.ell(594, 1080, 110, 110, (255, 214, 140))
    birds(c, [(300, 640, 1.2), (360, 600, 1), (820, 700, 1.1), (880, 660, .9)])
    hills(c, 1150, (122, 96, 120), 40, 1)
    hills(c, 1230, (96, 120, 84), 30, 3)
    # fields
    c.rect(0, 1300, LW, LH, (84, 132, 66))
    for i in range(12):
        y = 1330 + i * i * 6.5
        c.rect(0, y, LW, y + 4 + i * .8, (104, 156, 80))
    # houses
    mud_house(c, 90, 1420, 330, 230)
    mud_house(c, 760, 1400, 300, 200, wall=(186, 132, 88))
    # smoke from house
    for i in range(6):
        c.ell(250 + math.sin(i) * 25, 1150 - i * 55, 22 + i * 7, 18 + i * 6, (225, 215, 215, 110 - i * 14))
    # mother with baby at doorway of house 1
    tree(c, 620, 1500, 1.3)
    buffalo(c, 880, 1600, 1.1)
    # woman in doorway holding baby, small
    person(c, 520, 1700, 330, (176, 56, 74), (150, 40, 60), female=True, dupatta=(232, 160, 60),
           arms=[(-1, (480, 1490)), (1, (560, 1490))], name='mother')
    c.ell(520, 1495, 62, 34, (245, 240, 228))
    c.ell(492, 1485, 22, 22, SKIN)
    # foreground dark grass
    hills(c, 1820, (52, 92, 48), 25, 7, 40)
    return c.final()


def scene2():  # simple home interior, parents with baby
    c = Canvas()
    c.gradient(0, LH, (148, 100, 66), (110, 72, 48))
    c.rect(0, 1500, LW, LH, (122, 84, 56))
    # window with morning light
    c.rect(780, 520, 1060, 860, (255, 222, 160))
    c.rect(780, 680, 1060, 696, (90, 60, 40))
    c.rect(912, 520, 928, 860, (90, 60, 40))
    c.glow(920, 700, 330, (255, 210, 140), 110)
    # shelf with matka
    c.rect(90, 760, 400, 780, (84, 56, 38))
    c.ell(170, 700, 62, 66, (166, 90, 56)); c.rect(150, 622, 190, 645, (150, 80, 50))
    c.ell(310, 716, 44, 48, (178, 100, 62))
    # charpai
    c.rect(130, 1450, 1060, 1500, (120, 78, 42), r=10)
    for i in range(18):
        x = 160 + i * 50
        c.line([(x, 1455), (x + 30, 1495)], (214, 186, 130), 6)
    for lx in (150, 1030):
        c.rect(lx - 14, 1490, lx + 14, 1640, (100, 64, 36))
    # mother seated holding baby
    person(c, 470, 1610, 640, (176, 56, 74), (150, 40, 60), female=True, dupatta=(232, 160, 60),
           arms=[(-1, (410, 1260)), (1, (540, 1250))], name='mother')
    c.ell(475, 1255, 120, 64, (247, 242, 230))
    c.ell(420, 1240, 42, 42, SKIN)
    face(c, 420, 1240, 42, "smile")
    # father standing proud
    person(c, 790, 1720, 900, (236, 232, 220), (220, 214, 200), beard=True,
           arms=[(-1, (640, 1290)), (1, (900, 1240))], name='father')
    c.glow(470, 1250, 160, (255, 230, 180), 70)
    return c.final()


def scene3():  # childhood in fields
    c = Canvas()
    c.gradient(0, 1150, (110, 178, 230), (200, 228, 245))
    cloud(c, 260, 520, 1.3, (255, 255, 255, 230))
    cloud(c, 880, 700, 1.0, (255, 255, 255, 220))
    c.ell(980, 330, 80, 80, (255, 236, 150))
    hills(c, 1100, (130, 170, 110), 40, 2)
    c.rect(0, 1180, LW, LH, (222, 186, 92))
    random.seed(4)
    for i in range(420):  # wheat strokes
        x = random.uniform(0, LW); y = random.uniform(1190, LH)
        l = 18 + (y - 1180) / 22
        c.line([(x, y), (x + 3, y - l)], (196, 156, 62) if i % 2 else (238, 206, 112), 2 + (y - 1180) / 260)
    tree(c, 170, 1260, 1.2)
    # far kids
    person(c, 840, 1330, 190, (70, 120, 190), (60, 90, 150), barefoot=True)
    person(c, 960, 1320, 180, (200, 80, 70), (150, 60, 50), barefoot=True)
    # dusty path
    c.poly([(380, LH), (820, LH), (640, 1250), (560, 1250)], (196, 160, 112))
    # Ahmed running with tyre and stick
    person(c, 520, 1760, 470, (90, 150, 210), (70, 110, 170), barefoot=True,
           arms=[(-1, (420, 1430)), (1, (640, 1500))], name='ahmed')
    c.line([(640, 1500), (760, 1650)], (120, 80, 40), 10)
    c.ell(800, 1690, 70, 70, None, outline=(40, 38, 38), width=18)
    for i in range(4):  # dust puffs
        c.ell(400 - i * 50, 1760 - i * 6, 26 + i * 6, 16 + i * 4, (214, 190, 150, 140 - i * 30))
    return c.final()


def scene4():  # father walks Ahmed to school
    c = Canvas()
    c.gradient(0, 1150, (150, 200, 235), (250, 232, 200))
    c.glow(240, 560, 260, (255, 230, 160), 120)
    c.ell(240, 560, 80, 80, (255, 232, 160))
    hills(c, 1120, (140, 168, 120), 30, 5)
    c.rect(0, 1180, LW, LH, (110, 160, 84))
    c.poly([(150, LH), (1000, LH), (720, 1200), (640, 1200)], (204, 170, 120))
    # school building far
    c.rect(700, 1060, 1000, 1220, (236, 228, 212))
    c.rect(680, 1040, 1020, 1062, (170, 70, 60))
    for wx in (730, 820, 910):
        c.rect(wx, 1100, wx + 50, 1150, (90, 120, 150))
    c.rect(985, 880, 992, 1060, (90, 90, 90))
    c.rect(992, 880, 1080, 935, (30, 110, 60))
    c.rect(992, 880, 1012, 935, (245, 245, 245))
    c.ell(1048, 907, 16, 16, (245, 245, 245)); c.ell(1054, 903, 14, 14, (30, 110, 60))
    tree(c, 1060, 1300, .9)
    tree(c, 110, 1350, 1.1)
    # father and son, holding hands
    fx, bx = 430, 680
    person(c, fx, 1860, 860, (236, 232, 220), (220, 214, 200), beard=True,
           arms=[(-1, (fx - 150, 1420)), (1, (fx + 150, 1470))], name='father')
    person(c, bx, 1860, 470, (250, 250, 250), (70, 100, 150), bag=(170, 60, 50), mood="wonder",
           arms=[(-1, (fx + 160, 1480)), (1, (bx + 100, 1660))], name='ahmed')
    return c.final()


def scene5():  # first day in class
    c = Canvas()
    c.gradient(0, LH, (230, 214, 178), (200, 180, 140))
    c.rect(0, 1450, LW, LH, (170, 130, 90))
    # blackboard
    c.rect(150, 380, 1040, 900, (60, 48, 36), r=12)
    c.rect(175, 405, 1015, 875, (40, 80, 62))
    # window light
    c.rect(1070, 450, 1188, 950, (255, 236, 190))
    c.glow(1120, 700, 300, (255, 230, 170), 100)
    # teacher
    person(c, 960, 1500, 760, (90, 70, 120), (60, 50, 90), female=True, dupatta=(245, 245, 245),
           arms=[(-1, (840, 950)), (1, (1050, 1250))], name='teacher')
    # kids seated on mats (backs)
    for x, y, col in [(180, 1720, (240, 240, 240)), (420, 1760, (240, 240, 240)), (700, 1740, (240, 240, 240)),
                      (300, 1960, (240, 240, 240)), (960, 1950, (240, 240, 240))]:
        c.ell(x, y + 30, 140, 30, (150, 60, 60))
        c.ell(x, y - 40, 85, 95, col)
        c.ell(x, y - 160, 58, 60, HAIR)
    # Ahmed facing us, curious, holding takhti
    hy, hr = person(c, 620, 2050, 620, (250, 250, 250), (70, 100, 150), mood="wonder", look=8,
                    arms=[(-1, (540, 1640)), (1, (700, 1640))], name='ahmed')
    c.rect(540, 1560, 700, 1760, (206, 170, 110), r=14)
    c.rect(600, 1520, 640, 1565, (180, 140, 90))
    return c.final()


def scene6():  # alone at the gate, clouds gather
    c = Canvas()
    c.gradient(0, 1200, (96, 106, 128), (176, 176, 180))
    c.glow(880, 460, 200, (255, 236, 200), 70)
    cloud(c, 820, 470, 1.6, (120, 124, 140, 235))
    cloud(c, 300, 640, 1.3, (110, 114, 132, 220))
    cloud(c, 980, 820, 1.1, (130, 134, 150, 210))
    hills(c, 1150, (100, 112, 100), 30, 6)
    c.rect(0, 1200, LW, LH, (124, 130, 96))
    c.poly([(380, LH), (900, LH), (640, 1210), (580, 1210)], (176, 156, 120))
    # school gate behind
    c.rect(230, 1000, 330, 1460, (190, 180, 170))
    c.rect(860, 1000, 960, 1460, (190, 180, 170))
    c.rect(215, 980, 345, 1010, (160, 150, 140))
    c.rect(845, 980, 975, 1010, (160, 150, 140))
    for i in range(9):
        x = 360 + i * 58
        c.rect(x, 1060, x + 10, 1460, (70, 70, 76))
    c.rect(330, 1100, 860, 1112, (70, 70, 76))
    c.rect(330, 1380, 860, 1392, (70, 70, 76))
    # dust streaks
    for i in range(7):
        y = 1500 + i * 70
        c.line([(60 + i * 30, y), (400 + i * 40, y - 30)], (210, 200, 180, 90), 6)
    # Ahmed older, alone, sad, looking back
    person(c, 600, 1920, 560, (250, 250, 250), (70, 100, 150), bag=(170, 60, 50), mood="sad", look=-10,
           arms=[(-1, (500, 1700)), (1, (700, 1690))], name='ahmed')
    return c.final()


