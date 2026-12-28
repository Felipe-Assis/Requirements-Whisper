/* No balcão da clínica. A pessoa preenche a ficha com os papéis do paciente. */
(()=>{
const DADOS=[['nome','Nome','Ivo'],['nasc','Data de nascimento','12/08/1951'],['mae','Nome da mãe','Dalva']];
const CAMPOS=[['nome','Nome'],['cpf','CPF (obrigatório)'],['nasc','Data de nascimento'],['mae','Nome da mãe']];
const cheia={nome:'Ivo',nasc:'12/08/1951',mae:'Dalva'};
const NOTA={papel:['Seu Ivo, sem CPF.<br>Ver depois!','O papel no monitor','O nome do Seu Ivo foi para um papel no monitor.'],falso:['Seu Ivo: CPF 000...<br>Trocar depois!','O CPF inventado','O Seu Ivo ficou na ficha com um CPF inventado.'],volta:['Seu Ivo volta<br>na segunda?','Mandar o Seu Ivo embora','O Seu Ivo voltou para casa sem ser atendido.']};
const fila=n=>`<div class="hud" style="left:110px;width:250px;gap:12px"><b style="font-size:40px">${n}</b><span class="dica">pessoas na fila</span></div>`;
const ficha=(s,o={})=>`<div class="app bbf" style="position:absolute;left:760px;top:${o.top||112}px;width:760px;box-shadow:0 20px 60px #0009"><div class="mc"><span><b>ByeByeFumo</b>Cadastro de paciente</span></div><div style="padding:18px 28px;display:grid;gap:10px">${CAMPOS.map(([k,r])=>`<button type="button" ${o.quieta?'':`data-a="campo:${k}"`} style="display:grid;grid-template-columns:280px 1fr;align-items:center;font-size:24px"><span>${r}</span><span style="background:#fff;border:3px solid ${s.erro&&k==='cpf'?'#a3283f':s.on===k?'#2563eb':'#a9b7ca'};padding:9px 14px;min-height:50px;${s.on===k?'outline:4px solid #bcd0ff':''}">${s.d[k]||'<span style="color:#6b7a90">'+(s.on===k&&!o.quieta?'toque num papel':'vazio')+'</span>'}</span></button>`).join('')}<div class="lin"><span class="mal" style="font-size:22px" role="status">${s.erro||''}</span>${o.quieta?'':`<button type="button" class="bx fim" style="background:#2563eb!important;color:#fff!important;padding:12px 26px!important" data-a="salvar">Salvar ficha</button>`}</div></div></div>`;
const papeis=s=>`<div class="papel" style="position:absolute;left:90px;top:130px;width:560px"><b>Cartão do posto</b><span class="m" style="display:block;font-size:21px;margin-bottom:10px">O Seu Ivo pôs no balcão</span>${DADOS.map(([k,r,v])=>`<button type="button" data-a="papel:${k}" style="display:block;width:100%;padding:10px 12px;border-bottom:2px dashed #c9bf9d;${s.d[k]?'color:#7b7664':''}">${r}: <b style="font-size:26px">${v}</b>${s.d[k]?' ✓':''}</button>`).join('')}<div style="padding:12px;color:#8a3040">CPF: não trouxe</div></div>`;
const c=(s,h,o={})=>cena('recepcao',{hora:o.h||'16:05',en:7,p:o.p},fila(o.f||3)+h);
proto('balcao',{leva:['jeito','onde'],
 estado:()=>({d:{},on:'nome',erro:'',jeito:'',onde:''}),
 telas:[
 {id:'senta',nome:'A Sônia te chama',
  ve:'Sexta-feira da semana 2, no tempo livre que começa às 16h. A visita já existe e é opcional; o Seu Ivo na cadeira é novo. O número da fila fica no canto.',
  faz:'Senta no computador ou só observa. Observar mantém a visita como ela é hoje.',
  r:s=>c(s,fala('Sônia','Chegou na melhor hora: sexta à tarde. Senta aqui. Hoje quem digita é você.')+menu([['Sento. Quem é o primeiro?','ir:ficha'],['Prefiro só observar e anotar.','']],'conv so'),{p:per('sonia',330,860)})},
 {id:'ficha',nome:'Você preenche a ficha',
  ve:'À esquerda, o que o Seu Ivo trouxe. À direita, a ficha do sistema. Cada dado do cartão vai para o campo dele.',
  faz:'Toca num dado do papel para copiar no campo. Depois toca em Salvar. Não há relógio correndo.',
  r:s=>c(s,per('ivo',1540,590,352)+papeis(s)+ficha(s)+fala('Seu Ivo',s.erro?'Esqueci o CPF em casa. Dá para fazer sem?':'Boa tarde! O cartão do posto eu trouxe.'))},
 {id:'semcpf',nome:'O sistema não deixa',ex:s=>{s.d={...cheia};s.on='cpf';s.erro='Preencha o CPF para salvar.'},
  ve:'A mensagem é a do sistema da clínica: não salva sem CPF. As três saídas são as que uma recepção usaria.',
  faz:'Escolhe o que fazer com o Seu Ivo. Cada saída deixa um rastro diferente.',
  r:s=>c(s,per('ivo',1540,590,352)+ficha(s,{quieta:1})+fala('Seu Ivo','Esqueci o CPF em casa. Dá para fazer sem?')+`<div class="menu semrot" style="left:60px;width:660px;bottom:372px;gap:14px">${[['Anotar num papel e atender.','jeito:papel'],['Digitar um CPF qualquer.','jeito:falso'],['Pedir para ele voltar com o CPF.','jeito:volta']].map(o=>`<button type="button" ${alvo(o[1])} style="padding:12px 20px;font-size:28px;text-align:left;background:#070b0eee">${o[0]}</button>`).join('')}</div>`)},
 {id:'telefone',nome:'O telefone toca',ex:s=>{s.jeito=s.jeito||'papel'},
  ve:'Enquanto a Sônia atende uma ligação, a tela volta para o começo. O que você digitou some.',
  faz:'Vê a ficha em branco e a fila crescer. É a única coisa que o jogo faz sozinho nesta cena.',
  r:s=>c({d:{},on:'',erro:''},ficha({d:{},erro:'Sua sessão expirou. Entre de novo.'},{quieta:1})+fala('Sônia',({papel:'Desculpa, era o telefone. Cola o papel no monitor, junto dos outros dois. Ih... a ficha apagou!',falso:'Desculpa, era o telefone. Com esse CPF, amanhã ninguém acha o Seu Ivo. Ih... a ficha apagou!',volta:'Desculpa, era o telefone. O Seu Ivo já foi? Ele mora longe. Ih... a ficha apagou!'})[s.jeito]||'Ih... apagou tudo.')+`<div style="position:absolute;right:90px;bottom:72px">${bt('Continuar','ir:emily','pri')}</div>`,{h:'16:22',f:6,p:per('sonia',150,860)})},
 {id:'emily',nome:'Onde te atrapalhou?',ex:s=>{s.jeito=s.jeito||'papel'},
  ve:'Depois da visita, a Emily abre a mesma tela que você usou. O terceiro ponto depende da saída que você escolheu.',
  faz:'Aponta na tela o que mais atrapalhou, em vez de escolher uma frase pronta.',
  r:s=>cena('reuniao',{hora:'17:40',en:6,p:per('emily-pensa',90,860)},`<div class="papel" style="position:absolute;left:420px;top:430px;width:300px;rotate:-4deg;padding:16px 20px">${NOTA[s.jeito||'papel'][0]}</div><div style="position:absolute;inset:0">${ficha({d:{...cheia},erro:'Preencha o CPF para salvar.'},{quieta:1})}</div>`+[['cpf',1290,222,'O CPF obrigatório'],['branco',1140,520,'Ela apagou sozinha'],['papel',430,585,NOTA[s.jeito||'papel'][1]]].map(x=>`<button type="button" class="bt" data-a="onde:${x[0]}" style="position:absolute;left:${x[1]}px;top:${x[2]}px;background:#b8324a!important;font-size:25px;box-shadow:0 6px 20px #0008">${x[3]}</button>`).join('')+fala('Emily','Refiz a sua ficha aqui. Me mostra: onde foi que ela te atrapalhou?'))},
 {id:'requisito',nome:'O requisito que saiu da visita',ex:s=>{s.onde=s.onde||'cpf'},
  ve:'A página no notebook junta o que você viveu e a frase que saiu disso.',
  faz:'Escolhe a frase que explica o problema. Na semana 6, ela volta na bancada de cadastro.',
  r:s=>{const o={cpf:['O Seu Ivo não tinha o CPF, e a ficha não salvou.','Salvar a ficha sem CPF e marcar que ele está pendente.','Tirar o campo CPF da ficha.'],branco:['O telefone tocou, e a ficha voltou em branco.','Guardar o que já foi digitado quando a sessão terminar.','Deixar a sessão aberta o dia inteiro.'],papel:[NOTA[s.jeito||'papel'][2],'Mostrar quem ficou com o cadastro por terminar.','Proibir atendimento sem documento.']}[s.onde||'cpf'];return sobre('reuniao',note('Documentos','ByeByeFumo · 2 de 8 registros',`<div class="doc"><h5>O que eu vi no balcão</h5><span class="m">Ambulatório, sexta-feira da semana 2</span><hr>${o[0]}<br><br><b>O que o sistema precisa permitir?</b><div class="col" style="margin-top:14px">${[o[1],o[2]].map((x,i)=>`<button type="button" class="frase ${s.fr===i?'on':''}" data-a="frase:${i}">${x}</button>`).join('')}</div>${s.fr===undefined?'':s.fr?`<p>Emily: “Resolve hoje. E quando esse dado fizer falta, como a clínica acha a pessoa?”</p>`:`<p><mark>Emily: “Isso é um requisito. E você sabe de onde ele veio.”</mark></p>`}</div>`))}}
 ],
 acoes:{campo:(s,k)=>{s.on=k;s.erro=''},papel:(s,k)=>{s.d[k]=cheia[k];s.erro='';s.on=(CAMPOS.find(c=>c[0]!=='cpf'&&!s.d[c[0]])||['cpf'])[0]},
  salvar:(s,v,ir)=>{const f=CAMPOS.find(c=>c[0]!=='cpf'&&!s.d[c[0]]);if(f){s.on=f[0];s.erro='Falta preencher: '+f[1]+'.'}else{s.erro='Preencha o CPF para salvar.';ir('semcpf')}},
  jeito:(s,j,ir)=>{s.jeito=j;ir('telefone')},onde:(s,o,ir)=>{s.onde=o;s.fr=undefined;ir('requisito')},frase:(s,i)=>{s.fr=+i}}})})();
