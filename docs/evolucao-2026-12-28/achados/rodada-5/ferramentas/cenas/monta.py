import sys,io,base64,json
from base import *
D="C:/Users/Felipe/Documents/GitHub/Renpy Projects/Requirements-Whisper/docs/evolucao-2026-12-28/prototipos/vivo5/"
yy,xx=np.mgrid[0:900,0:1600].astype(np.float32)
def webp(a,q=None,tam=None,modo=None):
    im=Image.fromarray(a.clip(0,255).astype(np.uint8),modo) if modo else Image.fromarray(a.clip(0,255).astype(np.uint8))
    if tam: im=im.resize(tam,Image.LANCZOS)
    b=io.BytesIO();im.save(b,"WEBP",**(dict(lossless=True,quality=100,method=6) if q is None else dict(quality=q,method=6)));return b.getvalue()
def sdf(f):
    """Recorte do que esta perto da camera: 0,5 na borda, 4 px de rampa para cada lado."""
    f=(f>.5).astype(np.uint8);return np.clip((cv2.distanceTransform(f,cv2.DIST_L2,5)-cv2.distanceTransform(1-f,cv2.DIST_L2,5))/8+.5,0,1)
def mascara(r,g,b,n=63): return np.stack([np.round(np.clip(k,0,1)*n)*255/n for k in(r,g)]+[np.clip(b,0,1)*255],-1)
def tapa(a,f,mais=13):
    """Fundo por tras do recorte, so na faixa perto da borda; o resto fica liso para pesar pouco."""
    p=cv2.resize(a,(800,450),interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8)
    m=cv2.dilate((f>.5).astype(np.uint8),np.ones((mais,mais)));m2=cv2.resize(m,(800,450),interpolation=cv2.INTER_NEAREST)
    c=cv2.inpaint(p,m2,4,cv2.INPAINT_TELEA).astype(np.float32)
    perto=cv2.GaussianBlur((cv2.dilate(m2,np.ones((9,9)))>0).astype(np.float32),(0,0),4)[...,None]
    return c*perto+a.mean((0,1))*(1-perto)
def espelha(a,G,x0,x1,y0,y1,lado):
    """Atras do tronco: o proprio cenario ao lado, espelhado na borda (nitido, sem borrao)."""
    for y in range(y0,y1):
        e=lado(y);xs=np.arange(x0,x1);fonte=np.clip(np.where((xs-e)*(1 if x0<800 else -1)>=0,2*e-xs,xs),0,1599).astype(int);G[y,xs]=a[y,fonte]
    return G
def verde_perto(a,reg,lim=70):
    h=hsv(cv2.GaussianBlur(a,(0,0),.6));f=((h[...,0]>14)&(h[...,0]<75)&(h[...,1]>lim)&(a[...,1]>a[...,2]+8)&(reg>.5)).astype(np.uint8)
    f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((5,5)));k,l,s,_=cv2.connectedComponentsWithStats(f)
    for i in range(1,k):
        if s[i,4]<70:f[l==i]=0
    return f
def escreve(id,**p):
    os.makedirs(D,exist_ok=True)
    js=f"/* Texturas da previa {id}, a partir da arte do jogo. */\nVIVO_DADOS.{id}="+json.dumps({k:"data:image/webp;base64,"+base64.b64encode(v).decode() for k,v in p.items()},separators=(",",":"))+";\n"
    open(D+id+".js","w",encoding="utf-8",newline="\n").write(js)
    print(id,"%.0f KB"%(len(js)/1024),{k:round(len(v)/1024) for k,v in p.items()})
def conf(id,a,**ms):
    for n,m in ms.items(): sobre(a,np.clip(m,0,1),(255,0,200),.75,f"m_{id}_{n}.png")

def torre():
    import t2 as T,fg_torre
    d,t,n=T.d,T.t,T.n;f=fg_torre.fg(d,t,n)>.5
    aceso=cv2.GaussianBlur(cv2.dilate(((d[...,0]-d[...,2])>14).astype(np.uint8)*(T.vid>0),np.ones((3,9))).astype(np.float32),(0,0),2)   # sala acesa: a luz de dentro vence o reflexo
    g=T.mv*(1-cv2.dilate(f.astype(np.uint8),np.ones((5,5))))*(1-.8*np.clip(aceso*1.4,0,1))
    jan=poli([(653,331),(718,327),(718,357),(653,360)],borda=.8)*T.mv0
    # nuvens que andam: as que ja estavam pintadas no vidro e, depois delas, as do proprio ceu do quadro
    F=np.zeros((660,1500),np.float32);r=d[...,0]
    def cola(x0,y0,x1,y1,px,py,esc):
        c=r[y0:y1,x0:x1];c=c-np.percentile(c,6 if x1==1600 else 35,axis=1,keepdims=True);c=np.clip((c-16)/118,0,1);h_,w_=c.shape;b=np.ones_like(c);e=34 if x1==1600 else 12
        for i in range(e):
            for z in((i,),(-1-i,)): b[z[0]]*=min(1,i/12);b[:,z[0]]*=i/e
        if x1==1600:                                                            # a nuvem grande e cortada pela borda do quadro: arredonda o corte
            ru=cv2.GaussianBlur(np.random.default_rng(5).random(c.shape).astype(np.float32),(0,0),7);ru=(ru-ru.mean())/ru.std()
            u=(np.arange(w_)[::-1][None]+16*ru-10-60*np.abs(np.linspace(-1,1,h_))[:,None]**2)/34;b*=np.clip(u,0,1)
        c=cv2.resize((c*b)[:,::-1],None,fx=esc,fy=esc,interpolation=cv2.INTER_CUBIC);H,L=c.shape
        F[py:py+H,px:px+L]=np.maximum(F[py:py+H,px:px+L],c[:660-py,:1500-px])
    N1,N2,N3,N4=(1290,80,1600,262),(980,160,1140,230),(972,308,1172,384),(1070,75,1222,160)
    cola(*N1,40,60,1.0);cola(*N3,20,330,1.35);cola(*N2,330,225,1.4);cola(*N1,470,360,1.3);cola(*N4,560,80,1.6)
    cola(*N3,860,250,1.5);cola(*N1,1060,60,1.15);cola(*N2,1010,430,1.5);cola(*N4,1230,330,1.5)
    F=cv2.GaussianBlur(F.clip(0,1),(0,0),1.3)
    conf("torre",d,vidro=g,janela=jan,perto=f.astype(np.float32));Image.fromarray((F*255).astype(np.uint8)).save(W+"arte/m_torre_nuvens.png")
    # G: vidro sem as nuvens pintadas + o que ha atras da arvore
    def G(a,limpo):
        c=np.asarray(Image.fromarray(tapa(a,f).clip(0,255).astype(np.uint8)).resize((1600,900),3)).astype(np.float32)
        if limpo is None:return c
        z=cv2.GaussianBlur(cv2.dilate((T.vid>0).astype(np.uint8),np.ones((5,5))).astype(np.float32),(0,0),1)[...,None]
        return c*(1-z)+limpo*z
    escreve("torre",A=webp(d,55),C=webp(n,60),GA=webp(G(d,T.cA),56),GC=webp(tapa(n,f),50),M=webp(mascara(g,jan,sdf(f),12)),N=webp(np.repeat((F*255)[...,None],3,-1),70,(1000,440)))
def saude():
    import fg_saude
    t=arte("empresa_exterior_tarde");f=fg_saude.fg(t)>0
    chao=np.clip((yy-600)/42,0,1);chao=chao*chao*(3-2*chao)
    d1=np.hypot(xx-138,yy-165);d2=np.hypot(xx-1470,yy-55)
    fo=cv2.GaussianBlur(cv2.dilate((f&(yy<262)&~(poli([(1444,96),(1494,96),(1494,300),(1444,300)])>.5)).astype(np.uint8),np.ones((9,9))).astype(np.float32),(0,0),3)
    a=np.clip((d1-45)/120,0,1)*np.clip((xx-168)/30,0,1)*np.clip((313-xx)/22,0,1)*(xx<400)
    b=np.clip((d2-45)/130,0,1)*(xx>1100)
    pal=fo*(a+b)
    conf("saude",t,chao=chao,folhas=pal,perto=f.astype(np.float32))
    # pontas de folha que sobram soltas no ceu tambem saem do fundo
    r,g_,b_=t[...,0],t[...,1],t[...,2];resto=(~((b_>r+38)&(b_>165)&(b_>g_+8))&(cv2.dilate(f.astype(np.uint8),np.ones((13,13)))==0)&(yy<420)).astype(np.uint8)
    k,l,st,_=cv2.connectedComponentsWithStats(resto);solto=np.isin(l,[i for i in range(1,k) if st[i,4]<260])
    f0=f;f=f|solto
    g=np.asarray(Image.fromarray(tapa(t,f).clip(0,255).astype(np.uint8)).resize((1600,900),3)).astype(np.float32)
    f=f0;fd=cv2.dilate(f.astype(np.uint8),np.ones((11,1)))
    borda=lambda s:(lambda y:(np.flatnonzero(fd[y,95:200])[0]+95-5) if s else (1440+np.flatnonzero(fd[y,1440:1530])[-1]+5))
    g=espelha(t,g,84,182,272,815,borda(1));g=espelha(t,g,1425,1524,190,862,borda(0))
    escreve("saude",A=webp(t,QA),GA=webp(g,70),M=webp(mascara(chao,pal,sdf(f))))
def mercado():
    d,n=arte("mercado_exterior_dia"),arte("mercado_exterior_noite")
    f=verde_perto(d,poli([(1195,0),(1600,0),(1600,72),(1545,72),(1545,40),(1510,75),(1370,72),(1340,12),(1195,14)]))
    pis=poli([(1268,722),(1592,568),(1600,568),(1600,716),(1480,738),(1400,722),(1330,726)],borda=7)
    rua=poli([(-40,822),(640,850),(760,950),(-40,950)],borda=9)
    l=d.mean(2);s=cv2.medianBlur(l.astype(np.uint8),15).astype(np.float32);s=cv2.GaussianBlur(s,(0,0),2.6)
    S=np.where(yy>790,s/160,s/235);S=np.clip(S,0,1)
    reg=np.maximum(pis,rua);S=S*(reg>.004)+(reg<=.004)*.8
    ln=cv2.GaussianBlur(n,(0,0),3).mean(2)/255
    dentro=poli([(444,268),(896,268),(890,702),(446,678)],borda=5)*np.clip((ln-.16)/.4,0,1)
    conf("mercado",d,sombra=reg,perto=f.astype(np.float32));conf("mercado",n,luz=dentro);Image.fromarray((S*255).astype(np.uint8)).save(W+"arte/m_mercado_S.png")
    escreve("mercado",A=webp(d,50),C=webp(n,52),GA=webp(tapa(d,f),50),GC=webp(tapa(n,f),50),M=webp(np.stack([np.round(np.maximum(reg,dentro)*20)*255/20,np.round(S*40)*6.375,sdf(f)*255],-1)))
def cineclube():
    n=arte("cineclube_exterior_noite")
    f=verde_perto(n,poli([(0,0),(80,0),(80,70),(0,70)],[(1480,0),(1600,0),(1600,160),(1500,160)]),60)
    l=cv2.GaussianBlur(n,(0,0),4);q=np.clip((l[...,0]-l[...,2]-18)/70,0,1)          # quanto a luz quente ja bate ali
    marq=poli([(445,375),(745,366),(1055,375),(1052,412),(970,424),(545,424),(455,416)],borda=3)*q
    parede=(poli([(405,430),(548,430),(548,665),(405,665)],[(968,430),(1108,430),(1108,672),(968,672)],borda=4))*q*.6
    hall=poli([(578,436),(944,436),(944,718),(578,718)],borda=4)*q*.45
    chao=poli([(388,762),(570,752),(945,768),(1140,778),(1330,812),(1330,910),(150,910),(190,775),(380,775)],borda=10)*q
    conf("cineclube",n,luz=np.clip(marq+parede+hall,0,1),chao=chao,perto=f.astype(np.float32))
    escreve("cineclube",A=webp(n,QA+4),GA=webp(tapa(n,f),50),M=webp(mascara(np.clip(marq+parede+hall,0,1),chao,sdf(f),24)))
def cafe():
    d,n=arte("cafe_esquina_exterior_dia"),arte("cafe_esquina_exterior_noite")
    f=verde_perto(d,poli([(430,0),(975,0),(975,14),(700,40),(600,40),(545,32),(430,28)]),90)
    f=np.maximum(f,(poli([(0,0),(103,0),(70,45),(35,100),(0,172)])>.5).astype(np.uint8))
    vid=poli([(299,318),(781,309),(781,593),(299,588)],[(847,358),(965,358),(965,631),(847,631)],[(1089,300),(1130,306),(1200,322),(1265,336),(1265,376),(1089,352)],[(1089,366),(1265,391),(1265,583),(1089,590)],borda=.8)
    b1=np.interp(xx,[140,560,975],[319,316,303]);b2=np.interp(xx,[1125,1260,1395],[306,330,350])
    top=np.where(xx<1040,b1,b2);vid=vid*np.where(yy<400,np.clip((yy-top-6)/45,0,1),1)
    # barra do toldo: presa na dobra, solta na ponta, e sem mexer no que esta abaixo
    def barra(x0,x1,dob,pta):
        u=(yy-dob)/(pta-dob);s=np.clip(u,0,1);s=s*s*(3-2*s);ab=np.clip(1-(yy-pta-1)/11,0,1);return s*ab*np.clip((xx-x0)/16,0,1)*np.clip((x1-xx)/16,0,1)
    dob1=np.interp(xx,[140,560,975],[280,270,256]);dob2=np.interp(xx,[1125,1260,1395],[266,288,312])
    bar=np.where(xx<1040,barra(138,978,dob1,b1),barra(1124,1396,dob2,b2))
    conf("cafe",d,vidro=vid,toldo=bar,perto=f.astype(np.float32))
    # Joice, com a sombra de contato no piso
    j=Image.open(G+"characters/joice/campus_neutral.png").convert("RGBA");bb=j.getbbox();j=j.crop(bb);H=480;j=j.resize((round(j.width*H/j.height),H),Image.LANCZOS)
    L=j.width+80;o=np.zeros((H+30,L),np.float32);cv2.ellipse(o,(L//2+4,H-6),(int(j.width*.40),10),0,0,360,.55,-1);o=cv2.GaussianBlur(o,(0,0),6)
    q=Image.fromarray(np.dstack([np.full_like(o,28),np.full_like(o,26),np.full_like(o,34),o*255]).astype(np.uint8),"RGBA");q.alpha_composite(j,(40,0));print("Joice",q.size)
    b=io.BytesIO();q.save(b,"WEBP",quality=84,method=6)
    escreve("cafe",A=webp(d,57),C=webp(n,55),GA=webp(tapa(d,f),50),GC=webp(tapa(n,f),50),M=webp(mascara(vid,bar,sdf(f))),Q=b.getvalue())
def copa():
    a=arte("copa");m=Image.open(G+"planos/copa_maquina_meio.webp").convert("RGBA")
    # cafe na xicara da frente: a arte traz as tres vazias
    S=6;c=m.crop((1040,630,1180,680)).resize((140*S,50*S),Image.LANCZOS);t=Image.new("RGBA",c.size,(0,0,0,0))
    from PIL import ImageDraw,ImageFilter
    d=ImageDraw.Draw(t);X,Y=(1106.5-1040)*S,(655.5-630)*S
    d.ellipse([X-35*S,Y-5.6*S,X+35*S,Y+5.6*S],fill=(74,41,24,255));d.arc([X-34*S,Y-5*S,X+34*S,Y+5*S],15,165,fill=(150,96,58,255),width=int(1.3*S));d.ellipse([X-20*S,Y-3.4*S,X-2*S,Y-1.2*S],fill=(112,70,44,255))
    t=t.filter(ImageFilter.GaussianBlur(2.2));c.alpha_composite(t);m.paste(c.resize((140,50),Image.LANCZOS),(1040,630))
    m=m.resize((1600,900),Image.LANCZOS);b=io.BytesIO();m.save(b,"WEBP",quality=86,method=6)
    escreve("copa",A=webp(a,QA+6),F=b.getvalue())
QA=66
if __name__=="__main__":
    for n in sys.argv[1:] or "torre saude mercado cineclube cafe copa".split(): globals()[n]()
