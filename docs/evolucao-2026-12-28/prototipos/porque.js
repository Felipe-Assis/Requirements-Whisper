/* Por que terminou assim? */
(()=>{
const A=[['Entrega do projeto',18,30,['Semana 6: você entregou a exclusão de gastos com um teste pendente.','O que faltou: abrir a pergunta, cancelar e ver se o gasto ficou.'],'Teste os três casos antes de entregar.'],['Decisões',19,25,['Semana 2: você perguntou à Bia pelo episódio, de primeira.','Semana 3: completou a regra do cancelamento com ajuda da Lorena.'],'Leia a regra na tela antes de responder.'],['Amizades',11,15,['A Tainá e o Davi são as amizades mais altas.','Quem ficou mais distante foi o Vinícius.'],'Converse com quem você viu pouco.'],['Notebook',8,10,['Você guardou 6 dos 8 registros.'],'Complete os registros do notebook.']];
proto('porque',{
 estado:()=>({i:0}),
 telas:[
 {id:'hoje',nome:'Hoje: pontos e passos',
  ve:'Um resumo da tela atual: a letra, os pontos por área e três passos para melhorar. (Redesenho simplificado, números de exemplo.)',
  faz:'Entende onde faltou ponto, mas não o que na história levou a isso.',
  r:s=>sobre('quarto-noite',`<div class="doc" style="position:absolute;left:260px;top:80px;width:1400px;height:900px;padding:50px 60px"><div class="lin" style="gap:50px"><b style="font-size:150px;line-height:1">B</b><span><h5>62 de 100 pontos</h5>Exemplo com quatro das áreas da nota</span></div><hr>${A.map(a=>`<div class="lin" style="padding:14px 0">${a[0]}<b class="fim">${a[1]} de ${a[2]}</b></div>`).join('')}<hr><b>Três passos para a próxima letra</b><br>Teste os três casos antes de entregar.<br>Complete os registros do notebook.<br>Converse com quem você viu pouco.</div>`)},
 {id:'novo',nome:'Cada área abre os seus momentos',
  ve:'A mesma nota. Ao escolher uma área, a direita mostra os momentos que o jogo guardou sobre ela.',
  faz:'Passa pelas áreas. Só aparece o que o jogo registrou; se não há registro, a área diz isso.',
  r:s=>sobre('quarto-noite',`<div class="doc" style="position:absolute;left:120px;top:80px;width:1680px;height:900px;padding:44px 50px"><div class="lin" style="gap:40px"><b style="font-size:110px;line-height:1">B</b><span><h5>62 de 100 pontos</h5>Exemplo com quatro das áreas da nota</span></div><hr><div class="lin" style="align-items:stretch;gap:36px"><div class="col" style="width:640px">${A.map((a,i)=>`<button type="button" class="frase ${s.i===i?'on':''}" style="margin:0" data-a="area:${i}"><span class="lin">${a[0]}<b class="fim">${a[1]} de ${a[2]}</b></span><span style="display:block;height:10px;background:#d8d2c2;margin-top:10px"><span style="display:block;height:10px;width:${a[1]/a[2]*100}%;background:#293b43"></span></span></button>`).join('')}</div><div class="gr"><b style="font-size:32px">${A[s.i][0]}</b>${A[s.i][3].map(x=>`<p style="margin-top:18px;border-left:6px solid #a58b42;padding-left:20px">${x}</p>`).join('')}<div style="background:#e9e3d1;padding:20px 24px;margin-top:40px"><b>Para a próxima partida</b><br>${A[s.i][4]}</div></div></div></div>`)}
 ],acoes:{area:(s,i)=>{s.i=+i}}})})();
