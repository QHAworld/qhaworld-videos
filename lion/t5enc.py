import os;MD=os.environ.get('LION_MODELS','/home/claude/models')+'/'
# low-memory T5-XXL encoder: streams one layer at a time from disk
import json,struct,torch,sys,math,torch.nn.functional as F
def main(ps,out):
    f=open(MD+'t5/t5.safetensors','rb');n=struct.unpack('<Q',f.read(8))[0];hd=json.loads(f.read(n));base=8+n
    def T(k,dt=torch.bfloat16):
        a,b=hd[k]['data_offsets'];f.seek(base+a);d={'F16':torch.float16,'F32':torch.float32,'BF16':torch.bfloat16}[hd[k]['dtype']]
        return torch.frombuffer(bytearray(f.read(b-a)),dtype=d).reshape(hd[k]['shape']).to(dt)
    tk=__import__('transformers').AutoTokenizer.from_pretrained(MD+'t5')
    x=tk(ps,padding='max_length',max_length=128,truncation=True,return_tensors='pt');ids,mask=x.input_ids,x.attention_mask
    E=T('shared.weight');h=F.embedding(ids,E).float();del E
    L=ids.shape[1];p=torch.arange(L);r=p[None]-p[:,None];nb,mx=16,128;neg=(r>0).long()*nb;r=r.abs();e=nb//2
    big=e+(torch.log(r.float().clamp(min=1)/e)/math.log(mx/e)*(nb-e)).long();big=big.clamp(max=nb-1);bk=neg+torch.where(r<e,r,big)
    bias=F.embedding(bk,T('encoder.block.0.layer.0.SelfAttention.relative_attention_bias.weight',torch.float32)).permute(2,0,1)[None]
    bias=bias+(1-mask[:,None,None].float())*-1e9
    nm=lambda x,w:x*torch.rsqrt(x.pow(2).mean(-1,keepdim=True)+1e-6)*w
    with torch.no_grad():
        for i in range(24):
            P=f'encoder.block.{i}.layer.';y=nm(h,T(P+'0.layer_norm.weight',torch.float32)).bfloat16();B=y.shape[0]
            q,k,v=[F.linear(y,T(P+f'0.SelfAttention.{c}.weight')).view(B,L,64,64).transpose(1,2).float() for c in 'qkv']
            a=F.softmax(q@k.transpose(-1,-2)+bias,-1)@v;h=h+F.linear(a.transpose(1,2).reshape(B,L,4096).bfloat16(),T(P+'0.SelfAttention.o.weight')).float()
            y=nm(h,T(P+'1.layer_norm.weight',torch.float32)).bfloat16();D=P+'1.DenseReluDense.'
            h=h+F.linear(F.gelu(F.linear(y,T(D+'wi_0.weight')).float(),approximate='tanh').bfloat16()*F.linear(y,T(D+'wi_1.weight')),T(D+'wo.weight')).float()
        h=nm(h,T('encoder.final_layer_norm.weight',torch.float32))
    torch.save((h,mask),out);print('enc',h.shape,float(h.std()),flush=True)
