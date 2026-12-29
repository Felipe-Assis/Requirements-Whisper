import sys,json,glob,re,torch,librosa,difflib,unicodedata
from transformers import WhisperForConditionalGeneration as W,WhisperProcessor as P
d=glob.glob("X:/audio-local/cache/huggingface/hub/models--openai--whisper-large-v3-turbo/snapshots/*")[0]
p=P.from_pretrained(d); m=W.from_pretrained(d,dtype=torch.float16).cuda().eval()
n=lambda s:re.sub(r"[^a-z0-9 ]","",unicodedata.normalize("NFD",s.lower())).split()
L=[json.loads(l) for l in sys.stdin]
for i in range(0,len(L),12):
    b=L[i:i+12]; x=[librosa.load(a["arq"],sr=16000)[0] for a in b]
    f=p(x,sampling_rate=16000,return_tensors="pt").input_features.cuda().half()
    with torch.no_grad(): o=m.generate(f,language="pt",task="transcribe",max_new_tokens=160)
    for a,t in zip(b,p.batch_decode(o,skip_special_tokens=True)):
        r=difflib.SequenceMatcher(None,n(a["texto"]),n(t)).ratio(); print(json.dumps(dict(id=a["id"],igual=round(r,2),ouviu="" if r>.95 else t.strip()),ensure_ascii=False),flush=True)
