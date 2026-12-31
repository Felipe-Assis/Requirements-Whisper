precision highp float;
uniform sampler2D img, beira, corpo, img2, letra;
uniform float noite, escN, escO;
uniform vec2 tam; uniform float t, horiz, forca, sol, solL; uniform vec3 brilho; uniform float per;
varying vec2 uv;
float h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float fb(vec2 p){return no(p)*.55+no(p*2.1+7.)*.3+no(p*4.3+3.)*.15;}
vec2 col1(float i,float l){vec4 c=texture2D(beira,vec2((i+.5)/tam.x,l))*255.;return vec2(c.r*256.+c.g,c.b*256.+c.a)/32.;}
vec2 linha(float x,float l){float i=floor(x);return mix(col1(i,l),col1(min(i+1.,tam.x-1.),l),x-i);}
vec3 px(vec2 p){vec2 q=p/tam;vec3 a=texture2D(img,q).rgb;if(noite<=0.)return a;
  vec3 b=texture2D(img2,q).rgb;
  // A luz sai primeiro da areia e por último do alto do morro.
  float n=smoothstep(0.,1.,noite*1.7-(1.-smoothstep(.12,.5,q.y))*.7);
  float m=n*(1.-n)*4.;
  a=mix(a,a*vec3(1.10,.80,.72)+vec3(.05,.01,.03),m*.9);
  // As janelas e os postes acendem no fim.
  float l=max(max(b.r,b.g),b.b);
  b=mix(b,b*.55,smoothstep(.55,.9,l)*(1.-smoothstep(.75,1.,noite)));
  return mix(a,b,n);}
// Uma onda: sobe rápido, para um instante e volta devagar.
float vai(float u){return u<.34?sin(u/.34*1.5708):.5+.5*cos((u-.34)/.66*3.14159);}
float ciclo(float x,float e,out float n){float q=t/per+(e-horiz)*.0011+x*.00012;n=floor(q);return fract(q);}
void main(){
  vec2 p=uv*tam; vec3 base=px(p); vec3 c=base;
  vec2 L=linha(p.x,.25); float cru=linha(p.x,.75).x-L.x; float e=L.x, D=max(L.y-L.x,0.), d=p.y-e;
  if(L.x<1.||p.y<horiz+1.||d>D*1.6){gl_FragColor=vec4(base,1.);return;}
  float s=clamp((e-horiz)/200.,.12,1.6);
  float n,u=ciclo(p.x,e,n);
  float lob=fb(vec2(p.x/(95.*s)+n*3.7,n*1.9));
  float forte=mix(.62,1.,h1(vec2(n,4.)))*(.62+.55*lob);
  if(escO>0.&&n==escN)forte=1.42;
  float M=D*.93*forte, A=M*vai(u);
  // Recorte miúdo na ponta da lâmina.
  float dente=(fb(vec2(p.x/(16.*s)+n*5.,t*.25))-.5)*7.*s*smoothstep(0.,.25,vai(u));
  float K=max(D*1.15,24.*s); float frente=cru+A*(cru+K)/K+dente;
  float volta=smoothstep(.34,1.,u);
  // Palavra riscada na areia molhada: some onde a onda já passou.
  float le=texture2D(letra,uv).a*escO;
  if(le>.0){float pass=n<escN?0.:(n>escN?1.:(u<.34?step(d,frente):step(d,M+dente)));
    float dep=texture2D(letra,uv+vec2(1.6,2.2)/tam).a*escO;
    c=mix(c,c*.48,le*(1.-pass)); c+=.10*max(le-dep,0.)*(1.-pass);}
  float agua=smoothstep(frente+.9,frente-.9,d);
  if(agua<1.){ // areia: molhada há pouco brilha mais
    float seca=clamp((d-frente)/max(M-frente,1.),0.,1.);
    float molh=(d<M+dente&&u>.34)?(1.-volta*.75)*(1.-seca*.5):0.;
    float borda=smoothstep(M+dente,M+dente-4.*s,d);
    vec3 ceu=px(vec2(p.x,horiz-(p.y-horiz)*.42));
    c=mix(c,c*.86+ceu*.17,molh*borda);
    // renda de espuma deixada no ponto mais alto
    float r=fb(vec2(p.x/(7.*s),p.y/(3.*s)));
    c=mix(c,vec3(1.,.97,.93)*max(base.r,.35),smoothstep(3.2*s,0.,abs(d-M-dente+2.*s))*step(.34,u)*(1.-volta)*smoothstep(.42,.62,r)*.7);
    c*=1.-.22*smoothstep(5.*s,0.,d-frente)*smoothstep(.02,.15,vai(u));
  }
  if(agua>0.){
    vec3 areia=c;
    // Mar: a pintura é esticada até a frente da lâmina.
    float sy=d;
    if(d>-K) sy=-K+(d+K)*K/(K+max(A+dente,0.));
    float z=max(p.y-horiz,1.);
    float k=clamp(z/200.,.02,1.5);
    vec2 g=vec2((p.x-tam.x*.5)/(z+14.)*3., 260./(z+14.));
    // marola: vem para a areia, menor no horizonte
    float w=sin(g.y*7.+t*1.15+fb(vec2(g.x*.7,g.y))*5.);
    float fundo=smoothstep(cru,cru-26.*s,d);
    sy+=w*3.6*k*fundo;
    float sx=(no(vec2(g.x*2.6,g.y*9.+t*.9))-.5)*5.5*k;
    vec2 q=vec2(p.x+sx,e+sy);
    q.y=max(q.y,horiz+2.);
    c=px(q);
    // lâmina fina: deixa ver a areia e a renda se desfaz na volta
    float fina=smoothstep(cru-2.*s,frente+1.,d)*step(cru,d);
    float r=fb(vec2(p.x/(11.*s)+sin(t*.3)*.4,(p.y-A)/(5.*s)));
    float lum=dot(c,vec3(.33));
    c=mix(c,mix(base,c,.45),fina*volta*smoothstep(.35,.7,r)*.85);
    // fio de espuma na ponta
    float fio=smoothstep(3.4*s,0.,frente-d)*smoothstep(.04,.2,vai(u));
    c=mix(c,max(c,mix(c,vec3(1.,.985,.96)*clamp(lum*1.5+.18,0.,1.),.85)),fio*(.55+.45*no(vec2(p.x/(4.*s),t*.6))));
    // cristas acendem quando passam
    c+=c*.10*w*fundo;
    // faíscas no caminho da luz
    vec2 gs=vec2(p.x/(5.+15.*k),p.y/(1.4+4.2*k));
    vec2 id=floor(gs); float f=h1(id); float pis=pow(max(sin(t*(1.1+f*1.9)+f*43.),0.),10.);
    vec2 ff=fract(gs)-.5; float forma=smoothstep(.5,.05,length(ff*vec2(1.,1.5)));
    float cam=exp(-pow((p.x-sol)/(solL*(.45+z/300.)),2.)); vec3 br=mix(brilho,vec3(1.,.78,.42),noite);
    float raro=smoothstep(1.-.10-.30*cam,1.,f);
    c+=br*pis*forma*raro*(.18+1.1*cam)*smoothstep(4.*s,-6.*s,d)*smoothstep(3.,22.,z);
    c=mix(areia,c,agua);
  }
  c=mix(base,c,forca*(1.-texture2D(corpo,uv).r));
  gl_FragColor=vec4(c,1.);
}
