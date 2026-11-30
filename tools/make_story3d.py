"""Make one "QHA Stories" video (3D-look AI pictures + voices + captions + music).

Usage: python3 -I tools/make_story3d.py STORY_INDEX PICS_DIR OUT.mp4
PICS_DIR comes from tools/gen_images.py (s<scene>_c<n>.png + optional picks.json).
"""
import json, math, os, subprocess, sys, tempfile, wave
import numpy as np
import cv2
cv2.setNumThreads(1)
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_video import W, H, FPS, SR, NAVY, WHITE, YEL, F8, text, pill, paste, clamp, out_back, music, sfx  # noqa
from make_friends import synth, name_bubble  # noqa: E402
from stories3d import story_episode  # noqa: E402


BOX = 1020          # square picture size on the vertical frame
BOX_Y = 330         # top of the picture
YUNET = os.path.join(HERE, 'models', 'face_detection_yunet_2023mar.onnx')   # OpenCV Zoo, MIT licence


def find_mouth(im):
    """Mouth centre (x, y) and width in picture pixels of the biggest face, or None."""
    a = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
    det = cv2.FaceDetectorYN.create(YUNET, '', (a.shape[1], a.shape[0]), 0.6)
    _, faces = det.detect(a)
    if faces is None or not len(faces):
        return None
    f = max(faces, key=lambda r: r[2] * r[3])
    (rx, ry), (lx, ly) = f[10:12], f[12:14]
    w = math.hypot(lx - rx, ly - ry)
    if w <= 8:
        return None
    cx, cy = (rx + lx) / 2, (ry + ly) / 2
    # snap to the lip line: the darkest row just around/below the detected mouth corners
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32)
    ya, yb = int(cy - 0.1 * w), int(cy + 0.35 * w)
    xa, xb = int(cx - 0.22 * w), int(cx + 0.22 * w)
    band = g[max(0, ya):yb, max(0, xa):xb]
    if band.size:
        rows = np.convolve(band.mean(axis=1), [1 / 3] * 3, 'same')
        cy = max(0, ya) + int(np.argmin(rows[1:-1]) + 1)
    return (cx, cy, w)


def talk(fg, mouth, o):
    """Open the mouth by o (0..1): pull the jaw down and paint the inside of the mouth."""
    cx, cy, w = mouth
    d = o * 0.36 * w
    if d < 1.0:
        return fg
    a = np.asarray(fg).copy()
    R = int(w * 1.4)
    x0, x1 = max(0, int(cx - R)), min(a.shape[1], int(cx + R))
    y0, y1 = max(0, int(cy - R * 0.5)), min(a.shape[0], int(cy + R * 1.3))
    ys, xs = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx, dy = xs - cx, ys - cy
    fx = np.exp(-(dx / (0.8 * w)) ** 2)
    fy = np.where(dy >= 0, np.clip(1 - dy / (1.25 * w), 0, 1) ** 1.5, np.exp(-(dy / (0.12 * w)) ** 2))
    disp = d * fx * fy
    patch = cv2.remap(a, xs, (ys - disp).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    m = np.zeros(patch.shape[:2], np.float32)
    ex, ey = cx - x0, cy - y0 + d * 0.5
    cv2.ellipse(m, (int(ex * 4), int(ey * 4)), (int(w * 0.36 * (0.85 + 0.15 * o) * 4), max(1, int(d * 0.5 * 4))),
                0, 0, 360, 1.0, -1, cv2.LINE_AA, 2)
    m = cv2.GaussianBlur(m, (0, 0), max(0.8, w * 0.02))[..., None]
    inside = np.zeros_like(patch, np.float32); inside[:] = (70, 22, 30)
    t = np.zeros(patch.shape[:2], np.float32)
    cv2.ellipse(t, (int(ex * 4), int((ey + d * 0.28) * 4)), (int(w * 0.2 * 4), max(1, int(d * 0.25 * 4))),
                0, 180, 360, 1.0, -1, cv2.LINE_AA, 2)
    t = cv2.GaussianBlur(t, (0, 0), max(0.8, w * 0.02))[..., None] * m
    inside = inside * (1 - t) + np.array((200, 90, 100), np.float32) * t
    patch = patch * (1 - m) + inside * m
    a[y0:y1, x0:x1] = np.clip(patch, 0, 255).astype(np.uint8)
    return Image.fromarray(a)


def load_scene(pics, i, picks):
    """Square AI picture -> (blurred full-frame background, sharp square picture with zoom margin)."""
    c = picks.get(str(i), 0)
    im = Image.open(os.path.join(pics, f's{i}_c{c}.png')).convert('RGB')
    bg = im.resize((H, H), Image.BILINEAR).crop(((H - W) // 2, 0, (H - W) // 2 + W, H))
    bg = bg.filter(ImageFilter.GaussianBlur(40))
    bg = Image.blend(bg, Image.new('RGB', bg.size, (20, 24, 50)), 0.35)
    fg = im.resize((int(BOX * 1.1), int(BOX * 1.1)), Image.LANCZOS)
    fg = fg.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
    mask = Image.new('L', (BOX * 3, BOX * 3), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, BOX * 3 - 1, BOX * 3 - 1], radius=150, fill=255)
    mo = find_mouth(im)
    if mo:
        k = fg.width / im.width
        mo = (mo[0] * k, mo[1] * k, mo[2] * k)
    return dict(bg=bg, fg=fg, mouth=mo, mask=mask.resize((BOX, BOX), Image.LANCZOS))


def kb(sc, p, idx, fg=None):
    """Frame with a slow zoom/pan (Ken Burns) on the picture; p = 0..1 through the scene."""
    p = 0.5 - 0.5 * math.cos(math.pi * clamp(p))
    fg = fg or sc['fg']
    z = 1.0 + 0.09 * (p if idx % 2 == 0 else 1 - p)
    cs = fg.width / 1.1 / z * 1.0
    fx = 0.5 + 0.35 * ((p if idx % 3 else 1 - p) - 0.5)
    dx = (fg.width - cs) * fx; dy = (fg.height - cs) * 0.45
    pic = fg.crop((int(dx), int(dy), int(dx + cs), int(dy + cs))).resize((BOX, BOX), Image.BILINEAR)
    im = sc['bg'].copy()
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([(W - BOX) // 2 + 8, BOX_Y + 20, (W + BOX) // 2 + 8, BOX_Y + BOX + 20],
                                         radius=50, fill=150)
    im.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
    im.paste(pic, ((W - BOX) // 2, BOX_Y), sc['mask'])
    return im


def render(k, pics, out_path):
    ep = story_episode(k)
    picks = {}
    pp = os.path.join(pics, 'picks.json')
    if os.path.exists(pp):
        picks = json.load(open(pp))
    tmpd = tempfile.mkdtemp()
    INTRO = 2.4
    t = INTRO
    scenes, voice_tracks = [], []
    for i, sc in enumerate(ep['scenes']):
        t0 = t; lines = []
        for j, (who, s) in enumerate(sc['lines']):
            speakers = 'qha' if who == 'all' else who
            sigs = [synth(w, s, tmpd, f'{i}_{j}') for w in speakers]
            dur = max(len(x) for x in sigs) / SR
            lines.append(dict(who=who, text=s, t0=t, t1=t + dur))
            for w, x in zip(speakers, sigs):
                voice_tracks.append((t, x * (0.6 if who == 'all' else 1.0), w))
            t += dur + 0.55
        t += 0.6
        scenes.append(dict(t0=t0 if i else 0.0, t1=t, lines=lines, who=sc['who'], **load_scene(pics, i, picks)))
    total = t + 2.6
    scenes[-1]['t1'] = total

    # mouth opening per frame for each kid, from the loudness of their voice
    nf = int(total * FPS) + 2
    hop = SR // FPS
    env = {w: np.zeros(nf) for w in 'qha'}
    for t0, x, w in voice_tracks:
        for fi in range(len(x) // hop):
            g = int(t0 * FPS) + fi
            if g < nf:
                env[w][g] = max(env[w][g], np.sqrt((x[fi * hop:(fi + 1) * hop] ** 2).mean()))
    for w in env:
        e = env[w]; m = np.percentile(e[e > 0], 85) if (e > 0).any() else 1
        env[w] = np.clip(np.convolve(np.clip(e / m, 0, 1.2), [0.25, 0.5, 0.25], 'same'), 0, 1)

    vtmp = os.path.join(tmpd, 'v.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                           '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20',
                           '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vtmp], stdin=subprocess.PIPE)
    tag = pill('QHA Stories', 40, NAVY, WHITE)
    title = pill(ep['topic'], 90, YEL, NAVY)
    moral = pill(ep['moral'], 72, NAVY, YEL)
    end_t = scenes[-1]['lines'][-1]['t1'] + 0.4
    for f in range(int(total * FPS)):
        tt = f / FPS
        si = max(i for i, s in enumerate(scenes) if s['t0'] <= tt)
        sc = scenes[si]
        o = env[sc['who']][f]
        fg = talk(sc['fg'], sc['mouth'], o) if sc['mouth'] and o > 0.05 else None
        im = kb(sc, (tt - sc['t0']) / (sc['t1'] - sc['t0']), si, fg)
        if si > 0 and tt - sc['t0'] < 0.35:      # cross-fade from the previous scene
            prev = scenes[si - 1]
            im = Image.blend(kb(prev, 1.0, si - 1), im, (tt - sc['t0']) / 0.35)
        im = im.convert('RGBA')
        paste(im, tag, W / 2, 70)
        if tt < INTRO:
            a = out_back(tt / 0.5)
            paste(im, title, W / 2, 1600, 0.6 + 0.4 * a, clamp(tt / 0.25) * clamp((INTRO - tt) / 0.3))
        for ln in sc['lines']:
            if ln['t0'] - 0.1 <= tt < ln['t1'] + 0.4:
                paste(im, name_bubble(ln['text'], ln['who']), W / 2, 1600, 1, clamp((tt - ln['t0'] + 0.1) / 0.2))
        if tt > end_t:
            paste(im, moral, W / 2, 1600, 0.6 + 0.4 * out_back((tt - end_t) / 0.5), clamp((tt - end_t) / 0.3))
        ff.stdin.write(im.convert('RGB').tobytes())
        if f % 300 == 0:
            print('frame', f, flush=True)
    ff.stdin.close(); ff.wait()

    n = int(SR * total) + SR
    voice = np.zeros(n)
    for t0, x, _ in voice_tracks:
        a = int(t0 * SR); voice[a:a + len(x)] += x
    mus = music(total, 40 + k)
    duck = np.ones(len(mus))
    for t0, x, _ in voice_tracks:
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
    print(render(int(sys.argv[1]), sys.argv[2], sys.argv[3])['title'])
