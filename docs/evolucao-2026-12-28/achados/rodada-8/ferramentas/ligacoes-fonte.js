/* Rodada 8: ligações ao longo da história. Depende de kit.js e kit4.js. O estilo próprio (classes l8-) vai junto.
   Retratos e fundos são os do jogo, reduzidos e embutidos em L8IMG. Os roteiros completos estão em achados/rodada-8/ligacoes.md. */
/*L8IMG*/
(()=>{
document.head.insertAdjacentHTML('beforeend',`<style>
.l8-q{position:absolute;inset:0;background:center/cover;transform:scale(var(--z,1));transform-origin:var(--o,50% 50%)}.l8-v{position:absolute;inset:0;background:linear-gradient(#05080b66,#05080b22 40%,#05080b77)}
.l8-pi{position:absolute;left:50%;top:26px;translate:-50% 0;display:flex;align-items:center;gap:20px;background:#0f171ef2;color:#fff;border-radius:60px;padding:14px 36px 14px 26px;font-size:27px;white-space:nowrap}.l8-pi .onda{fill:#8fd6a8;width:180px;height:36px}.l8-pi small{display:block;color:#c9d2d9;font-size:22px}.l8-pi.caiu{background:#5b1f1cf5}
.l8-rt{position:absolute;right:50px;top:112px;width:400px;height:334px;background:linear-gradient(#33505a,#18262d);border:6px solid #a58b42;overflow:hidden}.t .l8-rt img{position:absolute;left:50%;bottom:0;translate:-50% 0;height:310px;max-width:none}
.l8-fi{position:absolute;left:300px;top:300px;font-size:27px}
.l8-ch{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;background:linear-gradient(#33505a,#18262d);color:#fff;text-align:center;padding:0 30px}.l8-ch b{font-size:48px;line-height:1.1}.l8-ch>span{font-size:27px}
.l8-ft{border-radius:50%;flex:none;display:grid;place-items:center;background:#dfe6ea;overflow:hidden;position:relative;color:#44545c}.t .l8-ft img{width:100%;height:100%;object-fit:cover;object-position:50% 12%;max-width:none}.t .l8-ft svg{width:56%;height:56%}
.l8-at{display:flex;gap:70px;margin-top:64px}.t .l8-at button{display:grid;justify-items:center;gap:14px;font-size:26px;text-align:center}.l8-at i{width:112px;height:112px;border-radius:50%;display:grid;place-items:center;color:#fff}.l8-at svg{width:54px;height:54px}
.l8-no{position:absolute;background:#0f1a22f2;color:#fff;padding:26px 32px;font-size:28px;line-height:1.42}.l8-no>b{display:block;color:#ffd45e;font-size:25px;margin-bottom:8px}
.l8-lv{display:flex;align-items:center;background:var(--c);color:#fff;font-size:26px}.t .l8-lv button,.l8-lv span{flex:1;text-align:center;padding:14px 4px 12px;border-bottom:6px solid #0000}.l8-lv [aria-current]{border-color:#fff;font-weight:700}
.l8-li{flex:1;overflow:auto;background:#fff;color:#1d2a30}.t .l8-li button{display:flex;gap:16px;align-items:center;width:100%;padding:13px 20px;border-bottom:2px solid #e7ecee;border-left:9px solid #0000;font-size:25px;line-height:1.2}.t .l8-li button:hover{background:#eef4f6}.t .l8-li button[aria-pressed=true]{background:var(--b);border-left-color:var(--c)}.l8-li span.x{flex:1;min-width:0}.l8-li small{display:flex;gap:8px;align-items:center;font-size:20px;color:#4c5b62;margin-top:3px}.l8-li small.p{color:#a32a2a;font-weight:700}.l8-li small svg{width:22px;height:22px}.l8-li .h{font-size:19px;color:#4c5b62;text-align:right;white-space:nowrap}
.l8-de{position:absolute;left:1310px;top:112px;width:550px;background:#fdfbf2;color:#202d33;padding:30px 34px;font-size:26px;line-height:1.42;box-shadow:0 14px 34px #0008}.l8-de b.tt8{display:block;font-size:32px;margin-bottom:6px}.l8-de .tr8{display:block;border-left:6px solid #a58b42;padding-left:18px;margin:16px 0}.t .l8-de button{background:#1d6b3a;color:#fff;padding:14px 26px;font-size:26px;font-weight:700;margin-top:8px}
.l8-av{margin:24px 22px 0;background:#ffffffee;color:#1d2a30;border-radius:22px;padding:18px 22px;font-size:25px;line-height:1.35;text-align:left}.l8-av b{display:flex;gap:12px;align-items:center;font-size:24px;margin-bottom:4px}.l8-av svg{width:28px;height:28px}.l8-av.p b{color:#a32a2a}
.l8-bl{flex:1;padding-top:44px;color:#fff;text-align:center;display:flex;flex-direction:column}.l8-bl>strong{font-weight:400;font-size:86px;line-height:1}.l8-bl>span{font-size:25px}
.t .l8-seg{position:absolute;right:70px;bottom:72px;background:#101820e6;color:#fff;padding:13px 26px;font-size:27px;z-index:6}.l8-seg i{display:inline-block;margin-left:12px;border:11px solid transparent;border-left:17px solid #ffd45e;border-right:0}
.t .l8-ot{position:absolute;right:50px;top:466px;background:#101820e6;color:#fff;padding:12px 24px;font-size:25px}
.t .fala.l8-cp{padding-right:70px}
.t .l8-se{top:340px}
.l8-cel{display:none}
@media(max-width:700px){.l8-cel{display:grid;gap:8px;margin-top:14px;padding:14px;background:#12232a;color:#fff;border-radius:10px;font-size:16px;line-height:1.45}.l8-cel>span b{display:block;color:#ffd9a0;font-size:14px}.l8-cel button{font:inherit;text-align:left;min-height:44px;padding:9px 14px;border:0;border-radius:8px;background:#99ccff;color:#101820;cursor:pointer}.l8-cel button[aria-pressed=true]{outline:3px solid #ffd45e}.l8-cel .l8-ro{display:flex;flex-wrap:wrap;gap:8px;margin-top:6px}.l8-cel .l8-ro button{background:#2f434c;color:#fff;font-size:14px}.l8-cel button:focus-visible{outline:3px solid #fff;outline-offset:2px}}
@media(prefers-reduced-motion:no-preference){.l8-seg i{animation:l8s 1.3s ease-in-out infinite}@keyframes l8s{50%{opacity:.25}}.l8-toca{animation:l8t 1.6s infinite}@keyframes l8t{0%,24%,100%{rotate:0deg}4%,12%,20%{rotate:-1.1deg}8%,16%{rotate:1.1deg}}}
</style>`);
Object.assign(CORES,{'Vó':'#f2c48d','César':'#7fb2ff','Joice':'#ffb0a0','Rafa':'#c8b6ff'});
/* Em tela estreita o palco reduz demais: textos e botões se repetem embaixo, em tamanho de leitura. */
const celular=h=>{const d=document.createElement('template');d.innerHTML=h;let txt='',ops='',rota='';d.content.querySelectorAll('.fala,.l8-pi,.l8-no,.l8-de,.l8-av,.l8-ch>b,button[data-a]').forEach(n=>{
 if(n.tagName==='BUTTON'){const c=n.cloneNode(true),on=n.getAttribute('aria-pressed'),t=(n.getAttribute('aria-label')||c.textContent).trim(),b=`<button type="button" data-a="${n.dataset.a}"${on?` aria-pressed="${on}"`:''}>${on==='true'?'✓ ':''}${t}</button>`;n.closest('.tr4')?rota+=b:ops+=b;return}
 const c=n.cloneNode(true);c.querySelectorAll('button,svg').forEach(x=>x.remove());c.querySelectorAll('br').forEach(x=>x.replaceWith(' '));c.querySelectorAll('.tr8').forEach(x=>x.prepend('. '));const b=c.querySelector('b');let q='';if(b&&c.firstElementChild===b){q=`<b>${b.textContent}</b>`;b.remove()}c.querySelectorAll('small').forEach(x=>x.prepend('. '));if((q+c.textContent).trim())txt+=`<span>${q}${c.textContent.trim()}</span>`});return `<span class="l8-cel">${txt}${ops}${rota?`<span class="l8-ro">${rota}</span>`:''}</span>`};
const prot=(id,p)=>{p.telas=p.telas.map(x=>({...x,ve:s=>(typeof x.ve==='function'?x.ve(s):x.ve)+celular(x.r(s))}));proto(id,p)};
const FT={rafa:1,davi:1,vini:1,jorge:1,cesar:1,heitor:1,ingrid:1,lorena:1};
const foto=(k,t)=>`<span class="l8-ft" style="width:${t}px;height:${t}px">${k==='vo'?'<img src="telas/v7-vo-selfie.webp" alt="">':k==='num'?IC.pessoa:k==='posto'?IC.prancheta:FT[k]?`<img src="${L8IMG[k]}" alt="">`:`<img src="telas/r-${k}.webp" alt="">`}</span>`;
const F=f=>L8IMG[f]?L8IMG[f]:`telas/f-${f}.webp`;
const fundo=(f,z=1,o='50% 50%')=>`<div class="l8-q" style="background-image:url(${F(f)});--z:${z};--o:${o}"></div><div class="l8-v"></div>`;
const seg=(a,t='Continuar')=>`<button type="button" class="l8-seg" data-a="${a}">${t} <i></i></button>`;
const liga=(r,hora,ft,nome,sub,sim,nao,st='')=>fone4(r,hora,`<div class="l8-ch">${foto(ft,220)}<b>${nome}</b><span>${sub}</span><div class="l8-at"><button type="button" data-a="${nao}"><i style="background:#8f2f2a"><span style="rotate:135deg;display:block">${IC.fone}</span></i>Agora não</button><button type="button" data-a="${sim}"><i style="background:#1d6b3a">${IC.fone}</i>Atender</button></div></div>`,st).replace('class="f4"','class="f4 l8-toca"');

/* Cada ligação é um conjunto de falas. f: fundo, z e o: enquadramento, n: quem fala, ft: retrato, pi: tarja, op: respostas, nx: próxima. */
const C={
 davi:{
  a:{f:'quarto-manha',z:1.25,o:'20% 80%',n:'Davi',ft:'davi',t:'Fala! Te acordei? Pô, te acordei. É rápido, eu tô no ônibus com o beta aberto.',op:[['“São sete da manhã, Davi.”','b1'],['“Tá. O que você tá testando?”','b2']]},
  b1:{f:'quarto-manha',z:1.25,o:'20% 80%',n:'Davi',ft:'davi',t:'Sete e vinte! É que depois enche, e em pé eu não consigo nem digitar.',nx:'c'},
  b2:{f:'quarto-manha',z:1.25,o:'20% 80%',n:'Davi',ft:'davi',t:'O túnel! Vou lançar a passagem lá dentro, sem sinal nenhum.',nx:'c'},
  c:{f:'quarto-manha',z:1.5,o:'62% 40%',n:'Davi',ft:'davi',t:'Quatro e trinta, ida. Lancei. Agora é só sair do túnel e ver se ele aparece uma vez ou duas.',nx:'d'},
  d:{f:'quarto-manha',z:1.5,o:'62% 40%',n:'Davi',ft:'davi',t:'Ó, tá clareando ali na frente. Voltou o sinal. Apareceu u…',nx:'e'},
  e:{f:'quarto-manha',pi:['A ligação caiu','Davi, 1 min 12 s'],t:'Um ou dois?',op:[['Ligar de volta','g'],['Virar para o lado e dormir','z']]},
  g:{f:'quarto-manha',z:1.25,o:'20% 80%',n:'Davi',ft:'davi',t:'Um! Apareceu um só! Quatro e trinta, uma vez, bonitinho.',op:[['“E o total, mudou?”','h1'],['“Boa! Agora posso dormir?”','h2']]},
  h1:{f:'quarto-manha',z:1.25,o:'20% 80%',n:'Davi',ft:'davi',t:'O total… tá igual. Deve ser o sinal ainda. Pera, fechei e abri. Foi, agora foi!',fim:1},
  h2:{f:'quarto-manha',z:1.25,o:'20% 80%',n:'Davi',ft:'davi',t:'Pode, pode. Foi mal, viu? Segunda eu te pago um café.',fim:1},
  z:{f:'quarto-manha',h:'09:30',pi:['Mensagem de Davi','às 7h24'],t:'Você acorda às nove e meia. “UM!! apareceu um só. e vc dormiu ne kkk”',fim:1}},
 rafa:{
  a:{f:'quarto-noite',toca:1},
  n:{f:'quarto-noite',n:'Rafa',per:1,pi:0,t:'Era eu! Saí sem chave e sem celular. Fiquei vinte minutos acenando pra essa janela, e quem acenou de volta foi a vizinha.',fim:1},
  b:{f:'quarto-noite',z:1.2,o:'70% 80%',n:'Rafa',ft:'rafa',pi:['Em ligação com Número desconhecido','Viva-voz desligado'],t:'Sou eu, o Rafa. Troquei… não, não troquei de número! Esquece, comecei mal.',op:[['“Prova que é você. Que primo seu dirige?”','c1'],['Ir até a janela','c2'],['“Já tô descendo.”','c3']]},
  c1:{f:'quarto-noite',z:1.2,o:'70% 80%',n:'Rafa',ft:'rafa',t:'Nenhum! O Léo nem dirige! Tá, essa foi boa. Agora desce, que eu tô na padaria sem chave e sem celular.',nx:'d'},
  c2:{f:'quarto-noite',z:2.1,o:'56% 26%',n:'Rafa',ft:'rafa',t:'Tá me vendo? Do outro lado da rua, sou eu, o do pão. Saí sem a chave e sem o celular, os dois.',nx:'d'},
  c3:{f:'quarto-noite',z:1.2,o:'70% 80%',n:'Rafa',ft:'rafa',t:'Já? Você nem perguntou nada! E se fosse golpe? Não, desce, desce, que o pão tá esfriando.',nx:'d'},
  d:{f:'quarto-noite',z:1.2,o:'70% 80%',n:'Rafa',ft:'rafa',t:'E anda, que o moço quer o telefone dele de volta.',fim:1}},
 vini:{
  a:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Oi, mãe, sou eu. Escuta, na quinta não precisa levar nada, tá? Vai ter comida lá.',op:[['“Vinícius, você ligou errado.”','b1'],['Deixar ele falar','b2']]},
  b1:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Como assim, errado? Mãe, sua voz tá… ai. Ai, meu. Não é a minha mãe.',nx:'f'},
  b2:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Não é piquenique, mãe, é uma apresentação. Eu guardei lugar na frente pra você, no corredor.',nx:'c'},
  c:{f:'quarto-noite',z:1.4,o:'85% 70%',n:'Vinícius',ft:'vini',t:'E se for filmar, vira o celular de lado. De lado, mãe. Na formatura eu fiquei parecendo uma porta.',nx:'d'},
  d:{f:'quarto-noite',z:1.4,o:'85% 70%',n:'Vinícius',ft:'vini',t:'Mãe? Você tá quieta. Você nunca fica quieta.',op:[['“Não é a sua mãe.”','e1'],['“De lado. Anotado.”','e2']]},
  e1:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Ai, não. Quanto você ouviu?',op:[['“Desde a comida.”','g1'],['“Quase nada.”','g2'],['“Ela vai gostar do lugar na frente.”','g3']]},
  e2:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Ai, não. Você ouviu tudo, né?',op:[['“Desde a comida.”','g1'],['“Quase nada.”','g2'],['“Ela vai gostar do lugar na frente.”','g3']]},
  g1:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Tudo, então. Ela vai levar do mesmo jeito, eu só falo pra depois poder dizer que falei.',nx:'f'},
  g2:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Mentira, mas obrigado.',nx:'f'},
  g3:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Vai. Na formatura ela pegou dois ônibus e chegou antes de mim.',nx:'f'},
  f:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Vinícius',ft:'vini',t:'Deixa eu ligar pra ela, agora olhando o nome. Boa noite, e desculpa o domingo!',fim:1}},
 jorge:{
  a:{f:'quarto-noite',z:1.15,o:'20% 80%',pi:['Em ligação com Jorge','Ninguém disse alô'],t:'Tem um zumbido de ar-condicionado e uma cadeira de rodinha indo e voltando.',nx:'b'},
  b:{f:'quarto-noite',z:1.4,o:'85% 70%',pi:['Em ligação com Jorge','A voz vem de longe'],n:'Jorge',t:'Contei para eles, Neide. Março.',op:[['Desligar','x'],['“Jorge?”','j'],['Continuar ouvindo','c']]},
  c:{f:'quarto-noite',z:1.4,o:'85% 70%',pi:['Em ligação com Jorge','A voz vem de longe'],n:'Jorge',t:'Ficou todo mundo quieto. Depois teve bolo.',nx:'d'},
  d:{f:'quarto-noite',z:1.7,o:'56% 26%',pi:['Em ligação com Jorge','A voz vem de longe'],n:'Jorge',t:'A senhora fica com quem, hein? O Kauã tem mão boa. Aperta tudo, mas tem mão boa.',nx:'e'},
  e:{f:'quarto-noite',z:1.7,o:'56% 26%',pi:['Em ligação com Jorge','A voz vem de longe'],t:'Um bipe. Depois outro.',nx:'g'},
  g:{f:'quarto-noite',z:1.7,o:'56% 26%',pi:['Em ligação com Jorge','A voz vem de longe'],n:'Jorge',t:'Não apita para mim, que eu ainda não fui.',op:[['Desligar','x'],['“Jorge?”','j']]},
  x:{f:'quarto-noite',pi:0,t:'Você desliga devagar, como se fizesse barulho.',fim:1},
  j:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Jorge',ft:'jorge',t:'Quem está aí? … É você. Eu não liguei, o telefone estava no bolso.',nx:'k'},
  k:{f:'quarto-noite',z:1.15,o:'20% 80%',n:'Jorge',ft:'jorge',t:'Bom. Já que ligou, boa noite. Meu e da Neide.',fim:1}},
 sonia:{
  a:{f:'cozinha',joice:1,pi:0,n:'Joice',t:'Eu segui tudo e virou parede. A colher fica em pé no meio da panela. Sozinha.',op:[['Ligar para a Sônia e deixar no viva-voz','b'],['Mandar uma foto da panela','m']]},
  b:{f:'cozinha',joice:1,n:'Sônia',t:'Ambulatório, boa noite. Nome completo, por favor.',nx:'c'},
  c:{f:'cozinha',joice:1,n:'Joice',t:'Sônia? É a Joice, do arroz.',nx:'d'},
  d:{f:'cozinha',joice:1,n:'Sônia',t:'Ih, atendi no automático. O que foi que aconteceu com o arroz?',nx:'e'},
  e:{f:'cozinha',joice:1,n:'Joice',t:'A colher tá em pé.',op:[['“Em pé sozinha, Sônia.”','f1'],['“Dá pra salvar?”','f2']]},
  f1:{f:'cozinha',joice:1,n:'Sônia',t:'Sozinha? Faz assim: desliga o fogo e não encosta mais.',nx:'g'},
  f2:{f:'cozinha',joice:1,n:'Sônia',t:'Se a colher cair, dá. Desliga esse fogo.',nx:'g'},
  g:{f:'cozinha',joice:1,n:'Sônia',t:'Eu tô saindo do balcão agora. Passo aí.',fim:1},
  m:{f:'cozinha',joice:1,pi:['Mensagem de Sônia','agora'],t:'“Estou saindo do balcão. Passo aí.”',fim:1}}};
const PI={davi:['Em ligação com Davi','Viva-voz desligado'],rafa:['Em ligação com Rafa, da padaria','Viva-voz desligado'],vini:['Em ligação com Vinícius','Viva-voz desligado'],jorge:['Em ligação com Jorge','Viva-voz desligado'],sonia:['Em ligação com Ambulatório','No viva-voz da sala']};
const H={davi:'07:21',rafa:'19:00',vini:'20:31',jorge:'21:05',sonia:'19:20'};
const passo=(c,s)=>{const k=s.no[c],x=C[c][k],pi=x.pi===0?null:x.pi||PI[c],liga1=pi&&!pi[0].startsWith('Mensagem')&&!pi[0].startsWith('A ligação');
 return tela('quarto-noite',fundo(x.f,x.z,x.o)+(x.joice?`<img src="${L8IMG.colher}" alt="Joice, com a colher na mão" style="position:absolute;left:300px;bottom:-150px;height:1010px;max-width:none">`:'')+(x.per?per('rafa',1080,960):'')+hud(x.h||H[c],8)
  +(pi?`<div class="l8-pi ${pi[0].startsWith('A ligação')?'caiu':''}">${liga1?onda(k.charCodeAt(0)):''}<span>${pi[0]}<small>${pi[1]}</small></span></div>`:'')
  +(x.ft?`<div class="l8-rt"><img src="${L8IMG[x.ft]}" alt=""></div>`:'')
  +(x.op?menu(x.op.map(o=>[o[0],`no:${c}.${o[1]}`]),'conv l8-mn'):'')
  +fala(x.n||'',x.t).replace('class="fala','class="fala l8-cp')
  +(x.nx?seg(`no:${c}.${x.nx}`):x.fim?seg(`no:${c}.${Object.keys(C[c])[0]}`,'Ouvir de novo'):'')+rap())};

/* Chamadas recentes por rota. como: p perdida, r recebida, f feita. */
const VO=['vo','Vó','domingo, semana 3','10:05','r','6 min','Ela perguntou da farmácia, que cobrou o remédio duas vezes. Desligou porque tinha passarinho no mamoeiro.','“Então amanhã eu volto lá com as duas notinhas.”'];
const RAF=['rafa','Padaria (Rafa)','domingo, semana 5','19:00','r','1 min','Era o Rafa, sem chave e sem celular. Antes de você atender, aqui dizia “Número desconhecido”.','“E anda, que o moço quer o telefone dele de volta.”'];
const RC={
 startup:[['vini','Vinícius','domingo, semana 7','20:30','r','2 min','Ele achou que estava falando com a mãe.','“Mãe? Você tá quieta. Você nunca fica quieta.”'],['davi','Davi','sábado, semana 6','07:23','f','1 min','Você ligou de volta depois do túnel. Apareceu um gasto só.','“O total… tá igual. Deve ser o sinal ainda.”'],RAF,['lorena','Lorena','sexta, semana 4','17:50','p','','Era por causa do gelo. Ela contou quando você subiu.',''],VO],
 saude:[['posto','Ambulatório (Sônia)','semana 7','19:20','f','2 min','Você ligou no viva-voz, com a Joice do lado. Sônia veio ver a panela.','“Se a colher cair, dá. Desliga esse fogo.”'],['cesar','César','domingo, semana 6','19:00','r','3 min','Ele ligou como paciente. O nome dele estava na tela.','“Desde quando eu fumo? Desde… os quinze! Quinze. Anota isso.”'],RAF,['heitor','Heitor','sexta, semana 4','21:40','r','14 s','O guarda-chuva preto não era seu.','“Certo. Vou ligar para o próximo.”'],['vo','Vó','domingo, semana 3','10:05','p','','Ela não deixou recado.','',1]],
 corporativo:[['ingrid','Ingrid','quinta, semana 8','22:40','p','','Ela queria saber se você já estava dormindo. Era para não atender.',''],['edson','Edson','quinta, semana 7','11:54','f','1 min','Você ligou da calçada, longe do eco do saguão.','“Então às duas eu finjo que não sabia.”'],RAF,['jorge','Jorge','sexta, semana 4','21:05','r','9 min','Ligou sem querer. O telefone estava no bolso.',''],['vo','Vó','domingo, semana 3','10:05','r','5 min','O telefone de casa estava mudo desde quinta, e o chamado já dizia resolvido.','“Eu tiro do gancho e não faz nada!”']]};
const TX={p:'Perdida',r:'Recebida',f:'Você ligou'},SE={p:'<path d="M6 6l12 12M18 9v9H9"/>',r:'<path d="M18 6 6 18M6 9v9h9"/>',f:'<path d="M6 18 18 6M9 6h9v9"/>'};
const PER={
 startup:{f:'quarto-manha',h:'07:26',d:'sábado, semana 6',quem:'Davi',a:'Você não atendeu às 7h20.',m:['Davi','era nada nao, tava testando um negocio no onibus. dorme ai'],no:'Na semana 7, quando a Lorena acha o defeito do total, ele não tem o que lembrar. Ninguém perde nada.'},
 saude:{f:'quarto-noite',h:'19:02',d:'domingo, semana 6',quem:'César',a:'Você não atendeu às 19h.',m:['César','era trote<br>um trote de trabalho'],no:'O ensaio dele acontece do mesmo jeito. Você só descobre o paciente de sessenta anos na sala.'},
 corporativo:{f:'quarto-noite',h:'22:41',d:'quinta, semana 8',quem:'Ingrid',a:'Você não atendeu às 22h40.',m:null,no:'Não chega mensagem nenhuma. Na noite da implantação, ela diz: “Liguei para você ontem e ninguém atendeu. Ótimo.”'}};
const rota=(s,v)=>{s.r=v;s.i=0};
/* A lista muda com a semana. A Vó só pode ser chamada de volta até o fim da semana 4. */
const VO2=['vo','Vó','domingo, semana 3','10:20','f','6 min','Você ligou de volta. A tela do posto apagou, e ela contou duas vezes a operação de 82.','“Então na terça eu levo tudo escrito num papel.”'];
const PD={davi:['07:20','Ele estava testando o beta no ônibus. Deixou uma mensagem.'],cesar:['19:00','Era trote. Um trote de trabalho.'],ingrid:['22:40','Ela queria saber se você já estava dormindo. Era para não atender.']};
const lista=s=>RC[s.r].map(x=>s.pe&&PD[x[0]]?[x[0],x[1],x[2],PD[x[0]][0],'p','',PD[x[0]][1],'']:x[8]?(s.vo?VO2:s.w===4?x:x.slice(0,8)):x).filter(x=>+x[2].match(/semana (\d)/)[1]<=s.w);
const semana=s=>`<div class="tr4 l8-se" role="group" aria-label="Semana desta prévia"><span>Fim da</span>${[4,8].map(w=>`<button type="button" data-a="sem:${w}" aria-pressed="${s.w===w}">Semana ${w}</button>`).join('')}</div>`;
prot('ligacoes8',{leva:['r'],estado:()=>({r:'startup',i:0,w:8,vo:0,pe:0,no:{davi:'a',rafa:'a',vini:'a',jorge:'a',sonia:'a'}}),
 acoes:{no:(s,v)=>{const[c,k]=v.split('.');s.no[c]=k},ir:(s,v,ir)=>ir(v),rota,li:(s,v)=>{s.i=+v},sem:(s,v)=>{s.w=+v;s.i=0},vo:s=>{s.vo=1},perd:(s,v,ir)=>{s.pe=1;s.w=8;s.i=lista(s).findIndex(x=>PD[x[0]]);ir('recentes')},nada:(s,v,ir)=>{s.r='startup';ir('perdida')}},
 telas:[
 {id:'toca',nome:'Startup: sábado, 7h20',ve:'O celular toca numa hora ruim. O nome, a foto e os dois botões ocupam a tela do aparelho. Não há contagem de tempo.',faz:'Atenda, ou escolha “Agora não” para ver o que acontece.',r:()=>tela('quarto-manha',fundo('quarto-manha',1.2,'20% 80%')+`<div class="l8-no" style="left:70px;top:400px;width:520px"><b>Sábado, semana 6</b>O celular está tocando em algum lugar do cobertor.</div>`+liga('startup','07:20','davi','Davi','Celular','ir:tunel','nada'))},
 {id:'tunel',nome:'A ligação cai no túnel',ve:'Davi testa o beta no ônibus. A ligação cai no meio da palavra, e desta vez é você quem liga.',faz:'Responda e, quando cair, ligue de volta ou durma. Se você perguntar do total, a semana 7 lembra disso.',ex:s=>{s.no.davi='e'},r:s=>passo('davi',s)},
 {id:'rafa',nome:'Todas as rotas: número desconhecido',ve:'Domingo da semana 5. Rafa saiu sem chave e sem celular e ligou da padaria. A apresentação dele parece o golpe da semana 2.',faz:'Atenda e confira se é ele, do seu jeito. Ou não atenda.',ex:s=>{s.no.rafa='b'},r:s=>s.no.rafa==='a'?tela('quarto-noite',fundo('quarto-noite',1.2,'70% 80%')+`<div class="l8-no" style="left:70px;top:400px;width:520px"><b>Domingo, semana 5</b>Você está de fone, com o notebook no colo.</div>`+liga(s.r,'19:00','num','Número desconhecido','Rio de Janeiro','no:rafa.b','no:rafa.n')):passo('rafa',s)},
 {id:'vini',nome:'Startup: ligou errado',ve:'Vinícius acha que está falando com a mãe, no domingo antes do demo day. Ela aparece na primeira fila na quinta.',faz:'Avise logo ou deixe ele falar.',ex:s=>{s.no.vini='d'},r:s=>passo('vini',s)},
 {id:'jorge',nome:'Corporativo: do bolso',ve:'Jorge ligou sem querer enquanto dava boa noite ao servidor. A voz vem de longe, e o retrato só aparece se ele falar com você.',faz:'Desligue, chame por ele ou escute mais um pouco. Nenhuma opção é a certa.',ex:s=>{s.no.jorge='b'},r:s=>passo('jorge',s)},
 {id:'sonia',nome:'Saúde: você liga, no viva-voz',ve:'O viva-voz só é usado quando alguém da cena participa. Sônia atende como se ainda estivesse no balcão.',faz:'Ligue ou mande a foto. As duas levam à mesma cena, com a Sônia chegando de crachá.',ex:s=>{s.no.sonia='b'},r:s=>passo('sonia',s)},
 {id:'perdida',nome:'Quando você não atende',ve:'Um caso por rota. Ninguém cobra nem fica chateado, e cada pessoa reage de um jeito.',faz:'Troque a rota para ver cada caso. “Ver Chamadas recentes” abre a lista.',r:s=>{const p=PER[s.r];return tela(p.f,fundo(p.f,1.1,'30% 70%')+troca4(s)+fone4(s.r,p.h,`<div class="l8-bl" style="background:${RT[s.r].papel}"><strong>${p.h}</strong><span>${p.d}</span><div class="l8-av p"><b>${IC.fone}Chamada perdida: ${p.quem}</b>${p.a}</div>${p.m?`<div class="l8-av"><b>${IC.balao}${p.m[0]}</b>${p.m[1]}</div>`:''}</div>`)+`<div class="l8-no" style="left:1310px;top:300px;width:550px"><b>O que muda</b>${p.no}<br>${bt('Ver Chamadas recentes','ir:recentes','pri').replace('data-ir="recentes"','data-a="perd"').replace('class="bt','style="margin-top:20px" class="bt')}</div>`)}},
 {id:'recentes',nome:'Chamadas recentes',ve:'A lista fica dentro de Contatos. No Corporativo o app se chama Ligações. Cada linha diz por escrito se a chamada foi recebida, feita ou perdida.',faz:'Toque numa linha para ler do que se tratava. Em Saúde, na semana 4, a Vó ainda pode ser chamada de volta.',r:s=>{const l=lista(s),d=l[s.i]||l[0];return tela(RT[s.r].bg,'<div class="esc"></div>'+troca4(s)+semana(s)+fone4(s.r,'21:10',`<div class="f4t" style="padding-left:28px"><span><b>${s.r==='corporativo'?'Ligações':'Contatos'}</b></span></div><div class="l8-lv"><span>Pessoas</span><span aria-current="true">Recentes</span></div><div class="l8-li">${l.map((x,i)=>`<button type="button" data-a="li:${i}" aria-pressed="${s.i===i}" aria-label="${x[1]}, ${TX[x[4]].toLowerCase()}, ${x[2]}, ${x[3]}">${foto(x[0],72)}<span class="x">${x[1]}<small class="${x[4]}">${SV(SE[x[4]])}${TX[x[4]]}${x[5]?', '+x[5]:''}</small></span><span class="h">${x[2].replace(', ','<br>')}</span></button>`).join('')}</div>`)
   +`<div class="l8-de"><b class="tt8">${d[1]}</b>${d[2]}, às ${d[3].replace(/^0/,'').replace(':','h').replace('h00','h')}<br>${TX[d[4]]}${d[5]?', '+d[5]:''}<span class="tr8">${d[6]}${d[7]?`<br><br>${d[7]}`:''}</span>${d[8]?`Dá para ligar até o fim desta semana.<br><button type="button" data-a="vo">Ligar de volta</button>`:''}</div>`)}}]});
})();
