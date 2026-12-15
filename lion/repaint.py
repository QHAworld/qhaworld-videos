"""Keep a hero's head exactly, repaint clothes + background (latent mask blending on RealVisXL Lightning).
python3 repaint.py jobs.json   jobs: [{img, who, p, seed, out}]"""
import sys, os, json, subprocess, time, numpy as np, torch
from PIL import Image, ImageDraw, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
MD = os.environ.get('LION_MODELS', '/home/claude/models') + '/'; DT = torch.bfloat16; torch.set_num_threads(2)
KEEP = dict(b=dict(e=(396, 400, 250, 350), cut=615, extra=[]),
            f=dict(e=(372, 400, 205, 300), cut=610, extra=[(250, 90, 500, 250)]),
            d=dict(e=(450, 590, 260, 380), cut=872, extra=[(120, 40, 600, 420)]))
def mask(who, W=768, Hh=1344, blur=14, matte=None):
    if matte:  # exact silhouette of the animal (rembg), limited to the head area
        m = mask(who, W, Hh, 0); a = Image.open(matte).convert('L').resize((W, Hh))
        a = a.point(lambda v: 255 if v > 200 else 0).filter(ImageFilter.MinFilter(7))   # tight edge: the model repaints the fur border over the new background
        from PIL import ImageChops
        return ImageChops.multiply(m, a).filter(ImageFilter.GaussianBlur(max(2, blur // 4)))
    k = KEEP[who]; m = Image.new('L', (W, Hh), 0); d = ImageDraw.Draw(m); cx, cy, rx, ry = k['e']
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=255)
    for b in k['extra']: d.rounded_rectangle(b, 60, fill=255)
    d.rectangle([0, k['cut'], W, Hh], fill=0)
    return m.filter(ImageFilter.GaussianBlur(blur))
if sys.argv[1] == '--dec':
    from diffusers import AutoencoderKL
    from diffusers.image_processor import VaeImageProcessor
    v = AutoencoderKL.from_pretrained(MD + 'vaefix', torch_dtype=DT).eval(); v.enable_tiling(); P = VaeImageProcessor()
    for j in json.load(open(sys.argv[2])):
        l = j['out'] + '.lat'
        if not os.path.exists(l): continue
        with torch.no_grad(): d = v.decode((torch.load(l) / v.config.scaling_factor).to(DT)).sample.float()
        im = P.postprocess(d)[0]; orig = Image.open(j['img']).convert('RGB')
        Image.composite(orig, im, mask(j['who'], matte=j.get('matte'))).save(j['out']); os.remove(l); print(j['out'], flush=True)
    sys.exit()
J = json.load(open(sys.argv[1])); J = [j for j in J if not os.path.exists(j['out']) and not os.path.exists(j['out'] + '.lat')]
if not J: sys.exit()
json.dump([j['p'] for j in J], open('_p.json', 'w')); subprocess.run([sys.executable, H + '/img.py', '--enc'], check=True); E = torch.load('_e.pt')
from diffusers import AutoencoderKL, UNet2DConditionModel, EulerDiscreteScheduler
from diffusers.image_processor import VaeImageProcessor
v = AutoencoderKL.from_pretrained(MD + 'vaefix', torch_dtype=DT).eval(); v.enable_tiling(); P = VaeImageProcessor()
L0 = {}
for j in J:
    if j['img'] in L0: continue
    x = P.preprocess(Image.open(j['img']).convert('RGB')).to(DT)
    with torch.no_grad(): L0[j['img']] = v.encode(x).latent_dist.mean.float() * v.config.scaling_factor
del v; import gc; gc.collect()
from safetensors import safe_open
from accelerate import init_empty_weights
from accelerate.utils import set_module_tensor_to_device as st
with init_empty_weights(): u = UNet2DConditionModel.from_config(UNet2DConditionModel.load_config(MD + 'rv/unet'))
with safe_open(MD + 'rv/unet/diffusion_pytorch_model.fp16.safetensors', 'pt') as f:
    for k in f.keys(): st(u, k, 'cpu', value=f.get_tensor(k).to(DT), dtype=DT)
u.eval(); sch = EulerDiscreteScheduler.from_pretrained(MD + 'rv/scheduler', timestep_spacing='trailing')
for j, (h, pl) in zip(J, E):
    t0 = time.time(); x0 = L0[j['img']]; g = torch.Generator().manual_seed(j['seed'])
    km = torch.from_numpy(np.array(mask(j['who'], blur=6, matte=j.get('matte')).resize((96, 168)), dtype=np.float32) / 255)[None, None]
    sch.set_timesteps(5); noise = torch.randn(x0.shape, generator=g); x = noise * sch.init_noise_sigma
    ids = torch.tensor([[1344, 768, 0, 0, 1344, 768]], dtype=DT)
    with torch.no_grad():
        for i, t in enumerate(sch.timesteps):
            sg = sch.sigmas[i]; x = km * (x0 + noise * sg) + (1 - km) * x
            n = u(sch.scale_model_input(x, t).to(DT), t, encoder_hidden_states=h.to(DT), added_cond_kwargs=dict(text_embeds=pl.to(DT), time_ids=ids)).sample.float()
            x = sch.step(n, t, x, generator=g).prev_sample
        x = km * x0 + (1 - km) * x
    torch.save(x, j['out'] + '.lat'); print(j['out'], 'latent', round(time.time() - t0), 's', flush=True)
