import os;MD=os.environ.get('LION_MODELS','/home/claude/models')+'/'
import resource,sys,json,torch,time,gc,os
torch.set_num_threads(2)
DT=torch.bfloat16
def enc(ps):
    from transformers import CLIPTextModel,CLIPTextModelWithProjection,CLIPTokenizer
    t1,t2=CLIPTokenizer.from_pretrained(MD+'rv/tokenizer'),CLIPTokenizer.from_pretrained(MD+'rv/tokenizer_2')
    a=CLIPTextModel.from_pretrained(MD+'rv/text_encoder',variant='fp16',dtype=torch.float32);b=CLIPTextModelWithProjection.from_pretrained(MD+'rv/text_encoder_2',variant='fp16',dtype=torch.float32)
    o=[]
    with torch.no_grad():
        for p in ps:
            n=len(t1(p).input_ids)
            if n>77:print('TOO LONG',n,p[:50])
            f=lambda t:t(p,padding='max_length',max_length=77,truncation=True,return_tensors='pt').input_ids
            x=a(f(t1),output_hidden_states=True);y=b(f(t2),output_hidden_states=True)
            o.append((torch.cat([x.hidden_states[-2],y.hidden_states[-2]],-1),y.text_embeds))
    return o
def run(jobs,W=768,H=1344,steps=5):
    jobs=[j for j in jobs if not os.path.exists(j['out']) and not os.path.exists(j['out']+'.lat')]
    if not jobs:return
    import subprocess
    json.dump([j['p'] for j in jobs],open('_p.json','w'));subprocess.run([sys.executable,__file__,'--enc'],check=True);e=torch.load('_e.pt')
    from diffusers import UNet2DConditionModel,EulerDiscreteScheduler,AutoencoderKL
    from diffusers.image_processor import VaeImageProcessor
    from safetensors import safe_open
    from accelerate import init_empty_weights
    from accelerate.utils import set_module_tensor_to_device as st
    with init_empty_weights():u=UNet2DConditionModel.from_config(UNet2DConditionModel.load_config(MD+'rv/unet'))
    with safe_open(MD+'rv/unet/diffusion_pytorch_model.fp16.safetensors','pt') as f:
        for k in f.keys():st(u,k,'cpu',value=f.get_tensor(k).to(DT),dtype=DT)
    u.eval()
    sch=EulerDiscreteScheduler.from_pretrained(MD+'rv/scheduler',timestep_spacing='trailing')
    for j,(h,pl) in zip(jobs,e):
        t0=time.time();w,hh=j.get('w',W),j.get('h',H);sch.set_timesteps(j.get('steps',steps));g=torch.Generator().manual_seed(j['seed'])
        x=torch.randn(1,4,hh//8,w//8,generator=g)*sch.init_noise_sigma
        ids=torch.tensor([[hh,w,0,0,hh,w]],dtype=DT)
        with torch.no_grad():
            for t in sch.timesteps:
                n=u(sch.scale_model_input(x,t).to(DT),t,encoder_hidden_states=h.to(DT),added_cond_kwargs=dict(text_embeds=pl.to(DT),time_ids=ids)).sample.float()
                x=sch.step(n,t,x,generator=g).prev_sample;print('step',round(time.time()-t0),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,flush=True)
        torch.save(x,j['out']+'.lat')
def dec(jobs):
    from diffusers import AutoencoderKL
    from diffusers.image_processor import VaeImageProcessor
    v=AutoencoderKL.from_pretrained(MD+'vaefix',torch_dtype=DT).eval();v.enable_tiling()
    for j in jobs:
        l=j['out']+'.lat'
        if os.path.exists(l):
            with torch.no_grad():d=v.decode((torch.load(l)/v.config.scaling_factor).to(DT)).sample.float()
            VaeImageProcessor().postprocess(d)[0].save(j['out']);os.remove(l);print(j['out'],flush=True)
if __name__=='__main__' and sys.argv[1]=='--dec':dec(json.load(open(sys.argv[2])))
elif __name__=='__main__' and sys.argv[1]=='--enc':torch.save(enc(json.load(open('_p.json'))),'_e.pt')
elif __name__=='__main__':run(json.load(open(sys.argv[1])))
