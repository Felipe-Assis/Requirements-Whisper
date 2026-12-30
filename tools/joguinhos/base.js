/* Recorta as peças. IM desenha com a origem no centro da imagem; CENA, com a origem no canto e o tamanho do celular. */
const FILA_IM=[],FILA_SOM=[],W=612,H=1008;
const IM=(nome,w,h,des,k=2)=>FILA_IM.push([nome,w,h,g=>{g.translate(w/2,h/2);des(g)},k]);
const CENA=(nome,des,w=W,h=H,k=2)=>FILA_IM.push([nome,w,h,des,k]);
const SOM=(nome,seg,toca,canais=1)=>FILA_SOM.push([nome,seg,toca,canais]);
const disco=(g,r,c)=>{g.beginPath();g.arc(0,0,r,0,7);g.fillStyle=c;g.fill()};
