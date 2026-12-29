from prova import *
import re,json
D="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/prototipos/vivo5/"
FOCO=dict(torre=(.415,.62),saude=(.47,.62),mercado=(.42,.25),cineclube=(.47,.80),cafe=(.47,.60),copa=(.60,.62))
import cv2
def masc(id):
    s=open(D+id+".js").read();m=re.search(r'"?\bM"?:"data:image/webp;base64,([^"]+)"',s);X=np.zeros((900,1600),bool)
    if id=="copa": X[250:560,850:1010]=1;return X
    a=np.asarray(Image.open(io.BytesIO(base64.b64decode(m[1]))).convert("RGB").resize((1600,900),0))
    r=((a[...,0] if id=="mercado" else a[...,:2].max(2))>0).astype(np.uint8);fx,fy=FOCO[id];M=np.float32([[1.06,0,fx*1600*(1-1.06)],[0,1.06,fy*900*(1-1.06)]])
    return cv2.warpAffine(cv2.dilate(r,np.ones((5,5))),M,(1600,900),flags=0)>0
def ln(n,a,b,X):
    d=np.abs(a-b).max(2);return f"{n}: fora media {d[~X].mean():.3f} max {d[~X].max():.0f} | dentro media {d[X].mean():.2f} max {d[X].max():.0f}"
p=P(9511)
for id,ts in dict(torre=(2,12,30),saude=(5,8,11),mercado=(2,4,6),cineclube=(2,4,6),cafe=(3,5,10.5),copa=(2,4,7)).items():
    p.abre(id);X=masc(id);p.passo(id,3);q=[];ant=0
    for t in ts:p.passo(id,t-ant);ant=t;q.append(p.cap(id))
    p.toca(id,"mov");p.passo(id,3);s=p.cap(id);Image.fromarray(s.astype(np.uint8)).save(D+id+".webp",quality=84,method=6)
    st=np.asarray(Image.open(D+id+".webp").convert("RGB")).astype(np.float32)
    print(id,f"area mascara {X.mean()*100:.1f}%");print("  ",ln("m1-m2",q[0],q[1],X));print("  ",ln("m2-m3",q[1],q[2],X));print("  ",ln("m1-parada",q[0],s,X));print("   webp x parada media",round(float(np.abs(st-s).mean()),2))
    p.toca(id,"mov");p.passo(id,4);p.toca(id,"esc");p.passo(id,2);a=p.cap(id);p.passo(id,5);b=p.cap(id);print("   escolha 5 s depois: max",np.abs(a-b).max());p.toca(id,"esc")
    if id in("torre","mercado","cafe"):
        p.hora(id,100);p.passo(id,1)
        for i,dt in enumerate((1,6,6)): p.passo(id,dt);q[i]=p.cap(id,f"{id}_n{i+1}")
        print("   noite",ln("n1-n2",q[0],q[1],X),"|",ln("n2-n3",q[1],q[2],X));p.hora(id,0)
print("console com webp ausente na carga:",len(p.n.log));p.n.fecha()
