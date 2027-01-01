# Os joguinhos do celular: regras, tela, controles, save e tempo por quadro.
# As partidas andam em tempo simulado: um robô joga 75 segundos em menos de um.
#   $env:RW_INSPECAO_DIR = "<pasta de capturas>"
#   & $python $renpy <cópia> test evo_jogos --savedir <cópia>/saves-teste

init python in jogos_prova:
    import store, time
    import pygame
    from store import jogos, jogos_regras as R

    def robo(m, passo):
        """Joga bem: raquete no destino da bola, borrifador embaixo de quem desce."""
        J, e = m.J, m.ent
        if J.fase == "pronto":
            e.acao = True
        elif m.jogo == "frescobol":
            if J.bola and J.bola.para == "voce":
                e.x = J.bola.alvo
                e.acao = J.modo == "calma" and J.bola.p >= 1
        elif m.jogo == "louca":
            if J.mov and not J.mov.cai:
                alvo = J.pilha[-1].dx if J.pilha else 306
                if J.modo == "calma":
                    R.louca_leva(J, alvo)
                e.acao = abs(J.mov.x - alvo) < 6
        elif m.jogo == "pombo":
            if J.modo == "calma":
                l = R.pombo_ouve(J)["pontos"] if R.pombo_parado(J) else []
                if l:
                    J.x = float(l[0]["x"])
                e.acao = passo % 3 == 0
            else:
                l = [p for p in J.pombos if p.est in ("desce", "sobe", "aviso") or p.leva is not None] or list(J.pombos)
                if l:
                    e.x = max(l, key=lambda p: p.y).x
                e.acao = True

    def anda(quanto=None, ate=None, joga=True):
        """Anda a partida em passos de 1/60. ate: para quando esta função disser que sim."""
        m, i = jogos.mesa, 0
        # Outra janela na frente pausa o jogo, e ele tem razão. Aqui a partida segue.
        renpy.display.interface.keyboard_focused = True
        m.pausa(False)
        while m.J is not None and i < 60 * (quanto or 900):
            if ate and ate(m.J):
                return True
            if joga:
                robo(m, i)
            m.anda(1 / 60.0)
            i += 1
        return ate is None

    def foto(nome, maior=False):
        """O arquivo da captura. Se o jogo pausou sozinho, a foto sairia errada."""
        if jogos.mesa.para:
            raise Exception("%s: a partida está em pausa." % nome)
        return store.rw_insp.cap(nome, maior)

    class Fala(object):
        """Um processo de voz de mentira, que o motor acompanha como o de verdade."""
        returncode = None

        def __init__(self, dura):
            self.ate = time.time() + dura

        def poll(self):
            if self.returncode is None and time.time() >= self.ate:
                self.returncode = 0
            return self.returncode

        def terminate(self):
            self.returncode = 1

        def wait(self):
            return self.returncode

    def ouve(dura=None, real=False):
        """Anota cada fala que o motor manda: o texto, se cortou a anterior e os pontos da hora. dura=None: o motor não acompanha."""
        tts = renpy.display.tts
        renpy._rw_falas = l = []
        renpy._rw_voz = store.config.tts_function
        def fala(s):
            v = tts.process
            l.append((s, v is not None and v.poll() is None, jogos.mesa.J.pts if jogos.mesa.J else None))
            if real:
                tts.default_tts_function(s)
            else:
                tts.process = Fala(dura) if dura else None
        store.config.tts_function = fala
        # Clicar em outra janela pausa a partida, e a pausa diz o total junto com o resto.
        renpy._rw_render = jogos.Quadro.render
        def render(self, *a):
            renpy.display.interface.keyboard_focused = True
            return renpy._rw_render(self, *a)
        jogos.Quadro.render = render

    def cala():
        if getattr(renpy, "_rw_voz", None):
            store.config.tts_function, renpy._rw_voz = renpy._rw_voz, None
            jogos.Quadro.render = renpy._rw_render
            renpy.display.tts.stop_tts()

    def pede(k=113):
        """Uma dica no ar e, em cima dela, o pedido dos pontos."""
        jogos.mesa.diz("Dica de teste.")
        jogos.mesa.fala_tudo()
        if k:
            tecla(k)
            tecla(k, False)
            tecla(k)
            tecla(k, False)

    def tem_regra(fala, jogo):
        """True se a fala traz alguma linha da coluna de regras da partida."""
        return any(t in fala for titulo, linhas, solto in store.jogos.COMANDOS[jogo].values()
                   for t in [solto] + [x for linha in linhas for x in linha] if t and len(t) > 9)

    def totais():
        """Os totais ditos: um item por fala, True se ela esperou a voz e disse o valor da hora."""
        return [not cortou and s == "%s pontos." % pts for s, cortou, pts in renpy._rw_falas if s.endswith(" pontos.")]

    def fim():
        anda(ate=lambda J: J.fase == "fim")
        anda(3, joga=False)

    def prepara(rota="saude", sem=6):
        store.chosen_job = rota
        store.agenda_semana_atual = sem
        store.jogos_tem.update(("louca", "frescobol", "pombo"))
        store.contato_favor_lia = store.contato_favor_guto = store.contato_copa_danilo = store.contato_joice = True
        for c in store.route_team():
            setattr(store, "contato_" + c, True)

    def pag():
        return jogos.tela("pag")

    def textos():
        """Tudo o que está escrito nas telas dos joguinhos."""
        l = []
        renpy.get_screen("joguinhos").visit_all(lambda d: l.append(" ".join([str(t) for t in d.text])) if isinstance(d, renpy.text.text.Text) else None)
        return l

    def tecla(k, baixou=True):
        """A tecla entra pela fila do motor, como a de verdade."""
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN if baixou else pygame.KEYUP, key=k, mod=0, unicode="", repeat=False))

    def dedo(tipo, n, x, y):
        """Um dedo em (x, y) da tela do celular."""
        w, h = renpy.get_physical_size()
        e = min(w / 1920.0, h / 1080.0)
        pygame.event.post(pygame.event.Event(getattr(pygame, "FINGER" + tipo), touchid=7, fingerid=n, dx=0, dy=0, pressure=1,
            x=((x + jogos.PX) * e + (w - 1920 * e) / 2) / w, y=((y + jogos.PY) * e + (h - 1080 * e) / 2) / h))

    def mede(jogo, par):
        """Uma partida inteira: cada quadro anda 1/60 e é desenhado. Escreve em RW_INSPECAO_DIR/tempo.txt."""
        import os
        som, store.jogos_som = store.jogos_som, False
        m = jogos.mesa
        m.comeca(jogo, "tempo", par, s=11)
        anda_, desenha_ = [], []
        i = 0
        while m.J.fase != "fim" and i < 6000:
            robo(m, i)
            a = time.perf_counter()
            m.anda(1 / 60.0)
            b = time.perf_counter()
            rv = renpy.Render(jogos.W, jogos.H)
            m.arte.desenha(jogos.Pena(rv), m)
            jogos.quadro.controles(jogos.Pena(rv), m)
            anda_.append(b - a)
            desenha_.append(time.perf_counter() - b)
            i += 1
        m.limpa()
        store.jogos_som = som
        t = sorted([x + y for x, y in zip(anda_, desenha_)])
        with open(os.environ.get("RW_INSPECAO_DIR", store.config.basedir) + "/tempo.txt", "a") as f:
            f.write("%s: %d quadros; regras %.3f ms, desenho %.3f ms em média; juntos: mediana %.3f, 99%% %.3f, pior %.3f ms\n" % (
                jogo, i, 1000 * sum(anda_) / i, 1000 * sum(desenha_) / i, 1000 * t[i // 2], 1000 * t[int(i * .99)], 1000 * t[-1]))

    def regras():
        """Limites que não dependem de tela. Devolve o que falhou."""
        f = []

        def ve(nome, certo):
            if not certo:
                f.append(nome)

        def partida(jogo, modo, par, passos, dt):
            """Roda as mesmas entradas com quadros de tamanhos diferentes."""
            m = jogos.Mesa()
            m.comeca(jogo, modo, par, s=77)
            m.age("t")
            t = 0
            while t < passos:
                n = min(dt, passos - t)
                m.anda(n / 120.0)
                t += n
            return m.J.pts, round(m.J.x if jogo != "louca" else m.J.mov.x, 6), m.J.fase, len(m.J.ev)

        som, store.jogos_som = store.jogos_som, False
        for jogo, par in (("frescobol", "developer_ai"), ("pombo", None), ("louca", None)):
            for modo in ("tempo", "calma"):
                l = [partida(jogo, modo, par, 3600, n) for n in (2, 4, 6)]
                ve("quadro muda a regra: %s %s %s" % (jogo, modo, l), l[0] == l[1] == l[2])
        # A última bola no ar depois do tempo ainda vale.
        m = jogos.Mesa()
        m.comeca("frescobol", "tempo", "npc_roommate", s=5)
        ultima = False
        for i in range(60 * 100):
            robo(m, i)
            antes = m.J.pts
            m.anda(1 / 60.0)
            ultima = ultima or m.J.rel <= 0 and m.J.pts > antes
            if m.J.fase == "fim":
                break
        ve("fim do frescobol", m.J.fase == "fim" and 74 * 60 < i < 82 * 60)
        ve("última bola", ultima)
        # A raquete e o borrifador não saem da tela, por mais que a entrada peça.
        for jogo in ("frescobol", "pombo"):
            for x in (-5000, 5000):
                m = jogos.Mesa()
                m.comeca(jogo, "tempo", "npc_roommate", s=5)
                m.age("t")
                for i in range(240):
                    m.ent.x = x
                    m.anda(1 / 60.0)
                ve("limite %s %s: %s" % (jogo, x, m.J.x), 0 < m.J.x < jogos.W)
        for jogo in ("louca", "frescobol", "pombo"):
            c = jogos.cortes(jogo)
            ve("cinco níveis " + jogo, len(c) == len(jogos.NIVEIS[jogo]) == len(jogos.DIZEM[jogo]) == 5 and list(c) == sorted(c))
            for n, v in enumerate(c):
                ve("corte %s %s" % (jogo, v), jogos.nivel_de(jogo, v) == n + 1 and (not n or jogos.nivel_de(jogo, v - 1) == n))
        store.jogos_som = som
        return f

    def ultima_peca(solta=None):
        """Solta só o primeiro prato e espera a visita. solta: segundos depois dela para soltar a última.
        Devolve quando acabou, quantas peças caíram e se a tela avisou."""
        som, store.jogos_som = store.jogos_som, False
        m = jogos.Mesa()
        m.comeca("louca", "tempo", s=71)
        m.age("t")
        avisou, i, zero = False, 0, None
        while m.J.fase != "fim" and i < 60 * 105:
            if m.J.rel <= 0 and zero is None:
                zero = i
            if zero is not None and solta is not None and i == zero + int(60 * solta):
                m.age("t")
            m.anda(1 / 60.0)
            avisou = avisou or bool(m.T.dica and "Última peça" in m.T.dica.t)
            i += 1
        store.jogos_som = som
        return round((i - (zero or 0)) / 60.0, 1), m.J.n, m.J.fase, avisou

    def tabela():
        """A lista de cada rota e semana. Devolve o que falhou."""
        f = []

        def ve(nome, certo):
            if not certo:
                f.append(nome)

        for rota in ("saude", "startup", "corporativo"):
            for sem in range(1, 9):
                prepara(rota, sem)
                for jogo in jogos.ORDEM:
                    l = jogos.linhas(jogo)
                    ve("ordem %s %s %s" % (rota, sem, jogo), [x.pts for x in l] == sorted([x.pts for x in l], reverse=True))
                    ve("Joice na tabela", not any(["Joice" in x.nome for x in l]))
                    ve("antes do convite %s %s %s" % (rota, sem, jogo), sem >= jogos.COMECO[jogo] or jogo == "louca" or not l)
                ve("retratos " + rota, all([renpy.loadable(jogos.retrato(c)) for c in jogos.parceiros()]))
                ve("jeitos " + rota, all([c in jogos.PARCEIRO and c in jogos.DIZ for c in jogos.parceiros()]))
        prepara("corporativo", 6)
        ve("1760", store.jogos_ponto_de("co_qualidade", "pombo") == 1760)
        ve("apelido", jogos.linhas("pombo")[0].nome == "TIA NEIDE")
        store.jogos_segredo = True
        ve("segredo", "TIA NEIDE" in jogos.linhas("pombo")[0].nome and jogos.linhas("pombo")[0].nome != "TIA NEIDE")
        store.jogos_segredo = False
        store.contato_favor_bento = True
        ve("Pingo", [x.pts for x in jogos.linhas("pombo") if x.cao] == [10])
        ve("Pingo fora da escada", all([p != 10 for p, t in jogos.escada("pombo")]))
        store.jogos_recorde["louca"] = 900
        store.louca_sabe_leo = True
        ve("revanche", store.jogos_fixar_revanche() == 910)
        store.jogos_recorde["louca"] = 1200
        ve("revanche uma vez", store.jogos_fixar_revanche() == 910)
        store.jogos_recorde["frescobol:joice"] = (300, 9)
        ve("dupla com a Joice", [x.pts for x in jogos.linhas("frescobol") if x.eu] == [300])
        return f

init python:
    def screen_joguinhos_viva(p):
        return renpy.get_screen("joguinhos") is not None and jogos_prova.pag() == p

label rw_jogos_pausa:
    call joguinhos_abrir(pausa=True) from rw_jogos_pausa_abrir
    $ rw_jogos_r = _return
    "Fim da pausa."
    return

label rw_jogos_dupla:
    call jogos_partida("frescobol", "joice") from rw_jogos_dupla_abrir
    $ rw_jogos_r = _return
    "Fim da partida."
    return

default rw_jogos_r = "nada"

testsuite evo_jogos:
    before testcase:
        $ renpy._rw_jogos_prefs = (persistent.texto_maior, persistent.vida_movimento, config.variants)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ jogos_prova.prepara()

    after testcase:
        $ renpy.display.interface.keyboard_focused = True
        $ jogos_prova.cala()
        $ _preferences.self_voicing = False
        $ persistent.texto_maior, persistent.vida_movimento, config.variants = renpy._rw_jogos_prefs

    testcase regras_e_limites:
        $ rw_jogos_r = jogos_prova.regras()
        assert eval rw_jogos_r == []

    testcase ultima_peca_da_louca:
        $ rw_jogos_r = jogos_prova.ultima_peca()
        assert eval 5 <= rw_jogos_r[0] < 6 and rw_jogos_r[1:] == (2, "fim", True)
        $ rw_jogos_r = jogos_prova.ultima_peca(2)
        assert eval 2 <= rw_jogos_r[0] < 3 and rw_jogos_r[1:] == (2, "fim", True)

    testcase tabela_das_rotas:
        $ rw_jogos_r = jogos_prova.tabela()
        assert eval rw_jogos_r == []

    testcase convite_e_baixar:
        $ jogos_tem.clear()
        $ agenda_semana_atual = 4
        run Call("joguinhos_abrir")
        pause until screen "joguinhos"
        assert eval jogos.lista() == ["louca", "frescobol"]
        click id "jogos_app_frescobol"
        pause until eval "frescobol" in jogos_tem
        assert eval jogos_prova.pag() == "app"
        click id "jogos_app_frescobol"
        pause until eval jogos_prova.pag() == "capa"
        click id "jogos_depois"
        pause until eval jogos.lista_parceiros()[1] == 1
        click id "jogos_par_favor_lia"
        pause until eval jogos_dupla == "favor_lia"
        click id "jogos_voltar"
        pause until eval jogos_prova.pag() == "app"
        click id "jogos_fechar"
        pause until not screen "joguinhos"

    testcase so_teclado:
        parameter jogo = ["frescobol", "pombo"]
        # O foco inicial só vale para quem está no teclado: um Shift depois do mouse já conta.
        move pos (1900, 5)
        pause .2
        run Function(jogos_prova.tecla, 1073742049)
        pause .1
        run Call("joguinhos_abrir", jogo)
        pause until screen "joguinhos"
        pause .2
        # Jogar já vem com o foco.
        keysym "K_RETURN"
        pause until eval jogos_prova.pag() == "jogo"
        assert eval jogos.mesa.J.fase == "pronto"
        run Function(jogos_prova.tecla, 32)
        pause until eval jogos.mesa.J.fase == "jogo"
        run Function(jogos_prova.tecla, 32, False)
        pause until eval not jogos.mesa.seg
        $ rw_jogos_r = jogos.mesa.J.x
        run Function(jogos_prova.tecla, 1073741903)
        pause until eval jogos.mesa.J.x > rw_jogos_r + 40
        run Function(jogos_prova.tecla, 1073741903, False)
        pause until eval not jogos.mesa.dirs
        # Esc pausa e zera o que estava apertado. O foco cai em Continuar.
        run Function(jogos_prova.tecla, 1073741904)
        pause until eval jogos.mesa.dirs
        run Function(jogos_prova.tecla, 27)
        pause until eval jogos.mesa.para
        assert eval not jogos.mesa.dirs and jogos.mesa.ent.dir == 0
        $ rw_jogos_r = jogos.mesa.J.rel
        pause .3
        assert eval jogos.mesa.J.rel == rw_jogos_r
        keysym "K_RETURN"
        pause until eval not jogos.mesa.para
        run Function(jogos_prova.tecla, 112)
        pause until eval jogos.mesa.para
        run Function(jogos_prova.tecla, 112)
        pause until eval not jogos.mesa.para
        # Perder a janela pausa sozinho.
        $ renpy.display.interface.keyboard_focused = False
        pause until eval jogos.mesa.para
        $ renpy.display.interface.keyboard_focused = True
        click id "jogos_sair"
        pause until eval jogos_prova.pag() == "capa"
        assert eval jogos.mesa.J is None and jogos_recorde == {}
        assert eval not [c for c in jogos.CANAIS if renpy.music.get_playing(c)]

    testcase louca_teclado_e_arrasto:
        run Call("joguinhos_abrir", "louca")
        pause until screen "joguinhos"
        click id "jogos_calma"
        pause until eval jogos_prova.pag() == "jogo"
        # Seta para cima troca uma vez por peça.
        run Function(jogos_prova.tecla, 1073741906)
        pause until eval jogos.mesa.J.mov.k == "copo" and jogos.mesa.J.guard == "raso"
        run Function(jogos_prova.tecla, 1073741906)
        pause .1
        assert eval jogos.mesa.J.mov.k == "copo"
        # O dedo arrasta e não solta. O botão solta.
        $ rw_jogos_r = jogos.mesa.J.mov.x
        run Function(jogos_prova.dedo, "DOWN", 1, 300, 500)
        run Function(jogos_prova.dedo, "MOTION", 1, 340, 500)
        pause until eval abs(jogos.mesa.J.mov.x - rw_jogos_r - 40) < 2
        run Function(jogos_prova.dedo, "UP", 1, 340, 500)
        assert eval not jogos.mesa.J.mov.cai and jogos.mesa.J.fase == "pronto"
        run Function(jogos_prova.dedo, "DOWN", 1, 400, 920)
        run Function(jogos_prova.dedo, "UP", 1, 400, 920)
        pause until eval jogos.mesa.J.n == 1
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        assert eval louca_rodadas == 1 and louca_altura > 0 and jogos_recorde["louca"] == jogos.mesa.res.pts

    testcase menu_solta_tudo:
        parameter jogo = ["louca", "frescobol", "pombo"]
        parameter modo = ["jogos_jogar", "jogos_calma"]
        run Call("joguinhos_abrir", jogo)
        pause until screen "joguinhos"
        click id modo
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, 1)
        run Function(jogos_prova.tecla, 32)
        run Function(jogos_prova.tecla, 1073741903)
        run Function(jogos_prova.tecla, 111)
        pause until eval jogos.mesa.ent.dir == 1
        # A tecla Pause abre o menu do jogo, e as teclas são soltas lá dentro.
        run Function(jogos_prova.tecla, 1073741896)
        pause until screen "save"
        assert eval not jogos.mesa.dirs and not jogos.mesa.seg and not jogos.mesa.ent.segura and not jogos.mesa.ent.acao
        assert eval not [c for c in jogos.CANAIS + ("jogos_colunas",) if renpy.music.get_playing(c)]
        run Function(jogos_prova.tecla, 32, False)
        run Function(jogos_prova.tecla, 1073741903, False)
        pause .1
        run Function(jogos_prova.tecla, 27)
        pause until screen "joguinhos"
        assert eval jogos.mesa.para
        assert id "jogos_continuar"
        $ rw_jogos_r = jogos.mesa.J.t
        pause .2
        assert eval jogos.mesa.J.t == rw_jogos_r
        run Function(jogos_prova.tecla, 112)
        pause until eval not jogos.mesa.para
        pause .1
        assert eval not jogos.mesa.dirs and not jogos.mesa.seg
        # O menu de acessibilidade abre por cima da partida.
        run Function(jogos_prova.tecla, 1073741903)
        pause until eval jogos.mesa.ent.dir == 1
        run ToggleScreen("_accessibility")
        pause until eval jogos.mesa.para
        assert eval not jogos.mesa.dirs
        run ToggleScreen("_accessibility")
        pause .1
        assert eval jogos.mesa.para

    testcase niveis_por_rodadas:
        $ jogos_recorde["louca"] = 20
        $ louca_rodadas = 3
        run Call("joguinhos_abrir", "louca")
        pause until screen "joguinhos"
        click id "jogos_niveis"
        pause until eval jogos_prova.pag() == "niveis"
        pause .1
        assert eval jogos.nivel("louca") == 2
        assert eval "200 pontos, ou 3 rodadas" in jogos_prova.textos() and "450 pontos, ou 6 rodadas" in jogos_prova.textos()
        assert eval "721 pontos" in jogos_prova.textos()

    testcase dois_dedos:
        run Call("joguinhos_abrir", "frescobol")
        pause until screen "joguinhos"
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.dedo, "DOWN", 1, 300, 920)
        pause until eval jogos.mesa.J.fase == "jogo"
        run Function(jogos_prova.dedo, "UP", 1, 300, 920)
        # Um dedo segura a seta enquanto o outro arma o Forte. Soltar um não solta o outro.
        run Function(jogos_prova.dedo, "DOWN", 1, 530, 920)
        run Function(jogos_prova.dedo, "DOWN", 2, 300, 920)
        pause until eval jogos.mesa.J.arma
        run Function(jogos_prova.dedo, "UP", 2, 300, 920)
        pause .1
        assert eval jogos.mesa.ent.dir == 1
        run Function(jogos_prova.dedo, "UP", 1, 530, 920)
        pause until eval jogos.mesa.ent.dir == 0
        # Na areia o dedo leva a raquete e não bate.
        run Function(jogos_prova.dedo, "DOWN", 3, 120, 600)
        run Function(jogos_prova.dedo, "MOTION", 3, 200, 600)
        pause until eval jogos.mesa.ent.x and abs(jogos.mesa.ent.x - 200) < 2
        run Function(jogos_prova.dedo, "UP", 3, 200, 600)
        # Pausa pelo toque.
        run Function(jogos_prova.dedo, "DOWN", 4, 564, 50)
        pause until eval jogos.mesa.para

    testcase ouvir_as_colunas:
        run Call("joguinhos_abrir", "pombo")
        pause until screen "joguinhos"
        click id "jogos_calma"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.tecla, 50)
        pause until eval jogos_regras.coluna_de(jogos.mesa.J.x) == 2
        run Function(jogos_prova.tecla, 111)
        pause until eval renpy.music.get_playing("jogos_colunas")
        assert eval "coluna 2" in jogos.mesa.escrito
        run Function(jogos_prova.tecla, 27)
        pause until eval jogos.mesa.para
        assert eval not renpy.music.get_playing("jogos_colunas")

    testcase pontos_de_ouvido:
        parameter jogo = ["louca", "frescobol", "pombo"]
        parameter modo = ["jogos_jogar", "jogos_calma"]
        $ jogos_prova.ouve(1)
        run Preference("self voicing", "enable")
        run Call("joguinhos_abrir", jogo)
        pause until screen "joguinhos"
        click id modo
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, None, lambda J: J.pts > 30)
        # Dois pedidos durante a dica dão um total só, depois dela.
        run Function(jogos_prova.pede)
        pause until eval jogos_prova.totais()
        pause 1.3
        assert eval jogos_prova.totais() == [True]
        # O botão também espera, e chegar nele não lê o nome por cima da dica.
        run Function(jogos_prova.pede, None)
        pause .1
        click id "jogos_pontos"
        pause until eval len(jogos_prova.totais()) == 2
        assert eval jogos_prova.totais() == [True, True]
        assert eval not [x for x in renpy._rw_falas if x[0].endswith("Tecla Q")]
        # Na pausa a dica já foi interrompida, e o total sai na hora.
        run Function(jogos.mesa.pausa, True)
        pause .1
        run Function(jogos_prova.tecla, 113)
        pause until eval len(jogos_prova.totais()) == 3
        assert eval renpy._rw_falas[-1][0] == "%s pontos." % jogos.mesa.J.pts
        run Preference("self voicing", "disable")
        pause .1
        assert not id "jogos_pontos"

    # Decidido em 01/01/2027: quem volta da pausa ouve onde está, e não as regras outra vez.
    testcase voltar_da_pausa_nao_repete_as_regras:
        parameter jogo = ["louca", "frescobol", "pombo"]
        parameter modo = ["jogos_jogar", "jogos_calma"]
        $ jogos_prova.ouve(.2)
        run Preference("self voicing", "enable")
        run Call("joguinhos_abrir", jogo)
        pause until screen "joguinhos"
        click id modo
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.tecla, 27)
        pause until eval jogos.mesa.para
        pause .6
        # As regras foram lidas ao começar, e não na volta.
        assert eval jogos_prova.tem_regra(" ".join(x[0] for x in renpy._rw_falas), jogo)
        $ rw_jogos_r = len(renpy._rw_falas)
        click id "jogos_continuar"
        pause until eval not jogos.mesa.para
        pause 1.2
        $ rw_jogos_r = [x[0].strip() for x in renpy._rw_falas[rw_jogos_r:] if x[0] != "Continuar"]
        assert eval rw_jogos_r[0].startswith("Pombo, " if (jogo, modo) == ("pombo", "jogos_calma") else "De volta ao jogo.")
        assert eval "" not in rw_jogos_r and not [x for x in rw_jogos_r if "Aperte Q" in x or jogos_prova.tem_regra(x, jogo)]
        # Outra pausa volta a dizer onde o foco caiu, e outra partida lê as regras de novo.
        run Function(jogos_prova.tecla, 27)
        pause until eval jogos.mesa.para
        pause .6
        assert eval "Continuar" in renpy._rw_falas[-1][0]
        $ rw_jogos_r = len(renpy._rw_falas)
        click id "jogos_de_novo"
        pause until eval not jogos.mesa.para
        pause 1.2
        assert eval jogos_prova.tem_regra(" ".join(x[0] for x in renpy._rw_falas[rw_jogos_r:]), jogo)

    testcase agora_fica_com_a_orientacao:
        $ jogos_prova.ouve(.2)
        run Preference("self voicing", "enable")
        run Call("joguinhos_abrir", "pombo")
        pause until screen "joguinhos"
        click id "jogos_calma"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, None, lambda J: J.pts > 30)
        pause .4
        $ rw_jogos_r = jogos.mesa.arte.escrito(jogos.mesa)
        assert eval "coluna" in rw_jogos_r[0] and "pontos" not in rw_jogos_r[0]
        run Function(jogos_prova.tecla, 113)
        pause until eval jogos_prova.totais()
        assert eval jogos.mesa.arte.escrito(jogos.mesa) == rw_jogos_r

    # A voz do Windows, sem volume. Processo encerrado no meio devolve 1.
    testcase pontos_com_a_voz_do_sistema:
        if eval renpy.windows:
            $ renpy._rw_volume = _preferences.get_mixer("voice")
            $ _preferences.set_mixer("voice", 0.0)
            $ jogos_prova.ouve(real=True)
            run Preference("self voicing", "enable")
            run Call("joguinhos_abrir", "pombo")
            pause until screen "joguinhos"
            click id "jogos_calma"
            pause until eval jogos_prova.pag() == "jogo"
            pause .3
            run Function(jogos_prova.pede)
            pause until eval renpy._rw_falas[-1][0] == "Dica de teste."
            $ renpy._rw_dica = renpy.display.tts.process
            pause until eval jogos_prova.totais()
            assert eval jogos_prova.totais() == [True] and renpy._rw_dica.returncode == 0
            $ _preferences.set_mixer("voice", renpy._rw_volume)

    # Onde o motor não acompanha a voz, vale o tempo estimado.
    testcase pontos_sem_saber_da_voz:
        $ jogos_prova.ouve()
        run Preference("self voicing", "enable")
        $ _preferences.self_voicing = "clipboard"
        run Call("joguinhos_abrir", "pombo")
        pause until screen "joguinhos"
        click id "jogos_calma"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.pede)
        pause 3
        assert eval not jogos_prova.totais()
        pause until eval jogos_prova.totais() == [True]

    testcase save_no_meio_e_no_fim:
        parameter jogo = ["louca", "frescobol", "pombo"]
        run Call("joguinhos_abrir", jogo)
        pause until screen "joguinhos"
        run FileSave("rw_jogos_capa", confirm=False)
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, 5)
        run Function(jogos.mesa.pausa, True)
        pause .1
        run FileSave("rw_jogos_meio", confirm=False)
        pause .1
        run Function(jogos.mesa.pausa, False)
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        $ rw_jogos_r = jogos.recorde(jogo)
        assert eval rw_jogos_r == jogos.mesa.res.pts and jogos_ultima["pontos"] == rw_jogos_r
        # A voz leu os pontos.
        assert eval "%s pontos" % rw_jogos_r in jogos.mesa.escrito
        run FileSave("rw_jogos_fim", confirm=False)
        # Voltar falas não desfaz nem repete o recorde.
        assert eval not renpy.can_rollback()
        keysym "rollback"
        pause .2
        assert screen "joguinhos"
        assert eval jogos.recorde(jogo) == jogos_ultima["pontos"] and len(jogos_recorde) == 1
        # No meio: volta para a capa, sem partida congelada nem recorde.
        run FileLoad("rw_jogos_meio", confirm=False)
        pause until eval screen_joguinhos_viva("capa")
        assert eval jogos.mesa.J is None and jogos_recorde == {}
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, 2)
        assert eval jogos.mesa.J.fase == "jogo"
        # No fim: o recorde está lá uma vez e dá para jogar de novo.
        run FileLoad("rw_jogos_fim", confirm=False)
        pause until eval screen_joguinhos_viva("capa")
        assert eval len(jogos_recorde) == 1 and jogos.recorde(jogo) > 0
        run FileLoad("rw_jogos_capa", confirm=False)
        pause until eval screen_joguinhos_viva("capa")
        assert eval jogos_recorde == {}

    testcase pausa_do_trabalho:
        run Call("rw_jogos_pausa")
        pause until screen "joguinhos"
        click id "jogos_fechar"
        pause until screen "say"
        assert eval rw_jogos_r is None
        run Call("rw_jogos_pausa")
        pause until screen "joguinhos"
        click id "jogos_app_pombo"
        pause until eval jogos_prova.pag() == "capa"
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        # Uma rodada só: não há De novo nem Jogar.
        assert not id "jogos_de_novo"
        click id "jogos_recordes"
        pause until eval jogos_prova.pag() == "recordes"
        assert not id "jogos_jogar"
        click id "jogos_voltar"
        pause until eval jogos_prova.pag() == "fim"
        click id "jogos_sair"
        pause until screen "say"
        assert eval rw_jogos_r["jogo"] == "pombo" and rw_jogos_r["pontos"] == jogos_recorde["pombo"]

    testcase pausa_usada_no_save:
        parameter jogo = ["louca", "frescobol", "pombo"]
        run Call("rw_jogos_pausa")
        pause until screen "joguinhos"
        click id ("jogos_app_" + jogo)
        pause until eval jogos_prova.pag() == "capa"
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, 3)
        run Function(jogos_prova.tecla, 1073741896)
        pause until screen "save"
        run FileSave("rw_jogos_pausa", confirm=False)
        pause .1
        run FileLoad("rw_jogos_pausa", confirm=False)
        pause until eval screen_joguinhos_viva("app")
        # A pausa foi gasta, sem pontos e sem partida. Nenhum jogo deixa começar outra.
        assert eval jogos.mesa.J is None and jogos_recorde == {} and louca_rodadas == 0
        assert eval jogos_ultima and jogos_ultima["jogo"] == jogo and jogos_ultima["pontos"] is None
        click id "jogos_app_pombo"
        pause until eval jogos_prova.pag() == "capa"
        assert not id "jogos_jogar"
        click id "jogos_voltar"
        pause until eval jogos_prova.pag() == "app"
        click id "jogos_app_louca"
        pause until eval jogos_prova.pag() == "capa"
        assert not id "jogos_calma"
        click id "jogos_sair"
        pause until screen "say"
        assert eval rw_jogos_r["jogo"] == jogo and rw_jogos_r["pontos"] is None

    testcase dupla_com_a_joice:
        run Call("rw_jogos_dupla")
        pause until screen "joguinhos"
        assert not id "jogos_par_joice"
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        run Function(jogos_prova.anda, 4)
        run Function(jogos.mesa.pausa, True)
        pause .1
        click id "jogos_sair"
        pause until eval jogos_prova.pag() == "capa"
        click id "jogos_sair"
        pause until screen "say"
        assert eval rw_jogos_r == {"jogo": "frescobol", "parceiro": "joice", "pontos": None, "seguidas": None}
        assert eval jogos_recorde == {} and rw_audio_activity == False

# Tempo gasto por quadro na partida: regras, desenho e envio, sem esperar a tela.
testsuite evo_jogos_tempo:
    enabled False

    before testcase:
        python hide:
            # A partida inteira roda num bloco só. A suíte só roda sozinha, então o limite não volta.
            import renpy.test.testsettings as ts
            ts._test.timeout = 45

    testcase quadros:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ jogos_prova.prepara()
        run Call("joguinhos_abrir", "frescobol")
        pause until screen "joguinhos"
        python:
            for rw_j, rw_p in (("frescobol", "st_ceo"), ("pombo", None), ("louca", None)):
                jogos_prova.mede(rw_j, rw_p)

testsuite evo_jogos_capturas_frescobol:
    # As capturas só rodam chamadas pelo nome.
    enabled False

    before testcase:
        $ renpy._rw_jogos_prefs = (persistent.texto_maior, persistent.vida_movimento, config.variants)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior, persistent.vida_movimento, config.variants = renpy._rw_jogos_prefs

    testcase capturas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ jogos_prova.prepara()
        run Call("joguinhos_abrir")
        pause until screen "joguinhos"
        pause .4
        screenshot jogos_prova.foto("app", maior)
        click id "jogos_app_frescobol"
        pause until eval jogos_prova.pag() == "capa"
        pause .3
        screenshot jogos_prova.foto("frescobol-capa", maior)
        click id "jogos_jogar"
        pause until eval jogos_prova.pag() == "jogo"
        pause .2
        screenshot jogos_prova.foto("frescobol-pronto", maior)
        run Function(jogos_prova.anda, 9)
        pause .1
        screenshot jogos_prova.foto("frescobol-9s", maior)
        run Function(jogos_prova.anda, None, lambda J: J.passa and J.passa.aviso <= 0 and 150 < J.passa.x < 450)
        pause .05
        screenshot jogos_prova.foto("frescobol-passa", maior)
        run Function(jogos_prova.anda, None, lambda J: J.mom == "sol")
        pause .05
        screenshot jogos_prova.foto("frescobol-sol", maior)
        run Function(jogos.mesa.pausa, True)
        pause .3
        screenshot rw_insp.cap("frescobol-pausa", maior)
        run Function(jogos.mesa.pausa, False)
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        pause .3
        screenshot jogos_prova.foto("frescobol-fim", maior)
        click id "jogos_recordes"
        pause .3
        screenshot jogos_prova.foto("frescobol-recordes", maior)
        click id "jogos_voltar"
        pause until eval jogos_prova.pag() == "fim"
        click id "jogos_niveis"
        pause .3
        screenshot jogos_prova.foto("frescobol-niveis", maior)

testsuite evo_jogos_capturas_pombo:
    enabled False

    before testcase:
        $ renpy._rw_jogos_prefs = (persistent.texto_maior, persistent.vida_movimento, config.variants)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior, persistent.vida_movimento, config.variants = renpy._rw_jogos_prefs

    testcase capturas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ jogos_prova.prepara()
        run Call("joguinhos_abrir")
        pause until screen "joguinhos"
        click id "jogos_app_pombo"
        pause .3
        screenshot jogos_prova.foto("pombo-capa", maior)
        click id "jogos_calma"
        pause .3
        screenshot jogos_prova.foto("pombo-calma", maior)
        run Function(jogos.joga, "tempo")
        pause .2
        run Function(jogos_prova.anda, 6)
        pause .1
        screenshot jogos_prova.foto("pombo-6s", maior)
        run Function(jogos_prova.anda, None, lambda J: J.k == "coisas" and any([p.est == "desce" for p in J.pombos]))
        pause .05
        screenshot jogos_prova.foto("pombo-coisas", maior)
        run Function(jogos_prova.anda, None, lambda J: J.chefe is not None and J.chefe.hp < J.chefe.max)
        pause .05
        screenshot jogos_prova.foto("pombo-sindico", maior)
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        pause .3
        screenshot jogos_prova.foto("pombo-fim", maior)
        click id "jogos_recordes"
        pause .3
        screenshot jogos_prova.foto("pombo-recordes", maior)

testsuite evo_jogos_capturas_parado:
    enabled False

    after testcase:
        $ persistent.vida_movimento = renpy._rw_jogos_mov

    # Movimento desligado: sem tremor, sem rastro, sem confete, sem balanço.
    testcase capturas:
        $ renpy._rw_jogos_mov = persistent.vida_movimento
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ jogos_prova.prepara("corporativo", 6)
        $ persistent.vida_movimento = False
        run Call("joguinhos_abrir", "louca")
        pause until screen "joguinhos"
        run Function(jogos.joga, "tempo")
        run Function(jogos_prova.anda, None, lambda J: J.n == 5 and J.mov is None)
        assert eval not jogos.mesa.T.mov and not jogos.mesa.T.pedacos
        pause .05
        screenshot jogos_prova.foto("parado-louca")
        run Function(jogos.vai, "capa", "frescobol")
        run Function(jogos.joga, "tempo")
        run Function(jogos_prova.anda, None, lambda J: J.vento is not None)
        pause .05
        assert eval not jogos.mesa.T.rastro
        screenshot jogos_prova.foto("parado-frescobol")
        run Function(jogos.vai, "capa", "pombo")
        run Function(jogos.joga, "tempo")
        run Function(jogos_prova.anda, None, lambda J: J.chefe is not None and J.chefe.abre)
        pause .05
        assert eval not jogos.mesa.T.pedacos
        screenshot jogos_prova.foto("parado-pombo")
        run Function(jogos.sai)
        run Function(jogos.vai, "recordes", "pombo")
        pause .2
        screenshot jogos_prova.foto("recordes-corporativo")

testsuite evo_jogos_capturas_louca:
    enabled False

    before testcase:
        $ renpy._rw_jogos_prefs = (persistent.texto_maior, persistent.vida_movimento, config.variants)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior, persistent.vida_movimento, config.variants = renpy._rw_jogos_prefs

    testcase capturas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ jogos_prova.prepara()
        run Call("joguinhos_abrir", "louca")
        pause until screen "joguinhos"
        pause .3
        screenshot jogos_prova.foto("louca-capa", maior)
        click id "jogos_jogar"
        pause .3
        screenshot jogos_prova.foto("louca-pronto", maior)
        run Function(jogos_prova.anda, None, lambda J: J.n == 7 and J.mov is not None)
        pause .05
        screenshot jogos_prova.foto("louca-7", maior)
        run Function(jogos_prova.anda, None, lambda J: J.alto > 760)
        pause .1
        screenshot jogos_prova.foto("louca-teto", maior)
        run Function(jogos_prova.anda, None, lambda J: J.alto > 1400 or J.fase == "fim")
        pause .1
        screenshot jogos_prova.foto("louca-telhado", maior)
        run Function(jogos_prova.fim)
        pause until eval jogos_prova.pag() == "fim"
        pause .3
        screenshot jogos_prova.foto("louca-fim", maior)
        click id "jogos_niveis"
        pause .3
        screenshot jogos_prova.foto("louca-niveis", maior)
        run Function(jogos.joga, "calma")
        pause .3
        screenshot jogos_prova.foto("louca-calma", maior)
