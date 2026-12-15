"""Talking portrait: one sharp still -> natural head movement, blinks, gaze, breathing and a mouth that follows the voice.
python3 talk2.py job.json   job: list of {img, who, wav|null, n, off, seed, cam:[cx,cy,z0,z1], mood, out, still?}"""
import sys,json,os,subprocess,numpy as np,cv2
MD=os.environ.get('LION_MODELS','/home/claude/models')
K=2 # working scale over the 768x1344 still
LM=dict(b=dict(eyes=[(327,328,23,14),(460,328,22,14)],m=(397,483,56),c=.43,pw=.62,hw=.99,jw=1.12,chin=560,fade=640,head=(396,400,230,330),nose=(396,425),neck=(396,640),h=.62,ears=[]),
        _unused_p=dict(eyes=[],m=(386,420,30),c=0,pw=2,hw=.84,jw=1.2,chin=450,fade=480,head=(386,300,170,240),nose=(386,372),neck=(386,560),h=.5,ears=[(238,125),(531,125)]),
        d=dict(eyes=[(320,487,19,15),(485,468,19,15)],m=(463,818,80),c=-.16,pw=2,hw=.80,jw=1.2,chin=858,fade=905,head=(450,590,250,370),nose=(455,650),neck=(440,960),h=.42,ears=[]),
        f=dict(eyes=[(301,342,21,18),(442,342,21,18)],m=(374,475,44),c=.10,pw=2,hw=.84,jw=1.25,chin=508,fade=590,head=(372,400,190,290),nose=(374,430),neck=(372,620),h=.62,ears=[(215,180),(520,180)]))
def up(p):
    q=p.replace('.png','_x2.png')
    if os.path.exists(q):return cv2.imread(q)
    import torch,torch.nn as nn,torch.nn.functional as F
    class N(nn.Module):
        def __init__(s):
            super().__init__();b=[nn.Conv2d(3,64,3,1,1),nn.PReLU(64)]
            for _ in range(32):b+=[nn.Conv2d(64,64,3,1,1),nn.PReLU(64)]
            s.body=nn.ModuleList(b+[nn.Conv2d(64,48,3,1,1)])
        def forward(s,x):
            o=x
            for l in s.body:o=l(o)
            return F.pixel_shuffle(o,4)+F.interpolate(x,scale_factor=4,mode='nearest')
    m=N();m.load_state_dict(torch.load(MD+'/esr.pth',map_location='cpu',weights_only=True)['params']);m.eval()
    a=cv2.imread(p);x=torch.from_numpy(a[...,::-1].copy()).permute(2,0,1)[None].float()/255
    H,W=a.shape[:2];o=np.zeros((H*K,W*K,3),np.float32);T=256;P=16
    with torch.no_grad():
        for y in range(0,H,T):
            for z in range(0,W,T):
                y0,y1,z0,z1=max(0,y-P),min(H,y+T+P),max(0,z-P),min(W,z+T+P);r=F.interpolate(m(x[:,:,y0:y1,z0:z1]),scale_factor=.5,mode='area')[0].permute(1,2,0).numpy()
                e,f=min(H,y+T),min(W,z+T);o[y*K:e*K,z*K:f*K]=r[(y-y0)*K:(e-y0)*K,(z-z0)*K:(f-z0)*K]
    b=cv2.resize(a,(W*K,H*K),interpolation=cv2.INTER_CUBIC).astype(np.float32)
    o=np.clip(.65*o[...,::-1]*255+.35*b,0,255)/255;o=o**.84;g=o.mean(2,keepdims=True);o=np.clip(g+(o-g)*1.12,0,1)
    o=(o*255).astype(np.uint8);cv2.imwrite(q,o);return o
def speech(j):
    n=j['n'];z=np.zeros(n)
    if not j.get('wav'):return z,z
    import soundfile as sf
    from scipy.signal import butter,sosfilt
    y,r=sf.read(j['wav']);B=lambda a,b:sosfilt(butter(2,[a,b],'bp',fs=r,output='sos'),y)
    def env(q):
        w=int(r*.034);o=np.zeros(n)
        for k in range(n):
            c=int((k/24+.02-j['off'])*r);a,b=max(0,c-w//2),min(len(q),c+w//2)
            if b>a:o[k]=np.sqrt((q[a:b]**2).mean())
        return o
    e=env(B(220,3200));lo,hi=env(B(250,800)),env(B(1600,3400));p=np.percentile(e[e>.004],88);a=np.clip((e/p-.14)/.86,0,1.1)**.8
    a=.2*np.roll(a,1)+.65*a+.15*np.roll(a,-1);w=hi/(lo+hi+1e-4);w=(w-np.median(w[e>.01]))*2.2;w=np.convolve(np.clip(w,-1,1),[.25,.5,.25],'same');return a,w
def smooth(rg,n,per):
    k=int(n/per)+5;p=rg.standard_normal(k);x=np.arange(n)/per+1;i=x.astype(int);t=x-i;t=t*t*t*(t*(6*t-15)+10);return p[i]*(1-t)+p[i+1]*t
def ss(x):x=np.clip(x,0,1);return x*x*(3-2*x)
def face(S,L,a,wd,bl,gz):
    f=S.copy()
    for ex,ey,rw,rh in L['eyes']:
        ex,ey,rw,rh=[v*K for v in(ex,ey,rw,rh)];x0,x1,y0,y1=int(ex-rw*1.6),int(ex+rw*1.6),int(ey-rh*3.4),int(ey+rh*1.7)
        Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);u=(X-ex)/rw;v=(Y-ey)/rh
        g=gz*rw*.22*np.exp(-(u/.62)**4-(v/.8)**4);R=cv2.remap(S,X-g.astype(np.float32),Y,cv2.INTER_LINEAR)
        if bl>.02:
            rim=-np.clip(1-u*u,0,1);bot=-rim*.8;lid=rim+(bot-rim)*bl;tp=-2.6 # skin between tp and rim stretches down to lid
            src=np.where(v<lid,tp+(v-tp)*(rim-.12-tp)/(lid-tp),v);R2=cv2.remap(S,X,(src*rh+ey).astype(np.float32),cv2.INTER_LINEAR).astype(np.float32)
            edge=np.exp(-((v-lid)/.10)**2)*ss((1-np.abs(u))/.3)*bl;R2*=1-.5*edge[...,None];m=ss((1.06-np.abs(u))/.12)*ss((v+2.6)/.5);R=(R*(1-m[...,None])+R2*m[...,None]).astype(np.uint8)
        f[y0:y1,x0:x1]=R
    if a>.03:
        mx,my,w=[v*K for v in L['m']];x0,x1,y0,y1=int(mx-2.6*w),int(mx+2.6*w),int(my-1.2*w),int(L['fade']*K+10)
        Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);u=(X-mx)/w;lip=L['c']*(np.minimum(u*u,1.1)+.004)**(L['pw']/2);v=(Y-my)/w-lip
        hw=L['hw']+.10*wd*(L['pw']>1);h=L['h']*a*(1-.22*wd);e=np.clip(1-(u/hw)**2,0,1);gap=h*e**.7;J=h*np.exp(-(np.abs(u)/L['jw'])**3.5)
        ch=(L['chin']*K-my)/w;fa=(L['fade']*K-my)/w;vb=np.clip(v-gap,0,None);d=gap+(J-gap)*ss(vb/.55);d=d*(1-ss((v-ch*.9)/(fa-ch*.9)))
        d=np.where(v>0,np.minimum(d,v),0);ul=-.07*h*np.exp(-(u/.7)**2)*np.exp(-np.clip(-v,0,9)/.35)*(v<=0)
        o=cv2.remap(f,X,(Y-(d+ul)*w).astype(np.float32),cv2.INTER_CUBIC).astype(np.float32)
        t=np.clip(v/np.maximum(gap,1e-3),0,1);lum=np.clip(S[int(my+.2*w):int(my+w),int(mx-.6*w):int(mx+.6*w)].mean()/170,.5,1.05)
        C=np.array([16,14,34],np.float32)*(1+.5*t[...,None]);tm=ss((t-.5+.35*(u/hw)**2*0)/.28)*ss((1-(np.abs(u)/(hw*.72))**2)/.5);C=C+(np.array([92,88,172],np.float32)*lum*(1-.35*np.exp(-(u/.05)**2))[...,None]-C)*tm[...,None]*.9
        tl=np.exp(-((v-gap+.045)/.04)**4)*ss((hw*.5-np.abs(u))/.06)*min(1,a*1.6)*(.75+.25*np.abs(np.cos(u*np.pi/.13)));C=C+(np.array([172,200,212],np.float32)*lum-C)*tl[...,None]*.75
        m=((v>0)&(v<gap)).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),max(.8,w*.016))[...,None];o=o*(1-m)+C*m
        sh=np.exp(-((v-gap)/.05)**2)*e*min(1,a*2);o*=1-.35*sh[...,None];f[y0:y1,x0:x1]=np.clip(o,0,255).astype(np.uint8)
    return f
def acting(j,n):
    """Comic acting on top of the talking head. j['act'] = [{g, t, d, amt}] with t/d in seconds:
    tilt (amt +-1), nod, no (head shake), brow (both eyebrows up), brow1 (one skeptical eyebrow), squint (suspicious/smug eyes),
    side (side-eye glance, amt +-1), shrug, laugh (shoulders and head bounce, eyes squeezed), lean (head pushes toward camera),
    smug (chin up + half-closed eyes), sink (shoulders drop, head sinks: defeated)"""
    ts=np.arange(n)/24;Z=lambda:np.zeros(n);G=dict(yaw=Z(),pit=Z(),rol=Z(),sq=Z(),gz=Z(),brow=Z(),brow1=Z(),shrug=Z(),bounce=Z(),lean=Z(),any=bool(j.get('act')))
    for e in j.get('act',[]):
        t0=float(e['t']);d=float(e.get('d',1.0));A=float(e.get('amt',1.0));g=e['g']
        env=ss((ts-t0)/.18)*ss((t0+d-ts)/.25);ph=np.clip(ts-t0,0,None)
        if g=='tilt':G['rol']+=.085*A*env
        elif g=='nod':G['pit']+=1.5*A*np.sin(2*np.pi*2.6*ph)*env
        elif g=='no':G['yaw']+=1.7*A*np.sin(2*np.pi*3.0*ph)*env
        elif g=='brow':G['brow']+=14*A*env
        elif g=='brow1':G['brow1']+=19*A*env;G['sq']=np.maximum(G['sq'],.0)
        elif g=='squint':G['sq']=np.maximum(G['sq'],.42*A*env)
        elif g=='side':G['gz']+=np.where(env>.3,np.sign(A),0)*1.0;G['sq']=np.maximum(G['sq'],.3*env)
        elif g=='shrug':G['shrug']+=28*A*np.sin(np.pi*np.clip(ph/max(d,.1),0,1))**.6*env;G['brow']+=7*A*env;G['rol']+=.03*A*env
        elif g=='laugh':G['bounce']+=7*A*np.abs(np.sin(2*np.pi*3.2*ph))*env;G['sq']=np.maximum(G['sq'],.55*env);G['pit']+=-.6*A*env;G['rol']+=.03*A*np.sin(2*np.pi*1.6*ph)*env
        elif g=='lean':G['lean']+=.075*A*env
        elif g=='smug':G['pit']+=-1.3*A*env;G['sq']=np.maximum(G['sq'],.38*env);G['rol']+=.035*A*env
        elif g=='sink':G['shrug']+=-12*A*env;G['pit']+=1.2*A*env;G['brow']+=-4*A*env
    return G
def run(j,only=None):
    S=up(j['img']);L=LM[j['who']];n=j['n'];rg=np.random.default_rng(j['seed']);a,wd=speech(j);f24=np.arange(n)
    slow=np.zeros(n);q=0
    for i in range(n):q+=(a[i]-q)*(.22 if a[i]>q else .10);slow[i]=q
    A=1 if j.get('wav') else .7
    yaw=smooth(rg,n,22)*.55*A+smooth(rg,n,9)*.12*A;pit=smooth(rg,n,26)*.35*A+1.15*(slow-slow.mean());rol=smooth(rg,n,30)*.011*A+.006*(slow-slow.mean())
    bl=np.zeros(n);t=int(rg.integers(8,20))
    while t<n-5:
        for k,v in enumerate([.45,1,1,.6,.25]):bl[t+k]=v
        t+=int(rg.integers(38,70))
    if j['who']=='b' and not j.get('wav'):bl=np.interp(f24,[0,10,14,19,24,n],[0,0,1,1,.28,.28]) # slow unimpressed blink
    gz=np.zeros(n)
    if j.get('dart'):gz=np.interp(f24,np.array([0,.18,.21,.42,.45,.7,.73,1])*n,[0,0,1,1,-1,-1,0,0])
    G=acting(j,n)
    yaw=yaw+G['yaw'];pit=pit+G['pit'];rol=rol+G['rol'];bl=np.maximum(bl,G['sq']);gz=np.where(np.abs(G['gz'])>0,G['gz'],gz)
    H,W=S.shape[:2];OW,OH=1080,1920;hx,hy,hrx,hry=L['head'];nx,ny=L['nose'];kx,ky=L['neck']
    sc=1;gy,gx=np.mgrid[0:OH:4,0:OW:4].astype(np.float32)
    tmp=j['out']+'.tmp.mp4';p=None if only else subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {OW}x{OH} -r 24 -i - -vf noise=alls=4:allf=t,format=yuv420p -c:v libx264 -crf 17 -preset veryfast'.split()+[tmp],stdin=subprocess.PIPE)
    out=[];cx,cy,z0,z1=j['cam'];tw=rg.integers(10,max(12,n-12),2);sh=j.get('shock')
    for i in (only or range(n)):
        F=face(S,L,float(a[i]),float(wd[i]),float(bl[i]),float(gz[i]))
        t=i/max(1,n-1);z=z0+(z1-z0)*ss(t)
        if j.get('zk'):
            K_=j['zk'];ts=i/24
            for q in range(len(K_)-1):
                if K_[q][0]<=ts<=K_[q+1][0] or (q==len(K_)-2 and ts>K_[q+1][0]) or (q==0 and ts<K_[0][0]):
                    u_=ss((ts-K_[q][0])/max(1e-3,K_[q+1][0]-K_[q][0]));z=K_[q][1]+(K_[q+1][1]-K_[q][1])*u_;cx=K_[q][2]+(K_[q+1][2]-K_[q][2])*u_;cy=K_[q][3]+(K_[q+1][3]-K_[q][3])*u_;break
        vw=768*z;vh=vw*OH/OW;dx,dy=smooth_c[0][i]*1.2,smooth_c[1][i]*1.2
        x=min(max(cx-vw/2,3),765-vw)+gx/OW*vw+dx;y=max(cy-.47*vh,4)+gy/OH*vh+dy;x0=x.copy();y0=y.copy()
        r=((x-hx)/hrx)**2;yy=(y-hy)/hry;hm=1-ss((np.sqrt(r+np.where(yy>0,yy*1.0,yy*.95)**2)-.72)/.62)
        D=.35+.9*np.exp(-((x-nx)/95)**2-((y-ny)/110)**2);P=5.5
        ro=rol[i];ux=(yaw[i]*P*D*1.25-ro*(y-ky))*hm;uy=(pit[i]*P*D*1.15+ro*(x-kx))*hm
        if sh:uy+=hm*9*ss((i-8)/22)
        br=np.sin(2*np.pi*i/24/3.4);tor=ss((y-ky+60)/160);uy+=-1.7*br*tor;ux+=(x-hx)/300*1.3*br*tor
        mane=hm*ss((np.sqrt(((x-nx)/125)**2+((y-ny+40)/190)**2)-1)/.5)*(1 if j['who']=='b' else .3);ux+=mane*2.0*np.sin(2*np.pi*i/24*.55+y/70)+mane*.9*np.sin(2*np.pi*i/24*1.1+x/45)
        brow=3.2*(slow[i]-.3)*(a.max()>0)
        for ex,ey,rw,rh in L['eyes']:uy-=brow*np.exp(-((x-ex)/(rw*1.7))**2-((y-ey+rh*2.3)/(rh*1.2))**2)
        for k,(ax,ay) in enumerate(L['ears']):
            g=np.exp(-((x-ax)/60)**2-((y-ay)/80)**2);q=np.exp(-((i-tw[k])/2.2)**2);ux+=g*(1 if k else -1)*(-7*q);uy+=g*5*q
            if sh or j.get('dart'):s2=ss((i-6)/20);ux+=g*(1 if k else -1)*12*s2;uy+=g*16*s2
        if G['any']:
            for k,(ex,ey,rw,rh) in enumerate(L['eyes']):
                b2=G['brow'][i]+(G['brow1'][i] if k==0 else 0)
                if b2:uy-=b2*np.exp(-((x-ex)/(rw*1.8))**2-((y-ey+rh*2.3)/(rh*1.4))**2)
            body=(1-hm)*ss((y-ky+90)/140)
            uy+=-G['shrug'][i]*(body+.35*hm)+G['bounce'][i]*(body*1.0+hm*.6)
            if G['lean'][i]:ux+=hm*(x-nx)*G['lean'][i];uy+=hm*(y-ny)*G['lean'][i]
        mx=cv2.resize((x0-ux)*K+K/2-.5,(OW,OH),interpolation=cv2.INTER_LINEAR);my=cv2.resize((y0-uy)*K+K/2-.5,(OW,OH),interpolation=cv2.INTER_LINEAR)
        fr=cv2.remap(F,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        if only:out.append(fr)
        else:p.stdin.write(fr.tobytes())
    if only:return out
    p.stdin.close();assert p.wait()==0;os.replace(tmp,j['out']);print(j['out'],n,flush=True)
_r=np.random.default_rng(3);smooth_c=[smooth(_r,400,34),smooth(_r,400,41)]
if __name__=='__main__':
    J=json.load(open(sys.argv[1]))
    if len(sys.argv)>2:
        R=[]
        for j in J:
            a=speech(j)[0];b=int(np.argmax(a)) if a.max()>0 else 12;fs=sorted({0,max(1,b-3),b,min(j['n']-1,b+3),j['n']//2,j['n']-1})
            o=run(j,fs);R.append(np.concatenate([cv2.resize(f,(324,576),interpolation=cv2.INTER_AREA) for f in (o+o)[:6]],1))
        cv2.imwrite(sys.argv[2],np.concatenate(R))
    else:
        for j in J:run(j)
