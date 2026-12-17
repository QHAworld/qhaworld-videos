"""Green Valley Tales: one long English story film (10-14 min, 16:9) + a vertical teaser Short + a thumbnail.
python3 story.py episodes/gvNN.json <stage> ; stages: voices, images, sheet, render, teaser, thumb, check
Files go to /home/claude/storywork/<slug>/. Every stage continues where it stopped."""
import sys, os, json, re, math, random, subprocess, difflib
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); LION = os.path.join(os.path.dirname(H), 'lion')
EP = os.path.abspath(sys.argv[1]); E = json.load(open(EP)); STAGE = sys.argv[2]
W = f'/home/claude/storywork/{E["slug"]}'; os.makedirs(W, exist_ok=True); os.chdir(W)
MD = os.environ.get('LION_MODELS', '/home/claude/models'); VENV = os.environ.get('LION_VENV', '/home/claude/lionvenv')
SR = 44100; FPS = 24; FW, FH = 1280, 720; FS = FW / 1920
FONT = LION + '/fonts/Poppins-Bold.ttf'; FONTM = LION + '/fonts/Poppins-Medium.ttf'; ANTON = LION + '/fonts/Anton-Regular.ttf'
NAMES = E.get('names', {})                      # who -> display name ("m": "Milo")
COL = {'m': (255, 196, 92), 'b': (255, 160, 200), 't': (150, 220, 120), 'o': (140, 200, 255)}
STYLE = E.get('style', 'adorable 3D animated movie still, soft warm lighting, vibrant colors, highly detailed, no text')
def run(c, **k): print('+', ' '.join(map(str, c))[:200], flush=True); subprocess.run(c, check=True, **k)

def lines():
    L = []
    for s in E['scenes']:
        for k, l in enumerate(s['lines']): L.append(dict(id=f"{s['id']}_{k}", scene=s['id'], **l))
    for k, l in enumerate(E.get('teaser', [])): L.append(dict(id=f"teaser_{k}", scene=None, **l))
    return L

# ---------------- voices ----------------
def asr():
    import sherpa_onnx as so
    D = MD + '/asr/medium-'
    return so.OfflineRecognizer.from_whisper(encoder=D + 'encoder.int8.onnx', decoder=D + 'decoder.int8.onnx', tokens=D + 'tokens.txt', language='en', num_threads=2)
def norm(q): return re.sub('[^a-z0-9]', '', q.lower())
def heard(R, x, r):
    st = R.create_stream(); st.accept_waveform(r, np.pad(x, (2000, r * 3)).astype(np.float32)); R.decode_stream(st); return st.result.text
def trim(x, r):
    a = np.abs(x); th = max(a.max() * 0.03, 1e-4); idx = np.where(a > th)[0]
    if not len(idx): return x
    return x[max(0, idx[0] - int(.04 * r)): idx[-1] + int(.12 * r)]
def voices():
    import soundfile as sf
    os.makedirs('raw', exist_ok=True); os.makedirs('vo', exist_ok=True)
    L = lines(); res = json.load(open('voices.json')) if os.path.exists('voices.json') else {}
    R = None
    for rnd in range(3):                                   # take 0 for every line, then retakes only for weak lines
        todo = [l for l in L if (rnd == 0 and l['id'] not in res) or (l['id'] in res and res[l['id']]['score'] < .8 and res[l['id']]['takes'] == rnd)]
        if not todo: break
        J = [dict(who=l['who'], text=l['text'], ex=l.get('ex', .55 if l['who'] == 'n' else .7), take=rnd, seed=7919 * (i + 1) + rnd + 31 * E['number'],
                  out=f"{W}/raw/{l['id']}_{rnd}.wav", lang='en') for i, l in enumerate(L) if l in todo]
        json.dump(J, open('jobs.json', 'w')); R = None; import gc; gc.collect(); run([VENV + '/bin/python', H + '/say.py', 'jobs.json'])
        if R is None: R = asr()
        for l in todo:
            f = f"raw/{l['id']}_{rnd}.wav"; x, r = sf.read(f); x = trim(x if x.ndim == 1 else x[:, 0], r)
            import scipy.signal as ss
            x16 = ss.resample_poly(x, 16000, r); t = heard(R, x16, 16000); sc = difflib.SequenceMatcher(None, norm(l['text']), norm(t)).ratio()
            old = res.get(l['id'])
            if old is None or sc > old['score']:
                y = ss.resample_poly(x, SR, r); sf.write(f"vo/{l['id']}.wav", y.astype(np.float32), SR)
                res[l['id']] = dict(dur=len(y) / SR, score=round(sc, 2), heard=t, take=rnd, takes=rnd + 1)
            else: res[l['id']]['takes'] = rnd + 1
            print(l['id'], 'take', rnd, 'score %.2f' % sc, '|', t, flush=True)
        json.dump(res, open('voices.json', 'w'), indent=1)
    bad = [(k, v['score']) for k, v in res.items() if v['score'] < .75]
    tot = length(res)
    print('WEAK LINES (reword them, delete raw/ID_* and vo/ID.wav, run voices again):', bad)
    print('FILM LENGTH ESTIMATE %.1f s = %.1f min' % (tot, tot / 60))


# ---------------- motion clips (LTX image-to-video) ----------------
CLIPF = 65                                              # 2.7 s at 24 fps, played at 0.8x speed in the film
def clips():
    os.makedirs('cl', exist_ok=True)
    J = [dict(p=s['move'] + ' The camera is static. Smooth natural motion, adorable 3D animated movie.', img=f"{W}/im/{s['id']}.png", w=768, h=448, n=CLIPF,
              seed=s.get('vseed', 5), out=f"{W}/cl/{s['id']}.mp4") for s in E['scenes'] if s.get('move')]
    J = [j for j in J if not os.path.exists(j['out'])]
    if J: json.dump(J, open('cljobs.json', 'w')); run([sys.executable, LION + '/vid.py', 'cljobs.json'])
    fs = [f"cl/{s['id']}.mp4" for s in E['scenes'] if os.path.exists(f"cl/{s['id']}.mp4")]
    for i in range(0, len(fs), 15):    # contact sheet: first, middle and last frame of each clip
        rows = []
        for f in fs[i:i + 15]:
            run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f, '-vf', "select='eq(n\\,0)+eq(n\\,32)+eq(n\\,64)',scale=256:-1,tile=3x1", '-frames:v', '1', '-vsync', '0', f[:-4] + '_s.jpg'])
            rows.append(f[:-4] + '_s.jpg')
        run(['montage', '-label', '%t'] + rows + ['-tile', '3x', '-geometry', '+3+3', f'clips{i // 15 + 1}.jpg'])
    print('LOOK AT', ' '.join(f'{W}/clips{k + 1}.jpg' for k in range((len(fs) + 14) // 15)))

# ---------------- timeline ----------------
TITLE_T = 4.5; END_T = 7.0; XF = 0.6
def timeline(V):
    T = []; t = TITLE_T; sub = []
    for s in E['scenes']:
        c = t + (2.4 if os.path.exists(f"{W}/cl/{s['id']}.mp4") else 0.45); segs = []   # open on the moving scene before anyone speaks
        for k, l in enumerate(s['lines']):
            i = f"{s['id']}_{k}"; d = V[i]['dur']; segs.append((i, c, d, l)); c += d + (0.5 if l['who'] == 'n' else 0.35)
        end = max(c + 0.35, t + s.get('min', 4.0))
        T.append(dict(id=s['id'], t0=t, t1=end, segs=segs)); t = end
    return T, t + END_T
def length(V):
    try: return timeline(V)[1]
    except KeyError: return 0

# ---------------- images ----------------
def images():
    os.makedirs('im', exist_ok=True)
    C = E.get('cast', {})
    J = [dict(p=s['img'].format(**C).rstrip('. ') + ', ' + STYLE, out=f"{W}/im/{s['id']}.png", seed=s.get('seed', 1000 + 37 * i + E['number'])) for i, s in enumerate(E['scenes'])]
    J = [j for j in J if not os.path.exists(j['out'])]
    if J:
        json.dump(J, open('imjobs.json', 'w'))
        run([sys.executable, '-c', f"import sys,json;sys.path.insert(0,'{LION}');import img;img.run(json.load(open('imjobs.json')),W=1344,H=768)"])
        run([sys.executable, LION + '/img.py', '--dec', 'imjobs.json'])
    sheet()
def sheet():
    fs = [f"im/{s['id']}.png" for s in E['scenes'] if os.path.exists(f"im/{s['id']}.png")]
    for i in range(0, len(fs), 24):
        run(['montage', '-label', '%t'] + fs[i:i + 24] + ['-tile', '6x', '-geometry', '320x183+3+3', '-pointsize', '18', f'sheet{i // 24 + 1}.jpg'])
    print('LOOK AT', ' '.join(f'{W}/sheet{i // 24 + 1}.jpg' for i in range(0, len(fs), 24)))

# ---------------- text rendering ----------------
def text_img(txt, size, width, color=(255, 255, 255), font=FONT, stroke=5, name=None, ncol=(255, 220, 120), align='center'):
    from PIL import Image, ImageDraw, ImageFont
    F = ImageFont.truetype(font, size); words = txt.split(); rows = []; cur = ''
    d0 = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    for w in words:
        test = (cur + ' ' + w).strip()
        if d0.textlength(test, font=F) > width and cur: rows.append(cur); cur = w
        else: cur = test
    rows.append(cur)
    lh = int(size * 1.22); NF = ImageFont.truetype(font, int(size * .72)); top = int(size * .95) if name else 0
    im = Image.new('RGBA', (width + 2 * stroke + 20, top + lh * len(rows) + 2 * stroke + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if name: d.text((im.width // 2, 0), name, font=NF, fill=ncol + (255,), anchor='ma', stroke_width=4, stroke_fill=(0, 0, 0, 255))
    for i, r in enumerate(rows):
        x = im.width // 2 if align == 'center' else stroke + 10
        d.text((x, top + i * lh + stroke), r, font=F, fill=color + (255,), anchor='ma' if align == 'center' else 'la', stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
    return np.array(im)
def paste(fr, rgba, x, y):
    h, w = rgba.shape[:2]; x0, y0 = max(0, x), max(0, y); x1, y1 = min(fr.shape[1], x + w), min(fr.shape[0], y + h)
    if x1 <= x0 or y1 <= y0: return
    a = rgba[y0 - y:y1 - y, x0 - x:x1 - x]; al = a[:, :, 3:4].astype(np.float32) / 255
    fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - al) + a[:, :, 2::-1] * al).astype(np.uint8)   # RGBA -> BGR

# ---------------- audio ----------------
def mix(placements, total, seed, out, music_gain=.30, duck=.09):
    import soundfile as sf, scipy.signal as ss
    run([sys.executable, H + '/music.py', str(total + 4), str(seed), 'music.wav'])
    m, r = sf.read('music.wav'); m = m if m.ndim == 1 else m.mean(1)
    if r != SR: m = ss.resample_poly(m, SR, r)
    N = int(total * SR); m = np.pad(m, (0, max(0, N - len(m))))[:N]; m = m / (np.abs(m).max() + 1e-6)
    v = np.zeros(N); act = np.zeros(N)
    for f, t in placements:
        x, _ = sf.read(f); a = int(t * SR); b = min(N, a + len(x)); v[a:b] += x[:b - a]; act[max(0, a - int(.25 * SR)):min(N, b + int(.35 * SR))] = 1
    k = int(.3 * SR); env = np.convolve(act, np.ones(k) / k, 'same'); g = music_gain - (music_gain - duck) * env
    fade = np.ones(N); fl = int(2.5 * SR); fade[-fl:] = np.linspace(1, 0, fl); fade[:int(.5 * SR)] = np.linspace(0, 1, int(.5 * SR))
    y = v + m * g * fade; y = y / max(1, np.abs(y).max() / .95)
    sf.write('mix_raw.wav', y.astype(np.float32), SR)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11', '-ar', str(SR), out])

# ---------------- talking close-ups (talk2 engine, faces.json) ----------------
FACES = json.load(open(H + '/faces.json'))
GEST = [[{"g": "nod", "t": .3, "d": 1.0, "amt": .6}], [{"g": "tilt", "t": .2, "d": "L", "amt": .7}], [{"g": "brow", "t": .2, "d": 1.2}],
        [{"g": "tilt", "t": .2, "d": "L", "amt": -.7}], [{"g": "side", "t": .4, "d": .8, "amt": 1}], [{"g": "nod", "t": .5, "d": .9, "amt": .5}, {"g": "brow", "t": .1, "d": .8}]]
def talk_jobs(V):
    J = []
    for k, l in enumerate([l for l in lines() if l['scene'] and l['who'] != 'n']):
        f = FACES[l['who']]; d = V[l['id']]['dur']; n = int(math.ceil((d + .12 + .4) * 24))
        act = [dict(g['g'] and g, d=(n / 24 - g['t'] - .1) if g['d'] == 'L' else g['d']) for g in GEST[(k * 7 + E['number']) % len(GEST)]]
        J.append(dict(img=f"{H}/heroes/{l['who']}.png", who=l['who'], wav=f"{W}/vo/{l['id']}.wav", n=n, off=.12, seed=40 + k, act=act,
                      cam=[f['head'][0], (f['head'][1] + f['m'][1]) / 2, .82, .76], out=f"{W}/tk/{l['id']}.mp4"))
    return J
def talk():
    os.makedirs('tk', exist_ok=True); V = json.load(open('voices.json')); J = [j for j in talk_jobs(V) if not os.path.exists(j['out'])]
    print('talking close-ups to make:', len(J), flush=True)
    for i in range(0, len(J), 8):                       # small batches so a restart loses little
        json.dump(J[i:i + 8], open('tkjobs.json', 'w')); run([sys.executable, H + '/talk.py', 'tkjobs.json'])
    J = talk_jobs(V); sel = J[::max(1, len(J) // 6)][:6]; json.dump([dict(j, n=min(j['n'], 60)) for j in sel], open('tkprev.json', 'w'))
    run([sys.executable, H + '/talk.py', 'tkprev.json', 'talk.jpg']); print('LOOK AT', W + '/talk.jpg')
def talk_band(j):
    """Where the face sits in talk2's 1080x1920 output: a 1080x1080 square around head and shoulders."""
    f = FACES[j['who'].replace('gv_', '')]; cx, cy, z0, z1 = j['cam']; z = (z0 + z1) / 2; vw = 768 * z; vh = vw * 1920 / 1080
    top = max(cy - .47 * vh, 4); fy = ((f['head'][1] + f['m'][1]) / 2 - top) * 1920 / vh
    y0 = int(min(max(fy - 1080 * .45, 0), 1920 - 1080)); return y0, 1080
def talk_compose(sq):
    """Square talking shot in the middle of the 16:9 frame, the sides filled with a soft blurred copy."""
    import cv2
    fg = cv2.resize(sq, (FH, FH), interpolation=cv2.INTER_AREA)
    bg = cv2.GaussianBlur(cv2.resize(sq, (160, 160), interpolation=cv2.INTER_AREA), (0, 0), 6)
    bg = cv2.resize(bg, (FW, FW), interpolation=cv2.INTER_LINEAR)[(FW - FH) // 2:(FW - FH) // 2 + FH]
    fr = (bg * .55).astype(np.uint8); x = (FW - FH) // 2; fr[:, x:x + FH] = fg
    sh = np.linspace(.35, 1, 24)                       # soft shadow edge around the square
    for k in range(24):
        fr[:, x - 24 + k] = (fr[:, x - 24 + k] * sh[k]).astype(np.uint8); fr[:, x + FH + 23 - k] = (fr[:, x + FH + 23 - k] * sh[k]).astype(np.uint8)
    return fr
def kb_matrix(sid, p, iw, ih):
    """Slow Ken Burns zoom for a still picture (used only when a scene has no motion clip)."""
    s = max(FW / iw, FH / ih) * (1 + .06 * p); return np.float32([[s, 0, FW / 2 - s * iw / 2], [0, s, FH / 2 - s * ih / 2]])

# ---------------- render the long film ----------------
SPEED = 0.8
def read_clip(path, crop=None):
    import cv2
    cap = cv2.VideoCapture(path); fr = []
    while True:
        ok, f = cap.read()
        if not ok: break
        if crop: fr.append(talk_compose(f[crop[0]:crop[0] + crop[1]])); continue
        h, w = f.shape[:2]; s = max(FW / w, FH / h); f = cv2.resize(f, (int(round(w * s)), int(round(h * s))), interpolation=cv2.INTER_CUBIC)
        y0, x0 = (f.shape[0] - FH) // 2, (f.shape[1] - FW) // 2; fr.append(f[y0:y0 + FH, x0:x0 + FW])
    return fr
def render():
    import cv2
    V = json.load(open('voices.json')); T, total = timeline(V)
    pl = [(f'vo/{i}.wav', t) for sc in T for (i, t, d, l) in sc['segs']]
    mix(pl, total, 100 + E['number'], 'film.wav')
    TJ = {os.path.basename(j['out'])[:-4]: j for j in talk_jobs(V)}
    SUB = []; TALK = []
    for sc in T:
        for (i, t, d, l) in sc['segs']:
            nm = NAMES.get(l['who']) if l['who'] != 'n' else None
            SUB.append((t, t + d + .25, text_img(l.get('sub', l['text']), int(50 * FS), int(1500 * FS), name=nm, ncol=COL.get(l['who'], (255, 220, 120)), stroke=4)))
            if i in TJ and os.path.exists(f'tk/{i}.mp4'): TALK.append((t - .12, t + d + .35, i))
    title = text_img(E['title'], int(92 * FS), int(1500 * FS), stroke=5); series = text_img(E.get('series', 'Green Valley Tales'), int(44 * FS), int(1500 * FS), color=(255, 214, 102), stroke=4)
    lesson_h = text_img('Lesson of the day', int(48 * FS), int(1500 * FS), color=(255, 214, 102), stroke=4); lesson = text_img(E['lesson'], int(70 * FS), int(1500 * FS), stroke=5)
    outro = text_img('A new story every day on QHA World. Subscribe!', int(40 * FS), int(1500 * FS), color=(230, 230, 230), stroke=3)
    nF = int(total * FPS); first, last = T[0]['id'], T[-1]['id']; cache = {}
    def clipf(sid):
        if sid not in cache:
            if len(cache) > 3: cache.pop(next(iter(cache)))
            p = f'cl/{sid}.mp4'
            cache[sid] = read_clip(p) if os.path.exists(p) else [cv2.warpAffine(cv2.imread(f'im/{sid}.png'), kb_matrix(sid, 0, 1344, 768), (FW, FH))]
        return cache[sid]
    def scene_frame(sid, t0, t1, t):
        F = clipf(sid); k = min(len(F) - 1, int(max(0, t - t0) * FPS * SPEED)); fr = F[k]
        p = min(1, max(0, (t - t0) / max(.1, t1 - t0))); z = 1 + .06 * p          # slow push-in over the whole scene
        M = cv2.getRotationMatrix2D((FW / 2, FH / 2), 0, z); return cv2.warpAffine(fr, M, (FW, FH), borderMode=cv2.BORDER_REFLECT)
    tk = {}
    def talk_frame(i, t0, t):
        if i not in tk:
            tk.clear(); j = TJ[i]; tk[i] = read_clip(f'tk/{i}.mp4', talk_band(j))
        F = tk[i]; return F[min(len(F) - 1, max(0, int((t - t0) * FPS)))]
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{FW}x{FH}', '-r', str(FPS), '-i', '-', '-i', 'film.wav',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-g', '96',
                           '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', f'{E["slug"]}.mp4'], stdin=subprocess.PIPE)
    si = 0; ti = 0
    for n in range(nF):
        t = n / FPS
        if t < TITLE_T:
            fr = (scene_frame(first, 0, TITLE_T, t) * .45).astype(np.uint8)
            paste(fr, series, (FW - series.shape[1]) // 2, int(360 * FS)); paste(fr, title, (FW - title.shape[1]) // 2, int(440 * FS))
            if t > TITLE_T - XF:
                b = scene_frame(first, T[0]['t0'], T[0]['t1'], T[0]['t0']); a = (t - (TITLE_T - XF)) / XF; fr = cv2.addWeighted(fr, 1 - a, b, a, 0)
        elif t >= T[-1]['t1']:
            fr = (scene_frame(last, T[-1]['t0'], total, t) * .4).astype(np.uint8)
            paste(fr, lesson_h, (FW - lesson_h.shape[1]) // 2, int(330 * FS)); paste(fr, lesson, (FW - lesson.shape[1]) // 2, int(420 * FS))
            paste(fr, outro, (FW - outro.shape[1]) // 2, int(880 * FS))
        else:
            while si < len(T) - 1 and t >= T[si]['t1']: si += 1
            while ti < len(TALK) and t >= TALK[ti][1]: ti += 1
            if ti < len(TALK) and TALK[ti][0] <= t < TALK[ti][1]:
                fr = talk_frame(TALK[ti][2], TALK[ti][0], t).copy()                 # cut to the speaker
            else:
                sc = T[si]; fr = scene_frame(sc['id'], sc['t0'], sc['t1'], t)
                if si + 1 < len(T) and t > sc['t1'] - XF:
                    nx = T[si + 1]; b = scene_frame(nx['id'], nx['t0'], nx['t1'], t); a = (t - (sc['t1'] - XF)) / XF; fr = cv2.addWeighted(fr, 1 - a, b, a, 0)
            for (a0, a1, im) in SUB:
                if a0 <= t < a1: paste(fr, im, (FW - im.shape[1]) // 2, FH - int(50 * FS) - im.shape[0])
        ff.stdin.write(np.ascontiguousarray(fr).tobytes())
        if n % 2400 == 0: print('frame', n, '/', nF, flush=True)
    ff.stdin.close(); ff.wait()
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{E["slug"]}.mp4', '-vf', f'fps=1/{total / 24:.2f},scale=320:-1,tile=6x4', '-frames:v', '1', 'film.jpg'])
    sz = os.path.getsize(f'{E["slug"]}.mp4') / 1e6
    print('FILM', f'{W}/{E["slug"]}.mp4', '%.1f s = %.1f min, %.0f MB. LOOK AT %s/film.jpg' % (total, total / 60, sz, W))

# ---------------- teaser Short (vertical) ----------------
def teaser():
    import cv2
    V = json.load(open('voices.json')); TL = [l for l in lines() if l['id'].startswith('teaser_')]
    t = 1.0; pl = []; subs = []
    for l in TL:
        d = V[l['id']]['dur']; pl.append((f"vo/{l['id']}.wav", t)); subs.append((t, t + d + .2, text_img(l['text'], 54, 940))); t += d + .45
    total = max(t + 3.2, 20.0)
    mix(pl, total, 100 + E['number'], 'teaser.wav', music_gain=.35, duck=.12)
    sc = E.get('teaser_scenes') or [s['id'] for s in E['scenes']][::max(1, len(E['scenes']) // 5)][:5]
    CL = [read_clip(f'cl/{s}.mp4') if os.path.exists(f'cl/{s}.mp4') else [cv2.imread(f'im/{s}.png')] for s in sc]; IM = [c[0] for c in CL]; seg = (total - 3.0) / len(IM)
    top = text_img(E['title'], 76, 960, stroke=6); badge = text_img(E.get('series', 'Green Valley Tales'), 40, 960, color=(255, 214, 102), stroke=4)
    cta1 = text_img('FULL STORY', 84, 960, color=(255, 214, 102), stroke=7); cta2 = text_img(E.get('teaser_when', 'TODAY AT 5 PM'), 84, 960, stroke=7)
    cta3 = text_img('on QHA World', 46, 960, color=(230, 230, 230), stroke=4)
    nF = int(total * FPS)
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '1080x1920', '-r', str(FPS), '-i', '-', '-i', 'teaser.wav',
                           '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart',
                           f'{E["slug"]}-teaser.mp4'], stdin=subprocess.PIPE)
    BG = [cv2.GaussianBlur(cv2.resize(im, (int(im.shape[1] * 1920 / im.shape[0]), 1920))[:, :, :], (0, 0), 30) for im in IM]
    BG = [(b[:, (b.shape[1] - 1080) // 2:(b.shape[1] - 1080) // 2 + 1080] * .5).astype(np.uint8) for b in BG]
    for n in range(nF):
        t = n / FPS; k = min(len(IM) - 1, int(t / seg)); p = (t - k * seg) / seg
        fr = BG[k].copy(); im = CL[k][min(len(CL[k]) - 1, int((t - k * seg) * FPS * SPEED))]; s = 1080 / im.shape[1] * (1.0 + .06 * p); w, h = int(im.shape[1] * s), int(im.shape[0] * s)
        r = cv2.resize(im, (w, h)); x0 = (w - 1080) // 2; y = 560
        fr[y:y + min(h, 1920 - y), :] = r[:min(h, 1920 - y), x0:x0 + 1080]
        paste(fr, badge, (1080 - badge.shape[1]) // 2, 220); paste(fr, top, (1080 - top.shape[1]) // 2, 290)
        if t >= total - 3.0:
            fr = (fr * .35).astype(np.uint8); paste(fr, cta1, (1080 - cta1.shape[1]) // 2, 720); paste(fr, cta2, (1080 - cta2.shape[1]) // 2, 830); paste(fr, cta3, (1080 - cta3.shape[1]) // 2, 960)
        else:
            for (a0, a1, im2) in subs:
                if a0 <= t < a1: paste(fr, im2, (1080 - im2.shape[1]) // 2, 1260)
        ff.stdin.write(fr.tobytes())
    ff.stdin.close(); ff.wait()
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{E["slug"]}-teaser.mp4', '-vf', f'fps=1/{total / 8:.2f},scale=200:-1,tile=8x1', '-frames:v', '1', 'teaser.jpg'])
    print('TEASER', f'{W}/{E["slug"]}-teaser.mp4', '%.1f s. LOOK AT %s/teaser.jpg' % (total, W))

# ---------------- thumbnail ----------------
def thumb():
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    th = E['thumb']; im = Image.open(f"im/{th['scene']}.png").convert('RGB')
    s = max(1280 / im.width, 720 / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    x0 = int((im.width - 1280) * th.get('x', .5)); im = im.crop((x0, (im.height - 720) // 2, x0 + 1280, (im.height - 720) // 2 + 720))
    g = Image.new('L', (1280, 720)); gd = ImageDraw.Draw(g)
    left = th.get('side', 'left') == 'left'
    for x in range(1280):
        v = int(200 * max(0, 1 - (x / 760 if left else (1280 - x) / 760))); gd.line([(x, 0), (x, 720)], fill=v)
    im = Image.composite(Image.new('RGB', im.size, (10, 20, 40)), im, g); d = ImageDraw.Draw(im)
    rows = th['text']; y = 150 if len(rows) == 2 else 90
    for i, r in enumerate(rows):
        F = ImageFont.truetype(ANTON, 118 if len(rows) <= 2 else 100)
        x = 60 if left else 1220; col = (255, 214, 0) if i == len(rows) - 1 else (255, 255, 255)
        d.text((x, y), r, font=F, fill=col, stroke_width=8, stroke_fill=(0, 0, 0), anchor='la' if left else 'ra'); y += int(F.size * 1.12)
    B = ImageFont.truetype(FONT, 34); bt = E.get('series', 'Green Valley Tales'); bw = int(d.textlength(bt, font=B)) + 40
    bx = 60 if left else 1220 - bw; d.rounded_rectangle([bx, 600, bx + bw, 656], 12, fill=(200, 30, 40)); d.text((bx + 20, 606), bt, font=B, fill=(255, 255, 255))
    im.save('thumb.jpg', quality=90); print('THUMB', f'{W}/thumb.jpg', os.path.getsize('thumb.jpg') // 1024, 'KB')

def check():
    import soundfile as sf, scipy.signal as ss
    V = json.load(open('voices.json')); T, total = timeline(V)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{E["slug"]}.mp4', '-ac', '1', '-ar', '16000', 'chk.wav']); x, r = sf.read('chk.wav'); R = asr(); sc = []
    segs = [s for c in T for s in c['segs']]
    for (i, t, d, l) in segs[::4]:
        h = heard(R, x[int(t * r):int((t + d + .1) * r)], r); q = difflib.SequenceMatcher(None, norm(l['text']), norm(h)).ratio(); sc.append(q)
        print(i, 'heard %.2f' % q, '|', h, flush=True)
    print('CHECK mean %.2f, lowest %.2f' % (np.mean(sc), min(sc)))


# ---------------- TikTok parts (owner 2026-12-17: the film in 3 vertical parts on TikTok at 09:00, 13:00, 19:00) ----------------
PART_NEXT = ['Part 2 today at 1 PM', 'Part 3 today at 7 PM', 'Full film on YouTube: QHA World']
def parts():
    import cv2
    V = json.load(open('voices.json')); T, total = timeline(V); n = 3
    cuts = [0.0]
    for k in range(1, n):                                  # cut at the scene start nearest to k/3 of the film
        cuts.append(min((sc['t0'] for sc in T[1:]), key=lambda x: abs(x - total * k / n)))
    cuts.append(total)
    for k in range(n):
        a, b = cuts[k], cuts[k + 1]; out = f'{E["slug"]}-part{k + 1}.mp4'
        top = text_img(E['title'], 78, 980, stroke=6); badge = text_img(f'Part {k + 1} of {n}', 56, 980, color=(255, 214, 102), stroke=5)
        nxt = text_img(PART_NEXT[k], 50, 980, color=(255, 255, 255), stroke=5); ser = text_img(E.get('series', 'Green Valley Tales'), 40, 980, color=(200, 220, 255), stroke=4)
        ov = np.zeros((1920, 1080, 4), np.uint8)
        def put(im, y):
            x = (1080 - im.shape[1]) // 2; h = im.shape[0]; ov[y:y + h, x:x + im.shape[1]] = np.maximum(ov[y:y + h, x:x + im.shape[1]], im)
        put(ser, 300); put(top, 370); put(badge, 480); put(nxt, 1420)
        cv2.imwrite('ov.png', cv2.cvtColor(ov, cv2.COLOR_RGBA2BGRA))
        fc = ('[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.25[bg];'
              '[0:v]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2[v1];[v1][1:v]overlay=0:0[v]')
        run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{a:.2f}', '-to', f'{b:.2f}', '-i', f'{E["slug"]}.mp4', '-i', 'ov.png', '-filter_complex', fc,
             '-map', '[v]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
             '-movflags', '+faststart', out])
        print('PART', k + 1, out, '%.1f s (%.1f-%.1f)' % (b - a, a, b), flush=True)

dict(voices=voices, images=images, clips=clips, talk=talk, parts=parts, sheet=sheet, render=render, teaser=teaser, thumb=thumb, check=check)[STAGE](); print('STAGE', STAGE, 'OK', flush=True)
