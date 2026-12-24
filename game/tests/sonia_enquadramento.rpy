# Ensaio opt-in da oferta real; os arquivos ficam no diretório informado.
init python:
    def rw_sonia_foto(nome):
        import os
        raiz = os.environ.get("RW_SONIA_CAPTURAS")
        if not raiz:
            raise RuntimeError("Defina RW_SONIA_CAPTURAS em uma pasta exclusiva.")
        return os.path.join(raiz, nome + ".png")

    def rw_sonia_limites():
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", "saude_npc_recepcao")
        escolha = renpy.get_widget("choice", "choice_scroll")
        desenho = renpy.render(escolha, config.screen_width, config.screen_height, 0, 0)
        largura = desenho.width
        # Sem fala na tela, a lista de opções termina 60 px acima do pé.
        topo_menu = config.screen_height - 60 - desenho.height
        esquerda_menu = (config.screen_width - largura) / 2.0
        # No PNG neutral, a borda direita do rosto está antes do pixel 570.
        while d is not None and (not hasattr(d, "state") or d.state.xpos is None or d.state.zoom not in (0.28, 0.6)):
            d = getattr(d, "child", None)
        if d is None:
            raise AssertionError("Transform da Sônia não encontrado")
        estado = d.state
        x = float(estado.xpos.absolute) + estado.xpos.relative * config.screen_width
        largura_sprite = 1024 * estado.zoom
        ancora = float(estado.xanchor.absolute) + estado.xanchor.relative * largura_sprite
        direita_rosto = x - ancora + 570 * estado.zoom
        return direita_rosto, esquerda_menu, topo_menu

    def rw_sonia_custos():
        return (store.game_hour, store.game_minute, store.im_minutos, store.energia_semana, store.energia_diaria)

label rw_sonia_acao_integrada:
    call im_executar(4, rw_sonia_op["valor"])
    "Fim da mentoria integrada."
    return

testsuite sonia_enquadramento:
    enabled False
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 60
            renpy._rw_sonia_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "saude"
        $ contato_saude_npc_recepcao = False

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_sonia_prefs
        $ del renpy._rw_sonia_prefs

    testcase rosto_e_opcoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        assert eval rw_sonia_presente()
        assert eval renpy.get_widget("choice", "choice_opcao_0") is not None
        assert eval renpy.get_widget("choice", "choice_opcao_1") is not None
        pause 0.3
        screenshot rw_sonia_foto("oferta_maior" if maior else "oferta_normal")
        $ rw_sonia_limite = rw_sonia_limites()
        # As opções ficam ao lado do rosto ou abaixo dele (o queixo está a menos de 1/3 da altura).
        assert eval rw_sonia_limite[0] + 5 <= rw_sonia_limite[1] or rw_sonia_limite[2] > config.screen_height * 0.4

    testcase consentimento_e_custo:
        parameter aceitar = [False, True]
        $ rw_sonia_antes = rw_sonia_custos()
        $ rw_sonia_amizade = amizade_saude_npc_recepcao
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        assert eval rw_sonia_presente() and not contato_saude_npc_recepcao
        assert eval rw_sonia_custos() == rw_sonia_antes
        if eval aceitar:
            click "Trocar contato com"
        else:
            click "Deixar a troca de contato"
        advance until "Fim da cena."
        assert eval rw_sonia_custos() == rw_sonia_antes
        assert eval bool(contato_saude_npc_recepcao) == aceitar
        assert eval ("saude_npc_recepcao" in contacts) == aceitar
        assert eval amizade_saude_npc_recepcao == rw_sonia_amizade
        run Jump("rw_sonia_cena")
        if eval not aceitar:
            advance until screen "choice"
            assert eval rw_sonia_presente()
            click "Deixar a troca de contato"
        advance until "Fim da cena."
        assert eval rw_sonia_custos() == rw_sonia_antes
        assert eval sorted(contacts).count("saude_npc_recepcao") == int(aceitar)
        assert eval amizade_saude_npc_recepcao == rw_sonia_amizade

    testcase recusa_por_teclado:
        $ rw_sonia_antes = rw_sonia_custos()
        run Jump("rw_sonia_cena")
        advance until screen "choice"
        assert eval rw_sonia_presente()
        run Function(renpy.set_focus, "choice", "choice_opcao_1")
        keysym "K_RETURN"
        advance until "Fim da cena."
        assert eval not contato_saude_npc_recepcao
        assert eval "saude_npc_recepcao" not in contacts
        assert eval rw_sonia_custos() == rw_sonia_antes

    testcase custo_da_mentoria_no_chamador:
        $ im_iniciar(4)
        $ mentoria_passos["saude"] = 2
        $ im_local = "ambulatorio"
        $ energia_semana = 8
        $ rw_sonia_op = next(o for o in im_opcoes(4) if o["acao"] == "mentoria" and o["poi"] == "ambulatorio")
        $ rw_sonia_minutos = im_minutos
        $ rw_sonia_energia = energia_semana
        $ rw_sonia_relogio = game_hour * 60 + game_minute
        run Jump("rw_sonia_acao_integrada")
        advance until screen "choice"
        assert eval rw_sonia_presente()
        assert eval im_minutos == rw_sonia_minutos - rw_sonia_op["min_acao"]
        assert eval energia_semana == rw_sonia_energia + min(0, rw_sonia_op["energia"])
        assert eval im_registro_bloco()["pagas"].count(list(rw_sonia_op["valor"])) == 1
        click "Deixar a troca de contato"
        advance until "Fim da mentoria integrada."
        assert eval im_minutos == rw_sonia_minutos - rw_sonia_op["min_acao"]
        assert eval energia_semana == rw_sonia_energia + min(0, rw_sonia_op["energia"])
        assert eval game_hour * 60 + game_minute == rw_sonia_relogio + rw_sonia_op["min_acao"]
        assert eval im_registro_bloco()["pagas"].count(list(rw_sonia_op["valor"])) == 1
