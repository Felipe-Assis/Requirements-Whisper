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
        assert all(f["img"].startswith(b"\xff\xd8") for f in fotos_minhas.fotos)
        assert len(set([f["img"] for f in fotos_minhas.fotos])) == FOTO_LIMITE

    def evo_camera_dimensoes(foto):
        import io
        import renpy.pygame as pg
        nome = "foto.png" if foto["img"].startswith(b"\x89PNG") else "foto.jpg"
        return pg.image.load(io.BytesIO(foto["img"]), nome).get_size()

    def evo_camera_com_escolhas():
        # A câmera entra em outro contexto. O menu no overlay pode reaparecer
        # na interação que fotografa a cena, mesmo sem a tela choice original.
        def escolhas():
            ui.menu([("Ficar", 1), ("Voltar", 2)])
        janela = store._window
        mostrar = _preferences.show_empty_window
        try:
            store._window = _preferences.show_empty_window = True
            config.overlay_functions.append(escolhas)
            foto_abrir()
        finally:
            config.overlay_functions.remove(escolhas)
            store._window = janela
            _preferences.show_empty_window = mostrar

    def evo_camera_falha(etapa, imagem):
        import os, tempfile
        import renpy.pygame as pg
        def falhar(*args, **kwargs):
            if etapa in ("meio", "truncado"):
                with open(args[1], "wb") as f:
                    f.write(b"\xff\xd8meio")
            if etapa not in ("vazio", "truncado"):
                raise OSError("falha simulada")
        modulo, nome = {"criar": (tempfile, "mkstemp"), "apagar": (os, "remove")}.get(etapa, (pg.image, "save"))
        original = getattr(modulo, nome)
        try:
            setattr(modulo, nome, falhar)
            return foto_revelar(imagem, (0,0,1280,720), False, "normal", {})
        finally:
            setattr(modulo, nome, original)

    def evo_camera_temporarios():
        import os
        return set(n for n in os.listdir(config.savedir) if n.endswith(".jpg"))

    def evo_camera_sem_jpeg():
        import os, tempfile
        original = tempfile.mkstemp
        def simular(*args, **kwargs):
            if kwargs.get("prefix") == "rw_camera_":
                raise PermissionError("pasta sem permissão (simulado)")
            return original(*args, **kwargs)
        with tempfile.NamedTemporaryFile(dir=config.savedir, prefix="rw_camera_outro-", suffix=".jpg", delete=False) as arquivo:
            caminho = arquivo.name
        try:
            tempfile.mkstemp = simular
            foto_abrir()
            assert os.path.exists(caminho)
        finally:
            tempfile.mkstemp = original
            if os.path.exists(caminho):
                os.remove(caminho)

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
    $ item_celular = True
    show screen inventory_button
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

label evo_camera_ilustracao:
    $ cg_mostrar("s4")
    "A luz mudou."
    "Hora de voltar."
    return

label evo_camera_tempo_livre:
    # co_02_ciclo_legado mantém a caixa de fala aberta na semana 1.
    $ chosen_job = "corporativo"
    window show
    "Fim da cena."
    call im_intermissao(1) from _evo_camera_tempo_livre
    return

screen evo_camera_fundo_claro():
    zorder 99
    add Solid("#ffffff")

testsuite evo_camera:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            # As telas da câmera interagem na mesma linha de roteiro.
            ts._test.timeout = 20
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ renpy._foto_prefs = (_preferences.text_cps, persistent.vida_movimento, persistent.texto_maior, persistent.im_pular, config.variants)
        $ persistent.vida_movimento = True
        $ persistent.texto_maior = False
        $ _preferences.text_cps = 0
        run Start()
        pause until screen "say"
        $ evo_fotos_conhecer()
        run Jump("evo_camera_palco")
        advance until "A luz mudou."

    after testcase:
        $ _preferences.text_cps, persistent.vida_movimento, persistent.texto_maior, persistent.im_pular, config.variants = renpy._foto_prefs

    testcase foto_sem_caixa_nem_escolhas:
        $ persistent.vida_movimento = False
        $ renpy.hide("joice")
        $ _window = False
        pause 0.3
        assert screen "say"
        keysym "K_c"
        pause until screen "foto_visor"
        $ sem_interface = renpy.get_screen_variable("imagem", screen="foto_visor")
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        run Function(evo_camera_com_escolhas)
        pause until screen "foto_visor"
        $ com_interface = renpy.get_screen_variable("imagem", screen="foto_visor")
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval com_interface == sem_interface

    testcase caixa_aberta:
        $ persistent.im_pular = False
        run Jump("evo_camera_tempo_livre")
        advance until screen "im_abertura_cartao"
        assert eval renpy.get_screen("say") is not None
        keysym "K_c"
        pause 0.3
        assert not screen "foto_visor"
        assert not "Câmera  C"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        keysym "K_c"
        pause 0.3
        assert not screen "foto_visor"
        assert not "Câmera  C"

        run FileSave("mapa_camera", confirm=False)
        run Rollback()
        pause until not screen "im_mapa"
        assert not screen "foto_visor"
        run FileLoad("mapa_camera", confirm=False)
        pause until screen "im_mapa"
        $ renpy._foto_pula = _preferences.skip_unseen
        $ _preferences.skip_unseen = True
        run Skip()
        pause 0.3
        $ _preferences.skip_unseen = renpy._foto_pula
        assert screen "im_mapa"
        keysym "K_c"
        pause 0.3
        assert not screen "foto_visor"
        assert not "Câmera  C"
        run Rollback()
        pause until not screen "im_mapa"
        advance until screen "im_mapa"
        assert not screen "foto_visor"
        $ renpy.unlink_save("mapa_camera")

    testcase motivo_no_celular:
        $ config.variants = ["touch", "small"] + config.variants
        $ persistent.texto_maior = True
        $ foto_restricao = "ficha"
        run Show("quick_menu")
        run Show("evo_camera_fundo_claro")
        pause until "Câmera desligada. Tem ficha de paciente aqui."
        assert "Menu"
        pause 0.3
        $ evo_camera_cap("motivo-toque")
        python hide:
            import io
            import renpy.pygame as pg
            tela = pg.image.load(io.BytesIO(renpy.screenshot_to_bytes((960, 540))), "barra.png")
            assert max(tuple(tela.get_at((10, 530)))[:3]) < 80

    testcase telas_tempo_livre:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter tela = ["im_abertura_cartao", "im_mapa", "im_interior", "im_deslocamento", "im_transicao", "cenario_endereco", "im_resumo", "agenda_virada", "agenda_semanal", "im_noite_escolha", "im_parada", "im_indicador_dia"]
        $ chosen_job = rota
        $ im_iniciar(2)
        $ trajeto = im_deslocamento_casa_info()
        python:
            argumentos = {
                "im_deslocamento": (2, trajeto), "im_transicao": (trajeto,),
                "cenario_endereco": ("republica", "República"),
                "im_noite_escolha": (2, "terca"), "im_parada": (2, []),
                "im_indicador_dia": ("segunda", 3),
            }.get(tela, (2,))
        assert eval foto_disponivel()
        run Show(tela, None, *argumentos)
        pause until eval renpy.get_screen(tela) is not None
        assert eval renpy.get_screen("say") is not None
        assert not eval foto_disponivel()
        assert not "Câmera  C"
        run Hide(tela)
        assert eval foto_disponivel()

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

    testcase salvar_durante:
        parameter ponto = ["visor", "legenda", "recusa", "retorno", "album", "troca", "leitor"]
        assert eval quick_menu and show_clock and inventory_enabled
        $ renpy.retain_after_load()
        if eval ponto == "recusa":
            $ renpy.show("bg escritorio_medica")
            $ renpy.show("doutora_1 neutral", at_list=[center_zoom])
            run Function(foto_abrir)
            pause until "Aqui não, por favor."
        elif eval ponto == "retorno":
            $ fotos_minhas.guardar(foto_revelar(renpy.screenshot_to_bytes((1280,720)), (0,0,1280,720), False, "normal", foto_rostos()))
            run Function(foto_mostrar, 0, "joice")
            pause until "Você mostra a foto"
        else:
            $ foto_codigo = "pingo"
            run Function(foto_abrir)
            pause until screen "foto_visor"
            if eval ponto == "album":
                $ quadro = renpy.get_screen_variable("imagem", screen="foto_visor")
                $ fotos_minhas.guardar(foto_revelar(quadro, (0,0,1280,720), False, "normal", {}))
                keysym "K_a"
                pause until screen "foto_album"
            elif eval ponto == "leitor":
                keysym "K_l"
                pause until screen "foto_leitor"
            elif eval ponto == "troca":
                $ evo_camera_encher()
                keysym "K_RETURN"
                pause until screen "foto_legenda"
                keysym "K_RETURN"
                pause until screen "foto_album"
                click id "foto_trocar_0"
                pause until screen "foto_substituir"
            elif eval ponto == "legenda":
                keysym "K_RETURN"
                pause until screen "foto_legenda"
        $ renpy._foto_sem_barra = not any(renpy.get_screen(t) for t in ("quick_menu", "top_right_clock", "inventory_button"))
        if eval ponto in ("album", "troca", "leitor"):
            pause 0.2
            $ evo_camera_cap("durante-" + ponto)
        $ renpy.save("evo_camera_durante")
        run FileLoad("evo_camera_durante", confirm=False, slot=True)
        pause until "A luz mudou."
        assert eval quick_menu and show_clock and inventory_enabled
        assert eval renpy._foto_sem_barra
        assert screen "quick_menu"
        assert screen "top_right_clock"
        assert screen "inventory_button"
        assert eval len(fotos_minhas.fotos) == (FOTO_LIMITE if ponto == "troca" else int(ponto in ("retorno", "album")))
        $ evo_camera_cap("apos-save-" + ponto)

    testcase gravacao:
        $ quadro = renpy.screenshot_to_bytes((1280,720))
        $ antes = evo_camera_temporarios()
        python:
            for etapa in ("criar", "gravar", "meio", "vazio", "truncado", "criar"):
                f = evo_camera_falha(etapa, quadro)
                assert f["img"].startswith(b"\x89PNG") and evo_camera_dimensoes(f) == (480,270)
                assert fotos_minhas.guardar(f)
        assert eval evo_camera_temporarios() == antes
        $ aceitou = fotos_minhas.guardar(f)
        assert eval len(fotos_minhas.fotos) == 6 and not aceitou
        $ f = evo_camera_falha("apagar", quadro)
        $ aceitou = fotos_minhas.guardar(f)
        assert eval f["img"].startswith(b"\xff\xd8") and aceitou
        assert eval len(evo_camera_temporarios() - antes) == 1
        run Function(evo_camera_sem_jpeg)
        pause until screen "foto_visor"
        keysym "K_RETURN"
        pause 0.4
        $ evo_camera_cap("limite-png")
        $ renpy._foto_aviso = renpy.get_screen("foto_visor")._tts_all(False) if renpy.get_screen("foto_visor") else ""
        if screen "foto_legenda":
            keysym "K_ESCAPE"
            pause until screen "foto_visor"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval "Não deu para guardar esta foto agora." in renpy._foto_aviso
        assert eval evo_camera_temporarios() == antes
        $ fotos_minhas.apagar(0)
        $ aceitou = fotos_minhas.guardar(evo_camera_falha("criar", quadro))
        assert eval aceitou and len(fotos_minhas.fotos) == 7
        $ renpy.save("evo_camera_png")
        run FileLoad("evo_camera_png", confirm=False, slot=True)
        pause until "A luz mudou."
        assert eval len(fotos_minhas.fotos) == 7
        assert eval evo_camera_dimensoes(fotos_minhas.fotos[0]) == (480,270)

    testcase sem_celular:
        $ item_celular = False
        assert eval not foto_disponivel()

    testcase demonstracao:
        run Show("sa_cadastro_demonstracao")
        assert eval not foto_bloqueio()

    testcase ligacao:
        $ rw_audio_story = "encontro_ligacao"
        assert eval foto_bloqueio() == "ligacao"

    testcase sem_interlocutor:
        parameter motivo = ["ficha", "restrita"]
        $ chosen_job = "corporativo"
        $ foto_restricao = motivo
        run Function(foto_abrir)
        pause until screen "foto_limite"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval not fotos_minhas.avisos

    testcase papel_na_mesma_fala:
        $ fotos_minhas.guardar(foto_revelar(renpy.screenshot_to_bytes((1280,720)), (0,0,1280,720), False, "normal", foto_rostos()))
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        click "Posso pôr de papel de parede?"
        advance until "A luz mudou."
        assert eval foto_papel() is not None
        $ renpy.save("evo_papel")
        run FileLoad("evo_papel", confirm=False, slot=True)
        pause until "A luz mudou."
        assert eval foto_papel() is not None

    testcase escape_na_legenda_volta_ao_visor_sem_guardar:
        keysym "K_c"
        pause until screen "foto_visor"
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        type "Orla"
        keysym "K_ESCAPE"
        pause until screen "foto_visor"
        assert eval not fotos_minhas.fotos
        keysym "K_ESCAPE"
        pause until "A luz mudou."

    testcase digitar_legenda:
        parameter mouse = [False, True]
        keysym "K_c"
        pause until screen "foto_visor"
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        if eval mouse:
            click id "foto_sugestao_0"
            move id "foto_sugestao_1"
        else:
            keysym "K_TAB"
        type " em janeiro"
        $ escrita = renpy.get_screen_variable("legenda", screen="foto_legenda")
        assert eval escrita == ("O morro torto em janeiro" if mouse else " em janeiro")
        keysym "K_RETURN"
        pause 0.2
        assert eval fotos_minhas.fotos and fotos_minhas.fotos[0]["legenda"] == escrita

    testcase teclado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ foto_codigo = "pingo"
        run Function(foto_abrir)
        pause until screen "foto_visor"
        pause 0.2
        $ renpy._foto_ajuda = renpy.get_screen("foto_visor")._tts_all(False)
        keysym "K_a"
        pause until screen "foto_album"
        keysym "K_ESCAPE"
        pause until screen "foto_visor"
        keysym "K_l"
        pause until screen "foto_leitor"
        keysym "K_ESCAPE"
        pause until screen "foto_visor"
        keysym "K_v"
        pause 0.2
        $ evo_camera_cap("visor-pe-" + str(maior))
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        if eval maior:
            keysym "K_TAB"
        else:
            keysym "K_DOWN"
        pause 0.2
        $ evo_camera_cap("sugestao-" + str(maior))
        keysym "K_RIGHT"
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        assert eval not fotos_minhas.fotos and renpy.get_screen_variable("legenda", screen="foto_legenda") == "Um banco na sombra"
        keysym "K_DOWN"
        keysym "K_RETURN"
        pause 0.2
        $ evo_camera_cap("legenda-pe-" + str(maior))
        keysym "K_DOWN"
        pause 0.2
        $ evo_camera_cap("sugestao-marcada-" + str(maior))
        keysym "K_UP"
        keysym "K_RETURN"
        pause until "A luz mudou."
        assert eval "A abre Fotos" in renpy._foto_ajuda and "L para Ler código" in renpy._foto_ajuda
        assert eval fotos_minhas.fotos[0]["legenda"] == "O morro torto"
        assert eval evo_camera_dimensoes(fotos_minhas.fotos[0]) == (360, 640)
        run Function(foto_abrir)
        pause until screen "foto_visor"
        keysym "K_a"
        pause until screen "foto_album"
        pause 0.2
        $ evo_camera_cap("album-pe-" + str(maior))
        keysym "K_ESCAPE"
        pause until screen "foto_visor"
        keysym "K_ESCAPE"
        pause until "A luz mudou."

    testcase corpo_sem_rosto:
        $ f = foto_revelar(renpy.screenshot_to_bytes((1280,720)), (500,460,320,180), False, "normal", foto_rostos())
        assert eval "joice" in f["corpo"] and not f["rosto"]
        $ fotos_minhas.guardar(f)
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        assert eval "Cadê a minha cara?" in _history_list[-1].what
        click "Voltar para as fotos"
        pause until "A luz mudou."

    testcase cintura:
        parameter ator = ["st_mobile", "developer_coding", "co_dev"]
        parameter filtro = ["normal", "pb"]
        $ renpy.hide("joice")
        $ renpy.show(ator + " neutral", at_list=[center_zoom])
        run Function(foto_abrir)
        pause until screen "foto_visor"
        $ quadro = renpy.get_screen_variable("imagem", screen="foto_visor")
        $ f = foto_revelar(quadro, (480,400,320,180), False, filtro, foto_rostos())
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval ator in f["corpo"] and not f["rosto"]
        $ fotos_minhas.guardar(f)
        run Function(foto_mostrar, 0, ator)
        if eval ator == "st_mobile":
            advance until screen "choice"
            assert eval "Pô, cadê a minha cara?" in _history_list[-1].what
        elif eval ator == "developer_coding":
            advance until screen "choice"
            assert eval "E a minha cara?" in _history_list[-1].what
        else:
            advance until screen "choice"
            assert eval "Pra crachá essa não serve" in _history_list[-1].what
        pause 0.2
        $ evo_camera_cap(ator + "-" + filtro)
        if eval ator == "st_mobile":
            advance until screen "choice"
            assert not "Quer uma sem acenar?"
            if eval filtro == "pb":
                click "Fica só aqui"
            else:
                click "Mandar para ele"
            advance until "A luz mudou."
            assert eval (ator in fotos_minhas.fotos[0]["enviada_a"]) == (filtro != "pb")
        else:
            click "Voltar para as fotos"
            pause until "A luz mudou."

    testcase davi_sentado:
        $ cam25_corta()
        $ renpy.scene()
        $ renpy.show("bg copa_casarao_mesa")
        $ renpy.show("st_mobile sentado", at_list=[st_lugar("direita")])
        pause 0.3
        $ x, y, w, h = renpy.get_image_bounds("st_mobile")
        $ rosto = foto_rostos()["st_mobile"]
        assert eval .09 < (1.5*rosto[1]-y)/h < .14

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
        assert eval evo_camera_dimensoes(fotos_minhas.fotos[0]) == (640, 360)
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
        $ renpy.show("doutora_1 neutral", at_list=[center_zoom])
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
        if eval codigo == "pingo":
            # Abrir já sumiu. Enter precisa acionar a saída sem navegar até ela.
            keysym "K_RETURN"
        else:
            keysym "K_ESCAPE"
        pause until screen "foto_visor"
        keysym "K_ESCAPE"
        pause until "A luz mudou."
        assert eval not fotos_minhas.fotos

    testcase app:
        $ persistent.texto_maior = True
        $ persistent.vida_movimento = False
        # A abertura só chega à cena t1 depois; aqui ela entra direto na aba Cenas.
        $ cg_vistas.append("t1")
        run Show("app_fotos")
        pause until screen "app_fotos"
        click "Abrir a câmera"
        pause until screen "foto_visor"
        pause 0.2
        assert eval "celular" in rw_audio_screens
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
        advance until screen "choice"
        assert eval "Gostei dessa" in _history_list[-1].what
        pause 0.2
        $ evo_camera_cap("5-mostrar")
        advance until screen "choice"
        click "Quer que eu te mande?"
        advance until screen "app_fotos"
        assert eval not foto_destinos(fotos_minhas.fotos[0])
        assert eval fotos_minhas.fotos[0]["enviada_a"] == ("joice",)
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
        $ f = foto_revelar(renpy.screenshot_to_bytes((1280,720)), (0,0,1280,720), False, "pb", rostos)
        $ fotos_minhas.guardar(f)
        assert eval ator in foto_destinos(f)
        $ renpy.hide(ator)
        assert eval ator not in foto_destinos(f)

    testcase ilustracao:
        run Jump("evo_camera_ilustracao")
        pause until eval cg_ativa == "s4" and renpy.get_screen("say") is not None
        run Function(foto_abrir)
        pause until screen "foto_visor"
        assert eval not foto_rostos()
        keysym "K_RETURN"
        pause until screen "foto_legenda"
        click "Guardar"
        pause until "A luz mudou."
        assert eval cg_ativa == "s4" and not fotos_minhas.fotos[0]["tags"]

label evo_camera_sinal:
    $ vn_emote_mostrar("joice", "exclamacao")
    "Fala com sinal."
    return

testsuite evo_camera_sinal:
    enabled False

    testcase sinal_fora_da_foto:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 20
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ renpy._foto_sinal_prefs = (_preferences.text_cps, persistent.vida_movimento, persistent.vn_emotes)
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = False
        $ persistent.vn_emotes = True
        run Start()
        pause until screen "say"
        run Jump("evo_camera_palco")
        advance until "A luz mudou."
        run Jump("evo_camera_sinal")
        pause until "Fala com sinal."
        pause 0.6
        assert eval len(vn_emote_ativos()) == 1
        screenshot rw_insp.cap("sinal_em_cena", False)
        keysym "K_c"
        pause until screen "foto_visor"
        $ renpy._foto_com = renpy.get_screen_variable("imagem", screen="foto_visor")
        screenshot rw_insp.cap("sinal_visor", False)
        keysym "K_ESCAPE"
        pause until not screen "foto_visor"
        # O sinal volta para a cena, e a foto é a mesma de quem o desligou.
        assert eval len(vn_emote_ativos()) == 1
        $ persistent.vn_emotes = False
        pause 0.3
        keysym "K_c"
        pause until screen "foto_visor"
        assert eval renpy.get_screen_variable("imagem", screen="foto_visor") == renpy._foto_com
        keysym "K_ESCAPE"
        $ _preferences.text_cps, persistent.vida_movimento, persistent.vn_emotes = renpy._foto_sinal_prefs
