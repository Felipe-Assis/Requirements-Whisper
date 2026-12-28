/* Onde a gente estava? */
(()=>{
const S=[{b:'casarao-manha',t:'Semana 3, segunda, 9h',r:'Startup · GranaGo',a:'Escrever a regra do gasto repetido',c:'Com a Tainá, no casarão',d:'Salvo por você em 22/12, 21:14'},{b:'casarao-tarde',t:'Semana 2, sexta, 15h',r:'Startup · GranaGo',a:'Tempo livre: faltavam 210 minutos',c:'No mapa, saindo do casarão',d:'Salvo por você em 20/12, 08:02'},{b:'compasso',t:'Semana 6, segunda, 9h',r:'Corporativo · Compasso',a:'Ensaiar o fechamento de chamados',c:'Com o Kauã, no escritório',d:'Salvo por você em 17/12, 23:40'}];
const mini=(b,w,h)=>`<span style="display:block;width:${w}px;height:${h}px;background:url(telas/f-${b}.webp) center/cover;flex:none"></span>`;
proto('volta',{
 estado:()=>({i:0,ab:'meus'}),
 telas:[
 {id:'hoje',nome:'Hoje',
  ve:'A tela Carregar de hoje, fotografada sem nenhum jogo salvo. Com jogos salvos, cada quadro mostra uma miniatura, a data e às vezes a semana concluída.',
  faz:'Tenta lembrar pela imagem e pela data qual era a partida.',
  r:s=>`<div class="t" style="background-image:url(telas/h-carregar.webp)"></div>`},
 {id:'lista',nome:'Cada partida diz onde parou',
  ve:'Uma lista em vez de quadros. A partida marcada abre à direita com a semana, o assunto e com quem você estava.',
  faz:'Passa pelas partidas com as setas ou o mouse e continua. Os rápidos e os automáticos ficam em outra aba.',
  r:s=>{const x=S[s.i],au=s.ab==='auto';return sobre('casarao-manha',`<div class="pn" style="left:80px;top:40px;width:1760px;height:990px"><div class="lin"><p class="tt">Carregar</p><span class="fim lin">${bt('Minhas partidas','aba:meus',au?'':'on')}${bt('Rápidos e automáticos','aba:auto',au?'on':'')}</span></div><div class="lin" style="align-items:stretch;gap:36px;margin-top:30px">
   <div class="col" style="width:760px">${au?['Semana 2 concluída|21/12, 20:50','Semana 1 concluída|20/12, 07:31'].map(z=>`<div class="ca lin">${mini('casarao-noite',150,84)}<span><b>${z.split('|')[0]}</b><br><span class="dica">${z.split('|')[1]}</span></span></div>`).join('')+'<p class="dica">Um por semana concluída ou conquista. Escolhas não ocupam mais estes espaços.</p>':S.map((y,i)=>`<button type="button" data-a="ver:${i}" class="ca lin" style="${s.i===i?'outline:5px solid #99ccff;background:#26313c':''}">${mini(y.b,190,107)}<span><b>${y.t}</b><br><span class="dica" style="font-size:26px">${y.r}<br>${y.d.replace('Salvo por você em ','')}</span></span></button>`).join('')+'<div class="ca dica" style="border:2px dashed #4a5763;background:none">Espaço vazio</div>'}</div>
   ${au?'':`<div class="doc gr" style="padding:0">${mini(x.b,'100%',360).replace('100%px','100%')}<div style="padding:28px 34px"><h5>${x.t}</h5>${x.r}<br>${x.c}<hr><span style="font-size:28px">Faltava fazer</span><br><b>${x.a}</b><br><br><span style="font-size:26px">${x.d}</span></div></div>`}</div><div class="lin" style="position:absolute;left:48px;right:48px;bottom:36px">${bt('Voltar','')}<span class="fim lin">${au?'':bt('Apagar…','')+bt('Continuar esta partida','ir:recado','pri')}</span></div></div>`)}},
 {id:'recado',nome:'Um colega retoma o assunto',
  ve:'Se passaram três dias ou mais, alguém da rota diz uma fala antes de a cena seguir. A frase da Tainá já existe na agenda do jogo.',
  faz:'Lê e continua, ou pula. Não gasta tempo nem energia.',
  r:s=>cena('casarao-manha',{hora:'09:00',en:9,p:per('taina',780,880)},`<div class="doc" style="position:absolute;left:110px;top:120px;width:600px;padding:22px 28px;font-size:25px"><b>Onde você parou</b><hr>Semana 3, segunda, 9h<br>A Bia teve um almoço lançado duas vezes.</div>`+fala('Tainá','Essa semana, aquele gasto repetido vai parar no quadro. Vamos escrever o que o app tem que fazer.')+`<div style="position:absolute;right:90px;bottom:60px">${bt('Continuar','','pri')}</div>`)},
 {id:'antigo',nome:'Partida salva antes da mudança',
  ve:'Um salvamento antigo não tem esses dados. A tela mostra só o que sabe, sem inventar.',
  faz:'Carrega normalmente. Na próxima vez que salvar, a partida ganha o resumo.',
  r:s=>sobre('casarao-manha',`<div class="pn" style="left:460px;top:120px;width:1000px;height:800px;padding:0"><div>${mini('casarao-tarde',1000,470)}</div><div style="padding:30px 44px"><p class="tt" style="font-size:36px">Partida de 12/12, 19:22</p><p style="margin:14px 0 26px">Salva numa versão anterior do jogo. O resumo aparece depois que você salvar de novo.</p>${bt('Continuar esta partida','','pri')}</div></div>`)}
 ],
 acoes:{ver:(s,i)=>{s.i=+i},aba:(s,a)=>{s.ab=a}}})})();
