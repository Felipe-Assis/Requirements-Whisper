import sys,time,json; sys.path.insert(0,"X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/"); from nav import Nav
c,p=sys.argv[1],int(sys.argv[2]); n=Nav(f"file:///X:/dev-tmp/requirements-whisper/evolucao-r7-20261229/pag_{c}_1500.html",1500,1000,p); time.sleep(2)
n.js("document.querySelector('[data-vivo7]').scrollIntoView()")
for _ in range(40):
    if n.js(f"!!(window.VIVO7&&VIVO7['{c}']&&VIVO7['{c}'].ok)"): break
    time.sleep(.25)
time.sleep(1)
print(c,"quadros",json.dumps(n.js(f"""new Promise(ok=>{{const S=VIVO7['{c}'],q0=S.nq,t0=performance.now(),d=[];let u=t0;const f=t=>{{d.push(t-u);u=t;t-t0<8000?requestAnimationFrame(f):(d.sort((a,b)=>a-b),ok({{fps:Math.round((S.nq-q0)/(performance.now()-t0)*10000)/10,p95:Math.round(d[d.length*.95|0]*10)/10,pior:Math.round(d[d.length-1]*10)/10}}))}};requestAnimationFrame(f)}})""")))
print(json.dumps(n.js(f"""(async()=>{{const id='{c}',S=VIVO7[id],E=document.querySelector('[data-vivo7]'),k=(q,i)=>E.querySelector(`[data-k="${{q}}"][data-i="${{i}}"]`).click();S.fixo=1;await new Promise(r=>setTimeout(r,100));
 const t=[];for(let i=0;i<300;i++){{const a=performance.now();S.passo(1/60);S.pega.length;t.push(performance.now()-a)}}t.sort((a,b)=>a-b);
 const g=performance.now();for(let i=0;i<60;i++)S.passo(1/60);S.pega();const gp=(performance.now()-g)/60;
 VIVO7_DADOS[id]=0;await new Promise(r=>{{const s=document.createElement('script');s.src='prototipos/vivo7/'+id+'.js';s.onload=r;document.head.append(s)}});const D=VIVO7_DADOS[id],w=D.w,h=D.h;
 const px=async u=>{{const i=new Image;i.src=u;await i.decode();const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d',{{willReadFrequently:true}});x.drawImage(await createImageBitmap(i),0,0);return x.getImageData(0,0,w,h).data}};
 const K=await px(D.t.K),Ls=[];for(const n of ['L1','L2','L3'])if(D.t[n])Ls.push(await px(D.t[n]));const r={{cpu_medio:+t[150].toFixed(2),cpu_p99:+t[296].toFixed(2),cpu_gpu:+gp.toFixed(2)}};
 for(const [hora,a] of [[0,'A'],[1,'C']]){{const art=await px(D.t[a]);let q={{}};
  const cmp=(tipo)=>{{const g=S.pega();let fora=0,dif=0,mx=0,luz=0,lm=0,lx=0,tela=0;for(let y=0;y<h;y++)for(let x=0;x<w;x++){{const i=(y*w+x)*4,j=((h-1-y)*w+x)*4,d=Math.max(Math.abs(art[i]-g[j]),Math.abs(art[i+1]-g[j+1]),Math.abs(art[i+2]-g[j+2]));if(K[i+hora]>0){{tela++;continue}}let l=0;for(const L of Ls)l=Math.max(l,L[i],L[i+1],L[i+2]);if(l<=10||tipo==='puro'){{fora++;if(d)dif++;mx=Math.max(mx,d)}}else{{luz++;lm+=d;lx=Math.max(lx,d)}}}}return {{pct_fora:+(100*fora/w/h).toFixed(1),dif,max:mx,pct_telas:+(100*tela/w/h).toFixed(2),pct_luz:+(100*luz/w/h).toFixed(1),luz_media:luz?+(lm/luz).toFixed(2):0,luz_max:lx}}}};
  k('mom',0);k('hora',hora);S.puro=1;for(let i=0;i<60;i++)S.passo(1/30);q.puro=cmp('puro');S.puro=0;for(let m=0;m<4;m++){{k('mom',m);k('hora',hora);for(let i=0;i<150;i++)S.passo(1/30);q['m'+m]=cmp('')}}r[hora?'noite':'dia']=q}}return r}})()"""),indent=0).replace("\n",""))
# trocas por quadro, congelamento e movimento reduzido
print(json.dumps(n.js(f"""(()=>{{const S=VIVO7['{c}'],E=document.querySelector('[data-vivo7]');E.querySelector('[data-k=mom][data-i="0"]').click();for(let i=0;i<90;i++)S.passo(1/30);let mx=0,v=S.t.map(s=>s.n+'/'+s.i),tot=0;for(let i=0;i<60*60;i++){{S.passo(1/60);const z=S.t.map(s=>s.n+'/'+s.i),q=z.filter((x,j)=>x!==v[j]).length;tot+=q>0;mx=Math.max(mx,q);v=z}}
 S.fixo=0;return {{quadros_com_mudanca_em_60s:tot,max_telas_no_mesmo_quadro:mx}}}})()""")))
n.js("document.querySelector('[data-k=esc]').click()"); time.sleep(1.5); a=n.js(f"VIVO7['{c}'].nq"); time.sleep(1); print("com escolha, quadros em 1 s:",n.js(f"VIVO7['{c}'].nq")-a)
n.cmd("Emulation.setEmulatedMedia",features=[dict(name="prefers-reduced-motion",value="reduce")]); n.js("document.querySelector('[data-k=esc]').click()"); time.sleep(1); a=n.js(f"VIVO7['{c}'].nq"); time.sleep(1); print("movimento reduzido:",n.js("document.querySelector('[data-k=mov]').textContent"),"quadros em 1 s:",n.js(f"VIVO7['{c}'].nq")-a)
print("erros",[x for x in n.log if "vivo7" in x and "columnNumber\": 17" not in x][:2]); n.fecha()
