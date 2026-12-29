# Percorre a página final. uso: testa_pagina.py <largura> <porta>. Acusa rolagem lateral, erro, som que falta, prévia que não montou, voto que não vai para o resumo; tira uma captura por seção.
import sys,os,time,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from nav import Nav,T
R=os.path.abspath("docs/evolucao-2026-12-28").replace("\\","/")+"/"; w,p=int(sys.argv[1]),int(sys.argv[2]); d=f"{T}cap/pag_{w}/"; os.makedirs(d,exist_ok=True)
n=Nav("file:///"+R.replace(" ","%20")+"index.html",w,1000 if w>600 else 844,p); time.sleep(2.5)
print(w,"rolagem lateral",n.js("document.documentElement.scrollWidth-document.documentElement.clientWidth"),"| altura",n.js("document.documentElement.scrollHeight"))
print(w,"prévias",n.js("[...document.querySelectorAll('[data-proto],[data-vivo7]')].map(e=>(e.dataset.proto||e.dataset.vivo7)+':'+!!e.firstChild).join(' ')"))
S=json.loads(n.js("JSON.stringify([...new Set([...document.querySelectorAll('[data-ouve]')].map(b=>b.dataset.ouve))])")); print(w,len(S),"sons; faltam",[s for s in S if not os.path.exists(R+"vozes/rodada-5/"+s+".mp3")])
print(w,"estouros",n.js("(()=>{const m=[];document.querySelectorAll('main h1,main h2,main h3,main p,main li,main td,main th,main button,main label').forEach(e=>{if(e.closest('[data-proto],[data-vivo7]'))return;const r=e.getBoundingClientRect();if(r.width&&(r.right>innerWidth+1||e.scrollWidth>e.clientWidth+2&&getComputedStyle(e).display!='inline'))m.push(e.textContent.slice(0,50))});return m.join(' | ')})()"))
print(w,"voto",n.js("(()=>{const r=document.querySelector('[data-v=\"comecar\"] input');r.click();const t=document.querySelector('#respostas').value;return t.includes(r.value)+' '+t.length})()"))
for i in json.loads(n.js("JSON.stringify([...document.querySelectorAll('main>section[id],main>header[id]')].map(e=>e.id))")):
    n.js(f"document.getElementById('{i}').scrollIntoView()"); time.sleep(.35); n.foto(d+i+".jpg")
print(w,"erros",n.log); n.fecha()
