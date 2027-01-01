# movimento_ambientes.rpy
# -------------------------------
# LUGARES QUE SE MEXEM: vento, nuvem, sombra, folhas soltas e a chegada
# -------------------------------
# Uso: renpy.show("bg nome", what=rw_ambiente(arquivo)) na chegada e rw_fachada(arquivo, quadro) numa cena da
# história. Os nomes de RW_AMBIENTES_FUNDOS já são vivos. Sem entrada em RW_AMBIENTES_ARTE, com o movimento desligado ou se algo falhar, aparece a ilustração de sempre.
#
# A arte não é redesenhada nem esticada: parede, telhado, poste e letreiro são lidos
# sempre no mesmo ponto. Só o que a máscara marca muda de lugar, e atrás dele há fundo pintado.
#
# A chegada: na primeira visita a câmera entra inteira, sem corte. Depois, rw_chegada_pular() leva ao
# quadro final. Quem já viu fica em persistent.rw_chegadas, por lugar. A tela que a acompanha
# pergunta a rw_chegada_andando() e rw_chegada_vista(), e é refeita quando a câmera para.
#
# Parar e seguir: rw_movimento_parar("motivo") e rw_movimento_seguir("motivo"). Qualquer tela
# aberta já para o fundo, também as novas. RW_MOVIMENTO_SEGUE lista as que não pedem leitura nem resposta.
# Um painel que abre o texto na própria tela guarda isso em "aberto" (SetScreenVariable): aberto, também para.
define RW_MOVIMENTO_SEGUE = {"say", "nvl", "notify", "skip_indicator",
    # o próprio lugar
    "cenario_endereco", "im_interior", "im_mapa", "im_deslocamento", "im_transicao", "quarto_objetos", "quarto_ambiente",
    "cena_olhar", "interior_observar",
    "epilogo_quarto", "epilogo_titulo", "epilogo_convite", "campus_mesa_quadros", "conteudos_localidades",
    "informacoes_demoday", "informacoes_mostra", "vn_emotes", "vn_sinal_releitura",
    # avisos de canto e botões
    "hud_avisos", "lugar_titulo", "abertura_letreiro", "inventory_button", "pausa_conversa", "autosave_feedback", "chamada_recebida_aviso", "ligacao_faixa",
    "mensagem_recebida_aviso", "favor_aceito_aviso", "favor_concluido_aviso"}

default persistent.rw_chegadas = set()

init python:
    import math
    from copy import copy as _rw_copy
    # Sorteio próprio: o global tem semente nas partidas automáticas.
    from random import Random as _RwSorteio

    class RwRelogio(python_object):
        """Último instante desenhado e o último lugar de fora. Fica fora do save."""
        agora = quando = 0.0
        lugar = None
        # Quanto o bondinho foi adiantado, e se alguém pediu para vê-lo subir.
        bonde = 0.0
        sobe = False

        def desenha(self, instante):
            self.agora, self.quando = instante, renpy.display.core.get_time()
            return instante

        def ja(self):
            """O instante de agora. Parado, o fundo não é redesenhado, e o último desenho fica para trás."""
            return self.agora + renpy.display.core.get_time() - self.quando

    RW_RELOGIO = RwRelogio()

    def rw_movimento_ativo():
        """O lugar vivo da cena, de fora (RwAmbiente) ou de dentro (RwVivo), também sob a câmera 2.5D."""
        def procura(d):
            if isinstance(d, (RwAmbiente, RwVivo)):
                return d
            if isinstance(d, renpy.display.image.ImageReference):
                return procura(d.target or (d.find_target() and d.target))
            if isinstance(d, renpy.display.layout.Container):
                return next(filter(None, map(procura, d.children)), None)
            if isinstance(d, (renpy.display.motion.Transform, renpy.display.layout.DynamicDisplayable)):
                return procura(d.child)
        itens = renpy.game.context().scene_lists.layers
        return next(filter(None, (procura(i.displayable) for c in ("master", "meio") for i in itens[c])), None)

    # Todo seno do shader tem frequência em centésimos: a cada 200 pi segundos eles recomeçam juntos.
    RW_MOVIMENTO_CICLO = 200 * math.pi

    def rw_movimento_parar(motivo):
        # Sem lugar vivo não há o que parar, e a pausa iria à toa para o save.
        return bool(rw_movimento_ativo()) and rw_movimento_pausar(motivo, RW_RELOGIO.agora)

    def rw_movimento_seguir(motivo):
        mudou = rw_movimento_retomar(motivo, RW_RELOGIO.ja())
        fundo = rw_movimento_ativo()
        if mudou and fundo:
            renpy.redraw(fundo, 0)
        return mudou

    # Quando o botão destes painéis está à vista. Uma cena sem o painel não limpa o "aberto" a tempo.
    RW_MOVIMENTO_PAINEIS = {
        "informacoes_cenarios": lambda: cenario_informacao_visivel() and cenario_informacao_servico(),
        "informacoes_mostra": lambda: cenario_informacao_visivel(),
        "informacoes_demoday": lambda: demoday_informacao_visivel(),
        "quadro_cena_overlay": lambda: quadro_cena_visivel(),
    }

    def rw_movimento_lendo(tela):
        painel = renpy.get_screen(tela)
        return bool(painel and painel.scope.get("aberto") and RW_MOVIMENTO_PAINEIS.get(tela, lambda: True)())

    def rw_movimento_telas():
        abertas = {t for t in renpy.get_showing_tags("screens") if not t.startswith("_")}
        seguem = abertas & (RW_MOVIMENTO_SEGUE | set(config.overlay_screens))
        if abertas - seguem or any(map(rw_movimento_lendo, seguem)):
            rw_movimento_parar("tela")
        else:
            rw_movimento_seguir("tela")

    # A cada reinício, e não só no começo da interação: Show e Hide de um botão não trazem fala nova.
    config.interact_callbacks.append(rw_movimento_telas)

    def rw_chegada_andando():
        fundo = rw_movimento_ativo()
        return bool(fundo and fundo.chegando)

    def rw_chegada_vista():
        fundo = rw_movimento_ativo()
        return bool(fundo and fundo.vista)

    def rw_chegada_pular():
        fundo = rw_movimento_ativo()
        if fundo:
            fundo.para_camera()

    RW_MOVIMENTO_PROGRAMAS = {}

    def rw_movimento_programa(nome):
        """O motor só compila ao desenhar, quando já não dá para trocar pela ilustração."""
        if nome not in RW_MOVIMENTO_PROGRAMAS:
            try:
                renpy.display.draw.shader_cache.get((nome,))
                RW_MOVIMENTO_PROGRAMAS[nome] = True
            except Exception as erro:
                renpy.display.log.write("Programa %s recusado: %r", nome, erro)
                RW_MOVIMENTO_PROGRAMAS[nome] = False
        return RW_MOVIMENTO_PROGRAMAS[nome]

    def rw_liso(x):
        x = max(0.0, min(1.0, x))
        return x * x * (3 - 2 * x)

    # O vento de todo lugar aberto: o Python e os shaders leem estes números.
    RW_VENTO = (.46, .36, .62, .0021, .24, 1.43, .0048)
    RW_VENTO_SHADER = "(%r + %r * sin(u_rw_tempo * %r - x * %r) + %r * sin(u_rw_tempo * %r - x * %r + 1.0))" % RW_VENTO

    def rw_vento(x, tempo, rajada):
        """A mesma rajada do shader, para as folhas soltas irem com as árvores."""
        meio, a, ta, xa, b, tb, xb = RW_VENTO
        return max(.05, min(2.0, meio + a * math.sin(tempo * ta - x * xa) + b * math.sin(tempo * tb - x * xb + 1) + rajada))

    def rw_dentro(x, y, largura):
        """O que a câmera vê nunca passa da borda da arte."""
        largura = min(largura, 1536.0)
        meia, alta = largura / 2, largura * .28125
        return (max(meia, min(1536 - meia, x)), max(alta, min(1024 - alta, y)), largura)

    def rw_chegada(dados, passo):
        """Câmera do lugar e a do galho junto dela, que está a outra distância e anda mais."""
        falta = 1 - rw_liso(1 - (1 - passo) ** 1.35)
        fim = dados["fim"]
        cam = rw_dentro(*[b + (a - b) * falta for a, b in zip(dados["cam"], fim)])
        return cam, rw_dentro(fim[0] + (cam[0] - fim[0]) * 1.16, fim[1] + (cam[1] - fim[1]) * 1.16, fim[2] * (cam[2] / fim[2]) ** 1.5)

    class RwSolta(python_object):
        """Uma folha ou pétala: cai, pousa, descansa e recomeça."""
        def __init__(self, sorteio, regra, i):
            self.s, self.regra, self.i = sorteio, regra, i
            self.recomeca()
            self.y += sorteio.random() * (self.fim - self.y)
            self.x += sorteio.random() * 160
            if i % 3 == 0:
                self.y = self.fim
                self.chao = sorteio.uniform(.01, 5)

        def recomeca(self):
            r = self.s.random
            figura, (x0, y0, x1, y1), (chao0, chao1), quantas, (r0, r1) = self.regra
            self.celula = {"petala": 0, "folha": 3, "amarela": 6}[figura] + self.i % 3
            self.x, self.y = x0 + r() * (x1 - x0), y0 + r() * (y1 - y0)
            self.fim = chao0 + r() * (chao1 - chao0)
            # Quem pousa mais perto da câmera é maior.
            self.raio = (r0 + r() * (r1 - r0)) * (.72 + .5 * (self.fim - chao0) / (chao1 - chao0 + 1))
            self.cai, self.fase, self.giro = 46 + r() * 38, r() * 6.28, r() * 6.28
            self.gira = (-1 if r() < .5 else 1) * (.7 + r() * 1.3)
            self.chao = self.nasce = 0.0
            self.dura = 5 + r() * 6

        def anda(self, dt, tempo, rajada):
            w = rw_vento(self.x, tempo, rajada)
            if not self.chao:
                self.nasce = min(1.0, self.nasce + dt * 2)
                self.fase += dt * (1.7 + w * .8)
                self.x += dt * (14 + 58 * w + 34 * math.sin(self.fase))
                self.y += dt * self.cai * (1.05 - .35 * math.cos(self.fase * 2) - (.25 if w > 1.1 else 0))
                self.giro += dt * self.gira * (1 + w * .9)
                if self.y >= self.fim:
                    self.y, self.chao = self.fim, .001
            else:
                self.chao += dt
                if w > 1.02:
                    self.x += dt * (w - 1.02) * 70
                    self.giro += dt * (w - 1.02) * 2
                if self.chao > self.dura or self.x > 1570:
                    self.recomeca()

    class RwBando(python_object):
        def __init__(self, sorteio, faixa, x):
            r = sorteio.random
            self.x, self.y, self.v = x, faixa[0] + r() * (faixa[1] - faixa[0]) + 30, 92 + r() * 24
            self.aves = [(-((i + 1) // 2) * (30 + r() * 12), (-1 if i % 2 else 1) * ((i + 1) // 2) * (9 + r() * 7),
                          r() * 6, 9 + r() * 4) for i in range(5 + int(r() * 3))]

    def rw_movimento_pede(quem, cada=0):
        """Pede o próximo desenho. Pedir "já" a cada quadro ocupa a fila de eventos e o motor nunca chega a adiantar as
        próximas imagens: os três primeiros quadros de cada clique deixam essa folga."""
        folga = getattr(quem, "folga", 0)
        quem.folga = max(0, folga - 1)
        renpy.redraw(quem, max(cada, 0.04) if folga else cada)

    # Sobe em 32 s, espera na estação, desce em 32 s e espera. A outra cabine faz o contrário.
    RW_BONDINHO_VOLTA = 84.0

    def rw_bondinho(tempo):
        """Onde está a primeira cabine: 0 embaixo, 1 em cima."""
        w = (tempo + RW_RELOGIO.bonde) % RW_BONDINHO_VOLTA
        return rw_liso(w / 32.0) if w < 42 else 1 - rw_liso((w - 42) / 32.0)

    def rw_bondinho_sobe():
        """Para a hora em que a narração olha para ele: assim que as duas cabines estão atrás dos morros, uma já entra no vão."""
        RW_RELOGIO.sobe = True

    def rw_bondinho_adianta(tempo, entra, some):
        # Só com as duas escondidas: o salto não se vê.
        w = (tempo + RW_RELOGIO.bonde) % (RW_BONDINHO_VOLTA / 2)
        if not entra <= w <= some:
            RW_RELOGIO.bonde += (entra - w) % (RW_BONDINHO_VOLTA / 2)
            RW_RELOGIO.sobe = False

    def rw_chuva(rv, tempo, altura=1080):
        """As duas cortinas de gotas, no mesmo relógio do vento: param junto com ele."""
        for nome, dura in (("longe", .95), ("perto", .55)):
            gotas = renpy.render(Image("images/cidade/chuva_%s.webp" % nome), 1920, 1080, 0, 0)
            y = tempo / dura % 1 * 1080
            rv.subpixel_blit(gotas, (0, y - 1080))
            rv.subpixel_blit(gotas, (0, y))
            if altura > 1080:
                rv.subpixel_blit(gotas, (0, y + 1080))

    class RwAmbiente(renpy.Displayable):
        """Um lugar com vento. O tempo vem de rw_movimento_tempo, que para com escolha e bancada."""

        nosave = ["modelo", "imagens", "atraso", "ligado", "falhou", "ultimo", "soltas", "bando", "proximo_bando", "sorteio", "chegando", "vista", "primeiro", "vez", "lido", "salto", "folga", "pulou", "visto"]
        lido = visto = vez = modelo = imagens = ligado = ultimo = soltas = bando = sorteio = None
        falhou = chegando = vista = primeiro = pulou = chuva = False
        atraso = proximo_bando = salto = 0.0
        quadro, tamanho = None, (1920, 1080)

        def __init__(self, lugar, noite, arquivo, chuva=False, quadro=None, parado=None, **properties):
            """quadro: o enquadramento fixo de uma cena, em pixels da arte. "inteiro" é a arte toda, mais alta que a tela,
            como nos fundos com fit="cover": quem a mostra escolhe a faixa."""
            super(RwAmbiente, self).__init__(**properties)
            self.lugar, self.noite, self.arquivo, self.chuva = lugar, noite, arquivo, chuva
            if quadro:
                self.tamanho = (1920, 1280) if quadro == "inteiro" else (1920, 1080)
                self.quadro = (768.0, 512.0, 1536.0) if quadro == "inteiro" else rw_dentro(*quadro)
            # Sem movimento vale o mesmo corte em que a chegada termina.
            x, y, largura = self.quadro or rw_dentro(*RW_AMBIENTES[lugar]["fim"])
            self.pedido = quadro
            self.parado = parado or Transform(arquivo, crop=tuple(int(round(n)) for n in (x - largura / 2, y - largura * .28125, largura, largura * .5625)),
                xysize=(1920, 1080))
            # Fora do save: quem carrega ou volta a fala encontra o lugar já no enquadramento final.
            self.chegando = not quadro and bool(im_animacoes_ligadas()) and not (
                renpy.in_rollback() or renpy.is_skipping() or _preferences.self_voicing)
            self.vista = lugar in persistent.rw_chegadas
            self.pulou = not quadro and renpy.is_skipping()

        def _duplicate(self, args):
            # Um fundo com nome é um só para o jogo inteiro: cada vez que aparece precisa das suas folhas e do seu relógio.
            if args and args.args:
                args.extraneous()
            return RwAmbiente(self.lugar, self.noite, self.arquivo, quadro=self.pedido, parado=self.parado) if self.pedido else self

        def continua(self, tempo):
            """O clique, a cena seguinte no mesmo lugar e a câmera 2.5D refazem o fundo: nuvem, folha e aves seguem de onde
            estavam, e a chuva não para."""
            antes = RW_RELOGIO.lugar
            if antes and antes.lido is not None and not self.chegando and (antes.lugar, antes.noite) == (self.lugar, self.noite):
                self.salto = tempo - (antes.lido - antes.salto)
                if antes is not self:
                    for nome in ("ultimo", "proximo_bando", "sorteio", "primeiro"):
                        setattr(self, nome, getattr(antes, nome))
                    self.bando, self.soltas = _rw_copy(antes.bando), [_rw_copy(s) for s in antes.soltas or ()]
            self.lido = tempo

        def para_camera(self, inteira=False):
            if self.chegando:
                self.chegando = False
                if inteira:
                    persistent.rw_chegadas = persistent.rw_chegadas | {self.lugar}
                renpy.restart_interaction()

        def _equals(self, outro):
            return self is outro

        def camadas(self):
            if self.imagens is None:
                hora = "noite" if self.noite else "dia"
                dados = RW_AMBIENTES[self.lugar]
                def pasta(nome):
                    return "images/movimento/mov_%s_" % (self.lugar if nome in horas else dados.get("de", self.lugar))
                horas = ("tras", "ceu") + dados.get("por_hora", ())
                # A tarde tem máscaras próprias; só as luzes do prédio são as mesmas.
                tarde = self.arquivo.endswith("_tarde.png")
                def arquivo(nome):
                    # Quando o desenho da tarde é o mesmo da manhã, as máscaras também são.
                    if tarde and renpy.loadable(pasta(nome) + "tarde_" + nome + ".webp"):
                        return pasta(nome) + "tarde_" + nome + ".webp"
                    if nome == "nuvens" or nome in RW_AMBIENTES_SEM.get(self.lugar, ()) or (tarde and nome == "longe"):
                        return "images/movimento/mov_%s.webp" % ("nuvens" if nome == "nuvens" else "sem_" + nome)
                    return pasta(nome) + nome + ("_" + hora if nome in horas else "") + ".webp"
                # Oito, o que todo WebGL garante. A ordem é a do shader.
                self.imagens = [Image(self.arquivo)] + [Image(arquivo(nome))
                    for nome in ("tras", "camadas", "vento", "longe", "ceu", "nuvens", "luzes")]
                self.imagens.append(Image("images/movimento/mov_soltas.webp"))
            return self.imagens

        def visit(self):
            if im_animacoes_ligadas():
                return [self.parado] + self.camadas()
            return [self.parado] + ([self.camadas()[i] for i in (2, 7)] if "parada" in RW_AMBIENTES[self.lugar] else [])

        def per_interact(self):
            self.folga = 3
            # Outra instrução na vez é quem joga avançando: a chegada acaba ali, já na entrada da janela de texto.
            # A transição que traz o próprio lugar não conta.
            vez = renpy.game.context().current
            if self.vez not in (None, vez) or renpy.is_skipping():
                self.chegando = False
            if self.pulou or renpy.is_skipping():
                persistent.rw_chegadas = persistent.rw_chegadas | {self.lugar}
            if renpy.get_mode() != "with":
                self.vez = vez
            if self.quadro:
                # Com nome, a mesma regra da chegada, que só vale no tempo livre.
                dados = RW_AMBIENTES[self.lugar]
                self.chuva = dados.get("chove") or not dados.get("coberto") and rw_chove_aqui(self.noite)
            # Sem isto, ligar o movimento em Preferências só valeria no lugar seguinte.
            if self.ligado != bool(im_animacoes_ligadas()):
                renpy.redraw(self, 0)

        def render(self, width, height, st, at):
            # Ao carregar, st recomeça do zero e o marco salvo ficaria no futuro.
            if st + self.atraso < rw_movimento_marco[0]:
                self.atraso = rw_movimento_marco[0] - st
            agora = RW_RELOGIO.desenha(st + self.atraso)
            tempo = rw_movimento_tempo(agora)
            # Uma pausa não pode segurar a chegada no meio: a câmera já fica no lugar dela.
            if rw_movimento_pausas:
                self.para_camera()
            self.ligado = tempo is not None
            if self.ligado and not self.falhou and not self.aceito():
                self.falhou = True
            if self.ligado and not self.falhou:
                try:
                    if self.lido is None or st < self.visto:
                        self.continua(tempo)
                    self.visto, RW_RELOGIO.lugar = st, self
                    # Aba escondida ou travada: tudo segue de onde estava, no mesmo tempo.
                    if self.lido is not None and tempo - self.lido > .25:
                        self.salto += tempo - self.lido - .05
                    self.lido = tempo
                    rv = self.anima(tempo - self.salto)
                    if tempo - self.salto >= RW_AMBIENTES[self.lugar]["chega"]:
                        self.para_camera(inteira=True)
                    if not (rw_movimento_pausas and agora - rw_movimento_marco[0] > RW_MOVIMENTO_RAMPA):
                        rw_movimento_pede(self)
                    return rv
                except Exception as erro:
                    self.falhou = True
                    renpy.display.log.write("Movimento de %s: %r", self.lugar, erro)
            self.para_camera()
            rv = renpy.render(self.parado, width, height, st, at)
            if "parada" in RW_AMBIENTES[self.lugar] and not self.falhou and rw_movimento_programa("rw.movimento_parada"):
                fundo, rv = rv, renpy.Render(*rv.get_size())
                rv.blit(fundo, (0, 0))
                rv.blit(self.parada(RW_AMBIENTES[self.lugar]), (0, 0))
            return rv

        def parada(self, dados):
            """A barca e as cabines não estão pintadas na arte: sem movimento, ficam onde se leem."""
            largura, altura = self.tamanho
            barca, cabine = dados["parada"]
            cabo = dados["cabo_noite" if self.noite else "cabo"]
            modelo = Model(size=(largura, altura)).shader("rw.movimento_parada")
            for i in (2, 7):
                modelo.texture(self.camadas()[i])
            for nome, valor in (("cam", self.quadro or rw_dentro(*dados["fim"])), ("razao", altura / float(largura)), ("noite", float(self.noite)),
                    ("tempo", 0.0), ("barca", (barca, dados["barca"][1])), ("bonde", (cabine,) + dados["bonde"]),
                    ("cabo0", cabo[0]), ("cabo1", cabo[1])):
                modelo.uniform("u_rw_" + nome, valor)
            return modelo.render(largura, altura, 0, 0)

        def programa(self):
            return "rw.movimento_" + RW_AMBIENTES[self.lugar].get("luz", "comum")

        def aceito(self):
            nomes = (self.programa(), "rw.movimento_ave")
            return all([rw_movimento_programa(nome) for nome in nomes])

        def anima(self, tempo):
            dados = RW_AMBIENTES[self.lugar]
            largura, altura = self.tamanho
            cam, junto = (self.quadro,) * 2 if self.quadro else rw_chegada(dados, min(1.0, tempo / dados["chega"]) if self.chegando else 1.0)
            rajada = .55 * (1 - rw_liso((tempo - .6) / 2.6))
            self.passa_tempo(dados, tempo, rajada, cam[0] - cam[2] / 2.0)

            if self.modelo is None:
                self.modelo = Model(size=(largura, altura)).shader(self.programa())
                for imagem in self.camadas()[:8]:
                    self.modelo.texture(imagem)
                for nome, valor in (("sombra", dados["sombra"]), ("razao", altura / float(largura)), ("noite", 1.0 if self.noite else 0.0),
                        ("nuvem", dados.get("nuvem") or self.arquivo.endswith("_tarde.png") and dados.get("nuvem_tarde") or (1.0, 1.0, 1.0))):
                    self.modelo.uniform("u_rw_" + nome, valor)
                self.modelo.uniform("u_rw_agua", dados.get("agua", 0.0)).uniform("u_rw_recuo", (0.0, 0.0, 0.0, 0.0)).uniform("u_rw_poste", 0.0)
                for i, via in enumerate(dados.get("cabo", ())):
                    self.modelo.uniform("u_rw_cabo%d" % i, via)
            self.modelo.uniform("u_rw_junto", junto)
            if "recuo" in dados:
                self.modelo.uniform("u_rw_recuo", self.recuo(dados["recuo"], cam)).uniform("u_rw_poste", dados["recuo"][3])
            x, y, segue = dados.get("barca", (-9999.0, 0.0, 1))
            self.modelo.uniform("u_rw_barca", (x - (tempo * 24 + 300) % segue, y + math.sin(tempo * 2) * .65))
            if "cabo" in dados:
                if RW_RELOGIO.sobe and "vao" in dados:
                    rw_bondinho_adianta(tempo, *dados["vao"])
                self.modelo.uniform("u_rw_bonde", (rw_bondinho(tempo),) + dados["bonde"])
            rw_nuvens_posicao(self.modelo, dados, tempo)
            self.modelo.uniform("u_rw_cam", cam).uniform("u_rw_tempo", tempo % RW_MOVIMENTO_CICLO).uniform("u_rw_rajada", rajada)
            rv = renpy.Render(largura, altura)
            rv.blit(self.modelo.render(largura, altura, 0, 0), (0, 0))

            zoom = float(largura) / cam[2]
            tela = lambda x, y: (largura / 2.0 + (x - cam[0]) * zoom, altura / 2.0 + (y - cam[1]) * zoom)
            if self.bando:
                self.desenha_bando(rv, tempo, zoom, tela)
            self.desenha_soltas(rv, dados, tempo, zoom, tela)
            if self.chuva:
                rw_chuva(rv, tempo, altura)
            return rv

        def recuo(self, regra, cam):
            """Quanto a árvore de perto anda além do resto, em pixels da arte: na chegada e com a câmera 2.5D."""
            perto, horizonte, pe, poste = regra
            fim = self.quadro or RW_AMBIENTES[self.lugar]["fim"]
            dx, dy = (fim[0] - cam[0]) * .04, (fim[1] - cam[1]) * .04
            cena = renpy.game.context().scene_lists
            camera = getattr(cena.camera_transform.get("master"), "state", None)
            fundo = getattr(cena.get_displayable_by_tag("master", "bg"), "state", None)
            longe = -(getattr(fundo, "zpos", 0) or 0)
            if camera is not None and camera.perspective and longe > perto:
                # A projeção do motor, para quem está "perto" em vez de "longe" atrás do plano da tela.
                d = config.perspective[1]
                k = d / (d + longe) * (1 - (d + (camera.zpos or 0) + longe) / (d + (camera.zpos or 0) + perto)) * cam[2] / config.screen_width
                dx += (camera.xoffset or 0) * k
                dy += (camera.yoffset or 0) * k
                renpy.redraw(self, 0)
            return dx, dy, horizonte, pe if dx or dy else 0.0

        def passa_tempo(self, dados, tempo, rajada, borda):
            if self.ultimo is None or tempo < self.ultimo:
                self.sorteio = _RwSorteio(int(tempo * 60) + len(self.lugar))
                self.soltas = [RwSolta(self.sorteio, regra, i) for regra in dados["solta"]
                               for i in range((regra[3] + 1) // 2 if renpy.variant("web") else regra[3])]
                self.bando, self.proximo_bando, self.ultimo = None, tempo + .8, tempo
                self.primeiro = True
            dt = tempo - self.ultimo
            self.ultimo = tempo
            if not dt:
                return
            for folha in self.soltas:
                folha.anda(dt, tempo, rajada)
            if self.bando:
                self.bando.x += self.bando.v * dt
                if self.bando.x > 1900:
                    self.bando, self.proximo_bando = None, tempo + 9 + self.sorteio.random() * 8
            elif dados.get("aves") and not self.noite and tempo >= self.proximo_bando:
                # O primeiro entra pela borda do quadro da hora: quem só lê o nome do lugar e avança também o vê.
                self.bando = RwBando(self.sorteio, dados["aves"], borda - 20 if self.primeiro else -60.0)
                self.primeiro = False

        def desenha_soltas(self, rv, dados, tempo, zoom, tela):
            folhas = renpy.render(self.camadas()[8], 704, 192, 0, 0)
            linha = 64 if self.noite else 0
            celulas = {}

            def poe(celula, x, y, matriz, alfa):
                if celula not in celulas:
                    celulas[celula] = folhas.subsurface((celula * 64, linha, 64, 64))
                a, b, c, d = (n * zoom for n in matriz)
                peca = renpy.Render(64, 64)
                peca.subpixel_blit(celulas[celula], (-32, -32))
                peca.reverse = renpy.display.matrix.Matrix2D(a, b, c, d)
                det = a * d - b * c
                peca.forward = renpy.display.matrix.Matrix2D(d / det, -b / det, -c / det, a / det)
                peca.alpha = alfa
                peca.over = 1.0
                peca.add_shader("renpy.alpha")
                peca.add_uniform("u_renpy_alpha", alfa)
                peca.add_uniform("u_renpy_over", 1.0)
                rv.subpixel_blit(peca, tela(x, y))

            for p in self.soltas:
                alfa = min(1.0, (p.dura - p.chao) / 1.2) if p.chao else p.nasce
                if alfa <= .01:
                    continue
                perto = 1.0 if p.chao else 1 - (p.fim - p.y) / 50
                if perto > 0:
                    poe(9, p.x + 2 + (p.fim - p.y) * .25, p.fim + p.raio * .22,
                        (p.raio * .95 / 24, 0, 0, p.raio * .32 / 24), alfa * perto * (.18 if self.noite else .30))
                # De frente e de perfil enquanto cai; deitada quando pousa.
                largo, fino = p.raio / 27, p.raio / 27 * (.46 if p.chao else .30 + .70 * abs(math.cos(p.fase * 1.25 + p.i)))
                deita = .62 if p.chao else 1.0
                s, c = math.sin(p.giro), math.cos(p.giro)
                poe(p.celula, p.x, p.y, (c * largo, -s * fino, s * largo * deita, c * fino * deita), alfa)
            if self.noite:
                for j, (x, y, alcance) in enumerate(dados.get("luzinhas", ())):
                    for i in range(4):
                        t = tempo * (1.5 + .35 * i) + i * 2.1 + j
                        brilho = .55 + .45 * math.sin(t * 2.7)
                        poe(10, x + math.sin(t * 1.3) * alcance * (.55 + .2 * i) + math.sin(t * 3.7) * 5,
                            y + math.cos(t * 1.7 + i) * alcance * .42, (1.5 / 24, 0, 0, 1.5 / 24), brilho * .85)

        def desenha_bando(self, rv, tempo, zoom, tela):
            imagens = self.camadas()
            for dx, dy, fase, raio in self.bando.aves:
                x = self.bando.x + dx
                y = self.bando.y + dy + math.sin(tempo * .8 + fase) * 5 - self.bando.x * .018
                # Bate as asas por um tempo e plana.
                asa = math.sin(tempo * 8.5 + fase) if math.sin(tempo * .55 + fase) > -.2 else .25
                lado = 64 * raio / 28
                peca = Model(size=(lado * zoom, lado * zoom)).texture(imagens[8]).texture(imagens[2]).shader("rw.movimento_ave")
                peca.uniform("u_rw_celula", float(round((1 - asa) * 4))).uniform("u_rw_onde", (x - lado / 2, y - lado / 2, lado))
                rv.subpixel_blit(peca.render(0, 0, 0, 0), tela(x - lado / 2, y - lado / 2))

    def rw_movimento_adiantar():
        """Carrega as camadas do destino enquanto o trajeto está na tela."""
        desl = getattr(store, "im_desl", None)
        arte = cenario_fachada(desl["para"]) if desl else None
        if not arte or not im_animacoes_ligadas():
            return
        # O relógio só anda depois do trajeto: vale a luz da hora de chegar.
        for periodo in (time_period(desl["hora_fim"] // 60 % 24), "dia", "manha"):
            arte = arte.rsplit("_", 1)[0] + "_" + periodo + ".png"
            if arte in RW_AMBIENTES_ARTE:
                lugar = RwAmbiente(*(RW_AMBIENTES_ARTE[arte] + (arte,)))
                if lugar.aceito():
                    renpy.display.predict.displayable(lugar)
                return

    config.predict_callbacks.append(rw_movimento_adiantar)

    def rw_chove_aqui(noite, dia="livre", lugar=None):
        # As artes de dia são de sol: nelas não chove.
        return bool(noite and 1 <= im_semana_atual <= 8 and rw_tempo(current_route(), im_semana_atual, dia, lugar=lugar)["chove"])

    def rw_fachada(arquivo, quadro=(768, 592, 1536)):
        """Um lugar de fora numa cena da história: o mesmo vento da chegada, no enquadramento que a cena pede."""
        if arquivo in RW_AMBIENTES_ARTE:
            nome, noite = RW_AMBIENTES_ARTE[arquivo]
            return RwAmbiente(nome, noite, arquivo, quadro=quadro)
        x, y, largura = quadro
        return Transform(arquivo, crop=(x - largura // 2, y - largura * 9 // 32, largura, largura * 9 // 16), xysize=(1920, 1080))

    def rw_ambiente(arquivo, dia="livre", lugar=None):
        """O fundo de um lugar: vivo, se ele tiver camadas; senão, a ilustração de sempre."""
        if arquivo not in RW_AMBIENTES_ARTE:
            return cenario_cobrir(arquivo)
        rw_movimento_iniciar()
        nome, noite = RW_AMBIENTES_ARTE[arquivo]
        return RwAmbiente(nome, noite, arquivo, rw_chove_aqui(noite, dia, lugar))

    # Uma sala acesa que apaga por um trecho do período. O período é o ciclo inteiro dividido por vezes.
    RW_MOVIMENTO_ACESA = """
        float rw_acesa(float inicio, float vezes, float apaga, float acende) {
            float periodo = 628.3185307 / vezes, w = mod(u_rw_tempo + inicio, periodo);
            return 1.0 - smoothstep(0.0, 0.14, w - periodo * apaga) * (1.0 - smoothstep(0.0, 0.14, w - periodo * acende));
        }"""

    # A água é a da própria arte, lida um pouco ao lado. Nada que esteja fora da máscara entra nela.
    RW_MOVIMENTO_AGUA = """
        vec3 rw_agua(vec3 c, vec2 p, float m) {
            if (m < 0.01) return c;
            float t = u_rw_tempo, z = p.y - u_rw_agua;
            float a = sin(z * 0.48 + t * 1.8 + sin(p.x * 0.051 + t)) * sin(z * 1.9 - p.x * 0.02 + t);
            vec2 q = vec2(a + u_rw_noite * 1.3 * sin(z * 0.8 - t * 1.4 + p.x * 0.03), 1.5 * a) * smoothstep(0.0, 8.0, z) * m;
            q = (p + q) / vec2(1536.0, 1024.0);
            vec3 mar = texture2D(tex0, q).rgb * (1.0 + a * 0.15);
            float b = sin(p.x * 0.045 + p.y * 0.9 + t * 0.9) * sin(p.x * 0.017 - p.y * 0.55 - t * 0.6);
            mar *= 1.0 + (0.16 + 0.24 * u_rw_noite) * smoothstep(0.25, 0.9, b);
            // O reflexo quente das luzes da cidade quebra com a marola.
            mar *= 1.0 + u_rw_noite * smoothstep(0.02, 0.20, mar.r - mar.b) * 0.38 * sin(z * 1.1 - t * 2.1 + sin(p.x * 0.19) * 3.0);
            return mix(c, mar, m * texture2D(tex7, q).r);
        }"""

    # O bondinho do Pão de Açúcar: dois cabos finos e uma cabine em cada via, em pixels da arte. via = estação de cima e a
    # de baixo; s = onde está a primeira cabine (rw_bondinho); k = tamanho; flecha = quanto o cabo cede no meio.
    RW_BONDINHO = """
        vec4 rw_sobre(vec4 baixo, vec4 cima) { return cima + baixo * (1.0 - cima.a); }
        vec4 rw_fio(vec2 p, vec4 via, float flecha, float noite) {
            float f = (p.x - via.x) / (via.z - via.x);
            float d = abs(p.y - mix(via.y, via.w, f) - flecha * 4.0 * f * (1.0 - f));
            return vec4(mix(vec3(0.22, 0.38, 0.58), vec3(0.50, 0.57, 0.72), noite), 1.0)
                * mix(0.62, 0.42, noite) * (1.0 - smoothstep(0.25, 0.95, d)) * step(0.0, f) * step(f, 1.0);
        }
        vec4 rw_cabine(vec2 p, vec4 via, float f, float k, float flecha, float noite) {
            p = (p - mix(via.xy, via.zw, f) - vec2(0.0, flecha * 4.0 * f * (1.0 - f))) / k;
            vec4 c = vec4(0.13, 0.19, 0.27, 1.0) * (1.0 - smoothstep(0.25, 0.65, abs(p.x))) * step(-0.5, p.y) * step(p.y, 2.8);
            vec2 d = abs(p - vec2(0.0, 4.7)) - vec2(2.7, 1.2);
            float corpo = 1.0 - smoothstep(-0.3, 0.5, length(max(d, 0.0)) - 1.0);
            float vidro = (1.0 - smoothstep(0.7, 1.1, abs(p.y - 4.4))) * (1.0 - smoothstep(2.6, 3.0, abs(p.x))) * smoothstep(0.15, 0.4, abs(p.x));
            vec3 cor = mix(mix(vec3(0.96, 0.95, 0.90), vec3(0.15, 0.25, 0.34), vidro), mix(vec3(0.15, 0.17, 0.23), vec3(1.0, 0.85, 0.54), vidro), noite);
            c = rw_sobre(c, vec4(cor * mix(1.0, 0.78, smoothstep(5.0, 6.6, p.y) * (1.0 - noite)), 1.0) * corpo);
            // À noite, só um pouco de luz em volta.
            return c + vec4(0.50, 0.38, 0.18, 0.0) * noite * (1.0 - c.a) * 0.55 * exp(-dot(p - vec2(0.0, 4.5), p - vec2(0.0, 4.5)) / 16.0);
        }
        vec4 rw_bondinho(vec2 p, vec4 a, vec4 b, vec3 s, float noite) {
            float folga = 9.0 * s.y;
            if (p.x < min(a.x, a.z) - folga || p.x > max(a.x, a.z) + folga || p.y < min(a.y, a.w) - folga || p.y > max(b.y, b.w) + folga + s.z) return vec4(0.0);
            vec4 c = rw_sobre(rw_fio(p, a, s.z, noite), rw_cabine(p, a, 1.0 - s.x, s.y, s.z, noite));
            c = rw_sobre(c, rw_fio(p, b, s.z, noite));
            return rw_sobre(c, rw_cabine(p, b, s.x, s.y, s.z, noite));
        }"""

    # A barca da baía, sem contar o que fica na frente dela.
    RW_BARCA = """
        vec4 rw_barca(vec2 p) {
            vec2 b = p - u_rw_barca;
            vec4 f = vec4(0.0);
            if (b.x < -24.0 || b.x > 96.0 || abs(b.y) > 14.0) return f;
            float ha = abs(b.x);
            if (b.x > 12.0) f = vec4(0.86, 0.92, 1.0, 0.38 * (1.0 - b.x / 95.0) * (1.0 - smoothstep(0.6, 1.6, abs(b.y - (b.x - 12.0) * 0.034 + sin(u_rw_tempo * 1.8 + b.x * 0.2)))) * mix(1.0, 0.35, u_rw_noite));
            if (ha < 22.0 + b.y && b.y >= -3.0 && b.y < 1.0) f = vec4(mix(vec3(0.16, 0.23, 0.28), vec3(0.03, 0.05, 0.09), u_rw_noite), 1.0);
            if (ha < 17.0 && b.y >= -8.0 && b.y < -3.0) {
                bool parede = b.y < -7.0 || b.y > -5.0 || mod(b.x, 4.0) < 1.0;
                f = vec4(parede ? mix(vec3(0.84, 0.82, 0.71), vec3(0.17, 0.19, 0.25), u_rw_noite) : mix(vec3(0.2, 0.31, 0.38), vec3(1.0, 0.82, 0.48), u_rw_noite), 1.0);
            }
            if (abs(b.x + 7.0) < 5.0 && b.y >= -11.0 && b.y < -8.0) f = vec4(mix(vec3(0.74, 0.78, 0.78), vec3(0.14, 0.16, 0.22), u_rw_noite), 1.0);
            // Longe, à esquerda, ela some na distância.
            return vec4(f.rgb, f.a * smoothstep(640.0, 730.0, u_rw_barca.x));
        }"""

    # O que fica entre o céu e as copas, por "luz". Quem não está aqui não tem nada.
    RW_MOVIMENTO_LONGE = {"baia": RW_BONDINHO + """
        vec3 rw_longe(vec3 c, vec2 p, float ceu) {
            vec4 b = rw_bondinho(p, u_rw_cabo0, u_rw_cabo1, u_rw_bonde, u_rw_noite) * ceu;
            return c * (1.0 - b.a) + b.rgb;
        }"""}

    # O que muda de claridade, escolhido por "luz" nos dados do lugar: um programa para cada entrada daqui.
    # p em pixels da arte, x = camada "luzes".
    RW_MOVIMENTO_LUZ = {
        "comum": "vec3 rw_luz(vec3 c, vec2 p, vec3 x) { return c; }",
        # A luminária da entrada balança: a luz vai e volta na porta de enrolar, no piso e nas bancas.
        "luminaria": """
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            float s = sin(u_rw_tempo * 1.7);
            return c * (1.0 + u_rw_noite * (x.r * (0.20 * s * (p.x - 640.0) / 220.0 + 0.05 * sin(u_rw_tempo * 3.1))
                + x.g * 0.10 * sin(u_rw_tempo * 0.8 + p.x * 0.004)));
        }""",
        # Os postes respiram e a sessão corre: a cor do filme muda nas janelas de cima, em cortes de montagem.
        "sessao": """
        float rw_sorte(float n) { return fract(sin(n * 91.345) * 47453.5453); }
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            float o = p.x * 0.0125 - u_rw_tempo * 1.9;
            c *= 1.0 + (0.35 + 0.65 * u_rw_noite) * (x.r * 0.17 * sin(o) + x.g * 0.20 * sin(o - 0.5)) * vec3(1.0, 0.93, 0.78);
            float u = u_rw_tempo * 0.72 + 0.18 * sin(u_rw_tempo * 1.51), i = floor(u);
            vec3 a = vec3(0.35 + 0.5 * rw_sorte(i), 0.42 + 0.38 * rw_sorte(i + 7.0), 0.55 + 0.45 * rw_sorte(i + 3.0));
            a *= (0.62 + 0.45 * rw_sorte(i + 11.0)) * (0.9 + 0.1 * sin(u_rw_tempo * 23.0 + i)) * (0.86 + 0.14 * smoothstep(0.0, 0.25, u - i));
            return mix(c, c * 0.62 + a * (0.30 + 0.75 * dot(c, vec3(0.33))), x.b * (0.22 + 0.70 * u_rw_noite));
        }""",
        # Um reflexo atravessa os vidros da vitrine de tempos em tempos, como quando passa um ônibus.
        "vitrine": """
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            float w = mod(u_rw_tempo, 14.95996502), o = p.x / 1536.0 - ((p.y - 80.0) / 864.0 - 0.5) * 0.42 - mix(0.02, 1.0, w / 7.4);
            float f = (1.0 - smoothstep(0.0, 0.085, abs(o)) + 0.55 * (1.0 - smoothstep(0.0, 0.022, abs(o - 0.125)))) * x.r * (1.0 - smoothstep(7.0, 7.4, w));
            return 1.0 - (1.0 - c) * (1.0 - f * mix(vec3(0.20, 0.195, 0.17), vec3(0.15, 0.12, 0.07), u_rw_noite));
        }""",
        "mar": RW_MOVIMENTO_AGUA + "vec3 rw_luz(vec3 c, vec2 p, vec3 x) { return rw_agua(c, p, x.r); }",
        # A barca passa por trás do poste, e à noite vai de luz acesa.
        "baia": RW_MOVIMENTO_AGUA + RW_BARCA + """
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            vec4 f = rw_barca(p);
            return mix(rw_agua(c, p, x.r), f.rgb, f.a * x.r);
        }""",
        # Salas que apagam e acendem à noite, em três grupos.
        "janelas": RW_MOVIMENTO_ACESA + """
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            float apagada = x.r * (1.0 - rw_acesa(4.6, 33.0, 0.40, 0.84)) + x.g * (1.0 - rw_acesa(0.0, 25.0, 0.40, 0.84))
                + x.b * (1.0 - rw_acesa(13.0, 20.0, 0.40, 0.84));
            return mix(c, vec3(0.03, 0.06, 0.10) + c * vec3(0.20, 0.22, 0.27), clamp(apagada, 0.0, 1.0) * u_rw_noite);
        }""",
        # De dia as nuvens correm no vidro e o sol abre entre as folhas. À noite as salas apagam e acendem.
        "torre": RW_MOVIMENTO_ACESA + """
        vec3 rw_luz(vec3 c, vec2 p, vec3 x) {
            if (u_rw_noite < 0.5) {
                float lado = step(774.0, p.x), dx = (p.x - 774.0) * 1.04;
                vec2 q = vec2(p.x * 1.0417 - lado * dx * 0.7 - 505.0,
                    (p.y - 30.0) * 1.0417 - lado * dx * mix(0.55, 0.12, clamp((p.y - 145.0) / 550.0, 0.0, 1.0)));
                float n = texture2D(tex6, vec2(fract((q.x * 1.15 + 330.0) / 1750.0 + u_rw_tempo * 0.0143239449), (q.y - 60.0) / 620.0), -12.0).r;
                c = mix(c, vec3(0.84, 0.885, 0.94), n * 0.74 * x.r * mix(1.0, 0.6, lado));
                float r = length(p - vec2(45.0, 28.0));
                return c + vec3(1.0, 0.86, 0.50) * (0.30 * exp(-r * r / 9000.0) + 0.13 * exp(-r * r / 110000.0))
                    * (0.5 + 0.5 * sin(u_rw_tempo * 1.1) * sin(u_rw_tempo * 0.47 + 1.0));
            }
            float grupo = texture2D(tex4, p / vec2(1536.0, 1024.0)).b;
            float acesa = grupo < 0.35 ? rw_acesa(0.0, 37.0, 0.42, 0.86) : grupo < 0.65 ? rw_acesa(3.5, 27.0, 0.42, 0.86)
                : rw_acesa(10.5, 30.0, 0.42, 0.86);
            c = mix(c, vec3(0.015, 0.05, 0.105) + c * vec3(0.10, 0.11, 0.12), x.r * (1.0 - acesa));
            float acende = 1.0 - rw_acesa(p.y > 600.0 ? 8.0 : p.y > 420.0 ? 2.0 : 13.0, 33.0, 0.42, 0.86);
            c += x.b * acende * vec3(0.62, 0.46, 0.23) * (0.75 + 0.25 * sin(p.x * 0.11));
            return c * (1.0 + x.g * 0.07 * sin(u_rw_tempo * 1.3 + p.x * 0.03));
        }""",
    }

    # tex0 arte; tex1 o que há atrás do que balança; tex2 r copas, g céu, b galho perto da câmera;
    # tex3 r peso do vento, g fase, b onde usar tex1; tex4 r peso e g fase das árvores de longe, b sombra
    # das folhas no chão; tex5 céu sem nuvem; tex6 nuvens; tex7 luzes.
    RW_MOVIMENTO_FORA = """
#if defined(GL_ES) && !defined(GL_FRAGMENT_PRECISION_HIGH)
#error Sem precisao para as coordenadas da arte: fica a ilustracao.
#endif
        float rw_rajada(float x) {
            return clamp(""" + RW_VENTO_SHADER + """ + u_rw_rajada, 0.05, 2.0);
        }
        vec2 rw_uv(vec2 p) { return 1.0 - abs(1.0 - abs(p / vec2(1536.0, 1024.0))); }
        vec2 rw_vento(vec2 p, vec2 w) {
            if (w.x < 0.004) return vec2(0.0);
            // O balanço some na beirada da arte: passar dela dobraria a folha.
            float g = rw_rajada(p.x), f = w.y * 6.2832, k = w.x * 16.0
                * smoothstep(0.0, 44.0, min(min(p.x, 1536.0 - p.x), min(p.y, 1024.0 - p.y)));
            // Fase no alto da escala: peça pendurada, que só vai de um lado para o outro.
            if (w.y > 0.94) return vec2(sin(u_rw_tempo * 1.7) * (0.55 + 0.45 * g), 0.0) * k;
            vec2 d = vec2(0.50 * g + (0.32 + 0.62 * g) * sin(u_rw_tempo * 1.35 + f + p.y * 0.004),
                (0.10 + 0.34 * g) * sin(u_rw_tempo * 1.75 + f * 1.7 + p.x * 0.013));
            d += vec2(sin(u_rw_tempo * 4.3 + p.y * 0.15 + p.x * 0.05 + f), cos(u_rw_tempo * 3.9 + p.x * 0.16 + f)) * 0.15 * (0.4 + g);
            return d * k;
        }
    """

    def rw_nuvens_posicao(modelo, dados, tempo):
        for nome in ("perto", "alto"):
            tamanho, topo, vel, inicio = dados[nome]
            modelo.uniform("u_rw_" + nome, (tamanho, topo, vel, (inicio - tempo * vel) % (2048 * tamanho)))

    RW_NUVENS = """
        vec2 rw_nuvem(vec2 p, vec4 n, sampler2D nuvens) {
            float y = (p.y - n.y) / (512.0 * n.x);
            // Sem mipmap: na emenda do fract ele risca uma coluna no céu.
            vec2 c = texture2D(nuvens, vec2(fract((p.x + n.w) / (2048.0 * n.x)), clamp(y, 0.0, 1.0)), -12.0).rg;
            return vec2(max(0.0, c.r - 0.045) * 1.05 * step(0.004, y) * step(y, 0.996), c.g);
        }
        vec3 rw_ceu(vec2 p, vec3 s, sampler2D nuvens) {
            vec2 b = rw_nuvem(p, u_rw_alto, nuvens), a = rw_nuvem(p, u_rw_perto, nuvens);
            vec3 cb = mix(mix(vec3(0.80, 0.875, 0.96), vec3(0.99, 0.995, 1.0), b.y) * u_rw_nuvem, s + vec3(0.050, 0.070, 0.125), u_rw_noite);
            vec3 ca = mix(mix(vec3(0.80, 0.87, 0.95), vec3(1.0), a.y) * u_rw_nuvem, s + vec3(0.075, 0.10, 0.165) * (0.55 + 0.6 * a.y), u_rw_noite);
            s = mix(s, cb, b.x * mix(0.80, 0.75, u_rw_noite));
            return mix(s, ca, a.x * mix(1.0, 0.85, u_rw_noite));
        }
    """

    RW_MOVIMENTO_FORA += RW_NUVENS + """
        float rw_sombra(vec2 p) {
            float u = (p.x + p.y * 0.45 + u_rw_sombra) / 330.0;
            return smoothstep(0.10, 0.80, sin(u - u_rw_tempo * 0.29) + 0.28 * sin(u * 2.7 - u_rw_tempo * 0.78 + p.y * 0.011) + 0.12 * sin(p.x * 0.031 + p.y * 0.02)) * (1.0 - u_rw_noite);
        }
        vec3 rw_folhas(vec2 p, vec2 w, vec2 q) {
            return texture2D(tex0, q).rgb * (1.0 + (1.0 - 0.4 * u_rw_noite) * min(w.x * 2.2, 1.0) * rw_rajada(p.x)
                * (0.11 * sin(p.x * 0.034 - u_rw_tempo * 2.3 + p.y * 0.019) + 0.05 * sin(p.x * 0.11 + p.y * 0.09 - u_rw_tempo * 3.7)));
        }
        // O que anda a mais some na borda de onde ele puxa a arte: além dela não há o que mostrar.
        vec2 rw_recuo(vec2 p, vec2 r) {
            return r * (1.0 - exp(-max(mix(vec2(1536.0, 1024.0) - p, p, step(0.0, r)), 0.0) / 250.0));
        }
        vec2 rw_olhar(vec2 v, vec3 k) { return k.xy + (v - 0.5) * vec2(k.z, k.z * u_rw_razao); }
    """

init 1 python:
    for _rw_luz in RW_MOVIMENTO_LUZ:
        renpy.register_shader("rw.movimento_" + _rw_luz, private_uniforms=True, variables="""
            uniform sampler2D tex0;
            uniform sampler2D tex1;
            uniform sampler2D tex2;
            uniform sampler2D tex3;
            uniform sampler2D tex4;
            uniform sampler2D tex5;
            uniform sampler2D tex6;
            uniform sampler2D tex7;
            uniform float u_rw_tempo;
            uniform float u_rw_rajada;
            uniform float u_rw_noite;
            uniform float u_rw_sombra;
            uniform float u_rw_razao;
            uniform vec3 u_rw_nuvem;
            uniform vec3 u_rw_cam;
            uniform vec3 u_rw_junto;
            uniform vec4 u_rw_perto;
            uniform vec4 u_rw_alto;
            uniform vec4 u_rw_recuo;
            uniform float u_rw_poste;
            uniform float u_rw_agua;
            uniform vec2 u_rw_barca;
            uniform vec4 u_rw_cabo0;
            uniform vec4 u_rw_cabo1;
            uniform vec3 u_rw_bonde;
            attribute vec2 a_tex_coord;
            varying vec2 v_tex_coord;
        """, vertex_200="""
            v_tex_coord = a_tex_coord;
        """, fragment_functions=RW_MOVIMENTO_FORA + RW_MOVIMENTO_LUZ[_rw_luz]
            + RW_MOVIMENTO_LONGE.get(_rw_luz, "vec3 rw_longe(vec3 c, vec2 p, float ceu) { return c; }"), fragment_300="""
            // O motor só declara o que aparece aqui: tex5 tex6 u_rw_tempo u_rw_rajada u_rw_sombra u_rw_razao u_rw_nuvem u_rw_perto u_rw_alto
            // u_rw_agua u_rw_barca u_rw_cabo0 u_rw_cabo1 u_rw_bonde
            vec2 p = rw_olhar(v_tex_coord, u_rw_cam);
            // A árvore e o poste de perto andam mais que o resto. O chão acompanha aos poucos, até o pé dela.
            vec2 r = rw_recuo(p, u_rw_recuo.xy), pa = p - r, pp = p - r * u_rw_poste;
            bool perto = u_rw_recuo.w > 0.0;
            if (perto) p -= r * clamp((p.y - u_rw_recuo.z) / (u_rw_recuo.w - u_rw_recuo.z), 0.0, 1.2);
            vec2 z = rw_olhar(v_tex_coord, u_rw_junto);
            vec2 u = rw_uv(p);
            vec3 l = texture2D(tex4, u).rgb, w = texture2D(tex3, u).rgb;
            vec2 q = rw_uv(p - rw_vento(p, l.rg));
            vec3 m = texture2D(tex2, q).rgb;
            float k = texture2D(tex3, q).b;
            if (perto) k = max(k, max(texture2D(tex7, q).g, texture2D(tex7, q).b));
            vec3 c = mix(texture2D(tex0, q).rgb, texture2D(tex1, q).rgb, k);
            vec2 o = rw_rajada(p.x) * vec2(6.5 * sin(u_rw_tempo * 1.35 + p.x * 0.006) + 3.0, 3.0 * sin(u_rw_tempo * 1.1 + p.x * 0.009));
            c *= mix(clamp(texture2D(tex4, rw_uv(p - o)).b / max(l.b, 0.2), 0.55, 1.75), 1.0, u_rw_noite);
            // Acima da água, o canal dela diz onde há céu atrás da árvore de perto.
            vec3 x = texture2D(tex7, u).rgb;
            float aberto = 0.0;
            if (perto && p.y < u_rw_recuo.z - 30.0) { aberto = x.r; x.r = 0.0; }
            c = rw_luz(c, p, x);
            float sb = 1.0 - 0.26 * rw_sombra(p);
            vec3 ts = vec3(sb, mix(1.0, sb, 0.94), mix(1.0, sb, 0.80));
            c *= ts;
            // O céu limpo não tem o clarão que a arte pinta em volta do poste e das luzes do morro: ele volta por cima.
            // O poste que andou deixa o céu à mostra onde estava, e não o remendo da arte. Mais embaixo, atrás dele, há morro e mar.
            float vago = 0.0;
            if (perto && p.y < u_rw_recuo.z - 30.0) {
                // Três pixels a mais levam também o contorno.
                vec2 dx = vec2(3.0 / 1536.0, 0.0), dy = vec2(0.0, 3.0 / 1024.0);
                vago = min(1.0, 3.0 * max(max(texture2D(tex7, u + dx).b, texture2D(tex7, u - dx).b), max(texture2D(tex7, u + dy).b, texture2D(tex7, u - dy).b)));
            }
            m.g = max(m.g, max(vago, aberto));
            vec3 limpo = texture2D(tex5, u).rgb, arte = texture2D(tex0, u).rgb, atras = texture2D(tex1, u).rgb;
            vec3 halo = max(mix(mix(arte, atras, texture2D(tex3, u).b), min(arte, atras), vago) - limpo, 0.0);
            halo *= u_rw_noite * smoothstep(0.0, 0.05, halo.r - halo.b) * (1.0 - aberto);
            c = rw_longe(mix(c, rw_ceu(p, limpo, tex6) + halo, m.g), p, m.g);
            vec2 qm = rw_uv(p - rw_vento(p, w.rg));
            c = mix(c, rw_folhas(p, w.rg, qm) * ts, texture2D(tex2, qm).r * (perto ? 1.0 - max(texture2D(tex7, qm).g, aberto) : 1.0));
            if (perto) {
                vec2 ua = rw_uv(pa), va = texture2D(tex3, ua).rg, qa = rw_uv(pa - rw_vento(pa, va));
                c = mix(c, texture2D(tex0, rw_uv(pp)).rgb * ts, texture2D(tex7, rw_uv(pp)).b);
                // O miolo da copa vai inteiro com ela. Na beirada, atrás da folha só há céu.
                c = mix(c, mix(texture2D(tex0, ua).rgb, texture2D(tex1, ua).rgb, texture2D(tex2, ua).r) * ts, texture2D(tex7, ua).g * (1.0 - texture2D(tex2, ua).g));
                c = mix(c, rw_folhas(pa, va, qa) * ts, texture2D(tex2, qa).r * texture2D(tex7, qa).g);
            }
            vec2 wz = texture2D(tex3, rw_uv(z)).rg, qz = rw_uv(z - rw_vento(z, wz));
            c = mix(c, rw_folhas(z, wz, qz) * mix(vec3(1.0), ts, 0.6), texture2D(tex2, qz).b);
            gl_FragColor = vec4(c, 1.0);
        """)

    # Só a barca e as cabines, para pôr por cima da ilustração parada. tex0 = camadas, tex1 = luzes.
    renpy.register_shader("rw.movimento_parada", private_uniforms=True, variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform float u_rw_tempo;
        uniform float u_rw_noite;
        uniform float u_rw_razao;
        uniform vec2 u_rw_barca;
        uniform vec3 u_rw_cam;
        uniform vec4 u_rw_cabo0;
        uniform vec4 u_rw_cabo1;
        uniform vec3 u_rw_bonde;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_functions=RW_BARCA + RW_BONDINHO, fragment_300="""
        // O motor só declara o que aparece aqui: u_rw_tempo u_rw_barca
        vec2 p = u_rw_cam.xy + (v_tex_coord - 0.5) * vec2(u_rw_cam.z, u_rw_cam.z * u_rw_razao), u = p / vec2(1536.0, 1024.0);
        vec4 f = rw_barca(p);
        vec4 b = rw_cabine(p, u_rw_cabo0, 1.0 - u_rw_bonde.x, u_rw_bonde.y, u_rw_bonde.z, u_rw_noite);
        b = rw_sobre(b, rw_cabine(p, u_rw_cabo1, u_rw_bonde.x, u_rw_bonde.y, u_rw_bonde.z, u_rw_noite));
        gl_FragColor = vec4(f.rgb, 1.0) * f.a * texture2D(tex1, u).r + b * texture2D(tex0, u).g;
    """)

    # A ave só aparece no céu: a máscara apaga o que passaria na frente do prédio ou da copa.
    renpy.register_shader("rw.movimento_ave", private_uniforms=True, variables="""
        uniform sampler2D tex0;
        uniform sampler2D tex1;
        uniform float u_rw_celula;
        uniform vec3 u_rw_onde;
        attribute vec2 a_tex_coord;
        varying vec2 v_tex_coord;
    """, vertex_200="""
        v_tex_coord = a_tex_coord;
    """, fragment_300="""
        vec3 m = texture2D(tex1, clamp((u_rw_onde.xy + v_tex_coord * u_rw_onde.z) / vec2(1536.0, 1024.0), 0.0, 1.0)).rgb;
        gl_FragColor = texture2D(tex0, vec2((u_rw_celula + v_tex_coord.x) / 11.0, (2.0 + v_tex_coord.y) / 3.0))
            * 0.86 * m.g * (1.0 - max(m.r, m.b));
    """)

# Depois de todas as imagens do jogo: o nome e o enquadramento continuam os mesmos, e nenhuma cena muda.
init 900 python:
    for _rw_nome, (_rw_arquivo, _rw_quadro) in RW_AMBIENTES_FUNDOS.items():
        _rw_lugar, _rw_noite = RW_AMBIENTES_ARTE[_rw_arquivo]
        renpy.image("bg " + _rw_nome, RwAmbiente(_rw_lugar, _rw_noite, _rw_arquivo, quadro=_rw_quadro,
            parado=renpy.get_registered_image("bg " + _rw_nome)))
