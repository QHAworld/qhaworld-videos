"""Classroom seen from the back of the room: wall + board at the front, rows of classmates
(seen from behind, sitting at desks) and the three QHA Friends standing at the front."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import kids
from kids import Canvas, shade, outline, SS, KIDS

W, H = 1080, 1920
WALL_Y = 1180
BOARD = (110, 240, 970, 700)

# classmates (seen from behind)
KIDS.update({
    'c1': dict(skin=(232, 186, 148), hair=(96, 62, 34), style='long', shirt=(126, 92, 200)),
    'c2': dict(skin=(120, 80, 56), hair=(26, 18, 14), style='short', shirt=(60, 160, 84)),
    'c3': dict(skin=(214, 164, 124), hair=(214, 76, 110), style='hijab', shirt=(96, 150, 222)),
    'c4': dict(skin=(182, 122, 86), hair=(34, 22, 16), style='curly', shirt=(226, 72, 72)),
    'c5': dict(skin=(246, 212, 182), hair=(222, 172, 84), style='long', shirt=(250, 170, 40)),
    'c6': dict(skin=(140, 94, 70), hair=(22, 16, 12), style='puffs', shirt=(238, 120, 170)),
    'c7': dict(skin=(204, 152, 110), hair=(64, 42, 30), style='short', shirt=(40, 118, 196)),
    'c8': dict(skin=(226, 176, 136), hair=(44, 92, 160), style='hijab', shirt=(245, 245, 240)),
    'c9': dict(skin=(170, 112, 78), hair=(40, 26, 18), style='curly', shirt=(255, 140, 40)),
})
for _k in ('c1', 'c2', 'c3', 'c4', 'c5', 'c6', 'c7', 'c8', 'c9'):
    KIDS[_k].setdefault('pants', (60, 60, 90)); KIDS[_k].setdefault('shoe', (60, 60, 60))
    KIDS[_k].setdefault('eye', (80, 50, 30)); KIDS[_k].setdefault('lashes', False); KIDS[_k].setdefault('shirt2', (255, 255, 255))

# (who, x, bottom_y, scale) far row first; bottom_y = bottom of chair legs
CLASSMATES = [
    ('c1', 95, 1430, 0.40), ('c2', 330, 1420, 0.40), ('c3', 760, 1420, 0.40), ('c4', 990, 1430, 0.40),
    ('c5', 210, 1690, 0.58), ('c6', 560, 1680, 0.58), ('c7', 905, 1690, 0.58),
    ('c8', 95, 2010, 0.82), ('c9', 990, 2010, 0.82),
]

WOOD = (160, 104, 60); WOOD_D = (118, 72, 38); BOARD_COL = (38, 84, 66)
YEL = (255, 210, 63); ORA = (226, 87, 28); TEAL = (15, 127, 117); NAVY = (27, 42, 74); WHITE = (255, 255, 255)
_cache = {}


def _c(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


# ---------------------------------------------------------------- classmate from behind, at a desk
BW, BH = 520, 760


def back_kid(who, scale):
    k = KIDS[who]

    def make():
        cv = Canvas(BW, BH)
        cx = BW / 2
        # desk beyond the kid (top + front edge visible at the sides)
        top = cv.mask(lambda d, s: d.polygon(s(cx - 250, 400, cx + 250, 400, cx + 230, 360, cx - 230, 360), fill=255))
        cv.grad(top, (214, 160, 104), (180, 126, 76), (0, 360), (0, 400))
        edge = cv.mask(lambda d, s: d.rectangle(s(cx - 250, 400, cx + 250, 418), fill=255))
        cv.fill(edge, WOOD_D)
        bk = cv.mask(lambda d, s: d.rectangle(s(cx + 150, 368, cx + 220, 392), fill=255))
        cv.fill(bk, (220, 70, 70))
        pn = cv.mask(lambda d, s: d.line(s(cx - 220, 384, cx - 150, 374), fill=255, width=6 * SS))
        cv.fill(pn, YEL)
        # torso (back)
        torso = cv.mask(lambda d, s: d.rounded_rectangle(s(cx - 118, 330, cx + 118, 600), 70 * SS, fill=255))
        cv.grad(torso, shade(k['shirt'], 1.12), shade(k['shirt'], 0.74), (cx - 120, 330), (cx + 130, 600))
        fold = cv.mask(lambda d, s: d.line(s(cx, 380, cx, 590), fill=255, width=4 * SS))
        cv.fill(fold, shade(k['shirt'], 0.8), 0.6)
        neck = cv.mask(lambda d, s: d.rounded_rectangle(s(cx - 30, 290, cx + 30, 350), 12 * SS, fill=255))
        cv.fill(neck, shade(k['skin'], 0.85))
        hx, hy, r = cx, 200, 132
        hair = k['hair']
        st = k['style']
        if st == 'hijab':
            dr = cv.mask(lambda d, s: d.polygon(s(cx - 150, 260, cx + 150, 260, cx + 140, 470, cx - 140, 470), fill=255))
            cv.grad(dr, shade(hair, 1.2), shade(hair, 0.72), (cx - 150, 260), (cx + 150, 470))
            hj = cv.mask(lambda d, s: d.ellipse(s(hx - 160, hy - 168, hx + 160, hy + 170), fill=255))
            cv.grad(hj, shade(hair, 1.3), shade(hair, 0.72), (hx - 100, hy - 160), (hx + 140, hy + 170))
            fl = cv.mask(lambda d, s: [d.arc(s(hx - 150 + j * 25, hy - 120 + j * 30, hx + 150 - j * 25, hy + 160 + j * 30),
                                             30, 150, fill=255, width=4 * SS) for j in range(3)])
            cv.fill(cv.clip(fl, hj), shade(hair, 0.6), 0.45)
        else:
            if st in ('short', 'curly'):
                for sx in (-1, 1):
                    ear = cv.mask(lambda d, s: d.ellipse(s(hx + sx * (r - 6) - 24, hy - 4, hx + sx * (r - 6) + 24, hy + 54), fill=255))
                    cv.fill(ear, shade(k['skin'], 0.9))
            if st == 'long':
                lh = cv.mask(lambda d, s: d.rounded_rectangle(s(hx - 128, hy, hx + 128, 480), 60 * SS, fill=255))
                cv.grad(lh, shade(hair, 1.25), shade(hair, 0.72), (hx - 128, 0), (hx + 128, 0))
                strands = cv.mask(lambda d, s: [d.line(s(hx + x, hy + 40, hx + x * 1.05, 470), fill=255, width=3 * SS)
                                                for x in range(-100, 101, 25)])
                cv.fill(cv.clip(strands, lh), shade(hair, 0.7), 0.5)
            if st == 'puffs':
                for sx in (-1, 1):
                    pf = cv.mask(lambda d, s: d.ellipse(s(hx + sx * 120 - 66, hy - 180, hx + sx * 120 + 66, hy - 48), fill=255))
                    cv.grad(pf, shade(hair, 2.2), shade(hair, 0.8), (hx + sx * 100, hy - 170), (hx + sx * 140, hy - 40), radial=True)
            hd = cv.mask(lambda d, s: d.ellipse(s(hx - r, hy - r - 8, hx + r, hy + r - 8), fill=255))
            cv.grad(hd, shade(hair, 1.9 if sum(hair) < 200 else 1.15), shade(hair, 0.78), (hx - 60, hy - 140), (hx + 80, hy + 120), radial=True)
            if st == 'curly':
                cur = cv.mask(lambda d, s: [d.ellipse(s(hx + rr * math.cos(a) - 16, hy - 8 + rr * math.sin(a) - 16,
                                                        hx + rr * math.cos(a) + 16, hy - 8 + rr * math.sin(a) + 16), fill=255)
                                            for rr in (40, 80, 115) for a in np.linspace(0, 2 * math.pi, int(rr / 7), endpoint=False)])
                cv.fill(cv.clip(cur, hd), shade(hair, 2.4 if sum(hair) < 200 else 1.3), 0.35)
            if st in ('short', 'curly'):
                nape = cv.mask(lambda d, s: d.chord(s(hx - 70, hy + 60, hx + 70, hy + 150), 0, 180, fill=255))
                cv.fill(nape, shade(hair, 0.9))
            if st == 'puffs':
                tie = cv.mask(lambda d, s: [d.ellipse(s(hx + sx * 82 - 16, hy - 110, hx + sx * 82 + 16, hy - 78), fill=255) for sx in (-1, 1)])
                cv.fill(tie, (250, 210, 60))
            sheen = cv.mask(lambda d, s: d.arc(s(hx - 100, hy - 130, hx + 60, hy - 10), 200, 260, fill=255, width=9 * SS))
            cv.fill(sheen, shade(hair, 3.0 if sum(hair) < 200 else 1.35), 0.45)
        # chair in front of the kid: back rest + seat edge + legs
        posts = cv.mask(lambda d, s: (d.rounded_rectangle(s(cx - 132, 450, cx - 112, BH), 6 * SS, fill=255),
                                      d.rounded_rectangle(s(cx + 112, 450, cx + 132, BH), 6 * SS, fill=255)))
        cv.fill(posts, WOOD_D)
        rest = cv.mask(lambda d, s: d.rounded_rectangle(s(cx - 140, 470, cx + 140, 540), 14 * SS, fill=255))
        cv.grad(rest, (200, 140, 84), (150, 96, 54), (0, 470), (0, 540))
        seat = cv.mask(lambda d, s: d.rounded_rectangle(s(cx - 140, 600, cx + 140, 628), 8 * SS, fill=255))
        cv.grad(seat, (190, 130, 76), (140, 88, 48), (0, 600), (0, 628))
        im = outline(cv.im, alpha=0.35, px=SS)
        return im.resize((int(BW * scale), int(BH * scale)), Image.LANCZOS)
    return _c(('back', who, scale), make)


def draw_classmate(base, who, x, bottom, scale, bob=0.0, hand=None, wave=0.0):
    """hand: None, 'up' (raised to answer) or 'wave'."""
    if hand:
        deg = 168 if hand == 'up' else 150 + wave
        a = kids.arm(who, 1, deg, scale)
        px = x + 100 * scale; py = bottom - (BH - 360) * scale + bob
        base.alpha_composite(a, (int(px - a.width / 2), int(py - a.height / 2)))
    b = back_kid(who, scale)
    base.alpha_composite(b, (int(x - b.width / 2), int(bottom - b.height + bob)))


# ---------------------------------------------------------------- room
def room():
    def make():
        ss = 2
        im = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 255))
        d = ImageDraw.Draw(im)

        def R(b, fill, r=0):
            d.rounded_rectangle([v * ss for v in b], radius=r * ss, fill=fill)

        def E(b, fill): d.ellipse([v * ss for v in b], fill=fill)

        def SH(b, r=10, off=(12, 18), alpha=80, blur=14):
            lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
            ImageDraw.Draw(lay).rounded_rectangle([(b[0] + off[0]) * ss, (b[1] + off[1]) * ss, (b[2] + off[0]) * ss,
                                                   (b[3] + off[1]) * ss], radius=r * ss, fill=(60, 30, 10, alpha))
            im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(blur * ss)))
        # wall
        R((0, 0, W, WALL_Y), (250, 232, 192))
        for x in range(0, W, 90):
            R((x, 0, x + 45, WALL_Y), (246, 225, 180))
        R((0, 1040, W, WALL_Y), (120, 186, 176))
        for x in range(0, W, 60):
            R((x + 4, 1050, x + 52, WALL_Y - 6), (108, 172, 162), 8)
        R((0, 1026, W, 1048), WOOD)
        # floor in perspective
        R((0, WALL_Y, W, H), (206, 152, 98))
        vx, vy = 540, 640
        for xb in range(-3000, 4200, 150):
            xt = vx + (xb - vx) * (WALL_Y - vy) / (H - vy)
            d.line([(xt * ss, WALL_Y * ss), (xb * ss, H * ss)], fill=(178, 124, 74), width=3 * ss)
        for i in range(1, 10):
            y = WALL_Y + (H - WALL_Y) * (i / 10) ** 1.5
            d.line([(0, y * ss), (W * ss, y * ss)], fill=(188, 134, 84), width=2 * ss)
        R((0, WALL_Y - 8, W, WALL_Y + 12), (150, 96, 54))
        # bunting
        d.line([(0, 120 * ss), (W * ss / 2, 150 * ss), (W * ss, 120 * ss)], fill=NAVY, width=4 * ss)
        from PIL import ImageFont
        import os
        f = ImageFont.truetype(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'baloo800.ttf'), 34 * ss)
        cols = [ORA, TEAL, (255, 190, 40), (90, 60, 140), (229, 57, 53), (30, 136, 229), (67, 160, 71)]
        for i in range(12):
            cx = 45 + i * 90
            top = 120 + 30 * (1 - abs(cx - W / 2) / (W / 2))
            d.polygon([((cx - 34) * ss, top * ss), ((cx + 34) * ss, top * ss), (cx * ss, (top + 78) * ss)], fill=cols[i % 7])
            d.text((cx * ss, (top + 27) * ss), 'ABCDEFGHIJKL'[i], font=f, fill=WHITE, anchor='mm')
        # board
        x0, y0, x1, y1 = BOARD
        SH((x0 - 22, y0 - 22, x1 + 22, y1 + 40), 18)
        R((x0 - 20, y0 - 20, x1 + 20, y1 + 20), WOOD, 16)
        R((x0, y0, x1, y1), BOARD_COL, 8)
        rng = np.random.default_rng(3)
        for _ in range(40):
            sx, sy = rng.uniform(x0 + 40, x1 - 40), rng.uniform(y0 + 30, y1 - 30)
            E((sx - 60, sy - 6, sx + 60, sy + 6), (50, 98, 80))
        R((x0 - 36, y1 + 12, x1 + 36, y1 + 36), WOOD_D, 8)
        for (cx, col) in [(160, (244, 244, 236)), (198, (255, 200, 210)), (236, (255, 230, 120))]:
            R((cx, y1 + 2, cx + 30, y1 + 14), col, 5)
        R((830, y1 - 4, 910, y1 + 14), (60, 60, 70), 6); R((830, y1 - 4, 910, y1 + 3), (240, 190, 70), 4)
        # clock (right of the board)
        SH((990, 300, 1070, 380), 40, (6, 8), 70, 6)
        E((990, 300, 1070, 380), NAVY); E((997, 307, 1063, 373), WHITE)
        d.line([(1030 * ss, 340 * ss), (1030 * ss, 318 * ss)], fill=NAVY, width=5 * ss)
        d.line([(1030 * ss, 340 * ss), (1048 * ss, 348 * ss)], fill=ORA, width=5 * ss)
        # window (left wall, below the board)
        SH((14, 790, 230, 1010))
        R((14, 790, 230, 1010), WOOD, 12); R((28, 804, 216, 996), (160, 215, 245), 6)
        E((140, 820, 200, 880), (255, 205, 70))
        for dx, dy, dd in [(-24, 4, 40), (0, -8, 52), (26, 4, 40)]:
            E((80 + dx - dd / 2, 900 + dy - dd / 2, 80 + dx + dd / 2, 900 + dy + dd / 2), WHITE)
        R((28, 950, 216, 996), (118, 190, 96)); R((117, 804, 125, 996), WOOD); R((28, 896, 216, 904), WOOD)
        # posters: ABC and 123
        for (px, label, bg) in [(300, 'ABC', (255, 120, 90)), (650, '123', (80, 170, 230))]:
            SH((px, 790, px + 140, 940), 8, (8, 10), 70, 8)
            R((px, 790, px + 140, 940), WHITE, 8); R((px + 10, 800, px + 130, 930), bg, 6)
            d.text(((px + 70) * ss, 865 * ss), label, font=f, fill=WHITE, anchor='mm')
            E((px + 64, 782, px + 76, 794), (229, 57, 53))
        # shelf with books + globe (right)
        SH((900, 820, 1080, WALL_Y), 8, (-12, 10))
        R((900, 820, 1080, WALL_Y), WOOD, 8)
        for y in (840, 950, 1060):
            R((914, y, 1080, y + 92), WOOD_D)
            x = 922
            for kk in range(7):
                w = 18 + (kk * 7) % 12; h = 56 + (kk * 13) % 28
                R((x, y + 92 - h, x + w, y + 92), cols[(kk + y) % 7], 3); x += w + 4
        E((930, 760, 1000, 830), (60, 140, 220)); E((950, 775, 985, 805), (90, 180, 90)); R((960, 826, 970, 840), NAVY)
        im = im.resize((W, H), Image.LANCZOS)
        # sunlight from the window
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(lay).polygon([(30, 810), (215, 810), (760, H), (160, H)], fill=(255, 246, 210, 55))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(40)))
        a = np.asarray(im).astype(np.float32)
        ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
        glow = np.exp(-(((xs - 120) / 700) ** 2 + ((ys - 900) / 900) ** 2))[..., None]
        a[..., :3] = a[..., :3] * (0.94 + 0.12 * glow)
        vig = 1 - 0.3 * np.clip(((xs - W / 2) / (W * 0.75)) ** 2 + ((ys - H * 0.5) / (H * 0.7)) ** 2, 0, 1)[..., None]
        a[..., :3] *= vig
        return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGBA').filter(ImageFilter.GaussianBlur(1.0))
    return _c(('room',), make)
