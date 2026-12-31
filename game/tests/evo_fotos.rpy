# C14, segunda parte: mostrar a foto a quem não estava e a câmera de verdade em "Uma foto só minha".
init python:
    def evo_fotos_guardar(tags=(), **dados):
        foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), (0, 0, 1280, 720), False, "normal", {})
        assert fotos_minhas.guardar(dict(foto, tags=tuple(tags), rosto=tuple(tags), corpo=tuple(tags), **dados))

    def evo_fotos_por(imagem, *lugar):
        # O teste mostra a pessoa no meio de uma fala: sem isto a tela só redesenha na fala seguinte.
        renpy.show(imagem, at_list=list(lugar))
        renpy.restart_interaction()

    def evo_fotos_foco():
        foco = renpy.display.focus.get_focused()
        return foco._tts_all(False) if foco else ""

    def evo_fotos_falou():
        return _history_list[-1].what if _history_list else ""

    def evo_fotos_amizade():
        return {t: get_friendship_point(t) for t in FOTO_PESSOAS}

    def evo_fotos_lido(tela):
        return renpy.get_screen(tela)._tts_all(False)

    def evo_fotos_pose(pessoa):
        # Parte da equipe da Saúde não tem a pose "neutral"; sem imagem, o motor desenharia uma silhueta.
        poses = ("passeio_neutral",) if pessoa == "joice" else ("neutral", "positive", "serious")
        pose = next(p for p in poses if renpy.has_image((pessoa, p), exact=True))
        return pessoa + " " + pose

    def evo_fotos_mirar(zoom, x, y):
        visor = renpy.get_screen("foto_visor").scope
        visor["zoom_f"], visor["px"], visor["py"] = zoom, x, y
        renpy.restart_interaction()

    evo_fotos_ditas = {}

label evo_fotos_palco:
    $ item_celular = True
    show screen inventory_button
    $ cg_retirar(animar=False)
    scene bg cafe_esquina_tarde
    "Antes."
    "Mais uma."
    "Aqui se tira foto."
    "Depois."
    return

label evo_fotos_favor:
    $ item_celular = evo_fotos_celular
    $ favor_iniciar("foto_joice")
    $ favor_escolher("foto_joice", "local", evo_fotos_local)
    $ favor_escolher("foto_joice", "duracao", 45)
    scene expression ("bg favor_orla_tarde" if evo_fotos_local == "orla" else "bg cafe_esquina_chuva")
    call favor_historia_foto_joice(evo_fotos_etapa) from _evo_fotos_favor
    $ evo_fotos_retorno = _return
    "Fim do favor."
    return

default evo_fotos_local = "orla"
default evo_fotos_etapa = "preparar"
default evo_fotos_celular = True
default evo_fotos_retorno = None

testsuite evo_fotos:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        $ renpy._fotos2_prefs = (_preferences.text_cps, persistent.vida_movimento, persistent.texto_maior, _preferences.transitions, persistent.rw_so_texto)
        $ persistent.rw_so_texto = False
        $ persistent.vida_movimento = False
        $ persistent.texto_maior = False
        $ _preferences.text_cps = 0
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Jump("evo_fotos_palco")
        advance until "Aqui se tira foto."

    after testcase:
        $ _preferences.text_cps, persistent.vida_movimento, persistent.texto_maior, _preferences.transitions, persistent.rw_so_texto = renpy._fotos2_prefs

    testcase cada_pessoa_repara_numa_coisa:
        # Rota, pessoa e quem ela reconhece na foto (None: ninguém). O motor lê a lista antes do Python do jogo.
        parameter (rota, pessoa, amigo) = [
            ("saude", "joice", "npc_roommate"), ("saude", "npc_roommate", "joice"),
            ("saude", "developer_ai", "developer_test"), ("saude", "developer_requirements", "developer_coding"),
            ("saude", "developer_coding", "developer_ai"), ("saude", "developer_management", "developer_quality"),
            ("saude", "developer_quality", "developer_project"), ("saude", "developer_project", "developer_security"),
            ("saude", "developer_security", "developer_management"), ("saude", "developer_test", "developer_requirements"),
            ("startup", "joice", "npc_roommate"), ("startup", "npc_roommate", "joice"),
            ("startup", "st_mentora", "st_ceo"), ("startup", "st_techlead", "st_mobile"), ("startup", "st_mobile", "st_qualidade"),
            ("startup", "st_qualidade", "st_mentora"), ("startup", "st_ceo", "st_techlead"), ("startup", "st_estudante", None),
            ("corporativo", "joice", "npc_roommate"), ("corporativo", "npc_roommate", "joice"),
            ("corporativo", "co_mentora", "co_legado"), ("corporativo", "co_legado", "co_dev"),
            ("corporativo", "co_dev", "co_qualidade"), ("corporativo", "co_qualidade", "co_mentora"),
        ]
        parameter caso = ["outra", "conhecido", "propria"]
        $ chosen_job = rota
        $ evo_fotos_por(evo_fotos_pose(pessoa), center_zoom)
        pause 0.1
        $ evo_fotos_guardar({"outra": (), "conhecido": (amigo,) if amigo else (), "propria": (pessoa,)}[caso])
        $ antes = evo_fotos_amizade()
        run Show("foto_detalhes", indice=0)
        pause until screen "foto_detalhes"
        assert eval foto_destinos(fotos_minhas.fotos[0]) == [pessoa]
        assert expression ("Mostrar a " + AMIGOS_DATA[pessoa]["name"])
        run Function(foto_mostrar, 0, pessoa)
        pause until screen "foto_na_mao"
        advance until screen "choice"
        $ evo_camera_cap("fora-%s-%s-%s" % (rota, pessoa, caso))
        $ fala = evo_fotos_falou()
        assert eval len(renpy.get_screen("choice").scope["items"]) == 2
        assert eval pessoa not in fotos_minhas.fotos[0]["mostrada_a"]
        if eval caso == "conhecido" and amigo and pessoa != "joice":
            assert eval AMIGOS_DATA[amigo]["name"] in fala
        # Ninguém repete a frase de outra pessoa.
        assert eval evo_fotos_ditas.setdefault(fala, pessoa) == pessoa
        # A primeira seta entra por "Voltar para as fotos", no alto; a segunda chega às respostas.
        keysym "K_DOWN"
        keysym "K_DOWN"
        assert eval evo_fotos_foco() and "Voltar" not in evo_fotos_foco()
        keysym "K_RETURN"
        pause until eval _last_say_what != fala and not renpy.get_screen("choice")
        advance until screen "foto_detalhes"
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == (pessoa,)
        assert eval not foto_destinos(fotos_minhas.fotos[0])
        assert eval antes == evo_fotos_amizade()

    testcase recusar_e_mostrar_de_novo:
        $ renpy.show("developer_requirements neutral", at_list=[center_zoom])
        $ evo_fotos_guardar()
        run Function(foto_mostrar, 0, "developer_requirements")
        pause until "Você mostra a foto"
        click "Voltar para as fotos"
        pause until "Aqui se tira foto."
        assert eval not fotos_minhas.fotos[0]["mostrada_a"]
        assert eval foto_destinos(fotos_minhas.fotos[0]) == ["developer_requirements"]
        run Function(foto_mostrar, 0, "developer_requirements")
        advance until screen "choice"
        click "Pergunta, que eu conto"
        advance until "Aqui se tira foto."
        assert eval not foto_destinos(fotos_minhas.fotos[0])

    testcase voltar_depois_de_mandar:
        $ evo_fotos_por("joice passeio_neutral", center_zoom)
        $ evo_fotos_guardar(("joice",))
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        click "Quer que eu te mande?"
        pause until "Quero. E não apaga a sua."
        click "Voltar para as fotos"
        pause until "Aqui se tira foto."
        assert eval not fotos_minhas.fotos[0]["mostrada_a"]
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        click "Quer que eu te mande?"
        advance until "Aqui se tira foto."
        # A mesma foto não chega duas vezes ao Papo.
        assert eval [m["autor"] for m in conversa_mensagens("joice") if m["foto"]] == ["user"]
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == fotos_minhas.fotos[0]["enviada_a"] == ("joice",)

    testcase so_o_texto_e_teclado:
        parameter maior = [False, True]
        $ persistent.rw_so_texto = True
        $ persistent.texto_maior = maior
        $ evo_fotos_por("st_mentora neutral", center_zoom)
        $ chosen_job = "startup"
        pause 0.1
        $ evo_fotos_guardar()
        run Show("foto_detalhes", indice=0)
        pause until screen "foto_detalhes"
        if eval "Mostrar a" not in evo_fotos_foco():
            keysym "K_DOWN"
        if eval "Mostrar a" not in evo_fotos_foco():
            keysym "K_DOWN"
        if eval "Mostrar a" not in evo_fotos_foco():
            keysym "K_DOWN"
        if eval "Mostrar a" not in evo_fotos_foco():
            keysym "K_DOWN"
        if eval "Mostrar a" not in evo_fotos_foco():
            keysym "K_DOWN"
        if eval "Mostrar a" not in evo_fotos_foco():
            keysym "K_DOWN"
        assert eval "Mostrar a Tainá" in evo_fotos_foco()
        keysym "K_RETURN"
        pause until "Você mostra a foto"
        keysym "K_RETURN"
        pause until "Me conta em uma frase"
        pause 0.2
        $ evo_camera_cap("so-o-texto-" + str(maior))
        advance until screen "choice"
        keysym "K_DOWN"
        keysym "K_DOWN"
        assert eval evo_fotos_foco() and "Voltar" not in evo_fotos_foco()
        keysym "K_RETURN"
        advance until screen "foto_detalhes"
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == ("st_mentora",)

    testcase salvar_no_meio_e_voltar_a_fala:
        $ renpy.show("co_legado neutral", at_list=[center_zoom])
        $ chosen_job = "corporativo"
        $ evo_fotos_guardar()
        $ renpy.retain_after_load()
        run Function(foto_mostrar, 0, "co_legado")
        advance until screen "choice"
        $ renpy.save("evo_fotos_meio")
        run FileLoad("evo_fotos_meio", confirm=False, slot=True)
        pause until "Aqui se tira foto."
        assert eval renpy.get_screen("foto_na_mao") is None
        assert eval len(fotos_minhas.fotos) == 1 and not fotos_minhas.fotos[0]["mostrada_a"]
        # O save volta ao começo da fala, antes de o teste pôr a pessoa em cena.
        $ renpy.show("co_legado neutral", at_list=[center_zoom])
        $ chosen_job = "corporativo"
        run Function(foto_mostrar, 0, "co_legado")
        advance until screen "choice"
        click "A data vai junto"
        advance until "Aqui se tira foto."
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == ("co_legado",)
        run Rollback()
        pause until "Mais uma."
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == ("co_legado",)
        advance until "Aqui se tira foto."
        assert eval len(fotos_minhas.fotos) == 1

    testcase retrato_de_mensagem_nao_esta_na_cena:
        $ renpy.show("npc_roommate portrait", at_list=[retrato_remoto])
        $ evo_fotos_guardar()
        assert eval not foto_destinos(fotos_minhas.fotos[0])
        assert eval "npc_roommate" not in foto_rostos()

    testcase almoco_com_oito_pessoas:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        python:
            for i, pessoa in enumerate(DEVELOPERS):
                evo_fotos_por(evo_fotos_pose(pessoa), g1_pe(180 + i*220, .5))
        pause 0.2
        $ evo_fotos_guardar(legenda="Pra lembrar de hoje")
        pause 0.2
        assert eval len(foto_rostos()) == 8
        run Show("foto_detalhes", indice=0)
        pause until screen "foto_detalhes"
        pause 0.2
        $ evo_camera_cap("oito-pessoas-" + str(maior))
        # O botão de cada pessoa existe, cabe na tela e recebe o foco do teclado.
        python hide:
            from renpy.test.testfocus import find_focus
            for p in DEVELOPERS:
                f = find_focus("Mostrar a " + AMIGOS_DATA[p]["name"], False)
                assert f and f.x >= 0 and f.y >= 0 and f.x + f.w <= 1920 and f.y + f.h <= 1080, (p, f and (f.x, f.y, f.w, f.h))

    testcase sem_foto_nenhuma:
        $ renpy.show("developer_requirements neutral", at_list=[center_zoom])
        run Show("app_fotos")
        pause until screen "app_fotos"
        assert eval "Abra a câmera para tirar a primeira foto." in evo_fotos_lido("app_fotos")
        assert not "Mostrar a"

    testcase lugar_da_ladeira:
        parameter fundo = ["ladeira_b2", "ladeira_janela", "ladeira_balcao_noite", "ladeira_laje", "ladeira_rente", "favor_ladeira_largo_dourada"]
        $ evo_fotos_por("bg " + fundo)
        pause 0.2
        $ evo_fotos_guardar()
        assert eval fotos_minhas.fotos[0]["lugar"] == "Rua da Ladeira"
        $ evo_camera_cap("ladeira-" + fundo)

    testcase pijama_de_rafa:
        parameter pose = ["neutral", "base_positive", "celular", "mesa", "retorno", "jantar"]
        $ evo_fotos_por("npc_roommate " + pose, g1_pe(960, .62))
        pause 0.2
        $ foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), (0, 0, 1280, 720), False, "normal", foto_rostos())
        assert eval foto["detalhe"] == ("pijama" if pose not in ("retorno", "jantar") else None)
        # Só o rosto no quadro: ninguém fala de uma calça que a foto não mostra.
        $ perto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), foto_quadro(3., False, .5, 0), False, "normal", foto_rostos())
        assert eval perto["detalhe"] is None
        if eval pose in ("neutral", "mesa"):
            $ fotos_minhas.guardar(foto)
            run Function(foto_mostrar, 0, "npc_roommate")
            advance until "De pijama?"
            $ evo_camera_cap("pijama-" + pose)

    testcase muro_da_orla:
        parameter roupa = ["passeio_positive", "campus_neutral"]
        $ renpy.show("bg favor_orla_tarde")
        $ evo_fotos_por("joice " + roupa, g1_pe(930, .74))
        pause 0.2
        $ foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), (0, 0, 1280, 720), False, "pb", foto_rostos())
        assert eval "joice" in foto["rosto"]
        assert eval foto["detalhe"] == ("muro" if roupa == "passeio_positive" else None)
        $ perto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), foto_quadro(3., False, .6, .2), False, "pb", foto_rostos())
        assert eval perto["detalhe"] is None
        $ fotos_minhas.guardar(foto)
        run Function(foto_mostrar, 0, "joice")
        if eval roupa == "passeio_positive":
            advance until "olha a sombra no muro"
            $ evo_camera_cap("muro")
        else:
            advance until "Olha como a luz bate no cabelo."

    # ---------------- Uma foto só minha ----------------

    testcase favor_com_a_camera:
        parameter local = ["orla", "cafe"]
        parameter momento = ["Pedir que conte", "Oferecer um instante"]
        parameter modo = ["normal", "maior"]
        $ persistent.texto_maior = modo == "maior"
        $ persistent.vida_movimento = modo == "normal"
        $ evo_fotos_local = local
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click expression momento
        advance until screen "choice"
        assert "Com calma. Deixa eu enquadrar"
        $ evo_camera_cap("favor-%s-%s-%s-1-convite" % (local, momento[:5], modo))
        click "Com calma. Deixa eu enquadrar"
        advance until screen "foto_visor"
        pause 0.3
        $ evo_camera_cap("favor-%s-%s-%s-2-visor" % (local, momento[:5], modo))
        # Mesmo tamanho com e sem movimento: a pose de pé não herda o zoom do banco.
        if eval local == "orla" and momento.startswith("Pedir"):
            assert eval abs(renpy.get_image_bounds("joice")[3] - 1536*.74) < 25
        keysym "K_EQUALS"
        keysym "K_RETURN"
        pause until screen "foto_na_mao"
        assert eval foto_joice_tirada and not fotos_minhas.fotos
        advance until screen "choice"
        pause 0.3
        $ evo_camera_cap("favor-%s-%s-%s-3-juntos" % (local, momento[:5], modo))
        $ primeira = foto_joice_tirada["img"]
        click "Quero tentar mais uma"
        advance until screen "foto_visor"
        keysym "K_EQUALS"
        keysym "K_EQUALS"
        keysym "K_v"
        keysym "K_UP"
        keysym "K_UP"
        keysym "K_UP"
        keysym "K_UP"
        keysym "K_UP"
        keysym "K_RETURN"
        advance until screen "choice"
        assert eval foto_joice_tirada["img"] != primeira and foto_joice_tirada["vertical"]
        click "Essa fica?"
        advance until screen "choice"
        assert eval favor_historia_valor("foto_joice", "versao") == ("riso" if momento.startswith("Pedir") else "tranquila")
        click "Entregar e guardar a cópia"
        advance until "Fim do favor."
        assert eval evo_fotos_retorno is True and not renpy.get_screen("foto_na_mao")
        assert eval favor_historia_valor("foto_joice", "copia") is True
        assert eval len(fotos_minhas.fotos) == 1 and fotos_minhas.fotos[0]["img"] == foto_joice_tirada["img"]
        # Ela pediu para não circular: só a própria Joice pode rever.
        $ renpy.show("npc_roommate neutral", at_list=[g1_pe(500, .6)])
        $ renpy.show("joice passeio_neutral", at_list=[g1_pe(1300, .6)])
        assert eval foto_destinos(fotos_minhas.fotos[0]) == ["joice"]
        $ evo_fotos_etapa = "retorno"
        run Jump("evo_fotos_favor")
        advance until "Botei perto do copo de lápis."
        assert eval renpy.get_screen("foto_na_mao").scope["foto"]["img"] == foto_joice_tirada["img"]
        $ evo_camera_cap("favor-%s-%s-%s-4-retorno" % (local, momento[:5], modo))
        advance until screen "choice"
        click "Aceitar a moldura"
        advance until "Fim do favor."
        assert eval renpy.get_screen("foto_na_mao") is None

    testcase favor_sem_a_camera:
        parameter caminho = ["susto", "desistir", "sem_celular"]
        $ evo_fotos_celular = caminho != "sem_celular"
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Oferecer um instante"
        if eval caminho != "sem_celular":
            advance until screen "choice"
        if eval caminho == "susto":
            click "No susto."
        elif eval caminho == "desistir":
            click "Com calma."
            advance until screen "foto_visor"
            keysym "K_ESCAPE"
            pause until "Desistiu?"
        advance until screen "favor_folha"
        assert eval foto_joice_tirada is None
        click id "favor_opcao_0"
        click "Confirmar escolha"
        advance until screen "choice"
        click "Entregar e guardar a cópia"
        advance until "Fim do favor."
        assert eval evo_fotos_retorno is True and not fotos_minhas.fotos
        assert eval favor_historia_valor("foto_joice", "copia") is True
        $ evo_fotos_etapa = "retorno"
        run Jump("evo_fotos_favor")
        advance until "Botei perto do copo de lápis."
        assert eval renpy.get_screen("foto_na_mao") is None
        advance until screen "choice"
        click "Preferir o bilhete"
        advance until "Fim do favor."

    testcase favor_sem_o_rosto:
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "Com calma."
        advance until screen "foto_visor"
        $ evo_fotos_mirar(3., 0., 0.)
        pause 0.2
        keysym "K_RETURN"
        pause until "cadê a minha cara?"
        advance until screen "choice"
        click "Vou tirar outra"
        advance until screen "foto_visor"
        $ evo_fotos_mirar(3., .5, 1.)
        pause 0.2
        keysym "K_RETURN"
        pause until "cadê a minha cara?"
        $ evo_camera_cap("favor-sem-o-rosto")
        advance until screen "choice"
        click "Melhor ir no susto"
        advance until screen "favor_folha"
        assert eval foto_joice_tirada is None and renpy.get_screen("foto_na_mao") is None

    testcase favor_salvar_carregar_e_voltar:
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "Com calma."
        advance until screen "foto_visor"
        # Salvar com a câmera aberta volta para ela.
        $ renpy.save("evo_fotos_visor")
        run FileLoad("evo_fotos_visor", confirm=False, slot=True)
        pause until screen "foto_visor"
        keysym "K_RETURN"
        advance until screen "choice"
        $ renpy.save("evo_fotos_favor")
        $ renpy._fotos2_img = foto_joice_tirada["img"]
        run FileLoad("evo_fotos_favor", confirm=False, slot=True)
        pause until screen "choice"
        assert screen "foto_na_mao"
        assert eval foto_joice_tirada["img"] == renpy._fotos2_img
        click "Essa fica?"
        advance until screen "choice"
        click "Entregar e guardar a cópia"
        pause until not screen "choice"
        assert eval len(fotos_minhas.fotos) == 1
        # Voltar e responder outra coisa: a cópia que ela não deixou sai do álbum.
        run Rollback()
        pause until screen "choice"
        click "Entregar sem guardar cópia"
        pause until "Combinado, fica comigo."
        assert eval not fotos_minhas.fotos and foto_joice_tirada
        run Rollback()
        pause until screen "choice"
        click "Entregar e guardar a cópia"
        pause until not screen "choice"
        assert eval len(fotos_minhas.fotos) == 1

    testcase favor_com_album_cheio:
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "Com calma."
        advance until screen "foto_visor"
        $ evo_camera_encher()
        keysym "K_RETURN"
        advance until screen "choice"
        click "Essa fica?"
        advance until screen "choice"
        click "Entregar e guardar a cópia"
        pause until screen "foto_album"
        $ evo_camera_cap("favor-album-cheio")
        keysym "K_ESCAPE"
        # Quem não quer tirar nenhuma volta para a mesma pergunta.
        pause until screen "choice"
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE and not any(f.get("so_com") for f in fotos_minhas.fotos)
        click "Entregar e guardar a cópia"
        pause until screen "foto_album"
        click id "foto_trocar_0"
        click "Substituir"
        pause until not screen "foto_album"
        advance until "Fim do favor."
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE and fotos_minhas.fotos[-1]["so_com"] == "joice"
