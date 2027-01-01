# A ladeira em movimento. As capturas e a medida são optativas: RW_INSPECAO_DIR recebe os quadros, e
# RW_AR_CENAS escolhe os lugares (separados por vírgula); RW_AR_ACONTECE=rajada filma todos com o vento no máximo.
#   $ vez.sh python renpy.py <cópia> test ar_ladeira_capturas --savedir <pasta>
init python:
    import os as _ar_os

    AR_PROVAS = {
        # nome: (plano, luz, argumentos do plano, câmera de partida, câmera de chegada, gente)
        "largo_dia": ("favor_ladeira_largo", "", {}, None, None, None),
        "largo_dourada": ("favor_ladeira_largo", "_dourada", {}, None, None, None),
        "largo_noite": ("favor_ladeira_largo", "_noite", {}, None, None, None),
        "despedida_noite": ("favor_ladeira_largo", "_noite", {"fim": True, "topo": 160, "giz": "inteiro", "ocultar": ("pipa",)}, (0.54, 0.65, 1.14), None, None),
        "pipa": ("favor_ladeira_largo", "", {}, (0.66, 0.2, 2.4), None, None),
        "escada_dia": ("ladeira_escada", "", {"giz": "inteiro"}, None, None, "dupla"),
        "escada_dourada": ("ladeira_escada", "_dourada", {"giz": "inteiro"}, None, None, "dupla"),
        "laje_dia": ("ladeira_laje", "", {"dupla": False, "curva": True}, (0.40, 0.45, 1.20), (0.51, 0.49, 1.09, 5.0), "costas"),
        "laje_dourada": ("ladeira_laje", "_dourada", {"dupla": False, "curva": True}, (0.40, 0.45, 1.20), (0.51, 0.49, 1.09, 5.0), "costas"),
        "laje_noite": ("ladeira_laje", "_noite", {"dupla": False, "curva": True}, (0.40, 0.45, 1.20), (0.51, 0.49, 1.09, 8.0), "costas"),
        "laje_perto": ("ladeira_laje", "", {"dupla": False, "curva": True}, (0.51, 0.49, 1.09), (0.70, 0.34, 1.20, 2.0), "costas"),
        "janela_dia": ("ladeira_janela", "", {"aceno": True}, None, None, None),
        "janela_dourada": ("ladeira_janela", "_dourada", {"aceno": True}, None, None, None),
        "balcao_dia": ("ladeira_balcao", "", {}, None, None, None),
        "janela_noite": ("ladeira_janela", "_noite", {}, None, None, None),
        "aceno_noite": ("ladeira_janela", "_noite", {"aceno": True}, None, None, None),
        "balcao_dourada": ("ladeira_balcao", "_dourada", {}, None, None, None),
        "balcao_noite": ("ladeira_balcao", "_noite", {}, None, None, None),
        "rente_dia": ("ladeira_rente", "", {"cair": True}, None, None, None),
        "rente_dourada": ("ladeira_rente", "_dourada", {"pingo": True}, None, None, None),
        "rente_noite": ("ladeira_rente", "_noite", {"pingo": True}, None, None, None),
    }

    # O acontecimento que cada filme mostra.
    AR_FILMA = {"aceno_noite": "rajada", "largo_dia": "rajada", "largo_dourada": "petalas", "largo_noite": "lampada", "pipa": "mergulho",
                "laje_dia": "aves", "laje_dourada": "rajada", "laje_perto": "aves", "janela_dia": "rajada", "janela_dourada": "rajada", "balcao_dia": "petalas",
                "balcao_dourada": "rajada", "balcao_noite": "lampada", "janela_noite": "rajada", "rente_dia": "rajada"}

    class ArGravador(object):
        """Cada foto adianta o jogo 1/15 de segundo: o filme não depende da velocidade da máquina."""
        passo = 1 / 15.0
        fotos = None

        def inicia(self, nome, quadros=75):
            nucleo = renpy.display.core
            self.nome, self.quadros, self.fotos = nome, quadros, []
            self.agora, self.original = nucleo.get_time(), nucleo.get_time
            nucleo.get_time = lambda: self.agora

        def termina(self):
            if self.fotos is None:
                return
            renpy.display.core.get_time = self.original
            pasta = _ar_os.path.join(_ar_os.environ["RW_INSPECAO_DIR"], self.nome)
            _ar_os.makedirs(pasta, exist_ok=True)
            for n, foto in enumerate(self.fotos):
                with open(_ar_os.path.join(pasta, "%03d.png" % n), "wb") as f:
                    f.write(foto)
            self.fotos = None

        def __call__(self):
            if self.fotos is None or len(self.fotos) >= self.quadros:
                return
            tela = renpy.display.interface
            if tela.frame_time != self.agora:
                tela.force_redraw = True
                return
            # A foto em tamanho real sai no meio do filme.
            inteira = len(self.fotos) == self.quadros // 2 and _ar_os.environ.get("RW_INSPECAO_DIR")
            if inteira:
                with open(_ar_os.path.join(inteira, self.nome + ".png"), "wb") as f:
                    f.write(renpy.screenshot_to_bytes(None))
            self.fotos.append(renpy.screenshot_to_bytes((960, 540)))
            self.agora += self.passo
            if len(self.fotos) == self.quadros and self.nome != "chegada":
                renpy.end_interaction(True)
            tela.force_redraw = True

    renpy._ar_gravador = ArGravador()
    config.periodic_callbacks.append(renpy._ar_gravador)

    def ar_prova_monta(nome, vazio=False):
        plano, luz, k, parte, chega, gente = AR_PROVAS[nome]
        if vazio:
            chega = gente = None
        favor_cena_limpar()
        cam25_corta()
        renpy.scene()
        renpy.show("bg " + plano + luz, what=ladeira_fundo(plano, luz, **dict(k)))
        if parte:
            ladeira_foco(*parte, t=0)
        if gente == "costas":
            renpy.show("samuel costas", at_list=[ROBO_SAMUEL_LAJE])
            renpy.show("yasmin costas", at_list=[ROBO_YASMIN_LAJE])
        elif gente == "dupla":
            renpy.show("yasmin neutral", at_list=[ROBO_YASMIN_LADO])
            renpy.show("samuel neutral", at_list=[ROBO_SAMUEL])
        if chega:
            if nome == "laje_noite":
                renpy.with_statement(corte_de_plano)
            ladeira_foco(*chega[:3], t=chega[3])
        if nome == "despedida_noite" and not vazio:
            # Como no corte da cena, mostre a aproximação antes de mandar a câmera voltar.
            renpy.with_statement(corte_de_plano)
            cam25_sai(4.0)

label ar_prova_filma:
    window hide
    $ quick_menu = show_clock = inventory_enabled = False
    python hide:
        for nome in (_ar_os.environ.get("RW_AR_CENAS") or ",".join(AR_PROVAS)).split(","):
            if nome in AR_PROVAS:
                ar_prova_monta(nome)
                if "ar_dispara" in globals():
                    ar_recomeca()
                    ar_dispara(_ar_os.environ.get("RW_AR_ACONTECE") or AR_FILMA.get(nome))
                renpy._ar_gravador.inicia(nome, int(_ar_os.environ.get("RW_AR_QUADROS", 75)))
                renpy.pause(600)
                renpy._ar_gravador.termina()
    if "chegada" in _ar_os.environ.get("RW_AR_CENAS", "chegada"):
        $ ladeira_chegou = False
        $ renpy.scene()
        $ renpy.show("bg black")
        $ renpy._ar_gravador.inicia("chegada", 90)
        call ladeira_chegada from _ar_prova_chegada
        # O largo parado no fim, para o filme ter cinco segundos.
        $ renpy.pause(1.6)
        $ renpy._ar_gravador.termina()
    "Fim do filme."
    return

init python:
    def ar_prova_sorteio():
        """Uma hora de relógio, a 10 quadros por segundo: [(nome, começo, fim)]."""
        acaso, dura, feitos = ArAcaso(), {"a": 5.0, "b": 2.0, "c": 8.0}, []
        for quadro in range(36000):
            nome, s = acaso.passa("lugar", dura, quadro / 10.0)
            if nome and (not feitos or feitos[-1][0] != nome or quadro / 10.0 - s > feitos[-1][1] + 1):
                feitos.append([nome, quadro / 10.0 - s, 0])
            if nome:
                feitos[-1][2] = quadro / 10.0
        return feitos

    def ar_prova_espera(de=None):
        """O primeiro sorteio em B depois de pedir 20 s de sossego: antes do primeiro quadro, ou ainda no lugar "de"."""
        AR_ACASO.limpa()
        if de:
            AR_ACASO.passa(de, {"a": 5.0}, 1.0)
        ar_sossega(20)
        if de:
            AR_ACASO.passa(de, {"a": 5.0}, 1.1)
        return next(q / 10.0 for q in range(12, 2000) if AR_ACASO.passa("B", {"a": 5.0}, q / 10.0)[0])

    def ar_prova_pedido(de=None):
        """O que toca no primeiro quadro de B com um pedido feito antes dele, ou ainda no lugar "de", que não o tem."""
        AR_ACASO.limpa()
        if de:
            AR_ACASO.passa(de, {"b": 5.0}, 1.0)
        ar_dispara("a")
        if de:
            AR_ACASO.passa(de, {"b": 5.0}, 1.1)
        return AR_ACASO.passa("B", {"a": 5.0}, 1.2)[0]

    def ar_pecas(d=None):
        """As peças de ar que estão no fundo de agora."""
        fila, achadas = [d or renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")], []
        while fila:
            d = fila.pop()
            d = getattr(d, "_target", lambda: d)()
            if isinstance(d, RwCamada):
                achadas.append(d)
            fila.extend(c for c in (getattr(d, "children", None) or [getattr(d, "child", None)]) if c is not None)
        return achadas

    def ar_prova_janela(caixa):
        """O número da janela que ocupa este pedaço do morro (pixels da arte), lido das máscaras da noite."""
        numero, onde = (renpy.load_surface(Image(LADEIRA_AR + "morro_noite_%s.webp" % m)) for m in ("vento", "recorte"))
        def azul(foto, x, y):
            return foto.get_at((x * foto.get_width() // 1536, y * foto.get_height() // 1024))[2]
        x0, y0, x1, y1 = caixa
        votos = [round(azul(numero, x, y) / 10.0) * 10.0 for x in range(x0, x1) for y in range(y0, y1) if azul(onde, x, y) > 50]
        return max(set(votos), key=votos.count)

    def ar_prova_brilho(janela, caixa):
        """O claro médio de um pedaço do largo (pixels da arte) com a rajada no auge e uma janela toda apagada."""
        store.ar_janela = lambda tempo: (janela, 1.0)
        AR_ACASO.passa = lambda *a: ("rajada", 1.5)
        for n in range(4):
            renpy.pause(0.05)
        x0, y0, x1, y1 = (n * 1.25 for n in caixa)
        foto = renpy.load_surface(im.Data(renpy.screenshot_to_bytes((1920, 1080)), "foto.png"))
        return sum(foto.get_at((int(x0 + (x1 - x0) * (i + .5) / 6), int(y0 + (y1 - y0) * (j + .5) / 6)))[c]
                   for i in range(6) for j in range(6) for c in range(3)) / 108.0

    def ar_prova_hora(peca):
        """O instante do último quadro desenhado pela peça."""
        return peca.modelo.uniforms["u_rw_tempo"] if peca.modelo is not None else 0.0

    def ar_prova_cortina():
        # Parte opaca do pano esquerdo, acima da mão e longe da borda.
        def amostra(t):
            AR_RELOGIO.agora = lambda: t
            foto = renpy.render_to_surface(ladeira_janela("_noite", aceno=True), st=t, resize=True)
            return [foto.get_at((x, y))[:3] for x in range(566, 636, 3) for y in range(210, 391, 3)]
        try:
            ar_recomeca()
            ar_dispara("rajada")
            antes, depois = amostra(0.0), amostra(1.8)
            return sum(max(abs(a - b) for a, b in zip(p, q)) >= 4 for p, q in zip(antes, depois))
        finally:
            del AR_RELOGIO.agora
            ar_recomeca()

    def ar_prova_despedida():
        # Centro do vidro e faixa inferior no muro, com recorte de 160 e zoom de 1,25.
        plano = ladeira_quadro(noite=True, topo=160, fim=True, animar=True)
        def luz(t):
            foto = renpy.render_to_surface(plano, st=t, resize=True)
            def linha(y):
                return sum(sum(foto.get_at((x, y))[:3]) for x in range(635, 660, 5)) / 15.0
            return sum(linha(y) for y in range(170, 195, 5)) / 5, linha(210)
        return list(zip(*(luz(t) for t in (0.0, 0.5, 0.925, 1.35, 2.0))))

    def ar_prova_laje(t):
        # Amostras da torre, do casario e da orla, sem a dupla nem a câmera.
        try:
            ar_recomeca()
            AR_RELOGIO.agora = lambda: t
            foto = renpy.render_to_surface(ladeira_laje("_noite", dupla=False), st=t, resize=True)
        finally:
            del AR_RELOGIO.agora
            ar_recomeca()
        def acesas(x0, y0, x1, y1):
            return sum(1 for y in range(y0, y1, 2) for x in range(x0, x1, 2)
                if foto.get_at((x, y))[0] > 135)
        # Entre o guindaste e o prédio vê-se água, sem nenhuma janela.
        assert acesas(815, 353, 819, 357) == 0
        return (acesas(555, 190, 734, 426), acesas(750, 355, 974, 435), acesas(1010, 306, 1870, 335),
            foto.get_at((639, 200))[1])

    def ar_prova_cimento():
        foto = renpy.render_to_surface(ladeira_rente("_noite"), resize=True)
        def media(x, y, canal=0):
            return sum(foto.get_at((x+i, y+j))[canal] for i in range(-8, 9) for j in range(-8, 9)) / 289
        return (media(1737, 375) - media(137, 375), abs(media(1625, 687) - media(1625, 800)),
            abs(media(850, 469, 2) - media(822, 469, 2)))

screen ar_prova_tapa():
    frame:
        text "Tela de prova"

label ar_prova_cena(nome):
    # Carregar volta para uma fala a que se chegou jogando, e não pelo salto do teste.
    "Antes da cena."
    $ ar_prova_monta(nome)
    "Cena montada."
    $ cam25_corta()
    scene black
    "Outra cena."
    return

label ar_prova_janelas:
    $ ar_prova_monta("largo_noite", vazio=True)
    python:
        ar_prova_guarda = ar_janela
        # Quatro janelas da arte do morro. O número de cada uma muda quando a máscara é refeita.
        ar_prova_claros = {ar_prova_janela(c): (ar_prova_brilho(0.0, c), ar_prova_brilho(ar_prova_janela(c), c)) for c in (
            (626, 157, 650, 187), (748, 159, 780, 190), (838, 221, 869, 261), (449, 170, 467, 198))}
        print("JANELAS", ar_prova_claros)
        ar_janela = ar_prova_guarda
        del AR_ACASO.passa
    "Janelas medidas."
    return

testsuite ar_ladeira:
    before testcase:
        $ _test.timeout = 20
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ _preferences.text_cps = 0
    testcase sorteio:
        $ feitos = ar_prova_sorteio()
        # O primeiro entre 4 e 10 s; depois, de 15 a 60 s entre o fim de um e o começo do outro; nunca o mesmo duas vezes.
        assert eval 4 <= feitos[0][1] <= 10.1
        assert eval all(14.8 <= b[1] - a[2] <= 60.3 for a, b in zip(feitos, feitos[1:]))
        assert eval all(a[0] != b[0] for a, b in zip(feitos, feitos[1:]))
        assert eval {f[0] for f in feitos} == {"a", "b", "c"}
        assert eval len({round(b[1] - a[2]) for a, b in zip(feitos, feitos[1:])}) > 12
    testcase sossego:
        # Sorteio curto ou longo, a espera pedida vale; na troca de lugar também.
        assert eval all(ar_prova_espera() >= 21.1 for n in range(20))
        assert eval all(ar_prova_espera("A") >= 21.0 for n in range(20))
    testcase pedido:
        assert eval ar_prova_pedido() == "a"
        assert eval ar_prova_pedido("A") is None
        $ ar_dispara("a")
        $ AR_ACASO.limpa()
        assert eval AR_ACASO.passa("B", {"a": 5.0}, 1.0)[0] is None
    testcase cortina_no_aceno:
        $ pontos = ar_prova_cortina()
        assert eval pontos > 100
    testcase laje_a_noite:
        $ acesas = ar_prova_laje(0.0)
        assert eval min(acesas[:3]) > 10
        assert eval abs(acesas[3] - ar_prova_laje(1.8)[3]) >= 3
        $ persistent.vida_movimento = False
        assert eval min(ar_prova_laje(0.0)[:3]) > 10
    testcase rente_a_noite:
        $ birosca, folha, borda_tampa = ar_prova_cimento()
        assert eval birosca > 50 and folha < 25 and borda_tampa < 10
    testcase luz_da_despedida:
        $ acendendo = ar_prova_despedida()
        assert eval all(inicio < 60 and abs(espera - inicio) < 3 for inicio, espera, meio, fim, depois in acendendo)
        assert eval all(abs(meio - (inicio + fim) / 2) < 5 and fim > 100 and abs(depois - fim) < 3 for inicio, espera, meio, fim, depois in acendendo)
        $ persistent.vida_movimento = False
        $ parada = ar_prova_despedida()
        assert eval all(abs(v - acesa[-1]) < 5 for acesa, fixa in zip(acendendo, parada) for v in fixa)
    testcase janela_apagada:
        # Com a rajada no auge, a janela que se apaga fica apagada: o vento não traz de volta a cor acesa.
        run Start()
        pause until screen "say"
        run Jump("ar_prova_janelas")
        pause until "Janelas medidas." timeout 15
        assert eval len(ar_prova_claros) == 4 and min(ar_prova_claros) >= 10
        assert eval all(aceso > 90 and apagado < .5 * aceso for aceso, apagado in ar_prova_claros.values())
    testcase acontecimento:
        parameter lugar = ["largo_dia", "laje_dia", "laje_dourada", "janela_dia", "balcao_dia", "balcao_noite", "rente_dia"]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Call("ar_prova_cena", lugar)
        pause until "Antes da cena."
        advance
        pause until "Cena montada."
        pause 0.5
        $ pecas = ar_pecas()
        assert eval len(pecas) >= {"la": 10, "ja": 2, "ba": 2, "re": 1}[lugar[:2]]
        assert eval not any(p.falhou for p in pecas) and all(p.ligado for p in pecas)
        $ ar_dispara("rajada")
        pause 0.4
        assert eval AR_ACASO.nome == "rajada"
        # Uma tela aberta segura todas as peças; fechada, todas voltam a andar, e nada repete.
        run Show("ar_prova_tapa")
        pause 1.0
        $ quando = [ar_prova_hora(p) for p in pecas]
        pause 0.5
        assert eval [ar_prova_hora(p) for p in pecas] == quando
        run Hide("ar_prova_tapa")
        pause 0.8
        assert eval all(ar_prova_hora(p) > q for p, q in zip(pecas, quando) if p.modelo is not None)
        # Carregar e voltar: o lugar volta vivo, sem acontecimento no meio nem repetido.
        $ ar_dispara("rajada")
        pause 0.4
        $ renpy.save("ar-prova")
        run FileLoad("ar-prova", slot=True, confirm=False)
        pause until "Cena montada."
        pause 0.5
        $ pecas = ar_pecas()
        assert eval len(pecas) > 0 and not any(p.falhou for p in pecas) and all(p.ligado for p in pecas)
        assert eval AR_ACASO.nome is None and AR_ACASO.pedido is None
        advance
        pause until "Outra cena."
        pause 0.4
        # Fora da cena, nenhuma peça desenha.
        $ quando = [ar_prova_hora(p) for p in pecas]
        pause 0.5
        assert eval [ar_prova_hora(p) for p in pecas] == quando
        run Rollback()
        pause until "Cena montada."
        pause 0.5
        $ pecas = ar_pecas()
        assert eval len(pecas) > 0 and not any(p.falhou for p in pecas) and AR_ACASO.nome is None
        # Com o movimento desligado nada é sorteado.
        $ persistent.vida_movimento = False
        assert eval ar_acontece("ladeira_largo_0", LADEIRA_ACASOS) == (None, 0.0)
        $ persistent.vida_movimento = True

# O custo de cada lugar: o intervalo médio entre quadros, sem esperar o monitor e sem os 10% mais lentos. As
# fachadas mais pesadas e a ladeira, sem gente e com a câmera parada, se revezam em cinco voltas curtas, porque a máquina
# pode estar ocupada com outra coisa.
define AR_FACHADAS = ["images/bg/casarao_exterior_noite.png", "images/bg/mercado_exterior_dia.png", "images/favores/bg/praca_manha.png",
    "images/bg/cineclube_exterior_dia.png", "images/bg/bandejao_exterior_dia.png", "images/favores/bg/pontes_exterior.png"]

label ar_custo:
    window hide
    $ quick_menu = show_clock = inventory_enabled = False
    $ renpy.set_physical_size((1920, 1080))
    pause 1.0
    python hide:
        tempos = {}
        for volta in range(5):
            for nome in AR_FACHADAS + [n for n in AR_PROVAS if n != "pipa"] + ["painel do largo"]:
                if nome in AR_PROVAS:
                    ar_prova_monta(nome, vazio=True)
                elif nome == "painel do largo":
                    # A visita pelo mapa: o painel mostra o largo por cima do próprio largo.
                    cam25_corta()
                    store.im_local = "favor_ladeira_largo"
                    im_mostrar_local({"poi": store.im_local})
                    renpy.show_screen("im_interior", semana=3)
                else:
                    cam25_corta()
                    renpy.scene()
                    renpy.show("bg", what=rw_ambiente(nome))
                renpy.maximum_framerate(2.0)
                renpy.pause(0.7, modal=False)
                renpy.hide_screen("im_interior")
                t = renpy.display.interface.frame_times[-60:]
                tempos.setdefault(nome, []).extend(1000.0 * (b - a) for a, b in zip(t, t[1:]))
        for nome, t in tempos.items():
            t = sorted(t)[:len(t) * 9 // 10]
            renpy.display.log.write("AR CUSTO %s %.2f ms", nome.split("/")[-1], sum(t) / len(t))
    "Fim da medida."
    return

testsuite ar_ladeira_custo:
    enabled False
    testcase custo:
        $ _test.timeout = 300
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        run Start()
        pause until screen "say"
        run Jump("ar_custo")
        pause until "Fim da medida." timeout 290
        $ _test.timeout = 45

testsuite ar_ladeira_capturas:
    enabled False
    testcase filme:
        $ _test.timeout = 400
        $ persistent.vida_movimento = not _ar_os.environ.get("RW_AR_PARADO")
        $ _preferences.transitions = 2
        $ _preferences.text_cps = 0
        run Start()
        pause until screen "say"
        $ set_time(16, 0)
        run Jump("ar_prova_filma")
        pause until "Fim do filme." timeout 390
        $ _test.timeout = 45
