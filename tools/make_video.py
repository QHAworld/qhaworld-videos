"""Make one QHA World learning video (1080x1920, 30 fps, with music and sound effects).

Usage: python3 -I make_video.py EPISODE_NUMBER OUT.mp4 [--stills DIR]
EPISODE_NUMBER is 0-based (see content.py).
"""
import math, os, sys, subprocess, wave, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import cairosvg

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import episode  # noqa: E402

W, H, FPS = 1080, 1920, 30
YEL = (255, 210, 63); ORA = (226, 87, 28); TEAL = (15, 127, 117); NAVY = (27, 42, 74)
RUST = (180, 68, 26); WHITE = (255, 255, 255); CREAM = (255, 248, 231)
F8 = os.path.join(HERE, 'fonts', 'baloo800.ttf')
F7 = os.path.join(HERE, 'fonts', 'baloo700.ttf')
FAR = os.path.join(HERE, 'fonts', 'baloo800ar.ttf')
ICONS = os.path.join(HERE, 'icons')
SR = 44100


def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------- sprites ----------
_cache = {}


def cached(key, fn):
    if key not in _cache:
        _cache[key] = fn()
    return _cache[key]


def disc(d, fill, border=0, bcol=None, ss=4):
    D = (d + 2 * border) * ss
    im = Image.new('RGBA', (D, D), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    if border:
        dr.ellipse([0, 0, D - 1, D - 1], fill=bcol)
    b = border * ss
    dr.ellipse([b, b, D - 1 - b, D - 1 - b], fill=fill)
    return im.resize((d + 2 * border, d + 2 * border), Image.LANCZOS)


def text(s, size, col, font=F8, maxw=960, pad=24, rtl=False):
    def make():
        sz = size
        while True:
            f = ImageFont.truetype(font, sz)
            kw = {'direction': 'rtl'} if rtl else {}
            l, t, r, b = f.getbbox(s, **kw)
            if r - l <= maxw or sz < 30:
                break
            sz = int(sz * 0.92)
        im = Image.new('RGBA', (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((pad - l, pad - t), s, font=f, fill=col, **kw)
        return im
    return cached(('t', s, size, col, font, maxw, rtl), make)


def pill(s, size, bg, fg):
    def make():
        f = ImageFont.truetype(F8, size)
        l, t, r, b = f.getbbox(s)
        w, h = r - l + 110, b - t + 64
        ss = 4
        im = Image.new('RGBA', (w * ss, h * ss), (0, 0, 0, 0))
        ImageDraw.Draw(im).rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], radius=h * ss // 2, fill=bg)
        im = im.resize((w, h), Image.LANCZOS)
        ImageDraw.Draw(im).text((w / 2, h / 2), s, font=f, fill=fg, anchor='mm')
        return im
    return cached(('p', s, size, bg, fg), make)


def icon(code, size):
    def make():
        import io
        png = cairosvg.svg2png(url=os.path.join(ICONS, code + '.svg'), output_width=size, output_height=size)
        return Image.open(io.BytesIO(png)).convert('RGBA')
    return cached(('i', code, size), make)


def shape(kind, size, col):
    def make():
        ss = 4; S = size * ss
        im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        d = ImageDraw.Draw(im); c = hexrgb(col); m = S * 0.06
        if kind == 'circle':
            d.ellipse([m, m, S - m, S - m], fill=c)
        elif kind == 'square':
            d.rounded_rectangle([m * 2, m * 2, S - m * 2, S - m * 2], radius=S * 0.05, fill=c)
        elif kind == 'rectangle':
            d.rounded_rectangle([m, S * 0.25, S - m, S * 0.75], radius=S * 0.04, fill=c)
        elif kind == 'oval':
            d.ellipse([m, S * 0.2, S - m, S * 0.8], fill=c)
        elif kind == 'triangle':
            d.polygon([(S / 2, m), (S - m, S - m * 1.5), (m, S - m * 1.5)], fill=c)
        elif kind == 'diamond':
            d.polygon([(S / 2, m), (S - m * 2, S / 2), (S / 2, S - m), (m * 2, S / 2)], fill=c)
        elif kind == 'star':
            pts = []
            for k in range(10):
                r = S * (0.47 if k % 2 == 0 else 0.2)
                a = -math.pi / 2 + k * math.pi / 5
                pts.append((S / 2 + r * math.cos(a), S * 0.53 + r * math.sin(a)))
            d.polygon(pts, fill=c)
        elif kind == 'heart':
            r = S * 0.24
            d.ellipse([S * 0.08, S * 0.12, S * 0.08 + 2 * r, S * 0.12 + 2 * r], fill=c)
            d.ellipse([S * 0.92 - 2 * r, S * 0.12, S * 0.92, S * 0.12 + 2 * r], fill=c)
            d.polygon([(S * 0.1, S * 0.42), (S * 0.9, S * 0.42), (S / 2, S * 0.92)], fill=c)
        return im.resize((size, size), Image.LANCZOS)
    return cached(('s', kind, size, col), make)


def diamond_spr(s, col):
    def make():
        ss = 4; S = s * ss
        im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(im).polygon([(S / 2, 0), (S, S / 2), (S / 2, S), (0, S / 2)], fill=col)
        return im.resize((s, s), Image.LANCZOS)
    return cached(('d', s, col), make)


# ---------- easing / compositing ----------
def clamp(x): return max(0.0, min(1.0, x))


def out_back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def out_cubic(x): x = clamp(x); return 1 - (1 - x) ** 3


def paste(base, spr, cx, cy, scale=1.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0.01:
        return
    s = spr
    if abs(scale - 1) > 1e-3:
        s = spr.resize((max(1, int(spr.width * scale)), max(1, int(spr.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        s = s.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * alpha)))
    base.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


# ---------- background ----------
def background(bg):
    def make():
        im = Image.new('RGBA', (W, H), bg + (255,))
        paste(im, disc(700, ORA), -110, -90)
        paste(im, disc(640, TEAL), 1180, 2000)
        paste(im, disc(130, NAVY), 985, 190)
        paste(im, disc(110, NAVY), 110, 1740)
        paste(im, disc(60, ORA), 300, 1860)
        return im
    return cached(('bg', bg), make)


SERIES = {
    'abc': ('ABC', 'with QHA World', YEL),
    'arabic': ('الحروف العربية', 'Arabic letters', YEL),
    'colors': ('Colors!', 'with QHA World', CREAM),
    'shapes': ('Shapes!', 'with QHA World', CREAM),
    'numbers': ('1 2 3', "Let's count!", CREAM),
}


# ---------- segments ----------
class Seg:
    def __init__(self, dur, draw, sounds=()):
        self.dur, self.draw, self.sounds = dur, draw, list(sounds)


def qha_discs(im, t, cy, d=180, t0=0.0):
    cols = [(ORA, 'Q'), (TEAL, 'H'), (NAVY, 'A')]
    for j in (2, 1, 0):
        def mk(j=j):
            s = disc(d, cols[j][0], 10, YEL)
            ImageDraw.Draw(s).text((s.width / 2, s.height / 2 + 4), cols[j][1],
                                   font=ImageFont.truetype(F8, int(d * 0.65)), fill=WHITE, anchor='mm')
            return s
        spr = cached(('qd', j, d), mk)
        paste(im, spr, W / 2 + (j - 1) * d * 0.78, cy, out_back((t - t0 - 0.2 * j) / 0.4))


def seg_intro(ep):
    title, sub, _ = SERIES[ep['series']]
    rtl = ep['series'] == 'arabic'

    def draw(im, t):
        qha_discs(im, t, 640)
        a = out_back((t - 0.7) / 0.5)
        paste(im, text(title, 170, NAVY, FAR if rtl else F8, rtl=rtl), W / 2, 960, 0.6 + 0.4 * a, clamp((t - 0.7) / 0.2))
        a = out_cubic((t - 1.2) / 0.4)
        paste(im, text(sub, 70, RUST, F7), W / 2, 1130 + 30 * (1 - a), 1, a)
    return Seg(2.8, draw, [(0.0, 'pop', 0), (0.2, 'pop', 1), (0.4, 'pop', 2), (0.7, 'chime', 0)])


def seg_outro(ep):
    def draw(im, t):
        qha_discs(im, t, 640, 160)
        a = out_back((t - 0.5) / 0.5)
        paste(im, text('Great job!', 150, NAVY), W / 2, 920, 0.6 + 0.4 * a, clamp((t - 0.5) / 0.2))
        a = out_cubic((t - 1.0) / 0.4)
        pulse = 1 + 0.03 * math.sin((t - 1.4) * 5) * clamp((t - 1.4) / 0.3)
        paste(im, pill('Follow QHA World for more!', 54, NAVY, WHITE), W / 2, 1150 + 80 * (1 - a), pulse, a)
    return Seg(3.2, draw, [(0.0, 'pop', 0), (0.2, 'pop', 1), (0.4, 'pop', 2), (0.5, 'chime', 1)])


def countdown(im, t, t0, cy):
    for k in range(3):
        on = t >= t0 + k * 0.6
        col = ORA if on else (220, 220, 220)
        sc = out_back((t - t0 - k * 0.6) / 0.25) if on else 1.0
        paste(im, disc(46, col), W / 2 + (k - 1) * 90, cy, sc if on else 1.0)


def seg_colors(item):
    name, col, code = item
    c = hexrgb(col)

    def draw(im, t):
        paste(im, text('What color is this?', 84, NAVY), W / 2, 380, 1, out_cubic(t / 0.3))
        bob = 12 * math.sin(t * 3)
        paste(im, icon(code, 520), W / 2, 800 + bob, out_back(t / 0.45))
        if t < 2.5:
            countdown(im, t, 0.6, 1170)
        else:
            a = out_back((t - 2.5) / 0.45)
            paste(im, text(name, 190, c), W / 2, 1230, 0.5 + 0.5 * a, clamp((t - 2.5) / 0.15))
    return Seg(5.0, draw, [(0.0, 'pop', 0), (0.6, 'tick', 0), (1.2, 'tick', 0), (1.8, 'tick', 0), (2.5, 'chime', 2)])


def seg_shapes(item):
    name, kind, col = item

    def draw(im, t):
        paste(im, text('What shape is this?', 84, NAVY), W / 2, 380, 1, out_cubic(t / 0.3))
        rot = 0
        paste(im, shape(kind, 520, col), W / 2, 800 + 10 * math.sin(t * 3), out_back(t / 0.45))
        if t < 2.5:
            countdown(im, t, 0.6, 1170)
        else:
            a = out_back((t - 2.5) / 0.45)
            paste(im, text(name, 180, hexrgb(col)), W / 2, 1230, 0.5 + 0.5 * a, clamp((t - 2.5) / 0.15))
    return Seg(4.6, draw, [(0.0, 'pop', 1), (0.6, 'tick', 0), (1.2, 'tick', 0), (1.8, 'tick', 0), (2.5, 'chime', 2)])


def seg_abc(item):
    L, word, code = item

    def draw(im, t):
        hdr = f'{L} is for...' if t < 1.8 else f'{L} is for {word}'
        paste(im, text(hdr, 80, RUST), W / 2, 300, 1, out_cubic(t / 0.3))
        paste(im, text(f'{L} {L.lower()}', 300, NAVY), W / 2, 620, out_back(t / 0.45))
        a = out_back((t - 1.8) / 0.45)
        paste(im, icon(code, 380), W / 2, 1020 + 10 * math.sin(t * 3), a)
        paste(im, text(word, 130, TEAL), W / 2, 1330, 1, out_cubic((t - 2.1) / 0.3))
    return Seg(5.0, draw, [(0.0, 'pop', 0), (1.8, 'pop', 2), (2.1, 'chime', 0)])


def seg_arabic(item):
    L, lname, word, eng, code = item

    def draw(im, t):
        paste(im, text(L, 360, NAVY, FAR, rtl=True), W / 2, 520, out_back(t / 0.45))
        paste(im, text(lname, 90, RUST, FAR, rtl=True), W / 2, 790, 1, out_cubic((t - 0.4) / 0.3))
        a = out_back((t - 2.0) / 0.45)
        paste(im, icon(code, 330), W / 2, 1060 + 10 * math.sin(t * 3), a)
        paste(im, text(word, 120, TEAL, FAR, rtl=True), W / 2, 1320, 1, out_cubic((t - 2.3) / 0.3))
        paste(im, text(eng, 56, NAVY, F7), W / 2, 1440, 1, out_cubic((t - 2.5) / 0.3))
    return Seg(5.4, draw, [(0.0, 'pop', 0), (2.0, 'pop', 2), (2.3, 'chime', 1)])


def seg_number(n, code):
    from content import NUM_WORDS, NUM_AR
    per = 0.22
    cols = 5 if n > 4 else n
    rows = math.ceil(n / cols)
    size = 150 if n > 5 else 170
    gap = 20

    def draw(im, t):
        paste(im, text(str(n), 300, NAVY), W / 2 - 150, 520, out_back(t / 0.4))
        paste(im, text(NUM_WORDS[n], 96, RUST), W / 2 + 170, 470, 1, out_cubic((t - 0.2) / 0.3))
        paste(im, text(NUM_AR[n], 80, TEAL, FAR, rtl=True), W / 2 + 170, 590, 1, out_cubic((t - 0.3) / 0.3))
        for k in range(n):
            r, c = divmod(k, cols)
            in_row = min(cols, n - r * cols)
            x = W / 2 + (c - (in_row - 1) / 2) * (size + gap)
            y = 1000 + (r - (rows - 1) / 2) * (size + gap)
            paste(im, icon(code, size), x, y, out_back((t - 0.6 - k * per) / 0.3))
    dur = 1.0 + n * per + 1.6
    snd = [(0.0, 'pop', 0)] + [(0.6 + k * per, 'tick', k) for k in range(n)] + [(0.6 + n * per, 'chime', 0)]
    return Seg(dur, draw, snd)


def build_segments(ep):
    segs = [seg_intro(ep)]
    s = ep['series']
    for it in ep['items']:
        if s == 'colors': segs.append(seg_colors(it))
        elif s == 'shapes': segs.append(seg_shapes(it))
        elif s == 'abc': segs.append(seg_abc(it))
        elif s == 'arabic': segs.append(seg_arabic(it))
        elif s == 'numbers': segs.append(seg_number(it, ep['icon']))
    segs.append(seg_outro(ep))
    return segs


# ---------- audio ----------
def note(semi):  # semitones from A4
    return 440 * 2 ** (semi / 12)


def sfx(kind, k):
    if kind == 'pop':
        tt = np.arange(int(SR * 0.16)) / SR
        f0 = [440, 554, 659][k % 3] * (1 + 1.5 * np.exp(-tt * 40))
        return 0.5 * np.sin(2 * np.pi * np.cumsum(f0) / SR) * np.exp(-tt * 22)
    if kind == 'tick':
        tt = np.arange(int(SR * 0.12)) / SR
        f = 880 * 2 ** ((k % 8) / 12)
        return 0.3 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 35)
    tt = np.arange(int(SR * 1.2)) / SR
    chords = [[523.25, 659.25, 783.99], [587.33, 739.99, 880.0], [783.99, 987.77, 1174.66]]
    return sum(0.22 * np.sin(2 * np.pi * f * tt) * np.exp(-tt * 3.5) for f in chords[k % 3])


def music(dur, seed):
    rng = np.random.default_rng(seed)
    bpm = [112, 118, 124, 128][seed % 4]
    key = [0, 2, -3, 5, -2][seed % 5]
    beat = 60 / bpm; bar = 4 * beat
    n = int(SR * dur); out = np.zeros(n)

    def add(t0, sig, g):
        s = int(t0 * SR)
        if s < n:
            e = min(n, s + len(sig)); out[s:e] += g * sig[:e - s]
    # I-V-vi-IV in C (semitones from A4: C5 = 3)
    prog = [[3, 7, 10], [-2, 2, 5], [0, 3, 7], [-4, 0, 3]]
    roots = [-21, -26, -24, -28]
    scale = [3, 5, 7, 8, 10, 12, 14, 15]
    t = 0.0; b = 0
    while t < dur:
        ch = [x + key for x in prog[b % 4]]
        tt = np.arange(int(SR * bar)) / SR
        env = np.minimum(1, tt / 0.15) * np.minimum(1, (bar - tt) / 0.2)
        add(t, sum(np.sin(2 * np.pi * note(x) * tt) for x in ch) / 3 * env, 0.08)
        for k in range(4):
            tb = np.arange(int(SR * 0.45)) / SR
            f = note(roots[b % 4] + key) * (1 if k % 2 == 0 else 2)
            tri = 2 * np.abs(2 * ((f * tb) % 1) - 1) - 1
            add(t + k * beat, tri * np.exp(-tb * 6), 0.2)
            if k in (0, 2):
                tk = np.arange(int(SR * 0.25)) / SR
                fk = 60 + 90 * np.exp(-tk * 30)
                add(t + k * beat, np.sin(2 * np.pi * np.cumsum(fk) / SR) * np.exp(-tk * 14), 0.3)
        for k in range(8):
            if rng.random() < 0.8:
                m = ch[rng.integers(0, 3)] if k % 2 == 0 else scale[rng.integers(0, len(scale))] + key
                tm = np.arange(int(SR * 0.4)) / SR
                f = note(m + 12 * (rng.random() < 0.3))
                sig = (np.sin(2 * np.pi * f * tm) + 0.3 * np.sin(2 * np.pi * 4 * f * tm) * np.exp(-tm * 30)) * np.exp(-tm * 9)
                add(t + k * beat / 2, sig, 0.13)
            ts = np.arange(int(SR * 0.05)) / SR
            noise = np.diff(np.concatenate([[0], rng.standard_normal(len(ts))])) * np.exp(-ts * 60)
            add(t + k * beat / 2, noise, 0.035 if k % 2 == 0 else 0.055)
        t += bar; b += 1
    fi, fo = int(0.3 * SR), int(1.0 * SR)
    out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    return out / max(1e-6, np.abs(out).max())


# ---------- render ----------
def render(n, out_path, stills_dir=None):
    ep = episode(n)
    segs = build_segments(ep)
    bg = background(SERIES[ep['series']][2])
    starts, t = [], 0.0
    for s in segs:
        starts.append(t); t += s.dur
    total = t
    nframes = int(round(total * FPS))

    def frame(i):
        tt = i / FPS
        k = max(j for j in range(len(segs)) if starts[j] <= tt + 1e-9)
        lt = tt - starts[k]
        im = bg.copy()
        # twinkles
        for (x, y, ph, sz, col) in [(880, 600, 0.0, 40, WHITE), (150, 1500, 1.7, 32, WHITE), (930, 1480, 3.1, 28, ORA)]:
            paste(im, diamond_spr(sz, col), x, y, 0.8 + 0.25 * math.sin(tt * 3.2 + ph))
        # fade between segments
        segs[k].draw(im, lt)
        rem = segs[k].dur - lt
        if rem < 0.25 and k < len(segs) - 1:
            a = 1 - rem / 0.25
            over = bg.copy(); im = Image.blend(im, over, a * 0.9)
        return im.convert('RGB')

    if stills_dir:
        os.makedirs(stills_dir, exist_ok=True)
        for k, s in enumerate(segs):
            frame(int((starts[k] + s.dur * 0.75) * FPS)).save(os.path.join(stills_dir, f'seg{k}.png'))
        return ep

    tmpd = tempfile.mkdtemp()
    vtmp = os.path.join(tmpd, 'v.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20',
                          '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vtmp], stdin=subprocess.PIPE)
    for i in range(nframes):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('video encode failed')

    mus = music(total, n) * 0.5
    fx = np.zeros_like(mus)
    for k, s in enumerate(segs):
        for (t0, kind, j) in s.sounds:
            sig = sfx(kind, j); a = int((starts[k] + t0) * SR)
            if a < len(fx):
                e = min(len(fx), a + len(sig)); fx[a:e] += sig[:e - a]
    mix = mus + 0.8 * fx
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wpath = os.path.join(tmpd, 'a.wav')
    with wave.open(wpath, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    otmp = out_path + '.part.mp4'
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vtmp, '-i', wpath, '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', otmp])
    if r.returncode != 0:
        raise SystemExit('mux failed')
    os.replace(otmp, out_path)
    return ep


if __name__ == '__main__':
    n = int(sys.argv[1]); out = sys.argv[2]
    stills = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == '--stills' else None
    ep = render(n, out, stills)
    print(ep['title'])
