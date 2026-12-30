/* Frescobol. A pessoa é montada na hora com corpo, cabeça, pernas, braços e raquete. */
{const {FC,GEN,cheio,rr,membro,mist}=A,T=FC.tr;
/* Quatro pessoas que o protótipo não desenhou, com o mesmo traço. Cores tiradas dos retratos do jogo. */
Object.assign(GEN,{favor_lia:{pele:'#e6a873',cab:'#4a3326',cam:'#a83a32',cal:'#4d4d5a',c:'liso'},favor_guto:{pele:'#a5673a',cab:'#4a3f38',cam:'#eda22d',cal:'#4d4d5a',c:'curto'},
 copa_danilo:{pele:'#a5653f',cab:'#4d4442',cam:'#b4452f',cal:'#3f4a63',c:'cachos'},joice:{pele:'#e3a877',cab:'#26242b',cam:'#54505e',cal:'#4d4d5a',c:'liso'}});
const GENTE={npc_roommate:'rafa',developer_management:'robert',developer_ai:'lucas',st_estudante:'bia',st_ceo:'vinicius',co_qualidade:'ingrid',co_dev:'kaua',favor_lia:'favor_lia',favor_guto:'favor_guto',copa_danilo:'copa_danilo',joice:'joice'};
const bolas=(g,c,l,w=5)=>l.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);cheio(g,c,T,w)});
const ATRAS={joice:g=>bolas(g,GEN.joice.cab,[[-30,-12,14],[30,-12,14],[-36,8,14],[36,8,14],[-35,28,13],[35,28,13],[-20,-28,14],[20,-28,14],[0,-34,14]]),
 favor_lia:g=>bolas(g,GEN.favor_lia.cab,[[-29,20,9],[-31,33,8.5],[-31,45,7.5],[-31,56,6]],4)};
const FRENTE={favor_guto:g=>{g.strokeStyle=T;g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(-8,9);g.quadraticCurveTo(0,5,8,9);g.stroke()},
 joice:g=>[-29,29].forEach(x=>{g.beginPath();g.arc(x,16,5,0,7);g.strokeStyle='#d9dde2';g.lineWidth=3;g.stroke()}),favor_lia:g=>[-29,29].forEach(x=>{g.beginPath();g.arc(x,16,4,0,7);cheio(g,'#ffc94d',T,2)})};
const ROUPA={favor_lia:g=>{g.fillStyle='#e9dcc6';g.fillRect(-17,-92,34,40);g.fillRect(-17,-112,5,24);g.fillRect(12,-112,5,24)},favor_guto:g=>{g.fillStyle='#5b3a22';[-101,-89,-77,-66].forEach(y=>g.fillRect(-26,y,52,3))},
 copa_danilo:g=>{g.strokeStyle='#4d4d5a';g.lineWidth=7;g.beginPath();g.moveTo(10,-114);g.lineTo(26,-78);g.stroke()},joice:g=>{g.fillStyle='#5a3c36';g.fillRect(-9,-112,18,52);g.strokeStyle='#e8e8ee';g.lineWidth=2;g.beginPath();g.arc(0,-108,9,.3,Math.PI-.3);g.stroke()}};
Object.entries(GENTE).forEach(([cid,k])=>{const q=GEN[k];
 /* corpo: o centro da imagem fica 74 px acima dos pés */
 IM('corpo-'+cid,84,124,g=>{g.translate(0,74);g.beginPath();g.moveTo(-24,-66);g.lineTo(24,-66);g.lineTo(28,-32);g.lineTo(4,-32);g.lineTo(0,-44);g.lineTo(-4,-32);g.lineTo(-28,-32);g.closePath();cheio(g,q.cal,T,5);
  rr(g,-26,-112,52,52,[16,16,6,6]);cheio(g,q.cam,T,5);if(ROUPA[k]){g.save();rr(g,-24,-110,48,48,[14,14,4,4]);g.clip();ROUPA[k](g);g.restore()}else A.roupa(g,k)});
 /* olhos à parte: seguem a bola */
 [['ok',{ox:900}],['riso',{riso:1}],['susto',{susto:1,ox:900}]].forEach(([n,o])=>IM(`cabeca-${cid}-${n}`,k==='joice'?112:92,k==='joice'||k==='favor_lia'?136:112,g=>{ATRAS[k]&&ATRAS[k](g);A.cabeca(g,k,o);FRENTE[k]&&FRENTE[k](g)}));
 IM('perna-'+cid,40,68,g=>membro(g,[1,-19.5,-1,19.5],13,q.pele,T));
 IM('solto-'+cid,56,68,g=>membro(g,[11,-18,-11,-6,-5,20],11,q.pele,T));
 /* braço da raquete, com o ombro no centro da imagem */
 IM('braco-'+cid,96,152,g=>membro(g,[0,0,10,8,15,58],11,q.pele,T))});
IM('olho',12,14,g=>{g.beginPath();g.ellipse(0,0,3.6,4.6,0,0,7);g.fillStyle=T;g.fill()});
IM('sombra-gente',84,24,g=>{g.fillStyle='#8a5a2b3d';g.beginPath();g.ellipse(0,0,38,9,0,0,7);g.fill()});
IM('raquete',72,104,g=>A.raquete(g,0,0,25,0));
[['1','#e2a458'],['3','#5aa9e6'],['5','#ffc94d']].forEach(([n,c])=>IM('minha-raquete-'+n,136,216,g=>A.raquete(g,0,0,A.F.MEIA,0,c,{mira:1,ach:.92})));
/* você, de costas. O centro da imagem é (x + 4, 836) */
IM('voce',160,136,g=>{g.translate(-4,-836);const x=0,pele='#bf8152';g.fillStyle='#4a3a5a40';g.beginPath();g.ellipse(x+4,846,70,14,0,0,7);g.fill();rr(g,x-44,834,96,60,[28,28,0,0]);cheio(g,'#8fd9c4',T,5);
 g.beginPath();g.ellipse(x+4,816,29,31,0,0,7);cheio(g,pele,T,5);g.beginPath();g.moveTo(x-27,822);g.quadraticCurveTo(x-30,780,x+4,780);g.quadraticCurveTo(x+38,780,x+35,822);g.quadraticCurveTo(x+4,834,x-27,822);cheio(g,'#ffc94d',T,5);g.beginPath();g.ellipse(x+4,822,12,6,0,Math.PI,0);cheio(g,pele,T,3)});
IM('voce-solto',72,76,g=>membro(g,[-11,-17,11,-5,3,17],15,'#bf8152',T));
IM('voce-braco',112,136,g=>membro(g,[0,0,-16,-14,2,-41],14,'#bf8152',T));
IM('agua-pe',168,48,g=>{g.lineCap='round';[[13,'#1f2a4455'],[8,'#ffffff']].forEach(([w,c])=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.ellipse(0,-8,74,15,0,0,Math.PI);g.stroke()})});
[0,1,2,3].forEach(f=>IM('raios-'+f,196,188,g=>{for(let i=0;i<9;i++){const a=Math.PI+i*Math.PI/8,r=A.F.MEIA+12,z=10+Math.sin(f*1.571+i)*6;[[T,11],['#ffc94d',5]].forEach(([c,w])=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(Math.cos(a)*r,Math.sin(a)*r*.95);g.lineTo(Math.cos(a)*(r+z),Math.sin(a)*(r+z)*.95);g.stroke()})}}));
IM('bola',48,48,g=>A.bolaF(g,0,0,18,0));
IM('sombra-bola',40,16,g=>{g.fillStyle='#7a4a1c50';g.beginPath();g.ellipse(0,0,17,6,0,0,7);g.fill()});
IM('sombra-caida',44,18,g=>{g.fillStyle='#8a5a2b44';g.beginPath();g.ellipse(0,0,20,7,0,0,7);g.fill()});
IM('alvo',60,60,g=>{g.setLineDash([9,9]);g.strokeStyle=T;g.lineWidth=4;g.beginPath();g.ellipse(0,0,26,26,0,0,7);g.stroke()});
IM('efeito',68,68,g=>{g.strokeStyle='#7b4fc9';g.lineWidth=4;g.beginPath();g.arc(0,0,28,0,4);g.stroke()});
[['f','#ffc94d'],['c','#7b4fc9'],['n','#fff6e0']].forEach(([n,c])=>IM('rastro-'+n,36,36,g=>disco(g,16,c)));
IM('vento',84,24,g=>{g.strokeStyle='#fffdf2';g.lineWidth=5;g.lineCap='round';g.beginPath();g.moveTo(-35,4);g.quadraticCurveTo(-1,-5,35,4);g.stroke()});
/* quem atravessa: z é a passada. Origem nos pés; o centro da imagem fica 46 (cão), 70 (boia) e 72 (mate) px acima */
IM('sombra-cao',100,20,g=>{g.fillStyle='#8a5a2b3d';g.beginPath();g.ellipse(0,0,46,8,0,0,7);g.fill()});
/* caramelo() já põe a sombra: aqui ela sai, para o pulo não a levar junto */
const semSombra=g=>new Proxy(g,{get:(o,k)=>typeof o[k]==='function'?o[k].bind(o):o[k],set:(o,k,v)=>{o[k]=v==='#8a5a2b3d'?'#0000':v;return true}});
const cao=(n,seno,pulo)=>IM(n,148,112,g=>{const s=Math.sin;Math.sin=()=>seno;g.translate(0,38);A.caramelo(semSombra(g),0,0,1,0,pulo);Math.sin=s});
[-1,-.5,0,.5,1].forEach((s,i)=>cao('cao-'+i,s,0));cao('cao-pulo',0,.01);
[-1,-.5,0,.5,1].forEach((z,i)=>{IM('menino-'+i,128,176,g=>{g.translate(0,70);g.scale(.72,.72);A.pessoa(g,'menino',{passo:z,raq:0,riso:1,livre:[-24,-100,-46,-130,-38,-164]});membro(g,[24,-100,46,-130,38,-164],11,GEN.menino.pele,T)});
 IM('mate-'+i,168,176,g=>{const s=Math.sin;Math.sin=()=>z;g.translate(0,72);A.mate(g,0,0,1,1,0);Math.sin=s})});
/* a boia sozinha: o centro fica .72 × 176 px acima dos pés do menino */
IM('boia',100,48,g=>{g.scale(.72,.72);g.scale(1,.42);g.beginPath();g.arc(0,0,58,0,7);g.arc(0,0,26,0,7,true);cheio(g,'#fff',T,8);for(let i=0;i<4;i++){g.beginPath();g.arc(0,0,55,i*1.571+.2,i*1.571+.95);g.arc(0,0,30,i*1.571+.95,i*1.571+.2,true);cheio(g,FC.cor)}});
IM('solzinho',48,48,g=>{disco(g,12,FC.ouro);g.strokeStyle=FC.ouro;g.lineWidth=3;for(let i=0;i<8;i++){g.beginPath();g.moveTo(Math.cos(i*.785)*16,Math.sin(i*.785)*16);g.lineTo(Math.cos(i*.785)*21,Math.sin(i*.785)*21);g.stroke()}});
/* A praia em camadas. As cores do protótipo andam em linha reta com a hora, então duas imagens misturadas dão a cor exata. */
const parte=(des,x,y)=>g=>{g.translate(-x,-y);des(g)};
const ceu=(n,a,b)=>CENA('ceu-'+n,g=>{const gr=g.createLinearGradient(0,0,0,102);gr.addColorStop(0,a);gr.addColorStop(1,b);g.fillStyle=gr;g.fillRect(0,0,W,106)},W,106,1);
ceu(0,'#8fd3e8','#ffe9b8');ceu(1,'#ff9a6b','#ffd08a');ceu(2,'#4b3f86','#ff8a6b');
[['0','#fff3b0'],['1','#ff6b3d']].forEach(([n,c])=>IM('sol-'+n,68,68,g=>disco(g,30.6,c)));
const cidade=(n,f)=>CENA('cidade-'+n,parte(g=>{const hz=206,k=1;g.beginPath();g.moveTo(-10,hz);g.quadraticCurveTo(20,hz-88,84,hz-84);g.quadraticCurveTo(140,hz-80,168,hz-30);g.quadraticCurveTo(230,hz-52,270,hz);cheio(g,mist('#4f9b76','#3a3a6b',f),T,4);
 [[176,44,52],[222,36,72],[260,54,44],[316,40,80],[358,50,58],[410,60,38],[472,44,66],[518,38,50],[558,60,74]].forEach(([x,w,h],i)=>{rr(g,x,hz-h*k,w,h*k+2,[4,4,0,0]);cheio(g,mist(['#fbe3c4','#f2c9a8','#e8e2d0'][i%3],['#6b5a8e','#5a4d86','#7a6596'][i%3],f*.85),T,4);for(let y=hz-h*k+12;y<hz-12;y+=16)for(let c=x+9;c<x+w-8;c+=13){g.fillStyle=f>.45&&(c*7+y*3|0)%5<2?'#ffe08a':mist('#8fb6c4','#3f3a6b',f);g.fillRect(c,y,6,8)}})},0,104),W,104);
cidade('a',0);cidade('b',.45);cidade('c',.4501);cidade('d',1);
/* O chão vai do calçadão até a faixa de controles; o mar entra por cima. */
const chao=(n,f)=>CENA('chao-'+n,parte(g=>{const m=g.fillRect.bind(g);A.praia(g,f,0,{mar:2000})},0,204),W,648);
chao(0,.35);chao(1,1);
const mar=(n,c)=>CENA('mar-'+n,g=>{g.translate(0,-790);const m=824;g.beginPath();g.moveTo(-10,m+10);for(let x=0;x<=W+20;x+=68)g.quadraticCurveTo(x+17,m-10,x+34,m+6),g.quadraticCurveTo(x+51,m+20,x+68,m+8);g.lineTo(W+20,H+80);g.lineTo(-10,H+80);g.closePath();cheio(g,c,'#ffffff',10)},W,170);
mar(0,'#5cc6c0');mar(1,mist('#5cc6c0','#5a5fa6',.8));
/* A capa sem a dupla: a pessoa escolhida entra por cima. O papel é o fundo das listas. */
CENA('capa',g=>{const nada=new Proxy({},{get:(_,k)=>k==='measureText'?g.measureText.bind(g):()=>{},set:()=>true});const p=g.save.bind(g);A.semGente=1;const fn=A.capaF;let pula=0;
 /* a primeira pessoa da capa fica entre translate(172,578) e o restore seguinte */
 const px=new Proxy(g,{get:(o,k)=>{const v=o[k];if(typeof v!=='function')return v;return(...a)=>{if(k==='translate'&&a[0]===172&&a[1]===578){pula=1;return}if(pula){if(k==='save')pula++;if(k==='restore'){pula--;if(!pula)return o.restore()}return k==='measureText'?v.apply(o,a):undefined}return v.apply(o,a)}},set:(o,k,v)=>{o[k]=v;return true}});fn(px,'rafa')});
CENA('papel',g=>A.praia(g,.6,0,{ce:0,hz:150,limpa:1,mar:940}));
/* sons: os mesmos do protótipo, já prontos */
const {nota,chiado,toc}=A;
SOM('comeca',.15,()=>nota(520,.1,.08));SOM('par',.12,()=>toc(.86,0));SOM('par-forte',.12,()=>toc(.86,1));SOM('bate',.12,()=>toc(1.1,0));SOM('bate-forte',.12,()=>toc(1.1,1));
[1,2,3,4,5,6,7,8].forEach(c=>SOM('medida-'+c,.2,()=>nota(700*2**(c/12),.16,.06)));
SOM('caiu',.3,()=>{chiado(.22,.25,500,.8);nota(190,.25,.1,'triangle',.02,120)});SOM('vento',.95,()=>chiado(.9,.14,700,.7));SOM('mare',1.25,()=>chiado(1.2,.16,420,.6));
SOM('cao',.3,()=>{nota(300,.08,.12,'square',0,180);nota(320,.08,.12,'square',.16,190)});SOM('vem',.15,()=>nota(620,.12,.07,'sine',0,760));
SOM('arma',.1,()=>nota(560,.07,.07,'triangle'));SOM('desarma',.1,()=>nota(420,.07,.07,'triangle'));SOM('longe',.12,()=>nota(240,.1,.07,'triangle'))}
