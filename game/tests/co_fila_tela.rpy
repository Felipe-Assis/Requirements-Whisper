# TV da central na retrospectiva da co_18 (piloto 3): ordem livre dos quatro chamados.
# Roda sem rede, sem aula e sem backend.

init python in rw_co_fila:
    import store
    from store import config
    def ids(regra):
        return [c["id"] for c in store.co_fila_simular(regra)["ordem"]]

    def caixa(wid):
        # Área do botão com esse id na tela da TV (num textbutton o id aponta para o Text).
        w = renpy.get_widget("co_fila_tela", wid)
        for f in renpy.display.focus.focus_list:
            if f.x is None or f.x is False:
                continue
            if f.widget is w or getattr(f.widget, "child", None) is w:
                return (f.x, f.y, f.w, f.h)
        return None

    def cabe(wid):
        x, y, w, h = caixa(wid)
        return x >= 0 and y >= 0 and x + w <= config.screen_width and y + h <= config.screen_height

    def variante_small(ligar):
        v = [x for x in config.variants if x not in ("touch", "small")]
        config.variants = (["touch", "small"] + v) if ligar else v
        renpy.restart_interaction()

label rw_teste_co_fila_tv:
    "Início do teste da TV."
    call co_retrospectiva_fila
    "Fim do teste da TV."
    return

testsuite co_fila_tela:
    before testcase:
        $ renpy._rw_co_fila_prefs = (persistent.im_pular, _preferences.transitions, _preferences.text_cps, persistent.texto_maior)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ persistent.im_pular = True
        $ _preferences.transitions = 0
        $ _preferences.text_cps = 0
        $ chosen_job = "corporativo"
        $ universidade_caderno, universidade_apoios, co_retro_notas = {}, {}, {}
        $ co_retro_fila_regras, co_retro_fila_primeira, co_retro_fila, co_retro_fila_ordem = [], "", "", []

    after testcase:
        $ persistent.im_pular, _preferences.transitions, _preferences.text_cps, persistent.texto_maior = renpy._rw_co_fila_prefs
        $ rw_co_fila.variante_small(False)

    # ---- Função pura: os atalhos dão o mesmo que as regras de sempre ----

    testcase ordem_livre_reproduz_os_tres_atalhos_e_os_prazos:
        $ a, b, c = (co_fila_simular_ordem(rw_co_fila.ids(k)) for k in ("chegada", "prioridade", "prazo"))
        assert eval rw_co_fila.ids("chegada") == ["48301", "48302", "48303", "48304"]
        assert eval rw_co_fila.ids("prioridade") == ["48302", "48303", "48304", "48301"]
        assert eval rw_co_fila.ids("prazo") == ["48303", "48302", "48304", "48301"]
        assert eval (a["atrasados"], a["atraso_max"], co_fila_hora(a["fim"]["48303"])) == (["48303"], 51, "9h45")
        assert eval (b["atrasados"], b["atraso_max"], co_fila_hora(b["fim"]["48303"])) == (["48303"], 21, "9h15")
        assert eval c["atrasados"] == [] and c["atraso_max"] == 0
        assert eval co_fila_simular("prioridade")["espera"] == b["espera"]
        assert eval co_fila_regra_da_ordem(["48303", "48302", "48301", "48304"]) is None

    testcase aplicar_nao_altera_a_lista_recebida:
        $ base = rw_co_fila.ids("chegada")
        $ nova = co_fila_aplicar(base, ("trocar", 0, 2))
        assert eval base == ["48301", "48302", "48303", "48304"] and nova == ["48303", "48302", "48301", "48304"]
        assert eval co_fila_aplicar(base, ("trocar", 3, 4)) == base
        assert eval co_fila_aplicar(base, ("regra", "prazo")) == rw_co_fila.ids("prazo")

    # ---- Tela: tocar/setas, Edson interrompe, a saída fecha e segue para a triagem ----

    testcase tv_monta_por_toque_e_setas_e_conta_as_regras_coincidentes:
        $ set_time(16, 0)
        $ rw_antes = (dict(aprendizagem), co_ok_risco, co_retro_triagem)
        run Jump("rw_teste_co_fila_tv")
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "co_fila_tela"
        # Toque: impressora (vaga 1) e VPN (vaga 3) trocam; todos cabem, nenhuma regra coincide.
        click id "co_fila_cartao_0"
        click id "co_fila_cartao_2"
        pause until eval renpy.get_screen("co_fila_tela").scope["ordem"][0] == "48303"
        assert eval co_retro_fila_regras == []
        # Atalho por prioridade: a VPN passa 21 min do prazo e Edson fala com a TV à vista.
        click id "co_fila_regra_prioridade"
        advance until "ainda passa do prazo"
        assert eval renpy.get_screen("co_fila_vista") and not renpy.get_screen("co_fila_tela")
        advance until screen "co_fila_tela"
        # Seta: VPN um lugar antes vira a ordem do desempate por prazo.
        assert eval not renpy.get_screen("co_fila_vista")
        click id "co_fila_antes_1"
        pause until eval renpy.get_screen("co_fila_tela").scope["ordem"] == rw_co_fila.ids("prazo")
        click id "co_fila_ficar"
        advance until "só mudou o desempate."
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until "Fim do teste da TV."
        assert eval co_retro_fila_regras == ["prioridade", "prazo"] and co_retro_fila_primeira == "prioridade" and co_retro_fila == "prazo"
        assert eval co_retro_fila_ordem == rw_co_fila.ids("prazo") and co_retro_triagem == "manual"
        assert eval rw_antes[:2] == (dict(aprendizagem), co_ok_risco)
        assert eval (game_hour, game_minute) == (16, 10)

    testcase voltar_cai_no_menu_de_regras_de_sempre:
        run Jump("rw_teste_co_fila_tv")
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "co_fila_tela"
        click id "co_fila_voltar"
        advance until screen "choice"
        assert eval len(renpy.get_screen("choice").scope["items"]) == 3
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until "Fim do teste da TV."
        assert eval co_retro_fila_primeira == co_retro_fila == "prazo" and co_retro_fila_ordem == []

    testcase tv_cabe_com_texto_maior_e_na_variante_small:
        parameter modo = ["maior", "small", "small_maior"]
        $ persistent.texto_maior = "maior" in modo
        $ rw_co_fila.variante_small("small" in modo)
        run Jump("rw_teste_co_fila_tv")
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "co_fila_tela"
        pause 0.2
        assert eval all(rw_co_fila.cabe(w) for w in ("co_fila_cartao_0", "co_fila_cartao_3", "co_fila_antes_3", "co_fila_regra_prazo", "co_fila_ficar"))
        click id "co_fila_ficar"
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until "Fim do teste da TV."


# Capturas para revisão visual (fora da suíte padrão): defina RW_CO_FILA_DIR.
testsuite co_fila_tela_capturas:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo"

    after testcase:
        $ persistent.texto_maior = False
        $ rw_co_fila.variante_small(False)

    testcase capturas_tv:
        parameter modo = ["normal", "maior", "small_maior"]
        $ persistent.texto_maior = "maior" in modo
        $ rw_co_fila.variante_small("small" in modo)
        run Jump("rw_teste_co_fila_tv")
        advance until screen "choice"
        click id "choice_opcao_2"
        advance until screen "co_fila_tela"
        click id "co_fila_cartao_1"
        pause 0.3
        $ import os
        screenshot os.path.join(os.environ["RW_CO_FILA_DIR"], "tv_" + modo + ".png")
