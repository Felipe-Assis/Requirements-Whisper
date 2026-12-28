/* Testar os números de perto + desafio do Kauã (versão para quem joga só). */
(()=>{
const REGRA=h=>h>=72;
const VERS=[{f:h=>h>72,r:'tarde',m:'Ela só fechava depois de 72 horas. O teste de 72 já mostra: continuava aberto.'},{f:h=>h>=72,r:'certa',m:'Essa estava certa. Provar que está certo também é resultado.'},{f:h=>h>=71,r:'cedo',m:'Ela fechava uma hora antes. Só o teste de 71 mostra.'}];
const regua=(ts)=>`<div style="position:relative;height:150px;margin:16px 40px 56px 150px;border-bottom:4px solid #29232c">${[66,68,70,72,74,76,78].map(h=>`<span style="position:absolute;bottom:-40px;left:${(h-66)/12*100}%;translate:-50%;font-size:21px;white-space:nowrap">${h} h</span>`).join('')}${ts.map(t=>`<span style="position:absolute;bottom:${t.f?12:66}px;left:${(t.h-66)/12*100}%;translate:-50%;text-align:center;font-size:19px;line-height:1.1"><b style="display:grid;place-items:center;width:42px;height:42px;margin:auto;background:${t.f?'#42283f':'#fff'};color:${t.f?'#fff':'#29232c'};border:3px solid #42283f;font-size:20px">${t.h}</b></span>`).join('')}<span class="regl" style="left:-140px;bottom:70px">Aberto</span><span class="regl" style="left:-140px;bottom:18px">Fechado</span><span style="position:absolute;left:0;right:0;bottom:60px;border-top:2px dashed #b9aeb7"></span></div>`;
const horas=(s,a)=>`<div class="lin" style="gap:12px">${bt('−1','h:-1')}<b style="font-size:52px;min-width:170px;text-align:center">${s.h} h</b>${bt('+1','h:1')}<input type="range" min="66" max="78" value="${s.h}" data-i="hr" aria-label="Horas sem resposta" style="flex:1;height:40px;accent-color:#c8743a"></div>`;
const casca=(t,sub,esq,dir,pe)=>sobre('compasso',`<div class="pn" style="left:60px;top:30px;width:1800px;height:1010px"><p class="tt">${t}</p><p class="dica" style="margin:6px 0 20px">${sub}</p><div class="lin" style="align-items:stretch;gap:24px;height:740px"><div class="ca" style="width:760px;padding:26px 30px">${esq}</div><div class="app cpt gr" style="overflow:auto"><div class="mc"><span><b>COMPASSO</b>Gestão interna</span></div><div style="padding:22px 28px;font-size:25px">${dir}</div></div></div><div class="lin" style="margin-top:18px">${pe}</div></div>`);
proto('limite',{
 estado:()=>({h:72,p:null,ts:[],u:null,v:0,dt:[],res:''}),
 telas:[
 {id:'bancada',nome:'Você escolhe as horas',
  ve:'A bancada do Compasso, na semana 6. À esquerda entra o controle de horas; à direita, o chamado e a régua dos testes já feitos.',
  faz:'Escolhe as horas, dá um palpite e executa. O botão só abre depois do palpite.',
  r:s=>casca('Compasso · bancada do Grupo Vértice','Regra RN-07: chamado de troca de senha sem resposta de quem pediu fecha sozinho com 72 horas.',
   `<p class="sec">Há quanto tempo o Edson não responde?</p>${horas(s)}<p class="sec" style="margin-top:34px">O que você acha que acontece?</p><div class="lin">${bt('Continua aberto','p:0',s.p===0?'on':'')}${bt('Fecha sozinho','p:1',s.p===1?'on':'')}</div><div style="margin-top:34px">${bt('Executar em uma cópia','roda','pri',s.p===null)}</div>${s.u?`<div style="margin-top:28px;border-left:8px solid ${s.u.ok?'#8dd694':'#ffd45e'};padding-left:18px"><b>${s.u.ok?'Você previu certo.':'Aconteceu diferente.'}</b><br>Com ${s.u.h} horas, o chamado ${s.u.f?'fechou':'continuou aberto'}.${s.u.h===72?' O limite já conta.':''}</div>`:''}`,
   `<b>#48215 Troca de senha</b><br>Pediu: Edson<br>Estado: <b class="${s.u&&s.u.f?'':'ok'}">${s.u&&s.u.f?'Resolvido pelo sistema':'Em atendimento'}</b><br>${s.u&&s.u.f?`Testado com ${s.u.h} h sem retorno. A regra encerra a partir de 72 h.`:'Sem retorno do solicitante.'}<hr style="border:0;border-top:2px solid #cfc4cd;margin:18px 0"><b>Seus testes</b>${s.ts.length?regua(s.ts):'<br>Nenhum ainda.'}`,
   bt('Guardar ensaio e voltar','')+`<span class="fim">${[71,72,73].every(h=>s.ts.some(t=>t.h===h))?bt('Mostrar ao Kauã','ir:kaua','pri'):'<span class="dica">Teste logo antes, em cima e logo depois do limite.</span>'}</span>`)},
 {id:'virou',nome:'A régua mostra onde vira',ex:s=>{s.ts=[71,72,73].map(h=>({h,f:h>=72}));s.h=72;s.u={h:72,f:true,ok:false}},
  ve:'Depois de três testes: 71 ficou aberto; 72 e 73 fecharam. O chamado e a frase à esquerda mostram o resultado do último.',
  faz:'Vê a virada e chama o Kauã. O botão só aparece com os testes de 71, 72 e 73.',
  r:s=>PROTO.limite.telas[0].r(s)},
 {id:'kaua',nome:'O Kauã te desafia',ex:s=>{s.ts=[71,72,73].map(h=>({h,f:h>=72}))},
  ve:'Quem testou de perto ganha um convite. É opcional e aparece depois da oficina.',
  faz:'Aceita ou volta ao trabalho. Dá para jogar outro dia, pelo notebook.',
  r:s=>cena('compasso',{hora:'16:40',en:6,p:per('kaua',760,870)},fala('Kauã','Eu mexi na regra em três cópias. Descobre se cada uma fecha cedo, tarde ou na hora certa?')+menu([['Manda. Vou achar com poucos testes.','comeca'],['Depois. Tenho a revisão para terminar.','']],'conv so'))},
 {id:'desafio',nome:'Ache a versão quebrada',ex:s=>{s.dt=[{h:71,f:false},{h:72,f:false}];s.h=72},
  ve:'A mesma bancada, com uma regra escondida. Você só vê o que cada teste devolve.',
  faz:'Testa as horas que quiser e dá o veredito. Com 71 e 72 dá para resolver qualquer cópia.',
  r:s=>casca(`Desafio do Kauã · cópia ${s.v+1} de 3`,'O certo é fechar com 72 horas ou mais. Esta cópia faz isso?',
   `<p class="sec">Testar com</p>${horas(s)}<div style="margin:26px 0 40px">${bt('Executar','droda','pri')}</div><p class="sec">Seu veredito</p><div class="col">${[['cedo','Fecha cedo demais'],['certa','Fecha na hora certa'],['tarde','Fecha tarde demais']].map(x=>bt(x[1],'ver:'+x[0],'',!s.dt.length)).join('')}</div>`,
   `<b>Chamado de treino</b><br>Horas testadas: ${s.dt.length}${s.dt.length?regua(s.dt):'<br><br>Comece por um número perto do limite.'}`,
   bt('Desistir e voltar','ir:kaua'))},
 {id:'veredito',nome:'O que cada teste provou',ex:s=>{s.res='tarde';s.dt=[{h:71,f:false},{h:72,f:false}]},
  ve:'O Kauã conta o que tinha feito e qual teste mostra isso. Não há pontos nem tempo.',
  faz:'Vai para a próxima cópia ou para por aqui.',
  r:s=>{const v=VERS[s.v],ok=s.res===v.r,b=[71,72].every(h=>s.dt.some(t=>t.h===h));return cena('compasso',{hora:'16:52',en:6,p:per(ok?'kaua':'kaua-pensa',880,870)},`<div class="app cpt" style="position:absolute;left:120px;top:120px;width:700px;padding:22px 30px 60px;font-size:25px"><b>Seus testes nesta cópia</b>${regua(s.dt)}</div>`+fala('Kauã',(ok?'Achou! ':'Quase. ')+v.m+(b||v.r!=='certa'?'':' Para ter certeza, faltou testar 71 e 72.'))+`<div style="position:absolute;right:90px;bottom:60px;display:flex;gap:16px">${bt('Parar por aqui','ir:kaua')}${s.v<2?bt('Próxima cópia','prox','pri'):bt('Guardar no notebook','ir:guardado','pri')}</div>`)}},
 {id:'guardado',nome:'O que fica no notebook',
  ve:'A anotação guarda a ideia, com o exemplo das 72 horas. A palavra técnica aparece no fim, já explicada.',
  faz:'Relê quando quiser. O Kauã libera novas cópias na semana 7.',
  r:s=>sobre('quarto-noite',note('Registros','Compasso · 6 de 8 registros',`<div class="doc"><h5>Testar perto do limite</h5><hr>A regra muda em 72 horas. Então os testes que mais contam são 71, 72 e 73.<br><br><b>71</b> mostra se fecha cedo demais.<br><b>72</b> mostra se o próprio limite conta.<br><b>73</b> confirma que continua valendo depois.<hr><span class="m">Quem trabalha com teste chama isso de análise de valor limite.</span></div>`))}
 ],
 acoes:{h:(s,d)=>{s.h=Math.max(66,Math.min(78,s.h+ +d));s.u=null;s.p=null},hr:(s,v)=>{s.h=+v;s.u=null;s.p=null},p:(s,v)=>{s.p=+v},
  roda:s=>{const f=REGRA(s.h);s.u={h:s.h,f,ok:+f===s.p};if(!s.ts.some(t=>t.h===s.h))s.ts.push({h:s.h,f});s.p=null},
  comeca:(s,v,ir)=>{s.v=0;s.dt=[];s.h=72;ir('desafio')},droda:s=>{if(!s.dt.some(t=>t.h===s.h))s.dt.push({h:s.h,f:VERS[s.v].f(s.h)})},ver:(s,r,ir)=>{s.res=r;ir('veredito')},prox:(s,v,ir)=>{s.v++;s.dt=[];s.h=72;ir('desafio')}}})})();
