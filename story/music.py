"""Original gentle storytelling score (piano arpeggios, soft strings, a little flute), written fresh with pretty_midi.
python3 music.py <seconds> <seed> <out.wav>   (never uses existing songs)"""
import sys, random, subprocess, os, pretty_midi as pm

def score(secs, seed, out):
    R = random.Random(seed)
    key = R.choice([60, 65, 67, 62])                      # C, F, G, D major
    bpm = R.choice([72, 76, 80, 84]); beat = 60 / bpm; bar = 4 * beat
    degrees = {1: [0, 4, 7], 2: [2, 5, 9], 4: [5, 9, 12], 5: [7, 11, 14], 6: [9, 12, 16], 3: [4, 7, 11]}
    progs = [[1, 5, 6, 4], [6, 4, 1, 5], [1, 6, 4, 5], [1, 4, 6, 5], [4, 1, 5, 6], [1, 3, 4, 5]]
    m = pm.PrettyMIDI(initial_tempo=bpm)
    piano = pm.Instrument(0); strings = pm.Instrument(49); flute = pm.Instrument(73); bass = pm.Instrument(32)
    t = 0.0; prog = R.choice(progs); n_bar = 0
    pats = [[0, 1, 2, 1, 3, 1, 2, 1], [0, 2, 1, 2, 3, 2, 1, 2], [0, 1, 2, 3, 2, 1, 2, 1]]
    pat = R.choice(pats)
    while t < secs + bar:
        if n_bar % 8 == 0 and n_bar: prog = R.choice(progs); pat = R.choice(pats)
        d = prog[n_bar % 4]; ch = [key + x for x in degrees[d]]
        tones = [ch[0], ch[1], ch[2], ch[0] + 12]
        for i, k in enumerate(pat):                       # eighth-note arpeggio
            s = t + i * beat / 2
            piano.notes.append(pm.Note(R.randint(38, 50), tones[k], s, s + beat * 0.9))
        for p in ch: strings.notes.append(pm.Note(30, p - 12, t, t + bar))
        bass.notes.append(pm.Note(45, ch[0] - 24, t, t + bar * 0.95))
        if n_bar % 4 in (1, 3) and R.random() < 0.55:      # a short flute phrase now and then
            s = t
            for _ in range(R.choice([3, 4, 5])):
                L = R.choice([beat, beat, beat * 2])
                flute.notes.append(pm.Note(R.randint(30, 42), R.choice(ch) + 12, s, s + L * 0.95)); s += L
                if s > t + bar: break
        t += bar; n_bar += 1
    for i in (piano, strings, flute, bass): m.instruments.append(i)
    mid = out[:-4] + '.mid'; m.write(mid)
    subprocess.run(['fluidsynth', '-ni', '-q', '-g', '0.6', '-r', '44100', '-F', out, '/usr/share/sounds/sf2/FluidR3_GM.sf2', mid], check=True)
    os.remove(mid)

if __name__ == '__main__': score(float(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
