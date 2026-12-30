# Monitor do ensaio na co_18 (só leitura) e cartão nativo da consulta do 48213.
# Roda sem rede, sem aula e sem backend.

init python in rw_co_monitor:
    import os

    def contraste(a, b):
        def lum(h):
            h = h.lstrip("#")
            c = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
            c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        x, y = sorted((lum(a), lum(b)), reverse=True)
        return (x + 0.05) / (y + 0.05)

    def captura(nome):
        pasta = os.environ.get("RW_CO_MONITOR_DIR")
        if not pasta:
            raise RuntimeError("Defina RW_CO_MONITOR_DIR para uma pasta exclusiva.")
        return os.path.join(pasta, nome + ".png")

    def colunas():
        return renpy.get_screen("co_ensaio_monitor").scope["colunas"]

label rw_teste_co_monitor:
    "Início do teste do monitor."
    call co_janela_registro_monitor
    "Fim do teste do monitor."
    return

testsuite co_ensaio_monitor:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo"

    # ---- Dados: cada papel da quarta vê o que de fato leu ----

    testcase quem_leu_o_registro_ve_tempo_e_linhas:
        $ c = co_ensaio_comparacao("rollback", "marca", ["restauracao", "marca"])
        $ a, b, p = c["colunas"]
        assert eval c["estado"] == "ok" and c["fonte"] == "registro"
        assert eval (a["estado"], a["minutos"], a["antes"], a["depois"]) == ("observado", 6, 14, 0)
        assert eval (b["estado"], b["minutos"], b["antes"], b["depois"]) == ("observado", 4, 14, 14)
        assert eval b["escolhida"] and not a["escolhida"]
        assert eval p["estado"] == "pendente" and p["motivo"] == "nao_ensaiada" and p["minutos"] is None

    testcase descanso_ve_so_o_que_a_mensagem_trouxe:
        $ c = co_ensaio_comparacao("descanso", "marca", [])
        assert eval c["fonte"] == "mensagem"
        assert eval [x["estado"] for x in c["colunas"][:2]] == ["relatado", "relatado"]
        assert eval all(x["minutos"] is None for x in c["colunas"])
        assert eval c["colunas"][0]["depois"] == 0 and c["colunas"][1]["depois"] == 14

    testcase linha_nao_aberta_fica_pendente:
        $ c = co_ensaio_comparacao("ensaio", "marca", ["marca"])
        assert eval c["colunas"][0]["estado"] == "pendente" and c["colunas"][0]["motivo"] == "nao_aberta"
        assert eval c["colunas"][0]["antes"] is None

    testcase sem_registro_ou_reversao_desconhecida_nao_inventa:
        assert eval co_ensaio_comparacao("ensaio", "", [])["estado"] == "sem_registro"
        assert eval co_ensaio_comparacao("ensaio", "outra", ["marca"])["colunas"] == []

    testcase pausa_escolhida_aparece_como_pendente:
        $ c = co_ensaio_comparacao("ensaio", "pausa", ["restauracao", "marca"])
        assert eval [x["id"] for x in c["colunas"] if x["escolhida"]] == ["pausa"]
        assert eval c["colunas"][2]["estado"] == "pendente"

    # ---- Tela: comparar e sair, sem gravar ensaio nem andar o relógio ----

    testcase monitor_compara_e_sai_sem_mudar_a_partida:
        $ co_ensaio_papel, co_ensaio_reversao, co_ensaio_dados_vistos = "rollback", "marca", ["restauracao", "marca"]
        $ set_time(2, 15)
        $ rw_antes = (list(co_ensaio_dados_vistos), co_ensaio_reversao, co_ensaio_decidido_por, game_hour, game_minute, dict(aprendizagem))
        run Jump("rw_teste_co_monitor")
        advance until screen "co_ensaio_monitor"
        assert eval [c["id"] for c in rw_co_monitor.colunas()] == ["marca"]
        click id "co_monitor_comparar"
        pause until eval len(rw_co_monitor.colunas()) == 3
        click id "co_monitor_seguir"
        advance until "Fim do teste do monitor."
        assert eval rw_antes == (list(co_ensaio_dados_vistos), co_ensaio_reversao, co_ensaio_decidido_por, game_hour, game_minute, dict(aprendizagem))

    testcase monitor_sem_registro_so_oferece_seguir:
        $ co_ensaio_reversao = ""
        run Jump("rw_teste_co_monitor")
        advance until screen "co_ensaio_monitor"
        assert eval renpy.get_screen("co_ensaio_monitor").scope["cmp"]["estado"] == "sem_registro"
        assert eval renpy.get_screen("co_ensaio_monitor").scope["colunas"] == []
        click id "co_monitor_seguir"
        advance until "Fim do teste do monitor."

    # ---- Cartão da consulta: o caso do sábado, coerente com a bancada ----

    testcase consulta_mostra_o_chamado_em_atendimento:
        $ c = co_consulta_wellington()
        $ b = co_farol_dados_iniciais()["48213"]
        assert eval c["id"] == "48213" and c["titulo"] == b["titulo"] and c["solicitante"] == b["solicitante"] == "Edson"
        assert eval c["estado"] == "Em atendimento"
        assert eval any(e.get("solucao_anterior") for e in c["historico"])
        run Jump(rw_teste_fala_interna("co_18_implantacao_avaliacao", "eu reabri pelo celular"))
        advance until "Na tela, o chamado do Wellington"
        pause until screen "co_consulta_solicitante"
        assert eval not renpy.showing("tela_farol")
        advance until "E ninguém precisou ligar pra ninguém"
        assert eval not renpy.get_screen("co_consulta_solicitante")

    # ---- Contraste e forma ----

    testcase cores_mantem_contraste_e_hachura_desenha:
        $ k = CO_MONITOR_CORES
        assert eval rw_co_monitor.contraste(k["tinta"], k["cartao"]) >= 4.5 and rw_co_monitor.contraste(k["meta"], k["cartao"]) >= 4.5
        assert eval rw_co_monitor.contraste(k["tinta"], k["papel"]) >= 4.5 and rw_co_monitor.contraste("#ffffff", k["ameixa"]) >= 4.5
        assert eval rw_co_monitor.contraste(k["borda"], k["cartao"]) >= 3 and rw_co_monitor.contraste(k["listra"], k["papel"]) >= 3
        assert eval renpy.render(CoHachura(), 120, 60, 0, 0).width == 120


# Capturas para revisão visual (fora da suíte padrão): defina RW_CO_MONITOR_DIR.
testsuite co_ensaio_monitor_capturas:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo"

    testcase capturas_monitor_e_consulta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ co_ensaio_papel, co_ensaio_reversao, co_ensaio_dados_vistos = "descanso", "marca", []
        run Jump("rw_teste_co_monitor")
        advance until screen "co_ensaio_monitor"
        click id "co_monitor_comparar"
        pause until eval len(rw_co_monitor.colunas()) == 3
        pause 0.3
        screenshot rw_co_monitor.captura("monitor_descanso" + ("_maior" if maior else ""))
        click id "co_monitor_seguir"
        advance until "Fim do teste do monitor."
        $ co_ensaio_papel, co_ensaio_dados_vistos = "ensaio", ["marca"]
        run Jump("rw_teste_co_monitor")
        advance until screen "co_ensaio_monitor"
        click id "co_monitor_comparar"
        pause 0.3
        screenshot rw_co_monitor.captura("monitor_ensaio_pendente" + ("_maior" if maior else ""))
        click id "co_monitor_seguir"
        run Jump(rw_teste_fala_interna("co_18_implantacao_avaliacao", "eu reabri pelo celular"))
        advance until "Na tela, o chamado do Wellington"
        pause until screen "co_consulta_solicitante"
        pause 0.5
        screenshot rw_co_monitor.captura("consulta" + ("_maior" if maior else ""))
        $ persistent.texto_maior = False
