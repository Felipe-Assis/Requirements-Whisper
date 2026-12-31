# Extensões de Joseph, Vinícius e Kauã e os encontros da semana 7.
default rw_jv = {}

init python:
    RW_JV_DECISOES = ("joseph_relato", "joseph_recado", "st_pitch_corte", "co_kaua_agenda")

    def rw_jv_avaliacao():
        """O que estas cenas não podem tocar: decisões avaliadas, registros, favores, energia e, nos encontros, amizade."""
        amizades = {k: getattr(store, k) for k in dir(store) if k.startswith("amizade_")}
        return repr((aprendizagem, sorted(registros), amizades, favores_dados, energia_semana, chat_amizade_dada))

    def rw_jv_disponiveis():
        return {c: getattr(store, "disponivel_" + c) for c in ["joice"] + list(route_contact_ids())}

label rw_jv_cena:
    $ player_name, chosen_job, joice_conhecida = "Ana", rw_jv["rota"], rw_jv.get("joice", True)
    $ im_semana_atual, encontros_semana7 = rw_jv.get("semana", 7), dict(rw_jv.get("visitas", {}))
    $ set_time(*rw_jv.get("hora", (18, 0)))
    $ renpy.show("bg " + rw_jv.get("bg", "quarto_noite"))
    $ rw_contatos_trocados()
    python hide:
        for k, v in rw_jv.get("valores", {}).items():
            setattr(store, k, v)
    # Metade fora do ar: o encontro devolve o que encontrou.
    $ set_available(*list(route_contact_ids())[::2])
    $ disponivel_joice = True
    "Antes da cena."
    $ rw_jv["antes"], rw_jv["disp"], rw_jv["dia"] = rw_jv_avaliacao(), rw_jv_disponiveis(), game_hour * 60 + game_minute
    call expression rw_jv["label"] from _rw_jv_cena
    "Depois da cena."
    return

testsuite encontros_semana7:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        python hide:
            renpy._rw_jv_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
        $ _preferences.text_cps = 0
        $ _test.timeout = 25.0

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")

    teardown:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_jv_prefs

    testcase encontro_cada_escolha:
        parameter caso = [("saude", "Dizer que pode", "segue a receita de novo", "Antes de começar", "observar", 60),
                          ("saude", "Dizer que pode", "cozinha desta vez", "Testada por", "ela_faz", 60),
                          ("saude", "Dizer que pode", "Pôr mais caldo", "Antes de começar", "remendo", 60),
                          ("startup", "Voltar e ver", "Dizer o que a pessoa faz", "Pedir que ele diga", "acao", 100),
                          ("startup", "Voltar e ver", "Prometer o resultado", "Perguntar quem mais", "promessa", 100),
                          ("startup", "Voltar e ver", "Listar tudo", "Pedir que ele diga", "lista", 100),
                          ("corporativo", "Descer para o café", "Descobrir por que", "Perguntar quando", "perguntar", 100),
                          ("corporativo", "Descer para o café", "Rodar o script", "Perguntar o que ele", "limpar", 100),
                          ("corporativo", "Descer para o café", "Deixar como está", "Perguntar quando", "deixar", 100)]
        $ rw_jv_rota, rw_jv_a, rw_jv_b, rw_jv_c, rw_jv_valor, rw_jv_min = caso
        $ rw_jv_quem = {"saude": "saude_npc_recepcao", "startup": "st_ceo", "corporativo": "co_dev"}[rw_jv_rota]
        $ rw_jv = {"rota": rw_jv_rota, "label": "encontro_" + {"saude": "sonia", "startup": "vinicius", "corporativo": "kaua"}[rw_jv_rota]}
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        if eval rw_jv_rota == "saude":
            # A ligação para a Sônia tem suíte própria (evo_ligacoes).
            advance until screen "choice"
            click "Mandar uma foto da panela"
        advance until eval renpy.showing(rw_jv_quem) and not getattr(store, "disponivel_" + rw_jv_quem)
        # Joice só está na cozinha; na startup e no corporativo quem conversa é o jogador.
        assert eval bool(renpy.showing("joice")) == (rw_jv_rota == "saude") and disponivel_joice == (rw_jv_rota != "saude")
        advance until screen "choice"
        click expression rw_jv_b
        advance until screen "choice"
        click expression rw_jv_c
        advance until "Depois da cena."
        assert eval encontros_semana7 == {rw_jv_rota: rw_jv_valor}
        assert eval rw_jv_avaliacao() == rw_jv["antes"] and rw_jv_disponiveis() == rw_jv["disp"]
        # 18h na saída; startup e corporativo esperam escurecer, às 19h10, e gastam meia hora.
        assert eval game_hour * 60 + game_minute == rw_jv["dia"] + rw_jv_min
        assert eval not cam_ativo and not cg_ativa and not renpy.showing("joice") and not renpy.showing(rw_jv_quem)
        assert eval not any(renpy.get_screen(t) for t in ("loja_frase", "salao_clientes", "salao_antigo"))

    # O papel que Joice cita na semana 7 é escrito aqui, e sai com as mesmas três faltas.
    testcase almoco_em_que_sonia_escreve:
        parameter rw_jv_a = ["quase não cozinha", "porta da geladeira"]
        $ rw_jv = {"rota": "saude", "label": "almoco_sonia", "semana": 5, "bg": "escritorio_manha_quadro", "hora": (10, 0)}
        $ rw_jv_lido = []
        run Jump("rw_jv_cena")
        advance until eval renpy.showing("saude_npc_recepcao") and not disponivel_saude_npc_recepcao
        advance until eval (rw_jv_lido.append(_last_say_what or "") or "Tá tudo aí" in (_last_say_what or ""))
        assert screen "receita_sonia"
        advance until screen "choice"
        # O papel não pode cobrir as respostas.
        assert not screen "receita_sonia"
        click expression rw_jv_a
        advance until eval (rw_jv_lido.append(_last_say_what or "") or _last_say_what == "Depois da cena.")
        assert eval all(any(f in l for l in rw_jv_lido) for f in ("Caldo aos poucos", "‘Se der errado, me chama.’", "geladeira da república"))
        assert eval not any(f in l.lower() for l in rw_jv_lido for f in ("arbóreo", "quente", "concha"))
        assert eval rw_jv_avaliacao() == rw_jv["antes"] and rw_jv_disponiveis() == rw_jv["disp"] and not encontros_semana7
        assert eval (game_hour, game_minute) == (13, 30) and not cam_ativo
        assert eval not renpy.get_screen("receita_sonia") and not renpy.showing("saude_npc_recepcao")

    testcase almoco_salvar_desfazer_e_texto_maior:
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = True, 0, False
        $ rw_jv = {"rota": "saude", "label": "almoco_sonia", "semana": 5, "bg": "escritorio_manha_quadro", "hora": (10, 0)}
        run Jump("rw_jv_cena")
        advance until eval "Tá tudo aí" in (_last_say_what or "")
        assert eval plano_nome() == "refeitorio_almoco_sonia" and bool(renpy.get_screen("receita_sonia"))
        run FileSave("rw_jv", confirm=False)
        advance
        run FileLoad("rw_jv", confirm=False)
        pause until eval "Tá tudo aí" in (_last_say_what or "")
        assert eval plano_nome() == "refeitorio_almoco_sonia" and bool(renpy.get_screen("receita_sonia"))
        run Rollback()
        pause until eval "Tá tudo aí" not in (_last_say_what or "")
        advance until screen "choice"
        click "quase não cozinha"
        advance until "Depois da cena."
        assert eval rw_jv_disponiveis() == rw_jv["disp"] and not renpy.get_screen("receita_sonia")
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = renpy._rw_jv_prefs[0], renpy._rw_jv_prefs[2], renpy._rw_jv_prefs[3]

    testcase recusar_nao_guarda_nada:
        parameter caso = [("saude", "sonia", "Dizer que hoje"), ("startup", "vinicius", "Dizer que hoje"), ("corporativo", "kaua", "Mandar um abraço")]
        $ rw_jv = {"rota": caso[0], "label": "encontro_" + caso[1]}
        $ rw_jv_a = caso[2]
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        advance until "Depois da cena."
        assert eval not encontros_semana7 and rw_jv_avaliacao() == rw_jv["antes"] and rw_jv_disponiveis() == rw_jv["disp"]
        assert eval not any(renpy.showing(t) for t in ("joice", "st_ceo", "co_dev"))

    # Só a cozinha depende de conhecer Joice; os outros dois aparecem para todo mundo.
    testcase sem_conhecer_joice:
        parameter caso = [("saude", "sonia", False), ("startup", "vinicius", True), ("corporativo", "kaua", True)]
        $ rw_jv, rw_jv_aparece = {"rota": caso[0], "label": "encontro_" + caso[1], "joice": False}, caso[2]
        run Jump("rw_jv_cena")
        advance until "Antes da cena."
        advance until eval renpy.get_screen("choice") or _last_say_what == "Depois da cena."
        assert eval bool(renpy.get_screen("choice")) == rw_jv_aparece and not encontros_semana7

    testcase startup_tarde_da_noite_tem_ligacao:
        $ rw_jv = {"rota": "startup", "label": "encontro_vinicius", "hora": (20, 0)}
        run Jump("rw_jv_cena")
        advance until eval "escada do casarão" in (_last_say_what or "")
        assert eval game_hour == 20
        advance until screen "choice"
        click "Voltar e ver"
        advance until eval plano_nome() == "startup_coworking_noite"
        assert eval game_hour == 20

    testcase frase_da_loja_cabe:
        assert eval len(LOJA_FRASES["acao"]) == 67 and len(LOJA_FRASES["acao"]) <= LOJA_LIMITE < len(LOJA_FRASES["xampu"])

    testcase extensoes_cada_escolha:
        parameter caso = [("saude", "evolucao_joseph_renan", "escritorio_tarde_quadro", ("Com os passos", "diga o que gostou"), {"joseph_relato": "passos", "joseph_recado": "gostou"}),
                          ("saude", "evolucao_joseph_renan", "escritorio_tarde_quadro", ("favor corrigir", "só com o próprio nome"), {"joseph_relato": "curto", "joseph_recado": "nome"}),
                          ("saude", "evolucao_joseph_renan", "escritorio_tarde_quadro", ("correção pronta", "diga o que gostou"), {"joseph_relato": "correcao", "joseph_recado": "gostou"}),
                          ("startup", "evolucao_vinicius_caderno", "demo_day_coxia", ("O problema, quem volta",), {"st_pitch_corte": "essencial"}),
                          ("startup", "evolucao_vinicius_caderno", "demo_day_coxia", ("falando mais rápido",), {"st_pitch_corte": "rapido"}),
                          ("startup", "evolucao_vinicius_caderno", "demo_day_coxia", ("O mercado e os próximos",), {"st_pitch_corte": "mercado"}),
                          ("startup", "evolucao_vinicius_lata", "startup_terraco_noite", ("já viu o app",), {}),
                          ("startup", "evolucao_vinicius_lata", "startup_terraco_noite", ("quanto deu a pizza",), {}),
                          ("corporativo", "evolucao_kaua_salao", "compasso_escritorio_janela_tarde", ("Guarda uma cópia",), {"co_kaua_agenda": "cuidado"}),
                          ("corporativo", "evolucao_kaua_salao", "compasso_escritorio_janela_tarde", ("Reescreve tudo",), {"co_kaua_agenda": "reescrever"}),
                          ("corporativo", "evolucao_kaua_salao", "compasso_escritorio_janela_tarde", ("Tira a linha",), {"co_kaua_agenda": "apagar"})]
        $ rw_jv = {"rota": caso[0], "label": caso[1], "bg": caso[2], "semana": 4}
        $ rw_jv_opcoes, rw_jv_espera, rw_jv_ap = list(caso[3]), caso[4], repr(aprendizagem)
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_opcoes[0]
        if eval len(rw_jv_opcoes) > 1:
            advance until screen "choice"
            click expression rw_jv_opcoes[1]
        advance until "Depois da cena."
        assert eval {k: getattr(store, k) for k in RW_JV_DECISOES if getattr(store, k)} == rw_jv_espera
        assert eval game_hour * 60 + game_minute == rw_jv["dia"] and repr(aprendizagem) == rw_jv_ap
        assert eval not cam_ativo and rw_jv_disponiveis() == rw_jv["disp"] and not renpy.get_screen("salao_antigo")
        assert eval not any(renpy.showing(t) for t in ("developer_coding", "st_ceo", "co_dev"))

    # Cada desfecho com e sem a decisão anterior: vazio é save feito antes destas cenas.
    testcase desfechos_com_e_sem_memoria:
        parameter caso = [("saude", "evolucao_joseph_risoto", "escritorio_noite_bancada", {"joseph_relato": "passos"}, {"saude": "observar"}, "Obrigado por explicar", "agora diz"),
                          ("saude", "evolucao_joseph_risoto", "escritorio_noite_bancada", {}, {}, "todo mundo respondeu", "Quarenta minutos mexendo"),
                          ("startup", "evolucao_vinicius_despedida", "demo_day_coxia", {"st_pitch_corte": "essencial", "amizade_st_ceo": 8}, {}, "voltar pra visitar", "Meu caderno"),
                          ("startup", "evolucao_vinicius_despedida", "demo_day_coxia", {"amizade_st_ceo": 2}, {}, "teve um lápis no meio", "loja de aplicativos"),
                          ("corporativo", "evolucao_kaua_saida", "compasso_escritorio_noite", {"co_kaua_agenda": "apagar"}, {}, "O salão tá de pé", "toca até hoje"),
                          ("corporativo", "evolucao_kaua_saida", "compasso_escritorio_noite", {}, {}, "vai virar legado um dia", "seis pessoas")]
        $ rw_jv = {"rota": caso[0], "label": caso[1], "bg": caso[2], "visitas": caso[4], "semana": 8, "valores": caso[3]}
        $ rw_jv_frases, rw_jv_lido = [caso[5], caso[6]], []
        run Jump("rw_jv_cena")
        if eval rw_jv["visitas"] and rw_jv["label"] == "evolucao_joseph_risoto":
            advance until eval (rw_jv_lido.append(_last_say_what or "") or renpy.get_screen("choice"))
            click id "choice_opcao_0"
        advance until eval (rw_jv_lido.append(_last_say_what or "") or _last_say_what == "Depois da cena.")
        assert eval all(any(f in l for l in rw_jv_lido) for f in rw_jv_frases)
        assert eval not cam_ativo

    testcase palco_mostra_e_retira_a_ilustracao:
        $ rw_jv = {"rota": "startup", "label": "evolucao_vinicius_palco", "bg": "demo_day_coxia", "semana": 8}
        run Jump("rw_jv_cena")
        advance until eval "um lápis e três colunas" in (_last_say_what or "")
        assert eval cg_ativa == "st_vinicius_palco"
        advance until "Depois da cena."
        assert eval not cg_ativa and plano_nome() == "demo_day_coxia"

    testcase salvar_carregar_e_desfazer:
        parameter caso = [("saude", "sonia", "Dizer que pode", "segue a receita", "Esse aqui, do pote", "favor_republica_cozinha_noite", "saude_npc_recepcao"),
                          ("startup", "vinicius", "Voltar e ver", "Prometer", "isso é enorme", "startup_mesa_visita_noite", "st_ceo"),
                          ("corporativo", "kaua", "Descer para", "Descobrir", "um campo de cuidado", "cafe_torre_mesa_noite", "co_dev")]
        $ rw_jv = {"rota": caso[0], "label": "encontro_" + caso[1]}
        $ rw_jv_a, rw_jv_b, rw_jv_fala, rw_jv_bg, rw_jv_quem = caso[2:]
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        if eval rw_jv["rota"] == "saude":
            advance until screen "choice"
            click "Mandar uma foto da panela"
        advance until screen "choice"
        click expression rw_jv_b
        advance until eval rw_jv_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jv_bg and renpy.showing(rw_jv_quem)
        run FileSave("rw_jv", confirm=False)
        advance
        run FileLoad("rw_jv", confirm=False)
        pause until eval rw_jv_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jv_bg and renpy.showing(rw_jv_quem)
        run Rollback()
        pause until eval rw_jv_fala not in (_last_say_what or "")
        advance until eval rw_jv_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jv_bg and rw_jv["rota"] in encontros_semana7

    testcase sem_transicoes_e_texto_maior:
        parameter caso = [("saude", "sonia", ("Dizer que pode", "Pôr mais caldo", "Testada por")), ("startup", "vinicius", ("Voltar e ver", "Listar tudo", "Pedir que")), ("corporativo", "kaua", ("Descer para", "Rodar o script", "Perguntar quando"))]
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = True, 0, False
        $ rw_jv = {"rota": caso[0], "label": "encontro_" + caso[1]}
        $ rw_jv_a, rw_jv_b, rw_jv_c = caso[2]
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        if eval rw_jv["rota"] == "saude":
            advance until screen "choice"
            click "Mandar uma foto da panela"
        advance until screen "choice"
        click expression rw_jv_b
        advance until screen "choice"
        click expression rw_jv_c
        advance until "Depois da cena."
        assert eval rw_jv["rota"] in encontros_semana7 and not cam_ativo
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = renpy._rw_jv_prefs[0], renpy._rw_jv_prefs[2], renpy._rw_jv_prefs[3]
