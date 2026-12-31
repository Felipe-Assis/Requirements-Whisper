# M10. Mesmas curvas, períodos e contornos de r18/mar.js. Nas duas linhas RGB
# de beira_*.png guardamos os bytes altos e baixos de (espuma lisa, areia, espuma)
# em 1/32 px. Separar o alfa evita a pré-multiplicação de um dos seis bytes.
init -1 python:
    renpy.register_shader("rw.mar", variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform sampler2D tex2;
        uniform float u_mar_escrita;
        uniform vec4 u_mar_luz;
        uniform vec3 u_mar_cor;
        uniform float u_mar_t;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions="""
        float h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
        float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
          return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
        float fb(vec2 p){return no(p)*.55+no(p*2.1+7.)*.3+no(p*4.3+3.)*.15;}
        vec3 px(vec2 p){return texture2D(tex0,p/vec2(1672.,941.)).rgb;}
        // Uma onda: sobe rápido, para um instante e volta devagar.
        float vai(float u){return u<.34?sin(u/.34*1.5708):.5+.5*cos((u-.34)/.66*3.14159);}
    """, fragment_300="""
        vec2 uv=v_tex_coord, tam=vec2(1672.,941.), p=uv*tam;
        if(u_mar_escrita>1.5){
            uv=(vec2(1520.,680.)+uv*vec2(256.,144.))/vec2(1920.,1080.);
            p=uv*tam;
        }
        vec3 base=texture2D(tex0,uv).rgb, c=base;
        float t=u_mar_t, horiz=u_mar_luz.x, sol=u_mar_luz.y, solL=u_mar_luz.z, per=u_mar_luz.w;
        float x=(p.x+.5)/tam.x;
        vec3 linha=(texture2D(tex1,vec2(x,.25)).rgb*256.+texture2D(tex1,vec2(x,.75)).rgb)*(255./32.);
        float e=linha.x, D=max(linha.y-e,0.), d=p.y-e, cru=linha.z-e;
        // A saia muda um pouco com a roupa. A faixa à esquerda nunca arrasta o tecido.
        if(e>1. && p.y>horiz+1. && d<=D*1.6 && p.x>735.){
            float s=clamp((e-horiz)/200.,.12,1.6);
            float q=t/per+(e-horiz)*.0011+p.x*.00012;
            float n=floor(q),u=fract(q);
            float lob=fb(vec2(p.x/(95.*s)+n*3.7,n*1.9));
            float forte=mix(.62,1.,h1(vec2(n,4.)))*(.62+.55*lob);
            if(u_mar_escrita>0. && n==1.) forte=1.42;
            float M=D*.93*forte, A=M*vai(u);
            // Recorte miúdo na ponta da lâmina.
            float dente=(fb(vec2(p.x/(16.*s)+n*5.,t*.25))-.5)*7.*s*smoothstep(0.,.25,vai(u));
            float K=max(D*1.15,24.*s); float frente=cru+A*(cru+K)/K+dente;
            float volta=smoothstep(.34,1.,u);
            if(u_mar_escrita>0. && (n<1. || (n==1. && u<.34 && d>frente))){
                if(u_mar_escrita>1.5){
                    vec4 sulco=texture2D(tex2,v_tex_coord);
                    c=c*(1.-sulco.a)+sulco.rgb;
                }else{
                    float le=texture2D(tex2,uv).a;
                    float dep=texture2D(tex2,uv+vec2(1.6,2.2)/tam).a;
                    c*=1.-le*.52;
                    c+=.10*max(le-dep,0.);
                }
            }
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
              vec2 amostra=vec2(p.x+sx,e+sy);
              amostra.y=max(amostra.y,horiz+2.);
              c=px(amostra);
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
              float cam=exp(-pow(abs(p.x-sol)/(solL*(.45+z/300.)),2.)); vec3 br=u_mar_cor;
              float raro=smoothstep(1.-.10-.30*cam,1.,f);
              c+=br*pis*forma*raro*(.18+1.1*cam)*smoothstep(4.*s,-6.*s,d)*smoothstep(3.,22.,z);
              c=mix(areia,c,agua);
            }
        }
        gl_FragColor=vec4(mix(base,c,smoothstep(735.,765.,p.x)),1.);
    """)

    # No Aterro a mureta esconde a areia. À noite, no encontro, há só uma
    # faixa de baía entre Joice e a mão. A água não atravessa o poste.
    renpy.register_shader("rw.baia", variables="""
        uniform sampler2D tex0;
        uniform float u_mar_t;
        uniform vec4 u_mar_baia;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        bool aterro = u_mar_baia.x > 0.;
        vec2 tam = aterro ? vec2(1536.,1024.) : vec2(1672.,941.);
        vec2 p = v_tex_coord*tam;
        vec3 c = texture2D(tex0,v_tex_coord).rgb;
        float t = u_mar_t, z = p.y-u_mar_baia.y;
        float fim = aterro ? 516.+(p.x-710.)*u_mar_baia.z : 301.;
        if (z>0. && p.y<fim && p.x>u_mar_baia.w && (!aterro || abs(p.x-u_mar_baia.x)>10.)){
            float f = smoothstep(0.,8.,min(z,fim-p.y));
            float a = sin(z*.48+t*1.8+sin(p.x*.051+t))*sin(z*1.9-p.x*.02+t);
            vec3 mar = texture2D(tex0,(p+vec2(a,1.5*a)*f)/tam).rgb;
            c = mix(c,mar*(1.+a*.15),f);
            if (aterro) {
                vec2 b = p-vec2(1550.-mod(t*24.+300.,920.),u_mar_baia.y+18.+sin(t*2.)*.65);
                float x = abs(b.x);
                if (b.x>12. && b.x<95. && abs(b.y-(b.x-12.)*.034+a)<1.2)
                    c = mix(c,vec3(.86,.92,1.),.38*(1.-b.x/95.));
                if (x<22.+b.y && b.y>=-3. && b.y<1.) c=vec3(.16,.23,.28);
                if (x<17. && b.y>=-8. && b.y<-3.)
                    c = b.y<-7. || b.y>-5. || mod(b.x,4.)<1. ? vec3(.84,.82,.71) : vec3(.2,.31,.38);
                if (abs(b.x+7.)<5. && b.y>=-11. && b.y<-8.) c=vec3(.74,.78,.78);
            }
        }
        gl_FragColor=vec4(c,1.);
    """)

    # horizonte, centro e largura do reflexo, período da onda, cor da luz
    MAR_LUZ = {
        "manha": ((366., 1610., 120., 7.5), (1., .98, .92)),
        "tarde": ((366., 1600., 150., 7.5), (1., .97, .88)),
        "noite": ((366., 1420., 190., 8.5), (1., .78, .42)),
        "orla": ((354., 856., 60., 7.), (1., .80, .45)),
    }

    class MarVivo(renpy.Displayable):
        def __init__(self, luz, arquivo):
            super().__init__()
            self.luz = luz
            self.aterro = luz.startswith("aterro_parque_")
            self.risco = None
            self.vestido = False
            self.original = bg_cobrir(arquivo) if self.aterro else cg_cobrir(arquivo)
            self.programa = "rw.mar" if luz in MAR_LUZ else "rw.baia"
            self.modelo = None
            self.tempo = 0.
            self.ultimo = None
            self.velocidade = 1.
            self.animado = False
            self.falhou = False
            self.arquivo = arquivo
            self.beira = "images/mar/beira_%s.png" % ("orla" if luz == "orla" else "praia")

        def visit(self):
            return [self.original]

        def per_interact(self):
            renpy.redraw(self, 0)

        def preparar(self):
            if not (luz_com_shader(renpy.get_renderer_info()) and renpy.loadable(self.beira)):
                return
            # Compilar antes do desenho permite voltar à ilustração se o driver recusar.
            renpy.display.draw.shader_cache.get((self.programa,))
            m = Model(size=(1536, 1024) if self.aterro else (1920, 1080))
            m.shader(self.programa).texture(self.arquivo)
            if self.programa == "rw.mar":
                luz, cor = MAR_LUZ[self.luz]
                m.texture(self.beira).texture(self.inscricao() if self.risco else Solid("#0000", xysize=(2,2)))
                m.uniform("u_mar_escrita", 2. if self.vestido else 1. if self.risco else 0.)
                m.uniform("u_mar_luz", luz).uniform("u_mar_cor", cor)
            else:
                m.uniform("u_mar_baia", (920., 487., .09, 690.) if self.aterro else (0., 253., 0., 742.))
            self.modelo = m

        def inscricao(self):
            if self.vestido:
                return self.risco
            return Fixed(Transform(self.risco, xcenter=1490, ycenter=704, zoom=1.148), xysize=(1920, 1080))

        def render(self, width, height, st, at):
            dt = 0. if self.ultimo is None else max(0., min(st - self.ultimo, .1))
            self.ultimo = st
            self.animado = False
            if im_animacoes_ligadas() and not self.falhou:
                try:
                    if self.modelo is None:
                        self.preparar()
                    if self.modelo is not None:
                        if self.risco:
                            # Uma única crista cruza a inscrição. Deixa o último trecho sem letras.
                            fase = min(1., max(0., (st - 1.2) / 6.3))
                            self.tempo = (.49 + fase) * MAR_LUZ[self.luz][0][3]
                            self.animado = True
                            if fase < 1.:
                                renpy.redraw(self, 1. / 30)
                            return self.quadro()
                        return self.onda(dt)
                except Exception as erro:
                    renpy.display.log.write("Mar: %r", erro)
                    self.falhou = True
            if self.risco and st < 3.:
                renpy.redraw(self, 3. - st)
                desenho = self.risco if self.vestido else Transform(self.inscricao(), alpha=.64)
                return renpy.render(Fixed(self.original, desenho), 1920, 1080, st, at)
            return renpy.render(self.original, 1920, 1080, st, at)

        def onda(self, dt):
            self.animado = True
            abertas = set(renpy.get_showing_tags("screens")) - set(config.overlay_screens)
            livres = getattr(store, "RW_MOVIMENTO_SEGUE", {"say", "notify", "inventory_button", "hud_avisos",
                "skip_indicator", "pausa_conversa", "autosave_feedback", "lugar_titulo", "vn_emotes"})
            parar = any(not nome.startswith("_") for nome in abertas - livres)
            antes = self.velocidade
            self.velocidade = max(0., min(1., antes + (-dt if parar else dt) / RW_MOVIMENTO_RAMPA))
            self.tempo += dt * (antes + self.velocidade) / 2
            if not parar or self.velocidade > 0.:
                renpy.redraw(self, 1. / 30)
            return self.quadro()

        def quadro(self):
            self.modelo.uniform("u_mar_t", self.tempo)
            if self.aterro:
                return renpy.render(bg_cobrir(self.modelo), 1920, 1080, self.tempo, 0)
            return self.modelo.render(1920, 1080, 0, 0)

    def mar_vivo(luz="manha"):
        return MarVivo(luz, "images/evolucao/cidade/praia_areia_%s.png" % luz)

    def mar_aterro():
        nome = cenario_cafe_luz("aterro_parque_dia")
        # Substitui o fundo no mesmo tag. A luz da 1A não é composta por cima.
        renpy.show(("bg", nome), what=MarVivo(nome, "images/bg/%s.png" % nome))

    def mar_encontro(cid):
        if cid.startswith("encontro_orla") and cg_ativa == cid:
            luz = "orla_noite" if cid.startswith("encontro_orla_noite") else "orla"
            renpy.show("cg_" + cid, what=MarVivo(luz, CGS[cid]["arquivo"]), layer="cg")
