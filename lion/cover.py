"""Thumbnail / cover for a Lion Boss episode, added as the last 0.6 s of <slug>-final.mp4 (TikTok cover = that frame).
python3 cover.py episodes/epNN.json        episode field:
  "cover": {"text": ["WHO BROKE", "THE BOSS'S MUG?"], "top": "b", "bottom": "f", "emoji": ["☕", "😂"], "badge": "LION BOSS"}
Writes cover.png (1080x1920) and cover.jpg (YouTube size 1280x720 preview) in the work folder and prints COVER_OFFSET_MS."""
import sys, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
H = os.path.dirname(os.path.abspath(__file__)); EP = os.path.abspath(sys.argv[1]); E = json.load(open(EP))
W = os.path.join(os.environ.get('LION_WORK', '/home/claude/lionwork'), E['slug']); os.chdir(W)
HD = E.get('heroes', 'heroes'); HD = HD if HD.startswith('/') else f'{H}/{HD}'
C = E['cover']; ANT = H + '/fonts/Anton-Regular.ttf'; POP = H + '/fonts/Poppins-Bold.ttf'; EMO = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
HEAD = dict(b=(396, 400), f=(372, 400), d=(450, 560))
ACT = dict(b=[{"g": "brow1", "t": 0, "d": 3}, {"g": "lean", "t": 0, "d": 3}, {"g": "squint", "t": 0, "d": 3, "amt": .6}],
           f=[{"g": "side", "t": 0, "d": 3, "amt": -1}, {"g": "brow", "t": 0, "d": 3}, {"g": "tilt", "t": 0, "d": 3, "amt": .8}],
           d=[{"g": "brow", "t": 0, "d": 3}, {"g": "tilt", "t": 0, "d": 3, "amt": -.8}])
CAMS = dict(b=[396, 490, .75, .75], f=[372, 495, .75, .75], d=[450, 640, .88, .88])
def face(who, w=1080, h=980):
    sys.path.insert(0, H); import talk2, cv2   # the same comic expressions as in the film
    act = C.get('act_' + who, ACT[who]); fr = talk2.run(dict(img=f'{HD}/{who}.png', who=who, wav=None, n=72, off=.12, seed=7, cam=CAMS[who], act=act, out='/dev/null'), [40])[0]
    im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); y0 = 120; im = im.crop((0, y0, 1080, y0 + int(1080 * h / w))).resize((w, h), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.12); return ImageEnhance.Color(im).enhance(1.18)
def face_plain(who, w=1080, h=980):
    im = Image.open(f'{HD}/{who}.png').convert('RGB'); cx, cy = HEAD[who]; cw = 600; ch = cw * h / w
    box = (max(0, cx - cw / 2), max(0, cy - ch * .48), 0, 0); box = (box[0], box[1], box[0] + cw, box[1] + ch)
    im = im.crop(tuple(int(v) for v in box)).resize((w, h), Image.LANCZOS)
    im = ImageEnhance.Contrast(im).enhance(1.12); return ImageEnhance.Color(im).enhance(1.18)
def outlined(d, xy, s, f, fill, sw=14, anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=sw, stroke_fill=(12, 10, 16))
def emoji(ch, size):
    f = ImageFont.truetype(EMO, 109); im = Image.new('RGBA', (150 * len(ch), 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((4, 4), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox()); s = size / max(im.size); return im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
cv = Image.new('RGB', (1080, 1920), (20, 20, 24))
cv.paste(face(C.get('top', 'b')), (0, 0)); cv.paste(face(C.get('bottom', 'f')), (0, 940))
d = ImageDraw.Draw(cv, 'RGBA'); PLAIN = C.get('plain')   # owner 2026-12-15: simple picture cover, no title text
if PLAIN: d.rectangle([0, 934, 1080, 946], fill=(12, 10, 16))
# middle band with the title, in the safe zone (TikTok buttons sit right and bottom)
if not PLAIN: d.rectangle([0, 860, 1080, 1180], fill=(255, 208, 0, 255)); d.rectangle([0, 850, 1080, 866], fill=(12, 10, 16)); d.rectangle([0, 1176, 1080, 1192], fill=(12, 10, 16))
t = C.get('text', ['']); fs = 150 if max(len(x) for x in t) <= 12 else 120
f = ImageFont.truetype(ANT, fs)
while max(f.getlength(x) for x in t) > 1000: fs -= 6; f = ImageFont.truetype(ANT, fs)
ys = [1020] if len(t) == 1 else [945, 1095]
for y, line in zip(ys, [] if PLAIN else t): outlined(d, (540, y), line, f, (255, 255, 255), sw=10)
if C.get('badge', 'LION BOSS') and not PLAIN:
    b = C.get('badge', 'LION BOSS'); fb = ImageFont.truetype(POP, 54); w = fb.getlength(b) + 70
    d.rounded_rectangle([540 - w / 2, 70, 540 + w / 2, 160], 45, fill=(230, 30, 40, 255)); d.text((540, 117), b, font=fb, fill='white', anchor='mm')
for k, ch in enumerate([] if PLAIN else C.get('emoji', [])[:2]):
    e = emoji(ch, 210); x = [40, 1080 - 40 - e.width][k]; y = [690, 1230][k]; cv.paste(e, (x, y), e)
cv.save('cover.png')
yt = Image.new('RGB', (1280, 720)); a = face(C.get('top', 'b'), 640, 720); bb = face(C.get('bottom', 'f'), 640, 720); yt.paste(a, (0, 0)); yt.paste(bb, (640, 0))
dy = ImageDraw.Draw(yt, 'RGBA')
if not PLAIN:
    dy.rectangle([0, 520, 1280, 700], fill=(255, 208, 0, 255)); fy = ImageFont.truetype(ANT, 84)
    outlined(dy, (640, 610), ' '.join(t), fy if fy.getlength(' '.join(t)) < 1220 else ImageFont.truetype(ANT, 64), (255, 255, 255), sw=7)
yt.save('cover.jpg', quality=92)
# add it as the last 0.6 s of the final film
fin = f'{E["slug"]}-final.mp4'; base = f'{E["slug"]}-nocover.mp4'
if not os.path.exists(base): os.replace(fin, base)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', base], capture_output=True, text=True).stdout)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', base, '-loop', '1', '-t', '0.6', '-framerate', '24', '-i', 'cover.png', '-f', 'lavfi', '-t', '0.6', '-i', 'anullsrc=r=44100:cl=stereo',
                '-filter_complex', '[0:v]fps=24,format=yuv420p,setsar=1[a];[1:v]scale=1080:1920,format=yuv420p,setsar=1[b];[a][0:a][b][2:a]concat=n=2:v=1:a=1[v][au]',
                '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', fin], check=True)
print('COVER', W + '/cover.png', 'COVER_OFFSET_MS', int((dur + 0.3) * 1000), 'FILM', round(dur + 0.6, 2), 's')
