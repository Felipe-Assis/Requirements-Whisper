# filmador.rpy — copiado por filmar.py para game/tests/ de uma cópia descartável.
# Não fica em game/: o jogo de verdade não carrega este arquivo.
#
# Vai até a cena de cada clipe com o autopiloto e grava um PNG por quadro. O relógio do
# motor passa a andar 1/fps por foto, então o movimento sai na velocidade certa mesmo
# numa máquina lenta.
#
#   RW_FILME_LISTA  JSON com os clipes: id, rota, cena, quando e o resto (ver LEIA-ME.md)
#   RW_FILME_DIR    pasta de saída; cada clipe ganha uma subpasta

init 1002 python in rw_filmador:
    import json
    import os
    import store
    from store import autopiloto

    renpy = store.renpy
    config = store.config
    nucleo = renpy.display.core

    PASTA = os.environ.get("RW_FILME_DIR")
    CLIPES = {}
    if PASTA:
        with open(os.environ["RW_FILME_LISTA"], encoding="utf-8") as f:
            CLIPES = {c["id"]: c for c in json.load(f)}
    FPS = 24
    LIMITE = 6000  # voltas do callback até desistir de achar o começo do clipe

    class Filmador(object):
        def __init__(self):
            self.clipe, self.fase = None, "fora"

        def procurar(self, cid):
            c = self.clipe = CLIPES[cid]
            self.fase, self.voltas, self.n, self.fala, self.desde = "procurando", 0, 0, None, 0
            self.tempos = list(c.get("tempos", ()))
            self.pasta = os.path.join(PASTA, cid)
            os.makedirs(self.pasta)
            autopiloto.ligar(c["rota"], "primeira", forcar=c.get("forcar", ()), mapa=c.get("mapa", "pular"))
            autopiloto.ap.pausado = True
            store._preferences.transitions = 2
            store.persistent.vida_movimento = True

        def terminar(self):
            if self.fase == "gravando":
                nucleo.get_time = self.original
            if self.clipe:
                autopiloto.desligar()
            self.clipe = None

        def chegou(self):
            quando = self.clipe["quando"]
            if "fundo" in quando:
                return quando["fundo"] in (renpy.get_attributes("bg", layer="master") or ())
            if "tela" in quando:
                return renpy.get_screen(quando["tela"])
            dizer = renpy.get_screen("say")
            return dizer and quando["fala"] in str(dizer.scope.get("what"))

        def avancar(self):
            autopiloto.ap.pausado = False
            try:
                autopiloto._tick()
            finally:
                autopiloto.ap.pausado = True

        def interacao(self):
            """O que está esperando a pessoa, ou None numa pausa ou transição."""
            for nome in ("choice", "cinema_quadro", "im_mapa", "cena_olhar"):
                if renpy.get_screen(nome):
                    return nome, str(renpy.get_screen(nome).scope.get("arquivo"))
            dizer = renpy.get_screen("say")
            return dizer and ("say", str(dizer.scope.get("what")))

        def gravar(self):
            tela = renpy.display.interface
            if tela.frame_time != self.agora:
                tela.force_redraw = True
                return
            with open(os.path.join(self.pasta, "%04d.png" % self.n), "wb") as f:
                f.write(renpy.screenshot_to_bytes(None if self.clipe.get("corte") else (1280, 720)))
            self.n += 1
            self.agora += 1.0 / FPS
            tela.force_redraw = True
            if self.n >= self.clipe["segundos"] * FPS:
                nucleo.get_time = self.original
                self.fase = "pronto"
                return
            fala = self.interacao()
            if fala != self.fala:
                self.fala, self.desde = fala, self.n
            elif fala and self.tempos and self.n - self.desde >= self.tempos[0] * FPS:
                self.tempos.pop(0)
                self.fala = None
                self.avancar()

        def tick(self):
            if not self.clipe:
                return
            if self.clipe["cena"] != "main_menu" and (renpy.get_screen("main_menu") or renpy.context()._menu):
                return
            if self.fase == "gravando":
                self.gravar()
            elif self.fase == "procurando":
                # Os avisos do topo se acumulariam: o piloto lê uma fala por fração de segundo.
                if store.hud_fila.itens:
                    del store.hud_fila.itens[:]
                    renpy.restart_interaction()
                if self.chegou():
                    self.fase = "gravando"
                    self.agora = nucleo.get_time()
                    self.original = nucleo.get_time
                    nucleo.get_time = lambda: self.agora
                    return
                self.voltas += 1
                if self.voltas > LIMITE:
                    raise Exception("filmador: %s não chegou ao começo" % self.clipe["id"])
                self.avancar()

    # Tela aberta para os lugares vivos; as do gravador não contam.
    store.RW_MOVIMENTO_SEGUE.update(("guia_trava", "guia_pronto"))
    renpy._rw_filmador = Filmador()
    if PASTA:
        config.periodic_callbacks.append(renpy._rw_filmador.tick)

# Clique ou tecla de quem está no computador não pode avançar a gravação.
screen guia_trava():
    zorder 900
    for tecla in ["dismiss", "rollback", "rollforward", "game_menu", "skip", "toggle_skip", "hide_windows"]:
        key tecla action NullAction()

# Trechos que a história chama de dentro de outra cena.
label guia_cinema:
    scene bg favor_cine_sala_acesa_publico
    call cinema_sessao("ponte_nuvens")
    return

# Entra num lugar sem nada da cena anterior. A meia pausa deixa o primeiro quadro já pronto.
label guia_chegar(fundo, arte=None):
    window hide
    hide screen quarto_ambiente
    $ cam25_corta()
    $ renpy.scene()
    $ renpy.show("bg " + fundo, what=arte)
    $ renpy.pause(0.5, hard=True)
    return

screen guia_pronto():
    null

label guia_largo:
    $ _luz = ladeira_luz()
    call guia_chegar("favor_ladeira_largo" + _luz, ladeira_fundo("favor_ladeira_largo", _luz, giz="metade"))
    show screen guia_pronto
    $ renpy.pause(60, hard=True)
    return

label guia_letreiro:
    call guia_chegar("fachada_instituto_manha")
    $ lugar_titulos.vistos = ()
    $ lugar_titulo_chegar("instituto")
    $ renpy.pause(60, hard=True)
    return

label guia_aterro:
    call guia_chegar("aterro_parque_tarde")
    window auto
    jump im_corporativo_s6_descansar_aterro

# A mesma pessoa no mesmo lugar, de tarde e de noite: a luz troca de lado, e a sombra também.
label guia_luz:
    call guia_chegar("favor_praca_tarde")
    show expression "joice passeio_neutral" as joice at g1_pe(980, 0.52)
    show screen guia_pronto
    $ renpy.pause(3.5, hard=True)
    $ set_time(19, 30)
    scene bg favor_praca_noite
    show expression "joice passeio_neutral" as joice at g1_pe(980, 0.52)
    with Dissolve(1.2)
    $ renpy.pause(60, hard=True)
    return

# A cena do almoço usa o fundo de quem a chamou.
label guia_sinal:
    call guia_chegar("escritorio_interior_tarde")
    window auto
    jump im_saude_s4_conversar_developer_security

label guia_mapa:
    call im_intermissao(1)
    return

testsuite guia_clipes:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 150
            renpy.set_physical_size((1920, 1080))
            persistent.texto_maior = False

    after testcase:
        $ renpy._rw_filmador.terminar()

    testcase clipes:
        parameter clipe = [c["id"] for c in __import__("json").load(open(__import__("os").environ["RW_FILME_LISTA"], encoding="utf-8"))]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        if eval rw_filmador.CLIPES[clipe]["cena"] == "main_menu":
            $ _preferences.transitions = 2
            $ persistent.vida_movimento = True
            $ titulo_vida.recomeca()
            run ShowMenu("main_menu")
            move pos (1000, 30)
            pause 1.5
            assert eval titulo_varanda.anda
            $ renpy._rw_filmador.procurar(clipe)
        else:
            run Start()
            pause until screen "say"
            python:
                guia_clipe = rw_filmador.CLIPES[clipe]
                chosen_job = guia_clipe["rota"]
                player_name = "Ana"
                show_clock = True
                inventory_enabled = True
                for guia_nome, guia_valor in guia_clipe.get("estado", {}).items():
                    setattr(store, guia_nome, guia_valor)
                renpy.set_return_stack([])
                cg_retirar(animar=False, restaurar=False)
                renpy._rw_filmador.procurar(clipe)
                renpy.show_screen("guia_trava")
            run Jump(guia_clipe["cena"])
        pause until eval renpy._rw_filmador.fase == "pronto"
        $ renpy._rw_filmador.terminar()
