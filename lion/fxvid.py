"""TikTok-style edits on one rendered shot: punch zooms, shakes, slow push, flash, emoji and text stickers.
python3 fxvid.py in.mp4 out.mp4 '<json list of effects>'   (times in seconds from the shot start)"""
import sys,json,subprocess,numpy as np,cv2,os
from PIL import Image,ImageDraw,ImageFont
EMO='/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf';POP='/home/claude/lionp/lion/fonts/Poppins-Bold.ttf'
def sticker(e):
    if e.get('ch'):
        f=ImageFont.truetype(EMO,109);im=Image.new('RGBA',(150*len(e['ch']),140),(0,0,0,0));d=ImageDraw.Draw(im)
        d.text((4,4),e['ch'],font=f,embedded_color=True);im=im.crop(im.getbbox())
    else:
        f=ImageFont.truetype(POP,e.get('fs',92));w=int(f.getlength(e['txt']))+60;im=Image.new('RGBA',(w,150),(0,0,0,0));d=ImageDraw.Draw(im)
        d.rounded_rectangle([0,10,w,140],36,fill=tuple(e.get('bg',(255,214,0)))+(255,));d.text((30,75),e['txt'],font=f,fill=tuple(e.get('fg',(20,20,30))),anchor='lm')
    s=e.get('size',190)/max(im.size);im=im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
    return np.asarray(im).astype(np.float32)
def run(src,dst,fx):
    c=cv2.VideoCapture(src);fps=c.get(5) or 24;F=[]
    while True:
        k,f=c.read()
        if not k:break
        F.append(f)
    n=len(F);H,W=F[0].shape[:2];S={i:sticker(e) for i,e in enumerate(fx) if e['type']=='sticker'};rg=np.random.default_rng(5)
    tmp=dst+'.tmp.mp4';p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {fps} -i - -c:v libx264 -crf 17 -preset veryfast -pix_fmt yuv420p'.split()+[tmp],stdin=subprocess.PIPE)
    for i,f in enumerate(F):
        t=i/fps;z=1.;dx=dy=0.;fl=0.;rot=0.
        for e in fx:
            a=t-e.get('t',0)
            if e['type']=='push':z*=1+e['amt']*min(1,t/max(.1,n/fps))
            if e['type']=='punch' and a>=0:
                d=e.get('d',.9);z*=1+e['amt']*(min(1,a/.06) if a<d else max(0,1-(a-d)/.12))
            if e['type']=='shake' and 0<=a<e.get('d',.5):
                k=e['amt']*(1-a/e.get('d',.5));dx+=rg.uniform(-k,k);dy+=rg.uniform(-k,k);rot+=rg.uniform(-k,k)*.04
            if e['type']=='flash' and 0<=a<.25:fl=max(fl,1-a/.25)
        cx,cy=W/2,H*.42
        M=cv2.getRotationMatrix2D((cx,cy),rot,z);M[0,2]+=dx;M[1,2]+=dy
        g=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        for k,e in enumerate(fx):
            if e['type']!='sticker':continue
            a=t-e['t']
            if a<0 or a>e.get('d',1.5):continue
            sc=min(1,a/.12)*1.25 if a<.12 else 1+.25*np.exp(-(a-.12)*14)*np.cos((a-.12)*30)
            if e.get('d',1.5)-a<.15:sc*=(e.get('d',1.5)-a)/.15
            st=S[k];sh=max(1,int(st.shape[0]*sc));sw=max(1,int(st.shape[1]*sc));st=cv2.resize(st,(sw,sh),interpolation=cv2.INTER_LINEAR)
            wob=4*np.sin(a*9)*e.get('wob',1);x0=int(e['x']-sw/2);y0=int(e['y']-sh/2+wob)
            xa,ya,xb,yb=max(0,x0),max(0,y0),min(W,x0+sw),min(H,y0+sh)
            if xb<=xa or yb<=ya:continue
            s=st[ya-y0:yb-y0,xa-x0:xb-x0];al=s[...,3:4]/255;g[ya:yb,xa:xb]=g[ya:yb,xa:xb]*(1-al)+s[...,2::-1]*al
        if fl:g=g+(255-g)*fl*.7
        p.stdin.write(np.clip(g,0,255).astype(np.uint8).tobytes())
    p.stdin.close();assert p.wait()==0;os.replace(tmp,dst)
if __name__=='__main__':run(sys.argv[1],sys.argv[2],json.loads(sys.argv[3]))
