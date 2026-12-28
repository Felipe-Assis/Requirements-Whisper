/* A semana acontece mesmo quando você não está. */
(()=>{
const C={danilo:{n:'Danilo',o:'Aterro do Flamengo',t:'Combinar a copa com o Tomás e o Renato',m:'Vamos fechar a página da copa hoje? Aterro, 15h. O Tomás já segurou a mesa.',f:'aterro'},guto:{n:'Guto',o:'Cozinha da República',t:'Preparar o jantar com a Lia',m:'Jantar para sete e só três panelas. Me ajuda às 15h?',f:'jantar'}};
const outro=s=>s.q==='guto'?'danilo':'guto';
const cart=(k,s)=>`<button type="button" data-a="marca:${k}" class="doc gr" style="background:#f4f0e6;color:#202d33;padding:30px;${s.m===k?'outline:7px solid #99ccff':''}"><div><span class="lin">${im('r-'+k,'width:130px')}<span><b style="font-size:36px">${C[k].n}</b><br><span class="m">Sábado, 15h</span></span></span><hr><b>${C[k].t}</b><br>${C[k].o}<br><br><span class="m">Se você não for: ${k==='danilo'?'os três combinam sem você e o Danilo conta depois.':'a Lia ajuda e o Guto conta depois.'}</span>${s.m===k?'<br><br><b>✓ Marcado</b>':''}</div></button>`;
proto('sabado',{leva:['m','q'],
 estado:()=>({q:'danilo',m:'',i:0}),
 telas:[
 {id:'chega',nome:'Dois convites, uma tarde',
  ve:'Sábado da semana 4, no seu quarto. É um dia novo: hoje os encontros dessa semana ficam na sexta. As duas mensagens chegam juntas no celular.',
  faz:'Lê as duas. A agenda abre em seguida, porque os horários batem.',
  r:s=>cena('quarto-manha',{hora:'11:30',en:8},cel('11:30',`<div class="cp"><p class="sec">Sábado</p>${['danilo','guto'].map(k=>`<div class="ca" style="font-size:25px"><span class="lin">${im('r-'+k,'width:92px')}<b>${C[k].n}</b></span>${C[k].m}</div>`).join('')}</div>`,'top:112px;height:612px')+fala('','Os dois são às três da tarde.')+`<div style="position:absolute;right:90px;bottom:72px">${bt('Abrir a agenda','ir:escolhe','pri')}</div>`)},
 {id:'escolhe',nome:'Você escolhe uma',ex:s=>{s.m=s.m||'danilo'},
  ve:'A agenda mostra os dois lado a lado e já diz o que acontece com o outro. Nada fica escondido.',
  faz:'Marca um e confirma. Também dá para ficar em casa.',
  r:s=>sobre('quarto-manha',`<div class="pn" style="left:160px;top:60px;width:1600px;height:930px"><p class="tt">Agenda · sábado da semana 4</p><p class="dica" style="margin:8px 0 28px">Os dois começam às 15h. Só dá para ir a um. O outro acontece sem você.</p><div class="lin" style="align-items:stretch;gap:30px">${cart('danilo',s)}${cart('guto',s)}</div><div class="lin" style="position:absolute;left:48px;right:48px;bottom:40px">${bt('Ficar em casa e descansar','')}<span class="fim">${bt(s.m?'Ir com '+C[s.m].n:'Marque um dos dois','vai','pri',!s.m)}</span></div></div>`)},
 {id:'cena',nome:'Você vai, e a cena é sua',ex:s=>{s.q=s.m||s.q},
  ve:'A cena completa do lado que você escolheu. No jogo, é a que já existe, com as suas escolhas.',
  faz:'Joga normalmente.',
  r:s=>s.q==='danilo'?cena('aterro',{hora:'15:10',en:7,p:per('danilo',780,860)},`<div class="doc" style="position:absolute;left:150px;top:130px;width:520px;padding:24px 28px"><b style="font-size:32px">Copa do Aterro</b><br>Domingo que vem, 9h<br>Restam 4 vagas<br><span class="bx" style="display:inline-block;background:#285a48;color:#fff;margin-top:14px;outline:5px solid #ffd45e">Garantir vaga</span></div>`+fala('Danilo','Você veio! A página diz “garantir vaga”, mas só tem quatro. Que nome você dá para esse botão?')+menu([['Pedir uma vaga.','ir:corte'],['Entrar na lista de espera.','ir:corte']],'conv so')):cena('cozinha',{hora:'15:10',en:7,p:per('guto',420,860)+per('lia',1130,860)},fala('Guto','Chegou a cavalaria! São sete bocas e três panelas. Por onde a gente começa?')+menu([['Pelo arroz, que demora mais.','ir:corte'],['Pelo que dá para fazer sem panela.','ir:corte']],'conv so'))},
 {id:'corte',nome:'Enquanto isso, do outro lado',ex:s=>{s.q=s.m||s.q},
  ve:'Um corte curto, de duas falas, no lugar aonde você não foi. Hoje a Copa até conta depois como foi, mas nada mostra a cena.',
  faz:'Só assiste, por uns dez segundos. Dá para pular.',
  r:s=>{const o=outro(s),f=o==='guto'?[['Lia','Guto, isso aí não é arroz, é cimento.'],['Guto','É arroz de personalidade. Passa a água.']]:[['Danilo','Ficou “pedir uma vaga”. Ninguém promete o que não tem.'],['Danilo','Vou guardar a folha. Amanhã eu mostro como ficou.']];const x=f[s.i]||f[0];return tela(C[o].f,(o==='guto'?'':per('danilo',300,820))+`<div class="isso">Enquanto isso, ${o==='guto'?'na República':'no Aterro'}</div><div style="position:absolute;right:60px;top:40px">${bt('Pular','ir:domingo')}</div>`+fala(x[0],x[1])+`<div style="position:absolute;right:90px;bottom:80px">${bt('Continuar','fala','pri')}</div>`)}},
 {id:'domingo',nome:'No domingo, ele te conta',ex:s=>{s.q=s.m||s.q},
  ve:'Quem ficou sem você aparece no dia seguinte com uma novidade boa. Sem cobrança e sem perder amizade.',
  faz:'Responde como quiser.',
  r:s=>outro(s)==='guto'?cena('cozinha',{hora:'10:20',en:9,p:per('guto',780,860)},fala('Guto','Ontem a Lia salvou o arroz. Guardei um prato para você, está com o seu nome.')+menu([['Que bom! Me conta como foi.','ir:agenda'],['Na próxima eu fico com as panelas.','ir:agenda']],'conv so')):cena('aterro',{hora:'10:20',en:9,p:per('danilo',780,860)},fala('Danilo','Ontem a página ficou pronta. Deixei a conferência da semana que vem para você, se quiser.')+menu([['Quero. Me mostra como ficou.','ir:agenda'],['Conta comigo na semana que vem.','ir:agenda']],'conv so'))},
 {id:'agenda',nome:'A agenda guarda os dois',ex:s=>{s.q=s.m||s.q},
  ve:'Os dois acontecimentos ficam registrados: o que você viveu e o que te contaram.',
  faz:'Consulta quando quiser. No fim do jogo, cada um lembra do seu sábado.',
  r:s=>{const o=outro(s);return sobre('quarto-noite',note('Agenda','GranaGo · 4 de 8 registros',`<p class="tt" style="margin-bottom:24px">Sábado da semana 4</p><div class="lin" style="align-items:stretch;gap:24px"><div class="doc gr"><b>✓ Você foi</b><hr>${C[s.q].t}<br>${C[s.q].o}</div><div class="doc gr"><b>${C[o].n} contou</b><hr>${o==='guto'?'O jantar saiu para sete. A Lia salvou o arroz.':'A página da copa ficou pronta com o botão “pedir uma vaga”.'}<br><br><span class="m">Para viver este lado, escolha ${o==='guto'?'o Guto':'o Danilo'} em outra partida.</span></div></div>`))}}
 ],
 acoes:{marca:(s,k)=>{s.m=k},vai:(s,v,ir)=>{s.q=s.m;s.i=0;ir('cena')},fala:(s,v,ir)=>{if(s.i<1)s.i++;else{s.i=0;ir('domingo')}}}})})();
