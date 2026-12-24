# Cartões de chamado e auditoria do Compasso nas semanas 3, 6 e 7.
# Roda sem rede e sem backend; as capturas (suíte desligada) usam RW_INSPECAO_DIR.

init python in rw_co_cartao:
    import os

    def captura(nome):
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if not pasta:
            raise RuntimeError("Defina RW_INSPECAO_DIR para uma pasta exclusiva.")
        return os.path.join(pasta, "co_cartao_" + nome + ".png")

    def registro():
        return renpy.get_screen("co_cartao_chamado").scope["r"]

testsuite co_cartao_chamado:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo"

    testcase auditoria_mostra_o_evento_da_rotina_sem_alterar_a_bancada:
        $ rw_antes = (repr(co_farol_amostra), repr(co_farol_testes))
        run Jump(rw_teste_fala_interna("co_17_testes_seguranca", "Começa pelos perfis"))
        advance until screen "co_cartao_auditoria"
        $ rw_evento = renpy.get_screen("co_cartao_auditoria").scope["evento"]
        assert eval rw_evento["autor"] == "sistema" and rw_evento["solucao"] == CO_FAROL_RN07
        $ rw_acessos = rw_ft_textos_tela("co_cartao_auditoria")
        assert eval rw_acessos.count("Sem acesso") == 2 and "Próprio setor" in rw_acessos and "Todos os setores" in rw_acessos
        assert eval renpy.get_screen("co_cartao_auditoria").scope["chamado"]["estado"] == "Resolvido"
        advance until screen "choice"
        assert eval not renpy.get_screen("co_cartao_auditoria")
        run Jump(rw_teste_fala_interna("co_17_testes_seguranca", "Vinte segundos. Isso cabe"))
        advance until screen "co_cartao_auditoria"
        advance until "Na auditoria interna de 2021"
        assert eval not renpy.get_screen("co_cartao_auditoria")
        assert eval rw_antes == (repr(co_farol_amostra), repr(co_farol_testes))

    testcase prototipo_da_co09_mostra_edson_como_exemplo:
        run Jump(rw_teste_fala_interna("co_09_historias", "Tenho um protótipo da tela"))
        advance until "Na tela, um cartão limpo"
        pause until screen "co_cartao_chamado"
        $ r = rw_co_cartao.registro()
        assert eval r["solicitante"] == "Edson" and r["titulo"] == "VPN do Wellington"
        assert eval r["estado_publico"] == "Resolvido" and r["solucao"]
        assert eval renpy.get_screen("co_cartao_chamado").scope["dados"]["fonte"] == "exemplo"
        assert eval not renpy.showing("tela_farol")
        advance until "Entendi, entendi"
        assert eval not renpy.get_screen("co_cartao_chamado")

    testcase revisao_da_co16_le_a_amostra_sem_mudar_a_partida:
        # Rodada real da bancada com a mudança só na tela: a consulta e a gestão divergem.
        $ co_farol_escolher_patch("tela")
        $ co_farol_ensaiar("vazio")
        $ rw_antes = (repr(co_farol_amostra), repr(co_farol_testes), game_hour, game_minute)
        run Jump(rw_teste_fala_interna("co_16_codificacao", "Abri meu pull request"))
        advance until "Na homologação, o Compasso mostra"
        pause until screen "co_cartao_chamado"
        $ r = rw_co_cartao.registro()
        assert eval r["solicitante"] == "Edson" and r["estado_publico"] == "Em atendimento" and r["estado"] == "Resolvido"
        assert eval renpy.get_screen("co_cartao_chamado").scope["divergente"]
        assert eval rw_antes == (repr(co_farol_amostra), repr(co_farol_testes), game_hour, game_minute)
        advance until screen "choice"
        assert eval not renpy.get_screen("co_cartao_chamado")

    testcase homologacao_sem_bancada_usa_o_chamado_inicial:
        $ co_farol_amostra = {}
        $ d = co_cartao_homologacao()
        assert eval d["fonte"] == "inicial" and d["registro"]["estado_publico"] == "Em atendimento"
        assert eval co_farol_amostra == {}

    testcase fim_da_tarde_da_co16_mostra_a_regra_no_servidor:
        $ d = co_cartao_corrigido()
        assert eval d["registro"]["estado_publico"] == "Resolvido" and d["registro"]["atendente"] and d["registro"]["solucao"]
        assert eval d["teste"] == {"resposta": "recusado", "estado": "Em atendimento"}
        run Jump(rw_teste_fala_interna("co_16_codificacao", "Os testes de caracterização rodam"))
        advance until "aparece como deveria"
        pause until screen "co_cartao_chamado"
        assert eval renpy.get_screen("co_cartao_chamado").scope["dados"]["fonte"] == "corrigido"
        advance until "Funciona na homologação"
        assert eval not renpy.get_screen("co_cartao_chamado")


# Capturas para revisão visual (fora da suíte padrão).
testsuite co_cartao_chamado_capturas:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "corporativo"

    testcase capturas_dos_cartoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ sufixo = "_maior" if maior else ""
        run Jump(rw_teste_fala_interna("co_09_historias", "Tenho um protótipo da tela"))
        advance until "Na tela, um cartão limpo"
        pause 0.5
        screenshot rw_co_cartao.captura("prototipo" + sufixo)
        $ co_farol_escolher_patch("tela")
        $ co_farol_ensaiar("vazio")
        run Jump(rw_teste_fala_interna("co_16_codificacao", "Abri meu pull request"))
        advance until "Na homologação, o Compasso mostra"
        pause 0.5
        screenshot rw_co_cartao.captura("homologacao" + sufixo)
        run Jump(rw_teste_fala_interna("co_16_codificacao", "Os testes de caracterização rodam"))
        advance until "aparece como deveria"
        pause 0.5
        screenshot rw_co_cartao.captura("corrigido" + sufixo)
        run Hide("co_cartao_chamado")
        run Jump(rw_teste_fala_interna("co_17_testes_seguranca", "Começa pelos perfis"))
        advance until screen "co_cartao_auditoria"
        pause 0.5
        screenshot rw_co_cartao.captura("auditoria" + sufixo)
        $ persistent.texto_maior = False
