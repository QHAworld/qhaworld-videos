"""Episode 1 with speaking characters: per-character voices, speaker labels, animated mouths."""
import json, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
import render as R

D = R.D
SR = 22050
TTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
VOICES = {  # model, length scale, pitch factor
    "narrator": ("fasih", 1.08, 1.0),
    "father": ("fasih", 1.05, 0.90),
    "mother": ("aegis", 1.05, 1.0),
    "teacher": ("urdu_female", 1.05, 1.0),
    "ahmed": ("aegis", 1.0, 1.28),
    "master": ("fasih", 1.02, 0.82),
    "friend": ("fasih", 0.98, 1.2),
    "clerk": ("fasih", 1.0, 0.95),
    "engineer": ("fasih", 1.02, 0.86),
    "boss": ("fasih", 1.0, 0.78),
    "partner": ("fasih", 1.04, 0.84),
}
LABEL = {"father": ("ابو", "Father"), "mother": ("امی", "Mother"), "teacher": ("استانی", "Teacher"),
         "ahmed": ("احمد", "Ahmed"), "narrator": None,
         "master": ("ماسٹر صاحب", "Teacher"), "friend": ("دوست", "Friend"),
         "clerk": ("کلرک", "Clerk"), "engineer": ("انجینئر صاحب", "Site Engineer"),
         "boss": ("مینیجر صاحب", "Manager"),
         "partner": ("پارٹنر صاحب", "Audit Partner")}
COLOR = {"narrator": (255, 236, 140), "father": (150, 210, 255), "mother": (255, 170, 190),
         "teacher": (200, 180, 255), "ahmed": (170, 240, 170), "master": (200, 180, 255), "friend": (255, 200, 120),
         "clerk": (180, 225, 225), "engineer": (255, 190, 150), "boss": (210, 210, 230), "partner": (190, 230, 255)}

# scene: (bg, zoomdir, [(speaker, display urdu, spoken urdu or None, english)])
SCRIPT = [
    ("bg1.png", 1, [
        ("narrator", "۲۰ مارچ ۱۹۹۷...", "بیس مارچ، انیس سو ستانوے۔", "20 March 1997..."),
        ("narrator", "پاکستان کے ایک چھوٹے سے گاؤں میں ایک بچے کی پیدائش ہوئی۔", None,
         "In a small village in Pakistan, a child was born."),
        ("mother", "دیکھو جی... ہمارا بیٹا!", "دیکھو جی، ہمارا بیٹا!", "Look... our son!"),
    ]),
    ("bg2.png", -1, [
        ("father", "اس کا نام ہم احمد رکھیں گے۔", None, "We will name him Ahmed."),
        ("mother", "اللہ اسے بہت آگے لے جائے۔", None, "May Allah take him far in life."),
        ("narrator", "نہ کوئی بڑی پہچان، نہ کوئی خاص سہولت... بس ایک سادہ سا گھر اور ایک عام سی زندگی۔",
         "نہ کوئی بڑی پہچان، نہ کوئی خاص سہولت۔ بس ایک سادہ سا گھر، اور ایک عام سی زندگی۔",
         "No big name, no special comforts — just a simple home and an ordinary life."),
    ]),
    ("bg3.png", 1, [
        ("narrator", "احمد کا بچپن گاؤں کی گلیوں اور کھیتوں میں گزرنے لگا۔", None,
         "Ahmed's childhood was spent in the village lanes and fields."),
        ("ahmed", "امی! دیکھیں، میں سب سے تیز دوڑتا ہوں!", None, "Mom! Look, I'm the fastest runner!"),
    ]),
    ("bg4.png", -1, [
        ("father", "بیٹا، آج سے تم اسکول جاؤ گے۔ خوب دل لگا کر پڑھنا۔", None,
         "Son, from today you'll go to school. Study with all your heart."),
        ("ahmed", "ابو، میں پڑھ لکھ کر بڑا آدمی بنوں گا!", None, "Abu, I'll study and become a great man!"),
    ]),
    ("bg5.png", 1, [
        ("teacher", "بچو، میرے ساتھ بولو... الف، ب، پ۔", "بچو، میرے ساتھ بولو۔ الف۔ ب۔ پ۔",
         "Children, say it with me... Alif, Bay, Pay."),
        ("ahmed", "الف... ب... پ!", "الف۔ ب۔ پ!", "Alif... Bay... Pay!"),
        ("narrator", "لیکن اسے کیا معلوم تھا کہ یہ سفر اتنا آسان نہیں ہوگا...", None,
         "But he didn't know this journey would not be easy..."),
    ]),
    ("bg6.png", 1, [
        ("ahmed", "ابو... کیا اب میں اس اسکول نہیں آؤں گا؟", "ابو، کیا اب میں اس اسکول نہیں آؤں گا؟",
         "Abu... will I never come to this school again?"),
        ("narrator", "کچھ ہی عرصے بعد ایک ایسا موڑ آیا... جس نے اس کی زندگی بدل دی۔",
         "کچھ ہی عرصے بعد، ایک ایسا موڑ آیا، جس نے اس کی زندگی بدل دی۔",
         "Soon, a turning point came... one that changed his life."),
    ]),
]
END_LINE = "اگلی قسط میں دیکھیے، احمد نے اپنا پہلا اسکول کیوں چھوڑا؟"


def tts(speaker, text, path):
    model, ls, pitch = VOICES[speaker]
    raw = path + ".raw.wav"
    subprocess.run(["python3", "-m", "piper", "-m", f"{TTS}/{model}.onnx", "--length-scale", str(ls),
                    "--sentence-silence", "0.25", "-f", raw], input=text.encode(), check=True, capture_output=True)
    af = "aresample=22050"
    if pitch != 1.0:
        af = f"rubberband=pitch={pitch}:formant=preserved,aresample=22050" if speaker != "ahmed" else \
             f"rubberband=pitch={pitch},aresample=22050"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ac", "1", "-ar", "22050", path], check=True)
    with wave.open(path) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    a = a / (np.abs(a).max() + 1e-9) * 0.9
    return a


def caption_layer(speaker, ur, en):
    img = Image.new("RGBA", (R.W, R.H), (0, 0, 0, 0))
    ul = R.wrap(ur, R.fu, 900, True)
    cy = 430 + (len(ul) - 1) * 30
    R.draw_block(img, ul, R.fu, cy, True, 118)
    el = R.wrap(en, R.fe, 900, False)
    R.draw_block(img, el, R.fe, 1640, False, 58, color=COLOR[speaker])
    lab = LABEL[speaker]
    if lab:
        d = ImageDraw.Draw(img)
        ty = cy - (118 * len(ul) + 34 * 2) / 2 - 38
        txt_en = lab[1].upper()
        w = max(R.ulen(R.fu_small, lab[0]), R.fe_small.getlength(txt_en)) * 2 + 90
        d.rounded_rectangle([540 - w / 2, ty - 34, 540 + w / 2, ty + 34], 34, fill=COLOR[speaker] + (255,))
        d.text((540 - 14, ty + 2), txt_en, font=R.fe_small.font_variant(size=24), fill=(20, 20, 30), anchor="rm")
        d.text((540 + 14, ty - 2), lab[0], font=R.fu_small, fill=(20, 20, 30), anchor="lm", direction="rtl", language="ur")
        d.line([(540, ty - 18), (540, ty + 18)], fill=(20, 20, 30, 140), width=2)
    return img


def envelope(a, dur):
    n = int(round(dur * R.FPS))
    hop = SR / R.FPS
    env = np.array([np.sqrt(np.mean(a[int(i * hop):int((i + 1) * hop)] ** 2)) if int(i * hop) < len(a) else 0
                    for i in range(n)])
    env = env / (np.percentile(env[env > 0], 90) + 1e-9) if (env > 0).any() else env
    return np.clip(env, 0, 1)


def render_scene(idx, bg, dur, zdir, caps, faces, mouth):
    out, tmp = f"{D}/d{idx}.mp4", f"{D}/d{idx}.tmp.mp4"
    n = int(round(dur * R.FPS))
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s",
                          f"{R.W}x{R.H}", "-r", str(R.FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
                          "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    header = R.header_layer()
    if bg:
        img = Image.open(f"{D}/{bg}").convert("RGB")
        BW, BH = img.size
    else:
        card = np.asarray(R.end_card(), dtype=np.float32)
    layers = [(a, b, caption_layer(s, u, e)) for a, b, s, u, e in caps]
    for i in range(n):
        t = i / R.FPS
        if bg:
            pr = t / dur
            z = 1.0 + 0.08 * (pr if zdir >= 0 else 1 - pr)
            cw, ch = BW / z, BH / z
            x0, y0 = (BW - cw) / 2, (BH - ch) / 2
            frame = img.resize((R.W, R.H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)).convert("RGBA")
            sc = R.W / cw
            d = ImageDraw.Draw(frame)
            for name, (fx, fy, fr, beard) in faces.items():
                amp = mouth.get(name, np.zeros(n))[i]
                if amp < 0.08:
                    continue
                X, Y, r = (fx - x0) * sc, (fy - y0) * sc, fr * sc
                my = Y + r * 0.3
                cover = (35, 28, 24) if beard else (198, 140, 98)
                d.ellipse([X - r * .42, my - r * .2, X + r * .42, my + r * .24], fill=cover)
                oh = r * (0.06 + 0.22 * amp)
                d.ellipse([X - r * .22, my - oh / 2, X + r * .22, my + oh / 2], fill=(90, 30, 30))
                if oh > r * .14:
                    d.ellipse([X - r * .12, my + oh * .05, X + r * .12, my + oh / 2], fill=(200, 90, 90))
            frame.alpha_composite(header)
            for a, b, L in layers:
                al = R.fade(t, a, b, 0.25)
                if al >= 0.999:
                    frame.alpha_composite(L)
                elif al > 0:
                    L2 = L.copy(); L2.putalpha(L.getchannel("A").point(lambda v: int(v * al)))
                    frame.alpha_composite(L2)
            arr = np.asarray(frame.convert("RGB"), dtype=np.float32)
        else:
            arr = card
        k = min(1.0, t / 0.35, (dur - t) / 0.35)
        p.stdin.write((arr * max(0, k)).astype(np.uint8).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    os.replace(tmp, out)
    return out


def build(outdir, script, end_line, faces_path, outname):
    global D, SCRIPT, END_LINE
    D, SCRIPT, END_LINE = outdir, script, end_line
    faces_all = json.load(open(faces_path))
    files, voice = [], []
    k = 0
    for si, (bg, z, lines) in enumerate(SCRIPT, 1):
        t = 0.45
        seg = [np.zeros(int(t * SR))]
        caps, per = [], {}
        for spk, ur, spoken, en in lines:
            a = tts(spk, spoken or ur, f"{D}/v{k}.wav"); k += 1
            d = len(a) / SR
            caps.append((t, t + d + 0.3, spk, ur, en))
            per.setdefault(spk, []).append((t, a))
            gap = 0.45
            seg += [a, np.zeros(int(gap * SR))]
            t += d + gap
        dur = round(t + 0.35, 2)
        track = np.concatenate(seg)
        track = np.pad(track, (0, max(0, int(dur * SR) - len(track))))[:int(dur * SR)]
        voice.append(track)
        n = int(round(dur * R.FPS))
        mouth = {}
        for spk, items in per.items():
            if spk == "narrator":
                continue
            full = np.zeros(int(dur * SR) + SR)
            for st, a in items:
                full[int(st * SR):int(st * SR) + len(a)] += a
            mouth[spk] = envelope(full, dur)[:n]
        faces = {kk: v for kk, v in faces_all[str(si)].items() if kk in mouth}
        files.append(render_scene(si, bg, dur, z, caps, faces, mouth))
        print("scene", si, dur)
    end = tts("narrator", END_LINE, f"{D}/vend.wav")
    ed = round(len(end) / SR + 1.8, 2)
    voice.append(np.concatenate([np.zeros(int(0.6 * SR)), end, np.zeros(int(ed * SR))])[:int(ed * SR)])
    files.append(render_scene(len(SCRIPT) + 1, None, ed, 0, [], {}, {}))  # end card after the last scene
    v = np.concatenate(voice)
    total = len(v) / SR
    with wave.open(f"{D}/dvoice.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((v * 32767).astype(np.int16).tobytes())
    open(f"{D}/dlist.txt", "w").writelines(f"file '{x}'\n" for x in files)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{D}/dlist.txt", "-c", "copy",
                    f"{D}/dvideo.mp4"], check=True)
    R.music(total, f"{D}/dmusic.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{D}/dvideo.mp4", "-i", f"{D}/dvoice.wav", "-i",
                    f"{D}/dmusic.wav", "-filter_complex",
                    "[1:a]aresample=44100,highpass=f=70,acompressor=threshold=-20dB:ratio=3,pan=stereo|c0=c0|c1=c0[v];"
                    "[2:a]volume=0.18[m];[v][m]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "44100",
                    "-shortest", "-movflags", "+faststart", f"{D}/{outname}"], check=True)
    print("total", total)
    return f"{D}/{outname}"


if __name__ == "__main__":
    build(D, SCRIPT, END_LINE, f"{D}/faces.json", "ahmed-ep01-dialogue.mp4")
