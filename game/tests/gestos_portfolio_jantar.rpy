# Leva 3 · FAV: vitrine de Nara e mesa do jantar (gestos_portfolio_jantar.rpy).
# Executar: renpy.py <projeto> test gestos_portfolio_jantar --savedir <pasta em X:/dev-tmp/...>.
# Capturas: test gestos_portfolio_jantar_capturas, com RW_INSPECAO_DIR numa pasta exclusiva em X:.

init python:
    def rw_gj_escopo(tela, nome):
        return renpy.get_screen(tela).scope.get(nome)

    def rw_gj_sensivel(tela, widget):
        return renpy.get_widget(tela, widget, base=True).is_sensitive()

    def rw_gj_relogio():
        return (game_hour, game_minute, energia_diaria)

    def rw_gj_contatos():
        # Contatos já trocados: a cena não para no menu de troca, que não é o objeto destes testes.
        for cid in ("favor_nara", "favor_lia", "favor_guto", "npc_roommate"):
            setattr(store, "contato_" + cid, True)

testsuite gestos_portfolio_jantar:
    before testcase:
        python hide:
            renpy._rw_gj_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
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
        $ chosen_job, im_bloco_atual, im_semana_atual = "saude", "principal", 6
        $ rw_pv_retorno = None
        $ rw_gj_contatos()
        $ set_time(11, 0)

    after testcase:
        run Hide("favor_aceito_aviso")
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_gj_prefs
            del renpy._rw_gj_prefs

    # Tocar marca, o visitante só ensaia e o valor gravado continua "tema" ou "processo".
    testcase vitrine_so_aplica_ao_confirmar:
        parameter formato = ["tema", "processo"]
        parameter movimento = [False, True]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2 if movimento else 0
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_portfolio", "preparar", "favor_galeria_corredor"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "nara_vitrines"
        assert eval renpy.get_screen("favor_folha") is renpy.get_screen("nara_vitrines")
        assert eval [o[0] for o in rw_gj_escopo("nara_vitrines", "opcoes")] == ["tema", "processo"]
        assert eval not rw_gj_sensivel("nara_vitrines", "favor_confirmar")
        $ rw_gj_antes = deepcopy(favores_dados)
        click id "nara_visitante"
        assert eval rw_gj_escopo("nara_vitrines", "visitante")
        click id ("nara_vitrine_" + formato)
        assert eval rw_gj_escopo("nara_vitrines", "selecionada") == formato
        # Tocar de novo desmarca; Desfazer também.
        click id ("nara_vitrine_" + formato)
        assert eval rw_gj_escopo("nara_vitrines", "selecionada") is None
        click id ("nara_vitrine_" + formato)
        assert eval favores_dados == rw_gj_antes
        click id "favor_confirmar"
        advance until screen "choice"
        assert eval favor_historia_valor("portfolio", "abertura") == formato
        assert eval not renpy.get_screen("nara_vitrines")

    testcase vitrine_voltar_nao_grava:
        parameter saida = ["botao", "esc"]
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_portfolio", "preparar", "favor_galeria_corredor"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "nara_vitrines"
        click id "nara_vitrine_tema"
        if eval saida == "botao":
            click id "favor_voltar"
        else:
            keysym "K_ESCAPE"
        advance until "Eu guardo como rascunho"
        advance until eval rw_pv_retorno is False
        assert eval favor_historia_valor("portfolio", "abertura") is None

    # A mesa aberta trava "Pôr a mesa assim"; ensaiar não gasta tempo nem grava nada; confirmar grava "mesa".
    testcase mesa_ensaio_e_confirmacao:
        parameter movimento = [False, True]
        parameter cardapio = [0, 1]
        $ persistent.vida_movimento = movimento
        $ _preferences.transitions = 2 if movimento else 0
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_jantar", "preparar", "favor_republica_cozinha"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Uma refeição possível"
        click id ("favor_opcao_%d" % cardapio)
        click id "favor_confirmar"
        advance until screen "choice"
        click "Olhar a mesa e passar com a panela antes de decidir"
        advance until screen "jantar_mesa_passagem"
        $ rw_gj_antes = (deepcopy(favores_dados), deepcopy(favores_itens), rw_gj_relogio())
        assert eval rw_gj_escopo("jantar_mesa_passagem", "aberta")
        assert eval jantar_cardapio_nota() and ("um prato só" in jantar_cardapio_nota()) == (cardapio == 0)
        assert eval not rw_gj_sensivel("jantar_mesa_passagem", "favor_confirmar")
        click id "jantar_passar"
        assert eval rw_gj_escopo("jantar_mesa_passagem", "passou")
        click id "jantar_mexer_mesa"
        assert eval not rw_gj_escopo("jantar_mesa_passagem", "aberta") and not rw_gj_escopo("jantar_mesa_passagem", "passou")
        click id "jantar_passar"
        click id "jantar_passar"
        assert eval rw_gj_escopo("jantar_mesa_passagem", "passagens") == 3
        assert eval (favores_dados, favores_itens, rw_gj_relogio()) == rw_gj_antes
        assert eval favor_historia_valor("jantar", "tarefa") is None
        click id "favor_confirmar"
        advance until "Uma pessoa testa a passagem até a pia"
        assert eval favor_historia_valor("jantar", "tarefa") == "mesa"

    # Voltar da mesa reabre a escolha sem a opção de olhar, e a outra tarefa continua possível.
    testcase mesa_voltar_reabre_a_escolha:
        parameter saida = ["botao", "esc"]
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_jantar", "preparar", "favor_republica_cozinha"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Uma refeição possível"
        click id "favor_opcao_2"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Olhar a mesa e passar com a panela antes de decidir"
        advance until screen "jantar_mesa_passagem"
        click id "jantar_mexer_mesa"
        if eval saida == "botao":
            click id "favor_voltar"
        else:
            keysym "K_ESCAPE"
        advance until screen "choice"
        assert eval favor_historia_valor("jantar", "tarefa") is None
        assert eval not any("Olhar a mesa" in str(i.caption) for i in renpy.get_screen("choice").scope["items"])
        click "Lavar os utensílios usados no preparo"
        advance until "O pote privado continua fechado"
        assert eval favor_historia_valor("jantar", "tarefa") == "lavar"


testsuite gestos_portfolio_jantar_capturas:
    enabled False

    before testcase:
        python hide:
            renpy._rw_gj_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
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
        $ chosen_job, im_bloco_atual, im_semana_atual = "saude", "principal", 6
        $ rw_pv_retorno = None
        $ rw_gj_contatos()
        $ set_time(11, 0)
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_gj_prefs
            del renpy._rw_gj_prefs

    testcase vitrine:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_portfolio", "preparar", "favor_galeria_corredor"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "nara_vitrines"
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        pause 0.3
        screenshot rw_insp.cap("nara_vitrines", maior)
        click id "nara_visitante"
        click id "nara_vitrine_processo"
        pause 0.2
        screenshot rw_insp.cap("nara_vitrines_visitante", maior)

    testcase mesa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_pv_label, rw_pv_etapa, rw_pv_poi = "favor_historia_jantar", "preparar", "favor_republica_cozinha"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Uma refeição possível"
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Olhar a mesa e passar com a panela antes de decidir"
        advance until screen "jantar_mesa_passagem"
        run Function(hud_avisos_limpar)
        run Hide("favor_aceito_aviso")
        click id "jantar_passar"
        pause 0.3
        screenshot rw_insp.cap("jantar_mesa_aberta", maior)
        click id "jantar_mexer_mesa"
        click id "jantar_passar"
        pause 0.3
        screenshot rw_insp.cap("jantar_mesa_recolhida", maior)
