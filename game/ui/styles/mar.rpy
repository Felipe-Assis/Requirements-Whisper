# M10. Mesmas curvas, períodos e contornos de r18/mar.js. Nas duas linhas RGB
# de beira_*.png guardamos os bytes altos e baixos de (espuma lisa, areia, espuma)
# em 1/32 px. Separar o alfa evita a pré-multiplicação de um dos seis bytes.
init -1 python:
    renpy.register_shader("rw.mar", variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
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
        vec3 base=texture2D(tex0,uv).rgb, c=base;
        float t=u_mar_t, horiz=u_mar_luz.x, sol=u_mar_luz.y, solL=u_mar_luz.z, per=u_mar_luz.w;
        // Só a faixa alcançada pela água precisa ler as duas linhas de espuma.
        vec3 linha=vec3(0.);
        if (p.y>horiz+1. && p.x>735.) {
            float x=(p.x+.5)/tam.x;
            linha=(texture2D(tex1,vec2(x,.25)).rgb*256.+texture2D(tex1,vec2(x,.75)).rgb)*(255./32.);
        }
        float e=linha.x, D=max(linha.y-e,0.), d=p.y-e, cru=linha.z-e;
        // A saia muda um pouco com a roupa. A faixa à esquerda nunca arrasta o tecido.
        if(e>1. && d<=D*1.6){
            float s=clamp((e-horiz)/200.,.12,1.6);
            float q=t/per+(e-horiz)*.0011+p.x*.00012;
            float n=floor(q),u=fract(q);
            float lob=fb(vec2(p.x/(95.*s)+n*3.7,n*1.9));
            float forte=mix(.62,1.,h1(vec2(n,4.)))*(.62+.55*lob);
            float M=D*.93*forte, A=M*vai(u);
            // Recorte miúdo na ponta da lâmina.
            float dente=(fb(vec2(p.x/(16.*s)+n*5.,t*.25))-.5)*7.*s*smoothstep(0.,.25,vai(u));
            float K=max(D*1.15,24.*s); float frente=cru+A*(cru+K)/K+dente;
            float volta=smoothstep(.34,1.,u);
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

    # Nas ilustrações com a Joice, a máscara diz onde há água da baía (b), céu que passa (g) e folha (r). Ela fica de fora.
    renpy.register_shader("rw.baia", variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex2;
        uniform float u_mar_t;
        uniform float u_mar_topo;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        vec2 tam = vec2(1672.,941.);
        vec2 p = v_tex_coord*tam;
        vec3 c = texture2D(tex0,v_tex_coord).rgb;
        float t = u_mar_t, z = p.y-u_mar_topo, f = texture2D(tex2,v_tex_coord).b;
        if (f>0.){
            float a = sin(z*.48+t*1.8+sin(p.x*.051+t))*sin(z*1.9-p.x*.02+t);
            vec3 mar = texture2D(tex0,(p+vec2(a,1.5*a)*f)/tam).rgb;
            c = mix(c,mar*(1.+a*.15),f);
        }
        gl_FragColor=vec4(c,1.);
    """)

    # A nuvem pintada anda e recomeça aos poucos, numa segunda leitura que entra enquanto a primeira sai.
    renpy.register_shader("rw.foto_orla", variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex2;
        uniform float u_mar_t;
        varying vec2 v_tex_coord;
    """, fragment_310="""
        vec3 foto = texture2D(tex2,v_tex_coord).rgb;
        if (foto.r+foto.g>.004){
            vec2 fp = v_tex_coord*vec2(1672.,941.);
            if (foto.g>foto.r){
                float u = u_mar_t/26., a = fract(u), b = fract(u+.5);
                vec3 um = texture2D(tex0,(fp-vec2(34.*(a-.5)*foto.g,0.))/vec2(1672.,941.)).rgb;
                vec3 dois = texture2D(tex0,(fp-vec2(34.*(b-.5)*foto.g,0.))/vec2(1672.,941.)).rgb;
                gl_FragColor.rgb = mix(um,dois,abs(2.*a-1.));
            } else {
                float raj = .55+.45*sin(u_mar_t*.37-fp.x*.004);
                vec2 v = vec2(3.6*sin(u_mar_t*1.25+fp.x*.011+fp.y*.006)+1.2*sin(u_mar_t*2.3+fp.x*.05),
                              1.9*sin(u_mar_t*1.05+fp.x*.014+1.7)+.8*sin(u_mar_t*2.7+fp.y*.06));
                gl_FragColor.rgb = texture2D(tex0,(fp-v*raj*foto.r)/vec2(1672.,941.)).rgb;
            }
        }
    """)

    # horizonte, centro e largura do reflexo, período da onda, cor da luz
    MAR_LUZ = {
        "manha": ((366., 1610., 120., 7.5), (1., .98, .92)),
        "tarde": ((366., 1600., 150., 7.5), (1., .97, .88)),
        "poente": ((366., 1600., 150., 7.5), (1., .87, .68)),
        "noite": ((366., 1420., 190., 8.5), (1., .78, .42)),
        "orla": ((354., 856., 60., 7.), (1., .80, .45)),
    }

    # Ilustrações com a Joice: a máscara e, na baía, a linha da outra margem.
    MAR_FOTOS = {"orla": ("orla_tarde", 354.), "orla_noite": ("orla_noite", 253.), "orla_dia": ("orla_dia", 366.), "praca": ("praca", 0.)}

    class MarVivo(renpy.Displayable):
        def __init__(self, luz, arquivo):
            super().__init__()
            self.luz = luz
            self.original = cg_cobrir(arquivo)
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
            if not renpy.loadable(self.beira):
                return
            # Compilar antes do desenho permite voltar à ilustração se o driver recusar.
            areia = self.luz in ("manha", "tarde", "poente", "noite")
            programas = (self.programa, "rw.ceu_areia" if areia else "rw.foto_orla")
            renpy.display.draw.shader_cache.get(programas)
            m = Model(size=(1920, 1080))
            m.shader(self.programa).texture(self.arquivo).texture(self.beira)
            if not areia:
                foto, topo = MAR_FOTOS[self.luz]
                m.shader("rw.foto_orla").texture("images/movimento/foto_%s.webp" % foto).uniform("u_mar_topo", topo)
            if self.programa == "rw.mar":
                luz, cor = MAR_LUZ[self.luz]
                m.uniform("u_mar_luz", luz).uniform("u_mar_cor", cor)
                if areia:
                    m.shader("rw.ceu_areia").texture("images/movimento/mov_nuvens.webp")
                    m.texture("images/evolucao/cidade/praia_areia_manha.png")
                    m.uniform("u_rw_noite", float(self.luz == "noite"))
                    m.uniform("u_rw_nuvem", {"tarde": (1., .96, .91), "poente": (.98, .90, .845)}.get(self.luz, (1., 1., 1.)))
                    m.uniform("u_mar_tarde", float(self.luz == "tarde"))
                    m.uniform("u_mar_poente", float(self.luz == "poente"))
            self.modelo = m

        def render(self, width, height, st, at):
            dt = 0. if self.ultimo is None else max(0., min(st - self.ultimo, .1))
            self.ultimo = st
            self.animado = False
            if im_animacoes_ligadas() and not self.falhou and luz_com_shader(renpy.get_renderer_info()):
                try:
                    if self.modelo is None:
                        self.preparar()
                    if self.modelo is not None:
                        return self.onda(dt)
                except Exception as erro:
                    renpy.display.log.write("Mar: %r", erro)
                    self.falhou = True
            return renpy.render(self.original, width, height, st, at)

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
                renpy.redraw(self, 0)
            self.modelo.uniform("u_mar_t", self.tempo)
            if "rw.ceu_areia" in self.modelo.shaders:
                rw_nuvens_posicao(self.modelo, RW_AMBIENTES["orla"], self.tempo * .42)
            return self.modelo.render(1920, 1080, 0, 0)

    def mar_vivo(luz="manha"):
        if luz == "poente":
            return MarVivo(luz, "images/evolucao/cidade/praia_areia_poente.webp")
        return MarVivo(luz, "images/evolucao/cidade/praia_areia_%s.png" % luz)

    def mar_aterro():
        # O fundo com nome já é o lugar inteiro (RW_AMBIENTES_FUNDOS): água, barca, bondinho, céu e folhas.
        renpy.show(("bg", cenario_cafe_luz("aterro_parque_dia")))

    def mar_encontro(cid):
        # Da mais específica para a mais geral: a roupa vem no fim do nome.
        luz = next((luz for base, luz in (("encontro_orla_noite", "orla_noite"), ("encontro_orla", "orla"), ("j2_orla", "orla_dia"), ("encontro_praca", "praca"))
            if cid.startswith(base)), None)
        if luz and cg_ativa == cid:
            renpy.show("cg_" + cid, what=MarVivo(luz, CGS[cid]["arquivo"]), layer="cg")

    # No plano fechado o sulco ocupa uma textura inteira. A lâmina transparente
    # chega antes da espuma e o desenho não volta quando a água recua.
    renpy.register_shader("rw.areia", variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform float u_mar_t;
        uniform vec3 u_mar_cor;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions="""
        float grao(vec2 p){
            p=fract(p*vec2(.1031,.11369));
            p+=dot(p,p.yx+19.19);
            return fract((p.x+p.y)*p.x);
        }
        float mancha(vec2 p){
            vec2 i=floor(p), f=fract(p);
            f=f*f*(3.-2.*f);
            return mix(mix(grao(i),grao(i+vec2(1,0)),f.x),
                       mix(grao(i+vec2(0,1)),grao(i+1.),f.x),f.y);
        }
        float bolha(vec2 p, float escala){
            vec2 id=floor(p);
            float r=grao(id);
            vec2 centro=.5+.46*(vec2(r,grao(id+13.))-.5);
            return length((fract(p)-centro)*vec2(.92,1.08))*escala-.28*r*r-.071;
        }
        float tinta(vec2 p){
            return .56*mancha(p)+.29*mancha(p*2.21+5.)+.15*mancha(p*5.3-7.);
        }
    """, fragment_300="""
        vec2 uv=v_tex_coord, p=uv*vec2(1920.,1080.);
        float t=u_mar_t, x=p.x, y=p.y-.19*(x-960.);
        float avanco=sin(min(1.,t/2.45)*1.5708)*(.5+.5*cos(max(t-2.45,0.)*.816));
        float enseada=tinta(vec2(x/295.,1.3+t*.33));
        float recorte=tinta(vec2(x/47.,t*.8));
        float crista=-89.+1140.*avanco+278.*(enseada-.5)+64.*(recorte-.5);
        float d=crista-y+7.*(mancha(p/8.)-.5);
        vec3 areia=texture2D(tex0,uv).rgb*u_mar_cor;
        if(t>2.45){
            float brilho=tinta(vec2(x/34.,y/18.));
            areia=mix(areia,areia*.88+vec3(.04,.08,.12)*brilho,.7);
        }
        if(t<2.45 && d<118.){
            vec2 desliza=vec2(0.,smoothstep(-18.,100.,d)*.009);
            vec4 risco=texture2D(tex1,uv-desliza);
            risco=mix(risco,(texture2D(tex1,uv+vec2(.002,.004))+texture2D(tex1,uv-vec2(.002,.004)))*.5,
                      .72*smoothstep(-12.,65.,d));
            risco*=1.-smoothstep(0.,115.,d);
            areia=areia*(1.-risco.a)+risco.rgb*u_mar_cor;
        }
        vec3 cor=areia;
        if(d>0.){
            float sulco=tinta(vec2(x/175.,y/31.+t*1.4));
            float pulso=tinta(vec2(x/237.+t*.29,t*1.37+6.));
            float curva=31.*sin(x*.0103+1.8*t)+17.*sin(x*.0247-2.9*t)+8.*sin(x*.0531+t);
            float lingua=smoothstep(.39,.83,pulso);
            float espuma=1140.*avanco-225.-y+160.*(mancha(vec2(x/320.,1.3+t*.44))-.5);
            espuma+=lingua*(54.+curva)+15.*(recorte-.5);
            vec2 espumaUV=vec2(x+8.*sin(t*2.+y*.02),y-1140.*avanco);
            espumaUV+=vec2(6.*sin(espumaUV.y*.035)+5.*sin(x*.024),9.*sin(x*.033)+4.*sin(x*.051));
            float lobos=bolha(espumaUV/87.,2.);
            float grandes=step(.7,grao(floor(espumaUV/87.)+91.));
            float furos=bolha(mat2(.72,.69,-.69,.72)*espumaUV/36.+t*.07,1.);
            float finas=bolha(mat2(.92,-.39,.39,.92)*espumaUV/13.-t*.08,1.);
            vec3 ceu=mix(vec3(.10,.43,.53),vec3(.42,.85,.84),sulco);
            vec3 agua=mix(areia,ceu*u_mar_cor,.16+.75*smoothstep(0.,490.,d));
            agua+=vec3(.19,.16,.13)*smoothstep(.56,.73,sulco);
            float volume=smoothstep(.17,.61,tinta(vec2(x/153.-.46*t,4.+t*.84)));
            float largura=12.+75.*volume;
            float cauda=smoothstep(0.,135.,espuma);
            float renda=(1.-smoothstep(.14,1.,abs(espuma)/largura))*(.42+.58*volume);
            float faixa=(1.-smoothstep(.39,1.,abs(espuma)/(largura+28.+cauda*98.)))*(.42+.58*volume);
            faixa*=1.-cauda*smoothstep(.23,.67,sulco);
            float branca=renda*smoothstep(-.083,-.025,furos);
            float borda=1.-smoothstep(.006,.061,abs(furos));
            branca=max(branca,.78*borda*faixa*smoothstep(.06,.46,renda));
            branca*=1.-grandes*smoothstep(.45,.8,renda)*(1.-smoothstep(-.065,.015,lobos));
            branca+=.87*(1.-smoothstep(-.09,.025,finas))*faixa;
            branca*=smoothstep(12.,52.,d);
            vec3 espumaCor=mix(vec3(.73,.85,.93),vec3(1.,.99,.94),smoothstep(-.015,.085,finas));
            agua=mix(agua,espumaCor*u_mar_cor,clamp(branca,0.,1.));
            agua+=vec3(.24,.21,.15)*(1.-smoothstep(1.,4.,d));
            cor=mix(areia,agua,smoothstep(0.,1.8,d));
        }
        gl_FragColor=vec4(cor,1.);
    """)

    class MarRaso(renpy.Displayable):
        def __init__(self, luz, risco, parado):
            super().__init__()
            self.risco = risco
            self.parado = parado
            self.modelo = None
            self.falhou = False
            self.cor = {"manha": (1., 1., 1.), "tarde": (1., .91, .83), "noite": (.52, .59, .78)}[luz]
            self.areia = "images/mar/areia.webp"
            self.fundo = Transform(self.areia, matrixcolor=TintMatrix(Color(rgb=self.cor)))

        def visit(self):
            return [self.fundo, self.risco]

        def render(self, width, height, st, at):
            if im_animacoes_ligadas() and not self.falhou and luz_com_shader(renpy.get_renderer_info()):
                try:
                    if self.modelo is None:
                        renpy.display.draw.shader_cache.get(("rw.areia",))
                        modelo = Model(size=(1920, 1080)).shader("rw.areia")
                        modelo.texture(self.areia).texture(self.risco).uniform("u_mar_cor", self.cor)
                        self.modelo = modelo
                    tempo = 0. if self.parado else min(6.3, max(0., st - 1.2))
                    self.modelo.uniform("u_mar_t", tempo)
                    if not self.parado and tempo < 6.3:
                        renpy.redraw(self, 0)
                    # Com st e at reais o Ren'Py reutiliza o sulco estático. Zerar os
                    # relógios aqui fazia o canvas redesenhar cada ponto a cada quadro.
                    return self.modelo.render(1920, 1080, st, at)
                except Exception as erro:
                    renpy.display.log.write("Mar raso: %r", erro)
                    self.falhou = True
            if self.parado or st < 3.:
                if not self.parado:
                    renpy.redraw(self, 3. - st)
                return renpy.render(Fixed(self.fundo, self.risco), 1920, 1080, st, at)
            return renpy.render(self.fundo, 1920, 1080, st, at)

# O mesmo modelo desenha a água e o céu, com um só relógio e uma só passagem na GPU.
init 1 python:
    renpy.register_shader("rw.ceu_areia", variables="""
        uniform sampler2D tex2;
        uniform sampler2D tex3;
        uniform float u_rw_noite;
        uniform float u_mar_tarde;
        uniform float u_mar_poente;
        uniform vec3 u_rw_nuvem;
        uniform vec4 u_rw_perto;
        uniform vec4 u_rw_alto;
        varying vec2 v_tex_coord;
    """, fragment_functions=RW_NUVENS, fragment_310="""
        // A manhã dá o recorte do céu limpo nos três horários. À tarde a arte já traz nuvens.
        // Uniformes usados em rw_ceu: u_rw_nuvem u_rw_perto u_rw_alto u_rw_noite
        vec2 praia = v_tex_coord * vec2(1672., 941.);
        if (praia.y < 300. && praia.x > 360.) {
            vec3 fundo = gl_FragColor.rgb;
            // No poente o céu de manhã só delimita onde podem passar nuvens.
            vec3 dia = (u_mar_tarde + u_mar_poente + u_rw_noite > .5) ? texture2D(tex3, v_tex_coord).rgb : fundo;
            float ceu = smoothstep(.82, .90, dia.b) * smoothstep(.08, .15, dia.b - dia.r);
            if (ceu > 0.) {
                vec3 limpo = mix(fundo, dia + vec3(.055, .035, .0) * (1. - praia.y / 300.), u_mar_tarde);
                gl_FragColor.rgb = mix(fundo, rw_ceu(praia, limpo, tex2), ceu);
            }
        }
    """)
