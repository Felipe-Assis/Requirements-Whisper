# Cartões ByeByeFumo da semana 6, no lugar das capturas antigas da scene_18
# e da scene_18_2. Roda sem rede; as capturas (suíte desligada) usam RW_INSPECAO_DIR.

init python in rw_sa_demo:
    import os
    import store

    def captura(nome):
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if not pasta:
            raise RuntimeError("Defina RW_INSPECAO_DIR para uma pasta exclusiva.")
        return os.path.join(pasta, "sa_cadastro_" + nome + ".png")

    def tela():
        return renpy.get_screen("sa_cadastro_demonstracao")

    def estado():
        return (repr(store.sa_cadastro_resultados), list(store.sa_cadastro_ordem),
                store.sa_cadastro_revisao, store.game_hour, store.game_minute)

    def sem_captura():
        return not any(renpy.showing(t) for t in ("tela_ui", "tela_ui_final", "tela_final"))

testsuite sa_cadastro_demonstracao:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "saude"

    testcase introducao_mostra_a_ficha_demo_e_os_controles:
        run Jump(rw_teste_fala_interna("scene_18_codificacao_implementacao", "Terminou um pedaço, me chama"))
        advance until "No papel eram quatro linhas"
        pause until screen "sa_cadastro_demonstracao"
        assert eval rw_sa_demo.tela().scope["tipo"] == "ficha"
        assert eval rw_sa_demo.tela().scope["candidato"]["id"] == "F-DEMO-03"
        assert eval rw_sa_demo.tela().scope["candidato"]["documento"] == "DEMO-003"
        assert eval rw_sa_demo.sem_captura()
        advance until "Você recebe a tarefa de implementar"
        assert eval not rw_sa_demo.tela()

    testcase listagem_sem_resultado_nao_inventa_execucao:
        $ sa_cadastro_resultados = {}
        $ feedback_coding = "Teste"
        $ bugs_detectados = 1
        $ rw_antes = rw_sa_demo.estado()
        run Jump(rw_teste_fala_interna("scene_18_codificacao_implementacao", "[feedback_coding]"))
        advance until "Você abre a lista de pacientes"
        pause until screen "sa_cadastro_demonstracao"
        assert eval rw_sa_demo.tela().scope["tipo"] == "listagem"
        assert eval not any(l["executado"] for l in sa_cadastro_demo_casos())
        assert eval rw_sa_demo.sem_captura()
        assert eval rw_antes == rw_sa_demo.estado()
        advance until not screen "sa_cadastro_demonstracao"
        assert eval not rw_sa_demo.tela()

    testcase listagem_le_o_ensaio_da_bancada:
        $ pista_usar("saude_p_cpf")
        $ sa_cadastro_resolver()
        $ sa_cadastro_ensaiar("nome_ausente")
        $ feedback_coding = "Teste"
        $ bugs_detectados = 0
        $ rw_antes = rw_sa_demo.estado()
        run Jump(rw_teste_fala_interna("scene_18_codificacao_implementacao", "[feedback_coding]"))
        advance until "Você abre a lista de pacientes"
        pause until screen "sa_cadastro_demonstracao"
        $ rw_linhas = sa_cadastro_demo_casos()
        assert eval all(l["executado"] and not l["indevida"] for l in rw_linhas)
        assert eval [l["caso"] for l in rw_linhas] == list(SA_CADASTRO_CASOS)
        assert eval rw_antes == rw_sa_demo.estado()

    testcase listagem_marca_so_o_caso_executado_e_a_ficha_indevida:
        $ sa_cadastro_resultados = {}
        $ sa_cadastro_ordem = ["gravar", "validar", "duplicidade"]
        $ sa_cadastro_ensaiar("duplicata")
        $ rw_linhas = {l["caso"]: l for l in sa_cadastro_demo_casos()}
        assert eval rw_linhas["duplicata"]["executado"] and rw_linhas["duplicata"]["indevida"]
        assert eval not rw_linhas["valido"]["executado"]

    testcase dia_seguinte_mostra_a_entrega:
        parameter demo = [True, False]
        $ revisoes_realizadas = []
        $ rw_antes = rw_sa_demo.estado()
        $ fala = "Assim a gente ainda aprende como" if demo else "Quando eu for revisar o código"
        run Jump(rw_teste_fala_interna("scene_18_2_codificacao_final", fala))
        advance until "Após a entrega para revisão"
        pause until screen "sa_cadastro_demonstracao"
        assert eval rw_sa_demo.tela().scope["tipo"] == "entrega"
        assert eval rw_sa_demo.sem_captura()
        assert eval rw_antes == rw_sa_demo.estado()
        advance until eval not rw_sa_demo.tela()
        if eval demo:
            advance until "Volta um passo? Quero anotar como você chegou nisso."
            assert eval renpy.showing("developer_test")
        else:
            advance until "Li no PR por que você fez assim."
            assert eval renpy.showing("developer_coding")
        advance until "Você solta os ombros"
        assert eval not renpy.showing("developer_test") and not renpy.showing("developer_coding")


    testcase recepcao_so_confirma_a_entrega_consistente:
        parameter publicou = [False, True]
        $ sa_cadastro_aberta = True
        $ sa_cadastro_ordem = ["validar", "duplicidade", "gravar"]
        $ pistas_usadas.add("saude_p_cpf")
        python:
            for caso in SA_CADASTRO_CASOS:
                sa_cadastro_ensaiar(caso)
        if eval publicou:
            $ projeto_publicar("saude")
        run Jump("scene_21_foto")
        advance until eval "levantei, voltei" in (_last_say_what or "") or "equipe inteira na recepção" in (_last_say_what or "")
        assert eval ("levantei, voltei" in _last_say_what) == publicou


# Capturas para revisão visual (fora da suíte padrão).
testsuite sa_cadastro_demonstracao_capturas:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ _preferences.transitions = 0
        $ chosen_job = "saude"

    testcase capturas_dos_tres_cartoes:
        parameter variante = ["normal", "maior", "small", "small_maior"]
        $ persistent.texto_maior = variante.endswith("maior")
        $ rw_variantes = list(config.variants)
        if eval variante.startswith("small"):
            $ config.variants = ["small"] + rw_variantes
            $ renpy.style.rebuild()
        $ sufixo = "_" + variante
        run Jump(rw_teste_fala_interna("scene_18_codificacao_implementacao", "Terminou um pedaço, me chama"))
        advance until "No papel eram quatro linhas"
        pause 0.5
        screenshot rw_sa_demo.captura("ficha" + sufixo)
        $ sa_cadastro_resultados = {}
        $ feedback_coding = "Teste"
        $ bugs_detectados = 1
        run Jump(rw_teste_fala_interna("scene_18_codificacao_implementacao", "[feedback_coding]"))
        advance until "Você abre a lista de pacientes"
        pause 0.5
        screenshot rw_sa_demo.captura("listagem_vazia" + sufixo)
        $ sa_cadastro_ensaiar("duplicata")
        $ entrega_pr = "demo"
        run Jump(rw_teste_fala_interna("scene_18_2_codificacao_final", "Assim a gente ainda aprende como"))
        advance until "Após a entrega para revisão"
        pause 0.5
        screenshot rw_sa_demo.captura("entrega" + sufixo)
        $ config.variants = rw_variantes
        $ persistent.texto_maior = False
