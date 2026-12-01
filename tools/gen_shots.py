"""Make candidate pictures for a series episode (free SD-Turbo on CPU, ~30 s each).

Usage: python3 -I tools/gen_shots.py films/<slug>/episode.json [CANDIDATES=2]
episode.json must contain "prompts": {shot_name: "what the picture shows (with the character's look)"}.
Writes films/<slug>/cand/<shot>_c<n>.png (skips existing; stops after QHA_MAX_SECONDS, default 540 – run again).
Then LOOK at a contact sheet (tools/gen_shots.py ... --sheet) and copy the chosen candidate to films/<slug>/<shot>.png.
"""
import json, os, sys, time

STYLE = 'cinematic film still, realistic photo, 35mm, warm natural light, detailed, '
CACHE = os.environ.get('QHA_HF_CACHE', '/home/claude/hfcache')


def sheet(ep_path):
    from PIL import Image, ImageDraw
    d = os.path.join(os.path.dirname(ep_path), 'cand')
    fs = sorted(f for f in os.listdir(d) if f.endswith('.png'))
    cols = 4; w, h = 200, 300
    o = Image.new('RGB', (cols * w, ((len(fs) + cols - 1) // cols) * h), 'white')
    for i, f in enumerate(fs):
        o.paste(Image.open(os.path.join(d, f)).resize((w, h)), ((i % cols) * w, (i // cols) * h))
        ImageDraw.Draw(o).text(((i % cols) * w + 3, (i // cols) * h + 3), f[:-4], fill='red')
    out = os.path.join(d, 'sheet.jpg'); o.save(out, quality=85); print(out)


def main():
    ep_path = sys.argv[1]
    if '--sheet' in sys.argv:
        return sheet(ep_path)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    ep = json.load(open(ep_path, encoding='utf-8'))
    d = os.path.join(os.path.dirname(ep_path), 'cand'); os.makedirs(d, exist_ok=True)
    seed0 = sum(map(ord, ep['slug'])) * 10
    todo = [(k, p, c) for k, p in ep['prompts'].items() for c in range(n)
            if not os.path.exists(os.path.join(d, f'{k}_c{c}.png'))]
    if not todo:
        print('all pictures exist'); return
    import torch
    from diffusers import AutoPipelineForText2Image
    torch.set_num_threads(os.cpu_count() or 2)
    pipe = AutoPipelineForText2Image.from_pretrained('stabilityai/sd-turbo', torch_dtype=torch.float32, cache_dir=CACHE)
    pipe.set_progress_bar_config(disable=True)
    t_end = time.time() + float(os.environ.get('QHA_MAX_SECONDS', 540))
    for i, (k, p, c) in enumerate(todo):
        if time.time() > t_end:
            print('time budget used; run again to continue'); return
        sq = 'close-up' in p or 'portrait' in p        # portraits square: tall portraits often get doubled faces
        pipe(prompt=STYLE + p, num_inference_steps=2, guidance_scale=0.0, width=512, height=512 if sq else 768,
             generator=torch.Generator().manual_seed(seed0 + 7 * i + c)).images[0].save(os.path.join(d, f'{k}_c{c}.png'))
        print(k, c, 'done', flush=True)
    print('all pictures exist')


if __name__ == '__main__':
    main()
