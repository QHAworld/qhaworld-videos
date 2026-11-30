"""Make the pictures for a QHA Stories episode with the free SD-Turbo model (CPU, ~30 s each).

Usage: python3 -I tools/gen_images.py STORY_INDEX OUT_DIR [CANDIDATES=3]
Writes OUT_DIR/s<scene>_c<n>.png; existing files are skipped (so it can be run again to continue).
Then look at the candidates and write OUT_DIR/picks.json, e.g. {"0": 2, "1": 0, ...}
(missing scenes use candidate 0).
Needs: pip install torch diffusers transformers accelerate safetensors (model downloads from huggingface.co).
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from stories3d import story_episode, prompt  # noqa: E402

CACHE = os.environ.get('QHA_HF_CACHE', '/home/claude/hfcache')


def main():
    k, out = int(sys.argv[1]), sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    os.makedirs(out, exist_ok=True)
    ep = story_episode(k)
    todo = [(i, c) for i in range(len(ep['scenes'])) for c in range(n)
            if not os.path.exists(os.path.join(out, f's{i}_c{c}.png'))]
    if not todo:
        print('all pictures exist'); return
    import torch
    from diffusers import AutoPipelineForText2Image
    torch.set_num_threads(os.cpu_count() or 2)
    pipe = AutoPipelineForText2Image.from_pretrained('stabilityai/sd-turbo', torch_dtype=torch.float32,
                                                     cache_dir=CACHE)
    pipe.set_progress_bar_config(disable=True)
    t_end = time.time() + float(os.environ.get('QHA_MAX_SECONDS', 540))
    for i, c in todo:
        if time.time() > t_end:
            print('time budget used; run again to continue'); return
        im = pipe(prompt=prompt(ep['scenes'][i]), num_inference_steps=2, guidance_scale=0.0,
                  width=512, height=512, generator=torch.Generator().manual_seed(1000 * k + 10 * i + c)).images[0]
        im.save(os.path.join(out, f's{i}_c{c}.png'))
        print(f'scene {i} candidate {c} done', flush=True)
    print('all pictures exist')


if __name__ == '__main__':
    main()
