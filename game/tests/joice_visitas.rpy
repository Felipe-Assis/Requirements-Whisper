# Extensões de Joseph, Vinícius e Kauã e os encontros com Joice na semana 7.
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
    $ im_semana_atual, joice_visitas = rw_jv.get("semana", 7), dict(rw_jv.get("visitas", {}))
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

testsuite joice_visitas:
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
        parameter caso = [("saude", "Passar lá", "segue a receita de novo", "Antes de começar", "observar", "saude_linha", "antes", 60),
                          ("saude", "Passar lá", "cozinha desta vez", "Testada por", "ele_faz", "saude_linha", "testada", 60),
                          ("saude", "Passar lá", "Pôr mais caldo", "Antes de começar", "remendo", "saude_linha", "antes", 60),
                          ("startup", "Descer para abrir", "Dizer o que a pessoa faz", "Pedir que ele diga", "acao", "startup_fim", "gravar", 60),
                          ("startup", "Descer para abrir", "Prometer o resultado", "Perguntar quem mais", "promessa", "startup_fim", "leitor", 60),
                          ("startup", "Descer para abrir", "Listar tudo", "Pedir que ele diga", "lista", "startup_fim", "gravar", 60),
                          ("corporativo", "Descer para o café", "Descobrir por que", "Perguntar quando", "perguntar", "corporativo_fim", "mostrar", 30),
                          ("corporativo", "Descer para o café", "Rodar o script", "Perguntar o que ele", "limpar", "corporativo_fim", "garoto", 30),
                          ("corporativo", "Descer para o café", "Deixar como está", "Perguntar quando", "deixar", "corporativo_fim", "mostrar", 30)]
        $ rw_jv_rota, rw_jv_a, rw_jv_b, rw_jv_c, rw_jv_v1, rw_jv_k2, rw_jv_v2, rw_jv_min = caso
        $ rw_jv_quem = {"saude": "developer_coding", "startup": "st_ceo", "corporativo": "co_dev"}[rw_jv_rota]
        $ rw_jv = {"rota": rw_jv_rota, "label": "joice_visita_" + {"saude": "joseph", "startup": "vinicius", "corporativo": "kaua"}[rw_jv_rota]}
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        advance until eval renpy.showing("joice") and renpy.showing(rw_jv_quem)
        assert eval not disponivel_joice and not getattr(store, "disponivel_" + rw_jv_quem)
        advance until screen "choice"
        click expression rw_jv_b
        advance until screen "choice"
        click expression rw_jv_c
        advance until "Depois da cena."
        assert eval joice_visitas == {rw_jv_rota: rw_jv_v1, rw_jv_k2: rw_jv_v2}
        assert eval rw_jv_avaliacao() == rw_jv["antes"] and rw_jv_disponiveis() == rw_jv["disp"]
        # 18h na saída; startup espera até 18h30 e gasta meia hora.
        assert eval game_hour * 60 + game_minute == rw_jv["dia"] + rw_jv_min
        assert eval not cam_ativo and not cg_ativa and not renpy.showing("joice") and not renpy.showing(rw_jv_quem)
        assert eval not any(renpy.get_screen(t) for t in ("loja_frase", "salao_clientes", "salao_antigo"))

    testcase recusar_nao_guarda_nada:
        parameter caso = [("saude", "joseph", "Rir e deixar"), ("startup", "vinicius", "Dizer que hoje"), ("corporativo", "kaua", "Mandar um abraço")]
        $ rw_jv = {"rota": caso[0], "label": "joice_visita_" + caso[1]}
        $ rw_jv_a = caso[2]
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        advance until "Depois da cena."
        assert eval not joice_visitas and rw_jv_avaliacao() == rw_jv["antes"] and rw_jv_disponiveis() == rw_jv["disp"]
        assert eval not renpy.showing("joice")

    testcase so_com_joice_conhecida_e_uma_vez:
        parameter caso = [("saude", "joseph"), ("startup", "vinicius"), ("corporativo", "kaua")]
        $ rw_jv = {"rota": caso[0], "label": "joice_visita_" + caso[1], "joice": False}
        run Jump("rw_jv_cena")
        advance until "Antes da cena."
        advance
        pause until screen "say"
        assert eval _last_say_what == "Depois da cena." and not joice_visitas
        $ joice_conhecida = True
        assert eval joice_visita_pode(chosen_job)
        $ joice_visitas[chosen_job] = "x"
        assert eval not joice_visita_pode(chosen_job)

    testcase startup_tarde_da_noite_tem_ligacao:
        $ rw_jv = {"rota": "startup", "label": "joice_visita_vinicius", "hora": (20, 0)}
        run Jump("rw_jv_cena")
        advance until eval "escada do casarão" in (_last_say_what or "")
        assert eval game_hour == 20
        advance until screen "choice"
        click "Descer para abrir"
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
                          ("corporativo", "evolucao_kaua_salao", "compasso_escritorio_janela_tarde", ("Apaga o aviso",), {"co_kaua_agenda": "apagar"})]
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
        parameter caso = [("saude", "evolucao_joseph_risoto", "escritorio_noite_bancada", {"joseph_relato": "passos"}, {"saude": "observar"}, "Obrigado por explicar", "receita nova"),
                          ("saude", "evolucao_joseph_risoto", "escritorio_noite_bancada", {}, {}, "todo mundo respondeu", "Quarenta minutos, uma concha"),
                          ("startup", "evolucao_vinicius_despedida", "demo_day_coxia", {"st_pitch_corte": "essencial", "amizade_st_ceo": 8}, {}, "voltar para visitar", "Meu caderno"),
                          ("startup", "evolucao_vinicius_despedida", "demo_day_coxia", {"amizade_st_ceo": 2}, {}, "tinha um lápis no meio", "loja de aplicativos"),
                          ("corporativo", "evolucao_kaua_saida", "compasso_escritorio_noite", {"co_kaua_agenda": "apagar"}, {}, "O salão está de pé", "Toca até hoje"),
                          ("corporativo", "evolucao_kaua_saida", "compasso_escritorio_noite", {}, {}, "o legado de alguém", "seis pessoas")]
        $ rw_jv = {"rota": caso[0], "label": caso[1], "bg": caso[2], "visitas": caso[4], "semana": 8, "valores": caso[3]}
        $ rw_jv_frases, rw_jv_lido = [caso[5], caso[6]], []
        run Jump("rw_jv_cena")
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
        parameter caso = [("saude", "joseph", "Passar lá", "segue a receita", "Este aqui, do pote", "favor_republica_cozinha_noite", "developer_coding"),
                          ("startup", "vinicius", "Descer para abrir", "Prometer", "isso é enorme", "startup_coworking_mesa_noite", "st_ceo"),
                          ("corporativo", "kaua", "Descer para", "Descobrir", "um campo de cuidado", "cafe_torre_mesa_noite", "co_dev")]
        $ rw_jv = {"rota": caso[0], "label": "joice_visita_" + caso[1]}
        $ rw_jv_a, rw_jv_b, rw_jv_fala, rw_jv_bg, rw_jv_quem = caso[2:]
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        advance until screen "choice"
        click expression rw_jv_b
        advance until eval rw_jv_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jv_bg and renpy.showing("joice") and renpy.showing(rw_jv_quem)
        run FileSave("rw_jv", confirm=False)
        advance
        run FileLoad("rw_jv", confirm=False)
        pause until eval rw_jv_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jv_bg and renpy.showing("joice") and renpy.showing(rw_jv_quem)
        run Rollback()
        pause until eval rw_jv_fala not in (_last_say_what or "")
        advance until eval rw_jv_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_jv_bg and rw_jv["rota"] in joice_visitas

    testcase sem_transicoes_e_texto_maior:
        parameter caso = [("saude", "joseph", ("Passar lá", "Pôr mais caldo", "Testada por")), ("startup", "vinicius", ("Descer para abrir", "Listar tudo", "Pedir que")), ("corporativo", "kaua", ("Descer para", "Rodar o script", "Perguntar quando"))]
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = True, 0, False
        $ rw_jv = {"rota": caso[0], "label": "joice_visita_" + caso[1]}
        $ rw_jv_a, rw_jv_b, rw_jv_c = caso[2]
        run Jump("rw_jv_cena")
        advance until screen "choice"
        click expression rw_jv_a
        advance until screen "choice"
        click expression rw_jv_b
        advance until screen "choice"
        click expression rw_jv_c
        advance until "Depois da cena."
        assert eval rw_jv["rota"] in joice_visitas and not cam_ativo
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = renpy._rw_jv_prefs[0], renpy._rw_jv_prefs[2], renpy._rw_jv_prefs[3]
