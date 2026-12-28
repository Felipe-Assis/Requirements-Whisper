/* O GranaGo no celular do jogador. */
(()=>{
const LISTA=()=>[{id:'CP-01',n:'Café da padaria',d:'segunda',v:5}];
const NOTAS={Mercado:62,'Gás':38};
const recibos=s=>`<div class="papel" style="position:absolute;left:60px;top:120px;width:330px;rotate:-3deg"><b>Mercado</b><br>Rafa pagou<br><br>R$ 62,00</div><div class="papel" style="position:absolute;left:250px;top:330px;width:330px;rotate:2deg"><b>Gás</b><br>Você pagou<br><br>R$ 38,00</div>`;
const perg=s=>`<div class="perg"><b style="font-size:28px">Excluir este gasto?</b><span style="font-size:23px">${s.p.n}, ${real(s.p.v)}</span><button type="button" class="bx" data-a="confirma">Excluir</button><button type="button" class="bx s" data-a="cancela">Cancelar</button></div>`;
const novo=s=>`<div class="app" style="flex:1;display:flex;flex-direction:column;min-height:0"><div class="mc"><span><b>Novo gasto</b>GranaGo</span></div><div style="padding:18px 22px;flex:1;font-size:23px">O que foi?<div class="lin" style="gap:10px;margin:8px 0 18px">${Object.keys(NOTAS).map(n=>`<button type="button" class="bx ${s.n===n?'':'s'}" style="flex:1" data-a="nome:${n}">${n}</button>`).join('')}</div>Valor<div style="font-size:52px;color:#5b3bc4;font-weight:700">${real(s.c/100)}</div>${s.e?`<div class="mal" style="font-size:21px">${s.e}</div>`:''}</div><div class="tec">${[1,2,3,4,5,6,7,8,9,'Apagar',0,'Lançar'].map(k=>`<button type="button" data-a="tecla:${k}" ${k==='Lançar'?'style="background:#5b3bc4;color:#fff;font-size:25px"':k==='Apagar'?'style="font-size:23px"':''}>${k}</button>`).join('')}</div></div>`;
const app=(s,o={})=>granago(o.t||'No seu celular',s.l,{ex:'excluir',perg:s.p?perg(s):'',pe:(s.av?`<div class="avs">${s.av}</div>`:'')+`<div style="padding:16px 14px;display:grid;gap:10px"><button type="button" class="bx" data-ir="lancar">Lançar gasto</button>${o.m?`<button type="button" class="bx s" data-ir="marcar">Marcar problema</button>`:''}</div>`});
const base=s=>{s.l=[...LISTA(),{id:'MR-02',n:'Mercado',d:'Rafa',v:62},{id:'GS-03',n:'Gás',d:'você',v:38}]};
const quebra=s=>{base(s);s.l=s.l.filter(g=>g.n!=='Mercado');s.sumiu=true;s.av='Exclusão cancelada.';s.passos=['Abriu o GranaGo','Tocou em Excluir em Mercado, R$ 62,00','Tocou em Cancelar','O total foi de R$ 105,00 para R$ 43,00']};
proto('celular',{
 estado:()=>({l:LISTA(),n:'',c:0,e:'',p:null,av:'',passos:['Abriu o GranaGo'],sumiu:false,esp:'',ok:false}),
 telas:[
 {id:'cozinha',nome:'O Rafa pede ajuda',
  ve:'Terça-feira da semana 6, à noite, na cozinha da República. No seu celular está a versão que você escolheu na bancada de manhã. Os recibos ficam na tela porque você vai precisar deles.',
  faz:'Aceita ou deixa para depois. Se deixar, o Rafa divide na planilha dele e a história segue.',
  r:s=>cena('cozinha',{hora:'21:35',en:4,p:per('rafa',1150,860)},recibos()+fala('Rafa','Fiz o mercado e tu pagou o gás. Lança aí no teu aplicativo pra gente dividir?')+menu([['Boa. Vou abrir o GranaGo.','ir:inicio'],['Hoje não. Divide na tua planilha?','']],'vida so'))},
 {id:'inicio',nome:'O celular ganha um início',
  ve:'Hoje o celular da mochila abre direto nos Contatos, e o GranaGo só aparece em testes guiados. Aqui ele ganha uma tela inicial com dois aplicativos.',
  faz:'Abre o GranaGo. Contatos continua a um toque, como antes.',
  r:s=>sobre('cozinha',recibos()+cel('21:36',`<div style="flex:1;background:linear-gradient(#24506f,#101820);padding:60px 40px;display:grid;grid-template-columns:1fr 1fr;gap:30px;align-content:start">${[['Contatos','#2a333d','<svg viewBox="0 0 24 24" width="76" fill="#fff"><circle cx="12" cy="8" r="4.4"/><path d="M3.5 21c0-5 3.6-7.6 8.5-7.6s8.5 2.6 8.5 7.6z"/></svg>',''],['GranaGo','#5b3bc4','<img src="telas/m-granago.webp" alt="" style="width:96px;border-radius:14px;display:block">','ir:app']].map(x=>`<button type="button" ${alvo(x[3])} style="text-align:center;font-size:25px"><span style="display:grid;place-items:center;height:190px;background:${x[1]};border-radius:40px;font-size:60px;font-weight:700;margin-bottom:12px">${x[2]}</span>${x[0]}</button>`).join('')}</div>`)+`<p class="dica" style="position:absolute;left:1320px;top:900px;width:480px">Setas escolhem, Enter abre, Esc guarda o celular.</p>`)},
 {id:'app',nome:'O aplicativo funciona',
  ve:'O GranaGo com as mesmas cores da bancada. O café da padaria já está lá: você lançou na semana 1.',
  faz:'Toca em Lançar gasto. A lista e o total respondem na hora.',
  r:s=>sobre('cozinha',recibos()+cel('21:37',app(s))+`<div class="fala" style="left:1310px;top:620px;width:560px;height:330px;padding:24px 30px"><b class="n" style="color:${CORES.Rafa}">Rafa</b>${s.l.length>2?'Lançou os dois? Deixa eu ver.':'São dois: o mercado, que fui eu, e o gás.'}</div>`)},
 {id:'lancar',nome:'Lançar um gasto',ex:s=>{s.n='Mercado';s.c=6200},
  ve:'Um formulário curto: o que foi e quanto custou. O teclado numérico faz parte da tela.',
  faz:'Escolhe Mercado, digita 6200 e toca em Lançar. Tente lançar zerado para ver o aviso.',
  r:s=>sobre('cozinha',recibos()+cel('21:38',novo(s))+`<p class="dica" style="position:absolute;left:1320px;top:900px;width:480px">No teclado, os números digitam direto. Esc volta sem lançar.</p>`)},
 {id:'apagar',nome:'Você toca em Excluir e muda de ideia',ex:s=>{base(s);s.p=s.l[1];s.t0=105;s.l=s.l.filter(g=>g.n!=='Mercado')},
  ve:'A pergunta abriu por cima da lista. Repare no total: o mercado já saiu antes da resposta.',
  faz:'Toca em Cancelar. Se chegou aqui lançando os gastos, toca antes em Excluir no mercado.',
  r:s=>sobre('cozinha',recibos()+cel('21:40',app(s,{m:1}))+`<div class="fala" style="left:1310px;top:620px;width:560px;height:330px;padding:24px 30px"><b class="n" style="color:${CORES.Rafa}">Rafa</b>Ih, acho que o mercado foi 60. Apaga... não, foi 62 mesmo. Cancela!</div>`)},
 {id:'sumiu',nome:'O defeito aparece em casa',ex:quebra,
  ve:'Exemplo com a versão que tem o defeito: cancelar uma exclusão apaga o gasto. O aviso diz “cancelada”, mas o mercado saiu.',
  faz:'Confere a lista e percebe. O botão Marcar problema fica sempre no aplicativo, sem piscar.',
  r:s=>sobre('cozinha',recibos()+cel('21:41',app(s,{m:1}))+`<div class="fala" style="left:1310px;top:620px;width:560px;height:330px;padding:24px 30px"><b class="n" style="color:${CORES.Rafa}">Rafa</b>${s.sumiu?'Ué, cadê o meu mercado?':'Esse aí pode apagar.'}</div>`)},
 {id:'marcar',nome:'Marcar problema',ex:quebra,
  ve:'O jogo guardou os seus passos enquanto você mexia. Só falta dizer o que você esperava.',
  faz:'Escolhe o que esperava e guarda. Também dá para sair sem registrar.',
  r:s=>sobre('cozinha',`<div class="pn" style="left:330px;top:90px;width:1260px;height:880px"><p class="tt">Marcar problema</p><p class="dica" style="margin:8px 0 26px">Os passos foram guardados enquanto você usava o aplicativo.</p><div class="doc">${s.passos.map((x,i)=>`<div style="padding:7px 0"><b>${i+1}.</b> ${x}</div>`).join('')}</div><p class="sec" style="margin:28px 0 14px">O que você esperava que acontecesse?</p><div class="col">${['O mercado continuar na lista.','O aplicativo avisar antes de apagar.','Não sei dizer. Só achei estranho.'].map((x,i)=>bt(x,'espera:'+x,s.esp===x?'on':'')).join('')}</div><div class="lin" style="position:absolute;left:48px;right:48px;bottom:40px">${bt('Sair sem registrar','ir:cozinha')}${bt('Guardar para mostrar ao Davi','ir:davi','pri fim',!s.esp)}</div></div>`)},
 {id:'davi',nome:'Na quarta, o Davi repete',ex:s=>{quebra(s);s.esp='O mercado continuar na lista.'},
  ve:'A sua anotação aparece ao lado do Davi. É ela que permite repetir o defeito.',
  faz:'Escolhe como mostrar. As duas respostas reabrem a bancada, numa cena nova de quarta de manhã. O conserto acontece lá e não aparece neste desenho.',
  r:s=>cena('casarao-manha',{hora:'09:30',en:8,p:per('davi',1230,860)},`<div class="doc" style="position:absolute;left:150px;top:120px;width:820px;font-size:24px;padding:24px 30px"><b>Problema marcado na República</b><hr>${s.passos.map((x,i)=>`${i+1}. ${x}<br>`).join('')}<br><b>Esperava:</b> ${s.esp||'Só achei estranho.'}</div>`+fala('Davi','Mano, com os passos eu consigo repetir. Bora consertar na bancada?')+menu([['Bora. Primeiro repete igual, depois a gente mexe.','ir:fim'],['Mostra onde ele apaga antes da resposta.','ir:fim']],'so'))},
 {id:'fim',nome:'A conta fecha na cozinha',ex:s=>{base(s)},
  ve:'A mesma cozinha, dias depois do conserto na bancada. O café é só seu e fica fora da divisão.',
  faz:'Tenta de novo: exclui e cancela. Desta vez o mercado fica.',
  r:s=>{if(!s.ok){s.ok=true;base(s);s.av='';s.p=null}return cena('cozinha',{hora:'20:10',en:6,p:per('rafa',210,690,350)},cel('20:10',app(s,{t:'Versão corrigida'}),'left:1080px;top:112px;height:612px')+fala('Rafa',s.av==='Exclusão cancelada.'?'Cancelou e ficou! Tá bom, vai: talvez eu aposente a planilha.':'Paguei 62, tu pagou 38. Dá cinquenta pra cada, então tu me deve doze. Bateu com a planilha!'))}}
 ],
 acoes:{
  depois:(s,v,ir)=>{ir('cozinha')},nome:(s,n)=>{s.n=n;s.e=''},
  tecla:(s,k,ir)=>{if(k==='Apagar')s.c=Math.floor(s.c/10);else if(k==='Lançar'){if(!s.n)s.e='Escolha o que foi.';else if(!s.c)s.e='O valor precisa ser maior que zero.';else if(s.l.some(g=>g.n===s.n))s.e='Esse gasto já está na lista.';else if(s.c!==NOTAS[s.n]*100)s.e='Confira: no recibo está '+real(NOTAS[s.n])+'.';else{s.l.push({id:s.n==='Mercado'?'MR-02':'GS-03',n:s.n,d:s.n==='Mercado'?'Rafa':'você',v:s.c/100});s.passos.push(`Lançou ${s.n}, ${real(s.c/100)}`);s.av='Gasto lançado.';s.n='';s.c=0;s.e='';ir(s.l.some(g=>g.n==='Mercado')&&s.l.some(g=>g.n==='Gás')?'apagar':'app')}}else if(s.c<1e6)s.c=s.c*10+ +k;if(k!=='Lançar')s.e=''},
  excluir:(s,id)=>{s.p=s.l.find(g=>g.id===id);s.t0=s.l.reduce((a,g)=>a+g.v,0);s.av='';if(!s.ok)s.l=s.l.filter(g=>g.id!==id)},
  cancela:(s,v,ir)=>{if(!s.ok){if(s.p.n==='Mercado')ir('sumiu');s.passos.push(`Tocou em Excluir em ${s.p.n}, ${real(s.p.v)}`,'Tocou em Cancelar',`O total foi de ${real(s.t0)} para ${real(s.t0-s.p.v)}`);s.sumiu=true}s.p=null;s.av='Exclusão cancelada.'},
  confirma:s=>{if(!s.ok){base(s);s.p=null;s.av='O Rafa pediu para cancelar. Lista reposta neste exemplo.';return}s.l=s.l.filter(g=>g.id!==s.p.id);s.passos.push(`Excluiu ${s.p.n}`);s.p=null;s.av='Gasto excluído.'},
  espera:(s,x)=>{s.esp=x}
 }})})();
