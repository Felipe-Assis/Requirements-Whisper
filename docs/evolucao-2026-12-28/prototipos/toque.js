/* Toque na palavra difícil. */
(()=>{
const W={deploy:['Deploy','Colocar uma versão nova do programa para as pessoas usarem.'],ci:['CI/CD','É um robô que junta e testa o código de todo mundo. Dá para ele preparar a versão também.']};
const m=(k,t,s)=>`<button type="button" data-a="abre:${k}" style="border-bottom:6px dotted #7DE2D1;${s.a===k?'background:#7DE2D1;color:#101820':''}">${t}</button>`;
proto('toque',{
 estado:()=>({a:null,l:[]}),
 telas:[
 {id:'fala',nome:'A palavra fica marcada',r0:1,
  ve:'Primeira reunião da Saúde. Os dois termos ganham um pontilhado. É um trecho da fala de hoje.',
  faz:'Toca na palavra, ou usa Tab e Enter. Quem já conhece só segue lendo.',
  r:s=>cena('reuniao',{hora:'14:10',en:9,p:per('lucas',1150,870)},(s.a?`<div class="doc" style="position:absolute;left:150px;top:330px;width:860px;padding:26px 32px"><span class="lin">${im('r-lucas','width:120px')}<span><b style="font-size:34px">${W[s.a][0]}</b><br>“${W[s.a][1]}”</span></span><div class="lin" style="margin-top:18px"><span class="m">✓ Guardada no notebook</span><span class="fim">${bt('Fechar (Esc)','fecha')}</span></div></div>`:'')+fala('Lucas',`Falando nisso, alguém já trabalhou com ${m('deploy','deploy',s)} automatizado? Queria testar umas integrações ${m('ci','CI/CD',s)}...`))},
 {id:'abre',nome:'A explicação aparece',ex:s=>{s.a='ci';s.l=['ci']},ve:'O próprio Lucas explica, em uma frase. A conversa fica parada esperando.',faz:'Lê e fecha com Esc. A palavra vai sozinha para o notebook.',r:s=>PROTO.toque.telas[0].r(s)},
 {id:'notebook',nome:'As palavras que você tocou',ex:s=>{s.l=['deploy','ci']},
  ve:'Ficam na aba Registros, num bloco separado. Não contam nos 8 registros nem valem ponto.',
  faz:'Relê quando precisar. Quem não quer as marcas desliga em Preferências, na página Texto.',
  r:s=>sobre('reuniao',note('Registros','ByeByeFumo · 1 de 8 registros · '+s.l.length+' palavras',`<p class="tt" style="margin-bottom:20px">Palavras que você tocou</p>${s.l.length?s.l.map(k=>`<div class="ca" style="margin-bottom:16px"><b>${W[k][0]}</b><br>${W[k][1]}<br><span class="dica">Lucas, na reunião da semana 1</span></div>`).join(''):'<div class="ca">Toque numa palavra pontilhada de uma fala para guardar aqui.</div>'}`))}
 ],
 acoes:{abre:(s,k)=>{s.a=s.a===k?null:k;if(!s.l.includes(k))s.l.push(k)},fecha:s=>{s.a=null}}})})();
