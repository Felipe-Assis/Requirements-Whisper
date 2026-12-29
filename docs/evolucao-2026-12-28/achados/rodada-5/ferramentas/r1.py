from prova import *
p=P()
print("abertas ao carregar:",p.n.js("Object.entries(VIVO5).filter(e=>e[1].abrindo).map(e=>e[0]).join()"))
for id,ts in dict(torre=(2,12,30),saude=(5,8,11),mercado=(2,4,6),cineclube=(2,4,6),cafe=(3,5,10.5),copa=(2,4,7)).items():
    p.abre(id);p.passo(id,3);p.toca(id,"cam");p.cap(id,id+"_c0");p.passo(id,.8);p.cap(id,id+"_c1");p.passo(id,2.);ant=0
    for i,t in enumerate(ts): p.passo(id,t-ant);ant=t;p.cap(id,f"{id}_m{i+1}")
    p.toca(id,"mov");p.passo(id,3);p.cap(id,id+"_p")
print(p.n.log);p.n.fecha()
