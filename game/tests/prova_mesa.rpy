# Questão 1 da Prova como mesa: os gestos viram as mesmas três respostas e a nota de sempre.
label rw_pm_prova:
    call favor_historia_prova("evento")
    $ rw_pm_retorno = _return
    "Fim da Prova na mesa."
    return

init python:
    # A mesa roda dentro de prova_questao por "use"; o estado é lido no que a tela mostra.
    def rw_pm_marcada():
        for i, valor in enumerate(("registro_verificacao", "registro", "aparencia")):
            botao = renpy.get_widget("prova_questao", "favor_opcao_%d" % i, base=True)
            if botao is not None and botao.is_selected():
                return valor
        return None

    def rw_pm_texto(wid):
        return renpy.get_widget("prova_questao", wid).text[0]

testsuite prova_mesa:
    before testcase:
        python hide:
            renpy._rw_pm_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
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
        $ rw_pm_retorno = None
        run Function(add_contact, "favor_helena")
        run Function(favor_iniciar, "prova")

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_pm_prefs
        $ del renpy._rw_pm_prefs
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "prova_folha")

    testcase chave_cobre_as_combinacoes:
        assert eval prova_mesa_chave(4, 4, None, False) is None
        assert eval prova_mesa_chave(3, 4, None, False) is None
        assert eval prova_mesa_chave(3, 4, (3, 4), False) is None
        assert eval prova_mesa_chave(3, 3, None, False) == "registro"
        assert eval prova_mesa_chave(3, 3, (3, 4), False) == "registro"
        assert eval prova_mesa_chave(3, 3, (3, 3), False) == "registro_verificacao"
        assert eval prova_mesa_chave(3, 3, (3, 3), True) == "registro_verificacao"
        assert eval prova_mesa_chave(4, 4, None, True) == "aparencia"
        assert eval prova_mesa_chave(3, 4, (3, 4), True) == "aparencia"

    testcase mesa_completa_entrega_registro_verificacao:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_pm_prova")
        advance until screen "prova_questao"
        assert eval rw_pm_texto("prova_mesa_suporte").endswith("4")
        assert eval not renpy.get_widget("prova_questao", "favor_confirmar", base=True).is_sensitive()
        # Atualizar antes de retirar não muda o número.
        click id "prova_mesa_registrar"
        assert eval rw_pm_texto("prova_mesa_ficha") == "4"
        assert eval "Ninguém retirou" in rw_pm_texto("prova_mesa_aviso")
        click id "prova_mesa_retirar"
        assert eval rw_pm_texto("prova_mesa_suporte").endswith("3")
        assert eval rw_pm_marcada() is None
        # Conferir sem atualizar mostra a diferença e ainda não vira resposta.
        click id "prova_mesa_conferir"
        assert eval "Não conferem" in rw_pm_texto("prova_mesa_balcao")
        assert eval rw_pm_marcada() is None
        click id "prova_mesa_registrar"
        assert eval rw_pm_marcada() == "registro"
        click id "prova_mesa_conferir"
        assert eval rw_pm_texto("prova_mesa_balcao") == "Conferem."
        assert eval rw_pm_marcada() == "registro_verificacao"
        assert eval "três" in rw_pm_texto("favor_previa")
        screenshot rw_insp.cap("prova_mesa_conferida", maior)
        # A orientação explica sem mexer na mesa.
        click id "prova_resolver"
        assert eval rw_pm_texto("prova_mesa_balcao") == "Conferem."
        assert eval favor_historia_valor("prova", "resposta_1") is None
        click id "favor_confirmar"
        advance until eval renpy.get_screen("prova_questao") and "Questão 2" in renpy.get_screen("prova_questao").scope["titulo"]
        assert eval favor_historia_valor("prova", "resposta_1") == "registro_verificacao"
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Entregar estas respostas"
        advance until "Fim da Prova na mesa."
        assert eval favor_historia_valor("prova", "nota_original") == favor_prova_nota("registro_verificacao", "ambiguidade")

    testcase titulo_vira_aparencia_e_recomecar_limpa:
        run Jump("rw_pm_prova")
        advance until screen "prova_questao"
        click id "prova_mesa_titulo"
        screenshot rw_insp.cap("prova_mesa_titulo")
        assert eval rw_pm_marcada() == "aparencia"
        assert eval "título" in rw_pm_texto("favor_previa")
        click id "prova_mesa_recomecar"
        assert eval rw_pm_marcada() is None
        assert eval rw_pm_texto("prova_mesa_rascunho") == "Nada mudou na mesa ainda."
        # Escrita e mesa marcam a mesma variável; Esc não entrega.
        click id "favor_opcao_2"
        assert eval rw_pm_marcada() == "aparencia"
        keysym "K_ESCAPE"
        advance until "Fim da Prova na mesa."
        assert eval rw_pm_retorno is False
        assert eval favor_historia_valor("prova", "resposta_1") is None
