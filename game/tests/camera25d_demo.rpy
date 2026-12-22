# Demonstração e captura da câmera 2.5D (fora do build).
#   python tools/camera25d/capturar.py          # captura tudo de novo
#   python tools/camera25d/capturar.py --demo   # abre o jogo; "Iniciar" leva à demonstração
init python:
    import json as _c25_json
    import os as _c25_os

    # Fonte única dos ajustes: a demonstração, a captura e o manifesto usam esta lista.
    CAM25_VARIANTES = [
        dict(id="a", nome="Estático", camera="nenhuma"),
        dict(id="b", nome="Zoom 2D atual", camera="2d", z=1.04, t=0.8),
        dict(id="c", nome="3D Stage sutil", camera="3d", z=1.06, prof=600.0, t=1.2, desfoque=0.0),
        dict(id="d", nome="3D Stage forte", camera="3d", z=1.30, prof=2500.0, t=1.0, desfoque=0.0),
        dict(id="e", nome="Ajuste escolhido", camera="3d", z=1.10, prof=1200.0, t=1.4, desfoque=2.0),
    ]

    def cam25_variante(vid):
        return next(v for v in CAM25_VARIANTES if v["id"] == vid)

    def cam25_demo_foco(v, x):
        if v["camera"] == "2d":
            cam_foco(x, z=v["z"], t=v["t"])
        elif v["camera"] == "3d":
            cam25_foco(x, z=v["z"], t=v["t"], prof=v["prof"], desfoque=v["desfoque"])

    def cam25_demo_volta(v):
        if v["camera"] == "2d":
            cam_reset()
        elif v["camera"] == "3d":
            cam25_sai()

    class Cam25Gravador(object):
        """Grava um PNG por quadro com relógio próprio: cada foto adianta o
        jogo 1/fps, então a animação não depende da velocidade da máquina."""

        def __init__(self):
            self.pasta = None
            self.restante = 0

        def inicia(self, pasta, prefixo, fps=15):
            nucleo = renpy.display.core
            self.pasta, self.prefixo, self.passo = pasta, prefixo, 1.0 / fps
            self.n = self.restante = 0
            self.agora = nucleo.get_time()
            self.original = nucleo.get_time
            nucleo.get_time = lambda: self.agora

        def termina(self):
            if self.pasta:
                renpy.display.core.get_time = self.original
            self.pasta = None

        def fala(self, quadros):
            if self.pasta:
                self.restante = quadros

        def __call__(self):
            if not self.pasta or not self.restante:
                return
            tela = renpy.display.interface
            if tela.frame_time != self.agora:
                tela.force_redraw = True
                return
            # Sem compressão: renpy.screenshot leva mais de 1 s por quadro.
            with open("%s/%s_%04d.png" % (self.pasta, self.prefixo, self.n), "wb") as f:
                f.write(renpy.screenshot_to_bytes(None))
            self.n += 1
            self.agora += self.passo
            self.restante -= 1
            if not self.restante:
                renpy.end_interaction(True)
            tela.force_redraw = True

    if _c25_os.environ.get("RW_CAM25_DEMO"):
        config.label_overrides["start"] = "cam25_demo"

    # O gravador fica fora do store para não ir ao save.
    renpy._cam25_gravador = Cam25Gravador()
    config.periodic_callbacks.append(renpy._cam25_gravador)

default cam25_v = "a"
default cam25_atual = None

label cam25_demo:
    menu:
        "Escolha a câmera"
        "A: estático":
            $ cam25_v = "a"
        "B: zoom 2D atual":
            $ cam25_v = "b"
        "C: 3D Stage sutil":
            $ cam25_v = "c"
        "D: 3D Stage forte":
            $ cam25_v = "d"
        "E: ajuste escolhido":
            $ cam25_v = "e"
        "Encerrar":
            return
    call cam25_cena(cam25_v)
    jump cam25_demo

label cam25_cena(vid):
    $ cam25_atual = cam25_variante(vid)
    $ show_clock = False
    $ inventory_enabled = False
    $ renpy.scene()
    if renpy._cam25_gravador.pasta:
        # Magenta atrás do fundo: qualquer borda vazia aparece na conferência.
        show expression Solid("#ff00ff", xysize=(9000, 6000), xalign=0.5, yalign=0.5) as cam25_borda
    show bg escritorio_interior_tarde
    show developer_requirements neutral at left_zoom
    show developer_ai thinking at right_zoom

    $ renpy._cam25_gravador.fala(18)
    "Fim de tarde no escritório. Emily e Lucas conferem o pedido da cliente."

    $ cam25_demo_foco(cam25_atual, 0.18)
    show developer_requirements enthusiastic
    $ renpy._cam25_gravador.fala(48)
    developer_requirements "A cliente quer receber um aviso antes da consulta. Falta combinar com quanta antecedência."

    $ cam25_demo_foco(cam25_atual, 0.82)
    show developer_ai positive
    $ renpy._cam25_gravador.fala(48)
    developer_ai "Vamos perguntar antes de programar. Um dia antes pode ser cedo ou tarde demais para ela."

    $ cam25_demo_volta(cam25_atual)
    $ renpy._cam25_gravador.fala(27)
    "Os dois anotam a pergunta para a próxima conversa."
    return

# Jump() da tela de teste não passa argumentos; o teste preenche cam25_v.
label cam25_captura:
    call cam25_cena(cam25_v)
    $ renpy._cam25_gravador.termina()
    "Fim da captura."
    return

testsuite camera25d_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 600
            renpy._cam25_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 2
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            renpy._cam25_gravador.termina()
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._cam25_prefs

    testcase variante:
        parameter vid = ["a", "b", "c", "d", "e"]
        python hide:
            pasta = _c25_os.environ["RW_CAM25_DIR"]
            with open(pasta + "/variantes.json", "w", encoding="utf-8") as f:
                _c25_json.dump(CAM25_VARIANTES, f, ensure_ascii=False)
        if eval vid in _c25_os.environ.get("RW_CAM25_VARIANTES", "abcde"):
            $ renpy._cam25_gravador.inicia(_c25_os.environ["RW_CAM25_DIR"], vid)
            $ cam25_v = vid
            run Jump("cam25_captura")
            pause until "Fim da captura."
