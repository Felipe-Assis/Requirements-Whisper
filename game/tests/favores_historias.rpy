label rw_fh_folha:
    $ rw_fh_carga = "salvo"
    call screen favor_folha(_("O sábado possível"), [(_("Aline · confirmado"), _("Manhã, oficina de cadernos. Precisa sair às 12h.")), (_("Rosa · confirmado"), _("10h–12h, apoio de montagem e recolhimento; não dará a oficina.")), (_("Davi · aguardando"), _("Chega às 14h, mas ainda não confirmou até que horas pode ficar."))], [("turnos", _("Manhã confirmada; tarde aguardando resposta"), _("Cadernos pela manhã. Tarde não confirmada: avisar antes do sábado, sem pedir a Rosa para esticar o dia.")), ("menor", _("Uma oficina menor pela manhã"), _("Cadernos, 10h–12h. Carimbos ficam para outra data, ainda sem confirmação."))], origem=_("Prévia local · decisões ainda não entregues"))
    $ rw_fh_retorno = _return
    "Fim da folha de teste."
    return

label rw_fh_previa:
    $ renpy.dynamic("fh_copia")
    $ fh_copia = joice_previa_disponivel()
    call screen favor_folha(_("Conversa com Nara"), [(_("Observação"), _("Ação principal antes dos detalhes; perguntar o que acontece depois."))], origem=_("Cópia disponível · dados pessoais omitidos"), interface=fh_copia)
    "Fim da cópia de teste."
    return

label rw_fh_percurso:
    $ renpy.dynamic("fh_etapas", "fh_i", "fh_etapa", "fh_label")
    $ fh_etapas = FAVORES_HISTORIAS[rw_fh_id]["etapas"]
    $ fh_label = FAVORES_HISTORIAS[rw_fh_id]["label"]
    $ fh_i = 0
    $ rw_fh_resultados = []
    $ im_semana_atual = fh_etapas[0]["semana_min"]
    $ favor_iniciar(rw_fh_id)
    while fh_i < len(fh_etapas):
        $ fh_etapa = fh_etapas[fh_i]
        if fh_etapa["id"] != "continuidade" or favor_historia_valor(rw_fh_id, "acesso"):
            # Fixture de cena: a suíte do núcleo testa deslocamento e presença.
            $ im_semana_atual = fh_etapa["semana_min"]
            $ im_minutos = 240
            $ energia_semana = 8
            call expression fh_label pass (etapa=fh_etapa["id"])
            $ rw_fh_resultados = rw_fh_resultados + [(fh_etapa["id"], _return)]
        $ fh_i += 1
    $ rw_fh_piloto.desligar()
    $ rw_fh_fim = True
    "Fim do percurso narrativo."
    return

init 998 python in rw_fh_piloto:
    import types
    import store
    renpy = store.renpy
    estado = types.SimpleNamespace(ativo=False, variante=0, passos=0)

    def ligar(variante):
        estado.ativo = True
        estado.variante = variante
        estado.passos = 0

    def desligar():
        estado.ativo = False

    def passo():
        if not estado.ativo or renpy.context()._menu:
            return
        # O teste para aqui e confere a etapa; quem avança é ele.
        if store._last_say_what == "Depois da cena.":
            return
        estado.passos += 1
        if estado.passos > 1200:
            estado.ativo = False
            raise AssertionError("Percurso de favor sem término após 1200 interações")
        folha = renpy.get_screen("prova_questao") or renpy.get_screen("favor_folha")
        menu = renpy.get_screen("choice")
        if folha:
            opcoes = folha.scope.get("opcoes", ())
            valor = opcoes[min(estado.variante, len(opcoes) - 1)][0] if opcoes else False
            renpy.end_interaction(valor)
        elif renpy.get_screen("cinema_quadro") or renpy.get_screen("ladeira_camera") or renpy.get_screen("versoes_comparar"):
            renpy.end_interaction(True)
        elif renpy.get_screen("sa_balcao_digitar"):
            renpy.end_interaction("sem_cpf")
        elif renpy.get_screen("sa_apontar"):
            renpy.end_interaction(renpy.get_screen("sa_apontar").scope["pontos"][0])
        elif store.rw_jogos.piloto():
            renpy.end_interaction(store.rw_jogos.piloto()[1])
        elif any(renpy.get_screen(t) for t in ("pagina_sombra", "pagina_olhos", "pagina_bilhetes", "pagina_painel", "pagina_robo", "atelie_tela", "pagina_joice")):
            # Os jogos têm suíte própria (tests/pagina_joice.rpy); a última variante sai antes do fim.
            renpy.end_interaction(estado.variante != 2)
        elif renpy.get_screen("robo_tela") or renpy.get_screen("robo_fim"):
            # O jogo tem suíte própria (tests/evo_robo.rpy).
            renpy.end_interaction(store.rw_robo.jogada())
        elif renpy.get_screen("campus_mesa_montagem"):
            renpy.end_interaction(tuple(renpy.get_screen("campus_mesa_montagem").scope["ordem"]))
        elif menu:
            itens = [i for i in menu.scope.get("items", ()) if i.action is not None]
            if not itens:
                return
            escolhido = itens[0]
            textos = [str(i.caption) for i in itens]
            if any("Testar a luminária" in t for t in textos) and estado.variante:
                alvo = "Desenhar a curva" if estado.variante == 1 else "Copiar a receita"
                escolhido = next(i for i in itens if alvo in str(i.caption))
            elif any("Tentar de novo com ela" in t for t in textos):
                escolhido = itens[1]
            elif estado.variante == 1:
                # Recusar presentes e acesso sem recusar concluir a história.
                for item in itens:
                    if str(item.caption).startswith(("Agradecer e deixar", "Prefiro ficar com o encontro", "Entregar sem guardar cópia")):
                        escolhido = item
                        break
            renpy.end_interaction(escolhido.action())
        elif renpy.get_screen("say"):
            renpy.end_interaction(True)

    store.config.periodic_callbacks.append(passo)

# Esta suíte deve falhar se uma seleção local for aplicada ao cancelar.
testsuite favores_historias:
    before testcase:
        python hide:
            renpy._rw_fh_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # O primeiro say do jogo é o T1, com a CG do quarto aberta: fecha antes de montar a cena de teste.
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ im_semana_atual = 3
        $ _preferences.text_cps = 0

    after testcase:
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "favor_banco")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_fh_prefs
            del renpy._rw_fh_prefs

    testcase historias_com_etapas_reais:
        assert eval set(FAVORES_HISTORIAS) == set(FAVORES_ORDEM) and "copa_aterro" in FAVORES_HISTORIAS
        assert eval all(renpy.has_label(h["label"]) for h in FAVORES_HISTORIAS.values())
        assert eval all(h["conclusao"] != "convite" for h in FAVORES_HISTORIAS.values())

    testcase nome_do_gato_e_texto:
        assert eval favor_nome_gato_validar("  Café  ") == "Café"
        assert eval favor_nome_gato_validar("   ") == ""
        assert eval favor_nome_gato_validar("a\nb") == "a b"
        assert eval len(favor_nome_gato_validar("x" * 40)) == 24

    testcase nota_da_optativa_independe_da_rota:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        assert eval favor_prova_nota("registro_verificacao", "ambiguidade") == 10
        assert eval favor_prova_nota("registro", "hipotese") == 8
        assert eval favor_prova_nota("aparencia", "regra") == 0

    testcase folha_selecao_revisao_e_teclado:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_fh_folha")
        advance until screen "favor_folha"
        click id "favor_opcao_0"
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] == "turnos"
        click id "favor_desfazer"
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] is None
        run Function(renpy.set_focus, "favor_folha", "favor_opcao_1")
        keysym "K_RETURN"
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] == "menor"
        screenshot rw_insp.cap("favores_folha", maior)
        run Function(renpy.set_focus, "favor_folha", "favor_confirmar")
        keysym "K_RETURN"
        advance until "Fim da folha de teste."
        assert eval rw_fh_retorno == "menor"

    testcase folha_escape_cancela_sem_aplicar:
        run Jump("rw_fh_folha")
        advance until screen "favor_folha"
        click id "favor_opcao_0"
        keysym "K_ESCAPE"
        advance until "Fim da folha de teste."
        assert eval rw_fh_retorno is False

    testcase folha_save_load_exige_nova_confirmacao:
        run Jump("rw_fh_folha")
        advance until screen "favor_folha"
        click id "favor_opcao_0"
        run FileSave("rw_fh_folha", confirm=False)
        $ rw_fh_carga = "alterado"
        click id "favor_opcao_1"
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] == "menor"
        run FileLoad("rw_fh_folha", confirm=False)
        pause until eval rw_fh_carga == "salvo" and renpy.get_screen("favor_folha") timeout 5
        assert eval renpy.get_screen("favor_folha").scope["selecionada"] is None
        click id "favor_opcao_0"
        click id "favor_confirmar"
        advance until "Fim da folha de teste."
        assert eval rw_fh_retorno == "turnos"

    testcase previa_real_da_rota_nao_opera_projeto:
        parameter rota = ["saude", "startup", "corporativo"]
        $ chosen_job = rota
        if eval rota == "saude":
            $ sa_cadastro_aberta = True
            $ sa_cadastro_ensaiar("nome_ausente")
        elif eval rota == "startup":
            $ st_gastos_iniciar()
        else:
            $ co_farol_iniciar()
        $ rw_fh_projeto = (projeto_candidato(), projeto_entrega(), deepcopy(joice_previas))
        run Jump("rw_fh_previa")
        advance until screen "favor_folha"
        screenshot rw_insp.cap("favores_previa_" + rota)
        click id "favor_voltar"
        advance until "Fim da cópia de teste."
        assert eval (projeto_candidato(), projeto_entrega(), joice_previas) == rw_fh_projeto

    testcase pose_sentada_de_malu_tem_assento:
        assert eval renpy.loadable("images/characters/malu/retorno_neutral.png")
        assert eval renpy.loadable("images/favores/objetos/academia_banco.png")
        run Function(renpy.show, "bg", what=bg_cobrir("images/favores/bg/academia_recepcao_tarde.png"))
        run Function(favor_historia_pessoa, "malu", "retorno_neutral")
        run Hide("say")
        assert eval renpy.showing("favor_pessoa") and renpy.showing("favor_banco")
        pause 0.3
        screenshot rw_insp.cap("favores_malu_sentado")


# Executar por nome após integrar o núcleo. Não fabrica estado ou substitui API.
# São cenas completas por etapa, não um teste da viagem ou da campanha inteira.
testsuite favores_historias_fluxo:
    enabled False

    # O limite de 120 s do percurso não cobre a retomada das verificações nem a limpeza.
    setup:
        $ renpy._rw_fhf_timeout = _test.timeout
        $ _test.timeout = 30

    teardown:
        $ _test.timeout = renpy._rw_fhf_timeout
        $ del renpy._rw_fhf_timeout

    before testcase:
        python hide:
            renpy._rw_fhf_prefs = (_preferences.text_cps, _preferences.transitions)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # O primeiro say do jogo é o T1, com a CG do quarto aberta: fecha antes de montar a cena de teste.
        run Function(cg_retirar, False, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_intro_vista = True
        $ joice_entrada_semana = 1
        $ im_bloco_atual = "principal"
        $ rw_fh_fim = False

    after testcase:
        $ rw_fh_piloto.desligar()
        run Hide("favor_aceito_aviso")
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_fhf_prefs
            del renpy._rw_fhf_prefs

    testcase cenas_todas_etapas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter favor = ["mostra", "prova", "concurso_joice", "feira", "jantar", "cineclube", "varal_chuva", "campus_avesso", "foto_joice", "portfolio", "catalogo", "academia", "voluntariado", "animais", "versoes_joice", "pagina_joice", "conta_sopa", "camisas", "plaquinha", "robo"]
        parameter variante = [0, 1, 2]
        $ chosen_job = rota
        $ rw_fh_id = favor
        $ rw_fh_tecnico = (deepcopy(aprendizagem), set(registros), projeto_candidato(), projeto_entrega())
        $ rw_fh_piloto.ligar(variante)
        run Jump("rw_fh_percurso")
        pause until eval rw_fh_fim timeout 120
        assert eval all(concluida is True for etapa, concluida in rw_fh_resultados)
        assert eval favor_estado(favor).get("concluido")
        assert eval (aprendizagem, registros, projeto_candidato(), projeto_entrega()) == rw_fh_tecnico
        if eval favor == "prova" and variante == 2:
            assert eval favor_historia_valor("prova", "nota_original") == 0
        if eval favor == "foto_joice" and variante == 2:
            assert eval favor_historia_valor("foto_joice", "versao") == "descartada"
            assert eval not favor_historia_valor("foto_joice", "copia")
        if eval favor == "campus_avesso":
            assert eval favor_historia_valor("campus_avesso", "primeiro_passeio")
            assert eval favor_historia_valor("campus_avesso", "segundo_passeio")
