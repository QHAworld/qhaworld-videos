"""Talking close-ups for Green Valley Tales with the Lion Boss talk2 engine.
python3 talk.py jobs.json [preview.jpg]   jobs: talk2 jobs with who in m/b/t/o (faces.json gives the face points)."""
import sys, os, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(H), 'lion'))
import talk2, numpy as np, cv2
F = json.load(open(H + '/faces.json'))
for k, v in F.items():
    talk2.LM['gv_' + k] = {a: ([tuple(x) for x in b] if a in ('eyes', 'ears') else (tuple(b) if isinstance(b, list) else b)) for a, b in v.items()}
J = json.load(open(sys.argv[1]))
for j in J: j['who'] = 'gv_' + j['who'] if not j['who'].startswith('gv_') else j['who']
if len(sys.argv) > 2:
    R = []
    for j in J:
        a = talk2.speech(j)[0]; b = int(np.argmax(a)) if a.max() > 0 else 12; fs = sorted({0, max(1, b - 3), b, min(j['n'] - 1, b + 3), j['n'] // 2, j['n'] - 1})
        o = talk2.run(j, fs); R.append(np.concatenate([cv2.resize(f, (324, 576), interpolation=cv2.INTER_AREA) for f in (o + o)[:6]], 1))
    cv2.imwrite(sys.argv[2], np.concatenate(R))
else:
    for j in J:
        if not os.path.exists(j['out']): talk2.run(j)
