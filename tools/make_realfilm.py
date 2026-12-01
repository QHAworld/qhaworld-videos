"""Make a realistic short film from shots (wide shots + close-ups of whoever is speaking).

Usage: python3 -I tools/make_realfilm.py FILM_INDEX OUT.mp4 [--still SECONDS PNG]
Film data: tools/films.py REAL_FILMS; pictures: films/<slug>/<shot>.png (realistic SD-Turbo pictures,
upscaled 4x with Swin2SR). Each shot: slow camera move toward the face; the speaker's mouth opens with
the voice, eyes blink; quick cross-fades inside a scene, fade through black between scenes.
"""
import math, os, subprocess, sys, tempfile, wave
import numpy as np
import cv2
from PIL import Image, ImageDraw

cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from make_video import W, H, FPS, SR, clamp  # noqa: E402
from make_story3d import YUNET  # noqa: E402
from make_film import synth, piano, text_img, put, font, vignette, SERIF, BODY  # noqa: E402
from films import REAL_FILMS  # noqa: E402

GAP = 0.25            # pause between lines
TITLE_T = 2.4
CARD_T = 1.4          # chapter card on its own shot
END_T = 3.2
XF = 0.25             # cross-fade between shots
SUB_Y = 1640
# Mouth movement ON (owner 2026-12-01: characters must speak with their mouths); QHA_MOUTH=0 turns it off.
MOUTH = os.environ.get('QHA_MOUTH', '1') != '0'


def faces_in(img):
    a = cv2.cvtColor(np.asarray(img.convert('RGB')), cv2.COLOR_RGB2BGR)
    k = 768 / max(a.shape[:2])                       # the detector works best on small pictures
    small = cv2.resize(a, (int(a.shape[1] * k), int(a.shape[0] * k)), interpolation=cv2.INTER_AREA)
    det = cv2.FaceDetectorYN.create(YUNET, '', (small.shape[1], small.shape[0]), 0.6)
    _, faces = det.detect(small)
    if faces is not None:
        faces = faces.copy(); faces[:, :14] /= k
    out = []
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    for f in (faces if faces is not None else []):
        (rx, ry), (lx, ly) = f[10:12], f[12:14]
        w = math.hypot(lx - rx, ly - ry)
        cx, cy = (rx + lx) / 2, (ry + ly) / 2
        ed = math.hypot(f[6] - f[4], f[7] - f[5])               # eye distance
        ey_mid = (f[5] + f[7]) / 2
        exp_y = ey_mid + 1.08 * ed                               # mouth line ~1 eye distance below the eyes
        if abs(cy - exp_y) > 0.22 * ed:
            cy = exp_y
        w = max(w, 0.75 * ed)
        ya, yb, xa, xb = int(cy - 0.18 * ed), int(cy + 0.18 * ed), int(cx - 0.2 * w), int(cx + 0.2 * w)
        band = g[max(0, ya):yb, max(0, xa):xb]
        if band.size > 6:
            rows = np.convolve(band.mean(axis=1), [1 / 3] * 3, 'same')
            cy = max(0, ya) + int(np.argmin(rows[1:-1]) + 1)
        re, le = np.array(f[4:6]), np.array(f[6:8])
        out.append(dict(box=f[:4], mouth=(cx, cy, w), eyes=[tuple(re), tuple(le)],
                        eye_r=float(np.linalg.norm(le - re)) * 0.22, cx=float(f[0] + f[2] / 2), area=float(f[2] * f[3])))
    return out


def mouth(arr, fc, o, r):
    """Realistic mouth: the lower lip and jaw move down; the gap that opens is painted as the inside
    of the mouth (dark, a hint of upper teeth, tongue low). The gap shape follows the jaw motion."""
    cx, cy, w = fc['mouth']
    d = o * 0.28 * w
    if d < 1.0:
        return arr
    R = int(w * 1.2) + 2
    x0, x1 = max(0, int(cx - R)), min(arr.shape[1], int(cx + R))
    y0, y1 = max(0, int(cy - R * 0.4)), min(arr.shape[0], int(cy + R * 1.4))
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx, dy = xs - cx, ys - cy
    half = w * (0.46 - 0.10 * r)                       # rounder sounds -> narrower opening
    fx = np.exp(-np.abs(dx / half) ** 3.0)
    fy = np.where(dy >= 0, np.clip(1 - dy / (1.35 * w), 0, 1) ** 1.3, 0.0)
    disp = d * fx * fy
    src = ys - disp
    patch = cv2.remap(arr, xs, src.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    gap = np.clip((cy - src) / 1.2, 0, 1) * (dy >= -0.5)          # pixels that would come from above the lip line
    gap = cv2.GaussianBlur(gap.astype(np.float32), (0, 0), max(0.8, w * 0.018))
    depth = np.clip((ys - cy) / (d + 1e-3), 0, 1)                    # 0 at upper lip .. 1 at lower lip
    inside = np.zeros_like(patch)
    inside[:] = (34, 13, 16)
    teeth = np.clip(1 - depth / 0.28, 0, 1) * clamp((o - 0.3) / 0.4) * np.clip(1 - np.abs(dx) / (half * 0.7), 0, 1)
    tongue = np.clip((depth - 0.62) / 0.38, 0, 1) * np.clip(1 - np.abs(dx) / (half * 0.8), 0, 1)
    inside = inside * (1 - teeth[..., None]) + np.array((178, 168, 160), np.float32) * teeth[..., None] * 0.85
    inside = inside * (1 - tongue[..., None] * 0.8) + np.array((112, 48, 52), np.float32) * tongue[..., None] * 0.8
    patch = patch * (1 - gap[..., None]) + inside * gap[..., None]
    arr = arr.copy()
    arr[y0:y1, x0:x1] = np.clip(patch, 0, 255).astype(np.uint8)
    return arr


def blink(arr, fc, amt):
    if amt <= 0.05:
        return arr
    arr = arr.copy()
    r = fc['eye_r']
    for (x, y) in fc['eyes']:
        x0, x1 = int(x - r * 1.5), int(x + r * 1.5)
        ya, yb = int(y - r * 1.6), int(y - r * 1.05)            # skin just above the eye = eyelid colour
        if ya < 0 or x0 < 0 or x1 >= arr.shape[1]:
            continue
        lid = arr[ya:yb, x0:x1].reshape(-1, 3).mean(axis=0) * 0.93
        m = np.zeros(arr.shape[:2], np.float32)
        cv2.ellipse(m, (int(x * 4), int((y - r * 0.9 + r * 0.9 * amt) * 4)), (int(r * 1.25 * 4), int(r * 1.0 * amt * 4) + 1),
                    0, 0, 360, 1.0, -1, cv2.LINE_AA, 2)
        m = cv2.GaussianBlur(m, (0, 0), r * 0.15 + 0.5)[..., None]
        arr[:] = np.clip(arr * (1 - m) + lid * m, 0, 255).astype(np.uint8)
    return arr


def cam(arr, focus, p, zoom_in=True):
    """Crop a 9:16 window moving slowly toward focus (x, y); p = 0..1."""
    h, w = arr.shape[:2]
    p = 0.5 - 0.5 * math.cos(math.pi * clamp(p))
    z = 1.0 + 0.09 * (p if zoom_in else 1 - p)
    ch = min(h, w * H / W) / z
    cw = ch * W / H
    fx, fy = focus
    cx = (w / 2) * (1 - 0.35 * p) + fx * 0.35 * p
    cy = (h / 2) * (1 - 0.25 * p) + (fy + ch * 0.12) * 0.25 * p
    x0 = min(max(0, cx - cw / 2), w - cw); y0 = min(max(0, cy - ch / 2), h - ch)
    M = np.array([[W / cw, 0, -x0 * W / cw], [0, H / ch, -y0 * H / ch]], np.float32)
    return cv2.warpAffine(arr, M, (W, H), flags=cv2.INTER_AREA if cw > W * 1.3 else cv2.INTER_LINEAR)


def render(k, out_path, still=None):
    """k = index in REAL_FILMS, or a path to an episode.json (series episodes; pictures next to it)."""
    import json
    if isinstance(k, str) and k.endswith('.json'):
        film = json.load(open(k, encoding='utf-8'))
        fdir = os.path.dirname(os.path.abspath(k))
        if isinstance(film.get('cast'), str):          # e.g. "series:kisan" -> voices from tools/series.py
            from series import cast as series_cast
            film['cast'] = series_cast(film['cast'].split(':', 1)[1])
        k = sum(map(ord, film['slug'])) % 97
    else:
        film = REAL_FILMS[k]
        fdir = os.path.join(ROOT, 'films', film['slug'])
    pics = {}
    tmpd = tempfile.mkdtemp()
    shots, tracks = [], []
    t = TITLE_T
    for si, sc in enumerate(film['scenes']):
        for j, sh in enumerate(sc['shots']):
            if sh['img'] not in pics:
                p = os.path.join(fdir, sh['img'] + '.jpg')
                im = Image.open(p if os.path.exists(p) else p[:-4] + '.png').convert('RGB')
                if im.width < 1500:                    # not upscaled: enlarge 3x (Lanczos) and sharpen a little
                    from PIL import ImageFilter
                    im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS).filter(
                        ImageFilter.UnsharpMask(radius=2.5, percent=70, threshold=2))
                arr = np.asarray(im)
                pics[sh['img']] = dict(arr=arr, faces=faces_in(im))
            t0 = t; lines = []
            if sh.get('card') and not sh.get('lines'):
                t += CARD_T
            for li, ln_ in enumerate(sh.get('lines', [])):
                who, s = ln_[0], ln_[1]
                roman = ln_[2] if len(ln_) > 2 else ''
                english = ln_[3] if len(ln_) > 3 else ''
                x = synth(film['cast'][who], s, tmpd, f'{si}_{j}_{li}')
                dur = len(x) / SR
                lines.append(dict(who=who, text=s, roman=roman, english=english, t0=t, t1=t + dur)); tracks.append((t, x))
                t += dur + GAP
            if not lines and not sh.get('card'):
                t += sh.get('hold', 1.5)
            shots.append(dict(sh, scene=si, t0=t0, t1=t, lines=lines))
        t += 0.35
        shots[-1]['t1'] = t
    total = t + END_T
    # loudness / roundness per frame for the voice track
    nf = int(total * FPS) + 2
    hop = SR // FPS
    env = np.zeros(nf); rnd = np.zeros(nf)
    freqs = np.fft.rfftfreq(hop, 1 / SR); win = np.hanning(hop)
    for t0, x in tracks:
        for fi in range(len(x) // hop):
            g = int(t0 * FPS) + fi
            if g >= nf:
                break
            seg = x[fi * hop:(fi + 1) * hop]
            env[g] = np.sqrt((seg ** 2).mean())
            sp = np.abs(np.fft.rfft(seg * win)); cen = (sp * freqs).sum() / (sp.sum() + 1e-9)
            rnd[g] = clamp((2600 - cen) / 1800)
    m = np.percentile(env[env > 0], 85) if (env > 0).any() else 1
    env = np.clip(np.convolve(np.clip(env / m, 0, 1.2), [0.2, 0.6, 0.2], 'same'), 0, 1)
    rnd = np.convolve(rnd, [0.25, 0.5, 0.25], 'same')
    rng = np.random.default_rng(k + 5)
    blinks = sorted(rng.uniform(0, total, int(total / 2.8)))

    f_title = font(SERIF, 150, 700); f_tag = font(BODY, 52, 400); f_card = font(SERIF, 120, 700)
    f_sub = font(BODY, 56, 600); f_end = font(SERIF, 84, 700)
    if film.get('lang') == 'ur':                       # Urdu film: Noto Nastaliq Urdu for all text
        UR = os.path.join(HERE, 'fonts', 'nastaliq.ttf')
        f_title = font(UR, 110, 700); f_tag = font(UR, 44, 400); f_card = font(UR, 84, 700)
        f_sub = font(UR, 54, 600); f_end = font(UR, 64, 700)
    # English subtitles (owner request 2026-12-01): Urdu voices, but every line shown in English
    # (lines are [who, urdu, roman, english]); cards / tagline / ending use *_en fields when present.
    EN = film.get('subs') == 'en'
    f_sub_en = font(BODY, 54, 600)
    title = text_img(film['title'], f_title)
    if EN and film.get('tagline_en'):
        tagline = text_img(film['tagline_en'], font(BODY, 52, 600), (235, 225, 205))
    else:
        tagline = text_img(film['tagline'], f_tag, (235, 225, 205))
    if EN and film.get('ending_en'):
        ending = [text_img(s, font(SERIF, 66, 700), maxw=980) for s in film['ending_en']]
    else:
        ending = [text_img(s, f_end) for s in film['ending']]
    vig = np.asarray(vignette(), np.float32)[..., None] / 255 * 0.7
    subs = {}

    def speaker_face(sh, pic):
        fs = pic['faces']
        if not fs:
            return None
        if sh.get('face') == 'left':
            return min(fs, key=lambda f: f['cx'])
        if sh.get('face') == 'right':
            return max(fs, key=lambda f: f['cx'])
        return max(fs, key=lambda f: f['area'])

    def shot_frame(sh, f, tt):
        pic = pics[sh['img']]
        arr = pic['arr']
        fc = speaker_face(sh, pic)
        talking = any(ln['t0'] - 0.05 <= tt <= ln['t1'] + 0.05 for ln in sh['lines'])
        if fc is not None:
            if talking and MOUTH and not sh.get('voiceover'):
                arr = mouth(arr, fc, env[min(f, nf - 1)], rnd[min(f, nf - 1)])
            bl = max([0] + [1 - abs(tt - b) / 0.1 for b in blinks if abs(tt - b) < 0.1])
            arr = blink(arr, fc, bl)
            focus = (fc['mouth'][0], fc['eyes'][0][1])
        else:
            focus = (arr.shape[1] / 2, arr.shape[0] / 2)
        p = (tt - sh['t0']) / max(0.1, sh['t1'] - sh['t0'])
        return cam(arr, focus, p, sh.get('zoom', 'in') == 'in').astype(np.float32)

    def frame(f):
        tt = f / FPS
        if tt < TITLE_T:
            img = shot_frame(shots[0], 0, 0) * 0.42
            im = Image.fromarray(img.astype(np.uint8)).convert('RGBA')
            a = clamp(tt / 0.6) * clamp((TITLE_T - tt) / 0.4)
            put(im, title, W / 2, 820, a, 0.95 + 0.05 * clamp(tt / 2)); put(im, tagline, W / 2, max(980, 820 + title.height / 2 + tagline.height / 2 + 30), clamp((tt - 0.5) / 0.5) * clamp((TITLE_T - tt) / 0.4))
            return im.convert('RGB')
        if tt >= shots[-1]['t1']:
            te = tt - shots[-1]['t1']
            im = Image.new('RGBA', (W, H), (8, 8, 10, 255))
            ys = [860]
            for e0, e1 in zip(ending, ending[1:]):
                ys.append(ys[-1] + max(115, e0.height / 2 + e1.height / 2 + 30))
            for i, e in enumerate(ending):
                put(im, e, W / 2, ys[i], clamp((te - 0.2 - 0.4 * i) / 0.6) * clamp((END_T - te) / 0.5))
            return im.convert('RGB')
        i = max(n for n, s in enumerate(shots) if s['t0'] <= tt)
        sh = shots[i]
        img = shot_frame(sh, f, tt)
        if i > 0 and shots[i - 1]['scene'] == sh['scene'] and tt - sh['t0'] < XF:     # cross-fade inside a scene
            a = (tt - sh['t0']) / XF
            img = img * a + shot_frame(shots[i - 1], f, shots[i - 1]['t1']) * (1 - a)
        img = img * (1 - vig)
        # fade through black at scene changes
        first = i == 0 or shots[i - 1]['scene'] != sh['scene']
        last = i == len(shots) - 1 or shots[i + 1]['scene'] != sh['scene']
        fade = 0.0
        if first:
            fade = max(fade, clamp(1 - (tt - sh['t0']) / 0.4))
        if last:
            fade = max(fade, clamp(1 - (sh['t1'] - tt) / 0.4))
        img = img * (1 - fade)
        im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert('RGBA')
        if sh.get('card'):
            tc = tt - sh['t0']
            cen = EN and sh.get('card_en')
            key = ('card', cen or sh['card'])
            if key not in subs:
                subs[key] = text_img(sh['card_en'], font(SERIF, 104, 700), maxw=980) if cen else text_img(sh['card'], f_card)
            put(im, subs[key], W / 2, 360, clamp(tc / 0.3) * clamp((CARD_T + 0.8 - tc) / 0.4))
        for ln in sh['lines']:
            if ln['t0'] - 0.08 <= tt < ln['t1'] + 0.2 and EN and ln.get('english'):
                ek = ('en', ln['english'])
                if ek not in subs:
                    subs[ek] = text_img(ln['english'], f_sub_en, stroke=4, maxw=940)
                a_ = clamp((tt - ln['t0'] + 0.08) / 0.15) * clamp((ln['t1'] + 0.2 - tt) / 0.15)
                put(im, subs[ek], W / 2, SUB_Y, a_)
            elif ln['t0'] - 0.08 <= tt < ln['t1'] + 0.2:
                if ln['text'] not in subs:
                    subs[ln['text']] = text_img(ln['text'], f_sub, stroke=4, maxw=900)
                a_ = clamp((tt - ln['t0'] + 0.08) / 0.15) * clamp((ln['t1'] + 0.2 - tt) / 0.15)
                sub = subs[ln['text']]
                put(im, sub, W / 2, SUB_Y, a_)
                if ln.get('roman'):                     # Roman Urdu line below: readable in Pakistan and India
                    rk = ('roman', ln['roman'])
                    if rk not in subs:
                        subs[rk] = text_img(ln['roman'], font(BODY, 40, 600), (255, 236, 160), stroke=3, maxw=940)
                    put(im, subs[rk], W / 2, SUB_Y + sub.height / 2 + subs[rk].height / 2 - 6, a_)
        return im.convert('RGB')

    if still is not None:
        frame(int(still[0] * FPS)).save(still[1]); return film

    vtmp = os.path.join(tmpd, 'v.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '19',
                           '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vtmp], stdin=subprocess.PIPE)
    for f in range(int(total * FPS)):
        ff.stdin.write(frame(f).tobytes())
        if f % 300 == 0:
            print('frame', f, flush=True)
    ff.stdin.close(); ff.wait()
    n = int(SR * total) + SR
    voice = np.zeros(n)
    for t0, x in tracks:
        a = int(t0 * SR); voice[a:a + len(x)] += x
    mus = piano(total, k)
    duck = np.ones(len(mus))
    for t0, x in tracks:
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
    a = sys.argv[1]
    print(render(a if a.endswith('.json') else int(a), sys.argv[2], still)['title'])
