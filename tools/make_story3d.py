"""Make one "QHA Stories" video: Qasim, Huda and Aisha (3D-look cast) together in every scene.

Usage: python3 -I tools/make_story3d.py STORY_INDEX PICS_DIR OUT.mp4 [--still SECONDS PNG]
PICS_DIR comes from tools/gen_images.py (bg<j>_c<n>.png, prop_<name>_c<n>_cut.png, picks.json).
Animation: breathing, swaying, blinking, leaning toward the speaker; the speaker bounces, nods and
the mouth opens/rounds with the voice (loudness -> open, sound colour -> wide 'ee' or round 'oo').
"""
import json, math, os, subprocess, sys, tempfile, wave
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFilter

cv2.setNumThreads(1)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_video import W, H, FPS, SR, NAVY, WHITE, YEL, pill, paste, clamp, out_back, music, sfx  # noqa: E402
from make_friends import synth, name_bubble  # noqa: E402
from stories3d import story_episode  # noqa: E402

YUNET = os.path.join(HERE, 'models', 'face_detection_yunet_2023mar.onnx')   # OpenCV Zoo, MIT licence
CAST_DIR = os.path.join(HERE, 'cast3d')
KID_H = {'q': 1200, 'h': 1120, 'a': 1270}          # on-screen height (Aisha's hair is big)
KID_X = {'q': 195, 'h': 540, 'a': 885}
FEET_Y = 1880
CAPTION_Y = 1640
ORDER = 'qah'          # drawing order (Huda in the middle is in front)
PHASE = {'q': 0.0, 'h': 2.1, 'a': 4.2}


# ---------- cast ----------
def face_points(rgba):
    """Eyes and mouth of the (only) face in a cut-out sprite: dict or None."""
    bg = Image.new('RGB', rgba.size, (255, 255, 255)); bg.paste(rgba, (0, 0), rgba)
    a = cv2.cvtColor(np.asarray(bg), cv2.COLOR_RGB2BGR)
    det = cv2.FaceDetectorYN.create(YUNET, '', (a.shape[1], a.shape[0]), 0.5)
    _, faces = det.detect(a)
    if faces is None or not len(faces):
        return None
    f = max(faces, key=lambda r: r[2] * r[3])
    re, le = np.array(f[4:6]), np.array(f[6:8])
    (rx, ry), (lx, ly) = f[10:12], f[12:14]
    w = math.hypot(lx - rx, ly - ry)
    cx, cy = (rx + lx) / 2, (ry + ly) / 2
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)          # snap to the lip line
    ya, yb, xa, xb = int(cy - 0.1 * w), int(cy + 0.35 * w), int(cx - 0.22 * w), int(cx + 0.22 * w)
    band = g[max(0, ya):yb, max(0, xa):xb]
    if band.size > 6:
        rows = np.convolve(band.mean(axis=1), [1 / 3] * 3, 'same')
        cy = max(0, ya) + int(np.argmin(rows[1:-1]) + 1)
    eye_d = float(np.linalg.norm(le - re))
    skin = np.asarray(bg)[int(cy - 0.45 * w), int(cx - 0.75 * w)] if w > 4 else (230, 180, 150)
    return dict(mouth=(cx, cy, w), eyes=[tuple(re), tuple(le)], eye_r=eye_d * 0.27, skin=tuple(int(v) for v in skin))


def load_cast():
    cast = {}
    for k in 'qha':
        im = Image.open(os.path.join(CAST_DIR, f'{k}.png')).convert('RGBA')
        s = KID_H[k] / im.height
        im = im.resize((int(im.width * s), KID_H[k]), Image.LANCZOS)
        cast[k] = dict(img=im, face=face_points(im))
    return cast


def talk(rgba, face, o, r):
    """Mouth open o (0..1) and roundness r (0 wide .. 1 round) on a copy of the sprite."""
    cx, cy, w = face['mouth']
    d = o * 0.42 * w
    if d < 0.8:
        return rgba
    a = np.asarray(rgba).copy()
    R = int(w * 1.4) + 2
    x0, x1 = max(0, int(cx - R)), min(a.shape[1], int(cx + R))
    y0, y1 = max(0, int(cy - R * 0.5)), min(a.shape[0], int(cy + R * 1.3))
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx, dy = xs - cx, ys - cy
    fx = np.exp(-(dx / (0.8 * w)) ** 2)
    fy = np.where(dy >= 0, np.clip(1 - dy / (1.25 * w), 0, 1) ** 1.5, np.exp(-(dy / (0.12 * w)) ** 2))
    patch = cv2.remap(a, xs, (ys - d * fx * fy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    ex, ey = cx - x0, cy - y0 + d * 0.5
    rx = w * (0.40 - 0.10 * r) * (0.8 + 0.2 * o)
    ry = d * 0.5 * (1 + 0.35 * r)
    S = 8
    m = np.zeros(patch.shape[:2], np.float32)
    cv2.ellipse(m, (int(ex * S), int(ey * S)), (max(1, int(rx * S)), max(1, int(ry * S))), 0, 0, 360, 1.0, -1,
                cv2.LINE_AA, 3)
    m = cv2.GaussianBlur(m, (0, 0), max(0.6, w * 0.025))[..., None]
    col = np.zeros(patch.shape, np.float32); col[..., :3] = (75, 22, 32); col[..., 3] = 255
    if o > 0.55:                                   # a hint of top teeth on wide-open sounds
        tm = np.zeros(patch.shape[:2], np.float32)
        cv2.ellipse(tm, (int(ex * S), int((ey - ry * 0.9) * S)), (max(1, int(rx * 0.6 * S)), max(1, int(ry * 0.22 * S))),
                    0, 0, 360, 1.0, -1, cv2.LINE_AA, 3)
        tm = cv2.GaussianBlur(tm, (0, 0), 0.7)[..., None]
        col[..., :3] = col[..., :3] * (1 - tm) + np.array((235, 225, 220), np.float32) * tm * 0.85
    tg = np.zeros(patch.shape[:2], np.float32)     # tongue
    cv2.ellipse(tg, (int(ex * S), int((ey + ry * 0.55) * S)), (max(1, int(rx * 0.55 * S)), max(1, int(ry * 0.45 * S))),
                0, 0, 360, 1.0, -1, cv2.LINE_AA, 3)
    tg = cv2.GaussianBlur(tg, (0, 0), 0.8)[..., None]
    col[..., :3] = col[..., :3] * (1 - tg) + np.array((205, 95, 105), np.float32) * tg
    patch = patch.astype(np.float32) * (1 - m) + col * m
    a[y0:y1, x0:x1] = np.clip(patch, 0, 255).astype(np.uint8)
    return Image.fromarray(a, 'RGBA')


def blink(rgba, face, amt):
    """Close the eyes by amt (0..1) with skin-coloured lids."""
    if amt <= 0.05:
        return rgba
    im = rgba.copy()
    d = ImageDraw.Draw(im)
    r = face['eye_r']
    for (x, y) in face['eyes']:
        top = y - r * 1.1
        d.ellipse([x - r * 1.15, top, x + r * 1.15, top + 2 * r * 1.1 * amt + 1], fill=face['skin'] + (255,))
        if amt > 0.8:
            d.arc([x - r * 1.1, y - r * 0.6, x + r * 1.1, y + r * 0.5], 20, 160, fill=(60, 35, 30, 255),
                  width=max(1, int(r * 0.18)))
    return im


def pose(sprite, sy, kx, rot):
    """Breathe (sy), lean (kx) and tilt (rot), anchored at the feet. Returns the posed sprite."""
    w, h = sprite.size
    pad = int(h * 0.06)
    big = Image.new('RGBA', (w + 2 * pad, h + pad), (0, 0, 0, 0)); big.paste(sprite, (pad, pad))
    fx, fy = big.width / 2, big.height
    c, s = math.cos(rot), math.sin(rot)
    A = np.array([[c, -s - kx], [s, c * sy]])      # forward map around the feet
    Ai = np.linalg.inv(A)
    a, b, d_, e = Ai[0, 0], Ai[0, 1], Ai[1, 0], Ai[1, 1]
    cc = fx - a * fx - b * fy
    f_ = fy - d_ * fx - e * fy
    return big.transform(big.size, Image.AFFINE, (a, b, cc, d_, e, f_), Image.BICUBIC)


# ---------- scene pictures ----------
def load_bg(path):
    im = Image.open(path).convert('RGB')
    S = int(H * 1.06)
    return im.resize((S, S), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2.2))


def bg_frame(bg, p):
    z = 1.0 + 0.04 * clamp(p)
    ch = bg.height / 1.06 / z
    cw = ch * W / H
    x0 = (bg.width - cw) / 2 + (clamp(p) - 0.5) * 30; y0 = (bg.height - ch) / 2
    return bg.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)


def shadow_layer():
    sh = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(sh)
    for k in 'qha':
        d.ellipse([KID_X[k] - 150, FEET_Y - 30, KID_X[k] + 150, FEET_Y + 25], fill=140)
    return sh.filter(ImageFilter.GaussianBlur(16))


# ---------- render ----------
def render(k, pics, out_path, still=None):
    ep = story_episode(k)
    picks = {}
    pp = os.path.join(pics, 'picks.json')
    if os.path.exists(pp):
        picks = json.load(open(pp))
    cast = load_cast()
    bgs = [load_bg(os.path.join(pics, f'bg{j}_c{picks.get(f"bg{j}", 0)}.png')) for j in range(len(ep['places']))]
    props = {}
    for name in ep.get('props', {}):
        im = Image.open(os.path.join(pics, f'prop_{name}_c{picks.get("prop_" + name, 0)}_cut.png')).convert('RGBA')
        im.thumbnail((400, 400), Image.LANCZOS); props[name] = im
    tmpd = tempfile.mkdtemp()
    INTRO = 2.4
    t = INTRO
    scenes, tracks = [], []
    for i, sc in enumerate(ep['scenes']):
        t0 = t; lines = []
        for j, (who, s) in enumerate(sc['lines']):
            speakers = 'qha' if who == 'all' else who
            sigs = [synth(w, s, tmpd, f'{i}_{j}') for w in speakers]
            dur = max(len(x) for x in sigs) / SR
            lines.append(dict(who=who, text=s, t0=t, t1=t + dur))
            for w, x in zip(speakers, sigs):
                tracks.append((t, x * (0.6 if who == 'all' else 1.0), w))
            t += dur + 0.55
        t += 0.6
        scenes.append(dict(t0=t0 if i else 0.0, t1=t, lines=lines, place=sc['place'], prop=sc.get('prop')))
    total = t + 2.6
    scenes[-1]['t1'] = total

    # per-frame loudness (mouth open) and sound colour (round vs wide) for each kid
    nf = int(total * FPS) + 2
    hop = SR // FPS
    env = {w: np.zeros(nf) for w in 'qha'}
    rnd = {w: np.zeros(nf) for w in 'qha'}
    freqs = np.fft.rfftfreq(hop, 1 / SR)
    win = np.hanning(hop)
    for t0, x, w in tracks:
        for fi in range(len(x) // hop):
            g = int(t0 * FPS) + fi
            if g >= nf:
                break
            seg = x[fi * hop:(fi + 1) * hop]
            e = np.sqrt((seg ** 2).mean())
            if e > env[w][g]:
                env[w][g] = e
                sp = np.abs(np.fft.rfft(seg * win))
                cen = (sp * freqs).sum() / (sp.sum() + 1e-9)
                rnd[w][g] = clamp((2600 - cen) / 1800)
    for w in env:
        e = env[w]; m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1
        env[w] = np.clip(np.convolve(np.clip(e / m, 0, 1.2), [0.2, 0.6, 0.2], 'same'), 0, 1)
        rnd[w] = np.convolve(rnd[w], [0.25, 0.5, 0.25], 'same')
    act = {w: np.zeros(nf) for w in 'qha'}          # who is talking (smoothed)
    for sc in scenes:
        for ln in sc['lines']:
            for w in ('qha' if ln['who'] == 'all' else ln['who']):
                act[w][int(ln['t0'] * FPS):int((ln['t1'] + 0.2) * FPS)] = 1
    for w in act:
        act[w] = np.convolve(act[w], np.ones(9) / 9, 'same')
    rng = np.random.default_rng(k + 3)
    blinks = {w: sorted(rng.uniform(0, total, int(total / 3.2))) for w in 'qha'}

    tag = pill('QHA Stories', 40, NAVY, WHITE)
    title = pill(ep['topic'], 90, YEL, NAVY)
    moral = pill(ep['moral'], 72, NAVY, YEL)
    shadow = shadow_layer()
    end_t = scenes[-1]['lines'][-1]['t1'] + 0.4

    def frame(f):
        tt = f / FPS
        si = max(i for i, s in enumerate(scenes) if s['t0'] <= tt)
        sc = scenes[si]
        same = [s for s in scenes if s['place'] == sc['place']]
        a0, a1 = same[0]['t0'], same[-1]['t1']
        im = bg_frame(bgs[sc['place']], (tt - a0) / (a1 - a0))
        if si > 0 and scenes[si - 1]['place'] != sc['place'] and tt - sc['t0'] < 0.4:
            im = Image.blend(bg_frame(bgs[scenes[si - 1]['place']], 1.0), im, (tt - sc['t0']) / 0.4)
        im = im.convert('RGBA')
        im.paste((0, 0, 0, 255), (0, 0), shadow)
        spk = max('qha', key=lambda w: act[w][min(f, nf - 1)])
        for w in ORDER:
            c = cast[w]; ph = PHASE[w]
            sp = c['img']
            if c['face']:
                sp = talk(sp, c['face'], env[w][f], rnd[w][f])
                bl = max([0] + [1 - abs(tt - b) / 0.09 for b in blinks[w] if abs(tt - b) < 0.09])
                sp = blink(sp, c['face'], bl)
            a = act[w][f]
            sy = 1 + 0.010 * math.sin(2 * math.pi * tt / 2.7 + ph) + 0.012 * env[w][f]
            lean = 0.0
            if act[spk][f] > 0.3 and spk != w:
                lean = 0.018 * act[spk][f] * (1 if KID_X[spk] > KID_X[w] else -1)
            kx = 0.012 * math.sin(2 * math.pi * tt / 3.4 + ph) + lean
            rot = 0.025 * a * math.sin(2 * math.pi * tt * 1.3 + ph) + 0.01 * math.sin(2 * math.pi * tt / 4.1 + ph)
            spr = pose(sp, sy, kx, rot)
            hop_y = -18 * a * abs(math.sin(2 * math.pi * tt * 1.6 + ph)) - 6 * env[w][f]
            im.alpha_composite(spr, (int(KID_X[w] - spr.width / 2), int(FEET_Y - spr.height + hop_y + 10)))
        if sc['prop']:
            first = min(s['t0'] for s in scenes if s['prop'] == sc['prop'])
            pa = out_back((tt - first) / 0.5)
            paste(im, props[sc['prop']], W / 2, 300 + 12 * math.sin(tt * 2.4), 0.3 + 0.7 * pa, clamp((tt - first) / 0.2))
        paste(im, tag, W / 2, 70)
        if tt < INTRO:
            paste(im, title, W / 2, CAPTION_Y, 0.6 + 0.4 * out_back(tt / 0.5), clamp(tt / 0.25) * clamp((INTRO - tt) / 0.3))
        for ln in sc['lines']:
            if ln['t0'] - 0.1 <= tt < ln['t1'] + 0.4:
                paste(im, name_bubble(ln['text'], ln['who']), W / 2, CAPTION_Y, 1, clamp((tt - ln['t0'] + 0.1) / 0.2))
        if tt > end_t:
            paste(im, moral, W / 2, CAPTION_Y, 0.6 + 0.4 * out_back((tt - end_t) / 0.5), clamp((tt - end_t) / 0.3))
        return im.convert('RGB')

    if still is not None:
        frame(int(still[0] * FPS)).save(still[1]); return ep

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
    mus = music(total, 40 + k)
    duck = np.ones(len(mus))
    for t0, x, _ in tracks:
        a = max(0, int((t0 - 0.15) * SR)); b = min(len(duck), int((t0 + len(x) / SR + 0.15) * SR))
        duck[a:b] = 0.4
    duck = np.convolve(duck, np.ones(2205) / 2205, 'same')
    mix = 0.2 * mus * duck + voice[:len(mus)] * 0.95
    for j in range(len(scenes)):
        a = int(scenes[j]['t0'] * SR); s = sfx('pop', j) * 0.3
        mix[a:a + len(s)] += s[:max(0, len(mix) - a)]
    a = int(end_t * SR); s = sfx('chime', 2) * 0.5; mix[a:a + len(s)] += s[:max(0, len(mix) - a)]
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
    return ep


if __name__ == '__main__':
    still = (float(sys.argv[5]), sys.argv[6]) if len(sys.argv) > 6 and sys.argv[4] == '--still' else None
    print(render(int(sys.argv[1]), sys.argv[2], sys.argv[3], still)['title'])
