"""python3 make_card.py posts/<date>-<slug>.json  ->  posts/<date>-<slug>.png
post json: {"kicker": "IAS 16", "title": "Property, Plant<br>and Equipment", "points": ["...", ...4-5 items], "photo": "photos/desk.png"}"""
import sys, json, os, html
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); src = os.path.abspath(sys.argv[1]); P = json.load(open(src))
pts = P['points']; assert 3 <= len(pts) <= 6, 'use 3-6 points'
long_ = max(len(p) for p in pts)
ts = 33 if long_ <= 48 else 30 if long_ <= 60 else 27
pad = {3: 30, 4: 24, 5: 20, 6: 14}[len(pts)]
rows = ''.join(f'<div class="s"><div class="n">{i+1:02d}</div><div class="t">{html.escape(p)}</div></div>' for i, p in enumerate(pts))
t = open(H + '/card_template.html').read()
for k, v in {'__PHOTO__': 'file://' + os.path.join(H, P['photo']), '__KICKER__': html.escape(P.get('kicker', '')), '__TITLE__': P['title'],
             '__POINTS__': rows, '__SIZE__': str(P.get('size', 68)), '__TS__': str(ts), '__PAD__': str(pad)}.items(): t = t.replace(k, v)
tmp = src[:-5] + '.html'; open(tmp, 'w').write(t); out = src[:-5] + '.png'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350}); pg.goto('file://' + tmp); pg.wait_for_timeout(600)
    # the points must not run into the footer
    bottom = pg.evaluate("document.querySelector('.steps').getBoundingClientRect().bottom"); pg.screenshot(path=out); b.close()
os.remove(tmp); print(out, 'points end at', int(bottom), '(must be < 1180)')
