import subprocess, os, math
HERE = os.path.dirname(os.path.abspath(__file__))

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
D = os.path.join(HERE, "out")
UR = os.path.join(HERE, "assets", "nastaliq.ttf")
NASKH = os.path.join(HERE, "assets", "naskh.ttf")
EN = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (scene image, duration, zoom direction, [(start, end, urdu, english)])
SCENES = [
    ("bg1.png", 9.0, 1, [
        (0.4, 3.8, "۲۰ مارچ ۱۹۹۷...", "20 March 1997..."),
        (3.9, 8.7, "پاکستان کے ایک چھوٹے سے گاؤں میں ایک بچے کی پیدائش ہوئی۔",
         "In a small village in Pakistan, a child was born."),
    ]),
    ("bg2.png", 10.5, -1, [
        (0.4, 3.6, "اس بچے کا نام تھا احمد۔", "His name was Ahmed."),
        (3.7, 10.2, "نہ کوئی بڑی پہچان، نہ کوئی خاص سہولت، بس ایک سادہ سا گھر اور ایک عام سی زندگی۔",
         "No big name, no special comforts — just a simple home and an ordinary life."),
    ]),
    ("bg3.png", 7.5, 1, [
        (0.4, 7.2, "احمد کا بچپن گاؤں کی گلیوں، کھیتوں اور سادگی بھرے ماحول میں گزرنے لگا۔",
         "Ahmed's childhood began in the village lanes, the fields, and a simple way of life."),
    ]),
    ("bg4.png", 10.0, -1, [
        (0.4, 4.4, "وقت گزرتا گیا، اور احمد آہستہ آہستہ بڑا ہونے لگا۔", "Time passed, and Ahmed slowly grew up."),
        (4.5, 9.7, "جب تعلیم کا وقت آیا تو والدین نے اسے قریبی اسکول میں داخل کروا دیا۔",
         "When it was time to study, his parents enrolled him in a nearby school."),
    ]),
    ("bg5.png", 10.5, 1, [
        (0.4, 5.0, "اسکول کا پہلا دن ایک نئے سفر کی شروعات تھا۔", "His first day of school was the start of a new journey."),
        (5.1, 10.2, "لیکن اسے کیا معلوم تھا کہ زندگی کا یہ سفر اتنا آسان نہیں ہوگا...",
         "But he didn't know this journey would not be easy..."),
    ]),
    ("bg6.png", 9.5, 1, [
        (0.4, 4.6, "کیونکہ کچھ ہی عرصے بعد اس کی تعلیم میں ایک ایسا موڑ آنے والا تھا...",
         "Because soon, a turning point was coming in his education..."),
        (4.7, 9.2, "جو اس کی زندگی بدل دے گا۔", "...one that would change his life."),
    ]),
    (None, 5.0, 0, []),  # end card
]

fu = ImageFont.truetype(UR, 54, layout_engine=ImageFont.Layout.RAQM)
fu_big = ImageFont.truetype(UR, 70, layout_engine=ImageFont.Layout.RAQM)
fu_small = ImageFont.truetype(UR, 38, layout_engine=ImageFont.Layout.RAQM)
fe = ImageFont.truetype(EN, 42)
fe_small = ImageFont.truetype(EN, 30)


def ulen(f, t):
    return f.getlength(t, direction="rtl", language="ur")


def wrap(text, f, maxw, rtl):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        L = ulen(f, t) if rtl else f.getlength(t)
        if L <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_block(img, lines, f, cy, rtl, lh, color=(255, 255, 255), box=(0, 0, 0, 150), pad=34):
    d = ImageDraw.Draw(img)
    widths = [ulen(f, l) if rtl else f.getlength(l) for l in lines]
    bw = max(widths) + pad * 2
    bh = lh * len(lines) + pad * (2.0 if rtl else 1.3)
    x0 = (W - bw) / 2
    y0 = cy - bh / 2
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=box)
    for i, (l, w) in enumerate(zip(lines, widths)):
        y = y0 + pad * (1.05 if rtl else .65) + i * lh + lh / 2
        kw = dict(direction="rtl", language="ur") if rtl else {}
        d.text((W / 2, y), l, font=f, fill=color, anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0), **kw)


def caption_layer(ur, en):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ul = wrap(ur, fu, 900, True)
    draw_block(img, ul, fu, 430 + (len(ul) - 1) * 30, True, 118)
    el = wrap(en, fe, 900, False)
    draw_block(img, el, fe, 1640, False, 58, color=(255, 236, 140))
    return img


SERIES_UR, SERIES_EN = "احمد کی کہانی", "AHMED'S STORY"
EP_UR, EP_EN = "۱", "1"
NEXT_UR = "احمد نے اپنا پہلا اسکول کیوں چھوڑا؟"
NEXT_EN = "Why did Ahmed leave his first school?"
FOLLOW = "Follow for Part 2"


def header_layer():
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([290, 60, 790, 200], 50, fill=(0, 0, 0, 130))
    d.text((540, 105), SERIES_UR + "  •  قسط " + EP_UR, font=fu_small, fill=(255, 255, 255), anchor="mm",
           direction="rtl", language="ur")
    d.text((540, 170), SERIES_EN + "  •  EPISODE " + EP_EN, font=fe_small.font_variant(size=22),
           fill=(255, 220, 140), anchor="mm")
    return img


def end_card():
    img = Image.new("RGBA", (W, H), (14, 16, 24, 255))
    d = ImageDraw.Draw(img)
    d.text((540, 640), "اگلی قسط", font=fu_big, fill=(255, 210, 110), anchor="mm", direction="rtl", language="ur")
    lines = wrap(NEXT_UR, fu_big, 900, True)
    for i, l in enumerate(lines):
        d.text((540, 820 + i * 150), l, font=fu_big, fill=(255, 255, 255), anchor="mm", direction="rtl", language="ur")
    d.text((540, 1180), "Next episode:", font=fe, fill=(200, 200, 210), anchor="mm")
    d.text((540, 1250), NEXT_EN, font=fe, fill=(255, 236, 140), anchor="mm")
    d.text((540, 1480), FOLLOW, font=fe, fill=(255, 255, 255), anchor="mm")
    d.polygon([(510, 1560), (570, 1560), (540, 1610)], fill=(255, 210, 110))
    return img.convert("RGB")


def fade(t, a, b, f=0.35):
    if t < a or t > b:
        return 0.0
    return min(1.0, (t - a) / f, (b - t) / f)


def render_scene(idx, bgname, dur, zdir, caps):
    out = f"{D}/s{idx}.mp4"
    tmp = f"{D}/s{idx}.tmp.mp4"
    n = int(round(dur * FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    header = header_layer()
    if bgname:
        bg = Image.open(f"{D}/{bgname}").convert("RGB")
        BW, BH = bg.size
    else:
        card = np.asarray(end_card(), dtype=np.float32)
    layers = [(a, b, caption_layer(u, e)) for a, b, u, e in caps]
    for i in range(n):
        t = i / FPS
        pr = t / dur
        if bgname:
            z = 1.0 + 0.08 * (pr if zdir >= 0 else 1 - pr)
            cw, ch = BW / z, BH / z
            x0, y0 = (BW - cw) / 2, (BH - ch) / 2
            frame = bg.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
            frame.alpha_composite(header)
            for a, b, L in layers:
                al = fade(t, a, b)
                if al >= 0.999:
                    frame.alpha_composite(L)
                elif al > 0:
                    L2 = L.copy()
                    L2.putalpha(L.getchannel("A").point(lambda v: int(v * al)))
                    frame.alpha_composite(L2)
            arr = np.asarray(frame.convert("RGB"), dtype=np.float32)
        else:
            arr = card
        k = min(1.0, t / 0.4, (dur - t) / 0.4)
        p.stdin.write((arr * max(0, k)).astype(np.uint8).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.replace(tmp, out)
    return out


def music(total, path):
    sr = 44100
    t = np.arange(int(total * sr)) / sr
    out = np.zeros_like(t)
    notes = {"A2": 110, "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196, "A3": 220, "B3": 246.94,
             "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392, "A4": 440, "G#3": 207.65, "B4": 493.88,
             "C5": 523.25, "E5": 659.25}
    warm = [["A2", "E3", "A3", "C4"], ["F3", "A3", "C4", "F4"], ["C3", "G3", "C4", "E4"], ["G3", "B3", "D4", "G4"]]
    dark = [["A2", "E3", "A3", "C4"], ["F3", "A3", "C4", "F4"], ["D3", "A3", "D4", "F4"], ["E3", "G#3", "B3", "E4"]]
    bar = 3.4
    nb = int(math.ceil(total / bar))
    for b in range(nb):
        start = b * bar
        chord = (dark if start > 37 else warm)[b % 4]
        seg = (t >= start) & (t < start + bar + 1.2)
        tt = t[seg] - start
        env = np.minimum(1, tt / 0.9) * np.exp(-np.maximum(0, tt - bar) * 2.5)
        for nm in chord:
            f = notes[nm]
            out[seg] += 0.05 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(2 * np.pi * 2 * f * tt + 0.5))
        # plucked arpeggio
        for k, nm in enumerate(chord[1:] + [chord[2]]):
            ps = start + k * bar / 4
            seg2 = (t >= ps) & (t < ps + 2.5)
            tp = t[seg2] - ps
            f = notes[nm] * 2
            out[seg2] += 0.045 * np.exp(-tp * 2.8) * np.sin(2 * np.pi * f * tp) * np.minimum(1, tp / 0.01)
    # simple reverb
    ir_len = int(1.6 * sr)
    rng = np.random.default_rng(1)
    ir = rng.standard_normal(ir_len) * np.exp(-np.arange(ir_len) / sr * 3.2) * 0.02
    wet = np.convolve(out, ir)[: len(out)]
    mix = out + wet
    fadein = np.minimum(1, t / 1.5)
    fadeout = np.minimum(1, (total - t) / 2.5)
    mix *= fadein * fadeout
    mix /= np.max(np.abs(mix)) + 1e-9
    mix *= 0.6
    st = np.stack([mix, np.roll(mix, 300)], 1)
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((st * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    import sys
    only = sys.argv[1:]
    files = []
    for i, (bg, dur, z, caps) in enumerate(SCENES, 1):
        if not only or str(i) in only:
            render_scene(i, bg, dur, z, caps)
        files.append(f"{D}/s{i}.mp4")
    total = sum(s[1] for s in SCENES)
    with open(f"{D}/list.txt", "w") as f:
        f.writelines(f"file '{x}'\n" for x in files)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{D}/list.txt",
                    "-c", "copy", f"{D}/video_only.mp4"], check=True)
    music(total, f"{D}/music.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/video_only.mp4", "-i", f"{D}/music.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest",
                    "-movflags", "+faststart", f"{D}/ahmed-ep01.mp4"], check=True)
    print("done", total)
