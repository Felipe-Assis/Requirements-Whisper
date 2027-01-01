# Celular: tela inicial, avisos, arrumação e abertura de aplicativos.
# As telas de outras frentes entram aqui como folhas vazias, só para o ícone existir.
label rw_celular_cena:
    scene black
    # A sala de cada rota: o mapa diz onde a pessoa está pelo fundo.
    $ renpy.show({"saude": "bg escritorio_interior_tarde_ocupado", "corporativo": "bg torre_reuniao_dia"}.get(chosen_job, "bg casarao_reuniao_dia"))
    "Celular no bolso."
    call celular_abrir from rw_celular_teste
    "Celular guardado."
    return

label rw_celular_livre:
    scene bg casarao_reuniao_dia
    "Começa o tempo livre."
    call im_intermissao(3) from rw_celular_teste_livre
    "Tempo livre encerrado."
    return

label rw_celular_parada(semana):
    scene bg casarao_reuniao_dia
    $ im_gancho_entregar(semana)
    call screen im_parada(semana, [_("Registro de teste")])
    "Parada encerrada."
    return

# Como em st_03: a cena oferece os contatos e continua depois da conversa.
label rw_papo_da_cena:
    scene bg cozinha_noite
    show screen inventory_button
    "Começa a cena."
    call screen contacts_screen
    "A cena continua."
    return

label rw_celular_no_lugar(cenario):
    scene black
    if cenario:
        $ renpy.scene()
        $ renpy.show("bg " + cenario)
    show screen inventory_button
    "Você para um instante."
    return

init python:
    def rw_celular_preparar(rota="startup", semana=5):
        persistent.rw_apps_lugares = {}
        store.chosen_job = rota
        store.agenda_semana_atual = semana
        store.im_noites_inicio = {rota: 1}
        store.game_hour, store.game_minute = 17, 40
        store.rw_apps_eventos, store.rw_apps_recados = {}, {}
        store.rw_apps_lidos, store.cel_avisos_vistos = set(), set()
        chegada = {"startup": "chegada_startup", "saude": "chegada_saude", "corporativo": "chegada_corporativo"}[rota]
        for evento, s in ((chegada, 1), ("wiki_central", 2), ("combinar_copa", 3), ("pagina_joice", 3),
                          ("primeiro_jogo", 3), ("conta_sopa", 4), ("portal_aluno", 4)):
            if s <= semana:
                rw_app_apresentar(evento, rota, s)
        store.rw_apps_lidos.update(store.rw_apps_recados)
        store.cg_vistas = {"startup": ["t1", "u1", "u2"], "saude": ["s1", "s4"], "corporativo": ["c1", "c2"]}[rota] + ["j8_chuva"]
        if semana >= 5:
            rw_app_apresentar("primeiro_favor", rota, 5)
            rw_app_avisar("copa", "sabado", rota, 5)

    def rw_cel_pessoas(rota):
        for cid in route_contacts_order():
            setattr(store, "contato_" + cid, True)
            setattr(store, "disponivel_" + cid, True)
        store.joice_conhecida = True

    def rw_cel_contraste(texto, fundo):
        def luz(cor):
            return sum(p * (v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4) for p, v in zip((.2126, .7152, .0722), Color(cor).rgb))
        a, b = sorted((luz(texto), luz(fundo)))
        return (b + .05) / (a + .05)

    def rw_cel_texto(tela, wid):
        return renpy.get_widget(tela, wid).text[0]

    def rw_cel_sobra_respostas():
        """O que a área de respostas tem além dos botões: margens, título e espaço vazio."""
        area = renpy.get_widget("chat_with_backend", "chat_respostas")
        botoes = renpy.get_widget("chat_with_backend", "chat_escolhas_rolagem").child
        return area.window_size[1] - renpy.render(botoes, 562, 10000, 0, 0).get_size()[1]

    def rw_cel_lugar(app):
        return rw_apps_lugares(cel_rota(), cel_semana())[app]

    def rw_cel_fins_de_linha(total):
        """Os dois últimos sinais de cada linha desenhada nos balões."""
        fins = []
        for i in range(total):
            texto = renpy.get_widget("chat_with_backend", "chat_mensagem_%d" % i)
            # Balão fora da área visível não tem linhas: desenha na largura do balão, 510 menos as margens.
            renpy.render(texto, 474, 1000, 0, 0)
            fins += ["".join(chr(g.character) for g in l.glyphs if g.character).strip()[-2:] for l in texto.get_layout().lines]
        return fins

    def rw_cel_conversas(cids):
        """O que cada conversa guarda e a amizade de cada pessoa, para comparar."""
        return dict((c, (len(conversa_mensagens(c)), getattr(store, "amizade_" + c))) for c in cids)

    def rw_cel_salas_fora():
        """Salas do mapa cujo fundo leva a outro lugar, nas três rotas."""
        erros, rota_antes = [], store.chosen_job
        for rota in ("startup", "saude", "corporativo"):
            store.chosen_job = rota
            for p in im_mapa_dados(rota)["pois"]:
                for bg in {p.get("bg"), p.get("bg_noite")} - {None}:
                    # A frente do prédio da equipe também serve de praça: ali vale o prédio.
                    if p.get("lugar") and not bg.startswith("empresa_exterior") and mapa_lugar_do_cenario(bg) != p["lugar"]:
                        erros.append((rota, p["id"], bg, p["lugar"], mapa_lugar_do_cenario(bg)))
        store.chosen_job = rota_antes
        return erros

    def rw_cel_anotar_cliques():
        """Quando um caso falha, escreve no log os últimos cliques: alvo, posição e foco."""
        import renpy.test.testast as ast, renpy.test.testreporter as rep
        if getattr(renpy, "_rw_cliques", None) is not None:
            return
        renpy._rw_cliques = cliques = []
        foco, clicar, falhar = renpy.display.focus, ast.Click.perform, rep.reporter.log_exception

        def perform(self, x, y, state, t):
            ali = renpy.display.render.focus_at_point(x, y)
            cliques.append("alvo %s em (%s, %s); ali: %r; foco antes: %r" % (
                self.selector, x, y, ali and ali.widget, foco.get_focused()))
            del cliques[:-6]
            return clicar(self, x, y, state, t)

        def log_exception(*args, **kwargs):
            tela = renpy.display.interface
            print("CLIQUES " + "\n  ".join(cliques + ["foco na falha: %r; janela com mouse: %s; ignora toque: %s" % (
                foco.get_focused(), tela.mouse_focused, tela.ignore_touch)]))
            return falhar(*args, **kwargs)

        ast.Click.perform, rep.reporter.log_exception = perform, log_exception

    def rw_cel_favor_furos(favor_id):
        """Percorre as partidas possíveis do favor, da semana 3 à 8, e compara o cartão com o que o mapa abre, de dia e à noite."""
        etapas = [e for e in favor_etapas_ids(favor_id) if not e.startswith("filme_")]
        final = FAVORES_HISTORIAS[favor_id]["conclusao"]
        nomes = ("favores_dados", "favores_aceitos", "im_semana_atual", "im_bloco_atual", "joice_encontros", "joice_conhecida")
        guardado = [getattr(store, n) for n in nomes]
        store.im_bloco_atual, store.joice_encontros, store.joice_conhecida = "principal", dict.fromkeys(range(1, 9), "campus"), True
        store.favores_aceitos = {favor_id: {"semana": 3, "rota": "startup", "hora": 17, "minuto": 40}}
        furos, vistos, cartoes = set(), set(), set()

        def linha_do_cartao(aberto):
            store.rw_notebook_lugar["favor"] = favor_id if aberto else None
            renpy.show_screen("notebook_favores", NOTEBOOK_CORES["startup"], 28)
            linha = renpy.get_widget("notebook_favores", "favor_agora_" + favor_id)
            renpy.hide_screen("notebook_favores")
            return linha.text[0] if linha else ""

        def abre(etapa, semana):
            return favor_etapa_bloqueio(favor_alvo("%s:%s" % (favor_id, etapa)), semana) is None

        def anda(semana, feitas, acesso):
            if semana > 8 or (semana, feitas, acesso) in vistos:
                return
            vistos.add((semana, feitas, acesso))
            registro = _favor_registro_novo()
            registro["etapas"] = dict((e, {"semana": s}) for e, s in feitas)
            registro["concluido"] = final in registro["etapas"]
            if registro["concluido"] and acesso:
                registro["escolhas"]["acesso"], registro["acesso_semana"] = True, registro["etapas"][final]["semana"]
            store.favores_dados = {favor_id: registro}
            store.im_semana_atual = semana
            # O que o mapa oferece hoje, e o que ainda vai abrir.
            agora = [e for e in etapas if ("favor", "%s:%s" % (favor_id, e)) in favor_pares(FAVORES_ETAPA_POI[favor_id][e], semana)]
            depois = [e for e in etapas for s in range(semana + 1, 9) if abre(e, s)]
            passo = favor_proxima(favor_id)
            if passo is None and (agora or depois):
                furos.add(("sem destino", semana, (agora or depois)[0]))
            if passo is not None and passo["etapa"] not in agora + depois:
                furos.add(("destino que não abre", semana, passo["etapa"]))
            elif passo is not None and agora and passo["etapa"] not in agora:
                furos.add(("o mapa abre outra", semana, passo["etapa"]))
            store.im_bloco_atual = "quinta"
            noite = favor_aonde(favor_id)
            if favor_proxima(favor_id) != passo:
                furos.add(("à noite muda", semana, favor_proxima(favor_id)["etapa"]))
            elif noite and (noite["ir"] or not noite["motivo"]):
                furos.add(("à noite sem motivo", semana, passo["etapa"]))
            store.im_bloco_atual = "principal"
            if passo is not None and (passo["etapa"], registro["concluido"]) not in cartoes:
                cartoes.add((passo["etapa"], registro["concluido"]))
                convite = registro["concluido"] and passo["etapa"] == "continuidade"
                # O próximo passo está no cartão fechado; a visita extra, só no aberto.
                if convite and linha_do_cartao(False):
                    furos.add(("convite no cartão fechado", semana, passo["etapa"]))
                linha = linha_do_cartao(convite)
                if __(favor_etapa_info(passo)["titulo"]) not in linha:
                    furos.add(("cartão sem o passo", semana, passo["etapa"]))
                elif linha.startswith("Agora: ") == convite:
                    furos.add(("tom trocado", semana, passo["etapa"]))
            for e in agora:
                anda(semana, tuple(sorted(feitas + ((e, semana),))), acesso)
            anda(semana + 1, feitas, acesso)

        try:
            for acesso in (False, True):
                anda(3, (), acesso)
        finally:
            for nome, valor in zip(nomes, guardado):
                setattr(store, nome, valor)
        return sorted(furos)

    # Só durante a suíte: aplicativos de outras frentes que ainda não têm tela ganham uma folha vazia.
    def rw_celular_falsos(ligar):
        telas = renpy.display.screen.screens
        for app in ("empresa", "copa", "joice", "contas", "portal", "tocador", "vagas", "wiki", "fotos"):
            chave = ("app_" + app, None)
            if ligar:
                telas.setdefault(chave, telas[("rw_app_falso", None)])
            elif telas.get(chave) is telas[("rw_app_falso", None)]:
                del telas[chave]

screen rw_app_falso(aparelho="celular"):
    modal True
    zorder 115
    use celular_moldura("Falso", "#1d5b37"):
        text "Falso" style "cel_escuro" pos (30, 30)

testsuite evo_celular:
    before testcase:
        $ rw_celular_falsos(True)
        $ rw_cel_anotar_cliques()
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            _preferences.text_cps = 0
            persistent.texto_maior = False
            persistent.rw_apps_lugares = {}
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ rw_celular_falsos(False)
        $ persistent.texto_maior = False
        $ persistent.rw_apps_lugares = {}

    testcase inicio_capturas:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.4
        screenshot rw_insp.cap("celular_inicio_" + rota, maior)
        click id "celular_arrumar"
        pause 0.4
        screenshot rw_insp.cap("celular_arrumar_" + rota, maior)
        click id "celular_concluir"
        click id "celular_avisos"
        pause 0.3
        screenshot rw_insp.cap("celular_avisos_" + rota, maior)
        click id "celular_folha_fechar"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase quadro_some_e_aviso_fica:
        $ rw_celular_preparar("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert id "celular_novidade_0"
        click id "celular_ja_vi"
        pause 0.2
        assert not id "celular_novidade_0"
        # O quadro some, mas o aviso continua no ícone e na lista até o app ser aberto.
        assert eval ("copa" in [a["app"] for a in cel_avisos()])
        click id "celular_app_copa"
        pause until id "celular_voltar"
        assert eval ("copa" not in [a["app"] for a in cel_avisos()])
        assert eval any(a["app"] == "copa" for a in cel_historico())
        click id "celular_voltar"
        pause until screen "celular_inicio"
        keysym "K_ESCAPE"
        pause until "Celular guardado."

    testcase guardar_leva_o_quadro:
        $ rw_celular_preparar("saude")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert id "celular_novidade_0"
        click id "celular_guardar"
        pause until "Celular guardado."
        assert eval (cel_novidades() == [] and len(cel_avisos()) == 2)
        # Aviso novo traz o quadro de volta, só com ele.
        $ rw_app_avisar("joice", "encomendas", "saude", 5)
        assert eval ([a["app"] for a in cel_novidades()] == ["joice"])

    testcase arrumar_com_mouse:
        $ rw_celular_preparar("startup")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_arrumar"
        pause 0.3
        $ rw_cel_antes = (rw_cel_lugar("copa"), rw_cel_lugar("joice"))
        # Em cima de outro, os dois trocam.
        drag id ("celular_vaga_" + rw_cel_antes[0]) to id ("celular_vaga_" + rw_cel_antes[1])
        pause 0.3
        assert eval ((rw_cel_lugar("joice"), rw_cel_lugar("copa")) == rw_cel_antes)
        click id "celular_desfazer"
        pause 0.2
        assert eval ((rw_cel_lugar("copa"), rw_cel_lugar("joice")) == rw_cel_antes)
        # Lugar vazio, com dois toques.
        click id ("celular_vaga_" + rw_cel_antes[0])
        pause 0.2
        screenshot rw_insp.cap("celular_escolhido")
        click id "celular_vaga_g15"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == "g15")
        # Pasta: some da grade, mantém o aviso.
        drag id "celular_vaga_g15" to id "celular_vaga_guardados"
        pause 0.3
        assert eval (rw_cel_lugar("copa") == "guardados")
        click id "celular_concluir"
        pause 0.2
        assert not id "celular_app_copa"
        click id "celular_guardados"
        pause 0.3
        screenshot rw_insp.cap("celular_guardados")
        click id "celular_guardado_tela_copa"
        pause 0.2
        click id "celular_folha_fechar"
        assert id "celular_app_copa"
        click id "celular_arrumar"
        pause 0.2
        click id "celular_original"
        pause 0.2
        assert eval ((rw_cel_lugar("copa"), rw_cel_lugar("joice")) == rw_cel_antes)
        click id "celular_concluir"

    testcase arrumar_so_teclado:
        $ rw_celular_preparar("corporativo")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        $ rw_cel_antes = rw_cel_lugar("copa")
        run Function(renpy.set_focus, "celular_inicio", "celular_arrumar")
        pause 0.2
        keysym "K_RETURN"
        pause until id "celular_concluir"
        run Function(renpy.set_focus, "celular_inicio", "celular_vaga_" + rw_cel_antes)
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval renpy.get_widget("celular_inicio", "celular_arr_titulo").text[0] == "Copa: para onde vai?"
        # Esc larga sem sair da arrumação.
        keysym "K_ESCAPE"
        pause 0.2
        assert eval renpy.get_widget("celular_inicio", "celular_arr_titulo").text[0] == "Escolha um app"
        keysym "K_RETURN"
        pause 0.2
        run Function(renpy.set_focus, "celular_inicio", "celular_vaga_g15")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == "g15")
        run Function(renpy.set_focus, "celular_inicio", "celular_desfazer")
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        assert eval (rw_cel_lugar("copa") == rw_cel_antes)
        run Function(renpy.set_focus, "celular_inicio", "celular_concluir")
        pause 0.2
        keysym "K_RETURN"
        pause until id "celular_arrumar"
        keysym "K_ESCAPE"
        pause until "Celular guardado."

    testcase papel_de_parede_e_save:
        $ rw_celular_preparar("startup")
        $ cel_dia = (5, "sexta")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        assert eval renpy.get_widget("celular_inicio", "celular_dia").text[0] == "sexta, semana 5"
        click id "celular_arrumar"
        pause 0.2
        click id "celular_papel_u2"
        pause 0.4
        assert eval (rw_papel_parede == "u2")
        screenshot rw_insp.cap("celular_papel")
        # A arrumação vale para o aparelho; o papel de parede, para a partida.
        run FileSave("rw_celular", confirm=False)
        click id "celular_papel_cor"
        pause 0.2
        assert eval (rw_papel_parede is None)
        run FileLoad("rw_celular", confirm=False)
        pause until screen "celular_inicio"
        assert eval (rw_papel_parede == "u2")
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase foto_tirada_no_jogo_como_papel:
        $ rw_celular_preparar("startup")
        $ renpy._rw_cel_foto = foto_revelar(renpy.screenshot_to_bytes((1280, 720)), (0, 0, 1280, 720), False, "normal", {})
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.4
        $ renpy._rw_cel_cor = renpy.screenshot_to_bytes((480, 270))
        $ fotos_minhas.guardar(renpy._rw_cel_foto)
        $ foto_usar_papel(0)
        run Function(renpy.restart_interaction)
        pause 0.4
        assert eval (rw_papel_parede == "foto_camera")
        screenshot rw_insp.cap("celular_papel_foto")
        # Sem o desenho da foto, a tela continuava com a cor lisa.
        assert eval (renpy.screenshot_to_bytes((480, 270)) != renpy._rw_cel_cor)
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase partida_nova_sem_empresa:
        $ chosen_job = ""
        assert eval (cel_rota() is None and cel_tempo() is None)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.3
        screenshot rw_insp.cap("celular_antes_da_vaga")
        assert not id "celular_novidade_0"
        assert eval all(a not in cel_apps() for a in ("granago", "byebyefumo", "compasso", "copa"))
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase papo_e_contatos:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas(rota)
        $ rw_cel_quem = {"startup": "st_mobile", "saude": "developer_requirements", "corporativo": "co_dev"}[rota]
        $ rw_cel_outro = {"startup": "st_techlead", "saude": "doutora_1", "corporativo": "co_legado"}[rota]
        $ rw_cel_grupo = "grupo_" + rota
        $ setattr(store, "disponivel_" + rw_cel_outro, False)
        $ conversa_entregar(rw_cel_grupo, "g1", rw_cel_quem, "Consegui a entrevista!")
        $ conversa_entregar(rw_cel_grupo, "g2", rw_cel_outro, "Que horas?", citacao="g1")
        $ conversa_entregar(rw_cel_grupo, "g3", "user", "Às dez.")
        $ conversa_entregar("joice", "j1", "joice", "Tá livre ou tá sendo profissional?")
        $ CHAT_SINAIS[("joice", "j1")] = "exclamacao"
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        pause 0.3
        screenshot rw_insp.cap("celular_com_papo_" + rota, maior)
        assert eval ([a["app"] for a in cel_novidades()].count("papo") == 2)
        click id "celular_app_papo"
        pause until screen "app_papo"
        pause 0.3
        screenshot rw_insp.cap("papo_lista_" + rota, maior)
        assert eval (rw_cel_texto("app_papo", "papo_novas_" + rw_cel_grupo) == "2 novas")
        assert id "papo_sinal_joice"
        # Ler o grupo não exige resposta e volta para a lista.
        click id ("papo_" + rw_cel_grupo)
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("papo_grupo_" + rota, maior)
        assert not id "chat_escolhas_rolagem"
        assert eval (conversa_nao_lidas(rw_cel_grupo) == 0)
        click id "chat_fechar"
        pause until screen "app_papo"
        click id "papo_joice"
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("papo_joice_" + rota, maior)
        $ rw_cel_assunto = chat_roteiro_assuntos("joice")[0]
        click id ("chat_assunto_" + rw_cel_assunto["id"])
        pause until eval (chat_roteiro_pendente("joice") is None)
        pause 0.3
        screenshot rw_insp.cap("papo_joice_resposta_" + rota, maior)
        keysym "K_ESCAPE"
        pause until screen "app_papo"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        assert eval ("papo" not in [a["app"] for a in cel_avisos()])
        click id ("celular_app_" + ("ligacoes" if rota == "corporativo" else "contatos"))
        pause until screen "app_contatos"
        pause 0.3
        screenshot rw_insp.cap("contatos_" + rota, maior)
        assert eval (rw_cel_texto("app_contatos", "contato_recado_" + rw_cel_quem) == contato_recado(rw_cel_quem))
        # Sem conversa salva, quem está ocupado não abre.
        assert eval (renpy.get_widget("app_contatos", "contato_" + rw_cel_outro).action is None)
        click id "contatos_aba_recentes"
        pause 0.2
        assert id "contatos_recentes_vazio"
        $ rw_ligacao_registrar("joice", "perdida", "terca")
        $ rw_ligacao_registrar(None, "recebida", "quinta", "2 min", nome="Número desconhecido")
        run Function(renpy.restart_interaction)
        pause 0.3
        screenshot rw_insp.cap("ligacoes_" + rota, maior)
        click id "contatos_aba_pessoas"
        pause 0.2
        # Pelo teclado: no fim da lista o botão fica meio cortado, e o clique do teste cai num ponto sorteado.
        run Function(renpy.set_focus, "app_contatos", "contato_" + rw_cel_quem)
        pause 0.3
        keysym "K_RETURN"
        pause until screen "chat_with_backend"
        click id "chat_fechar"
        pause until screen "app_contatos"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    # O sinal fica ao lado do retrato, sem rosto, e todas as respostas cabem sem rolar.
    testcase primeira_conversa:
        parameter quem = ["st_mentora", "developer_requirements", "st_mobile"]
        parameter maior = [False, True]
        $ rota = "saude" if quem == "developer_requirements" else "startup"
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas(rota)
        $ setattr(store, "contato_" + quem, True)
        $ setattr(store, "disponivel_" + quem, True)
        $ amigo_selecionado = quem
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("primeira_%s_antes" % quem, maior)
        assert not id "chat_emote"
        click id "chat_assunto_apresentacao"
        pause until id "chat_digitando_local"
        screenshot rw_insp.cap("primeira_%s_digitando" % quem, maior)
        pause until eval (chat_roteiro_pendente(quem) is None)
        pause 0.4
        screenshot rw_insp.cap("primeira_%s" % quem, maior)
        assert id "chat_emote"
        assert eval (CHAT_EMOTES_ROTEIRO[(quem, "apresentacao", None)] in ("exclamacao", "gota"))
        assert eval (renpy.get_widget("chat_with_backend", "chat_escolhas_rolagem").yadjustment.range == 0)
        # A área de resposta termina logo depois do último botão.
        assert eval (rw_cel_sobra_respostas() <= (90 if maior else 82))
        click id "chat_fechar"
        pause until not screen "chat_with_backend"

    # A conversa que a cena pediu é da mesma pessoa até o fim, faça o que se fizer no celular antes de ela abrir.
    testcase conversa_da_cena_nao_troca_de_pessoa:
        parameter cena = ["st_mentora", "st_mobile"]
        parameter responde = [False, True]
        parameter caminho = ["seguir", "carregar", "voltar", "rapido"]
        $ rw_celular_preparar("startup", 2)
        $ rw_cel_pessoas("startup")
        $ item_celular = item_mochila = inventory_enabled = True
        $ rw_cel_outro = {"st_mentora": "st_mobile", "st_mobile": "st_mentora"}[cena]
        $ rw_cel_par = (cena, rw_cel_outro)
        run Jump("rw_papo_da_cena")
        advance until screen "contacts_screen"
        $ rw_cel_antes = rw_cel_conversas(rw_cel_par)
        click id ("contato_" + cena)
        pause until "Você decide conversar"
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id ("papo_" + rw_cel_outro)
        pause until screen "chat_with_backend"
        assert eval (renpy.get_screen("chat_with_backend").scope["char_name"] == im_nome(rw_cel_outro))
        if eval responde:
            click id "chat_assunto_apresentacao"
            pause until eval (chat_roteiro_pendente(rw_cel_outro) is None)
            click id "chat_escolha_continuar"
            pause until eval (chat_roteiro_pendente(rw_cel_outro) is None)
        click id "chat_fechar"
        pause until screen "app_papo"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Você decide conversar"
        # Fora do save: carregar e voltar a fala também desfazem as variáveis do teste.
        $ renpy._rw_cel_meio = rw_cel_conversas(rw_cel_par)
        assert eval (amigo_selecionado == cena)
        if eval (caminho == "carregar"):
            run FileSave("rw-cel-cena", slot=True, confirm=False)
            advance until screen "chat_with_backend"
            run FileLoad("rw-cel-cena", slot=True, confirm=False)
            pause until "Você decide conversar"
        if eval (caminho == "rapido"):
            $ config.skipping = "fast"
        advance until screen "chat_with_backend"
        $ config.skipping = None
        if eval (caminho == "voltar"):
            run Rollback()
            pause until not screen "chat_with_backend"
            advance until screen "chat_with_backend"
        $ rw_cel_tela = renpy.get_screen("chat_with_backend").scope
        assert eval (rw_cel_tela["char_name"] == im_nome(cena) and rw_cel_tela["retrato_atual"] == AMIGOS_DATA[cena]["portrait"])
        assert eval (chat_contato_ativo == amigo_selecionado == cena)
        assert eval (len(rw_cel_tela["mensagens"]) == rw_cel_antes[cena][0])
        click id "chat_assunto_apresentacao"
        pause until eval (chat_roteiro_pendente(cena) is None)
        click id "chat_escolha_continuar"
        pause until eval (chat_roteiro_pendente(cena) is None)
        $ rw_cel_fim = rw_cel_conversas(rw_cel_par)
        assert eval (rw_cel_fim[cena] == (rw_cel_antes[cena][0] + 4, rw_cel_antes[cena][1] + 1))
        # Voltar a fala desfaz inteiro o que aconteceu nela, a conversa com a outra pessoa também: histórico e amizade juntos.
        assert eval (rw_cel_fim[rw_cel_outro] == (rw_cel_antes if caminho == "voltar" else renpy._rw_cel_meio)[rw_cel_outro])
        assert eval (renpy._rw_cel_meio[rw_cel_outro] == ((rw_cel_antes[rw_cel_outro][0] + 4, rw_cel_antes[rw_cel_outro][1] + 1) if responde else rw_cel_antes[rw_cel_outro]))
        click id "chat_fechar"
        advance until "A cena continua."

    # A mochila aberta tem outro contorno: nestes pontos só a fechada tem desenho, e o foco entrava e saía sem parar.
    testcase mouse_parado_na_borda_da_mochila:
        parameter ponto = [(67, 22), (68, 22), (69, 22)]
        $ rw_celular_preparar("startup", 2)
        run Call("rw_celular_no_lugar", "cozinha_noite")
        pause until "Você para um instante."
        move pos (900, 400)
        pause 0.2
        move pos ponto
        pause 0.5
        assert id "mochila_dica"
        move pos (900, 400)
        pause 0.2
        assert not id "mochila_dica"

    testcase guia_nao_troca_a_conversa_da_cena:
        $ rw_celular_preparar("startup", 2)
        $ rw_cel_pessoas("startup")
        run Jump("rw_papo_da_cena")
        advance until screen "contacts_screen"
        click id "contato_st_mentora"
        pause until "Você decide conversar"
        run Function(tutorial_rever_acao)
        pause until screen "tutorial_passo"
        click id "tutorial_proximo"
        pause until screen "inventory_screen"
        click id "tutorial_proximo"
        pause until screen "celular_inicio"
        click id "tutorial_pular"
        pause until "Você decide conversar"
        advance until screen "chat_with_backend"
        assert eval (chat_contato_ativo == amigo_selecionado == "st_mentora")
        assert eval (renpy.get_screen("chat_with_backend").scope["char_name"] == im_nome("st_mentora"))
        click id "chat_fechar"
        advance until "A cena continua."

    testcase previa_e_tiques:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 4)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas("startup")
        $ conversa_entregar("grupo_startup", "g1", "st_mobile", "Consegui a entrevista!")
        $ conversa_entregar("grupo_startup", "g2", "st_techlead", "Que horas?")
        $ conversa_entregar("grupo_startup", "g3", "user", "Às dez.")
        $ conversa_entregar("st_mobile", "m1", "st_mobile", "Achei o erro.", lida=True)
        $ conversa_entregar("st_mobile", "m2", "user", "Boa!")
        $ conversa_entregar("st_mentora", "t1", "user", "Oi!")
        $ conversa_entregar("st_mentora", "t2", "st_mentora", "Oi, chega mais.", lida=True)
        $ rw_cel_linhas = dict((l["cid"], papo_previa(l)) for l in papo_lista())
        # Com mensagem nova, a última recebida por ler; sem nova, a última de qualquer pessoa.
        assert eval (rw_cel_linhas["grupo_startup"] == im_nome("st_techlead") + ": Que horas?")
        assert eval (rw_cel_linhas["st_mobile"] == "Você: Boa!")
        assert eval (rw_cel_linhas["st_mentora"] == "Oi, chega mais.")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        pause 0.3
        screenshot rw_insp.cap("papo_previas", maior)
        click id "papo_st_mentora"
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("papo_tiques", maior)
        # Um tique: enviada. Dois: a outra pessoa já respondeu.
        assert id "chat_tique_0"
        assert id "chat_tique_lida_0"
        assert not id "chat_tique_1"
        click id "chat_fechar"
        pause until screen "app_papo"
        click id "papo_st_mobile"
        pause until screen "chat_with_backend"
        assert id "chat_tique_1"
        assert not id "chat_tique_lida_1"
        click id "chat_fechar"
        pause until screen "app_papo"

    # O valor anda pela linha até cair na quebra: nenhuma linha pode terminar em "R$".
    testcase valor_em_reais_fica_na_mesma_linha:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 4)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas("startup")
        python:
            for n in range(24):
                conversa_entregar("st_mentora", "v%d" % n, "st_mentora", "a" + " a" * (n + 5) + " custou R$ 42,50 no total.", lida=True)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id "papo_st_mentora"
        pause until screen "chat_with_backend"
        pause 0.3
        assert eval (len(rw_cel_fins_de_linha(24)) > 24)
        assert eval (not [f for f in rw_cel_fins_de_linha(24) if f.endswith("R$")])
        click id "chat_fechar"
        pause until screen "app_papo"

    # O que evo_emotes confere: três contatos, 56 por 56, depois da resposta à apresentação.
    testcase sinal_da_apresentacao_tem_56:
        parameter contato = [("saude", "developer_requirements"), ("startup", "st_mentora"), ("startup", "st_mobile")]
        $ rw_celular_preparar(contato[0], 2)
        $ conversa_entregar(contato[1], _chat_roteiro_id({"assunto": "apresentacao", "escolha": None}, "assistant"), contato[1], "Oi!")
        assert eval (renpy.render(chat_sinal(contato[1]), 100, 100, 0, 0).get_size() == (56, 56))

    testcase mapa_sabe_onde_a_cena_esta:
        parameter lugar = [("cozinha_noite", "republica"), ("favor_praca_tarde", "praca_campus"), ("favor_orla_noite", "orla"),
                           ("joice_casa_tarde", "casa_joice"), ("startup_coworking_manha", "casarao"), ("transito_noite", None), (None, None)]
        $ rw_celular_preparar("startup", 1)
        $ item_celular = item_mochila = inventory_enabled = True
        run Call("rw_celular_no_lugar", lugar[0])
        pause until "Você para um instante."
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        click id "celular_app_mapa"
        pause until screen "app_mapa"
        pause 0.3
        assert eval (mapa_lugar_atual() == lugar[1])
        assert eval (bool(renpy.get_widget("app_mapa", "mapa_voce")) == (lugar[1] is not None))
        screenshot rw_insp.cap("mapa_onde_%s" % (lugar[0] or "sem_fundo"), False)
        click id "mapa_tela_cheia"
        pause until id "mapa_voltar"
        run Function(renpy.set_focus, "app_mapa", "im_lugar_bandejao")
        keysym "K_RETURN"
        pause 0.3
        screenshot rw_insp.cap("mapa_onde_%s_cheio" % (lugar[0] or "sem_fundo"), False)
        # Sem lugar conhecido, nada de trajeto. A leitura em voz não cita quem o desenho não mostra.
        assert eval (bool(renpy.get_widget("app_mapa", "mapa_cartao_caminho")) == (lugar[1] is not None))
        $ rw_cel_mapa = mapa_estado_celular()["lugares"].values()
        assert eval (not any("Aqui:" in l["alt"] or im_nome(c) in l["alt"] for l in rw_cel_mapa for c in route_team()))
        assert eval (("minutos" in "".join(l["alt"] for l in rw_cel_mapa)) == (lugar[1] is not None))
        click id "mapa_voltar"
        pause until id "mapa_tela_cheia"

    testcase mapa_reconhece_os_cenarios:
        $ rw_celular_preparar("startup", 1)
        # Cada sala do mapa, em cada rota, leva ao próprio lugar. Rua e ônibus não dizem onde a pessoa está.
        python hide:
            erros = rw_cel_salas_fora()
            assert not erros, erros
        assert eval (not any(mapa_lugar_do_cenario(c) for c in ("transito_noite", "ponto_noite", "onibus_tarde", "creditos", "")))

    testcase favores_sempre_tem_destino:
        $ rw_celular_preparar("startup", 3)
        $ rw_cel_furos = [(f, rw_cel_favor_furos(f)) for f in FAVORES_HISTORIAS]
        $ rw_cel_furos = [(f, q) for f, q in rw_cel_furos if q]
        $ print("FUROS " + repr(rw_cel_furos))
        assert eval (rw_cel_furos == [])

    testcase favor_concluido_ainda_mostra_o_passo:
        parameter maior = [False, True]
        parameter etapas = [("preparar",), ("preparar", "retorno")]
        $ rw_celular_preparar("startup", 7)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas("startup")
        $ item_notebook = item_mochila = inventory_enabled = True
        $ im_iniciar(7)
        $ favor_aceitar("varal_chuva")
        $ favores_dados = {"varal_chuva": dict(_favor_registro_novo(), concluido=True, acesso_semana=5, escolhas={"convite": "aceito", "acesso": True}, etapas=dict((e, {"semana": 5 + n}) for n, e in enumerate(etapas)))}
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_favores"
        pause 0.3
        # O convite não é pendência: só aparece com o cartão aberto.
        assert eval (renpy.get_widget("notebook_registros", "favor_agora_varal_chuva") is not None) == (len(etapas) == 1)
        click id "notebook_favor_varal_chuva"
        pause 0.3
        screenshot rw_insp.cap("favor_concluido_" + etapas[-1], maior)
        # Falta o retorno: é a próxima coisa a fazer. Só sobrou a visita extra: é um convite.
        assert eval rw_cel_texto("notebook_registros", "favor_agora_varal_chuva").startswith("Agora: " if len(etapas) == 1 else "Se der vontade: ")

    testcase visita_extra_e_convite_e_nao_pendencia:
        $ rw_celular_preparar("startup", 7)
        $ rw_cel_pessoas("startup")
        $ im_iniciar(7)
        $ favor_aceitar("portfolio")
        $ rw_cel_reg = dict(_favor_registro_novo(), acesso_semana=4, escolhas={"convite": "aceito", "acesso": True}, etapas={e: {"semana": 3} for e in favor_etapas_ids("portfolio") if e != "continuidade"})
        $ rw_cel_linhas = {}
        python:
            for rw_cel_caso, rw_cel_muda in (("andamento", {}), ("concluido", {"concluido": True}), ("feita", {"concluido": True, "etapas": dict(rw_cel_reg["etapas"], continuidade={"semana": 6})})):
                store.favores_dados = {"portfolio": dict(rw_cel_reg, **rw_cel_muda)}
                rw_cel_linhas[rw_cel_caso] = [s for t, s in favores_painel_dados()[0]["etapas"] if t == __(favor_etapa_info(favor_alvo("portfolio:continuidade"))["titulo"])]
        $ print("RODAPE " + repr(rw_cel_linhas))
        assert eval (rw_cel_linhas["andamento"][0].startswith("pendente") and rw_cel_linhas["concluido"] == [] and rw_cel_linhas["feita"] == ["feita na semana 6"])

    testcase relato_da_joice_e_motivo_no_cartao:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 8)
        $ persistent.texto_maior = maior
        $ rw_cel_pessoas("startup")
        $ item_notebook = item_mochila = inventory_enabled = True
        $ joice_encontros = {4: "campus", 5: "campus", 6: "campus"}
        $ favor_aceitar("concurso_joice")
        $ im_iniciar(8)
        $ favores_dados["concurso_joice"] = dict(_favor_registro_novo(), etapas={"preparar": {"semana": 5}, "confirmar": {"semana": 6}})
        assert eval (favor_proxima("concurso_joice")["etapa"] == "relato")
        assert eval any(l["titulo"] == "Receber o relato da Joice" for l in cel_agenda())
        $ favor_aceitar("portfolio")
        $ im_semana_atual = agenda_semana_atual = 7
        $ energia_semana = 0
        assert eval ("energia" in favor_aonde("portfolio")["motivo"])
        $ rw_cel_motivo = favor_aonde("portfolio")["motivo"]
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_favores"
        pause 0.3
        screenshot rw_insp.cap("favor_motivo", maior)
        assert eval (rw_cel_texto("notebook_registros", "favor_motivo_portfolio") == rw_cel_motivo)

    testcase gancho_guarda_a_semana_de_origem:
        parameter caso = [("startup", 3, "grupo_startup"), ("saude", 5, "doutora_2")]
        $ rw_celular_preparar(caso[0], caso[1])
        $ rw_cel_pessoas(caso[0])
        $ momentos_vistos = ["pudim", "aviso", "formula"]
        $ ligacoes = {"vo_s3": "perdida", "rafa_s5": "perdida"}
        # Pela virada de verdade: a agenda da semana seguinte é aberta antes da tela do fim da semana.
        run Call("im_ponto_parada", caso[1])
        advance until screen "agenda_virada"
        click id "agenda_virada_comecar"
        pause until screen "im_parada"
        assert eval (cel_semana() == caso[1] + 1)
        $ rw_cel_msg = conversa_mensagens(caso[2])[-1]
        assert eval (rw_cel_msg["id"] == "fim_semana_%d" % caso[1] and rw_cel_msg["semana"] == caso[1])
        assert eval (chat_quando(rw_cel_msg).startswith("semana %d" % caso[1]))

    testcase linha_do_nome_em_todas_as_semanas:
        parameter rota = ["startup", "saude", "corporativo"]
        $ chosen_job = rota
        python:
            rw_cel_faltas = []
            for agenda_semana_atual in range(1, 9):
                for cid in route_contacts_order():
                    frase = contato_recado(cid)
                    if not frase or len(frase) > 60 or (frase.startswith(im_nome(cid) + " ") and " e " not in frase):
                        rw_cel_faltas.append((agenda_semana_atual, cid, frase))
        assert eval (rw_cel_faltas == [])

    testcase mapa_no_trabalho:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota)
        $ persistent.texto_maior = maior
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_mapa"
        pause until screen "app_mapa"
        pause 0.4
        screenshot rw_insp.cap("mapa_celular_" + rota, maior)
        assert eval ("no trabalho" in rw_cel_texto("app_mapa", "mapa_situacao"))
        $ rw_cel_antes = (game_hour, game_minute, im_local, energia_semana)
        click id "mapa_tela_cheia"
        pause until id "mapa_voltar"
        run Function(renpy.set_focus, "app_mapa", "im_lugar_bandejao")
        keysym "K_RETURN"
        pause 0.4
        screenshot rw_insp.cap("mapa_consulta_" + rota, maior)
        assert eval (rw_cel_texto("app_mapa", "mapa_cartao_quando").startswith("Seu tempo livre"))
        # No trabalho ninguém viaja: nenhum botão de ir.
        assert eval (not any(renpy.get_widget("app_mapa", "mapa_ir_" + p["id"]) for p in im_mapa_dados(rota)["pois"]))
        click id "mapa_voltar"
        pause until id "mapa_tela_cheia"
        assert eval (rw_cel_antes == (game_hour, game_minute, im_local, energia_semana))
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase mapa_leva_no_tempo_livre:
        $ rw_celular_preparar("startup", 3)
        $ item_celular = item_mochila = inventory_enabled = True
        run Jump("rw_celular_livre")
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        $ rw_cel_antes = (im_minutos, im_local)
        # Pelo botão, e não por run ShowMenu: a viagem fecha a mochila no meio do passo, e o executor pularia o seguinte.
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        click id "celular_app_mapa"
        pause until screen "app_mapa"
        assert eval ("livre até" in rw_cel_texto("app_mapa", "mapa_situacao"))
        screenshot rw_insp.cap("mapa_celular_livre", False)
        click id "mapa_tela_cheia"
        pause until id "mapa_voltar"
        run Function(renpy.set_focus, "app_mapa", "im_lugar_orla")
        keysym "K_RETURN"
        pause 0.4
        screenshot rw_insp.cap("mapa_livre", False)
        $ rw_cel_poi = next(s["id"] for s in mapa_estado_celular()["lugares"]["orla"]["salas"] if s["estado"] == "aberto")
        click id ("mapa_ir_" + rw_cel_poi)
        advance until screen "im_interior"
        assert screen "im_interior"
        assert eval (im_local == rw_cel_poi and im_minutos < rw_cel_antes[0] and len(renpy.game.contexts) == 1)
        assert eval (im_escolhendo == renpy.call_stack_depth())
        click id "im_interior_encerrar"
        advance until screen "cenario_endereco"
        keysym "K_RETURN"
        advance until screen "im_resumo"
        click id "im_resumo_continuar"
        advance until "Tempo livre encerrado."
        assert eval (im_escolhendo == 0)

    testcase aviso_de_amizade_se_le_no_foco:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 3)
        $ persistent.texto_maior = maior
        $ im_iniciar(3)
        $ rw_cel_teto, store._im_amizade_teto = _im_amizade_teto, lambda *a: True
        $ rw_cel_op = next(o for o in im_opcoes(3) if o["aviso"] and o["ok"])
        $ im_local = rw_cel_op["poi"]
        run Show("im_interior", semana=3)
        pause until screen "im_interior"
        $ rw_cel_aviso = "im_aviso_%s_%s" % (rw_cel_op["poi"], rw_cel_op["alvo"])
        $ rw_cel_botao = "im_acao_%s_%s_%s" % (rw_cel_op["poi"], rw_cel_op["acao"], rw_cel_op["alvo"])
        # Os fundos são os de nb_botao: claro com foco, escuro sem foco.
        run Function(renpy.set_focus, "im_interior", rw_cel_botao)
        pause 0.3
        assert eval (rw_cel_contraste(renpy.get_widget("im_interior", rw_cel_aviso).style.color, gui.accent_color) >= 4.5)
        run Function(renpy.set_focus, "im_interior", "im_interior_encerrar")
        pause 0.3
        assert eval (rw_cel_contraste(renpy.get_widget("im_interior", rw_cel_aviso).style.color, "#2a333d") >= 4.5)
        move id rw_cel_botao
        pause 0.3
        assert eval (renpy.get_widget("im_interior", rw_cel_botao).style.prefix.startswith(("hover_", "selected_hover_")))
        assert eval (rw_cel_contraste(renpy.get_widget("im_interior", rw_cel_aviso).style.color, gui.accent_color) >= 4.5)
        screenshot rw_insp.cap("aviso_foco", maior)
        $ store._im_amizade_teto = rw_cel_teto
        run Hide("im_interior")

    testcase aonde_ir_do_favor:
        parameter maior = [False, True]
        $ rw_celular_preparar("startup", 3)
        $ persistent.texto_maior = maior
        $ item_notebook = item_mochila = inventory_enabled = True
        $ favor_aceitar("jantar")
        run Jump("rw_celular_livre")
        advance until screen "im_abertura_cartao"
        click id "im_abrir_mapa"
        advance until screen "im_mapa"
        $ rw_cel_antes = (im_minutos, energia_semana, game_hour, game_minute)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_favores"
        pause 0.4
        screenshot rw_insp.cap("favor_cartao", maior)
        assert eval ("semana 4" in favor_aonde("jantar")["quando"])
        run Function(renpy.set_focus, "notebook_registros", "favor_mapa_jantar")
        keysym "K_RETURN"
        pause until screen "mapa_aonde"
        pause 0.3
        screenshot rw_insp.cap("aonde_mapa", maior)
        click id "aonde_voltar"
        pause until not screen "mapa_aonde"
        assert screen "notebook_registros"
        # Olhar não gasta nada.
        assert eval (rw_cel_antes == (im_minutos, energia_semana, game_hour, game_minute))
        run Show("mapa_aonde", favor_id="jantar")
        pause until screen "mapa_aonde"
        click id "aonde_ir"
        advance until screen "im_interior"
        assert eval (im_local == "favor_republica_cozinha" and energia_semana == rw_cel_antes[1])
        assert not screen "notebook_registros"
        assert eval ("preparar" not in favor_estado("jantar")["etapas"])

    testcase aonde_ir_avisa_quando_nao_da:
        $ rw_celular_preparar("startup", 3)
        $ favor_aceitar("jantar")
        # Fora do tempo livre diz quando; com energia zerada ou prazo vencido, diz o motivo.
        assert eval (favor_aonde("jantar")["motivo"].startswith("Seu tempo livre") and not favor_aonde("jantar")["ir"])
        $ im_iniciar(3)
        assert eval (favor_aonde("jantar")["motivo"] == "")
        $ energia_semana = 0
        assert eval (favor_aonde("jantar")["motivo"] and not favor_aonde("jantar")["ir"])
        $ im_semana_atual = agenda_semana_atual = 5
        assert eval (favor_aonde("jantar") is None or favor_aonde("jantar")["etapa"] != "Preparar e dividir a refeição")

    testcase joguinhos_abrem_e_voltam_ao_aparelho:
        $ rw_celular_preparar("startup", 5)
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_joguinhos"
        pause until screen "joguinhos"
        click id "jogos_fechar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase agenda_e_notas:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        $ rw_celular_preparar(rota, 7 if rota == "saude" else 5)
        $ persistent.texto_maior = maior
        $ rw_nota_guardar("O que o Edson não deixou fotografar", "Três servidores no chão.\nUm ventilador de casa.")
        $ favores_aceitos["jantar"] = {"semana": 3}
        # O primeiro passo se perdeu na semana 4: a Agenda não manda voltar à cozinha.
        assert eval (not any("cozinha" in l["titulo"] for l in cel_agenda()))
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_agenda"
        pause until screen "app_agenda"
        pause 0.3
        screenshot rw_insp.cap("agenda_" + rota, maior)
        assert eval any(l["titulo"] == "Tempo livre" for l in cel_agenda())
        click id "agenda_noites"
        pause until screen "agenda_semanal"
        click id "agenda_fechar"
        pause until not screen "agenda_semanal"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        run Function(renpy.set_focus, "celular_inicio", "celular_app_notas")
        click id "celular_app_notas"
        pause until screen "app_notas"
        pause 0.3
        screenshot rw_insp.cap("notas_" + rota, maior)
        assert eval (len(cel_notas()) == (2 if rota == "saude" else 1))
        click id ("nota_1" if rota == "saude" else "nota_0")
        pause until id "nota_corpo"
        screenshot rw_insp.cap("nota_aberta_" + rota, maior)
        click id "celular_voltar"
        pause until id "nota_0"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase lista_de_compras_nas_notas:
        $ rw_celular_preparar("startup", 2)
        $ momentos_vistos = []
        assert eval cel_notas() == []
        $ momentos_vistos = ["lista"]
        assert eval [(n["titulo"], n["corpo"].split("\n"), n["semana"]) for n in cel_notas()] == [("Lista de compras", ["detergente", "esponja", "pão", "café"], 1)]
        # Os mesmos itens do papel preso na geladeira.
        run Show("papel_lista", cafe=True)
        pause 0.1
        assert eval cel_notas()[0]["corpo"].split("\n") == renpy.get_screen("papel_lista").scope["itens"]
        run Hide("papel_lista")
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        click id "celular_app_notas"
        pause until screen "app_notas"
        click id "nota_0"
        pause until id "nota_corpo"
        screenshot rw_insp.cap("nota_compras")
        click id "celular_voltar"
        pause until id "nota_0"
        click id "celular_voltar"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until "Celular guardado."

    testcase fim_da_semana:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter semana = [1, 2, 3, 4, 5, 6, 7]
        $ rw_celular_preparar(rota, semana)
        $ rw_cel_gancho = (rota, semana) in IM_GANCHOS
        $ player_name = "Ana"
        run Call("rw_celular_parada", semana)
        pause until screen "im_parada"
        pause 0.2
        screenshot rw_insp.cap("parada_%s_%d" % (rota, semana), False)
        assert eval (bool(renpy.get_widget("im_parada", "im_parada_imagem")) == rw_cel_gancho)
        # Salvar, sair e o resumo continuam à mão.
        assert eval all(renpy.get_widget("im_parada", i) for i in ("im_parada_continuar", "im_parada_salvar", "im_parada_menu"))
        # A mensagem da imagem também está no Papo, como nova.
        assert eval all(conversa_nao_lidas(g["conversa"]) == 1 for g in [IM_GANCHOS.get((rota, semana), {})] if "de" in g)
        $ persistent.texto_maior = True
        run Function(renpy.restart_interaction)
        pause 0.2
        screenshot rw_insp.cap("parada_%s_%d" % (rota, semana), True)
        click id "im_parada_ver_resumo"
        pause until id "im_parada_numeros"
        screenshot rw_insp.cap("parada_resumo_%s_%d" % (rota, semana), True)
        click id "im_parada_continuar"
        pause until "Parada encerrada."
