# voice venv: python say.py jobs.json   jobs: [{ref (path), text, seed, ex, cfg, out}]
import torch,time,soundfile as sf,os,sys,json
from pathlib import Path
MD=os.environ.get('LION_MODELS','/home/claude/models')
torch.set_num_threads(2);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
J=[j for j in json.load(open(sys.argv[1])) if not os.path.exists(j['out'])]
if J:
    m=C.from_local(Path(MD)/'chatterbox','cpu')
    for ref in sorted({j['ref'] for j in J}):
        m.prepare_conditionals(ref,exaggeration=.5)
        for j in [x for x in J if x['ref']==ref]:
            torch.manual_seed(j['seed']);t0=time.time()
            try:x=m.generate(j['text'],'hi',exaggeration=j['ex'],cfg_weight=j['cfg'],temperature=.75)
            except Exception as e:print('LINE FAILED',j['out'],repr(e)[:200],flush=True);continue
            sf.write(j['out'],x[0].numpy(),m.sr);print(j['out'],round(x.shape[1]/m.sr,1),'s audio in',round(time.time()-t0),flush=True)
print('SAY OK',flush=True)
