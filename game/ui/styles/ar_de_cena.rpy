# ar_de_cena.rpy
# -------------------------------
# AR DE CENA: peças de vento, céu, água e pipa para quem monta um lugar em camadas
# -------------------------------
# As fachadas inteiras usam RwAmbiente (movimento_ambientes.rpy) e as salas, RwVivo (movimento_interiores.rpy). Aqui ficam
# as peças de um plano montado com várias imagens, cada uma a uma distância. Todas seguem o mesmo relógio, a mesma
# rajada (rw_vento) e as mesmas pausas de RwVivo. Com o movimento desligado, ou se algo falhar, aparece "parado".
#
#   RwRecuo(camada, 420)     a camada fica 420 atrás do plano da tela e acompanha a câmera 2.5D (negativo: na frente)
#   RwAr(arte, "nome", ...)  folha, pano, sombra de folha, sombra de nuvem e janela acesa, pelas máscaras de
#                            tools/movimento/ladeira.py
#   RwCeu(arte, dados)       céu limpo com nuvens em duas alturas
#   RwNuvens(arte, dados)    o céu da própria arte, com as nuvens dela andando (máscaras: nuvens_da_arte)
#   RwBaia(arte, dados)      água distante: ondulação, brilho do sol e barco com esteira
#   RwBrilho(mascara, caixa) o sol que escorrega no vidro
#   RwPipa(dados)            pipa no ar, com linha, rabiola e quem a segura
#   RwSoltas(dados)          folhas que caem, aves e insetos em volta das lâmpadas
#
# As medidas são pixels da arte. "quadro" é o pedaço dela que aparece na tela: (x, y, largura).
# ACONTECIMENTOS: o que é pequeno e raro, um de cada vez, em hora sorteada.
#   nome, s = ar_acontece("largo", {"rajada": 5.0, "petalas": 7.0})
# Chame a cada quadro, no render de quem desenha; todas as peças do lugar passam o mesmo nome e os mesmos eventos (com a
# duração de cada um). Devolve o que está acontecendo e há quantos segundos, ou (None, 0.0). ar_sossega(20) segura o
# próximo numa virada da história; ar_dispara("petalas") começa um na hora, para filmar.
#
# ar_recomeca() põe o relógio no zero, para uma chegada abrir sempre igual.

init -2 python:
    def ar_gira(desenho, centro, a, b, c, d):
        """O desenho passado pela matriz em volta de "centro", que vira o (0, 0). São dois quadros porque o motor
        soma a posição do filho antes de aplicar a matriz."""
        meio, peca = renpy.Render(*desenho.get_size()), renpy.Render(*desenho.get_size())
        meio.subpixel_blit(desenho, (-centro[0], -centro[1]))
        det = a * d - b * c
        peca.reverse = renpy.display.matrix.Matrix2D(a, b, c, d)
        peca.forward = renpy.display.matrix.Matrix2D(d / det, -b / det, -c / det, a / det)
        peca.blit(meio, (0, 0))
        return peca

    class RwRecuo(renpy.Displayable):
        """Põe uma camada a outra distância. Em vez de zpos, que some sem perspectiva e perde a profundidade assim que
        cam25_sai começa a voltar, calcula a diferença a partir de onde a câmera está neste quadro."""
        nosave = ["ultimo"]
        ultimo = (1.0, 0.0, 0.0)

        def __init__(self, camada, recuo, **properties):
            super(RwRecuo, self).__init__(**properties)
            self.camada, self.recuo = camada, float(recuo)

        def visit(self):
            return [self.camada]

        # rw_movimento_ativo() desce pelos "children".
        children = property(lambda self: [self.camada])

        def _equals(self, outro):
            return type(self) is type(outro) and self.recuo == outro.recuo and self.camada == outro.camada

        def per_interact(self):
            renpy.redraw(self, 0)

        # O fundo percorrido neste quadro: (instante, as camadas dele, da mais distante para a mais próxima).
        volta = (None, [])

        def em_cena(self):
            """As camadas do fundo de agora, se esta for uma delas. No corte, o quadro que sai não segue a câmera do que
            entra. Uma busca por quadro serve a todas."""
            instante = renpy.display.interface.frame_time
            if RwRecuo.volta[0] != instante:
                camadas, fila = [], [renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")]
                while fila:
                    d = fila.pop(0)
                    if isinstance(d, RwRecuo):
                        camadas.append(d)
                        continue
                    d = getattr(d, "target", None) or d
                    fila.extend(getattr(d, "children", None) or [c for c in (getattr(d, "child", None),) if c is not None])
                RwRecuo.volta = (instante, camadas)
            return RwRecuo.volta[1] if any(d is self for d in RwRecuo.volta[1]) else None

        def _tts(self, raw=False):
            # Paisagem não tem o que ler, e a leitura desceria por tudo a cada quadro.
            return ""

        def render(self, width, height, st, at):
            camera = renpy.game.context().scene_lists.camera_transform.get("master")
            estado = getattr(camera, "state", None)
            camadas = self.em_cena()
            if camadas:
                antes, self.ultimo = self.ultimo, (1.0, 0.0, 0.0)
                if estado is not None and estado.perspective:
                    longe = config.perspective[1]
                    perto = longe + (estado.zpos or 0.0)
                    k = perto / (perto + self.recuo)
                    self.ultimo = ((longe + self.recuo) / longe * k,
                                   (estado.xoffset or 0.0) * (1 - k), (estado.yoffset or 0.0) * (1 - k))
                    # Com a câmera parada, só a primeira camada olha para ela a cada quadro; quando anda, chama as outras.
                    if self is camadas[0]:
                        for camada in camadas if antes != self.ultimo else [self]:
                            renpy.redraw(camada, 0)
                    elif antes != self.ultimo:
                        renpy.redraw(self, 0)
            zoom, dx, dy = self.ultimo
            desenho = renpy.render(self.camada, width, height, st, at)
            largura, altura = desenho.get_size()
            if zoom == 1.0 and not dx and not dy:
                return desenho
            peca = ar_gira(desenho, (largura / 2.0, altura / 2.0), zoom, 0, 0, zoom)
            rv = renpy.Render(largura, altura)
            rv.subpixel_blit(peca, (largura / 2.0 + dx, altura / 2.0 + dy))
            return rv

init 1 python:
    class ArRelogio(python_object):
        """Um relógio só para todas as camadas: trocar a câmera refaz o fundo, e cada uma recomeçaria do zero."""
        base = atraso = 0.0

        def agora(self):
            t = (renpy.display.interface.frame_time or renpy.display.core.get_time()) - self.base
            # Ao carregar, a pausa salva pode estar no futuro deste relógio.
            if t + self.atraso < rw_movimento_marco[0]:
                self.atraso = rw_movimento_marco[0] - t
            return t + self.atraso

    AR_RELOGIO = ArRelogio()

    class ArAcaso(python_object):
        """O sorteio. Não entra no save nem na volta: carregar recomeça a espera, e voltar não repete nada."""
        lugar = None

        def __init__(self):
            self.sorteio = _RwSorteio()
            self.limpa()

        def limpa(self, lugar=None, tempo=0.0):
            # O pedido vale para o lugar em que foi feito, ou para o primeiro que aparecer depois de recomeçar.
            if lugar is None or self.lugar is not None:
                self.pedido = None
            if lugar is None:
                self.sossego = self.calado = 0.0
            self.lugar, self.nome, self.ultimo = lugar, None, None
            self.inicio, self.fim, self.proximo = tempo, tempo, tempo + self.sorteio.uniform(4, 10)

        def passa(self, lugar, eventos, tempo):
            # Lugar novo ou relógio que voltou atrás: espera de novo.
            if lugar != self.lugar or tempo < self.inicio:
                if tempo < self.inicio:
                    self.calado = 0.0
                self.limpa(lugar, tempo)
            # O sossego conta do primeiro quadro depois do pedido e segue valendo se o lugar trocar.
            if self.sossego:
                self.calado, self.sossego = max(self.calado, tempo + self.sossego), 0.0
            if self.nome and tempo >= self.fim:
                self.nome = None
            if self.pedido in eventos or not self.nome and tempo >= max(self.proximo, self.calado) and not renpy.get_screen("choice"):
                nome = self.pedido if self.pedido in eventos else self.sorteio.choice([n for n in sorted(eventos) if n != self.ultimo] or sorted(eventos))
                self.nome = self.ultimo = nome
                self.pedido, self.inicio, self.fim = None, tempo, tempo + eventos[nome]
                self.proximo = self.fim + self.sorteio.uniform(15, 60)
            return (self.nome, tempo - self.inicio) if self.nome else (None, 0.0)

    AR_ACASO = ArAcaso()
    config.after_load_callbacks.append(AR_ACASO.limpa)

    def ar_acontece(lugar, eventos):
        tempo = rw_movimento_tempo(RW_RELOGIO.desenha(AR_RELOGIO.agora()))
        return AR_ACASO.passa(lugar, eventos, tempo) if tempo is not None and eventos else (None, 0.0)

    def ar_dispara(nome):
        AR_ACASO.pedido = nome

    def ar_sossega(segundos=20.0):
        AR_ACASO.sossego = max(AR_ACASO.sossego, segundos)

    def ar_recomeca():
        rw_movimento_iniciar()
        AR_RELOGIO.base, AR_RELOGIO.atraso = renpy.display.core.get_time(), 0.0
        AR_ACASO.limpa()

    # A rajada sorteada: segundos que leva por pixel, quando chega ao auge, quando cede e quando acaba.
    AR_SOPRO = (.0011, .7, 1.3, 3.2)

    def ar_sopro(x, acaso):
        """Quanto a rajada sorteada sopra em x: ela entra pela esquerda e atravessa a cena."""
        passo, auge, cede, fim = AR_SOPRO
        v = acaso[1] - x * passo
        return rw_liso(v / auge) * (1 - rw_liso((v - cede) / (fim - cede))) if acaso[0] == "rajada" else 0.0

    def ar_leve():
        """No navegador, o mesmo desenho com menos coisa solta."""
        return renpy.emscripten or renpy.variant("web")

    class RwCamada(RwVivo):
        """O que as peças têm em comum: relógio, pausas e a volta para a imagem parada."""
        nosave = RwVivo.nosave + ["modelo", "acaso"]
        modelo = None
        ate = 1e9
        acaso = (None, 0.0)

        def __init__(self, arquivo, quadro=(0, 0, 1536), parado=None, caixa=None, lugar=(None, {}), tam=(1536, 1024), cada=0.0, **properties):
            """lugar: (nome, eventos) de ar_acontece. tam: o tamanho da arte. cada: segundos entre um desenho e outro; num
            plano de muitas camadas, a folha a 30 por segundo custa metade e não se nota."""
            self.sorteado, self.tam, self.cada = lugar, tuple(float(n) for n in tam), cada
            x, y, largura = quadro
            self.quadro, self.zoom = quadro, config.screen_width / float(largura)
            super(RwCamada, self).__init__(arquivo, parado=parado or Transform(arquivo,
                crop=(x, y, largura, largura * 9 // 16), zoom=self.zoom), **properties)
            self.caixa = caixa or (0, 0) + tuple(int(n) for n in self.tam)

        def _equals(self, outro):
            return self is outro

        def _tts(self, raw=False):
            return ""

        def programas(self):
            return [self.programa]

        def render(self, width, height, st, at):
            agora = RW_RELOGIO.desenha(AR_RELOGIO.agora())
            tempo = rw_movimento_tempo(agora)
            self.ligado = tempo is not None
            if self.ligado and not self.falhou:
                try:
                    if not all([rw_movimento_programa(nome) for nome in self.programas()]):
                        raise Exception("programa recusado")
                    rv = renpy.Render(config.screen_width, config.screen_height)
                    self.acaso = ar_acontece(*self.sorteado)
                    self.anima(rv, tempo)
                    if not (rw_movimento_pausas and agora - rw_movimento_marco[0] > RW_MOVIMENTO_RAMPA):
                        rw_movimento_pede(self, self.cada)
                    return rv
                except Exception as erro:
                    self.falhou = True
                    renpy.display.log.write("Ar de %s: %r", self.arquivo, erro)
            return renpy.render(self.parado, width, height, st, at)

        def onde(self):
            """O retângulo da tela coberto pela caixa, e o mesmo retângulo em pixels da arte."""
            x, y, z = self.quadro[0], self.quadro[1], self.zoom
            x0, y0 = max(0, math.floor((self.caixa[0] - x) * z)), max(0, math.floor((self.caixa[1] - y) * z))
            x1 = min(config.screen_width, math.ceil((self.caixa[2] - x) * z))
            y1 = min(config.screen_height, math.ceil((self.caixa[3] - y) * z))
            return (x0, y0, x1 - x0, y1 - y0), (x + x0 / z, y + y0 / z, (x1 - x0) / z, (y1 - y0) / z)

        def anima(self, rv, tempo):
            (x, y, w, h), arte = self.onde()
            if w <= 0 or h <= 0:
                return
            if self.modelo is None:
                self.modelo = Model(size=(w, h)).shader(self.programa)
                for figura in self.figuras():
                    self.modelo.texture(figura if isinstance(figura, renpy.Displayable) else Image(figura))
                x0, y0, x1, y1 = self.caixa
                self.modelo.uniform("u_ar_onde", arte).uniform("u_ar_tam", self.tam)
                self.modelo.uniform("u_ar_caixa", (float(x0), float(y0), float(x1 - x0), float(y1 - y0)))
                self.prepara(self.modelo)
            self.modelo.uniform("u_rw_tempo", tempo % RW_MOVIMENTO_CICLO)
            nome, s = self.acaso
            self.modelo.uniform("u_ar_acaso", (s if nome == "rajada" else -9.0, s if nome == "lampada" else -9.0))
            self.passo(self.modelo, tempo)
            rv.blit(self.modelo.render(w, h, 0, 0), (x, y))

        def figuras(self):
            return [self.arquivo]

        def prepara(self, modelo):
            pass

        def passo(self, modelo, tempo):
            pass

    def ar_janela(tempo):
        """(qual janela, quanto apagada): de quando em quando uma se apaga, fica assim um tempo e acende de novo. Só uma
        por vez. As numeradas vão de 10 a 240, de dez em dez."""
        vez = int(tempo // 17)
        s = _RwSorteio(vez * 7919)
        sai, v = s.uniform(1, 6), tempo - vez * 17
        return 10.0 * s.randint(1, 24), rw_liso((v - sai) / .5) * (1 - rw_liso((v - sai - s.uniform(5, 9)) / .35))

    class RwAr(RwCamada):
        """mascaras: começo do nome em _vento, _recorte e _tras. solta: o que balança tem fundo pintado atrás (1), é só
        ele que aparece (2), ou a beirada velha do recorte sai (3). sombra: quanto a sombra das folhas anda. nuvem: (força, tamanho, velocidade, início) da
        sombra de nuvem que passa por cima."""
        programa = "rw.ar"

        def __init__(self, arquivo, mascaras, caixa, quadro=(0, 0, 1536), noite=False, solta=0, sombra=1.0, nuvem=(0, 1, 0, 0),
                     tom=(1.0, .94, .80), **properties):
            self.mascaras, self.valores = mascaras, {"u_ar_modo": (float(solta), float(sombra)), "u_rw_noite": float(noite),
                "u_ar_nuvem": tuple(float(n) for n in nuvem), "u_ar_tom": tom}
            super(RwAr, self).__init__(arquivo, quadro, caixa=caixa, **properties)

        def figuras(self):
            tras = self.mascaras + "_tras.webp"
            return [self.arquivo, self.mascaras + "_vento.webp", self.mascaras + "_recorte.webp",
                    tras if self.valores["u_ar_modo"][0] == 1 else self.mascaras + "_recorte.webp"]

        def prepara(self, modelo):
            for nome, valor in self.valores.items():
                modelo.uniform(nome, valor)

        def passo(self, modelo, tempo):
            modelo.uniform("u_ar_janela", ar_janela(tempo) if self.valores["u_rw_noite"] else (0.0, 0.0))

    class RwCeu(RwCamada):
        """dados: "perto" e "alto" como em RW_AMBIENTES; "cor" da nuvem. Sem eles, as nuvens são as da própria arte
        ("nuvens", em tools/movimento/ladeira.py), em três faixas de altura."""
        programa = "rw.ar_ceu"

        def __init__(self, arquivo, dados, noite=False, **properties):
            super(RwCeu, self).__init__(arquivo, **properties)
            self.dados, self.noite = dados, float(noite)

        def figuras(self):
            return [self.dados["limpo"], "images/movimento/mov_nuvens.webp"]

        def prepara(self, modelo):
            modelo.uniform("u_rw_noite", self.noite).uniform("u_rw_nuvem", self.dados.get("cor", (1.0, 1.0, 1.0)))

        def passo(self, modelo, tempo):
            rw_nuvens_posicao(modelo, self.dados, tempo)

    class RwNuvens(RwCamada):
        """dados: "ceu" e "nuvens" (arquivos), "volta" (largura da tira) e "vel" (pixels por segundo, em cima e embaixo)."""
        programa = "rw.ar_nuvens"

        def __init__(self, arquivo, dados, **properties):
            super(RwNuvens, self).__init__(arquivo, **properties)
            self.dados = dados

        def figuras(self):
            return [self.dados["ceu"], self.dados["nuvens"]]

        def passo(self, modelo, tempo):
            volta = float(self.dados["volta"])
            modelo.uniform("u_ar_faixas", tuple(v * tempo % volta for v in self.dados["vel"]) + (volta,))

    class RwBaia(RwCamada):
        """Água vista de longe. dados: "agua" (r = onde é água, g = onde o sol brilha) com o "onde" dela na arte, "horizonte"
        (y), "sol" (cor) e, se houver, "reflexo" (a esteira de sol pintada) e "barco": arquivo, "lugar" (o canto dele na
        arte parada), "casco" (popa e linha d'água, a partir do canto), "vel", "some" e "volta" (o x em que some e o x,
        escondido por alguma coisa, em que volta)."""
        programa = "rw.ar_baia"
        nosave = RwCamada.nosave + ["imagem_barco"]
        imagem_barco = None

        def __init__(self, arquivo, dados, **properties):
            super(RwBaia, self).__init__(arquivo, **properties)
            self.dados = dados
            if "reflexo" in dados:
                self.programa = "rw.ar_baia_sol"

        def figuras(self):
            return [self.arquivo, self.dados["agua"]] + ([self.dados["reflexo"]] if "reflexo" in self.dados else [])

        def prepara(self, modelo):
            x0, y0, x1, y1 = self.dados["onde"]
            modelo.uniform("u_ar_agua", (float(x0), float(y0), float(x1 - x0), float(y1 - y0)))
            modelo.uniform("u_ar_sol", self.dados["sol"]).uniform("u_ar_horizonte", float(self.dados["horizonte"]))

        def barco(self, tempo):
            b = self.dados["barco"]
            x = b["lugar"][0] + b["vel"] * tempo
            if x > b["some"]:
                x = b["volta"] + (x - b["some"]) % (b["some"] - b["volta"])
            return x, b["lugar"][1] + .55 * math.sin(tempo * .9)

        def passo(self, modelo, tempo):
            b = self.dados.get("barco")
            x, y = self.barco(tempo) if b else (-999.0, 0.0)
            modelo.uniform("u_ar_barco", (x + b["casco"][0], b["lugar"][1] + b["casco"][1]) if b else (x, y))

        def anima(self, rv, tempo):
            super(RwBaia, self).anima(rv, tempo)
            if "barco" in self.dados:
                if self.imagem_barco is None:
                    self.imagem_barco = Image(self.dados["barco"]["arquivo"])
                x, y = self.barco(tempo)
                e = self.zoom
                rv.subpixel_blit(ar_gira(renpy.render(self.imagem_barco, 400, 400, 0, 0), (0, 0), e, 0, 0, e),
                    ((x - self.quadro[0]) * e, (y - self.quadro[1]) * e))

    class RwBrilho(RwCamada):
        """O reflexo no vidro anda um pouco, conforme a copa deixa passar o sol. O arquivo diz onde há vidro na caixa."""
        programa = "rw.ar_brilho"

        def __init__(self, arquivo, cor, **properties):
            super(RwBrilho, self).__init__(arquivo, parado=Null(config.screen_width, config.screen_height), **properties)
            self.cor = cor

        def prepara(self, modelo):
            modelo.uniform("u_ar_cor", self.cor)

    def ar_pipa_puxao(acaso):
        """(a mão que puxa, a pipa que sobe, a pipa que cai), de 0 a 1. No mergulho ela embica, leva o puxão e sobe."""
        if acaso[0] != "mergulho":
            return 0.0, 0.0, 0.0
        v = acaso[1] - 1.5
        return (rw_liso(v / .26) * (1 - rw_liso((v - .30) / .7)), rw_liso((v - .10) / .95) * (1 - rw_liso((v - 1.5) / 4.4)),
                rw_liso(acaso[1] / 1.5) * (1 - rw_liso((v - .08) / .80)))

    class RwPipa(RwCamada):
        """Todas as medidas na arte: "no" = onde a linha e a rabiola se amarram na pipa parada; "braco" = ombro e mão."""
        programa = "rw.ar_pipa"

        def __init__(self, dados, luz="", **properties):
            self.dados, self.luz = dados, luz
            super(RwPipa, self).__init__(dados["pasta"] + "pipa_voo" + luz + ".webp", **properties)

        def programas(self):
            return ["rw.ar_linha", "rw.ar_rabiola"]

        def figuras(self):
            pasta = self.dados["pasta"]
            return [pasta + nome + self.luz + ".webp" for nome in ("pipa_voo", "pipa_corpo", "pipa_braco")]

        def voo(self, t, atras=0.0):
            """Onde estava o nó "atras" segundos antes: sobe e desce devagar, e de vez em quando mergulha."""
            x, y = self.dados["no"]
            acaso, t = (self.acaso[0], self.acaso[1] - atras), t - atras
            g, (_, alto, cai) = rw_vento(x, t, 0) - .46 + ar_sopro(x, acaso), ar_pipa_puxao(acaso)
            return (x + 26 * math.sin(t * .31) + 11 * math.sin(t * .83 + 1.3) + 16 * g - 12 * alto + 22 * cai,
                    y + 24 + 15 * math.sin(t * .43 + .5) + 5 * math.sin(t * 1.07) - 9 * g - 30 * alto + 36 * cai)

        def anima(self, rv, tempo):
            z = self.zoom
            tela = lambda p: ((p[0] - self.quadro[0]) * z, (p[1] - self.quadro[1]) * z)
            t, d = tempo, self.dados
            no, antes, depois = self.voo(t), self.voo(t, .06), self.voo(t, -.06)
            vx, vy = (depois[0] - antes[0]) / .12, (depois[1] - antes[1]) / .12
            puxa, alto, cai = ar_pipa_puxao(self.acaso)

            def poe(arquivo, centro, onde, giro, escala):
                """O desenho preso pelo ponto "centro" dele no ponto "onde" da arte."""
                desenho = renpy.render(Image(arquivo), 400, 400, 0, 0)
                c, s, e = math.cos(giro), math.sin(giro), escala * z
                rv.subpixel_blit(ar_gira(desenho, centro, c * e, -s * e, s * e, c * e), tela(onde))

            # O braço vai para trás no puxão e volta; no resto do tempo só acompanha a linha.
            voo, corpo, braco = self.figuras()
            ombro, mao = d["braco"]
            giro = -.26 * puxa + .05 * math.sin(t * .43 + .5)
            dx, dy = mao[0] - ombro[0], mao[1] - ombro[1]
            mao = (ombro[0] + dx * math.cos(giro) - dy * math.sin(giro), ombro[1] + dx * math.sin(giro) + dy * math.cos(giro))
            caixa = d["caixa"]
            poe(corpo, (0, 0), caixa, 0, 1.0)

            def risca(programa, x0, y0, x1, y1, **valores):
                modelo = Model(size=(int((x1 - x0) * z), int((y1 - y0) * z))).shader(programa)
                modelo.uniform("u_ar_onde", (x0, y0, x1 - x0, y1 - y0)).uniform("u_ar_cor", d["cores"][self.luz][programa])
                for nome, valor in valores.items():
                    modelo.uniform("u_ar_" + nome, valor)
                rv.subpixel_blit(modelo.render(0, 0, 0, 0), tela((x0, y0)))

            # Esticada no puxão; frouxa, ela faz barriga a favor do vento.
            barriga = 7 + 17 * (1 - alto) + 5 * math.sin(t * .9) + 1.2 * math.sin(t * 7.3) * (.3 + puxa)
            meio = ((no[0] + mao[0]) / 2 + barriga * .55, (no[1] + mao[1]) / 2 + barriga)
            risca("rw.ar_linha", mao[0] - 6, min(no[1], mao[1]) - 6, max(no[0], meio[0]) + 6, max(mao[1], meio[1]) + 6,
                  pontos=mao + no, meio=meio)
            # A rabiola passa por onde a pipa esteve há pouco.
            rastro = [self.voo(t, .17 * i) for i in range(4)]
            pende = (.72 - .004 * vx, .60 + .22 * math.sin(t * .6) - .006 * vy)
            xs, ys = [p[0] for p in rastro], [p[1] for p in rastro]
            risca("rw.ar_rabiola", min(xs) - 24, min(ys) - 30, max(xs) + 104, max(ys) + 98,
                  rastro=rastro[0] + rastro[1], rastro2=rastro[2] + rastro[3], cai=pende,
                  onda=(t * 5.2 % (2 * math.pi), 5 + 4.5 * rw_vento(no[0], t, 0)))
            poe(voo, d["no_voo"], no, .0042 * vx + .07 * math.sin(t * 1.9) + .035 * math.sin(t * 3.1 + 1) - .16 * puxa + .55 * cai, 1 / 4.0)
            poe(braco, (ombro[0] - caixa[0], ombro[1] - caixa[1]), ombro, giro, 1.0)

    class RwSoltas(RwCamada):
        """Folhas, aves e insetos dos lugares de fora (RW_AMBIENTES), sobre um plano montado."""
        nosave = RwCamada.nosave + ["ultimo", "soltas", "bando", "proximo_bando", "sorteio", "primeiro"]
        ultimo = soltas = bando = sorteio = None
        primeiro, proximo_bando = False, 0.0
        passa_tempo, desenha_soltas, desenha_bando = RwAmbiente.passa_tempo, RwAmbiente.desenha_soltas, RwAmbiente.desenha_bando

        def __init__(self, dados, noite=False, **properties):
            super(RwSoltas, self).__init__("soltas", parado=Null(config.screen_width, config.screen_height), **properties)
            self.dados, self.noite, self.lugar = dict({"solta": []}, **dados), noite, "soltas"
            if ar_leve():
                self.dados["solta"] = [regra[:3] + ((regra[3] + 1) // 2,) + regra[4:] for regra in self.dados["solta"]]

        def programas(self):
            return ["rw.movimento_ave"]

        def camadas(self):
            # Os lugares que desenha_soltas e desenha_bando leem: 2 = onde há céu, 8 = as figuras.
            return [None, None, Solid("#00ff00", xysize=(8, 8))] + [None] * 5 + [Image("images/movimento/mov_soltas.webp")]

        def figuras(self):
            return ["images/movimento/mov_soltas.webp"]

        def anima(self, rv, tempo):
            x, y, largura = self.quadro
            # A rajada que chega às folhas é a do lugar onde elas estão.
            onde = [folha.x for folha in self.soltas or ()] or [0.0]
            self.passa_tempo(self.dados, tempo, ar_sopro(sum(onde) / len(onde), self.acaso), x)
            nome, s = self.acaso
            if nome == "aves" and not self.bando and s < .5:
                self.bando = RwBando(self.sorteio, self.dados["bando"], x - 20)
            tela = lambda a, b: ((a - x) * self.zoom, (b - y) * self.zoom)
            if self.bando:
                self.desenha_bando(rv, tempo, self.zoom, tela)
            self.desenha_soltas(rv, self.dados, tempo, self.zoom, tela)
            if nome == "petalas":
                self.desenha_petalas(rv, s, tela)

        def desenha_petalas(self, rv, s, tela):
            """Meia dúzia se solta da planta, cai dando voltas e fica um pouco no chão. "petalas": (x0, y0, x1, y1, chão)."""
            x0, y0, x1, y1, chao = self.dados["petalas"]
            figuras = renpy.render(Image("images/movimento/mov_soltas.webp"), 704, 192, 0, 0)
            for i in range(6):
                v = s - i * .55
                if v <= 0:
                    continue
                f = i * .381966 % 1
                alto, piso = y0 + (y1 - y0) * (i * .618 % 1), chao + 34 * (i * .27 % 1)
                cai = min(1.0, v / 3.6)
                giro, vira = 1.2 * i + 2.4 * min(v, 3.6), .35 + .65 * abs(math.cos(2.1 * min(v, 3.6) + i))
                onde = (x0 + (x1 - x0) * f + 46 * cai + 15 * math.sin(2.6 * min(v, 3.6) + i), alto + (piso - alto) * cai)
                peca = ar_gira(figuras.subsurface((i % 3 * 64, 0, 64, 64)), (32, 32), *[n * self.zoom * self.dados.get("tamanho", 1) / 3.0 for n in (
                    math.cos(giro), -math.sin(giro) * vira, math.sin(giro), math.cos(giro) * vira)])
                peca.add_shader("renpy.alpha")
                peca.add_uniform("u_renpy_alpha", min(1.0, v / .3) * (1 - rw_liso((v - 4.6) / 1.2)))
                peca.add_uniform("u_renpy_over", 1.0)
                rv.subpixel_blit(peca, tela(*onde))

    AR_VARIAVEIS = """
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform sampler2D tex2;
        uniform sampler2D tex3;
        uniform vec4 u_ar_onde;
        uniform vec4 u_ar_caixa;
        uniform vec2 u_ar_tam;
        uniform vec2 u_ar_modo;
        uniform vec2 u_ar_acaso;
        uniform vec2 u_ar_janela;
        uniform vec4 u_ar_nuvem;
        uniform vec3 u_ar_tom;
        uniform vec4 u_ar_cor;
        uniform float u_rw_tempo;
        uniform float u_rw_noite;
        uniform vec3 u_rw_nuvem;
        uniform vec4 u_rw_perto;
        uniform vec4 u_rw_alto;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """
    AR_COMECO = "vec2 p = u_ar_onde.xy + v_tex_coord * u_ar_onde.zw;"

    AR_FUNCOES = RW_VIVO_PRECISAO + """
        // rw_vento e ar_sopro, com os números deles.
        float ar_rajada(float x) {
            float s = u_ar_acaso.x - x * %r;
            return clamp(""" % AR_SOPRO[0] + RW_VENTO_SHADER + """ + smoothstep(0.0, %r, s) * (1.0 - smoothstep(%r, %r, s)), 0.05, 2.0);
        }
""" % AR_SOPRO[1:] + """
        // w.x = quanto balança, w.y = fase. Os mesmos ritmos de rw_vento, nas fachadas.
        vec2 ar_balanca(vec2 p, vec2 w) {
            float g = ar_rajada(p.x), f = w.y * 6.2832, k = w.x * 16.0;
            // Pano no varal: preso em cima, a onda desce por ele.
            if (w.y > 0.94) return vec2(1.3 * g * g * 0.5 + (0.12 + 0.60 * g) * sin(u_rw_tempo * 1.7 - p.y * 0.05 + p.x * 0.02),
                (0.06 + 0.16 * g) * sin(u_rw_tempo * 2.9 + p.x * 0.11) - 0.30 * g * max(g - 1.0, 0.0)) * k;
            vec2 d = vec2(0.50 * g + (0.32 + 0.62 * g) * sin(u_rw_tempo * 1.35 + f + p.y * 0.004),
                (0.10 + 0.34 * g) * sin(u_rw_tempo * 1.75 + f * 1.7 + p.x * 0.013));
            d += vec2(sin(u_rw_tempo * 4.3 + p.y * 0.15 + p.x * 0.05 + f), cos(u_rw_tempo * 3.9 + p.x * 0.16 + f)) * 0.15 * (0.4 + g);
            // Toldo: preso na armação, sobe e desce. De lado, entortaria o azulejo atrás dele.
            if (w.y > 0.90) d = vec2(0.0, (0.25 + 0.75 * g) * sin(u_rw_tempo * 1.75 + p.x * 0.024) + 0.20 * g * sin(u_rw_tempo * 3.9 + p.x * 0.07));
            return d * k;
        }
    """

    renpy.register_shader("rw.ar", variables=AR_VARIAVEIS, vertex_200="v_tex_coord = a_tex_coord;",
        fragment_functions=AR_FUNCOES, fragment_300=AR_COMECO + """
        vec2 u = (p - u_ar_caixa.xy) / u_ar_caixa.zw;
        vec3 v = texture2D(tex1, u).rgb, r = texture2D(tex2, u).rgb;
        vec4 c = texture2D(tex0, p / u_ar_tam);
        // Onde a camada é vazia e nada passa, a conta acaba aqui.
        if (c.a + v.r + r.g < 0.004) discard;
        if (u_ar_modo.x > 2.5) c *= 1.0 - r.g;
        else if (u_ar_modo.x > 1.5) c = vec4(0.0);
        else if (u_ar_modo.x > 0.5) c = mix(c, texture2D(tex3, u), r.g);
        if (r.b > 0.01 && u_ar_modo.y > 0.0 && u_rw_noite < 0.5) {
            // A sombra pintada da copa anda: tira a daqui e põe a que o vento trouxe.
            vec2 o = ar_rajada(p.x) * u_ar_modo.y * vec2(6.5 * sin(u_rw_tempo * 1.35 + p.x * 0.006) + 3.0, 3.0 * sin(u_rw_tempo * 1.1 + p.x * 0.009));
            float k = clamp(texture2D(tex1, (p - o - u_ar_caixa.xy) / u_ar_caixa.zw).b / max(v.b, 0.2), 0.5, 1.9);
            c.rgb *= mix(vec3(1.0), pow(vec3(k), u_ar_tom), r.b);
        }
        if (v.r > 0.004) {
            vec2 q = p - ar_balanca(p, v.rg);
            vec4 f = texture2D(tex0, q / u_ar_tam);
            if (v.g > 0.94) f.rgb *= 1.0 + min(v.r * 1.6, 0.5) * ar_rajada(p.x) * 0.22 * sin(p.x * 0.085 - u_rw_tempo * 1.9 + p.y * 0.012);
            else f.rgb *= 1.0 + (1.0 - 0.4 * u_rw_noite) * min(v.r * 2.2, 1.0) * ar_rajada(p.x)
                * (0.11 * sin(p.x * 0.034 - u_rw_tempo * 2.3 + p.y * 0.019) + 0.05 * sin(p.x * 0.11 + p.y * 0.09 - u_rw_tempo * 3.7));
            vec3 s = texture2D(tex2, (q - u_ar_caixa.xy) / u_ar_caixa.zw).rgb;
            c = u_ar_modo.x > 2.5 ? f * (1.0 - s.g) : mix(c, f, u_ar_modo.x > 0.5 ? s.r : 1.0);
        }
        // A luz da noite vem depois do vento: o que passa por cima escurece junto, e a janela apagada não volta a acender.
        if (r.b > 0.01 && u_ar_modo.y > 0.0 && u_rw_noite > 0.5) {
            if (v.b > 0.97) {
                c.rgb *= 1.0 + r.b * (0.09 * sin(u_rw_tempo * 1.3 + p.x * 0.002) + 0.05 * sin(u_rw_tempo * 3.1) + 0.03 * sin(u_rw_tempo * 7.7));
                // A lâmpada falha duas vezes e volta.
                if (u_ar_acaso.y > 0.0) c.rgb *= 1.0 - 0.24 * r.b * step(0.15, u_ar_acaso.y) * (step(u_ar_acaso.y, 0.27) + step(0.42, u_ar_acaso.y) * step(u_ar_acaso.y, 0.50));
            } else {
                c.rgb = mix(c.rgb, vec3(0.03, 0.05, 0.11) * c.a + c.rgb * vec3(0.16, 0.20, 0.30), r.b * u_ar_janela.y * step(abs(v.b * 255.0 - u_ar_janela.x), 4.5));
            }
        }
        if (u_ar_nuvem.x > 0.0) {
            float n = (p.x + p.y * 1.3 + u_ar_nuvem.w) / u_ar_nuvem.y;
            float s = smoothstep(0.10, 0.85, sin(n - u_rw_tempo * u_ar_nuvem.z) + 0.30 * sin(n * 2.7 - u_rw_tempo * u_ar_nuvem.z * 2.0 + p.y * 0.017) + 0.12 * sin(p.x * 0.031 + p.y * 0.05));
            c.rgb *= 1.0 - u_ar_nuvem.x * s * vec3(1.0, 0.94, 0.78);
        }
        gl_FragColor = vec4(min(c.rgb, vec3(c.a)), c.a);
        """)

    renpy.register_shader("rw.ar_brilho", variables=AR_VARIAVEIS, vertex_200="v_tex_coord = a_tex_coord;",
        fragment_functions=AR_FUNCOES, fragment_300=AR_COMECO + """
        // O motor só declara o que aparece aqui: u_ar_acaso
        float m = texture2D(tex0, (p - u_ar_caixa.xy) / u_ar_caixa.zw).r;
        float d = p.x + (p.y - u_ar_caixa.y) * 0.55 + 34.0 * sin(u_rw_tempo * 0.42) + 26.0 * ar_rajada(p.x);
        float a = mod(d, 212.0) - 106.0;
        float f = smoothstep(26.0, 14.0, abs(a)) + 0.55 * smoothstep(8.0, 3.0, abs(a - 42.0));
        float k = m * f * (0.55 + 0.45 * sin(u_rw_tempo * 0.8 + p.x * 0.004));
        gl_FragColor = vec4(u_ar_cor.rgb * u_ar_cor.a * k, 0.0);
        """)

    renpy.register_shader("rw.ar_ceu", variables=AR_VARIAVEIS, vertex_200="v_tex_coord = a_tex_coord;",
        fragment_functions=RW_VIVO_PRECISAO + RW_NUVENS, fragment_300=AR_COMECO + """
            // O motor só declara o que aparece aqui: u_rw_nuvem u_rw_perto u_rw_alto
            vec3 s = texture2D(tex0, (p - u_ar_caixa.xy) / u_ar_caixa.zw).rgb;
            // Estrela pisca; o azul em volta não.
            s *= 1.0 + u_rw_noite * 0.45 * smoothstep(0.35, 0.7, s.r + s.g) * sin(u_rw_tempo * 1.7 + floor(p.x * 0.11) * 2.3 + floor(p.y * 0.13));
            gl_FragColor = vec4(rw_ceu(p, s, tex1), 1.0);
        """)

    renpy.register_shader("rw.ar_nuvens", variables=AR_VARIAVEIS + """
        uniform vec3 u_ar_faixas;
    """, vertex_200="v_tex_coord = a_tex_coord;", fragment_functions=RW_VIVO_PRECISAO, fragment_300=AR_COMECO + """
        vec2 u = (p - u_ar_caixa.xy) / u_ar_caixa.zw;
        vec3 c = texture2D(tex0, u).rgb;
        // As duas faixas estão uma embaixo da outra no mesmo arquivo. Sem mipmap, por causa da volta.
        float y = clamp(u.y, 0.003, 0.997) * 0.5;
        vec4 b = texture2D(tex1, vec2(fract((p.x - u_ar_faixas.y) / u_ar_faixas.z), y + 0.5), -12.0);
        vec4 a = texture2D(tex1, vec2(fract((p.x - u_ar_faixas.x) / u_ar_faixas.z), y), -12.0);
        c = c * (1.0 - b.a) + b.rgb;
        gl_FragColor = vec4(c * (1.0 - a.a) + a.rgb, 1.0);
    """)

    for _ar_nome, _ar_reflexo in (("rw.ar_baia", ""), ("rw.ar_baia_sol", """
        // A esteira que a arte pintou falha aqui e ali.
        vec4 e = texture2D(tex2, p / u_ar_tam);
        c = mix(c, c * (1.0 - e.a) + e, 0.35 + 0.65 * smoothstep(0.25, 0.75, ar_ruido(vec2(p.x * 0.045 - u_rw_tempo * 0.25, p.y * 0.35 + u_rw_tempo * 0.5))));
    """)):
        renpy.register_shader(_ar_nome, variables=AR_VARIAVEIS + """
            uniform vec4 u_ar_agua;
            uniform vec3 u_ar_sol;
            uniform float u_ar_horizonte;
            uniform vec2 u_ar_barco;
        """, vertex_200="v_tex_coord = a_tex_coord;", fragment_functions=RW_VIVO_PRECISAO + """
            float ar_sorte(vec2 n) { return fract(sin(dot(mod(n, 289.0), vec2(12.9898, 78.233))) * 43758.5453); }
            float ar_ruido(vec2 p) {
                vec2 i = floor(p), f = fract(p);
                f = f * f * (3.0 - 2.0 * f);
                return mix(mix(ar_sorte(i), ar_sorte(i + vec2(1.0, 0.0)), f.x), mix(ar_sorte(i + vec2(0.0, 1.0)), ar_sorte(i + vec2(1.0, 1.0)), f.x), f.y);
            }
        """, fragment_300=AR_COMECO + """
            vec2 m = texture2D(tex1, (p - u_ar_agua.xy) / u_ar_agua.zw).rg;
            if (p.y < u_ar_agua.y + 1.0) m = vec2(0.0);
            // Perto do horizonte tudo é mais miúdo e mais lento.
            float longe = clamp((p.y - u_ar_horizonte) / 130.0, 0.0, 1.0), z = mix(0.35, 1.0, longe);
            vec2 o = vec2(sin(p.y * 0.9 / z + u_rw_tempo * 1.3) * 1.1, sin(p.x * 0.05 / z + p.y * 0.35 / z + u_rw_tempo * 1.1) * 0.9) * z * m.x;
            vec4 c = texture2D(tex0, (p + o) / u_ar_tam);
            """ + _ar_reflexo + """
            if (m.x > 0.01) {
                vec2 q = vec2(p.x / (26.0 * z), (p.y - u_ar_horizonte) / (2.6 * z));
                float n = ar_ruido(q + vec2(u_rw_tempo * 0.30, -u_rw_tempo * 0.34)) - ar_ruido(q * vec2(0.63, 0.8) + vec2(-u_rw_tempo * 0.22, 7.0 - u_rw_tempo * 0.25));
                c.rgb *= 1.0 + 0.16 * m.x * n * (0.5 + 0.5 * z);
                // Manchas largas de vento correm pela água.
                c.rgb *= 1.0 + 0.07 * m.x * (ar_ruido(vec2(p.x * 0.006 - u_rw_tempo * 0.07, p.y * 0.03)) - 0.5);
                // Faísca: um traço deitado que acende e some, cada um na sua hora.
                vec2 g = vec2(p.x / (11.0 * z), (p.y - u_ar_horizonte) / (3.4 * z)), i = floor(g), f = fract(g) - 0.5;
                f.x += (ar_sorte(i + 3.0) - 0.5) * 0.5;
                float s = ar_sorte(i), pisca = pow(max(0.0, sin(u_rw_tempo * (0.7 + 1.1 * ar_sorte(i + 11.0)) + s * 44.0)), 18.0);
                c.rgb += u_ar_sol * m.x * step(1.0 - 0.75 * m.y, s) * pisca * (1.0 - smoothstep(0.10, 0.44, length(f * vec2(1.0, 1.7)))) * (0.35 + 0.65 * m.y);
                // Esteira: espuma que abre e se desfaz atrás do casco.
                vec2 w = vec2(u_ar_barco.x - p.x, p.y - u_ar_barco.y);
                float k = w.x / 120.0;
                if (k > -0.05 && k < 1.0) {
                    float abre = 0.9 + 5.5 * max(k, 0.0), cai = (1.0 - max(k, 0.0)) * smoothstep(-0.05, 0.02, k);
                    float beira = (abs(w.y) - abre * 0.75) / (0.55 + k), meio = w.y / (0.6 + 1.2 * k), risco = exp(-beira * beira) + 0.8 * exp(-meio * meio) * (1.0 - k);
                    c.rgb += u_ar_sol * risco * cai * cai * (0.35 + 0.65 * ar_ruido(vec2(p.x * 0.35 + u_rw_tempo * 1.2, p.y * 0.9))) * 0.75;
                }
            }
            gl_FragColor = vec4(min(c.rgb, vec3(c.a)), c.a);
        """)

    # A linha é uma curva só, da mão ao nó. Sem textura, a malha não traz a_tex_coord.
    renpy.register_shader("rw.ar_linha", variables=AR_VARIAVEIS.replace("attribute vec2 a_tex_coord;", "attribute vec4 a_position;\nuniform vec2 u_model_size;") + """
        uniform vec4 u_ar_pontos;
        uniform vec2 u_ar_meio;
    """, vertex_200="v_tex_coord = a_position.xy / u_model_size;", fragment_300=AR_COMECO + """
        float d = 1e5;
        vec2 a = u_ar_pontos.xy;
        for (int i = 1; i <= 16; i++) {
            float s = float(i) / 16.0;
            vec2 b = mix(mix(u_ar_pontos.xy, u_ar_meio, s), mix(u_ar_meio, u_ar_pontos.zw, s), s), e = b - a;
            d = min(d, length(p - a - e * clamp(dot(p - a, e) / dot(e, e), 0.0, 1.0)));
            a = b;
        }
        gl_FragColor = vec4(u_ar_cor.rgb, 1.0) * u_ar_cor.a * (1.0 - smoothstep(0.35, 1.15, d));
    """)

    # Fita de duas cores. Cada ponto dela passa onde o nó esteve, e ondula mais perto da ponta.
    renpy.register_shader("rw.ar_rabiola", variables=AR_VARIAVEIS.replace("attribute vec2 a_tex_coord;", "attribute vec4 a_position;\nuniform vec2 u_model_size;") + """
        uniform vec4 u_ar_rastro;
        uniform vec4 u_ar_rastro2;
        uniform vec2 u_ar_cai;
        uniform vec2 u_ar_onda;
    """, vertex_200="v_tex_coord = a_position.xy / u_model_size;", fragment_functions="""
        vec2 ar_fita(float s, vec4 a, vec4 b, vec2 cai, vec2 onda) {
            float u = 1.0 - s;
            vec2 passou = a.xy * u * u * u + 3.0 * a.zw * s * u * u + 3.0 * b.xy * s * s * u + b.zw * s * s * s;
            vec2 d = normalize(cai);
            return passou + d * s * 74.0 + vec2(-d.y, d.x) * (sin(s * 9.5 - onda.x) - sin(-onda.x) * u * u) * onda.y * smoothstep(0.0, 0.45, s);
        }
    """, fragment_300=AR_COMECO + """
        float d = 1e5, onde = 0.0;
        vec2 a = u_ar_rastro.xy;
        for (int i = 1; i <= 18; i++) {
            float s = float(i) / 18.0;
            vec2 b = ar_fita(s, u_ar_rastro, u_ar_rastro2, u_ar_cai, u_ar_onda), e = b - a;
            float k = clamp(dot(p - a, e) / max(dot(e, e), 0.01), 0.0, 1.0), l = length(p - a - e * k);
            if (l < d) { d = l; onde = (float(i) - 1.0 + k) / 18.0; }
            a = b;
        }
        float largo = mix(1.3, 2.6, smoothstep(0.0, 0.2, onde));
        vec3 cor = mix(vec3(1.0, 0.80, 0.10), vec3(0.93, 0.20, 0.08), step(0.5, fract(onde * 3.5))) * u_ar_cor.rgb;
        cor = mix(cor, vec3(0.20, 0.09, 0.05), smoothstep(largo - 0.9, largo - 0.1, d));
        gl_FragColor = vec4(cor, 1.0) * (1.0 - smoothstep(largo, largo + 0.8, d));
    """)
