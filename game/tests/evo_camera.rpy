init python:
    def evo_camera_cap(nome):
        import os
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            renpy.screenshot(os.path.join(pasta, nome + ".png"))

    def evo_camera_encher():
        quadro = renpy.get_screen_variable("imagem", screen="foto_visor")
        for i in range(FOTO_LIMITE):
            foto = foto_revelar(quadro, foto_quadro(1.5, False, i / FOTO_LIMITE, .5), False, "normal", {})
            assert fotos_minhas.guardar(foto)
        assert not fotos_minhas.guardar(foto)
        assert len(set([f["img"] for f in fotos_minhas.fotos])) == FOTO_LIMITE

    def evo_camera_medir():
        import time, os
        from renpy.loadsave import location
        inicio = time.perf_counter()
        renpy.save("evo_camera_cheio")
        tempo = time.perf_counter() - inicio
        tamanho = os.path.getsize(location.newest("evo_camera_cheio").filename("evo_camera_cheio"))
        assert len(renpy.get_save_data("evo_camera_cheio")["fotos_minhas"].fotos) == FOTO_LIMITE
        print("C14: %d fotos, %d bytes, %.3f s" % (FOTO_LIMITE, tamanho, tempo))

label evo_camera_palco:
    $ cg_retirar(animar=False)
    scene bg favor_orla_tarde
    show expression joice_sprite("positive") as joice at center_zoom
    $ cam25_foco(0.5, 0.3, 1.12, t=0)
    "Chegamos à orla."
    "O banco está livre."
    "Dá para ver o morro."
    "A luz mudou."
    "Hora de voltar."
    return

testsuite evo_camera:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ renpy._foto_prefs = (_preferences.text_cps, persistent.vida_movimento, persistent.texto_maior)
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ _preferences.text_cps = 0
        run Start()
        pause until screen "say"
        run Jump("evo_camera_palco")
        advance until "A luz mudou."

    after testcase:
        $ _preferences.text_cps, persistent.vida_movimento, persistent.texto_maior = renpy._foto_prefs

    testcase entrada:
        assert eval renpy.has_screen("app_fotos") and callable(abrir_camera)
        assert eval not fotos_minhas.fotos
        $ evo_camera_cap("1-cena")
        $ anterior = (quick_menu, show_clock, inventory_enabled)
        run Function(foto_abrir)
        pause until screen "foto_visor"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval anterior == (quick_menu, show_clock, inventory_enabled)

    testcase salvar_voltar_e_recomecar:
        run Function(foto_abrir)
        pause until screen "foto_visor"
        keysym "K_EQUALS"
        keysym "K_f"
        pause 0.2
        $ evo_camera_cap("2-visor")
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        click "O morro torto"
        pause 0.2
        $ evo_camera_cap("3-legenda")
        click "Guardar"
        pause until "A luz mudou."
        assert eval len(fotos_minhas.fotos) == 1
        assert eval fotos_minhas.fotos[0]["legenda"] == "O morro torto"
        assert eval fotos_minhas.fotos[0]["filtro"] == "pb" and "joice" in fotos_minhas.fotos[0]["rosto"]
        assert eval cam_ativo and cam25_camera
        run FileSave("evo_camera", confirm=False)
        run Rollback()
        pause until "Dá para ver o morro."
        run Rollback()
        pause until "O banco está livre."
        assert eval len(fotos_minhas.fotos) == 1
        advance until "A luz mudou."
        $ fotos_minhas.apagar(0)
        run FileLoad("evo_camera", confirm=False)
        pause until "A luz mudou."
        assert eval len(fotos_minhas.fotos) == 1
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval not fotos_minhas.fotos

    testcase limite:
        run Function(foto_abrir)
        pause until screen "foto_visor"
        $ evo_camera_encher()
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        $ evo_camera_medir()
        run Function(foto_abrir)
        pause until screen "foto_visor"
        keysym "K_v"
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        click "Guardar"
        pause until screen "foto_album"
        assert eval renpy.get_screen_variable("trocar", screen="foto_album")
        $ evo_camera_cap("trocar")
        click id "foto_trocar_0"
        click "Substituir"
        pause until "A luz mudou."
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE
        assert eval fotos_minhas.fotos[-1]["legenda"] == "" and fotos_minhas.fotos[-1]["vertical"]
        run Function(foto_abrir)
        pause until screen "foto_visor"
        click id "foto_album"
        pause until screen "foto_album"
        pause 0.2
        $ evo_camera_cap("4-album")
        click id "foto_0"
        click "Apagar"
        click "Cancelar"
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE
        click "Apagar"
        click "Apagar foto"
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE - 1

    testcase bloqueios:
        $ renpy.scene()
        $ renpy.show("bg escritorio_medica")
        assert eval foto_bloqueio() == "ficha"
        run Function(foto_abrir)
        pause until "Aqui não, por favor."
        pause 0.2
        $ evo_camera_cap("6-limite")
        advance until screen "foto_limite"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        run Function(foto_abrir)
        pause until screen "foto_limite"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval not fotos_minhas.fotos and len(fotos_minhas.avisos) == 1
        $ renpy.scene()
        $ renpy.show("bg favor_orla_tarde")
        $ renpy.show("tela_sgc", what=Solid("#000"))
        assert eval foto_bloqueio() == "restrita"
        $ renpy.hide("tela_sgc")
        assert eval not foto_bloqueio()

    testcase leitor:
        parameter codigo = ["pingo", "fixo", "rede"]
        $ foto_codigo = codigo
        run Function(foto_abrir)
        pause until screen "foto_visor"
        click "Ler código"
        pause until screen "foto_leitor"
        assert eval renpy.get_screen_variable("aberto", screen="foto_leitor") == False
        click "Abrir"
        assert eval renpy.get_screen_variable("aberto", screen="foto_leitor")
        keysym "K_ESCAPE"
        pause until screen "foto_visor"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval not fotos_minhas.fotos

    testcase app:
        $ persistent.texto_maior = True
        $ persistent.vida_movimento = False
        run Show("app_fotos")
        pause until screen "app_fotos"
        click "Abrir a câmera"
        pause until screen "foto_visor"
        pause 0.2
        $ evo_camera_cap("visor-maior")
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        run Function(renpy.set_screen_variable, "legenda", "{size=120}[player_name]" + "W"*30, screen="foto_legenda")
        click "Guardar"
        pause until screen "app_fotos"
        assert eval len(fotos_minhas.fotos[0]["legenda"]) == 40
        pause 0.2
        $ evo_camera_cap("7-fotos")
        click id "foto_0"
        click "Mostrar a Joice"
        advance until "Eu tava rindo"
        pause 0.2
        $ evo_camera_cap("5-mostrar")
        advance until screen "choice"
        click "Quer que eu te mande?"
        advance until screen "app_fotos"
        assert eval not foto_destinos(fotos_minhas.fotos[0])
        click "Noite fria"
        assert eval fotos_minhas.fotos[0]["filtro"] == "noite"
        click "Papel de parede"
        assert eval foto_papel() is not None
        click "Voltar"
        click "Cenas"
        assert eval "t1" in cg_vistas
        click id "cena_t1"
        pause until screen "foto_cena"

    testcase rostos:
        parameter ator = ["developer_coding", "st_mobile", "npc_roommate", "co_dev"]
        $ renpy.show(ator + " neutral", at_list=[center_zoom])
        $ rostos = foto_rostos()
        assert eval ator in rostos
        $ f = foto_revelar(renpy.screenshot_to_bytes((960,540)), (0,0,960,540), False, "pb", rostos)
        $ fotos_minhas.guardar(f)
        assert eval ator in foto_destinos(f)
        $ renpy.hide(ator)
        assert eval ator not in foto_destinos(f)

    testcase ilustracao:
        $ cg_mostrar("s4")
        assert eval cg_ativa == "s4"
        run Function(foto_abrir)
        pause until screen "foto_visor"
        assert eval not foto_rostos()
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        click "Guardar"
        pause until "A luz mudou."
        assert eval cg_ativa == "s4" and not fotos_minhas.fotos[0]["tags"]
