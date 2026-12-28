/* O curta do seu estágio. O movimento aqui é feito em camadas, sem vídeo gerado. */
(()=>{
const M={exposicao:['A exposição na chuva','chuva'],equipe:['A despedida da equipe','papel'],jantar:['O jantar na República','luz']};
const mov={papel:[...Array(26)].map((_,i)=>`<i class="conf" style="left:${(i*137)%1950}px;background:${['#ffd45e','#e05fd0','#8dd694','#5bc0eb'][i%4]};animation-delay:${-(i*.83)%9}s;animation-duration:${6+i%5}s"></i>`).join(''),chuva:'<b class="jan" style="clip-path:polygon(34.38% 19.78%,57.81% 19.78%,55.00% 26.67%,54.25% 47.78%,56.56% 52.22%,57.00% 59.44%,35.00% 59.44%,34.69% 35.56%,32.81% 35.56%,32.50% 25.33%,34.38% 22.22%)"><i class="chu"></i><i class="chu b"></i></b><b class="jan" style="clip-path:polygon(67.81% 19.78%,77.00% 19.78%,77.00% 35.00%,74.38% 35.33%,74.38% 59.44%,67.81% 59.44%,69.88% 47.78%,69.38% 35.56%,68.12% 27.78%)"><i class="chu"></i><i class="chu b"></i></b><b class="jan" style="clip-path:polygon(80.75% 20.89%,86.25% 20.89%,86.25% 34.67%,80.75% 34.67%)"><i class="chu"></i><i class="chu b"></i></b><b class="jan" style="clip-path:polygon(91.56% 11.67%,100.00% 5.00%,100.00% 66.67%,92.19% 54.44%,92.19% 34.44%,91.56% 34.44%)"><i class="chu"></i><i class="chu b"></i></b>',luz:'<i class="luz"></i>'};
const quadro=(k)=>`<div class="t" style="background:#05080b"><div class="${s0.mov?'anda':''}" style="position:absolute;inset:-20px -36px;background:url(telas/f-${k}.webp) center/100% 100%">${s0.mov?mov[M[k][1]]:''}</div><div style="position:absolute;left:0;right:0;bottom:0;height:130px;background:#000;display:flex;align-items:center;padding:0 80px"><span style="font-size:32px">${M[k][0]}</span><span class="fim lin">${bt(s0.mov?'Parar o movimento':'Ligar o movimento','mov')}${bt('Próxima lembrança','prox','pri')}</span></div></div>`;
let s0={mov:true};
proto('curta',{leva:['e','mov'],
 estado:()=>({e:[],n:0,mov:true}),
 telas:[
 {id:'escolhe',nome:'Você escolhe três lembranças',ex:s=>{if(!s.e.length)s.e=['exposicao','equipe','jantar']},
  ve:'O mural do quarto, no epílogo, num exemplo da Startup. Só entram ilustrações que você viu na sua partida.',
  faz:'Escolhe até três, na ordem em que quer rever.',
  r:s=>sobre('quarto-noite',`<div class="pn" style="left:110px;top:90px;width:1700px;height:860px"><p class="tt">Que lembranças você leva?</p><p class="dica" style="margin:8px 0 30px">Escolha na ordem. ${s.e.length} de 3.</p><div class="lin" style="align-items:stretch;gap:24px">${Object.keys(M).map(k=>`<button type="button" class="gr" data-a="esc:${k}" style="background:#efe6d2;color:#202d33;padding:16px 16px 22px;font-size:26px;${s.e.includes(k)?'outline:7px solid #99ccff':''}"><span style="display:block;height:300px;background:url(telas/f-${k}.webp) center/cover;margin-bottom:14px"></span>${s.e.includes(k)?`<b>${s.e.indexOf(k)+1}. </b>`:''}${M[k][0]}</button>`).join('')}</div><div class="lin" style="position:absolute;left:48px;right:48px;bottom:40px">${bt('Agora não','')}<span class="fim">${bt('Assistir','toca','pri',!s.e.length)}</span></div></div>`)},
 {id:'filme',nome:'As ilustrações se mexem',ex:s=>{if(!s.e.length)s.e=['exposicao','equipe','jantar']},
  ve:'No jogo, cada lembrança avança sozinha em uns oito segundos. Aqui a chuva lá fora, o papel picado e a luz são camadas por cima do desenho, e a câmera anda devagar.',
  faz:'Assiste, avança ou para o movimento. Compare com o movimento desligado: é a ilustração parada, como hoje.',
  r:s=>{s0=s;return quadro(s.e[s.n]||'exposicao')}},
 {id:'fim',nome:'Fica guardado',ex:s=>{if(!s.e.length)s.e=['exposicao','equipe','jantar']},
  ve:'Uma tela final com as imagens que você escolheu. O curta pode ser revisto no Álbum de finais, que já existe no jogo.',
  faz:'Volta ao quarto e apaga a luz.',
  r:s=>sobre('quarto-noite',`<div style="position:absolute;left:210px;top:230px;width:1500px;background:#efe6d2;color:#202d33;padding:44px"><div class="lin">${(s.e.length?s.e:Object.keys(M)).map(k=>`<span class="gr" style="height:270px;background:url(telas/f-${k}.webp) center/cover"></span>`).join('')}</div><p style="font-size:44px;font-weight:700;margin:26px 0 4px">Seu estágio na GranaGo</p>Oito semanas. Guardado no Álbum de finais.</div>`)}
 ],
 acoes:{esc:(s,k)=>{s.e=s.e.includes(k)?s.e.filter(x=>x!==k):[...s.e,k]},toca:(s,v,ir)=>{s.n=0;ir('filme')},prox:(s,v,ir)=>{if(s.n<s.e.length-1)s.n++;else ir('fim')},mov:s=>{s.mov=!s.mov}}})})();
