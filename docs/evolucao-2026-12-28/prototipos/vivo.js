/* Prévias de movimento com a arte real do jogo. Um só shader, no formato que o Ren'Py aceita em renpy.register_shader.
   Texturas: A manhã (ou única), B tarde, C noite; F* mesa na frente; M máscara (R vento, G água/pano/vidro, B luz); P profundidade.
   Nada roda fora da tela visível. Sem movimento, a cena é a ilustração parada. */
const VIVO_DADOS={},VIVO={};
const VS='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;varying vec2 v;
uniform sampler2D A,B,C,F,FB,FC,M,P,Q;uniform float t,am,ca,z,tr,no,ev,cena,temF,temQ,raj;uniform vec4 qr;
float h(float n){return fract(sin(n*91.345)*47453.5453);}float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
vec3 dia(vec2 p){return mix(mix(texture2D(A,p).rgb,texture2D(B,p).rgb,tr),texture2D(C,p).rgb,no);}
vec4 mesa(vec2 p){vec4 a=texture2D(F,p),b=texture2D(FB,p),c=texture2D(FC,p);return mix(mix(a,b,tr),c,no);}
/* Gotas no vidro: descem, param e deixam um fio. xy = desvio da imagem, z = brilho. */
vec3 gota(vec2 p,float n,float vel){vec2 q=vec2(p.x*1.78*n,p.y);float c=floor(q.x);float r=h(c+n);float s=t*vel*(.5+r)+r*7.;float y=fract(s+.06*sin(s*18.+r*9.))*1.25-.1;
 float x=fract(q.x)-.5-(r-.5)*.55-.09*sin(p.y*34.+r*20.)*step(p.y,y);vec2 d=vec2(x/n,(p.y-y));float raio=.0075+.004*h(c*3.1);
 float g=smoothstep(raio,raio*.35,length(d*vec2(1.,.72)));float fio=smoothstep(raio*.45,0.,abs(d.x))*smoothstep(y-.30,y,p.y)*step(p.y,y)*.55;
 float k=step(.35,h(c*7.7+floor(s)));return vec3(d*g*-3.2+vec2(d.x*fio*-1.5,0.),(g*.34*smoothstep(0.,-raio*.7,d.y+d.x)+fio*.13))*k;}
void main(){vec2 p=(v-.5)/z+.5;
 for(int i=0;i<2;i++){p=(v-.5)/z+.5-vec2(ca*(texture2D(P,p).r-.35)*.05,0.);}
 vec3 m=texture2D(M,p).rgb;vec2 o=vec2(0.);float f=p.x*8.+p.y*5.,g=(.4+.6*smoothstep(-.4,1.,sin(t*.42)+.4*sin(t*.17+1.))+raj*1.5)*am;vec3 luz=vec3(0.);
 if(cena<4.5||cena>5.5){o+=m.r*g*vec2(sin(t*1.15+f)+.45*sin(t*2.7+f*2.3),.45*sin(t*1.5+f*1.4))*(cena>1.5&&cena<2.5&&p.y<.3&&p.x>.2?.0016:.0023);}
 if(cena>1.5&&cena<2.5){o.y+=m.r*step(p.y,.3)*step(.2,p.x)*g*.0035*sin(t*.9+p.x*5.);
  o+=m.g*am*smoothstep(.527,.515,p.y)*vec2(sin(p.y*420.+t*1.8)+.6*sin(p.y*190.-t*1.1),0.)*.0014;}
 if(cena>2.5&&cena<3.5)o+=m.g*g*vec2(sin(t*1.3+p.x*28.)+.3*sin(t*3.1+p.x*50.),.35*sin(t*1.7+p.x*30.))*.0048;
 if(cena>5.5&&cena<6.5){o+=m.g*g*vec2(sin(t*.9+p.y*5.)*.0065,0.);o.x+=m.b*ev*sin(t*75.)*.0016;o.y+=m.b*ev*abs(sin(t*38.))*-.0016;}
 if(cena>4.5&&cena<5.5){float w=mod(t,7.)/7.;float cai=smoothstep(.1,.62,w)*(1.-smoothstep(.66,.71,w))+.25*(1.-smoothstep(.71,.85,w))*step(.71,w)*sin((w-.71)*60.)*.4;o.y-=m.r*am*cai*.0085;o.x+=m.r*am*cai*.0035;
  float vd=smoothstep(.55,.95,m.g)*(1.-smoothstep(.1,.5,m.r));vec3 a=gota(p,11.,.075)+gota(p+vec2(.37,.2),17.,.05)+gota(p+vec2(.11,.6),24.,.034)*.7;o+=a.xy*vd*am;luz+=a.z*vd*am*vec3(.9,.95,1.);}
 vec2 s=p-o;vec3 c;
 if(cena<1.5||cena>6.5&&cena<7.5)c=dia(s);else c=texture2D(A,s).rgb;
 if(cena>1.5&&cena<2.5){{float ag=m.g*smoothstep(.0,.25,c.b-c.r*.6);c*=1.+ag*am*.30*sin(p.x*150.+t*1.4+3.*sin(p.y*120.-t*.9));}float k=floor(p.x*23.);c+=m.b*vec3(.30,.19,.05)*am*(.5+.5*sin(t*(.6+h(k))+h(k)*9.)-.35);}
 if(cena>2.5&&cena<3.5){float j=smoothstep(.62,.92,m.b);c=mix(c,vec3(dot(c,vec3(.3,.5,.2)))*vec3(.13,.17,.30),j*ev);}
 if(cena>3.5&&cena<4.5){vec2 q=floor(p*vec2(120.,68.));float r=h2(q);float on=step(.28,fract(r*7.+t*(.18+r*.5)));bool dela=p.x>.148&&p.x<.212;
  if(dela)on=.5+.5*sin(t*1.25);float a=m.b*am;float onda=smoothstep(.09,0.,abs(abs(p.x-.5)*2.-(1.-ev)*1.1))*step(.001,ev);
  vec3 cor=dela?vec3(1.,.62,.14)*(.35+on*.9):c*(.25+on*1.15);c=mix(c,cor,a);c=mix(c,vec3(.45,1.,.45),m.b*am*clamp(onda*1.4,0.,1.));}
 if(cena>4.5&&cena<5.5)c*=1.+m.b*am*.35*sin(t*.8+floor(p.x*9.)*2.);
 if(cena>5.5&&cena<6.5)c*=mix(1.,.62+.38*smoothstep(0.,1.,no),1.);
 c+=luz;
 if(temQ>.5){vec2 q=((v-.5)/z+.5-vec2(ca*.018,0.)-qr.xy)/qr.zw;q.y-=(1.-q.y)*.004*sin(t*1.6)*am;if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){vec4 k=texture2D(Q,q);vec3 l=mix(mix(vec3(1.),vec3(1.05,.86,.72),tr),vec3(.72,.72,.88),no);c=mix(c,k.rgb*l,k.a);}}
 if(temF>.5){vec4 k=mesa((v-.5)/(z*1.015)+vec2(.5,.493)-vec2(ca*.046,0.));c=mix(c,k.rgb,k.a);}
 gl_FragColor=vec4(c,1.);}`;
/* id: n (número no shader), chegada (deslocamento da câmera na entrada), partículas, horas, evento */
const CENAS={
 casarao:{n:1,cam:1,zoom:1.045,horas:1,part:'poeira',pessoa:'p-taina',q:[.655,.10,.30,1.02],fala:['Tainá','A gente começa pelo que as pessoas já fazem. Vem ver o quadro.'],ops:['Posso ver as conversas antes?','Por onde a equipe começou?']},
 terraco:{n:2,cam:.8,zoom:1.04,fala:['Lorena','Dá para ouvir a música daqui. Fica um pouco?'],ops:['Fico. Quero ver a baía.','Só mais uma fatia.']},
 republica:{n:3,cam:.5,zoom:1.03,part:'petala',ev:['A luz de cima se apaga',9],fala:['','Você chega a pé. No segundo andar, a roupa ainda está no varal.'],ops:['Entrar sem fazer barulho.','Ficar mais um pouco na calçada.']},
 onibus:{n:5,cam:0,zoom:1.01,fala:['','O ônibus parou de novo. Ninguém reclama; ninguém tem mais energia para isso.'],ops:['Responder a mensagem da Joice.','Olhar a rua.']},
 servidores:{n:4,cam:0,zoom:1.01,ev:['“Bateu.” As luzes respondem',2.2],fala:['Jorge','Meia-noite e cinco. Se as contagens baterem, ninguém vai saber que a gente esteve aqui.'],ops:['Conferir a contagem de novo.','Perguntar o que muda se não bater.']},
 quarto:{n:6,cam:0,zoom:1.01,ev:['Tocar o despertador',2.4],clareia:1,fala:['','BIP. BIP. São sete horas da manhã do seu primeiro dia.'],ops:['Levantar.','Só mais cinco minutos.']},
 escritorio:{n:7,cam:.0,zoom:1.01,horas:1,part:'poeira',fala:['Emily','Ficou tarde. O que falta conferir pode esperar até amanhã.'],ops:['Fechar o notebook.','Terminar só este caso.']},
 final:{n:8,cam:0,zoom:1.01,part:'confete',ev:['Soltar o confete outra vez',4],fala:['Vinícius','Oito semanas. Quem pega a primeira fatia?'],ops:['Eu!','A Bia. Ela que contou tudo.']}};
/* Som do lugar: só toca quando a pessoa aperta, e para ao sair da tela. */
const LUGAR={a:null,id:null,som:['onibus','republica','servidores','terraco','casarao'],para(){if(this.a)this.a.pause();const i=this.id;this.a=this.id=null;if(i&&VIVO[i].marca)VIVO[i].marca()},
 troca(i){const ja=this.id===i;this.para();if(ja)return;if(typeof SOM!=='undefined')SOM.para();const a=new Audio('vozes/rodada-4/amb_'+i+'.mp3');a.loop=true;a.volume=.7;this.a=a;this.id=i;a.play().catch(()=>this.para())}};
function vivoTex(gl,u,img){const x=gl.createTexture();gl.activeTexture(gl.TEXTURE0+u);gl.bindTexture(gl.TEXTURE_2D,x);[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR]].forEach(a=>gl.texParameteri(gl.TEXTURE_2D,...a));
 if(img)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);else gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1,1,0,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array([0,0,0,0]))}
const carrega=s=>new Promise((ok,no)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=no;i.src=s});
function montaVivo(el){const id=el.dataset.vivo,cf=CENAS[id];
 el.innerHTML=`<div class="palco vv"><img class="base" src="prototipos/vivo/${id}.webp" alt=""><canvas width="1600" height="900" style="visibility:hidden"></canvas><canvas class="pt" width="1600" height="900"></canvas><div class="t" style="background:none"></div><span class="carr">Carregando a cena</span></div>
 <div class="ctl"><button type="button" data-v="mov" aria-pressed="true">Com movimento</button>${cf.cam?'<button type="button" data-v="cam">Repetir a chegada</button>':''}${cf.ev?`<button type="button" data-v="ev">${cf.ev[0]}</button>`:''}<button type="button" data-v="esc" aria-pressed="false">Mostrar uma escolha</button>${LUGAR.som.includes(id)?'<button type="button" data-v="som" aria-pressed="false">Ouvir o lugar</button>':''}<button type="button" data-v="f">Tela cheia</button>${cf.horas?'<label class="hora">Hora do dia <input type="range" min="0" max="100" value="0" data-v="hora" aria-label="Hora do dia"><output>9h</output></label>':''}</div>`;
 const [cv,pt]=el.querySelectorAll('canvas'),tx=el.querySelector('.t'),px=pt.getContext('2d'),gl=cv.getContext('webgl',{alpha:false,preserveDrawingBuffer:true});
 const S={mov:!matchMedia('(prefers-reduced-motion:reduce)').matches,esc:0,am:0,hora:0,ca:0,cam0:-1e9,ev:0,ev0:-1e9,t:3,raj:0,vis:false,ok:false,ps:[]};VIVO[id]=S;
 const bot=k=>el.querySelector(`[data-v="${k}"]`);
 const marca=()=>{const b=bot('mov');b.setAttribute('aria-pressed',S.mov);b.textContent=S.mov?'Com movimento':'Sem movimento';const e=bot('esc');e.setAttribute('aria-pressed',!!S.esc);e.textContent=S.esc?'Tirar a escolha':'Mostrar uma escolha';const o=bot('som');if(o){const l=LUGAR.id===id;o.setAttribute('aria-pressed',l);o.textContent=l?'Parar o som':'Ouvir o lugar'}
  tx.innerHTML=S.esc?fala(...cf.fala)+menu(cf.ops.map(o=>[o,'']),'conv so')+rap():''};
 S.marca=marca;
 if(!gl){el.querySelector('.carr').textContent='Este navegador não abriu a prévia animada. A imagem parada continua aqui.';marca();return}
 const sh=(k,s)=>{const x=gl.createShader(k);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))console.error(gl.getShaderInfoLog(x));return x};
 const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,FS));gl.linkProgram(pr);gl.useProgram(pr);
 gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
 const U=n=>gl.getUniformLocation(pr,n),u=Object.fromEntries('t am ca z tr no ev cena temF temQ raj qr'.split(' ').map(n=>[n,U(n)]));
 const NOM=['A','B','C','F','FB','FC','M','P','Q'];
 async function abre(){if(S.abrindo)return;S.abrindo=1;await new Promise((ok,no)=>{const s=document.createElement('script');s.src='prototipos/vivo/'+id+'.js';s.onload=ok;s.onerror=no;document.head.append(s)});
  const d=VIVO_DADOS[id];const im=await Promise.all(NOM.map(n=>d[n]?carrega(d[n]):null));NOM.forEach((n,i)=>{vivoTex(gl,i,im[i]);gl.uniform1i(U(n),i)});delete VIVO_DADOS[id];
  gl.uniform1f(u.cena,cf.n);gl.uniform1f(u.temF,im[3]?1:0);gl.uniform1f(u.temQ,im[8]?1:0);if(cf.q)gl.uniform4f(u.qr,...cf.q);S.ok=true;S.cam0=S.t;if(cf.clareia||id==='final')S.ev0=S.t;el.querySelector('.carr').remove();quadro(0);cv.style.visibility='';roda()}
 /* Partículas: o mesmo papel do SnowBlossom no Ren'Py. */
 const R=Math.random,N={poeira:46,petala:9,confete:80}[cf.part]||0;
 const nasce=(i,ini)=>{if(cf.part==='poeira')return{x:R()*1500,y:120+R()*620,r:.8+R()*1.9,f:R()*6,v:4+R()*7};if(cf.part==='petala')return{x:90+R()*560,y:ini?200+R()*500:210+R()*160,r:3.5+R()*2.5,f:R()*6,v:26+R()*18};return{x:R()*1600,y:-20-R()*700,r:7+R()*7,f:R()*6,v:170+R()*120,c:['#c9f27a','#5b3bc4','#ffd45e','#ff8a5b','#fff'][i%5],fim:640+R()*250}};
 const reinicia=()=>{S.ps=[...Array(N)].map((_,i)=>nasce(i,1))};reinicia();
 function pinta(dt){px.clearRect(0,0,1600,900);if(!N||S.am<.02)return;const claro=1-S.no;S.ps.forEach((p,i)=>{
  if(cf.part==='poeira'){p.x+=p.v*dt;p.y+=Math.sin(S.t*.5+p.f)*5*dt;if(p.x>1560)p.x=-10;const faixa=Math.max(0,Math.sin((p.x+p.y*1.7)/170));px.fillStyle=`rgba(255,240,200,${.62*faixa*claro*S.am*(.5+.5*Math.sin(S.t*.8+p.f))})`;px.beginPath();px.arc(p.x,p.y,p.r,0,7);px.fill()}
  else if(cf.part==='petala'){p.y+=p.v*dt;p.x+=Math.sin(S.t*1.1+p.f)*22*dt+8*dt;if(p.y>735)S.ps[i]=nasce(i);px.save();px.translate(p.x,p.y);px.rotate(S.t*.9+p.f);px.fillStyle=`rgba(238,170,190,${.9*S.am*Math.min(1,(740-p.y)/40)})`;px.beginPath();px.ellipse(0,0,p.r,p.r*.55*Math.abs(Math.cos(S.t*1.3+p.f))+.8,0,0,7);px.fill();px.restore()}
  else{if(p.y<p.fim)p.y+=p.v*dt;else p.m=(p.m||0)+dt;const al=p.m?Math.max(0,1-(p.m-1.5)/2):1;if(al<=0)return;const q=p.y<p.fim;px.save();px.translate(p.x+(q?Math.sin(S.t*2+p.f)*14:0),p.y);px.rotate(q?S.t*2+p.f:p.f);px.globalAlpha=al*S.am;px.fillStyle=p.c;px.fillRect(-p.r/2,-p.r/4,p.r,p.r*(q?Math.abs(Math.cos(S.t*3+p.f))*.55+.1:.3));px.restore()}})}
 const ease=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
 function quadro(dt){const alvo=S.mov&&!S.esc?1:0;S.am+=(alvo-S.am)*Math.min(1,dt*3.2);if(Math.abs(S.am-alvo)<.004)S.am=alvo;S.t+=dt*Math.max(S.am,.0001);
  const h=S.hora/100;S.tr=ease(h/.5);S.no=ease((h-.5)/.5);const ch=ease((S.t-S.cam0)/3.2);S.ca=(S.livre!=null)?S.livre:(S.mov?(1-ch)*-(cf.cam||0):0);
  const e=S.t-S.ev0,du=cf.ev?cf.ev[1]:0;S.raj=0;let ev=0;if(id==='republica')ev=ease((e-1.2)/.5)*(1-ease((e-7.5)/.8));else if(id==='servidores')ev=e<du?1-e/du:0;else if(id==='quarto')ev=e<du?Math.max(0,Math.sin(e*7)>-.2?1:0):0;
  if(!S.mov&&id!=='republica')ev=0;gl.uniform1f(u.t,S.t%600);gl.uniform1f(u.am,S.am);gl.uniform1f(u.ca,S.ca);gl.uniform1f(u.z,cf.zoom+(cf.cam&&S.mov?.02*(1-ch):0));gl.uniform1f(u.tr,S.tr);gl.uniform1f(u.no,cf.clareia?(S.mov?ease(e/2.6):1):S.no);gl.uniform1f(u.ev,ev);gl.uniform1f(u.raj,S.raj);
  gl.drawArrays(gl.TRIANGLES,0,3);pinta(dt*S.am)}
 let ult=0;function roda(){if(S.roda)return;S.roda=1;ult=performance.now();const f=n=>{if(!S.vis||!S.ok){S.roda=0;return}const dt=Math.min(.05,(n-ult)/1000);ult=n;quadro(dt);requestAnimationFrame(f)};requestAnimationFrame(f)}
 S.passo=dt=>S.ok&&quadro(dt);
 new IntersectionObserver(e=>{S.vis=e[0].isIntersecting;if(!S.vis&&LUGAR.id===id)LUGAR.para();if(S.vis){S.ok?roda():abre().catch(()=>{const c=el.querySelector('.carr');if(c)c.textContent='A prévia animada não abriu. Esta é a imagem parada.'})}},{rootMargin:'120px'}).observe(el);
 el.addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(!b)return;const k=b.dataset.v;if(k==='mov')S.mov=!S.mov;else if(k==='esc')S.esc=!S.esc;else if(k==='cam'){S.mov=true;S.esc=0;S.cam0=S.t}else if(k==='ev'){S.mov=true;S.esc=0;S.ev0=S.t;if(id==='final')reinicia()}else if(k==='som')LUGAR.troca(id);else if(k==='f'){const q=el.querySelector('.palco');q.requestFullscreen&&q.requestFullscreen();return}else return;marca()});
 el.addEventListener('input',e=>{if(e.target.dataset.v==='hora'){S.hora=+e.target.value;const h=9+S.hora/100*11;el.querySelector('output').textContent=Math.floor(h)+'h'+(h%1>=.5?'30':'')}});
 marca();const q=el.querySelector('.palco');olho.observe(q);escala(q)}
