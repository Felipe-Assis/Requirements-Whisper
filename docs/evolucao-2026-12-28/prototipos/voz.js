/* Voz nas cenas importantes. Usa as amostras geradas na rodada 2. */
(()=>{
let som=null;const toca=(s,f)=>{som&&som.pause();if(s.lig==='nenhuma')return;som=new Audio('vozes/'+f+'.ogg');som.volume=s.vol/100;som.play().catch(()=>{})};
const T={bia:['Bia','st_estudante_0','Tipo assim: eu cancelei. Mas será que o app fez o que eu mandei? Prefiro olhar.'],taina:['Tainá','st_mentora_0','Ninguém perdeu nada aqui. Um pedido virou prioridade e o outro virou pergunta que a gente vai responder com calma.']};
const vz=(k)=>`<div class="voz"><button type="button" class="bt" style="min-height:58px;padding:8px 20px!important;font-size:27px" data-a="toca:${k}">↺ Repetir fala <span class="dica">R</span></button></div>`;
const seg=(s,k,l)=>`<div class="lin" style="gap:0">${l.map(([v,t])=>bt((s[k]===v?'✓ ':'')+t,`${k}:${v}`,s[k]===v?'on':'')).join('')}</div>`;
proto('voz',{
 estado:()=>({lig:'importantes',vol:80,esp:'sim'}),
 telas:[
 {id:'fala',nome:'A Bia fala',
  ve:'Uma amostra avulsa, na caixa de diálogo de hoje. A novidade é um botão, Repetir fala, que só aparece em falas com voz.',
  faz:'Toca em Repetir fala e escuta. No jogo, a voz começa sozinha com o texto.',
  r:s=>cena('casarao-manha',{hora:'14:10',en:8,p:per('bia',800,870)},fala('Bia',T.bia[2],s.lig==='nenhuma'?'':vz('bia')))},
 {id:'fala2',nome:'A Tainá fala',
  ve:'Outra amostra, de outra cena. Cada pessoa tem uma voz própria. No jogo, avançar corta a voz e passa à próxima, como já acontece com o texto.',
  faz:'Escuta e compara com a da Bia. As duas são amostras geradas no seu computador.',
  r:s=>cena('casarao-manha',{hora:'14:11',en:8,p:per('taina',760,880)},fala('Tainá',T.taina[2],s.lig==='nenhuma'?'':vz('taina')))},
 {id:'ajustes',nome:'Você controla em Preferências',
  ve:'A página Som. “Volume da voz” já existe hoje; as outras duas linhas são novas.',
  faz:'Liga, desliga, muda o volume e testa. O padrão proposto é voz só nas cenas importantes.',
  r:s=>sobre('casarao-manha',`<div class="pn" style="left:260px;top:80px;width:1400px;height:900px"><p class="tt">Preferências · Som</p><div class="col" style="gap:36px;margin-top:40px"><div><p class="sec">Voz das falas</p>${seg(s,'lig',[['importantes','Nas cenas importantes'],['nenhuma','Desligada']])}</div><div><p class="sec">Volume da voz: ${s.vol}</p><div class="lin"><input type="range" min="0" max="100" step="5" value="${s.vol}" data-i="vol" aria-label="Volume da voz" style="width:800px;height:40px;accent-color:#99ccff">${bt('Testar','toca:taina','',s.lig==='nenhuma')}</div></div><div><p class="sec">Quando o avanço automático estiver ligado</p>${seg(s,'esp',[['sim','Esperar a fala terminar'],['nao','Seguir pelo tempo do texto']])}</div></div><p class="dica" style="position:absolute;left:48px;bottom:44px;font-size:27px">Setas mudam, Enter confirma, Esc volta. O texto das falas continua sempre na tela.</p></div>`)},
 {id:'sem',nome:'Quando uma fala não tem voz',
  ve:'Falas que mudam conforme a partida, como as que dizem o seu nome, ficam só em texto. São 9 das 204 falas candidatas.',
  faz:'Lê normalmente. Não aparece aviso nem botão que não funciona.',
  r:s=>cena('casarao-tarde',{hora:'16:20',en:5,p:per('lorena',800,870)},fala('Lorena','Boa, Alex. Confere o total comigo?'))}
 ],
 acoes:{toca:(s,k)=>toca(s,T[k][1]),lig:(s,v)=>{s.lig=v;som&&som.pause()},esp:(s,v)=>{s.esp=v},vol:(s,v)=>{s.vol=+v;if(som)som.volume=v/100}}})})();
