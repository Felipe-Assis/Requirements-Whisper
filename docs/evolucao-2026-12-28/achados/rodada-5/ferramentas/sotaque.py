# Mede traços de sotaque por reconhecimento de fonemas. uso: sotaque.py saida.json arquivo=texto... (via json na stdin)
import sys,json,re,glob,os,torch,librosa
os.environ["HF_HOME"]="X:/audio-local/cache/huggingface"
from transformers import Wav2Vec2ForCTC
d=glob.glob("X:/audio-local/cache/huggingface/hub/models--facebook--wav2vec2-lv-60-espeak-cv-ft/snapshots/*")[0]
voc={v:k for k,v in json.load(open(d+"/vocab.json",encoding="utf8")).items()}
m=Wav2Vec2ForCTC.from_pretrained(d,torch_dtype=torch.float16,use_safetensors=False).cuda().eval()
V=set("aeiouɐɛɔəɪʊɨʌæɑãẽĩõũyø")
def fones(p):
    x,_=librosa.load(p,sr=16000); x=(x-x.mean())/(x.std()+1e-7)
    with torch.no_grad(): i=m(torch.tensor(x)[None].cuda().half()).logits[0].argmax(-1).tolist()
    r=[];u=None
    for k in i:
        if k!=u and not voc[k].startswith("<"): r.append(voc[k])
        u=k
    return r,len(x)/16000
def esperado(t):
    t=t.lower()
    pal=len(re.findall(r"[td](?:i|í|e(?=s?\b))",t))          # ti, di, -te, -de
    sil=len(re.findall(r"[aeiouáéíóúâêôãõà]+",t)); return pal,sil
for l in sys.stdin:
    a=json.loads(l); f,s=fones(a["arq"]); pal,sil=esperado(a["texto"])
    n=sum(1 for x in f if x.startswith(("tʃ","dʒ"))); v=sum(1 for x in f if x[0] in V); red=sum(1 for x in f if x in("ɨ","ə"))
    print(json.dumps(dict(id=a["id"],pal=round(n/max(pal,1),2),esperado=pal,vogais=round(v/max(sil,1),2),neutras=round(red/max(v,1),2),seg=round(s,1),fones=" ".join(f)[:170]),ensure_ascii=False),flush=True)
