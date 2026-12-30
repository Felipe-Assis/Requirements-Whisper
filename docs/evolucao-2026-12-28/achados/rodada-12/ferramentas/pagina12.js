const mn=document.querySelector('.navm'),mq=matchMedia('(max-width:1000px)');if(mq.matches)mn.open=false;
mq.addEventListener('change',()=>{mn.open=!mq.matches});mn.addEventListener('click',e=>{if(mq.matches&&e.target.closest('a'))mn.open=false});
// Troca a imagem no mesmo lugar.
document.querySelectorAll('.troca').forEach(t=>{const im=[...t.querySelectorAll('img')],bt=[...t.querySelectorAll('button')];
  bt.forEach((b,i)=>b.addEventListener('click',()=>{im.forEach((x,j)=>x.hidden=i!==j);bt.forEach((x,j)=>x.setAttribute('aria-pressed',i===j))}))});
// Um som por vez.
const som=new Audio();let toca=null;const solta=()=>{som.pause();if(toca){toca.setAttribute('aria-pressed','false');toca=null}};
som.addEventListener('ended',solta);
document.addEventListener('click',e=>{const b=e.target.closest('[data-ouve]');if(!b)return;const era=toca;solta();if(era===b)return;toca=b;b.setAttribute('aria-pressed','true');som.src=b.dataset.ouve;som.play().catch(()=>{if(toca===b)solta()})});
const K='evolucao-r12';let M={};try{M=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
const V=[...document.querySelectorAll('.voto')],R=document.getElementById('respostas');
const junta=()=>{R.value=V.map(f=>{const m=M[f.dataset.v]||{};return '- '+f.dataset.t+': '+((m.l||[]).join(', ')||'sem resposta')+(m.c&&m.c.trim()?'. '+m.c.trim():'')}).join('\n')};
V.forEach(f=>{const k=f.dataset.v,m=M[k]||{},t=f.querySelector('textarea');t.value=m.c||'';f.querySelectorAll('input').forEach(i=>{i.checked=(m.l||[]).includes(i.value)});
  f.addEventListener('input',()=>{M[k]={l:[...f.querySelectorAll('input:checked')].map(i=>i.value),c:t.value};try{localStorage.setItem(K,JSON.stringify(M))}catch(e){}junta()})});junta();
document.getElementById('copiar').addEventListener('click',async e=>{let ok=false;try{await navigator.clipboard.writeText(R.value);ok=true}catch(x){R.select();ok=document.execCommand('copy')}e.target.textContent=ok?'Copiado':'Selecionado: use Ctrl+C'});
