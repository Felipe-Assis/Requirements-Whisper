/* Xô, Pombo! Cada pombo sai pronto, por posição de asa. As pupilas são coladas à parte, porque seguem o borrifador. */
{const {PCOR,PENA,cheio,rr,pombo,sindico,pao,coisa,peca,borrifador,padaria,seta,P}=A,T=PCOR.tr,LARG=108,ALT=100;
const ave=(n,l,o)=>IM(n,LARG,ALT,g=>pombo(g,l,{ox:900,...o}));
[0,1,2].forEach(l=>{ave(`p${l}-fila-0`,l,{asa:0,pe:-3});ave(`p${l}-fila-1`,l,{asa:.45,pe:3});ave(`p${l}-aviso-0`,l,{asa:1,pe:-3,bravo:1});ave(`p${l}-aviso-1`,l,{asa:1,pe:3,bravo:1});
 [0,1,2,3,4,5].forEach(i=>{ave(`p${l}-voa-${i}`,l,{asa:.5+i*.1,pe:-3,bravo:1});ave(`p${l}-desce-${i}`,l,{asa:.5+i*.1,pe:-3,bravo:1,abre:1});
  ave(`p${l}-vai-${i}`,l,{asa:.4+i*.1});ave(`p${l}-molhado-${i}`,l,{asa:.4+i*.1,molhado:1,t:i*.067})})});
IM('pupila',12,12,g=>{g.beginPath();g.arc(0,0,2.6,0,7);g.fillStyle=T;g.fill()});
IM('sindico-0',176,192,g=>sindico(g,0,0,{abre:0},null));IM('sindico-1',176,240,g=>sindico(g,0,0,{abre:1},null));
/* pão: um dígito por pedaço, 1 inteiro e 0 levado */
for(let k=0;k<16;k++){const m=[8,4,2,1].map(b=>k&b?1:0);IM('pao-'+m.join(''),136,76,g=>pao(g,0,0,m))}
IM('peca-pao',44,40,g=>peca(g,'pao',0,0,1));['colher','chave','oculos','acucar'].forEach(t=>IM('peca-'+t,80,56,g=>coisa(g,t)));
IM('prato',104,34,g=>{g.beginPath();g.ellipse(0,0,46,11,0,0,7);cheio(g,'#ffffff',T,4)});
IM('prato-vazio',104,34,g=>{g.beginPath();g.ellipse(0,0,46,11,0,0,7);g.setLineDash([8,8]);g.strokeStyle=T;g.lineWidth=4;g.stroke()});
[['1',PCOR.verde],['3','#e0634c'],['5','#ffc94d']].forEach(([n,c])=>[0,1].forEach(p=>IM(`borrifador-${n}-${p}`,80,196,g=>borrifador(g,0,0,c,{p}))));
IM('caroco-no-bico',32,72,g=>{g.strokeStyle=T;g.lineWidth=4;g.beginPath();g.ellipse(0,-14,9,11,.4,0,7);cheio(g,'#7d9b3a',T,4)});
IM('caroco',32,40,g=>{g.beginPath();g.ellipse(0,0,8,12,0,0,7);cheio(g,'#7d9b3a',T,4)});
IM('jato',40,88,g=>{g.fillStyle='#4aaede';g.strokeStyle='#1d5f86';g.lineWidth=3;[[0,0,8],[-7,16,5],[7,20,5],[0,32,4]].forEach(([a,b,r])=>{g.beginPath();g.arc(a,b,r,0,7);g.fill();g.stroke()})});
IM('exclama',44,44,g=>{g.beginPath();g.arc(0,0,17,0,7);cheio(g,'#fff',T,4);A.txt(g,'!',0,10,28,PCOR.tom)});
IM('de-lado',80,80,g=>{g.beginPath();g.moveTo(-20,-30);g.lineTo(26,0);g.lineTo(-20,30);g.closePath();cheio(g,PCOR.ouro,T,6)});
IM('seta',60,68,g=>seta(g,0,-19,19));
/* linhas de pontos: uma régua de oito e um ponto solto, para não colar um por um */
const ponto=(g,y)=>{g.fillStyle='#fff';g.beginPath();g.ellipse(0,y,6,7,0,0,7);g.fill();g.fillStyle=PCOR.tom;g.beginPath();g.ellipse(0,y,3,4,0,0,7);g.fill()},gota=(g,y)=>{g.lineCap='round';g.strokeStyle='#2f7fb0';g.lineWidth=5;g.beginPath();g.moveTo(0,y-2.5);g.lineTo(0,y+2.5);g.stroke()};
IM('pontos-8',16,148,g=>{for(let i=0;i<8;i++)ponto(g,(i-3.5)*18)});IM('pontos-1',16,18,g=>ponto(g,0));
IM('mira-8',12,148,g=>{for(let i=0;i<8;i++)gota(g,(i-3.5)*18)});IM('mira-1',12,18,g=>gota(g,0));
[20,36].forEach(r=>IM('quer-'+r,2*r+16,2*r+16,g=>[[12,'#fff'],[6,PCOR.tom]].forEach(([l,c])=>{g.strokeStyle=c;g.lineWidth=l;g.beginPath();g.arc(0,0,r,0,7);g.stroke()})));
[46,80].forEach(r=>IM('na-mira-'+r,2*r+16,2*r+16,g=>[[11,'#fff'],[5,'#1d5f86']].forEach(([l,c])=>{g.lineCap='round';g.strokeStyle=c;g.lineWidth=l;[0,1,2,3].forEach(i=>{g.beginPath();g.arc(0,0,r,i*1.571+.35,i*1.571+1.2);g.stroke()})})));
[1,2,3].forEach(n=>CENA('xicara-'+n,g=>{g.translate(-216,0);g.strokeStyle=PCOR.creme;g.lineWidth=5;g.beginPath();g.arc(258,44,9,-1.4,1.4);g.stroke();rr(g,222,28,36,30,[3,3,14,14]);cheio(g,PCOR.creme);g.fillStyle='#6b3f22';g.fillRect(225,31,30,6);
 for(let i=0;i<n;i++){g.strokeStyle='#ffffffcc';g.lineWidth=3;g.beginPath();g.moveTo(230+i*10,24);g.quadraticCurveTo(225+i*10,18,230+i*10,13);g.quadraticCurveTo(235+i*10,8,230+i*10,3);g.stroke()}},56,64));
CENA('padaria',g=>padaria(g));CENA('capa',g=>A.capaP(g));CENA('papel',g=>padaria(g,{y0:0,mesa:930}));
const {nota,chiado,arrulho,lado,TOM,ladoCol}=A;
SOM('jato',.16,()=>chiado(.13,.2,3200,.8,'highpass'));SOM('sindico-chega',.36,()=>arrulho(.6));SOM('sindico',.36,()=>arrulho(.7));SOM('aviso',.36,()=>arrulho(.85));[0,1,2,3].forEach(i=>SOM('molhou-'+i,.36,()=>arrulho(1.2+i*.13)));
SOM('mesa',.15,()=>nota(520,.12,.07));SOM('pegou',.15,()=>nota(210,.12,.13,'square',0,120));SOM('levou',.22,()=>nota(150,.2,.1,'triangle',0,90));SOM('entupiu',.32,()=>nota(160,.3,.12,'sawtooth',0,90));SOM('guarda',.08,()=>nota(1200,.06,.06,'triangle'));
/* Ouvir as colunas: a altura e o lado dizem a coluna. O jogo enfileira estes três toques, com silêncio no meio. */
[1,2,3,4,5,6,7].forEach(k=>{const f=TOM[k-1],p=ladoCol(k);SOM('voce-'+k,.24,()=>[0,.13].forEach(d=>lado(f,.09,.16,p,d,'triangle')),2);SOM('coluna-'+k,.22,()=>lado(f,.2,.12,p,0),2);SOM('perto-'+k,.78,()=>lado(f,.75,.17,p,0),2);SOM('mira-'+k,.1,()=>lado(880,.08,.09,p,0),2)})}
