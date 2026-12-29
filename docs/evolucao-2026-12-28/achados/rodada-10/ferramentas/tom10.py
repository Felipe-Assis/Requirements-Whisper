# Mede pausas e o desenho do final de cada tomada. uso: tom10.py <pasta com wav> <saida.json>
import sys,glob,os,json,numpy as np,librosa
from concurrent.futures import ProcessPoolExecutor
SR=16000; H=320
def um(a):
    y,_=librosa.load(a,sr=SR); r={"arq":os.path.basename(a)[:-4]}
    y0=y; y=librosa.effects.trim(y,top_db=40)[0]
    if len(y)<SR*.3: return r
    f,_,_=librosa.pyin(y,fmin=70,fmax=520,sr=SR,hop_length=H,frame_length=1024); v=np.isfinite(f); 
    if v.sum()<20: return r
    m=np.median(f[v]); st=np.where(v,12*np.log2(np.where(v,f,1)/m),np.nan)
    e=20*np.log10(librosa.feature.rms(y=y,hop_length=H)[0]+1e-6); e=e[:len(st)]
    i=np.flatnonzero(v); u=i[-1]; ult=st[max(0,u-15):u+1]; ult=ult[np.isfinite(ult)]       # últimos 0,3 s com voz
    corpo=st[:max(1,u-30)]; corpo=corpo[np.isfinite(corpo)]
    P=librosa.effects.split(y,top_db=32,hop_length=H); g=[(b[0]-a_[1])/SR for a_,b in zip(P,P[1:])]
    r.update(dur=round(len(y)/SR,2),tom=round(float(m)),amp=round(float(np.percentile(st[v],90)-np.percentile(st[v],10)),1),
      fim=round(float(np.median(ult)),1),fim_min=round(float(ult.min()),1),desce=round(float(np.median(ult)-(np.median(corpo) if len(corpo) else 0)),1),
      incl=round(float(np.polyfit(np.arange(len(ult))/50,ult,1)[0]),1) if len(ult)>5 else None,
      queda_db=round(float(np.percentile(e,80)-np.mean(e[-5:])),1),pausas=len([x for x in g if x>.12]),pausa_s=round(sum(x for x in g if x>.12),2),
      silfim=round((len(y0)-librosa.effects.trim(y0,top_db=40)[1][1])/SR,2))
    return r
if __name__=="__main__":
    A=sorted(glob.glob(sys.argv[1]+"/*.wav")+glob.glob(sys.argv[1]+"/*.mp3"))
    with ProcessPoolExecutor(6) as x: R=list(x.map(um,A))
    json.dump(R,open(sys.argv[2],"w")); print(len(R))
