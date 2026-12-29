# Toca uma gravação mais rápido sem mudar o tom (WSOLA). uso: acelera10.py <entrada> <saida.wav> <vezes>
import sys,numpy as np,soundfile as sf
y,sr=sf.read(sys.argv[1]); y=y.mean(1) if y.ndim>1 else y; k=float(sys.argv[3]); N=int(.03*sr)//2*2; H=N//2; B=int(.01*sr); w=np.hanning(N+1)[:N]; n=int((len(y)-N-2*B-H)/(H*k)); out=np.zeros(n*H+N); p=0
for i in range(n):
    c=int(i*H*k)
    if i:
        alvo=y[p+H:p+H+N]; a=max(0,c-B); faixa=y[a:c+B+N]; q=np.correlate(faixa,alvo,"valid"); e=np.sqrt(np.convolve(faixa**2,np.ones(N),"valid"))+1e-9; c=a+int(np.argmax(q/e))
    out[i*H:i*H+N]+=y[c:c+N]*w; p=c
sf.write(sys.argv[2],out,sr,subtype="PCM_24"); print(round(len(y)/sr,1),"->",round(len(out)/sr,1),"s")
