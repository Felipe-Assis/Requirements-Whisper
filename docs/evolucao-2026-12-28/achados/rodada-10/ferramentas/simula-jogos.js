/* Joga Frescobol e Xô, Pombo! sozinho, muitas vezes, para calibrar os níveis.
   uso: node simula-jogos.js [partidas por jogador, padrão 300]
   Os robôs só enxergam o que a tela mostra, com atraso, erro de mira e mão de velocidade limitada. Não são gente: os números servem para acertar a curva. */
const path=require('path');require(path.join(__dirname,'../../../prototipos/jogos10.js'));
const {frescobol:F,pombo:P}=globalThis.J10,N=+process.argv[2]||300,DT=1/60;
const acaso=s=>{let z=s*7919%2147483646+1;const u=()=>(z=z*16807%2147483647)/2147483647;return{u,g:()=>Math.sqrt(-2*Math.log(u()))*Math.cos(6.28318*u())}};
/* erro: pixels. atraso: segundos até reagir. mao: pixels por segundo. forte: chance de bater forte. */
const FR={ruim:{erro:50,atraso:.5,mao:420,distrai:.12,forte:0},medio:{erro:27,atraso:.33,mao:620,distrai:.09,forte:.12},bom:{erro:12,atraso:.22,mao:900,distrai:.05,forte:.55}};
const jogaF=(q,modo,par,s)=>{const J=F.novo({modo,par},s),r=acaso(s+5),R=FR[q];let b=null,mira=306,x=306,quando=0,n=0,t=0,armou=0,erro=0;
 while(J.fase!=='fim'&&n++<60000){t+=DT;const e={x:null,dir:0,acao:n===1};
  if(J.bola!==b){b=J.bola;if(b&&b.para==='voce'){quando=t+R.atraso;armou=0;erro=r.g()*R.erro*(r.u()<R.distrai?2.6:1)}}
  if(b&&b.para==='voce'&&t>=quando){mira=b.alvo+erro*(1-.35*Math.min(1,b.p))-b.cur*.25*(1-b.p)*(R.erro/27);quando=t+R.atraso*.7;if(!armou&&modo==='tempo'){armou=1;if(r.u()<R.forte&&!J.arma)e.acao=1}}
  x+=Math.max(-R.mao*DT,Math.min(R.mao*DT,mira-x));e.x=x;
  if(modo==='calma'&&b&&b.para==='voce'&&b.p>=1){const d=b.x+r.g()*R.erro*.45;for(let i=0;i<90;i++)F.passo(J,{x:d,dir:0,acao:false},DT);F.passo(J,{x:d,dir:0,acao:true},DT);x=d;mira=d;continue}
  F.passo(J,e,DT);J.ev.length=0}
 return J};
const PO={ruim:{erro:26,atraso:.6,mao:330,mergulho:0,desvia:0,livre:0,tol:40},medio:{erro:14,atraso:.38,mao:520,mergulho:.6,desvia:.4,livre:.6,tol:26},bom:{erro:6,atraso:.2,mao:850,mergulho:1,desvia:.9,livre:1,tol:15}};
const jogaP=(q,modo,_,s)=>{const J=P.novo({modo},s),r=acaso(s+5),R=PO[q];let x=306,mira=306,quando=0,n=0,t=0,viu=0;
 while(J.fase!=='fim'&&n++<200000){t+=DT;if(t>=quando){quando=t+R.atraso*(.7+.6*r.u());
   const v=(24+6*Math.min(J.onda,9))*J.dir*(modo==='calma'?.6:1),op=J.pombos.filter(p=>p.x>-30&&p.x<642).map(p=>{const vx=p.est==='voa'?p.vx:p.est==='desce'?(p.xa-p.x0)/1.6:v,mx=p.x+vx*(752-p.y)/900;return{mx,d:Math.abs(mx-x)-((p.est==='desce'||p.est==='volta')&&r.u()<R.mergulho?600:0)}});
   if(J.chefe)op.push({mx:J.chefe.x+J.chefe.d*85*.6*(modo==='calma'?.5:1),d:J.chefe.abre&&r.u()<R.livre?500:120});
   op.sort((a,b)=>a.d-b.d);viu=op.length;if(viu)mira=op[0].mx+r.g()*R.erro;
   const c=J.caro.find(c=>c.y>420&&Math.abs(c.x-x)<34);if(c&&r.u()<R.desvia)mira=c.x+(c.x>306?-70:70)}
  /* No Sem pressa a tela marca o pombo que vai levar a água, e só para o lugar onde o borrifador está. Quem joga com cuidado
     desliza de um lado para o outro da mira, cada vez mais longe, até a marca aparecer. Se não aparece, volta para onde estava e borrifa, que é o que faz o mundo andar. A mão anda como nas outras jogadas. */
  if(modo==='calma'&&R.livre&&J.fase==='jogo'&&!J.jatos.length&&J.jan<=0&&J.esp<=0&&r.u()<R.livre){const vai=a=>{let m=0;while(Math.abs(a-x)>1e-6&&m++<600){x+=Math.max(-R.mao*DT,Math.min(R.mao*DT,a-x));P.passo(J,{x,dir:0,acao:false},DT)}while(Math.abs(J.x-x)>1e-6&&m++<600)P.passo(J,{x,dir:0,acao:false},DT)};
   const marca=()=>{const a=P.preve(J,J.x);return a&&['molhou','chefe','chefeFoi'].includes(a[0])},l=[...Array(29)].map((_,i)=>46+i*18.5).sort((a,b)=>Math.abs(a-mira)-Math.abs(b-mira));
   const x0=x;let achou=false;for(const a of l){vai(a);if(achou=marca())break}
   if(achou)mira=x;else vai(x0);P.passo(J,{x,dir:0,acao:true},DT);J.ev.length=0;continue}
  x+=Math.max(-R.mao*DT,Math.min(R.mao*DT,mira-x));
  P.passo(J,{x,dir:0,acao:n===1,segura:modo==='calma'&&!viu||viu&&Math.abs(mira-x)<R.tol},DT);J.ev.length=0}
 return J};
/* Quem nunca viu o jogo: varre a tela de um lado para o outro apertando sem parar. */
const varre=s=>{const J=P.novo({modo:'tempo'},s);let n=0;while(J.fase!=='fim'&&n++<20000){P.passo(J,{x:306+230*Math.sin(n*DT*1.1+s),dir:0,acao:n===1,segura:true},DT);J.ev.length=0}return J};
const med=(a,p=.5)=>a.slice().sort((x,y)=>x-y)[Math.floor((a.length-1)*p)];
const nivel=(NIV,v)=>NIV.reduce((n,x,i)=>v>=x[0]?i+1:n,1);
/* Rodada que não chegou ao fim não entra na conta. Uma que seja já é defeito, e o programa termina com erro. */
let travadas=0;
const linha=(rot,G,todas)=>{const js=todas.filter(j=>j.fase==='fim'),tr=todas.length-js.length;if(tr){travadas+=tr;console.log(rot,'TRAVADAS',tr);if(!js.length)return}const p=js.map(j=>j.pts),nv=p.map(v=>nivel(G.NIV,v)),pc=k=>Math.round(nv.filter(x=>x>=k).length/nv.length*100)+'%';
 console.log(rot.padEnd(30),String(med(p,.1)).padStart(5),String(med(p)).padStart(6),String(med(p,.9)).padStart(6),'  nível',med(nv),'  chega ao 2/3/4/5:',[2,3,4,5].map(pc).join(' '),'  dura',Math.round(med(js.map(j=>j.t))),'s',
  js[0].jogo==='pombo'?`mesa ${med(js.map(j=>j.onda))} limpas ${med(js.map(j=>j.limpas))} levadas ${med(js.map(j=>j.perdas))} devolvidas ${med(js.map(j=>j.devolvidos))} mira ${Math.round(100*med(js.map(j=>j.molhou/Math.max(1,j.tiros))))}% chega ao Síndico ${Math.round(100*js.filter(j=>j.onda>=4).length/js.length)}%`:`trocas ${med(js.map(j=>j.trocas))} seguidas ${med(js.map(j=>j.maior))} quedas ${med(js.map(j=>j.quedas))} na medida ${Math.round(100*med(js.map(j=>j.medida/Math.max(1,j.trocas))))}%`)};
const t0=Date.now();console.log(`${N} partidas por linha. Colunas: 10% piores, mediana, 10% melhores.`);
for(const modo of['tempo','calma'])for(const q of['ruim','medio','bom'])for(const par of['lia','guto','danilo'])linha(`frescobol ${modo} ${q} ${par}`,F,Array.from({length:N},(_,i)=>jogaF(q,modo,par,i+1)));
for(const modo of['tempo','calma'])for(const q of['ruim','medio','bom'])linha(`pombo ${modo} ${q}`,P,Array.from({length:N},(_,i)=>jogaP(q,modo,0,i+1)));
/* O Pingo: um toque para abrir e mais nada. Tem de dar 10 sempre, porque é o número dele na lista. */
const pingo=s=>{const J=P.novo({modo:'tempo'},s);let n=0;while(J.fase!=='fim'&&n++<20000){P.passo(J,{x:null,dir:0,acao:n===1,segura:false},1/120);J.ev.length=0}return J.pts};
const pg=[...new Set(Array.from({length:1000},(_,i)=>pingo(i+1)))];console.log('Pingo, um toque e largou, em 1000 sementes:',pg.join(', '));if(pg.join()!=='10')process.exitCode=1;
linha('pombo tempo só varre',P,Array.from({length:N},(_,i)=>varre(i+1)));
/* A mesma semente com a mesma entrada dá a mesma partida. É o que o porte em Python precisa repetir. */
const a=jogaF('medio','tempo','guto',42),b=jogaF('medio','tempo','guto',42),c=jogaP('medio','tempo',0,42),d=jogaP('medio','tempo',0,42);
console.log('rodadas que não terminaram:',travadas);if(travadas)process.exitCode=1;
console.log('mesma semente, mesmo resultado:',a.pts===b.pts&&a.t===b.t&&c.pts===d.pts&&c.z===d.z,' tempo total',((Date.now()-t0)/1000).toFixed(1),'s');
