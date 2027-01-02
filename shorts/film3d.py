"""3D acting + rendering for one episode.  bvenv/bin/python film3d.py episodes/<slug>.json [preview]
Every shot becomes sh3/<id>.mp4 (1080x1920, 24 fps, drawn at 12 poses a second). Frames are kept in fr/<id>/, so it resumes after a stop.
"preview" draws one frame per shot into preview.jpg (about 15 s a shot): ALWAYS look at it before the full render."""
import sys, os, json, math, time, subprocess, hashlib, numpy as np, cv2
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import bpy, kit3d as K
from mathutils import Vector
E = json.load(open(sys.argv[1])); PRE = 'preview' in sys.argv; ONLY = [a for a in sys.argv[2:] if a != 'preview']; W = '/home/claude/work/' + E['slug']; os.chdir(W); os.makedirs('sh3', exist_ok=True)
CUE = json.load(open('cues3d.json')); SPEC = json.load(open(H + '/cast3d.json')); FP, OFF = 12, .12; RW, RH = 608, 1080; SPP = int(os.environ.get('SPP', 4))
VT = 2 * math.tan(math.radians(20))                              # visible height = VT * distance
KIT = hashlib.md5(open(H + '/kit3d.py', 'rb').read()).hexdigest()[:8]
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def wob(seed, t, per): r = np.random.default_rng(seed); a, b = r.uniform(0, 6.28, 2); return .6 * math.sin(2 * math.pi * t / per + a) + .4 * math.sin(2 * math.pi * t / per * 1.73 + b)
def speech(f, n):
    import soundfile as sf
    from scipy.signal import butter, sosfilt
    y, r = sf.read(f); B = lambda a, b: sosfilt(butter(2, [a, b], 'bp', fs=r, output='sos'), y)
    def env(q):
        w = int(r * .05); o = np.zeros(n)
        for k in range(n): c = int((k / FP + .03 - OFF) * r); a, b = max(0, c - w // 2), min(len(q), c + w // 2); o[k] = np.sqrt((q[a:b] ** 2).mean()) if b > a else 0
        return o
    e = env(B(220, 3200)); p = np.percentile(e[e > .004], 85); a = np.clip((e / p - .12) / .88, 0, 1.1) ** .85; lo, hi = env(B(250, 800)), env(B(1600, 3400)); w = hi / (lo + hi + 1e-4); w = np.clip((w - np.median(w[e > .01])) * 2.4, -.8, 1); return a, w
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); K._M.clear(); s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.samples = SPP; c.use_denoising = True; c.max_bounces = 2; c.seed = 7; c.use_animated_seed = False if hasattr(c, 'use_animated_seed') else None
    r = s.render; r.threads_mode = 'FIXED'; r.threads = os.cpu_count(); r.use_persistent_data = True; r.resolution_x, r.resolution_y = RW, RH; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 15
    v = s.view_settings; v.view_transform = 'AgX'; v.look = 'AgX - Medium High Contrast'; v.exposure = .35
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); s.collection.objects.link(cam); s.camera = cam; cam.data.sensor_fit = 'VERTICAL'; cam.data.angle = math.radians(40); return s, cam
def framing(sh, sc, chars):
    """cam: wide | two | close:<who> | med:<who> | at:x,y,z,width   -> camera place, look point"""
    cam = sh.get('cam', 'two'); az = math.radians(sh.get('az', 0))
    if cam.startswith('at:'): x, y, z, w = map(float, cam[3:].split(',')); t = Vector((x, y, z)); d = w / (VT * RW / RH); up = sh.get('high', .35)
    elif ':' in cam:
        k, w = cam.split(':'); c = chars[w]; q = c.sp.get('scale', 1); t = Vector(c.root.location) + Vector((0, 0, 1.38 * q)); d = (1.12 if k == 'close' else 1.55) * max(q, .85) / (VT * RW / RH); up = .10
        if not sh.get('az'): az = math.radians(math.degrees(c.root.rotation_euler.z) * .45)
    else:
        xs = [c.root.location.x for c in chars.values()] or [0]; ys = [c.root.location.y for c in chars.values()] or [0]; w = max(xs) - min(xs) + (.85 if cam == 'two' else 1.35); w = max(w, 1.5 if cam == 'two' else 2.0)
        top = max([1.38 * c.sp.get('scale', 1) for c in chars.values()] or [1.2]); t = Vector(((max(xs) + min(xs)) / 2, sum(ys) / len(ys), top - (.05 if cam == 'two' else .25))); d = w / (VT * RW / RH); up = .18
    p = t + Vector((math.sin(az) * d, -math.cos(az) * d, up)); return p, t, d
def shot(sh, sc, S, cam, chars, i):
    sid = sh['id']; n24 = CUE[sid]['n']; n = math.ceil(n24 / 2); key = hashlib.md5((json.dumps([sh, sc, n24, SPP, {w: SPEC[w] for w in sc.get('chars', {})}], sort_keys=True) + KIT).encode()).hexdigest()[:10]
    out = f'sh3/{sid}.mp4'; kf = f'sh3/{sid}.key'
    if not PRE and os.path.exists(out) and os.path.exists(kf) and open(kf).read() == key: return
    fd = f'fr/{sid}_{key}'; os.makedirs(fd, exist_ok=True); who = sh.get('who'); amp, wid = speech(f'vo/{sid}.wav', n) if who else (np.zeros(n), np.zeros(n))
    held = []
    for w, c in chars.items():
        x, y, rz = sc['chars'][w][:3]; c.root.location = (x, y, 0); c.root.rotation_euler = (0, 0, math.radians(rz))
    vis = sh.get('show', list(chars))
    for w, c in chars.items():
        for o in c.objs: o.hide_render = w not in vis
    for w, spec in sh.get('hold', {}).items():                       # {"mian": "jar"} both hands, {"mian": "phone:r"} right hand
        kind, _, side = spec.partition(':'); o = K.prop(kind); held += [o] + list(o.children_recursive)
        if side: h = chars[w].arm[1 if side == 'r' else 0][2]; o.parent = h; o.location = (0, -.045, -.05); o.rotation_euler = (math.radians(180 if kind in ('phone', 'cup', 'spoon') else 0), 0, 0)
        elif kind == 'pump': o.parent = chars[w].torso; o.location = (0, -.37, -.385)
        else: o.parent = chars[w].torso; o.location = (0, -.36, {'glass': .44, 'money': .50, 'wheel': .50, 'gamla': .36, 'dabba': .45, 'khussa': .48, 'khussak': .48, 'calh': .50}.get(kind, .30))
        if kind in ('khussa', 'khussak'): o.scale = (1.25,) * 3
        if kind == 'money' and not side: o.rotation_euler = (math.radians(50), 0, 0); o.location.y = -.385    # fan of notes tilted to us, pose 'glass'
    p, t, d = framing(sh, sc, {k: v for k, v in chars.items() if k in vis}); cam.location = p; cam.rotation_euler = (t - p).to_track_quat('-Z', 'Y').to_euler(); cam.data.shift_y = -.12 if ':' in sh.get('cam', 'two') and not sh['cam'].startswith('at:') else (-.12 if not sh.get('cam', 'two').startswith('at:') else 0)
    cam.data.dof.use_dof = sh.get('cam', '').startswith(('close', 'med')); cam.data.dof.focus_distance = d - .2; cam.data.dof.aperture_fstop = 1.6
    rg = np.random.default_rng(900 + i); bl = {}
    for w in chars:
        b = np.zeros(n); k = int(rg.integers(4, 16))
        while k < n - 2: b[k] = 1; b[k + 1] = .5; k += int(rg.integers(20, 42))
        bl[w] = b
    def pose_at(f):
        T = f / FP
        for q, (w, c) in enumerate(chars.items()):
            talk = w == who; a = float(amp[f]) if talk else 0; slow = float(amp[max(0, f - 2):f + 3].mean()) if talk else 0; sd = 31 * q + i * 7
            mood = sh.get('moods', {}).get(w) or (sh['mood'] if talk or not who else 'calm'); M = K.MOOD.get(mood, K.MOOD['calm']); g = float(ss(T / .3)); g2 = float(ss((T - .15) / .5))
            wk = sh.get('walk', {}).get(w); x, y, rz = sc['chars'][w][:3]; lift = 0
            if wk:
                u = float(np.clip(f / max(1, n - 1), 0, 1)); x, y = wk[0] + (wk[2] - wk[0]) * u, wk[1] + (wk[3] - wk[1]) * u; ph = T * 2 * math.pi * 1.7; lift = .025 * abs(math.sin(ph))
                for j, l in enumerate(c.legs): l.rotation_euler.x = .5 * math.sin(ph + j * math.pi)
                if abs(wk[2] - wk[0]) + abs(wk[3] - wk[1]) > .05: rz = math.degrees(math.atan2(wk[2] - wk[0], -(wk[3] - wk[1])))
            else:
                for l in c.legs: l.rotation_euler.x = 0
            if mood == 'party': lift += .045 * abs(math.sin(T * 2 * math.pi * 1.5)) * g
            if mood == 'shock': lift += .05 * math.sin(math.pi * min(1, T / .28)) if T < .28 else 0
            c.root.location = (x, y, lift); c.root.rotation_euler.z = math.radians(rz + 360 * sh.get('spin', {}).get(w, 0) * float(ss((f / max(1, n - 1) - .04) / .72)) + 2.0 * wob(sd, T, 3.1)); eff = .012 * math.sin(T * 60) if sh.get('effort') == w else 0
            c.torso.rotation_euler = (math.radians(2.5 * wob(sd + 1, T, 2.7) + 4 * slow + (7 if mood == 'sad' else -4 if mood in ('punch', 'party') else 0) * g) + eff, math.radians(2.0 * wob(sd + 2, T, 3.6)) + eff, 0)
            c.torso.scale = (1 + .006 * math.sin(T * 1.9 + q), 1 + .010 * math.sin(T * 1.9 + q), 1)
            # who is looked at: the speaker looks at the listener (and partly at us), listeners look at the speaker
            foc = sh.get('look', {}).get(w); tgt = None
            if foc == 'cam': tgt = p
            elif isinstance(foc, str) and foc in chars: tgt = Vector(chars[foc].root.location) + Vector((0, 0, 1.4 * chars[foc].sp.get('scale', 1)))
            elif isinstance(foc, list): tgt = Vector(foc)
            elif not talk and who in chars and who in vis: tgt = (Vector(chars[who].root.location) + Vector((0, 0, 1.4 * chars[who].sp.get('scale', 1)))).lerp(p, .16)
            else:
                ot = [v for k2, v in chars.items() if k2 != w and k2 in vis]; tgt = p.copy() if not ot else (Vector(ot[0].root.location) + Vector((0, 0, 1.4 * ot[0].sp.get('scale', 1)))).lerp(p, .30 if 'close' not in sh.get('cam', '') else .55)
            v = tgt - (Vector((x, y, 1.4 * c.sp.get('scale', 1)))); yaw = (math.degrees(math.atan2(v.x, -v.y)) - rz + 180) % 360 - 180; pit = math.degrees(math.atan2(-v.z, math.hypot(v.x, v.y))); hy = max(-46, min(46, yaw)) * .62; gx = max(-1, min(1, (yaw - hy) / 30)); 
            if mood == 'sneaky': gx = .9 * (1 if math.sin(T * 2.6) > 0 else -1) * g2
            shk = 9 * math.sin(T * 2 * math.pi * 1.9) * float(ss((T - .2) / .2) * ss((1.5 - T) / .3)) if mood == 'angry' else 0
            c.headp.rotation_euler = (math.radians(max(-22, min(24, pit)) * .7 + 3.0 * wob(sd + 3, T, 2.2) + (5 * (a - .35) if talk else 0) + (10 if mood == 'sad' else -6 if mood in ('punch', 'party') else 0) * g + (6 * math.sin(T * 2 * math.pi * 1.4) * float(ss((T - .3) / .2) * ss((1.6 - T) / .3)) if mood == 'calm' and not talk else 0)), math.radians((9 if mood in ('innocent', 'sneaky') else 3) * wob(sd + 4, T, 3.3) + (8 * g2 if mood == 'innocent' else 0)), math.radians(hy + shk + 3 * wob(sd + 5, T, 2.9)))
            sm, br, b1, ti, sq = [z * g for z in M]; c.face(min(1.05, a * 1.0) if talk else (.55 * g if mood == 'shock' else .5 if mood == 'party' else 0), float(wid[f]) if talk else 0, sm * (1 if not talk else .75), float(bl[w][f]), (gx, max(-.5, min(.5, -pit / 45))), br + .25 * (slow - .3) * (1 if talk else 0), b1, ti, sq)
            po = sh.get('pose', {}).get(w) or sc.get('pose', {}).get(w) or ('down' if not talk else {'shock': 'cheeks', 'party': 'cheer', 'sad': 'heart', 'angry': 'hips', 'innocent': 'open', 'punch': 'point'}.get(mood, 'open')); A = K.POSE[po]; D = K.POSE['down']
            for j in (0, 1):
                tg = Vector(D[j]).lerp(Vector(A[j]), 1 if po in ('lift', 'knead', 'push', 'carry', 'hold', 'glass', 'drive', 'pump') else .35 + .65 * float(ss(T / .35))); m = (.055 if talk else .012) * (0 if w in sh.get('hold', {}) and ':' not in sh['hold'][w] else 1) * (1 if po != 'down' or not talk else .5)
                tg += Vector((wob(sd + 9 + j, T, .9) * m, wob(sd + 11 + j, T, 1.1) * m, (wob(sd + 13 + j, T, .75) * .6 + (slow - .3) * 1.1) * m)) + Vector((eff, 0, eff * .6)); 
                if po == 'knead': k = math.sin(T * 2 * math.pi * 1.25 + j * math.pi); tg += Vector((0, -.025 * k, .045 * k))      # two fists working in turn
                if po == 'pump':                                     # both hands go up and down together with the handle of the held pump
                    tg.z = .425 + .075 * math.sin(T * 2 * math.pi * 1.15)
                    for q2 in held:
                        if q2.name.startswith('pumph') and q2.parent and q2.parent.parent == c.torso: q2.location.z = tg.z + .385 - .025
                c.hand(j, tg)
    def bbox():
        from bpy_extras.object_utils import world_to_camera_view as wc
        bpy.context.view_layer.update(); X = []; Y = []
        for w in vis:
            if w not in chars: continue
            for o in chars[w].objs:
                if o.type in ('MESH', 'CURVE'):
                    for b in o.bound_box: q = wc(S, cam, o.matrix_world @ Vector(b)); X.append(q.x); Y.append(q.y)
        return (max(0, min(X) - .03), min(1, max(X) + .03), max(0, min(Y) - .03), min(1, max(Y) + .02)) if X else (0, .1, 0, .1)
    R = S.render
    if PRE:
        f = min(n - 1, int(np.argmax(amp)) if who else n // 2); pose_at(f); R.use_border = False; R.filepath = f'{W}/{fd}/pre.png'; bpy.ops.render.render(write_still=True); im = cv2.imread(R.filepath); cv2.putText(im, sid, (12, 50), 0, 1.4, (255, 255, 255), 3)
        [bpy.data.objects.remove(o, do_unlink=True) for o in held]; return im
    pose_at(0); b0 = bbox(); base = None; t0 = time.time()      # b0: where the people stand in the first frame (must be redrawn too, or they leave a ghost)
    for f in range(n):
        fn = f'{fd}/{f:04d}.png'
        if os.path.exists(fn) and base is None and f == 0: base = cv2.imread(fn)
        if os.path.exists(fn): continue
        if not vis or not chars:
            if f: os.link(f'{fd}/0000.png', fn); continue
        pose_at(f); R.use_border = False
        if base is not None:
            x0, x1, y0, y1 = bbox(); x0, x1, y0, y1 = min(x0, b0[0]), max(x1, b0[1]), min(y0, b0[2]), max(y1, b0[3]); R.use_border = True; R.use_crop_to_border = True; R.border_min_x, R.border_max_x, R.border_min_y, R.border_max_y = x0, x1, y0, y1
        R.filepath = f'{W}/{fd}/tmp.png'; bpy.ops.render.render(write_still=True); im = cv2.imread(R.filepath)
        if base is None: base = im
        elif im.shape[:2] != base.shape[:2]:
            h, w = im.shape[:2]; X0 = min(RW - w, int(round(x0 * RW))); Y0 = max(0, min(RH - h, RH - int(round(y0 * RH)) - h)); m = np.zeros((h, w), np.float32); B = 10; m[(0 if Y0 == 0 else B):(h if Y0 + h >= RH else h - B), (0 if X0 == 0 else B):(w if X0 + w >= RW else w - B)] = 1; m = cv2.blur(m, (9, 9))[..., None]
            q = base.copy(); q[Y0:Y0 + h, X0:X0 + w] = (im * m + q[Y0:Y0 + h, X0:X0 + w] * (1 - m) + .5).astype(np.uint8); im = q
        cv2.imwrite(f'{fd}/w.png', im); os.replace(f'{fd}/w.png', fn)
    for o in held: bpy.data.objects.remove(o, do_unlink=True)
    tmp = f'sh3/{sid}.tmp.mp4'; pr = subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p {tmp}'.split(), stdin=subprocess.PIPE); s0 = 1080 / RW; zi = i % 2 == 0
    for k in range(n24):
        if k % 2 == 0: im = cv2.imread(f'{fd}/{k // 2:04d}.png')
        u = k / max(1, n24 - 1); z = s0 * (1.004 + .045 * (u if zi else 1 - u)); fx, fy = RW / 2, RH * .40; M = np.float32([[z, 0, 540 - z * fx], [0, z, 768 - z * fy]]); o = cv2.warpAffine(im, M, (1080, 1920), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE); o = cv2.addWeighted(o, 1.28, cv2.GaussianBlur(o, (0, 0), 1.6), -.28, 0); pr.stdin.write(cv2.cvtColor(o, cv2.COLOR_BGR2RGB).tobytes())
    pr.stdin.close(); assert pr.wait() == 0; os.replace(tmp, out); open(kf, 'w').write(key); print(f'SHOT {sid} {n} frames {time.time() - t0:.0f} s', flush=True)
P = {}
for name, sc in E['scenes'].items():
    L = [(i, s) for i, s in enumerate(E['shots']) if s['scene'] == name and (not ONLY or s['id'] in ONLY)]
    if not L: continue
    S, cam = reset(); K.SETS[sc['set']](sc.get('night', False))
    if sc.get('dim'):                                            # power cut: "dim": .45 lowers all lamps of the set (props such as the candle keep their light)
        for l in bpy.data.lights: l.energy *= sc['dim']
        for w in bpy.data.worlds:
            for q in (w.node_tree.nodes if w.node_tree else []):
                if q.type == 'BACKGROUND': q.inputs['Strength'].default_value *= sc['dim']
    for l in bpy.data.objects:
        if l.type == 'LIGHT': l.visible_camera = False
    for q in sc.get('props', []): o = K.prop(q[0]); o.location = q[1]; o.rotation_euler.z = math.radians(q[2] if len(q) > 2 else 0)
    chars = {}
    for w in sc.get('chars', {}):
        b4 = set(bpy.data.objects); chars[w] = K.Char(w, SPEC[w]); chars[w].objs = [o for o in bpy.data.objects if o not in b4]
    for i, s in L:
        r = shot(s, sc, S, cam, chars, i)
        if PRE: P[s['id']] = r; print('preview', s['id'], flush=True)
if PRE:
    I = [cv2.resize(P[s['id']], (304, 540), interpolation=cv2.INTER_AREA) for s in E['shots'] if s['id'] in P]; c = min(6, len(I)); I += [np.zeros_like(I[0])] * (-len(I) % c); cv2.imwrite('preview.jpg', np.concatenate([np.concatenate(I[k:k + c], 1) for k in range(0, len(I), c)]), [1, 90]); print('LOOK AT', W + '/preview.jpg')
else: print('FILM3D OK', flush=True)
