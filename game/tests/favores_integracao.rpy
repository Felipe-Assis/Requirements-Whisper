# Núcleo dos favores no motor: mapa, custo, ordem, posse, salvar/carregar e
# desfazer. As narrativas têm suíte própria (favores_historias). Para rodar:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test favores_integracao --savedir "<projeto>/.test-saves"
default rw_fi_rodadas = 0

label rw_fi_interior:
    $ rw_fi_rodadas += 1
    call screen im_interior(im_semana_atual)
    if _return == "mapa":
        "Retorno das salas."
        return
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        call im_visitar(im_semana_atual, _return[1]) from _rw_fi_visitar
    else:
        call im_executar(im_semana_atual, _return) from _rw_fi_executar
    jump rw_fi_interior

label rw_fi_presente:
    $ favor_iniciar("portfolio")
    menu:
        "Receber a lembrança":
            $ favor_entregar("portfolio", "nara_zine")
        "Agradecer sem receber":
            pass
    $ favor_concluir("portfolio", "revisao_recebida_por_nara")
    "Fim do presente."
    return

label rw_fi_mapa:
    call screen im_mapa(im_semana_atual)
    "Fim do mapa de teste."
    return

label rw_fi_epilogo:
    call favores_epilogo_oferecer from _rw_fi_epilogo_um
    call favores_epilogo_oferecer from _rw_fi_epilogo_dois
    "Fim do epílogo de teste."
    return

testsuite favores_integracao:
    before testcase:
        python hide:
            renpy._rw_fi_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ favores_itens = {}
        $ favores_epilogo_visto = False
        $ joice_conhecida = True
        $ joice_entrada_semana = 1
        $ im_iniciar(3)
        $ im_local = "campus_sala"
        $ im_mostrar_local({"poi": "campus_sala"})
        $ im_minutos = 240
        $ energia_semana = 8

    after testcase:
        $ rw_fh_piloto.desligar()
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_fi_prefs
            del renpy._rw_fi_prefs

    testcase mapa_so_oferece_etapas_abertas_na_semana:
        assert eval {o["alvo"] for o in im_opcoes(3, todas=True) if o["acao"] == "favor"} == {"mostra:preparar", "prova:preparar", "jantar:preparar", "portfolio:preparar", "catalogo:preparar", "academia:preparar", "copa_aterro:combinar", "pagina_joice:preparar", "robo:preparar"}
        assert eval not [o for o in im_opcoes(3, todas=True) if o["acao"] == "favor" and o["alvo"] == "concurso_joice:preparar"]
        assert eval not favores_aceitos

    testcase tres_rotas_sem_favores_nada_muda_nas_duas_primeiras_semanas:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ im_iniciar(2)
        assert eval not [o for o in im_opcoes(2, todas=True) if o["acao"] == "favor"]
        assert eval not [p for p in im_pois(2) if p["id"].startswith("favor_")]
        assert eval len(MAPA_LUGARES) == 18
        assert eval not im_validar_mapa()
        assert eval not im_validar_dados(rota)

    testcase convite_adiado_nao_cobra_e_aceito_cobra_uma_vez:
        $ rw_fi_antes = (game_hour, game_minute, im_minutos, energia_semana)
        run Jump("rw_fi_interior")
        pause until screen "im_interior"
        click id "im_acao_campus_sala_favor_mostra:preparar"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Conferir a agenda e decidir depois"
        advance until screen "im_interior"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fi_antes
        assert eval not favores_aceitos and favor_estado("mostra")["escolhas"]["convite"] == "adiado"
        assert eval "mostra:preparar" in [o["alvo"] for o in im_opcoes(3) if o["acao"] == "favor"]
        $ rw_fh_piloto.ligar(0)
        click id "im_acao_campus_sala_favor_mostra:preparar"
        pause until eval rw_fi_rodadas == 3 timeout 90
        $ rw_fh_piloto.desligar()
        assert eval favor_aceito("mostra") and favor_estado("mostra")["etapas"] == ["preparar"]
        assert eval (im_minutos, energia_semana) == (rw_fi_antes[2] - 30, rw_fi_antes[3])
        assert eval game_hour * 60 + game_minute == rw_fi_antes[0] * 60 + rw_fi_antes[1] + 30
        assert eval "mostra:preparar" not in [o["alvo"] for o in im_opcoes(3) if o["acao"] == "favor"]
        assert eval "mostra:evento" not in [o["alvo"] for o in im_opcoes(3, todas=True) if o["acao"] == "favor"]
        assert eval not favor_estado("mostra")["concluido"]

    testcase etapa_interrompida_e_cobrada_uma_vez:
        $ im_local = "favor_galeria_corredor"
        $ im_mostrar_local({"poi": "favor_galeria_corredor"})
        $ rw_fi_antes = (im_minutos, energia_semana)
        run Jump("rw_fi_interior")
        pause until screen "im_interior"
        click id "im_acao_favor_galeria_corredor_favor_portfolio:preparar"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        keysym "K_ESCAPE"
        advance until eval bool(renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope.get("opcoes"))
        keysym "K_ESCAPE"
        advance until screen "im_interior"
        assert eval favor_aceito("portfolio") and "preparar" not in favor_estado("portfolio")["etapas"]
        assert eval (im_minutos, energia_semana) == (rw_fi_antes[0] - 45, rw_fi_antes[1] - 1)
        assert eval not favor_estado("portfolio")["concluido"]
        keysym "K_ESCAPE"
        advance until "Retorno das salas."
        $ im_encerrar(3)
        $ im_iniciar(4)
        $ im_local = "favor_galeria_corredor"
        assert eval [(o["min_acao"], o["energia"]) for o in im_opcoes(4) if o["acao"] == "favor" and o["alvo"] == "portfolio:preparar"] == [(0, 0)]

    testcase recusar_fecha_o_convite_sem_custo:
        $ rw_fi_antes = (game_hour, game_minute, im_minutos, energia_semana)
        run Jump("rw_fi_interior")
        pause until screen "im_interior"
        click id "im_acao_campus_sala_favor_prova:preparar"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until screen "choice"
        click "Recusar este favor"
        advance until screen "im_interior"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fi_antes
        assert eval not [o for o in im_opcoes(3) if o["alvo"] == "prova:preparar"]
        assert eval not favores_aceitos

    testcase presente_so_uma_vez_com_rollback:
        run Jump("rw_fi_presente")
        advance until screen "choice"
        click "Receber a lembrança"
        pause until "Fim do presente."
        assert eval favor_estado("portfolio")["itens"] == ["nara_zine"] and favor_estado("portfolio")["concluido"]
        run Rollback()
        pause until screen "choice"
        assert eval "nara_zine" not in favores_itens and favor_estado("portfolio")["itens"] == []
        assert eval not favor_estado("portfolio")["concluido"]
        click "Receber a lembrança"
        pause until "Fim do presente."
        assert eval list(favores_itens) == ["nara_zine"]
        assert eval not favor_entregar("portfolio", "nara_zine")

    testcase presente_e_conclusao_persistem_em_save_e_load:
        run Jump("rw_fi_presente")
        advance until screen "choice"
        click "Receber a lembrança"
        pause until "Fim do presente."
        run FileSave("rw_fi", confirm=False)
        pause 0.3
        $ favores_itens = {}
        $ favores_dados = {}
        run FileLoad("rw_fi", confirm=False)
        pause until eval "nara_zine" in favores_itens timeout 10
        assert eval favor_estado("portfolio")["concluido"] and favor_estado("portfolio")["itens"] == ["nara_zine"]
        assert eval not favor_entregar("portfolio", "nara_zine") and not favor_concluir("portfolio", "outra")

    testcase mochila_e_notebook_so_mostram_o_que_existe:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("portfolio")
        $ favor_entregar("portfolio", "nara_zine")
        run Hide("favor_aceito_aviso")
        run Show("inventory_screen")
        pause until screen "inventory_screen"
        assert eval [i["id"] for i in favores_mochila_dados()] == ["nara_zine"]
        pause 0.3
        screenshot rw_insp.cap("favores_mochila", maior)
        click id "inventory_fechar"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_favores"
        pause 0.3
        screenshot rw_insp.cap("favores_notebook", maior)
        assert eval len(favores_painel_dados()) == 1 and favores_painel_dados()[0]["objetos"][0][0] == "As casas acordadas · exemplar de Nara"

    testcase portas_e_objetos_da_galeria_por_mouse_e_teclado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_local = "favor_galeria_corredor"
        $ im_mostrar_local({"poi": "favor_galeria_corredor"})
        $ rw_fi_antes = (game_hour, game_minute, im_minutos, energia_semana)
        run Jump("rw_fi_interior")
        pause until screen "im_interior"
        assert screen "favor_portas_overlay"
        pause 0.3
        screenshot rw_insp.cap("favores_galeria_corredor", maior)
        run Function(renpy.set_focus, "favor_portas_overlay", "favor_porta_favor_galeria_balcao")
        keysym "K_RETURN"
        pause until eval im_local == "favor_galeria_balcao" and renpy.get_screen("im_interior")
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fi_antes
        assert not screen "im_mapa"
        click id "favor_explorar_entrada"
        pause until screen "favor_explorar"
        click id "favor_objeto_luminaria"
        pause 0.3
        screenshot rw_insp.cap("favores_galeria_balcao_objetos", maior)
        keysym "K_ESCAPE"
        pause until not screen "favor_explorar"
        assert eval (game_hour, game_minute, im_minutos, energia_semana) == rw_fi_antes

    testcase sala_reservada_so_na_janela_combinada:
        $ favor_iniciar("academia")
        $ favor_concluir("academia", "pagina_e_quadro_conferidos")
        $ favor_escolher("academia", "acesso", True)
        assert eval "favor_academia_estudio" not in [p["id"] for p in im_pois(3)]
        $ im_encerrar(3)
        $ im_iniciar(5)
        assert eval "favor_academia_estudio" in [p["id"] for p in im_pois(5)]
        assert eval [o["alvo"] for o in im_opcoes(5, todas=True) if o["poi"] == "favor_academia_estudio"] == ["academia:continuidade"]
        $ favor_escolher("academia", "acesso", False)
        assert eval "favor_academia_estudio" not in [p["id"] for p in im_pois(5)]

    testcase epilogo_so_para_quem_tem_o_que_lembrar:
        run Jump("rw_fi_epilogo")
        advance until "Fim do epílogo de teste."
        assert eval not favores_epilogo_visto
        $ favor_iniciar("prova")
        $ favor_concluir("prova", "entrega_e_devolutiva")
        run Jump("rw_fi_epilogo")
        advance until "Fim do epílogo de teste."
        assert eval favores_epilogo_visto

    testcase capturas_das_salas_com_objetos:
        parameter sala = ["favor_galeria_corredor", "favor_galeria_balcao", "favor_academia_recepcao", "favor_mercado_atelie", "favor_cine_foyer", "favor_pontes_sala", "favor_praca", "favor_republica_cozinha"]
        python hide:
            for fid in ("feira", "jantar", "concurso_joice", "cineclube", "animais", "academia", "portfolio"):
                favor_iniciar(fid)
            favor_escolher("portfolio", "abertura", "tema")
            favor_retornar("portfolio", "preparar")
            favor_retornar("concurso_joice", "confirmar")
            favor_concluir("jantar", "refeicao_e_tarefa")
        run Hide("favor_aceito_aviso")
        $ im_semana_atual = 7
        $ im_local = sala
        assert eval len(favor_objetos_visiveis(sala)) >= 1
        run Show("favor_explorar", sala=sala)
        pause until screen "favor_explorar"
        pause 0.3
        screenshot rw_insp.cap("favores_sala_" + sala)
        run Hide("favor_explorar")

    testcase quarto_guarda_o_objeto_e_ele_nao_volta_depois_de_sair:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        python hide:
            for fid, item in (("foto_joice", "foto_joice_bilhete"), ("varal_chuva", "varal_impressao"), ("portfolio", "nara_zine")):
                favor_iniciar(fid)
                favor_entregar(fid, item)
            favor_escolher("foto_joice", "destino_presente", "quarto")
            favor_escolher("varal_chuva", "destino_impressao", "quarto")
        run Hide("favor_aceito_aviso")
        assert eval len(favor_quarto_desenho()) == 2 and [i["id"] for i in favores_mochila_dados()] == ["nara_zine"]
        # Em qualquer cena que mostre o quarto, os objetos aparecem.
        run Function(renpy.scene)
        run Function(renpy.show, "bg quarto_manha")
        run Hide("say")
        pause 0.4
        assert screen "favores_quarto_ambiente"
        screenshot rw_insp.cap("favores_quarto_cena", maior)
        # A sala do mapa deixa mover o mesmo objeto, sem criar outro.
        $ im_semana_atual = 5
        $ im_local = "favor_quarto"
        assert eval "favor_quarto" in [p["id"] for p in im_pois(5)]
        run Show("favor_explorar", sala="favor_quarto")
        pause until screen "favor_explorar"
        click id "favor_lista_nara_zine"
        click id "favor_mover_item"
        pause 0.3
        screenshot rw_insp.cap("favores_quarto_explorar", maior)
        assert eval len(favor_quarto_desenho()) == 3 and favores_mochila_dados() == []
        click id "favor_lista_varal_impressao"
        click id "favor_mover_item"
        assert eval len(favor_quarto_desenho()) == 2 and [i["id"] for i in favores_mochila_dados()] == ["varal_impressao"]
        assert eval sorted(i for i, r in favores_itens.items() if r.get("destino") == "quarto") == ["foto_joice_bilhete", "nara_zine"]
        # Quem sai por troca ou devolução não volta à parede, nem depois de carregar um save.
        run FileSave("rw_fi_quarto", confirm=False)
        pause 0.3
        $ favores_itens = {}
        run FileLoad("rw_fi_quarto", confirm=False)
        pause until eval len(favor_quarto_desenho()) == 2 timeout 10
        assert eval sorted(i for i, r in favores_itens.items() if r.get("destino") == "quarto") == ["foto_joice_bilhete", "nara_zine"]
        assert eval favores_itens["varal_impressao"].get("destino") == "mochila"

    testcase balao_do_mapa_mostra_quem_esta_por_um_favor_aceito:
        $ im_semana_atual = 4
        assert eval not [p for p in im_mapa_estado(4)["lugares"]["galeria"]["pessoas"]]
        $ favor_iniciar("portfolio")
        run Hide("favor_aceito_aviso")
        assert eval [p["nome"] for p in im_mapa_estado(4)["lugares"]["galeria"]["pessoas"]] == ["Nara"]
        assert eval not [p for p in im_mapa_estado(4)["lugares"]["academia"]["pessoas"]]
        $ im_local = "mesa"
        run Jump("rw_fi_mapa")
        pause until screen "im_mapa"
        pause 0.4
        screenshot rw_insp.cap("favores_mapa_baloes")
        $ favor_retornar("portfolio", "preparar")
        $ favor_retornar("portfolio", "retorno")
        assert eval not [p for p in im_mapa_estado(4)["lugares"]["galeria"]["pessoas"]]

    testcase blocos_das_19h_oferecem_favores_com_fundo_noturno:
        $ set_time(19, 20)
        $ im_local = "favor_galeria_corredor"
        assert eval [o["alvo"] for o in im_opcoes(3, todas=True) if o["acao"] == "favor" and o["poi"] == "favor_galeria_corredor"] == ["portfolio:preparar"]
        assert eval [p["estado"] for p in im_pois(3) if p["id"] == "favor_praca"] == ["aberto"]
        assert eval im_poi_bg("favor_galeria_corredor", 3) == "favor_galeria_corredor_noite"
        assert eval im_poi_bg("favor_academia_recepcao", 3) == "favor_academia_recepcao_noite"
        assert eval renpy.has_image("bg favor_galeria_corredor_noite") and renpy.has_image("bg favor_praca_noite")
        $ set_time(15, 0)
        assert eval im_poi_bg("favor_galeria_corredor", 3) == "favor_galeria_corredor"
        assert eval im_poi_bg("favor_academia_recepcao", 3) == "favor_academia_recepcao_tarde"

    testcase cabine_e_mesa_de_artistas_so_na_visita_combinada_e_com_porta:
        $ favor_iniciar("cineclube")
        $ favor_concluir("cineclube", "formato_realizado")
        $ favor_iniciar("portfolio")
        $ favor_concluir("portfolio", "revisao_recebida_por_nara")
        $ favor_escolher("cineclube", "acesso", True)
        $ favor_escolher("portfolio", "acesso", True)
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        $ im_encerrar(3)
        $ im_iniciar(4)
        $ im_local = "favor_cine_sala"
        assert eval "favor_cine_cabine" not in [p["id"] for p in im_pois(4)] and "favor_galeria_mesa" not in [p["id"] for p in im_pois(4)]
        $ im_encerrar(4)
        $ im_iniciar(7)
        $ im_local = "favor_cine_sala"
        assert eval "favor_cine_cabine" in [p["id"] for p in im_pois(7)] and "favor_galeria_mesa" in [p["id"] for p in im_pois(7)]
        assert eval [d for d, _r, _n in favor_portas("favor_cine_sala", 7)] == ["favor_cine_foyer", "favor_cine_cabine"]
        $ im_local = "favor_galeria_corredor"
        assert eval [d for d, _r, _n in favor_portas("favor_galeria_corredor", 7)] == ["favor_galeria_balcao", "favor_galeria_mesa"]
        assert eval sorted(o["alvo"] for o in im_opcoes(7, todas=True) if o["poi"] in ("favor_cine_cabine", "favor_galeria_mesa")) == ["cineclube:continuidade", "portfolio:continuidade"]

    testcase resumo_do_tempo_livre_so_conta_amizade_que_subiu_de_verdade:
        $ amizade_joice = 9.5
        $ rw_fi_antes = dict(im_registro_bloco()["amizade"])
        $ rw_fi_ganho = im_amizade("joice", 1.0)
        assert eval rw_fi_ganho == 0.5 and amizade_joice == 10 and im_registro_bloco()["amizade"].get("joice") == 0.5
        $ rw_fi_ganho = im_amizade("joice", 0.5)
        assert eval rw_fi_ganho == 0.0 and amizade_joice == 10 and im_registro_bloco()["amizade"].get("joice") == 0.5

    testcase mochila_mostra_camera_tigela_e_caderno_com_arte_real:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 8
        python hide:
            favor_iniciar("campus_avesso")
            favor_iniciar("foto_joice")
            favor_iniciar("voluntariado")
            favor_emprestar("campus_avesso", "campus_camera", "Campus", 8)
            favor_emprestar("foto_joice", "jardim_tigela", "Responsável pelo jardim", 8)
            favor_entregar("voluntariado", "pontes_caderno")
        run Hide("favor_aceito_aviso")
        assert eval [i["id"] for i in favores_mochila_dados()] == ["campus_camera", "jardim_tigela", "pontes_caderno"]
        assert eval all(i["imagem"] and renpy.loadable(i["imagem"]) for i in favores_mochila_dados())
        assert eval [i["imagem"] for i in favores_mochila_dados()] == ["images/favores/objetos/campus_camera.png", "images/favores/objetos/jardim_tigela.png", "images/favores/objetos/pontes_caderno_amarelo.png"]
        run Show("inventory_screen")
        pause until screen "inventory_screen"
        pause 0.5
        screenshot rw_insp.cap("favores_mochila_tres_objetos", maior)
        click id "inventory_fechar"

# Captura única do menu principal (capa) para conferir título e botões sem cortar nem sobrepor.
testsuite capa_menu_principal:
    enabled False
    before testcase:
        python hide:
            renpy._rw_capa_prefs = (persistent.texto_maior, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.transitions = 0

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.transitions = renpy._rw_capa_prefs
            del renpy._rw_capa_prefs

    testcase capa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        pause 0.6
        screenshot rw_insp.cap("menu_principal_capa", maior)
