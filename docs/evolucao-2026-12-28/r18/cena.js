const $=(s,p=document)=>p.querySelector(s),calmo=matchMedia("(prefers-reduced-motion:reduce)").matches;let som=true;
const A={mar:new Audio("r18/mar.ogg"),alarme:new Audio("r18/alarme.ogg"),passo:new Audio("r18/passo.wav")};A.mar.loop=true;A.mar.volume=.55;A.alarme.volume=.3;A.passo.volume=.8;
const toca=n=>{if(!som)return;A[n].currentTime=0;A[n].play().catch(()=>{})},para=n=>A[n].pause();
// QR de mentira: desenho parecido, que nenhum celular lê.
const qr=(()=>{let s="",r=7;const f=(x,y,w,c)=>s+=`<rect x="${x}" y="${y}" width="${w}" height="${w}" fill="${c}"/>`;for(let y=0;y<21;y++)for(let x=0;x<21;x++){r=(r*73+41)%997;if(r%2&&!((x<8&&y<8)||(x>12&&y<8)||(x<8&&y>12)))f(x,y,1.02,"#26302e")}for(const[x,y]of[[0,0],[14,0],[0,14]]){f(x,y,7,"#26302e");f(x+1,y+1,5,"#fdf8ea");f(x+2,y+2,3,"#26302e")}return`<svg class="qr" viewBox="0 0 21 21" aria-hidden="true">${s}</svg>`})();
const PAPEL=`<div class="folha"><strong>Escala da louça</strong>${qr}Aponte o celular</div>`,LISTA=`<div class="folha amarela"><div class="mao">detergente<br>esponja<br>pão</div></div>`;
const FONE=`<div class="fone"><strong>Escala da louça</strong><div>Hoje<br><b>Ninguém cadastrado</b></div><div>Pessoas cadastradas<br><span class="n">1</span> (você)</div><small>Trabalho de Engenharia de Software<br>Ciência da Computação, 5º período<br>Universidade da Guanabara<br>Nota 9,5</small></div>`;
const CONTAS=`<div class="contas"><table><tr><th>Sua parte</th><th>R$ 780</th></tr><tr><td>Janeiro</td><td>pago</td></tr><tr><td>Fevereiro</td><td>separado</td></tr><tr><td>Março</td><td class="lap">?</td></tr></table></div>`;
const MOT=[["Pagar a minha parte da casa","Preciso da bolsa para pagar a minha parte da casa.","Você procura um jeito mais bonito de dizer. Não acha, e deixa assim."],
["Medo de me formar sem experiência","Tenho medo de me formar sem nunca ter trabalhado na área.","Você troca “medo” por “preocupação”. Lê de novo e volta para “medo”."],
["Fazer uma coisa que alguém use","Quero fazer uma coisa que alguém use de verdade.","Você conta da escala da louça. Com a nota e com a lista de compras."],
["Curiosidade","Quero saber quem decide que o ônibus chega em 3 minutos durante vinte.","Saem quatro linhas sobre o aplicativo do ônibus. Você corta três."],
["Conhecer gente","Passei o semestre programando sem falar com ninguém. Quero uma equipe.","Você confere se ficou parecendo pedido de amizade. Ficou um pouco. Vai assim mesmo."],
["Ajudar alguém","Quero que o meu trabalho ajude alguém.","Antes estava “a sociedade”. Você troca por “alguém”, e parece mais verdade."]];
const R="Rafa",FORM=t=>`<div class="form"><b>Por que você quer este estágio?</b><em>${t}</em></div>`;
function Cena(id){const P=$(id),c=$(".cam",P),v=$(".veu",P),l=$(".lugar",P),x=$(".extra",P),b=$(".caixa",P),E={i:0,passos:[],S:null,vez:0};
const cam=([X,Y,z]=[.5,.5,1],t)=>{c.style.transitionDuration=(calmo?0:t??3)+"s";const w=P.clientWidth,h=P.clientHeight;const f=(p,n)=>Math.min(0,Math.max(n-n*z,n/2-p*n*z));c.style.transform=`translate(${f(X,w)}px,${f(Y,h)}px) scale(${z})`};
const fundo=async o=>{if(o.mar){const k=document.createElement("canvas");k.setAttribute("aria-hidden","true");c.replaceChildren(k);E.S&&(E.S.anda=false);E.S=marLiga(k,o.mar,{parado:calmo,noite:o.noite});if(E.S)await E.S.ok;else{const i=new Image();i.src=MAR[o.mar].img;c.replaceChildren(i)}}else{E.S&&(E.S.anda=false);const i=new Image();i.alt="";i.src=`r18/${o.bg}.webp`;await i.decode().catch(()=>{});c.replaceChildren(i)}};
const opcoes=(l,duas)=>{const d=document.createElement("div");d.className="op"+(duas===3?" pe":duas===1?" duas":duas?" canto":"");l.forEach(([t,f])=>{const q=document.createElement("button");q.type="button";q.textContent=t;q.onclick=()=>{d.remove();f()};d.append(q)});x.append(d);b.querySelector(".seta")?.remove();b.disabled=true};
E.ir=async i=>{const s=E.passos[i];if(!s)return;const vez=++E.vez;E.i=i;x.replaceChildren();b.disabled=false;b.classList.remove("on");clearTimeout(E.tm);
if(s.bg||s.mar){v.classList.add("on");await new Promise(r=>setTimeout(r,calmo?0:s.seco?60:430));await fundo(s);if(vez!==E.vez)return;cam(s.de||s.cam,0);v.classList.remove("on");if(s.de)setTimeout(()=>vez===E.vez&&cam(s.cam,s.t),60)}else if(s.cam)cam(s.cam,s.t);
if(s.cala)para(s.cala);if(s.toca)toca(s.toca);$(".rafa",c)?.remove();if(s.rafa){const r=new Image();r.src="r18/rafa.webp";r.alt="";r.className="rafa";c.append(r)}
l.classList.remove("on");if(s.lugar){l.innerHTML=`<b>${s.lugar[0]}</b><span>${s.lugar[1]}</span>`;l.classList.add("on")}
if(s.coisa)x.innerHTML=`<div class="coisa">${s.coisa}</div>`;s.faz&&s.faz(E,vez);
const fala=()=>{if(vez!==E.vez)return;if(s.txt){b.innerHTML=(s.quem?`<b>${s.quem}</b>`:"")+(s.pensa?`<i>${s.txt}</i>`:s.txt)+(s.op||s.fim?"":'<span class="seta">▼</span>');b.classList.add("on")}if(s.op)opcoes(s.op(E),s.duas||(s.canto?2:0))};
if(s.espera&&!calmo){E.tm=setTimeout(fala,s.espera)}else fala();if(s.auto)E.tm=setTimeout(()=>vez===E.vez&&E.ir(i+1),calmo?1500:s.auto)};
b.onclick=()=>{const s=E.passos[E.i];if(!s.op&&!s.fim)E.ir(E.i+1)};E.cam=cam;return E}
const a=Cena("#pA"),acha=(E,n)=>E.passos.findIndex(p=>p.id===n);
const escreve=E=>MOT.map(m=>[m[0],()=>{const i=acha(E,"mandar");E.passos[i].coisa=FORM(m[1]);E.passos[i].txt=m[2];E.ir(i)}]);
a.passos=[
{mar:"manha",de:[.78,.5,1.5],cam:[.6,.42,1.06],t:9,toca:"mar",lugar:["Rio de Janeiro","Brasil. Uma segunda-feira de janeiro, quase sete da manhã."],espera:5200,txt:"O calor já chegou. Os turistas, ainda não."},
{bg:"fachada",de:[.5,.6,1.25],cam:[.7,.5,1.12],t:7,lugar:["Laranjeiras","República das Amendoeiras, a quinze minutos de ônibus da praia."],espera:2600,txt:"A padaria já entregou o pão da rua. Aqui dentro, o despertador é o seu."},
{bg:"cama",seco:1,cam:[.1,.5,1.7],cala:"mar",toca:"alarme",txt:"BIP BIP BIP.",op:E=>[["Desligar o despertador",()=>E.ir(E.i+1)]]},
{cala:"alarme",cam:[.6,.5,1.12],quem:R+", do outro lado da porta",txt:"Você pediu pra eu te acordar, hein! Só saio daqui quando ouvir os dois pés no chão.",op:E=>[["Pôr um pé no chão",()=>E.ir(E.i+1)]]},
{toca:"passo",quem:R,txt:"Um.",op:E=>[["Bater o mesmo pé de novo",()=>E.ir(E.i+1)],["Levantar",()=>E.ir(E.i+2)]]},
{toca:"passo",quem:R,txt:"Um de novo.",op:E=>[["Levantar",()=>E.ir(E.i+1)]]},
{toca:"passo",cam:[.5,.45,1],t:2,quem:R,txt:"Aí! Tem café."},
{bg:"cozinha",de:[.4,.5,1],cam:[.72,.42,1.7],t:4,canto:1,faz:E=>{const i=document.createElement("div");i.style.cssText="inset:auto;left:74%;top:37%;width:4.4%;height:9.5%;background:#fdf8ea;box-shadow:0 1px 3px #0006;transform:rotate(-3deg)";i.innerHTML='<div style="position:absolute;inset:14% -14% 22% 12%;background:#ffe889;box-shadow:0 1px 2px #0005;transform:rotate(7deg)"></div>';$("#pA .cam").append(i)},txt:"A lista de compras está presa na geladeira, por cima de outro papel.",op:E=>[["Levantar a lista",()=>E.ir(E.i+1)]]},
{coisa:LISTA+PAPEL,txt:"Embaixo está a escala da louça, com um QR code. Foi você que fez e prendeu ali, em novembro.",canto:1,op:E=>[["Apontar o celular",()=>E.ir(E.i+1)]]},
{coisa:PAPEL+FONE,txt:"Funciona. Só que, em casa, ninguém usa."},
{cam:[.5,.45,1],t:1.5,rafa:1,quem:R,txt:"Usei o restinho do pó. Bota café na lista aí?"},
{coisa:CONTAS,txt:"Do lado fica a planilha dele, com as contas da casa. Em março, ele pôs um ponto de interrogação, a lápis."},
{quem:"Vó",txt:"(mensagem de voz) E não vai pegar qualquer serviço por causa de dinheiro, hein? Tem mais na gaveta."},
{pensa:1,txt:"Não tem. Eu vi a gaveta no Natal."},
{bg:"quarto",de:[.75,.55,1.1],cam:[.8,.55,1.3],t:6,pensa:1,txt:"Hoje entram três vagas no portal. Oito semanas, com bolsa. Se eu pegar uma, dá pra pagar março?"},
{pensa:1,txt:"E se me perguntarem o que eu já fiz? Uma escala de louça que virou suporte de lista de compras."},
{id:"form",bg:"quarto",cam:[.8,.55,1.3],coisa:`<div class="form"><b>Daqui segue como hoje</b><em>Currículo com nome e gênero, mensagem da Joice e escolha entre as três vagas, com menos texto. Depois da vaga, vem a pergunta.</em></div>`,txt:"(Esta parte já existe no jogo.)"},
{coisa:FORM("Busco crescimento em uma empresa inovadora"),txt:"Antes de enviar, o formulário faz uma última pergunta. Você começa a escrever. Serve para qualquer vaga do Brasil, e você apaga."},
{id:"escolha",txt:"Por que você quer este estágio?",duas:1,op:escreve},
{id:"mandar",duas:3,coisa:"",txt:"",op:E=>[["Enviar",()=>E.ir(E.i+1)],["Trocar a resposta",()=>E.ir(acha(E,"escolha"))]]},
{txt:"Você clica em Enviar. Pouco depois, uma resposta chega à sua caixa de entrada.",fim:1}];
$("#iA").onclick=()=>{para("alarme");a.ir(0);$("#iA").textContent="Começar de novo"};$("#iF").onclick=()=>{para("mar");para("alarme");a.ir(acha(a,"form"))};
$("#iS").onclick=e=>{som=!som;e.target.textContent=som?"Som ligado":"Som desligado";e.target.setAttribute("aria-pressed",String(!som));if(!som)for(const k in A)para(k)};
const b=Cena("#pB"),PERTO=[.785,.655,2.1];
const risca=(E,t,r)=>{const S=E.S;S.escreve(["LOUÇA DE HOJE:",t],1196,590,.17,31);S.escO=1;const c=()=>S.ciclo(1300,570);S.escN=Math.floor(c())+1;const i=E.i+1,vez=++E.vez,z=performance.now();$("#pB .caixa").classList.remove("on");
if(calmo){setTimeout(()=>{S.escO=0;S.des(0);E.passos[i].txt=r;E.ir(i)},1500);S.des(0);return}const q=setInterval(()=>{if(vez!==E.vez)return clearInterval(q);if(c()-S.escN>.62||performance.now()-z>17000){S.escO=0;clearInterval(q);E.passos[i].txt=r;E.ir(i)}},100)};
const cai=(E,vez,t=13)=>{const S=E.S;if(!S)return;S.escO=0;if(calmo){S.noite=1;S.des(0);return}const z=performance.now(),k=()=>{if(vez!==E.vez&&S.noite>=1)return;S.noite=Math.min(1,(performance.now()-z)/1000/t);if(S.noite<1&&S.anda)requestAnimationFrame(k)};k()};
b.passos=[
{mar:"tarde",noite:"noite",de:[.2,.2,1.35],cam:[.6,.5,1.05],t:7,toca:"mar",lugar:["Praia de Botafogo","Domingo da semana 2, cinco e meia da tarde."],espera:4600,txt:"O ventilador da sala pifou na sexta, e a casa virou um forno."},
{quem:R,txt:"Falei que aqui tava melhor! E é de graça."},
{cam:PERTO,t:4,faz:E=>{if(E.S){E.S.escreve(["LOUÇA DE HOJE:"],1196,590,.17,31);E.S.escO=1;E.S.escN=1e6;E.S.des(E.S.t)}},canto:1,txt:"Com o dedão, ele risca a areia molhada. O nome, ele deixa para você.",op:E=>[["Escrever RAFA",()=>risca(E,"RAFA","Apagou! Então não vale.")],["Escrever a sua inicial",()=>risca(E,"A.","Pô, você assumiu, e a onda ainda te livrou.")],["Deixar em branco",()=>risca(E,"","Ih, levou até a pergunta.")]]},
{quem:R,txt:""},
{op:E=>[["Quando foi a última vez que você abriu a escala que eu fiz?",()=>E.ir(E.i+1)]],txt:"Você pensa no papel da geladeira. Desta vez, pergunta."},
{quem:R,txt:"Em novembro! Pediu senha, e eu com a mão cheia de espuma. Só queria saber se era a minha vez."},
{cam:[.5,.42,1],t:6,txt:"O sol já saiu da areia. Ficou só lá em cima, no morro."},
{id:"noite",faz:(E,z)=>cai(E,z),espera:14500,txt:"Do outro lado, cada luz acesa ganha um risco comprido na água."},
{quem:R,txt:"Bora? Ônibus de domingo demora.",fim:1}];
$("#iB").onclick=()=>{b.ir(0);$("#iB").textContent="Começar de novo"};
$("#iN").onclick=()=>{const i=acha(b,"noite"),p=b.passos[i];b.passos[i]={...p,mar:"tarde",noite:"noite",cam:[.5,.42,1]};if(som)toca("mar");b.ir(i).finally(()=>b.passos[i]=p)};
let m=null;const poe=n=>{const k=document.createElement("canvas");k.style.cssText="width:100%;height:100%";k.setAttribute("role","img");k.setAttribute("aria-label",{orla:"Joice na beira da praia ao pôr do sol",manha:"Praia de Botafogo de manhã",noite:"Praia de Botafogo à noite"}[n]);if(m)m.anda=false;$("#pC .cam").replaceChildren(k);m=marLiga(k,n,{});if(m)m.anda=!calmo&&$("#mov").getAttribute("aria-pressed")!=="true";else{const i=new Image();i.src=MAR[n].img;$("#pC .cam").replaceChildren(i)}};
document.querySelectorAll("#mares [data-m]").forEach(q=>q.onclick=()=>{document.querySelectorAll("#mares [data-m]").forEach(o=>o.setAttribute("aria-pressed",o===q));poe(q.dataset.m)});
$("#mov").onclick=e=>{const l=e.target.getAttribute("aria-pressed")!=="true";e.target.setAttribute("aria-pressed",l);if(m){m.anda=!l;m.forca=l?0:1;m.des(m.t)}};
if(calmo)$("#mov").setAttribute("aria-pressed","true");poe("orla");
// Capa das duas cenas antes de começar.
for(const[E,p]of[[a,"#pA"],[b,"#pB"]]){const i=new Image();i.alt="";i.src=MAR[p==="#pA"?"manha":"tarde"].img;$(p+" .cam").append(i)}
addEventListener("resize",()=>[a,b].forEach(E=>{const s=E.passos.slice(0,E.i+1).reverse().find(s=>s.cam);if(E.vez&&s)E.cam(s.cam,0)}));
