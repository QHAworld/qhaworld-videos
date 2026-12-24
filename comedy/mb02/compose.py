"""Mian Biwi comedy 02 assembly.  python3 compose.py pick|talk|shots|music|final"""
import sys, os, json, math, subprocess, difflib, numpy as np, soundfile as sf
W = '/home/claude/mb02'; LION = '/home/claude/sp/lion'; os.chdir(W)
E = json.load(open('ep.json')); S = E['shots']; STAGE = sys.argv[1]; SR = 44100
def run(c): print('+', ' '.join(map(str, c))[:160], flush=True); subprocess.run(c, check=True)
WHO = {'m': 'mian', 'g': 'begum', 'mv': 'mian', 'gv': 'begum'}

def pick():
    import sherpa_onnx as so
    D = '/home/claude/models/asr/'
    R = so.OfflineRecognizer.from_whisper(encoder=D + 'medium-encoder.int8.onnx', decoder=D + 'medium-decoder.int8.onnx',
                                          tokens=D + 'medium-tokens.txt', language='hi', task='transcribe', num_threads=2)
    os.makedirs('vo', exist_ok=True); V = {}
    norm = lambda s: ''.join(ch for ch in s if ch.isalpha() or ch == ' ').replace('़', '')
    for s in S:
        if not s['who']: continue
        best = None
        for k in range(2):
            f = f"raw/{s['id']}_{k}.wav"; y, r = sf.read(f)
            st = R.create_stream(); st.accept_waveform(r, y.astype(np.float32)); R.decode_stream(st); txt = st.result.text
            ex = norm(s['hi']); ht = norm(txt); ex = ex[:max(len(ht) + 4, int(.6 * len(ex)))]; sc = difflib.SequenceMatcher(None, ex, ht).ratio(); d = len(y) / r
            print(s['id'], k, round(sc, 2), round(d, 1), txt, flush=True)
            if d > 9: sc -= .5   # runaway take
            if best is None or sc > best[0]: best = (sc, f, d, txt)
        y, r = sf.read(best[1]); nz = np.where(np.abs(y) > .01)[0]; y = y[max(0, nz[0] - int(.05 * r)):nz[-1] + int(.12 * r)]
        sf.write(f"vo/{s['id']}.wav", y, r); V[s['id']] = dict(dur=len(y) / r, score=best[0], heard=best[3])
    json.dump(V, open('voices.json', 'w'), ensure_ascii=False, indent=1)
    print('SCORES', {k: round(v['score'], 2) for k, v in V.items()})

def cues():
    V = json.load(open('voices.json')); t = 0; C = []
    for s in S:
        n = math.ceil((V[s['id']]['dur'] + .12 + .35) * 24) if s['who'] else s['n']
        if s['id'] == 'c17': n += 48          # laugh and ending
        C.append(dict(cue=s['id'], t=t, n=n)); t += n / 24
    return C

ACT = {'sneaky': [{'g': 'side', 't': .3, 'd': 1.2, 'amt': 1}, {'g': 'squint', 't': 1.6, 'd': 1.2}],
       'shock': [{'g': 'brow', 't': .05, 'd': 1.6, 'amt': 1.3}, {'g': 'lean', 't': .1, 'd': 1.2}],
       'punch': [{'g': 'smug', 't': .4, 'd': 1.8}, {'g': 'nod', 't': 2.2, 'd': .8, 'amt': .6}],
       'innocent': [{'g': 'tilt', 't': .2, 'd': 2.0, 'amt': .8}, {'g': 'brow', 't': .3, 'd': 1.0}],
       'stare': [{'g': 'brow1', 't': .2, 'd': 2.4}], 'calm': [{'g': 'nod', 't': .4, 'd': 1, 'amt': .5}]}
def talk():
    sys.path.insert(0, LION); import talk2
    F = json.load(open('faces.json'))
    for k, v in F.items():
        talk2.LM[k] = {a: ([tuple(x) for x in b] if a in ('eyes', 'ears') else (tuple(b) if isinstance(b, list) else b)) for a, b in v.items()}
    os.makedirs('tk', exist_ok=True); C = {c['cue']: c for c in cues()}
    for i, s in enumerate(S):
        if s['who'] not in ('m', 'g'): continue
        w = WHO[s['who']]; f = F[w]; out = f"tk/{s['id']}.mp4"
        if os.path.exists(out): continue
        j = dict(img=f"{W}/im/{w}.png", who=w, wav=f"{W}/vo/{s['id']}.wav", n=C[s['id']]['n'], off=.12, seed=70 + i, act=ACT[s['mood']],
                 cam=[f['head'][0], f['head'][1] + 40, .86, .80], out=out)
        talk2.run(j); print('talk', out, flush=True)
    print('TALK OK')

def shots():
    """Still shots (slow push-in) and the overlay pngs (header, name, Shahmukhi + Roman subtitle, title)."""
    C = {c['cue']: c for c in cues()}; os.makedirs('st', exist_ok=True); os.makedirs('ov', exist_ok=True)
    for s in S:
        if s['who'] in ('m', 'g'): continue
        n = C[s['id']]['n']; out = f"st/{s['id']}.mp4"
        run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', f"im/{s['img']}.png", '-vf',
             f"scale=2160:-2,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x1920:fps=24,format=yuv420p",
             '-frames:v', str(n), '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', out])
    import http.server, threading, functools
    from playwright.sync_api import sync_playwright
    open(f'{LION}/_mb.html', 'w').write(HTML)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(http.server.SimpleHTTPRequestHandler, directory=LION))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport=dict(width=1080, height=1920)); g.goto(f'http://127.0.0.1:{srv.server_port}/_mb.html'); g.evaluate('boot()')
        for s in S:
            d = g.evaluate('(l)=>draw(l)', dict(who=s['who'], ur=s.get('ur'), ro=s.get('ro'), title=E['title'] if s['id'] == 'c01' else None))
            import base64; open(f"ov/{s['id']}.png", 'wb').write(base64.b64decode(d.split(',')[1]))
        b.close()
    srv.shutdown(); print('SHOTS OK')

HTML = r"""<meta charset=utf8><canvas id=c width=1080 height=1920></canvas><script>
const c=document.getElementById('c').getContext('2d');const NM={m:['Mian','#ffd23f'],mv:['Mian','#ffd23f'],g:['Begum','#ff7eb3'],gv:['Begum','#ff7eb3']};
async function boot(){await Promise.all([['Nas','fonts/noto-nastaliq-urdu-arabic-700-normal.woff2','700'],['Pop','fonts/Poppins-Bold.ttf','700'],['Pop','fonts/Poppins-Medium.ttf','500']].map(async f=>{let x=new FontFace(f[0],`url(${f[1]})`,{weight:f[2]});await x.load();document.fonts.add(x)}))}
function wrap(t,m){let o=[],l='';for(const w of t.split(' ')){let n=l?l+' '+w:w;if(c.measureText(n).width>m&&l){o.push(l);l=w}else l=n}o.push(l);return o}
function rr(x,y,w,h,r,col){c.fillStyle=col;c.beginPath();c.roundRect(x,y,w,h,r);c.fill()}
function draw(l){c.clearRect(0,0,1080,1920);
 rr(30,40,1020,96,22,'rgba(25,18,20,.82)');c.textBaseline='middle';c.direction='ltr';c.textAlign='left';c.font='700 34px Pop';c.fillStyle='#ffd23f';c.fillText('DESI PUNJABI COMEDY',62,90);
 c.direction='rtl';c.textAlign='center';c.font='700 40px Nas';c.fillStyle='#fff';c.fillText('مزے دار گل',1018-c.measureText('مزے دار گل').width/2,82);c.direction='ltr';
 if(l.title){rr(70,1180,940,330,34,'rgba(25,18,20,.86)');c.textAlign='center';c.direction='rtl';c.font='700 76px Nas';c.fillStyle='#ffd23f';c.fillText(l.title.ur,540,1290);
   c.direction='ltr';c.font='700 50px Pop';c.fillStyle='#fff';c.fillText(l.title.ro,540,1430);return c.canvas.toDataURL()}
 if(!l.ur)return c.canvas.toDataURL();
 c.direction='rtl';c.font='700 62px Nas';let u=wrap(l.ur,900);c.direction='ltr';c.font='500 36px Pop';let e=wrap(l.ro,900);
 let h=70+u.length*112+e.length*50,y0=1760-h;rr(50,y0,980,h,30,'rgba(25,18,20,.84)');
 let w=NM[l.who];c.font='700 32px Pop';let q=c.measureText(w[0]).width+50;rr(80,y0-30,q,58,18,w[1]);c.fillStyle='#22151c';c.textAlign='center';c.fillText(w[0],80+q/2,y0);
 c.textAlign='center';c.direction='rtl';c.font='700 62px Nas';c.fillStyle='#fff';u.forEach((s,i)=>c.fillText(s,540,y0+80+i*112));
 c.direction='ltr';c.font='500 36px Pop';c.fillStyle='#ffe9a8';e.forEach((s,i)=>c.fillText(s,540,y0+40+u.length*112+i*50));return c.canvas.toDataURL()}
</script>"""

def music():
    C = cues(); json.dump(C, open('cues.json', 'w')); json.dump({s['id']: s['mood'] for s in S}, open('plan.json', 'w'))
    run([sys.executable, LION + '/desi.py', 'cues.json', 'plan.json', 'desi.mid'])
    run(['fluidsynth', '-ni', '-q', '-g', '0.7', '-r', str(SR), '-F', 'desi.wav', '/usr/share/sounds/sf2/FluidR3_GM.sf2', 'desi.mid'])
    END = C[-1]['t'] + C[-1]['n'] / 24; N = int(END * SR) + SR
    m, r = sf.read('desi.wav'); m = m.mean(1) if m.ndim > 1 else m; m = np.interp(np.arange(N) * r / SR, np.arange(len(m)), m) if r != SR else np.pad(m, (0, max(0, N - len(m))))[:N]
    v = np.zeros(N); duck = np.ones(N)
    for c in C:
        f = f"vo/{c['cue']}.wav"
        if not os.path.exists(f): continue
        y, r = sf.read(f); y = y.mean(1) if y.ndim > 1 else y
        if r != SR: y = np.interp(np.arange(int(len(y) * SR / r)) * r / SR, np.arange(len(y)), y)
        a = int((c['t'] + .12) * SR); v[a:a + len(y)] += y[:N - a]; duck[a:a + len(y)] = .45
    duck = np.convolve(duck, np.ones(4410) / 4410, 'same')
    lf = f'{LION}/sfx/laugh_n0.wav'
    if os.path.exists(lf):
        y, r = sf.read(lf); y = y.mean(1) if y.ndim > 1 else y
        if r != SR: y = np.interp(np.arange(int(len(y) * SR / r)) * r / SR, np.arange(len(y)), y)
        c = C[-1]; a = int((c['t'] + .12 + json.load(open('voices.json'))[c['cue']]['dur'] + .2) * SR); v[a:a + len(y)] += .7 * y[:N - a]
    mix = v + .32 * m * duck; mix = mix[:int(END * SR)]
    fo = np.ones(len(mix)); k = int(.8 * SR); fo[-k:] = np.linspace(1, 0, k); mix *= fo
    sf.write('mix_raw.wav', (mix / max(1e-6, np.abs(mix).max()) * .9).astype(np.float32), SR)
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'mix_raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), 'mix.wav'])
    print('MUSIC OK', round(END, 1), 's')

def final():
    C = {c['cue']: c for c in cues()}; L = []
    for s in S:
        src = f"tk/{s['id']}.mp4" if s['who'] in ('m', 'g') else f"st/{s['id']}.mp4"; n = C[s['id']]['n']; out = f"sh_{s['id']}.mp4"
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-i', f"ov/{s['id']}.png", '-filter_complex',
             f"[0:v]scale=1080:1920,setsar=1,fps=24,tpad=stop_mode=clone:stop=200[v];[v][1:v]overlay=0:0,format=yuv420p", '-frames:v', str(n),
             '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-an', out]); L.append(out)
    open('list.txt', 'w').write(''.join(f"file '{x}'\n" for x in L))
    run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-i', 'mix.wav', '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast',
         '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', 'mianbiwi02.mp4'])
    print('FINAL OK')

dict(pick=pick, talk=talk, shots=shots, music=music, final=final)[STAGE]()
