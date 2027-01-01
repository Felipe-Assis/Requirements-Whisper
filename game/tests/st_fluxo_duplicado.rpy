# Bancada do duplicado (st_13, semana 4 do GranaGo): corte na ida/volta,
# três correções contra três situações, decisão gravada na primeira rodada e
# bypass da tela no skip.

init python:
    def rw_sf_texto(wid):
        w = renpy.get_widget("st_fluxo_notebook", wid)
        return w.text[0] if w is not None else None

label rw_sf_rastro:
    call st_fluxo_bancada("rastro")
    $ rw_sf_retorno = _return
    "Rastro fechado."
    return

label rw_sf_correcao:
    call st_fluxo_bancada("correcao")
    $ rw_sf_retorno = _return
    "Correção fechada."
    return

testsuite st_fluxo_duplicado:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_sf_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"
        $ player_name = "Ana"
        $ rw_sf_retorno = "nada"

    after testcase:
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen = renpy._rw_sf_prefs
            del renpy._rw_sf_prefs
            config.skipping = None

    testcase tabela_das_correcoes:
        # Só o id passa nas três; bloquear perde o bandejão, apagar perde um café legítimo.
        assert eval [st_fluxo_simular("id", s)[0] for s in ("tunel", "dois_cafes", "bandejao")] == [True, True, True]
        assert eval st_fluxo_simular("bloquear", "bandejao")[1] == 0
        assert eval not st_fluxo_simular("bloquear", "tunel")[0]
        assert eval st_fluxo_simular("apagar", "tunel")[0]
        assert eval st_fluxo_simular("apagar", "dois_cafes")[1:3] == (500, 1000)
        assert eval sum(st_fluxo_rastro("volta")["banco"]) == 1000
        assert eval sum(st_fluxo_rastro("ida")["banco"]) == 500

    testcase rastro_pede_corte_na_volta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_sf_rastro")
        advance until screen "st_fluxo_notebook"
        assert eval not renpy.get_widget("st_fluxo_notebook", "st_fluxo_seguir").is_sensitive()
        click id "st_fluxo_corte_ida"
        assert eval rw_sf_texto("st_fluxo_rastro_total") == __("Total: ") + "R$ 5,00"
        click id "st_fluxo_corte_volta"
        assert eval rw_sf_texto("st_fluxo_rastro_total") == __("Total: ") + "R$ 10,00"
        click id "st_fluxo_seguir"
        pause until eval rw_sf_retorno == "visto"

    testcase primeira_rodada_errada_fica_registrada:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_sf_correcao")
        advance until screen "st_fluxo_notebook"
        assert eval not renpy.get_widget("st_fluxo_notebook", "st_fluxo_rodar").is_sensitive()
        click id "st_fluxo_corr_apagar"
        click id "st_fluxo_rodar"
        assert eval "st_d13_idempotencia" in st_decisoes and not st_d13_idempotencia
        assert eval rw_sf_texto("st_fluxo_sit_dois_cafes").startswith(__("Falhou"))
        assert eval not renpy.get_widget("st_fluxo_notebook", "st_fluxo_levar").is_sensitive()
        click id "st_fluxo_corr_id"
        click id "st_fluxo_rodar"
        assert eval rw_sf_texto("st_fluxo_sit_bandejao").startswith(__("Passou"))
        # Explorar depois não muda a primeira tentativa.
        assert eval not st_d13_idempotencia and st_acertos == 0
        click id "st_fluxo_orientar"
        assert eval "st_d13_idempotencia" in aprendizagem_apoios
        click id "st_fluxo_levar"
        pause until eval rw_sf_retorno == "id"

    testcase id_na_primeira_conta_acerto:
        run Jump("rw_sf_correcao")
        advance until screen "st_fluxo_notebook"
        click id "st_fluxo_corr_id"
        click id "st_fluxo_rodar"
        assert eval st_d13_idempotencia and st_acertos == 1
        click id "st_fluxo_sair"
        pause until eval rw_sf_retorno is False

    testcase cena_skip_nao_abre_bancada:
        $ _preferences.skip_unseen = True
        $ config.skipping = "fast"
        run Jump("st_13_arquitetura")
        pause until screen "choice"
        assert eval not renpy.get_screen("st_fluxo_notebook")
        assert eval str(renpy.get_screen("choice").scope["items"][0].caption).startswith("Bloquear")
        assert eval "st_d13_idempotencia" not in st_decisoes

    testcase cena_bancada_ate_o_valor:
        $ st_escrita_concluida = True
        run Jump("st_13_arquitetura")
        advance until "a pergunta do mês fechado"
        advance until "Ela quer que mude o total do mês em que gastou"
        advance until screen "teste_animado_tela"
        click id "ta_palpite_2"
        click id "ta_movimento"
        click id "ta_pular"
        click id "ta_seguir"
        advance until screen "st_fluxo_notebook"
        click id "st_fluxo_corte_volta"
        click id "st_fluxo_seguir"
        advance until "Fui olhar o registro daquele minuto"
        advance until screen "st_fluxo_notebook"
        click id "st_fluxo_corr_bloquear"
        click id "st_fluxo_rodar"
        assert eval rw_sf_texto("st_fluxo_sit_bandejao").startswith(__("Falhou"))
        click id "st_fluxo_corr_id"
        click id "st_fluxo_rodar"
        click id "st_fluxo_levar"
        advance until screen "choice"
        # O próximo menu é o do valor: o da idempotência ficou na bancada.
        assert eval renpy.get_screen("choice").scope["items"][0].caption.startswith("Texto")
        assert eval "st_d13_idempotencia" in st_decisoes and not st_d13_idempotencia

    testcase cena_sair_cai_no_menu:
        run Jump("st_13_arquitetura")
        advance until screen "teste_animado_tela"
        click id "ta_palpite_2"
        click id "ta_movimento"
        click id "ta_pular"
        click id "ta_seguir"
        advance until screen "st_fluxo_notebook"
        click id "st_fluxo_sair"
        advance until "Fui olhar o registro daquele minuto"
        advance until screen "choice"
        assert eval str(renpy.get_screen("choice").scope["items"][0].caption).startswith("Bloquear")
