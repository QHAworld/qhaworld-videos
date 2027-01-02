"""QHA World 3D cast + sets for Blender (bpy).  Original characters, same look as "Imandari ka Inam":
big round heads, big eyes, sculpted hair, full clothes, real sets, mouths that follow the voice.
Units: metres. A character faces -Y, x to its left/right, z up. Head features are laid on the head ellipsoid."""
import bpy, bmesh, math, random, numpy as np
from mathutils import Vector, Matrix, Euler
R3 = (.285, .265, .29)                       # head ellipsoid
def surf(x, z, off=0.):                      # y of the face surface at x,z
    q = 1 - (x / R3[0]) ** 2 - (z / R3[2]) ** 2
    return -R3[1] * math.sqrt(max(q, .02)) - off
_M = {}
def mat(name, col, rough=.55, sheen=0., metal=0., emit=0., noise=0., scale=30., col2=None, wave=None, coat=0.):
    if name in _M: return _M[name]
    m = bpy.data.materials.new(name)
    if m.node_tree is None: m.use_nodes = True
    n = m.node_tree.nodes; l = m.node_tree.links; b = n.get('Principled BSDF')
    c = lambda h: tuple((int(h[i:i + 2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,) if isinstance(h, str) else tuple(h) + (1,)
    b.inputs['Base Color'].default_value = c(col); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    if coat: b.inputs['Coat Weight'].default_value = coat
    if emit: b.inputs['Emission Color'].default_value = c(col); b.inputs['Emission Strength'].default_value = emit
    if col2:
        t = n.new('ShaderNodeTexWave' if wave else 'ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale
        co = n.new('ShaderNodeTexCoord'); l.new(co.outputs['Object'], t.inputs['Vector'])
        if wave: t.bands_direction = wave; t.inputs['Distortion'].default_value = 2.
        r = n.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = c(col); r.color_ramp.elements[1].color = c(col2)
        r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65
        l.new(t.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Base Color'])
    if noise:
        t = n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value = scale; u = n.new('ShaderNodeBump'); u.inputs['Strength'].default_value = noise
        u.inputs['Distance'].default_value = .02; l.new(t.outputs[0], u.inputs['Height']); l.new(u.outputs[0], b.inputs['Normal'])
    _M[name] = m; return m
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o
def empty(name, parent=None, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); o.location = loc; return link(o, parent)
def mesh(name, V, F, m, parent=None, loc=(0, 0, 0), smooth=True, sub=0, solid=0.):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in V], [], F); me.update()
    o = bpy.data.objects.new(name, me); o.location = loc
    for x in (m if isinstance(m, (list, tuple)) else [m]): me.materials.append(x)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if solid: s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = solid; s.offset = 0
    if sub: s = o.modifiers.new('d', 'SUBSURF'); s.levels = s.render_levels = sub
    return link(o, parent)
def grid(rings, close=True, caps=True):      # rings: list of equal-length point lists
    n = len(rings[0]); V = [p for r in rings for p in r]; F = []
    for i in range(len(rings) - 1):
        for j in range(n if close else n - 1): k = (j + 1) % n; F.append((i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j))
    if caps and close: F.append(tuple(range(n))[::-1]); F.append(tuple((len(rings) - 1) * n + j for j in range(n)))
    return V, F
def lathe(name, prof, m, parent=None, loc=(0, 0, 0), n=32, sub=1, caps=True, solid=0., fold=0., k=9):   # prof [(z, rx, ry[, y])]; fold = cloth folds growing to the hem
    R = []
    for i, p in enumerate(prof):
        z, rx, ry = p[:3]; y0 = p[3] if len(p) > 3 else 0; f = fold * i / (len(prof) - 1)
        R.append([((rx * (1 + f * math.sin(k * a))) * math.cos(a), y0 + (ry * (1 + f * math.sin(k * a))) * math.sin(a), z) for a in (2 * math.pi * j / n for j in range(n))])
    if prof[0][0] > prof[-1][0]: R = R[::-1]
    V, F = grid(R, True, caps); return mesh(name, V, F, m, parent, loc, sub=sub, solid=solid)
def ball(name, r, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), seg=32):
    if not isinstance(r, (tuple, list)): r = (r, r, r)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2 + 4, radius=1); bmesh.ops.scale(bm, vec=r, verts=bm.verts)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me); o.location = loc; o.rotation_euler = rot; return link(o, parent)
def box(name, size, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), bev=.012):
    x, y, z = [s / 2 for s in size]; V = [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    o = mesh(name, V, F, m, parent, loc, smooth=False); o.rotation_euler = rot
    if bev: b = o.modifiers.new('b', 'BEVEL'); b.width = bev; b.segments = 3
    return o
def cyl(name, r, h, m, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), r2=None, bev=.008, n=40):
    r2 = r if r2 is None else r2; b = min(bev, r * .4, h * .3)
    P = [(-h / 2, r - b, r - b), (-h / 2 + b, r, r), (h / 2 - b, r2, r2), (h / 2, max(r2 - b, .001), max(r2 - b, .001))]
    o = lathe(name, P, m, parent, loc, n=n, sub=0); o.rotation_euler = rot; return o
def tubes(name, paths, m, r, parent=None, loc=(0, 0, 0)):        # paths: [[(x,y,z,radius factor)...]...]
    c = bpy.data.curves.new(name, 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 2; c.resolution_u = 4; c.use_fill_caps = True
    for p in paths:
        s = c.splines.new('NURBS'); s.points.add(len(p) - 1); s.use_endpoint_u = True; s.order_u = min(4, len(p))
        for q, v in zip(s.points, p): q.co = (*v[:3], 1); q.radius = v[3] if len(v) > 3 else 1
    c.materials.append(m); o = bpy.data.objects.new(name, c); o.location = loc; return link(o, parent)
def capsule(name, L, r1, r2, m, parent=None):                    # hangs down -Z from the origin
    P = [(r1 * .95, .001, .001)] + [(r1 * math.sin(a), r1 * math.cos(a), r1 * math.cos(a)) for a in (1.2, .8, .4, 0)]
    P += [(-L * t, r1 + (r2 - r1) * t, r1 + (r2 - r1) * t) for t in (.33, .66, 1)] + [(-L - r2 * math.sin(a), r2 * math.cos(a), r2 * math.cos(a)) for a in (.4, .8, 1.2)] + [(-L - r2 * .95, .001, .001)]
    return lathe(name, P, m, parent, n=24, sub=0)

HAIR = {'black': ('#17110e', '#2c1f18'), 'brown': ('#2e1a10', '#5a3520'), 'white': ('#d9d6d0', '#f6f4f0'), 'grey': ('#6d6a68', '#9a9794')}
class Char:
    """spec keys: skin, cloth, cloth2, hair (colour), style short|curly|bald|none, moustache 0-2, beard 0-1, scarf (colour), cap (colour),
    vest (colour), uniform (bool: trousers + belt), belly 0-1, scale, glasses, earrings"""
    def __init__(s, name, sp):
        s.name = name; s.sp = sp; rg = random.Random(name); P = name + '_'
        s.root = empty(P + 'root'); s.root.scale = (sp.get('scale', 1),) * 3; s.torso = empty(P + 'torso', s.root, (0, 0, .42)); s.neck = empty(P + 'neck', s.torso, (0, 0, .69)); s.headp = empty(P + 'head', s.neck, (0, -.01, .27))
        skin = mat(P + 'skin', sp['skin'], .48, coat=.08); cloth = mat(P + 'cloth', sp['cloth'], .85, .4, noise=.25, scale=260); cl2 = mat(P + 'cl2', sp.get('cloth2', sp['cloth']), .85, .3, noise=.25, scale=260)
        s._head(P, skin, sp, rg); s._body(P, skin, cloth, cl2, sp); s._pose = {}
    def _head(s, P, skin, sp, rg):
        H = s.headp; ball(P + 'skull', R3, skin, H, seg=56)
        for k in (-1, 1): ball(P + 'ear', (.035, .05, .068), skin, H, (k * .283, .015, -.01), (0, k * .15, 0)); ball(P + 'cheek', (.055, .03, .042), mat(P + 'blush', sp.get('blush', sp['skin']), .6), H, (k * .158, surf(k * .158, -.08) + .0265, -.08))
        ball(P + 'nose', (.040, .042, .034) if not sp.get('bignose') else (.056, .055, .045), skin, H, (0, surf(0, -.045) - .012, -.045))
        ball(P + 'neckm', (.085, .08, .12), skin, s.neck, (0, 0, .02))
        W, I, K = mat('eyewhite', '#f7f5f0', .12, coat=.6), mat(P + 'iris', sp.get('eye', '#3d2212'), .15, coat=.6), mat('pupil', '#050404', .1, coat=.8)
        s.eyes = []; s.lids = []; s.low = []; r = .083
        for k in (-1, 1):
            c = (k * .102, surf(.102, .045) + .047, .045); o = empty(P + 'eye', H, c); V = []; F = []; mi = []; n = 40; T = [0] + [math.radians(x) for x in (4, 8, 12, 15, 15.3, 20, 25, 29, 29.4, 36, 50, 70, 90, 110, 130, 150, 170)]
            for t in T[1:]: V += [(r * math.sin(t) * math.cos(a), -r * math.cos(t), r * math.sin(t) * math.sin(a)) for a in (2 * math.pi * j / n for j in range(n))]
            for i in range(len(T) - 2):
                for j in range(n): F.append((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j)); mi.append(2 if T[i + 2] <= math.radians(15.1) else 1 if T[i + 2] <= math.radians(29.1) else 0)
            F.append(tuple(range(n))[::-1]); mi.append(2); e = mesh(P + 'eyeb', V, F, [W, I, K], o); e.data.polygons.foreach_set('material_index', mi)
            ball(P + 'glint', (.011, .0028, .011), mat('glint', '#ffffff', .3, emit=1.5), o, (-.022, -r * .945, .026), (-.30, 0, -.27), seg=16); s.eyes.append(o)
            for up, L in ((1, s.lids), (0, s.low)):          # half shells turning about X
                q = r * 1.045; Rr = [[(q * math.sin(t) * math.cos(a), -q * math.sin(t) * math.sin(a), q * math.cos(t)) for a in (math.pi * (j / 24 * 1.3 - .15) for j in range(25))] for t in (math.radians(2 + 88 * i / 14) for i in range(15))]
                V, F = grid(Rr, False, False); d = mesh(P + 'lid', V, F, skin, H, c, solid=.006); d['up'] = up; L.append(d)
                if up and sp.get('lash'): tubes(P + 'lash', [[(q * 1.02 * math.cos(a), -q * 1.02 * math.sin(a), 0, .6 + .5 * math.sin(a)) for a in (math.pi * j / 12 for j in range(13))]], mat('lash', '#0c0806', .5), .0052, d)
        hc = HAIR.get(sp.get('hair', 'black'), HAIR['black']); hm = mat(P + 'hair', hc[0], .62, col2=hc[1], scale=14); s.brows = []
        for k in (-1, 1):
            o = empty(P + 'brow', H, (k * .105, 0, .165)); w = sp.get('browr', .0115); s.brows.append(o)
            tubes(P + 'browm', [[(x, surf(k * .105 + x, .165 + z, .006), z, f) for x, z, f in [(-k * .058, -.008, .8), (-k * .03, .010, 1.15), (0, .017, 1.2), (k * .03, .012, .95), (k * .058, -.006, .4)]]], hm, w, o)
        s._mouth(P, H, sp)
        def dirp(th, az, f): return Vector((R3[0] * f * math.sin(th) * math.sin(az), -R3[1] * f * math.sin(th) * math.cos(az), R3[2] * f * math.cos(th)))
        def line(az): c = math.cos(az); return math.radians(sp.get('hairline', 47)) + math.radians(74) * (1 - c) / 2 + (math.radians(10) * max(0, math.sin(abs(az) * 2)) if abs(az) < 1.6 else 0)   # hairline: front high, back low
        st = sp.get('style', 'short')
        if st in ('short', 'curly') and not sp.get('scarf'):
            Rr = [[dirp(line(a) * t * .97, a, 1.035) for a in (2 * math.pi * j / 48 for j in range(48))] for t in [.02] + [i / 10 for i in range(1, 11)]]; V, F = grid(Rr, True, True); mesh(P + 'scalp', V, F, hm, H, sub=1)
            pa = []; whorl = .35
            for i in range(560 if st == 'short' else 520):
                a = rg.uniform(-math.pi, math.pi); L = line(a); t0 = L * math.sqrt(rg.uniform(.0, .85)); t1 = min(L * rg.uniform(1.0, 1.10), t0 + rg.uniform(.45, .8)); sw = rg.uniform(.15, .45) * (1 if sp.get('part', 1) > 0 else -1); lift = rg.uniform(1.05, 1.13); p = []
                for j in range(6):
                    u = j / 5; th = t0 + (t1 - t0) * u; az = a + sw * u * (.4 + math.sin(th)); f = 1.03 + (lift - 1.03) * math.sin(math.pi * min(1, u * .9 + .1))
                    if st == 'curly': f += .035 * math.sin(u * 13 + i); az += .10 * math.cos(u * 13 + i) / max(.4, math.sin(th))
                    p.append((*dirp(th, az, f), (.5 + .7 * math.sin(math.pi * (u * .85 + .12)))))
                pa.append(p)
            tubes(P + 'strands', pa, hm, .0125 if st == 'short' else .017, H)
        if st == 'bald' :
            pa = [[(*dirp(math.radians(t), az * k, 1.02), 1 - .5 * u) for u, t in enumerate((74, 86, 98))] for k in (-1, 1) for az in np.linspace(1.45, 3.1, 34)]; tubes(P + 'side', [[(*q[:3], 1 - .3 * i) for i, q in enumerate(p)] for p in pa], hm, .013, H)
        b = sp.get('beard', 0)
        if b:
            pa = []
            for i in range(1500):
                a = rg.uniform(-1.62, 1.62); lo = math.radians(100 if abs(a) > 1.0 else 128 - 0 * abs(a)); th = rg.uniform(lo, math.radians(158)); q = dirp(th, a, 1.0)
                if abs(q.x) < .098 and q.z > -.215 and q.y < 0: continue
                L = b * rg.uniform(.35, .75); d = Vector((q.x * .5, -abs(q.y) * .25 - .02, -.35)).normalized(); pa.append([(*q, 1), (*(q + d * .05 * L + q.normalized() * .018), .9), (*(q + d * .12 * L + q.normalized() * .012), .25)])
            tubes(P + 'beard', pa, hm, .0058, H)
            V, F = grid([[dirp(math.radians(t), a, 1.012) for a in np.linspace(-1.6, 1.6, 40)] for t in np.linspace(134, 160, 8)], False, False); mesh(P + 'beardb', V, F, hm, H)
        mo = sp.get('moustache', 0)
        if mo:
            pa = []
            for k in (-1, 1):
                for i in range(9):
                    h = i / 8; pa.append([(k * x * (1 if mo == 1 else 1.35), surf(k * x * (1 if mo == 1 else 1.35), z, .010 + .012 * (1 - abs(h - .5))), z, f) for x, z, f in [(.006, -.088 - .020 * h, .9), (.035, -.090 - .022 * h, 1.2), (.066, -.103 - .016 * h, 1.0), (.092, -.108 - .004 * h + (.022 if mo == 2 else -.008), .35)]])
            tubes(P + 'mo', pa, hm, .0072 if mo == 1 else .0088, H)
        if sp.get('scarf'):
            sm = mat(P + 'scarf', sp['scarf'], .8, .5, noise=.3, scale=180); n = 48; Rr = []
            for i in range(17):                               # pole at -Y: a clean oval opening for the face
                t = math.radians(48 + 124 * (i / 16)); ring = []
                for j in range(n):
                    a = 2 * math.pi * j / n; f = 1.09 + .035 * min(1, i / 4) + .012 * math.sin(7 * a + i * .5) * min(1, i / 5); ex = 1 + (.10 if math.sin(a) < 0 else -.06) * math.sin(a) ** 2 * (1 - i / 16)
                    tt = t * ex; ring.append((R3[0] * f * math.sin(tt) * math.cos(a), -R3[1] * f * math.cos(tt) - (.02 if i == 0 else 0), R3[2] * f * math.sin(tt) * math.sin(a)))
                Rr.append(ring)
            V, F = grid(Rr, True, False); mesh(P + 'scarfh', V, F, sm, H, sub=1, solid=.014)
            lathe(P + 'drape', [(.97, .16, .15, .01), (.905, .225, .195, .003), (.83, .262, .222), (.74, .282, .240), (.60, .30, .25), (.46, .315, .265), (.34, .325, .275)], sm, s.torso, n=64, sub=1, caps=False, solid=.012, fold=.07, k=11).location.z = -.28
        if sp.get('cap'):
            cm = mat(P + 'cap', sp['cap'], .8, .3, noise=.5, scale=120); o = lathe(P + 'capm', [(.105, .283, .268), (.15, .285, .270), (.24, .262, .248), (.285, .235, .222), (.305, .16, .15), (.310, .01, .01)], cm, H, (0, .012, sp.get('capz', 0)), sub=2); o.rotation_euler.x = -sp.get('captilt', .10)
        if sp.get('pagg'):                                      # far too big wedding turban wound from a flowered window curtain (colour pagg, flowers pagg2), its end hangs in front of the shoulder with the brass curtain rings on it
            T = empty(P + 'pagg', H, (0, .015, .035)); T.rotation_euler.x = -.20; Y = mat('pagg', sp['pagg'], .8, .4, noise=.35, scale=90); F2 = mat('paggfl', sp['pagg2'], .8); W2 = mat('paggwh', '#fff6e0', .8); G = mat('gold', '#e8b23a', .25, metal=1)
            ball(P + 'pgc', (.300, .285, .215), Y, T, (0, 0, .285)); pa = []; N = 8
            def rad(i): return .262 + .085 * math.sin(math.pi * (i + 1.2) / (N + 1.0))
            for i in range(N):
                z = .125 + .048 * i; r = rad(i) if i < 6 else (.235, .135)[i - 6]; tl = (.16, -.13, .11, -.15, .12, -.10, .05, 0)[i]
                pa.append([(r * math.cos(a), r * .95 * math.sin(a), z + r * tl * math.cos(a) + .006 * math.sin(3 * a + i), 1 + .10 * math.sin(2 * a + i * 1.7)) for a in (2 * math.pi * j / 40 for j in range(42))])
            tubes(P + 'pgb', pa, Y, .046, T); fl = []; ce = []
            def flower(c, nrm, q=1.):
                nrm = nrm.normalized(); u = nrm.cross(Vector((0, 0, 1))).normalized(); v = nrm.cross(u); ce.append([(*(c + nrm * .004), 1), (*(c + nrm * .009), .9)])
                for k in range(5): a = k * 1.2566; d = (u * math.cos(a) + v * math.sin(a)) * q; fl.append([(*(c + d * .008), .6), (*(c + d * .021), 1.2), (*(c + d * .032), .6)])
            for i in range(6):
                z = .125 + .048 * i; r = rad(i) + .044; tl = (.16, -.13, .11, -.15, .12, -.10)[i]
                for j in range(9): a = 2 * math.pi * (j + .5 * (i % 2)) / 9; flower(Vector((r * math.cos(a), r * .95 * math.sin(a), z + r * tl * math.cos(a))), Vector((math.cos(a), math.sin(a), 0)))
            fan = [[(x * (.25 + .75 * w), -.02 + .020 * math.sin(x * 62) * w, .46 + .24 * w - .25 * x * x * w) for x in np.linspace(-.17, .17, 40)] for w in np.linspace(0, 1, 9)]; V, F = grid(fan, False, False); mesh(P + 'pgf', V, F, Y, T, sub=1, solid=.010)      # the fan on top
            tail = [[(.270 + .045 * w + x * (.7 + .3 * w), -.175 - .035 * math.sin(math.pi * w) + .012 * math.sin(x * 75), .17 - .66 * w) for x in np.linspace(-.075, .075, 26)] for w in np.linspace(0, 1, 14)]; V, F = grid(tail, False, False); mesh(P + 'pgt', V, F, Y, H, sub=1, solid=.010)
            M4 = T.matrix_basis.inverted()
            for w in (.22, .44, .66, .86): flower(M4 @ Vector((.270 + .045 * w + .02 * (1 if w in (.22, .66) else -1), -.200 - .035 * math.sin(math.pi * w), .17 - .66 * w)), Vector((0, -1, 0)), 1.15)
            tubes(P + 'pgfl', fl, F2, .013, T); tubes(P + 'pgce', ce, W2, .010, T)
            tubes(P + 'pgr', [[(.315 + x + .030 * math.cos(a), -.185, -.518 + .030 * math.sin(a), 1) for a in (2 * math.pi * j / 20 for j in range(22))] for x in (-.062, 0, .062)], G, .0065, H)
        if sp.get('earrings'):
            for k in (-1, 1): ball(P + 'er', (.016, .016, .030), mat('gold', '#e8b23a', .25, metal=1), H, (k * .285, -.02, -.10), seg=16)
        if sp.get('glasses'):
            g = mat('frame', '#1b1b1e', .3)
            for k in (-1, 1): tubes(P + 'gl', [[(k * .105 + .085 * math.cos(a), surf(.105, .045) - .062, .045 + .078 * math.sin(a), 1) for a in (2 * math.pi * j / 20 for j in range(22))]], g, .006, H)
            tubes(P + 'gb', [[(-.022, surf(0, .05) - .05, .06, 1), (0, surf(0, .05) - .055, .066, 1), (.022, surf(0, .05) - .05, .06, 1)]], g, .006, H)
    def _mouth(s, P, H, sp):
        zc = -.142; N = 40; W = .070
        def shape(op, wide, smile, kind):
            V = []; w = W * (1 + .22 * wide); h = .0045 + .058 * op
            def pt(x, z, off): z2 = zc + z + smile * .030 * ((x / W) ** 2 - .35); return (x, surf(x, z2, off), z2)
            if kind == 'lips':
                for i in range(N):
                    a = 2 * math.pi * i / N; x = w * math.cos(a); up = math.sin(a) > 0; z = (h * .45 if up else h) * math.sin(a); r = (.0085 if up else .0105) * (.55 + .45 * abs(math.sin(a)))
                    for j in range(8): b = 2 * math.pi * j / 8; V.append(pt(x + r * math.cos(b) * math.cos(a), z + r * math.cos(b) * (math.sin(a) or .01), .004 + r * .9 * math.sin(b)))
            else:
                k = {'in': (1, 1, -.0, .0020), 'teeth': (.72, .36, .30, .0034), 'tongue': (.55, .42, -.52, .0032)}[kind]
                for i in range(9):
                    t = i / 8
                    for j in range(N): a = 2 * math.pi * j / N; x = w * k[0] * t * math.cos(a); zz = math.sin(a) * t; z = (h * .45 if zz > 0 else h) * zz * k[1] + h * k[2] * (.45 if k[2] > 0 else 1); V.append(pt(x, z, k[3]))
            return V
        F1 = [(i * 8 + j, i * 8 + (j + 1) % 8, ((i + 1) % N) * 8 + (j + 1) % 8, ((i + 1) % N) * 8 + j) for i in range(N) for j in range(8)]
        F2 = [(i * N + j, (i + 1) * N + j, (i + 1) * N + (j + 1) % N, i * N + (j + 1) % N) for i in range(8) for j in range(N)]; s.mk = []
        for kind, F, m in (('in', F2, mat('mouthin', '#2a0a0c', .6)), ('tongue', F2, mat('tongue', '#b8474c', .4)), ('teeth', F2, mat('teeth', '#f4f0e6', .25)), ('lips', F1, mat(P + 'lips', sp.get('lips', '#a85a4a'), .4))):
            o = mesh(P + kind, shape(0, 0, 0, kind), F, m, H); o.shape_key_add(name='Basis')
            for kn, a in (('open', (1, 0, 0)), ('wide', (0, 1, 0)), ('smile', (0, 0, 1))):
                kb = o.shape_key_add(name=kn); kb.slider_min = -1; kb.slider_max = 1.5
                for v, q in zip(kb.data, shape(*a, kind)): v.co = q
            s.mk.append(o)
    def _body(s, P, skin, cloth, cl2, sp):
        b = sp.get('belly', .2); T = s.torso; uni = sp.get('uniform'); shoe = mat(P + 'shoe', sp.get('shoe', '#3a2418'), .4)
        hem = -.02 if uni else -.16
        lathe(P + 'shirt', [(.70, .07, .065), (.665, .13, .10), (.62, .185, .13), (.54, .215, .15), (.42, .225 + .02 * b, .16 + .05 * b, -.02 * b), (.27, .23 + .05 * b, .165 + .10 * b, -.05 * b), (.12, .235 + .045 * b, .17 + .07 * b, -.03 * b), (hem, .245 + .03 * b, .18 + .04 * b), (hem - .012, .235 + .03 * b, .17 + .04 * b)], cloth, T, n=48, sub=2, fold=0 if uni else .03, k=8)
        lathe(P + 'collar', [(.655, .108, .10), (.70, .098, .092), (.735, .094, .088)], cl2 if sp.get('cloth2') else cloth, T, n=32, sub=1, caps=False, solid=.014)
        bt = mat(P + 'btn', sp.get('btn', '#7a5230'), .3)
        for i in range(3 if not uni else 5): z = .60 - i * .075; ry = np.interp(z, [.12, .27, .42, .54, .62], [.17 + .10 * b, .165 + .15 * b, .16 + .07 * b, .15, .13]); ball(P + 'b', (.010, .006, .010), bt, T, (0, -ry - .002, z), seg=12)
        if not uni: tubes(P + 'placket', [[(0, -.125, .625, 1), (0, -.152, .53, 1), (0, -.166 - .07 * b, .41, 1)]], cl2, .010, T)
        if sp.get('vest'):
            vm = mat(P + 'vest', sp['vest'], .7, .3, noise=.3, scale=200); n = 40; prof = [(.655, .14, .112), (.60, .200, .148), (.50, .228, .172), (.38, .24 + .02 * b, .185 + .06 * b), (.22, .25 + .05 * b, .19 + .11 * b), (.06, .26 + .04 * b, .195 + .08 * b)]
            Rr = [[(rx * math.cos(a), ry * math.sin(a), z) for a in (math.radians(-90 + g + (360 - 2 * g) * j / n) for j in range(n + 1))] for (z, rx, ry), g in zip(prof, (38, 26, 19, 14, 12, 14))]; V, F = grid(Rr, False, False); mesh(P + 'vestm', V, F, vm, T, sub=1, solid=.014)
        if sp.get('layers'):                                       # a man who wears all his shirts: open shirts one over the other (list of colours, inner first), staggered hems and collars, muffler
            pz = [(.665, .13, .10, 0), (.62, .185, .13, 0), (.54, .215, .15, 0), (.42, .225 + .02 * b, .16 + .05 * b, -.02 * b), (.27, .23 + .05 * b, .165 + .10 * b, -.05 * b), (.12, .235 + .045 * b, .17 + .07 * b, -.03 * b), (hem, .245 + .03 * b, .18 + .04 * b, 0)]; zs = [q[0] for q in pz][::-1]; ip = lambda z, j: float(np.interp(z, zs, [q[j] for q in pz][::-1])); m = 44
            for i, col in enumerate(sp['layers']):
                lm = mat(P + 'lay%d' % i, col, .85, .3, noise=.3, scale=220); e = .015 * (i + 1); lo = hem + .045 * (i + 1); Rr = []
                for j in range(15):
                    z = .655 + (lo - .655) * j / 14; g = 10 + 9 * i + 12 * max(0, (z - .5) / .15); Rr.append([((ip(z, 1) + e) * math.cos(a), ip(z, 3) + (ip(z, 2) + e) * math.sin(a), z) for a in (math.radians(-90 + g + (360 - 2 * g) * q / m) for q in range(m + 1))])
                V, F = grid(Rr, False, False); mesh(P + 'laym', V, F, lm, T, sub=1, solid=.012)
                lathe(P + 'layc', [(.640 - .012 * i, .122 + .014 * i, .112 + .014 * i), (.690 - .016 * i, .116 + .015 * i, .108 + .015 * i)], lm, T, n=32, sub=1, caps=False, solid=.013)
        if sp.get('muffler'):
            mm = mat(P + 'muf', sp['muffler'], .9, .5, noise=.4, scale=150); tubes(P + 'mufm', [[(.125 * math.cos(a), -.015 + .118 * math.sin(a), .735 + .012 * math.sin(2 * a + q), 1) for a in np.linspace(0, 6.9, 30)] for q in (0, 1.6)], mm, .040, T)
            tubes(P + 'mufe', [[(.07, -.13, .72, 1), (.085, -.215, .62, 1.05), (.09, -.275 - .07 * b, .47, 1.1), (.09, -.285 - .13 * b, .34, 1.1)]], mm, .036, T)
        if uni: lathe(P + 'belt', [(.035, .243 + .03 * b, .178 + .05 * b), (-.005, .243 + .03 * b, .178 + .05 * b)], mat('belt', '#23170f', .4), T, n=40, sub=1, caps=False, solid=.012); box(P + 'buckle', (.05, .012, .036), mat('gold', '#e8b23a', .25, metal=1), T, (0, -.19 - .05 * b, .015), bev=.004)
        leg = mat(P + 'leg', sp.get('trouser', sp['cloth']), .85, .3, noise=.25, scale=260); s.legs = []
        lathe(P + 'hip', [(.06, .20, .15), (-.02, .215, .155), (-.12, .18, .13)], leg, T, n=32, sub=1)
        for k in (-1, 1):
            g = empty(P + 'leg', s.root, (k * .095, 0, .40)); s.legs.append(g)
            lathe(P + 'legm', [(.03, .10, .11), (-.12, .098, .105), (-.25, .088, .09), (-.33, .072 if not uni else .078, .078), (-.345, .066 if not uni else .076, .072)], leg, g, n=28, sub=1); ball(P + 'shoe', (.062, .115, .048), shoe, g, (0, -.045, -.355))
        s.arm = []; s.L1, s.L2 = .225, .215
        for k in (-1, 1):
            sh = empty(P + 'sh', T, (k * .185, 0, .575)); el = empty(P + 'el', T); pf = sp.get('puff', 0); ac = mat(P + 'lay%d' % (len(sp['layers']) - 1), '#ffffff') if sp.get('layers') else cloth; u = capsule(P + 'up', s.L1, .073 + pf, .062 + pf, ac, sh); capsule(P + 'fo', s.L2 - .035 - 2 * pf, .062 + pf, (.056 if not uni else .05) + pf, ac, el)
            for i, col in enumerate(sp.get('layers', [])[:-1][::-1]): r = .060 + pf - .007 * i; lathe(P + 'slv', [(-.095 - .026 * i, r, r), (-.125 - .026 * i, r, r)], mat(P + 'lay%d' % (len(sp['layers']) - 2 - i), col), el, n=24, sub=1, caps=False, solid=.012)
            lathe(P + 'cuff', [(-.165, .060, .060), (-.20, .062, .062)], cl2 if sp.get('cloth2') else cloth, el, n=24, sub=1, caps=False, solid=.010)
            h = empty(P + 'hand', el, (0, 0, -s.L2 - .03)); ball(P + 'palm', (.042, .026, .048), skin, h, seg=24)
            for i in range(4): x = (i - 1.5) * .019; tubes(P + 'f', [[(x, 0, -.030, 1), (x * 1.08, -.004, -.060, 1), (x * 1.1, -.014, -.082 + .006 * abs(i - 1.3), .85)]], skin, .0112, h)
            tubes(P + 'th', [[(-k * .034, -.004, .008, 1.05), (-k * .055, -.012, -.014, 1.05), (-k * .058, -.020, -.040, .85)]], skin, .0125, h); s.arm.append((sh, el, h, k))
    # ---- posing -------------------------------------------------------------------------------------------------
    def hand(s, i, tgt):                                       # 2-bone reach, tgt in torso space
        sh, el, h, k = s.arm[i]; A = Vector(sh.location); q = s.sp.get('fat', 0); d = Vector(tgt) + Vector((k * q * .5, -q if tgt[1] < -.15 else 0, 0)) - A; L = min(max(d.length, .12), s.L1 + s.L2 - .004); d.normalize()
        a = math.acos(max(-1, min(1, (s.L1 ** 2 + L * L - s.L2 ** 2) / (2 * s.L1 * L)))); pole = Vector((k * .75, .45, -.55)); pole = (pole - d * pole.dot(d)).normalized()
        E = A + (d * math.cos(a) + pole * math.sin(a)) * s.L1; T = A + d * L
        def aim(o, p, v): z = -v.normalized(); x = Vector((1, 0, 0)); y = z.cross(x); y = y.normalized() if y.length > .05 else Vector((0, 1, 0)); x = y.cross(z).normalized(); o.matrix_local = Matrix.Translation(p) @ Matrix((x, y, z)).transposed().to_4x4()
        aim(sh, A, E - A); aim(el, E, T - E)
    def face(s, op=0, wide=0, smile=0, blink=0, gaze=(0, 0), brow=0, brow1=0, tilt=0, squint=0):
        for o in s.mk: k = o.data.shape_keys.key_blocks; k['open'].value = op; k['wide'].value = wide; k['smile'].value = smile
        for e in s.eyes: e.rotation_euler = (-gaze[1] * .38, 0, gaze[0] * .50)
        c = max(blink, squint * .45)
        for l in s.lids: l.rotation_euler.x = math.radians(-44 + 50 * c)            # upper lid: back over the eye -> down in front
        for l in s.low: l.rotation_euler = (math.radians(180 + 50 - 24 * max(blink * .6, squint)), 0, 0)
        for i, b in enumerate(s.brows): k = -1 if i == 0 else 1; b.location.z = .165 + .030 * brow + (.030 * brow1 if i == 0 else -.010 * brow1); b.rotation_euler.y = -k * tilt * .35; b.location.y = -.004 * abs(brow)

POSE = {  # (left-screen hand, right-screen hand) in torso space (x, y, z); None = relaxed
 'down': ((-.29, -.05, .20), (.29, -.05, .20)), 'hips': ((-.27, -.04, .16), (.27, -.04, .16)), 'open': ((-.36, -.25, .38), (.36, -.25, .38)),
 'raise': ((-.40, -.10, .86), (.29, -.05, .20)), 'cheer': ((-.40, -.08, .90), (.40, -.08, .90)), 'point': ((-.18, -.42, .55), (.29, -.05, .20)),
 'phone': ((-.29, -.05, .20), (.31, -.27, .70)), 'hold': ((-.10, -.34, .36), (.10, -.34, .36)), 'carry': ((-.15, -.35, .37), (.15, -.35, .37)), 'think': ((-.29, -.05, .20), (.09, -.32, .66)),
 'drive': ((-.145, -.345, .52), (.145, -.345, .52)), 'glass': ((-.085, -.35, .50), (.085, -.35, .50)), 'dua': ((-.09, -.32, .52), (.09, -.32, .52)), 'heart': ((-.02, -.24, .47), (.29, -.05, .20)), 'cheeks': ((-.22, -.26, .74), (.22, -.26, .74)),
 'cross': ((.10, -.25, .36), (-.10, -.27, .32)), 'give': ((-.12, -.46, .40), (.29, -.05, .20)), 'knead': ((-.09, -.47, .235), (.09, -.47, .235)), 'pump': ((-.09, -.345, .42), (.09, -.345, .42)), 'lift': ((-.20, -.38, .56), (.20, -.38, .56)), 'ear': ((-.33, -.10, .92), (.29, -.05, .20)), 'push': ((-.14, -.42, .50), (.14, -.42, .50))}
MOOD = {  # smile, brow, brow1, tilt, squint
 'calm': (.35, 0, 0, 0, 0), 'happy': (1, .35, 0, 0, .15), 'party': (1.1, .6, 0, 0, .25), 'sad': (-.8, .15, 0, -.9, .25), 'angry': (-.6, -.55, 0, .9, .25), 'shock': (-.1, 1.3, 0, -.3, 0),
 'sneaky': (.7, -.1, .8, .3, .5), 'innocent': (.4, .8, 0, -.5, 0), 'punch': (.8, .2, .9, .2, .25), 'stare': (-.2, -.25, .7, .2, .45), 'build': (.2, .4, 0, 0, 0)}

# ================================================== SETS =========================================================
def area(loc, tgt, size, power, col=(1, .9, .78)):
    l = bpy.data.lights.new('a', 'AREA'); l.size = size; l.energy = power; l.color = col; o = bpy.data.objects.new('a', l); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return link(o)
def point(loc, power, col=(1, .7, .4), r=.08): l = bpy.data.lights.new('p', 'POINT'); l.energy = power; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new('p', l); o.location = loc; return link(o)
def sun(rot, power, col, ang=.06): l = bpy.data.lights.new('s', 'SUN'); l.energy = power; l.color = col; l.angle = ang; o = bpy.data.objects.new('s', l); o.rotation_euler = rot; return link(o)
def sky(c, s=1.):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w
    if w.node_tree is None: w.use_nodes = True
    b = w.node_tree.nodes.get('Background'); b.inputs[0].default_value = (*c, 1); b.inputs[1].default_value = s
def arch(loc, w, h, m, parent=None, depth=.05):        # filled pointed arch panel facing -Y
    P = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .62)] + [(w / 2 * math.cos(t) ** 1.0, h * .62 + h * .38 * math.sin(t) ** .85) for t in np.linspace(.12, math.pi - .12, 18)] + [(-w / 2, h * .62)]
    n = len(P); V = [(x, 0, z) for x, z in P] + [(x, depth, z) for x, z in P]; F = [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    return mesh('arch', V, F, m, parent, loc, smooth=False)
def lantern(loc, power=18): cyl('lt', .05, .03, mat('brass', '#a8752c', .3, metal=1), None, (loc[0], loc[1], loc[2] + .10)); ball('lg', (.07, .07, .09), mat('lampglow', '#ffd9a0', .3, emit=5), None, loc, seg=20); cyl('lb', .045, .025, mat('brass', '#a8752c', .3, metal=1), None, (loc[0], loc[1], loc[2] - .10)); tubes('lc', [[(loc[0], loc[1], loc[2] + .1, 1), (loc[0], loc[1], 3.2, 1)]], mat('brass', '#a8752c', .3, metal=1), .006); point((loc[0], loc[1] - .16, loc[2]), power)
def rug(loc, w, d, a='#8c2f2b', b='#d9a441', c='#28536b'):
    box('rug', (w, d, .02), mat('rug' + a, a, .95), None, (loc[0], loc[1], .01))
    for i, (q, k) in enumerate(((.86, b), (.80, c), (.55, a), (.50, b), (.44, a))): box('rugi', (w * q, d * q, .02), mat('rug' + k, k, .95), None, (loc[0], loc[1], .012 + .0025 * i), bev=.002)
def dark(h, k=.86): return '#' + ''.join('%02x' % int(int(h[i:i + 2], 16) * k) for i in (1, 3, 5))
def room(wall='#c98d5b', wall2='#b57a4b', floor='#8a5a38', night=False, win=True):
    m = mat('wall' + wall, wall, .9, col2=wall2, scale=1.3); box('back', (7, .1, 3.4), m, None, (0, 1.75, 1.7), bev=0); box('floor', (7, 7, .1), mat('floor' + floor, floor, .6, col2=dark(floor), scale=2.2), None, (0, 0, -.05), bev=0)
    for k in (-1, 1): box('side', (.1, 7, 3.4), m, None, (k * 2.6, 0, 1.7), bev=0)
    box('skirt', (7, .03, .12), mat('wood', '#5d3820', .5), None, (0, 1.69, .06)); sky((.10, .09, .12) if night else (.55, .5, .45), .8 if night else .55)
    if win:
        arch((1.15, 1.685, 1.15), .72, 1.15, mat('frame2', '#5d3820', .5)); arch((1.15, 1.665, 1.20), .60, 1.03, mat('nightsky' if night else 'daysky', '#24365f' if night else '#bfe3f5', .5, emit=.9 if night else 2.2))
        box('mull', (.03, .03, 1.0), mat('frame2', '#5d3820', .5), None, (1.15, 1.65, 1.68)); box('mull', (.6, .03, .03), mat('frame2', '#5d3820', .5), None, (1.15, 1.65, 1.6))
        if night: ball('moon', .07, mat('moon', '#fff6d8', .5, emit=6), None, (1.28, 1.66, 1.95), seg=20)
    area((-1.8, -2.6, 2.9), (0, .2, 1.1), 1.8, 85 if night else 130, (1, .80, .60) if night else (1, .93, .84)); area((2.3, -1.8, 2.0), (0, 0, 1.1), 1.4, 28 if night else 50, (.55, .68, 1)); area((.9, 1.4, 2.9), (0, 0, 1.3), .8, 60, (1, .82, .62))
def table(loc=(0, -.42), w=1.15, d=.55, h=.52, cloth='#2f6f6a'):
    W = mat('wood', '#5d3820', .5); box('top', (w, d, .05), W, None, (loc[0], loc[1], h)); box('tc', (w * .8, d + .02, .012), mat('tc' + cloth, cloth, .9), None, (loc[0], loc[1], h + .03), bev=.004)
    for a in (-1, 1):
        for b in (-1, 1): box('tl', (.06, .06, h), W, None, (loc[0] + a * (w / 2 - .06), loc[1] + b * (d / 2 - .06), h / 2))
    return h + .037
def _kitchen(night=True):
    room('#7d9a86', '#6b8a76', night=night); W = mat('wood', '#5d3820', .5); C = mat('cab', '#c7733a', .55)
    box('counter', (3.0, .5, .8), C, None, (-1.0, 1.42, .4)); box('ctop', (3.05, .55, .05), mat('stone', '#d8cdbb', .35), None, (-1.0, 1.41, .83))
    for i in range(4): box('door', (.62, .02, .62), mat('cab2', '#d98a4e', .5), None, (-2.1 + i * .70, 1.155, .42)); ball('kn', .018, mat('brass', '#a8752c', .3, metal=1), None, (-1.88 + i * .70, 1.13, .5), seg=12)
    box('shelf', (1.7, .22, .04), W, None, (-1.0, 1.58, 1.75))
    for i, c in enumerate(('#b5402f', '#e0a63a', '#3f7f6b', '#d9d2c4', '#7a4a86')): lathe('pot', [(0, .05, .05), (.03, .075, .075), (.11, .07, .07), (.14, .045, .045), (.16, .05, .05)], mat('pot' + c, c, .35, coat=.4), None, (-1.65 + i * .32, 1.56, 1.77))
    lathe('handi', [(0, .09, .09), (.05, .14, .14), (.13, .13, .13), (.17, .10, .10), (.19, .11, .11)], mat('steel', '#b9bcc2', .25, metal=1), None, (-.25, 1.36, .855)); lantern((-.55, .9, 2.35), 26 if night else 8)
def _living(night=False):
    room('#c98d5b', '#b87c4c', night=night); rug((0, -.1), 2.6, 1.8); W = mat('wood', '#5d3820', .5); S = mat('sofa', '#7a2f3a', .85, .4)
    box('sofa', (1.7, .62, .34), S, None, (-.75, 1.22, .24), bev=.07); box('sofab', (1.7, .2, .62), S, None, (-.75, 1.52, .62), bev=.08)
    for k in (-1, 1): box('arm', (.2, .62, .5), S, None, (-.75 + k * .85, 1.22, .32), bev=.08); box('cush', (.36, .14, .34), mat('cush', '#e0a63a', .9, .3), None, (-.75 + k * .45, 1.26, .56), (.25, 0, k * .15), bev=.06)
    box('pf', (.62, .03, .44), mat('gold2', '#b98d3c', .35, metal=.6), None, (-.75, 1.685, 1.85)); box('pi', (.52, .035, .34), mat('pic', '#3f7f6b', .7, col2='#e6d3a8', scale=5), None, (-.75, 1.678, 1.85), bev=0); lantern((-1.75, 1.1, 2.2), 24 if night else 8)
def _dorm(night=True):
    room('#86a3ad', '#7894a0', floor='#8d8f92', night=night); B = mat('bunk', '#49626e', .4, metal=.3); Mx = mat('mattress', '#e4e0d6', .9)
    for k in (-1, 1):
        for z in (.45, 1.42):
            box('bed', (.85, 1.7, .06), B, None, (k * 1.75, .75, z)); box('mt', (.80, 1.62, .13), Mx, None, (k * 1.75, .75, z + .09), bev=.04); box('bl', (.82, .95, .06), mat('blk' + str(k) + str(z), {(-1, .45): '#c0553d', (-1, 1.42): '#3f7f9b', (1, .45): '#d9a441', (1, 1.42): '#5b8a5a'}[(k, z)], .95, .3), None, (k * 1.75, .50, z + .16), bev=.03); box('pl', (.55, .3, .12), mat('pillow', '#f6f3ec', .9), None, (k * 1.75, 1.38, z + .2), bev=.05)
        for y in (-.1, 1.6):
            for x in (-.42, .42): cyl('post', .028, 2.0, B, None, (k * 1.75 + x, y, 1.0))
    box('suit', (.5, .22, .38), mat('suitcase', '#8c2f2b', .5), None, (-.72, 1.45, .19), bev=.04); box('sh', (.2, .03, .03), mat('blackp', '#151517', .4), None, (-.72, 1.45, .41)); lantern((0, .9, 2.45), 24 if night else 6)
def _street(night=False):
    sky((.05, .07, .16) if night else (.50, .72, .95), 1. if night else .9); box('road', (9, 9, .1), mat('road', '#8f8478', .95, noise=.6, scale=60), None, (0, 0, -.05), bev=0); box('walk', (9, 1.2, .16), mat('pave', '#c9b9a2', .9), None, (0, 1.6, .03))
    for i, (c, h, w) in enumerate((('#d9a066', 3.4, 1.6), ('#c7744f', 2.6, 1.5), ('#e3c9a0', 3.9, 1.7), ('#8fae9b', 3.0, 1.6))):
        x = -2.5 + i * 1.65; box('house', (w, 1.4, h), mat('h' + c, c, .9, noise=.3, scale=20), None, (x, 3.0, h / 2), bev=.03); arch((x - .3, 2.27, .05), .52, 1.15, mat('door' + str(i), ('#2f6f6a', '#5d3820', '#8c2f2b', '#28536b')[i], .5)); box('aw', (1.1, .5, .04), mat('aw' + str(i), ('#c0553d', '#e0a63a', '#3f7f6b', '#b5402f')[i], .8), None, (x, 2.1, 1.55), (.35, 0, 0))
        for z in np.arange(1.95, h - .4, .9): box('wf', (.5, .05, .55), mat('frame2', '#5d3820', .5), None, (x + .15, 2.29, z)); box('wg', (.42, .055, .47), mat('winlit' if night else 'windark', '#ffd48a' if night else '#5f8296', .3, emit=2.2 if night else 0), None, (x + .15, 2.285, z), bev=.003)
    if night: sun((.7, .2, .4), .5, (.6, .7, 1)); ball('moon', .3, mat('moon', '#fff6d8', .5, emit=6), None, (1.4, 9, 6.4)); lantern((-1.1, 1.5, 2.3), 60); lantern((1.3, 1.5, 2.3), 60)
    else: sun((.75, .25, .5), 3.4, (1, .92, .78))
    area((-1.8, -2.8, 2.9), (0, 0, 1.1), 1.8, 75 if night else 60, (1, .82, .62) if night else (1, .95, .88))
    P = mat('trunk', '#7a5233', .9, noise=.5, scale=40)
    for x in (-2.2, 2.3):
        cyl('tr', .09, 2.4, P, None, (x, 1.35, 1.2), r2=.06); tubes('palm', [[(x, 1.35, 2.35, 1.1), (x + .5 * math.cos(a), 1.35 + .5 * math.sin(a), 2.65, 1.5), (x + .95 * math.cos(a), 1.35 + .95 * math.sin(a), 2.15, .25)] for a in np.linspace(0, 6.0, 11)], mat('leafp', '#3f7a3f', .7), .045)
def _masjid(night=False):
    sky((.10, .12, .25) if night else (.60, .78, .95), .9); box('fl', (9, 9, .1), mat('marble', '#e9dfcd', .35, col2='#dccfb8', scale=2), None, (0, 0, -.05), bev=0); w = mat('mwall', '#e8d3ac', .85, noise=.2, scale=20); T = mat('teal', '#2f8f83', .45, coat=.3); G = mat('gold2', '#b98d3c', .35, metal=.6)
    box('bw', (7, .3, 2.6), w, None, (0, 2.6, 1.3), bev=.02); box('tr', (7, .34, .12), T, None, (0, 2.6, 2.35))
    for i in range(5): x = -2.4 + i * 1.2; arch((x, 2.42, 0), .86, 1.95, T); arch((x, 2.40, 0), .70, 1.78, mat('arin', '#c99a5c', .8, col2='#b98a4e', scale=3)); cyl('col', .07, 2.1, w, None, (x + .6, 2.3, 1.05))
    lathe('dome', [(0, .95, .95), (.35, 1.05, 1.05), (.8, .9, .9), (1.2, .5, .5), (1.42, .12, .12), (1.5, .02, .02)], T, None, (0, 3.6, 2.55), sub=2); ball('fin', .06, G, None, (0, 3.6, 4.12))
    for k in (-1, 1): cyl('min', .22, 4.2, w, None, (k * 2.15, 3.8, 2.1)); lathe('mc', [(0, .26, .26), (.12, .28, .28), (.45, .16, .16), (.7, .02, .02)], T, None, (k * 2.15, 3.8, 4.2), sub=2)
    rug((0, -.05), 2.3, 1.5, '#1f6f63', '#d9b45a', '#17463f')
    if night: lantern((-1.0, 1.3, 2.2), 45); lantern((1.0, 1.3, 2.2), 45)
    else: sun((.75, .3, .45), 2.5, (1, .90, .74))
    area((-1.8, -2.8, 2.9), (0, 0, 1.1), 1.8, 80 if night else 60, (1, .85, .66))
def _courtyard(night=False):
    sky((.10, .10, .2) if night else (.62, .78, .92), .9); box('gr', (9, 9, .1), mat('mud', '#b98d62', .95, col2='#a87c52', scale=2, ), None, (0, 0, -.05), bev=0); w = mat('mudw', '#c99a6a', .95, noise=.6, scale=8); W = mat('wood', '#5d3820', .5)
    box('wall', (7, .3, 1.5), w, None, (0, 2.5, .75), bev=.08); box('hut', (2.0, 1.6, 2.1), w, None, (-1.7, 2.9, 1.05), bev=.08); arch((-1.5, 2.08, 0), .62, 1.35, mat('door0', '#2f6f6a', .5)); box('roof', (2.3, 1.9, .14), W, None, (-1.7, 2.9, 2.15))
    cyl('tr', .15, 2.2, mat('trunk', '#7a5233', .9, noise=.5, scale=40), None, (1.6, 1.8, 1.1), r2=.1); rg = random.Random(4)
    for i in range(26): ball('leaf', rg.uniform(.26, .42), mat('leaf' + str(i % 3), ('#4f8a3c', '#5f9c46', '#437a35')[i % 3], .9, noise=1., scale=9), None, (1.6 + rg.uniform(-.85, .85), 1.8 + rg.uniform(-.5, .5), 2.6 + rg.uniform(-.35, .7)), seg=16)
    for a in (-.55, .55):
        for b in (-.28, .28): cyl('cl', .03, .42, W, None, (a - .55, 1.3 + b, .21))
    box('charpai', (1.25, .68, .07), W, None, (-.55, 1.3, .43), bev=.03); box('weave', (1.12, .55, .02), mat('weave', '#e3cf9d', .95, col2='#b98f4e', scale=30, wave='X'), None, (-.55, 1.3, .475)); lathe('matka', [(0, .10, .10), (.10, .19, .19), (.24, .17, .17), (.31, .08, .08), (.35, .10, .10)], mat('clay', '#b5633a', .8), None, (.55, 1.75, 0))
    if night: lantern((-.4, 1.3, 2.2), 55)
    else: sun((.75, .3, .45), 3.3, (1, .90, .74))
    area((-1.8, -2.8, 2.9), (0, 0, 1.1), 1.8, 80 if night else 60, (1, .85, .66))
def _market(night=False):
    _street(night); W = mat('wood', '#5d3820', .5); box('stall', (1.9, .5, .62), W, None, (.0, 1.05, .31))
    for i, c in enumerate(('#c0392b', '#e08e2b', '#6fa03a', '#e6c84a')):
        rg = random.Random(i); box('crate', (.42, .42, .10), mat('crate', '#a87c4a', .8), None, (-.69 + i * .46, 1.02, .67))
        for j in range(11): ball('fr', .062, mat('fr' + c, c, .35, coat=.3), None, (-.69 + i * .46 + rg.uniform(-.14, .14), 1.0 + rg.uniform(-.13, .13), .75 + .05 * (j % 3)), seg=14)
    box('aw2', (2.2, .9, .04), mat('aw0', '#c0553d', .8), None, (0, .95, 2.15), (.25, 0, 0)); [cyl('ap', .025, 2.1, W, None, (k * 1.02, .75, 1.05)) for k in (-1, 1)]
def _office(night=False):
    room('#b9c4c9', '#a9b6bd', floor='#6f7378', night=night); t = table((0, 1.05), 1.7, .6, .72, '#454b52'); box('mon', (.55, .04, .34), mat('blackp', '#151517', .4), None, (.3, 1.1, t + .28)); box('scr', (.51, .042, .30), mat('scr', '#7fb6d9', .3, emit=.8), None, (.3, 1.097, t + .28), bev=0); box('stand', (.08, .08, .14), mat('blackp', '#151517', .4), None, (.3, 1.12, t + .06))
    for i, c in enumerate(('#b5402f', '#28536b', '#e0a63a', '#3f7f6b')): box('file', (.07, .24, .32), mat('file' + c, c, .6), None, (-.62 + i * .085, 1.15, t + .16))
SETS = dict(kitchen=_kitchen, living=_living, dorm=_dorm, street=_street, masjid=_masjid, courtyard=_courtyard, market=_market, office=_office)

# ================================================== PROPS (built at the origin, moved by the episode) ==========================
def crumple(o, loc, r, seed):                                      # crumpled ball of newspaper with lines of print
    from mathutils import noise as mn
    P = mat('news', '#efeadc', .9, col2='#8f8c86', scale=95, wave='Z'); q = ball('news', r, P, o, loc, (seed, seed * .7, seed * 1.3), seg=26); q.data.polygons.foreach_set('use_smooth', [False] * len(q.data.polygons))
    for v in q.data.vertices: n = v.co.normalized(); s = Vector((seed * 1.7, seed * .3, 2.)); v.co *= 1 + .34 * mn.noise(n * 2.3 + s) + .26 * abs(mn.noise(n * 5. + s)) - .05
def kankar(o, loc, r):                                             # small grey stone
    from mathutils import noise as mn
    q = ball('kankar', (r, r * .85, r * .78), mat('stonep', '#8d8a84', .95, noise=.9, scale=28, col2='#6f6a63'), o, loc, seg=30)
    for v in q.data.vertices: v.co *= 1 + .24 * mn.noise(v.co.normalized() * 1.7 + Vector((3.1, .4, 1.2)))
def rice(o, loc, r, h, seed):                                      # heap of rice with loose grains on it
    W = mat('rice', '#f3ead3', .8, noise=.4, scale=120); f = lambda q: h * (1 - q * q) ** .8 if q < 1 else 0; lathe('ri', [(f(q), r * q + .001, r * q + .001) for q in (1, .92, .8, .65, .5, .35, .2, .08, 0)], W, o, loc)
    rg = random.Random(seed); V = []; F = []
    for i in range(420):
        q = math.sqrt(rg.random()) * .97; a = rg.uniform(0, 6.283); c = Vector((r * q * math.cos(a), r * q * math.sin(a), f(q) + .0015)); d = Vector((rg.gauss(0, 1), rg.gauss(0, 1), rg.gauss(0, .35))).normalized(); u = d.cross(Vector((0, 0, 1))).normalized(); w = d.cross(u); n = len(V)
        V += [tuple(c + d * .0075), tuple(c + u * .0021), tuple(c + w * .0021), tuple(c - u * .0021), tuple(c - w * .0021), tuple(c - d * .0075)]; F += [(n, n + 1 + k, n + 1 + (k + 1) % 4) for k in range(4)] + [(n + 5, n + 1 + (k + 1) % 4, n + 1 + k) for k in range(4)]
    mesh('grains', V, F, mat('grain', '#fbf6e6', .6), o, loc)
def prop(kind, **k):
    o = empty('prop_' + kind)
    if kind == 'jar':
        gl = mat('pickle', '#c9861f', .25, col2='#7f9a2a', scale=22, coat=1.); lathe('jar', [(0, .075, .075), (.012, .092, .092), (.15, .092, .092), (.18, .070, .070)], gl, o, sub=1); cyl('lid', .078, .040, mat('lid', '#c0392b', .4), o, (0, 0, .198)); box('lab', (.10, .012, .07), mat('label', '#f4ead2', .8), o, (0, -.090, .085))
    elif kind == 'phone': box('ph', (.085, .014, .165), mat('blackp', '#151517', .3), o); box('ps', (.074, .016, .145), mat('phscr', '#8fd3ff', .3, emit=1.6), o, (0, -.002, 0), bev=0)
    elif kind == 'money':
        for i in range(6): box('note', (.16, .075, .004), mat('note', '#5f9c6a', .8, col2='#8fc49a', scale=30), o, (.004 * i, .003 * i, .006 * i), (0, 0, .07 * i), bev=0)
    elif kind == 'purse': lathe('purse', [(0, .06, .05), (.05, .095, .08), (.11, .08, .065), (.135, .035, .03), (.165, .06, .05)], mat('leather', '#8a4f2a', .6, noise=.3, scale=60), o); tubes('tie', [[(.036 * math.cos(a), .031 * math.sin(a), .135, 1) for a in np.linspace(0, 6.6, 14)]], mat('gold', '#e8b23a', .25, metal=1), .006, o)
    elif kind == 'thaili':                                           # green cloth money bag with a gold cord, coins lying in front of it (-y)
        lathe('thb', [(0, .05, .045), (.012, .085, .075), (.05, .105, .092), (.09, .088, .078), (.120, .040, .036), (.130, .030, .028), (.142, .040, .036), (.172, .068, .060), (.178, .060, .052)], mat('thcl', '#1f8a5a', .85, noise=.3, scale=60), o, fold=.05, k=9); lathe('thc', [(.122, .038, .034), (.130, .042, .038), (.138, .038, .034)], mat('gold', '#e8b23a', .25, metal=1), o)
        G = mat('gold', '#e8b23a', .25, metal=1); [cyl('coin', .026, .007, G, o, (x, y, z)) for x, y, z in ((-.10, -.10, .004), (-.055, -.125, .004), (-.075, -.11, .011), (.03, -.13, .004), (.085, -.105, .004), (.125, -.07, .004))]
    elif kind == 'coins': [cyl('coin', .028, .008, mat('gold', '#e8b23a', .25, metal=1), o, (.03 * math.cos(i * 2.4), .03 * math.sin(i * 2.4), .006 + .006 * i)) for i in range(7)]
    elif kind == 'roti': cyl('plate', .15, .014, mat('steel', '#b9bcc2', .25, metal=1), o, (0, 0, .007)); [cyl('roti', .115, .010, mat('roti', '#e3bd80', .9, col2='#a8743c', scale=16), o, (.008 * i, 0, .022 + .011 * i)) for i in range(3)]
    elif kind == 'cup': lathe('cup', [(0, .03, .03), (.01, .038, .038), (.075, .045, .045)], mat('cupm', '#f4f0e6', .3, coat=.5), o); cyl('tea', .038, .004, mat('tea', '#9a5a2c', .2), o, (0, 0, .068))
    elif kind == 'chai':                                             # open tea cup with handle and saucer, for a table (seen from above in an at: shot)
        C = mat('cupm', '#f4f0e6', .3, coat=.5); B = mat('cupb', '#2f6f8a', .4, coat=.4); lathe('csa', [(0, .040, .040), (.006, .062, .062), (.016, .088, .088)], C, o, solid=.004, caps=False); cyl('csb', .045, .006, C, o, (0, 0, .006)); cyl('ccb', .030, .008, C, o, (0, 0, .014))
        lathe('cc', [(.012, .030, .030), (.022, .040, .040), (.060, .052, .052), (.092, .058, .058)], C, o, solid=.004, caps=False); lathe('ccr', [(.070, .0555, .0555), (.080, .0575, .0575)], B, o, solid=.002, caps=False); cyl('cct', .0525, .004, mat('chai', '#b0713a', .25, coat=.4), o, (0, 0, .076), bev=0)
        tubes('cch', [[(.054 + .030 * math.sin(a), 0, .054 + .026 * math.cos(a), 1) for a in np.linspace(.1, 3.04, 14)]], C, .0065, o)
    elif kind == 'glass':                                            # tumbler of water; both hands: pose 'hold'
        lathe('glass', [(0, .036, .036), (.008, .042, .042), (.125, .054, .054), (.150, .056, .056)], mat('glassm', '#a9d6ea', .08, coat=1., emit=.12), o, solid=.004, caps=False); cyl('gb', .038, .008, mat('glassm', '#a9d6ea', .08, coat=1., emit=.12), o, (0, 0, .006)); cyl('gw', .051, .005, mat('water', '#bfe6fa', .05, coat=1., emit=.35), o, (0, 0, .128), bev=0); tubes('gr', [[(.055 * math.cos(a), .055 * math.sin(a), .150, 1) for a in np.linspace(0, 6.6, 24)]], mat('glassr', '#eaf7fd', .1, coat=1., emit=.3), .0035, o)
    elif kind == 'wrap': cyl('wrap', .036, .17, mat('roti', '#e3bd80', .9, col2='#a8743c', scale=16), o, (0, 0, .04)); cyl('paper', .039, .09, mat('paper', '#f4f0e6', .8), o, (0, 0, 0))
    elif kind == 'handi':
        lathe('handi', [(0, .08, .08), (.04, .125, .125), (.11, .12, .12), (.145, .10, .10), (.16, .112, .112)], mat('steel', '#b9bcc2', .25, metal=1), o); cyl('curry', .100, .006, mat('curry', '#b5481f', .3, col2='#d9862c', scale=24, coat=.6), o, (0, 0, .156), bev=0)
        [ball('aloo', .024, mat('aloo', '#e3b04a', .5), o, (.055 * math.cos(i * 1.9), .055 * math.sin(i * 1.9), .162), seg=12) for i in range(4)]; [ball('dhan', .009, mat('dhan', '#4f8a3c', .7), o, (.035 * math.cos(i * 2.6 + 1), .075 * math.sin(i * 2.6 + 1), .164), seg=8) for i in range(6)]
    elif kind == 'alooh':                                            # nearly empty pot: thin watery soup with ONE lonely potato (table, or hold "alooh" with pose carry)
        lathe('handi', [(0, .08, .08), (.04, .125, .125), (.11, .12, .12), (.145, .10, .10), (.16, .112, .112)], mat('steel', '#b9bcc2', .25, metal=1), o, solid=.004, caps=False); cyl('hb', .078, .008, mat('steel', '#b9bcc2', .25, metal=1), o, (0, 0, .005)); cyl('soup', .099, .005, mat('soup', '#a9571f', .12, coat=.9), o, (0, 0, .138), bev=0)
        ball('alo', (.043, .034, .031), mat('alo', '#f6de8c', .55, noise=.3, scale=40, col2='#e0b95c'), o, (.008, -.012, .154), (0, 0, .5), seg=28); [tubes('rip', [[(.008 + r * math.cos(a), -.012 + r * .85 * math.sin(a), .1412, 1) for a in np.linspace(0, 6.3, 30)]], mat('rip', '#d98a45', .2, coat=.8), .0012, o) for r in (.056, .074)]
    elif kind == 'pour':                                             # tilted jug with a stream of water: put it at the pot's place, .155 above its base
        j = empty('jug', o, (.20, 0, .235)); j.rotation_euler = (0, math.radians(-68), 0); m = mat('clay', '#b5633a', .8); lathe('jug', [(0, .04, .04), (.03, .066, .066), (.09, .060, .060), (.125, .036, .036), (.155, .046, .046)], m, j, (0, 0, -.06), solid=.004); tubes('jh', [[(0, .055, -.02, 1), (0, .10, .01, 1), (0, .095, .05, 1), (0, .035, .075, 1)]], m, .009, j)
        tubes('water', [[(.105, 0, .262, .9), (.075, 0, .258, 1.1), (.050, 0, .225, 1), (.036, 0, .14, .85), (.032, 0, .0, .8)]], mat('water', '#bfe6fa', .05, coat=1., emit=.35), .011, o)
    elif kind == 'salt':                                             # tilted salt shaker with falling salt: put it at the pot's place, .155 above its base
        j = empty('shk', o, (.13, 0, .20)); j.rotation_euler = (0, math.radians(-122), 0); lathe('sk', [(0, .040, .040), (.01, .046, .046), (.10, .040, .040)], mat('saltb', '#f4f2ee', .25, coat=.6), j, (0, 0, -.05)); lathe('skl', [(.10, .043, .043), (.125, .040, .040), (.140, .024, .024)], mat('lid', '#c0392b', .4), j, (0, 0, -.05)); box('skb', (.05, .094, .045), mat('label', '#3f7f9b', .8), j, (0, 0, -.005))
        rg = random.Random(4); [ball('gr', rg.uniform(.0035, .0065), mat('saltg', '#ffffff', .4, emit=.7), o, (.045 - .03 * (1 - q) + rg.uniform(-.022, .022) * (1.2 - q * .8), rg.uniform(-.022, .022) * (1.2 - q * .8), .004 + .135 * q), seg=8) for q in [i / 59 for i in range(60)]]
        ball('hp', (.055, .055, .022), mat('saltg', '#ffffff', .4, emit=.7), o, (.02, 0, .0), seg=20)
    elif kind == 'spoon':                                            # cooking spoon for one hand, "spoon:r" with pose think / phone, "spoon:l" with raise
        m = mat('steel', '#b9bcc2', .25, metal=1); tubes('sph', [[(0, 0, -.06, 1), (0, 0, .13, .8)]], m, .009, o); ball('spb', (.040, .014, .052), m, o, (0, 0, .17), seg=20); ball('spc', (.030, .010, .040), mat('curry', '#b5481f', .3, col2='#d9862c', scale=24, coat=.6), o, (0, -.008, .17), seg=16)
    elif kind in ('dough', 'bowl'):                                  # deep steel bowl; 'bowl' = the dough stays hidden behind the rim
        k = .165
        lathe('bowl', [(0, .10, .10), (.012, .13, .13), (.07, .17, .17), (.15, .195, .195)], mat('steel', '#b9bcc2', .25, metal=1), o, solid=.004, caps=False); cyl('bb', .11, .01, mat('steel', '#b9bcc2', .25, metal=1), o, (0, 0, .008)); D = mat('dough', '#efdcb4', .8)
        if kind == 'bowl': cyl('fl', .155, .01, D, o, (0, 0, .08)); return o
        ball('dg', (.150, .145, .075), D, o, (0, 0, k - .06)); ball('dg', (.07, .07, .045), D, o, (.055, -.03, k - .015)); ball('dg', (.06, .06, .04), D, o, (-.06, .01, k - .015))
    elif kind == 'naqsha':                                           # a roti that did not come out round, held upright to be seen
        rr = [.18, .165, .185, .15, .135, .15, .19, .175, .155, .14, .165, .19, .16, .145, .17, .155]; q = len(rr) * 4; P = []
        for i in range(q): u = i / 4; a = int(u) % 16; w = u - int(u); w = w * w * (3 - 2 * w); r = rr[a] * (1 - w) + rr[(a + 1) % 16] * w; P.append((r * math.cos(6.2832 * i / q), .28 + r * math.sin(6.2832 * i / q)))
        V = [(x, -.008, z) for x, z in P] + [(x, .008, z) for x, z in P]; F = [tuple(range(q))[::-1], tuple(range(q, 2 * q))] + [(i, (i + 1) % q, (i + 1) % q + q, i + q) for i in range(q)]
        mesh('nq', V, F, mat('roti', '#e3bd80', .9, col2='#a8743c', scale=16), o, smooth=False)
        for i in range(9): r = .035 + .012 * (i * 5 % 7); cyl('sp', .010 + .003 * (i % 4), .004, mat('burn', '#6e4420', .9), o, (r * math.cos(i * 2.4), -.010, .28 + r * math.sin(i * 2.4)), (math.pi / 2, 0, 0), bev=0)
    elif kind == 'car':                                              # small open car facing the camera; people stand in it at y 0, x -.34 (driver) and .34; the seats, body and bonnet hide their legs
        R = mat('carp', '#c8392f', .25, coat=1.); D2 = mat('carp2', '#8f2620', .35, coat=.6); Q = mat('chrome', '#d5d8dd', .18, metal=1); B = mat('tyre', '#1c1c1e', .85); L = mat('seatl', '#e6d3a8', .6)
        for k in (-1, 1): box('cside', (.14, 1.35, .40), R, o, (k * .69, .12, .47), bev=.05)
        box('ctub', (1.36, .10, .42), D2, o, (0, -.37, .46), bev=.03); box('cback', (1.40, .14, .40), R, o, (0, .74, .47), bev=.05); box('cdash', (1.34, .13, .07), L, o, (0, -.40, .70), bev=.03)
        box('chood', (1.26, .70, .30), R, o, (0, -.74, .53), bev=.09); box('cstripe', (.26, .62, .02), mat('cream', '#f4ead2', .4, coat=.5), o, (0, -.74, .678), bev=.008); box('cgrill', (.56, .03, .17), mat('blackp', '#151517', .4), o, (0, -1.09, .52), bev=.02)
        for i in range(5): box('cg', (.022, .02, .15), Q, o, (-.20 + i * .10, -1.108, .52), bev=.006)
        box('cbump', (1.46, .09, .085), Q, o, (0, -1.13, .335), bev=.035); box('cplate', (.32, .02, .085), mat('plate', '#f2c230', .5), o, (0, -1.185, .335), bev=.008)
        for k in (-1, 1):
            cyl('clr', .108, .06, Q, o, (k * .46, -1.09, .55), (math.pi / 2, 0, 0)); ball('cl', (.09, .04, .09), mat('headl', '#fff2c4', .2, emit=2.4), o, (k * .46, -1.12, .55), seg=20); ball('cind', (.035, .02, .025), mat('amber', '#ff9a2e', .3, emit=1.), o, (k * .66, -1.10, .44), seg=12)
            tubes('cmir', [[(k * .70, -.36, .66, 1), (k * .80, -.38, .72, 1), (k * .84, -.38, .78, 1)]], Q, .012, o); ball('cmr', (.07, .025, .05), R, o, (k * .86, -.38, .81), seg=16)
            for y in (-.74, .52): cyl('cw', .235, .17, B, o, (k * .70, y, .235), (0, math.pi / 2, 0), bev=.04); cyl('chub', .12, .18, Q, o, (k * .705, y, .235), (0, math.pi / 2, 0)); box('cfen', (.22, .56, .07), R, o, (k * .69, y, .50), bev=.03)
            box('cseat', (.52, .13, .74), L, o, (k * .34, .34, .80), bev=.06)
    elif kind == 'wheel':                                            # steering wheel for both hands (pose 'drive')
        g = empty('wg', o); g.rotation_euler = (math.radians(24), 0, 0); K1 = mat('blackp', '#151517', .4); tubes('wr', [[(.150 * math.cos(a), 0, .150 * math.sin(a), 1) for a in np.linspace(0, 6.6, 36)]], K1, .017, g); ball('wh', (.045, .022, .045), mat('chrome', '#d5d8dd', .18, metal=1), g, seg=16)
        tubes('ws', [[(0, 0, 0, 1), (.148 * math.cos(a), 0, .148 * math.sin(a), 1)] for a in (0, math.pi, -math.pi / 2)], K1, .012, g); tubes('wc', [[(0, 0, 0, 1), (0, -.04, -.26, 1)]], K1, .018, o)
    elif kind == 'gamla':                                            # broken flower pot with a sad flower
        o.scale = (1.35,) * 3
        y = -.09; n = 36; T = mat('clay', '#b5633a', .8); zz = [.150 + .035 * (((i * 7) % 5) / 4 - .5) - (.075 if 24 <= i <= 30 else 0) for i in range(n)]
        Rr = [[(r * math.cos(6.2832 * i / n), y + r * math.sin(6.2832 * i / n), z if z < .14 else zz[i]) for i in range(n)] for z, r in ((0, .075), (.05, .095), (.10, .108), (.15, .118))]; V, F = grid(Rr, True, False); mesh('gm', V, F, T, o, sub=0, solid=.012); cyl('gb', .078, .012, T, o, (0, y, .006)); cyl('gs', .104, .03, mat('soil', '#4a3020', .95), o, (0, y, .088))
        G = mat('stem', '#4f8a3c', .7); tubes('st', [[(0, y, .10, 1), (.01, y, .20, 1), (.05, y - .01, .29, 1), (.12, y - .02, .29, .9), (.15, y - .03, .23, .8)]], G, .010, o); [ball('lf', (.050, .012, .022), G, o, (.02 + .03 * k, y - .01, .19 + .02 * k), (0, .5 * k, 0), seg=12) for k in (-1, 1)]
        [ball('pt', .024, mat('petal', '#e0457a', .6), o, (.155 + .032 * math.cos(a), y - .035, .215 + .032 * math.sin(a)), seg=12) for a in np.linspace(0, 5.03, 5)]; ball('pc', .02, mat('gold', '#e8b23a', .25, metal=1), o, (.155, y - .052, .215), seg=12)
    elif kind in ('matka', 'matkas'):                                # clay water pot with a painted band; a long crack on its front (-y): turn it 180 to hide the crack. 'matkas' = the same without a crack
        T = mat('matka', '#b8623a', .75, noise=.25, scale=30); lathe('mk', [(0, .07, .07), (.02, .105, .105), (.10, .158, .158), (.16, .165, .165), (.22, .135, .135), (.255, .078, .078), (.285, .074, .074), (.305, .098, .098), (.318, .098, .098)], T, o, solid=.006, caps=False); cyl('mkb', .09, .012, T, o, (0, 0, .008)); cyl('mkd', .074, .006, mat('soil', '#4a3020', .95), o, (0, 0, .27), bev=0)
        W = mat('cream', '#f4ead2', .7); rad = lambda z: float(np.interp(z, [0, .02, .10, .16, .22, .255], [.07, .105, .158, .165, .135, .078]))
        for z in (.205, .228): r = rad(z) + .002; tubes('mkl', [[(r * math.cos(q), r * math.sin(q), z, 1) for q in np.linspace(0, 6.6, 40)]], W, .0035, o)
        if kind == 'matka':
            C = [(.030, .222), (.012, .200), (.034, .176), (.004, .150), (.022, .124), (-.012, .098), (.006, .070), (-.016, .045)]; Q = lambda x, z: (x, -math.sqrt(max(1e-5, rad(z) ** 2 - x * x)) - .001, z, 1)
            K1 = mat('crack', '#1d0f08', .9); tubes('mkc', [[Q(x, z) for x, z in C], [Q(.012, .200), Q(-.016, .193), Q(-.030, .180)], [Q(.022, .124), Q(.046, .120), Q(.058, .106)]], K1, .0042, o)
    elif kind == 'stone':                                            # big rough stone, base at the origin: on the road, or held in two hands ("stone" with pose carry)
        from mathutils import noise as mn
        q = ball('stone', (.165, .135, .115), mat('stonep', '#8d8a84', .95, noise=.9, scale=28, col2='#6f6a63'), o, (0, 0, .10), seg=40)
        for v in q.data.vertices: n = v.co.normalized(); v.co *= 1 + .20 * mn.noise(n * 1.7 + Vector((3.1, .4, 1.2))) + .07 * mn.noise(n * 5) - .10 * max(0, n.z - .75)
    elif kind in ('taraz', 'tarazp', 'tarazk'):                      # shop balance for a table (base at the origin, .56): iron weights left, rice right. 'taraz' = generous, heaped rice pan hangs low; 'tarazp' = a stone cheats in the rice pan, little rice, beam level; 'tarazk' = weights only, rice pan empty
        B = mat('brass', '#c99a3a', .3, metal=1); I = mat('iron', '#2b2e34', .5, metal=.6); lathe('tzb', [(0, .105, .085), (.014, .105, .085), (.030, .050, .045), (.045, .018, .018)], B, o); cyl('tzp', .012, .40, B, o, (0, 0, .225)); ball('tzk', .024, B, o, (0, 0, .440), seg=20)
        t = {'taraz': .20, 'tarazp': 0., 'tarazk': -.24}[kind]; L = .215; tubes('tzm', [[(-L * math.cos(t), 0, .405 + L * math.sin(t), .8), (0, 0, .412, 1.35), (L * math.cos(t), 0, .405 - L * math.sin(t), .8)]], B, .011, o)
        for sd in (-1, 1):
            x = sd * L * math.cos(t); z = .405 - sd * L * math.sin(t); pz = z - .270; tubes('tzc', [[(x, 0, z, 1), (x + .112 * math.cos(a), .112 * math.sin(a), pz + .026, 1)] for a in (1.57, 3.67, 5.76)], B, .0032, o)
            lathe('tzn', [(0, .045, .045), (.006, .085, .085), (.026, .116, .116), (.030, .118, .118)], B, o, (x, 0, pz), solid=.004, caps=False); cyl('tzq', .070, .006, B, o, (x, 0, pz + .004))
            if sd < 0: cyl('wt', .052, .050, I, o, (x, 0, pz + .034)); cyl('wt', .036, .036, I, o, (x, 0, pz + .077)); ball('wk', .014, I, o, (x, 0, pz + .104), seg=16)
            elif kind != 'tarazk': rice(o, (x, 0, pz + .010), .104, .095 if kind == 'taraz' else .040, 5)
            if sd > 0 and kind == 'tarazp': kankar(o, (x - .005, -.030, pz + .070), .042)
    elif kind == 'kankar': kankar(o, (0, -.025, -.045), .060)                # the small cheating stone for one hand ("kankar:r" with pose phone / think)
    elif kind in ('bori', 'borio'):                                  # small cloth bag of rice: 'bori' tied (hold with pose carry), 'borio' open and full, for a table
        C = mat('jute', '#d9bd86', .95, noise=.5, scale=90, col2='#b9975c'); R = mat('cordr', '#a8402f', .7); op = kind == 'borio'
        lathe('bo', [(0, .07, .06), (.012, .100, .085), (.07, .122, .102), (.13, .112, .094)] + ([(.165, .100, .088), (.185, .112, .100), (.178, .118, .106)] if op else [(.170, .060, .052), (.185, .034, .032), (.200, .046, .042), (.235, .072, .064), (.240, .060, .052)]), C, o, fold=.045, k=9)
        if op: rice(o, (0, 0, .165), .096, .050, 9)
        else: lathe('boc', [(.178, .038, .036), (.186, .043, .040), (.194, .038, .036)], R, o)
    elif kind == 'candle':                                           # burning candle in a small brass holder
        G = mat('brass', '#c99a3a', .3, metal=1); cyl('cdp', .075, .014, G, o, (0, 0, .007)); cyl('cdc', .036, .035, G, o, (0, 0, .028)); cyl('cd', .026, .16, mat('wax', '#f6ead0', .5, emit=.25), o, (0, 0, .115)); tubes('cdw', [[(0, 0, .19, 1), (.003, 0, .212, .8)]], mat('blackp', '#151517', .4), .004, o)
        ball('cdf', (.017, .017, .040), mat('flame', '#ffb23a', .5, emit=6.), o, (.002, 0, .245), seg=16); ball('cdf2', (.009, .010, .022), mat('flame2', '#fff3c0', .5, emit=10.), o, (.002, -.010, .234), seg=12)
        l = bpy.data.lights.new('cdl', 'POINT'); l.energy = 9; l.color = (1, .62, .28); l.shadow_soft_size = .08; q = bpy.data.objects.new('cdl', l); q.location = (0, -.06, .32); link(q, o)
    elif kind == 'sui':                                              # big needle standing in a pin cushion, red thread through its eye and round a reel
        S = mat('steel2', '#dfe3ea', .18, metal=1, emit=.15); T = mat('thread', '#e0262e', .6); lathe('cu', [(0, .07, .07), (.02, .105, .105), (.06, .110, .110), (.09, .07, .07), (.098, .01, .01)], mat('pincush', '#7a3fa0', .8, .4), o, (-.09, 0, 0), sub=2)
        tubes('nd', [[(-.09, 0, .07, .5), (-.09, 0, .16, 1), (-.09, 0, .27, 1.1)]], S, .0055, o); tubes('ne', [[(-.09 + .011 * math.cos(a), 0, .298 + .030 * math.sin(a), 1) for a in np.linspace(0, 6.6, 24)]], S, .0042, o)
        tubes('th', [[(-.20, -.03, .22, 1), (-.15, -.02, .27, 1), (-.09, 0, .300, 1), (-.02, .01, .31, 1), (.05, 0, .25, 1), (.07, -.02, .17, 1), (.10, -.05, .12, 1)]], T, .0048, o)
        W2 = mat('reel', '#d9b27a', .6); [cyl('re', .055, .014, W2, o, (.13, 0, z)) for z in (.007, .133)]; cyl('rt', .046, .11, T, o, (.13, 0, .07)); tubes('rl', [[(.13 + .047 * math.cos(a), .047 * math.sin(a), .02 + .1 * a / 56, 1) for a in np.linspace(0, 56, 230)]], T, .004, o)
        [ball('pn', .012, mat('pin' + str(i), q, .3), o, (-.09 + .07 * math.cos(a), .07 * math.sin(a) - .01, .10), seg=12) for i, (a, q) in enumerate(((3.6, '#ffd23f'), (5.4, '#7ed0ff'), (4.5, '#ffffff')))]
    elif kind == 'joda':                                             # a green shirt sewn to a checked table cloth with big red stitches, held up at the chest (pose 'lift')
        C1 = mat('jshirt', '#3f8fc0', .85, .3); C2 = mat('jcream', '#f4ead2', .85); C3 = mat('jred', '#c8452f', .85); T = mat('thread', '#e0262e', .6); Y = -.01
        P = [(-.02, .10), (-.02, .43), (-.10, .455), (-.14, .425), (-.18, .455), (-.26, .43), (-.36, .33), (-.31, .275), (-.25, .325), (-.25, .10)]; q = len(P); mesh('js', [(x, Y - .008, z) for x, z in P] + [(x, Y + .008, z) for x, z in P], [tuple(range(q)), tuple(range(q, 2 * q))[::-1]] + [(i, i + q, (i + 1) % q + q, (i + 1) % q) for i in range(q)], C1, o, smooth=False)
        [ball('jb', (.010, .006, .010), C2, o, (-.14, Y - .012, z), seg=12) for z in (.37, .31, .25, .19)]
        [box('jc', (.056, .012, .056), C2 if (i + j) % 2 else C3, o, (.01 + i * .056, Y, .13 + j * .056), bev=0) for i in range(6) for j in range(6)]
        [tubes('jt', [[(-.045, Y - .011, z - .015 * k, 1), (.010, Y - .011, z + .015 * k, 1)]], T, .0050, o) for z in np.linspace(.125, .425, 7) for k in (-1, 1)]
    elif kind in ('remote', 'remotek'):                              # AC remote for one hand ("remote:r" with pose phone / think), same face on both sides. 'remotek' = lying on a table, back open, no cells in it
        top = o; o = empty('rmk', top, (0, 0, -.06) if kind == 'remote' else (0, 0, 0)); o.rotation_euler = (0 if kind == 'remote' else -1.3, 0, 0)
        W = mat('acw', '#eef1f3', .35, coat=.4); D = mat('blackp', '#151517', .3); box('rm', (.068, .026, .20), W, o, (0, 0, .02), bev=.012)
        if kind == 'remote':
            box('rs', (.050, .030, .052), mat('rmscr', '#a9e0c0', .3, emit=.8), o, (0, 0, -.035), bev=0)
            for i in range(6): cyl('rb', .0095, .032, mat('rmb' + str(i == 0), '#d8402f' if i == 0 else '#5b6b78', .4), o, ((-.015, .015)[i % 2], 0, .015 + .030 * (i // 2)), (math.pi / 2, 0, 0), bev=.002, n=16)
        else:
            box('rh', (.052, .004, .112), D, o, (0, -.0125, .01), bev=0); G = mat('spring', '#d9c27a', .25, metal=1)
            for k in (-1, 1): box('rw', (.021, .005, .104), mat('rmin', '#3a4148', .6), o, (k * .0125, -.0135, .01), bev=.002); tubes('rsp', [[(k * .0125 + .007 * math.cos(q), -.018 + .003 * math.sin(q), .040 + .0026 * q / 2, 1) for q in np.linspace(0, 19, 60)]], G, .0014, o); box('rc', (.012, .003, .006), G, o, (k * .0125, -.017, -.037), bev=0)
            box('rl', (.056, .008, .115), W, o, (.095, .008, .0), (0, .35, 0), bev=.004)
        o = top
    elif kind == 'ac':                                               # split AC for the back wall (dorm: [-.42, 1.62, 2.12]); its display ALWAYS shows 24
        W = mat('acw', '#eef1f3', .35, coat=.4); box('acb', (.98, .22, .31), W, o, bev=.045); box('acv', (.86, .03, .055), mat('acd', '#2a3036', .5), o, (0, -.10, -.105), bev=.004); box('acf', (.86, .07, .012), W, o, (0, -.135, -.125), (.5, 0, 0), bev=.004); box('acl', (.90, .006, .006), mat('acg', '#b9c2c8', .5), o, (0, -.111, -.045), bev=0)
        box('acs', (.24, .006, .125), mat('acd', '#2a3036', .5), o, (.32, -.1095, .055), bev=.002)
        c = bpy.data.curves.new('act', 'FONT'); c.body = '24'; c.size = .115; c.extrude = .002; c.align_x = 'CENTER'; c.materials.append(mat('led', '#2fe07a', .4, emit=1.6)); q = bpy.data.objects.new('act', c); q.location = (.30, -.113, .015); q.rotation_euler = (math.pi / 2, 0, 0); link(q, o); ball('acp', .010, mat('led', '#2fe07a', .4, emit=1.6), o, (.41, -.113, .055), seg=12)
        for x, h in ((-.26, '#d8402f'), (-.10, '#e8b23a'), (.08, '#d8402f')): mesh('acr', [(x + d, -.13 - .055 * i - .01 * math.sin(i * 1.7), -.13 - .034 * i + .014 * math.sin(i * 1.9 + x * 9)) for i in range(7) for d in (-.012, .012)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(6)], mat('rib' + h, h, .6), o, solid=.002)
    elif kind == 'cycle':                                            # bicycle side on, front wheel at +x (turn 180: front at -x). Front tyre pumped fat, REAR TYRE FLAT; 'show the wheels' only in silent at: shots
        R = mat('cyf', '#1f6fb0', .25, coat=1.); Q = mat('chrome', '#d5d8dd', .18, metal=1); B = mat('tyre2', '#26262a', .8); L = mat('leather', '#8a4f2a', .6, noise=.3, scale=60)
        def ty(x, zc, rr, mn, flat):
            Rr = []
            for i in range(64):
                a = 2 * math.pi * i / 64; ring = []
                for j in range(12):
                    b = 2 * math.pi * j / 12; r = rr + mn * math.cos(b); X, Y, Z = r * math.cos(a), mn * math.sin(b), zc + r * math.sin(a)
                    if flat and Z < .12: k = (.12 - Z) / .12; Y *= 1 + .9 * min(1, k); X *= 1 + .30 * min(1, k); Z = max(Z, .006 + .012 * (1 + math.cos(b)) * .5)
                    ring.append((x + X, Y, Z))
                Rr.append(ring)
            V, F = grid(Rr + [Rr[0]], True, False); mesh('cyt', V, F, B, o)
            tubes('cyr', [[(x + (rr - mn * .75) * math.cos(a), 0, zc + (rr - mn * .75) * math.sin(a), 1) for a in np.linspace(0, 6.5, 50)]], Q, .012, o); cyl('cyh', .026, .09, Q, o, (x, 0, zc), (math.pi / 2, 0, 0))
            tubes('cys', [[(x, (-1) ** i * .02, zc, 1), (x + (rr - mn) * math.cos(a), 0, zc + (rr - mn) * math.sin(a), 1)] for i, a in enumerate(np.linspace(0, 2 * math.pi, 19)[:-1])], Q, .0028, o)
        zf, zr = .305, .222; ty(.46, zf, .262, .043, False); ty(-.46, zr, .235, .042, True)
        S1, C1, H1, H0 = (-.17, 0, .62), (-.06, 0, .25), (.30, 0, .66), (.325, 0, .57); T = lambda *q: [(*v, 1) for v in q]
        tubes('cyfr', [T(S1, C1), T((-.165, 0, .60), H1), T(C1, H0), T(H1, H0)], R, .019, o); tubes('cyfs', [T((-.17, k * .03, .60), (-.46, k * .045, zr)) for k in (-1, 1)] + [T((-.06, k * .03, .25), (-.46, k * .045, zr)) for k in (-1, 1)] + [T((.33, k * .045, .555), (.46, k * .055, zf)) for k in (-1, 1)], R, .012, o)
        tubes('cyst', [T((-.17, 0, .60), (-.19, 0, .70)), T((.30, 0, .65), (.285, 0, .80))], Q, .014, o); ball('cysd', (.13, .07, .035), L, o, (-.19, 0, .725), seg=24); tubes('cyhb', [T((.285, 0, .80), (.30, -.10, .81), (.27, -.22, .80), (.20, -.25, .78)), T((.285, 0, .80), (.30, .10, .81), (.27, .22, .80), (.20, .25, .78))], Q, .012, o)
        for k in (-1, 1): tubes('cyg', [T((.255, k * .236, .795), (.185, k * .252, .775))], mat('blackp', '#151517', .4), .019, o)
        cyl('cyc', .075, .012, Q, o, (-.06, -.045, .25), (math.pi / 2, 0, 0)); tubes('cycr', [T((-.06, -.06, .25), (.03, -.07, .13))], Q, .010, o); box('cyp', (.09, .07, .02), mat('blackp', '#151517', .4), o, (.035, -.11, .13), bev=.005); tubes('cych', [T((-.06, -.05, .322), (-.46, -.05, zr + .03)), T((-.06, -.05, .178), (-.46, -.05, zr - .03))], mat('blackp', '#151517', .4), .005, o)
        for x, z, r in ((.46, zf, .335), (-.46, zr, .305)): m = 26; V, F = grid([[(x + r * math.cos(a), y, z + r * math.sin(a)) for a in np.linspace(.75 if x > 0 else .35, 2.45 if x > 0 else 2.9, m)] for y in (-.042, 0, .042)], False, False); mesh('cymg', V, F, Q, o, solid=.005)
        lathe('cylm', [(0, .035, .035), (.03, .045, .045), (.05, .02, .02)], mat('headl', '#fff2c4', .2, emit=2.4), o, (.36, 0, .70)); tubes('cysk', [T((-.40, .05, zr), (-.36, .17, .01))], Q, .010, o)
    elif kind == 'pump':                                             # floor air pump, base on the ground at the origin; hold "pump" + pose "pump" = really pumping (the handle follows the hands)
        R = mat('pumpr', '#d8402f', .3, coat=.8); Q = mat('chrome', '#d5d8dd', .18, metal=1); K1 = mat('blackp', '#151517', .4); box('pb', (.26, .10, .025), K1, o, (0, 0, .013)); cyl('pc', .036, .58, R, o, (0, 0, .31)); cyl('pt', .042, .04, Q, o, (0, 0, .60))
        cyl('pgg', .05, .03, mat('cream', '#f4ead2', .4, coat=.5), o, (0, -.045, .50), (math.pi / 2, 0, 0)); box('pgn', (.006, .004, .05), R, o, (.01, -.064, .51), (0, .5, 0), bev=0)
        tubes('phs', [[(0, .03, .06, 1), (.12, .05, .03, 1), (.26, .04, .10, 1), (.34, .02, .05, 1)]], K1, .010, o)
        h = empty('pumph', o, (0, 0, .80)); tubes('pr', [[(0, 0, 0, 1), (0, 0, -.26, 1)]], Q, .010, h); tubes('ph', [[(-.15, 0, 0, 1), (.15, 0, 0, 1)]], K1, .021, h)
    elif kind in ('dabba', 'dabbao', 'dabbae'):                      # round sweet tin from home: closed / open and full of pinnian / open and empty (crumbs). Hold "dabba" with pose 'drive'
        R = mat('tinred', '#b3262e', .35, coat=.5); G = mat('gold', '#e8b23a', .25, metal=1); Z = mat('steel', '#b9bcc2', .25, metal=1)
        lathe('tin', [(0, .118, .118), (.006, .125, .125), (.124, .125, .125), (.130, .125, .125)], R, o, solid=.004, caps=False, n=48); cyl('tb', .121, .008, Z, o, (0, 0, .006), n=48)
        for z in (.016, .114): lathe('tg', [(z - .006, .127, .127), (z + .006, .127, .127)], G, o, solid=.003, caps=False, n=48)
        for i in range(12): a = i * math.pi / 6; ball('td', (.013, .013, .017), G, o, (.124 * math.cos(a), .124 * math.sin(a), .065), seg=12)
        if kind == 'dabba': cyl('tl', .131, .030, R, o, (0, 0, .137), n=48); cyl('tlg', .085, .006, G, o, (0, 0, .154), n=48); cyl('tlr', .070, .007, R, o, (0, 0, .155), n=48)
        else:
            cyl('ti', .119, .004, Z, o, (0, 0, .013), n=48); rg = random.Random(5); P = mat('pinni', '#c98a3a', .75, col2='#8a5422', scale=38, noise=.5); N = mat('nut', '#f0dcb0', .6)
            if kind == 'dabbao':
                cyl('tf', .116, .07, P, o, (0, 0, .055), n=40)
                for i in range(12):
                    r, a, z = ((.082, i * 2 * math.pi / 8, .112) if i < 8 else (.036, i * 2 * math.pi / 4 + .4, .145)); x, y = r * math.cos(a), r * math.sin(a)
                    ball('pn', .036, P, o, (x, y, z), seg=20); ball('nt', (.011, .007, .006), N, o, (x, y - .006, z + .034), (0, 0, a), seg=10)
            else:
                for i in range(34): r, a = .105 * math.sqrt(rg.random()), rg.uniform(0, 6.28); ball('cr', rg.uniform(.003, .009), P, o, (r * math.cos(a), r * math.sin(a), .019), seg=8)
    elif kind == 'pinni':                                            # one pinni for one hand ("pinni:r" with pose phone / think)
        ball('pn', .042, mat('pinni', '#c98a3a', .75, col2='#8a5422', scale=38, noise=.5), o, (0, -.01, -.02), seg=24); ball('nt', (.012, .007, .010), mat('nut', '#f0dcb0', .6), o, (.0, -.050, -.012), seg=10)
    elif kind in ('khussa', 'khussak'):                              # embroidered leather shoe side on, curled toe at +x, sole at the origin; 'khussak' = crumpled newspaper stuffed inside. Hold with pose 'lift'
        L = mat('khl', '#a3232b', .42, coat=.4); G = mat('gold', '#e8b23a', .25, metal=1); B = mat('khs', '#c99a62', .7); I = mat('khi', '#5a2f1c', .9)
        wd = lambda x: .062 * math.sqrt(max(0, 1 - ((x + .115) / .062) ** 2)) if x < -.115 else .062 - .012 * math.sin(math.pi * (x + .115) / .16) + .010 * max(0, x) / .05 if x < .05 else .072 * math.sqrt(max(0, 1 - ((x - .05) / .135) ** 1.7))
        xs = [-.177 + .354 * (1 - math.cos(math.pi * i / 40)) / 2 + .003 for i in range(41)]; out = [(x, -wd(x)) for x in xs] + [(x, wd(x)) for x in xs[::-1]]
        V, F = grid([[(x * 1.03, y * 1.10, z) for x, y in out] for z in (0, .016)]); mesh('khso', V, F, B, o, smooth=False); X0 = .005
        V, F = grid([[(x, y * .96, z) for x, y in out] for z in (.016, .020)]); mesh('khin', V, F, I, o, smooth=False)
        q = [(x, -wd(x)) for x in xs[::-1] if x < X0 + .02] + [(x, wd(x)) for x in xs if x < X0 + .02]; top = lambda x: .082 + .020 * max(0, (-x - .10) / .07) ** 2
        R = [[(x, y * (1 - .10 * u), .014 + (top(x) - .014) * u) for x, y in q] for u in (0, .35, .7, 1)]; V, F = grid(R, False, False); mesh('khw', V, F, L, o, solid=.006); tubes('khr', [[(*v, 1) for v in R[-1]]], G, .0045, o); tubes('khr2', [[(x, y * 1.02 + (.004 if y > 0 else -.004), z - .014) for x, y, z in R[-1]]], G, .0020, o)
        ht = lambda x: .100 - .066 * ((x - X0) / (.185 - X0)) ** 1.15; vx = [X0 + (.183 - X0) * i / 16 for i in range(17)]; arc = lambda x, m=1.: [(x - .018 * math.sin(a), wd(x) * m * math.cos(a), .014 + (ht(x) - .014) * m * math.sin(a) ** .8) for a in (math.pi * j / 18 for j in range(19))]
        V, F = grid([arc(x) for x in vx], False, False); mesh('khv', V, F, L, o, solid=.006); tubes('khe', [[(*v, 1) for v in arc(X0, 1.03)]], G, .0050, o); tubes('khe2', [[(*v, 1) for v in arc(X0 + .018, 1.05)]], G, .0022, o)
        for x, r in ((.052, .0075), (.082, .0075), (.110, .0065), (.134, .0055)):
            for k in (3, 6, 9, 12, 15): v = arc(x, 1.03)[k]; ball('khd', r, G, o, v, seg=12)
        [ball('khd', .0065, G, o, (x, s * (wd(x) * .97 + .003), .046), seg=12) for x in (-.03, -.06, -.09, -.12, -.15) for s in (-1, 1)]
        tubes('kht', [[(.150, 0, .026, 1.5), (.178, 0, .030, 1.25), (.202, 0, .050, 1.), (.205, 0, .082, .8), (.182, 0, .098, .6), (.166, 0, .086, .45)]], L, .0150, o); ball('khp', .010, G, o, (.166, 0, .084), seg=12)
        if kind == 'khussak': crumple(o, (-.045, 0, .088), .050, 3); crumple(o, (-.105, .004, .094), .047, 7)
    elif kind == 'akhbar': crumple(o, (0, 0, .045), .050, 11); crumple(o, (.03, .13, .045), .052, 17); crumple(o, (-.10, -.10, .038), .042, 23)      # three crumpled newspaper balls for a table
    elif kind == 'suitcase': box('sc', (.42, .18, .32), mat('suitcase', '#8c2f2b', .5), o, (0, 0, .17), bev=.04); box('sh', (.16, .03, .03), mat('blackp', '#151517', .4), o, (0, 0, .36))
    elif kind == 'bagopen':                                          # open suitcase bursting with presents, for a table at .56
        R = mat('suitcase', '#8c2f2b', .5); K1 = mat('blackp', '#151517', .4); box('bt', (.84, .42, .15), R, o, (0, 0, .078), bev=.035); box('bz', (.85, .43, .014), mat('gold', '#e8b23a', .25, metal=1), o, (0, 0, .140), bev=.004); box('bh', (.18, .03, .03), K1, o, (0, -.225, .08)); q = box('bl', (.84, .10, .36), R, o, (0, .25, .28), (-.30, 0, 0), bev=.035)
        for i, (x, y, z, c) in enumerate(((-.29, -.06, .175, '#c0553d'), (-.28, -.05, .225, '#5b8a5a'), (-.30, -.07, .272, '#e6d9f2'), (.02, .06, .18, '#3f7f9b'), (.29, .07, .18, '#d9a441'), (.28, .06, .23, '#c0426a'))): box('bc', (.25, .28, .050), mat('bcl' + c, c, .9, .4, noise=.4, scale=120), o, (x, y, z), (.04 * (-1) ** i, .05 * (-1) ** i, .1 * (-1) ** i), bev=.022)
        for x, y, z, s1, c, c2, a in ((.02, -.06, .235, .17, '#3f7f9b', '#e0a63a', .2), (.13, .08, .29, .13, '#c8392f', '#f4ead2', -.4)): g = empty('bg', o, (x, y, z)); g.rotation_euler = (0, 0, a); box('bgf', (s1, s1, s1 * .8), mat('gift' + c, c, .6), g); box('bgr', (s1 * .18, s1 * 1.03, s1 * .83), mat('rib' + c2, c2, .5), g, bev=.003); box('bgr', (s1 * 1.03, s1 * .18, s1 * .83), mat('rib' + c2, c2, .5), g, bev=.003)
        B = mat('teddy', '#b9793f', .95, .6, noise=.5, scale=90); W = mat('teddy2', '#ecd0a0', .9); K2 = mat('pupil', '#050404', .1, coat=.8); t = empty('bte', o, (.30, -.08, .30)); t.rotation_euler = (.1, 0, -.15); ball('tb', (.085, .075, .09), B, t); ball('th', (.082, .078, .076), B, t, (0, -.01, .135)); ball('tm', (.036, .026, .028), W, t, (0, -.080, .118)); ball('tn', (.012, .010, .009), K2, t, (0, -.106, .128), seg=12)
        for k in (-1, 1): ball('te', (.030, .018, .030), B, t, (k * .062, 0, .198)); ball('ti', (.018, .010, .018), W, t, (k * .062, -.014, .198), seg=12); ball('ty', .011, K2, t, (k * .030, -.080, .152), seg=12); ball('ta', (.030, .030, .058), B, t, (k * .088, -.045, .02), (.5, k * .5, 0))
        c = lathe('bcu', [(0, .095, .095), (.03, .095, .095)], mat('cream', '#f4ead2', .7), o, (-.12, -.13, .285), sub=0); c.rotation_euler.x = 1.25; tubes('bcr', [[(.095 * math.cos(a), .095 * math.sin(a), .026, 1) for a in np.linspace(0, 6.6, 36)]], mat('gold', '#e8b23a', .25, metal=1), .010, c)
        [box('bch', (.009, l, .005), K2, c, (l * .5 * math.sin(a), l * .5 * math.cos(a), .034), (0, 0, -a), bev=0) for l, a in ((.070, .9), (.050, -.8))]; [ball('bcd', .006, K2, c, (.075 * math.cos(a), .075 * math.sin(a), .032), seg=8) for a in np.linspace(0, 5.76, 12)]
    elif kind in ('tolr', 'tolg'):                                   # luggage scale on the floor with a big dial: 'tolr' = far too heavy, fat bag, needle in the red; 'tolg' = slim bag, needle just in the green
        fat = kind == 'tolr'; S = mat('steel', '#b9bcc2', .25, metal=1); K1 = mat('blackp', '#151517', .4); R = mat('suitcase', '#8c2f2b', .5); W = mat('dialw', '#f7f5ee', .5, emit=.15); w, d, h = (.50, .34, .46) if fat else (.48, .20, .42)
        box('tb', (.98, .46, .06), K1, o, (.10, 0, .03), bev=.015); box('tp', (.62, .42, .02), S, o, (-.06, 0, .07), bev=.006); X = -.09
        if fat: q = ball('bag', 1, R, o, (X, 0, .08 + h / 2), seg=48); q.data.vertices.foreach_set('co', [c for v in q.data.vertices for c in [math.copysign(abs(a) ** .42, a) * r for a, r in zip(v.co, (w / 2, d / 2, h / 2))]])
        else: box('bag', (w, d, h), R, o, (X, 0, .08 + h / 2), bev=.045)
        for k in (-1, 1): box('str', (.045, d + .016, h + .012), mat('leather', '#8a4f2a', .6, noise=.3, scale=60), o, (X + k * .13, 0, .08 + h / 2), bev=.02 if not fat else .05); box('bu', (.06, .012, .04), mat('gold', '#e8b23a', .25, metal=1), o, (X + k * .13, -d / 2 - .012, .08 + h * .55), bev=.004)
        tubes('bh', [[(X - .08, 0, .08 + h - .01, 1), (X - .07, 0, .08 + h + .05, 1), (X + .07, 0, .08 + h + .05, 1), (X + .08, 0, .08 + h - .01, 1)]], K1, .014, o)
        if fat: box('sl', (.10, .012, .16), mat('bcl#e0a63a', '#e0a63a', .9, .4), o, (X - .20, -d / 2 + .005, .08 + h * .30), (-.15, .15, 0), bev=.004); box('sl', (.09, .012, .13), mat('bcl#3f7f9b', '#3f7f9b', .9, .4), o, (X + .02, -d / 2 - .010, .08 + h * .24), (-.1, -.2, 0), bev=.004)
        D = empty('dial', o, (.42, -.10, .50)); cyl('ps', .024, .40, S, o, (.42, -.04, .24)); cyl('dr', .185, .07, mat('dialr', '#28536b', .35, coat=.5), D, (0, .02, 0), (math.pi / 2, 0, 0)); cyl('df', .165, .012, W, D, (0, -.018, 0), (math.pi / 2, 0, 0), bev=.002)
        an = lambda v: math.radians(-120 + 240 * v)                  # v 0..1 clockwise from the left, .5 = straight up = the limit
        for a, b2, c in ((0, .5, '#2fa050'), (.5, 1, '#d8302a')): V, F = grid([[(r * math.sin(an(a + (b2 - a) * i / 30)), -.0265, r * math.cos(an(a + (b2 - a) * i / 30))) for i in range(31)] for r in (.118, .152)], False, False); mesh('arc', V, F, mat('arc' + c, c, .5, emit=.35), D, smooth=False, solid=.002)
        for v, s0 in ((.06, '0'), (.5, '30'), (.94, '60')): c = bpy.data.curves.new('dt', 'FONT'); c.body = s0; c.size = .058; c.extrude = .001; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(K1); q = bpy.data.objects.new('dt', c); q.location = (.088 * math.sin(an(v)), -.027, .088 * math.cos(an(v))); q.rotation_euler = (math.pi / 2, 0, 0); link(q, D)
        a = an(.79 if fat else .40); tubes('nd', [[(-.03 * math.sin(a), -.034, -.03 * math.cos(a), 1.3), (.135 * math.sin(a), -.034, .135 * math.cos(a), .5)]], mat('needle', '#111114', .4), .010, D); ball('nc', (.020, .012, .020), K1, D, (0, -.034, 0), seg=16)
    elif kind == 'gift': box('gf', (.22, .18, .16), mat('gift', '#3f7f9b', .6), o, (0, 0, .08)); box('rb', (.035, .185, .165), mat('ribbon', '#e0a63a', .5), o, (0, 0, .08)); box('rb', (.225, .035, .165), mat('ribbon', '#e0a63a', .5), o, (0, 0, .08))
    elif kind == 'book': box('bk', (.20, .035, .27), mat('book', '#1f6f63', .5), o, (0, 0, .135)); box('bp', (.185, .038, .25), mat('paper', '#f4f0e6', .8), o, (.012, 0, .135), bev=0)
    elif kind == 'basket': lathe('bas', [(0, .10, .10), (.10, .15, .15), (.13, .16, .16)], mat('weave', '#e3cf9d', .95, col2='#b98f4e', scale=30, wave='X'), o); [ball('fr', .05, mat('frb', '#c0392b', .35, coat=.3), o, (.07 * math.cos(i * 1.3), .07 * math.sin(i * 1.3), .13 + .02 * (i % 2)), seg=14) for i in range(6)]
    elif kind == 'cooker':                                           # steel pressure cooker with a black handle and the whistle weight on its lid; on the chulha (z +.098), or hold "cooker" with pose lift
        T = mat('steelc', '#c9ccd2', .22, metal=1); D = mat('blackp', '#151517', .4); lathe('ck', [(0, .100, .100), (.012, .122, .122), (.10, .128, .128), (.150, .124, .124), (.158, .134, .134), (.170, .134, .134)], T, o, n=48)
        lathe('ckr', [(.170, .131, .131), (.182, .131, .131)], mat('gasket', '#a03a2c', .5), o, n=48); lathe('ckl', [(.180, .134, .134), (.192, .132, .132), (.215, .100, .100), (.228, .050, .050), (.232, .010, .010)], T, o, n=48)
        box('ckh', (.17, .040, .030), D, o, (.205, 0, .192), bev=.012); box('ckh2', (.15, .036, .026), D, o, (.200, 0, .155), bev=.011); box('ckk', (.045, .040, .028), D, o, (-.150, 0, .160), bev=.011)
        cyl('ckp', .012, .030, T, o, (0, 0, .240), n=20); lathe('ckw', [(.248, .022, .022), (.256, .030, .030), (.282, .030, .030), (.292, .020, .020), (.300, .016, .016)], D, o, n=24); cyl('ckv', .012, .012, mat('lid', '#c0392b', .4), o, (.062, -.045, .216), n=16)
    elif kind in ('chulha', 'chulhaj'):                              # two-burner gas stove, COLD (both knobs off, no flame), base at the origin, burners at x -.15 and .15, grate top at z .098. 'chulhaj' = burning on the left burner
        T = mat('steel', '#b9bcc2', .25, metal=1); D = mat('blackp', '#151517', .4); box('cht', (.62, .34, .060), T, o, (0, 0, .035), bev=.012)
        for x in (-.15, .15):
            cyl('chd', .100, .006, D, o, (x, .02, .068), n=40); cyl('chb', .046, .022, mat('brass', '#c99a3a', .3, metal=1), o, (x, .02, .080), n=32); cyl('chc', .030, .008, D, o, (x, .02, .094), n=24)
            for a in range(4): q = box('chg', (.080, .010, .012), D, o, (x + .085 * math.cos(a * math.pi / 2 + .785), .02 + .085 * math.sin(a * math.pi / 2 + .785), .092), (0, 0, a * math.pi / 2 + .785), bev=.003)
            cyl('chn', .024, .026, D, o, (x, -.180, .036), (math.pi / 2, 0, 0), n=24); box('chm', (.005, .006, .032), mat('dialw', '#f7f5ee', .5, emit=.15), o, (x, -.194, .036), bev=0)
        if kind == 'chulhaj': [ball('chf', (.008, .008, .020), mat('flameb', '#4aa3ff', .5, emit=6.), o, (-.15 + .056 * math.cos(i * .524), .02 + .056 * math.sin(i * .524), .090), seg=10) for i in range(12)]
    elif kind == 'maachis':                                          # closed, unused match box
        box('mb', (.115, .070, .034), mat('gift', '#3f7f9b', .6), o, (0, 0, .018), bev=.003); box('mbl', (.085, .048, .003), mat('gold', '#e8b23a', .25, metal=1), o, (0, 0, .036), bev=0); box('mbs', (.112, .003, .026), mat('leather', '#8a4f2a', .6, noise=.3, scale=60), o, (0, -.036, .018), bev=0)
    elif kind in ('tubw', 'tub', 'tubp'):                             # blue wash tub on a table: 'tubw' white washing, 'tub' = the same with a red chunni thrown in, 'tubp' = everything came out pink
        B = mat('tubb', '#2f7fb5', .35, coat=.4); lathe('tb', [(0, .19, .15), (.02, .20, .16), (.17, .27, .21), (.19, .285, .225)], B, o, n=48, sub=1, caps=False, solid=.012); cyl('tbf', .19, .01, B, o, (0, 0, .01)); [ball('tbh', (.045, .03, .016), B, o, (k * .30, 0, .175)) for k in (-1, 1)]
        pk = kind == 'tubp'; A = mat('wpink' if pk else 'wwhite', '#f48fb8' if pk else '#f6f4ee', .9, .4, noise=.5, scale=60); A2 = mat('wpink2' if pk else 'wwhite2', '#f7b3cd' if pk else '#e3e6ea', .9, .4, noise=.5, scale=60); cyl('tbw', .245, .01, mat('wapink' if pk else 'water', '#ef7fae' if pk else '#bfe0ee', .1), o, (0, 0, .135)).scale = (1, .78, 1)
        from mathutils import noise as mn
        for i, (x, y, z, r) in enumerate(((-.13, .03, .17, .10), (.02, .06, .20, .12), (.14, .03, .17, .10), (-.05, -.06, .19, .10), (.09, -.07, .17, .09), (-.16, -.05, .15, .07))):
            q = ball('tbc', (r, r * .9, r * .75), A if i % 2 else A2, o, (x, y, z), (i, i * .7, i * 1.3), seg=40)
            for v in q.data.vertices: n = v.co.normalized(); v.co *= 1 + .30 * abs(mn.noise(n * 2.6 + Vector((i * 3., 1, 2)))) + .10 * mn.noise(n * 6 + Vector((i, 4, 2)))
        W = mat('foam', '#ffffff', .2, coat=.6); rg = random.Random(4); [ball('tbs', rg.uniform(.010, .026), W, o, (.235 * math.cos(a), .180 * math.sin(a), .172 + rg.uniform(0, .02)), seg=14) for a in np.linspace(0, 6.1, 34)]
        if kind != 'tubw':
            R = mat('chunni', '#d3122a', .7, .5, noise=.3, scale=90); G = mat('gold', '#e8b23a', .25, metal=1); P = [(-.10, .02, .30), (.0, -.05, .315), (.07, -.13, .285), (.10, -.215, .235), (.115, -.262, .185), (.12, -.262, .11), (.125, -.255, .04)]
            Rr = [[(x + (u - .5) * (.10 + .022 * i), y - .010 * math.sin(u * 19), z + (.010 * math.sin(u * 19) if i < 4 else 0)) for u in np.linspace(0, 1, 34)] for i, (x, y, z) in enumerate(P)]; V, F = grid(Rr, False, False); mesh('chu', V, F, R, o, sub=1, solid=.008); tubes('chg', [[(x, y - .006, z, 1) for x, y, z in Rr[-1]]], G, .007, o)
    elif kind == 'rassi':                                            # clothes line 1.7 m wide, everything on it pink, one red chunni in the middle; rope at the origin, clothes hang down .5
        A = mat('wpink', '#f48fb8', .9, .4); A2 = mat('wpink2', '#f7b3cd', .9, .4); R = mat('chunni', '#d3122a', .7, .5); G = mat('gold', '#e8b23a', .25, metal=1); PG = mat('peg', '#e8c27a', .6); tubes('rs', [[(x, 0, -.02 * (1 - (x / 1.3) ** 2), 1) for x in np.linspace(-1.3, 1.3, 20)]], mat('rope', '#d8cdbb', .8), .006, o)
        def pan(T1, T2, B2, B1, m, f=5, amp=.014):                   # a hanging piece of cloth between 4 corners (x, z), folds grow to the hem
            Rr = [[((T1[0] * (1 - u) + T2[0] * u) * (1 - w) + (B1[0] * (1 - u) + B2[0] * u) * w, amp * (.25 + w) * math.sin(u * f * 3.14), (T1[1] * (1 - u) + T2[1] * u) * (1 - w) + (B1[1] * (1 - u) + B2[1] * u) * w) for u in np.linspace(0, 1, 26)] for w in np.linspace(0, 1, 10)]; V, F = grid(Rr, False, False); mesh('pn', V, F, m, o, sub=1, solid=.010)
        def peg(*X): [box('pg', (.014, .030, .055), PG, o, (x, -.004, -.012), bev=.004) for x in X]
        for x, m in ((-.56, A), (.56, A2)):                            # shirts
            pan((x - .15, -.02), (x + .15, -.02), (x + .16, -.50), (x - .16, -.50), m); pan((x - .15, -.02), (x - .12, -.14), (x - .20, -.30), (x - .27, -.24), m, 1); pan((x + .12, -.14), (x + .15, -.02), (x + .27, -.24), (x + .20, -.30), m, 1); peg(x - .12, x + .12)
            tubes('co', [[(x + .055 * math.cos(a), -.016, -.03 + .035 * math.sin(a), 1) for a in np.linspace(3.14, 6.28, 12)]], mat('wpd', '#d9608f', .8), .009, o); [ball('bn', (.009, .005, .009), mat('wpd', '#d9608f', .8), o, (x, -.026, -.12 - .08 * i), seg=12) for i in range(4)]
        pan((-.17, -.02), (.17, -.02), (.19, -.60), (-.19, -.60), R, 7); tubes('cg', [[(x, -.016 - .010 * abs(math.sin(x * 40)), -.585, 1) for x in np.linspace(-.185, .185, 40)]], G, .009, o); peg(-.15, .15)
        for x in (-.245, .245): pan((x - .03, -.02), (x + .03, -.02), (x + .03, -.17), (x - .03, -.17), A2, 1, .004); ball('sk', (.030, .055, .026), A2, o, (x, -.03, -.175)); peg(x)
    elif kind == 'carrom':                                           # carrom board for a table (base at the origin, .56): coins scattered, powder, striker; the red queen is MISSING (see 'rani')
        Y = mat('ply', '#e9c98f', .35, coat=.5, col2='#dfb978', scale=9, wave='X'); W = mat('cframe', '#3a2013', .4, coat=.4); K1 = mat('blackp', '#151517', .4); R = mat('cred', '#c0281e', .45); L = mat('cline', '#2b2320', .6)
        box('cb', (.50, .50, .02), Y, o, (0, 0, .012), bev=.004)
        for k in (-1, 1): box('cf', (.56, .032, .046), W, o, (0, k * .262, .024), bev=.008); box('cf', (.032, .56, .046), W, o, (k * .262, 0, .024), bev=.008)
        for i in (-1, 1):
            for j in (-1, 1): cyl('cp', .027, .003, K1, o, (i * .216, j * .216, .0225), bev=.0005); cyl('cd', .0125, .002, R, o, (i * .158, j * .158, .0226), bev=.0004)
        for k in (-1, 1):
            for q in (.145, .171): box('cl', (.316, .003, .002), L, o, (0, k * q, .0222), bev=0); box('cl', (.003, .316, .002), L, o, (k * q, 0, .0222), bev=0)
        for r, m in ((.075, L), (.022, R)): tubes('cr', [[(r * math.cos(a), r * math.sin(a), .0222, 1) for a in np.linspace(0, 6.2832, 40)]], m, .0016, o)
        for x, y, r in ((-.04, -.10, .030), (.09, .03, .022), (-.11, .05, .018)): cyl('pw', r, .0012, mat('powder', '#fbf8f0', .95), o, (x, y, .0226), bev=.0003)
        A = mat('cwhite', '#f3e3bd', .3, coat=.5); B = mat('cblack', '#2a2022', .3, coat=.5)
        for i, (x, y) in enumerate(((.015, .035), (-.045, .01), (.05, -.02), (-.02, -.045), (.10, .085), (-.095, .10), (-.13, -.02), (.125, -.06), (.03, .12), (-.07, -.085), (.07, .05))): cyl('cn', .0165, .009, A if i % 2 else B, o, (x, y, .027), bev=.002); cyl('ci', .009, .0095, A if i % 2 else B, o, (x, y, .0275), bev=.002)
        cyl('st', .0235, .011, mat('striker', '#3f8fd0', .25, coat=.6), o, (.055, -.158, .028), bev=.002); cyl('sti', .012, .0115, mat('cline2', '#ffffff', .4), o, (.055, -.158, .0285), bev=.002)
    elif kind == 'rani':                                             # the red carrom queen, drawn big, face to us, for one hand ("rani:r" with pose phone / think)
        cyl('rn', .052, .020, mat('cred', '#c0281e', .45), o, (0, -.014, -.062), (.55, 0, 0), bev=.006); cyl('rg', .038, .022, mat('gold', '#e8b23a', .25, metal=1), o, (0, -.014, -.062), (.55, 0, 0), bev=.003); cyl('ri', .030, .024, mat('cred', '#c0281e', .45), o, (0, -.014, -.062), (.55, 0, 0), bev=.003)
    elif kind in ('cal', 'calr', 'calh'):                            # wall calendar JANUARY 2026, two days crossed off, face to -y, centre at the origin (dorm wall: [.42, 1.69, 1.62]); 'calr' = the year ringed in red; 'calh' = small, for two hands (pose 'lift')
        top = o; o = empty('calk', top); o.scale = (.56,) * 3 if kind == 'calh' else (1,) * 3; K1 = mat('calk', '#1d2026', .6); Rd = mat('calr', '#d8281f', .5, emit=.25); Wh = mat('calw', '#fbf8f0', .8, emit=.10)
        def txt(s0, x, z, sz, m, y=-.0135): c = bpy.data.curves.new('ct', 'FONT'); c.body = s0; c.size = sz; c.extrude = .0008; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.materials.append(m); q = bpy.data.objects.new('ct', c); q.location = (x, y, z); q.rotation_euler = (math.pi / 2, 0, 0); link(q, o)
        box('cb', (.62, .014, .80), Wh, o, bev=.004); box('ch', (.62, .018, .25), mat('calb', '#1f6f8c', .5), o, (0, -.001, .275), bev=.004); cyl('cr', .012, .64, mat('steel', '#b9bcc2', .25, metal=1), o, (0, 0, .405), (0, math.pi / 2, 0)); box('cn', (.02, .03, .02), K1, o, (0, .0, .43), bev=.002)
        txt('2026', 0, .300, .175, mat('caly', '#ffe27a', .5, emit=.35)); txt('JANUARY', 0, .185, .058, mat('calw2', '#ffffff', .6, emit=.3))
        for j in range(7): txt('SMTWTFS'[j], -.246 + .082 * j, .112, .040, Rd if j == 5 else K1)
        for d in range(1, 32):
            j, r = (d + 3) % 7, (d + 3) // 7; x, z = -.246 + .082 * j, .040 - .088 * r; box('cc', (.074, .004, .078), mat('calc', '#e6ecef', .8), o, (x, -.0075, z), bev=.001); txt(str(d), x, z, .042, Rd if j == 5 else K1, -.0105)
            if d < 3: tubes('cx', [[(x - .032, -.016, z - .032, 1), (x + .032, -.016, z + .032, 1)], [(x - .032, -.016, z + .032, 1), (x + .032, -.016, z - .032, 1)]], Rd, .0055, o)
        if kind == 'calr': tubes('co', [[(.265 * math.cos(a * .2), -.022, .300 + .092 * math.sin(a * .2), 1) for a in range(33)]], Rd, .009, o)
        o = top
    elif kind == 'wall':  box('pw', (.10, 2.4, 3.0), mat('mudw', '#c99a6a', .95, noise=.6, scale=8), o, (0, .2, 1.5), bev=.01)
    elif kind == 'table': table((0, 0), **k); [setattr(x, 'parent', o) for x in bpy.data.objects if x.parent is None and x.name.split('.')[0] in ('top', 'tc', 'tl')]
    else: raise SystemExit('unknown prop ' + kind)
    return o
