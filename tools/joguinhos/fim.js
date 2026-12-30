/* Escreve as imagens e os sons na página, em base64, para o gera.py guardar. */
/* O relógio do navegador é virtual e corre sozinho: a batida segura a página enquanto o som, que roda à parte, não termina. */
const batida=setInterval(()=>{},20);
(async()=>{try{
 const poe=(cl,id,t,c)=>{const p=document.createElement('pre');p.className=cl;p.id=id;if(c)p.dataset.c=c;p.textContent=t;document.body.appendChild(p)};
 for(const [nome,w,h,des,k] of FILA_IM){const c=document.createElement('canvas');c.width=w*k;c.height=h*k;const g=c.getContext('2d');g.scale(k,k);des(g);poe('im',nome,c.toDataURL('image/png').split(',')[1])}
 for(const [nome,seg,toca,canais] of FILA_SOM){const c=new OfflineAudioContext(canais,Math.ceil(22050*seg),22050);c.resume=()=>{};A.som(c);L.som(c);toca();const b=await c.startRendering(),n=b.length,d=new Float32Array(n*canais);
  for(let k=0;k<canais;k++){const v=b.getChannelData(k);for(let i=0;i<n;i++)d[i*canais+k]=v[i]}
  const u=new Uint8Array(d.buffer);let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));poe('som',nome,btoa(s),canais)}
 clearInterval(batida);document.title='pronto'}catch(e){document.title=String(e&&e.stack||e).replace(/[<>]/g,' ').slice(0,400)}})();
