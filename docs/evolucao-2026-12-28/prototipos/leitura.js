/* Acertar precisa exigir leitura. */
(()=>{
const gente=per('lorena-pensa',880,870)+per('taina-pensa',1290,870);
const c=(h,p=gente)=>cena('casarao-tarde',{hora:'14:45',en:10,nb:3,p},h);
const regra=`<div class="doc" style="position:absolute;left:150px;top:120px;width:640px;padding:22px 28px"><b>RF05</b><br>Ao excluir um gasto, ele é removido da lista.</div>`;
proto('leitura',{
 estado:()=>({}),
 telas:[
 {id:'hoje',nome:'Hoje',
  ve:'A pergunta como está no jogo. A resposta certa é a primeira e a mais longa.',
  faz:'Clica na primeira sem ler e acerta. Isso funciona em 22 das 26 perguntas da Startup. Aqui, qualquer resposta leva à tela nova.',
  r:s=>c(fala('','Qual é o defeito do RF05?').replace('fala pen','fala')+menu([['Ausente: falta a confirmação, o cancelamento e o recálculo do total que combinamos com a Bia.','ir:depois'],['Redundante com o RF04, que fala de editar gasto.','ir:depois'],['Está completo e dá para testar.','ir:depois']],''))},
 {id:'depois',nome:'Com a proposta',
  ve:'A mesma pergunta, com a regra na tela e três respostas do mesmo tamanho. A certa está no meio.',
  faz:'Lê a regra e escolhe. Experimente errar.',
  r:s=>c(regra+fala('Lorena','Leia o RF05 aqui em cima. O que falta nele?')+menu([['Falta dizer em que tela fica o botão.','erra:Onde fica o botão a gente resolve no desenho da tela.'],['Falta dizer o que acontece ao cancelar.','ir:certo'],['Falta dizer como editar esse gasto.','erra:Editar já está no RF04, que é outra regra.']],''))},
 {id:'segunda',nome:'Quem erra ganha um caso',ex:s=>{s.m='Editar já está no RF04, que é outra regra.'},
  ve:'A Lorena responde ao seu engano e mostra uma situação concreta, com o aplicativo e a regra na tela.',
  faz:'Responde olhando a tela. Hoje, quem erra ouve uma explicação e segue por um único botão.',
  r:s=>c(cel('14:47',granago('Celular da Bia',GASTOS(),{perg:`<div class="perg"><b style="font-size:28px">Excluir este gasto?</b><span style="font-size:23px">Almoço, R$ 20,00</span><span class="bx" style="display:block">Excluir</span><span class="bx s" style="display:block;outline:6px solid #b8324a">Cancelar</span></div>`}),'left:130px;top:112px;height:612px')+regra.replace('left:150px;top:120px;width:640px','left:800px;top:120px;width:1040px')+fala('Lorena',(s.m||'')+' Olha só: a Bia tocou sem querer e cancelou. O que o RF05 manda fazer?')+`<div class="menu" style="left:800px;width:1040px">${[['Tirar o almoço da lista.','erra2:Ele fala de excluir. A Bia cancelou.'],['Manter o almoço na lista.','erra2:É o que a gente quer. Mas procura essa frase no RF05.'],['Ele não diz. Falta essa parte.','ir:certo']].map(o=>`<button type="button" ${alvo(o[1])}>${o[0]}</button>`).join('')}</div>`,'')},
 {id:'certo',nome:'O acerto explica o porquê',
  ve:'A regra na tela é completada na sua frente. A fala é a mesma para quem acertou de primeira ou com ajuda.',
  faz:'Vê o que a resposta mudou no documento.',
  r:s=>c(`<div class="doc" style="position:absolute;left:150px;top:120px;width:700px;padding:22px 28px"><b>RF05</b><br>Ao excluir um gasto, ele é removido da lista.<br><mark>O aplicativo pede confirmação. Se a pessoa confirmar, o gasto sai e o total é refeito. Se cancelar, nada muda.</mark></div>`+fala('Lorena','Isso. Agora dá para testar: cancela, e a lista tem que ficar igual.'))},
 {id:'outra',nome:'Outro exemplo: o lançamento',
  ve:'Pergunta da semana 8, reescrita. As três respostas falam de quando, para quem e o que medir.',
  faz:'Compara as três até o fim. As erradas também falam em 10%, então o número sozinho não entrega a resposta.',
  r:s=>cena('casarao-manha',{hora:'09:20',en:7,p:per('otavio',1240,890)},fala('Otávio',s.o||'Como você soltaria essa versão?')+menu([['Após aprovação, ativo para 10% e 100% no mesmo dia e meço os cadastros.','otavio:No mesmo dia não dá para ver a lista ficar lenta. E cadastro não mostra isso.'],['Antes da aprovação, ativo para 10%, 50% e 100% e meço falhas e abertura.','otavio:Aos poucos, sim. Mas sem aprovação, nem em 10%.'],['Após aprovação, ativo para 10%, 50% e 100% e meço falhas e abertura.','otavio:Isso. Se der errado nos 10%, a gente desliga cedo.']],''))}
 ],
 acoes:{erra:(s,m,ir)=>{s.m=m;ir('segunda')},erra2:(s,m)=>{s.m=m},otavio:(s,m)=>{s.o=m}}})})();
