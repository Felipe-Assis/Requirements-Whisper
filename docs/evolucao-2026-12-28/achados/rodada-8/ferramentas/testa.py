# Testa um protótipo dentro do estilo da página real.
# uso: python testa.py <proto|viva> <id> <scripts extras separados por vírgula, em prototipos/> <largura> <porta>
# proto = data-proto (kit.js). viva = data-vivo7. Saída: RW_TMP/cap/<id>_<largura>/NN.jpg e uma folha cap/<id>_<largura>.jpg; acusa texto cortado, rolagem lateral, botão menor que 44 px no celular e erros.
import sys,os,re,time,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from nav import Nav,T; from PIL import Image
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+"/../../..").replace("\\","/")+"/"
tp,i,scr,w,p=sys.argv[1],sys.argv[2],sys.argv[3].split(","),int(sys.argv[4]),int(sys.argv[5])
s=open(R+"rodada-6.html",encoding="utf8").read(); cab=re.sub(r"<script.*?</script>","",s[:s.index("<main")],flags=re.S)
at=f'data-proto="{i}"' if tp=="proto" else f'data-vivo7="{i}"'; ini="document.querySelectorAll('[data-proto]').forEach(monta)" if tp=="proto" else "document.querySelectorAll('[data-vivo7]').forEach(montaVivo7)"
h=cab.replace("<head>",f'<head><base href="file:///{R.replace(" ","%20")}">')+f'<main><section class="prop" id="x"><h2>Teste</h2><div class="miolo"><div {at}></div></div></section></main></div>'+"".join(f'<script src="prototipos/{x}"></script>' for x in ["kit.js","kit4.js"]+[x for x in scr if x])+f"<script>{ini}</script></body></html>"
os.makedirs(T+"cap",exist_ok=True); a=f"{T}pag_{i}_{w}.html"; open(a,"w",encoding="utf8").write(h); d=f"{T}cap/{i}_{w}/"; os.makedirs(d,exist_ok=True); [os.remove(x) for x in glob.glob(d+"*.jpg")]
n=Nav("file:///"+a,w,1000 if w>600 else 844,p); time.sleep(1.5); print("rolagem lateral",n.js("document.documentElement.scrollWidth-document.documentElement.clientWidth"),"montado",n.js(f"!!document.querySelector('[{at}]').firstChild"))
C="""(()=>{const pal=document.querySelector('[data-g]');if(!pal)return'sem palco';const m=[],P=pal.getBoundingClientRect(),it=document.createTreeWalker(pal,NodeFilter.SHOW_TEXT);let t;while(t=it.nextNode()){if(!t.textContent.trim())continue;const e=t.parentElement,cs=getComputedStyle(e);if(cs.visibility=='hidden'||cs.opacity==0)continue;const g=document.createRange();g.selectNodeContents(t);const q=g.getBoundingClientRect();if(q.width<3)continue;let c=e,fora=q.right>P.right+2||q.left<P.left-2||q.bottom>P.bottom+2;while(c&&c!==pal&&!fora){const o=getComputedStyle(c);if(o.overflow!='visible'&&o.overflowY!='auto'&&o.overflowY!='scroll'){const b=c.getBoundingClientRect();if(q.right>b.right+2||q.bottom>b.bottom+3)fora=1}c=c.parentElement}if(fora)m.push(t.textContent.trim().slice(0,40))}return m.slice(0,6).join(' | ')})()"""
if tp=="viva":
    n.js(f"document.querySelector('[{at}]').scrollIntoView()"); time.sleep(3); n.foto(d+"01.jpg")
else:
    N=n.js(f"PROTO['{i}'].telas.length")
    for k in range(N):
        time.sleep(.6); n.js("document.querySelector('[data-g]').scrollIntoView()"); n.foto(f"{d}{k+1:02d}.jpg"); c=n.js(C); b=n.js("[...document.querySelectorAll('[data-g] button')].filter(b=>{const r=b.getBoundingClientRect();return r.width&&(r.height<44||r.width<44)}).length") if w<600 else 0
        print(k+1,"CORTADO "+c if c else "ok",f"botões pequenos {b}" if b else "")
        if k<N-1: n.js("document.querySelector('[data-c=\"1\"]').click()")
print("erros",n.log[:5]); n.fecha()
q=sorted(glob.glob(d+"*.jpg")); W=900 if w>600 else 390; c=3 if w>600 else 6; r=[Image.open(x) for x in q]; r=[x.crop((330,0,1470,760)).resize((900,600)) if w>600 else x for x in r]; H=r[0].height; S=Image.new("RGB",(c*W,-(-len(r)//c)*H)); [S.paste(x,((k%c)*W,(k//c)*H)) for k,x in enumerate(r)]; S.save(f"{T}cap/{i}_{w}.jpg",quality=86); print("folha",f"{T}cap/{i}_{w}.jpg")
