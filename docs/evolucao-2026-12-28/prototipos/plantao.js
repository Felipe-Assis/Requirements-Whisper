/* O plantão da GranaGo. v: versão publicada (A apaga ao tocar; B pergunta antes). */
(()=>{
const A=s=>{s.v=s.v||'A'};
const tira=(s,id)=>{s.l=s.l.filter(g=>g.id!==id)};
const pergunta=s=>`<div class="perg"><b style="font-size:28px">Excluir este gasto?</b><span style="font-size:23px">${(g=>`${g.n}, ${real(g.v)}${s.novo?`, ${g.id}, ${g.d}`:''}`)(GASTOS().find(g=>g.id===s.p))}</span><button type="button" class="bx" data-a="confirma">Excluir</button><button type="button" class="bx s" data-a="cancela">Cancelar</button></div>`;
const aparelho=(s,titulo)=>granago(titulo,s.l,{ex:s.trava?'':'excluir',perg:s.p?pergunta(s):'',pe:s.av?`<div class="avs">${s.av}</div>`:''});
const linhaTempo=(on)=>`<div class="lin" style="gap:10px;font-size:22px">${['Relato','Repetir','Decidir','Conferir'].map((x,i)=>`<span style="padding:9px 18px;${i===on?'background:#99ccff;color:#101820;font-weight:700':i<on?'background:#285a85':'background:#1f2730;color:#c0c8d0'}">${i<on?'✓ ':''}${x}</span>`).join('')}</div>`;
proto('plantao',{
 leva:['v','v0','dec'],
 estado:()=>({v:'',l:GASTOS(),p:null,av:'',achou:false,dec:null,novo:false}),
 telas:[
 {id:'publicar',nome:'Você escolhe a versão',
  ve:'A bancada que já existe, na semana 6. A parte nova é a faixa de baixo: a versão marcada é a que vai para as pessoas.',
  faz:'Marca a versão A ou B e publica. Os testes já mostram o defeito da A, mas ninguém impede. O resto do protótipo segue a sua escolha.',
  r:s=>sobre('casarao-manha',`<div class="pn" style="left:80px;top:30px;width:1760px;height:1000px"><div class="lin"><div class="app" style="width:900px"><div class="mc"><span><b>GranaGo</b>Bancada de exclusão</span></div></div><span class="fim dica">Semana 6 · terça · 11:30</span></div>
   <p style="margin:26px 0">Duas versões passaram pela bancada. Qual delas vai para o celular das pessoas?</p>
   <div class="lin" style="align-items:stretch;gap:28px">${[['A','Versão A','Mostra a pergunta, mas o gasto já sai da lista antes da resposta.','Abrir e cancelar: <b class="mal">o gasto sumiu</b>','Confirmar: <b class="ok">removeu um</b>'],['B','Versão B','Pergunta antes. Só apaga quando a pessoa confirma.','Abrir e cancelar: <b class="ok">o gasto ficou</b>','Confirmar: <b class="ok">removeu um</b>']].map(x=>`<button type="button" data-a="versao:${x[0]}" class="ca gr" style="padding:30px;${s.v===x[0]?'outline:6px solid #c9f27a;background:#26313c':''}"><div><span class="sec" style="display:block">${x[1]}${s.v===x[0]?' ✓ marcada':''}</span><p>${x[2]}</p><p class="dica" style="margin-top:22px;font-size:25px;line-height:1.7">${x[3]}<br>${x[4]}</p></div></button>`).join('')}</div>
   <div class="ca" style="position:absolute;left:48px;right:48px;bottom:44px;display:flex;align-items:center;gap:30px;border-left:8px solid #c9f27a"><span>${s.v?`Vai para as pessoas: <b>versão ${s.v}</b>`:'Marque a versão que vai para as pessoas.'}<br><span class="dica">Na semana 8 ela chega primeiro a 1 em cada 10 pessoas. Dá para trocar até lá.</span></span><span class="fim">${bt(s.v?'Publicar a versão '+s.v:'Publicar','publicar','pri',!s.v)}</span></div></div>`)},
 {id:'chamada',nome:'A Bia liga',ex:A,
  ve:'Quarta-feira da semana 8, véspera da apresentação. A versão publicada já saiu para uma parte das pessoas. A Bia fala na mesma caixa de diálogo de sempre.',
  faz:'Escolhe como começar o atendimento. A primeira fala muda conforme a versão publicada.',
  r:s=>cena('casarao-manha',{hora:'14:20',en:7,nb:1,p:per('davi-serio',1180,860)},`<div style="position:absolute;left:250px;top:120px;width:430px;background:#05080b;padding:14px;border-radius:30px"><div style="background:#101820;border-radius:20px;padding:26px;text-align:center">${im('r-bia','width:250px')}<b style="display:block;font-size:34px">Bia</b><span class="dica">Ligação · 00:14</span></div></div>`+fala('Bia',s.v==='A'?'Toquei em Excluir, desisti e cancelei. O almoço sumiu mesmo assim! O total caiu para R$ 80.':'Ele me perguntou se eu queria apagar o almoço. Mas eu tenho dois almoços de R$ 20! Qual dos dois é?')+menu([['Me conta passo a passo. Vou repetir aqui.','ir:repetir'],['Quantas pessoas já têm essa versão, Davi?','ir:alcance']],'conv so'))},
 {id:'alcance',nome:'O tamanho do problema',ex:A,
  ve:'Um painel simples do lançamento, no notebook. Só três números, em frase, e os relatos que chegaram.',
  faz:'Vê quantas pessoas têm a versão e abre o relato da Bia. É uma parada opcional.',
  r:s=>sobre('casarao-manha',note('Mensagens','Plantão da GranaGo · semana 8',`<p class="tt">A versão ${s.v} chegou a 1 em cada 10 pessoas</p><div class="lin" style="gap:8px;margin:26px 0">${[...Array(10)].map((_,i)=>`<i style="flex:1;height:54px;background:${i?'#1f2730':'#c9f27a'}"></i>`).join('')}</div><p class="dica">Quem ainda não recebeu continua como estava.</p><div class="ca" style="margin-top:34px;border-left:8px solid #ffd45e"><b>Bia</b> · 14:20<br>${s.v==='A'?'“Cancelei e o almoço sumiu mesmo assim.”':'“Tenho dois almoços iguais. Qual ele vai apagar?”'}<br><br>${bt('Repetir o que a Bia fez','ir:repetir','pri')}</div><p class="dica" style="margin-top:22px">Nenhum outro relato até agora.</p>`,{Mensagens:1}))},
 {id:'repetir',nome:'Você repete o que ela fez',ex:A,
  ve:'À esquerda, os passos que a Bia contou. À direita, o GranaGo com os gastos dela, funcionando.',
  faz:'Toca em Excluir no segundo almoço, depois em Cancelar (se a versão perguntar), e observa a lista e o total.',
  r:s=>sobre('casarao-manha',`<div class="pn" style="left:80px;top:46px;width:1000px;height:976px">${linhaTempo(1)}<p class="tt" style="margin:34px 0 14px">O que a Bia contou</p><div class="col" style="font-size:29px"><span>${s.p||s.achou?'✓':'1.'} Tocou em Excluir no segundo almoço (AL-18)</span><span>${s.achou?'✓':'2.'} Desistiu e cancelou</span><span>${s.achou?'✓':'3.'} Olhou a lista e o total</span></div>
   <div class="ca" style="margin-top:34px;min-height:200px;border-left:8px solid ${s.achou?'#8dd694':'#99ccff'}">${s.achou?(s.v==='A'?'<b>Você viu o problema acontecer.</b><br>O gasto saiu da lista assim que a pergunta abriu. Cancelar não trouxe de volta. Total: R$ 80,00.':'<b>Você viu o problema acontecer.</b><br>O cancelamento funciona: o almoço ficou. O que falta é dizer <b>qual</b> almoço, porque os dois aparecem iguais na pergunta.'):'<b>Ainda não aconteceu nada.</b><br>'+(s.conf?'Não foi isso que a Bia fez. Reponha os gastos, toque em Excluir no AL-18 e cancele.':'Use o celular ao lado como a Bia usou. É uma cópia: os gastos dela não mudam.')}</div>
   <div class="lin" style="position:absolute;left:48px;right:48px;bottom:44px">${bt('Repor os gastos','repor')}${bt('Decidir o que fazer','ir:decidir','pri fim',!s.achou)}</div>${s.achou?'':'<p class="dica" style="position:absolute;left:48px;bottom:124px">O botão Decidir abre depois que você repetir os passos.</p>'}</div>`+cel('14:26',aparelho(s,'Gastos da Bia · cópia'),'left:1200px')),
  },
 {id:'viu',nome:'O defeito acontece na sua frente',ex:s=>{A(s);if(s.v==='A')tira(s,'AL-18');s.av='Exclusão cancelada.';s.achou=true},
  ve:s=>s.v==='A'?'Você tocou em Excluir e em Cancelar. O celular diz “cancelada”, mas o segundo almoço sumiu e o total caiu de R$ 100 para R$ 80.':'Você tocou em Excluir e em Cancelar. O almoço ficou, mas a pergunta não dizia qual dos dois era.',
  faz:'Confere a lista e o total e segue para a decisão.',
  r:s=>PROTO.plantao.telas[3].r(s)},
 {id:'decidir',nome:'Você decide',ex:A,
  ve:'A conversa volta ao casarão. As três opções são defensáveis e têm o mesmo tamanho.',
  faz:'Escolhe uma. Nenhuma encerra o jogo; cada uma muda o que a Bia encontra à noite.',
  r:s=>cena('casarao-tarde',{hora:'15:05',en:6,p:per('davi-serio',520,860)+per('otavio',1050,890)},fala('Otávio','E agora? Nove em cada dez pessoas ainda não receberam essa versão.')+menu([['Desligar o botão Excluir hoje e avisar a Bia.','decide:desligar'],['Corrigir hoje e repetir os mesmos testes.','decide:corrigir'],['Esperar mais relatos antes de mexer.','decide:esperar']],''))},
 {id:'noite',nome:'À noite, o efeito',ex:s=>{A(s);s.dec=s.dec||'corrigir';s.v0=s.v;s.novo=s.dec==='corrigir'&&s.v==='B';s.trava=s.dec==='desligar'},
  ve:'O mesmo celular, agora na mão da Bia. A tela dela depende do que você decidiu.',
  faz:'Repete os passos com ela e vê se resolveu. Volte e escolha outra opção para comparar.',
  r:s=>cena('onibus-noite',{hora:'19:40',en:4},cel('19:40',aparelho(s,s.dec==='desligar'?'Exclusão desligada':s.dec==='esperar'?'Versão '+(s.v0||s.v):'Versão corrigida'),'left:1190px;top:112px;height:612px')+per('bia',330,690,350)+fala('Bia',s.fim||({corrigir:s.v0==='B'?'Agora ele diz qual almoço é, com o número e o recibo. Testa aí: toca em Excluir e cancela.':'Agora eu cancelo e o almoço fica. Testa aí: toca em Excluir e cancela.',desligar:'O botão de excluir sumiu, mas os meus gastos estão certos. Vocês me avisam quando voltar?',esperar:'Continua igual por aqui. Estou anotando no papel enquanto isso.'})[s.dec||'corrigir'])+`<div style="position:absolute;right:90px;bottom:80px">${bt('Continuar','ir:registro','pri')}</div>`)},
 {id:'registro',nome:'O que fica guardado',ex:s=>{A(s);s.dec=s.dec||'corrigir'},
  ve:'Uma página nova em Documentos, no notebook. Ela é montada com o que você fez, sem nota.',
  faz:'Relê quando quiser. No fim do jogo, a conversa com a equipe cita esta decisão.',
  r:s=>sobre('quarto-noite',note('Documentos','GranaGo · 7 de 8 registros',`<div class="doc"><h5>Plantão da semana 8</h5><span class="m">Escrito a partir do que você fez</span><hr><b>O que foi publicado</b><br>Versão ${s.v0||s.v}, para 1 em cada 10 pessoas.<br><br><b>O que a Bia encontrou</b><br>${(s.v0||s.v)==='A'?'Cancelou a exclusão e o gasto sumiu. Total de R$ 100,00 para R$ 80,00.':'Dois almoços iguais, e a pergunta não dizia qual seria apagado.'}<br><br><b>O que você decidiu</b><br>${({corrigir:'Corrigir no mesmo dia e repetir os testes.',desligar:'Desligar o botão Excluir e avisar a Bia.',esperar:'Esperar mais relatos. O problema continuou até o dia seguinte.'})[s.dec]||''}<br><br><mark>Davi: “${(s.v0||s.v)==='A'?'Agora eu testo o cancelar antes do confirmar.':'Agora eu testo com dois gastos iguais.'}”</mark></div>`))}
 ],
 acoes:{
  versao:(s,v)=>{s.v=v},publicar:(s,v,ir)=>{s.v0=s.v;ir('chamada')},
  excluir:(s,id)=>{if(s.dec==='corrigir'||s.v==='B'){s.p=id;s.av=''}else{s.p=id;s.av='';tira(s,id)}},
  cancela:s=>{const c=s.p==='AL-18'&&!s.conf;s.p=null;s.av='Exclusão cancelada.';if(c)s.achou=true;else s.conf=true;if(s.dec==='corrigir')s.fim='Cancelei e o almoço ficou. Valeu por ter corrigido hoje!'},
  confirma:s=>{tira(s,s.p);s.p=null;s.av='Gasto excluído.';s.conf=true;if(s.dec==='corrigir')s.fim='Esse eu queria mesmo apagar. E o total bateu.'},
  repor:s=>{s.l=GASTOS();s.p=null;s.av='';s.achou=false;s.conf=false},
  decide:(s,d,ir)=>{s.v0=s.v0||s.v;s.dec=d;s.l=GASTOS();s.p=null;s.av='';s.fim='';s.novo=d==='corrigir'&&s.v0==='B';s.trava=d==='desligar';ir('noite')}
 }})})();
