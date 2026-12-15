#!/usr/bin/env python3
"""Lion Boss film maker, style 2 (owner's choice 2026-12-09): fixed hero faces that talk, TikTok edits,
desi music (dhol, shehnai, sitar, bansuri) and meme sound effects.   See RUNBOOK.md.
  python3 film2.py episodes/epNN.json <stage> [ids]
stages: voices -> stills -> talk -> fx -> finish -> music -> check
Times in "fx" and "sfx" are seconds from the start of the shot, written as numbers or expressions with
VE (= when the voice of this shot ends) and L (= length of the shot), e.g. "VE-0.55" or "L-0.7"."""
import json, sys, os, math, subprocess, glob
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
EP = os.path.abspath(sys.argv[1]); E = json.load(open(EP)); STAGE = sys.argv[2]
ONLY = sys.argv[3].split(',') if len(sys.argv) > 3 else None
W = os.path.join(os.environ.get('LION_WORK', '/home/claude/lionwork'), E['slug']); os.makedirs(W, exist_ok=True); os.chdir(W)
for d in ('raw', 'vo', 'hdraw', 'hd', 'stills'): os.makedirs(d, exist_ok=True)
S = E['shots']; HD = E.get('heroes', 'heroes'); HERO = {k: (HD if HD.startswith('/') else f'{H}/{HD}') + f'/{k}.png' for k in 'bfd'}
CAM = dict(b=[396, 490, .75, .64], f=[372, 495, .75, .66], d=[450, 640, .88, .80])
SR = 44100

def run(cmd): print('+', ' '.join(cmd)[:160], flush=True); subprocess.run(cmd, check=True)
def voices(): run([sys.executable, H + '/film.py', EP, 'voices'])

def cues():
    v = json.load(open('voices.json')); t = 0; C = []
    for s in S:
        k = s['id']
        if s.get('hi'):
            n = max(s.get('min', 30), math.ceil((v[k]['dur'] + s.get('off', .12) + s.get('tail', .3)) * 24)); ve = s.get('off', .12) + v[k]['dur']
        else:
            n = max(s.get('frames', 36), s.get('min', 30)); ve = n / 24
        C.append(dict(cue=k, t=t, n=n, ve=ve, wav=f'{W}/vo/{k}.wav' if s.get('hi') else None, off=s.get('off', .12))); t += n / 24
    return C
def at(x, c):
    return float(eval(str(x), {'__builtins__': {}}, dict(VE=c['ve'], L=c['n'] / 24))) if isinstance(x, str) else float(x)

def stills():
    """generate the extra pictures an episode asks for ("stills": [{name, prompt, seeds}]) and a contact sheet"""
    J = []
    for x in E.get('stills', []):
        for sd in x.get('seeds', [801, 802, 803]):
            J.append(dict(p=x['prompt'] + ", photorealistic cinematic film still, sharp detailed fur, catchlight in eyes", seed=sd, steps=6, out=f'{W}/stills/{x["name"]}_{sd}.png'))
    if not J: print('no stills'); return
    json.dump(J, open('stills.json', 'w')); run([sys.executable, H + '/img.py', W + '/stills.json']); run([sys.executable, H + '/img.py', '--dec', W + '/stills.json'])
    run(['montage', '-label', '%t'] + sorted(glob.glob('stills/*.png')) + ['-tile', '3x', '-geometry', '380x+4+4', 'stills.jpg'])
    print('LOOK AT', W + '/stills.jpg and set "still" in the shots to the file you pick')

def still_path(p):
    for q in (p, os.path.join(H, p), os.path.join(W, p)):
        if os.path.exists(q): return q
    raise SystemExit('missing still ' + p)

def render_still(s, c, out):
    """a picture with camera movement: zoom keys zk=[[t, z, cx, cy], ...] (z=1 whole width, cx/cy 0..1) and optional walking bob"""
    import cv2, talk2
    img = talk2.up(still_path(s['still'])); Hh, Ww = img.shape[:2]; n = c['n']
    zk = s.get('zk') or [[0, 1.0, .5, .45], [n / 24, 1.1, .5, .45]]; zk = [[at(k[0], c)] + k[1:] for k in zk]
    p = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -vf noise=alls=4:allf=t,format=yuv420p -c:v libx264 -crf 17 -preset veryfast {out}.tmp.mp4'.split(), stdin=subprocess.PIPE)
    ss = lambda x: (lambda y: y * y * (3 - 2 * y))(min(1, max(0, x)))
    for i in range(n):
        t = i / 24; q = max(0, min(len(zk) - 2, sum(1 for k in zk if k[0] <= t) - 1)); a, b = zk[q], zk[q + 1]
        u = ss((t - a[0]) / max(1e-3, b[0] - a[0])); z, cx, cy = [a[j] + (b[j] - a[j]) * u for j in (1, 2, 3)]
        cw = Ww / 1.02 / z; ch = cw * 1920 / 1080; bob = s.get('bob', 0) * abs(np.sin(t * np.pi * 3.3)); sway = s.get('bob', 0) * .45 * np.sin(t * np.pi * 3.3)
        x0 = min(max(cx * Ww - cw / 2 + sway, 0), Ww - cw); y0 = min(max(cy * Hh - ch / 2 - bob, 0), Hh - ch)
        M = np.float32([[1080 / cw, 0, -x0 * 1080 / cw], [0, 1920 / ch, -y0 * 1920 / ch]])
        p.stdin.write(cv2.warpAffine(img, M, (1080, 1920), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.replace(out + '.tmp.mp4', out)

def talk():
    import talk2
    C = {c['cue']: c for c in cues()}
    for k, s in enumerate(S):
        c = C[s['id']]; out = f'hdraw/{s["id"]}.mp4'
        if (ONLY and s['id'] not in ONLY) or (not ONLY and os.path.exists(out)): continue
        if s.get('still'): render_still(s, c, out)
        else:
            who = s['who'] if s['who'] in 'bfd' else s.get('cast', 'd')
            j = dict(img=HERO[who], who=who, wav=None if (s['who'] == 'n' or not s.get('hi')) else c['wav'], n=c['n'], off=c['off'], seed=60 + k + E.get('number', 0),
                     cam=s.get('cam', CAM[who]), out=f'{W}/{out}', **{x: s[x] for x in ('dart', 'shock') if s.get(x)})
            if s.get('zk'): j['zk'] = [[at(q[0], c)] + q[1:] for q in s['zk']]
            if s.get('act'): j['act'] = [dict(e, t=at(e.get('t', 0), c), d=at(e.get('d', 1), c)) for e in s['act']]
            talk2.run(j)
        print(s['id'], 'talk ok', flush=True)

def fx():
    C = {c['cue']: c for c in cues()}
    for s in S:
        if ONLY and s['id'] not in ONLY: continue
        c = C[s['id']]; L = []
        for e in s.get('fx', []):
            e = dict(e)
            for key in ('t', 'd'):
                if key in e: e[key] = at(e[key], c)
            L.append(e)
        run([sys.executable, H + '/fxvid.py', f'hdraw/{s["id"]}.mp4', f'hd/{s["id"]}.mp4', json.dumps(L, ensure_ascii=False)])

def finish():  # subtitles + joined picture (its simple soundtrack is replaced in "music")
    run([sys.executable, H + '/film.py', EP, 'finish'])

def music():
    import soundfile as sf, snd2 as X
    from scipy.signal import resample_poly
    C = cues(); json.dump(C, open('cues.json', 'w')); json.dump({s['id']: s.get('mood', 'calm') for s in S}, open('plan.json', 'w'))
    run([sys.executable, H + ('/sitcom.py' if E.get('music') == 'sitcom' else '/desi.py'), 'cues.json', 'plan.json', 'desi.mid'])
    run(['fluidsynth', '-ni', '-q', '-g', '0.7', '-r', str(SR), '-F', 'desi.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', 'desi.mid'])
    end = C[-1]['t'] + C[-1]['n'] / 24; N = int((end + 1) * SR); V, F, A, M = X.Bus(N), X.Bus(N), X.Bus(N), X.Bus(N); act = np.zeros(N)
    m, r = sf.read('desi.wav'); m = m if m.ndim == 2 else np.stack([m, m], 1); M.x[:min(N, len(m))] = m[:N] / np.abs(m).max() * .8
    for c in C:
        if c['wav']:
            y, r = sf.read(c['wav']); k = int((c['t'] + c['off']) * SR); V.add(y, c['t'] + c['off'], .75); act[k:k + len(y)] = 1
    def load(p, pitch=1.):
        y, r = sf.read(p); y = y.mean(1) if y.ndim > 1 else y; y = resample_poly(y, int(SR / pitch / 10), r // 10)
        a = np.abs(y); i = np.where(a > .03 * a.max())[0]; y = y[i[0]:i[-1] + 1]; return y / np.abs(y).max()
    def crowd(d=2.4):
        y = np.zeros(int(d * SR)); rg = np.random.default_rng(4)
        for p in sorted(glob.glob(H + '/sfx/laugh_*.wav')):
            for _ in range(2):
                l = load(p, rg.uniform(.85, 1.25)); i = int(rg.uniform(0, .35) * SR); l = l[:len(y) - i]; y[i:i + len(l)] += l * rg.uniform(.5, 1)
        t = X.tt(d); y = X.bp(y, 200, 6000) * np.clip(t / .15, 0, 1) * np.clip((d - t) / .8, 0, 1); return y / np.abs(y).max()
    def fade(y, d): y = y[:int(d * SR)]; return y * np.linspace(1, 0, len(y))
    LG = crowd()
    def sound(name, c):
        L = c['n'] / 24
        lib = {'whoosh': lambda: X.whoosh(.5), 'whooshdown': lambda: X.whoosh(.45, False), 'vineboom': X.vineboom, 'vineboomsoft': lambda: fade(X.vineboom(), .5),
               'honk': X.honk, 'slide': lambda: X.slide(.7), 'slideup': lambda: X.slide(.5, True), 'bonk': X.bonk, 'boing': X.boing, 'scratch': X.scratch,
               'crickets': lambda: X.crickets(L), 'riser': lambda: X.riser(1.0), 'ding': X.ding, 'applause': lambda: X.applause(max(1, L - .3)), 'kick': lambda: X.kick(.6),
               'laugh': lambda: LG, 'laughsmall': lambda: fade(LG, 1.2), 'tick': X.tick,
               'tiptoe': lambda: np.concatenate([np.pad(X.pluck(64 if q % 2 else 59, .2), (0, int(.1 * SR))) for q in range(5)])}
        if name in lib: return lib[name]()
        f = sorted(glob.glob(f'{H}/sfx/{name}*.wav'))
        if not f: raise SystemExit('unknown sound ' + name)
        return load(f[0], .85 if name.startswith('meow') else .9)
    for s, c in zip(S, C):
        for e in s.get('sfx', []):
            y = sound(e['n'], c)
            if e.get('max'): y = fade(y, e['max'])
            F.add(y, c['t'] + at(e.get('at', 0), c), e.get('g', .2), e.get('p', 0))
    d = end + .5; t = X.tt(d); A.add(X.lp(X.noise(d), 500) * .5, 0, .025); A.add(X.bp(X.noise(d), 250, 900) * (.6 + .4 * np.sin(2 * np.pi * .13 * t)), 0, .008, -.5)
    k = int(.1 * SR); dk = np.convolve(act, np.ones(2 * k) / (2 * k), 'same'); dk = 1 - .72 * np.clip(dk * 1.5, 0, 1)
    y = M.x * dk[:, None] * .85 + V.x + F.x * dk[:, None] ** .4 + A.x * dk[:, None]
    y = X.hp(y.T, 35).T; y = y / np.abs(y).max() * .98; y = np.tanh(y * 1.3) / np.tanh(1.3) * .9; fo = int(.6 * SR); e = int(end * SR); y[e - fo:e] *= np.linspace(1, 0, fo)[:, None]; y = y[:e]
    sf.write('mix2.wav', y, SR, subtype='PCM_16'); o = f'{W}/{E["slug"]}-final.mp4'
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{E["slug"]}.mp4', '-i', 'mix2.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=9',
         '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-shortest', '-movflags', '+faststart', o])
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', o, '-vf', f'fps=24/{end:.2f},scale=230:-1,tile=8x3', '-frames:v', '1', 'final.jpg'])
    print('FILM', o, round(end, 1), 's. LOOK AT', W + '/final.jpg')

def check():  # can every line still be understood under the music?
    import soundfile as sf, sherpa_onnx as so, difflib
    import re
    en = E.get('lang') == 'en'
    def norm(q):
        if en: return re.sub('[^a-z0-9]', '', q.lower())
        q = re.sub('[^؀-ۿ0-9 ]', '', q); q = re.sub('[،؟۔!.]', '', q)
        for a, b in (('ئ', 'ی'), ('ے', 'ی'), ('ہ', 'ه'), ('ھ', 'ه'), ('ۃ', 'ه'), ('ں', 'ن'), ('آ', 'ا'), ('ؤ', 'و')): q = q.replace(a, b)
        return q.replace(' ', '')
    o = f'{E["slug"]}-final.mp4'; run(['ffmpeg', '-y', '-loglevel', 'error', '-i', o, '-ac', '1', '-ar', '16000', 'chk.wav']); x, r = sf.read('chk.wav')
    D = os.environ.get('LION_MODELS', '/home/claude/models') + '/asr/medium-'
    R = so.OfflineRecognizer.from_whisper(encoder=D + 'encoder.int8.onnx', decoder=D + 'decoder.int8.onnx', tokens=D + 'tokens.txt', language='en' if en else 'ur', num_threads=2)
    for s, c in zip(S, cues()):
        if not s.get('hi'): continue
        a, b = int(c['t'] * r), int((c['t'] + c['n'] / 24) * r); st = R.create_stream(); st.accept_waveform(r, np.pad(x[a:b], (4000, r * 3)).astype(np.float32)); R.decode_stream(st)
        print(s['id'], 'heard %.2f' % difflib.SequenceMatcher(None, norm(s['en' if en else 'ur']), norm(st.result.text)).ratio(), '|', st.result.text, flush=True)

dict(voices=voices, stills=stills, talk=talk, fx=fx, finish=finish, music=music, check=check)[STAGE](); print('STAGE', STAGE, 'OK', flush=True)
