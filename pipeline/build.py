"""Render one episode.  Usage: python3 build.py episodes/ep08_ahmed.py  -> prints output mp4 path.
Episode file defines EP = dict(series_ur, series_en, slug, number, next_ur, next_en, follow, end_line, caption, scenes)
scenes = [(draw_fn, zoom_dir(+1/-1), [(speaker, urdu_display, urdu_spoken_or_None, english), ...]), ...]"""
import sys, os, json, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import render as R, renderd as RD, art

path = sys.argv[1]
spec = importlib.util.spec_from_file_location("ep", path); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
ep = mod.EP
n = ep["number"]
out = os.path.join(HERE, "out", f"{ep['slug']}-ep{n:02d}"); os.makedirs(out, exist_ok=True)
digits = "۰۱۲۳۴۵۶۷۸۹"
R.SERIES_UR, R.SERIES_EN = ep["series_ur"], ep["series_en"]
R.EP_UR, R.EP_EN = "".join(digits[int(d)] for d in str(n)), str(n)
R.NEXT_UR, R.NEXT_EN = ep["next_ur"], ep["next_en"]
R.FOLLOW = ep.get("follow", f"Follow for Part {n + 1}")
faces, script = {}, []
for i, (fn, z, lines) in enumerate(ep["scenes"], 1):
    fn().final().save(f"{out}/bg{i}.png"); faces[i] = art.LAST_FACES
    script.append((f"bg{i}.png", z, lines))
json.dump(faces, open(f"{out}/faces.json", "w"))
print(RD.build(out, script, ep["end_line"], f"{out}/faces.json", f"{ep['slug']}-ep{n:02d}.mp4"))
