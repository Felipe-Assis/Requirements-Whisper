# Teste de rostos vivos (Emily, pose neutral) e cenário em camadas. Fora do build.
#   python tools/camadas/capturar.py          # captura tudo de novo
#   python tools/camadas/capturar.py --demo   # abre o jogo; "Iniciar" leva à demonstração
# Peças geradas por tools/camadas/recortar.py. Usa a câmera E e o gravador de
# camera25d_demo.rpy.

# Fecha os olhos por um instante. Pausa fixa para a captura ser repetível; numa
# cena de verdade, sortear com choice.
image camadas_olhos:
    Null(145, 62)
    pause 1.5
    "tests/camadas_img/olhos.png"
    pause 0.13
    repeat

# A pose neutral já tem a boca aberta: falar é alternar com a boca fechada.
image camadas_boca:
    "tests/camadas_img/boca.png"
    pause 0.14
    Null(70, 44)
    pause 0.17
    "tests/camadas_img/boca.png"
    pause 0.09
    Null(70, 44)
    pause 0.12
    repeat

image developer_requirements viva = Composite((1024, 1536),
    (0, 0), "images/characters/developer_requirements/neutral.png",
    (500, 190), "camadas_olhos")
image developer_requirements falando = Composite((1024, 1536),
    (0, 0), "images/characters/developer_requirements/neutral.png",
    (500, 190), "camadas_olhos",
    (548, 262), "camadas_boca")

image bg camadas_fundo = bg_cobrir("tests/camadas_img/fundo.webp")
image camadas_cadeiras = bg_cobrir("tests/camadas_img/frente.png")
image camadas_planta = "tests/camadas_img/planta.png"

# Mais perto que os personagens (z = 0). zzoom mantém o tamanho com a câmera parada.
transform camadas_perto(p, b, t):
    subpixel True
    xalign 0.5 yalign 0.5
    zpos p zzoom True
    ease t blur b

transform camadas_volta(t):
    subpixel True
    xalign 0.5 yalign 0.5
    ease t blur 0.0
    zpos 0.0 zzoom False

init python:
    import os as _cmd_os

    CAMADAS_VARIANTES = [
        dict(id="a", nome="Referência: só a câmera E", rostos=False, frente=None, perto=0.0, desfoque=0.0),
        dict(id="b", nome="Rostos vivos", rostos=True, frente=None, perto=0.0, desfoque=0.0),
        dict(id="c", nome="Camadas: cadeiras", rostos=False, frente="cadeiras", perto=150.0, desfoque=0.0),
        dict(id="d", nome="Camadas: planta", rostos=False, frente="planta", perto=250.0, desfoque=3.0),
        dict(id="e", nome="Planta + rostos", rostos=True, frente="planta", perto=250.0, desfoque=3.0),
    ]

    def camadas_foco(v, x):
        cam25_foco(x, z=1.10, t=1.4, prof=1200.0, desfoque=2.0)
        if v["frente"]:
            renpy.show("camadas_" + v["frente"], at_list=[camadas_perto(v["perto"], v["desfoque"], 1.4)])

    def camadas_sai(v):
        cam25_sai()
        if v["frente"]:
            renpy.show("camadas_" + v["frente"], at_list=[camadas_volta(1.0)])

    if _cmd_os.environ.get("RW_CAMADAS_DEMO"):
        config.label_overrides["start"] = "camadas_demo"

default camadas_v = "a"
default camadas_atual = None

label camadas_demo:
    menu:
        "Escolha a variante"
        "A: só a câmera E":
            $ camadas_v = "a"
        "B: rostos vivos":
            $ camadas_v = "b"
        "C: cadeiras em camada":
            $ camadas_v = "c"
        "D: planta em camada":
            $ camadas_v = "d"
        "E: planta + rostos":
            $ camadas_v = "e"
        "Encerrar":
            return
    call camadas_cena(camadas_v)
    jump camadas_demo

label camadas_cena(vid):
    $ camadas_atual = next(v for v in CAMADAS_VARIANTES if v["id"] == vid)
    $ show_clock = False
    $ inventory_enabled = False
    $ renpy.scene()
    if renpy._cam25_gravador.pasta:
        show expression Solid("#ff00ff", xysize=(9000, 6000), xalign=0.5, yalign=0.5) as cam25_borda
    if camadas_atual["frente"] == "cadeiras":
        show bg camadas_fundo
    else:
        show bg escritorio_interior_tarde
    if camadas_atual["rostos"]:
        show developer_requirements viva at left_zoom
    else:
        show developer_requirements neutral at left_zoom
    show developer_ai thinking at right_zoom
    if camadas_atual["frente"] == "cadeiras":
        show camadas_cadeiras zorder 10
    elif camadas_atual["frente"] == "planta":
        show camadas_planta zorder 10

    # Câmera parada: piscar e, depois, falar. O recorte do rosto sai daqui.
    $ renpy._cam25_gravador.fala(36)
    "Fim de tarde no escritório. Emily e Lucas conferem o pedido da cliente."

    if camadas_atual["rostos"]:
        show developer_requirements falando
    $ renpy._cam25_gravador.fala(30)
    developer_requirements "Anotei o que a cliente pediu."

    $ camadas_foco(camadas_atual, 0.18)
    if camadas_atual["rostos"]:
        show developer_requirements falando
    $ renpy._cam25_gravador.fala(48)
    developer_requirements "A cliente quer receber um aviso antes da consulta. Falta combinar com quanta antecedência."

    $ camadas_foco(camadas_atual, 0.82)
    if camadas_atual["rostos"]:
        show developer_requirements viva
    show developer_ai positive
    $ renpy._cam25_gravador.fala(48)
    developer_ai "Vamos perguntar antes de programar. Um dia antes pode ser cedo ou tarde demais para ela."

    $ camadas_sai(camadas_atual)
    $ renpy._cam25_gravador.fala(27)
    "Os dois anotam a pergunta para a próxima conversa."

    # Sem a caixa de fala, para o primeiro plano aparecer por inteiro.
    window hide
    $ camadas_foco(camadas_atual, 0.18)
    $ renpy._cam25_gravador.fala(36)
    pause
    $ camadas_foco(camadas_atual, 0.82)
    $ renpy._cam25_gravador.fala(36)
    pause
    $ camadas_sai(camadas_atual)
    $ renpy._cam25_gravador.fala(24)
    pause
    return

# A janela abre na frente: sem isto, um clique ou tecla avança a fala no meio
# da gravação e encurta a captura.
screen camadas_trava():
    zorder 500
    for tecla in ["dismiss", "rollback", "rollforward", "game_menu", "skip", "toggle_skip", "hide_windows"]:
        key tecla action NullAction()

label camadas_captura:
    show screen camadas_trava
    call camadas_cena(camadas_v)
    $ renpy._cam25_gravador.termina()
    hide screen camadas_trava
    "Fim da captura."
    return

testsuite camadas_capturas:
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
        $ renpy._cam25_gravador.inicia(_cmd_os.environ["RW_CAM25_DIR"], vid)
        $ camadas_v = vid
        run Jump("camadas_captura")
        pause until "Fim da captura."
