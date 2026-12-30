# Catálogo do Sérgio · duas páginas da loja (piloto ESC da primeira leva visual).
# Executar: renpy.py <projeto> test catalogo_paginas --savedir <pasta em X:/dev-tmp/...>.
# Capturas: test catalogo_paginas_capturas, com RW_INSPECAO_DIR numa pasta exclusiva em X:.

init python:
    def rw_cp_tela():
        return renpy.get_screen("catalogo_paginas")

    def rw_cp_escopo(nome):
        return rw_cp_tela().scope.get(nome)

    def rw_cp_sensivel(widget):
        return renpy.get_widget("catalogo_paginas", widget, base=True).is_sensitive()

    def rw_cp_passado(formato, risco=None, retorno=True):
        favor_iniciar("catalogo")
        favor_escolher("catalogo", "formato", formato)
        favor_escolher("catalogo", "manutencao", "lista")
        favor_escolher("catalogo", "aprovado", True)
        favor_retornar("catalogo", "preparar")
        if retorno:
            favor_escolher("catalogo", "risco", risco or "visivel")
            favor_retornar("catalogo", "retorno")
            favor_entregar("catalogo", "sergio_folha_catalogo")

    def rw_cp_balcao():
        return {o["id"]: o for o in favor_objetos_visiveis("favor_galeria_balcao")}

testsuite catalogo_paginas:
    before testcase:
        python hide:
            renpy._rw_cp_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job = "saude"
        $ im_bloco_atual = "principal"
        $ im_semana_atual = 5
        $ contato_favor_sergio = True
        $ rw_pv_retorno = None
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_catalogo", "preparar", "favor_galeria_balcao"
        $ set_time(16, 0)

    after testcase:
        run Hide("favor_aceito_aviso")
        run Function(renpy.hide, "catalogo_expositor")
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_cp_prefs
            del renpy._rw_cp_prefs

    # Abrir, atender a ligação e escolher não gravam nada; só Confirmar aplica o mesmo valor de antes.
    testcase escolha_so_aplica_ao_confirmar:
        parameter formato = ["catalogo", "vitrine"]
        parameter movimento = [False, True]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2 if movimento else 0
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        # A tag mantém a tela visível para quem procura a folha de favores.
        assert eval renpy.get_screen("favor_folha") is rw_cp_tela()
        assert eval [o[0] for o in rw_cp_escopo("opcoes")] == ["catalogo", "vitrine"]
        assert eval not rw_cp_sensivel("favor_confirmar")
        $ rw_cp_antes = deepcopy(favores_dados)
        click id "catalogo_ligacao"
        assert eval rw_cp_escopo("ligacao_n") == 1
        click id "catalogo_ligacao"
        assert eval rw_cp_escopo("ligacao_n") == 2
        click id ("catalogo_pagina_" + formato)
        assert eval rw_cp_escopo("aberta") == formato
        assert eval rw_cp_escopo("selecionada") is None
        click id "catalogo_ligacao"
        assert eval rw_cp_escopo("ligacao_n") == 0
        click id "catalogo_escolher"
        assert eval rw_cp_escopo("selecionada") == formato
        assert eval rw_cp_sensivel("favor_confirmar")
        assert eval favores_dados == rw_cp_antes
        # Esc fecha a página aberta antes de sair da tela.
        keysym "K_ESCAPE"
        assert eval rw_cp_tela() and rw_cp_escopo("aberta") is None
        assert eval rw_cp_escopo("selecionada") == formato
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("catalogo", "formato") == formato
        assert eval not rw_cp_tela()

    testcase trocar_e_desfazer_antes_de_confirmar:
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        click id "catalogo_pagina_catalogo"
        click id "catalogo_escolher"
        click id "catalogo_outra"
        assert eval rw_cp_escopo("aberta") == "vitrine"
        click id "catalogo_escolher"
        assert eval rw_cp_escopo("selecionada") == "vitrine"
        click id "favor_desfazer"
        assert eval rw_cp_escopo("selecionada") is None
        assert eval not rw_cp_sensivel("favor_confirmar")
        click id "catalogo_fechar"
        assert eval rw_cp_escopo("aberta") is None

    # Sair pela tela não grava a abertura e encerra a cena como antes.
    testcase voltar_a_conversa_nao_grava:
        parameter saida = ["botao", "esc"]
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        click id "catalogo_pagina_vitrine"
        click id "catalogo_escolher"
        if eval saida == "botao":
            click id "favor_voltar"
        else:
            keysym "K_ESCAPE"
            keysym "K_ESCAPE"
        advance until eval rw_pv_retorno is False timeout 10
        assert eval favor_historia_valor("catalogo", "formato") is None

    # Só teclado: foco na miniatura, Enter abre, o foco cai em "Escolher", Enter marca.
    testcase teclado_abre_escolhe_e_confirma:
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        run Function(renpy.set_focus, "catalogo_paginas", "catalogo_pagina_vitrine")
        keysym "K_RETURN"
        pause until eval rw_cp_escopo("aberta") == "vitrine"
        pause 0.4
        keysym "K_RETURN"
        pause 0.3
        assert eval rw_cp_escopo("selecionada") == "vitrine"
        run Function(renpy.set_focus, "catalogo_paginas", "favor_confirmar")
        keysym "K_RETURN"
        advance until screen "choice"
        assert eval favor_historia_valor("catalogo", "formato") == "vitrine"

    # Voltar depois de confirmar desfaz a escolha junto com a fala.
    testcase rollback_desfaz_a_abertura:
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        click id "catalogo_pagina_catalogo"
        click id "catalogo_escolher"
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("catalogo", "formato") == "catalogo"
        # A primeira volta leva à fala de Sérgio sobre a escolha; a segunda, à tela.
        run Rollback()
        pause 0.3
        run Rollback()
        pause until eval bool(rw_cp_tela()) timeout 5
        assert eval favor_historia_valor("catalogo", "formato") is None

    # Salvar com uma página escolhida e carregar: a tela volta sem escolha e nada foi gravado.
    testcase save_na_tela_recomeca_sem_escolha:
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        click id "catalogo_pagina_vitrine"
        click id "catalogo_escolher"
        run FileSave("rw_cp_tela", confirm=False)
        run FileLoad("rw_cp_tela", confirm=False)
        pause until eval bool(rw_cp_tela()) and rw_cp_escopo("selecionada") is None timeout 10
        assert eval rw_cp_escopo("aberta") is None
        assert eval favor_historia_valor("catalogo", "formato") is None
        click id "catalogo_pagina_catalogo"
        click id "catalogo_escolher"
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("catalogo", "formato") == "catalogo"

    # Percurso completo do preparo, com a manutenção, até a revisão aprovada.
    testcase preparo_completo_com_manutencao:
        parameter caso = [("catalogo", "lista"), ("vitrine", "cartao")]
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(rw_cp_tela())
        click id ("catalogo_pagina_" + caso[0])
        click id "catalogo_escolher"
        click id "favor_confirmar"
        advance until screen "choice"
        if eval caso[1] == "lista":
            click "Conferir uma lista curta no começo do expediente"
        else:
            click "Atualizar o cartão quando a peça mudar de estado"
        advance until screen "choice"
        click "Conferir estados e entregar a revisão a Sérgio"
        advance until eval rw_pv_retorno is True
        assert eval favor_historia_valor("catalogo", "formato") == caso[0]
        assert eval favor_historia_valor("catalogo", "manutencao") == caso[1]
        assert eval favor_historia_valor("catalogo", "aprovado")
        assert eval not renpy.showing("catalogo_expositor")

    # No retorno, o expositor aparece com o arranjo confirmado e sai com a cena.
    testcase retorno_mostra_o_expositor:
        parameter formato = ["catalogo", "vitrine"]
        $ rw_cp_passado(formato, retorno=False)
        $ rw_pv_etapa = "retorno"
        run Jump("rw_pv_chamar")
        advance until eval renpy.showing("catalogo_expositor")
        assert eval catalogo_expositor_imagem(formato).endswith("sergio_expositor_" + formato + ".png")
        advance until screen "choice"
        click "Pedir foto mais próxima antes de mudar"
        advance until screen "choice"
        click "Agradecer e deixar com quem ofereceu"
        advance until screen "choice"
        click "Prefiro ficar com o encontro de hoje"
        advance until eval rw_pv_retorno is not None
        assert eval not renpy.showing("catalogo_expositor")
        assert eval favor_historia_valor("catalogo", "risco") == "detalhe_pendente"

    # Na visita ao balcão: luminária antes do retorno; depois, expositor certo e etiqueta da caixa.
    testcase balcao_reflete_abertura_e_risco:
        parameter formato = ["catalogo", "vitrine"]
        parameter risco = ["visivel", "detalhe_pendente"]
        $ rw_cp_passado(formato, retorno=False)
        assert eval "luminaria" in rw_cp_balcao() and "expositor" not in rw_cp_balcao()
        assert eval "pequeno" not in rw_cp_balcao()["caixa"]["texto"]()
        $ favor_escolher("catalogo", "risco", risco)
        $ favor_retornar("catalogo", "retorno")
        $ favor_entregar("catalogo", "sergio_folha_catalogo")
        assert eval "luminaria" not in rw_cp_balcao()
        assert eval rw_cp_balcao()["expositor"]["caminho"].endswith("sergio_expositor_" + formato + ".png")
        assert eval ("Ver foto" in rw_cp_balcao()["caixa"]["texto"]()) == (risco == "visivel")
        assert eval ("pendente" in rw_cp_balcao()["caixa"]["texto"]()) == (risco == "detalhe_pendente")
        assert eval ("consultar agora" in favor_documento_corpo("sergio_folha_catalogo")) == (formato == "catalogo")
        assert eval ("histórias juntas" in favor_documento_corpo("sergio_folha_catalogo")) == (formato == "vitrine")

    # Save antigo, sem abertura registrada: nenhum expositor e a folha não inventa uma.
    testcase save_sem_abertura_nao_inventa_expositor:
        $ favor_iniciar("catalogo")
        $ favor_retornar("catalogo", "retorno")
        $ favor_entregar("catalogo", "sergio_folha_catalogo")
        assert eval "expositor" not in rw_cp_balcao()
        assert eval "Abertura:" not in favor_documento_corpo("sergio_folha_catalogo")


testsuite catalogo_paginas_capturas:
    enabled False

    before testcase:
        python hide:
            renpy._rw_cp_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            persistent.vida_movimento = False
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ favores_aceitos, favores_dados, favores_itens = {}, {}, {}
        $ chosen_job = "saude"
        $ im_bloco_atual = "principal"
        $ im_semana_atual = 5
        $ contato_favor_sergio = True
        $ rw_pv_retorno = None
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_catalogo", "preparar", "favor_galeria_balcao"
        $ set_time(16, 0)
        $ hud_avisos_limpar()

    after testcase:
        run Function(renpy.hide, "catalogo_expositor")
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_cp_prefs
            del renpy._rw_cp_prefs

    testcase escolha:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval bool(renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope.get("opcoes"))
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        pause 0.3
        screenshot rw_insp.cap("catalogo_escolha", maior)
        if eval rw_cp_tela():
            click id "catalogo_ligacao"
            pause 0.2
            screenshot rw_insp.cap("catalogo_ligacao", maior)
            click id "catalogo_pagina_vitrine"
            pause 0.2
            screenshot rw_insp.cap("catalogo_aberta_vitrine", maior)
            click id "catalogo_escolher"
            click id "catalogo_outra"
            pause 0.2
            screenshot rw_insp.cap("catalogo_aberta_catalogo", maior)
            click id "catalogo_fechar"
            pause 0.2
            screenshot rw_insp.cap("catalogo_escolhida", maior)

    testcase retorno:
        parameter formato = ["catalogo", "vitrine"]
        $ rw_cp_passado(formato, retorno=False)
        $ rw_pv_etapa = "retorno"
        run Jump("rw_pv_chamar")
        advance until eval renpy.showing("catalogo_expositor")
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        pause 0.3
        screenshot rw_insp.cap("catalogo_retorno_" + formato)

    testcase balcao:
        parameter formato = ["catalogo", "vitrine"]
        $ rw_cp_passado(formato)
        $ im_local = "favor_galeria_balcao"
        $ im_mostrar_local({"poi": "favor_galeria_balcao"})
        run Show("favor_explorar", sala="favor_galeria_balcao")
        pause 0.2
        click id "favor_lista_expositor"
        pause 0.2
        screenshot rw_insp.cap("catalogo_balcao_" + formato)
        run Hide("favor_explorar")
