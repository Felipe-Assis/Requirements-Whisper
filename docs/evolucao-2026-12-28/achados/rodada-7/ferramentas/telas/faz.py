# junta arte, máscara e luz num só arquivo por cena
import sys,cv2,json,base64,io,numpy as np; from PIL import Image; from cenas import *
D="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/prototipos/vivo7/"
import os; os.makedirs(D,exist_ok=True); T="X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/telas/"
def b64(im,**k):
    b=io.BytesIO(); im.save(b,"WEBP",method=6,**k); return "data:image/webp;base64,"+base64.b64encode(b.getvalue()).decode(),len(b.getvalue()),b.getvalue()
for n in sys.argv[1:] or S:
    s=S[n]; cx0,cy0,cx1,cy1=s["crop"]; W,H=cx1-cx0,cy1-cy0; o={}; tam={}
    for k,h in (("A","dia"),("C","noite")):
        im=Image.open(G+s[h]).convert("RGB").crop(s["crop"]); o[k],tam[k],b=b64(im,quality=s.get("q",88)); open(T+f"{n}_{k}.webp","wb").write(b); im.save(T+f"{n}_{k}.png")
    # máscara: R dia, G noite, B número da tela
    Z=6; K=np.zeros((H,W,3),np.uint8); prox=np.full((H,W),1e9)
    def pol(p): m=np.zeros((H*Z,W*Z),np.uint8); cv2.fillPoly(m,[np.round((np.array(p,float)-[cx0,cy0])*Z-.5).astype(int)],255); return m
    for i,t in enumerate(s["telas"]):
        uni=np.zeros((H,W),np.uint8)
        for c,(q,f) in enumerate(((t[1],"frente_dia"),(t[2] or t[1],"frente_noite"))):
            r=s.get("raio",{}).get(t[0],.03 if n=="startup7" else .012); M=cv2.getPerspectiveTransform(np.array([(0,0),(1,0),(1,1),(0,1)],np.float32),np.array(q,np.float32)); a=t[0][0]=="c" and n=="startup7"; rx,ry=(r,r*.47) if a else (r,r*1.6); p=[]
            for (x,y,g0) in ((1-rx,ry,-90),(1-rx,1-ry,0),(rx,1-ry,90),(rx,ry,180)):
                for g in np.radians(np.linspace(g0,g0+90,7)): p.append((x+rx*np.cos(g),y+ry*np.sin(g)))
            p=cv2.perspectiveTransform(np.array([p],np.float32),M)[0]; m=pol(p); fr=s.get("frente",{}) or s.get(f,{})
            if t[0] in fr: m[pol(fr[t[0]])>0]=0
            if np.ndim(t[3])==0 and t[3]: m[int(round((t[3]-cy0)*Z)):]=0
            m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); K[...,c]=np.maximum(K[...,c],m); uni=np.maximum(uni,m)
        d=cv2.distanceTransform((uni<8).astype(np.uint8),cv2.DIST_L2,5); k=(d<4)&(d<prox); prox[k]=d[k]; K[k,2]=i*12+6
    o["K"],tam["K"],_=b64(Image.fromarray(K),lossless=True,quality=100); Image.fromarray(K).save(T+f"{n}_K.png")
    V=np.load(T+f"luzv_{n}.npy"); N=len(V); R6=None
    if n=="saude7": pass
    else: # a mesma receita da rodada 6: um halo em volta do aparelho, para todos os lados, mais forte na mesa e largo no chão
        yy,xx=np.mgrid[0:H//2,0:W//2]*2.+1; R6=[]
        tam_=np.zeros((H,W),np.uint8)
        for p in s.get("tampos",[]): cv2.fillPoly(tam_,[np.round(np.array(p,float)-[cx0,cy0]).astype(int)],255)
        ch=np.zeros((H,W),np.uint8); cv2.fillPoly(ch,[np.round(np.array(s["chao"],float)-[cx0,cy0]).astype(int)],255); tam_=cv2.resize(tam_,(W//2,H//2))/255.; ch=cv2.resize(ch,(W//2,H//2))/255.
        kk=cv2.resize(K[...,:2].max(-1),(W//2,H//2))/255.
        for t in s["telas"]:
            q=np.array(t[1],float)-[cx0,cy0]; m=np.zeros((H//2,W//2),np.uint8); cv2.fillPoly(m,[np.round(q/2).astype(int)],1); d=cv2.distanceTransform(1-m,cv2.DIST_L2,5)*2; h=max(26,np.ptp(q[:,1])); c=q.mean(0); e=np.exp(-((xx-c[0])/(h*1.7))**2-((yy-c[1]-h*2.1)/(h*1.5))**2)
            R6.append(np.clip(.50*np.exp(-d/(h*.26))+.75*tam_*np.exp(-(d/(h*.85))**1.4)+.34*ch*e,0,1)*(1-kk))
    # duas telas do mesmo posto somam numa luz só: menos texturas
    nomes=[t[0] for t in s["telas"]]; gr=[x if x=="tv" or n!="central7" else x[0] for x in nomes]; gs=list(dict.fromkeys(gr)); lz=[gs.index(x) for x in gr]
    V=[np.clip(sum(V[i] for i in range(N) if lz[i]==j),0,1) for j in range(len(gs))]
    if R6 is not None: R6=[np.maximum.reduce([R6[i] for i in range(N) if lz[i]==j]) for j in range(len(gs))]
    def pacote(L,pre,q):
        for j in range(0,len(L),3):
            c=[np.sqrt(np.clip(x,0,1)) for x in L[j:j+3]]+[np.zeros_like(L[0])]*3; im=Image.fromarray((np.dstack(c[:3])*255+.5).astype(np.uint8)); o[pre+str(j//3+1)],tam[pre+str(j//3+1)],_=b64(im,quality=q)
    if n!="saude7": pacote(R6,"R",70)
    else:
        for j in (1,2,3): # os mapas verdadeiros da rodada 6, cortados no quadro do jogo
            im=Image.open(T+f"r6_L{j}.webp").convert("RGB").crop((0,40,768,472)); o[f"R{j}"],tam[f"R{j}"],_=b64(im,quality=85)
    pacote(V,"L",82)
    P=lambda q:[[round(x-cx0,1),round(y-cy0,1)] for x,y in q]
    d=dict(w=W,h=H,n=N,ids=[t[0] for t in s["telas"]],dia=[P(t[1]) for t in s["telas"]],noite=[P(t[2] or t[1]) for t in s["telas"]],lz=lz,raiz6=0 if n=="saude7" else 1,t=o)
    js="/* Arte do jogo sem retoque, máscara das telas e mapas de luz da cena "+n+". Gerado por faz.py. */\n(window.VIVO7_DADOS=window.VIVO7_DADOS||{})['"+n+"']="+json.dumps(d,separators=(",",":"))+";\n"
    open(D+n+".js","w",encoding="utf8",newline="\n").write(js)
    po=Image.open(T+f"{n}_C.png"); po=po.resize((960,540),3); po.save(D+n+".webp","WEBP",quality=70,method=6)
    print(n,{k:round(v/1024,1) for k,v in tam.items()},"js KB",round(len(js)/1024),"parada KB",round(os.path.getsize(D+n+".webp")/1024))
