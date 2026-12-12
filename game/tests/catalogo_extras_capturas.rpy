# Opt-in. Capturas reais (UI do motor, sem mock) das famílias extras do catálogo de interações:
# universidade, campeonato (copa), cinema e a sidequest da Prova. Cada captura grava uma nota com
# o estado observado em RW_INSPECAO_DIR/notas.jsonl; o manifesto é montado a partir dessas notas.
# Estado preparado com helpers e fixtures que os testes existentes já usam; não é campanha inteira.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/Requirements-Whisper/<pasta>"; $env:RW_INSPECAO_FASE = "extras"
#   python renpy.py <projeto> test catalogo_extras_capturas --savedir <pasta-no-X> --overwrite-screenshots
label rw_ce_prova_evento:
    $ favor_iniciar("prova")
    call favor_historia_prova("evento")
    $ rw_ce_resultado = _return
    "Fim da prova de teste."
    return

label rw_ce_prova_retorno:
    $ favor_iniciar("prova")
    $ favor_escolher("prova", "resposta_1", "registro")
    $ favor_escolher("prova", "resposta_2", "regra")
    $ favor_escolher("prova", "nota_original", 4)
    call favor_historia_prova("retorno")
    "Fim da devolutiva de teste."
    return

# Na Saúde o fixture de `universidade.rpy` não abre a folha pelo mapa (a aula volta direto ao
# "Retorno da aula." sem mostrar `universidade_aula`; o teste existente falha igual na main).
# Instrumento desta captura: chamar o label da aula aberta diretamente.
label rw_ce_universidade_saude:
    $ rw_universidade_preparar("saude")
    call universidade_aula_aberta
    "Fim da aula de teste."
    return

label rw_ce_mostra_preparar:
    call favor_historia_mostra("preparar")
    "Fim do preparo da mostra."
    return

default rw_ce_resultado = None

init python:
    import json as _ce_json
    import os as _ce_os

    def rw_ce_menu_tem(texto):
        tela = renpy.get_screen("choice")
        return bool(tela) and any(texto in str(getattr(i, "caption", i)) for i in tela.scope.get("items", []))

    def rw_ce_nota(cid, familia, rota="", **fatos):
        """Anota o estado observado desta captura (fora do store)."""
        pasta = _ce_os.environ["RW_INSPECAO_DIR"]
        dado = {"id": cid + ("_maior" if persistent.texto_maior else ""), "base": cid, "familia": familia,
                "rota": rota or store.chosen_job, "texto_maior": bool(persistent.texto_maior),
                "hora": "%02d:%02d" % (store.game_hour, store.game_minute),
                "im_minutos": store.im_minutos, "energia_semana": store.energia_semana,
                "transicoes": _preferences.transitions}
        dado.update(fatos)
        with open(pasta + "/notas.jsonl", "a", encoding="utf8") as f:
            f.write(_ce_json.dumps(dado, ensure_ascii=False) + "\n")

testsuite catalogo_extras_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_ce_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 45
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(cg_retirar, False)
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_dados = {}
        $ favores_aceitos = {}
        $ favores_itens = {}
        $ im_blocos, im_feitas = {}, {}
        run Function(hud_avisos_limpar)

    after testcase:
        run Hide("copa_site")
        run Hide("favor_folha")
        run Hide("notebook_registros")
        run Hide("cinema_quadro")
        python hide:
            hud_avisos_limpar()
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_ce_prefs
            del renpy._rw_ce_prefs

    # ---------------- universidade ----------------

    testcase universidade_aula:
        parameter rota = ["startup", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_universidade_preparar(rota)
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        pause 0.4
        screenshot rw_insp.cap("universidade_entrada_" + rota, maior)
        $ rw_ce_nota("universidade_entrada_" + rota, "universidade", rota, estado="aula aberta antes de escolher tema e modo", tela="universidade_aula")
        click id "uni_modo_exemplo"
        click id "uni_ideia_foco"
        pause 0.4
        screenshot rw_insp.cap("universidade_interacao_" + rota, maior)
        $ rw_ce_nota("universidade_interacao_" + rota, "universidade", rota, estado="modo exemplo e ideia de foco escolhidos; nada concluído", tela="universidade_aula", atividade=dict(universidade_atividade))
        click id "uni_concluir"
        advance until "Retorno da aula."
        pause 0.3
        screenshot rw_insp.cap("universidade_resultado_" + rota, maior)
        $ rw_ce_nota("universidade_resultado_" + rota, "universidade", rota, estado="aula concluída: o relógio avança 60 min (18:30 para 19:30); minutos do tempo livre e energia já tinham sido cobrados ao abrir a aula, uma única vez; registro anotado", registro_novo=bool([r for r in registros if r.startswith("universidade_")]), aplicacao=None)

    testcase universidade_aula_saude:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_ce_universidade_saude")
        advance until screen "universidade_aula"
        pause 0.4
        screenshot rw_insp.cap("universidade_entrada_saude", maior)
        $ rw_ce_nota("universidade_entrada_saude", "universidade", "saude", estado="folha da aula aberta (chamada direta do label), antes de escolher modo", tela="universidade_aula", instrumento="label universidade_aula_aberta chamado direto")
        click id "uni_modo_exemplo"
        click id "uni_ideia_foco"
        pause 0.4
        screenshot rw_insp.cap("universidade_interacao_saude", maior)
        $ rw_ce_nota("universidade_interacao_saude", "universidade", "saude", estado="modo exemplo e ideia de foco escolhidos; nada concluído", tela="universidade_aula", atividade=dict(universidade_atividade), instrumento="label universidade_aula_aberta chamado direto")
        click id "uni_concluir"
        advance until "Fim da aula de teste."
        pause 0.3
        $ rw_ce_nota("universidade_resultado_saude", "universidade", "saude", estado="ideia guardada; a chamada direta não passa pela intermissão e por isso não cobra minutos nem energia", tela="say", registro_novo=bool([r for r in registros if r.startswith("universidade_")]), instrumento="label universidade_aula_aberta chamado direto")

    testcase universidade_criterio_startup:
        $ rw_universidade_preparar("startup")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_tema_criterio"
        pause until eval universidade_atividade.get("tema") == "criterio"
        click id "uni_modo_experimentar"
        pause until eval universidade_atividade.get("modo") == "experimentar"
        scroll amount 5 pos (1400, 500)
        click id "uni_trocar_versao"
        pause until eval universidade_atividade.get("defeito")
        pause 0.4
        screenshot rw_insp.cap("universidade_criterio_defeito_startup")
        $ rw_ce_nota("universidade_criterio_defeito_startup", "universidade", "startup", estado="critério experimentado: a troca de versão mostra um defeito antes do teste", tela="universidade_aula", atividade=dict(universidade_atividade))
        click id "uni_cancelar"
        pause until eval universidade_atividade.get("testado")
        pause 0.4
        screenshot rw_insp.cap("universidade_criterio_testado_startup")
        $ rw_ce_nota("universidade_criterio_testado_startup", "universidade", "startup", estado="cancelar a troca prova o critério; versão testada", tela="universidade_aula", atividade=dict(universidade_atividade))

    testcase universidade_capacidade_corporativo:
        $ rw_universidade_preparar("corporativo")
        run Jump("rw_universidade_executar")
        advance until screen "universidade_aula"
        click id "uni_tema_capacidade"
        click id "uni_modo_debater"
        click id "uni_cartao_amostra"
        click id "uni_cartao_rotulos"
        click id "uni_cartao_feedback"
        pause 0.4
        screenshot rw_insp.cap("universidade_capacidade_corporativo")
        $ rw_ce_nota("universidade_capacidade_corporativo", "universidade", "corporativo", estado="tema capacidade com três cartões escolhidos; mostra a sobrecarga sem mudar o prazo", tela="universidade_aula", minutos_selecionados=universidade_minutos_selecionados())

    # ---------------- campeonato (copa) ----------------

    testcase campeonato_consulta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("copa_aterro")
        $ favor_entregar("copa_aterro", "copa_casos")
        $ im_iniciar(3)
        $ rw_ce_antes = (im_minutos, energia_semana)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_favor_doc_copa_casos"
        pause 0.4
        screenshot rw_insp.cap("campeonato_documento_notebook", maior)
        $ rw_ce_nota("campeonato_documento_notebook", "campeonato", "saude", estado="documento da copa aberto no notebook, antes da consulta", tela="notebook_registros")
        click id "notebook_consultar_copa"
        pause until screen "copa_site"
        run Function(hud_avisos_limpar)
        pause 0.4
        screenshot rw_insp.cap("campeonato_site_jogos", maior)
        $ rw_ce_nota("campeonato_site_jogos", "campeonato", "saude", estado="consulta do site da copa, aba inicial", tela="copa_site")
        click id "copa_aba_Avisos"
        pause 0.4
        screenshot rw_insp.cap("campeonato_site_avisos", maior)
        $ rw_ce_nota("campeonato_site_avisos", "campeonato", "saude", estado="aba Avisos", tela="copa_site")
        click "Regulamento"
        pause 0.4
        screenshot rw_insp.cap("campeonato_site_regulamento", maior)
        $ rw_ce_nota("campeonato_site_regulamento", "campeonato", "saude", estado="regulamento aberto sobre o site", tela="copa_site", consulta_sem_custo=((im_minutos, energia_semana) == rw_ce_antes))
        keysym "K_ESCAPE"

    testcase campeonato_formulario:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ favor_iniciar("copa_aterro")
        $ favor_retornar("copa_aterro", "combinar")
        $ copa_alterar("politica", "ordem_completos")
        $ copa_alterar("botao", "Enviar pedido")
        $ im_iniciar(4)
        $ im_local = "copa_mesa"
        $ im_minutos = 210
        $ energia_semana = 2
        $ rw_copa_etapa = "conferir"
        run Jump("rw_copa_encontro")
        advance until screen "choice"
        if eval rw_ce_menu_tem("Trocar contato"):
            click "Deixar a troca de contato para outra ocasião"
            advance until screen "choice"
        if eval rw_ce_menu_tem("Trocar contato"):
            click "Deixar a troca de contato para outra ocasião"
            advance until screen "choice"
        if eval rw_ce_menu_tem("Trocar contato"):
            click "Deixar a troca de contato para outra ocasião"
            advance until screen "choice"
        click "A narração fica."
        advance until screen "copa_site"
        run Function(hud_avisos_limpar)
        pause 0.4
        screenshot rw_insp.cap("campeonato_formulario_entrada", maior)
        $ rw_ce_nota("campeonato_formulario_entrada", "campeonato", "saude", estado="formulário da copa no encontro de conferência, antes de escolher o elenco", tela="copa_site")
        click expression "5"
        scroll amount 4 pos (1000, 700)
        pause 0.4
        screenshot rw_insp.cap("campeonato_formulario_rolado", maior)
        $ rw_ce_nota("campeonato_formulario_rolado", "campeonato", "saude", estado="elenco de 5 escolhido; formulário rolado até o envio", tela="copa_site")
        click id "copa_enviar_pedido"
        pause until eval "A" in copa_estado()["pedidos"]
        scroll amount 8 pos (1000, 700)
        pause 0.4
        screenshot rw_insp.cap("campeonato_pedido_enviado", maior)
        $ rw_ce_nota("campeonato_pedido_enviado", "campeonato", "saude", estado="pedido enviado; ainda sem conferência de Danilo", tela="copa_site", pedido=copa_estado()["pedidos"]["A"]["estado"])
        click "Conferir pedido com Danilo"
        pause until eval copa_estado()["pedidos"]["A"]["estado"] != "recebido"
        scroll amount 12 pos (1000, 700)
        pause 0.4
        screenshot rw_insp.cap("campeonato_pedido_conferido", maior)
        $ rw_ce_nota("campeonato_pedido_conferido", "campeonato", "saude", estado="pedido conferido com Danilo; resultado mostrado na tela", tela="copa_site", pedido=copa_estado()["pedidos"]["A"]["estado"], erros=copa_estado()["pedidos"]["A"]["erros"])
        click id "copa_guardar"
        advance until "Fim do encontro da copa."

    # ---------------- cinema ----------------

    testcase cinema_sessao_completa:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cinema_filme = "mare_estrelas"
        $ im_minutos = 60
        $ set_time(19, 0)
        run Jump("rw_cinema_sessao")
        pause until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("cinema_convite_sessao", maior)
        $ rw_ce_nota("cinema_convite_sessao", "cinema", "saude", estado="convite para assistir ao filme ou deixar a sessão para depois", tela="choice")
        click expression ("Assistir a " + CINEMA_FILMES["mare_estrelas"][0])
        pause until screen "cinema_quadro"
        pause 0.4
        screenshot rw_insp.cap("cinema_quadro_primeiro", maior)
        $ rw_ce_nota("cinema_quadro_primeiro", "cinema", "saude", estado="primeiro quadro da projeção; Próximo quadro ou Encerrar exibição", tela="cinema_quadro")
        click "Próximo quadro"
        pause 0.4
        screenshot rw_insp.cap("cinema_quadro_segundo", maior)
        $ rw_ce_nota("cinema_quadro_segundo", "cinema", "saude", estado="segundo quadro", tela="cinema_quadro")
        click "Próximo quadro"
        pause 0.4
        screenshot rw_insp.cap("cinema_quadro_final", maior)
        $ rw_ce_nota("cinema_quadro_final", "cinema", "saude", estado="último quadro; o filme só conta como assistido ao avançar daqui", tela="cinema_quadro")
        click "Próximo quadro"
        advance until "Fim da sessão alternativa."
        pause 0.3
        screenshot rw_insp.cap("cinema_resultado", maior)
        $ rw_ce_nota("cinema_resultado", "cinema", "saude", estado="sessão concluída; relógio e minutos do tempo livre inalterados pela exibição", tela="say", assistido=bool(favor_historia_valor("cineclube", "mare_estrelas_assistido", False)), retorno=rw_cinema_resultado)

    testcase cinema_projecao_recusada:
        $ im_minutos = 60
        $ set_time(19, 0)
        run Jump("rw_cinema_abertura")
        pause until screen "choice"
        click "Continuar só com a visita à cabine"
        advance until "Fim da abertura opcional."
        pause 0.3
        screenshot rw_insp.cap("cinema_abertura_recusada")
        $ rw_ce_nota("cinema_abertura_recusada", "cinema", "saude", estado="abertura opcional recusada: nenhum quadro, nenhum custo", tela="say", retorno=rw_cinema_resultado)

    # ---------------- sidequest: Prova ----------------

    testcase prova_questoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        run Jump("rw_ce_prova_evento")
        advance until eval renpy.get_screen("choice") or renpy.get_screen("prova_questao")
        if eval rw_ce_menu_tem("Trocar contato"):
            click "Deixar a troca de contato para outra ocasião"
        advance until screen "prova_questao"
        pause 0.4
        screenshot rw_insp.cap("prova_questao_1_entrada", maior)
        $ rw_ce_nota("prova_questao_1_entrada", "sidequest-prova", "saude", estado="questão 1 aberta, sem opção escolhida", tela="prova_questao")
        click id "favor_opcao_0"
        pause until eval renpy.get_screen("prova_questao").scope.get("selecionada") is not None
        pause 0.4
        screenshot rw_insp.cap("prova_questao_1_opcao_clicada", maior)
        $ rw_ce_nota("prova_questao_1_opcao_clicada", "sidequest-prova", "saude", estado="opção clicada: a variável de tela selecionada fica definida, mas a folha não mostra a prévia e o botão Confirmar escolha continua desativado nesta tela (achado do motor, produto não alterado)", tela="prova_questao", selecionada_no_escopo=renpy.get_screen("prova_questao").scope.get("selecionada"))
        click id "prova_resolver"
        pause until eval not renpy.get_screen("prova_questao")
        advance until screen "prova_questao"
        pause 0.4
        screenshot rw_insp.cap("prova_questao_2_entrada", maior)
        $ rw_ce_nota("prova_questao_2_entrada", "sidequest-prova", "saude", estado="questão 2 aberta depois de Resolver comigo na 1 (caminho que avança); resposta 1 guardada", tela="prova_questao", resposta_1=favor_historia_valor("prova", "resposta_1"))
        click id "prova_resolver"
        pause until eval not renpy.get_screen("prova_questao")
        advance until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("prova_entrega_escolha", maior)
        $ rw_ce_nota("prova_entrega_escolha", "sidequest-prova", "saude", estado="menu para entregar, rever ou guardar rascunho; nada entregue ainda", tela="choice", entregue=bool(favor_historia_valor("prova", "entregue", False)))
        click "Entregar estas respostas"
        advance until "Fim da prova de teste."
        pause 0.3
        screenshot rw_insp.cap("prova_entregue", maior)
        $ rw_ce_nota("prova_entregue", "sidequest-prova", "saude", estado="respostas entregues; nota original calculada e guardada", tela="say", entregue=bool(favor_historia_valor("prova", "entregue", False)), nota_original=favor_historia_valor("prova", "nota_original", None), resposta_2=favor_historia_valor("prova", "resposta_2"))

    testcase prova_devolutiva:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        run Jump("rw_ce_prova_retorno")
        advance until eval renpy.get_screen("choice") or renpy.get_screen("favor_folha")
        if eval rw_ce_menu_tem("Trocar contato"):
            click "Deixar a troca de contato para outra ocasião"
        advance until screen "favor_folha"
        pause 0.4
        screenshot rw_insp.cap("prova_folha_devolvida", maior)
        $ rw_ce_nota("prova_folha_devolvida", "sidequest-prova", "saude", estado="folha devolvida com a nota original; não altera a avaliação do estágio", tela="favor_folha", nota_original=favor_historia_valor("prova", "nota_original", None))
        click id "favor_voltar"
        advance until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("prova_revisao_escolha", maior)
        $ rw_ce_nota("prova_revisao_escolha", "sidequest-prova", "saude", estado="escolha entre completar a resposta ou guardar a primeira versão", tela="choice", nota_revisada=favor_historia_valor("prova", "nota_revisada", None))
        click "Completar a resposta com verificação e pergunta explícita"
        advance until eval rw_ce_menu_tem("Aceitar a lembrança")
        pause 0.3
        screenshot rw_insp.cap("prova_oferta_lembranca", maior)
        $ rw_ce_nota("prova_oferta_lembranca", "sidequest-prova", "saude", estado="revisão feita; Helena oferece a folha corrigida; aceitar ou deixar com ela", tela="choice", nota_original=favor_historia_valor("prova", "nota_original", None), nota_revisada=favor_historia_valor("prova", "nota_revisada", None), item_folha_prova=bool(favores_itens.get("folha_prova")))
        click "Aceitar a lembrança"
        advance until eval rw_ce_menu_tem("Quero conferir uma janela")
        pause 0.3
        screenshot rw_insp.cap("prova_oferta_acesso", maior)
        $ rw_ce_nota("prova_oferta_acesso", "sidequest-prova", "saude", estado="folha aceita; convite para conferir uma janela de visita (só depois, pela agenda)", tela="choice", item_folha_prova=bool(favores_itens.get("folha_prova")), acesso=favor_historia_valor("prova", "acesso", None))
        click "Prefiro ficar com o encontro de hoje"
        advance until "Fim da devolutiva de teste."
        pause 0.3
        $ rw_ce_nota("prova_devolutiva_fim", "sidequest-prova", "saude", estado="favor concluído; lembrança aceita, sem janela pedida", tela="say", nota_revisada=favor_historia_valor("prova", "nota_revisada", None), item_folha_prova=bool(favores_itens.get("folha_prova")), acesso=favor_historia_valor("prova", "acesso", None))

    # ---------------- sidequest: Mostra (folha com opções que funciona, para comparar com a Prova) ----------------

    testcase mostra_cartoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        run Jump("rw_ce_mostra_preparar")
        advance until screen "choice"
        if eval rw_ce_menu_tem("Trocar contato"):
            click "Deixar a troca de contato para outra ocasião"
            advance until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("mostra_convite", maior)
        $ rw_ce_nota("mostra_convite", "sidequest-mostra", "saude", estado="convite do favor: aceitar, conferir a agenda ou recusar; nada aceito ainda", tela="choice", aceito=("mostra" in favores_aceitos))
        click "Aceitar este favor"
        advance until eval rw_ce_menu_tem("Apresentar uma tentativa")
        pause 0.3
        screenshot rw_insp.cap("mostra_papel", maior)
        $ rw_ce_nota("mostra_papel", "sidequest-mostra", "saude", estado="favor aceito; escolha do papel na mostra (apresentar ou ajudar na montagem)", tela="choice", aceito=("mostra" in favores_aceitos))
        click "Apresentar uma tentativa com o exemplo da optativa"
        advance until screen "favor_folha"
        pause 0.4
        screenshot rw_insp.cap("mostra_folha_entrada", maior)
        $ rw_ce_nota("mostra_folha_entrada", "sidequest-mostra", "saude", estado="folha Os três cartões aberta, sem opção escolhida", tela="favor_folha")
        click id "favor_opcao_0"
        pause 0.4
        screenshot rw_insp.cap("mostra_folha_opcao", maior)
        $ rw_ce_nota("mostra_folha_opcao", "sidequest-mostra", "saude", estado="opção escolhida: a prévia aparece e Confirmar escolha fica disponível (diferente da Prova)", tela="favor_folha", selecionada_no_escopo=renpy.get_screen("favor_folha").scope.get("selecionada"))
        click id "favor_confirmar"
        pause until eval not renpy.get_screen("favor_folha")
        pause 0.3
        $ rw_ce_nota("mostra_folha_confirmada", "sidequest-mostra", "saude", estado="escolha confirmada; a conversa continua", tela="say")
