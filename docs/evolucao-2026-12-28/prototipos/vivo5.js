/* Rodada 5: seis chegadas com a arte real do jogo. Precisa de kit.js e vivo.js antes deste arquivo.
   Texturas em prototipos/vivo5/<id>.js. A e C: a mesma vista de dia e à noite (A sozinha quando só há uma hora). GA e GC: o que há
   atrás do que está perto da câmera (e, na Torre, o vidro sem as nuvens pintadas). M: máscaras (R e G efeitos, B recorte do que está perto).
   N: nuvens. Q: figura recortada. F: móvel em primeiro plano.
   A chegada é uma aproximação curta em que o que está perto anda mais que o fundo. Ela termina na ilustração original, sem deslocamento. */
const VS5='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
/* desl: desvio da imagem, só onde a máscara deixa. luz: o que muda de cor ou claridade. p vai de 0 a 1; te é o tempo do lugar, em segundos. */
const FX5={
 torre:`vec2 desl(vec2 p,vec3 m){return vec2(0.);}
  vec3 luz(vec3 c,vec2 p,vec3 m){float dia=1.-no;
   if(m.r>.02&&dia>.01){float lado=step(.5045,p.x),dx=(p.x-.5045)*1600.;float u=mix(p.x*1600.,807.+dx*1.7,lado)-505.,y=p.y*900.-lado*dx*mix(.55,.12,clamp((p.y*900.-120.)/570.,0.,1.));
    float n=texture2D(N,vec2(fract((u+te*8.)/1500.),(y-80.)/660.)).r;vec3 l=mix(cheio(p),vec3(.84,.885,.94),n*.68*m.r*mix(1.,.55,lado));c=mix(c,l,min(1.,m.r*5.)*am*dia);}
   float w=mod(te,26.);c=mix(c,vec3(.02,.06,.115)+c*vec3(.09,.10,.10),m.g*no*am*smoothstep(4.,4.25,w)*(1.-smoothstep(21.,21.2,w)));return c;}`,
 saude:`vec2 desl(vec2 p,vec3 m){float g=.45+.55*smoothstep(-.3,1.,sin(te*.4));return m.g*am*g*vec2(sin(te*1.05+p.x*9.+p.y*4.),.55*sin(te*1.3+p.x*13.))*.0017;}
  vec3 luz(vec3 c,vec2 p,vec3 m){float w=mod(te,24.),pr=(p.y-.44);vec2 q=vec2((p.x-.5)/pr,.30/pr);float x0=mix(-2.7,3.4,w/19.);
   float bo=.30*sin(q.x*2.1+q.y*3.)+.16*sin(q.x*5.3-q.y*6.);float s=1.-smoothstep(.30,.85,abs(q.x-x0+(q.y-1.)*.6)+bo);
   return c*mix(vec3(1.),vec3(.76,.80,.88),s*m.r*am);}`,
 mercado:`vec2 desl(vec2 p,vec3 m){return vec2(0.);}
  vec3 luz(vec3 c,vec2 p,vec3 m){float den=step(p.x,.6)*step(.2,p.x)*step(p.y,.8);
   if(m.r>.01&&den<.5){float g=.5+.5*smoothstep(-.4,1.,sin(te*.45));vec2 o=g*vec2(sin(te*.95+p.x*7.)*.0036,sin(te*.7+p.x*5.)*.0022);float a=texture2D(M,p).g,b=texture2D(M,p+o).g;c*=mix(1.,clamp(b/max(a,.2),.6,1.6),m.r*am*(1.-no));}
   return c*(1.+den*m.r*am*no*.085*sin(te*.85));}`,
 cineclube:`vec2 desl(vec2 p,vec3 m){return vec2(0.);}
  vec3 luz(vec3 c,vec2 p,vec3 m){float a=.7*sin(te*.9)+.3*sin(te*.37+1.),b=.7*sin(te*.9-.5)+.3*sin(te*.37+.8);
   return c*(1.+am*(m.r*.06*a+m.g*(.10*b+.05*sin(p.x*22.+te*.5)*b))*vec3(1.,.93,.8));}`,
 cafe:`vec2 desl(vec2 p,vec3 m){float w=mod(te,15.),g=smoothstep(7.6,9.,w)*(1.-smoothstep(11.5,13.6,w));return m.g*am*g*vec2(.0011*sin(te*2.1-p.x*26.),.0024*sin(te*2.5-p.x*34.));}
  vec3 luz(vec3 c,vec2 p,vec3 m){float w=mod(te,15.),x=p.x+(p.y-.5)*-.42,x0=mix(.02,1.,w/7.4);
   float f=1.-smoothstep(0.,.085,abs(x-x0))+.55*(1.-smoothstep(0.,.022,abs(x-x0-.125)));f*=m.r*am*(1.-smoothstep(7.,7.4,w));
   return 1.-(1.-c)*(1.-f*mix(vec3(.20,.195,.17),vec3(.15,.12,.07),no));}`,
 copa:`vec2 desl(vec2 p,vec3 m){return vec2(0.);}vec3 luz(vec3 c,vec2 p,vec3 m){return c;}`};
/* Vapor fino que nasce na borda do café e se desfaz antes de chegar ao teto. */
const VAPOR5=`float vapor(vec2 p){vec2 q=(p-vec2(.5763,.6065))*vec2(1600.,900.);float h=-q.y;if(h<-3.||h>190.)return 0.;float u=h/190.,s=0.;
  for(int i=0;i<3;i++){float k=float(i),x=(k-1.)*9.*(1.-u*.6)+sin(h*.030-te*1.15+k*2.1)*(3.+20.*u)+sin(h*.071-te*1.9+k*4.)*(1.+5.*u);float l=3.4+13.*u;
   float corre=.55+.45*sin(h*.052-te*2.2+k*1.7);s+=exp(-pow((q.x-x)/l,2.))*corre*(k>.5&&k<1.5?1.:.6);}
  return s*smoothstep(-3.,9.,h)*pow(1.-u,1.6)*(1.-smoothstep(ev*350.-150.,ev*350.-60.,h));}`;
const FS5=id=>`precision highp float;varying vec2 v;uniform sampler2D A,C,GA,GC,M,N,Q,F;uniform float te,am,no,en,ev,vap,temF,temQ,temG,chao;uniform vec2 foco;uniform vec4 qr;
 vec3 dia(vec2 p){vec3 a=texture2D(A,p).rgb;return no>.001?mix(a,texture2D(C,p).rgb,no):a;}
 vec3 cheio(vec2 p){vec3 a=texture2D(GA,p).rgb;return no>.001?mix(a,texture2D(GC,p).rgb,no):a;}
 ${id==='copa'?VAPOR5:''}${FX5[id]}
 vec2 lente(float z){return(v-foco)/z+foco;}
 void main(){float zf=mix(1.,1.06,en),zl=mix(1.024,1.06,en),zb=mix(zl,zf,chao*smoothstep(.70,.93,v.y));
  vec2 pb=lente(zb),pf=lente(zf);vec3 m=texture2D(M,pb).rgb;vec3 c;
  float w=temG*clamp(length((pb-pf)*vec2(1600.,900.))*.7,0.,1.);
  c=dia(pb-desl(pb,m));if(w>0.)c=mix(c,cheio(pb),smoothstep(.02,.3,m.b)*w);
  c=luz(c,pb,m);
  if(w>0.){vec3 mf=texture2D(M,pf).rgb;c=mix(c,luz(dia(pf),pf,mf),smoothstep(.36,.64,mf.b)*w);}
  if(temQ>.5){vec2 q=(lente(mix(zb,zf,.45))-qr.xy)/qr.zw;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){vec4 k=texture2D(Q,q);c=mix(c,k.rgb*mix(vec3(1.),vec3(.78,.72,.74),no),k.a);}}
  if(temF>.5){vec4 k=texture2D(F,pf);c=mix(c,k.rgb,k.a);}
  ${id==='copa'?'c=mix(c,vec3(1.,.985,.96),clamp(vapor(pf)*.8*vap,0.,.62));':''}
  gl_FragColor=vec4(c,1.);}`;
/* foco: ponto que não sai do lugar na chegada. fala e ops: a narração e as respostas da cena real quando ela tem escolha. */
const CENAS5={
 torre:{foco:[.415,.62],noite:1,fala:['','Segunda-feira. A torre de vidro do Grupo Vértice reflete o céu do Rio, e as catracas do saguão não param de apitar.'],ops:['Entrar pela porta giratória.','Olhar para cima mais um pouco.']},
 saude:{foco:[.47,.62],chao:1,fala:['','Após um trajeto de ônibus e muita expectativa, você chega ao prédio onde será desenvolvido o novo sistema web para a área da saúde.'],ops:['Entrar.','Respirar fundo antes de entrar.']},
 mercado:{foco:[.42,.25],noite:1,fala:['','O salão do Mercado das Oficinas está cheio. Joice guardou um lugar para você.'],ops:['Ir direto ao salão.','Passar primeiro pelas bancas da entrada.']},
 cineclube:{foco:[.47,.80],fala:['','É dia de sessão no cineclube. O público já ocupa as fileiras.'],ops:['Entrar.','Ficar mais um minuto na calçada.']},
 cafe:{foco:[.47,.60],noite:1,q:[.7928,.45,.2021,.49],fala:['Joice','Trocar o nome não resolve?'],ops:['A idade, o bairro e a data ainda apontam para alguém','Daria para trocar o bairro também']},
 copa:{foco:[.60,.62],ev:['Sair outro café',9],fala:['','Sexta-feira, 15h30. O café do andar tem cheiro de pão de queijo e uma máquina de expresso que só funciona com tapa.'],ops:['Jorge, como era programar em 2008?','Kauã, por que você escolheu trabalhar com legado?']}};
const VIVO5={};
function montaVivo5(el){const id=el.dataset.vivo5,cf=CENAS5[id];if(!cf||el.dataset.pronto)return;el.dataset.pronto=1;
 const DUR=2.6,quieto=matchMedia('(prefers-reduced-motion:reduce)');
 el.innerHTML=`<div class="palco vv"><img class="base" src="prototipos/vivo5/${id}.webp" alt=""><canvas width="1600" height="900" style="visibility:hidden"></canvas><div class="t" style="background:none"></div><span class="carr">Carregando a cena</span></div>
 <div class="ctl"><button type="button" data-v="mov" aria-pressed="true">Com movimento</button><button type="button" data-v="cam">Repetir a chegada</button>${cf.ev?`<button type="button" data-v="ev">${cf.ev[0]}</button>`:''}<button type="button" data-v="esc" aria-pressed="false">Mostrar uma escolha</button><button type="button" data-v="f">Tela cheia</button>${cf.noite?'<label class="hora">Hora do dia <input type="range" min="0" max="100" value="0" data-v="hora" aria-label="Hora do dia"><output>9h</output></label>':''}</div>`;
 const palco=el.querySelector('.palco'),cv=el.querySelector('canvas'),tx=el.querySelector('.t'),bot=k=>el.querySelector(`[data-v="${k}"]`);
 /* cam: segundos desde o começo da chegada. te: tempo do lugar, que só corre com movimento e sem escolha na tela. */
 const S={mov:!quieto.matches,esc:0,cam:0,te:0,am:0,vel:0,ev0:0,vap:0,hora:0,vis:false,ok:false,suja:1};VIVO5[id]=S;let gl,u;
 const chegando=()=>S.ok&&S.mov&&!S.esc&&S.cam<DUR;
 const aviso=t=>{let c=el.querySelector('.carr');if(!c){c=document.createElement('span');c.className='carr';palco.append(c)}c.textContent=t};
 const marca=()=>{const b=bot('mov');b.setAttribute('aria-pressed',S.mov);b.textContent=S.mov?'Com movimento':'Sem movimento';const e=bot('esc');e.setAttribute('aria-pressed',!!S.esc);e.textContent=S.esc?'Tirar a escolha':'Mostrar uma escolha';
  tx.innerHTML=S.esc?fala(...cf.fala)+menu(cf.ops.map(o=>[o,'']),'conv so')+rap():'';S.suja=1;roda()};
 const pula=()=>{S.cam=DUR;S.suja=1};
 function prepara(){gl=cv.getContext('webgl',{alpha:false,preserveDrawingBuffer:true});if(!gl)throw Error('sem webgl');
  const sh=(k,s)=>{const x=gl.createShader(k);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(gl.getShaderInfoLog(x));return x};
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS5));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS5(id)));gl.linkProgram(pr);gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
  u=Object.fromEntries('te am no en ev vap temF temQ temG chao foco qr A C GA GC M N Q F'.split(' ').map(n=>[n,gl.getUniformLocation(pr,n)]))}
 async function abre(){if(S.abrindo)return;S.abrindo=1;prepara();
  await new Promise((ok,no)=>{const s=document.createElement('script');s.src='prototipos/vivo5/'+id+'.js';s.onload=ok;s.onerror=no;document.head.append(s)});
  const d=VIVO_DADOS[id],nom=['A','C','GA','GC','M','N','Q','F'],im=await Promise.all(nom.map(n=>d[n]?carrega(d[n]):null));delete VIVO_DADOS[id];
  nom.forEach((n,i)=>{vivoTex(gl,i,im[i]);gl.uniform1i(u[n],i)});gl.uniform1f(u.temG,im[2]?1:0);gl.uniform1f(u.temQ,im[6]?1:0);gl.uniform1f(u.temF,im[7]?1:0);gl.uniform1f(u.chao,cf.chao||0);gl.uniform2f(u.foco,...cf.foco);if(cf.q)gl.uniform4f(u.qr,...cf.q);
  S.ok=true;quadro(0);cv.style.visibility='';const c=el.querySelector('.carr');if(c)c.remove();roda()}
 const ease=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)},perto=(a,b,k)=>Math.abs(b-a)<.004?b:a+(b-a)*k;
 /* Primeiro a câmera chega, depois o lugar se mexe. Com uma escolha na tela, tudo congela; sem movimento, volta à ilustração parada. */
 function quadro(dt){if(S.cam<DUR){if(chegando())S.cam=Math.min(DUR,S.cam+dt);else S.cam=DUR}
  const cheg=S.cam>=DUR,anda=S.mov&&!S.esc&&cheg;S.vel=perto(S.vel,anda?1:0,Math.min(1,dt*(anda?2:9)));if(!S.esc||!S.mov)S.am=perto(S.am,S.mov&&cheg?1:0,Math.min(1,dt*(S.mov?1.6:9)));if(!S.mov&&S.am===0)S.vel=0;S.te+=dt*S.vel;
  const e=S.te-S.ev0,du=cf.ev?cf.ev[1]:0;S.vap=perto(S.vap,anda&&e<du-2?1:0,Math.min(1,dt*(anda?.9:9)));
  const x=S.cam/DUR;gl.uniform1f(u.en,ease(1-Math.pow(1-x,1.5)));gl.uniform1f(u.te,S.te);gl.uniform1f(u.am,S.am);gl.uniform1f(u.no,ease((S.hora-20)/70));gl.uniform1f(u.ev,ease(e/2.2));gl.uniform1f(u.vap,S.vap);
  gl.drawArrays(gl.TRIANGLES,0,3)}
 const parado=()=>S.cam>=DUR&&(!S.mov||S.esc)&&S.vel===0&&S.vap===0&&(S.mov?S.am===1||S.esc:S.am===0)&&!S.suja;
 let ult=0;function roda(){if(S.roda||!S.ok)return;S.roda=1;ult=performance.now();const f=n=>{if(!S.vis||S.fixo||parado()){S.roda=0;return}const dt=Math.min(.05,Math.max(0,(n-ult)/1000));ult=n;S.suja=0;quadro(dt);requestAnimationFrame(f)};requestAnimationFrame(f)}
 S.passo=dt=>S.ok&&quadro(dt);
 cv.addEventListener('webglcontextlost',()=>{S.ok=false;cv.style.visibility='hidden'});
 new IntersectionObserver(e=>{S.vis=e[e.length-1].isIntersecting;if(S.vis){S.ok?roda():abre().catch(x=>{console.warn(x);aviso('A prévia animada não abriu. Esta é a imagem parada.')})}},{rootMargin:'120px'}).observe(el);
 quieto.addEventListener('change',()=>{S.mov=!quieto.matches;marca()});
 el.addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(!b){if(e.target.closest('.palco')&&chegando())pula();return}const k=b.dataset.v;
  if(k==='mov'){S.mov=!S.mov;pula()}else if(k==='esc'){S.esc=!S.esc;pula()}else if(k==='cam'){if(chegando())pula();else{S.mov=true;S.esc=0;S.cam=0;S.am=S.vel=S.te=S.ev0=S.vap=0}}else if(k==='ev'){S.mov=true;S.esc=0;pula();S.ev0=S.te;S.vap=0}
  else if(k==='f'){palco.requestFullscreen&&palco.requestFullscreen();return}else return;marca()});
 el.addEventListener('input',e=>{if(e.target.dataset.v==='hora'){S.hora=+e.target.value;const h=9+S.hora/100*11;el.querySelector('output').textContent=Math.floor(h)+'h'+(h%1>=.5?'30':'');S.suja=1;roda()}});
 marca();olho.observe(palco);escala(palco)}
