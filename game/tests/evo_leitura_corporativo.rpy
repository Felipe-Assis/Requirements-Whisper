# As oito perguntas de trabalho do Corporativo que pedem leitura (J05): papel, engano, caso e registro.
init python in rw_lc:
    from store import store
    # variável: (cena, fala logo antes da pergunta, fundo, posição da certa na pergunta, posição da certa no caso)
    PERGUNTAS = {
        "co_ok_criterio": ("co_09_historias", "Agora a parte que mais importa", "compasso_escritorio_janela_manha", 2, 1),
        "co_ok_insp_ausente": ("co_11_inspecao", "RF-05: O solicitante", "compasso_escritorio_janela_tarde", 0, 2),
        "co_ok_auditoria": ("co_13_arquitetura", "quer saber quem mudou o quê", "torre_reuniao_dia", 1, 2),
        "co_ok_abordagem": ("co_16_codificacao", "Antes de digitar a primeira linha", "compasso_escritorio_telas_manha", 2, 1),
        "co_inc_ok_regra": ("co_16b_regra", "Quero uma regra que funcione", "central_atendimento_baia", 1, 2),
        "co_ok_rbac": ("co_17_testes_seguranca", "São quatro perfis", "compasso_escritorio_quadro_manha", 2, 0),
        "co_ok_regressao": ("co_17_testes_seguranca", "Agora a regressão", "compasso_escritorio_quadro_manha", 1, 0),
        "co_ok_janela": ("co_18_implantacao_avaliacao", "E faltam menos de duas horas", "compasso_escritorio_telas_noite", 0, 1),
    }
    avisos, falas, medidas = [], [], []

    def entrada(var):
        cena, trecho, fundo, _a, _b = PERGUNTAS[var]
        store.renpy.scene()
        store.renpy.show("bg " + fundo)
        return store.rw_teste_fala_interna(cena, trecho)

    def erradas(var, vez):
        return [i for i in range(3) if i != PERGUNTAS[var][3 + vez]]

    def fala():
        return store.renpy.get_widget("say", "what").text[0]

    def estado(var):
        """O que a primeira resposta decide, e que o caso não pode mudar."""
        s = store
        return (s.co_score, s.aprendizagem.get(var), s.aprendizagem_adequacao.get(var), sorted(s.registros),
                [k for k in dir(s) if k.startswith("co_conq_") and getattr(s, k) is True])

    def anota(mensagem):
        avisos.append(mensagem)
        store.hud_notificar(mensagem)

    def mede(nome):
        if not store.rw_leitura.papel_livre():
            medidas.append(nome + ": papel coberto")
            print("LC", store.persistent.texto_maior, nome, "coberto")
        if "ajuda" not in nome and store.rw_leitura.certa_destoa():
            medidas.append(nome + ": a certa destoa")
            print("LC", store.persistent.texto_maior, nome, "destoa")

default rw_lc_antes = None

testsuite evo_leitura_corporativo:
    enabled False
    before testcase:
        python hide:
            renpy._rw_lc = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento, config.notify)
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento = 0, 0, False, False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False, restaurar=False)
        run Hide("quarto_ambiente")
        pause 0.1
        $ chosen_job = "corporativo"

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.vida_movimento, config.notify = renpy._rw_lc
            del renpy._rw_lc

    # Quem acerta segue a cena, com o papel guardado e sem ver o caso.
    testcase acerta_de_primeira:
        parameter var = ["co_ok_criterio", "co_ok_insp_ausente", "co_ok_auditoria", "co_ok_abordagem", "co_inc_ok_regra", "co_ok_rbac", "co_ok_regressao", "co_ok_janela"]
        run Jump(rw_lc.entrada(var))
        $ rw_lc_antes = co_score
        advance until screen "choice"
        assert screen "leitura_papel"
        click id ("choice_opcao_%d" % rw_lc.PERGUNTAS[var][3])
        pause until screen "say" and not screen "choice"
        assert eval getattr(store, var) and aprendizagem[var] and aprendizagem_adequacao[var]
        assert eval co_score == rw_lc_antes + (var != "co_inc_ok_regra")
        advance until not screen "leitura_papel"
        assert not screen "choice"

    # Cada engano tem a sua resposta. No caso, o engano volta, repete com dica e lembrança, e nada mais é registrado.
    testcase erra_e_resolve_o_caso:
        parameter var = ["co_ok_criterio", "co_ok_insp_ausente", "co_ok_auditoria", "co_ok_abordagem", "co_inc_ok_regra", "co_ok_rbac", "co_ok_regressao", "co_ok_janela"]
        parameter qual = [0, 1]
        $ rw_lc.falas[:] = []
        run Jump(rw_lc.entrada(var))
        advance until screen "choice"
        $ rw_lc_antes = co_score
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 0)[qual])
        pause until screen "say" and not screen "choice"
        $ rw_lc.falas.append(rw_lc.fala())
        screenshot rw_insp.cap("lc_%s_engano_%d" % (var, qual))
        advance until screen "choice"
        assert screen "leitura_papel"
        assert eval aprendizagem[var] is False and co_score == rw_lc_antes and not getattr(store, var)
        $ renpy._rw_lc_antes = rw_lc.estado(var)
        $ rw_lc.avisos[:] = []
        $ config.notify = rw_lc.anota
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 1)[qual])
        pause until screen "say" and not screen "choice"
        $ rw_lc.falas.append(rw_lc.fala())
        advance until screen "choice"
        # Salva com um engano feito: ao carregar, repetir o mesmo tem de dar a dica.
        run FileSave("rw_lc", confirm=False)
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 1)[qual])
        pause until screen "say" and not screen "choice"
        $ rw_lc.falas.append(rw_lc.fala())
        $ renpy._rw_lc_dica = rw_lc.fala()
        advance until screen "choice"
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 1)[1 - qual])
        pause until screen "say" and not screen "choice"
        $ rw_lc.falas.append(rw_lc.fala())
        advance until screen "choice"
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 1)[qual])
        pause until "continua ali do lado"
        assert eval len(set(rw_lc.falas)) == 4 and len(leitura_enganos) == 4
        run Rollback()
        pause until screen "choice"
        assert eval len(leitura_enganos) == 3
        # Pular para na pergunta.
        run Skip()
        pause 0.6
        $ renpy.config.skipping = None
        assert screen "choice"
        run FileLoad("rw_lc", confirm=False)
        pause until screen "choice"
        assert screen "leitura_papel"
        assert eval len(leitura_enganos) == 1 and rw_lc.estado(var) == renpy._rw_lc_antes
        $ renpy.unlink_save("rw_lc")
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 1)[qual])
        pause until screen "say" and not screen "choice"
        assert eval rw_lc.fala() == renpy._rw_lc_dica
        advance until screen "choice"
        # A orientação abre pelo teclado, explica e não responde.
        run Function(renpy.set_focus, "choice", "choice_resolver")
        pause 0.2
        keysym "K_RETURN"
        pause 0.3
        assert eval renpy.get_widget("choice", "choice_orientacao_texto")
        assert screen "choice"
        run Function(renpy.set_focus, "choice", "choice_opcao_%d" % rw_lc.PERGUNTAS[var][4])
        pause 0.2
        keysym "K_RETURN"
        pause until screen "say" and not screen "choice"
        assert eval rw_lc.estado(var) == renpy._rw_lc_antes and getattr(store, var) == (var == "co_inc_ok_regra")
        assert eval leitura_enganos == [] and aprendizagem_submissao is None
        advance until not screen "leitura_papel"
        assert eval [a for a in rw_lc.avisos if "Adequado" in a or "Precisa revisar" in a] == []

    # Papel, opções, ajuda e rosto cabem juntos, também no Texto maior e sem a caixa.
    testcase telas:
        parameter var = ["co_ok_criterio", "co_ok_insp_ausente", "co_ok_auditoria", "co_ok_abordagem", "co_inc_ok_regra", "co_ok_rbac", "co_ok_regressao", "co_ok_janela"]
        parameter (modo, maior) = [("caixa", False), ("maior", True)]
        $ rw_lc.medidas[:] = []
        $ persistent.texto_maior = maior
        run Jump(rw_lc.entrada(var))
        advance until screen "choice"
        pause 0.6
        screenshot rw_insp.cap("lc_" + var + "_1_" + modo)
        $ rw_lc.mede("pergunta")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_insp.cap("lc_" + var + "_2_ajuda_" + modo)
        $ rw_lc.mede("pergunta ajuda")
        click id ("choice_opcao_%d" % rw_lc.erradas(var, 0)[0])
        pause until screen "say" and not screen "choice"
        pause 0.4
        screenshot rw_insp.cap("lc_" + var + "_3_engano_" + modo)
        advance until screen "choice"
        pause 0.6
        screenshot rw_insp.cap("lc_" + var + "_4_caso_" + modo)
        $ rw_lc.mede("caso")
        click id "choice_resolver"
        pause 0.4
        screenshot rw_insp.cap("lc_" + var + "_5_caso_ajuda_" + modo)
        $ rw_lc.mede("caso ajuda")
        click id ("choice_opcao_%d" % rw_lc.PERGUNTAS[var][4])
        pause until screen "say" and not screen "choice"
        advance until not screen "leitura_papel"
        pause 0.4
        screenshot rw_insp.cap("lc_" + var + "_6_depois_" + modo)
        assert eval rw_lc.medidas == []
