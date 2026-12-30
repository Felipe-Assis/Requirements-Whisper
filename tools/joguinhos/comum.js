/* O que os três jogos dividem: cantos arredondados para esticar, bico do balão, pedacinhos e os ícones do app. */
[4,8,12,14,16,18,20,24,26,30,46].forEach(r=>IM('r'+r,2*r+4,2*r+4,g=>{A.rr(g,-r-2,-r-2,2*r+4,2*r+4,r);g.fillStyle='#fff';g.fill()}));
IM('quadrado',12,12,g=>{g.fillStyle='#fff';g.fillRect(-5,-3.5,10,7)});
IM('disco',24,24,g=>disco(g,10,'#fff'));
/* Bico para baixo, com a ponta em (10, 9): cobre a linha de baixo do balão. */
[['azul','#1f2a44'],['cafe','#3a2219']].forEach(([n,c])=>IM('bico-'+n,40,32,g=>{g.lineJoin='round';g.beginPath();g.moveTo(-11,-7);g.lineTo(10,9);g.lineTo(11,-7);g.fillStyle='#fff';g.fill();g.strokeStyle=c;g.lineWidth=5;g.stroke();g.fillRect(-9,-14,18,8)}));
['louca','frescobol','pombo'].forEach(k=>CENA('icone-'+k,g=>A.icone(g,k),120,120));
SOM('sino2',.7,()=>A.sino(2));SOM('sino3',.7,()=>A.sino(3));
/* A moldura do celular tapa os cantos do que está embaixo. Os fundos são os dos protótipos. */
CENA('moldura',g=>{g.translate(3,3);const c=(x,y,w,h,r)=>g.roundRect(x,y,w,h,r);g.beginPath();c(-3,-3,646,1042,61);c(14,14,612,1008,46);g.fillStyle='#5b6070';g.fill('evenodd');g.beginPath();c(0,0,640,1036,58);c(14,14,612,1008,46);g.fillStyle='#0b0c12';g.fill('evenodd')},646,1042);
CENA('fundo-frescobol',g=>{g.fillStyle='#efe6d2';g.fillRect(0,0,1920,1080);g.fillStyle='#d9ccb0';const p=new Path2D('M-40 20Q-20-6 0 20T40 20 80 20 120 20 160 20 200 20V60Q180 34 160 60T120 60 80 60 40 60 0 60-40 60Z');for(let y=0;y<1080;y+=80)for(let x=0;x<1920;x+=160){g.save();g.beginPath();g.rect(x,y,160,80);g.clip();g.translate(x,y);g.fill(p);g.restore()}},1920,1080,1);
CENA('fundo-pombo',g=>{g.fillStyle='#2a6249';g.fillRect(0,0,1920,1080);for(let y=0;y<1080;y+=96)for(let x=0;x<1920;x+=96){g.save();g.translate(x,y);g.fillStyle='#2f6d51';g.fillRect(2,2,92,92);g.beginPath();g.moveTo(48,18);g.lineTo(78,48);g.lineTo(48,78);g.lineTo(18,48);g.closePath();g.strokeStyle='#3a7a5d';g.lineWidth=5;g.stroke();g.restore()}},1920,1080,1);
/* Ícones brancos, tingidos na hora. Mesmos traços do protótipo, num quadro de 24. */
[['som','M4 9.5v5h4l5 4v-13l-5 4zM16.5 9c1.5 1.5 1.5 4.5 0 6M19 6.5c3 3 3 8 0 11',1],['mudo','M4 9.5v5h4l5 4v-13l-5 4zM17 9.5l5 5M22 9.5l-5 5',1],['pausa','M6 5h4v14H6zM14 5h4v14h-4z'],['esq','M16 4.5v15L5 12z'],['dir','M8 4.5v15L19 12z']].forEach(([n,d,l])=>IM('i-'+n,56,56,g=>{g.scale(56/24,56/24);g.translate(-12,-12);const p=new Path2D(d);if(l){g.strokeStyle='#fff';g.lineWidth=2.6;g.lineCap=g.lineJoin='round';g.stroke(p)}else{g.fillStyle='#fff';g.fill(p)}}));
