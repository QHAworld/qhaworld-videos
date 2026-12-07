import cv2,numpy as np
def frames(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=c.read()
        if not k:return o
        o.append(f)
def track(v,kf):
    g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in v];ks=sorted(kf);P={}
    def step(a,b,p):
        x,y,w=p;m=np.zeros_like(g[a]);cv2.ellipse(m,(int(x),int(y-w*.5)),(int(w*1.6),int(w*1.5)),0,0,360,255,-1)
        q=cv2.goodFeaturesToTrack(g[a],80,.01,3,mask=m)
        if q is None:return p
        r,s,_=cv2.calcOpticalFlowPyrLK(g[a],g[b],q,None,winSize=(25,25),maxLevel=3);s=s.ravel()>0
        if s.sum()<6:return p
        M,_=cv2.estimateAffinePartial2D(q[s],r[s],ransacReprojThreshold=2)
        if M is None:return p
        return (*(M@np.array([x,y,1.])),w*np.clip(np.hypot(M[0,0],M[1,0]),.97,1.03))
    for a,b in zip(ks,ks[1:]):
        F={a:kf[a]};B={b:kf[b]}
        for i in range(a,b):F[i+1]=step(i,i+1,F[i])
        for i in range(b,a,-1):B[i-1]=step(i,i-1,B[i])
        pass
        for i in range(a,b+1):t=(i-a)/(b-a);P[i]=tuple((1-t)*np.array(F[i])+t*np.array(B[i]))
    n=sorted(P);A=np.array([P[i] for i in n])
    k=np.array([1,2,1])/4;S=A.copy();S[1:-1]=A[:-2]*k[0]+A[1:-1]*k[1]+A[2:]*k[2];return {i:S[j] for j,i in enumerate(n)}
def opened(f,p,a,s):
    if a<.04:return f
    x,y,w=p;H,W=f.shape[:2];x0,x1=int(max(0,x-3*w)),int(min(W,x+3*w));y0,y1=int(max(0,y-2*w)),int(min(H,y+(s['J']+1.5)*w))
    Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32);u=(X-x)/w;vv=(Y-y)/w-s['c']*np.clip(u*u,0,2)
    h=s['h']*a;hw=.82+.08*a;e=np.clip(1-(u/hw)**2,0,1);gap=h*e**.75;jaw=h*np.exp(-(u/1.25)**4)
    vb=np.clip(vv-gap,0,None);sm=np.clip(vb/.7,0,1);sm=sm*sm*(3-2*sm);d=gap+(jaw-gap)*sm;fa=np.clip((s['J']-vv)/(s['J']*.55),0,1);fa=fa*fa*(3-2*fa);d=d*fa
    d=np.where(vv>0,np.minimum(d,np.maximum(vv,0)),0)
    o=cv2.remap(f,X.astype(np.float32),(Y-d*w).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    t=np.clip(vv/np.maximum(gap,1e-3),0,1);top=np.array([10,8,22],np.float32);tg=np.array([66,62,140],np.float32)
    tm=np.clip((t-.45)/.5,0,1)*np.clip(1-(u/.62)**2,0,1)
    lum=f[int(y-w):int(y),int(x-w*.7):int(x+w*.7)].mean()/150;C=top+(tg*np.clip(lum,.5,1.1)-top)*tm[...,None]
    m=((vv>0)&(vv<gap)).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),max(.7,w*.022))[...,None]
    o=o*(1-m)+C*m;r=f.copy();r[y0:y1,x0:x1]=np.clip(o,0,255).astype(np.uint8);return r
