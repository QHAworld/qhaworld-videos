"""Daily TikTok shorts (3 series, 3D cast).  python3 make.py episodes/<slug>.json <stage>
stages, in order: voices  preview  film  render  check     (each one resumes; work files in /home/claude/work/<slug>)
words: hi = Devanagari spelling for the voice, ur = Urdu/Shahmukhi subtitle, sub = Roman or English subtitle. See RUNBOOK.md"""
import sys, os, json, math, subprocess, difflib, base64
H = os.path.dirname(os.path.abspath(__file__)); LION = os.path.join(os.path.dirname(H), 'lion')
EP = os.path.abspath(sys.argv[1]); STAGE = sys.argv[2]; E = json.load(open(EP)); S = E['shots']; SLUG = E['slug']
CAST = json.load(open(H + '/cast.json')); SER = json.load(open(H + '/series.json'))[E['series']]
sys.path.insert(0, H); import end                               # the follow ending (end.py): every film gets it
MD = os.environ.get('LION_MODELS', '/home/claude/models'); VENV = os.environ.get('LION_VENV', '/home/claude/lionvenv')
W = '/home/claude/work/' + SLUG; SR = 44100; FPS = 24; OFF = .12; MIN, MAX = 62, 88
for d in ('raw', 'vo', 'ov', 'sh'): os.makedirs(f'{W}/{d}', exist_ok=True)
os.chdir(W)
def run(c, **k): print('+', ' '.join(map(str, c))[:170], flush=True); subprocess.run(c, check=True, **k)
def load(p, d): return json.load(open(p)) if os.path.exists(p) else d
def assert_ep():
    ids = [s['id'] for s in S]; assert len(set(ids)) == len(ids), 'double shot ids'
    for s in S:
        sc = E['scenes'].get(s.get('scene')); assert sc, s['id'] + ': unknown scene'
        for w in [*s.get('pose', {}), *s.get('hold', {}), *s.get('moods', {}), *s.get('show', []), *s.get('walk', {})]: assert w in sc['chars'], f"{s['id']}: {w} is not in scene {s['scene']}"
        c = s.get('cam', 'two'); assert ':' not in c or c.startswith('at:') or c.split(':')[1] in sc['chars'], s['id'] + ': cam on somebody who is not in the scene'
        if s.get('who'):
            assert s['who'] in CAST, s['who'] + ' is not in cast.json'
            assert s.get('hi') and s.get('ur') and s.get('sub'), s['id'] + ': needs hi, ur, sub'
        else: assert s.get('n'), s['id'] + ': a silent shot needs n'
assert_ep()

def cues():
    V = json.load(open('voices.json')); t = 0; C = {}
    for s in S:
        n = math.ceil((V[s['id']]['dur'] + OFF + s.get('tail', .3)) * FPS) if s.get('who') else s['n']
        if s.get('laugh'): n += 40
        C[s['id']] = dict(cue=s['id'], t=t, n=n); t += n / FPS
    return C, t

def voices():
    V = load('voices.json', {}); L = [s for s in S if s.get('who')]
    V = {k: v for k, v in V.items() if any(s['id'] == k and s['hi'] == v['text'] for s in L)}
    for rnd in range(3):
        todo = [s for s in L if V.get(s['id'], {}).get('score', 0) < .8]
        if not todo: break
        J = [dict(ref=f"{H}/refs/{CAST[s['who']]['ref']}.wav", text=s['hi'], seed=100 * rnd + 7 + i, ex=[.65, .5, .6][rnd], cfg=[.5, .5, .35][rnd],
                  out=f"{W}/raw/{s['id']}_{abs(hash_(s['hi']))}_{rnd}.wav") for i, s in enumerate(todo)]
        json.dump(J, open('jobs.json', 'w'), ensure_ascii=False); run([VENV + '/bin/python', H + '/say.py', 'jobs.json'])
        json.dump([dict(id=s['id'], hi=s['hi'], out=j['out']) for s, j in zip(todo, J)], open('asr.json', 'w'), ensure_ascii=False)
        run([sys.executable, H + '/make.py', EP, '_asr'])            # separate process: whisper and the voice model never share memory
        for r in json.load(open('asr_out.json')):
            if r['score'] > V.get(r['id'], {}).get('score', -1): trim(r['out'], f"vo/{r['id']}.wav"); V[r['id']] = dict(dur=dur(f"vo/{r['id']}.wav"), score=r['score'], heard=r['heard'], text=r['hi'])
        json.dump(V, open('voices.json', 'w'), ensure_ascii=False, indent=1)
    miss = [s['id'] for s in L if s['id'] not in V]
    if miss: sys.exit(f'STAGE voices FAILED: no usable take for {miss}: reword them and run again')
    for s in L: print(s['id'], s['who'], round(V[s['id']]['score'], 2), round(V[s['id']]['dur'], 1), 's | heard:', V[s['id']]['heard'])
    print('WEAK LINES (reword under .70):', [s['id'] for s in L if V[s['id']]['score'] < .7]); length()
def hash_(t):
    import zlib; return zlib.crc32(t.encode())
def length():
    T = cues()[1] + end.seconds(E['series']); ok = MIN <= T <= MAX; print(f"LENGTH {T:.1f} s (with the {end.seconds(E['series']):.1f} s follow ending)", 'OK' if ok else f'NOT OK: must be {MIN}-{MAX} s, add or cut lines and run voices again', flush=True); return ok
def dur(f):
    import soundfile as sf; i = sf.info(f); return i.frames / i.samplerate
def trim(a, b):
    import soundfile as sf, numpy as np
    y, r = sf.read(a); nz = np.where(np.abs(y) > .01)[0]; y = y[max(0, nz[0] - int(.05 * r)):nz[-1] + int(.12 * r)]; k = int(.02 * r); y[-k:] *= np.linspace(1, 0, k); sf.write(b, y * (.89 / max(.05, np.abs(y).max())), r)
def recog(files):
    import sherpa_onnx as so, soundfile as sf, numpy as np
    D = MD + '/asr/medium-'; R = so.OfflineRecognizer.from_whisper(encoder=D + 'encoder.int8.onnx', decoder=D + 'decoder.int8.onnx', tokens=D + 'tokens.txt', language='hi', task='transcribe', num_threads=2)
    for f in files:
        if not os.path.exists(f): yield None; continue
        y, r = sf.read(f); y = y.mean(1) if y.ndim > 1 else y; st = R.create_stream(); [st.set_option(k, v) for k, v in (('max_tokens_per_second', '40'),)]; st.accept_waveform(r, y.astype(np.float32)); R.decode_stream(st); yield st.result.text
norm = lambda s: ''.join(c for c in s.replace('़', '').replace('ँ', 'ं') if c.isalpha() or '\u0900' <= c <= '\u094d')
def sim(a, b): return difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()
def _asr():
    J = json.load(open('asr.json')); O = []
    for j, t in zip(J, recog([j['out'] for j in J])):
        if t is None: continue
        d = dur(j['out']); sc = sim(j['hi'], t) - (.4 if d > 3 + len(j['hi']) * .13 else 0)     # runaway take
        O.append(dict(j, score=sc, heard=t)); print(j['id'], round(sc, 2), round(d, 1), t, flush=True)
    json.dump(O, open('asr_out.json', 'w'), ensure_ascii=False)

BV = os.environ.get('BVENV', '/home/claude/bvenv') + '/bin/python'
def _film(*a):
    json.dump({k: dict(n=v['n']) for k, v in cues()[0].items()}, open('cues3d.json', 'w')); run([BV, H + '/film3d.py', EP, *a], stderr=subprocess.DEVNULL if not os.environ.get('DEBUG') else None)
def preview(): _film('preview', *sys.argv[3:])
def film():
    if not length(): sys.exit('STAGE film STOPPED: fix the length first')
    _film(*sys.argv[3:])

HTML = r"""<meta charset=utf8><canvas id=c width=1080 height=1920></canvas><script>
const c=document.getElementById('c').getContext('2d');
async function boot(){await Promise.all([['Nas','fonts/noto-nastaliq-urdu-arabic-700-normal.woff2','700'],['Pop','fonts/Poppins-Bold.ttf','700'],['Pop','fonts/Poppins-Medium.ttf','500']].map(async f=>{let x=new FontFace(f[0],`url(${f[1]})`,{weight:f[2]});await x.load();document.fonts.add(x)}))}
function wrap(t,m){let o=[],l='';for(const w of t.split(' ')){let n=l?l+' '+w:w;if(c.measureText(n).width>m&&l){o.push(l);l=w}else l=n}o.push(l);return o}
function rr(x,y,w,h,r,col){c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function U(s,x,y,px,col){c.direction='rtl';c.textAlign='center';c.font=`700 ${px}px Nas`;c.fillStyle=col;const P=s.split(/(?<=[دڈذرڑزژو])(?=ھی(?!\p{L})|کھے)|(?<=ا)(?=ئیے)/u),G=P.map((q,i)=>i?px*(q[0]=='ھ'?.6:q[0]=='ئ'?.2:.32):0),T=P.reduce((a,q,i)=>a+c.measureText(q).width-G[i],0);c.textAlign='right';let X=x+T/2;P.forEach((q,i)=>{X+=G[i];c.fillText(q,X,y);X-=c.measureText(q).width});c.direction='ltr'}   // the font leaves a hole inside words like adhi, rakhe: close it
function draw(l){c.clearRect(0,0,1080,1920);c.textBaseline='middle';const B=l.bg;
 rr(30,120,1020,96,22,B);c.textAlign='left';c.font='700 34px Pop';c.fillStyle=l.col;c.fillText(l.head,62,170);
 c.font='700 40px Nas';U(l.headur,1018-c.measureText(l.headur).width/2,162,40,'#fff');
 if(l.title){c.font='700 74px Nas';let t=wrap(l.title.ur,860);c.font='700 46px Pop';let e=wrap(l.title.sub,860);let h=80+t.length*140+e.length*64,y0=1500-h;rr(70,y0,940,h,34,B);
   t.forEach((s,i)=>U(s,540,y0+95+i*140,74,l.col));c.textAlign='center';c.font='700 46px Pop';c.fillStyle='#fff';e.forEach((s,i)=>c.fillText(s,540,y0+70+t.length*140+i*64))}
 if(l.source){c.font='500 32px Pop';let q=wrap(l.source,900);rr(50,240,980,30+q.length*48,22,B);c.textAlign='center';c.fillStyle='#ffe9a8';q.forEach((s,i)=>c.fillText(s,540,278+i*48))}
 if(!l.ur)return c.canvas.toDataURL();
 c.font='700 60px Nas';let u=wrap(l.ur,880);c.font='500 36px Pop';let e=wrap(l.sub,880);
 const LH=u.slice(1).some(s=>/سمجھ|کتھ|گھم|صحیح|یکھ|گئے/.test(s))?146:112;let h=76+u.length*LH+e.length*50,y0=1650-h;rr(50,y0,980,h,30,B);
 c.font='700 32px Pop';let q=c.measureText(l.name).width+50;rr(80,y0-50,q,58,18,l.ncol);c.fillStyle='#22151c';c.textAlign='center';c.fillText(l.name,80+q/2,y0-20);
 u.forEach((s,i)=>U(s,540,y0+82+i*LH,60,'#fff'));c.textAlign='center';c.font='500 36px Pop';c.fillStyle='#ffe9a8';e.forEach((s,i)=>c.fillText(s,540,y0+48+u.length*LH+i*50));return c.canvas.toDataURL()}
</script>"""
def overlays():
    import http.server, threading, functools
    from playwright.sync_api import sync_playwright
    open(LION + '/_shorts.html', 'w').write(HTML)
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=LION)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.goto(f'http://127.0.0.1:{srv.server_port}/_shorts.html'); g.evaluate('boot()')
        for i, s in enumerate(S):
            c = CAST.get(s.get('who'), {})
            d = g.evaluate('(l)=>draw(l)', dict(ur=s.get('ur'), sub=s.get('sub'), name=s.get('label', c.get('name')), ncol=c.get('color', '#fff'), head=SER['head'], headur=SER['head_ur'], col=SER['color'], bg=SER['bg'],
                                                title=E['title'] if i == 0 and not s.get('who') else None, source=s.get('source')))
            open(f"ov/{s['id']}.png", 'wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
    srv.shutdown(); os.remove(LION + '/_shorts.html')

def music():
    import numpy as np, soundfile as sf
    C, END = cues(); N = int(END * SR) + SR; rs = lambda y, r: np.interp(np.arange(int(len(y) * SR / r)) * r / SR, np.arange(len(y)), y)
    def rd(f):
        y, r = sf.read(f); y = y.mean(1) if y.ndim > 1 else y; return y if r == SR else rs(y, r)
    if SER['music'] == 'desi':
        json.dump(list(C.values()), open('cues.json', 'w')); json.dump({s['id']: (s['mood'] if s['mood'] != 'sad' else 'calm') for s in S}, open('plan.json', 'w'))
        run([sys.executable, LION + '/desi.py', 'cues.json', 'plan.json', 'desi.mid']); run(['fluidsynth', '-ni', '-q', '-g', '0.7', '-r', str(SR), '-F', 'desi.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', 'desi.mid'])
        m = rd('desi.wav'); m = np.pad(m, (0, max(0, N - len(m))))[:N] * .32
    else:                                                    # Islamic series: NO instruments, only a soft breeze
        rg = np.random.default_rng(5); f = np.fft.rfftfreq(N, 1 / SR); X = np.fft.rfft(rg.standard_normal(N)) / np.maximum(f, 60) * np.exp(-(f / 900) ** 2); b = np.fft.irfft(X, N); b /= np.abs(b).max()
        m = b * .035 * (.7 + .3 * np.sin(2 * np.pi * np.arange(N) / SR / 9))
    v = np.zeros(N); duck = np.ones(N)
    for s in S:
        a = int((C[s['id']]['t'] + OFF) * SR)
        if s.get('who'): y = rd(f"vo/{s['id']}.wav"); y = y[:N - a]; v[a:a + len(y)] += y; duck[a:a + len(y)] = .45
        if s.get('laugh'):
            a += int((json.load(open('voices.json'))[s['id']]['dur'] + .1) * SR) if s.get('who') else 0; y = rd(LION + '/sfx/laugh_n0.wav')[:int(1.7 * SR)]; y = y[:N - a]; v[a:a + len(y)] += .6 * y
    duck = np.convolve(duck, np.ones(4410) / 4410, 'same'); mix = (v + m * duck)[:int(END * SR)]; k = int(.6 * SR); mix[-k:] *= np.linspace(1, 0, k)
    sf.write('mix_raw.wav', (mix / max(1e-6, np.abs(mix).max()) * .9).astype(np.float32), SR); run(['ffmpeg', '-y', '-v', 'error', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), 'mix.wav'])

def render():
    if not length(): sys.exit('STAGE render STOPPED: fix the length first')
    C, END = cues(); overlays(); music(); X = ['-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast', '-pix_fmt', 'yuv420p']
    for i, s in enumerate(S):
        n = C[s['id']]['n']; o = f"sh/{s['id']}.mp4"
        run(['ffmpeg', '-y', '-v', 'error', '-i', f"sh3/{s['id']}.mp4", '-i', f"ov/{s['id']}.png", '-filter_complex', '[0:v][1:v]overlay=0:0', '-frames:v', str(n), *X, '-an', o])
    end.make(E['series'], f"sh3/{S[-1]['id']}.mp4", 'sh/_end.mp4', X, E.get('ask'))
    import numpy as np, soundfile as sf
    a, r1 = sf.read('mix.wav'); b, r2 = sf.read(end.wav(E['series'])); assert r1 == r2 == SR; fit = lambda y, n: np.pad(y.mean(1) if y.ndim > 1 else y, (0, max(0, n - len(y))))[:n]
    n1 = round(END * SR); n2 = round(end.seconds(E['series']) * SR); sf.write('full.wav', np.concatenate([fit(a, n1), fit(b, n2)]).astype(np.float32), SR); END += end.seconds(E['series'])
    open('list.txt', 'w').write(''.join(f"file 'sh/{i}.mp4'\n" for i in [s['id'] for s in S] + ['_end']))
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-i', 'full.wav', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SLUG + '.mp4'])
    run(['ffmpeg', '-y', '-v', 'error', '-i', SLUG + '.mp4', '-vf', f'fps=12/{END},scale=300:-1,tile=6x2', '-frames:v', '1', 'film.jpg']); print('FILM', f'{W}/{SLUG}.mp4', 'LOOK AT', W + '/film.jpg')

def check():
    """Final gate: size, length, sound and every spoken line heard under the music. Prints PUBLISH OK or DO NOT PUBLISH."""
    f = SLUG + '.mp4'; I = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration,size:stream=codec_type,width,height', '-of', 'json', f])); bad = []
    D = float(I['format']['duration']); v = [x for x in I['streams'] if x['codec_type'] == 'video'][0]
    if not 61 <= D <= 89: bad.append(f'length {D:.1f}')
    if (v['width'], v['height']) != (1080, 1920): bad.append('picture size')
    if not any(x['codec_type'] == 'audio' for x in I['streams']): bad.append('no sound')
    C, film_end = cues(); L = [s for s in S if s.get('who')]
    if abs(D - film_end - end.seconds(E['series'])) > .3: bad.append('the follow ending is missing: run render again')
    for s in L: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(C[s['id']]['t']), '-t', str(C[s['id']]['n'] / FPS), '-i', f, '-ac', '1', '-ar', '16000', f"raw/chk_{s['id']}.wav"], check=True)
    sc = []
    for s, t in zip(L, recog([f"raw/chk_{s['id']}.wav" for s in L])): sc.append(sim(s['hi'], t)); print(s['id'], round(sc[-1], 2), t, flush=True)
    m = sum(sc) / len(sc); print('speech mean', round(m, 2), 'lowest', round(min(sc), 2))
    if m < .72: bad.append(f'speech mean {m:.2f}')
    print(f'LENGTH {D:.1f} s, {int(I["format"]["size"]) / 1e6:.0f} MB:', 'PUBLISH OK' if not bad else 'DO NOT PUBLISH ' + str(bad))
globals()[STAGE](); print('STAGE', STAGE, 'OK', flush=True)
