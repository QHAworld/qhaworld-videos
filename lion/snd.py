"""Soundtrack for one episode: voices + music by mood + sound effects. Called by film.py with a timeline dict."""
import numpy as np,soundfile as sf,wave
def make(TL,out):
    END=TL['end']
    SR=44100;D=int(END)+2;N=SR*D;rg=np.random.default_rng(8)
    def bus():return np.zeros((N+SR*5,2))
    M,V,X=bus(),bus(),bus()
    tt=lambda d:np.arange(int(d*SR))/SR
    f=lambda m:440*2**((m-69)/12)
    def add(B,x,t,g=1,p=0):
        i=int(t*SR);x=x[:max(0,len(B)-i)];B[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2);B[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)
    def noise(d,lo,hi):
        n=int(d*SR);Z=np.fft.rfft(rg.standard_normal(n));q=np.fft.rfftfreq(n,1/SR);Z[(q<lo)|(q>hi)]=0;x=np.fft.irfft(Z,n);return x/np.abs(x).max()
    def piz(m,d=.45):
        t=tt(d);return sum(np.sin(2*np.pi*f(m)*k*t)*np.exp(-t*(7+k*3))/k**1.1 for k in range(1,8))*np.minimum(1,t/.003)
    def bell(m,d=1.4):
        t=tt(d);return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(2*np.pi*f(m)*4*t)*np.exp(-t*9))*np.exp(-t*4)*np.minimum(1,t/.003)
    def brass(m,d):
        t=tt(d);b=np.clip(t/.07,0,1);return sum(np.sin(2*np.pi*f(m)*k*t*(1+.002*np.sin(2*np.pi*5*t)))/k*b**(k*.6) for k in range(1,10))*b*np.clip((d-t)/.1,0,1)
    def kick(fr=60,d=.4):
        t=tt(d);return np.sin(2*np.pi*(fr*t+6*(1-np.exp(-t*35))))*np.exp(-t*9)
    def hat():return noise(.05,7000,14000)*np.exp(-tt(.05)*70)
    def groove(s,e,roots,bpm,mode=0,dr=1,g=1):
        b=60/bpm;i=0;t=s
        sc=[0,3,7,10] if mode==0 else [0,4,7,9]
        while t<e-.05:
            r=roots[(i//4)%len(roots)]
            if i%2==0:add(M,piz(r+(7 if i%4==2 else 0),.6),t,.2*g)
            add(M,piz(r+24+sc[[0,2,1,2][i%4]]),t+b/2,.09*g,.35)
            if i%4 in(1,3):add(M,piz(r+24+sc[[2,3][i%4//2]]),t,.08*g,-.35)
            if dr:
                add(M,hat(),t+b/2,.05*g,.2)
                if i%2==0:add(M,kick(),t,.16*g)
                else:add(M,noise(.1,900,5000)*np.exp(-tt(.1)*38),t,.06*g)
            t+=b;i+=1
    

    vx=np.zeros(N+SR*5)
    for s in TL['shots']:
        if s.get('wav'):x=sf.read(s['wav'])[0];k=int((s['t']+s['off'])*SR);vx[k:k+len(x)]+=x
    V[:len(vx)]+=vx[:,None]
    # merge neighbouring shots with the same mood
    G=[]
    for s in TL['shots']:
        e=s['t']+s['n']/24;m=s.get('mood','fun')
        if G and G[-1][2]==m and m not in('shock','win'):G[-1][1]=e
        else:G.append([s['t'],e,m])
    for a,b,m in G:
        if m=='fun':groove(a+.03,b-.05,[43,48],112,1)
        elif m=='angry':groove(a+.03,b-.05,[38,43],112)
        elif m=='sly':groove(a,b-.1,[38,41],96)
        elif m=='happy':groove(a,b-.1,[43,48,50,43],126,1,1,1.1)
        elif m=='calm':
            for i in range(int((b-a)/.4)):add(M,bell([74,71,67,62,69,66,62,59][i%8]),a+.05+i*.4,.1,.4*np.sin(i))
            d=b-a;t=tt(d)
            for n in(43,50,59):add(M,np.sin(2*np.pi*f(n)*t)*np.sin(np.pi*t/d),a,.05)
        elif m=='tense':
            d=b-a;t=tt(d);add(M,sum(np.sin(2*np.pi*f(n)*t)*(.6+.4*np.sin(2*np.pi*9*t)) for n in(62,63,50))*np.clip(t/2,0,1)*np.clip((d-t)/.2,0,1),a,.04);q=a
            while q<b-.1:add(X,noise(.02,2000,5000)*np.exp(-tt(.02)*200),q,.2,.3);q+=.5
        elif m=='shock':
            for n in(38,44,50,56,62):add(M,brass(n,1.4)*np.exp(-tt(1.4)*1.2),a,.075)
            add(X,kick(45,.9),a,.5);add(X,noise(.9,200,9000)*np.exp(-tt(.9)*6),a,.16)
            if b-a>1.8:groove(a+1.4,b-.1,[38,41],96,0,0,.8)
        elif m=='win':
            for q,n,d in[(0,67,.14),(.16,67,.14),(.32,67,.14),(.5,71,.4),(.95,74,.7)]:
                for h in(0,-5,-12):add(M,brass(n+h,d),a+q,.05)
            if b-a>2:groove(a+1.7,b-.1,[43,48,50,43],126,1)
        if a>0:add(X,noise(.4,400,5000)*np.sin(np.pi*tt(.4)/.4)**2,a-.2,.07)
    for s in TL['shots']:
        a=s['t'];e=a+s['n']/24
        for x in s.get('sfx',[]):
            if x=='thud':add(X,kick(55,.6),a+.12,.5);add(X,noise(.14,150,2500)*np.exp(-tt(.14)*35),a+.12,.25)
            if x=='clap':
                for _ in range(110):add(X,noise(.018,900,4200)*np.exp(-tt(.018)*150),a+rg.random()**.8*(e-a),.06,rg.uniform(-.8,.8))
            if x=='crowd':
                d=e-a+.2;t=tt(d);add(X,noise(d,300,2200)*(.7+.3*np.sin(2*np.pi*.7*t))*np.clip(t/.3,0,1)*np.clip((d-t)/.3,0,1),a,.07)
            if x=='phone':
                for k in(0,.22):t=tt(.16);add(X,(np.sin(2*np.pi*950*t)+np.sin(2*np.pi*1180*t))*np.clip(t/.01,0,1)*np.clip((.16-t)/.02,0,1),a+k,.04)
            if x=='type':
                q=a+.1
                while q<e:add(X,noise(.018,1800,6000)*np.exp(-tt(.018)*180),q,.08,.3);q+=rg.uniform(.07,.16)
            if x=='snore':t=tt(1.3);add(X,noise(1.3,90,700)*np.sin(np.pi*t/1.3)**2*(.5+.5*np.sign(np.sin(2*np.pi*27*t))),a+.3,.14)
            if x=='cups':
                q=a+.1
                while q<e:add(X,bell(rg.choice([98,101,103]),.2),q,.035,-.3);q+=rg.uniform(.2,.5)
    act=np.convolve(np.abs(vx[:N:441]),np.ones(45)/45,'same')>.004
    duck=np.where(np.repeat(act,441)[:N],.42,1.0)
    k=int(.08*SR);cs=np.cumsum(np.pad(duck,(k,k),'edge'));duck=((cs[2*k:]-cs[:-2*k])/(2*k))[:N]
    def rev(x,a,d):
        ir=rg.standard_normal((int(d*SR),2))*np.exp(-tt(d)*6/d)[:,None];n=N+len(ir);w=np.fft.irfft(np.fft.rfft(x,n,axis=0)*np.fft.rfft(ir,n,axis=0),n,axis=0)[:N];return x+w*a*x.std()/w.std()
    y=rev(M[:N],.25,1.1)*duck[:,None]*.9+rev(V[:N],.07,.35)+rev(X[:N],.15,.7)
    y=np.tanh(y*1.5)*.85;y[-int(.6*SR):]*=np.linspace(1,0,int(.6*SR))[:,None];print('peak',np.abs(y).max())
    

    o=wave.open(out,'wb');o.setnchannels(2);o.setsampwidth(2);o.setframerate(SR);o.writeframes((y*32767).astype('<i2').tobytes())
