import os;MD=os.environ.get('LION_MODELS','/home/claude/models')+'/'
import sys,json,os,torch,time,resource,subprocess,numpy as np
from PIL import Image
torch.set_num_threads(2);DT=torch.bfloat16
SG=[1.0,.9937,.9875,.9812,.975,.9094,.725,.4219]
def run(jobs):
    jobs=[j for j in jobs if not os.path.exists(j['out'])]
    if not jobs:return
    json.dump([j['p'] for j in jobs],open('_vp.json','w'))
    subprocess.run([sys.executable,'-c',"import sys;sys.path.insert(0,'"+os.path.dirname(os.path.abspath(__file__))+"');import json,t5enc;t5enc.main(json.load(open('_vp.json')),'_ve.pt')"],check=True);E,M=torch.load('_ve.pt')
    from diffusers import LTXVideoTransformer3DModel,AutoencoderKLLTXVideo,LTXConditionPipeline,FlowMatchEulerDiscreteScheduler
    from diffusers.pipelines.ltx.pipeline_ltx_condition import LTXVideoCondition
    tr=LTXVideoTransformer3DModel.from_single_file(MD+'ltx/m.safetensors',config=MD+'ltx',subfolder='transformer',torch_dtype=DT)
    va=AutoencoderKLLTXVideo.from_single_file(MD+'ltx/m.safetensors',config=MD+'ltx',subfolder='vae',torch_dtype=DT);va.enable_tiling();va.use_framewise_decoding=True
    print('loaded',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,flush=True)
    pipe=LTXConditionPipeline(scheduler=FlowMatchEulerDiscreteScheduler.from_pretrained(MD+'ltx/sch'),vae=va,text_encoder=None,tokenizer=None,transformer=tr);pipe.set_progress_bar_config(disable=True)
    for i,j in enumerate(jobs):
        t0=time.time();w,h=j.get('w',512),j.get('h',896);im=Image.open(j['img']).convert('RGB');s=max(w/im.width,h/im.height)
        im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS);l,t=(im.width-w)//2,(im.height-h)//2;im=im.crop((l,t,l+w,t+h))
        def cb(p,k,ts,kw):print('  step',k,round(time.time()-t0),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,flush=True);return {}
        fr=pipe(conditions=[LTXVideoCondition(image=im,frame_index=0)],prompt_embeds=E[i:i+1].to(DT),prompt_attention_mask=M[i:i+1],width=w,height=h,num_frames=j.get('n',73),frame_rate=24,
            timesteps=[x*1000 for x in SG],guidance_scale=1.0,decode_timestep=.05,decode_noise_scale=.025,image_cond_noise_scale=j.get('cn',.0),generator=torch.Generator().manual_seed(j['seed']),output_type='np',callback_on_step_end=cb).frames[0]
        a=(np.clip(fr,0,1)*255).round().astype(np.uint8)
        f=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {w}x{h} -r 24 -i - -c:v libx264 -crf 12 -pix_fmt yuv420p tmp_v.mp4".split(),stdin=subprocess.PIPE);f.stdin.write(a.tobytes());f.stdin.close();f.wait();os.rename('tmp_v.mp4',j['out']);print(j['out'],round(time.time()-t0),'s',flush=True)
if __name__=='__main__':run(json.load(open(sys.argv[1])))
