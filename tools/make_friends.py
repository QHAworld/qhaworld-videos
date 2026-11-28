"""Make one "QHA Friends" video: Qasim, Huda and Aisha talk and learn from each other.

Usage: python3 -I make_friends.py EPISODE_INDEX OUT.mp4 [--stills DIR]
Needs: piper-tts and the voice model in $QHA_VOICES (default /home/claude/voices):
  en_US-libritts_r-medium.onnx (+ .json) from huggingface.co/rhasspy/piper-voices
"""
import io, math, os, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from make_video import (W, H, FPS, SR, YEL, ORA, TEAL, NAVY, RUST, WHITE, CREAM, F8, F7,  # noqa: E402
                        cached, disc, text, pill, icon, paste, clamp, out_back, out_cubic, music, sfx)
from friends import friends_episode  # noqa: E402

VOICES = os.environ.get('QHA_VOICES', '/home/claude/voices')
MODEL = os.path.join(VOICES, 'en_US-libritts_r-medium.onnx')

SKY_TOP = (150, 210, 240); SKY_BOT = (255, 244, 214); GRASS = (118, 190, 96); GRASS2 = (92, 165, 80)
INK = (40, 30, 40)

# who: (name, voice speaker id, pitch shift semitones, x position)
CAST = {
    'q': dict(name='Qasim', spk=828, semi=6.0, x=200, skin=(198, 134, 94), shirt=ORA, hair=(45, 30, 25), style='short', pants=NAVY),
    'h': dict(name='Huda', spk=54, semi=3.0, x=540, skin=(241, 194, 150), shirt=YEL, hair=TEAL, style='hijab', pants=(90, 60, 120)),
    'a': dict(name='Aisha', spk=150, semi=3.5, x=880, skin=(160, 102, 70), shirt=TEAL, hair=(30, 22, 20), style='puffs', pants=RUST),
}
SC = 0.85           # character sprite scale
FEET_Y = 1800


# ---------- characters ----------
def character(who, eye, mouth):
    """eye: 0 open, 1 half, 2 closed. mouth: 0 smile, 1..4 open amount."""
    c = CAST[who]

    def make():
        ss = 3; Wc, Hc = 420, 780
        im = Image.new('RGBA', (Wc * ss, Hc * ss), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)

        def E(b, **kw): d.ellipse([v * ss for v in b], **kw)

        def R(b, r, **kw): d.rounded_rectangle([v * ss for v in b], radius=r * ss, **kw)
        skin, shirt = c['skin'], c['shirt']
        # legs + shoes
        R((140, 600, 195, 750), 25, fill=c['pants']); R((225, 600, 280, 750), 25, fill=c['pants'])
        R((120, 725, 200, 770), 20, fill=INK); R((220, 725, 300, 770), 20, fill=INK)
        # arms
        R((48, 410, 112, 610), 32, fill=shirt); R((308, 410, 372, 610), 32, fill=shirt)
        E((50, 580, 110, 640), fill=skin); E((310, 580, 370, 640), fill=skin)
        # body
        R((92, 380, 328, 650), 90, fill=shirt)
        R((180, 360, 240, 400), 10, fill=skin)
        # hair / hijab behind head
        hx, hy, r = 210, 240, 145
        if c['style'] == 'hijab':
            E((hx - 175, hy - 180, hx + 175, hy + 215), fill=c['hair'])
            d.polygon([(v[0] * ss, v[1] * ss) for v in [(60, 330), (360, 330), (340, 470), (80, 470)]], fill=c['hair'])
            r = 128
        elif c['style'] == 'puffs':
            E((hx - 190, hy - 190, hx - 70, hy - 70), fill=c['hair']); E((hx + 70, hy - 190, hx + 190, hy - 70), fill=c['hair'])
            E((hx - 155, hy - 165, hx + 155, hy + 70), fill=c['hair'])
        else:
            E((hx - 155, hy - 170, hx + 155, hy + 80), fill=c['hair'])
        # ears + face
        if c['style'] != 'hijab':
            E((hx - r - 22, hy - 10, hx - r + 30, hy + 50), fill=skin); E((hx + r - 30, hy - 10, hx + r + 22, hy + 50), fill=skin)
        E((hx - r, hy - r, hx + r, hy + r), fill=skin)
        # fringe
        if c['style'] == 'short':
            d.chord([v * ss for v in (hx - r - 8, hy - r - 20, hx + r + 8, hy + 70)], 185, 355, fill=c['hair'])
        elif c['style'] == 'puffs':
            d.chord([v * ss for v in (hx - r - 6, hy - r - 14, hx + r + 6, hy + 40)], 190, 350, fill=c['hair'])
        else:
            d.arc([v * ss for v in (hx - r - 4, hy - r - 4, hx + r + 4, hy + r + 4)], 195, 345, fill=(10, 95, 88), width=10 * ss)
        # cheeks
        pink = Image.new('RGBA', im.size, (0, 0, 0, 0)); pd = ImageDraw.Draw(pink)
        for cx in (hx - 80, hx + 80):
            pd.ellipse([(cx - 24) * ss, (hy + 42) * ss, (cx + 24) * ss, (hy + 66) * ss], fill=(240, 110, 120, 110))
        im.alpha_composite(pink)
        # brows
        for cx in (hx - 50, hx + 50):
            d.arc([(cx - 24) * ss, (hy - 60) * ss, (cx + 24) * ss, (hy - 30) * ss], 200, 340, fill=INK, width=6 * ss)
        # eyes
        for cx in (hx - 50, hx + 50):
            ey = hy
            if eye == 0:
                E((cx - 17, ey - 22, cx + 17, ey + 22), fill=INK)
                E((cx - 7, ey - 15, cx + 5, ey - 3), fill=WHITE)
            elif eye == 1:
                E((cx - 17, ey - 9, cx + 17, ey + 11), fill=INK)
            else:
                d.arc([(cx - 18) * ss, (ey - 14) * ss, (cx + 18) * ss, (ey + 10) * ss], 20, 160, fill=INK, width=6 * ss)
        # mouth
        my = hy + 72
        if mouth == 0:
            d.arc([(hx - 34) * ss, (my - 34) * ss, (hx + 34) * ss, (my + 14) * ss], 25, 155, fill=INK, width=7 * ss)
        else:
            w = 26 + 7 * mouth; h = 10 + 11 * mouth
            E((hx - w, my - h / 2 - 4, hx + w, my + h / 2 + 4), fill=(120, 30, 45))
            E((hx - w * 0.6, my + h / 2 - h * 0.35, hx + w * 0.6, my + h / 2 + 2), fill=(240, 120, 130))
        return im.resize((int(Wc * SC), int(Hc * SC)), Image.LANCZOS)
    return cached(('ch', who, eye, mouth), make)


# ---------- scene ----------
def background():
    def make():
        im = Image.new('RGBA', (W, H))
        g = np.linspace(0, 1, H)[:, None]
        arr = (np.array(SKY_TOP) * (1 - g) + np.array(SKY_BOT) * g)
        im = Image.fromarray(np.repeat(arr[:, None, :], W, axis=1).astype(np.uint8).reshape(H, W, 3)).convert('RGBA')
        paste(im, disc(260, (255, 200, 70)), 900, 330)
        for (x, y, s) in [(200, 300, 1.0), (620, 200, 0.8)]:
            for (dx, dy, dd) in [(-70, 10, 120), (0, -20, 150), (75, 10, 120), (0, 30, 130)]:
                paste(im, disc(int(dd * s), WHITE), x + dx * s, y + dy * s)
        paste(im, disc(2200, GRASS2), 200, 2560)
        paste(im, disc(2400, GRASS), 900, 2700)
        for (x, y, col) in [(90, 1600, (255, 120, 140)), (1000, 1640, YEL), (500, 1860, WHITE), (760, 1590, (255, 160, 60))]:
            for k in range(5):
                a = k * 2 * math.pi / 5
                paste(im, disc(22, col), x + 16 * math.cos(a), y + 16 * math.sin(a))
            paste(im, disc(16, YEL if col != YEL else ORA), x, y)
        return im
    return cached(('fbg',), make)


def wrap(s, size, maxw):
    f = ImageFont.truetype(F8, size)
    lines, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    lines.append(cur)
    return lines, f


def bubble(s, tail_x, all_speak=False):
    def make():
        lines, f = wrap(s, 64, 820)
        lh = 80
        w = int(max(f.getlength(l) for l in lines)) + 110
        h = lh * len(lines) + 70
        ss = 3; th = 60
        im = Image.new('RGBA', (W * ss, (h + th + 20) * ss), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        bx = int(min(max(tail_x, w / 2 + 30), W - w / 2 - 30))
        x0, x1 = bx - w / 2, bx + w / 2
        tails = [CAST[k]['x'] for k in 'qha'] if all_speak else [tail_x]
        for tx in tails:
            base = min(max(tx, x0 + 70), x1 - 70)
            d.polygon([((base - 34) * ss, (h - 10) * ss), ((base + 34) * ss, (h - 10) * ss), (tx * ss, (h + th) * ss)],
                      fill=NAVY)
        d.rounded_rectangle([x0 * ss, 0, x1 * ss, h * ss], radius=50 * ss, fill=NAVY)
        d.rounded_rectangle([(x0 + 8) * ss, 8 * ss, (x1 - 8) * ss, (h - 8) * ss], radius=44 * ss, fill=WHITE)
        for tx in tails:
            base = min(max(tx, x0 + 70), x1 - 70)
            d.polygon([((base - 24) * ss, (h - 12) * ss), ((base + 24) * ss, (h - 12) * ss), (tx * ss, (h + th - 14) * ss)],
                      fill=WHITE)
        im = im.resize((W, h + th + 20), Image.LANCZOS)
        dr = ImageDraw.Draw(im)
        for i, l in enumerate(lines):
            dr.text((bx, 35 + lh * i + lh / 2), l, font=f, fill=NAVY, anchor='mm')
        return im
    return cached(('bub', s, tail_x, all_speak), make)


# ---------- voices ----------
def synth(who, s, tmpd, idx):
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    global _voice
    if '_voice' not in globals():
        _voice = PiperVoice.load(MODEL)
    c = CAST[who]
    raw = os.path.join(tmpd, f'r{idx}{who}.wav'); out = os.path.join(tmpd, f'v{idx}{who}.wav')
    with wave.open(raw, 'wb') as w:
        _voice.synthesize_wav(s, w, syn_config=SynthesisConfig(speaker_id=c['spk'], length_scale=0.95))
    with wave.open(raw) as w:
        sr = w.getframerate()
    ratio = 2 ** (c['semi'] / 12)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af',
                    f'asetrate={sr * ratio:.0f},aresample={SR},atempo={1 / ratio:.4f},'
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse,'
                    'silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                    '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', out], check=True)
    with wave.open(out) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64) / 32768


# ---------- render ----------
def render(k, out_path, stills_dir=None):
    ep = friends_episode(k)
    tmpd = tempfile.mkdtemp()
    INTRO = 2.2
    t = INTRO
    events = []   # dict(who, text, t0, t1, prop, wait)
    voice_tracks = []
    prop = ''
    for i, (who, s, p, wait) in enumerate(ep['lines']):
        if p is not None:
            prop = p
        speakers = 'qha' if who == 'all' else who
        sigs = [synth(w, s, tmpd, i) for w in speakers]
        dur = max(len(x) for x in sigs) / SR
        events.append(dict(who=who, text=s, t0=t, t1=t + dur, prop=prop, wait=wait,
                           question=s.rstrip().endswith('?')))
        for w, x in zip(speakers, sigs):
            voice_tracks.append((w, t, x * (0.6 if who == 'all' else 1.0)))
        t += dur + 0.35 + wait
    total = t + 2.4   # outro
    n = int(SR * total) + SR
    voice = np.zeros(n)
    env = {w: np.zeros(int(total * FPS) + 2) for w in 'qha'}
    for (w, t0, x) in voice_tracks:
        a = int(t0 * SR); voice[a:a + len(x)] += x
        hop = SR // FPS
        for f in range(len(x) // hop):
            fi = int(t0 * FPS) + f
            if fi < len(env[w]):
                env[w][fi] = max(env[w][fi], np.sqrt((x[f * hop:(f + 1) * hop] ** 2).mean()))
    for w in env:   # normalise + smooth
        e = env[w]; m = np.percentile(e[e > 0], 90) if (e > 0).any() else 1
        env[w] = np.convolve(np.clip(e / m, 0, 1), [0.25, 0.5, 0.25], 'same')

    bg = background()
    nframes = int(round(total * FPS))
    blink_ph = {'q': 0.3, 'h': 1.7, 'a': 2.9}

    def frame(i):
        tt = i / FPS
        im = bg.copy()
        cur = None
        for e in events:
            if e['t0'] - 0.05 <= tt:
                cur = e
        end = events[-1]['t1'] + 0.6
        # title (intro) / small badge
        if tt < INTRO + 0.3:
            a = out_back(tt / 0.5); fade = clamp((INTRO + 0.3 - tt) / 0.3)
            paste(im, text('QHA Friends', 150, NAVY), W / 2, 560, 0.6 + 0.4 * a, clamp(tt / 0.2) * fade)
            paste(im, pill(ep['topic'], 64, ORA, WHITE), W / 2, 760, out_back((tt - 0.5) / 0.5), fade)
        elif tt < end:
            paste(im, pill('QHA Friends', 44, NAVY, WHITE), W / 2, 110, 1, clamp((tt - INTRO - 0.3) / 0.3))
        # prop
        if cur and cur['prop'] and tt < end:
            first = min(e['t0'] for e in events if e['prop'] == cur['prop'])
            a = out_back((tt - first + 0.05) / 0.45)
            bob = 10 * math.sin(tt * 2.5)
            paste(im, icon(cur['prop'], 360), W / 2, 560 + bob, a)
        # characters
        for j, w in enumerate('qha'):
            c = CAST[w]
            enter = out_back((tt - 0.15 * j) / 0.6)
            if tt > total - 1.6:
                pass
            fi = min(i, len(env[w]) - 1)
            amp = env[w][fi]
            mouth = 0 if amp < 0.12 else min(4, 1 + int(amp * 3.2))
            bt = (tt + blink_ph[w]) % 3.6
            eye = 2 if bt < 0.08 else (1 if bt < 0.14 else 0)
            speaking = cur and tt <= cur['t1'] and (cur['who'] == w or cur['who'] == 'all')
            bounce = -abs(math.sin(tt * 7)) * 14 if speaking else math.sin(tt * 2 + j) * 4
            if tt > end:
                bounce = -abs(math.sin((tt - end) * 6)) * 30
            spr = character(w, eye, mouth)
            cy = FEET_Y - spr.height / 2 + bounce + (1 - enter) * 700
            paste(im, spr, c['x'], cy)
        # speech bubble
        if cur and tt < cur['t1'] + 0.35 + cur['wait'] and tt < end:
            tx = CAST[cur['who']]['x'] if cur['who'] != 'all' else W / 2
            b = bubble(cur['text'], tx, cur['who'] == 'all')
            a = out_cubic((tt - cur['t0'] + 0.05) / 0.2)
            paste(im, b, W / 2, 1090 - b.height / 2 + 60 + 20 * (1 - a), 1, a)
            if cur['question'] and tt > cur['t1'] + 0.15:
                pa = out_back((tt - cur['t1'] - 0.15) / 0.35)
                paste(im, pill('Can you say it?', 52, ORA, WHITE), W / 2, 790, pa)
        # outro
        if tt > end:
            a = out_back((tt - end) / 0.5)
            paste(im, text('Learning with friends!', 92, NAVY), W / 2, 600, a)
            paste(im, pill('Follow QHA World for more!', 54, NAVY, WHITE), W / 2, 800, out_back((tt - end - 0.4) / 0.5))
        return im.convert('RGB')

    if stills_dir:
        os.makedirs(stills_dir, exist_ok=True)
        for tt in [1.0] + [ (e['t0'] + e['t1']) / 2 for e in events[2:5]] + [events[3]['t1'] + 0.8, total - 0.8]:
            frame(int(tt * FPS)).save(os.path.join(stills_dir, f'f{tt:05.1f}.png'))
        return ep

    vtmp = os.path.join(tmpd, 'v.mp4')
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '20',
                          '-preset', 'veryfast', '-pix_fmt', 'yuv420p', vtmp], stdin=subprocess.PIPE)
    for i in range(nframes):
        p.stdin.write(frame(i).tobytes())
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit('video encode failed')

    # audio: music ducked under voices + small sound effects
    mus = music(total, 7 + k)
    duck = np.ones(len(mus))
    for (w, t0, x) in voice_tracks:
        a = max(0, int((t0 - 0.15) * SR)); b = min(len(duck), int((t0 + len(x) / SR + 0.15) * SR))
        duck[a:b] = 0.45
    duck = np.convolve(duck, np.ones(2205) / 2205, 'same')
    mix = 0.22 * mus * duck + voice[:len(mus)] * 0.95
    fx = np.zeros_like(mix)

    def add(t0, sig, g):
        a = int(t0 * SR)
        if a < len(fx):
            e = min(len(fx), a + len(sig)); fx[a:e] += g * sig[:e - a]
    for j in range(3):
        add(0.15 * j + 0.2, sfx('pop', j), 0.5)
    seen = set()
    for e in events:
        if e['prop'] and e['prop'] not in seen:
            seen.add(e['prop']); add(e['t0'] - 0.05, sfx('pop', 1), 0.5)
        if e['question']:
            for q in range(3):
                add(e['t1'] + 0.35 + q * 0.45, sfx('tick', q), 0.5)
        if not e['question'] and e['who'] != 'all' and e['text'].endswith('!') and events.index(e) > 2:
            add(e['t1'] + 0.05, sfx('chime', events.index(e)), 0.35)
    add(events[-1]['t1'] + 0.6, sfx('chime', 2), 0.5)
    mix = mix + fx
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wpath = os.path.join(tmpd, 'a.wav')
    with wave.open(wpath, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    otmp = out_path + '.part.mp4'
    r = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vtmp, '-i', wpath, '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-shortest', otmp])
    if r.returncode != 0:
        raise SystemExit('mux failed')
    os.replace(otmp, out_path)
    return ep


if __name__ == '__main__':
    k = int(sys.argv[1]); out = sys.argv[2]
    stills = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == '--stills' else None
    print(render(k, out, stills)['title'])
