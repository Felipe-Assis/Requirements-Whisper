/* Kit das telas propostas. Cada protótipo: proto(id,{estado:()=>({}),telas:[{id,nome,ve,faz,ex,r}],acoes:{}})
   r(s) devolve o HTML da tela em 1920×1080. data-a="acao:valor" chama acoes[acao](s,valor,ir); data-ir="tela" só navega.
   ex(s) completa o estado de exemplo (miniatura e Próxima tela). leva: escolhas da pessoa que Próxima tela mantém. */
const PROTO={};function proto(id,p){PROTO[id]=p}
const im=(n,st,c)=>`<img class="${c||''}" src="telas/${n}.webp" alt="" style="${st||''}">`;
const per=(n,x,h=900,b=0)=>im('p-'+n,`left:${x}px;height:${h}px;bottom:${b}px`,'per');
const CORES={'Bia':'#8DD694','Tainá':'#FF8A5B','Davi':'#5BC0EB','Otávio':'#9ACD32','Lorena':'#E05FD0','Vinícius':'#F4D35E','Emily':'#FF70A6','Lucas':'#7DE2D1','Valéria':'#E86A5C','Jorge':'#C9A27E','Kauã':'#8FD14F','Ingrid':'#9BB8F0','Edson':'#F0C987','Sônia':'#9fd8c8','Seu Ivo':'#b7c9f2','Rafa':'#c8b6ff','Guto':'#ffcf7d','Lia':'#ff9d86','Danilo':'#ff8f8f'};
const hud=(hora,en=8,nb=0)=>`<div class="hud mo">${im('i-mochila')}</div><div class="hud nb">${im('i-notebook_aberto')}${nb?`<b>${nb}</b>`:''}</div><div class="hud en"><span>Energia ${en}/10 · ${en>6?'Alta':en>3?'Média':'Baixa'}</span><span>${[...Array(10)].map((_,i)=>`<i class="${i<en?'c':''}"></i>`).join('')}</span></div><div class="hud re">${im('i-clock')}${hora}</div>`;
const rap=()=>`<div class="rap"><span>Voltar</span><span>Histórico</span><span>Pular</span><span>Auto</span><span>Salvar</span><span>Salvar rápido</span><span>Carregar rápido</span><span>Preferências</span></div>`;
const fala=(n,t,extra='')=>`<div class="fala${n?'':' pen'}">${n?`<b class="n" style="color:${CORES[n]||'#fff'}">${n}</b>`:''}<span>${t}</span>${extra}</div>`;
/* ops: [texto, "acao:valor" ou "ir:tela", selecionada?] */
const alvo=a=>a?(a.startsWith('ir:')?`data-ir="${a.slice(3)}"`:`data-a="${a}"`):'';
const menu=(ops,c='so')=>`<div class="menu ${c}">${ops.map(o=>`<button type="button" ${alvo(o[1])} class="${o[2]?'sel':''}">${o[0]}</button>`).join('')}</div>`;
const bt=(t,a,c='',d)=>`<button type="button" class="bt ${c}" ${alvo(a)} ${d?'disabled':''}>${t}</button>`;
const tela=(f,h)=>`<div class="t" style="background-image:url(telas/f-${f}.webp)">${h}</div>`;
const cena=(f,o,h)=>tela(f,(o.p||'')+hud(o.hora||'09:00',o.en,o.nb)+h+rap());
const sobre=(f,h)=>tela(f,'<div class="esc"></div>'+h);
const ABAS=['Registros','Documentos','Mensagens','Conquistas','Favores','Agenda'];
const note=(on,cab,h,n={})=>`<div class="note"><div class="bar">Notebook</div><div class="cab"><span>${cab}</span><span class="fim">${bt('Fechar (Esc ou N)','')}</span></div><div class="ab">${ABAS.map(a=>`<span class="${a===on?'on':''}">${a}${n[a]?`<em>${n[a]}</em>`:''}</span>`).join('')}</div><div class="co">${h}</div></div>`;
const cel=(hora,h,st='')=>`<div class="cel" style="${st}"><div class="v"><div class="st"><span>${hora}</span><i></i></div>${h}</div></div>`;
const real=v=>'R$ '+v.toFixed(2).replace('.',',');
/* Amostra real da oficina: AL-17 e AL-18 têm o mesmo recibo C-071; TR-09 é outra compra. */
const GASTOS=()=>[{id:'AL-17',n:'Almoço',d:'recibo C-071',v:20},{id:'AL-18',n:'Almoço',d:'mesmo recibo C-071',v:20},{id:'LI-04',n:'Livros',d:'sebo do campus',v:40},{id:'TR-09',n:'Transporte',d:'outra compra',v:20}];
const granago=(sub,l,o={})=>`<div class="app gr" style="position:relative;flex:1;display:flex;flex-direction:column;min-height:0;${o.st||''}"><div class="mc"><span><b>GranaGo</b>${sub}</span></div>${o.topo||''}<div class="tot">Total do mês<b>${real(l.reduce((a,g)=>a+g.v,0))}</b></div><div style="overflow:auto;flex:1">${l.map(g=>`<div class="g"><span>${g.n}<small>${g.id} · ${g.d}</small></span><b>${real(g.v)}</b>${o.ex?`<button type="button" class="x" data-a="${o.ex}:${g.id}" aria-label="Excluir ${g.id}">Excluir</button>`:''}</div>`).join('')}${o.pe||''}</div>${o.perg||''}</div>`;

const MOT={};
function escala(p){const t=p.querySelector('.t');if(!t||!p.clientWidth)return;const k=Math.min(p.clientWidth/1920,p.clientHeight/1080);t.style.transform=`translate(${(p.clientWidth-1920*k)/2}px,${(p.clientHeight-1080*k)/2}px) scale(${k})`}
const olho=new ResizeObserver(e=>e.forEach(x=>escala(x.target)));
function monta(el){const id=el.dataset.proto,p=PROTO[id];if(!p){el.textContent='Protótipo '+id+' ausente';return}
 let s=p.estado?p.estado():{},i=0;
 el.innerHTML=`<div class="palco" data-g></div><div class="ctl"><button type="button" data-c="-1">Voltar</button><button type="button" class="ir" data-c="1">Próxima tela</button><button type="button" data-c="0">Recomeçar</button><button type="button" data-c="f">Tela cheia</button><span class="onde" aria-live="polite"></span></div><div class="nota-t"></div><div class="tira" role="group" aria-label="Telas"></div>`;
 const g=el.querySelector('[data-g]'),tira=el.querySelector('.tira');
 const exemplo=(k,de)=>{const e=p.estado?p.estado():{},z=JSON.stringify(e),o=JSON.parse(z);if(de)(p.leva||[]).forEach(c=>{if(JSON.stringify(de[c])!==JSON.stringify(o[c]))e[c]=de[c]});const x=p.telas[k];x.ex&&x.ex(e);return e};const txt=v=>typeof v==='function'?v(s):v;
 tira.innerHTML=p.telas.map((x,k)=>`<div class="mini"><div class="palco" inert>${x.r(exemplo(k))}</div><button type="button" data-k="${k}">${k+1}. ${x.nome}</button></div>`).join('');
 const pinta=()=>{const x=p.telas[i],f=g.contains(document.activeElement)&&(document.activeElement.dataset.a||document.activeElement.dataset.ir);g.innerHTML=x.r(s);escala(g);if(f){const n=[...g.querySelectorAll('button')].find(b=>(b.dataset.a||b.dataset.ir)===f)||g.querySelector('button[data-a],button[data-ir]');n&&n.focus({preventScroll:true})}
  el.querySelector('.onde').textContent=`Tela ${i+1} de ${p.telas.length}: ${x.nome}`;el.querySelector('.nota-t').innerHTML=`<p><b>O que aparece</b>${txt(x.ve)}</p><p><b>O que você faz</b>${txt(x.faz)}</p>`;
  tira.querySelectorAll('[data-k]').forEach((b,k)=>b.setAttribute('aria-current',k===i));el.querySelector('[data-c="-1"]').disabled=!i;el.querySelector('[data-c="1"]').disabled=i===p.telas.length-1};
 const ir=n=>{const k=typeof n==='number'?n:p.telas.findIndex(x=>x.id===n);if(k>=0)i=k};
 const pula=(k,de)=>{s=exemplo(k,de);i=k};
 el.addEventListener('click',e=>{const b=e.target.closest('button');if(!b||b.closest('[inert]'))return;
  if(b.dataset.k){pula(+b.dataset.k,s)}else if(b.dataset.c==='f'){(g.requestFullscreen&&g.requestFullscreen());return}else if(b.dataset.c==='0'){s=p.estado?p.estado():{};i=0}else if(b.dataset.c){pula(Math.max(0,Math.min(p.telas.length-1,i+ +b.dataset.c)),s)}
  else if(b.dataset.ir){ir(b.dataset.ir)}else if(b.dataset.a){const[a,...v]=b.dataset.a.split(':');p.acoes[a](s,v.join(':'),ir)}else{if(b.closest('.t'))el.querySelector('.onde').textContent='O desenho não continua por esta opção. Use as outras ou Próxima tela.';return}pinta()});
 el.addEventListener('input',e=>{const a=e.target.dataset.i;if(a){p.acoes[a](s,e.target.value,ir);if(e.target.type==='range')pinta()}});
 MOT[id]={ir:n=>{pula(typeof n==='number'?n:p.telas.findIndex(x=>x.id===n));pinta()},telas:p.telas.map(x=>x.id)};
 pinta();el.querySelectorAll('.palco').forEach(q=>{olho.observe(q);escala(q)})}
