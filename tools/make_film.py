"""Make one short family film (older audience) from tools/films.py.

Usage: python3 -I tools/make_film.py FILM_INDEX OUT.mp4 [--still SECONDS PNG]
Cinematic look: chapter cards ("Age 6"), slow camera push, fades through black, film subtitles,
soft piano music; characters breathe, sway, blink, nod and talk (mouth follows the voice).
"""
import math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from make_video import W, H, FPS, SR, clamp  # noqa: E402
from make_story3d import face_points, talk, blink, pose  # noqa: E402
from films import FILMS  # noqa: E402

VOICES = os.environ.get('QHA_VOICES', '/home/claude/voices')
MODEL = os.path.join(VOICES, 'en_US-libritts_r-medium.onnx')
SERIF = os.path.join(HERE, 'fonts', 'playfair.ttf')
BODY = os.path.join(HERE, 'fonts', 'lora.ttf')
FEET_Y = 1620
SUB_Y = 1760
TITLE_T = 3.2          # title card
CARD_T = 1.6           # "Age 6" card at the start of each scene
END_T = 4.2            # ending card


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def is_urdu(s):
    return any('\u0600' <= ch <= '\u06ff' for ch in s)


def text_img(s, f, col=(255, 255, 255), stroke=0, maxw=940, spacing=10):
    kw = {'direction': 'rtl', 'language': 'ur'} if is_urdu(s) else {}
    words, lines, cur = s.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if f.getlength(t, **kw) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = wd
    lines.append(cur)
    asc, desc = f.getmetrics()
    lh = asc + desc + spacing
    w = int(max(f.getlength(l, **kw) for l in lines)) + 2 * stroke + 40
    h = lh * len(lines) + 2 * stroke + 20
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text((w / 2, 10 + stroke + i * lh), l, font=f, fill=col, anchor='ma', stroke_width=stroke,
               stroke_fill=(0, 0, 0, 220), **kw)
    return im


def put(base, spr, cx, cy, alpha=1.0, scale=1.0):
    if alpha <= 0.01:
        return
    s = spr
    if abs(scale - 1) > 1e-3:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.BILINEAR)
    if alpha < 0.999:
        s = s.copy(); s.putalpha(s.getchannel('A').point(lambda v: int(v * alpha)))
    base.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


# ---------- voice ----------
_voice = None


def synth(c, s, tmpd, tag):
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    global _voice
    raw = os.path.join(tmpd, f'r{tag}.wav'); out = os.path.join(tmpd, f'v{tag}.wav')
    if c.get('model'):
        vs = globals().setdefault('_voices', {})
        if c['model'] not in vs:
            vs[c['model']] = PiperVoice.load(os.path.join(VOICES, c['model']))
        with wave.open(raw, 'wb') as w:
            vs[c['model']].synthesize_wav(s, w, syn_config=SynthesisConfig(length_scale=c['speed']))
    else:
        if _voice is None:
            _voice = PiperVoice.load(MODEL)
        with wave.open(raw, 'wb') as w:
            _voice.synthesize_wav(s, w, syn_config=SynthesisConfig(speaker_id=c['spk'], length_scale=c['speed']))
    with wave.open(raw) as w:
        sr = w.getframerate()
    ratio = 2 ** (c['semi'] / 12)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af',
                    f'asetrate={sr * ratio:.0f},aresample={SR},atempo={1 / ratio:.4f},'
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                    '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', out], check=True)
    with wave.open(out) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768


# ---------- soft piano ----------
def piano(dur, seed=0):
    n = int(SR * dur) + SR; out = np.zeros(n)
    rng = np.random.default_rng(seed)

    def nf(m):
        return 440 * 2 ** ((m - 69) / 12)

    def key(t0, m, g, length=2.6):
        tt = np.arange(int(SR * length)) / SR
        f = nf(m)
        sig = sum(a * np.sin(2 * np.pi * f * h * tt) * np.exp(-tt * (2.2 + h * 0.9)) for h, a in
                  [(1, 1.0), (2, 0.45), (3, 0.18), (4, 0.08)])
        sig *= np.minimum(1, tt / 0.006)
        s = int(t0 * SR)
        if s >= n:
            return
        e = min(n, s + len(sig)); out[s:e] += g * sig[:e - s]
    bpm = 66; beat = 60 / bpm
    prog = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [57, 60, 64]), (41, [57, 60, 65])]   # C G/B Am F
    melody = [76, 74, 72, 74, 76, 79, 77, 76, 74, 72, 71, 72, 69, 71, 72, 74]
    t = 0.0; b = 0
    while t < dur:
        root, ch = prog[b % 4]
        key(t, root - 12, 0.22, 4.0); key(t, root, 0.12, 3.0)
        for i in range(4):
            key(t + i * beat, ch[i % 3] + (12 if i == 3 else 0), 0.07 + 0.02 * rng.random(), 2.2)
        if b >= 2:
            m = melody[(b * 2) % len(melody)]
            key(t + 0.02, m, 0.09, 3.0); key(t + 2 * beat, melody[(b * 2 + 1) % len(melody)], 0.07, 3.0)
        t += 4 * beat; b += 1
    out = out[:int(SR * dur)]
    # simple room reverb
    rev = np.zeros_like(out)
    for d, g in [(0.031, 0.35), (0.047, 0.3), (0.071, 0.25), (0.113, 0.2), (0.173, 0.15)]:
        k = int(d * SR); rev[k:] += g * out[:-k]
    out = out + 0.6 * rev
    fade = np.minimum(1, np.arange(len(out)) / (SR * 1.5)) * np.minimum(1, (len(out) - np.arange(len(out))) / (SR * 3))
    return out / (np.abs(out).max() + 1e-9) * fade


# ---------- pictures ----------
def load_bg(path):
    im = Image.open(path).convert('RGB')
    S = int(H * 1.08)
    im = im.resize((S, S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.0))
    return im


def bg_frame(bg, p, drift):
    z = 1.0 + 0.06 * clamp(p)
    ch = bg.height / 1.08 / z
    cw = ch * W / H
    x0 = (bg.width - cw) / 2 + drift * (clamp(p) - 0.5) * 60; y0 = (bg.height - ch) * 0.55
    return bg.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)


def vignette():
    v = Image.new('L', (W, H), 0)
    ImageDraw.Draw(v).ellipse([-W * 0.35, -H * 0.2, W * 1.35, H * 1.2], fill=255)
    v = v.filter(ImageFilter.GaussianBlur(160))
    return Image.eval(v, lambda x: 255 - x)


def render(k, out_path, still=None):
    film = FILMS[k]
    fdir = os.path.join(ROOT, 'films', film['slug'])
    cast = {}
    for cid, c in film['cast'].items():
        im = Image.open(os.path.join(fdir, (c.get('img') or cid) + '.png')).convert('RGBA')
        im = im.resize((int(im.width * c['h'] / im.height), c['h']), Image.LANCZOS)
        cast[cid] = dict(c, img=im, face=face_points(im))
    bgs = {sc['bg']: load_bg(os.path.join(fdir, f"bg_{sc['bg']}.png")) for sc in film['scenes']}
    tmpd = tempfile.mkdtemp()
    t = TITLE_T
    scenes, tracks = [], []
    for i, sc in enumerate(film['scenes']):
        t0 = t; t += CARD_T; lines = []
        for j, (who, s) in enumerate(sc['lines']):
            x = synth(cast[who], s, tmpd, f'{i}_{j}')
            dur = len(x) / SR
            lines.append(dict(who=who, text=s, t0=t, t1=t + dur))
            tracks.append((t, x, who))
            t += dur + 0.75
        t += 0.9
        scenes.append(dict(sc, t0=t0, t1=t, lines=lines))
    total = t + END_T
    nf = int(total * FPS) + 2
    hop = SR // FPS
    freqs = np.fft.rfftfreq(hop, 1 / SR); win = np.hanning(hop)
    env = {c: np.zeros(nf) for c in cast}; rnd = {c: np.zeros(nf) for c in cast}; act = {c: np.zeros(nf) for c in cast}
    for t0, x, c in tracks:
        for fi in range(len(x) // hop):
            g = int(t0 * FPS) + fi
            if g >= nf:
                break
            seg = x[fi * hop:(fi + 1) * hop]
            env[c][g] = np.sqrt((seg ** 2).mean())
            sp = np.abs(np.fft.rfft(seg * win)); cen = (sp * freqs).sum() / (sp.sum() + 1e-9)
            rnd[c][g] = clamp((2600 - cen) / 1800)
        act[c][int(t0 * FPS):int((t0 + len(x) / SR + 0.2) * FPS)] = 1
    for c in cast:
        e = env[c]; m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1
        env[c] = np.clip(np.convolve(np.clip(e / m, 0, 1.2), [0.2, 0.6, 0.2], 'same'), 0, 1)
        rnd[c] = np.convolve(rnd[c], [0.25, 0.5, 0.25], 'same')
        act[c] = np.convolve(act[c], np.ones(9) / 9, 'same')
    rng = np.random.default_rng(k + 11)
    blinks = {c: sorted(rng.uniform(0, total, int(total / 3.0))) for c in cast}
    phase = {c: i * 1.7 for i, c in enumerate(cast)}

    f_title = font(SERIF, 150, 700); f_tag = font(BODY, 52, 400); f_card = font(SERIF, 120, 700)
    f_sub = font(BODY, 54, 600); f_end = font(SERIF, 84, 700)
    title = text_img(film['title'], f_title)
    tagline = text_img(film['tagline'], f_tag, (235, 225, 205))
    cards = [text_img(sc['label'], f_card) for sc in scenes]
    ending = [text_img(s, f_end) for s in film['ending']]
    vig = vignette()
    sub_cache = {}

    def frame(f):
        tt = f / FPS
        if tt < TITLE_T:                                      # title on a dark, slowly revealed first scene
            sc = scenes[0]
            im = bg_frame(bgs[sc['bg']], 0, 1).convert('RGBA')
            im = Image.blend(im, Image.new('RGBA', (W, H), (0, 0, 0, 255)), 0.55)
            a = clamp(tt / 0.8) * clamp((TITLE_T - tt) / 0.5)
            put(im, title, W / 2, 820, a, 0.94 + 0.06 * clamp(tt / 2))
            put(im, tagline, W / 2, 980, clamp((tt - 0.7) / 0.6) * clamp((TITLE_T - tt) / 0.5))
            return im.convert('RGB')
        if tt >= scenes[-1]['t1']:                            # ending card over black
            te = tt - scenes[-1]['t1']
            im = Image.new('RGBA', (W, H), (8, 8, 10, 255))
            for i, e in enumerate(ending):
                put(im, e, W / 2, 860 + i * 115, clamp((te - 0.3 - 0.5 * i) / 0.8) * clamp((END_T - te) / 0.6))
            return im.convert('RGB')
        si = max(i for i, s in enumerate(scenes) if s['t0'] <= tt)
        sc = scenes[si]
        p = (tt - sc['t0']) / (sc['t1'] - sc['t0'])
        im = bg_frame(bgs[sc['bg']], p, 1 if si % 2 == 0 else -1).convert('RGBA')
        sh = Image.new('L', (W, H), 0); d = ImageDraw.Draw(sh)
        for cid, x in sc['chars'].items():
            d.ellipse([x - 170, FEET_Y - 30, x + 170, FEET_Y + 28], fill=120)
        im.paste((0, 0, 0, 255), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
        speaking = [c for c in sc['chars'] if act[c][f] > 0.3]
        for cid, x in sc['chars'].items():
            c = cast[cid]; ph = phase[cid]
            sp = c['img']
            if c['face']:
                sp = talk(sp, c['face'], env[cid][f], rnd[cid][f])
                bl = max([0] + [1 - abs(tt - b) / 0.09 for b in blinks[cid] if abs(tt - b) < 0.09])
                sp = blink(sp, c['face'], bl)
            a = act[cid][f]
            sy = 1 + 0.008 * math.sin(2 * math.pi * tt / 3.0 + ph) + 0.008 * env[cid][f]
            lean = 0.0
            for o in speaking:
                if o != cid:
                    lean += 0.016 * act[o][f] * (1 if sc['chars'][o] > x else -1)
            kx = 0.008 * math.sin(2 * math.pi * tt / 3.6 + ph) + lean
            rot = 0.018 * a * math.sin(2 * math.pi * tt * 1.1 + ph) + 0.006 * math.sin(2 * math.pi * tt / 4.3 + ph)
            spr = pose(sp, sy, kx, rot)
            bob = -8 * a * abs(math.sin(2 * math.pi * tt * 1.4 + ph))
            im.alpha_composite(spr, (int(x - spr.width / 2), int(FEET_Y - spr.height + bob + 10)))
        im.paste((0, 0, 0, 255), (0, 0), vig.point(lambda v: int(v * 0.75)))
        # chapter card
        tc = tt - sc['t0']
        if tc < CARD_T + 0.6:
            put(im, cards[si], W / 2, 330, clamp(tc / 0.4) * clamp((CARD_T + 0.6 - tc) / 0.5))
        # subtitles
        for ln in sc['lines']:
            if ln['t0'] - 0.1 <= tt < ln['t1'] + 0.35:
                key = ln['text']
                if key not in sub_cache:
                    sub_cache[key] = text_img(key, f_sub, stroke=4, maxw=900)
                put(im, sub_cache[key], W / 2, SUB_Y, clamp((tt - ln['t0'] + 0.1) / 0.2) * clamp((ln['t1'] + 0.35 - tt) / 0.2))
        # fade through black between scenes
        fade = max(clamp(1 - (tt - sc['t0']) / 0.5), clamp(1 - (sc['t1'] - tt) / 0.5))
        if fade > 0:
            im = Image.blend(im, Image.new('RGBA', (W, H), (0, 0, 0, 255)), fade)
        return im.convert('RGB')

    if still is not None:
        frame(int(still[0] * FPS)).save(still[1]); return film

    vtmp = os.path.join(tmpd, 'v.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20',
                           '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vtmp], stdin=subprocess.PIPE)
    for f in range(int(total * FPS)):
        ff.stdin.write(frame(f).tobytes())
        if f % 300 == 0:
            print('frame', f, flush=True)
    ff.stdin.close(); ff.wait()

    n = int(SR * total) + SR
    voice = np.zeros(n)
    for t0, x, _ in tracks:
        a = int(t0 * SR); voice[a:a + len(x)] += x
    mus = piano(total, k)
    duck = np.ones(len(mus))
    for t0, x, _ in tracks:
        a = max(0, int((t0 - 0.2) * SR)); b = min(len(duck), int((t0 + len(x) / SR + 0.2) * SR))
        duck[a:b] = 0.45
    duck = np.convolve(duck, np.ones(4410) / 4410, 'same')
    mix = 0.30 * mus * duck + voice[:len(mus)] * 0.9
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wpath = os.path.join(tmpd, 'a.wav')
    with wave.open(wpath, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    otmp = out_path + '.part.mp4'
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vtmp, '-i', wpath, '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', otmp])
    if r.returncode != 0:
        raise SystemExit('mux failed')
    os.replace(otmp, out_path)
    return film


if __name__ == '__main__':
    still = (float(sys.argv[4]), sys.argv[5]) if len(sys.argv) > 5 and sys.argv[3] == '--still' else None
    print(render(int(sys.argv[1]), sys.argv[2], still)['title'])
