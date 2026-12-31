# Teste visual optativo. RW_INSPECAO_DIR recebe os quadros se estiver definido.
init python:
    def ladeira_registra(nome):
        import os
        pasta = os.environ.get("RW_INSPECAO_DIR")
        dados = renpy.screenshot_to_bytes(None)
        if nome == "chegada":
            renpy._ladeira_inicial = dados
        if nome == "volta":
            renpy._ladeira_voltou = dados == renpy._ladeira_inicial
        if nome == "pulo":
            renpy._ladeira_pulou = dados == renpy._ladeira_inicial
        if pasta:
            with open(os.path.join(pasta, "quadro-" + nome + ".png"), "wb") as f:
                f.write(dados)

    def ladeira_mede(inicio):
        # O SDK guarda os tempos dos últimos cinco segundos de desenho.
        amostras = [t for t in renpy.display.interface.frame_times if t > inicio]
        if len(amostras) > 1 and amostras[-1] > amostras[0]:
            duracao = amostras[-1] - amostras[0]
            fps = (len(amostras) - 1) / duracao
            print("Vista da Ladeira: %d quadros em %.2f s (%.1f fps)" % (len(amostras), duracao, fps), flush=True)

label ladeira_prova_planos:
    $ quick_menu = False
    $ show_clock = False
    $ inventory_enabled = False
    window hide
    scene bg ladeira_b2
    pause 0.5
    $ ladeira_registra("chegada")
    $ cam25_foco(0.63, 0.28, 1.21, t=0, prof=0.0, desfoque=0.0)
    pause 0.5
    $ ladeira_registra("pipa")
    $ cam25_sai(1.2)
    pause 0.55
    $ ladeira_registra("descida")
    pause 1.0
    $ ladeira_registra("volta")
    $ cam25_foco(0.63, 0.28, 1.21, t=2.0, prof=0.0, desfoque=0.0)
    pause 0.2
    $ config.skipping = "fast"
    $ cam25_sai(0)
    $ renpy.stop_skipping()
    pause 0.5
    $ ladeira_registra("pulo")
    scene expression ladeira_janela("_dourada", aceno=True) as bg
    pause 0.9
    $ ladeira_registra("aceno")
    scene expression ladeira_rente("_dourada", cair=True) as bg
    pause 0.8
    $ ladeira_registra("rente")
    scene expression ladeira_rente("", pingo=True) as bg
    pause 0.8
    $ ladeira_registra("orelha")
    scene expression ladeira_laje("_dourada", aponta="samuel") as bg
    pause 0.65
    $ ladeira_registra("laje")
    $ cam25_foco(0.45, 0.49, 1.09, t=0, prof=0.0, desfoque=0.0)
    pause 0.5
    $ ladeira_registra("torre")
    $ renpy.maximum_framerate(None)
    $ renpy._ladeira_inicio = renpy.display.interface.frame_times[-1]
    $ cam25_foco(0.51, 0.49, 1.09, t=2.0, prof=0.0, desfoque=0.0)
    pause 0.9
    $ ladeira_registra("meio")
    pause 1.2
    $ ladeira_mede(renpy._ladeira_inicio)
    $ ladeira_registra("baia")
    $ cam25_sai(0)
    scene expression ladeira_laje("", aponta="yasmin", curva=True) as bg
    pause 0.5
    $ ladeira_registra("dupla")
    $ cam25_foco(0.86, 0.73, 1.72, t=0.35, prof=0.0, desfoque=0.0)
    pause 0.65
    $ ladeira_registra("curva")
    $ cam25_sai(0)
    scene expression ladeira_quadro(dourada=True, topo=160, fim=True, animar=True, ocultar=("pipa",)) as bg
    $ cam25_foco(0.54, 0.65, 1.14, t=0, prof=0.0, desfoque=0.0)
    pause 0.35
    $ ladeira_registra("final1")
    $ cam25_sai(0.7)
    pause 1.4
    $ ladeira_registra("final2")
    $ persistent.vida_movimento = False
    scene expression ladeira_laje("_dourada", aponta="samuel") as bg
    $ cam25_foco(0.51, 0.49, 1.09, t=1.0, prof=0.0, desfoque=0.0)
    pause 0.4
    $ ladeira_registra("parado")
    $ persistent.texto_maior = True
    "Tá vendo aquele rabo azul na antena? É minha. Era."
    scene expression ladeira_quadro(dourada=True, topo=160, fim=True, animar=True, ocultar=("pipa",)) as bg
    pause 0.4
    $ ladeira_registra("fim-parado")
    "Fim da prova da Ladeira."
    return

testsuite prova_ladeira:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._ladeira_test = (ts._test.timeout, ts._test.maximum_framerate)
            ts._test.timeout = 120
            ts._test.maximum_framerate = False
            renpy._ladeira_prefs = (persistent.vida_movimento, persistent.texto_maior, _preferences.transitions, _preferences.text_cps)
            persistent.vida_movimento = True
            _preferences.transitions = 2
            _preferences.text_cps = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout, ts._test.maximum_framerate = renpy._ladeira_test
        $ persistent.vida_movimento, persistent.texto_maior, _preferences.transitions, _preferences.text_cps = renpy._ladeira_prefs
        $ renpy._ladeira_inicial = None

    testcase quadros:
        run Jump("ladeira_prova_planos")
        pause until "Tá vendo aquele rabo azul na antena? É minha. Era."
        pause 0.5
        $ ladeira_registra("maior")
        advance until "Fim da prova da Ladeira."
        assert eval renpy._ladeira_voltou and renpy._ladeira_pulou and not store.cam_ativo
