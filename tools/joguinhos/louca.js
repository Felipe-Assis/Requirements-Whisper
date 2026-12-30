/* Cabe Mais Um. Peça com a base no centro da imagem, para girar em pé na pilha. */
{const {PC,JG,TR,CR,CO,MS,MT,peca,luva,rr}=L;const f8=(g,c,l=5)=>{g.fillStyle=c;g.fill();if(l){g.strokeStyle=TR;g.lineWidth=l;g.stroke()}};
const TAM={raso:[212,64],fundo:[182,96],tigela:[150,132],copo:[84,176],caneca:[156,152],panela:[356,176],pote:[164,144],tampa:[172,68],forma:[258,80]};
const TINGE=['raso','fundo','tigela','caneca'],VIRA=['caneca','panela'];
Object.keys(PC).forEach(k=>(TINGE.includes(k)?[null,'azul','ouro']:[null]).forEach(j=>(TINGE.includes(k)?[0,1,2]:[0]).forEach(c=>(VIRA.includes(k)?[1,-1]:[1]).forEach(f=>
 IM([k,j||'comum',c,f>0?'d':'e'].join('-'),TAM[k][0],TAM[k][1],g=>peca(g,k,c,f,null,j))))));
/* as caras, sem a peça: o centro da imagem é o centro do rosto */
[13,17].forEach(d=>['ok','feliz','medo'].forEach(e=>IM(`cara-${e}-${d}`,64,56,g=>{g.fillStyle=TR;g.strokeStyle=TR;g.lineWidth=4;g.lineCap='round';
 if(e==='feliz'){[-d,d].forEach(x=>{g.beginPath();g.arc(x,2,5,Math.PI,0);g.stroke()});g.beginPath();g.arc(0,5,7,.15,Math.PI-.15);g.stroke()}
 else if(e==='medo'){[-d,d].forEach(x=>{g.fillStyle='#fff';g.beginPath();g.arc(x,0,8,0,7);g.fill();g.stroke();g.fillStyle=TR;g.beginPath();g.arc(x,1,3,0,7);g.fill()});g.beginPath();g.ellipse(0,13,5,6,0,0,7);g.stroke()}
 else{[-d,d].forEach(x=>{g.beginPath();g.arc(x,0,4.5,0,7);g.fill()});g.beginPath();g.moveTo(-5,9);g.lineTo(5,9);g.stroke()}})));
[0,1].forEach(k=>IM('luva-'+k,144,536,g=>luva(g,0,0,0,k)));
/* O prédio em andares. Cada andar sai do próprio desenho do protótipo, com a câmera parada na altura dele. */
const andar=(n,de,ate,des,k=2)=>CENA(n,g=>{g.translate(120,0);des(g,a=>ate-a)},852,ate-de,k);
const L0=-120,R=852;
andar('cozinha',0,640,(g,Y)=>{g.fillStyle='#f7dcc0';g.fillRect(L0,Y(640),R,820);g.strokeStyle='#eac6a2';g.lineWidth=3;g.beginPath();for(let a=0;a<=640;a+=80){g.moveTo(L0,Y(a));g.lineTo(L0+R,Y(a))}for(let x=L0;x<W+120;x+=80){g.moveTo(x,Y(0));g.lineTo(x,Y(640))}g.stroke();
 rr(g,-40,Y(400),210,18,4);f8(g,'#8a5a3c');rr(g,30,Y(462),52,62,8);f8(g,MT);rr(g,100,Y(446),44,46,8);f8(g,CO);g.beginPath();g.arc(530,Y(470),50,0,7);f8(g,'#fff');g.beginPath();g.moveTo(530,Y(470));g.lineTo(530,Y(504));g.moveTo(530,Y(470));g.lineTo(552,Y(458));g.stroke()});
andar('vizinho',700,1270,(g,Y)=>{g.fillStyle='#e9a23b';g.fillRect(L0,Y(1270),R,570);g.fillStyle='#f2b85c';for(let x=L0;x<W+120;x+=80)g.fillRect(x,Y(1270),34,570);rr(g,50,Y(1160),110,90,4);f8(g,CR);g.fillStyle=MT;g.fillRect(64,Y(1146),82,62);
 rr(g,410,Y(860),260,120,24);f8(g,'#7a4a5e');g.fillStyle='#3a3340';g.beginPath();g.ellipse(490,Y(890),44,34,0,0,7);g.fill();g.beginPath();g.arc(470,Y(935),28,0,7);g.fill();g.beginPath();g.moveTo(446,Y(945));g.lineTo(450,Y(978));g.lineTo(468,Y(960));g.moveTo(494,Y(945));g.lineTo(490,Y(978));g.lineTo(474,Y(960));g.fill();
 [459,481].forEach(x=>{g.fillStyle='#ffe08a';g.beginPath();g.arc(x,Y(938),8,0,7);g.fill()})});
IM('pupila',12,12,g=>disco(g,4,'#000'));
andar('telhado',1326,1604,(g,Y)=>{rr(g,30,Y(1500),130,150,12);f8(g,'#3f7fb8');rr(g,20,Y(1520),150,26,8);f8(g,'#5a9bd3');g.lineWidth=5;g.strokeStyle=TR;g.beginPath();g.moveTo(520,Y(1330));g.lineTo(520,Y(1600));g.moveTo(480,Y(1560));g.lineTo(560,Y(1560));g.moveTo(490,Y(1580));g.lineTo(550,Y(1580));g.stroke()});
[['640','#c98f6b'],['1270','#a65f4d']].forEach(([n,c])=>{CENA(`laje-${n}`,g=>{g.fillStyle=c;g.strokeStyle=TR;g.lineWidth=5;g.fillRect(-10,5,R+20,60);g.strokeRect(-10,5,R+20,60)},R,70);
 [-1,1].forEach(s=>CENA(`laje-${n}-${s<0?'e':'d'}`,g=>{g.translate(s<0?0:-482,5);g.fillStyle=c;g.strokeStyle=TR;g.lineWidth=5;const z=[0,14,-10,8,0],x=s<0?130:490;g.beginPath();g.moveTo(s<0?-20:W+20,0);z.forEach((d,k)=>g.lineTo(x+d*s,k*15));g.lineTo(s<0?-20:W+20,60);g.closePath();g.fill();g.stroke()},s<0?150:130,70))});
IM('nuvem',240,176,g=>{g.fillStyle='#fff3e6e0';[[-50,10,44],[-4,-10,54],[50,10,44],[0,24,50]].forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill()})});
IM('lua',108,108,g=>disco(g,52,'#fff3c4'));
IM('pipa',80,108,g=>{g.beginPath();g.moveTo(0,-44);g.lineTo(34,0);g.lineTo(0,48);g.lineTo(-34,0);g.closePath();f8(g,CO,4)});
CENA('linha-pipa',g=>{g.translate(-460,0);g.strokeStyle='#fff3dc';g.lineWidth=2;g.beginPath();g.moveTo(460,0);g.quadraticCurveTo(500,140,W+60,310);g.stroke()},220,316);
CENA('estrelas',g=>{g.fillStyle='#fff8e0';for(let k=0;k<40;k++)g.fillRect((k*211)%W,1520-(k*137)%1500,k%3?3:5,k%3?3:5)},W,1530,1);
[['#ff9d6b','#ffd29a'],['#a0628f','#ff9d6b'],['#253a6b','#a0628f'],['#101b3d','#253a6b']].forEach(([a,b],i)=>CENA('ceu-'+i,g=>{const gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,a);gr.addColorStop(1,b);g.fillStyle=gr;g.fillRect(0,0,W,H)},W,H,.5));
CENA('balcao',g=>{g.fillStyle='#1d5560';g.fillRect(0,3,R,60);rr(g,-10,3,R+20,26,0);f8(g,CO)},R,60);
[0,1].forEach(q=>IM('quebra-'+q,32,32,g=>{g.strokeStyle=q?CO:'#b9d8d4';g.lineWidth=4;g.beginPath();g.arc(0,0,10,0,7);g.stroke();if(q){g.beginPath();g.moveTo(-9,-9);g.lineTo(9,9);g.moveTo(9,-9);g.lineTo(-9,9);g.stroke()}}));
IM('visita',28,64,g=>{g.fillStyle=CO;g.beginPath();g.arc(0,-12,10,0,7);g.fill();rr(g,-9,-2,18,18,6);g.fill()});
IM('porta',32,52,g=>{g.fillStyle='#8a5a3c';g.fillRect(-13,-22,26,44);g.fillStyle=MS;g.fillRect(7,-2,4,6)});
/* capa e fim: as pilhas paradas do protótipo, sem placar */
[['capa',6],['fim',9]].forEach(([n,q])=>CENA(n,g=>{const [J,t]=L.parado(q,1);if(n==='capa')t.cam=-60;L.desenha(g,J,t,{capa:1})}));
const {nota,tim,caco,campainha}=L;
for(let n=0;n<=10;n++)SOM('tim-'+n,.36,()=>tim(n));SOM('caco',.45,()=>caco());SOM('visita',1.45,()=>campainha());SOM('acabou',.52,()=>nota(180,.5,.16,'triangle'));SOM('troca',.18,()=>{nota(520,.08,.08);nota(700,.08,.08,'sine',.06)});
[0,1,2].forEach(i=>SOM('pousa-'+i,.15,()=>{nota(300-i*15,.12,.16,'triangle');nota(900,.05,.04)}));SOM('marco',.45,()=>[0,1,2].forEach(i=>nota(660*2**(i*4/12),.2,.08,'sine',i*.09)))}
