/* Demonstração documental. Estado local, sem saves, rede ou execução Ren'Py. */
(() => {
'use strict';
const $=s=>document.querySelector(s);
const esc=v=>String(v).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const art='../arte/sidequests/';

const favorPreviews = [
  {
    "id": "mostra",
    "anchor": "mostra",
    "file": "01-mostra.md",
    "title": "Mostra dos três minutos",
    "icon": "../../game/gui/favores/mostra.svg",
    "alt": "Três cartões sobrepostos"
  },
  {
    "id": "prova",
    "anchor": "prova",
    "file": "02-prova.md",
    "title": "Prova de consulta",
    "icon": "../../game/gui/favores/prova.svg",
    "alt": "Folha dobrada com anotações a lápis"
  },
  {
    "id": "concurso_joice",
    "anchor": "concurso",
    "file": "03-concurso-joice.md",
    "title": "Bonita quando se move",
    "icon": "../../game/gui/favores/concurso_joice.svg",
    "alt": "Carretel coral com uma ponta de linha solta"
  },
  {
    "id": "feira",
    "anchor": "feira",
    "file": "04-feira.md",
    "title": "Feira das coisas que ainda servem",
    "icon": "../../game/gui/favores/feira.svg",
    "alt": "Caixa aberta com duas abas"
  },
  {
    "id": "jantar",
    "anchor": "jantar",
    "file": "05-jantar.md",
    "title": "Jantar para sete, panelas para três",
    "icon": "../../game/gui/favores/jantar.svg",
    "alt": "Panela com duas alças e tampa levantada"
  },
  {
    "id": "cineclube",
    "anchor": "cinema",
    "file": "06-cineclube.md",
    "title": "O filme que termina antes da hora",
    "icon": "../../game/gui/favores/cineclube.svg",
    "alt": "Quadro de filme com bordas perfuradas"
  },
  {
    "id": "varal_chuva",
    "anchor": "varal",
    "file": "07-varal-chuva.md",
    "title": "O varal depois da chuva",
    "icon": "../../game/gui/favores/varal_chuva.svg",
    "alt": "Prendedor de madeira com mola aparente"
  },
  {
    "id": "campus_avesso",
    "anchor": "fotografia",
    "file": "08-campus-avesso.md",
    "title": "Campus pelo avesso",
    "icon": "../../game/gui/favores/campus_avesso.svg",
    "alt": "Três fotografias em leque presas por um clipe"
  },
  {
    "id": "foto_joice",
    "anchor": "favor-joice",
    "file": "09-foto-joice.md",
    "title": "Uma foto só minha",
    "icon": "../../game/gui/favores/foto_joice.svg",
    "alt": "Moldura azul com fita no canto"
  },
  {
    "id": "portfolio",
    "anchor": "portfolio",
    "file": "10-portfolio.md",
    "title": "Uma vitrine, duas histórias",
    "icon": "../../game/gui/favores/portfolio.svg",
    "alt": "Duas páginas abertas de um zine"
  },
  {
    "id": "catalogo",
    "anchor": "catalogo",
    "file": "11-catalogo.md",
    "title": "O catálogo que ficou grande demais",
    "icon": "../../game/gui/favores/catalogo.svg",
    "alt": "Etiqueta de papel com furo e cordão"
  },
  {
    "id": "academia",
    "anchor": "academia",
    "file": "12-academia.md",
    "title": "Tem lugar para mim nessa aula?",
    "icon": "../../game/gui/favores/academia.svg",
    "alt": "Banco de apoio com assento largo"
  },
  {
    "id": "voluntariado",
    "anchor": "voluntariado",
    "file": "13-voluntariado.md",
    "title": "Sábado não tem gente infinita",
    "icon": "../../game/gui/favores/voluntariado.svg",
    "alt": "Mesa comunitária com três assentos"
  },
  {
    "id": "animais",
    "anchor": "animais",
    "file": "14-animais.md",
    "title": "Conhecer antes de levar",
    "icon": "../../game/gui/favores/animais.svg",
    "alt": "Tigela com uma pequena onda de água"
  }
];
let favorPreviewTimer;
$('#sq-favor-preview').addEventListener('click',()=>{
 const favor=favorPreviews.find(item=>item.id===$('#sq-favor-select').value);
 if(!favor)return;
 clearTimeout(favorPreviewTimer);
 const notice=$('#sq-favor-notice');
 $('#sq-favor-icon').src=favor.icon;
 $('#sq-favor-icon').alt=favor.alt;
 $('#sq-favor-title').textContent=favor.title;
 notice.hidden=false;
 $('#sq-favor-feedback').textContent='Simulação: favor aceito — “'+favor.title+'”. Nenhum estado do jogo foi alterado.';
 favorPreviewTimer=setTimeout(()=>{notice.hidden=true;$('#sq-favor-feedback').textContent='Prévia encerrada: “'+favor.title+'”. Você pode simular novamente.';},4000);
});

let consequenceCatName='';
function renderConsequencePreviews(){
 const nara=$('#sq-nara-outcome').value;
 const complete=nara!=='pendente';
 const gift=$('#sq-nara-gift');
 gift.disabled=!complete;
 if(!complete)gift.checked=false;
 const received=complete&&gift.checked;
 $('#sq-nara-keepsake').hidden=!received;
 $('#sq-nara-wall strong').textContent=nara==='tema'?'Janela às seis · Ilustrações e texto: Nara':nara==='processo'?'Da impressão torta à página · Nara':'Composição em revisão';
 $('#sq-nara-result').textContent=complete
  ? 'Retorno proposto: a placa acompanha a abertura por '+nara+'. '+(received?'Nara ofereceu o zine e você aceitou: uma cópia própria, que pode ficar no quarto.':'Nara oferece um zine. Você pode recusar o presente; a placa revisada e a conversa permanecem.')
  : 'Rascunho guardado. Ainda não há aprovação, presente entregue ou placa final.';
 $('#sq-nara-access').textContent=complete
  ? 'Acesso proposto: combinar uma visita à mesa de oficina. Um teste de interface ainda exige versão disponível, consentimento, ação do jogador e registro do resultado; a ajuda não aprova o produto.'
  : 'Abrir a prévia não reserva uma mesa nem executa um teste.';
 const joice=$('#sq-joice-outcome').value;
 const joiceGift=$('#sq-joice-gift');
 joiceGift.disabled=joice==='pendente';
 if(joice==='pendente')joiceGift.checked=false;
 const joiceReceived=joice!=='pendente'&&joiceGift.checked;
 $('#sq-joice-photo').hidden=joice!=='foto'||!joiceReceived;
 $('#sq-joice-note').hidden=joice!=='bilhete'||!joiceReceived;
 $('#sq-joice-world-caption').textContent=joiceReceived&&joice==='foto'
  ? 'Foto escolhida e autorizada · lembrança proposta, sem publicação.'
  : joiceReceived?'Bilhete em vez de retrato · todas as fotos foram descartadas.':joice==='pendente'?'Sem passeio, a mesa não recebe uma lembrança inventada.':'Presente não recebido · o passeio continua tendo acontecido.';
 $('#sq-joice-result').textContent=joice==='pendente'
  ? 'O convite continua pendente. Nenhuma foto ou bilhete foi recebido.'
  : !joiceReceived?'Joice oferece '+(joice==='foto'?'uma moldura com cópia autorizada para uso privado':'um bilhete manuscrito')+'. Recusar preserva a lembrança do passeio, sem colocar um objeto na mesa.'
  : (joice==='foto'?'Uma moldura com a foto autorizada pode ficar na mesa ou na mochila.':'O bilhete manuscrito pode ficar na mesa ou na mochila. Nenhuma foto descartada reaparece.')+' Na próxima semana, Joice pergunta onde ficou a lembrança. A entrega pode acontecer num encontro público.';
 const garden=$('#sq-joice-garden').checked;
 const bowl=$('#sq-joice-bowl');
 bowl.disabled=!garden;
 if(!garden)bowl.checked=false;
 const name=consequenceCatName;
 $('#sq-joice-cat-return').textContent=garden
  ? (bowl.checked?'Semana posterior, entrega realizada: a tigela saiu da mochila e aparece no ponto de água cuidado pelo responsável. ':'Visita realizada, sem entrega: não há tigela atribuída à sua ajuda. ')+(name?'Joice retoma o apelido confirmado: “O '+name+' apareceu no jardim hoje.”':'Joice diz “o gato”; nenhum apelido foi escolhido por você.')
  : 'Sem encontro no jardim, o retorno não pressupõe que vocês viram o gato.';
}
['#sq-nara-outcome','#sq-nara-gift','#sq-joice-outcome','#sq-joice-gift','#sq-joice-garden','#sq-joice-bowl'].forEach(selector=>$(selector).addEventListener('change',renderConsequencePreviews));

const places=[
 {id:'biblioteca',number:1,name:'Biblioteca das Palmeiras',region:'Cidade Universitária',x:2190,y:405,copy:'Um lugar silencioso para estudo e devolutiva, perto da vida do campus. A prova pode começar na sala já existente; a biblioteca própria vem apenas se melhorar o roteiro.',budget:'Base atual: sala de estudo. Depois: fachada, mesa coletiva e mural.',flow:['Mapa da cidade','Entrada / mural','Mesa de estudo','Devolutiva e retorno'],links:[['prova','Prova de consulta']]},
 {id:'mercado',number:2,name:'Mercado das Oficinas',region:'Botafogo',x:1055,y:1195,copy:'Tecidos e pequenos consertos compartilham uma banca de ateliê. O concurso expande a mesma peça de Joice, respeitando o que ela já descobriu nas semanas 3 e 6.',budget:'Novo interior de banca/ateliê; prova de movimento no mesmo espaço.',flow:['Mapa da cidade','Entrada do mercado','Banca / ateliê','Peça apresentada ou mostra aberta'],links:[['concurso','Concurso de Joice']]},
 {id:'cineclube',number:3,name:'Cineclube do Centro',region:'Centro',x:950,y:660,copy:'Uma programação pequena para ver filmes e ouvir histórias do bairro. Celina organiza a sessão e Seu Ademar conta uma história. São papéis de apoio escritos; não exigem novas pranchas de sprites para este caderno.',budget:'Foyer e parede de projeção podem começar com uma base compartilhada.',flow:['Mapa da cidade','Foyer / cartaz','Sala de projeção','Conversa depois da sessão'],links:[['cinema','Sessão do cineclube']]},
 {id:'galeria',number:4,name:'Galeria Estação',region:'Centro',x:1125,y:760,copy:'Um pequeno shopping reúne a exposição de Nara e a loja de Sérgio. Um corredor, duas pessoas e dois pedidos: mostrar uma identidade artística ou explicar o que ainda está disponível.',budget:'Primeira base conceitual: corredor com exposição e balcão, compartilhado.',flow:['Mapa da cidade','Entrada da galeria','Corredor / obras de Nara','Balcão da loja de Sérgio'],links:[['portfolio','Portfólio de Nara'],['catalogo','Catálogo de Sérgio'],['cenas-propostas','Experimentar a cena']]},
 {id:'academia',number:5,name:'Academia Passo Livre',region:'Laranjeiras',x:700,y:1000,copy:'Uma recepção perto das casas amplia a vida fora do estágio. Malu conhece as aulas, mas quer diferenciar horário, pedido de vaga e confirmação.',budget:'Segunda base conceitual: recepção e quadro de horários; sem academia inteira.',flow:['Mapa da cidade','Recepção','Quadro / condições de acesso','Pedido de informação ou vaga'],links:[['academia','Agenda da academia'],['cenas-propostas','Experimentar a cena']]},
 {id:'comunitario',number:6,name:'Centro Comunitário Pontes',region:'Comunidade ao pé do morro',x:350,y:570,copy:'Entre as casas e a rua de acesso, o Centro Pontes participa da rotina de uma comunidade ficcional. Aline organiza oficinas; Bento usa a sala em outro horário. A posição residencial substitui o estudo anterior no Caju, sem criar um bairro real novo.',budget:'Proposta revista: rua/rampa de acesso, mesa e mural. Bairro técnico, POI e viagens ainda precisam ser validados; a sala tem oficinas e rotina próprias.',flow:['Mapa da cidade','Entrada / agenda do espaço','Sala compartilhada','Oficina social OU plantão de orientação'],links:[['voluntariado','Calendário de Aline'],['animais','Orientação de Bento']]}
];
const existing=[['republica',620,800,220],['predio_projeto',1960,585,300],['praca_campus',2130,690,220],['instituto',2390,520,270],['bandejao',2370,700,230],['casarao',1000,1090,330],['cafe_esquina',1225,1120,170],['orla',1440,1260,280],['aterro',1420,860,300],['torre_vertice',1180,600,270],['aceleradora',1590,470,320],['subestacao',1380,270,260],['casa_joice',420,1030,190]];
$('#sq-existing-buildings').innerHTML=existing.map(([id,x,y,w])=>`<img class="sq-existing-building" src="../../game/images/mapa/lugares/${id}.png" alt="" style="left:${x/25.6}%;top:${y/14.4}%;width:${w/25.6}%" loading="lazy">`).join('');
$('#sq-map-pins').innerHTML=places.map(p=>`<button type="button" class="sq-map-pin" data-place="${p.id}" style="left:${p.x/25.6}%;top:${p.y/14.4}%" aria-label="Proposta ${p.number}: ${esc(p.name)}, ${esc(p.region)}" aria-pressed="false">${p.number}</button>`).join('');
$('#sq-place-buttons').innerHTML=places.map(p=>`<button type="button" data-place="${p.id}" aria-pressed="false">${p.number}. ${esc(p.name)}</button>`).join('');
function selectPlace(id){const p=places.find(x=>x.id===id);if(!p)return;document.querySelectorAll('[data-place]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.place===id)));$('#sq-place-region').textContent=p.region+' · posição proposta';$('#sq-place-title').textContent=p.name;$('#sq-place-copy').textContent=p.copy;$('#sq-place-budget').textContent=p.budget;$('#sq-place-flow').innerHTML=p.flow.map(t=>`<li>${esc(t)}</li>`).join('');$('#sq-place-links').innerHTML=p.links.map(([target,label])=>`<a href="#${target}">${esc(label)}</a>`).join('');}
document.querySelectorAll('[data-place]').forEach(b=>b.addEventListener('click',()=>selectPlace(b.dataset.place)));selectPlace('galeria');

const people=[
 ['helena','Helena Duarte','Campus · optativa','Professora que desenha exemplos e admite quando a atividade cresceu demais. Complementa Daiana, que já é convidada.','Prova e mostra; roupa de aula primeiro, apresentação depois.'],
 ['nara','Nara','Centro · galeria','Ilustradora e autora de zines. Nem sempre a obra mais chamativa é a que ela quer usar para se apresentar.','Portfólio; pode participar do cineclube e da exposição.'],
 ['sergio','Sérgio','Centro · mesma galeria','Lojista de presentes e reparos. Lembra a história dos objetos, mas quer mostrar tudo na primeira página.','Catálogo; uma roupa de trabalho e expressões de conversa.'],
 ['malu','Malu','Laranjeiras · academia','Instrutor que adapta aulas e não quer promessas feitas sem conversar. Uma vaga pede confirmação.','Recepção, quadro e retorno; sem prescrição de exercício.'],
 ['aline','Aline','Comunidade ao pé do morro · centro comunitário','Coordenadora que prepara uma mesa acolhedora e às vezes promete antes de conferir quem pode ajudar.','Calendário de voluntariado; preparação e retorno.'],
 ['bento','Bento','Comunidade ao pé do morro · outro horário','Voluntário da ONG fictícia Pátio Animal. Quer despertar interesse sem prometer uma adoção imediata.','Página de apresentação; pessoa responsável permanece na conversa.']
];
$('#sq-new-cast').innerHTML=people.map(([id,name,place,copy,scope])=>`<figure class="sq-person"><a href="${art}npcs/${id}.png"><img src="${art}npcs/${id}.png" alt="Estudo conceitual de corpo inteiro de ${esc(name)}" width="1024" height="1536" loading="lazy"></a><figcaption><span class="sq-label sq-label-new">NPC proposto · não integrado</span><h3>${esc(name)}</h3><p class="sq-person-place">${esc(place)}</p><p>${esc(copy)}</p><p><strong>Produção inicial:</strong> ${esc(scope)}</p></figcaption></figure>`).join('');

const productions=[
 ['mostra','Mostra dos três minutos','Auditório da Aceleradora','Helena nova; Joice e colega da rota existentes','Cartões, bancada, créditos e duas montagens; bastidores se necessários.'],
 ['prova','Prova de consulta','Sala atual do campus','Helena nova; César/Bia/Kauã e Joice existentes','Folha, resumo e devolutiva. Biblioteca própria só depois.'],
 ['concurso','Concurso de Joice','Caderno e arco da mesma peça','Joice existente; pessoa que veste a peça a definir','Banca do Mercado, ajuste da peça e apresentação.'],
 ['feira','Feira das coisas que ainda servem','Praça e figurino de passeio','Joice existente','Mesa de feira e dois ou três objetos; destino de uma troca.'],
 ['jantar','Jantar para sete','Prédio da República','Colega de República existente; convidados opcionais','Cozinha, mesa, receita e panela com estado de empréstimo.'],
 ['cinema','O filme que termina antes da hora','Bairro Centro','Celina e Ademar como apoio; colega já conhecido','Foyer/projeção, cartaz e quatro ou cinco quadros do filme ficcional.'],
 ['varal','O varal depois da chuva','Parque do Aterro','Dora e Iara como apoio; Joice quando presente','Abrigo e duas montagens; etiquetas e obras autorizadas.'],
 ['fotografia','Campus pelo avesso','Cenários do campus','Joice existente','Três enquadramentos, legendas e mural com a série escolhida.'],
 ['favor-joice','Uma foto só minha','Orla e café','Joice existente; figurinos novos opcionais','Duas fotografias ficcionais e moldura; sem foto se descartada.'],
 ['portfolio','Uma vitrine, duas histórias','Base compartilhada da Galeria','Nara nova','Três obras, zine, amostra consentida e página do portfólio.'],
 ['catalogo','O catálogo que ficou grande demais','Mesma Galeria','Sérgio novo','Três produtos, etiquetas e catálogo com disponibilidade.'],
 ['academia','Tem lugar para mim nessa aula?','Bairro Laranjeiras','Malu novo','Recepção, quadro e cartão de pedido/confirmado.'],
 ['voluntariado','Sábado não tem gente infinita','Sala comunitária compartilhada','Aline nova','Três disponibilidades, calendário e arranjo da oficina.'],
 ['animais','Conhecer antes de levar','Mesma sala em outro horário','Bento novo','Foto autorizada, descrição revisada e cartão de contato; animal não é item.']
];
$('#sq-production-rows').innerHTML=productions.map(([id,title,reuse,cast,needed])=>`<tr><th scope="row"><a href="#${id}">${esc(title)}</a></th><td>${esc(reuse)}</td><td>${esc(cast)}</td><td>${esc(needed)}</td></tr>`).join('');

const scenes={
 galeria:{name:'Galeria Estação',file:'galeria',person:'nara',personName:'Nara',room:'Corredor e bancada',intro:'Nara trouxe uma ilustração e um zine. Nem tudo precisa aparecer na abertura do portfólio.',spots:[{id:'obra',label:'Obras e zine',x:15,y:52},{id:'caneta',label:'Bancada e empréstimo',x:82,y:61},{id:'retorno',label:'Saída e próxima visita',x:57,y:46}]},
 academia:{name:'Academia Passo Livre',file:'academia',person:'malu',personName:'Malu',room:'Recepção e quadro',intro:'O quadro anuncia uma aula, mas não diz se existe vaga. Malu quer separar informação de confirmação.',spots:[{id:'horarios',label:'Quadro de horários',x:11,y:54},{id:'cartao',label:'Cartão de pedido',x:26,y:61},{id:'acesso',label:'Entrada e acesso',x:61,y:45}]},
 comunitario:{name:'Centro Comunitário Pontes',file:'centro-comunitario',person:'aline',personName:'Aline',room:'Oficina social · horário proposto',intro:'Aline preparou a mesa antes de conferir as disponibilidades. O calendário precisa dizer o que foi combinado.',spots:[{id:'mural',label:'Mural de atividades',x:12,y:43},{id:'agenda',label:'Agenda sobre a mesa',x:26,y:69},{id:'plantao',label:'Outro horário, outra atividade',x:84,y:49}]}
};
let state={scene:'galeria',pen:'bag',returned:false,cover:'não escolhida',request:'não iniciado',community:'social'};
function feedback(text){$('#sq-demo-feedback').textContent=text;}
function bag(){$('#sq-scene-pen').hidden=state.scene!=='galeria'||state.pen==='bag';const copy=state.pen==='bag'?(state.returned?'Na mochila · devolvida':'Na mochila'):'Emprestada para Nara · fora da mochila';$('#sq-pen-state').textContent=copy;$('#sq-pen-state').closest('.sq-bag-item').classList.toggle('is-away',state.pen!=='bag');}
function actions(items){const holder=$('#sq-inspect-actions');holder.replaceChildren();items.forEach(([label,fn])=>{const b=document.createElement('button');b.type='button';b.textContent=label;b.addEventListener('click',fn);holder.append(b);});}
function inspectPingo(){document.querySelectorAll('[data-hotspot]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.hotspot==='pingo')));inspection('Pingo já tem casa.','Bento conta que Pingo vive com ele. Agora o cachorro prefere o canto perto da cadeira. É possível participar desse momento sem tocá-lo ou fotografá-lo.',[['Perguntar sobre a água',()=>feedback('Bento mostra a tigela que trouxe e combina cuidar dela. A conversa continua com Pingo no próprio espaço; nada é adicionado à mochila.')],['Pedir uma foto a Bento',()=>feedback('“Agora ele está descansando; podemos tentar em outro encontro”, responde Bento. Nenhuma foto foi feita ou guardada.')],['Deixar Pingo descansar',()=>feedback('Vocês baixam a voz e terminam a conversa perto do mural. A lembrança proposta é uma pausa respeitada, sem pontos ou prêmio.')]]);}
function inspection(title,text,buttons=[]){$('#sq-inspect-title').textContent=title;$('#sq-inspect-copy').textContent=text;actions(buttons);}
function selectScene(id){state.scene=id;const s=scenes[id];$('#sq-scene-bg').src=art+'cenarios/'+s.file+'.png';$('#sq-scene-bg').alt='Conceito de cenário: '+s.name;const person=id==='comunitario'&&state.community==='animal'?'bento':s.person;$('#sq-scene-dog').hidden=person!=='bento';const spots=person==='bento'?[...s.spots,{id:'pingo',label:'Pingo e seu espaço',x:87,y:81}]:s.spots;$('#sq-scene-person').src=art+'npcs/'+person+'.png';$('#sq-scene-person').alt='Estudo conceitual de '+(person==='bento'?'Bento':s.personName)+' composto sobre o cenário';$('#sq-scene-location').textContent=s.name+' · '+(person==='bento'?'plantão de orientação, outro horário':s.room);document.querySelectorAll('[data-scene]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.scene===id)));$('#sq-scene-hotspots').innerHTML=spots.map((h,i)=>`<button type="button" class="sq-hotspot" data-hotspot="${h.id}" style="left:${h.x}%;top:${h.y}%" aria-label="${i+1}. ${esc(h.label)}" aria-pressed="false">${i+1}</button>`).join('');$('#sq-hotspot-list').innerHTML=spots.map((h,i)=>`<button type="button" data-hotspot="${h.id}" aria-pressed="false">${i+1}. ${esc(h.label)}</button>`).join('');document.querySelectorAll('[data-hotspot]').forEach(b=>b.addEventListener('click',()=>inspect(b.dataset.hotspot)));inspection('Observe antes de decidir.',person==='bento'?'Bento atende neste espaço em outro horário. A sala continua sendo um ponto de orientação, não um abrigo aberto.':s.intro);bag();}
function inspect(id){if(id==='pingo'){inspectPingo();return;}document.querySelectorAll('[data-hotspot]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.hotspot===id)));if(state.scene==='galeria'){
 if(id==='obra')inspection('O que Nara quer mostrar primeiro?','A ilustração chama atenção; o zine conta melhor como ela trabalha. Ela aceita experimentar as duas aberturas, mantendo seu nome e a amostra autorizada.',[['Abrir a prévia com o zine',()=>{state.cover='zine';feedback('Prévia local: o zine abre a página. Nara continua escolhendo quanto da obra pode ser mostrado.');}],['Abrir a prévia com a ilustração',()=>{state.cover='ilustração';feedback('Prévia local: a ilustração abre a página; o zine entra como parte do processo. Nenhum arquivo é publicado.');}]]);
 if(id==='caneta')state.pen==='bag'?inspection('“Pode me emprestar por um instante?”','Nara quer escrever uma legenda. A caneta deste exemplo pertence ao protagonista; o empréstimo deve tirá-la da mochila até o retorno.',[['Emprestar a caneta para Nara',()=>{state.pen='nara';state.returned=false;bag();feedback('Caneta emprestada. Há um único item, agora com Nara.');inspect('retorno');}],['Ficar com a caneta',()=>feedback('Nara usa o próprio lápis. A caneta permanece na mochila, sem penalidade de amizade.')]]):inspection('A caneta está com Nara.','Ela não pode aparecer ao mesmo tempo na mochila. O próximo encontro pode mostrar a devolução.',[['Simular o retorno',()=>inspect('retorno')]]);
 if(id==='retorno')state.pen==='nara'?inspection('A mesma bancada, outro momento.','No retorno proposto, Nara aponta a legenda e oferece a mesma caneta de volta. Cumprir o combinado é diferente de apenas prometer.',[['Receber a caneta de volta',()=>{state.pen='bag';state.returned=true;bag();feedback('Devolução simulada: a caneta voltou para a mochila. A lembrança menciona a ajuda concreta.');inspection('O encontro deixou uma lembrança.','A caneta foi devolvida. A abertura do portfólio nesta prévia: '+state.cover+'. Nenhuma etapa do jogo foi executada.');}]]):inspection('Sair também faz parte da cena.','A próxima visita pode mostrar a legenda revisada. A caneta está com você; não existe devolução pendente.',[['Reler o combinado',()=>feedback('A lembrança desta prévia guarda a escolha de abertura: '+state.cover+'. Não registra uma publicação nem uma venda.')]]);
 }else if(state.scene==='academia'){
 if(id==='horarios')inspection('Horário não é vaga confirmada.','Malu confirma quando a aula acontece. O próximo passo pode ser só conversar ou registrar um pedido pendente.',[['Mostrar horários e contato',()=>{state.request='somente informação';feedback('A página informa os horários e como conversar com Malu. Nenhuma inscrição foi feita.');}],['Simular pedido de vaga',()=>{state.request='pendente';feedback('Pedido fictício: aguardando confirmação. O texto não promete uma vaga disponível.');}]]);
 if(id==='cartao')inspection('O cartão acompanha o combinado.','Estado nesta demonstração: '+state.request+'. Uma resposta da pessoa responsável precisa existir antes de escrever “confirmado”.',[['Voltar aos horários',()=>inspect('horarios')]]);
 if(id==='acesso')inspection('O que já foi conferido?','A página deve descrever entrada e condições conhecidas, além de oferecer contato para o que ainda precisa ser combinado. Não declarar acessibilidade completa só pela aparência da recepção.',[['Guardar uma dúvida para Malu',()=>feedback('Pergunta guardada apenas nesta prévia: quais condições de acesso ainda precisamos conferir juntos?')]]);
 }else if(state.community==='animal'){
 if(id==='plantao')inspection('Mesma sala, outra ocasião.','O plantão de Bento acontece em um horário diferente da oficina social. A troca abaixo compara duas composições de estudo.',[['Ver a oficina de Aline',()=>{state.community='social';selectScene('comunitario');feedback('Composição da oficina social. Nenhum relógio do jogo foi avançado.');}]]);
 else inspection(id==='mural'?'Conhecer antes de levar.':'Uma ficha não faz a adoção.','Bento usa foto autorizada e descrição revisada pela equipe. O próximo passo é uma conversa acompanhada; endereço de acolhimento e dados pessoais não entram na página.',[['Simular cartão de orientação',()=>feedback('Cartão de orientação fictício: conversar com a equipe. Não houve contato externo, doação ou adoção.')]]);
 }else{
 if(id==='mural')inspection('O que cabe neste sábado?','O mural parece cheio, mas duas pessoas ainda não confirmaram. Aline pode reduzir a oficina ou propor dois turnos consentidos.',[['Propor uma oficina menor',()=>feedback('Proposta local: menos atividades, com a disponibilidade já conhecida. Aline ainda precisa combinar com as pessoas.')],['Propor dois turnos',()=>feedback('Proposta local: dois turnos separados; vagas não confirmadas continuam marcadas como pendentes.')]]);
 if(id==='agenda')inspection('Preencher não é confirmar.','O calendário precisa preservar quem aceitou, quem ainda está pensando e o que cabe mudar. Não inscrever outra pessoa por ela.',[['Manter pendências visíveis',()=>feedback('Agenda de estudo: confirmado e pendente continuam distintos. Não foram enviados convites.')]]);
 if(id==='plantao')inspection('O espaço tem outra vida.','Bento usa a mesma sala para orientação sobre cuidado animal em outro horário. Aline não é substituída no meio do compromisso.',[['Ver o plantão de Bento',()=>{state.community='animal';selectScene('comunitario');feedback('Outra composição de estudo, em outro horário: Bento orienta interessados. Não é um abrigo aberto.');}]]);
 }}
$('#sq-scene-tabs').innerHTML=Object.entries(scenes).map(([id,s])=>`<button type="button" data-scene="${id}" aria-pressed="false">${esc(s.name)}</button>`).join('');document.querySelectorAll('[data-scene]').forEach(b=>b.addEventListener('click',()=>{selectScene(b.dataset.scene);feedback('Cenário de estudo selecionado. A mochila fictícia conserva seu estado até reiniciar.');}));$('#sq-demo-reset').addEventListener('click',()=>{state={scene:'galeria',pen:'bag',returned:false,cover:'não escolhida',request:'não iniciado',community:'social'};selectScene('galeria');feedback('Demonstração reiniciada. Caneta e bloco estão na mochila fictícia.');});selectScene('galeria');
document.querySelectorAll('[data-edge-tone]').forEach(b=>b.addEventListener('click',()=>{$('#sq-edge-grid').dataset.tone=b.dataset.edgeTone;document.querySelectorAll('[data-edge-tone]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));}));
function setCatName(value){const name=value.trim().replace(/\s+/g,' ').slice(0,24);consequenceCatName=name;$('#sq-cat-heading').textContent=name?'Vocês propõem: '+name:'Um apelido para escolher juntos.';$('#sq-cat-result').textContent=name?'Joice experimenta chamar por '+name+'. Nesta prévia, vocês combinam esse apelido; ele não muda quem cuida do gato.':'Vocês ainda não escolheram um apelido nesta prévia.';$('#sq-cat-input').value=name;$('#sq-cat-input').removeAttribute('aria-invalid');$('#sq-cat-error').textContent='';document.querySelectorAll('[data-cat-name]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.catName===name)));renderConsequencePreviews();}
function applyCatName(){if(!$('#sq-cat-input').value.trim()){$('#sq-cat-input').setAttribute('aria-invalid','true');$('#sq-cat-error').textContent='Escreva um apelido ou escolha uma sugestão. Você também pode deixar sem apelido.';$('#sq-cat-input').focus();return;}setCatName($('#sq-cat-input').value);}
document.querySelectorAll('[data-cat-name]').forEach(b=>b.addEventListener('click',()=>setCatName(b.dataset.catName)));$('#sq-cat-apply').addEventListener('click',applyCatName);$('#sq-cat-input').addEventListener('keydown',event=>{if(event.key==='Enter'&&!event.isComposing){event.preventDefault();applyCatName();}});$('#sq-cat-reset').addEventListener('click',()=>setCatName(''));renderConsequencePreviews();
})();
