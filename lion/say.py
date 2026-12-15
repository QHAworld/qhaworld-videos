# runs in the voice venv: python say.py jobs.json   (jobs: who, text, ex, out)
import torch,time,soundfile as sf,os,sys,json
from pathlib import Path
MD=os.environ.get('LION_MODELS','/home/claude/models');H=os.path.dirname(os.path.abspath(__file__))
torch.set_num_threads(2);_l=torch.load;torch.load=lambda *a,**k:_l(*a,**{**k,'map_location':'cpu'})
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as C
J=[j for j in json.load(open(sys.argv[1])) if not os.path.exists(j['out'])]
if J:
    m=C.from_local(Path(MD)/'chatterbox','cpu')
    for who in sorted({j['who'] for j in J}):
        m.prepare_conditionals(f'{H}/refs/ref_{who}.wav',exaggeration=.5)
        for j in J:
            if j['who']!=who:continue
            s=j['take'];torch.manual_seed(j['seed']);t0=time.time();x=m.generate(j['text'],j.get('lang','hi'),exaggeration=j.get('ex',.65),cfg_weight=[.5,.35,.5,.3][s%4],temperature=[.8,.8,.7,.75][s%4])
            sf.write(j['out'],x[0].numpy(),m.sr);print(j['out'],round(x.shape[1]/m.sr,2),'s audio in',round(time.time()-t0),flush=True)
print('VOICES OK',flush=True)
