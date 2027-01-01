# M09 ligado à chegada: a câmera entra, o nome surge e some, e só então vem o cartão com as orientações.
label rw_lc_chegada:
    $ set_time(rw_lc_hora, 0)
    call cenario_chegada(rw_lc_lugar, forcar=True) from _rw_lc_chegada
    "Já na porta."
    return

label rw_lc_porta:
    $ cg_retirar(animar=False)
    scene bg startup_coworking_manha
    "Já na porta."
    return

label rw_lc_visita:
    if rw_lc_acao:
        call im_executar(rw_lc_semana, rw_lc_acao) from _rw_lc_executar
    else:
        call im_visitar(rw_lc_semana, rw_lc_poi) from _rw_lc_visitar
    "Já na porta."
    return

label rw_lc_trajeto:
    call cidade_trajeto("casarao", "aceleradora") from _rw_lc_trajeto_ida
    call cidade_trajeto("casarao", "aceleradora") from _rw_lc_trajeto_volta
    "Já na porta."
    return

init 1 python:
    def rw_lc_gente():
        """Quem já está em cena, além do fundo."""
        return [t for t in renpy.get_showing_tags("master") if renpy.has_image("side " + t) or t in AMIGOS_DATA or t in ("joice", "favor_nair")]

    def rw_lc_olho():
        if renpy.get_screen("lugar_titulo"):
            store.rw_lt_mostrou = True

    if renpy.game.args.command == "test":
        config.interact_callbacks.append(rw_lc_olho)

    def rw_lc_cartoes():
        """Os cartões na fila, na ordem, e se a coluna deles está na tela."""
        return [a["nome"] for a in hud_fila.itens], renpy.get_widget("hud_avisos", "hud_avisos_coluna") is not None

    def rw_lc_etiqueta():
        """A etiqueta do lugar, na faixa do alto."""
        return bool(hud_local_dados()) and hud_local_dados()["nome"] in rw_ft_textos_tela("top_right_clock")

testsuite evo_lugar_chegada:
    enabled False

    setup:
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 45

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ renpy.set_physical_size((1920, 1080))
        $ hud_avisos_limpar()
        $ _preferences.text_cps = 0
        $ persistent.vida_movimento = True
        $ _preferences.transitions = 2
        $ LUGAR_TITULO_TEMPO = 3.6
        $ rw_lc_lugar, rw_lc_hora = "casarao", 9

    after testcase:
        $ LUGAR_TITULO_TEMPO = 0
        $ persistent.texto_maior = False
        $ _preferences.transitions = 0
        $ config.auto_choice_delay = None
        $ rw_lt_calar()

    testcase letreiro_e_depois_cartao:
        $ rw_lt_ouvir()
        run Jump("rw_lc_chegada")
        pause until screen "lugar_titulo"
        assert not screen "cenario_endereco"
        pause until screen "cenario_endereco"
        assert not screen "lugar_titulo"
        pause 0.3
        # O cartão não repete, nem na voz, o nome que acabou de sair.
        assert eval renpy.get_widget("cenario_endereco", "lugar_cartao_nome") is None
        assert eval " | ".join(renpy._lt_lido).count("Casarão amarelo") == 1
        keysym "K_RETURN"
        pause until "Já na porta."
        # Na volta, em outro horário, só o cartão, agora dizendo o nome.
        $ renpy._lt_lido = []
        $ renpy.display.tts.tts = renpy._lt_lido.append
        $ rw_lc_hora = 21
        run Jump("rw_lc_chegada")
        pause until screen "cenario_endereco" timeout 2
        pause 0.3
        assert eval renpy.get_widget("cenario_endereco", "lugar_cartao_nome") is not None
        assert eval " | ".join(renpy._lt_lido).count("Casarão amarelo") == 1

    testcase visita_sem_fachada:
        # Praça, orla, Aterro e casa da Joice não têm chegada: o nome surge já no lugar, antes das pessoas.
        $ chosen_job = "startup"
        $ im_iniciar(3)
        $ set_time(15, 0)
        $ im_minutos = 120
        $ im_local = "mesa"
        run Call("im_visitar", 3, "ponto")
        pause until screen "lugar_titulo"
        assert eval lugar_titulos.vistos == ("orla",) and renpy.get_screen("lugar_titulo").scope["lugar"] == "orla"
        assert not screen "cenario_endereco"

    testcase instituto_na_cena_5:
        # O nome estreia na primeira ida, e não só na avaliação da cena 21, que já mostra o cartão com ele.
        $ chosen_job = "saude"
        $ config.auto_choice_delay = 0.3
        run Jump("scene_5_preparacao_entrevista")
        advance until "Vocês atravessam a praça" timeout 40
        assert eval not lugar_titulos.vistos
        advance until screen "lugar_titulo"
        assert eval lugar_titulos.vistos == ("instituto",) and rw_lc_gente() == []
        assert not screen "say"
        pause 1.6
        screenshot rw_insp.cap("visita_instituto")
        pause until "Alguns minutos depois"
        assert not screen "lugar_titulo"
        $ rw_lc_lugar = "instituto"
        run Jump("rw_lc_chegada")
        pause until screen "cenario_endereco" timeout 2
        assert not screen "lugar_titulo"
        pause until "Continuar · Enter"
        assert eval renpy.get_widget("cenario_endereco", "lugar_cartao_nome") is not None

    testcase visita_sem_chegada:
        # A casa da Joice e a Praça em dia de feira não têm chegada: o nome vem no lugar, antes das pessoas.
        parameter caso = [(3, "joice_casa", "casa_joice", ("acao", "joice_casa", "conversar", "joice")), (7, "favor_praca", "praca_campus", None), (7, "favor_praca", "praca_campus", ("acao", "favor_praca", "favor", "feira:preparar"))]
        $ rw_lc_semana, rw_lc_poi, rw_lc_destino, rw_lc_acao = caso
        $ persistent.texto_maior = caso[1] == "favor_praca" and caso[3] is not None
        $ chosen_job = "saude"
        $ rw_contatos_trocados()
        $ joice_apresentar()
        $ joice_entrada_semana, joice_convite_casa = 1, True
        $ im_iniciar(rw_lc_semana)
        $ set_time(15, 0)
        $ im_minutos, im_local = 240, "mesa"
        assert eval cenario_fachada(rw_lc_destino) is None and im_visita_disponivel(rw_lc_poi, rw_lc_semana)
        run Jump("rw_lc_visita")
        pause until screen "lugar_titulo"
        assert eval lugar_titulos.vistos == (rw_lc_destino,) and im_local == rw_lc_poi and rw_lc_gente() == []
        assert not screen "say"
        pause 1.6
        screenshot rw_insp.cap("visita_" + rw_lc_destino + ("_favor" if rw_lc_acao and rw_lc_acao[2] == "favor" else ""))
        pause until screen "say"
        assert not screen "lugar_titulo"
        # Na volta, o nome não aparece de novo.
        $ im_local, rw_lc_acao = "mesa", None
        $ im_minutos = 240
        $ rw_lt_mostrou = False
        run Jump("rw_lc_visita")
        pause until "Já na porta."
        assert eval im_local == rw_lc_poi and not rw_lt_mostrou and rw_lc_etiqueta()

    testcase letreiro_sozinho_na_tela:
        # Contato, mensagem e salvar rápido durante o letreiro: nada cobre o nome, e cada um aparece depois, uma vez.
        parameter lugar = ["instituto", "praca_campus"]
        parameter maior = [False, True]
        parameter pulado = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ rw_contatos_trocados()
        if eval lugar == "instituto":
            $ config.auto_choice_delay = 0.3
            run Jump("scene_5_preparacao_entrevista")
            advance until screen "lugar_titulo" timeout 60
        else:
            $ rw_lc_semana, rw_lc_poi, rw_lc_acao = 7, "favor_praca", None
            $ im_iniciar(7)
            $ set_time(15, 0)
            $ im_minutos, im_local = 240, "mesa"
            run Jump("rw_lc_visita")
            pause until screen "lugar_titulo"
        $ hud_avisos_limpar()
        $ rw_lc_seq = hud_fila.seq
        pause 0.3
        $ hud_ouvinte_contato("developer_requirements")
        $ renpy.notify("Mensagem de teste.")
        click "Salvar rápido"
        pause 0.7
        assert screen "lugar_titulo"
        assert eval rw_lc_cartoes() == (["Jogo salvo.", "Mensagem de teste.", "Emily"], False)
        assert eval not rw_lc_etiqueta() and not "Ler painel" in rw_ft_textos_tela("informacoes_cenarios")
        # A etiqueta some só do desenho: o save continua sabendo o lugar.
        assert eval renpy.slot_json("quick-1")["rw_onde"]["lugar"] == ("Praça das Palmeiras" if lugar == "praca_campus" else "")
        screenshot rw_insp.cap("sozinho_" + lugar + ("_pulado" if pulado else ""), maior)
        if eval pulado:
            click pos (960, 640)
            pause until not screen "lugar_titulo" timeout 0.5
        else:
            pause until not screen "lugar_titulo"
        pause 0.5
        assert eval rw_lc_cartoes() == (["Jogo salvo.", "Mensagem de teste.", "Emily"], True)
        assert eval lugar == "instituto" or (rw_lc_etiqueta() and "Ler painel" in rw_ft_textos_tela("informacoes_cenarios"))
        screenshot rw_insp.cap("depois_" + lugar + ("_pulado" if pulado else ""), maior)
        pause until eval not hud_fila.itens
        pause 0.5
        assert eval hud_fila.seq == rw_lc_seq + 3 and not hud_fila.itens
        $ renpy.unlink_save("quick-1")

    testcase salvar_rapido_no_idioma_do_jogo:
        parameter ingles = [False, True]
        run Language("english" if ingles else None)
        run Jump("rw_lc_porta")
        pause until "Já na porta."
        $ hud_avisos_limpar()
        if eval ingles:
            click "Quick save"
        else:
            click "Salvar rápido"
        pause until screen "hud_avisos"
        pause 0.4
        assert eval ("Game saved." if ingles else "Jogo salvo.") in rw_ft_textos_tela("hud_avisos")
        $ renpy.unlink_save("quick-1")
        run Language(None)

    testcase trajeto_da_historia:
        # Quem chega por um trajeto da história também vê o nome, uma vez.
        run Jump("rw_lc_trajeto")
        advance until screen "lugar_titulo"
        assert eval lugar_titulos.vistos == ("aceleradora",)
        pause until not screen "lugar_titulo"
        $ rw_lt_mostrou = False
        advance until "Já na porta." timeout 40
        assert eval not rw_lt_mostrou

    testcase cartao:
        parameter lugar = ["casarao", "mercado", "predio_projeto", "pontes"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = False
        $ LUGAR_TITULO_TEMPO = 0
        $ rw_lc_lugar, rw_lc_hora = lugar, 21 if lugar == "mercado" else 9
        run Jump("rw_lc_chegada")
        pause until screen "cenario_endereco"
        pause 0.4
        screenshot rw_insp.cap("cartao_" + lugar, maior)

    testcase avancar_tira_o_nome_e_a_camera_termina:
        # Primeira visita: Enter tira só o letreiro; a câmera vai até o fim antes do cartão.
        $ persistent.rw_chegadas = set()
        $ rw_lc_lugar = "mercado"
        run Jump("rw_lc_chegada")
        pause until screen "lugar_titulo"
        pause 0.5
        keysym "K_RETURN"
        pause 0.3
        assert not screen "lugar_titulo"
        assert not screen "cenario_endereco"
        assert eval rw_chegada_andando()
        pause until screen "cenario_endereco"
        assert eval persistent.rw_chegadas == {"mercado"} and "mercado" in lugar_titulos.vistos
        assert "Continuar · Enter"

    testcase lugar_ja_visto_em_outra_partida:
        # O nome surge de novo na partida nova, e um Enter pula nome e câmera.
        $ persistent.rw_chegadas = {"mercado"}
        $ rw_lc_lugar = "mercado"
        run Jump("rw_lc_chegada")
        pause until screen "lugar_titulo"
        pause 0.5
        keysym "K_RETURN"
        pause until screen "cenario_endereco" timeout 1
        assert "Continuar · Enter"
