# Fotografa cada tela de cada protótipo e três instantes de cada cena animada, para quem implementa poder ver o esboço.
# Rodar da raiz: python fotografa.py <pasta de saída> <porta> <página.html> [página.html...]. Uma porta por processo.
import sys,os,time,json; R=os.path.abspath("docs/evolucao-2026-12-28").replace("\\","/")+"/"; sys.path.insert(0,R+"achados/rodada-8/ferramentas")
S,porta=sys.argv[1].rstrip("/")+"/",int(sys.argv[2]); os.environ["RW_TMP"]=S+"_nav"; os.makedirs(S+"_nav",exist_ok=True)
from nav import Nav; import base64
def recorta(n,sel,arq):
    r=json.loads(n.js(f"(()=>{{const e={sel};e.scrollIntoView({{block:'start'}});const r=e.getBoundingClientRect();return JSON.stringify([r.x+scrollX,r.y+scrollY,r.width,r.height])}})()")); time.sleep(.25)
    if r[2]<50 or r[3]<50: return False
    d=n.cmd("Page.captureScreenshot",format="jpeg",quality=80,captureBeyondViewport=True,clip=dict(x=r[0],y=r[1],width=r[2],height=r[3],scale=1))
    open(arq,"wb").write(base64.b64decode(d["data"])); return True
I=[]
for pg in sys.argv[3:]:
    n=Nav("file:///"+R.replace(" ","%20")+pg,1700,1100,porta); time.sleep(3); rod=pg.replace(".html","").replace("index","rodada-11")
    P=json.loads(n.js("JSON.stringify([...document.querySelectorAll('[data-proto]')].map(e=>e.dataset.proto).filter((x,i,a)=>a.indexOf(x)===i))"))
    for p in P:
        T=json.loads(n.js(f"JSON.stringify((PROTO['{p}']||{{telas:[]}}).telas.map(t=>[t.id,t.nome]))"))
        for k,(i,nome) in enumerate(T):
            a=f"{p}-{k+1}-{i}.jpg"
            try:
                n.js(f"MOT['{p}'].ir({k})"); time.sleep(.35)
                ok=recorta(n,f"document.querySelector('[data-proto=\"{p}\"] [data-g]')",S+a)
            except Exception as e: ok=False; print("falhou",p,i,str(e)[:160])
            if ok: I.append(dict(rodada=rod,proto=p,tela=nome,arquivo=a))
    for at in ("vivo","vivo5","vivo6","vivo7"):
        for v in json.loads(n.js(f"JSON.stringify([...document.querySelectorAll('[data-{at}]')].map(e=>e.dataset.{at}))")):
            sel=f"document.querySelector('[data-{at}=\"{v}\"]')"; n.js(sel+".scrollIntoView({block:'center'})"); time.sleep(1.2)
            for k in range(3):
                a=f"{rod}-{at}-{v}-{k+1}.jpg"
                if recorta(n,sel,S+a): I.append(dict(rodada=rod,proto=f"{at}:{v}",tela=f"instante {k+1}",arquivo=a))
                time.sleep(1.6)
    if n.log: print(pg,"avisos",len(n.log),n.log[:1])
    n.fecha()
json.dump(I,open(S+f"_{porta}.json","w",encoding="utf8"),ensure_ascii=False); print(porta,len(I),"imagens")
