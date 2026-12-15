"""English sitcom comedy score (ukulele-style strums, pizzicato, whistle, glockenspiel, tuba, sad trombone) with FluidR3 GM,
timed to the cues. Same interface and moods as desi.py:
python3 sitcom.py cues.json plan.json out.mid    moods: angry sneaky calm innocent punch stare build shock party outro"""
import sys, json, pretty_midi as pm, numpy as np
cues = json.load(open(sys.argv[1])); plan = json.load(open(sys.argv[2])); OUT = sys.argv[3]
END = cues[-1]['t'] + cues[-1]['n'] / 24; BPM = 118; B = 60 / BPM
M = pm.PrettyMIDI(initial_tempo=BPM); I = {}
def inst(name, prog, drum=False):
    if name not in I: I[name] = pm.Instrument(prog, is_drum=drum, name=name); M.instruments.append(I[name])
    return I[name]
def n(name, prog, p, t, d, v):
    if 0 <= t < END and p: inst(name, prog).notes.append(pm.Note(int(np.clip(v, 1, 127)), int(p), t, min(t + d, END)))
def D(p, t, v, d=.08):
    if 0 <= t < END: inst('drums', 0, True).notes.append(pm.Note(int(np.clip(v, 1, 127)), p, t, min(t + d, END)))
UKE, PIZZ, WHIS, GLOCK, TUBA, TBONE, CLAR, TREM, BASS = ('uke', 24), ('pizz', 45), ('whistle', 78), ('glock', 9), ('tuba', 58), ('trombone', 57), ('clarinet', 71), ('trem', 44), ('bass', 32)
# re-entrant-tuning style voicings (G4 C5 E5 A4 feel), progression C - Am - F - G
CH = [[67, 72, 76, 79], [69, 72, 76, 81], [65, 69, 72, 77], [67, 71, 74, 79]]; ROOT = [48, 45, 41, 43]
def strum(a, b, g=1., pat=(1, 0, 1, 1, 0, 1, 1, 1)):
    t = a; i = 0
    while t < b - .05:
        bar = int((t - a) / (4 * B)) % 4; k = i % 8
        if pat[k]:
            up = k % 2 == 1; ch = CH[bar][::-1] if up else CH[bar]
            for q, p in enumerate(ch): n(*UKE, p, t + q * .012, B * .45, (62 if up else 82) * g)
        t += B / 2; i += 1
def bass(a, b, v=78, ins=BASS):
    t = a; i = 0
    while t < b - .05:
        bar = int((t - a) / (4 * B)) % 4; n(*ins, ROOT[bar] + (0 if i % 2 == 0 else 7) - (12 if ins == TUBA else 0), t, B * .7, v); t += B; i += 1
def beat(a, b, g=1., snare=True):
    t = a; i = 0
    while t < b - .05:
        k = i % 8
        if k in (0, 4): D(36, t, 85 * g)
        if snare and k in (2, 6): D(39, t, 70 * g)   # hand clap
        D(42 if k % 2 == 0 else 44, t, 38 * g); t += B / 2; i += 1
def melody(a, b, ins, seq, step, v, leg=.85):
    t = a; i = 0
    while t < b - .1:
        p = seq[i % len(seq)]
        if p: n(*ins, p, t, step * leg, v)
        t += step; i += 1
C = {c['cue']: c for c in cues}
# intro: glockenspiel run + cymbal
for k, p in enumerate([72, 76, 79, 84]): n(*GLOCK, p, .03 + k * .07, .3, 100)
D(49, .32, 95); D(36, .32, 100)
for c in cues:
    a, b, m = c['t'], c['t'] + c['n'] / 24, plan.get(c['cue'], 'calm')
    if m == 'angry':
        bass(a, b, 100, TUBA); beat(a, b, .9)
        for t in np.arange(a, b - .2, 2 * B): n(*TBONE, 48, t, B * .4, 105); n(*TBONE, 51, t, B * .4, 100)
    elif m == 'sneaky':   # tiptoe pizzicato + low clarinet
        melody(a, b, PIZZ, [60, None, 62, None, 63, None, 64, None, 67, None, 66, None, 64, None, 62, None], B / 2, 90, .35)
        melody(a + B, b, CLAR, [48, None, None, None, 51, None, None, None], B / 2, 70, .5)
        for t in np.arange(a, b - .05, B): D(42, t, 30)
    elif m == 'calm':
        strum(a, b, .7, (1, 0, 0, 1, 0, 1, 0, 0)); bass(a, b, 55)
        melody(a + .4, b, GLOCK, [84, None, None, None, 79, None, None, None], B, 45)
    elif m == 'innocent':
        strum(a, b, .65, (1, 0, 1, 0, 1, 0, 1, 0))
        melody(a + .2, b, WHIS, [76, 79, 81, 79, 76, 74, 72, None], B, 80)
    elif m == 'punch':
        strum(a, b - .9, .85); bass(a, b - .9, 70)
        x = b - .7; D(38, x, 110); D(45, x + .16, 105); D(49, x + .36, 110, .6); D(36, x + .36, 110)   # ba-dum-tss
    elif m == 'stare': pass   # silence, crickets come from the mix
    elif m == 'build':
        n(*TREM, 55, a, b - a, 50); n(*TREM, 60, a, b - a, 45); t = a
        while t < b - .3: D(38, t, int(35 + 75 * (t - a) / (b - a))); t += max(.06, .25 - .19 * (t - a) / (b - a))
    elif m == 'shock':    # sad trombone: wah wah wah waaah
        for k, p in enumerate([55, 54, 53]): n(*TBONE, p, a + .05 + k * .32, .28, 105)
        n(*TBONE, 52, a + 1.0, 1.0, 100)
    elif m in ('party', 'outro'):
        strum(a, b, 1.0); bass(a, b, 88); beat(a, b, 1.0)
        melody(a, b, WHIS, [72, 74, 76, 79, None, 76, 74, 72, 74, 76, 74, None, 72, None, None, None], B / 2, 92)
        if m == 'outro': melody(a + B * 4, b, GLOCK, [84, None, 81, None, 79, None, 81, None], B / 2, 60)
M.write(OUT); print(OUT, [(i.name, len(i.notes)) for i in M.instruments])
