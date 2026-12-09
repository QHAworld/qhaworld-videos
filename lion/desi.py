"""Desi comedy score (dhol/dholak, shehnai, sitar, bansuri, harmonium) with FluidR3 GM, timed to cues c01..cNN.
python3 desi.py cues.json plan.json out.mid    plan: {cueid: mood}  moods: angry sneaky calm innocent punch stare build shock party outro"""
import sys,json,pretty_midi as pm,numpy as np
cues=json.load(open(sys.argv[1]));plan=json.load(open(sys.argv[2]));OUT=sys.argv[3]
END=cues[-1]['t']+cues[-1]['n']/24;BPM=124;B=60/BPM
M=pm.PrettyMIDI(initial_tempo=BPM);I={}
def inst(name,prog,drum=False):
    if name not in I:I[name]=pm.Instrument(prog,is_drum=drum,name=name);M.instruments.append(I[name])
    return I[name]
def n(name,prog,p,t,d,v):
    if 0<=t<END:inst(name,prog).notes.append(pm.Note(int(np.clip(v,1,127)),int(p),t,min(t+d,END)))
def D(p,t,v,d=.08):
    if 0<=t<END:inst('drums',0,True).notes.append(pm.Note(int(np.clip(v,1,127)),p,t,min(t+d,END)))
SHEH,SITAR,FLUTE,HARM,BASS=('shehnai',111),('sitar',104),('bansuri',73),('harmonium',21),('bass',32)
# comic raag-ish scale on C: C Db E F G Ab B (Bhairav) for sneaky; C D E F G A Bb (Khamaj) for happy
BH=[60,61,64,65,67,68,71,72];KH=[60,62,64,65,67,69,70,72]
def dholak(a,b,g=1,full=True):  # kaharwa: dha ge na ti | na ka dhi na
    t=a;i=0
    while t<b-.05:
        k=i%8
        if k in(0,6):D(64,t,100*g);D(36,t,55*g)          # dha/dhi (low + bass)
        if k==1:D(64,t,70*g)                              # ge
        if k in(2,4,7):D(63,t,80*g)                       # na
        if k in(3,5):D(62,t,60*g)                         # ti/ka
        if full:D(54,t,40*g if k%2 else 25*g)             # tambourine
        if full and k in(2,6):D(39,t,55*g)                # clap
        t+=B/2;i+=1
def dhol(a,b,g=1):  # bhangra: heavy dagga + tilli
    t=a;i=0
    while t<b-.05:
        k=i%8
        if k in(0,3,6):D(41,t,115*g);D(36,t,80*g)
        if k in(2,4,5,7):D(37,t,70*g);D(42,t,50*g)
        if k in(2,6):D(39,t,75*g)
        D(54,t,45*g);t+=B/2;i+=1
def drone(a,b,ch,v=50):
    for p in ch:n(*HARM,p,a,b-a,v)
def melody(a,b,ins,seq,step,v,leg=.9):
    t=a;i=0
    while t<b-.1:
        p=seq[i%len(seq)]
        if p:n(*ins,p,t,step*leg,v)
        t+=step;i+=1
def bass(a,b,root,v=80):
    t=a;i=0
    while t<b-.05:n(*BASS,root-24+[0,7,12,7][i%4],t,B*.8,v);t+=B;i+=1
C={c['cue']:c for c in cues};T=lambda k:C[k]['t'];E=lambda k:C[k]['t']+C[k]['n']/24
# intro flourish: tabla roll + shehnai call
for k in range(8):D(62 if k%2 else 63,k*.045,60+k*6)
D(41,.38,120);D(49,.38,90)
for k,p in enumerate([72,74,76,79]):n(*SHEH,p,.05+k*.08,.12 if k<3 else .5,105)
for c in cues:
    a,b,m=c['t'],c['t']+c['n']/24,plan.get(c['cue'],'calm')
    if m=='angry':
        dhol(a,b,1);bass(a,b,48,90)
        melody(a+.4,b,SHEH,[72,73,76,77,76,73,72,None,79,77,76,73,72,None,None,None],B/2,100)
    elif m=='sneaky':
        dholak(a,b,.8,False);melody(a,b,SITAR,[60,None,61,None,64,None,61,None,60,None,67,65,64,None,61,None],B/2,95,.6)
        n(*BASS,36,a,b-a,40)
    elif m=='calm':
        drone(a,b,[48,55,60],48);dholak(a,b,.5,False);melody(a+.3,b,SITAR,[72,None,None,71,None,None,68,None],B/2,70)
    elif m=='innocent':
        drone(a,b,[48,55,64],42);melody(a+.2,b,FLUTE,[76,79,81,79,76,74,72,None],B,88)
    elif m=='punch':
        dholak(a,b-.9,.8,False);melody(a,b-.9,SITAR,[60,61,64,65,67,65,64,61],B/2,85,.5)
        x=b-.7;D(38,x,110);D(45,x+.16,105);D(49,x+.36,110,.6);D(36,x+.36,110)   # ba-dum-tss
    elif m=='stare':pass   # dead silence (crickets come from the mix)
    elif m=='build':
        drone(a,b,[48,51,55],55);t=a;k=0
        while t<b-.3:D(64 if k%2 else 63,t,int(40+70*(t-a)/(b-a)));t+=max(.06,.25-.19*(t-a)/(b-a));k+=1
    elif m=='shock':
        n(*SHEH,72,a+.05,.25,110);n(*SHEH,71,a+.32,.25,105);n(*SHEH,68,a+.6,.9,100)   # descending wail under the trombone
    elif m in('party','outro'):
        dhol(a,b,1.05);bass(a,b,48,95);drone(a,b,[48,52,55],40)
        melody(a,b,SHEH,[72,74,76,77,79,None,77,76,74,76,72,None,74,72,70,72],B/2,108)
        if m=='outro':melody(a+B*4,b,FLUTE,[84,None,81,None,79,None,81,None],B/2,70)
M.write(OUT);print(OUT,[(i.name,len(i.notes)) for i in M.instruments])
