# mapas de luz: cada tela é uma fonte de área que só emite para a frente. uso: luz.py cena
import sys,cv2,numpy as np; from cenas import *
n=sys.argv[1]; s=S[n]; KK=int(sys.argv[2]) if len(sys.argv)>2 else 1; cx0,cy0,cx1,cy1=s["crop"]; u0,v0,f,H=s["cam"]; hd=s["mesa"]; K=KK
W,Hh=(cx1-cx0)//K,(cy1-cy0)//K
uu,vv=np.meshgrid(cx0+(np.arange(W)+.5)*K,cy0+(np.arange(Hh)+.5)*K)
def pol(p,suave=False):
    m=np.zeros((Hh*4,W*4),np.uint8); cv2.fillPoly(m,[np.round((np.array(p,float)-[cx0,cy0])*4/K).astype(int)],255); return cv2.resize(m,(W,Hh),interpolation=cv2.INTER_AREA)/255.
def mundo(u,v,z): return np.stack([(u-u0)*z/f,H-(v-v0)*z/f,z*np.ones_like(u)],-1)
def deitado(y): 
    d=vv-v0; d=np.where(abs(d)<4,4*np.sign(d+1e-6),d); z=np.clip((H-y)*f/d,.5,40); return mundo(uu,vv,z)
def zmesa(v,h=hd): return (H-h)*f/(v-v0)
ART=[cv2.resize(cv2.imread(G+s[h])[cy0:cy1,cx0:cx1],(W,Hh),interpolation=cv2.INTER_AREA) for h in ("dia","noite")]; dia=ART[0].astype(float)
def recorta(p,fol=4,art=1,n_it=4):
    # recorte fino da peça: parte do contorno a olho e ajusta pela cor
    m=pol(p)>.5; k=max(1,int(fol/K)); ys,xs=np.where(m); y0,y1,x0,x1=max(0,ys.min()-12//K),min(Hh,ys.max()+12//K),max(0,xs.min()-12//K),min(W,xs.max()+12//K); mm=m[y0:y1,x0:x1].astype(np.uint8)
    g=np.full(mm.shape,cv2.GC_BGD,np.uint8); g[cv2.dilate(mm,np.ones((2*k+1,)*2))>0]=cv2.GC_PR_BGD; g[mm>0]=cv2.GC_PR_FGD; g[cv2.erode(mm,np.ones((4*k+1,)*2))>0]=cv2.GC_FGD
    try: cv2.grabCut(ART[art][y0:y1,x0:x1].copy(),g,None,np.zeros((1,65)),np.zeros((1,65)),n_it,cv2.GC_INIT_WITH_MASK)
    except cv2.error: return pol(p)
    o=np.zeros((Hh,W)); o[y0:y1,x0:x1]=((g==1)|(g==3)); o=cv2.medianBlur(o.astype(np.uint8),2*(2//K)+1).astype(float); return o
P=np.zeros((Hh,W,3)); N=np.zeros((Hh,W,3)); A=np.zeros((Hh,W)); BR=np.zeros((Hh,W)); ID=np.full((Hh,W),-1); TR=np.zeros((Hh,W)); CH=np.zeros((Hh,W),bool)
def poe(m,p,nn,brilho=0,idc=-1,chao=False,a=1.):
    k=m>.5; P[k]=p[k]; N[k]=(np.broadcast_to(np.array(nn,float),P.shape) if np.ndim(nn)==1 else nn)[k]; A[k]=(a*np.ones_like(A))[k]; BR[k]=brilho; ID[k]=idc; CH[k]=chao; TR[k]=0
if s.get("chao"): poe(pol(s["chao"]),deitado(0),(0,1,0),s.get("brilho_chao",.05),chao=True,a=1.8)
for p in s.get("fora",[]): k=pol(p)>.5; A[k]=0; CH[k]=False
for t in s.get("planos",[]):
    e,val,p,nn=t; nn=np.array(nn)/np.linalg.norm(nn)
    if e=="y": q=deitado(val)
    elif e=="z": q=mundo(uu,vv,val)
    else: d=uu-u0; d=np.where(abs(d)<4,4*np.sign(d+1e-6),d); q=mundo(uu,vv,np.clip(val*f/d,.5,40))
    poe(pol(p),q,nn,.12 if e=="y" and val<1.1 else 0,a=.25 if val==3.6 else 1.)
mt=np.zeros((Hh,W))
for p in s.get("tampos",[]): k=pol(p); mt=np.maximum(mt,k); poe(k,deitado(hd),(0,1,0),.32)
def fofo(m,r):
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); ds=cv2.GaussianBlur(d,(0,0),3.2/K); gy,gx=np.gradient(ds); g=np.hypot(gx,gy)+1e-6; t=1-np.clip(d/r,0,1)
    return np.stack([-gx/g*t,gy/g*t,-np.sqrt(np.maximum(0,1-t*t))],-1)
for p in s.get("obj",[]): m=recorta(p,6) if n=="startup7" else pol(p); poe(m,mundo(uu,vv,zmesa(max(b for a,b in p)-4)),fofo(m,24/K))
for g in s.get("gente",[]): m=recorta(g["p"],2); poe(m,mundo(uu,vv,g["z"]),fofo(m,10/K))
BL=[]
for i,c in enumerate(s.get("cad",[])):
    z=H*f/(c["pe"][1]-v0); x=(c["pe"][0]-u0)*z/f
    def rec(p):
        if not p: return np.zeros((Hh,W))
        return pol(p) if n=="compasso7" else recorta(p,5)
    e,a=rec(c["enc"]),rec(c["ass"]); tudo=np.maximum(e,a); nn=fofo(tudo,(34 if z<4 else 19)/K)
    if c["ass"]: poe(a,mundo(uu,vv,z),nn*.35+np.array([0,.94,0]),0,i)
    poe(e,mundo(uu,vv,z),fofo(e,(34 if z<4 else 18)/K),0,i)
    if c.get("malha"): TR[pol(c["malha"])>.5]=.16
    pe=np.array(c["enc"],float); l=np.ptp(pe[:,0])*z/f; BL.append((x+((pe[:,0].mean()-u0)*z/f-x),z,max(.3,min(.5,l))))
for p in s.get("perna",[]): k=pol(p)>.5; A[k]=0; TR[k]=0; ID[k]=-1; CH[k]=False
# telas no mundo
T=[]
for t in s["telas"]:
    q=np.array(t[1],float); c=q.mean(0); hpx=(np.hypot(*(q[3]-q[0]))+np.hypot(*(q[2]-q[1])))/2; wpx=(np.hypot(*(q[1]-q[0]))+np.hypot(*(q[2]-q[3])))/2
    z=s["profundidade"][t[0] if t[0]=="tv" else t[0][0]] if "profundidade" in s else zmesa(t[3][1]); ph=np.radians(t[4]); ti=np.radians(t[5]); h=hpx*z/f; w=wpx*z/f/max(.55,np.cos(ph))
    ce=np.array([(c[0]-u0)*z/f,H-(c[1]-v0)*z/f,z]); nr=np.array([np.sin(ph)*np.cos(ti),np.sin(ti),-np.cos(ph)*np.cos(ti)]); r=np.array([np.cos(ph),0,np.sin(ph)]); up=np.cross(r,nr); up=up if up[1]>0 else -up
    T.append((t[0],ce,nr,r,up,w,h)); print(t[0],"centro",ce.round(2),"m",round(w,2),"x",round(h,2))
for j,(x,z,l) in enumerate(BL): # a cadeira olha para a tela mais próxima
    k=min(T,key=lambda t:np.hypot(t[1][0]-x,t[1][2]-z)); d=np.array([k[1][0]-x,0,k[1][2]-z]); BL[j]=(np.array([x,.72,z]),d/np.linalg.norm(d),l)
cam=np.array([0,H,0.]); V=P-cam; Rf=V*np.array([1,-1,1]); Rf/=np.linalg.norm(Rf,axis=-1,keepdims=True)+1e-9
def luz(t):
    nome,ce,nr,r,up,w,h=t; E=np.zeros((Hh,W)); ET=np.zeros((Hh,W)); ns=(6,3) if w>1 else (4,3)
    for a in range(ns[0]):
        for b in range(ns[1]):
            q=ce+r*w*((a+.5)/ns[0]-.5)+up*h*((b+.5)/ns[1]-.5); L=q-P; d2=(L**2).sum(-1); d=np.sqrt(d2)+1e-6; L=L/d[...,None]; cs=np.maximum(0,-(L@nr)); cr=np.maximum(0,(L*N).sum(-1)); vis=np.ones((Hh,W))
            for j,(o,nn,l) in enumerate(BL): # encosto no caminho
                den=L@nn; tt=((o-P)@nn)/np.where(abs(den)<1e-4,1e-4,den); X=P+L*tt[...,None]; lat=np.cross([0,1.,0],nn); x=abs((X-o)@lat); y=abs(X[...,1]-o[1]); 
                so=(tt>.02)&(tt<d-.02)&(ID!=j); vis*=1-so*np.clip((l*.5+.03-x)/.06,0,1)*np.clip((.29-y)/.06,0,1)*.92
            if CH.any(): # o tampo faz sombra no chão
                tt=hd/np.maximum(L[...,1],1e-3); X=P+L*tt[...,None]; pu=u0+X[...,0]*f/np.maximum(X[...,2],.3); pv=v0+(H-hd)*f/np.maximum(X[...,2],.3)
                so=cv2.remap(mt.astype(np.float32),((pu-cx0)/K-.5).astype(np.float32),((pv-cy0)/K-.5).astype(np.float32),cv2.INTER_LINEAR); vis*=np.where(CH&(tt<d),1-so,1)
            em=cs**1.6/np.maximum(d2,.012); E+=em*cr*vis; ET+=em*np.maximum(0,(L*np.array([0,0,1.])).sum(-1))*(ID>=0)
    E*=w*h/(ns[0]*ns[1]); ET*=w*h/(ns[0]*ns[1])*TR
    # brilho do tampo e do piso: a tela refletida, borrada
    den=(Rf@nr); tt=((ce-P)@nr)/np.where(abs(den)<1e-4,1e-4,den); X=P+Rf*tt[...,None]-ce; x=np.maximum(0,abs(X@r)/(w/2)-1); y=np.maximum(0,abs(X@up)/(h/2)-1); so=(den<0)&(tt>0); bo=.35+.5*tt
    E+=A*BR*so*np.exp(-(x*w/2/bo/.18)**2-(y*h/2/bo/.18)**2)*np.clip(1.4-tt*.35,0,1)
    return E*A+ET
M=[luz(t) for t in T]
# a própria caixa do aparelho não recebe luz; nem as outras telas
cx=np.zeros((Hh,W))
for t in s["telas"]:
    for q in (t[1],t[2] or t[1]):
        q=np.array(q,float); c=q.mean(0); g=1+ (9 if np.ptp(q[:,0])>70 else 5)/np.maximum(8,abs(q-c)); q2=c+(q-c)*g; k=pol(q2); k=k*(vv<t[3]+.5) if np.ndim(t[3])==0 and t[3] else k; cx=np.maximum(cx,k)
if n=="saude7":
    for j in range(7): cx[ID==j]=0   # cadeira na frente do monitor
cx=cv2.GaussianBlur(cx,(0,0),1.2/K)
M=np.array([cv2.GaussianBlur(m,(0,0),1.4/K) for m in M])*(1-cx); np.save(f"luz_{n}.npy",M.astype(np.float32)); print(n,"pico por tela",[round(float(np.percentile(m,99.95)),2) for m in M])
g=float(s.get("ganho",1.3)); V=1-np.exp(-M*g); np.save(f"luzv_{n}.npy",V.astype(np.float32))
cor=np.array([[1,.8,.6],[.6,1,.7],[.7,.8,1],[1,.95,.7]]); o=np.zeros((Hh,W,3))
for i,m in enumerate(V): o+=m[...,None]*cor[i%4]
o=np.clip(o,0,1); base=dia/255*.25; cv2.imwrite(f"luz_{n}.jpg",(np.clip(base+o*.8,0,1)*255).astype(np.uint8)); cv2.imwrite(f"rec_{n}.jpg",(np.clip(ART[1]/255*.4+(ID[...,None]>=0)*np.array([.3,.1,0])+(BR[...,None]==0)*(A[...,None]>0)*np.array([0,.2,.1]),0,1)*255).astype(np.uint8))
