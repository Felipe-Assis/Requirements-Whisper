# Mede falas prontas. uso: mede8.py <lista.json> <saida.json>  lista: [{"id","arq","ref","texto","n":palavras de impacto no começo}]. Python do chatterbox.
# igual = palavras certas; sem = semelhança com a referência; idade = estimativa do audeering (só compara, não prova); tom = mediana em Hz; var = variação em semitons
# forca = dB e topo = semitons do trecho de impacto acima do resto; fim = semitons entre o pico dos últimos 0,45 s e a mediana (pergunta sobe)
import sys,json,glob,re,difflib,unicodedata,numpy as np,librosa,torch,torch.nn as nn
sys.path.insert(0,"X:/audio-local/repos/chatterbox/src"); H="X:/audio-local/cache/huggingface/hub/"
from safetensors.torch import load_file
from chatterbox.models.voice_encoder import VoiceEncoder
from transformers import WhisperForConditionalGeneration as W,WhisperProcessor as P,Wav2Vec2Model,Wav2Vec2Config
from concurrent.futures import ThreadPoolExecutor
L=json.load(open(sys.argv[1],encoding="utf8")); dev="cuda" if torch.cuda.is_available() else "cpu"
Y=dict(zip([a["id"] for a in L],ThreadPoolExecutor(6).map(lambda a:librosa.effects.trim(librosa.load(a["arq"],sr=16000)[0],top_db=40)[0],L)))
def f0(y):
    f,_,_=librosa.pyin(y,fmin=75,fmax=520,sr=16000,hop_length=320); return f
from concurrent.futures import ProcessPoolExecutor
norm=lambda s:re.sub(r"[^a-z0-9 ]","",unicodedata.normalize("NFD",s.lower())).split()
TR=[(" está "," tá "),(" estava "," tava "),(" para "," pra "),("18%","dezoito por cento"),("22%","vinte e dois por cento"),("40","quarenta"),("20 reais","vinte reais"),("R$ 20","vinte reais"),("VPN","vê pê ene")]
class Idade(nn.Module):
    def __init__(s,d):
        super().__init__(); c=Wav2Vec2Config.from_pretrained(d); s.wav2vec2=Wav2Vec2Model(c); h=c.hidden_size
        def cab(n): m=nn.Module(); m.dense=nn.Linear(h,h); m.dropout=nn.Dropout(0.); m.out_proj=nn.Linear(h,n); return m
        s.age=cab(1); s.gender=cab(3)
    def forward(s,x):
        h=s.wav2vec2(x)[0].mean(1); g=lambda m:m.out_proj(torch.tanh(m.dense(h))); return g(s.age),torch.softmax(g(s.gender),1)
def main():
    M={a["id"]:{} for a in L}
    with ProcessPoolExecutor(6) as ex: FF=dict(zip(Y,ex.map(f0,Y.values(),chunksize=4)))
    b=glob.glob(H+"models--ResembleAI--chatterbox/snapshots/*/ve.safetensors")[0]; ve=VoiceEncoder(); ve.load_state_dict(load_file(b)); ve.eval(); C={}
    emb=lambda y:(lambda e:e/np.linalg.norm(e))(ve.embeds_from_wavs([y],sample_rate=16000,as_spk=True))
    for a in L:
        if a.get("ref"): r=a["ref"]; C[r]=C[r] if r in C else emb(librosa.load(r,sr=16000)[0]); M[a["id"]]["sem"]=round(float(C[r]@emb(Y[a["id"]])),3)
    d=glob.glob(H+"models--audeering--*/snapshots/*/")[0]; m=Idade(d); st=load_file(d+"model.safetensors"); st={k.replace("weight_g","parametrizations.weight.original0").replace("weight_v","parametrizations.weight.original1"):v for k,v in st.items()}; f=m.load_state_dict(st,strict=False); assert not[k for k in f.missing_keys if "masked" not in k],f; m=m.to(dev).eval()
    with torch.no_grad():
        for a in L: y=Y[a["id"]]; x=torch.tensor((y-y.mean())/np.sqrt(y.var()+1e-7),dtype=torch.float32)[None].to(dev); i,g=m(x); M[a["id"]]["idade"]=round(float(i)*100); M[a["id"]]["mulher"]=round(float(g[0,0]),2)
    del m; torch.cuda.empty_cache() if dev=="cuda" else 0
    d=glob.glob(H+"models--openai--whisper-large-v3-turbo/snapshots/*")[0]; p=P.from_pretrained(d); w=W.from_pretrained(d,dtype=torch.float16).to(dev).eval()
    for i in range(0,len(L),12):
        B=L[i:i+12]; q=p([Y[a["id"]] for a in B],sampling_rate=16000,return_tensors="pt",return_attention_mask=True)
        with torch.no_grad(): o=w.generate(q.input_features.to(dev).half(),attention_mask=q.attention_mask.to(dev),language="pt",task="transcribe",max_new_tokens=200)
        for a,t in zip(B,p.batch_decode(o,skip_special_tokens=True)):
            u=" "+t+" "
            for x,z in TR: u=u.replace(x,z)
            M[a["id"]]["igual"]=round(difflib.SequenceMatcher(None,norm(a["texto"]),norm(u)).ratio(),3); M[a["id"]]["ouviu"]=t.strip()
    sil=lambda t:len(re.findall(r"[aeiouáéíóúâêôãõà]+",t.lower()))
    for a in L:
        y,f,v=Y[a["id"]],FF[a["id"]],M[a["id"]]; ok=~np.isnan(f); g=f[ok]; r=20*np.log10(librosa.feature.rms(y=y,hop_length=320)[0]+1e-6); n=min(len(f),len(r)); f,r,ok=f[:n],r[:n],ok[:n]
        if len(g)<8: v.update(dur=round(len(y)/16000,2),tom=0,var=0); continue
        md=np.median(g); v.update(dur=round(len(y)/16000,2),tom=round(float(md)),var=round(float(np.std(12*np.log2(g/md))),1),ritmo=round(sil(a["texto"])/(len(y)/16000),1)); iv=librosa.effects.split(y,top_db=35); v["pausa"]=round(max([(b[0]-c[1])/16000 for c,b in zip(iv,iv[1:])] or [0]),2)
        k=a.get("n")
        if k:  # trecho de impacto: proporção de sílabas, ajustada ao silêncio mais próximo
            pal=a["texto"].split(); q=sil(" ".join(pal[:k]))/sil(a["texto"])*len(y); c=[(e[1]+b[0])/2 for e,b in zip(iv,iv[1:])]; z=min(c,key=lambda s:abs(s-q)) if c and min(abs(s-q) for s in c)<.6*16000 else q; z=int(z/320); A,Bq=slice(0,z),slice(z,n)
            if ok[A].sum()>2 and ok[Bq].sum()>4: v["topo"]=round(float(12*np.log2(np.percentile(f[A][ok[A]],90)/np.median(f[Bq][ok[Bq]]))),1); v["forca"]=round(float(np.percentile(r[A],90)-np.percentile(r[Bq],90)),1)
        u=f[-23:][ok[-23:]]; v["fim"]=round(float(12*np.log2(np.max(u)/md)),1) if len(u) else None
    json.dump(M,open(sys.argv[2],"w",encoding="utf8"),ensure_ascii=False,indent=0)
    for k,v in M.items(): print(k,{x:z for x,z in v.items() if x!="ouviu"},v["ouviu"] if v["igual"]<.97 else "")
if __name__=="__main__": main()
