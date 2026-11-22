# Encontros da cidade a partir das ações que o mapa entrega ao roteiro.
testsuite cidade_compasso:
    before testcase:
        $ renpy._rw_cc_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ cg_retirar(animar=False)
        $ chosen_job = "corporativo"
        $ persistent.texto_maior = True
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0

    after testcase:
        if eval rw_teste_parar_na_fachada in config.all_character_callbacks:
            $ config.all_character_callbacks.remove(rw_teste_parar_na_fachada)
        $ renpy.stop_skipping()
        $ persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen = renpy._rw_cc_prefs

    testcase passeio_da_supervisora:
        parameter resposta = ["Você lembra qual era a música?", "E a fita, ainda toca?"]
        $ im_iniciar(8)
        $ chat_conhecidos_semana = {}
        assert eval "rosangela_praca" not in convivencia_agenda()
        $ registros.add("co_reg_elicitacao")
        $ im_iniciar(7)
        assert eval "co_supervisora" in im_quem_esta("central", 7)
        assert eval "rosangela_praca" not in convivencia_agenda()
        $ im_iniciar(8)
        $ im_bloco_atual = "quinta"
        assert eval "rosangela_praca" not in convivencia_agenda()
        $ im_bloco_atual = "principal"
        $ rw_cv_poi, rw_cv_semana, rw_cv_eid = "favor_praca", 8, "rosangela_praca"
        $ im_local = rw_cv_poi
        $ rw_cc_antes = (amizade_co_supervisora, set(contacts), im_minutos, energia_diaria)
        assert eval [p["id"] for p in im_pois(8) if "co_supervisora" in im_quem_esta(p["id"], 8) + favor_presentes(p["id"], 8)] == [rw_cv_poi]
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        assert eval renpy.showing("favor_pessoa")
        click expression resposta
        advance until "Fim do reencontro."
        assert eval convivencia_memoria[rw_cv_eid] == 8 and not any(e["id"] == rw_cv_eid for e in convivencia_elegiveis(rw_cv_poi))
        assert eval not renpy.showing("favor_pessoa")
        assert eval rw_cc_antes == (amizade_co_supervisora, set(contacts), im_minutos, energia_diaria)

    testcase legenda_no_corredor:
        parameter caso = [("tema", "sombra", "Às seis, a sombra recolhe a roupa"), ("processo", "zine", "Janela às seis — do zine As casas acordadas")]
        $ im_iniciar(5)
        $ im_local = "favor_galeria_corredor"
        $ favor_escolher("portfolio", "abertura", caso[0])
        $ favor_escolher("portfolio", "legenda", caso[1])
        assert eval not any(o["id"] == "placa" for o in favor_objetos_visiveis(im_local))
        $ favor_retornar("portfolio", "preparar")
        $ rw_cc_placa = next(o["texto"] for o in favor_objetos_visiveis(im_local) if o["id"] == "placa")
        $ rw_cc_generica = rw_cc_placa()
        assert eval caso[2] not in rw_cc_generica
        $ favor_escolher("portfolio", "aprovado", True)
        assert eval rw_cc_placa() == rw_cc_generica
        $ favor_iniciar("portfolio")
        $ favor_escolher("portfolio", "legenda", None)
        assert eval rw_cc_placa() == rw_cc_generica
        $ favor_escolher("portfolio", "legenda", caso[1])
        $ rw_cc_favor = favor_estado("portfolio")
        $ im_mostrar_local({"poi": im_local})
        run Jump("rw_fi_interior")
        pause until screen "im_interior"
        click id "favor_explorar_entrada"
        click id "favor_lista_placa"
        pause until eval any(caso[2] in t for t in rw_ft_textos_tela("favor_explorar"))
        keysym "K_ESCAPE"
        pause until screen "im_interior"
        assert eval rw_cc_favor == favor_estado("portfolio") and not favores_itens

    testcase chegada_direta_ao_pontes:
        parameter hora = [14, 19]
        $ im_iniciar(5)
        $ im_local = "campus_sala"
        $ set_time(hora, 0)
        $ im_minutos = 240
        $ rw_cc_op = ("acao", "favor_pontes_sala", "favor", "voluntariado:preparar")
        $ rw_cc_trajeto = im_preparar(5, rw_cc_op)["min_desloc"]
        assert eval rw_cc_trajeto > 0
        run Call("im_executar", 5, rw_cc_op)
        pause until screen "cenario_endereco" timeout 15
        assert eval renpy.showing("bg favor_pontes_entrada" + ("_noite" if hora == 19 else ""))
        run FileSave("pontes", page="cidade_compasso", confirm=False)
        keysym "K_RETURN"
        advance until "Pela janela"
        assert eval im_local == "favor_pontes_sala" and not favor_aceito("voluntariado")
        run FileLoad("pontes", page="cidade_compasso", confirm=False)
        pause until screen "cenario_endereco"
        keysym "K_ESCAPE"
        advance until "Pela janela"
        assert eval (im_minutos, _im_minutos_do_dia()) == (240 - rw_cc_trajeto, hora * 60 + rw_cc_trajeto)
        $ rw_cn_lugar = "pontes"
        $ set_time(9 if hora == 19 else 20, 0)
        run Jump("rw_fachada_repetida")
        pause until "Chegada já conhecida."
        assert eval im_minutos == 240 - rw_cc_trajeto and not favor_aceito("voluntariado")

    testcase segunda_junto_da_central:
        parameter rapido = [False, True]
        $ persistent.vida_movimento = not rapido
        $ _preferences.transitions = 2
        $ set_time(4, 15)
        run Jump(rw_teste_fala_interna("co_18_implantacao_avaliacao", "Vão para casa."))
        pause until "Vão para casa."
        $ rw_teste_chegada = "Segunda-feira, três da tarde."
        if eval rapido:
            $ rw_teste_avancou = False
            $ config.all_character_callbacks.append(rw_teste_parar_na_fachada)
            $ _preferences.skip_unseen = True
            run Skip()
        else:
            advance until expression rw_teste_chegada
        pause until expression rw_teste_chegada
        assert eval renpy.get_translation_identifier() == "co_18_implantacao_avaliacao_52255fb9"
        if eval rapido:
            assert eval rw_teste_avancou
        assert eval renpy.showing("bg central_atendimento_tarde") and (game_hour, game_minute) == (15, 0)
        advance until "obrigada por virem"
