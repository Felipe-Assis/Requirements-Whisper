# Fluxo real de visita e conversa; a fixture prepara somente o passado.
label rw_cv_fluxo:
    $ im_mostrar_local({"poi": "favor_cafe_esquina"})
    call im_executar(6, ("acao", "favor_cafe_esquina", "convivencia", "nina_cafe"))
    "Fim do reencontro com Nina."
    return


# Passeio de um local qualquer: rw_cv_poi, rw_cv_semana e rw_cv_eid vêm da fixture.
label rw_cv_encontro:
    $ im_mostrar_local({"poi": rw_cv_poi})
    call im_executar(rw_cv_semana, ("acao", rw_cv_poi, "convivencia", rw_cv_eid))
    "Fim do reencontro."
    return


# Fixtures do passado dos três favores do piloto. Cada etapa é carimbada na semana
# em que ocorreu; depois o relógio vai para a semana do passeio.
init python:
    def rw_cv_chegada(cid, poi, semana, eid):
        chat_conhecer(cid)
        setattr(store, "contato_" + cid, False)
        setattr(store, "disponivel_" + cid, True)
        im_iniciar(semana)
        store.im_local = poi
        store.im_minutos = 240
        store.energia_semana = 8
        store.rw_cv_poi, store.rw_cv_semana, store.rw_cv_eid = poi, semana, eid

    def rw_cv_recusado(favor, cid, poi, semana, eid):
        # Conheceu a pessoa e recusou o favor: não há missão aberta, então o passeio público existe.
        im_iniciar(4)
        favor_escolher(favor, "convite", "recusado")
        rw_cv_chegada(cid, poi, semana, eid)

    def rw_cv_passado_sergio(formato="catalogo", retorno=True):
        im_iniciar(5)
        favor_iniciar("catalogo")
        favor_escolher("catalogo", "formato", formato)
        favor_retornar("catalogo", "preparar")
        if retorno:
            favor_escolher("catalogo", "atualizado_por_sergio", True)
            favor_retornar("catalogo", "retorno")
        rw_cv_chegada("favor_sergio", "favor_praca", 7, "sergio_feira")

    def rw_cv_passado_nair(devolvida=None):
        im_iniciar(5)
        favor_iniciar("feira")
        favor_escolher("feira", "escolha", "luminaria")
        favor_emprestar("feira", "feira_luminaria", NOME_FAVOR_NAIR, 8)
        favor_retornar("feira", "preparar")
        im_iniciar(8)
        if devolvida is not None:
            favor_escolher("feira", "luminaria_devolvida", devolvida)
            favor_retornar("feira", "retorno")
            if devolvida:
                favor_devolver("feira", "feira_luminaria")
        rw_cv_chegada("favor_nair", "favor_galeria_corredor", 8, "nair_galeria")

    def rw_cv_passado_danilo(politica="ordem_completos", publica=2, retorno=True, semana=7):
        im_iniciar(4)
        favor_iniciar("copa_aterro")
        favor_escolher("copa_aterro", "site", {"politica": politica, "publica": publica, "credito": "revisão em conjunto"})
        for etapa in ("combinar", "conferir", "remarcar") + (("retorno",) if retorno else ()):
            favor_retornar("copa_aterro", etapa)
        rw_cv_chegada("copa_danilo", "favor_cafe_esquina", semana, "danilo_cafe")

    def rw_cv_danilo_fato_novo():
        # Semana 7: a versão 2 foi publicada e a conversa de retorno aconteceu.
        im_iniciar(7)
        site = favor_estado("copa_aterro")["escolhas"]["site"]
        site["publica"] = 2
        favor_escolher("copa_aterro", "site", site)
        favor_retornar("copa_aterro", "retorno")
        store.im_local = "favor_cafe_esquina"
        store.im_minutos = 240
        store.energia_semana = 8
        store.rw_cv_semana = 7


testsuite convivencia:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_cv_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            ts._test.timeout = 45
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ player_name = "Alex"
        $ joice_conhecida = True
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ convivencia_memoria = {}
        $ im_iniciar(4)
        $ favor_iniciar("concurso_joice")
        $ favor_retornar("concurso_joice", "preparar")
        $ chat_conhecer("favor_nina")
        $ contato_favor_nina = False
        $ disponivel_favor_nina = True
        $ im_iniciar(6)
        $ im_local = "favor_cafe_esquina"
        $ im_minutos = 240
        $ energia_semana = 8

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_cv_prefs
        $ del renpy._rw_cv_prefs

    testcase encontro_no_mapa_sem_custo_extra:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        assert eval any(o["acao"] == "convivencia" and o["alvo"] == "nina_cafe" for o in im_opcoes(6))
        $ rw_cv_minutos = im_minutos
        $ rw_cv_energia = energia_semana
        $ rw_cv_favor = favor_estado("concurso_joice")
        run Jump("rw_cv_fluxo")
        advance until screen "choice"
        screenshot rw_insp.cap("convivencia_nina", maior)
        click "Você também gosta de costurar para si?"
        advance until screen "choice"
        click "Trocar contato com Nina"
        advance until "Fim do reencontro com Nina."
        assert eval convivencia_memoria["nina_cafe"] == 6
        assert eval contato_favor_nina and "favor_nina" in contacts
        assert eval im_minutos == rw_cv_minutos and energia_semana == rw_cv_energia
        assert eval favor_estado("concurso_joice") == rw_cv_favor
        assert eval not convivencia_registrar("nina_cafe")
        assert eval "favor_nina" in favor_presentes(im_local, 6)
        assert eval not convivencia_elegiveis(im_local)

    testcase recusar_telefone_nao_desfaz_conversa:
        run Jump("rw_cv_fluxo")
        advance until screen "choice"
        click "Eu escolheria um salgado e guardaria o retalho"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro com Nina."
        assert eval "nina_cafe" in convivencia_memoria
        assert eval not contato_favor_nina
        assert eval chat_contato_pode_trocar("favor_nina")

    testcase save_load_preserva_encontro_e_contato:
        run Jump("rw_cv_fluxo")
        advance until screen "choice"
        click "Você também gosta de costurar para si?"
        advance until screen "choice"
        click "Trocar contato com Nina"
        advance until "Fim do reencontro com Nina."
        run FileSave("rw_convivencia", confirm=False)
        pause 0.2
        $ convivencia_memoria = {}
        $ contato_favor_nina = False
        run FileLoad("rw_convivencia", confirm=False)
        pause until eval convivencia_memoria.get("nina_cafe") == 6
        assert eval contato_favor_nina
        assert eval not convivencia_registrar("nina_cafe")

    testcase presente_nao_fica_disponivel_no_telefone:
        $ add_contact("favor_nina")
        $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, 6))
        assert eval "favor_nina" in favor_presentes(im_local, 6)
        assert eval not chat_roteiro_acessivel("favor_nina")
        $ im_local = "favor_praca"
        $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, 6))
        assert eval chat_roteiro_acessivel("favor_nina")

    testcase telefone_novo_nao_entra_no_denominador_do_final:
        $ rw_cv_equipe = list(route_data()["team"])
        $ add_contact("favor_nina")
        assert eval list(route_data()["team"]) == rw_cv_equipe
        assert eval "favor_nina" not in route_data()["team"]
        assert eval "favor_nina" in chat_contatos_ordem()

    testcase retorno_presencial_continua_indisponivel_apos_load_no_meio_da_cena:
        $ im_iniciar(4)
        $ im_local = "ambulatorio"
        $ mentoria_passos = dict(saude=3)
        $ npc_encontros = dict()
        $ npc_encontro_registrar("saude_npc_ivo", 2)
        $ contato_saude_npc_ivo = True
        $ disponivel_saude_npc_ivo = True
        run Call("im_saude_retorno_ivo")
        advance until screen "choice"
        assert eval renpy.showing("saude_npc_ivo")
        assert eval not chat_contato_disponivel("saude_npc_ivo")
        run FileSave("rw_convivencia_retorno", confirm=False)
        pause 0.2
        $ im_local = "cafe"
        assert eval chat_contato_disponivel("saude_npc_ivo")
        run FileLoad("rw_convivencia_retorno", confirm=False)
        pause until eval im_local == "ambulatorio"
        assert screen "choice"
        assert eval renpy.showing("saude_npc_ivo")
        assert eval not chat_roteiro_acessivel("saude_npc_ivo")

    # ---- lembranças do piloto: Sérgio, Nair e Danilo ----

    testcase sergio_lembra_o_catalogo_curto:
        $ convivencia_assuntos = {}
        $ rw_cv_formato = "catalogo"
        $ rw_cv_passado_sergio("catalogo")
        $ rw_cv_minutos = im_minutos
        $ rw_cv_energia = energia_semana
        assert eval any(o["acao"] == "convivencia" and o["alvo"] == "sergio_feira" for o in im_opcoes(7))
        assert eval convivencia_tem_novidade("sergio_feira")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "O que te chamou atenção?"
        advance until "Lembra da luminária verde? Já passei pro arquivo. A caixa continua lá na frente."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["sergio_feira"] == {"assunto": "catalogo:atualizacao", "variante": rw_cv_formato, "semana": 7}
        assert eval not convivencia_tem_novidade("sergio_feira")
        assert eval im_minutos == rw_cv_minutos and energia_semana == rw_cv_energia

    testcase sergio_lembra_a_vitrine_de_historias:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_sergio("vitrine")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "O que te chamou atenção?"
        advance until "A luminária verde já foi. Deixei a história lá e escrevi ‘Já entregue’ do lado."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["sergio_feira"]["variante"] == "vitrine"

    testcase sergio_com_favor_recusado_mantem_a_conversa_da_peca:
        $ convivencia_assuntos = {}
        $ rw_cv_recusado("catalogo", "favor_sergio", "favor_praca", 7, "sergio_feira")
        assert eval not convivencia_tem_novidade("sergio_feira")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "O que te chamou atenção?"
        advance until "Não comprei nada ainda. Estou fazendo a parte mais demorada, que é escolher uma só."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval "sergio_feira" in convivencia_memoria
        assert eval not convivencia_assuntos

    testcase sergio_rollback_desfaz_o_assunto_e_repetir_grava_uma_vez:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_sergio("vitrine")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Você consegue passear sem avaliar tudo?"
        advance until "A luminária verde já foi. Deixei a história lá e escrevi ‘Já entregue’ do lado."
        assert eval not convivencia_assuntos
        advance until screen "choice"
        assert eval convivencia_assuntos["sergio_feira"]["variante"] == "vitrine"
        run Rollback()
        pause until "A luminária verde já foi. Deixei a história lá e escrevi ‘Já entregue’ do lado."
        assert eval not convivencia_assuntos
        advance until screen "choice"
        assert eval list(convivencia_assuntos) == ["sergio_feira"]

    testcase sergio_save_load_conserva_o_assunto_visto:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_sergio("catalogo")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "O que te chamou atenção?"
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        run FileSave("rw_convivencia_assunto", confirm=False)
        pause 0.2
        $ convivencia_assuntos = {}
        run FileLoad("rw_convivencia_assunto", confirm=False)
        pause until eval convivencia_assunto_visto("favor_sergio", "catalogo:atualizacao")
        assert eval not convivencia_tem_novidade("sergio_feira")
        assert eval convivencia_assuntos["sergio_feira"]["variante"] == "catalogo"

    testcase nair_agradece_a_luminaria_devolvida:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_nair(True)
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Onde ele vai ficar?"
        advance until "Obrigada por trazer a luminária de volta. Hoje eu só quero carregar uma moldura."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["nair_galeria"]["variante"] == "devolvida"
        assert eval favor_estado("feira")["escolhas"]["luminaria_devolvida"]

    testcase nair_cobra_a_entrega_combinada_para_depois:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_nair(False)
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Onde ele vai ficar?"
        advance until "Da luminária a gente ainda precisa combinar a entrega. Hoje eu vim escolher a moldura."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["nair_galeria"]["variante"] == "pendente"

    testcase nair_com_favor_recusado_segue_procurando_a_moldura:
        $ convivencia_assuntos = {}
        $ rw_cv_recusado("feira", "favor_nair", "favor_galeria_corredor", 8, "nair_galeria")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Onde ele vai ficar?"
        advance until "Hoje ninguém precisa carregar nada para mim. Vim com a bolsa vazia justamente para não sair daqui com uma estante."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval not convivencia_assuntos

    testcase danilo_lembra_a_fila_por_pedido_completo:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_danilo("ordem_completos")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Qual é o seu critério?"
        advance until "Lembra do time que ficou na fila? Mostrei a hora em que cada pedido ficou completo. Agora, se me dá licença, é a minha vez de pedir bolo."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["danilo_cafe"]["variante"] == "ordem_completos"
        assert eval "Alex" not in str(convivencia_assuntos) and "revisão em conjunto" not in str(convivencia_assuntos)

    testcase danilo_lembra_o_registro_do_sorteio:
        $ convivencia_assuntos = {}
        $ rw_cv_passado_danilo("janela_sorteio")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Podemos pedir dois pedaços e dividir"
        advance until "Mostrei o registro do sorteio pro quinto time. Eles ainda queriam a vaga, claro. Bom, de bolo acho que tem pra todo mundo."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["danilo_cafe"]["variante"] == "janela_sorteio"

    testcase danilo_com_favor_recusado_fica_na_conversa_dos_bolos:
        $ convivencia_assuntos = {}
        $ rw_cv_recusado("copa_aterro", "copa_danilo", "favor_cafe_esquina", 7, "danilo_cafe")
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Qual é o seu critério?"
        advance until "Brincadeiras à parte, gostei de sair para conversar sem precisar conferir uma tabela antes."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval not convivencia_assuntos

    testcase danilo_visita_neutra_cedo_nao_consome_a_lembranca_posterior:
        $ convivencia_assuntos = {}
        $ convivencia_visitas = {}
        $ rw_cv_passado_danilo("ordem_completos", 1, False, 5)
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Qual é o seu critério?"
        advance until "Brincadeiras à parte, gostei de sair para conversar sem precisar conferir uma tabela antes."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval "danilo_cafe" in convivencia_memoria and not convivencia_assuntos
        $ rw_cv_danilo_fato_novo()
        assert eval convivencia_tem_novidade("danilo_cafe")
        assert eval any(o["acao"] == "convivencia" and o["alvo"] == "danilo_cafe" for o in im_opcoes(7))
        run Jump("rw_cv_encontro")
        advance until screen "choice"
        click "Podemos pedir dois pedaços e dividir"
        advance until "Lembra do time que ficou na fila? Mostrei a hora em que cada pedido ficou completo. Agora, se me dá licença, é a minha vez de pedir bolo."
        advance until screen "choice"
        click "Deixar a troca de contato para outra ocasião"
        advance until "Fim do reencontro."
        assert eval convivencia_assuntos["danilo_cafe"] == {"assunto": "copa_aterro:espera", "variante": "ordem_completos", "semana": 7}
        assert eval not any(o["acao"] == "convivencia" and o["alvo"] == "danilo_cafe" for o in im_opcoes(7))
