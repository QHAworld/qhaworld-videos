"""Detailed, shaded kid characters for QHA Friends (Qasim, Huda, Aisha).

Each kid is built from cached layers so animation stays fast:
  body(who)            legs, shoes, torso, clothes, hijab drape
  arm(who, side, deg)  sleeve + hand, rotated around the shoulder
  head(who, eye, mouth) face, hair / hijab, eyes, mouth
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SS = 3                      # supersampling while drawing
CW, CH = 440, 800           # character box (1x units)
INK = (38, 28, 36)
WHITE = (255, 255, 255)

KIDS = {
    'q': dict(skin=(196, 136, 98), hair=(44, 30, 24), style='short', eye=(92, 58, 34),
              shirt=(232, 98, 40), shirt2=(255, 226, 196), pants=(46, 62, 102), shoe=(40, 120, 200), lashes=False),
    'h': dict(skin=(240, 196, 160), hair=(18, 128, 118), style='hijab', eye=(110, 72, 40),
              shirt=(255, 204, 64), shirt2=(255, 255, 255), pants=(104, 72, 140), shoe=(236, 90, 120), lashes=True),
    'a': dict(skin=(150, 96, 66), hair=(30, 20, 18), style='puffs', eye=(70, 42, 26),
              shirt=(20, 140, 130), shirt2=(255, 214, 80), pants=(176, 70, 36), shoe=(250, 250, 250), lashes=True),
}

_cache = {}


def _c(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


def shade(c, f):
    return tuple(int(max(0, min(255, v * f))) for v in c)


def mix(c1, c2, t):
    return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))


class Canvas:
    """RGBA canvas in 1x units, drawn at SS for smooth edges."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new('RGBA', (w * SS, h * SS), (0, 0, 0, 0))

    def mask(self, fn):
        m = Image.new('L', self.im.size, 0)
        fn(ImageDraw.Draw(m), lambda *v: [x * SS for x in v])
        return m

    def fill(self, m, col, alpha=1.0):
        layer = Image.new('RGBA', self.im.size, col + (255,))
        if alpha < 1:
            m = m.point(lambda v: int(v * alpha))
        self.im.paste(layer, (0, 0), m) if alpha >= 1 else self.im.alpha_composite(
            Image.merge('RGBA', (*layer.split()[:3], m)))

    def grad(self, m, c1, c2, p0, p1, radial=False):
        """Fill mask m with a linear (p0->p1) or radial (centre p0, radius |p1-p0|) gradient."""
        H, W = self.im.size[1], self.im.size[0]
        ys, xs = np.mgrid[0:H, 0:W].astype(np.float32)
        x0, y0 = p0[0] * SS, p0[1] * SS
        x1, y1 = p1[0] * SS, p1[1] * SS
        if radial:
            t = np.sqrt((xs - x0) ** 2 + (ys - y0) ** 2) / max(1, math.hypot(x1 - x0, y1 - y0))
        else:
            dx, dy = x1 - x0, y1 - y0
            t = ((xs - x0) * dx + (ys - y0) * dy) / max(1, dx * dx + dy * dy)
        t = np.clip(t, 0, 1)[..., None]
        rgb = (np.array(c1, np.float32) * (1 - t) + np.array(c2, np.float32) * t).astype(np.uint8)
        layer = Image.fromarray(np.concatenate([rgb, np.array(m)[..., None]], axis=2), 'RGBA')
        self.im.alpha_composite(layer)

    def soft(self, m, col, alpha, blur):
        m = m.filter(ImageFilter.GaussianBlur(blur * SS)).point(lambda v: int(v * alpha))
        self.im.alpha_composite(Image.merge('RGBA', (*Image.new('RGB', self.im.size, col).split(), m)))

    def clip(self, m, other):
        """Return mask m limited to the painted area of mask other."""
        return Image.fromarray(np.minimum(np.array(m), np.array(other)))

    def done(self, scale):
        out = self.im.resize((int(self.w * scale), int(self.h * scale)), Image.LANCZOS)
        return out


def outline(im, col=(30, 20, 30), alpha=0.55, px=3):
    a = im.getchannel('A').filter(ImageFilter.MaxFilter(px * 2 + 1))
    a = a.point(lambda v: int(v * alpha))
    back = Image.merge('RGBA', (*Image.new('RGB', im.size, col).split(), a))
    back.alpha_composite(im)
    return back


# ---------------------------------------------------------------- body
def body(who, scale):
    k = KIDS[who]

    def make():
        cv = Canvas(CW, CH)
        cx = CW / 2
        # legs with shading
        legs = cv.mask(lambda d, s: (d.rounded_rectangle(s(cx - 72, 590, cx - 16, 748), 24 * SS, fill=255),
                                     d.rounded_rectangle(s(cx + 16, 590, cx + 72, 748), 24 * SS, fill=255)))
        cv.grad(legs, shade(k['pants'], 1.15), shade(k['pants'], 0.75), (cx - 80, 0), (cx + 80, 0))
        # shoes: colour top, white sole, lace dots
        for sx in (-1, 1):
            x0 = cx + sx * 44 - 46
            sh = cv.mask(lambda d, s: d.rounded_rectangle(s(x0, 722, x0 + 92, 776), 26 * SS, fill=255))
            cv.grad(sh, shade(k['shoe'], 1.1), shade(k['shoe'], 0.75), (0, 722), (0, 776))
            so = cv.mask(lambda d, s: d.rounded_rectangle(s(x0 - 2, 762, x0 + 94, 782), 10 * SS, fill=255))
            cv.fill(so, (245, 245, 240))
            dots = cv.mask(lambda d, s: [d.ellipse(s(x0 + 30 + j * 14, 734, x0 + 38 + j * 14, 742), fill=255) for j in range(3)])
            cv.fill(dots, (255, 255, 255) if k['shoe'] != (250, 250, 250) else (90, 90, 100))
        long_top = k['style'] == 'hijab'
        # torso
        bottom = 690 if long_top else 640
        torso = cv.mask(lambda d, s: (d.rounded_rectangle(s(cx - 118, 372, cx + 118, bottom), 70 * SS, fill=255),
                                      d.polygon(s(cx - 128, bottom, cx + 128, bottom, cx + 110, 470, cx - 110, 470), fill=255)
                                      if long_top else None))
        cv.grad(torso, shade(k['shirt'], 1.12), shade(k['shirt'], 0.78), (cx - 120, 380), (cx + 140, 640))
        if who == 'q':      # polo stripes + collar + buttons
            st = cv.mask(lambda d, s: [d.rectangle(s(0, y, CW, y + 16), fill=255) for y in range(470, 650, 44)])
            cv.fill(cv.clip(st, torso), k['shirt2'], 0.85)
            col = cv.mask(lambda d, s: (d.polygon(s(cx - 52, 376, cx - 2, 392, cx - 30, 430), fill=255),
                                        d.polygon(s(cx + 52, 376, cx + 2, 392, cx + 30, 430), fill=255)))
            cv.fill(col, (250, 248, 240))
            b = cv.mask(lambda d, s: [d.ellipse(s(cx - 5, y - 5, cx + 5, y + 5), fill=255) for y in (412, 440)])
            cv.fill(b, (250, 248, 240))
        elif who == 'h':    # little flowers on the long top
            for (fx, fy) in [(cx - 70, 560), (cx + 60, 600), (cx - 20, 650), (cx + 80, 500), (cx - 90, 470)]:
                pet = cv.mask(lambda d, s: [d.ellipse(s(fx + 12 * math.cos(a) - 8, fy + 12 * math.sin(a) - 8,
                                                        fx + 12 * math.cos(a) + 8, fy + 12 * math.sin(a) + 8), fill=255)
                                            for a in [j * 2 * math.pi / 5 for j in range(5)]])
                cv.fill(cv.clip(pet, torso), WHITE, 0.95)
                ctr = cv.mask(lambda d, s: d.ellipse(s(fx - 6, fy - 6, fx + 6, fy + 6), fill=255))
                cv.fill(ctr, (236, 110, 60))
        else:               # star print on t-shirt
            pts = []
            for j in range(10):
                r = 46 if j % 2 == 0 else 20
                a = -math.pi / 2 + j * math.pi / 5
                pts += [cx + r * math.cos(a), 520 + r * math.sin(a)]
            star = cv.mask(lambda d, s: d.polygon(s(*pts), fill=255))
            cv.grad(star, (255, 230, 110), (245, 170, 40), (cx, 470), (cx, 570))
            hem = cv.mask(lambda d, s: d.rectangle(s(0, 610, CW, 640), fill=255))
            cv.fill(cv.clip(hem, torso), shade(k['shirt'], 0.8))
        # neck + shadow under the chin
        neck = cv.mask(lambda d, s: d.rounded_rectangle(s(cx - 30, 340, cx + 30, 392), 12 * SS, fill=255))
        cv.grad(neck, shade(k['skin'], 0.8), shade(k['skin'], 0.95), (0, 340), (0, 392))
        if k['style'] == 'hijab':   # drape over the shoulders and chest
            dr = cv.mask(lambda d, s: d.polygon(s(cx - 150, 330, cx + 150, 330, cx + 132, 470, cx + 40, 500,
                                                   cx - 40, 500, cx - 132, 470), fill=255))
            cv.grad(dr, shade(k['hair'], 1.2), shade(k['hair'], 0.75), (cx - 150, 330), (cx + 150, 500))
            folds = cv.mask(lambda d, s: [d.arc(s(cx - 120 + j * 20, 380 + j * 6, cx + 120 - j * 20, 500 + j * 4),
                                                30, 150, fill=255, width=5 * SS) for j in range(3)])
            cv.fill(cv.clip(folds, dr), shade(k['hair'], 0.6), 0.6)
        im = outline(cv.im, px=3 * SS // 2)
        return im.resize((int(CW * scale), int(CH * scale)), Image.LANCZOS)
    return _c(('body', who, scale), make)


# ---------------------------------------------------------------- arms
ARM_L = 200


def arm(who, side, deg, scale):
    """Arm hanging down from the pivot at the centre of the image; rotated by deg (positive = outward)."""
    k = KIDS[who]
    d10 = int(round(deg / 3.0) * 3)

    def make():
        S = ARM_L * 2 + 40
        cv = Canvas(S, S)
        c = S / 2
        long_sleeve = who == 'h'
        sl_end = c + (175 if long_sleeve else 95)
        hand = cv.mask(lambda d, s: (d.rounded_rectangle(s(c - 24, c + 20, c + 24, c + 182), 24 * SS, fill=255),
                                     d.ellipse(s(c - 32, c + 160, c + 32, c + 222), fill=255)))
        cv.grad(hand, shade(k['skin'], 1.08), shade(k['skin'], 0.82), (c - 30, 0), (c + 30, 0))
        thumb = cv.mask(lambda d, s: d.ellipse(s(c + (14 if side > 0 else -34), c + 158, c + (34 if side > 0 else -14), c + 192), fill=255))
        cv.fill(thumb, shade(k['skin'], 0.92))
        sleeve = cv.mask(lambda d, s: d.rounded_rectangle(s(c - 33, c - 26, c + 33, sl_end), 30 * SS, fill=255))
        col = k['shirt'] if who != 'h' else k['shirt']
        cv.grad(sleeve, shade(col, 1.1), shade(col, 0.76), (c - 34, 0), (c + 34, 0))
        cuff = cv.mask(lambda d, s: d.rounded_rectangle(s(c - 34, sl_end - 16, c + 34, sl_end), 8 * SS, fill=255))
        cv.fill(cuff, shade(col, 0.72) if who != 'q' else (250, 248, 240))
        im = outline(cv.im, px=3 * SS // 2)
        im = im.rotate(d10 * side, resample=Image.BICUBIC, center=(c * SS, c * SS))
        return im.resize((int(S * scale), int(S * scale)), Image.LANCZOS)
    return _c(('arm', who, side, d10, scale), make)


# ---------------------------------------------------------------- head
HX, HY = CW / 2, 230


def _eyes(cv, k, eye, skin_mask):
    for sx in (-1, 1):
        ex, ey = HX + sx * 52, HY + 8
        sclera = cv.mask(lambda d, s: d.ellipse(s(ex - 25, ey - 29, ex + 25, ey + 29), fill=255))
        if eye == 2:
            ln = cv.mask(lambda d, s: d.arc(s(ex - 24, ey - 18, ex + 24, ey + 14), 20, 160, fill=255, width=6 * SS))
            cv.fill(ln, INK)
            continue
        cv.fill(sclera, (252, 252, 250))
        top = cv.mask(lambda d, s: d.ellipse(s(ex - 25, ey - 29, ex + 25, ey - 4), fill=255))
        cv.fill(cv.clip(top, sclera), (220, 222, 235), 0.6)
        iris = cv.mask(lambda d, s: d.ellipse(s(ex - 19, ey - 16, ex + 19, ey + 22), fill=255))
        cv.grad(cv.clip(iris, sclera), shade(k['eye'], 0.7), shade(k['eye'], 1.5), (ex, ey - 16), (ex, ey + 22))
        pup = cv.mask(lambda d, s: d.ellipse(s(ex - 10, ey - 6, ex + 10, ey + 14), fill=255))
        cv.fill(pup, (20, 14, 16))
        hl = cv.mask(lambda d, s: (d.ellipse(s(ex - 12, ey - 12, ex - 1, ey - 1), fill=255),
                                   d.ellipse(s(ex + 5, ey + 7, ex + 11, ey + 13), fill=255)))
        cv.fill(hl, WHITE)
        if eye == 1:   # eyelid half closed
            lid = cv.mask(lambda d, s: d.rectangle(s(ex - 30, ey - 34, ex + 30, ey + 2), fill=255))
            cv.fill(cv.clip(lid, sclera), shade(k['skin'], 0.95))
        # upper lash line
        lash = cv.mask(lambda d, s: d.arc(s(ex - 27, ey - (6 if eye == 1 else 31), ex + 27, ey + (30 if eye == 1 else 27)),
                                          200, 340, fill=255, width=6 * SS))
        cv.fill(lash, INK)
        if k['lashes']:
            ox = ex + sx * 24
            fl = cv.mask(lambda d, s: (d.line(s(ox, ey - 16, ox + sx * 12, ey - 26), fill=255, width=5 * SS),
                                       d.line(s(ox - sx * 6, ey - 22, ox + sx * 3, ey - 33), fill=255, width=4 * SS)))
            cv.fill(fl, INK)


def _mouth(cv, k, mouth):
    mx, my = HX, HY + 78
    lip = mix(k['skin'], (190, 60, 70), 0.55)
    if mouth == 0:
        sm = cv.mask(lambda d, s: d.arc(s(mx - 32, my - 30, mx + 32, my + 10), 25, 155, fill=255, width=6 * SS))
        cv.fill(sm, shade(lip, 0.8))
        return
    w = 22 + 6 * mouth; h = 8 + 10 * mouth
    mo = cv.mask(lambda d, s: d.chord(s(mx - w, my - h * 0.55, mx + w, my + h * 1.2), 0, 180, fill=255)
                 if mouth < 3 else d.ellipse(s(mx - w, my - h / 2, mx + w, my + h / 2 + 6), fill=255))
    cv.fill(mo, (110, 28, 40))
    teeth = cv.mask(lambda d, s: d.rectangle(s(mx - w, my - h, mx + w, my - h * 0.1 + (2 if mouth < 3 else -h * 0.2)), fill=255))
    cv.fill(cv.clip(teeth, mo), (250, 250, 248))
    tg = cv.mask(lambda d, s: d.ellipse(s(mx - w * 0.6, my + h * 0.25, mx + w * 0.6, my + h * 1.3), fill=255))
    cv.fill(cv.clip(tg, mo), (232, 108, 120))
    rim = cv.mask(lambda d, s: d.chord(s(mx - w, my - h * 0.55, mx + w, my + h * 1.2), 0, 180, outline=255, width=4 * SS)
                  if mouth < 3 else d.ellipse(s(mx - w, my - h / 2, mx + w, my + h / 2 + 6), outline=255, width=4 * SS))
    cv.fill(rim, shade(lip, 0.75))


def head(who, eye, mouth, scale):
    k = KIDS[who]

    def make():
        cv = Canvas(CW, 470)
        hair = k['hair']
        rx, ry = 138, 132
        face_box = (HX - rx, HY - ry, HX + rx, HY + ry + 6)
        # back hair / hijab
        if k['style'] == 'hijab':
            hj = cv.mask(lambda d, s: d.ellipse(s(HX - 168, HY - 182, HX + 168, HY + 196), fill=255))
            cv.grad(hj, shade(hair, 1.3), shade(hair, 0.7), (HX - 120, HY - 180), (HX + 150, HY + 190))
            folds = cv.mask(lambda d, s: [d.arc(s(HX - 160 + j * 14, HY - 170 + j * 12, HX + 160 - j * 14, HY + 190),
                                                190, 350, fill=255, width=4 * SS) for j in range(1, 4)])
            cv.fill(cv.clip(folds, hj), shade(hair, 0.6), 0.45)
            rx, ry = 116, 122
            face_box = (HX - rx, HY - ry + 6, HX + rx, HY + ry + 6)
        elif k['style'] == 'puffs':
            for sx in (-1, 1):
                pf = cv.mask(lambda d, s: d.ellipse(s(HX + sx * 132 - 70, HY - 196, HX + sx * 132 + 70, HY - 56), fill=255))
                cv.grad(pf, shade(hair, 2.2), shade(hair, 0.8), (HX + sx * 112, HY - 180), (HX + sx * 150, HY - 50), radial=True)
                tex = cv.mask(lambda d, s: [d.ellipse(s(HX + sx * 132 + 50 * math.cos(a) - 9, HY - 126 + 50 * math.sin(a) - 9,
                                                        HX + sx * 132 + 50 * math.cos(a) + 9, HY - 126 + 50 * math.sin(a) + 9), fill=255)
                                            for a in np.linspace(0, 2 * math.pi, 14)])
                cv.fill(cv.clip(tex, pf), shade(hair, 2.4), 0.35)
                tie = cv.mask(lambda d, s: d.ellipse(s(HX + sx * 95 - 18, HY - 108, HX + sx * 95 + 18, HY - 72), fill=255))
                cv.fill(tie, (236, 90, 140))
            base = cv.mask(lambda d, s: d.ellipse(s(HX - 152, HY - 160, HX + 152, HY + 80), fill=255))
            cv.grad(base, shade(hair, 2.0), shade(hair, 0.8), (HX - 60, HY - 160), (HX + 60, HY + 80))
        else:
            base = cv.mask(lambda d, s: d.ellipse(s(HX - 150, HY - 162, HX + 150, HY + 70), fill=255))
            cv.grad(base, shade(hair, 1.8), shade(hair, 0.8), (HX - 60, HY - 160), (HX + 60, HY + 70))
        # ears
        if k['style'] != 'hijab':
            for sx in (-1, 1):
                ear = cv.mask(lambda d, s: d.ellipse(s(HX + sx * (rx - 4) - 26, HY - 4, HX + sx * (rx - 4) + 26, HY + 56), fill=255))
                cv.fill(ear, shade(k['skin'], 0.92))
                inn = cv.mask(lambda d, s: d.ellipse(s(HX + sx * (rx + 2) - 12, HY + 10, HX + sx * (rx + 2) + 12, HY + 42), fill=255))
                cv.fill(inn, shade(k['skin'], 0.78))
        # face with soft lighting
        face = cv.mask(lambda d, s: d.ellipse(s(*face_box), fill=255))
        cv.grad(face, shade(k['skin'], 1.12), shade(k['skin'], 0.84), (HX - 50, HY - 60), (HX + 130, HY + 140), radial=True)
        # under-scarf band for hijab
        if k['style'] == 'hijab':
            band = cv.mask(lambda d, s: d.arc(s(face_box[0] - 4, face_box[1] - 4, face_box[2] + 4, face_box[3] + 4),
                                              0, 360, fill=255, width=7 * SS))
            cv.fill(band, shade(hair, 1.45))
            pin = cv.mask(lambda d, s: d.ellipse(s(HX + 100, HY + 100, HX + 118, HY + 118), fill=255))
            cv.fill(pin, (255, 214, 90))
        # fringe / hairline
        if k['style'] == 'short':
            tufts = cv.mask(lambda d, s: (d.chord(s(HX - rx - 8, HY - ry - 26, HX + rx + 8, HY + 40), 182, 358, fill=255),
                                          [d.ellipse(s(HX + x - 30, HY - 104 + abs(x) * 0.25, HX + x + 30, HY - 52 + abs(x) * 0.25), fill=255)
                                           for x in range(-100, 101, 40)]))
            cv.grad(tufts, shade(hair, 1.9), shade(hair, 0.9), (HX, HY - 160), (HX, HY - 40))
            sheen = cv.mask(lambda d, s: d.arc(s(HX - 110, HY - 150, HX + 70, HY - 40), 200, 260, fill=255, width=9 * SS))
            cv.fill(sheen, shade(hair, 3.2), 0.55)
        elif k['style'] == 'puffs':
            fr = cv.mask(lambda d, s: d.chord(s(HX - rx - 6, HY - ry - 18, HX + rx + 6, HY + 30), 188, 352, fill=255))
            cv.grad(fr, shade(hair, 2.2), shade(hair, 0.9), (HX, HY - 160), (HX, HY - 50))
            hb = cv.mask(lambda d, s: d.arc(s(HX - rx - 4, HY - ry - 12, HX + rx + 4, HY + 70), 195, 345, fill=255, width=16 * SS))
            cv.fill(hb, (236, 90, 140))
            sheen = cv.mask(lambda d, s: d.arc(s(HX - 100, HY - 140, HX + 40, HY - 50), 205, 255, fill=255, width=8 * SS))
            cv.fill(sheen, shade(hair, 4.0), 0.5)
        # shadow under the fringe
        hs = cv.mask(lambda d, s: d.chord(s(HX - rx, HY - ry - 10, HX + rx, HY - 20), 180, 360, fill=255))
        cv.soft(cv.clip(hs, face), shade(k['skin'], 0.6), 0.35, 6)
        # cheeks
        ch = cv.mask(lambda d, s: [d.ellipse(s(HX + sx * 82 - 26, HY + 48, HX + sx * 82 + 26, HY + 74), fill=255) for sx in (-1, 1)])
        cv.soft(ch, (236, 100, 110), 0.45, 5)
        # brows
        br = cv.mask(lambda d, s: [d.arc(s(HX + sx * 54 - 28, HY - 56, HX + sx * 54 + 28, HY - 22), 205, 335, fill=255, width=8 * SS)
                                   for sx in (-1, 1)])
        cv.fill(br, shade(k['hair'], 0.9) if k['style'] != 'hijab' else (60, 40, 30))
        _eyes(cv, k, eye, face)
        # nose
        ns = cv.mask(lambda d, s: d.arc(s(HX - 14, HY + 28, HX + 14, HY + 52), 20, 160, fill=255, width=5 * SS))
        cv.fill(ns, shade(k['skin'], 0.72))
        nh = cv.mask(lambda d, s: d.ellipse(s(HX - 6, HY + 26, HX + 2, HY + 34), fill=255))
        cv.fill(nh, shade(k['skin'], 1.25), 0.6)
        _mouth(cv, k, mouth)
        im = outline(cv.im, px=3 * SS // 2)
        return im.resize((int(CW * scale), int(470 * scale)), Image.LANCZOS)
    return _c(('head', who, eye, mouth, scale), make)


def contact_shadow(w):
    def make():
        im = Image.new('RGBA', (w + 80, 90), (0, 0, 0, 0))
        ImageDraw.Draw(im).ellipse([40, 25, w + 40, 65], fill=(40, 20, 10, 110))
        return im.filter(ImageFilter.GaussianBlur(10))
    return _c(('shadow', w), make)


def draw_kid(base, who, cx, feet_y, scale, eye, mouth, bob=0.0, head_bob=0.0, arm_l=8, arm_r=8):
    """Composite one kid onto base. cx = centre x, feet_y = bottom of shoes."""
    top = feet_y - 782 * scale + bob
    sh = contact_shadow(int(260 * scale))
    base.alpha_composite(sh, (int(cx - sh.width / 2), int(feet_y - 45)))
    b = body(who, scale)
    x0 = int(cx - b.width / 2); y0 = int(top)
    base.alpha_composite(b, (x0, y0))
    for side, deg in ((-1, arm_l), (1, arm_r)):
        a = arm(who, side, deg, scale)
        px = cx + side * 100 * scale
        py = top + 402 * scale
        base.alpha_composite(a, (int(px - a.width / 2), int(py - a.height / 2)))
    h = head(who, eye, mouth, scale)
    base.alpha_composite(h, (int(cx - h.width / 2), int(top + head_bob)))
