# Currículo e portal de vagas (E3): comparar, abrir e voltar não mudam a
# partida; só "Candidatar-me" + confirmação escolhe a rota, e o relógio da
# cena é cobrado uma vez.
label rw_portal_teste:
    $ rw_portal_retorno = None
    call screen portal_vagas
    $ rw_portal_retorno = _return
    "Teste concluído."
    return

label rw_portal_candidatura_teste:
    call portal_vagas_candidatura
    "Teste concluído."
    return

label rw_convite_teste:
    call convite_candidatura
    "Teste concluído."
    return

label rw_curriculo_teste:
    $ rw_curriculo_retorno = None
    call screen curriculo_inicial
    $ rw_curriculo_retorno = _return
    "Teste concluído."
    return

init python:
    def rw_portal_estado():
        return (store.chosen_job, store.game_hour, store.game_minute,
                sorted(store.contacts), store.item_mochila,
                {c: getattr(store, "amizade_" + c) for c in route_contacts_order("saude")})

testsuite portal_vagas:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase curriculo_sanitiza_nome_e_genero:
        assert eval curriculo_sanitizar("", "Feminino") == {"nome": "Alex", "genero": "Feminino"}
        assert eval curriculo_sanitizar("   ", "Outro")["nome"] == "Alex"
        assert eval curriculo_sanitizar("Ana {b}[x]\\", "Masculino")["nome"] == "Ana bx"
        assert eval curriculo_sanitizar("{}[]", "Masculino")["nome"] == "Alex"
        assert eval len(curriculo_sanitizar("A" * 60, "Outro")["nome"]) == 24
        assert eval curriculo_sanitizar("  Bia  ", "Feminino")["nome"] == "Bia"
        assert eval curriculo_sanitizar("Bia", "Qualquer")["genero"] == ""
        assert eval curriculo_sanitizar(None, None) == {"nome": "Alex", "genero": ""}

    testcase dados_das_tres_vagas:
        assert eval [v["id"] for v in PORTAL_VAGAS] == ["saude", "startup", "corporativo"]
        assert eval all(v["id"] in ROUTES for v in PORTAL_VAGAS)
        assert eval all(renpy.loadable(v["marca"]) for v in PORTAL_VAGAS)
        assert eval all(v[c] for v in PORTAL_VAGAS for c in ("titulo", "produto", "proposito", "ambiente", "convite"))
        assert eval all(len(v["atividades"]) >= 3 and len(v["aprendizagem"]) >= 3 for v in PORTAL_VAGAS)
        assert eval all(set(v["equipe"]) <= set(ROUTES[v["id"]]["team"]) for v in PORTAL_VAGAS)
        # O convite promete o horário que a primeira cena da rota realmente usa.
        assert eval portal_convite_confere("saude", "story/act1_descoberta/scene_2_escritorio.rpy")
        assert eval portal_convite_confere("startup", "story/rota_startup/st_01_chegada.rpy")
        assert eval portal_convite_confere("corporativo", "story/rota_corporativo/co_01_chegada.rpy")

    testcase comparar_abrir_e_voltar_nao_altera_a_partida:
        $ rw_portal_antes = rw_portal_estado()
        run Jump("rw_portal_teste")
        pause until screen "portal_vagas"
        click id "portal_comparar"
        assert eval renpy.get_screen("portal_vagas").scope["vista"] == "comparar"
        click id "portal_comparar_voltar"
        click id "portal_detalhes_startup"
        assert eval renpy.get_screen("portal_vagas").scope["vista"] == "detalhe"
        assert eval renpy.get_screen("portal_vagas").scope["escolhida"] == "startup"
        click id "portal_detalhe_voltar"
        assert eval renpy.get_screen("portal_vagas").scope["vista"] == "lista"
        assert screen "portal_vagas"
        assert eval rw_portal_estado() == rw_portal_antes
        assert eval rw_portal_retorno is None

    testcase candidatar_pede_confirmacao_e_voltar_nao_candidata:
        $ rw_portal_antes = rw_portal_estado()
        run Jump("rw_portal_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_corporativo"
        click id "portal_candidatar"
        assert screen "portal_confirmacao"
        assert screen "portal_vagas"
        click id "portal_confirm_voltar"
        assert not screen "portal_confirmacao"
        assert eval renpy.get_screen("portal_vagas").scope["escolhida"] == "corporativo"
        assert eval rw_portal_estado() == rw_portal_antes
        click id "portal_candidatar"
        $ renpy.sound.stop()
        click id "portal_motivo_usar"
        pause 0.1
        # Escolher o motivo escreve a resposta: é o teclado aprovado para a candidatura (P07).
        assert eval "typing_application" in (renpy.sound.get_playing() or "")
        click id "portal_confirmar"
        advance until "Teste concluído."
        assert eval rw_portal_retorno == "corporativo"
        # A tela devolve a rota; a cena é quem cobra o tempo.
        assert eval (store.game_hour, store.game_minute) == rw_portal_antes[1:3]

    testcase leitura_da_selecao:
        parameter (idioma, estado) = [(None, "selecionado"), ("english", "selected")]
        $ renpy.change_language(idioma)
        run Jump("rw_portal_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_corporativo"
        click id "portal_candidatar"
        click id "portal_motivo_usar"
        pause 0.1
        $ rw_portal_lido = renpy.get_widget("portal_confirmacao", "portal_motivo_usar", base=True)._tts_all(False)
        $ rw_portal_outro = renpy.get_widget("portal_confirmacao", "portal_motivo_casa", base=True)._tts_all(False)
        $ renpy.change_language(None)
        assert eval rw_portal_lido.endswith(" " + estado)
        assert eval rw_portal_outro and not rw_portal_outro.endswith((" selected", " selecionado"))

    testcase esc_volta_um_nivel_sem_candidatar:
        run Jump("rw_portal_teste")
        pause until screen "portal_vagas"
        click id "portal_detalhes_saude"
        click id "portal_candidatar"
        keysym "K_ESCAPE"
        assert not screen "portal_confirmacao"
        assert eval renpy.get_screen("portal_vagas").scope["vista"] == "detalhe"
        keysym "K_ESCAPE"
        assert eval renpy.get_screen("portal_vagas").scope["vista"] == "lista"
        assert eval rw_portal_retorno is None

    testcase candidatura_define_somente_a_rota_indicada:
        parameter rota = ["saude", "startup", "corporativo"]
        $ rw_portal_antes = rw_portal_estado()
        run Jump("rw_portal_candidatura_teste")
        pause until screen "portal_vagas"
        click id ("portal_detalhes_" + rota)
        click id "portal_candidatar"
        assert eval renpy.get_widget("portal_confirmacao", "portal_confirm_produto").text[0] == __(portal_vaga(rota)["produto"])
        click id "portal_motivo_usar"
        click id "portal_confirmar"
        advance until "Teste concluído."
        assert eval chosen_job == rota
        assert eval rw_portal_estado()[1:] == rw_portal_antes[1:]

    testcase curriculo_devolve_dados_sanitizados:
        run Jump("rw_curriculo_teste")
        pause until screen "curriculo_inicial"
        type "Ana"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until "Teste concluído."
        assert eval rw_curriculo_retorno == {"nome": "Ana", "genero": "Outro"}

    testcase curriculo_sem_nome_usa_alex:
        run Jump("rw_curriculo_teste")
        pause until screen "curriculo_inicial"
        click id "curriculo_genero_Feminino"
        click id "curriculo_continuar"
        advance until "Teste concluído."
        assert eval rw_curriculo_retorno == {"nome": "Alex", "genero": "Feminino"}

    testcase curriculo_tratamento_e_opcional:
        run Jump("rw_curriculo_teste")
        pause until screen "curriculo_inicial"
        click id "curriculo_continuar"
        advance until "Teste concluído."
        assert eval rw_curriculo_retorno == {"nome": "Alex", "genero": ""}

    testcase curriculo_sem_tratamento_segue_para_as_vagas:
        advance until screen "choice"
        click "Ir direto ao currículo"
        advance until screen "curriculo_inicial"
        click id "curriculo_continuar"
        advance until "Você puxa a cadeira para mais perto da escrivaninha e começa a procurar as melhores vagas."
        assert eval player_name == "Alex" and player_gender == ""

    testcase convite_mostra_dia_hora_e_local_da_rota:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        $ rw_portal_antes = rw_portal_estado()
        run Jump("rw_convite_teste")
        pause until screen "convite_resposta"
        assert eval "Segunda-feira" in renpy.get_widget("convite_resposta", "convite_dia").text[0]
        assert eval portal_hora_texto(portal_vaga(rota)["convite_hora"]) in renpy.get_widget("convite_resposta", "convite_hora").text[0]
        assert eval __(portal_vaga(rota)["convite_local"]) in renpy.get_widget("convite_resposta", "convite_local").text[0]
        click id "convite_continuar"
        advance until "Teste concluído."
        assert eval rw_portal_estado() == rw_portal_antes

    testcase fluxo_real_cobra_o_avanco_uma_vez:
        parameter rota = ["saude", "startup", "corporativo"]
        advance until screen "choice"
        click "Ir direto ao currículo"
        advance until screen "curriculo_inicial"
        type "Ana"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        assert eval player_name == "Ana" and player_gender == "Outro"
        $ rw_portal_t0 = (game_hour, game_minute)
        assert eval not chosen_job
        click id ("portal_detalhes_" + rota)
        click id "portal_candidatar"
        click id "portal_motivo_usar"
        click id "portal_confirmar"
        advance until screen "convite_resposta"
        assert eval chosen_job == rota
        # Cobrança da cena: 4 min depois da escolha + 1 min de candidatura.
        assert eval (game_hour * 60 + game_minute) - (rw_portal_t0[0] * 60 + rw_portal_t0[1]) == 5
        click id "convite_continuar"
        # O guia de uso (pulável) vem depois de pegar a mochila e não cobra minutos.
        advance until screen "tutorial_passo"
        assert eval (game_hour * 60 + game_minute) - (rw_portal_t0[0] * 60 + rw_portal_t0[1]) == 5
        click id "tutorial_pular"
        advance until eval item_garrafinha
        assert eval item_mochila
        assert eval (game_hour * 60 + game_minute) - (rw_portal_t0[0] * 60 + rw_portal_t0[1]) == 5

# Integração com a viagem inicial da Terra: candidatura -> resposta -> guia ->
# trajeto (origem -> percurso -> chegada) -> relógio na hora prometida pelo convite.
init python:
    def rw_trajeto_visto():
        return bool(IM_DIAG.telas)

    def rw_minutos():
        return store.game_hour * 60 + store.game_minute

testsuite portal_integracao:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 90
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase convite_guia_trajeto_e_chegada_na_hora_prometida:
        parameter rota = ["saude", "startup", "corporativo"]
        $ IM_DIAG.telas[:] = []
        advance until screen "choice"
        click "Ir direto ao currículo"
        advance until screen "curriculo_inicial"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        click id ("portal_detalhes_" + rota)
        click id "portal_candidatar"
        click id "portal_motivo_usar"
        click id "portal_confirmar"
        advance until screen "convite_resposta"
        # Nenhum trajeto antes de "Preparar a saída".
        assert eval not rw_trajeto_visto()
        click id "convite_continuar"
        advance until screen "tutorial_passo"
        click id "tutorial_pular"
        advance until eval rw_trajeto_visto() timeout 60
        # Depois do trajeto o relógio marca a hora do convite (a chegada).
        advance until eval rw_minutos() >= portal_vaga(rota)["convite_hora"][0] * 60 + portal_vaga(rota)["convite_hora"][1] timeout 60
        assert eval rw_minutos() == portal_vaga(rota)["convite_hora"][0] * 60 + portal_vaga(rota)["convite_hora"][1]
