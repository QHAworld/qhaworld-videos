"""Follow ending (owner request 2026-12-27): the last 4-6 seconds of EVERY film ask the viewer to comment and follow.
make.py render adds it by itself. Test alone: python3 shorts/end.py <series> <last_shot.mp4> <out.mp4>
Words: ends.json. Sound: ends/<series>.wav (voice + sounds, ready made, no instruments in islamic). An episode may set its own question: "ask": {"ur": "...", "sub": "..."}."""
import json, os, subprocess, sys, base64
H = os.path.dirname(os.path.abspath(__file__)); LION = os.path.join(os.path.dirname(H), 'lion'); FPS = 24
def wav(series): return f'{H}/ends/{series}.wav'
def frames(series):
    import soundfile as sf; i = sf.info(wav(series)); return int(i.frames / i.samplerate * FPS)
def seconds(series): return frames(series) / FPS
HTML = r"""<meta charset=utf8><canvas id=c width=1080 height=1920></canvas><script>
const c=document.getElementById('c').getContext('2d'),T=Math.PI*2,cl=x=>Math.min(1,Math.max(0,x)),pr=(t,a,b)=>cl((t-a)/(b-a)),eo=x=>1-(1-x)**3,back=x=>1+2.7*(x-1)**3+1.7*(x-1)**2;
async function boot(){await Promise.all([['Nas','fonts/noto-nastaliq-urdu-arabic-700-normal.woff2','700'],['Pop','fonts/Poppins-Bold.ttf','700'],['Pop','fonts/Poppins-Medium.ttf','500']].map(async f=>{let x=new FontFace(f[0],`url(${f[1]})`,{weight:f[2]});await x.load();document.fonts.add(x)}))}
function wrap(t,m){let o=[],l='';for(const w of t.split(' ')){let n=l?l+' '+w:w;if(c.measureText(n).width>m&&l){o.push(l);l=w}else l=n}o.push(l);return o}
function rr(x,y,w,h,r,f,s,lw){c.beginPath();c.roundRect(x,y,w,h,r);c.fillStyle=f;c.fill();if(s){c.strokeStyle=s;c.lineWidth=lw||8;c.stroke()}}
function txt(s,x,y,f,col,rtl){c.font=f;c.fillStyle=col;c.textAlign='center';c.textBaseline='middle';c.direction=rtl?'rtl':'ltr';c.fillText(s,x,y);c.direction='ltr'}
function at(x,y,s,r,f){c.save();c.translate(x,y);c.rotate(r);c.scale(s,s);f();c.restore()}
function hand(){c.lineJoin='round';c.lineCap='round';c.beginPath();c.roundRect(-20,0,40,120,20);c.roundRect(18,62,36,70,18);c.roundRect(50,70,34,64,17);c.roundRect(82,80,30,56,15);c.roundRect(-20,92,132,92,40);c.strokeStyle='#22151c';c.lineWidth=16;c.stroke();c.fillStyle='#ffe0c2';c.fill();c.beginPath();c.roundRect(-52,84,52,66,24);c.fillStyle='#ffe0c2';c.fill()}
function heart(x,y,s,a,col){c.globalAlpha=a;at(x,y,s,0,()=>{c.beginPath();c.moveTo(0,34);c.bezierCurveTo(-72,-20,-36,-66,0,-28);c.bezierCurveTo(36,-66,72,-20,0,34);c.fillStyle=col;c.fill()});c.globalAlpha=1}
function draw(l,t,D){c.clearRect(0,0,1080,1920);
 let g=c.createLinearGradient(0,1000,0,1920);g.addColorStop(0,'rgba(10,6,12,0)');g.addColorStop(1,'rgba(10,6,12,'+.75*pr(t,0,.3)+')');c.fillStyle=g;c.fillRect(0,1000,1080,920);
 c.textBaseline='middle';rr(30,120,1020,96,22,l.bg);c.textAlign='left';c.font='700 34px Pop';c.fillStyle=l.col;c.fillText(l.head,62,170);c.font='700 40px Nas';txt(l.headur,1018-c.measureText(l.headur).width/2,162,'700 40px Nas','#fff',1);
 // comment question, speech bubble on top
 const p=back(pr(t,.35,.75));if(p>0)at(540,372,p,Math.sin(t*3)*.008,()=>{c.font='700 54px Nas';const u=wrap(l.ask.ur,860),h=70+u.length*104+56;c.beginPath();c.moveTo(-40,h/2-8);c.lineTo(-86,h/2+54);c.lineTo(40,h/2-8);c.fillStyle='#fff';c.fill();rr(-480,-h/2,960,h,46,'#fff');u.forEach((s,i)=>txt(s,0,-h/2+72+i*104,'700 54px Nas','#22151c',1));txt(l.ask.sub,0,h/2-46,'700 36px Pop',l.dark)});
 // follow card
 const y=1190+(1-eo(pr(t,0,.35)))*800,tap=l.tap,done=t>=tap;
 c.font='700 52px Nas';const u=wrap(l.ur,930);c.font='500 36px Pop';const e=wrap(l.sub,900),h=70+u.length*108+e.length*48+190;
 rr(40,y,1000,h,40,l.bg.replace(/[\d.]+\)$/,'.93)'),l.col,7);
 u.forEach((s,i)=>txt(s,540,y+80+i*108,'700 52px Nas','#fff',1));e.forEach((s,i)=>txt(s,540,y+58+u.length*108+i*48,'500 36px Pop','#ffe9a8'));
 const by=y+h-98,q=back(pr(t,.6,.95)),pulse=done?1+.16*Math.exp(-(t-tap)*7)*Math.cos((t-tap)*22):1+.045*Math.max(0,Math.sin(t*9)),press=pr(t,tap-.14,tap)*(1-pr(t,tap,tap+.12));
 if(q>0)at(540,by,q*pulse*(1-.08*press),0,()=>{rr(-330,-66,660,132,66,done?'#1fae62':'#fe2c55','#fff',7);
   if(done){c.beginPath();c.moveTo(-278,4);c.lineTo(-250,32);c.lineTo(-202,-26);c.lineWidth=15;c.lineCap='round';c.lineJoin='round';c.strokeStyle='#fff';c.stroke()}else{c.fillStyle='#fff';c.fillRect(-276,-7,66,14);c.fillRect(-250,-33,14,66)}
   txt(done?'Shukriya!':'Follow',done?-22:-60,4,'700 54px Pop','#fff');txt(done?'شکریہ':'فالو کریں',190,-8,'700 44px Nas','#fff',1)});
 if(done&&l.party)for(let i=0;i<16;i++){const k=(t-tap)*.75-(i%4)*.06;if(k>0&&k<1){const a=-Math.PI/2+(i/15-.5)*2.5;heart(540+Math.cos(a)*(150+520*eo(k)),by-40+Math.sin(a)*(60+620*eo(k)),.35+(i%3)*.17,1-k,['#fe2c55','#ffd23f','#ff7eb3','#7ed0ff'][i%4])}}
 const hp=eo(pr(t,tap-.75,tap-.12)),out=pr(t,tap+.35,tap+.7);if(t>tap-.75&&out<1){c.globalAlpha=1-out;at(690+(1-hp)*330,by+6+(1-hp)*360+out*120,1.05-.1*press,-.25,hand);c.globalAlpha=1}
 return c.canvas.toDataURL()}
</script>"""
def make(series, last, out, X, ask=None):
    """last = the last shot WITHOUT subtitles; its people keep moving (forwards, then backwards) behind the card."""
    import http.server, threading, functools
    from playwright.sync_api import sync_playwright
    E = json.load(open(H + '/ends.json'))[series]; S = json.load(open(H + '/series.json'))[series]; n = frames(series); D = n / FPS
    l = dict(ur=E['ur'], sub=E['sub'], ask=ask or E['ask'], head=S['head'], headur=S['head_ur'], col=S['color'], bg=S['bg'], dark='#1d7a4c' if series == 'islamic' else '#c2203f', party=series != 'islamic', tap=round(D * .58, 2))
    page = f'_end_{os.getpid()}.html'; open(f'{LION}/{page}', 'w').write(HTML)
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=LION)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    N = int(subprocess.check_output(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v', '-show_entries', 'stream=nb_read_packets', '-of', 'csv=p=0', last]).decode().strip().strip(','))
    k = min(N, 30)                                               # the last 1.25 s, there and back
    fc = f'[0:v]trim=start_frame={N - k},setpts=PTS-STARTPTS,fps={FPS},split[a][b];[b]reverse[r];[r][a]concat=n=2:v=1,loop=-1:{2 * k},trim=end_frame={n},setpts=PTS-STARTPTS[v];[v][1:v]overlay=0:0:shortest=1,format=yuv420p'
    try:
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-i', last, '-f', 'image2pipe', '-c:v', 'png', '-framerate', str(FPS), '-i', '-', '-filter_complex', fc, '-frames:v', str(n), '-r', str(FPS), *X, '-an', out], stdin=subprocess.PIPE)
        with sync_playwright() as p:
            b = p.chromium.launch(); g = b.new_page(); g.goto(f'http://127.0.0.1:{srv.server_port}/{page}'); g.evaluate('boot()')
            for i in range(n):
                try: ff.stdin.write(base64.b64decode(g.evaluate('([l,t,D])=>draw(l,t,D)', [l, i / FPS, D]).split(',')[1]))
                except BrokenPipeError: break
            b.close()
        try: ff.stdin.close()
        except BrokenPipeError: pass
        assert ff.wait() == 0, 'ffmpeg failed on the ending'
    finally: srv.shutdown(); os.remove(f'{LION}/{page}')
if __name__ == '__main__':
    s, last, out = sys.argv[1:4]; make(s, last, '_end_v.mp4', ['-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast'])
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', '_end_v.mp4', '-i', wav(s), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True); os.remove('_end_v.mp4'); print('ENDING', out, seconds(s), 's')
