/* Comece fazendo, não ouvindo. */
(()=>{
const perg=`<div class="perg"><b style="font-size:28px">Excluir este gasto?</b><span style="font-size:23px">Almoço, R$ 20,00</span><button type="button" class="bx" data-a="fecha:Excluir">Excluir</button><button type="button" class="bx s" data-a="fecha:Cancelar">Cancelar</button></div>`;
proto('comece',{leva:['obs'],
 estado:()=>({l:GASTOS(),p:null,fez:'',obs:''}),
 telas:[
 {id:'chega',nome:'Cinco falas e um convite',
  ve:'Segunda-feira, 9h05, só a Tainá no casarão. O convite vem logo depois das boas-vindas.',
  faz:'Pega o celular ou pede para conhecer as pessoas primeiro. Quem recusa segue pela chegada atual.',
  r:s=>cena('casarao-manha',{hora:'09:05',en:10,p:per('taina',800,880)},fala('Tainá','Boas-vindas à GranaGo! Antes das apresentações, mexe nisto aqui. É um rascunho nosso, ninguém usa ainda.')+menu([['Deixa eu ver. O que eu faço?','ir:mexe'],['Prefiro conhecer as pessoas primeiro.','ir:equipe']],'conv so'))},
 {id:'mexe',nome:'Você mexe no rascunho',
  ve:'O celular da Tainá com um rascunho do aplicativo. A caixa de diálogo dá uma instrução só.',
  faz:'Toca em Excluir num dos almoços e responde à pergunta do aplicativo como quiser.',
  r:s=>cena('casarao-manha',{hora:'09:07',en:10,p:per('taina',330,690,350)},cel('09:07',granago('Rascunho interno',s.l,{ex:s.fez?'':'excluir',perg:s.p?perg:'',pe:s.fez?`<div class="avs">${s.fez==='Cancelar'?'Exclusão cancelada.':'Gasto excluído.'}</div>`:''}),'left:1000px;top:112px;height:612px')+fala('Tainá',s.fez?'E aí? Olha a lista e o total antes de me responder.':s.p?'Pode responder o que quiser. Mas espia o total ali em cima.':'O almoço entrou duas vezes. Tenta apagar um deles e me diz o que achou estranho.')+(s.fez?`<div style="position:absolute;right:90px;bottom:72px">${bt('Já olhei','ir:estranho','pri')}</div>`:''))},
 {id:'viu',nome:'O gasto sai antes da resposta',ex:s=>{s.p='AL-18';s.l=s.l.filter(g=>g.id!=='AL-18')},
  ve:'A pergunta abriu, e o segundo almoço já não está na lista. O total caiu de R$ 100 para R$ 80 antes de você responder.',
  faz:'Responde Excluir ou Cancelar. Nos dois casos, o gasto já saiu.',
  r:s=>PROTO.comece.telas[1].r(s)},
 {id:'estranho',nome:'O que você achou estranho?',ex:s=>{s.l=s.l.filter(g=>g.id!=='AL-18');s.fez='Cancelar'},
  ve:'A primeira decisão do jogo sai de algo que você acabou de ver. Nenhuma resposta é errada.',
  faz:'Diz o que notou. Dá para tentar de novo.',
  r:s=>cena('casarao-manha',{hora:'09:09',en:10,p:per('taina-pensa',1150,880)},fala('Tainá','Então, o que te incomodou?')+menu([['O gasto saiu antes de eu responder.','nota:saiu'],['São dois almoços iguais. Qual eu apaguei?','nota:igual'],['Não notei nada. Posso tentar de novo?','denovo']],'conv'))},
 {id:'equipe',nome:'As pessoas chegam pelo problema',ex:s=>{s.obs=s.obs||'saiu'},
  ve:'As apresentações continuam, mais curtas. Cada um fala do pedaço dele naquilo que você viu.',
  faz:'Ouve o Davi e o Otávio já sabendo do que eles estão falando.',
  r:s=>cena('casarao-manha',{hora:'09:12',en:10,p:per('davi',330,860)+per('otavio',1080,890)},fala('Davi',s.obs==='saiu'?'Some antes de responder, né? Fui eu que fiz. Eu sou o Davi, cuido do aplicativo no celular.':s.obs==='igual'?'São iguais mesmo, né? Fui eu que fiz. Eu sou o Davi, cuido do aplicativo no celular.':'Opa! Eu sou o Davi, cuido do aplicativo no celular. Depois te mostro um rascunho meio torto.')+`<div style="position:absolute;right:90px;bottom:72px">${bt('Continuar','ir:pergunta','pri')}</div>`)},
 {id:'pergunta',nome:'A pergunta de hoje continua',
  ve:'O menu que hoje é a primeira escolha do jogo continua igual, com as mesmas três respostas.',
  faz:'Escolhe com quem se aproximar. Agora você já viu o aplicativo e conhece os três.',
  r:s=>cena('casarao-manha',{hora:'09:40',en:10,p:per('taina',1180,880)},fala('Tainá','E você? O que mais chamou sua atenção até agora?')+menu([['As avaliações dos estudantes. Quero entender o que está dando errado.',''],['O app em si. Quero ver como ele é construído.',''],['Como vocês aguentam o ritmo com tão pouca gente?','']],'conv'))}
 ],
 acoes:{excluir:(s,id)=>{s.p=id;s.l=s.l.filter(g=>g.id!==id)},fecha:(s,x)=>{s.p=null;s.fez=x},nota:(s,x,ir)=>{s.obs=x;ir('equipe')},denovo:(s,v,ir)=>{s.l=GASTOS();s.p=null;s.fez='';ir('mexe')}}})})();
