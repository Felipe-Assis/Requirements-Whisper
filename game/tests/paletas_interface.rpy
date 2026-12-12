# Paletas da interface (leva PAL): caixa de fala sobre fundo claro e escuro,
# menu de escolha, Preferências, notebook da Saúde e folha da Prova, com e sem
# texto maior. Confere que a Prova usa a superfície própria e que as outras
# folhas de favor continuam no tema padrão.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/<...>/capturas"; $env:RW_INSPECAO_FASE = "depois"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test paletas_interface --savedir "<fora do repo>"
label rw_pal_fala(fundo):
    scene expression ("bg " + fundo)
    "Rafa" "Se a caixa de fala some no cenário, a pessoa perde a frase. Esta precisa ler igual de manhã e à noite."
    menu (tipo="conversa"):
        "Responder com calma":
            pass
        "Mudar de assunto":
            pass
    return

label rw_pal_prova:
    scene bg sala_reunioes_tarde
    call favor_historia_prova("evento")
    "Fim da Prova paleta."
    return

label rw_pal_notebook:
    call sa_evo_comparar_fichas
    "Fim do notebook paleta."
    return

testsuite paletas_interface:
    before testcase:
        python hide:
            renpy._rw_pal_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        run Function(add_contact, "favor_helena")

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_pal_prefs
        $ del renpy._rw_pal_prefs
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "prova_folha")

    testcase fala_e_escolha_sobre_fundo_claro_e_escuro:
        parameter caso = [("quarto_manha", False), ("quarto_noite", False), ("quarto_manha", True)]
        $ persistent.texto_maior = caso[1]
        run Call("rw_pal_fala", caso[0])
        advance until screen "say"
        screenshot rw_insp.cap("pal_fala_" + caso[0], caso[1])
        advance until screen "choice"
        screenshot rw_insp.cap("pal_escolha_" + caso[0], caso[1])
        click "Responder com calma"

    testcase preferencias_mostram_acao_de_voltar:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run ShowMenu("preferences")
        pause until screen "preferences"
        screenshot rw_insp.cap("pal_preferencias", maior)
        run Return()

    testcase prova_usa_superficie_propria_e_confirma_igual:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Function(favor_iniciar, "prova")
        run Jump("rw_pal_prova")
        advance until screen "prova_questao"
        click id "favor_opcao_1"
        click id "prova_resolver"
        screenshot rw_insp.cap("pal_prova_q1", maior)
        assert eval renpy.get_screen("prova_questao").scope.get("tema") == "prova"
        click id "favor_opcao_0"
        run Function(renpy.set_focus, "prova_questao", "favor_confirmar")
        pause 0.2
        screenshot rw_insp.cap("pal_prova_q1_confirmar", maior)
        click id "favor_confirmar"
        advance until eval renpy.get_screen("prova_questao") and "Questão 2" in renpy.get_screen("prova_questao").scope["titulo"]
        assert eval favor_historia_valor("prova", "resposta_1") == "registro_verificacao"

    testcase folhas_dos_outros_favores_continuam_no_tema_padrao:
        run Show("favor_folha", titulo="Folha qualquer", cartoes=[("Cabeçalho", "Corpo")], opcoes=[("a", "Opção A", "Prévia A")])
        pause until screen "favor_folha"
        assert eval renpy.get_screen("favor_folha").scope.get("tema") is None
        screenshot rw_insp.cap("pal_folha_padrao")
        run Hide("favor_folha")

    testcase notebook_saude_com_e_sem_texto_maior:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        # Ordem segura: a comparação fecha sem a pergunta sobre a ficha que ficou.
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        run Jump("rw_pal_notebook")
        advance until screen "choice"
        click "Só as duas fichas de antes: a recusa não deixa nada."
        advance until screen "sa_evo_notebook"
        click id "sa_evo_nb_a_depois_f-demo-03"
        run Function(renpy.set_focus, "sa_evo_notebook", "sa_evo_nb_continuar")
        pause 0.2
        screenshot rw_insp.cap("pal_notebook", maior)
        click id "sa_evo_nb_continuar"
        advance until "Fim do notebook paleta."
