# Linha H, lote 1: Mostra, Prova, Concurso de Joice, Feira e Jantar (game/story/favores/01 a 05).
# Percorre as cenas reais com o estado de entrada controlado e confere o que cada escolha deixa à vista:
# crédito e papel, o que foi respondido, o que Nina viu, a posse da luminária e da panela, a tarefa do jantar.
# Rodar pelo nome, com saves e capturas fora do repositório:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test evolucao_favores_01_05 --savedir "<pasta>"
init python:
    def rw_ef_preparar(favor_id, etapa, semana, escolhas=None, aceito=True):
        """Estado de entrada: convite aceito, contatos já trocados e as escolhas anteriores da história."""
        store.favores_aceitos, store.favores_dados, store.favores_itens = {}, {}, {}
        store.im_semana_atual = semana
        for cid in ("favor_helena", "favor_nina", "favor_nair", "favor_lia", "favor_guto", "npc_roommate"):
            setattr(store, "contato_" + cid, True)
        if aceito:
            favor_iniciar(favor_id)
        for chave, valor in (escolhas or {}).items():
            favor_escolher(favor_id, chave, valor)
        store.rw_ef_label = "favor_historia_" + favor_id
        store.rw_ef_etapa = etapa
        store.rw_ef_poi = FAVORES_ETAPA_POI[favor_id][etapa]

    def rw_ef_fala():
        """Última fala já com as variáveis substituídas (_last_say_what guarda o texto antes da substituição)."""
        return (_history_list[-1].what or "") if _history_list else ""

    def rw_ef_cartoes_da_folha():
        return " | ".join(corpo for _cab, corpo in renpy.get_screen("favor_folha").scope["cartoes"])

label rw_ef_chamar:
    $ im_local = rw_ef_poi
    $ im_mostrar_local({"poi": rw_ef_poi})
    call expression rw_ef_label pass (etapa=rw_ef_etapa) from _rw_ef_chamar_historia
    $ rw_ef_retorno = _return
    "Fim da cena de teste."
    return

testsuite evolucao_favores_01_05:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 25
            renpy._rw_ef_prefs = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ cg_retirar(animar=False)
        run Hide("quarto_ambiente")
        $ chosen_job, im_bloco_atual = "saude", "principal"
        $ player_name = "Ana"
        $ set_time(11, 0)
        $ hud_avisos_limpar()

    after testcase:
        python hide:
            _preferences.text_cps, _preferences.transitions, persistent.texto_maior = renpy._rw_ef_prefs
            del renpy._rw_ef_prefs

    # ---------------------------------------------------------------- Mostra dos três minutos

    testcase mostra_evento_crédito_pendente_e_agradecimento_do_papel:
        parameter caso = [("apresentar", "Obrigada pela apresentação"), ("montagem", "Obrigada pela montagem")]
        $ rw_ef_preparar("mostra", "evento", 4, {"papel": caso[0], "credito": "coletivo_nomes_pendentes", "ordem": "problema"})
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        assert eval "nomes ainda estão por confirmar" in rw_ef_cartoes_da_folha()
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Por enquanto, só nesta"
        advance until eval caso[1] in (_last_say_what or "")
        assert eval favor_historia_valor("mostra", "formato") == "mesa"

    testcase mostra_evento_crédito_identificado_mantém_a_ficha_atual:
        $ rw_ef_preparar("mostra", "evento", 4, {"papel": "apresentar", "credito": "grupo_optativa_montagem", "ordem": "problema"})
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        assert eval "apresentação e montagem identificadas separadamente" in rw_ef_cartoes_da_folha()
        assert eval "por confirmar" not in rw_ef_cartoes_da_folha()

    testcase mostra_evento_formato_muda_o_que_o_público_acompanha:
        parameter caso = [(0, "mesa", "leem os cartões ampliados"), (1, "seta", "o segundo exemplo ficou na mesa"), (2, "dupla", "em falas separadas")]
        $ rw_ef_preparar("mostra", "evento", 4, {"papel": "apresentar", "credito": "grupo_optativa_montagem", "ordem": "problema"})
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        click id ("favor_opcao_%d" % caso[0])
        click id "favor_confirmar"
        advance until screen "choice"
        click "Por enquanto, só nesta"
        advance until eval caso[2] in (_last_say_what or "")
        assert eval favor_historia_valor("mostra", "formato") == caso[1]

    testcase mostra_retorno_lê_o_crédito_confirmado:
        parameter caso = [("coletivo_nomes_pendentes", "Os nomes entram quando cada pessoa confirmar"), ("grupo_optativa_montagem", "a montagem vem separada, com o seu nome")]
        $ rw_ef_preparar("mostra", "retorno", 5, {"formato": "mesa", "credito": caso[0]})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "Guardar como pergunta em aberto"
        advance until "Na foto dá pra ver o semicírculo"
        advance until eval caso[1] in (_last_say_what or "")

    testcase mostra_retorno_sem_crédito_registrado_não_inventa_legenda:
        $ rw_ef_preparar("mostra", "retorno", 5, {"formato": "mesa"})
        $ _history_list = []
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "Guardar como pergunta em aberto"
        advance until "Na foto dá pra ver o semicírculo"
        advance until screen "choice"
        click "Prefiro ficar com o encontro de hoje"
        advance until "Fim da cena de teste."
        assert eval not any("legenda" in (h.what or "") for h in _history_list)

    testcase mostra_continuidade_primeiro_cartão_segue_a_ordem:
        parameter caso = [("problema", "já dá pra ler o primeiro cartão"), ("tentativa", "cola uma frase embaixo"), ("resultado", "duas de quantas")]
        $ rw_ef_preparar("mostra", "continuidade", 7, {"ordem": caso[0]})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "Ajudar a posicionar os cartões"
        advance until eval caso[1] in (_last_say_what or "")

    # ---------------------------------------------------------------- Prova de consulta

    testcase prova_evento_lembra_como_a_pessoa_se_preparou:
        parameter caso = [("simulado", "quem recebe o guarda-chuva quando a sala fecha"), ("fluxo", "desenho do empréstimo"), ("descanso", "O resumo básico já está na mesa")]
        $ rw_ef_preparar("prova", "evento", 5, {"estudo": caso[0]})
        run Jump("rw_ef_chamar")
        advance until eval caso[1] in (_last_say_what or "")

    testcase prova_folha_devolvida_conta_o_que_foi_respondido:
        parameter caso = [("registro", "regra", "Faltou dizer como conferir", "sem dizer de onde vieram"), ("registro_verificacao", "hipotese", "comparou a ficha com o suporte", "disse que era uma hipótese"), ("aparencia", "ambiguidade", "continuou anunciando quatro", "perguntou prazo e responsável")]
        $ rw_ef_preparar("prova", "retorno", 6, {"resposta_1": caso[0], "resposta_2": caso[1], "nota_original": 4})
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        assert eval caso[2] in rw_ef_cartoes_da_folha()
        assert eval caso[3] in rw_ef_cartoes_da_folha()
        assert eval "fica entre você e Helena" in rw_ef_cartoes_da_folha()

    testcase prova_revisão_mostra_original_e_revisada_juntas:
        $ rw_ef_preparar("prova", "retorno", 6, {"resposta_1": "registro", "resposta_2": "regra", "nota_original": 2})
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until screen "choice"
        click "Completar a resposta com verificação e pergunta explícita"
        advance until "ao lado da primeira"
        assert eval "2 de 10 de um lado, 10 de 10 do outro" in rw_ef_fala()
        assert eval favor_historia_valor("prova", "nota_original") == 2 and favor_historia_valor("prova", "nota_revisada") == 10

    testcase prova_nota_cheia_não_oferece_revisão_sem_o_que_completar:
        $ rw_ef_preparar("prova", "retorno", 6, {"resposta_1": "registro_verificacao", "resposta_2": "ambiguidade", "nota_original": 10})
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until "Não tenho mais ponto pra te dar"
        assert eval not favor_historia_valor("prova", "nota_revisada")
        advance until screen "choice"
        assert eval rw_ef_menu_tem("Aceitar a lembrança")

    testcase prova_continuidade_trata_hipótese_e_pergunta_cada_uma_do_seu_jeito:
        parameter caso = [("hipotese", "sua hipótese do fechamento"), ("ambiguidade", "Você perguntou o prazo"), ("regra", "de onde veio aquele horário")]
        $ rw_ef_preparar("prova", "continuidade", 7, {"resposta_1": "registro_verificacao", "resposta_2": caso[0]})
        run Jump("rw_ef_chamar")
        advance until eval caso[1] in (_last_say_what or "")
        advance until screen "choice"
        click "O cartaz da porta"
        advance until "Você já sabe o caminho"

    # ---------------------------------------------------------------- Bonita quando se move (concurso de Joice)

    testcase concurso_evento_versao_acabada_cita_o_que_nina_mostrou:
        parameter caso = [("repetir", "sentar e levantar o braço"), ("relato", "onde a costura puxava, aí eu fui no desenho"), (None, "os recortes que mais prendiam")]
        $ rw_ef_preparar("concurso_joice", "evento", 7, {"modalidade": "acabada", "observacao": caso[0]})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval caso[1] in (_last_say_what or "")
        assert eval caso[1] in (_last_say_what or "")

    testcase concurso_evento_mostra_aberta_explica_pela_observação:
        parameter caso = [("repetir", "levantar o braço que a costura puxava"), ("relato", "contou onde puxava, e eu fui conferir no desenho")]
        $ rw_ef_preparar("concurso_joice", "evento", 7, {"modalidade": "aberta", "observacao": caso[0]})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until "Cuidado, que eu conto tudo!"
        advance until eval caso[1] in (_last_say_what or "")

    testcase concurso_relato_é_o_que_joice_contou_do_resultado:
        parameter caso = [("acabada", "pediu mais variedade"), ("prototipo", "disse que faltava acabamento"), ("aberta", "mostra sem júri")]
        $ rw_ef_preparar("concurso_joice", "relato", 8, {"modalidade": caso[0], "observacao": "repetir"})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval caso[1] in (_last_say_what or "")
        advance until "Fim da cena de teste."
        assert eval favor_historia_valor("concurso_joice", "presenca_evento") is False and not favor_historia_valor("concurso_joice", "resultado")

    testcase concurso_retorno_pergunta_a_quem_foi_e_a_quem_nao_foi:
        parameter caso = [(True, "Que a barra", "o que viu, olhando de longe?", "Não saiu mesmo!"), (True, "Que ainda falta", "o que viu, olhando de longe?", "agora eu sei onde"), (False, "Demoro para", "gosta dela logo ou demora?", "que alívio")]
        $ rw_ef_preparar("concurso_joice", "retorno", 8, {"modalidade": "aberta", "observacao": "repetir", "presenca_evento": caso[0]})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        assert eval caso[2] in (_last_say_what or "")
        click expression caso[1]
        pause until eval caso[3] in (_last_say_what or "")

    testcase concurso_continuidade_nina_lembra_como_foi_observada:
        parameter caso = [("repetir", "Da outra vez eu tive que levantar o braço"), ("relato", "Da outra vez eu só contei onde puxava")]
        $ rw_ef_preparar("concurso_joice", "continuidade", 8, {"observacao": caso[0]})
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click id "choice_opcao_0"
        advance until eval caso[1] in (_last_say_what or "")

    # ---------------------------------------------------------------- Feira das coisas que ainda servem

    testcase feira_troca_nomeia_o_que_saiu_e_o_que_chegou:
        $ rw_ef_preparar("feira", "preparar", 7, aceito=False)
        python:
            favor_iniciar("mostra")
            favor_entregar("mostra", "passe_colaborador")
            favor_iniciar("feira")
        run Jump("rw_ef_chamar")
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval rw_ef_menu_tem("Propor uma troca por caixa ou porta-retrato")
        click "Propor uma troca por caixa ou porta-retrato"
        advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Sua parte da troca"
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Comparar com a caixa de costura"
        advance until screen "choice"
        click "Confirmar a troca combinada"
        advance until "Troca feita"
        assert eval "Com Dona Nair: Passe da edição da mostra" in rw_ef_fala() and "Com você: Caixa de costura trocada na feira" in rw_ef_fala()
        assert eval favor_historia_valor("feira", "oferecido") == "passe_colaborador" and favores_itens["passe_colaborador"]["estado"] == "trocado"

    testcase feira_retorno_da_troca_diz_o_que_ficou_na_mesa:
        $ rw_ef_preparar("feira", "retorno", 8, {"escolha": "feira_caixa_costura", "oferecido": "passe_colaborador"})
        run Jump("rw_ef_chamar")
        advance until "E a divisória e os botões, fizeram as pazes?"
        advance until screen "choice"
        click "Fizeram, cada um no seu canto"
        advance until "continua aqui na mesa: Passe da edição da mostra"

    testcase feira_receita_so_muda_quando_o_recado_chega_a_nair:
        parameter contou = [False, True]
        $ rw_ef_preparar("feira", "retorno", 8, {"escolha": "receita"})
        $ gente_marcar("receita_guto")
        if eval contou:
            $ gente_marcar("receita_nair")
        run Jump("rw_ef_chamar")
        advance until "mancha"
        assert eval ("Escrevi os quarenta minutos" if contou else "ainda tô procurando") in rw_ef_fala()

    testcase feira_retorno_luminária_devolvida_risca_a_linha:
        $ rw_ef_preparar("feira", "retorno", 8, {"escolha": "luminaria"})
        python:
            favor_emprestar("feira", "feira_luminaria", NOME_FAVOR_NAIR, 8)
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "Entregar a luminária a Nair"
        advance until "Ela risca a linha da luminária"
        assert eval favores_itens["feira_luminaria"]["estado"] == "devolvido" and favor_historia_valor("feira", "luminaria_devolvida") is True

    testcase feira_retorno_luminária_pendente_segue_do_dono:
        $ rw_ef_preparar("feira", "retorno", 8, {"escolha": "luminaria"})
        python:
            favor_emprestar("feira", "feira_luminaria", NOME_FAVOR_NAIR, 8)
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "Explicar que ainda preciso combinar a entrega"
        advance until "A luminária segue sendo dela"
        assert eval favores_itens["feira_luminaria"]["estado"] == "emprestado" and favor_historia_valor("feira", "luminaria_devolvida") is False

    # ---------------------------------------------------------------- Jantar para sete, panelas para três

    testcase jantar_retorno_a_tarefa_deixa_mesa_ou_pia_diferentes:
        parameter caso = [("mesa", "E ninguém esbarrou em cadeira"), ("lavar", "já tava seca no escorredor")]
        $ rw_ef_preparar("jantar", "retorno", 6, {"cardapio": "prato", "tarefa": caso[0], "panela": "ficou"})
        run Jump("rw_ef_chamar")
        advance until eval caso[1] in (_last_say_what or "")

    testcase jantar_retorno_sem_tarefa_registrada_segue_a_conversa_atual:
        $ rw_ef_preparar("jantar", "retorno", 6, {"cardapio": "prato", "panela": "ficou"})
        run Jump("rw_ef_chamar")
        advance until "O macarrão ficou pra outro dia"
        advance until "Um prato só já deu um trabalhão"

    testcase jantar_panela_emprestada_nomeia_o_prazo_e_a_receita_segue_o_cardápio:
        $ rw_ef_preparar("jantar", "preparar", 4, aceito=False)
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "Aceitar este favor"
        advance until screen "favor_folha"
        click id "favor_voltar"
        advance until eval renpy.get_screen("favor_folha") and renpy.get_screen("favor_folha").scope["titulo"] == "Uma refeição possível"
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until screen "choice"
        click "Pôr a mesa mantendo a passagem livre"
        advance until eval rw_ef_menu_tem("Aceitar a lembrança")
        assert eval "arroz com legumes, com as quantidades" in rw_ef_fala()
        click "Agradecer e deixar com quem ofereceu"
        advance until eval rw_ef_menu_tem("Assumir a devolução da panela, se houver prazo possível")
        click "Assumir a devolução da panela, se houver prazo possível"
        advance until "limpa de volta até a semana 5"
        assert eval favores_itens["jantar_panela_funda"]["prazo"] == 5

    testcase jantar_continuidade_permite_devolver_a_panela_pendente:
        $ rw_ef_preparar("jantar", "continuidade", 7, {"cardapio": "prato", "panela": "emprestada"})
        python:
            favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, 8)
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "A funda"
        advance until "Epa, outra panela?"
        advance until eval rw_ef_menu_tem("Devolver a panela limpa agora")
        click "Devolver a panela limpa agora"
        advance until "Com a minha em casa"
        assert eval favores_itens["jantar_panela_funda"]["estado"] == "devolvido" and favor_historia_valor("jantar", "panela") == "devolvida"

    testcase jantar_continuidade_pendência_pode_ficar_para_depois:
        $ rw_ef_preparar("jantar", "continuidade", 7, {"cardapio": "prato", "panela": "emprestada"})
        python:
            favor_emprestar("jantar", "jantar_panela_funda", NOME_NPC_ROOMMATE, 8)
        run Jump("rw_ef_chamar")
        advance until screen "choice"
        click "A funda"
        advance until eval rw_ef_menu_tem("Combinar a devolução depois")
        click "Combinar a devolução depois"
        advance until screen "favor_folha"
        assert eval favores_itens["jantar_panela_funda"]["estado"] == "emprestado" and favor_historia_valor("jantar", "panela") == "emprestada"

init python:
    def rw_ef_menu_tem(texto):
        menu = renpy.get_screen("choice")
        return bool(menu) and any(texto in str(i.caption) for i in menu.scope.get("items", ()) if i.action is not None)
