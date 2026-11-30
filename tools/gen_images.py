"""Make the backgrounds and props for a QHA Stories episode with the free SD-Turbo model (CPU, ~25 s each).

Usage: python3 -I tools/gen_images.py STORY_INDEX OUT_DIR [CANDIDATES=2]
Writes OUT_DIR/bg<j>_c<n>.png (places) and OUT_DIR/prop_<name>_c<n>.png (+ _cut.png with the background removed).
Existing files are skipped, so it can be run again to continue. Then look at the candidates and write
OUT_DIR/picks.json, e.g. {"bg0": 1, "bg1": 0, "prop_teddy": 1} (missing entries use candidate 0).
Needs: pip install torch diffusers transformers accelerate safetensors "rembg[cpu]"
(models download from huggingface.co and github.com).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from stories3d import story_episode, place_prompt, prop_prompt  # noqa: E402

CACHE = os.environ.get('QHA_HF_CACHE', '/home/claude/hfcache')


def main():
    k, out = int(sys.argv[1]), sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    os.makedirs(out, exist_ok=True)
    ep = story_episode(k)
    jobs = [(f'bg{j}_c{c}', place_prompt(p), 100 * k + 10 * j + c) for j, p in enumerate(ep['places']) for c in range(n)]
    jobs += [(f'prop_{name}_c{c}', prop_prompt(p), 100 * k + 50 + c) for name, p in ep.get('props', {}).items()
             for c in range(n)]
    todo = [j for j in jobs if not os.path.exists(os.path.join(out, j[0] + '.png'))]
    if todo:
        import torch
        from diffusers import AutoPipelineForText2Image
        torch.set_num_threads(os.cpu_count() or 2)
        pipe = AutoPipelineForText2Image.from_pretrained('stabilityai/sd-turbo', torch_dtype=torch.float32,
                                                         cache_dir=CACHE)
        pipe.set_progress_bar_config(disable=True)
        t_end = time.time() + float(os.environ.get('QHA_MAX_SECONDS', 540))
        for name, p, seed in todo:
            if time.time() > t_end:
                print('time budget used; run again to continue'); return
            im = pipe(prompt=p, num_inference_steps=2, guidance_scale=0.0, width=512, height=512,
                      generator=torch.Generator().manual_seed(seed)).images[0]
            im.save(os.path.join(out, name + '.png'))
            print(name, 'done', flush=True)
    cuts = [j[0] for j in jobs if j[0].startswith('prop_') and not os.path.exists(os.path.join(out, j[0] + '_cut.png'))]
    if cuts:
        from PIL import Image
        from rembg import remove, new_session
        s = new_session('isnet-general-use')
        for name in cuts:
            o = remove(Image.open(os.path.join(out, name + '.png')).convert('RGB'), session=s, post_process_mask=True)
            bb = o.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
            (o.crop(bb) if bb else o).save(os.path.join(out, name + '_cut.png'))
            print(name, 'cut out', flush=True)
    print('all pictures exist')


if __name__ == '__main__':
    main()
