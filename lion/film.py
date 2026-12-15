#!/usr/bin/env python3
"""Lion Boss film maker.  python3 film.py episodes/epNN.json <stage>
stages: voices -> images -> (pick) -> clips -> grid -> (mouth) -> preview -> render -> finish      see RUNBOOK.md"""
import json,sys,os,subprocess,glob,math,difflib,re,time
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));MD=os.environ.get('LION_MODELS','/home/claude/models');VENV=os.environ.get('LION_VENV','/home/claude/lionvenv')
sys.path.insert(0,H);EP=os.path.abspath(sys.argv[1]);E=json.load(open(EP));STAGE=sys.argv[2];ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
W=os.path.join(os.environ.get('LION_WORK','/home/claude/lionwork'),E['slug']);os.makedirs(W,exist_ok=True);os.chdir(W)
for d in('raw','vo','im','cl','hd'):os.makedirs(d,exist_ok=True)
S=E['shots'];SR=44100
STYLE=", photorealistic cinematic film still, detailed fur, shallow depth of field"
LOOK=dict(b="photo of an anthropomorphic lion boss with huge golden mane, navy blue suit, red tie, ",f="photo of an anthropomorphic red fox, green suit, white shirt, red tie, ",d="photo of an anthropomorphic grey donkey with long ears, thin round glasses, white shirt, plain red sweater vest, ",n="")
MOVE=dict(b="A photorealistic lion boss with a golden mane in a navy suit and red tie. ",f="A photorealistic red fox in a green suit and red tie. ",d="A photorealistic grey donkey with round glasses and a red vest. ",n="")
PITCH=dict(b=.92,f=1.10,d=1.0,n=1.0)
TAKES=3
LANG=E.get('lang','hi')
def norm(s):
    if LANG=='en':return re.sub('[^a-z0-9]','',s.lower())
    s=re.sub('[^؀-ۿ0-9 ]','',s);s=re.sub('[،؟۔!.]','',s)
    for a,b in(('ئ','ی'),('ے','ی'),('ہ','ه'),('ھ','ه'),('ۃ','ه'),('ں','ن'),('آ','ا'),('ؤ','و'),('5','پانچ'),('4','چار')):s=s.replace(a,b)
    return s.replace(' ','')
def cast(s):return s.get('cast') or (s['who'] if s.get('who') in 'bfd' else 'n')
def voices():
    import soundfile as sf
    from scipy.signal import resample_poly,butter,sosfilt
    J=[dict(who=s['who'],text=s['hi'],ex=s.get('ex',.65),take=t,seed=1000*i+t+E.get('number',0)*77,out=f"{W}/raw/{s['id']}_{t}.wav",lang=LANG) for i,s in enumerate(S) if s.get('hi') for t in range(TAKES+s.get('more',0))]
    json.dump(J,open('say.json','w'));subprocess.run([VENV+'/bin/python',H+'/say.py',W+'/say.json'],check=True)
    import sherpa_onnx as so
    D=MD+'/asr/medium-';R=so.OfflineRecognizer.from_whisper(encoder=D+'encoder.int8.onnx',decoder=D+'decoder.int8.onnx',tokens=D+'tokens.txt',language='en' if LANG=='en' else 'ur',num_threads=2)
    res={}
    for s in S:
        if not s.get('hi'):continue
        C=[]
        for f in sorted(glob.glob(f"raw/{s['id']}_*.wav")):
            x,r=sf.read(f);h=240;e=np.array([np.sqrt((x[k:k+h]**2).mean()) for k in range(0,len(x)-h,h)]);i=np.where(e>.04*e.max())[0];x=x[max(0,i[0]-3)*h:(i[-1]+6)*h]
            e=np.array([np.sqrt((x[k:k+h]**2).mean()) for k in range(0,len(x)-h,h)]);q=e<.035*e.max();o=[];run=0
            for k in range(len(e)):
                run=run+1 if q[k] else 0
                if run<=28:o.append(x[k*h:(k+1)*h])
            x=np.concatenate(o);t=R.create_stream();t.accept_waveform(r,np.pad(x,(2000,r*4)).astype(np.float32));R.decode_stream(t);C.append([difflib.SequenceMatcher(None,norm(s['en' if LANG=='en' else 'ur']),norm(t.result.text)).ratio(),len(x)/r,f,t.result.text,x])
        md=np.median([c[1] for c in C])
        best=max(C,key=lambda c:c[0]-.25*max(0,c[1]/md-1.25))
        if 'take' in s:best=[c for c in C if c[2].endswith(f"_{s['take']}.wav")][0]
        w=s['who'];x=resample_poly(best[4],441,int(round(240*PITCH[w])));x=sosfilt(butter(2,65 if w=='b' else 95,'hp',fs=SR,output='sos'),x)
        if w=='b':x=x+.35*sosfilt(butter(1,[90,220],'bp',fs=SR,output='sos'),x)
        a=np.abs(x);x=x/np.sqrt(np.mean(x[a>.06*a.max()]**2));x=np.tanh(x*.38)/.38*.15;x[:300]*=np.linspace(0,1,300);x[-900:]*=np.linspace(1,0,900)
        sf.write(f"vo/{s['id']}.wav",x,SR);res[s['id']]=dict(dur=len(x)/SR,score=round(best[0],2),heard=best[3],take=best[2])
        print(s['id'],'score',round(best[0],2),'dur',round(len(x)/SR,2),'|',best[3],'|',' '.join(f'{c[0]:.2f}/{c[1]:.1f}s' for c in C),flush=True)
    json.dump(res,open('voices.json','w'),ensure_ascii=False)
def timeline():
    v=json.load(open('voices.json'));t=0;o=[]
    for s in S:
        off=s.get('off',.12);n=math.ceil((v[s['id']]['dur']+off+s.get('tail',.3))*24) if s.get('hi') else s.get('frames',36)
        n=max(n,s.get('min',30));o.append(dict(id=s['id'],n=n,t=t,off=off,who=s.get('who','n'),mood=s.get('mood','fun'),sfx=s.get('sfx',[]),wav=f"{W}/vo/{s['id']}.wav" if s.get('hi') else None));t+=n/24
    return dict(shots=o,end=t)
def sheet(fs,out,cols,w):
    subprocess.run(['montage','-label','%t']+fs+['-tile',f'{cols}x','-geometry',f'{w}x+4+4',out],check=True)
def images():
    J=[dict(p=LOOK[cast(s)]+s['img']+STYLE,seed=sd+s.get('seed',0)+E.get('number',0)*10,out=f"{W}/im/{s['id']}_{l}.png") for s in S if not s.get('lib') for l,sd in(('a',21),('b',22))]
    json.dump(J,open('im.json','w'));subprocess.run([sys.executable,H+'/img.py',W+'/im.json'],check=True);subprocess.run([sys.executable,H+'/img.py','--dec',W+'/im.json'],check=True)
    sheet(sorted(glob.glob('im/*.png')),'images.jpg',8,240);print('LOOK AT',W+'/images.jpg and set "pick" for each shot')
def clips():
    T={x['id']:x['n'] for x in timeline()['shots']};J=[]
    for s in S:
        if s.get('lib'):continue
        n=min(s.get('maxf',65),max(41,T[s['id']]));n=math.ceil((n-1)/8)*8+1
        J.append(dict(p=MOVE[cast(s)]+s['move']+" The camera is static. Realistic cinematic film, smooth natural motion.",img=f"{W}/im/{s['id']}_{s.get('pick','a')}.png",n=n,seed=5+s.get('vseed',0),out=f"{W}/cl/{s['id']}.mp4"))
    json.dump(J,open('cl.json','w'));print('clips',len(J),'frames',sum(j['n'] for j in J),flush=True);subprocess.run([sys.executable,H+'/vid.py',W+'/cl.json'],check=True)
def clip(s):return os.path.join(H,s['lib']) if s.get('lib') else f"cl/{s['id']}.mp4"
def grid():
    import cv2,jaw
    for s in S:
        if ONLY and s['id'] not in ONLY:continue
        v=jaw.frames(clip(s));L=len(v);r=[]
        for i in [0,L//5,2*L//5,3*L//5,4*L//5,L-1]:
            f=v[i][0:640].copy()
            for g in range(0,640,50):
                c=(255,255,0) if g%100==0 else (120,120,0)
                if g<512:cv2.line(f,(g,0),(g,639),c,1)
                cv2.line(f,(0,g),(511,g),c,1)
            for g in range(0,640,100):
                if g<512:cv2.putText(f,str(g),(g+2,12),0,.45,(0,0,255),1)
                cv2.putText(f,str(g),(2,g+14),0,.45,(0,0,255),1)
            cv2.putText(f,f"{s['id']} f{i}",(330,625),0,.8,(0,255,0),2);r.append(f)
        cv2.imwrite(f"grid_{s['id']}.jpg",np.concatenate([np.concatenate(r[:3],1),np.concatenate(r[3:],1)]))
    print('LOOK AT grid_*.jpg in',W)
def seq(L,n,s):
    a,b=s.get('use',[0,L-1]);r=list(range(a,b+1));p=r+r[-2:0:-1] if len(r)>2 else r;o=[]
    while len(o)<n:o+=p
    return o[:n]
def talk(s,x,n):
    """frames of a shot with the jaw moved by the voice (RGB uint8)"""
    import cv2,jaw,soundfile as sf
    a=jaw.frames(clip(s));sq=seq(len(a),n,s);v=[a[i] for i in sq]
    if s.get('mouth') and s.get('hi'):
        y,r=sf.read(x['wav']);h=r//24;e=np.zeros(n+8)
        for k in range(n+8):
            q=int((k/24-x['off'])*r)
            if 0<=q+h and q<len(y):z=y[max(0,q):q+h];e[k]=np.sqrt((z**2).mean()) if len(z) else 0
        e=np.clip((e/np.percentile(e[e>.01],85)-.18)/.85,0,1)**.85;e=.25*np.roll(e,1)+.6*e+.15*np.roll(e,-1)
        m=s['mouth'];kf={min(int(k),len(a)-1):tuple(p) for k,p in m['k'].items()};ks=sorted(kf);P=jaw.track(a,{k:p[:3] for k,p in kf.items()});lo,hi=min(P),max(P)
        d={'b':dict(c=.12,h=.5,J=2.5),'f':dict(c=-.05,h=.55,J=2.5),'d':dict(c=-.35,h=.5,J=2.6),'n':dict(c=0,h=.5,J=2.5)}[cast(s)];d={**d,**{k:q for k,q in m.items() if k!='k'}}
        for j,i in enumerate(sq):
            if i in P:
                fd=1.0
                if lo>0:fd=min(fd,(i-lo+1)/4)
                if hi<len(a)-1:fd=min(fd,(hi-i+1)/4)
                v[j]=jaw.opened(v[j],P[i],float(e[j])*fd,dict(d,c=float(np.interp(i,ks,[kf[q][3] if len(kf[q])>3 else d['c'] for q in ks]))))
    return [f[...,::-1].copy() for f in v]
def preview():
    import cv2
    X={x['id']:x for x in timeline()['shots']};R=[]
    for s in S:
        if not s.get('mouth') or (ONLY and s['id'] not in ONLY):continue
        x=X[s['id']];v=talk(s,x,x['n']);ks=list(s['mouth']['k'].values());cx,cy,hw=np.mean([k[0] for k in ks]),np.mean([k[1] for k in ks]),np.mean([k[2] for k in ks]);z=int(min(250,hw*4.2+40));x0=int(np.clip(cx-z,0,512-2*z));y0=int(np.clip(cy-z*1.1,0,896-2*z));b=len(v)//4
        R.append(np.concatenate([cv2.resize(v[min(len(v)-1,b+i*3)][y0:y0+2*z,x0:x0+2*z],(230,230)) for i in range(8)],1));cv2.putText(R[-1],s['id'],(5,25),0,.8,(0,255,0),2)
    cv2.imwrite('preview.jpg',cv2.cvtColor(np.concatenate(R),cv2.COLOR_RGB2BGR));print('LOOK AT',W+'/preview.jpg')
def render():
    import torch,torch.nn as nn,torch.nn.functional as F
    torch.set_num_threads(2)
    class N(nn.Module):
        def __init__(s):
            super().__init__();b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
            for _ in range(32):b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
            s.body=nn.ModuleList(b+[nn.Conv2d(64,48,3,1,1)])
        def forward(s,x):
            o=x
            for l in s.body:o=l(o)
            return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4,mode='nearest')
    m=N();m.load_state_dict(torch.load(MD+'/esr.pth',map_location='cpu',weights_only=True)['params']);m=m.eval().to(memory_format=torch.channels_last)
    X={x['id']:x for x in timeline()['shots']}
    for s in S:
        k=s['id']
        if os.path.exists(f'hd/{k}.mp4') or (ONLY and k not in ONLY):continue
        v=talk(s,X[k],X[k]['n']);f=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s 1098x1920 -r 24 -i - -vf crop=1080:1920,noise=alls=4:allf=t,format=yuv420p -c:v libx264 -crf 17 -preset veryfast hd/tmp.mp4'.split(),stdin=subprocess.PIPE)
        for q in v:
            x=torch.from_numpy(q).permute(2,0,1)[None].float()/255
            with torch.no_grad(),torch.autocast('cpu',torch.bfloat16):y=m(x.contiguous(memory_format=torch.channels_last))
            y=.8*F.interpolate(y.float(),size=(1920,1098),mode='area')+.2*F.interpolate(x,size=(1920,1098),mode='bicubic');f.stdin.write((y[0].clamp(0,1).permute(1,2,0)*255).round().byte().numpy().tobytes())
        f.stdin.close();assert f.wait()==0;os.rename('hd/tmp.mp4',f'hd/{k}.mp4');print(k,'rendered',flush=True)
def finish():
    import snd,base64,threading,http.server,functools
    T=timeline();snd.make(T,'mix.wav');L=[]
    for s,x in zip(S,T['shots']):
        if s.get('hi'):L.append(dict(s=x['t']+.04,e=x['t']+x['n']/24-.04,who=s['who'],ur='' if LANG=='en' else s['ur'],en=s['en']))
    from playwright.sync_api import sync_playwright
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a):pass
    srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=H));threading.Thread(target=srv.serve_forever,daemon=True).start()
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page();g.goto(f'http://127.0.0.1:{srv.server_port}/subs.html');g.evaluate('boot()')
        for i,l in enumerate(L):open(f'sub_{i:02d}.png','wb').write(base64.b64decode(g.evaluate("l=>{sub(l);return cv.toDataURL('image/png').slice(22)}",l)))
    open('l.txt','w').write(''.join(f"file hd/{s['id']}.mp4\n" for s in S));inp=[];fc="[0:v]null[v0];"
    for i,l in enumerate(L):inp+=['-i',f'sub_{i:02d}.png'];fc+=f"[v{i}][{i+2}:v]overlay=enable='between(t,{l['s']:.3f},{l['e']:.3f})'[v{i+1}];"
    o=f"{W}/{E['slug']}.mp4"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','l.txt','-i','mix.wav']+inp+['-filter_complex',fc.rstrip(';'),'-map',f'[v{len(L)}]','-map','1:a','-af','volume=3dB,alimiter=limit=0.84:level=false','-c:v','libx264','-crf','24','-preset','medium','-maxrate','9M','-bufsize','18M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',o],check=True)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',o,'-vf',f"fps=24/{T['end']:.2f},scale=230:-1,tile=8x3",'-frames:v','1','final.jpg'],check=True)
    print('FILM',o,round(T['end'],1),'s',round(os.path.getsize(o)/1e6,1),'MB. LOOK AT',W+'/final.jpg')
dict(voices=voices,images=images,clips=clips,grid=grid,preview=preview,render=render,finish=finish)[STAGE]();print('STAGE',STAGE,'OK',flush=True)
