"""Richer soundtrack: comedy score + office ambience + story sound effects, ducked under the voices.
python3 snd2.py <workdir> <cues.json> <out.wav>   cues: list of {t, n, wav|null, off, cue}"""
import sys,json,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
SR=44100;rg=np.random.default_rng(11)
def tt(d):return np.arange(int(d*SR))/SR
def f(m):return 440*2**((m-69)/12)
def env(d,a=.005,r=.1):t=tt(d);return np.minimum(1,t/a)*np.clip((d-t)/r,0,1)
def bp(x,lo,hi,o=2):return sosfilt(butter(o,[lo,hi],'bp',fs=SR,output='sos'),x)
def lp(x,c,o=2):return sosfilt(butter(o,c,'lp',fs=SR,output='sos'),x)
def hp(x,c,o=2):return sosfilt(butter(o,c,'hp',fs=SR,output='sos'),x)
def noise(d):return rg.standard_normal(int(d*SR))
class Bus:
    def __init__(s,n):s.x=np.zeros((n,2))
    def add(s,y,t,g=1,p=0):
        i=int(t*SR)
        if i<0:y=y[-i:];i=0
        y=y[:max(0,len(s.x)-i)];s.x[i:i+len(y),0]+=y*g*np.sqrt((1-p)/2)*1.41;s.x[i:i+len(y),1]+=y*g*np.sqrt((1+p)/2)*1.41
# ---- instruments
def epiano(m,d=1.2):  # FM electric piano
    t=tt(d);fr=f(m);mod=np.sin(2*np.pi*fr*t)*(1.6*np.exp(-t*5)+.25);return np.sin(2*np.pi*fr*t+mod)*np.exp(-t*2.2)*env(d,.003,.15)
def bass(m,d=.45):   # round upright-ish bass
    t=tt(d);fr=f(m);y=sum(np.sin(2*np.pi*fr*k*t)*np.exp(-t*(4+k*4))/k**1.5 for k in range(1,6));return y*env(d,.004,.06)
def pluck(m,d=.35):  # pizzicato strings
    t=tt(d);fr=f(m);return sum(np.sin(2*np.pi*fr*k*t)*np.exp(-t*(9+k*5))/k for k in range(1,8))*env(d,.002,.05)
def glock(m,d=.9):
    t=tt(d);fr=f(m);return (np.sin(2*np.pi*fr*t)+.35*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*8)+.2*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*14))*np.exp(-t*3.2)*env(d,.001,.1)
def brass(m,d,glide=0,vib=0):
    t=tt(d);fr=f(m)*2**(glide*np.clip(t/d,0,1)/12)*(1+vib*.012*np.sin(2*np.pi*5.5*t)*np.clip(t/.25,0,1));ph=2*np.pi*np.cumsum(fr)/SR
    b=np.clip(t/.05,0,1);y=sum(np.sin(ph*k)/k*b**(k*.5) for k in range(1,12));return lp(y,2600)*env(d,.03,.12)
def strings(ms,d):
    t=tt(d);y=0
    for m in ms:
        for dt in(-.08,0,.07):ph=2*np.pi*f(m+dt*.1)*t;y=y+np.sin(ph)+.3*np.sin(2*ph)+.15*np.sin(3*ph)
    return lp(y,2200)*np.clip(t/.6,0,1)*np.clip((d-t)/.5,0,1)/len(ms)/3
def kick(d=.35):t=tt(d);return np.sin(2*np.pi*(50*t+5*(1-np.exp(-t*30))))*np.exp(-t*10)
def snap():return bp(noise(.12),1200,6000)*np.exp(-tt(.12)*35)+.4*bp(noise(.12),180,400)*np.exp(-tt(.12)*30)
def brush(d=.18):return bp(noise(d),3000,11000)*np.exp(-tt(d)*14)
def hat():return hp(noise(.04),8000)*np.exp(-tt(.04)*90)
def whoosh(d=.55,up=True):
    t=tt(d);x=noise(d);c=np.linspace(400,5000,len(t)) if up else np.linspace(5000,400,len(t));y=np.zeros_like(x)
    for i in range(0,len(x),2048):y[i:i+2048]=bp(x[i:i+2048],c[i]*.6,min(c[i]*1.6,18000),1)
    return y*np.sin(np.pi*t/d)**2
def riser(d):t=tt(d);return (bp(noise(d),800,9000)*.5+np.sin(2*np.pi*np.cumsum(220*2**(2*t/d))/SR)*.25)*(t/d)**2.2
def scratch():  # record scratch
    t=tt(.5);fr=900*(1+.8*np.sin(2*np.pi*7*t));y=bp(noise(.5),300,4000)*np.abs(np.sin(2*np.pi*np.cumsum(fr)/SR*.05))
    return y*np.exp(-t*3)*env(.5,.002,.05)
def tick():return bp(noise(.03),2000,7000)*np.exp(-tt(.03)*160)
def ding(m=88):return glock(m,1.5)+.6*glock(m+7,1.5)
def boing():t=tt(.6);fr=180+120*np.exp(-t*4)*np.cos(2*np.pi*9*t);return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*4)*env(.6,.002,.05)
def applause(d):
    y=np.zeros(int(d*SR))
    for _ in range(int(d*140)):
        i=int(rg.random()*len(y));c=bp(noise(.02),900,5000)*np.exp(-tt(.02)*160);y[i:i+len(c)]+=c[:len(y)-i]*rg.uniform(.4,1)
    t=tt(d);return y*np.clip(t/.3,0,1)*np.clip((d-t)/.6,0,1)
# ---- score pieces (key of F major/D minor, 108 bpm)
B=60/108
def groove(M,a,b,prog,lead=None,dr=1,g=1,sneaky=False):
    t=a;i=0
    while t<b-.05:
        ch=prog[(i//8)%len(prog)];r=ch[0]
        if i%2==0:M.add(bass(r-12 if i%4==0 else r-5,.5),t,.5*g)
        if sneaky:
            if i%2==0:M.add(pluck(ch[(i//2)%3]+12,.3),t+B/2,.16*g,-.4)
        elif i%4==0:
            for k,m in enumerate(ch):M.add(epiano(m+12,B*3),t+k*.012,.11*g,(k-1)*.4)
        if dr:
            if i%4==0:M.add(kick(),t,.38*g)
            if i%4==2:M.add(snap(),t,.22*g,.1)
            M.add(hat(),t+B/2,.05*g,.3);M.add(brush(),t,.035*g,-.3)
        if lead and i%2==0:
            m=lead[(i//2)%len(lead)]
            if m:M.add(glock(m,.8),t+(B*.5 if i%4==2 else 0),.09*g,.35)
        t+=B/2*2;i+=2
def make(cues,out):
    end=cues[-1]['t']+cues[-1]['n']/24;N=int((end+1)*SR);M,V,X,A=Bus(N),Bus(N),Bus(N),Bus(N)
    act=np.zeros(N)
    for c in cues:
        if c.get('wav'):
            y,r=sf.read(c['wav']);y=resample_poly(y,SR,r) if r!=SR else y;k=int((c['t']+c['off'])*SR);V.add(y,c['t']+c['off'],.72);act[k:k+len(y)]=1
    # office ambience whole film: room tone, AC hum, distant typing and murmur
    d=end+.5;t=tt(d);A.add(lp(noise(d),500)*.5+.3*np.sin(2*np.pi*60*t)*.15,0,.03);A.add(bp(noise(d),250,900)*(.6+.4*np.sin(2*np.pi*.13*t)),0,.012,-.5)
    q=.3
    while q<d:A.add(bp(noise(.02),1800,6000)*np.exp(-tt(.02)*170),q,.03*rg.uniform(.4,1),.7);q+=rg.uniform(.08,.2)+(rg.random()<.12)*rg.uniform(.6,1.6)
    C={c['cue']:c for c in cues};T=lambda k:C[k]['t'];E=lambda k:C[k]['t']+C[k]['n']/24
    F=[65,69,72];Dm=[62,65,69];Bb=[58,62,65];C7=[60,64,67];Gm=[55,58,62]
    # 0: hook — whoosh in, bright sting, then the cheeky groove under the fox's request
    X.add(whoosh(.5),-.1,.25);M.add(glock(84,.6),0,.12);M.add(glock(88,.6),.12,.12);M.add(glock(91,1),.24,.14)
    groove(M,.3,E('ask'),[F,Bb,C7,F],[77,81,79,None,77,74,None,72],g=1)
    # boss answers: groove thins, low strings, clock
    X.add(whoosh(.45,False),T('boss')-.25,.16);groove(M,T('boss'),E('boss'),[Dm,Gm],dr=0,g=.8,sneaky=True)
    M.add(strings([50,57,62],E('boss')-T('boss')+.3),T('boss'),.08)
    # fox's excuse: sneaky pizzicato, then RECORD SCRATCH on the punch "...ghar gaya!"
    groove(M,T('lie'),E('lie')-.35,[Dm,Bb],dr=1,g=.85,sneaky=True)
    X.add(scratch(),E('lie')-.75,.35);M.add(np.zeros(1),0)
    # boss stares: silence + clock ticks + low drone
    d=E('stare')-T('stare');t=tt(d);M.add((np.sin(2*np.pi*f(38)*t)+.5*np.sin(2*np.pi*f(45)*t))*np.clip(t/.4,0,1)*np.clip((d-t)/.2,0,1),T('stare'),.05)
    for k in range(int(d/.5)+1):X.add(tick(),T('stare')+.1+k*.5,.25,.2)
    X.add(riser(.9),E('stare')-.85,.12)
    # verdict: dun-dun-DUN brass + thud, then funky groove
    a=T('verdict');X.add(kick(.6),a,.7)
    for q,m,dd in((0,50,.22),(.26,50,.22),(.52,53,.9)):
        for h in(0,7,12):M.add(brass(m+h,dd),a+q,.05)
    groove(M,a+1.3,E('verdict'),[F,Bb,C7,F],[77,None,81,79,77,None,72,None],g=.95)
    # fox shocked: sad trombone + boing
    a=T('shock');X.add(boing(),a+.05,.22)
    for k,(m,dd) in enumerate(((55,.38),(54,.38),(53,.38),(52,1.1))):M.add(brass(m,dd,glide=-.4 if k==3 else 0,vib=1 if k==3 else 0),a+.25+k*.4,.13)
    # donkey ending: happy win jingle, ding, applause, groove to end
    a=T('end');X.add(whoosh(.5),a-.3,.22);X.add(ding(),a,.2)
    for q,m,dd in((0,72,.14),(.15,76,.14),(.3,79,.14),(.48,84,.5)):
        for h in(0,-12):M.add(brass(m+h,dd),a+q,.04)
        M.add(glock(m+12,.6),a+q,.08)
    groove(M,a+.7,end,[F,Bb,C7,F],[84,81,79,77,79,None,77,None],g=1.05);A.add(applause(end-a),a+.2,.18)
    # duck music under voices, mix, master
    k=int(.1*SR);dk=np.convolve(act,np.ones(2*k)/(2*k),'same');dk=1-.55*np.clip(dk*1.5,0,1)
    def rev(x,amt,dd):
        ir=rg.standard_normal((int(dd*SR),2))*np.exp(-tt(dd)*6/dd)[:,None];n=len(x)+len(ir);w=np.fft.irfft(np.fft.rfft(x,n,axis=0)*np.fft.rfft(ir,n,axis=0),n,axis=0)[:len(x)];return x+w*amt*x.std()/(w.std()+1e-9)
    mus=rev(M.x,.22,1.4)*dk[:,None];y=mus*.9+rev(V.x,.05,.3)+rev(X.x,.12,.7)*dk[:,None]**.5+A.x*dk[:,None]
    y=hp(y.T,35).T;y=y/np.abs(y).max()*.98;y=np.tanh(y*1.4)/np.tanh(1.4)*.9;fo=int(.8*SR);y[int(end*SR)-fo:int(end*SR)]*=np.linspace(1,0,fo)[:,None];y=y[:int(end*SR)]
    sf.write(out,y,SR,subtype='PCM_16');print('mix',out,round(len(y)/SR,2))
if __name__=='__main__':make(json.load(open(sys.argv[2])),sys.argv[3])
# ---- meme sound effects
def vineboom():
    t=tt(1.6);fr=55*(1+1.5*np.exp(-t*25));y=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*2.2);y=np.tanh(y*3)/np.tanh(3)
    return y+.25*bp(noise(1.6),60,400)*np.exp(-t*6)
def crickets(d):
    y=np.zeros(int(d*SR));t0=0.1
    while t0<d-.3:
        for k in range(3):
            c=np.sin(2*np.pi*4600*tt(.05))*np.sin(np.pi*tt(.05)/.05)*(.5+.5*np.sin(2*np.pi*90*tt(.05)));i=int((t0+k*.07)*SR);y[i:i+len(c)]+=c[:len(y)-i]
        t0+=rg.uniform(.7,1.0)
    return y
def honk():
    t=tt(.45);sq=lambda f0:np.sign(np.sin(2*np.pi*f0*t));y=lp(.6*sq(392)+.5*sq(494),3500)*env(.45,.01,.05);return np.concatenate([y[:int(.18*SR)],np.zeros(int(.06*SR)),y])
def slide(d=.7,up=False):
    t=tt(d);fr=(500+1300*(t/d)) if up else (1800-1300*(t/d));return np.sin(2*np.pi*np.cumsum(fr*(1+.01*np.sin(2*np.pi*7*t)))/SR)*env(d,.02,.08)
def bonk():t=tt(.3);return (np.sin(2*np.pi*np.cumsum(700*np.exp(-t*8)+180)/SR)+.4*bp(noise(.3),500,3000))*np.exp(-t*18)
