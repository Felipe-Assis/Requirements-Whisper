# C14, segunda parte: mostrar a foto a quem não estava e a câmera de verdade em "Uma foto só minha".
init python:
    def evo_fotos_guardar(tags=(), vertical=False, **dados):
        foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), foto_quadro(1, vertical, .5, .5), vertical, "normal", {})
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

    def evo_fotos_conhecer(casa=True):
        """Todo mundo já se apresentou. Com casa, Joice e o colega também já se viram na cozinha."""
        store.joice_conhecida = True
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, True)
        if casa:
            favor_escolher("conta_sopa", "joice_retorno", True)

    def evo_fotos_foto(quadro=(0, 0, 1280, 720), filtro="normal", **dados):
        """Uma foto de verdade da cena, com o que a câmera reconhece nela."""
        foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), quadro, False, filtro, foto_rostos())
        assert fotos_minhas.guardar(dict(foto, **dados))
        return fotos_minhas.fotos[-1]

    def evo_fotos_enviadas(pessoa):
        return [m["texto"] for m in conversa_mensagens(pessoa) if m["foto"] and m["autor"] == "user"]

    def evo_fotos_fala_na_tela():
        tela = renpy.get_screen("say")
        return bool(tela) and renpy.filter_text_tags(evo_fotos_falou(), allow=()) in tela._tts_all(False)

    def evo_fotos_voltar_ate(opcao):
        """Aperta Voltar até o menu com essa opção."""
        menu = renpy.get_screen("choice")
        if menu and any(opcao in i.caption for i in menu.scope["items"]):
            return True
        renpy._fotos3_volta += 1
        assert renpy._fotos3_volta < 40, "não voltou até " + opcao
        renpy.run(Rollback())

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

label evo_fotos_expressao:
    scene expression "bg " + evo_fotos_fundo as bg
    "Fundo por expressão."
    return

label evo_fotos_favor:
    $ item_celular = evo_fotos_celular
    if evo_fotos_aceito:
        $ favor_iniciar("foto_joice")
    $ favor_escolher("foto_joice", "local", evo_fotos_local)
    $ favor_escolher("foto_joice", "duracao", 45)
    scene
    $ renpy.show("bg favor_orla_tarde" if evo_fotos_local == "orla" else "bg cafe_esquina_chuva")
    call favor_historia_foto_joice(evo_fotos_etapa) from _evo_fotos_favor
    $ evo_fotos_retorno = _return
    "Fim do favor."
    return

default evo_fotos_local = "orla"
default evo_fotos_fundo = ""
default evo_fotos_etapa = "preparar"
default evo_fotos_celular = True
default evo_fotos_aceito = True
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
        $ evo_fotos_conhecer()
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
        # A fala a que as respostas respondem continua na tela.
        assert eval evo_fotos_fala_na_tela()
        if eval caso == "conhecido" and amigo and pessoa != "joice":
            assert eval AMIGOS_DATA[amigo]["name"] in fala
        # Ninguém repete a frase de outra pessoa.
        assert eval evo_fotos_ditas.setdefault(fala, pessoa) == pessoa
        # Cada opção recebe a sua resposta.
        $ evo_fotos_opcao = renpy.get_screen("choice").scope["items"][0].caption
        # A primeira seta entra por "Voltar para as fotos", no alto; a segunda chega às respostas.
        keysym "K_DOWN"
        keysym "K_DOWN"
        assert eval evo_fotos_foco() and "Voltar" not in evo_fotos_foco()
        keysym "K_RETURN"
        pause until eval _last_say_what != fala and not renpy.get_screen("choice")
        assert not "Voltar para as fotos"
        $ evo_fotos_resposta = _last_say_what
        advance until screen "foto_detalhes"
        assert eval evo_fotos_ditas.setdefault((pessoa, evo_fotos_resposta), evo_fotos_opcao) == evo_fotos_opcao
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

    testcase responder_encerra_a_conversa:
        $ evo_fotos_por("joice passeio_neutral", center_zoom)
        pause 0.1
        $ evo_fotos_guardar(("joice",))
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        click "Quer que eu te mande?"
        pause until "Quero. E não apaga a sua."
        assert not "Voltar para as fotos"
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == fotos_minhas.fotos[0]["enviada_a"] == ("joice",)
        advance until "Aqui se tira foto."
        assert eval not foto_destinos(fotos_minhas.fotos[0])
        assert eval len(evo_fotos_enviadas("joice")) == 1

    testcase mandar_e_voltar_a_fala:
        # A mensagem e o botão andam juntos: se uma volta, o outro também.
        $ evo_fotos_por("joice passeio_neutral", center_zoom)
        pause 0.1
        $ evo_fotos_guardar(("joice",))
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        click "Quer que eu te mande?"
        advance until "Aqui se tira foto."
        $ fotos_minhas.alterar(0, legenda="Outra legenda")
        assert eval len(evo_fotos_enviadas("joice")) == 1 and not foto_destinos(fotos_minhas.fotos[0])
        run Rollback()
        pause until "Mais uma."
        advance until "Aqui se tira foto."
        $ evo_fotos_por("joice passeio_neutral", center_zoom)
        pause 0.1
        assert eval not evo_fotos_enviadas("joice") and foto_destinos(fotos_minhas.fotos[0]) == ["joice"]
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        click "Quer que eu te mande?"
        pause until "Quero. E não apaga a sua."
        assert eval evo_fotos_enviadas("joice") == ["Outra legenda"]
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == fotos_minhas.fotos[0]["enviada_a"] == ("joice",)
        advance until "Aqui se tira foto."
        assert eval not foto_destinos(fotos_minhas.fotos[0])

    testcase mandar_de_novo_ou_outra:
        parameter pessoa = ["joice", "st_mobile"]
        $ evo_fotos_guardar((pessoa,))
        run Function(foto_enviar, 0, pessoa)
        run Function(foto_enviar, 0, pessoa)
        assert eval len(evo_fotos_enviadas(pessoa)) == 1
        # A mesma imagem com outra legenda ou outro filtro é outra foto.
        $ fotos_minhas.alterar(0, legenda="O morro torto")
        run Function(foto_enviar, 0, pessoa)
        $ fotos_minhas.alterar(0, filtro="pb")
        run Function(foto_enviar, 0, pessoa)
        run Function(foto_enviar, 0, pessoa)
        assert eval len(evo_fotos_enviadas(pessoa)) == 3
        # Quem recebe a repetida percebe.
        $ evo_fotos_por(pessoa + (" passeio_neutral" if pessoa == "joice" else " neutral"), center_zoom)
        pause 0.1
        run Function(foto_mostrar, 0, pessoa)
        advance until screen "choice"
        if eval pessoa == "joice":
            click "Quer que eu te mande?"
            pause until "Essa você já me mandou"
        else:
            click "Mandar para ele"
            pause until "Essa já tá aqui!"
        assert eval len(evo_fotos_enviadas(pessoa)) == 3

    testcase privada_so_vai_para_ela:
        $ evo_fotos_guardar(("joice",), so_com="joice")
        run Function(foto_enviar, 0, "st_mobile")
        assert eval not evo_fotos_enviadas("st_mobile") and not fotos_minhas.fotos[0]["enviada_a"]
        run Function(foto_enviar, 0, "joice")
        assert eval len(evo_fotos_enviadas("joice")) == 1

    testcase gesto_de_verdade:
        parameter (imagem, gesto) = [("st_mobile serious", None), ("st_mobile neutral", "acenando"),
            ("joice passeio_thinking", None), ("joice passeio_neutral", None), ("joice passeio_positive", "rindo"),
            ("joice campus_laugh", "rindo")]
        # Davi de mãos no bolso é o de st_13_arquitetura; Joice pensativa é a do retrato em silêncio.
        $ evo_fotos_por(imagem, center_zoom)
        pause 0.2
        $ evo_fotos_foto()
        $ pessoa = imagem.split()[0]
        assert eval pessoa in fotos_minhas.fotos[0]["rosto"]
        run Function(foto_mostrar, 0, pessoa)
        advance until screen "choice"
        $ evo_camera_cap("gesto-" + imagem.replace(" ", "-"))
        $ fala = evo_fotos_falou()
        assert eval ((gesto in fala) if gesto else ("acenando" not in fala and "rindo" not in fala))
        if eval imagem == "st_mobile serious":
            assert not "Quer uma sem acenar?"

    testcase primeira_apresentacao:
        parameter (pessoa, amigo, responde) = [("joice", "npc_roommate", "É o"), ("joice", "npc_roommate", "Ele ri"),
            ("npc_roommate", "joice", "É a"), ("npc_roommate", "joice", "Uma amiga")]
        # Joice e o colega de casa ainda não se viram.
        $ favor_escolher("conta_sopa", "joice_retorno", False)
        $ evo_fotos_por(evo_fotos_pose(amigo), center_zoom)
        pause 0.2
        $ evo_fotos_foto()
        $ renpy.hide(amigo)
        $ evo_fotos_por(evo_fotos_pose(pessoa), center_zoom)
        pause 0.2
        run Function(foto_mostrar, 0, pessoa)
        advance until screen "choice"
        $ evo_camera_cap("apresentacao-" + pessoa + "-" + responde.replace(" ", "-"))
        assert eval AMIGOS_DATA[amigo]["name"] not in evo_fotos_falou() and "quem é" in evo_fotos_falou().lower()
        click expression responde
        advance until "Aqui se tira foto."
        assert eval fotos_minhas.fotos[0]["mostrada_a"] == (pessoa,)

    testcase desconhecida_nao_recebe_foto:
        $ joice_conhecida = False
        $ contato_joice = False
        $ evo_fotos_por("joice passeio_neutral", center_zoom)
        pause 0.1
        $ evo_fotos_guardar()
        assert eval not foto_destinos(fotos_minhas.fotos[0])

    testcase nome_escolhido_por_quem_joga:
        # O nome do colega vira escolha: a fala lê a variável na hora.
        $ NOME_NPC_ROOMMATE = "Fael"
        $ favor_escolher("conta_sopa", "joice_retorno", False)
        $ evo_fotos_por("joice passeio_neutral", center_zoom)
        pause 0.1
        $ evo_fotos_guardar(("npc_roommate",))
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        assert "É o Fael, mora comigo"
        click "Voltar para as fotos"
        pause until "Aqui se tira foto."
        # Quem já conhece fala o nome escolhido, que também está no botão e na descrição.
        $ favor_escolher("conta_sopa", "joice_retorno", True)
        run Function(foto_mostrar, 0, "joice")
        advance until screen "choice"
        assert eval "Olha o Fael!" in evo_fotos_falou()
        click "Voltar para as fotos"
        pause until "Aqui se tira foto."
        assert eval foto_descricao(fotos_minhas.fotos[0]).endswith("Fael")
        $ renpy.hide("joice")
        $ evo_fotos_por("npc_roommate neutral", center_zoom)
        pause 0.1
        run Show("foto_detalhes", indice=0)
        pause until "Mostrar a Fael"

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
        advance until screen "choice"
        assert eval "Ficou sem legenda" in evo_fotos_falou() and evo_fotos_fala_na_tela()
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
        click "O celular anota sozinho"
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
        parameter em_pe = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        python:
            for i, pessoa in enumerate(DEVELOPERS):
                evo_fotos_por(evo_fotos_pose(pessoa), g1_pe(180 + i*220, .5))
        pause 0.2
        $ evo_fotos_guardar(legenda="Almoço da equipe na copa, antes da chuva", vertical=em_pe)
        pause 0.2
        assert eval len(foto_rostos()) == 8
        run Show("foto_detalhes", indice=0)
        pause until screen "foto_detalhes"
        pause 0.2
        $ evo_camera_cap("oito-pessoas-" + str(maior) + ("-em-pe" if em_pe else ""))
        # O botão de cada pessoa existe, cabe na tela e recebe o foco do teclado.
        python hide:
            from renpy.test.testfocus import find_focus
            for p in DEVELOPERS:
                f = find_focus("Mostrar a " + AMIGOS_DATA[p]["name"], False)
                assert f and f.x >= 0 and f.y >= 0 and f.x + f.w <= 1920 and f.y + f.h <= 1080, (p, f and (f.x, f.y, f.w, f.h))
        run Function(foto_mostrar, 0, "developer_quality")
        advance until screen "choice"
        assert eval evo_fotos_fala_na_tela()
        pause 0.2
        assert eval renpy.get_screen("foto_na_mao").scope["baixo"]
        $ evo_camera_cap("oito-mostrar-" + str(maior) + ("-em-pe" if em_pe else ""))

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

    testcase lugar_do_fundo_por_expressao:
        # Como em st_sabado: scene expression "bg x" as bg.
        parameter (fundo, lugar) = [("favor_republica_cozinha", "Cozinha"), ("copa_aterro_dia", "Aterro do Flamengo"),
            ("favor_aterro_abrigo_exposicao", "Aterro do Flamengo")]
        $ evo_fotos_fundo = fundo
        run Jump("evo_fotos_expressao")
        advance until "Fundo por expressão."
        assert eval not renpy.get_attributes("bg")
        $ evo_fotos_guardar()
        assert eval fotos_minhas.fotos[0]["lugar"] == lugar

    testcase pijama_de_rafa:
        parameter pose = ["neutral", "base_positive", "celular", "mesa", "retorno", "jantar"]
        $ evo_fotos_por("npc_roommate " + pose, g1_pe(960, .62))
        pause 0.2
        $ foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), (0, 0, 1280, 720), False, "normal", foto_rostos())
        assert eval foto["detalhe"] == (("pijama",) if pose not in ("retorno", "jantar") else ())
        # Só o rosto no quadro: ninguém fala de uma calça que a foto não mostra.
        $ perto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), foto_quadro(3., False, .5, 0), False, "normal", foto_rostos())
        assert eval not perto["detalhe"]
        if eval pose in ("neutral", "mesa"):
            $ fotos_minhas.guardar(foto)
            run Function(foto_mostrar, 0, "npc_roommate")
            advance until screen "choice"
            assert eval "De pijama?" in evo_fotos_falou()
            $ evo_camera_cap("pijama-" + pose)

    testcase muro_da_orla:
        parameter roupa = ["passeio_positive", "campus_neutral"]
        $ renpy.show("bg favor_orla_tarde")
        $ evo_fotos_por("joice " + roupa, g1_pe(930, .74))
        pause 0.2
        $ foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), (0, 0, 1280, 720), False, "pb", foto_rostos())
        assert eval "joice" in foto["rosto"]
        assert eval ("muro" in foto["detalhe"]) == (roupa == "passeio_positive")
        $ perto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), foto_quadro(3., False, .6, .2), False, "pb", foto_rostos())
        assert eval "muro" not in perto["detalhe"]
        $ fotos_minhas.guardar(foto)
        run Function(foto_mostrar, 0, "joice")
        if eval roupa == "passeio_positive":
            advance until screen "choice"
            assert eval "Olha a mureta ali atrás" in evo_fotos_falou()
            $ evo_camera_cap("muro")
        else:
            advance until screen "choice"
            assert eval "Aí eu paro de brigar com a cor" in evo_fotos_falou()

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
        # Aceito o convite, só vale a câmera que a história abre.
        assert eval foto_bloqueio() == "retrato"
        click expression momento
        advance until screen "choice"
        assert "Com calma. Deixa eu enquadrar"
        assert eval foto_bloqueio() == "retrato"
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
        assert eval foto_joice_tirada["lugar"] == {"orla": "Orla", "cafe": "Café"}[local]
        advance until screen "choice"
        assert eval evo_fotos_fala_na_tela()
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
        click "Vou guardar uma só pra mim"
        pause until "Só entre a gente, hein?"
        advance until "Fim do favor."
        assert eval foto_restricao is None and not foto_bloqueio()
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
        # Depois do último uso, só a cópia do álbum continua no save.
        assert eval foto_joice_tirada is None and len(fotos_minhas.fotos) == 1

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
        click "Vou guardar uma só pra mim"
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
        pause until screen "choice"
        assert eval "cadê a minha cara?" in evo_fotos_falou() and evo_fotos_fala_na_tela()
        advance until screen "choice"
        click "Vou tirar outra"
        advance until screen "foto_visor"
        $ evo_fotos_mirar(3., .5, 1.)
        pause 0.2
        keysym "K_RETURN"
        pause until screen "choice"
        assert eval "cadê a minha cara?" in evo_fotos_falou() and evo_fotos_fala_na_tela()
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
        assert eval foto_joice_tirada["img"] == renpy._fotos2_img and evo_fotos_fala_na_tela()
        click "Essa fica?"
        advance until screen "choice"
        click "Vou guardar uma só pra mim"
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
        click "Vou guardar uma só pra mim"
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
        click "Vou guardar uma só pra mim"
        pause until screen "foto_album"
        $ evo_camera_cap("favor-album-cheio")
        keysym "K_ESCAPE"
        # Quem não quer tirar nenhuma volta para a mesma pergunta.
        advance until screen "choice"
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE and not any(f.get("so_com") for f in fotos_minhas.fotos)
        click "Vou guardar uma só pra mim"
        pause until screen "foto_album"
        click id "foto_trocar_0"
        click "Substituir"
        pause until not screen "foto_album"
        advance until "Fim do favor."
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE and fotos_minhas.fotos[-1]["so_com"] == "joice"
        # Voltar para antes da escolha devolve a foto que tinha saído. Só some o que quem joga escolheu tirar.
        $ renpy._fotos2_saiu = fotos_minhas.saiu[1]["img"]
        $ renpy._fotos3_volta = 0
        pause until eval evo_fotos_voltar_ate("Vou guardar uma só pra mim")
        assert eval not any(f.get("so_com") for f in fotos_minhas.fotos)
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE and fotos_minhas.fotos[0]["img"] == renpy._fotos2_saiu

    testcase favor_guardar_voltar_e_recusar:
        # Aceitou no menu, guardou, voltou até o convite e recusou: a cópia não pode ficar.
        $ evo_fotos_aceito = False
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "Com calma."
        advance until screen "foto_visor"
        keysym "K_RETURN"
        advance until screen "choice"
        click "Essa fica?"
        advance until screen "choice"
        click "Vou guardar uma só pra mim"
        pause until "Só entre a gente, hein?"
        assert eval len(fotos_minhas.fotos) == 1
        $ renpy._fotos3_volta = 0
        pause until eval evo_fotos_voltar_ate("Recusar este favor")
        click "Recusar este favor"
        advance until "Fim do favor."
        assert eval evo_fotos_retorno is False and "foto_joice" not in favores_aceitos
        assert eval not fotos_minhas.fotos and not favor_historia_valor("foto_joice", "copia")
        assert eval not foto_restricao and not foto_bloqueio()

    testcase favor_na_areia_sem_camera:
        # Semana de areia sem chuva: do pedido ao fim do desenho, a câmera comum continua fechada.
        $ im_semana_atual = next(s for s in (5, 6, 7) if mar_passeio("orla", s, "livre"))
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "Com calma."
        advance until screen "foto_visor"
        keysym "K_RETURN"
        advance until screen "choice"
        click "Essa fica?"
        advance until screen "choice"
        click "Entregar sem guardar cópia"
        advance until "tira as sandálias"
        assert eval renpy.showing("joice") and foto_bloqueio() == "retrato"
        keysym "K_c"
        pause until screen "foto_limite"
        keysym "K_ESCAPE"
        advance until "falta um bolso"
        assert eval foto_bloqueio() == "retrato"
        advance until screen "choice"
        click "Só olhar o desenho"
        advance until "Fim do favor."
        assert eval evo_fotos_retorno is True and not foto_bloqueio() and not fotos_minhas.fotos

    testcase favor_carregar_depois_de_guardar:
        parameter antes = [0, 23, 24]
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "Com calma."
        advance until screen "foto_visor"
        $ evo_camera_encher()
        $ fotos_minhas.fotos = fotos_minhas.fotos[:antes]
        keysym "K_RETURN"
        advance until screen "choice"
        click "Essa fica?"
        advance until screen "choice"
        click "Vou guardar uma só pra mim"
        if eval antes == FOTO_LIMITE:
            pause until screen "foto_album"
            click id "foto_trocar_0"
            click "Substituir"
        pause until "Só entre a gente, hein?"
        $ renpy._fotos3_album = [f["img"] for f in fotos_minhas.fotos]
        $ renpy.save("evo_fotos_guardou")
        run FileLoad("evo_fotos_guardou", confirm=False, slot=True)
        pause until "Só entre a gente, hein?"
        assert eval [f["img"] for f in fotos_minhas.fotos] == renpy._fotos3_album and len(fotos_minhas.fotos) == min(antes + 1, FOTO_LIMITE)
        assert eval sum(f.get("so_com") == "joice" for f in fotos_minhas.fotos) == 1
        advance until "Fim do favor."
        assert eval [f["img"] for f in fotos_minhas.fotos] == renpy._fotos3_album

    testcase favor_album_cheio_e_copia_apagada:
        # A pessoa trocou uma foto pela cópia, apagou a cópia no app e voltou para antes da escolha.
        parameter outra = [False, True]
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
        click "Vou guardar uma só pra mim"
        pause until screen "foto_album"
        click id "foto_trocar_3"
        click "Substituir"
        pause until "Só entre a gente, hein?"
        $ renpy._fotos3_saiu = fotos_minhas.saiu[1]["img"]
        $ fotos_minhas.apagar(FOTO_LIMITE - 1)
        if eval outra:
            $ evo_fotos_guardar(legenda="No lugar dela")
        run Rollback()
        pause until screen "choice"
        assert eval len(fotos_minhas.fotos) == FOTO_LIMITE and fotos_minhas.saiu is None
        if eval outra:
            assert eval fotos_minhas.fotos[-1]["legenda"] == "No lugar dela"
        else:
            assert eval fotos_minhas.fotos[3]["img"] == renpy._fotos3_saiu

    testcase favor_foto_comum_continua_no_album:
        # Uma foto comum da Joice não é a cópia privada e não sai.
        $ evo_fotos_guardar(("joice",))
        run Jump("evo_fotos_favor")
        advance until screen "choice"
        click "Pedir que conte"
        advance until screen "choice"
        click "No susto."
        advance until screen "favor_folha"
        assert eval len(fotos_minhas.fotos) == 1
