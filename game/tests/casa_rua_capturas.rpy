# Fotos do quarto da abertura e da avenida à noite, antes e depois dos planos
# separados. Usa ev_foto e RW_EV_ANTES de evolucao25d_capturas.rpy. Fora do build.
#   python tools/evolucao25d/capturar.py <pasta> --casa-rua
init 902 python:
    if _ev_os.environ.get("RW_EV_ANTES"):
        renpy.image("bg quarto_manha", bg_cobrir("images/evolucao/quarto/quarto_manha_base.png", largura=1672, altura=941))
        renpy.image("bg transito_noite", bg_cobrir("images/bg/transito_noite.png"))
        QUARTO_OBJETOS["notebook"].update(tamanho=(210, 39), pos=(1574, 558))
        QUARTO_OBJETOS["celular"].update(arquivo="images/evolucao/quarto/celular_manha.png", recorte=(84, 216, 2012, 386), tamanho=(95, 18), pos=(225, 652))
        del NOTEBOOK_ANCORAS["bg quarto_manha"]

label rw_casa_rua_mural:
    scene bg quarto_manha
    "Mural com lembranças."
    return

testsuite casa_rua_capturas:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 120
            renpy._ev_prefs = (persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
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
            persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._ev_prefs

    testcase quarto:
        advance until "Você olha ao redor do quarto"
        pause 4.0
        $ ev_foto("quarto-1-abertura")
        advance until screen "quarto_objetos"
        pause 0.6
        $ ev_foto("quarto-2-notebook")
        click id "quarto_pegar"
        advance until "Em cima do criado-mudo"
        pause 0.6
        $ ev_foto("quarto-3-celular-fala")
        advance until screen "quarto_objetos"
        pause 0.6
        $ ev_foto("quarto-4-celular")
        click id "quarto_pegar"
        advance until "Você liga o notebook"
        pause 0.6
        advance until screen "curriculo_inicial"
        $ renpy.hide_screen("curriculo_inicial")
        run Jump("rw_casa_rua_mesa")
        pause until "Notebook na mesa."
        pause 3.6
        $ ev_foto("quarto-5-mesa")
        advance until "Câmera na mesa."
        pause 3.6
        $ ev_foto("quarto-6-camera")
        advance until "Câmera de volta."
        pause 1.6
        $ ev_foto("quarto-7-volta")
        advance until "Mochila à mostra."
        pause 0.6
        $ ev_foto("quarto-7b-mochila")

    testcase mural:
        # Objetos deixados no quarto e foto de outra partida, no ângulo novo.
        $ chosen_job = "saude"
        python hide:
            for fid, item in (("foto_joice", "foto_joice_bilhete"), ("varal_chuva", "varal_impressao"), ("portfolio", "nara_zine")):
                favor_iniciar(fid)
                favor_entregar(fid, item)
            favor_escolher("foto_joice", "destino_presente", "quarto")
            favor_escolher("varal_chuva", "destino_impressao", "quarto")
            favor_item_destino("nara_zine", "quarto")
            renpy._ev_foto_mural = persistent.rw_mural_foto
            persistent.rw_mural_foto = {"rota": "saude", "cg": "s1"}
        run Hide("favor_aceito_aviso")
        run Jump("rw_casa_rua_mural")
        pause until "Mural com lembranças."
        $ renpy.show_screen("quarto_ambiente")
        pause 4.0
        $ ev_foto("quarto-8-mural")
        $ persistent.rw_mural_foto = renpy._ev_foto_mural

    testcase rua:
        $ chosen_job = "saude"
        $ renpy.show_screen("top_right_clock")
        run Jump("rw_casa_rua_onibus")
        pause until "O dia chega ao fim"
        pause 0.4
        $ ev_foto("rua-1-chegada")
        pause 8.5
        $ ev_foto("rua-2-camera")
        advance until "Fim do trajeto."
        pause 1.6
        $ ev_foto("rua-3-parada")

label rw_casa_rua_mesa:
    scene bg quarto_manha
    show item notebook_aberto as notebook at notebook_na_mesa
    "Notebook na mesa."
    hide notebook
    $ cam25_foco(0.75, 0.38, z=1.16, t=3.0, desfoque=0.0)
    "Câmera na mesa."
    $ cam25_sai()
    "Câmera de volta."
    show item mochila as mochila at objeto_detalhe
    "Mochila à mostra."
    return

label rw_casa_rua_onibus:
    $ set_time(18, 50)
    scene bg transito_noite
    with dissolve
    $ cam25_foco(0.54, 0.4, z=1.10, t=8.0, desfoque=0.0)
    "{i}O dia chega ao fim e, depois de um longo expediente, você embarca no ônibus para casa.{/i}"
    $ cam25_sai()
    "Fim do trajeto."
    return
