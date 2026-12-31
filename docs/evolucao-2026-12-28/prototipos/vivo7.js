/* Rodada 7: telas acesas por cima dos aparelhos que já existem na arte do jogo. A arte não é retocada.
   Uso: <div data-vivo7="saude7"></div> (também startup7, central7 e compasso7). Monta sozinho no load. Só precisa deste arquivo:
   vivo7/<id>.js (arte, máscara e luz) é buscado quando a cena chega perto da tela, ou aproveitado se já estiver na página.
   Caminho de um quadro: arte + luz das telas (mapas L, só para a frente, ou R, como na rodada 6) + conteúdo das telas, só dentro da máscara K. */
(()=>{
const DADOS=window.VIVO7_DADOS=window.VIVO7_DADOS||{},VIVO7=window.VIVO7={};
const PASTA=((document.currentScript||{}).src||'prototipos/vivo7.js').replace(/vivo7\.js.*$/,'vivo7/');

/* ---------- O que cada tela sabe mostrar. g: desenho; W,H: tamanho; m.n: passo; m.a: assunto ---------- */
const UI='"Segoe UI",system-ui,sans-serif',MONO='Consolas,"Cascadia Mono",monospace';
const T=(g,s,x,y,c,f,al)=>{g.fillStyle=c;g.font=f||'600 14px '+UI;g.textAlign=al||'left';g.fillText(s,x,y);g.textAlign='left'};
const B=(g,x,y,w,h,c,r)=>{g.fillStyle=c;if(!r){g.fillRect(x,y,w,h);return}g.beginPath();g.roundRect(x,y,w,h,r);g.fill()};
const fundo=(g,W,H,c)=>B(g,-12,-12,W+24,H+24,c);
const barra=(g,W,h,c)=>B(g,-12,-12,W+24,h+12,c);
const reta=(g,p,c,l)=>{g.strokeStyle=c;g.lineWidth=l;g.lineJoin='round';g.beginPath();p.forEach((q,i)=>i?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.stroke()};
const rnd=n=>{const x=Math.sin(n*91.345+7.1)*47453.5453;return x-Math.floor(x)};

/* Código por assunto. Marca no começo da linha: c comentário, f função, r retorno ou condição, + e - mudança. */
const COD={
 cadastro:['c# gravar só depois de conferir','fdef cadastrar(ficha):','n  faltam = obrigatorios(ficha)','r  if faltam:','r    return aviso(faltam)','r  if ja_existe(ficha):','r    return aviso("duplicada")','n  gravar(ficha)','r  return "ficha gravada"'],
 had:['c# escala HAD','fdef escala_had(respostas):','r  if incompleta(respostas):','r    return "falta resposta"','n  total = sum(respostas)','r  return total','c# salvar no meio da ficha','fdef autosave(ficha):','n  rascunho(ficha)'],
 lista:['c# trava com mais de 1000','fdef listar(pagina):','-  todos = buscar_todos()','-  return todos','+  return buscar(','+      pagina, limite=50)','c# e o cache nunca era limpo','n  cache.clear()'],
 exclusao:['c// decide: exclui ou mantém','ffun tratarExclusao(','n    gasto, confirmou) {','r  if (!confirmou)','r    return lista','n  total -= gasto.centavos','c  // 10000 - 2000 = 8000','r  return lista - gasto','n}'],
 envio:['c// mesmo id, um gasto só','ffun receber(envio) {','r  if (jaTem(envio.id))','r    return manter()','n  gravar(envio)','n}','c// marca de exclusão fica','ffun apagar(id) {','n  marcar(id)','n}'],
 camada:['c// a regra vale no servidor','fvoid resolver(Chamado c) {','r  if (vazia(c.solucao()))','r    throw semDescricao();','n  sgc.resolver(c);','n}','c// rotina das 72 h','fvoid fecharSenha() {','n  c.solucao(PADRAO);','n  c.autor("sistema");','n}']};
const CASOS={
 cadastro:['Ficha completa','Campo obrigatório','Ficha duplicada','Gravação','Sem CPF: pendente','HAD incompleta','Salvar no meio'],
 semana7:['Cadastro','Fagerström 0 a 10','Permissões','Autenticação','Integração','Cópia restaurada','Relatórios'],
 carga1000:['100 pacientes','500 pacientes','900 pacientes','1000 pacientes','1001 pacientes'],carga1000ok:['100 pacientes','500 pacientes','1000 pacientes','1001 pacientes','1500 pacientes'],
 exclusao:['Confirmar: R$ 80','Cancelar: R$ 100'],tunel:['Café uma vez','Sem rede','Sinal voltou','Mesmo id 2 vezes','Total confere'],
 regra72:['Solução vazia','Três espaços','Rotina das 72 h','Autor: sistema','Fuso do Norte','Consulta 48213']};
const F={
 /* editor: árvore de arquivos, linhas que vão entrando, cursor */
 codigo(g,W,H,m){fundo(g,W,H,'#18202c');barra(g,W,20,'#0f151e');['#e4685f','#e8b64c','#63c06a'].forEach((c,i)=>B(g,6+i*11,6,7,7,c,4));B(g,-12,20,74,H,'#131a24');for(let i=0;i<8;i++)B(g,i%3?16:8,32+i*17,26+rnd(i+m.s)*18,4,i===2?'#e7edf5':'#53657a',2);
  const L=COD[m.a]||COD.cadastro,cor={c:'#7f95aa',f:'#7cc7ff',n:'#dfe8f2',r:'#eda3cb','+':'#a8e6b5','-':'#f2a49b'},q=Math.min(L.length,Math.max(2,m.n%(L.length+9))),d=Math.max(0,q-9);
  for(let j=d;j<q;j++){const l=L[j],y=40+(j-d)*18;if(l[0]==='+')B(g,64,y-13,W,18,'#1f4a33');if(l[0]==='-')B(g,64,y-13,W,18,'#52282a');T(g,l.slice(1),70,y,cor[l[0]]||cor.n,'600 14px '+MONO)}
  if(m.n%2&&q===L.length)B(g,72,44+(q-d)*18-14,8,14,'#dfe8f2')},
 /* testes: arg "conjunto" ou "conjunto!k", em que o caso k falha */
 testes(g,W,H,m){const[a,x]=m.a.split('!'),L=CASOS[a],fal=x===undefined?-1:+x,n=Math.min(m.n,L.length);fundo(g,W,H,'#0e1f22');T(g,'> testes',8,20,'#8fb3b0','600 14px '+MONO);const p=Math.min(24,(H-70)/L.length);
  for(let j=0;j<n;j++){const y=44+j*p,f=j===fal;T(g,f?'x':'ok',8,y,f?'#ff8d80':'#6ff0a4','700 15px '+MONO);T(g,L[j],38,y,'#d7ebe6','600 15px '+MONO)}
  if(n<L.length)B(g,38,44+n*p-11,10+14*(m.n%2),12,'#bff5d6');else{const f=fal>=0;B(g,-12,H-38,W+24,60,f?'#c9473d':'#2fae6d');T(g,f?'1 falhou':L.length+' passaram',W/2,H-14,'#fff','700 20px '+UI,'center')}},
 /* quadro de tarefas da equipe; m.a: g GranaGo, s Saúde, c Compasso */
 quadro(g,W,H,m){const k={g:['#efeaff','#5a2fc0','#c9f06a'],s:['#eef4fc','#2563d9','#bcd7ff'],c:['#fbf4ea','#4b2440','#a9d3e0']}[m.a]||['#eef4fc','#2563d9','#bcd7ff'];fundo(g,W,H,k[0]);barra(g,W,24,k[1]);T(g,{g:'GranaGo',s:'ByeByeFumo',c:'Compasso'}[m.a],8,17,'#fff','700 15px '+UI);
  const C=['A fazer','Fazendo','Revisão','Pronto'],w=(W-10)/4,anda=m.n%8,q=[4,2,2,2];C.forEach((c,i)=>{B(g,6+i*w,32,w-6,H-38,'#ffffffcc',4);T(g,c,10+i*w,47,k[1],'700 12px '+UI);let z=q[i];if(i===1&&anda>3)z--;if(i===2&&anda>3)z++;for(let j=0;j<z;j++){const y=54+j*30;if(y>H-32)break;B(g,10+i*w,y,w-14,25,i===3?k[2]:['#fff3c9','#ffdfe3','#dcefff'][(i+j)%3],3);B(g,14+i*w,y+6,w-34,4,'#5b6675',2);B(g,14+i*w,y+14,(w-34)*.6,4,'#9aa5b3',2)}})},
 /* planilha: cronograma, casos ou números, com a célula que anda */
 planilha(g,W,H,m){fundo(g,W,H,'#fbfdfb');barra(g,W,22,'#1f7a4d');T(g,m.a||'Cronograma',8,16,'#fff','700 14px '+UI);const c=5,l=8,w=W/c,h=(H-24)/l,x=m.n%c,y=(m.n*3)%(l-1)+1;for(let j=0;j<l;j++)for(let i=0;i<c;i++){if(!j)B(g,i*w,24,w-1,h-1,'#d9ebe1');else if(i===0)B(g,5,24+j*h+h*.35,w*.72,5,'#51616d',2);else if(m.a==='Cronograma'){if(i>=1+(j>>1)&&i<=2+(j>>1))B(g,i*w+2,24+j*h+3,w-4,h-7,['#7db9e8','#f2b96b','#8fcf9b'][j%3],2)}else B(g,i*w+w*.35,24+j*h+h*.35,w*.45*(.5+rnd(i*9+j)*.5),5,'#7b8894',2)}
  g.strokeStyle='#d3dcd6';g.lineWidth=1;for(let j=1;j<l;j++){g.beginPath();g.moveTo(-12,24+j*h);g.lineTo(W+12,24+j*h);g.stroke()}g.strokeStyle='#1f7a4d';g.lineWidth=2.5;g.strokeRect(x*w+1,24+y*h+1,w-3,h-3)},
 /* SGC de 2008: janela cinza e azul, fila de chamados, campo Solução vazio */
 sgc(g,W,H,m){fundo(g,W,H,'#c9ced6');const t=g.createLinearGradient(0,0,0,24);t.addColorStop(0,'#5b90cf');t.addColorStop(1,'#1f4f92');g.fillStyle=t;g.fillRect(-12,-12,W+24,36);T(g,'SGC',8,17,'#fff','700 15px Tahoma,'+UI);B(g,W-20,5,14,13,'#d2503f',2);
  ['Chamados','Consultar','Relatórios'].forEach((s,i)=>{B(g,6+i*84,28,80,18,i?'#aebccd':'#f3f5f8',2);T(g,s,12+i*84,41,'#22364f','600 12px Tahoma,'+UI)});B(g,6,48,W-12,H-104,'#fff');const S=m.n%6,E=['Resolvido','Em atendimento','Resolvido','Aguardando'];
  for(let j=0;j<6;j++){const y=50+j*17;if(y>H-74)break;const on=j===S,vpn=m.a==='vpn';if(on)B(g,7,y,W-14,16,'#2f66ad');T(g,String(48211+j+(vpn?300:0)),12,y+13,on?'#fff':'#2a3644','600 13px Tahoma,'+UI);if(vpn)T(g,'VPN',62,y+13,on?'#fff':'#a3352c','700 13px Tahoma,'+UI);else B(g,62,y+6,60+rnd(j+3)*50,5,on?'#dbe7f7':'#8693a3',2);const st=m.a==='reaberto'&&j===2?1:j%4;T(g,E[st],W-104,y+13,on?'#fff':st===0?'#2c7a4a':'#8a6212','600 12px Tahoma,'+UI)}
  T(g,'Solução:',8,H-42,'#22364f','700 13px Tahoma,'+UI);B(g,68,H-54,W-76,44,'#e3b93c');B(g,70,H-52,W-80,40,'#fffef4');if(m.a==='vpn'&&m.n%6>2)T(g,'Reiniciado. Conectou.',76,H-34,'#3b3b3b','13px Tahoma,'+UI)},
 /* Compasso, a consulta do chamado: linha do tempo, solução registrada, Reabrir */
 consulta(g,W,H,m){const at=m.a==='reaberto';fundo(g,W,H,'#fbf4ea');barra(g,W,28,'#4b2440');T(g,'Compasso',8,20,'#fff','700 16px '+UI);T(g,'Chamado 48213',10,52,'#3a1c32','700 19px '+UI);const e=at?1:2;reta(g,[[24,74],[W-34,74]],'#c9bfb6',4);reta(g,[[24,74],[24+(W-58)/2*Math.min(e,Math.max(0,m.n)),74]],'#58a0b8',4);
  ['Aberto','Em atendimento','Resolvido'].forEach((s,i)=>{const x=24+(W-58)/2*i,on=i<=e&&m.n>=i;g.fillStyle=on?(i===2?'#4e9b46':'#58a0b8'):'#d8cfc5';g.beginPath();g.arc(x,74,9,0,7);g.fill();T(g,s,Math.max(4,Math.min(x-30,W-72)),98,on?'#3a1c32':'#9c9189','600 12px '+UI)});
  B(g,10,108,W-20,H-150,'#e6f2df',6);T(g,'Solução registrada',18,124,'#38702f','700 13px '+UI);B(g,18,132,W-60,5,'#6f8a68',2);B(g,18,143,W-120,5,'#6f8a68',2);B(g,W/2-72,H-34,144,26,m.n%9===7?'#7c4a6c':'#4b2440',6);T(g,at?'Reaberto':'Reabrir chamado',W/2,H-16,'#fff','700 14px '+UI,'center')},
 /* telefone da central, como o que já está pintado na arte ocupada */
 telefone(g,W,H,m){const lig=m.a==='livre'?0:1;fundo(g,W,H,'#27456f');barra(g,W,24,'#1b3357');T(g,lig?'Em ligação':'Disponível',8,17,'#dfeaf8','700 14px '+UI);const x=W*.33,y=82;g.fillStyle=lig?'#5f8fc9':'#4f9c74';g.beginPath();g.arc(x,y,31+(lig?m.n%2*2:0),0,7);g.fill();g.save();g.translate(x,y);g.rotate(-.7);B(g,-15,-10,30,7,'#fff',3);B(g,-16,-9,9,14,'#fff',3);B(g,7,-9,9,14,'#fff',3);g.restore();
  const s=lig?(m.n+m.s*37)%600:0;T(g,Math.floor(s/60)+':'+String(s%60).padStart(2,'0'),x,136,'#fff','700 20px '+UI,'center');for(let i=0;i<4;i++){g.fillStyle='#86a9d3';g.beginPath();g.arc(26+i*42,H-34,14,0,7);g.fill()}B(g,W*.66,34,W*.31,H-46,'#5f7ca6',5);for(let i=0;i<5;i++){B(g,W*.69,46+i*27,12,12,['#f1c65a','#8fd18a','#f1c65a','#e98a7c','#8fd18a'][(i+(m.n>>4))%5],3);B(g,W*.69+18,49+i*27,W*.15,5,'#e4edf8',2)}},
 /* painel de filas da TV. calma, almoco, turno, vpn */
 filas(g,W,H,m){const v=m.a==='vpn',al=m.a==='almoco',tu=m.a==='turno',o=(i,b,a)=>b+a*Math.sin(m.n*.55+i*1.9)+a*.5*Math.sin(m.n*.21+i);fundo(g,W,H,v?'#3d1116':'#0f1d31');barra(g,W,40,v?'#8d1f22':'#193355');T(g,'Filas agora',16,29,'#fff','700 24px '+UI);T(g,al?'7 de 14 posições':tu?'Troca de turno':v?'VPN em todas':'14 de 14 posições',W-16,29,v?'#ffd3cd':'#bcd3ee','700 22px '+UI,'right');
  const N=v?['VPN','VPN','VPN','VPN']:['Geral','Senha','VPN','E-mail'],C=v?['#ff6a5a','#ff6a5a','#ff6a5a','#ff6a5a']:['#5bb3f2','#f3bd4b','#7ed0a0','#a6a0ee'],sobe=Math.min(1,m.n/22),A=v?[.86,.93,.80,.90]:al?[.30+.52*sobe,.34+.42*sobe,.22,.14]:tu?[.48+.3*sobe,.62+.25*sobe,.36+.2*sobe,.2]:[.34,.26,.18,.12];
  N.forEach((s,i)=>{const y=62+i*(H-66)/4,h=(H-66)/4-14,p=Math.max(.06,Math.min(1,o(i,A[i],v?.05:.035)));T(g,s,16,y+h*.72,'#e9f1fb','700 22px '+UI);B(g,104,y,W-190,h,v?'#5c1c21':'#22395a',5);B(g,104,y,(W-190)*p,h,C[i],5);T(g,String(Math.round(p*(i<2||v?58:40))),W-16,y+h*.76,'#fff','700 26px '+UI,'right')})},
 /* barra que anda. m.a: rótulo; com "!" no fim, para no meio e avisa */
 progresso(g,W,H,m){const para=m.a.endsWith('!'),r=m.a.replace('!',''),v=Math.min(para?63:100,m.n*(para?.7:1.6)),pr=para&&m.n*.7>70;fundo(g,W,H,pr?'#40201a':'#14243f');T(g,r,16,44,'#fff','700 21px '+UI);T(g,pr?'Parada: registro quebrado':v>=100?'Concluída':Math.floor(v)+'%',16,H-54,pr?'#ffc2b3':'#cfe0f7','600 19px '+UI);B(g,16,66,W-32,34,'#0a1526',5);B(g,19,69,(W-38)*v/100,28,pr?'#e8745c':v>=100?'#4ac07c':'#69a9f5',4);
  for(let i=0;i<3;i++)B(g,16,H-36+i*11,(W-60)*(.4+rnd(i+(m.n>>2))*.5),4,'#5c7398',2)},
 /* roteiro com itens que vão sendo marcados. m.a: cab, equipe ou inspecao; número depois de ":" = quantos já vêm prontos; com "!", não avança */
 roteiro(g,W,H,m){const[a,k]=m.a.split(':'),L={cab:['Cópia verificada','Compasso desligado','Camada e regra','Carga do histórico','Testes de fumaça','Ligar o Compasso'],deploy:['Revisão de código','Testes','Documentação','Cópia de segurança','Produção','Como voltar atrás'],inspecao:['Obrigatórios','Duplicidade','Sem CPF: confirmar','HAD incompleta','Salvar no meio']}[a],n=Math.min(L.length,parseInt(k)+(k.endsWith('!')?0:Math.floor(m.n/6)));fundo(g,W,H,'#fffdf6');barra(g,W,26,'#33475c');T(g,{cab:'Janela de mudança',deploy:'Antes de publicar',inspecao:'Conferir a ficha'}[a],10,19,'#fff','700 15px '+UI);const p=(H-34)/L.length;
  L.forEach((s,i)=>{const y=34+i*p,ok=i<n;if(i===n)B(g,-12,y,W+24,p-2,'#ffedbd');B(g,12,y+p/2-9,17,17,ok?'#3a9d63':'#fff',3);g.strokeStyle='#5f6b77';g.lineWidth=1.5;g.strokeRect(12,y+p/2-9,17,17);if(ok)reta(g,[[15,y+p/2],[19,y+p/2+4],[26,y+p/2-5]],'#fff',3);T(g,s,38,y+p/2+5,ok?'#7c868f':'#22303c','600 16px '+UI)})},
 /* documento com título; linhas desenhadas, sem texto inventado */
 texto(g,W,H,m){fundo(g,W,H,'#cfd8e2');barra(g,W,18,'#3a5f97');B(g,W*.12,28,W*.76,H,'#fff');T(g,m.a,W*.18,54,'#1f3a5f','700 17px '+UI);const q=5+m.n%12,x=W*.18;for(let j=0;j<Math.min(q,9);j++)B(g,x,68+j*14,W*.62*(j%4===3?.55:.8+rnd(j+m.s)*.2),5,j%4===0?'#51606f':'#9aa6b3',2);if(q<10&&m.n%2)B(g,x,66+q*14,2,10,'#1f3a5f')},
 /* ByeByeFumo: barra azul, ficha nova. Campos se enchem; faltando, ficam marcados */
 ficha(g,W,H,m){fundo(g,W,H,'#f6f9fd');B(g,-12,-12,66,H+24,'#2563d9');B(g,8,8,28,16,'#fff',4);for(let i=0;i<5;i++)B(g,8,40+i*20,32,6,i===1?'#fff':'#8db1f4',2);T(g,'Novo paciente',66,24,'#1d2d44','700 17px '+UI);const n=m.n%14,R=['Nome','Nascimento','CPF','Contato'];
  R.forEach((s,i)=>{const x=66+(i%2)*124,y=40+(i>>1)*46,ok=n>i*2;T(g,s,x,y+10,'#5a6b80','600 12px '+UI);B(g,x,y+15,114,20,n>9&&i===2?'#f0b429':'#c3d0e0',4);B(g,x+1.5,y+16.5,111,17,'#fff',3);if(ok&&i!==2)B(g,x+7,y+22,40+rnd(i+m.s)*45,6,'#33475c',2)});if(n>9){B(g,66,134,238,20,'#fff1cf',4);T(g,'Falta confirmar o CPF',74,149,'#7a5407','700 13px '+UI)}B(g,66,H-34,110,24,n>9?'#9db7ea':'#2563d9',5);T(g,'Salvar',121,H-17,'#fff','700 14px '+UI,'center')},
 /* ByeByeFumo: painel e pacientes; m.a trava = lista que não volta */
 pacientes(g,W,H,m){const t=m.a==='trava';fundo(g,W,H,'#f6f9fd');B(g,-12,-12,66,H+24,'#2563d9');B(g,8,8,28,16,'#fff',4);for(let i=0;i<5;i++)B(g,8,40+i*20,32,6,i===2?'#fff':'#8db1f4',2);T(g,'Pacientes',66,24,'#1d2d44','700 17px '+UI);T(g,t?String(Math.min(1001,860+m.n*9)):'1500',W-10,24,t&&m.n>15?'#c23b32':'#2563d9','700 17px '+UI,'right');
  if(t&&m.n>15){B(g,66,36,W-76,H-46,'#e9eef5',6);const a=m.n*.7;g.strokeStyle='#2563d9';g.lineWidth=7;g.beginPath();g.arc(66+(W-76)/2,H/2+4,24,a,a+4.4);g.stroke();T(g,'Carregando',66+(W-76)/2,H-24,'#5a6b80','600 15px '+UI,'center')}else for(let j=0;j<6;j++){const y=36+j*26;B(g,66,y,W-76,22,'#fff',4);g.fillStyle='#bcd3f8';g.beginPath();g.arc(78,y+11,7,0,7);g.fill();B(g,92,y+8,60+rnd(j+(t?m.n:m.n>>3))*60,6,'#4d5f75',2);B(g,W-60,y+7,40,8,j%3?'#bfe5cd':'#ffe2a8',4)}},
 /* gráfico. m.a: carga, cadastros, abertura, servidor, retencao */
 grafico(g,W,H,m){const esc=m.a==='servidor'||m.a==='abertura',gg=m.a==='cadastros'||m.a==='retencao'||m.a==='abertura',bg=esc?'#13202e':gg?'#f5f0ff':'#f3f8fd',tx=esc?'#e3eefb':'#2a2f45',cor=gg?(esc?'#b6f24a':'#5a2fc0'):esc?'#5ad0a4':'#2563d9';fundo(g,W,H,bg);T(g,{carga:'Tempo de resposta',cadastros:'Cadastros hoje',abertura:'Abrir a lista (s)',servidor:'Memória do servidor',retencao:'Retenção'}[m.a],10,24,tx,'700 17px '+UI);
  for(let j=0;j<4;j++)B(g,10,48+j*36,W-20,1.5,esc?'#2b3d50':'#d5dcea');const N=26,q=Math.max(3,Math.min(N,m.n+3)),f=i=>{const x=i/(N-1),r=(rnd(i+m.s)-.5)*.07;return m.a==='cadastros'?.10+.05*x+.74*Math.exp(-Math.pow((x-.66)/.13,2))+r:m.a==='abertura'?(x<.34?.22:x<.72?.72:.17)+r*.6:m.a==='retencao'?.80-.62*x+.33*x*x*x+r*.4:m.a==='servidor'?.25+.55*((x*3)%1)+r*.5:.2+.62*Math.pow(x,3)+r};
  const p=[];for(let i=0;i<q;i++)p.push([10+(W-20)*i/(N-1),H-16-(H-66)*Math.max(.02,f(i))]);g.beginPath();g.moveTo(p[0][0],H-16);p.forEach(z=>g.lineTo(z[0],z[1]));g.lineTo(p[q-1][0],H-16);g.fillStyle=cor+'38';g.fill();reta(g,p,cor,4);g.fillStyle='#fff';g.beginPath();g.arc(p[q-1][0],p[q-1][1],5.5,0,7);g.fill();g.fillStyle=cor;g.beginPath();g.arc(p[q-1][0],p[q-1][1],3.6,0,7);g.fill()},
 /* desenho de tela do GranaGo: dois celulares e a pergunta */
 desenho(g,W,H,m){fundo(g,W,H,'#efedf4');barra(g,W,18,'#fff');B(g,-12,18,56,H,'#fff');for(let i=0;i<4;i++)B(g,8,30+i*36,28,24,['#5a2fc0','#b6f24a','#d8d2ec','#2fae9a'][i],4);const cel=(x,p)=>{B(g,x,26,84,H-36,'#241f33',12);B(g,x+4,30,76,H-44,'#fff',9);B(g,x+4,30,76,22,'#5a2fc0',9);B(g,x+10,58,64,20,'#c9f06a',4);T(g,'R$ 100',x+42,73,'#263204','700 13px '+UI,'center');for(let j=0;j<4;j++){B(g,x+10,86+j*18,11,11,'#e7f8c4',3);B(g,x+26,89+j*18,30,5,'#6b6680',2)}if(p){B(g,x+4,30,76,H-44,'#1b153080',9);B(g,x+8,92,68,46,'#fff',6);B(g,x+14,100,48,5,'#3c3553',2);B(g,x+12,116,27,14,'#e3def2',4);B(g,x+44,116,27,14,'#5a2fc0',4)}};
  const s=m.n%6;cel(66,0);cel(172,1);g.strokeStyle='#2e8bff';g.lineWidth=2;const q=[[62,22,92,H-28],[180,88,76,54],[76,54,72,28],[212,112,35,22],[168,22,92,H-28],[180,88,76,54]][s];g.strokeRect(q[0],q[1],q[2],q[3]);[[0,0],[1,0],[0,1],[1,1]].forEach(c=>B(g,q[0]+c[0]*q[2]-3,q[1]+c[1]*q[3]-3,6,6,'#2e8bff'));B(g,W-38,28,30,8,'#d6d1e4',2);B(g,W-38,44,30,8,'#d6d1e4',2);B(g,W-38,60,30,8,'#5a2fc0',2)},
 /* revisão de código: o que saiu, o que entrou e o comentário */
 revisao(g,W,H,m){const c=m.n>5;fundo(g,W,H,'#fbfcfe');barra(g,W,24,'#2b3440');T(g,m.a==='compasso'?'Exibir estado e solução':m.a==='saude'?'Cadastro: ordem da gravação':'Envio repetido',8,17,'#fff','700 14px '+UI);const L=[0,0,-1,-1,1,1,1,0,1,0],r=m.n>>3;for(let j=0;j<(c?5:9);j++){const k=L[(j+r)%10],y=34+j*18;if(k)B(g,-12,y-4,W+24,18,k>0?'#d3f3dc':'#fbdada');T(g,k>0?'+':k<0?'-':' ',8,y+10,k>0?'#23854a':'#b83a33','700 15px '+MONO);B(g,24,y+3,60+rnd(j+r)*150,5,k?'#4f5d6b':'#a5b0bb',2)}
  if(c){B(g,18,128,W-36,H-140,'#fff4cf',7);g.strokeStyle='#dcb64a';g.lineWidth=1.5;g.strokeRect(18,128,W-36,H-140);g.fillStyle='#5bc0eb';g.beginPath();g.arc(36,146,9,0,7);g.fill();for(let j=0;j<Math.min(3,m.n-5);j++)B(g,54,140+j*12,(W-110)*(j===2?.5:.9),5,'#6b5a26',2)}},
 /* conversa da equipe; balões entram, alguém digita */
 conversa(g,W,H,m){fundo(g,W,H,'#eef1f6');B(g,-12,-12,72,H+24,'#3b4460');for(let i=0;i<6;i++)B(g,8,14+i*22,40,6,i===(m.s%3)?'#fff':'#8f99b8',2);const q=m.n%16,n=Math.min(5,2+(q>>1)),d=Math.max(0,n-4),C=['#ff8a5b','#5bc0eb','#9acd32','#e05fd0','#7de2d1'];for(let j=d;j<n;j++){const y=12+(j-d)*42,w=90+rnd(j+m.s)*110;g.fillStyle=C[(j+m.s)%5];g.beginPath();g.arc(78,y+13,10,0,7);g.fill();B(g,94,y,w,32,'#fff',7);B(g,102,y+8,w-26,5,'#5d6779',2);B(g,102,y+19,(w-26)*.6,5,'#98a2b3',2)}B(g,68,H-26,W-78,18,'#fff',6);if(q%4<3)for(let i=0;i<=q%4;i++){g.fillStyle='#7a8599';g.beginPath();g.arc(80+i*9,H-17,3,0,7);g.fill()}},
 /* videochamada: iniciais em vez de rosto; uma câmera desligada; o quadro de quem fala acende */
 video(g,W,H,m){fundo(g,W,H,'#171b25');const P=(m.a||'T,O,D,L').split(','),C=['#a8563a','#5e7d2b','#2f7898','#8f3d86'],f=(m.n>>1)%3;P.slice(0,4).forEach((s,i)=>{const w=(W-18)/2,h=(H-44)/2,x=6+(i%2)*(w+6),y=6+(i>>1)*(h+6),off=i===3;B(g,x,y,w,h,off?'#2a303d':C[i],6);if(i===f&&!off){g.strokeStyle='#8ff0a8';g.lineWidth=3.5;g.strokeRect(x+2,y+2,w-4,h-4)}g.fillStyle=off?'#495163':'#ffffff38';g.beginPath();g.arc(x+w/2,y+h/2,22,0,7);g.fill();T(g,s,x+w/2,y+h/2+8,'#fff','700 22px '+UI,'center');if(off)reta(g,[[x+w-24,y+h-10],[x+w-10,y+h-22]],'#f08a7c',3)});B(g,W/2-46,H-28,92,20,'#2a303d',9);['#5c6780','#5c6780','#d9534a'].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.arc(W/2-26+i*26,H-18,7,0,7);g.fill()})},
 /* desenho da arquitetura, com o pedido andando. s: sincronização do GranaGo; c: SGC e Compasso */
 arquitetura(g,W,H,m){const gr=m.a==='s',N=gr?['Celular','API','Banco']:['SGC','Camada','Compasso'],C=gr?['#5a2fc0','#7db82c','#5a2fc0']:['#3f7fb4','#3f9d78','#4b2440'];fundo(g,W,H,gr?'#f3efff':'#fdf7ee');T(g,gr?'Envio com id único':'Os dois lado a lado',10,26,'#2c2740','700 17px '+UI);const y=H*.47,w=78;reta(g,[[50,y],[W-50,y]],'#8d93a3',3);N.forEach((s,i)=>{const x=10+i*(W-20-w)/2;B(g,x,y-26,w,52,C[i],8);T(g,s,x+w/2,y+6,'#fff','700 15px '+UI,'center')});const p=m.n%12,x=50+(W-100)*(p<6?p:12-p)/6;g.fillStyle='#f2a33a';g.beginPath();g.arc(x,y,7,0,7);g.fill();B(g,W*.36,H-46,W*.28,30,'#dfe5ee',6);B(g,W*.41,H-33,W*.18,5,'#6b7586',2);reta(g,[[W/2,y+26],[W/2,H-46]],'#8d93a3',2.5)},
 /* registro do sistema correndo */
 registro(g,W,H,m){fundo(g,W,H,'#11151b');for(let j=0;j<11;j++){const k=j+m.n,y=16+j*17;B(g,8,y,34,5,'#4e6075',2);B(g,50,y,20,5,k%9===4?'#e8b64c':'#58b98a',2);B(g,78,y,50+rnd(k)*150,5,'#aebccb',2)}},
 /* proteção de tela: linhas lentas */
 protetor(g,W,H,m){fundo(g,W,H,'#0b1730');for(let k=0;k<5;k++){const p=[];for(let x=-12;x<=W+12;x+=12)p.push([x,H/2+Math.sin(x*.018+m.n*.10+k*.55)*46*Math.cos(m.n*.043+k*.3)+k*7-14]);reta(g,p,['#2f6fd0','#3a93d8','#46b3cf','#58c9b1','#7bd89a'][k],2.6)}},
 /* tela bloqueada: hora e cadeado */
 bloqueio(g,W,H,m){const t=g.createLinearGradient(0,0,W,H);t.addColorStop(0,'#1d3f6e');t.addColorStop(1,'#3a2f63');g.fillStyle=t;g.fillRect(-12,-12,W+24,H+24);T(g,m.a||(m.h?'19:40':'15:20'),W/2,H*.48,'#eef4ff','300 '+Math.round(H*.27)+'px '+UI,'center');B(g,W/2-9,H*.67,18,14,'#c9d8f0',3);g.strokeStyle='#c9d8f0';g.lineWidth=3;g.beginPath();g.arc(W/2,H*.67,6,Math.PI,0);g.stroke()},
 /* entrar no sistema, na troca de turno */
 entrada(g,W,H,m){fundo(g,W,H,'#2a5488');B(g,W/2-78,30,156,H-54,'#e9eef5',6);T(g,'SGC',W/2,58,'#1f4f92','700 22px Tahoma,'+UI,'center');[0,1].forEach(i=>{B(g,W/2-60,72+i*32,120,20,'#fff',3);const q=Math.max(0,Math.min(8,m.n-i*7));for(let k=0;k<q;k++){g.fillStyle='#33475c';g.beginPath();g.arc(W/2-50+k*11,82+i*32,3,0,7);g.fill()}});B(g,W/2-60,140,120,22,m.n>15?'#2f9d63':'#1f4f92',4);T(g,'Entrar',W/2,156,'#fff','700 14px Tahoma,'+UI,'center')},
 /* desligada: só aparece onde a arte já trazia a tela pintada acesa */
 escura(g,W,H){fundo(g,W,H,'#15171d');g.globalAlpha=.06;g.fillStyle='#fff';g.beginPath();g.moveTo(W*.55,-12);g.lineTo(W+12,-12);g.lineTo(W+12,H*.7);g.fill();g.globalAlpha=1},
 /* GranaGo no celular de teste. m.a: lista, pergunta, tunel, novo, carga */
 granago(g,W,H,m){const a=m.a,P='#5a2fc0',V='#c9f06a';
  if(a==='carga'){fundo(g,W,H,'#0d0f14');const v=Math.min(100,62+m.n);B(g,W/2-44,H*.36,88,46,'#fff',9);B(g,W/2-40,H*.36+4,80,38,'#0d0f14',6);B(g,W/2-37,H*.36+7,74*v/100,32,'#58c878',4);B(g,W/2+46,H*.36+14,6,18,'#fff',3);T(g,v+'%',W/2,H*.36+84,'#fff','700 30px '+UI,'center');return}
  fundo(g,W,H,'#faf8ff');barra(g,W,64,P);B(g,W/2-34,-12,68,26,'#0b0b10',12);T(g,'GranaGo',W/2,50,'#fff','700 24px '+UI,'center');
  if(a==='novo'){const n=m.n%14;T(g,'Novo gasto',16,100,'#2c2740','700 24px '+UI);['Café','R$ 5'].forEach((s,i)=>{B(g,14,116+i*62,W-28,48,'#ded6f5',9);B(g,17,119+i*62,W-34,42,'#fff',7);if(n>i*4+2)T(g,s,28,148+i*62,'#2c2740','600 24px '+UI)});B(g,14,H-92,W-28,54,n>10?'#7db82c':P,14);T(g,n>10?'Salvo':'Salvar',W/2,H-56,'#fff','700 24px '+UI,'center');return}
  const tu=a==='tunel',k=m.n%18,f=tu?(k<5?0:k<11?1:2):0,tot=tu?'R$ 5':a==='pergunta'&&m.n%14>9?'R$ 80':'R$ 100';B(g,14,76,W-28,62,V,10);T(g,tot,W/2,119,'#263204','700 34px '+UI,'center');const L=tu?[['Café','5']]:[['Almoço','20'],['Almoço','20'],['Livros','40'],['Transporte','20']],tira=a==='pergunta'&&m.n%14>9;
  let y=152;L.forEach((s,i)=>{if(tira&&i===1)return;B(g,14,y,W-28,46,'#fff',9);B(g,22,y+10,26,26,V,7);T(g,s[0],56,y+30,'#2c2740',(s[0].length>8?'600 14px ':'600 19px ')+UI);T(g,s[1],W-20,y+30,'#2c2740','700 18px '+UI,'right');y+=53});
  if(tu){B(g,14,H-84,W-28,48,['#5b6070','#e2a02e','#3a9d63'][f],10);T(g,['Sem rede','Enviando','Uma vez só'][f],W/2,H-52,'#fff','700 21px '+UI,'center')}
  if(a==='pergunta'&&m.n%14>3&&!tira){B(g,-12,-12,W+24,H+24,'#150f2a99');B(g,10,H*.36,W-20,132,'#fff',14);T(g,'Excluir Almoço,',W/2,H*.36+34,'#2c2740','700 20px '+UI,'center');T(g,'R$ 20,00?',W/2,H*.36+60,'#2c2740','700 20px '+UI,'center');B(g,18,H*.36+78,(W-42)/2,40,'#e6e0f5',9);B(g,W/2+3,H*.36+78,(W-42)/2,40,P,9);T(g,'Cancelar',18+(W-42)/4,H*.36+104,P,'700 15px '+UI,'center');T(g,'Excluir',W/2+3+(W-42)/4,H*.36+104,'#fff','700 16px '+UI,'center')}}
};
/* segundos entre um passo e outro. 0 = tela parada */
const PASSO={codigo:.7,testes:.8,quadro:2.6,planilha:1.7,sgc:2.3,consulta:1.3,telefone:1,filas:1.4,progresso:.55,roteiro:1.1,texto:.8,ficha:.9,pacientes:.7,grafico:.75,desenho:2.1,revisao:1.2,conversa:1.6,video:1.5,arquitetura:.5,registro:.4,protetor:.12,bloqueio:0,entrada:.45,escura:0,granago:.9};

/* ---------- O que cada lugar mostra em cada momento ----------
   "tipo:assunto@segundos|tipo:assunto@segundos". "-" = aparelho desligado, sem luz. Sem @, fica a vez toda nessa tela. */
const CENA={
 saude7:{nome:'Escritório da Saúde',hora:1,cam:[768,432,1536],perto:560,
  lugar:{m0:['Emily','requisitos',.8],m1:['César','testes'],m2:['Daiana','qualidade'],m3:['Mateus','segurança'],m4:['Heitor','infraestrutura'],m5:['Joseph','programação'],m6:['Robert','gestão'],m7:['Lucas','IA e dados'],m8:['Você','notebook de quem joga']},
  fala:['Emily','Fechou a ficha sem CPF? A Dra. Nathalia ainda precisa confirmar essa regra.'],ops:['Deixar como pendente.','Perguntar para a doutora agora.'],
  mom:[{n:'Semana 6, dia de código',d:'O cadastro está sendo escrito. Uma tela bloqueada, a de quem saiu para o café.',t:{m0:'texto:UC1 Cadastro@15|conversa@9',m1:'planilha:Casos de teste',m2:'roteiro:inspecao:1@34|texto:Ficha de Fagerström@14',m3:'bloqueio',m4:'registro@13|grafico:servidor@19',m5:'codigo:cadastro',m6:'planilha:Cronograma',m7:'codigo:had@14|testes:cadastro@11',m8:'codigo:cadastro@17|revisao:saude@12'}},
   {n:'Semana 7, dia de teste',d:'Os testes correm em três telas. O caso sem CPF continua pendente.',t:{m0:'ficha:x',m1:'testes:semana7@12|testes:cadastro!4@11',m2:'roteiro:inspecao:0',m3:'testes:semana7!2@13|revisao:saude@10',m4:'progresso:Cópia de segurança@36|registro@9',m5:'codigo:cadastro@12|testes:cadastro@10',m6:'quadro:s',m7:'grafico:carga@17|codigo:had@10',m8:'ficha:x@15|testes:cadastro!4@12'}},
   {n:'Semana 8, o cadastro trava',d:'Mais de 1000 pacientes e a lista não volta. A publicação espera.',t:{m0:'conversa',m1:'testes:carga1000!3@11|pacientes:trava@16',m2:'roteiro:deploy:4!',m3:'registro',m4:'grafico:servidor',m5:'codigo:lista',m6:'conversa@14|planilha:Cronograma@10',m7:'grafico:carga@15|codigo:lista@11',m8:'pacientes:trava@22|testes:carga1000ok@9'}},
   {n:'Depois do expediente',d:'Quase todo mundo já foi. A cópia de segurança e um teste seguem sozinhos.',h:1,t:{m0:'-',m1:'testes:semana7@14|protetor@16',m2:'-',m3:'bloqueio',m4:'progresso:Cópia de segurança',m5:'protetor',m6:'-',m7:'-',m8:'bloqueio'}}]},
 startup7:{nome:'Coworking do GranaGo',hora:1,cam:[768,432,1536],perto:520,
  lugar:{a:['Notebook do fundo da mesa','design'],b:['Notebook da ponta','programação',1.25],c1:['Celular de teste 1','bancada',1],c2:['Celular de teste 2','bancada',1],c3:['Celular de teste 3','bancada',1],h:['Pessoa ao fundo, à esquerda','bancada da janela',.6],w:['Pessoa ao fundo, à direita','bancada da janela',.6]},
  fala:['Lorena','Cortei a rede e lancei um café de R$ 5. Agora olha a lista quando o sinal voltar.'],ops:['Olhar o total.','Repetir com outro celular.'],
  mom:[{n:'Semana 6, código e revisão',d:'O cartão da exclusão: o teste fica vermelho, a função nasce, o teste passa.',t:{a:'desenho',b:'testes:exclusao!0@7|codigo:exclusao@16|testes:exclusao@8',c1:'granago:lista',c2:'granago:pergunta',c3:'granago:novo',h:'revisao:granago',w:'quadro:g'}},
   {n:'Semana 7, dia de teste',d:'O café no túnel, nos três celulares, cada um em um ponto do caminho.',t:{a:'planilha:Casos de teste',b:'testes:tunel@14|codigo:envio@12',c1:'granago:tunel',c2:'granago:tunel',c3:'granago:novo@13|granago:tunel@17',h:'grafico:carga',w:'conversa'}},
   {n:'Semana 8, quarta do lançamento',d:'Depois do meio-dia, no começo do semestre: os cadastros sobem e a lista demora até o limite de conexões entrar.',h:0,t:{a:'grafico:cadastros',b:'grafico:abertura@21|codigo:envio@9',c1:'granago:novo',c2:'granago:pergunta',c3:'granago:lista',h:'registro',w:'conversa@12|quadro:g@12'}},
   {n:'Fim do dia',d:'Celulares na carga, um notebook bloqueado e uma conversa por vídeo com a câmera de alguém desligada.',h:1,t:{a:'bloqueio',b:'escura',c1:'granago:carga',c2:'granago:carga',c3:'escura',h:'codigo:envio',w:'video:T,O,D,L'}}]},
 central7:{nome:'Central de atendimento do Grupo Vértice',hora:1,cam:[836,470,1672],perto:640,
  lugar:{tv:['TV da parede','painel de filas',1],ea:['Posição 1, tela da esquerda','atendimento',.8],eb:['Posição 1, tela da direita','telefone',.8],fa:['Posição 2, tela da esquerda','atendimento',.8],fb:['Posição 2, tela da direita','telefone',.8],ga:['Posição 3, tela da esquerda','atendimento',.8],gb:['Posição 3, tela da direita','telefone',.8],ia:['Posição 4, tela da esquerda','atendimento',.8],ib:['Posição 4, tela da direita','telefone',.8]},
  longe:['ja','jb','ka','kb','la','lb','na','nb'],
  fala:['Rosângela','Hoje são sete atendentes para catorze posições. Repara no painel.'],ops:['Olhar a fila de senha.','Perguntar quem cobre as duas.'],
  mom:[{n:'Semana 2, troca de turno',d:'Um turno sai, o outro entra no SGC, e as barras sobem.',h:1,t:{tv:'filas:turno',ea:'entrada@16|sgc:fila@20',eb:'telefone:livre@14|telefone:sim@24',fa:'sgc:fila',fb:'telefone:sim',ga:'bloqueio:18:00@12|entrada@11|sgc:fila@20',gb:'-',ia:'sgc:fila',ib:'telefone:sim',ja:'entrada@13|sgc:fila@18',jb:'telefone:livre',ka:'-',kb:'-',la:'sgc:fila',lb:'telefone:sim',na:'-',nb:'-'}},
   {n:'Semana 4, hora do almoço',d:'Sete atendentes para catorze posições. No painel, a fila geral e a de senha crescem juntas.',h:0,t:{tv:'filas:almoco',ea:'sgc:fila',eb:'telefone:sim',fa:'bloqueio:12:20',fb:'-',ga:'sgc:fila',gb:'telefone:sim',ia:'bloqueio:12:05',ib:'-',ja:'sgc:fila',jb:'telefone:sim',ka:'-',kb:'-',la:'-',lb:'-',na:'sgc:fila',nb:'telefone:livre'}},
   {n:'Semana 6, sexta da VPN',d:'O painel fica vermelho: todas as barras com o mesmo assunto.',h:0,t:{tv:'filas:vpn',ea:'sgc:vpn',eb:'telefone:sim',fa:'sgc:vpn',fb:'telefone:sim',ga:'sgc:vpn',gb:'telefone:sim',ia:'sgc:vpn',ib:'telefone:sim',ja:'sgc:vpn',jb:'telefone:sim',ka:'sgc:vpn',kb:'telefone:sim',la:'sgc:vpn',lb:'telefone:sim',na:'sgc:vpn',nb:'telefone:sim'}},
   {n:'Semana 8, segunda depois da janela',d:'Filas mais calmas. O Compasso aparece ao lado do SGC, que continua no ar.',h:0,t:{tv:'filas:calma',ea:'consulta:resolvido@15|sgc:fila@14',eb:'telefone:livre',fa:'sgc:fila',fb:'consulta:reaberto',ga:'consulta:resolvido',gb:'telefone:sim',ia:'sgc:fila@16|consulta:resolvido@13',ib:'telefone:livre',ja:'consulta:resolvido',jb:'telefone:sim',ka:'sgc:fila',kb:'telefone:livre',la:'sgc:fila',lb:'telefone:sim',na:'consulta:resolvido',nb:'-'}}]},
 compasso7:{nome:'Andar do Compasso',hora:1,cam:[768,432,1536],perto:560,
  lugar:{g:['Kauã','monitor da frente',1.4],a:['Ingrid','monitor da esquerda',1],b:['Jorge','monitor da direita',1]},
  fala:['Ingrid','Critério de parada: zero registro corrompido. Não deu zero.'],ops:['Reverter só a carga do histórico.','Rever o roteiro da janela.'],
  mom:[{n:'Semana 6, código e teste',d:'A regra da descrição e a rotina das 72 horas, com teste antes. O caso do fuso do Norte falha.',t:{g:'codigo:camada@15|testes:regra72!4@11',a:'consulta:resolvido',b:'sgc:fila'}},
   {n:'Semana 4, os dois lado a lado',d:'A equipe desenha o Compasso junto do SGC, sem parar a central.',t:{g:'arquitetura:c',a:'texto:Camada de tradução',b:'sgc:fila@16|conversa@11'}},
   {n:'Semana 8, janela da madrugada',d:'A carga do histórico anda devagar e para num registro quebrado. O roteiro fica à esquerda, no passo quatro, e o SGC segue no ar.',h:1,t:{g:'progresso:Carga do histórico!',a:'roteiro:cab:3!',b:'registro@17|sgc:fila@14'}},
   {n:'Fim do expediente',d:'Um monitor bloqueado, um com proteção de tela e um já desligado.',h:1,t:{g:'protetor',a:'bloqueio',b:'-'}}]}
};

/* ---------- Desenho na placa de vídeo ---------- */
const VS='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
const FS=(N,L)=>`precision highp float;varying vec2 v;uniform vec3 cam;uniform vec2 art,atl;uniform float no,esc,forca,velha,raiz6,puro;
 uniform sampler2D A,C,K,T,L1,L2,L3;uniform vec3 cor[${L}];uniform mat3 H[${N}];uniform vec4 cel[${N}];uniform float lig[${N}];
 void main(){vec2 p=cam.xy+(v-.5)*vec2(cam.z,cam.z*art.y/art.x),q=p/art;
  vec3 c=no<=0.?texture2D(A,q).rgb:no>=1.?texture2D(C,q).rgb:mix(texture2D(A,q).rgb,texture2D(C,q).rgb,no);
  if(puro<.5){
   vec3 b=c,a1=texture2D(L1,q).rgb,a2=texture2D(L2,q).rgb,a3=texture2D(L3,q).rgb;
   /* os mapas novos guardam a raiz da luz, para caber o fim da queda em 8 bits; o -.04 zera o ruído da compressão onde não há luz */
   if(velha<.5){a1=pow(max(a1-.04,0.)/.96,vec3(1.6));a2=pow(max(a2-.04,0.)/.96,vec3(1.6));a3=pow(max(a3-.04,0.)/.96,vec3(1.6));}else if(raiz6>.5){a1*=a1;a2*=a2;a3*=a3;}
   vec3 l=vec3(0.);${[...Array(L)].map((_,i)=>`l+=cor[${i}]*a${(i/3|0)+1}.${'rgb'[i%3]};`).join('')}
   if(esc>0.)b=mix(c,min(c,vec3(.62))*vec3(.085,.105,.155),esc);
   if(velha>.5){l*=1.6*forca;b=b*(1.+l*mix(mix(.16,1.1,no),0.,esc))+c*l*esc*.9+l*mix(.01,.055,no);b=mix(b,1.-exp(-b*1.35),smoothstep(.5,1.1,max(b.r,max(b.g,b.b)))*clamp(dot(l,vec3(1.5)),0.,1.)*no);}
   else{vec3 s=(c*mix(mix(.26,1.05,no),1.5,esc)+mix(mix(.004,.055,no),.035,esc))*l*forca;b+=s*(1.-.75*b);}
   c=b;
   vec4 k=texture2D(K,q);float co=no<.5?k.r:k.g;
   if(co>.003){float id=floor((k.b*255.)/12.);
    for(int i=0;i<${N};i++)if(abs(float(i)-id)<.5){vec3 h=H[i]*vec3(p,1.);vec2 s=clamp(h.xy/h.z,-.01,1.01);
     vec3 t=texture2D(T,(cel[i].xy+s*cel[i].zw)/atl,-.6).rgb;t*=1.-.22*dot(s-.5,s-.5);t=mix(t*.90+.035,t*mix(1.,.94,esc),no);c=mix(c,t,co*lig[i]);}}
  }
  gl_FragColor=vec4(c,1.);}`;
/* quatro cantos da tela na arte -> ponto dentro da tela (0 a 1) */
function homo(q){const[[a,b],[c,d],[e,f],[g,h]]=q,sx=a-c+e-g,sy=b-d+f-h,x1=c-e,x2=g-e,y1=d-f,y2=h-f,D=x1*y2-x2*y1,G=(sx*y2-x2*sy)/D,I=(x1*sy-sx*y1)/D,[A,B2,C,E,F2,J,K,L,M]=[c-a+G*c,g-a+I*g,a,d-b+G*d,h-b+I*h,b,G,I,1],r=[F2*M-J*L,J*K-E*M,E*L-F2*K,C*L-B2*M,A*M-C*K,B2*K-A*L,B2*J-C*F2,C*E-A*J,A*F2-B2*E],z=Math.abs(r[8])||1;return r.map(x=>x/z)}

const css=document.createElement('style');css.textContent=`
.v7{--v7:#0c5a49;font-size:1rem}.v7 .v7p{position:relative;width:100%;aspect-ratio:16/9;overflow:hidden;background:#05080b}
.v7p canvas,.v7p img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;max-width:none}.v7p:fullscreen{width:100vw;height:100vh;aspect-ratio:auto}
.v7av{position:absolute;left:12px;top:12px;color:#fff;background:#05080bd9;padding:4px 12px;font-size:.9rem}
.v7ct{display:flex;flex-wrap:wrap;gap:10px 12px;align-items:center;margin:12px 0 0}.v7g{display:flex;flex-wrap:wrap;gap:6px;align-items:center;border:0;margin:0;padding:0;min-width:0}
.v7g>.v7r{font-weight:600;font-size:.95rem;margin-right:4px}.v7ct button,.v7ct select{font:inherit;font-size:.95rem;background:#fff;color:#12302b;border:2px solid var(--v7);padding:6px 14px;min-height:40px;border-radius:0}.v7ct button[aria-pressed=true]{background:var(--v7);color:#fff}
.v7ct label{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:center;font-size:.95rem}.v7ct input[type=range]{accent-color:var(--v7);width:170px;margin:0}.v7ct output{min-width:3.4em;font-variant-numeric:tabular-nums}
.v7d{margin:12px 0 0;max-width:80ch;font-size:1rem}.v7l{margin:8px 0 0}.v7l summary{cursor:pointer;font-weight:600;padding:6px 0}.v7l ul{margin:4px 0 0;padding-left:1.1em;columns:2 340px;column-gap:40px}.v7l li{break-inside:avoid;margin:0 0 5px}
.v7f{position:absolute;left:6%;right:6%;bottom:5%;background:#101b23eb;color:#fff;border:1px solid #c39a38;padding:1.6% 2.2%;font-size:clamp(12px,1.55vw,22px);line-height:1.35}.v7f b{display:block}.v7m{position:absolute;left:24%;right:24%;bottom:30%;display:grid;gap:8px}.v7m span{background:#fbfdfcf2;color:#12302b;border:2px solid #c39a38;padding:1.5% 3%;text-align:center;font-size:clamp(12px,1.5vw,21px)}
@media(max-width:620px){.v7g{width:100%}.v7ct .v7mo button{flex:1 1 100%;text-align:left}.v7m{left:8%;right:8%;bottom:36%;gap:4px}.v7ct select{max-width:100%}.v7ct input[type=range]{width:min(100%,220px)}}`;
document.head.append(css);

const SEM={doc:0},NOME={codigo:'editor de código',testes:'terminal de testes',quadro:'quadro de tarefas',planilha:'planilha',sgc:'fila de chamados do SGC, de 2008',consulta:'consulta de chamado no Compasso',telefone:'telefone da central',filas:'painel de filas',progresso:'barra de andamento',roteiro:'lista do que falta conferir',texto:'documento',ficha:'ficha nova do ByeByeFumo',pacientes:'lista de pacientes do ByeByeFumo',grafico:'gráfico',desenho:'desenho das telas do GranaGo',revisao:'revisão de código',conversa:'conversa da equipe',video:'chamada de vídeo, uma câmera desligada',arquitetura:'desenho da arquitetura',registro:'registro do sistema',protetor:'proteção de tela',bloqueio:'tela bloqueada',entrada:'entrada no SGC',escura:'desligada',granago:'GranaGo'};
const DET={'granago:carga':'celular carregando','granago:pergunta':'GranaGo perguntando se exclui o almoço','granago:tunel':'GranaGo com o café lançado sem rede','granago:novo':'GranaGo com um gasto novo','granago:lista':'GranaGo com a lista do mês','pacientes:trava':'lista de pacientes que trava em 1000','filas:vpn':'painel de filas vermelho, tudo VPN','sgc:vpn':'fila de chamados do SGC, vários de VPN','telefone:livre':'telefone da central, disponível','progresso:Cópia de segurança':'cópia de segurança','progresso:Carga do histórico!':'carga do histórico, que para no meio','grafico:cadastros':'gráfico de cadastros','grafico:abertura':'gráfico do tempo de abrir a lista','grafico:servidor':'gráfico da memória do servidor','grafico:carga':'gráfico do teste de carga'};
const le=s=>s==='-'?[]:s.split('|').map(x=>{const[r,d]=x.split('@'),i=r.indexOf(':');return{k:i<0?r:r.slice(0,i),a:i<0?'':r.slice(i+1),d:d?+d:Infinity}});
const diz=s=>s==='-'?'desligada':le(s).map(e=>DET[e.k+':'+e.a]||(NOME[e.k]+(e.a.includes('!')&&e.k==='testes'?' com uma falha':''))).filter((x,i,l)=>l.indexOf(x)===i).join(', depois ');
const liso=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
const imagem=s=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=s});

function montaVivo7(el){const id=el.dataset.vivo7,cf=CENA[id];if(!cf||el.dataset.pronto)return;el.dataset.pronto=1;el.classList.add('v7');
 const quieto=matchMedia('(prefers-reduced-motion:reduce)'),lugares=Object.keys(cf.lugar);
 el.innerHTML=`<div class="v7p" role="img" aria-label="${cf.nome}"><img src="${PASTA}${id}.webp" alt=""><canvas aria-hidden="true" style="visibility:hidden"></canvas><div class="v7e"></div><span class="v7av">Carregando a cena</span></div>
 <p class="v7d" aria-live="polite"></p>
 <div class="v7ct"><div class="v7g v7mo" role="group" aria-label="Momento da história"><span class="v7r">Momento</span>${cf.mom.map((m,i)=>`<button type="button" data-k="mom" data-i="${i}">${m.n}</button>`).join('')}</div></div>
 <div class="v7ct"><div class="v7g" role="group" aria-label="Hora do dia"><span class="v7r">Hora</span><button type="button" data-k="hora" data-i="0">De tarde</button><button type="button" data-k="hora" data-i="1">De noite</button></div>
  <div class="v7g" role="group" aria-label="Direção da luz"><span class="v7r">Luz</span><button type="button" data-k="luz" data-i="1">Como na rodada 6</button><button type="button" data-k="luz" data-i="0">Para a frente</button></div>
  <label>Força da luz <input type="range" min="0" max="200" step="5" value="${100*(window.FORCA_LUZ||1)}" data-k="forca"><output>${100*(window.FORCA_LUZ||1)}%</output></label></div>
 <div class="v7ct"><button type="button" data-k="mov"></button><button type="button" data-k="esc">Mostrar uma escolha</button><label>Chegar perto de <select data-k="perto"><option value="">a sala inteira</option>${lugares.map(k=>`<option value="${k}">${cf.lugar[k][0]}</option>`).join('')}</select></label>
  <button type="button" data-k="puro" aria-pressed="false">Ver a arte do jogo, sem nada por cima</button><button type="button" data-k="apaga" aria-pressed="false">Só as telas acesas (a arte escurecida)</button><button type="button" data-k="cheia">Tela cheia</button></div>
 <details class="v7l"><summary>O que cada tela mostra neste momento</summary><ul></ul></details>`;
 const palco=el.querySelector('.v7p'),cv=el.querySelector('canvas'),b=k=>el.querySelectorAll(`[data-k="${k}"]`);
 const S={id,mom:0,hora:cf.hora,no:cf.hora,velha:0,forca:window.FORCA_LUZ||1,mov:!quieto.matches,vel:quieto.matches?0:1,esc:0,puro:0,apaga:0,ap:0,alvo:cf.cam.slice(),cam:cf.cam.slice(),vis:false,ok:false,suja:1,nq:0,t:[]};VIVO7[id]=S;let gl,u,D,at,cg,mini,mg,atW,atH;
 /* tempo de cada tela: começa em ponto diferente e anda em passo diferente, para nunca trocarem juntas */
 function troca(prim){const M=cf.mom[S.mom].t;D.ids.forEach((k,i)=>{const L=le(M[k]||'-'),j=.5+rnd(i*3+1)*1.1,s={L,i:0,n:0,x:0,f:0,s:i*5+S.mom*3,ri:.86+rnd(i+20)*.34,espera:prim||!S.mov||S.esc?0:.15+rnd(i*7+S.mom)*1.5,k,novo:1};
   if(L.length)inicia(s,0,Math.floor(rnd(i*11+S.mom)*7)+2);const v=S.t[i];if(v&&s.espera){v.vem=s}else{S.t[i]=s;s.lig=v?v.lig:0;s.cor=v?v.cor:[0,0,0]}if(!S.t[i].cor){S.t[i].cor=[0,0,0]}});S.suja=1}
 function inicia(s,i,n){s.i=i;const e=s.L[i];s.e=e;s.n=n||0;s.f=0;s.x=0;s.novo=1;if(e.k==='progresso'&&n)s.n=e.a.endsWith('!')?14+n*3:n*6;if(e.k==='granago'&&e.a==='tunel')s.n=(n+s.s*3)%18}
 function pinta(s,i){const c=D.cel[i],g=cg;s.novo=0;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,c.pw,c.ph);g.save();g.beginPath();g.rect(0,0,c.pw,c.ph);g.clip();g.translate(c.mg,c.mg);g.scale(c.e,c.e);F[s.e.k](g,c.W,c.H,{n:s.n,a:s.e.a,s:s.s,h:S.hora});g.restore();
  gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,at);gl.texSubImage2D(gl.TEXTURE_2D,0,c.x-c.mg,c.y-c.mg,gl.RGBA,gl.UNSIGNED_BYTE,g.getImageData(0,0,c.pw,c.ph));
  /* a cor da luz é a cor média do que está na tela: editor escuro ilumina pouco, planilha branca ilumina muito */
  mg.drawImage(g.canvas,c.mg,c.mg,c.W*c.e,c.H*c.e,0,0,8,5);const q=mg.getImageData(0,0,8,5).data,m=[0,0,0];for(let k=0;k<160;k+=4)for(let j=0;j<3;j++)m[j]+=q[k+j]/255/40;const y=(m[0]+m[1]+m[2])/3;s.media=m.map(x=>Math.max(0,y+(x-y)*1.5)*1.12);return 1}
 async function abre(){if(S.abrindo)return;S.abrindo=1;
  if(!DADOS[id])await new Promise((ok,no)=>{const s=document.createElement('script');s.src=PASTA+id+'.js';s.onload=ok;s.onerror=no;document.head.append(s)});
  D=DADOS[id];cv.width=D.w;cv.height=D.h;gl=cv.getContext('webgl',{alpha:false,antialias:false,preserveDrawingBuffer:true});if(!gl)throw Error('sem webgl');const N=D.n,NL=Math.max(...D.lz)+1;S.D=D;
  const sh=(k,s)=>{const x=gl.createShader(k);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(id+': '+gl.getShaderInfoLog(x));return x},pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS(N,NL)));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);const ch={};u=n=>n in ch?ch[n]:ch[n]=gl.getUniformLocation(pr,n);
  /* espaço de cada tela no quadro geral, proporcional ao tamanho dela na sala */
  let x=0,y=0,h=0;atW=1024;D.cel=D.ids.map((k,i)=>{const W=k==='tv'?560:k[0]==='c'&&id==='startup7'?170:k==='g'?400:320,r=k==='tv'?.47:k[0]==='c'&&id==='startup7'?2.2:k==='g'?.567:id==='central7'?.66:.62,e=(cf.lugar[k]||[0,0,.5])[2]||1,c={W,H:Math.round(W*r),e,mg:10};c.pw=Math.ceil(W*e)+20;c.ph=Math.ceil(c.H*e)+20;if(x+c.pw>atW){x=0;y+=h;h=0}c.x=x+10;c.y=y+10;x+=c.pw;h=Math.max(h,c.ph);return c});atH=y+h<=512?512:y+h<=1024?1024:2048;
  const cc=document.createElement('canvas');cc.width=Math.max(...D.cel.map(c=>c.pw));cc.height=Math.max(...D.cel.map(c=>c.ph));cg=cc.getContext('2d',{willReadFrequently:true});mini=document.createElement('canvas');mini.width=8;mini.height=5;mg=mini.getContext('2d',{willReadFrequently:true});
  gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false);
  const tex=(im,un)=>{const t=gl.createTexture();gl.activeTexture(gl.TEXTURE0+un);gl.bindTexture(gl.TEXTURE_2D,t);im?gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,im):gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,1,1,0,gl.RGB,gl.UNSIGNED_BYTE,new Uint8Array(3));[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]].forEach(z=>gl.texParameteri(gl.TEXTURE_2D,...z));return t};
  const nm=['A','C','K','L1','L2','L3','R1','R2','R3'],im=await Promise.all(nm.map(n=>D.t[n]?imagem(D.t[n]):null));gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);tex(im[0],0);tex(im[1],1);tex(im[2],2);S.LT=[[0,1,2].map(i=>tex(im[3+i],4+i)),[0,1,2].map(i=>tex(im[6+i],4+i))];D.t=null;
  at=gl.createTexture();gl.activeTexture(gl.TEXTURE3);gl.bindTexture(gl.TEXTURE_2D,at);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,atW,atH,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  ['A','C','K','T','L1','L2','L3'].forEach((n,i)=>gl.uniform1i(u(n),i));gl.uniform2f(u('art'),D.w,D.h);gl.uniform2f(u('atl'),atW,atH);gl.uniform1f(u('raiz6'),D.raiz6);gl.uniform4fv(u('cel[0]'),D.cel.flatMap(c=>[c.x,c.y,c.W*c.e,c.H*c.e]));
  D.Hs=[D.dia,D.noite].map(L=>new Float32Array(L.flatMap(homo)));S.NL=NL;S.luz=new Float32Array(NL*3);S.ls=new Float32Array(N);troca(1);S.ok=true;quadro(0);cv.style.visibility='';const c=el.querySelector('.v7av');if(c)c.remove();roda()}
 const perto=(a,z,k,e)=>Math.abs(z-a)<(e||.004)?z:a+(z-a)*k;
 function quadro(dt){const anda=S.mov&&!S.esc;S.vel=S.mov?perto(S.vel,anda?1:0,Math.min(1,dt*(anda?3:9))):0;const da=dt*S.vel;let pintou=0;
  /* no máximo uma tela redesenhada por quadro, menos na abertura e na troca de momento */
  const jog=!S.nq||dt===0;S.t.forEach((s,i)=>{if(s.vem){s.vem.espera-=dt;if(s.vem.espera<=0||!anda){const z=s.vem;z.lig=s.lig;z.cor=s.cor;S.t[i]=s=z}}
   if(s.L.length){s.x+=da;s.f+=da;const p=PASSO[s.e.k]*s.ri;if(s.f>s.e.d&&!s.vem){inicia(s,(s.i+1)%s.L.length)}else if(p&&s.x>=p){s.x=Math.min(s.x-p,p);s.n++;s.novo=1}
    if(s.novo&&(!pintou||jog||s.media===undefined))pintou=pinta(s,i)}
   const on=s.L.length?1:0,k=S.mov&&dt?Math.min(1,dt*9):1;s.lig=perto(s.lig||0,on,k);S.ls[i]=s.lig;const z=on&&s.media&&s.e.k!=='escura'?s.media:[0,0,0];for(let j=0;j<3;j++)s.cor[j]=perto(s.cor[j],z[j],k)});
  if(pintou){gl.activeTexture(gl.TEXTURE3);gl.generateMipmap(gl.TEXTURE_2D)}
  S.luz.fill(0);const q=new Array(S.NL).fill(0);D.lz.forEach(g=>q[g]++);S.t.forEach((s,i)=>{for(let j=0;j<3;j++)S.luz[D.lz[i]*3+j]+=s.cor[j]/q[D.lz[i]]});
  const v=S.mov?1:0;S.no=v?perto(S.no,S.hora,Math.min(1,dt*6)):S.hora;S.ap=v?perto(S.ap,S.apaga,Math.min(1,dt*6)):S.apaga;for(let j=0;j<3;j++)S.cam[j]=v?perto(S.cam[j],S.alvo[j],Math.min(1,dt*5),.2):S.alvo[j];
  S.LT[S.velha].forEach((t,i)=>{gl.activeTexture(gl.TEXTURE4+i);gl.bindTexture(gl.TEXTURE_2D,t)});
  gl.uniformMatrix3fv(u('H[0]'),false,D.Hs[S.no<.5?0:1]);gl.uniform3fv(u('cor[0]'),S.luz);gl.uniform1fv(u('lig[0]'),S.ls);gl.uniform3f(u('cam'),...S.cam);gl.uniform1f(u('no'),S.no);gl.uniform1f(u('esc'),S.ap);gl.uniform1f(u('forca'),S.forca);gl.uniform1f(u('velha'),S.velha);gl.uniform1f(u('puro'),S.puro);gl.drawArrays(gl.TRIANGLES,0,3);S.nq++}
 const parado=()=>!S.suja&&(!S.mov||S.esc)&&S.vel===0&&S.no===S.hora&&S.ap===S.apaga&&S.cam.every((x,j)=>x===S.alvo[j])&&!S.t.some(s=>s.vem||(s.novo&&s.L.length)||s.lig!==(s.L.length?1:0));
 let ult=0;function roda(){if(S.roda||!S.ok)return;S.roda=1;ult=performance.now();const f=n=>{if(!S.vis||S.fixo||document.hidden||parado()){S.roda=0;return}const dt=Math.min(.05,Math.max(.001,(n-ult)/1000));ult=n;S.suja=0;quadro(dt);requestAnimationFrame(f)};requestAnimationFrame(f)}
 S.passo=dt=>S.ok&&quadro(dt);S.pega=()=>{const p=new Uint8Array(D.w*D.h*4);gl.readPixels(0,0,D.w,D.h,gl.RGBA,gl.UNSIGNED_BYTE,p);return p};
 function marca(){const ap=(k,v)=>b(k).forEach(x=>x.setAttribute('aria-pressed',x.dataset.i===undefined?!!v:+x.dataset.i===v));ap('mom',S.mom);ap('hora',S.hora);ap('luz',S.velha);ap('mov',S.mov);ap('esc',S.esc);ap('puro',S.puro);ap('apaga',S.apaga);
  b('mov')[0].textContent=S.mov?'Com movimento':'Sem movimento';b('esc')[0].textContent=S.esc?'Tirar a escolha':'Mostrar uma escolha';const M=cf.mom[S.mom];el.querySelector('.v7d').textContent=M.d;
  el.querySelector('.v7l ul').innerHTML=lugares.map(k=>`<li><b>${cf.lugar[k][0]}</b> (${cf.lugar[k][1]}): ${diz(M.t[k]||'-')}.</li>`).join('')+(cf.longe?`<li><b>Posições do fundo</b>: ${cf.longe.filter(k=>(M.t[k]||'-')!=='-').length} de ${cf.longe.length} telas acesas.</li>`:'');
  el.querySelector('.v7e').innerHTML=S.esc?`<div class="v7m">${cf.ops.map(o=>`<span>${o}</span>`).join('')}</div><div class="v7f"><b>${cf.fala[0]}</b>${cf.fala[1]}</div>`:'';S.suja=1;roda()}
 cv.addEventListener('webglcontextlost',()=>{S.ok=false;cv.style.visibility='hidden'});
 el.addEventListener('click',e=>{const x=e.target.closest('button[data-k]');if(!x)return;const k=x.dataset.k,i=+x.dataset.i;
  if(k==='mom'){S.mom=i;if(cf.mom[i].h!==undefined)S.hora=cf.mom[i].h;if(S.ok)troca()}else if(k==='hora'){S.hora=i;S.t.forEach(s=>{if(s.e&&s.e.k==='bloqueio')s.novo=1})}else if(k==='luz')S.velha=i;else if(k==='mov')S.mov=!S.mov;else if(k==='esc')S.esc=S.esc?0:1;else if(k==='puro')S.puro=S.puro?0:1;else if(k==='apaga')S.apaga=S.apaga?0:1;else if(k==='cheia'){palco.requestFullscreen&&palco.requestFullscreen();return}marca()});
 el.addEventListener('input',e=>{const k=e.target.dataset.k;if(k==='forca'){S.forca=e.target.value/100;el.querySelector('output').textContent=e.target.value+'%';S.suja=1;roda()}
  else if(k==='perto'&&D){const i=D.ids.indexOf(e.target.value);if(i<0)S.alvo=cf.cam.slice();else{const q=D[S.hora?'noite':'dia'][i],w=cf.perto,h=w*D.h/D.w,x=(q[0][0]+q[2][0])/2,y=(q[0][1]+q[2][1])/2+h*.10;S.alvo=[Math.max(w/2,Math.min(D.w-w/2,x)),Math.max(h/2,Math.min(D.h-h/2,y)),w]}S.suja=1;roda()}});
 quieto.addEventListener('change',()=>{S.mov=!quieto.matches;marca()});document.addEventListener('visibilitychange',()=>{if(!document.hidden)roda()});
 new IntersectionObserver(e=>{S.vis=e[e.length-1].isIntersecting;if(S.vis){S.ok?roda():abre().catch(x=>{console.warn(x);const c=el.querySelector('.v7av');if(c)c.textContent='A prévia animada não abriu. Esta é a imagem parada.'})}},{rootMargin:'120px'}).observe(palco);
 marca()}
window.montaVivo7=montaVivo7;const todas=()=>document.querySelectorAll('[data-vivo7]').forEach(montaVivo7);document.readyState==='complete'?todas():addEventListener('load',todas);
})();
