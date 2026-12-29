# captura o canvas em tamanho natural. cap.py <cena> <porta> <lista de "mom,hora,velha,forca,apaga,perto,segundos">
import sys,os,base64,time; sys.path.insert(0,"X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/"); from nav import Nav
c,p=sys.argv[1],int(sys.argv[2]); os.makedirs("cv",exist_ok=True)
n=Nav(f"file:///X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/pag_{c}_1500.html",1500,1000,p)
time.sleep(2)
n.js("document.querySelector('[data-vivo7]').scrollIntoView()")
for _ in range(40):
    if n.js(f"!!(window.VIVO7&&VIVO7['{c}']&&VIVO7['{c}'].ok)"): break
    time.sleep(.25)
n.js(f"VIVO7['{c}'].fixo=1");time.sleep(.2)
for a in sys.argv[3:]:
    m,h,v,f,ap,pe,t=a.split(",")
    u=n.js(f"""(()=>{{const S=VIVO7['{c}'],E=document.querySelector('[data-vivo7]'),k=(q,i)=>E.querySelector(`[data-k="${{q}}"][data-i="${{i}}"]`).click();k('mom',{m});k('hora',{h});k('luz',{v});S.forca={f};S.apaga={ap};const s=E.querySelector('select');s.value='{pe}';s.dispatchEvent(new Event('input',{{bubbles:true}}));for(let i=0;i<{t}*30;i++)S.passo(1/30);return E.querySelector('canvas').toDataURL('image/png')}})()""")
    open("cv/"+c+"_"+a.replace(",","_")+".png","wb").write(base64.b64decode(u.split(",")[1]))
print(c,n.log[1:4]); n.fecha()
