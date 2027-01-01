label rw_cinema_abertura:
    scene bg favor_cine_sala_acesa
    call cinema_abertura
    $ rw_cinema_resultado = _return
    "Fim da abertura opcional."
    return

label rw_cinema_quadro:
    scene bg favor_cine_sala_projecao
    call screen cinema_quadro(rw_cinema_arquivo, _("Quadro de projeção · composição e leitura"), abertura=True)
    show bg favor_cine_sala_acesa
    "Fim da projeção."
    return

label rw_cinema_quadro_publico:
    scene bg favor_cine_sala_projecao_publico
    call screen cinema_quadro(rw_cinema_arquivo, rw_cinema_legenda, abertura=rw_cinema_abre)
    $ rw_cinema_resultado = _return
    show bg favor_cine_sala_acesa_publico
    "Fim da projeção com público."
    return

label rw_cinema_evento:
    $ rw_fh_piloto.ligar(0)
    call favor_historia_cineclube("evento")
    $ rw_fh_piloto.desligar()
    "Fim da sessão combinada."
    return

label rw_cinema_sessao:
    scene bg favor_cine_sala_acesa
    call cinema_sessao(rw_cinema_filme)
    $ rw_cinema_resultado = _return
    "Fim da sessão alternativa."
    return

label rw_cafe_continuidade:
    $ cg_retirar(animar=False)
    $ renpy.scene()
    $ renpy.show("bg cafe_esquina_chuva" + ("_noite" if rw_cafe_noite else ""))
    "Antes da conversa junto à janela."
    $ cg_mostrar("j2_cafe_noite" if rw_cafe_noite else "j2_cafe")
    "Joice conversa junto à janela enquanto o atendimento continua ao fundo. A mesa mantém a xícara e o açucareiro, e a chuva permanece do lado de fora."
    $ cg_retirar(animar=False)
    "Retorno ao café depois da conversa."
    return

testsuite cinema_filmes_entregues:
    enabled False
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ _preferences.text_cps = 0
        $ _test.timeout = 20
    teardown:
        $ _test.timeout = 45
    testcase cancelamento_e_conclusao:
        parameter filme = ["mare_estrelas", "ponte_nuvens", "cidade_orbital"]
        $ rw_cinema_filme = filme
        $ im_minutos = 60
        $ set_time(19, 0)
        run Jump("rw_cinema_sessao")
        click expression ("Assistir a " + CINEMA_FILMES[filme][0])
        pause until screen "cinema_quadro"
        screenshot rw_insp.cap(filme + "_primeiro")
        click "Encerrar exibição"
        advance until "Fim da sessão alternativa"
        assert eval rw_cinema_resultado is False
        assert eval not favor_historia_valor("cineclube", filme + "_assistido", False)
        run Jump("rw_cinema_sessao")
        click expression ("Assistir a " + CINEMA_FILMES[filme][0])
        pause until screen "cinema_quadro"
        click "Próximo quadro"
        pause 0.2
        screenshot rw_insp.cap(filme + "_segundo")
        assert eval not favor_historia_valor("cineclube", filme + "_assistido", False)
        click "Próximo quadro"
        pause 0.2
        screenshot rw_insp.cap(filme + "_terceiro")
        assert eval not favor_historia_valor("cineclube", filme + "_assistido", False)
        click "Próximo quadro"
        advance until "Fim da sessão alternativa"
        assert eval rw_cinema_resultado is True
        assert eval favor_historia_valor("cineclube", filme + "_assistido", False)
        assert eval (game_hour, game_minute, im_minutos) == (19, 0, 60)
        assert not screen "cinema_quadro"

testsuite cinema_localidades:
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
        $ _preferences.text_cps = 0
        $ hud_avisos_limpar()

    testcase abertura_recusada_preserva_custo:
        $ set_time(19, 0)
        $ im_minutos = 60
        run Jump("rw_cinema_abertura")
        click "Continuar só com a visita à cabine"
        advance until "Fim da abertura opcional"
        assert eval rw_cinema_resultado is False
        assert eval (game_hour, game_minute, im_minutos) == (19, 0, 60)
        assert not screen "cinema_quadro"

    testcase revisita_elegivel_e_cobranca_unica:
        $ chosen_job = "saude"
        $ im_iniciar(6)
        $ favor_iniciar("cineclube")
        $ favor_concluir("cineclube", "formato_realizado")
        $ favor_escolher("cineclube", "acesso", True)
        assert eval favor_etapa_bloqueio(favor_alvo("cineclube:continuidade"), 6) is not None
        $ im_encerrar(6)
        $ im_iniciar(7)
        $ im_local = "favor_cine_cabine"
        $ rw_cinema_op = next(o for o in im_opcoes(7, todas=True) if o.get("alvo") == "cineclube:continuidade")
        $ rw_cinema_alvo = favor_alvo("cineclube:continuidade")
        assert eval favor_etapa_bloqueio(rw_cinema_alvo, 7) is None
        $ rw_cinema_minutos = im_minutos
        $ favor_op_abrir(rw_cinema_alvo, rw_cinema_op)
        assert eval im_minutos == rw_cinema_minutos - 20
        $ favor_op_fechar(rw_cinema_alvo, rw_cinema_op, True)
        assert eval im_minutos == rw_cinema_minutos - 20
        assert eval not favor_historia_valor("cineclube", "mare_estrelas_assistido", False)

    testcase filmes_em_sessoes_independentes:
        parameter filme = ["mare_estrelas", "ponte_nuvens", "cidade_orbital"]
        $ chosen_job = "saude"
        $ im_iniciar(7)
        $ favor_iniciar("cineclube")
        $ favor_concluir("cineclube", "formato_realizado")
        $ favor_escolher("cineclube", "acesso", True)
        $ rw_cinema_alvo = favor_alvo("cineclube:filme_" + filme)
        assert eval favor_etapa_bloqueio(rw_cinema_alvo, 7) == "visita"
        $ favor_retornar("cineclube", "continuidade")
        assert eval favor_etapa_bloqueio(rw_cinema_alvo, 7) is None
        $ im_local = "favor_cine_sala"
        $ rw_cinema_op = next(o for o in im_opcoes(7, todas=True) if o.get("alvo") == "cineclube:filme_" + filme)
        $ rw_cinema_minutos = im_minutos
        $ favor_op_abrir(rw_cinema_alvo, rw_cinema_op)
        $ favor_op_fechar(rw_cinema_alvo, rw_cinema_op, False)
        assert eval im_minutos == rw_cinema_minutos - 20
        assert eval favor_etapa_bloqueio(rw_cinema_alvo, 7) is None
        assert eval favor_base("cineclube:filme_" + filme)["min"] == 0
        assert eval not favor_historia_valor("cineclube", filme + "_assistido", False)
        $ favor_escolher("cineclube", filme + "_assistido", True)
        assert eval favor_etapa_bloqueio(rw_cinema_alvo, 7) == "assistido"

    testcase projecao_e_saida:
        parameter quadro = ["cine_quadro_portao", "cine_quadro_toalha", "cine_quadro_frutas", "cine_quadro_onibus"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cinema_arquivo = "images/favores/artefatos/" + quadro + ".png"
        run Jump("rw_cinema_quadro")
        pause until screen "cinema_quadro"
        screenshot rw_insp.cap(quadro, maior)
        click "Encerrar exibição"
        advance until "Fim da projeção"
        assert not screen "cinema_quadro"
        assert eval renpy.get_attributes("bg") == ("favor_cine_sala_acesa",)

    testcase formatos_do_favor_preservados:
        parameter formato = ["curta", "comentada", "roda"]
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", formato)
        run Jump("rw_cinema_evento")
        pause until "Fim da sessão combinada"
        assert eval _favor_ref("cineclube")["concluido"] is True
        assert eval favor_historia_valor("cineclube", "formato") == formato
        assert eval not favor_historia_valor("cineclube", "mare_estrelas_assistido", False)
        assert not screen "cinema_quadro"
        if eval formato == "roda":
            assert eval favor_historia_valor("cineclube", "longa") == "pendente"
        if eval formato == "comentada":
            assert eval favor_historia_valor("cineclube", "trecho_autorizado") is True

    testcase cgs_revisadas:
        parameter cid = ["s1", "s4", "c1", "c2", "c3", "u2", "j2_cafe", "j2_cafe_noite"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cgs_captura_id = cid
        run Jump("rw_cgs_captura")
        advance until "Uma fala longa"
        assert eval cg_ativa == cid
        screenshot rw_insp.cap("cg_" + cid, maior)

    testcase cafe_continuidade_decoracao:
        parameter noite = [False, True]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cafe_noite = noite
        run Jump("rw_cafe_continuidade")
        advance until "Antes da conversa"
        screenshot rw_insp.cap("cafe_antes_" + str(noite), maior)
        advance until "Joice conversa"
        assert eval cg_ativa == ("j2_cafe_noite" if noite else "j2_cafe")
        screenshot rw_insp.cap("cafe_cg_" + str(noite), maior)
        advance until "Retorno ao café"
        assert eval cg_ativa is None
        assert eval renpy.showing("bg cafe_esquina_chuva" + ("_noite" if noite else ""))
        screenshot rw_insp.cap("cafe_retorno_" + str(noite), maior)

    testcase cozinha_apoios:
        parameter hora = [13, 19]
        $ set_time(hora, 0)
        $ im_semana_atual = 6
        $ favor_iniciar("jantar")
        $ _favor_ref("jantar")["concluido"] = True
        run Show("favor_explorar", sala="favor_republica_cozinha")
        pause until screen "favor_explorar"
        pause 0.6
        screenshot rw_insp.cap("cozinha_apoios_" + str(hora))
        assert eval {o["id"] for o in favor_objetos_visiveis("favor_republica_cozinha")} == {"panela", "bilhete"}

    testcase apoios_foyer_atelie:
        parameter sala = ["favor_cine_foyer", "favor_mercado_atelie"]
        parameter hora = [13, 19]
        $ cg_retirar(animar=False)
        $ persistent.texto_maior = True
        $ set_time(hora, 0)
        $ im_semana_atual = 7
        $ favor_iniciar("cineclube")
        $ favor_iniciar("concurso_joice")
        $ im_local = sala
        run Show("favor_explorar", sala=sala)
        pause until screen "favor_explorar"
        pause 0.6
        screenshot rw_insp.cap("apoios_" + sala + "_" + str(hora))
        assert eval len(favor_objetos_visiveis(sala)) > 0
        run Hide("favor_explorar")

    testcase filme_alternativo_saida_save_rollback:
        $ set_time(19, 0)
        $ im_minutos = 20
        run Jump("rw_cinema_abertura")
        click "Assistir a Maré de Estrelas"
        pause until screen "cinema_quadro"
        run FileSave("rw_cinema", page="cenarios", confirm=False)
        click "Encerrar exibição"
        advance until "Fim da abertura opcional"
        assert eval rw_cinema_resultado is False
        assert eval (game_hour, game_minute, im_minutos) == (19, 0, 20)
        run FileLoad("rw_cinema", page="cenarios", confirm=False)
        pause until screen "cinema_quadro"
        assert eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("01_nave.png")
        click "Próximo quadro"
        pause until eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("02_observatorio.png")
        run Rollback()
        pause until eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("01_nave.png")
        click "Próximo quadro"
        click "Próximo quadro"
        pause until eval renpy.get_screen("cinema_quadro").scope["arquivo"].endswith("03_aurora.png")
        screenshot rw_insp.cap("mare_estrelas_aurora")
        click "Próximo quadro"
        advance until "Fim da abertura opcional"
        assert eval rw_cinema_resultado is True
        assert eval (game_hour, game_minute, im_minutos) == (19, 0, 20)
        assert not screen "cinema_quadro"

    # Três quadros que puxam o tratamento para lados opostos: noturno saturado,
    # claro com altas estouradas e a curta quente de preto levantado.
    testcase projecao_tratada:
        parameter caso = [
            ("images/favores/cinema/mare_estrelas_01_nave.png", "Uma nave atravessa o silêncio", True),
            ("images/favores/cinema/ponte_nuvens_03.png", "A cidade-jardim aparece na neblina · fim", True),
            ("images/favores/artefatos/cine_quadro_portao.png", "Quando a rua acorda · o portão se levanta", False)]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cinema_arquivo, rw_cinema_legenda, rw_cinema_abre = caso
        run Jump("rw_cinema_quadro_publico")
        pause until screen "cinema_quadro"
        pause 0.6
        screenshot rw_insp.cap("tratada_" + rw_cinema_arquivo.rsplit("/", 1)[-1][:-4], maior)
        click "Próximo quadro"
        advance until "Fim da projeção com público"
        assert eval rw_cinema_resultado is True
        assert not screen "cinema_quadro"

    # Com o foco em "Encerrar exibição", Enter encerra em vez de avançar. As
    # teclas da tela ficam atrás dos botões; sem foco, Enter continua avançando.
    testcase enter_respeita_botao_focado:
        $ rw_cinema_arquivo, rw_cinema_legenda, rw_cinema_abre = ("images/favores/cinema/mare_estrelas_01_nave.png", "Uma nave atravessa o silêncio", True)
        run Jump("rw_cinema_quadro_publico")
        pause until screen "cinema_quadro"
        keysym "K_RETURN" id "cinema_encerrar"
        advance until "Fim da projeção com público"
        assert eval rw_cinema_resultado is False
        run Jump("rw_cinema_quadro_publico")
        pause until screen "cinema_quadro"
        keysym "K_RETURN" id "cinema_proximo"
        advance until "Fim da projeção com público"
        assert eval rw_cinema_resultado is True
        run Jump("rw_cinema_quadro_publico")
        pause until screen "cinema_quadro"
        keysym "K_SPACE" pos (20, 20)
        advance until "Fim da projeção com público"
        assert eval rw_cinema_resultado is True
