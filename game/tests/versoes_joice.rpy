# "Final, agora vai" (favor versoes_joice) e os planos novos de Joice.
default rw_vj = {}

label rw_versoes_joice:
    $ player_name, chosen_job = "Ana", rw_vj["rota"]
    $ im_semana_atual, im_local, im_bloco_atual = rw_vj["semana"], rw_vj["poi"], "principal"
    $ joice_conhecida, joice_entrada_semana, joice_convite_casa, joice_encontros = True, 1, True, {}
    python:
        for cid in AMIGOS_DATA:
            setattr(store, "contato_" + cid, True)
    $ set_time(rw_vj["hora"], 0)
    $ im_mostrar_local({"poi": im_local})
    $ rw_vj["antes"] = tuple(renpy.get_attributes("bg") or ())
    "Antes da cena."
    if rw_vj["etapa"]:
        call favor_historia_versoes_joice(rw_vj["etapa"]) from _rw_versoes_joice
        $ rw_vj["ok"] = _return
    else:
        call joice_encontro from _rw_versoes_joice_encontro
    "Depois da cena."
    return

testsuite versoes_joice:
    setup:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        python hide:
            renpy._rw_vj_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento)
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
        $ favores_dados, favores_aceitos, favores_itens = {}, {}, {}

    teardown:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, persistent.vida_movimento = renpy._rw_vj_prefs

    testcase convite_segue_calendario:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job, im_bloco_atual, joice_conhecida = rota, "principal", True
        $ im_semana_atual = 3
        assert eval favor_etapa_bloqueio(favor_alvo("versoes_joice:preparar")) == "janela"
        $ im_semana_atual = 4
        assert eval favor_etapa_bloqueio(favor_alvo("versoes_joice:preparar")) is None
        assert eval favor_etapa_bloqueio(favor_alvo("versoes_joice:retorno")) == "janela"
        $ joice_conhecida = False
        assert eval favor_etapa_bloqueio(favor_alvo("versoes_joice:preparar")) == "joice"
        $ joice_conhecida, im_semana_atual = True, 6
        # A casa dela só aparece com a visita combinada.
        assert eval favor_etapa_bloqueio(favor_alvo("versoes_joice:continuidade")) == "conclusao"
        assert eval favor_poi_estado(im_poi("favor_joice_mesa"), 6) is None

    testcase recuperar_cada_caminho:
        parameter caso = [("Parar de salvar", "historico"), ("Aumentar a imagem", "ampliar"), ("Copiar a pasta", "pendrive")]
        $ rw_vj = {"rota": "startup", "semana": 4, "poi": "campus_sala", "hora": 15, "etapa": "preparar"}
        $ rw_vj_texto, rw_vj_valor = caso
        $ rw_vj_avaliacao = (repr(aprendizagem), repr(registros))
        run Jump("rw_versoes_joice")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "versoes_comparar"
        click id "versao_ontem"
        assert eval renpy.get_screen("versoes_comparar").scope["atual"] == "ontem"
        click id "versoes_fechar"
        advance until screen "choice"
        click expression rw_vj_texto
        assert eval favor_historia_valor("versoes_joice", "recuperar") == rw_vj_valor
        # Todo caminho chega ao mesmo desfecho: o original volta e ninguém perde nada.
        advance until "a versão de ontem desce para a pasta"
        assert eval renpy.showing("versoes_tela") and plano_nome() == "laboratorio_monitor"
        advance until screen "choice"
        click "Combinar um dia fixo"
        advance until "Depois da cena."
        assert eval rw_vj["ok"] is True and favor_estado("versoes_joice")["etapas"] == ["preparar"]
        assert eval not favor_estado("versoes_joice")["concluido"]
        assert eval (repr(aprendizagem), repr(registros)) == rw_vj_avaliacao
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_vj["antes"] and not cam_ativo
        assert eval not any(renpy.showing(t) for t in FAVORES_TAGS_CENA)

    testcase adiar_e_recusar_saem_limpo:
        parameter resposta = ["Conferir a agenda e decidir depois", "Recusar este favor"]
        $ rw_vj = {"rota": "saude", "semana": 4, "poi": "campus_sala", "hora": 19, "etapa": "preparar"}
        run Jump("rw_versoes_joice")
        advance until screen "choice"
        click expression resposta
        advance until "Depois da cena."
        assert eval rw_vj["ok"] is False and not favor_aceito("versoes_joice")
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_vj["antes"] and not cam_ativo

    testcase conferir_cada_caminho:
        parameter caso = [("Restaurar um desenho", "restaurar"), ("Confiar no aviso", "aviso"), ("Contar os arquivos", "contar")]
        $ rw_vj = {"rota": "corporativo", "semana": 5, "poi": "favor_cafe_esquina", "hora": 15, "etapa": "retorno"}
        $ rw_vj_texto, rw_vj_valor = caso
        $ favor_iniciar("versoes_joice")
        run Jump("rw_versoes_joice")
        advance until screen "choice"
        assert eval renpy.showing("joice_movel")
        click expression rw_vj_texto
        assert eval favor_historia_valor("versoes_joice", "conferir") == rw_vj_valor
        advance until "Desta vez, o molde abre"
        advance until screen "choice"
        click "Aceitar a lembrança"
        advance until screen "choice"
        click "Quero ver se dá pra marcar"
        advance until "Depois da cena."
        assert eval favor_estado("versoes_joice")["concluido"] and favores_itens["versoes_etiqueta"]["estado"] == "posse"
        assert eval favor_item_imagem("versoes_etiqueta") is not None
        assert eval favor_historia_recordacao("versoes_joice")
        $ im_semana_atual = 6
        assert eval favor_etapa_bloqueio(favor_alvo("versoes_joice:continuidade")) is None

    # Cada caso: etapa, semana, lugar, hora, fala, fundo e o que está na tela.
    testcase salvar_carregar_e_desfazer:
        parameter caso = [
            ("preparar", 4, "campus_sala", 15, "Não me deixa fechar", "campus_sala_quadro", ("joice",)),
            ("preparar", 4, "campus_sala", 19, "Olha isso. Mil", "laboratorio_monitor", ("joice", "versoes_tela")),
            ("retorno", 5, "favor_cafe_esquina", 19, "Só que o programa disse", "cafe_esquina_noite", ("joice", "joice_movel")),
            ("continuidade", 6, "favor_joice_mesa", 15, "Agora dá para voltar", "joice_escrivaninha_tarde", ("joice", "versoes_tela")),
            ("continuidade", 6, "favor_joice_mesa", 19, "Agora dá para voltar", "joice_escrivaninha_noite", ("joice", "versoes_tela")),
        ]
        $ rw_vj_etapa, rw_vj_semana, rw_vj_poi, rw_vj_hora, rw_vj_fala, rw_vj_bg, rw_vj_tags = caso
        $ rw_vj = {"rota": "saude", "semana": rw_vj_semana, "poi": rw_vj_poi, "hora": rw_vj_hora, "etapa": rw_vj_etapa}
        $ favor_iniciar("versoes_joice")
        run Jump("rw_versoes_joice")
        advance until eval rw_vj_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_vj_bg and all(renpy.showing(t) for t in rw_vj_tags)
        run FileSave("rw_vj", confirm=False)
        advance
        run FileLoad("rw_vj", confirm=False)
        pause until eval rw_vj_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_vj_bg and all(renpy.showing(t) for t in rw_vj_tags)
        run Rollback()
        pause until eval rw_vj_fala not in (_last_say_what or "")
        advance until eval rw_vj_fala in (_last_say_what or "")
        assert eval plano_nome() == rw_vj_bg and all(renpy.showing(t) for t in rw_vj_tags)

    testcase recado_em_cada_rota:
        parameter rota = [("saude", "sistema da clínica"), ("startup", "no aplicativo"), ("corporativo", "sistema antigo")]
        $ rw_vj_trecho = rota[1]
        $ rw_vj = {"rota": rota[0], "semana": 6, "poi": "favor_joice_mesa", "hora": 15, "etapa": "continuidade"}
        $ favor_iniciar("versoes_joice")
        run Jump("rw_versoes_joice")
        advance until screen "choice"
        click "Ajustes"
        advance until eval rw_vj_trecho in (_last_say_what or "")
        advance until "Depois da cena."
        assert eval favor_historia_valor("versoes_joice", "recado") == "ajustes"
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_vj["antes"] and not cam_ativo

    testcase sem_transicoes_e_texto_maior:
        parameter etapa = [("preparar", 4, "campus_sala"), ("retorno", 5, "favor_cafe_esquina"), ("continuidade", 6, "favor_joice_mesa")]
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = True, 0, False
        $ rw_vj = {"rota": "saude", "semana": etapa[1], "poi": etapa[2], "hora": 15, "etapa": etapa[0]}
        $ favor_iniciar("versoes_joice")
        run Jump("rw_versoes_joice")
        if eval etapa[0] == "preparar":
            advance until screen "versoes_comparar"
            click id "versoes_fechar"
        advance until screen "choice"
        assert eval not cam_ativo
        $ persistent.texto_maior, _preferences.transitions, persistent.vida_movimento = renpy._rw_vj_prefs[0], renpy._rw_vj_prefs[2], renpy._rw_vj_prefs[3]

    testcase semana_6_vai_a_escrivaninha:
        parameter hora = [15, 19]
        $ rw_vj = {"rota": "saude", "semana": 6, "poi": "joice_casa", "hora": hora, "etapa": None}
        run Jump("rw_versoes_joice")
        advance until "Separei o desenho antigo"
        # Recebe de pé, na sala inteira, e só depois se senta.
        assert eval plano_nome().startswith("joice_casa_") and not joice_lugar and renpy.showing("joice")
        advance until eval joice_lugar
        assert eval plano_nome() == ("joice_chao_noite" if game_hour >= 18 else "joice_chao_tarde") and joice_lugar == "tapete"
        advance until screen "choice"
        click "Continuar a conversa"
        advance until screen "choice"
        # A mesma hora nos dois planos.
        assert eval plano_nome() == ("joice_escrivaninha_noite" if game_hour >= 18 else "joice_escrivaninha_tarde") and joice_lugar == "escrivaninha"
        click "Pedir que ela conte"
        advance until "Joice alisa"
        run FileSave("rw_vj", confirm=False)
        advance
        run FileLoad("rw_vj", confirm=False)
        pause until eval "Joice alisa" in (_last_say_what or "")
        assert eval joice_lugar == "escrivaninha" and renpy.showing("joice")
        advance until screen "choice"
        click "Guardar as duas"
        advance until "Quer escolher uma"
        assert eval joice_lugar == "escrivaninha"
        advance until screen "choice"
        click "Uma calma"
        advance until "Depois da cena."
        assert eval tuple(renpy.get_attributes("bg") or ()) == rw_vj["antes"]

    testcase semana_4_abraco:
        parameter resposta = [("Aceitar um abraço", "abraco"), ("Preferir só a companhia", "companhia")]
        $ rw_vj_resposta = resposta[0]
        $ rw_vj = {"rota": "saude", "semana": 4, "poi": "joice_campus", "hora": 15, "etapa": None}
        run Jump("rw_versoes_joice")
        advance until screen "choice"
        click "Admitir que hoje"
        advance until "Quer um abra"
        # Sentada à mesa no convite; de pé só no abraço.
        assert eval campus_na_mesa()
        advance until screen "choice"
        click expression rw_vj_resposta
        if eval resposta[1] == "abraco":
            advance until "abraçam por um instante"
            assert eval plano_nome() == "campus_sala_quadro"
        advance until "Semana que vem eu posso"
        # Depois do abraço ela volta à mesa; sem ele, levanta para se despedir.
        assert eval campus_na_mesa() == (resposta[1] == "abraco") and renpy.showing("joice")
        advance until "Depois da cena."
        assert eval joice_encontros[4]["escolha"] == resposta[1] and tuple(renpy.get_attributes("bg") or ()) == rw_vj["antes"]
