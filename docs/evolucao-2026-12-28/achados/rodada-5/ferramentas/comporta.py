from prova import *
import json
def st(p,id): return json.loads(p.n.js(f"JSON.stringify((({{te,cam,am,vel,mov,ok,vis,roda}})=>({{te,cam,am,vel,mov,ok,vis,roda}}))(VIVO5.{id}))"))
p=P(9512)
print("abertas na carga:",p.n.js("Object.entries(VIVO5).filter(e=>e[1].abrindo).map(e=>e[0]).join()"))
ir=lambda id:p.n.js(f"document.getElementById('s-{id}').scrollIntoView()")
for id in "torre saude mercado cineclube cafe copa".split():
    ir(id);time.sleep(1.2);a=st(p,id);p.n.js(f"document.querySelector('#s-{id} canvas').click()");time.sleep(.15);b=st(p,id)
    print(id,"durante",round(a["cam"],2),"apos clique",b["cam"])
    time.sleep(1.5);t0=st(p,id)["te"];ir("copa" if id!="copa" else "torre");time.sleep(.5);t1=st(p,id);time.sleep(1);t2=st(p,id)
    print("   te andando",round(t0,2),"fora da tela",round(t1["te"],2),round(t2["te"],2),"laco",t2["roda"])
ir("cafe");time.sleep(.6);p.toca("cafe","esc");time.sleep(1.2);x=st(p,"cafe");time.sleep(.8);y=st(p,"cafe");print("escolha: te",round(x["te"],3),round(y["te"],3),"laco",y["roda"]);p.n.foto(O+"tela_cafe.jpg",85)
ir("copa");time.sleep(.5);p.toca("copa","ev");time.sleep(2.4);p.toca("copa","esc");time.sleep(1);p.n.foto(O+"tela_copa.jpg",85)
print("console:",p.n.log);p.n.fecha()
p=P(9513,("--force-prefers-reduced-motion",));ir("torre") if 0 else None
p.n.js("document.getElementById('s-saude').scrollIntoView()");time.sleep(1.5);x=st(p,"saude");time.sleep(1);y=st(p,"saude");print("menos movimento:",x,y["te"],p.n.js("document.querySelector('#s-saude [data-v=mov]').textContent"));print("console:",p.n.log);p.n.fecha()
