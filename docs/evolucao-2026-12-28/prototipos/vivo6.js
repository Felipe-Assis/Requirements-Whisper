/* Rodada 6: chegadas mais vivas, telas acesas e vapor, com a arte real do jogo. Precisa de kit.js e vivo.js antes deste arquivo.
   Texturas em prototipos/vivo6/<id>.js, na medida original da arte (1536 x 1024, ou a do plano). As coordenadas do shader são pixels da arte.
   Ar livre, de trás para a frente: céu sem nuvem (SA/SC) + nuvens que andam (N); árvores de longe (L.r peso, L.g fase); cenário rígido (A/C),
   completado com GA/GC atrás de tudo o que se mexe (P.b diz onde); copas e moitas (M.r); galhos perto da câmera (M.b), em outra distância.
   P.r peso do vento, P.g fase. L.b sombra das folhas no chão. X e J: luzes. O rígido nunca passa por deslocamento. */
const VIVO6_DADOS={},VIVO6={};
const VS6='attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
const COMUM6=`precision highp float;varying vec2 v;uniform float te,am,no,raj;uniform vec3 cam,fim;
 float h1(float n){return fract(sin(n*91.345)*47453.5453);}
 /* Rajada que atravessa o quadro da esquerda para a direita. A mesma conta existe em ventoJS6, para as folhas soltas. */
 float rajada(float x){float a=te*.62-x*.0021;return clamp(.46+.36*sin(a)+.24*sin(a*2.3+1.)+raj,.05,2.);}
 vec2 olhar(vec3 k){return k.xy+(v-.5)*vec2(k.z,k.z*.5625);}`;
/* luz: o que muda de cor ou claridade em cada lugar. p em pixels da arte, x = textura X. */
const LUZ6={
 mercado:`vec3 luz(vec3 c,vec2 p,vec3 x){float s=sin(te*1.7);c*=1.+no*am*(x.r*(.20*s*(p.x-640.)/220.+.05*sin(te*3.1))+x.g*.10*sin(te*.8+p.x*.004));return c;}`,
 cineclube:`vec3 luz(vec3 c,vec2 p,vec3 x){float f=.35+.65*no;float o=sin(p.x*.0125-te*1.9),o2=sin(p.x*.0125-te*1.9-.5);c*=1.+am*f*(x.r*.17*o+x.g*(.20*o2))*vec3(1.,.93,.78);
   /* a sessão: a cor do filme muda nas janelas de cima, em cortes como os de uma montagem */
   float u=te*.72,i=floor(u+.18*sin(u*2.1)),e=fract(u+.18*sin(u*2.1));vec3 a=vec3(.35+.5*h1(i),.42+.38*h1(i+7.),.55+.45*h1(i+3.));float br=(.62+.45*h1(i+11.))*(.9+.1*sin(te*23.+i));br*=mix(1.,.86+.14*smoothstep(0.,.25,e),1.);
   return mix(c,c*.62+a*br*(.30+.75*dot(c,vec3(.33))),x.b*am*(.22+.70*no));}`,
 torre:`uniform sampler2D J;
  float acesa(float ini,float per){float w=mod(te+ini,per);return 1.-smoothstep(0.,.14,w-per*.42)*(1.-smoothstep(0.,.14,w-per*.86));}
  vec3 luz(vec3 c,vec2 p,vec3 x){float dia=1.-no;
   if(x.r>.02&&dia>.01){float lado=step(774.,p.x),dx=(p.x-774.)*1.04;vec2 q=vec2(p.x*1.0417-lado*dx*.7-505.,(p.y-30.)*1.0417-lado*dx*mix(.55,.12,clamp((p.y-145.)/550.,0.,1.)));
    float n=texture2D(N,vec2(fract((q.x*1.15+te*26.+330.)/1750.),(q.y-60.)/620.)).r;c=mix(c,vec3(.84,.885,.94),n*.74*x.r*mix(1.,.6,lado)*am*dia);}
   if(no>.01){vec3 j=texture2D(J,p/vec2(1536.,1024.)).rgb;float ap=j.r*(1.-acesa(0.,17.))+j.g*(1.-acesa(3.5,23.))+j.b*(1.-acesa(10.5,21.));c=mix(c,vec3(.015,.05,.105)+c*vec3(.10,.11,.12),clamp(ap,0.,1.)*no*am);
    float li=1.-acesa(p.y>600.?8.:p.y>420.?2.:13.,19.);c+=x.b*li*no*am*vec3(.62,.46,.23)*(.75+.25*sin(p.x*.11));}
   c*=1.+x.g*no*am*.07*sin(te*1.3+p.x*.03);
   /* sol entre as folhas: aumenta quando a copa abre */
   float r=length(p-vec2(45.,28.));c+=vec3(1.,.86,.50)*dia*am*(.30*exp(-r*r/9000.)+.13*exp(-r*r/110000.))*(.5+.5*sin(te*1.1)*sin(te*.47+1.));return c;}`,
 saude:`float acesa(float ini,float per){float w=mod(te+ini,per);return 1.-smoothstep(0.,.14,w-per*.40)*(1.-smoothstep(0.,.14,w-per*.84));}
  vec3 luz(vec3 c,vec2 p,vec3 x){float ap=x.r*(1.-acesa(4.6,19.))+x.g*(1.-acesa(0.,25.))+x.b*(1.-acesa(13.,31.));return mix(c,vec3(.03,.06,.10)+c*vec3(.20,.22,.27),clamp(ap,0.,1.)*no*am);}`};
const FORA6=id=>COMUM6+`uniform sampler2D A,C,GA,GC,M,P,L,SA,SC,N,X;uniform vec4 nv,nw;uniform float temL,umb;
 vec2 uv(vec2 p){return 1.-abs(1.-abs(p/vec2(1536.,1024.)));}
 vec3 dia(vec2 q){vec3 a=texture2D(A,q).rgb;return no>.001?mix(a,texture2D(C,q).rgb,no):a;}
 vec3 tras(vec2 q){vec3 a=texture2D(GA,q).rgb;return no>.001?mix(a,texture2D(GC,q).rgb,no):a;}
 vec2 vento(vec2 p,vec2 w){if(w.x<.004)return vec2(0.);float g=rajada(p.x),f=w.y*6.2832,k=w.x*16.*am;if(w.y>.94)return vec2(sin(te*1.7)*(.55+.45*g),0.)*k;
  vec2 d=vec2(.50*g+(.32+.62*g)*sin(te*1.35+f+p.y*.004),(.10+.34*g)*sin(te*1.75+f*1.7+p.x*.013));
  d+=vec2(sin(te*4.3+p.y*.15+p.x*.05+f),cos(te*3.9+p.x*.16+f))*.15*(.4+g);return d*k;}
 vec2 nuvem(vec2 p,vec4 n){float y=(p.y-n.y)/(512.*n.x);vec2 c=texture2D(N,vec2(fract((p.x-te*n.z+n.w)/(2048.*n.x)),clamp(y,0.,1.))).rg;return vec2(max(0.,c.r-.045)*1.05*step(.004,y)*step(y,.996),c.g);}
 vec3 ceu(vec2 p,vec2 q){vec3 s=mix(texture2D(SA,q).rgb,texture2D(SC,q).rgb,no);vec2 b=nuvem(p,nw),a=nuvem(p,nv);
  vec3 cb=mix(mix(vec3(.80,.875,.96),vec3(.99,.995,1.),b.y),s+vec3(.050,.070,.125),no),ca=mix(mix(vec3(.80,.87,.95),vec3(1.),a.y),s+vec3(.075,.10,.165)*(.55+.6*a.y),no);
  s=mix(s,cb,b.x*mix(.80,.75,no));return mix(s,ca,a.x*mix(1.,.85,no));}
 /* sombra de nuvem sobre prédio e rua: faixa larga, borda macia */
 float sombra(vec2 p){float u=(p.x+p.y*.45-te*95.+umb)/330.;return smoothstep(.10,.80,sin(u)+.28*sin(u*2.7+p.y*.011)+.12*sin(p.x*.031+p.y*.02))*am*(1.-no);}
 ${LUZ6[id]}
 vec3 folhas(vec2 p,vec2 w,vec2 q){return dia(q)*(1.+am*(1.-.4*no)*min(w.x*2.2,1.)*rajada(p.x)*(.11*sin(p.x*.034-te*2.3+p.y*.019)+.05*sin(p.x*.11+p.y*.09-te*3.7)));}
 void main(){vec2 p=olhar(cam),z=olhar(vec3(fim.xy+(cam.xy-fim.xy)*1.16,fim.z*pow(cam.z/fim.z,1.5))),u=uv(p);
  vec3 l=texture2D(L,u).rgb,w=texture2D(P,u).rgb;vec2 q=temL>.5?uv(p-vento(p,l.rg)):u;vec3 m=texture2D(M,q).rgb;
  float k=temL>.5?texture2D(P,q).b:w.b;vec3 c=dia(q);if(k>.004)c=mix(c,tras(q),k);
  vec2 o=am*rajada(p.x)*vec2(6.5*sin(te*1.35+p.x*.006)+3.,3.*sin(te*1.1+p.x*.009));float s1=texture2D(L,uv(p-o)).b;c*=mix(clamp(s1/max(l.b,.2),.55,1.75),1.,no);
  c=luz(c,p,texture2D(X,u).rgb);
  float sb=1.-.26*sombra(p);vec3 ts=vec3(sb,mix(1.,sb,.94),mix(1.,sb,.80));c*=ts;
  if(m.g>.004)c=mix(c,ceu(p,u),m.g);
  vec2 qm=uv(p-vento(p,w.rg));float a=texture2D(M,qm).r;if(a>.004)c=mix(c,folhas(p,w.rg,qm)*ts,a);
  vec2 wz=texture2D(P,uv(z)).rg,qz=uv(z-vento(z,wz));a=texture2D(M,qz).b;if(a>.004)c=mix(c,folhas(z,wz,qz)*mix(vec3(1.),ts,.6),a);
  if(am<1.)c=mix(dia(u),c,am);
  gl_FragColor=vec4(c,1.);}`;
/* cam: de onde o olhar sai na chegada (centro x, centro y, largura vista). fim: onde ele para. nv e nw: nuvens de perto e de longe (tamanho, altura, px/s, início).
   solta: de onde saem folhas e pétalas e onde pousam. aves: faixa do céu. luzinhas: insetos em volta das lâmpadas, à noite. */
const CENAS6={
 mercado:{cam:[600,650,1130],fim:[768,421,1449],hora:0,nv:[.80,-78,30,-120],nw:[.52,18,15,500],umb:-420,temL:1,ev:['Vir uma rajada',4.5],
  solta:[{t:'petala',de:[20,215,320,400],y:[708,818],n:15,r:[8,12]},{t:'folha',de:[1150,30,1500,110],y:[690,815],n:5,r:[9,13]}],aves:[20,95],luzinhas:[[621,292,34],[1138,386,24],[700,446,22]],
  fala:['','O salão do Mercado das Oficinas está cheio. Joice guardou um lugar para você.'],ops:['Ir direto ao salão.','Passar primeiro pelas bancas da entrada.']},
 cineclube:{cam:[768,366,1300],fim:[768,540,1449],hora:100,nv:[.95,-60,24,0],nw:[.62,60,12,700],umb:300,ev:['Vir uma rajada',4.5],
  solta:[{t:'petala',de:[70,330,390,560],y:[895,938],n:9,r:[8,12]},{t:'petala',de:[1060,350,1440,560],y:[905,940],n:8,r:[8,12]},{t:'folha',de:[40,40,320,150],y:[892,935],n:5,r:[9,13]}],luzinhas:[[460,622,26],[998,622,26],[617,556,24],[812,556,24]],
  fala:['','É dia de sessão no cineclube. O público já ocupa as fileiras.'],ops:['Entrar.','Ficar mais um minuto na calçada.']},
 torre:{cam:[768,592,1530],fim:[768,474,1500],hora:0,nv:[1.0,-40,34,300],nw:[.60,150,17,900],umb:-300,ev:['Vir uma rajada',4.5],
  solta:[{t:'folha',de:[60,60,480,380],y:[858,892],n:19,r:[7,11],c:1}],aves:[60,240],
  fala:['','Segunda-feira. A torre de vidro do Grupo Vértice reflete o céu do Rio, e as catracas do saguão não param de apitar.'],ops:['Entrar pela porta giratória.','Olhar para cima mais um pouco.']},
 saude:{cam:[768,588,1536],fim:[768,432,1420],hora:0,nv:[.92,-60,32,120],nw:[.62,150,16,300],umb:-150,ev:['Vir uma rajada',4.5],
  solta:[{t:'folha',de:[30,20,500,170],y:[715,822],n:16,r:[7,11],c:1}],aves:[24,100],luzinhas:[[1240,548,24]],
  fala:['','Após um trajeto de ônibus e muita expectativa, você chega ao prédio onde será desenvolvido o novo sistema web para a área da saúde.'],ops:['Entrar.','Respirar fundo antes de entrar.']}};
for(const id in CENAS6)Object.assign(CENAS6[id],{noite:1,chega:3.4,fs:FORA6(id),tex:['A','C','GA','GC','M','P','L','SA','SC','N','X','J'],arte:[1536,1024]});
/* Telas acesas. Cada monitor tem um conteúdo pintado num quadro pequeno (T), encaixado na tela por homografia (H) só onde a máscara K deixa:
   cadeira e monitor da frente continuam na frente. L1 a L3: até onde vai a luz de cada um dos nove. G: a sala com a luz do teto apagada. */
const TELAS6=[[[-62,492],[41,472],[65,579],[-38,616]],[[68,466],[160,450],[176.5,528],[87,557.5]],[[483,408.5],[558.5,408.5],[560,455.5],[482,455.5]],[[580.7,409],[641,409],[641.8,453.4],[580.4,453.4]],[[743.6,407.4],[808.6,409],[806.6,455.6],[740.4,453.6]],[[885.3,430.8],[967.5,438.7],[961,503],[878.7,490.8]],[[920.8,414.2],[982.5,420.3],[978.8,477.4],[917,471]],[[1085,452],[1198.4,461.4],[1189.4,545.4],[1076.6,527.6]],[[1209.6,531],[1318.6,526],[1328,597.6],[1218,603.6]]];
/* o que passa em cada tela: tipo e segundos. Só coisas que andam sozinhas, porque as cadeiras estão vazias. */
const FITA6=[[['testes',11],['tarefas',6]],[['grafico',10],['codigo',8]],[['codigo',9],['copia',7]],[['grafico',8],['testes',10]],[['testes',10],['grafico',7]],[['codigo',9],['tarefas',6],['testes',10]],[['copia',9],['codigo',8]],[['testes',10],['grafico',8],['codigo',7]],[['grafico',8],['copia',7],['tarefas',6]]];
const LINHAS6=[['0','# acompanhamento do participante','c'],['0','def dias_sem_fumar(pessoa):','f'],['1','inicio = pessoa.data_inicio','n'],['1','hoje = data_de_hoje()','n'],['1','return (hoje - inicio).dias','r'],['0','',''],['0','def proximo_retorno(pessoa):','f'],['1','if pessoa.faltou:','r'],['2','avisar_equipe(pessoa)','n'],['2','return em_dias(7)','r'],['1','return em_dias(30)','r'],['0','',''],['0','# aviso no celular','c'],['0','def lembrete(pessoa):','f'],['1','hora = pessoa.hora_escolhida','n'],['1','if hora is None:','r'],['2','hora = "09:00"','s'],['1','agendar(hora, "Seu diário")','s'],['0','',''],['0','def salvar_diario(texto):','f'],['1','if not texto.strip():','r'],['2','return "Escreva algo antes"','s'],['1','banco.guardar(texto)','n'],['0','','']];
const TESTES6=['cadastro','entrada','diario','lembrete','retorno','relatorio','permissoes','exportar'];
/* cor que a tela joga na sala, por conteúdo */
const COR6={codigo:[.17,.29,.50],testes:[.14,.35,.32],certo:[.34,.88,.56],grafico:[.74,.86,1],tarefas:[1,.93,.76],copia:[.20,.46,1]};
function tela6(g,m){const W=320,H=200,t=m.t,k=m.k,cl=k==='grafico'||k==='tarefas';g.setTransform(1,0,0,1,10,10);const bg={codigo:'#142231',testes:'#0f2a28',grafico:'#eef4fb',tarefas:'#fbf5e6',copia:'#123a86'}[k];g.fillStyle=bg;g.fillRect(-10,-10,340,220);
 const T=(s,x,y,c,f)=>{g.fillStyle=c;g.font=f||'600 15px Consolas,monospace';g.fillText(s,x,y)};g.textBaseline='alphabetic';
 /* abas: a clara é a que está aberta */
 g.fillStyle=cl?'#cfdbe6':'#0b1520';g.fillRect(-10,-10,340,34);m.f.forEach((a,i)=>{const w=300/m.f.length,on=i===m.i;g.fillStyle=on?bg:cl?'#b9c8d6':'#1a2a3a';g.fillRect(4+i*w,2,w-6,on?24:20);T({codigo:'Código',testes:'Testes',grafico:'Acessos',tarefas:'Tarefas',copia:'Cópia'}[a[0]],12+i*w,18,cl?'#24384a':on?'#e3eefb':'#8ea6bd','600 13px Segoe UI,sans-serif')});
 if(k==='codigo'){const c={c:'#7f9bb0',f:'#8fd0ff',n:'#dbe7f2',r:'#f0a8c8',s:'#f2cf86'},a=m.n%LINHAS6.length;for(let j=0;j<9;j++){const l=LINHAS6[(a+j)%LINHAS6.length],y=46+j*18.5;if(j>5&&l[1]){g.fillStyle='#1f5a4688';g.fillRect(30,y-14,292,18.5)}T(String((a+j)%99+12),4,y,'#5c7389','13px Consolas,monospace');T(l[1],34+l[0]*16,y,c[l[2]])}}
 else if(k==='testes'){const n=Math.min(m.n,TESTES6.length);for(let j=0;j<n;j++){const y=48+j*18;T('ok',6,y,'#6ff0a4','700 15px Consolas,monospace');T(TESTES6[j],38,y,'#d3ece4');g.fillStyle='#2f6f5f';g.fillRect(170,y-9,130,7);g.fillStyle='#62d99a';g.fillRect(170,y-9,130*Math.min(1,.5+(j*37%50)/100),7)}
  if(m.n>TESTES6.length){g.fillStyle='#0f2a28';g.fillRect(-10,28,340,190);g.fillStyle='#0f2a28';g.fillRect(-10,28,340,190);g.fillStyle='#3fd884';g.fillRect(-10,64,340,84);T('8 testes passaram',36,116,'#06301c','700 28px Segoe UI,sans-serif')}else if(m.n%2)T('_',6,48+n*18,'#bff5d6')}
 else if(k==='grafico'){T('Acessos por hora',8,46,'#24384a','700 16px Segoe UI,sans-serif');g.fillStyle='#c5d3e0';for(let j=0;j<4;j++)g.fillRect(8,70+j*36,304,1.5);for(let j=0;j<12;j++){const at=j===m.n%12,h=(26+((j*53+m.s*17)%70)+18*Math.sin(j*.7))*Math.min(1,Math.max(.06,(m.n-j)/2+.4));g.fillStyle=j<=m.n?(at?'#e8833a':'#2f7fc4'):'#d6e1ec';g.fillRect(12+j*25,180-h,18,h)}}
 else if(k==='tarefas'){T('Tarefas da semana',8,46,'#4a3b1c','700 16px Segoe UI,sans-serif');['Revisar o cadastro','Testar no celular','Responder à equipe','Atualizar o manual','Marcar a conversa'].forEach((s,j)=>{const y=74+j*25,ok=j<m.n;g.fillStyle=ok?'#2f9d63':'#fff';g.fillRect(8,y-14,17,17);g.strokeStyle='#7c6a3f';g.lineWidth=1.5;g.strokeRect(8,y-14,17,17);if(ok){g.strokeStyle='#fff';g.lineWidth=3;g.beginPath();g.moveTo(11,y-6);g.lineTo(15,y-1);g.lineTo(22,y-11);g.stroke()}T(s,34,y,ok?'#8b7d5c':'#3a2f17','600 16px Segoe UI,sans-serif')})}
 else{const v=Math.min(100,m.n*7);T('Cópia de segurança',20,74,'#fff','700 22px Segoe UI,sans-serif');T(v<100?v+'%':'Concluída',20,150,'#d6e6ff','600 20px Segoe UI,sans-serif');g.fillStyle='#0c2759';g.fillRect(20,94,280,26);g.fillStyle='#7db4ff';g.fillRect(23,97,274*v/100,20)}}
/* quadrado unitário -> quatro cantos, invertido: pixel da arte -> ponto da tela */
function homo6(q){const[[a,b],[c,d],[e,f],[g,h]]=q,sx=a-c+e-g,sy=b-d+f-h,x1=c-e,x2=g-e,y1=d-f,y2=h-f,D=x1*y2-x2*y1,G=(sx*y2-x2*sy)/D,I=(x1*sy-sx*y1)/D,m=[c-a+G*c,g-a+I*g,a,d-b+G*d,h-b+I*h,b,G,I,1],[A,B,C,E,F,J,K,L,M]=m;
 return[F*M-J*L,J*K-E*M,E*L-F*K,C*L-B*M,A*M-C*K,B*K-A*L,B*J-C*F,C*E-A*J,A*F-B*E]}
const PASSO6={codigo:.55,testes:.62,grafico:.5,tarefas:1,copia:.45};
CENAS6.telas={arte:[1536,1024],cam:[768,500,1536],fim:[935,498,1080],hora:100,noite:1,chega:3.4,tex:['A','C','K','G','L1','L2','L3'],vistas:['Apagar a luz da sala','Acender a luz da sala'],ev:['Trocar as telas',1],
 fala:['','A equipe já foi embora. As telas continuam trabalhando sozinhas.'],ops:['Conferir o resultado dos testes.','Deixar para amanhã.'],
 fs:COMUM6+`uniform sampler2D A,C,K,G,L1,L2,L3,T;uniform vec3 cor[9];uniform mat3 H[9];uniform float lu;
 void main(){vec2 p=olhar(cam),q=p/vec2(1536.,1024.);vec3 n=texture2D(C,q).rgb,g=texture2D(G,q).rgb*1.25;n*=mix(g,vec3(1.),lu);vec3 c=mix(texture2D(A,q).rgb,n,no);
  vec3 a=texture2D(L1,q).rgb,b=texture2D(L2,q).rgb,d=texture2D(L3,q).rgb;vec3 l=cor[0]*a.r+cor[1]*a.g+cor[2]*a.b+cor[3]*b.r+cor[4]*b.g+cor[5]*b.b+cor[6]*d.r+cor[7]*d.g+cor[8]*d.b;l*=1.6;
  float f=mix(.16,mix(4.6,1.1,lu),no);c=c*(1.+l*f)+l*mix(.01,.055,no);c=mix(c,1.-exp(-c*1.35),smoothstep(.5,1.1,max(c.r,max(c.g,c.b)))*clamp(dot(l,vec3(1.5)),0.,1.)*no);
  vec4 k=texture2D(K,q);if(k.r>.004){float id=floor((k.g*255.-12.)/25.+.5);vec3 t=vec3(0.);
   for(int i=0;i<9;i++)if(abs(float(i)-id)<.5){vec3 h=H[i]*vec3(p,1.);vec2 s=clamp(h.xy/h.z,-.02,1.02);float r=floor(id/3.);t=texture2D(T,(vec2(10.,10.)+s*vec2(320.,200.)+vec2((id-r*3.)*340.,r*220.))/1024.,-.7).rgb;t*=1.-.16*dot(s-.5,s-.5)*2.;}
   t=mix(t*.88+.05,t*1.04,no);c=mix(c,t,k.r);}
  gl_FragColor=vec4(c,1.);}`,
 inicia(S,gl,u){const c=document.createElement('canvas');c.width=340;c.height=220;S.cg=c.getContext('2d');S.tt=gl.createTexture();S.un=this.tex.length;gl.activeTexture(gl.TEXTURE0+S.un);gl.bindTexture(gl.TEXTURE_2D,S.tt);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,false);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,1024,1024,0,gl.RGBA,gl.UNSIGNED_BYTE,null);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.uniform1i(u('T'),S.un);
  const h=new Float32Array(81);TELAS6.forEach((q,i)=>{const m=homo6(q),e=Math.abs(m[8])||1;m.forEach((v,k)=>{h[i*9+k]=v/e})});gl.uniformMatrix3fv(u('H[0]'),false,h);
  S.cor=new Float32Array(27);S.lu=0;S.ms=FITA6.map((f,i)=>{const m={f,i:0,k:f[0][0],s:i,t:(i*2.3)%5,x:0,n:3+i%4,nova:1};return m})},
 aoEv(S){S.ms.forEach((m,i)=>{m.troca=i*.09})},
 quadro(S,gl,u,da){let mudou=0;gl.activeTexture(gl.TEXTURE0+S.un);S.ms.forEach((m,i)=>{m.t+=da;m.x+=da;if(m.troca!==undefined){m.troca-=da;if(m.troca<=0){m.troca=undefined;m.t=99}}
   if(m.t>m.f[m.i][1]){m.i=(m.i+1)%m.f.length;m.k=m.f[m.i][0];m.t=0;m.x=0;m.n=m.k==='codigo'?(i*5)%24:0;m.s=(m.s*7+3)%31;m.nova=1}
   const ps=PASSO6[m.k]*(1+.13*(i%3));if(m.x>ps){m.x-=ps;m.n++;m.nova=1}
   if(m.nova){m.nova=0;mudou=1;tela6(S.cg,m);gl.texSubImage2D(gl.TEXTURE_2D,0,i%3*340,(i/3|0)*220,gl.RGBA,gl.UNSIGNED_BYTE,S.cg.canvas)}
   const c=COR6[m.k==='testes'&&m.n>TESTES6.length?'certo':m.k],v=da?Math.min(1,da*9):S.lig?0:1;for(let j=0;j<3;j++)S.cor[i*3+j]+=(c[j]*(m.k==='copia'?.8+.03*Math.min(14,m.n):1)-S.cor[i*3+j])*v});S.lig=1;
  if(mudou)gl.generateMipmap(gl.TEXTURE_2D);S.lu=S.vel<.01?S.vista:S.lu+(S.vista-S.lu)*Math.min(1,da*5);gl.uniform1f(u('lu'),S.lu);gl.uniform3fv(u('cor[0]'),S.cor)}};
/* Vapor. Um ruído que sobe e se entorta, preso à boca da xícara embaixo e solto em cima. Nada da arte se desloca por causa dele.
   Mesa: arte 1600 x 900 (A dia, C noite); GA/GC folhagem atrás dos caixilhos; M.r vidro onde a árvore balança, M.g peso, M.b vidro inteiro; S sol na mesa.
   Balcão: recorte do salão do Casarão (B dia, D noite), que começa em 790,190 da arte e tem 740 x 416. */
CENAS6['cafe-vapor']={arte:[1600,900],fim:[800,450,1600],chega:0,hora:0,noite:1,tex:['A','C','B','D','GA','GC','M','S'],vistas:['Ver a mesa','Ver o balcão'],ev:['Mais vapor',5],vidro:1,
 fala:['','O café acabou de chegar à mesa e ainda está quente.'],ops:['Beber agora.','Esperar esfriar um pouco.'],
 fs:COMUM6+`uniform sampler2D A,C,B,D,GA,GC,M,S;uniform float vi,ca;
 float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
 float rn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+vec2(1.,1.)),f.x),f.y);}
 float nu(vec2 p){return rn(p)*.55+rn(p*2.03+7.1)*.28+rn(p*4.1+3.7)*.17;}
 /* o: boca de onde sai; r: meia largura da boca; H: altura; f: força; k: diferença entre um vapor e outro */
 float vapor(vec2 p,vec2 o,float r,float H,float f,float k){float h=(o.y-p.y)/H,x=(p.x-o.x)/r;if(h<-.05||h>1.25||abs(x)>4.6||f<.01)return 0.;h=max(h,0.);float t=te*ca+k*13.;
  x-=(nu(vec2(k,h*1.7-t*.34))-.5)*3.6*h+(nu(vec2(k+9.,h*4.4-t*.62))-.5)*1.5*h+.55*h*h*(rajada(o.x)-.4);
  float w=mix(.80,1.75,h),e=exp(-pow(abs(x)/w,2.4)*1.5);
  vec2 q=vec2(x*1.05+k*3.,h*2.5-t*.55);q+=(vec2(nu(q*1.3+t*.10),nu(q*1.3+5.2))-.5)*1.5;
  float a=nu(q),fio=pow(1.-abs(2.*nu(q*vec2(1.5,.62)+11.)-1.),4.);
  float d=smoothstep(.26,.70,a)*.80+fio*.70*smoothstep(.0,.16,h)+.30*exp(-h*16.)*smoothstep(.25,.6,a);
  return clamp(d*e*smoothstep(0.,.035,h)*(1.-smoothstep(.34,1.12,h+(a-.5)*.5))*f,0.,1.);}
 vec3 mesa(vec2 p){vec2 q=p/vec2(1600.,900.);vec3 c=mix(texture2D(A,q).rgb,texture2D(C,q).rgb,no);vec4 m=texture2D(M,q);
  if(m.r>.004){float g=rajada(p.x),k=m.g*8.*am;vec2 d=vec2(.45*g+(.35+.55*g)*sin(te*1.35+p.y*.007+p.x*.004),(.12+.3*g)*sin(te*1.75+p.x*.016))*k;d+=vec2(sin(te*4.1+p.y*.13+p.x*.05),cos(te*3.7+p.x*.15))*.16*(.4+g)*k;
   vec2 u=(p-d-vec2(144.,0.))/vec2(512.,384.);u.y=abs(u.y);vec3 v=mix(texture2D(GA,u).rgb,texture2D(GC,u).rgb,no);v*=1.+am*(1.-.4*no)*min(m.g*1.6,1.)*g*.10*sin(p.x*.05-te*2.3+p.y*.03);c=mix(c,v,m.r);}
  vec3 s=texture2D(S,q).rgb;if(s.g>.01){float g=rajada(p.x);vec2 o=am*vec2(7.*sin(te*1.1+p.x*.004)+5.*g,4.*sin(te*.9+p.x*.007));c*=mix(1.,clamp(texture2D(S,q-o/vec2(1600.,900.)).r/max(s.r,.2),.55,1.7),s.g*(1.-no));}
  float f=am*(1.+.75*raj),v1=vapor(p,vec2(459.,549.),50.,285.*(1.+.18*raj),f,1.),v2=vapor(p,vec2(1121.,555.),50.,300.*(1.+.18*raj),f,2.6);
  /* a luz vem da janela, à esquerda: o vapor clareia desse lado. À noite, é a luminária quem o ilumina. */
  vec3 cv=mix(vec3(1.,.965,.89),vec3(1.,.87,.68),no);c=mix(c,cv,v1*mix(.92,.62,no));return mix(c,cv,v2*mix(.80,.66,no));}
 vec3 balcao(vec2 p){vec2 a=vec2(790.,190.)+p*.4625,q=p/vec2(1600.,900.);vec3 c=mix(texture2D(B,q).rgb,texture2D(D,q).rgb,no);
  /* a máquina solta vapor em ciclos: jato no leite, depois um fiapo */
  float w=mod(te+2.,8.5),j=smoothstep(0.,.5,w)*(1.-smoothstep(3.2,5.2,w))+raj*1.2,f=am;
  float v=vapor(a,vec2(1171.,508.),17.,150.,f*(.45+1.1*j),4.),x=vapor(a,vec2(1072.,489.),12.,88.,f*(.35+.7*j),5.3),y=vapor(a,vec2(1105.,489.),12.,88.,f*(.35+.7*j),6.7),z=vapor(a,vec2(1209.,527.),11.,105.,f*.95,7.9),t=vapor(a,vec2(1098.,432.),46.,95.,f*(.18+.55*j),9.1);
  vec3 cv=mix(vec3(1.,.96,.88),vec3(1.,.90,.74),no);c=mix(c,cv,t*.55);c=mix(c,cv,x*.75);c=mix(c,cv,y*.75);c=mix(c,cv,v*.88);return mix(c,cv,z*.8);}
 void main(){vec2 p=v*vec2(1600.,900.);vec3 c=vi<.999?mesa(p):vec3(0.);if(vi>.001)c=mix(c,balcao(p),vi);gl_FragColor=vec4(c,1.);}`,
 inicia(S,gl,u){S.vi=0;S.pt=[...Array(16)].map((_,i)=>({x:160+R6()*480,y:R6()*520,v:34+R6()*26,f:R6()*6,g:R6()*6,vg:(R6()-.5)*2.6,r:5+R6()*4,i}))},
 quadro(S,gl,u,da){S.vi=S.vel<.01?S.vista:Math.abs(S.vista-S.vi)<.004?S.vista:S.vi+(S.vista-S.vi)*Math.min(1,da*6);gl.uniform1f(u('vi'),liso6(S.vi));gl.uniform1f(u('ca'),1)},
 /* pétalas do lado de fora: a máscara do vidro esconde o que passaria na frente do caixilho */
 pinta(g,S,da){const al=S.am*(1-liso6(S.vi*2));if(al<.01||!S.mvid)return;for(const p of S.pt){const w=ventoJS6(S,p.x);p.f+=da*(1.6+w);p.x+=da*(8+38*w+22*Math.sin(p.f));p.y+=da*p.v*(1.05-.4*Math.cos(p.f*2));p.g+=da*p.vg;if(p.y>530||p.x>665){p.y=-10-R6()*40;p.x=110+R6()*430}
   const a=.3+.7*Math.abs(Math.cos(p.f*1.25+p.i));g.save();g.translate(p.x,p.y);g.rotate(p.g);g.scale(p.r/27,p.r/27*a);if(S.no<.99){g.globalAlpha=al;g.drawImage(figura6('petala',p.i,0),-32,-32)}if(S.no>.01){g.globalAlpha=al*S.no;g.drawImage(figura6('petala',p.i,1),-32,-32)}g.restore()}
  g.globalAlpha=1;g.globalCompositeOperation='destination-in';g.drawImage(S.mvid,0,0,1600,900);g.globalCompositeOperation='source-over'}};
const R6=Math.random,liso6=x=>{x=Math.max(0,Math.min(1,x));return x*x*(3-2*x)};
const ventoJS6=(S,x)=>{const a=S.te*.62-x*.0021;return Math.max(.05,Math.min(2,.46+.36*Math.sin(a)+.24*Math.sin(a*2.3+1)+S.raj))};
/* Folhas e pétalas pintadas uma vez, em claro e em escuro; depois só mudam de lugar, giro e largura. */
const FIG6={};function figura6(t,i,esc){const k=t+i+esc;if(FIG6[k])return FIG6[k];const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d');g.translate(32,32);
 const cor=t==='petala'?[['#f7b6c4','#e27f9b'],['#f9c9d2','#e990a6'],['#ef9db3','#cf6586']][i%3]:t==='amarela'?[['#d9cf3a','#8d8a17'],['#b9c234','#6f7d1a'],['#e3c338','#a07d18']][i%3]:[['#93a83a','#4f6a1f'],['#b5b63c','#737a1f'],['#6f9136','#3c5a1e']][i%3];
 const gr=g.createLinearGradient(-20,-14,20,16);gr.addColorStop(0,cor[0]);gr.addColorStop(1,cor[1]);g.fillStyle=gr;g.beginPath();
 if(t==='petala'){g.moveTo(-24,0);g.bezierCurveTo(-14,-20,14,-20,25,-5);g.quadraticCurveTo(20,0,25,6);g.bezierCurveTo(14,20,-14,18,-24,0)}else{g.moveTo(-27,3);g.bezierCurveTo(-12,-20,12,-17,28,-2);g.bezierCurveTo(12,15,-10,17,-27,3)}
 g.fill();g.lineWidth=2;g.strokeStyle=t==='petala'?'#b9587a88':'#3f4f16aa';g.stroke();g.beginPath();g.moveTo(-24,2);g.quadraticCurveTo(0,-3,t==='petala'?10:24,-1);g.lineWidth=1.6;g.stroke();
 if(esc){g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-atop';g.fillStyle='#10183a90';g.fillRect(0,0,64,64)}return FIG6[k]=c}
function semeia6(S,cf){S.ps=[];(cf.solta||[]).forEach(s=>{for(let i=0;i<s.n;i++){const p={s,i};solta6(p);p.y+=R6()*(p.fim-p.y);p.x+=R6()*160;if(i%3===0){p.y=p.fim;p.chao=R6()*5}S.ps.push(p)}});S.aves=null;S.ave0=1.2}
function solta6(p){const s=p.s,d=s.de;p.x=d[0]+R6()*(d[2]-d[0]);p.y=d[1]+R6()*(d[3]-d[1]);p.fim=s.y[0]+R6()*(s.y[1]-s.y[0]);p.r=(s.r[0]+R6()*(s.r[1]-s.r[0]))*(.72+.5*(p.fim-s.y[0])/(s.y[1]-s.y[0]+1));p.v=46+R6()*38;p.f=R6()*6.28;p.g=R6()*6.28;p.vg=(R6()<.5?-1:1)*(.7+R6()*1.3);p.chao=0;p.nasce=0;p.dura=5+R6()*6}
/* dt já vem zerado quando há escolha: tudo fica onde está. */
function soltas6(g,S,cf,dt){const no=S.no;for(const p of S.ps){
  if(!p.chao){const w=ventoJS6(S,p.x);p.nasce=Math.min(1,p.nasce+dt*2);p.f+=dt*(1.7+w*.8);p.x+=dt*(14+58*w+34*Math.sin(p.f));p.y+=dt*p.v*(1.05-.35*Math.cos(p.f*2)+(w>1.1?-.25:0));p.g+=dt*p.vg*(1+w*.9);if(p.y>=p.fim){p.y=p.fim;p.chao=.001}}
  else{p.chao+=dt;const w=ventoJS6(S,p.x)-1.02;if(w>0){p.x+=dt*w*70;p.g+=dt*w*2}if(p.chao>p.dura||p.x>1570)solta6(p)}
  const pousa=p.chao?1:Math.max(0,1-(p.fim-p.y)/50),al=Math.min(1,p.nasce+(p.chao?1:0))*(p.chao?Math.min(1,(p.dura-p.chao)/1.2):1)*S.am;if(al<=.01)continue;
  if(pousa>0){g.globalAlpha=al*pousa*(.30-.12*no);g.fillStyle='#10131c';g.beginPath();g.ellipse(p.x+2+(p.fim-p.y)*.25,p.fim+p.r*.22,p.r*.95,p.r*.32,0,0,7);g.fill()}
  const ach=p.chao?.46:.30+.70*Math.abs(Math.cos(p.f*1.25+p.i));g.save();g.translate(p.x,p.y);g.scale(1,p.chao?.62:1);g.rotate(p.g);g.scale(p.r/27,p.r/27*ach);const t=p.s.c?'amarela':p.s.t;
  if(no<.99){g.globalAlpha=al;g.drawImage(figura6(t,p.i,0),-32,-32)}if(no>.01){g.globalAlpha=al*no;g.drawImage(figura6(t,p.i,1),-32,-32)}g.restore()}
 if(cf.luzinhas&&no>.05)cf.luzinhas.forEach((l,j)=>{for(let i=0;i<4;i++){const t=S.te*(1.5+.35*i)+i*2.1+j,a=S.am*no*(.55+.45*Math.sin(t*2.7)),x=l[0]+Math.sin(t*1.3)*l[2]*(.55+.2*i)+Math.sin(t*3.7)*5,y=l[1]+Math.cos(t*1.7+i)*l[2]*.42;g.globalAlpha=Math.max(0,a)*.85;g.fillStyle='#ffe9b0';g.beginPath();g.arc(x,y,1.5,0,7);g.fill()}});g.globalAlpha=1}
/* Um bando passa de vez em quando, só no céu: a máscara do céu apaga o que ficaria na frente do prédio. */
function aves6(g,S,cf,dt){if(!cf.aves||!S.mceu||S.no>.6)return false;if(!S.aves){S.ave0-=dt;if(S.ave0>0)return false;const n=5+(R6()*3|0),y=cf.aves[0]+R6()*(cf.aves[1]-cf.aves[0])+30;S.aves={x:-60,y,v:92+R6()*24,b:[...Array(n)].map((_,i)=>({dx:-Math.ceil(i/2)*(30+R6()*12),dy:(i%2?-1:1)*Math.ceil(i/2)*(9+R6()*7),f:R6()*6,r:9+R6()*4}))}}
 const a=S.aves;a.x+=a.v*dt;if(a.x>1900){S.aves=null;S.ave0=9+R6()*8;return false}g.strokeStyle='#33445c';g.lineCap='round';g.globalAlpha=.86*S.am*(1-S.no/.6);
 a.b.forEach(b=>{const x=a.x+b.dx,y=a.y+b.dy+Math.sin(S.te*.8+b.f)*5-a.x*.018,c=Math.sin(S.te*.55+b.f),q=c>-.2?Math.sin(S.te*8.5+b.f):.25,r=b.r;g.lineWidth=r*.2;g.beginPath();g.moveTo(x-r,y-q*r*.62);g.quadraticCurveTo(x-r*.42,y-r*.30-q*r*.2,x,y);g.quadraticCurveTo(x+r*.42,y-r*.30-q*r*.2,x+r,y-q*r*.62);g.stroke()});
 g.globalAlpha=1;g.globalCompositeOperation='destination-in';g.drawImage(S.mceu,0,0,1536,1024);g.globalCompositeOperation='source-over';return true}
function montaVivo6(el){const id=el.dataset.vivo6,cf=CENAS6[id];if(!cf||el.dataset.pronto)return;el.dataset.pronto=1;
 const DUR=cf.chega,quieto=matchMedia('(prefers-reduced-motion:reduce)'),h0=cf.hora||0,rel=h=>{const x=9+h/100*11;return Math.floor(x)+'h'+(x%1>=.5?'30':'')};
 el.innerHTML=`<div class="palco vv"><img class="base" src="prototipos/vivo6/${id}.webp" alt=""><canvas width="1600" height="900" style="visibility:hidden"></canvas><canvas class="pt" width="1600" height="900"></canvas><div class="t" style="background:none"></div><span class="carr">Carregando a cena</span></div>
 <div class="ctl"><button type="button" data-v="mov" aria-pressed="true">Com movimento</button>${DUR?'<button type="button" data-v="cam">Repetir a chegada</button>':''}${cf.vistas?`<button type="button" data-v="vis">${cf.vistas[1]}</button>`:''}${cf.ev?`<button type="button" data-v="ev">${cf.ev[0]}</button>`:''}<button type="button" data-v="esc" aria-pressed="false">Mostrar uma escolha</button><button type="button" data-v="f">Tela cheia</button>${cf.noite?`<label class="hora">Hora do dia <input type="range" min="0" max="100" value="${h0}" data-v="hora" aria-label="Hora do dia"><output>${rel(h0)}</output></label>`:''}</div>`;
 const palco=el.querySelector('.palco'),[cv,pt]=el.querySelectorAll('canvas'),px=pt.getContext('2d'),tx=el.querySelector('.t'),bot=k=>el.querySelector(`[data-v="${k}"]`);
 /* te: tempo do lugar, que só corre com movimento e sem escolha na tela. am: quanto do movimento aparece. cam: segundos desde o começo da chegada. */
 const S={mov:!quieto.matches,esc:0,cam:quieto.matches?DUR:0,te:0,am:quieto.matches?0:1,vel:quieto.matches?0:1,ev0:-99,raj:0,hora:h0,no:0,vista:0,vis:false,ok:false,suja:1,ps:[]};VIVO6[id]=S;let gl,u,sujo2d=0;
 const chegando=()=>S.ok&&S.mov&&!S.esc&&S.cam<DUR;
 const aviso=t=>{let c=el.querySelector('.carr');if(!c){c=document.createElement('span');c.className='carr';palco.append(c)}c.textContent=t};
 const marca=()=>{const b=bot('mov');b.setAttribute('aria-pressed',S.mov);b.textContent=S.mov?'Com movimento':'Sem movimento';const e=bot('esc');e.setAttribute('aria-pressed',!!S.esc);e.textContent=S.esc?'Tirar a escolha':'Mostrar uma escolha';if(cf.vistas)bot('vis').textContent=cf.vistas[S.vista?0:1];
  tx.innerHTML=S.esc?fala(...cf.fala)+menu(cf.ops.map(o=>[o,'']),'conv so')+rap():'';S.suja=1;roda()};
 const pula=()=>{S.cam=DUR;S.suja=1};
 function prepara(){gl=cv.getContext('webgl',{alpha:false,preserveDrawingBuffer:true});if(!gl)throw Error('sem webgl');
  const sh=(k,s)=>{const x=gl.createShader(k);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw Error(id+': '+gl.getShaderInfoLog(x));return x};
  const pr=gl.createProgram();gl.attachShader(pr,sh(gl.VERTEX_SHADER,VS6));gl.attachShader(pr,sh(gl.FRAGMENT_SHADER,cf.fs));gl.linkProgram(pr);if(!gl.getProgramParameter(pr,gl.LINK_STATUS))throw Error(gl.getProgramInfoLog(pr));gl.useProgram(pr);
  gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer());gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);const a=gl.getAttribLocation(pr,'a');gl.enableVertexAttribArray(a);gl.vertexAttribPointer(a,2,gl.FLOAT,false,0,0);
  const g={};u=n=>n in g?g[n]:g[n]=gl.getUniformLocation(pr,n)}
 async function abre(){if(S.abrindo)return;S.abrindo=1;prepara();
  await new Promise((ok,no)=>{const s=document.createElement('script');s.src='prototipos/vivo6/'+id+'.js';s.onload=ok;s.onerror=no;document.head.append(s)});
  const d=VIVO6_DADOS[id],im=await Promise.all(cf.tex.map(n=>d[n]?carrega(d[n]):null));delete VIVO6_DADOS[id];
  im.forEach((x,i)=>{vivoTex(gl,i,x);gl.uniform1i(u(cf.tex[i]),i)});
  if(cf.nv){gl.uniform4f(u('nv'),...cf.nv);gl.uniform4f(u('nw'),...cf.nw);gl.uniform1f(u('temL'),cf.temL||0);gl.uniform1f(u('umb'),cf.umb)}gl.uniform3f(u('fim'),...cf.fim);
  if(cf.aves){const c=document.createElement('canvas');c.width=768;c.height=512;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im[cf.tex.indexOf('M')],0,0,768,512);const q=g.getImageData(0,0,768,512),b=q.data;for(let i=0;i<b.length;i+=4){b[i+3]=b[i+1]*(1-Math.max(b[i],b[i+2])/255);b[i]=b[i+1]=b[i+2]=0}g.putImageData(q,0,0);S.mceu=c}
  if(cf.vidro){const c=document.createElement('canvas');c.width=800;c.height=450;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im[cf.tex.indexOf('M')],0,0,800,450);const q=g.getImageData(0,0,800,450),b=q.data;for(let i=0;i<b.length;i+=4)b[i+3]=b[i+2];g.putImageData(q,0,0);S.mvid=c}
  if(cf.inicia)cf.inicia(S,gl,u);semeia6(S,cf);S.ok=true;quadro(0);cv.style.visibility='';const c=el.querySelector('.carr');if(c)c.remove();roda()}
 const perto=(a,b,k)=>Math.abs(b-a)<.004?b:a+(b-a)*k;
 /* O lugar já se mexe durante a chegada. Com uma escolha na tela, tudo congela onde está; sem movimento, volta à ilustração parada. */
 function quadro(dt){if(S.cam<DUR){if(chegando())S.cam=Math.min(DUR,S.cam+dt);else if(S.ok)S.cam=DUR}
  const anda=S.mov&&!S.esc;S.vel=perto(S.vel,anda?1:0,Math.min(1,dt*(anda?3:9)));if(!S.esc||!S.mov)S.am=perto(S.am,S.mov?1:0,Math.min(1,dt*(S.mov?2:7)));if(!S.mov&&S.am===0)S.vel=0;const da=dt*S.vel;S.te+=da;
  const e=S.te-S.ev0,du=cf.ev?cf.ev[1]:0;S.raj=(e>=0&&e<du?1.05*liso6(e/.7)*(1-liso6((e-du+1.8)/1.8)):0)+(DUR?.55*(1-liso6((S.te-.6)/2.6)):0);S.no=liso6((S.hora-20)/70);
  const x=DUR?S.cam/DUR:1,s=1-liso6(1-Math.pow(1-x,1.35)),f=cf.fim,o=cf.cam||f,k=f.map((b,i)=>b+(o[i]-b)*s);S.k=k;
  gl.uniform3f(u('cam'),...k);gl.uniform1f(u('te'),S.te);gl.uniform1f(u('am'),S.am);gl.uniform1f(u('no'),S.no);gl.uniform1f(u('raj'),S.raj);if(cf.quadro)cf.quadro(S,gl,u,da);
  gl.drawArrays(gl.TRIANGLES,0,3);
  if(S.am>.01&&(S.ps.length||cf.pinta)){sujo2d=1;px.setTransform(1,0,0,1,0,0);px.clearRect(0,0,1600,900);const z=1600/k[2];px.setTransform(z,0,0,z,800-k[0]*z,450-k[1]*z);aves6(px,S,cf,da);soltas6(px,S,cf,da);if(cf.pinta)cf.pinta(px,S,da)}
  else if(sujo2d){sujo2d=0;px.setTransform(1,0,0,1,0,0);px.clearRect(0,0,1600,900)}}
 const parado=()=>S.cam>=DUR&&(!S.mov||S.esc)&&S.vel===0&&(S.mov||S.am===0)&&!S.suja;
 let ult=0;function roda(){if(S.roda||!S.ok)return;S.roda=1;ult=performance.now();const f=n=>{if(!S.vis||S.fixo||parado()){S.roda=0;return}const dt=Math.min(.05,Math.max(0,(n-ult)/1000));ult=n;S.suja=0;S.nq=(S.nq||0)+1;quadro(dt);requestAnimationFrame(f)};requestAnimationFrame(f)}
 S.passo=dt=>S.ok&&quadro(dt);
 cv.addEventListener('webglcontextlost',()=>{S.ok=false;cv.style.visibility='hidden'});
 new IntersectionObserver(e=>{S.vis=e[e.length-1].isIntersecting;if(S.vis){S.ok?roda():abre().catch(x=>{console.warn(x);aviso('A prévia animada não abriu. Esta é a imagem parada.')})}},{rootMargin:'120px'}).observe(el);
 quieto.addEventListener('change',()=>{S.mov=!quieto.matches;pula();marca()});
 el.addEventListener('click',e=>{const b=e.target.closest('[data-v]');if(!b){if(e.target.closest('.palco')&&chegando())pula();return}const k=b.dataset.v;
  if(k==='mov'){S.mov=!S.mov;pula()}else if(k==='esc'){S.esc=!S.esc;pula()}else if(k==='cam'){if(chegando())pula();else{S.mov=true;S.esc=0;S.cam=S.te=0;S.am=S.vel=1;S.ev0=-99;semeia6(S,cf)}}
  else if(k==='ev'){S.mov=true;S.esc=0;pula();S.ev0=S.te;if(cf.aoEv)cf.aoEv(S)}else if(k==='vis'){S.vista=1-S.vista;S.suja=1}
  else if(k==='f'){palco.requestFullscreen&&palco.requestFullscreen();return}else return;marca()});
 el.addEventListener('input',e=>{if(e.target.dataset.v==='hora'){S.hora=+e.target.value;el.querySelector('output').textContent=rel(S.hora);S.suja=1;roda()}});
 marca();olho.observe(palco);escala(palco)}
