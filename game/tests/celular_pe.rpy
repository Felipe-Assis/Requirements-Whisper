# Smartphone do jogo em pé: qual tela a página pode ampliar, e a prova de que nada fica fora da faixa.
# O tamanho do canvas e o toque são da página (tools/web_celular_pe.js) e se provam no navegador.
init python:
    def rw_pe_fora():
        """Textos e botões da tela da frente que passam da faixa do aparelho."""
        from renpy.text.text import Text
        estado = celular_pe_estado()
        meio = (estado["centro"] or .5) * config.screen_width
        esq, dir = meio - 323, meio + 323
        telas = [renpy.get_screen(t, layer="screens") for t in renpy.get_showing_tags("screens", sort=True)]
        frente = next(t for t in reversed(telas) if t and t.modal)
        fora = set()

        def le(d):
            return "".join(str(t) for t in d.text) if isinstance(d, Text) else ""

        def anda(r, x, dentro):
            donos = r.render_of or []
            dentro = dentro or any(d is frente for d in donos)
            if dentro and (x < esq - 1 or x + r.width > dir + 1):
                fora.update(le(d) for d in donos if le(d).strip())
            # Mapa e lista recortados dentro do aparelho: o que passa do recorte não aparece mesmo.
            if r.xclipping and x >= esq - 1 and x + r.width <= dir + 1:
                return
            for filho in r.children:
                if hasattr(filho[0], "children"):
                    anda(filho[0], x + filho[1], dentro)

        anda(renpy.display.interface.surftree, 0, False)
        for f in renpy.display.focus.focus_list:
            # Foco sem retângulo é o da tela inteira, como a fala que avança com um toque.
            if f.x is not None and f.screen is frente and (f.x < esq - 1 or f.x + f.w > dir + 1):
                escrito = []
                f.widget.visit_all(lambda d: escrito.append(le(d)))
                fora.add("botão " + "".join(escrito))
        return sorted(fora)

    def rw_pe_altura():
        return renpy.render(renpy.get_widget("preferences", "pref_conteudo"), 1664, 3000, 0, 0).height

    def rw_pe_pedido(tela):
        """Argumentos com que o jogo abre cada tela."""
        quem = route_contacts_order()[0]
        if tela == "chat_with_backend":
            store.amigo_selecionado = quem
            chat_abrir(quem)
            return (), dict(char_name=papo_nome(quem), char_image=AMIGOS_DATA[quem]["portrait"])
        if tela == "ligacao_tocando":
            return ("sonia_s7",), {}
        if tela in ("bastao_conversa", "curta_conversa"):
            conversa_entregar(quem, "pe", quem, "Você viu o recado que ficou colado na mesa?")
            return (quem,), {}
        if tela == "curta_mandar":
            store.curta_cg_mandar, store.curta_para = "u1", None
            return (["u1", "u2"],), {}
        if tela in ("contacts_screen", "celular_inicio"):
            return (), {}
        return (), dict(aparelho="celular")

    def rw_pe_abrir(tela):
        args, kwargs = rw_pe_pedido(tela)
        if tela != "celular_inicio":
            renpy.show_screen(tela, *args, **kwargs)
        renpy.restart_interaction()

    def rw_pe_olhar():
        """Como celular_pe_avisar: pergunta antes de a tela ser montada."""
        telas = [renpy.get_screen(t, layer="screens") for t in renpy.get_showing_tags("screens", sort=True)]
        frente = next((t for t in reversed(telas) if t and t.modal), None)
        rw_pe_vistos.append((frente.screen_name[0] if frente else None, celular_pe_estado()["centro"]))

    def rw_pe_falha(em_desenvolvimento):
        """O que chega à página quando o cálculo do estado falha, ou o nome do erro que apareceu."""
        import json
        antes = (store.celular_pe_onde, config.developer, sys.modules.get("emscripten"))
        pagina = rw_celular_falso()
        try:
            store.celular_pe_onde = lambda: {}["lid"]
            config.developer = em_desenvolvimento
            renpy.session["celular_pe"] = None
            celular_pe_avisar()
            mandou = json.loads(pagina.enviado[-1].split("celularPe(", 1)[1][:-1])
            return mandou["centro"], mandou["guardar"]
        except KeyError as erro:
            return type(erro).__name__
        finally:
            store.celular_pe_onde, config.developer, modulo = antes
            renpy.session["celular_pe"] = None
            if modulo is None:
                del sys.modules["emscripten"]
            else:
                sys.modules["emscripten"] = modulo

# Um aplicativo dentro de outra tela: a da frente é quem o usa, e ela não está na lista.
screen rw_pe_usa(tela, args, kwargs):
    modal True
    zorder 300
    use expression tela pass (*args, **kwargs)

label rw_pe_chama(tela, args, kwargs):
    call screen expression tela pass (*args, **kwargs)
    return

testsuite celular_pe:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            _preferences.text_cps = 0
            persistent.texto_maior = False
            persistent.rw_celular_pe = "auto"
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior = False
        $ persistent.rw_celular_pe = "auto"

    testcase tudo_dentro_da_faixa:
        parameter tela = ["celular_inicio", "contacts_screen", "chat_with_backend", "ligacao_tocando", "app_agenda", "app_contas", "app_contatos", "app_copa", "app_fotos", "app_joice", "app_mapa", "app_notas", "app_papo", "app_portal", "app_tocador", "app_vagas", "app_wiki", "bastao_conversa", "curta_mandar", "curta_conversa"]
        parameter maior = [False, True]
        $ rw_celular_preparar("startup")
        $ rw_cel_pessoas("startup")
        $ persistent.texto_maior = maior
        run Jump("rw_celular_cena")
        advance until screen "celular_inicio"
        $ rw_pe_abrir(tela)
        pause until screen tela
        pause 0.4
        screenshot rw_insp.cap("pe_" + tela, maior)
        assert eval (celular_pe_estado()["centro"] == 0.5)
        # Na tela inicial, o botão de guardar fica ao lado: é ele que a página mostra embaixo.
        assert eval (rw_pe_fora() == ([] if tela != "celular_inicio" else ["Guardar o celular", "botão Guardar o celular"]))
        assert eval ((celular_pe_estado()["guardar"] is not None) == (tela == "celular_inicio"))

    # O motor lê os parâmetros antes dos defines: as listas ficam escritas, e esta conta avisa se faltar tela.
    testcase lista_completa:
        assert eval (len(CELULAR_PE_TELAS) == 20 and all(renpy.has_screen(t) for t in CELULAR_PE_TELAS))

    testcase com_coisa_ao_lado_fica_inteira:
        parameter rota = ["startup", "saude", "corporativo"]
        $ rw_celular_preparar(rota)
        $ rw_cel_pessoas(rota)
        run Jump("rw_celular_cena")
        assert eval (celular_pe_estado()["centro"] is None)
        advance until screen "celular_inicio"
        # Uma folha por cima do aparelho continua dentro dele; o botão de guardar sai de cena.
        click id "celular_avisos"
        pause 0.2
        assert eval (celular_pe_estado()["centro"] == 0.5 and celular_pe_estado()["guardar"] is None)
        click id "celular_folha_fechar"
        # A arrumação leva o aparelho para a esquerda e põe o painel à direita.
        click id "celular_arrumar"
        pause 0.2
        assert eval (celular_pe_estado()["centro"] is None)
        click id "celular_concluir"
        pause 0.2
        assert eval (celular_pe_estado()["centro"] == 0.5)
        # Aplicativo da empresa: o que experimentar de um lado, quem mexeu do outro.
        $ renpy.show_screen("app_empresa", aparelho="celular")
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (celular_pe_estado()["centro"] is None and rw_pe_fora() != [])
        $ renpy.hide_screen("app_empresa")
        $ renpy.restart_interaction()
        $ renpy.show_screen("app_mapa", aparelho="celular")
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (celular_pe_estado()["centro"] == 0.5)
        click id "mapa_tela_cheia"
        pause 0.3
        assert eval (celular_pe_estado()["centro"] is None)
        $ renpy.hide_screen("app_mapa")
        $ renpy.restart_interaction()
        # Quase toda ligação tem um recado ao lado do aparelho.
        $ renpy.show_screen("ligacao_tocando", lid="edson_s7")
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (celular_pe_estado()["centro"] is None and rw_pe_fora() != [])
        $ renpy.hide_screen("ligacao_tocando")
        $ renpy.restart_interaction()
        # Pergunta por cima do aparelho ocupa a largura toda.
        $ renpy.show_screen("confirm", message="Sair?", yes_action=NullAction(), no_action=Hide("confirm"))
        $ renpy.restart_interaction()
        pause 0.3
        assert eval (celular_pe_estado()["centro"] is None)
        $ renpy.hide_screen("confirm")
        $ renpy.restart_interaction()
        pause 0.2
        assert eval (celular_pe_estado()["centro"] == 0.5)
        # É o que o botão da página faz.
        $ renpy.queue_event("celular_guardar")
        pause until "Celular guardado."
        assert eval (celular_pe_estado()["centro"] is None and cel_novidades() == [])

    testcase ja_sabe_na_primeira_interacao:
        # O aviso à página sai antes de a tela receber os parâmetros, como numa ligação que chega.
        parameter tela = ["celular_inicio", "contacts_screen", "chat_with_backend", "ligacao_tocando", "app_agenda", "app_contas", "app_contatos", "app_copa", "app_fotos", "app_joice", "app_mapa", "app_notas", "app_papo", "app_portal", "app_tocador", "app_vagas", "app_wiki", "bastao_conversa", "curta_mandar", "curta_conversa"]
        parameter jeito = ["show", "call"]
        $ rw_pe_vistos = []
        $ rw_pe_args, rw_pe_kwargs = rw_pe_pedido(tela)
        $ config.interact_callbacks.append(rw_pe_olhar)
        if eval (jeito == "show"):
            $ renpy.show_screen(tela, *rw_pe_args, **rw_pe_kwargs)
            $ renpy.restart_interaction()
        else:
            run Call("rw_pe_chama", tela, rw_pe_args, rw_pe_kwargs)
        pause 0.3
        $ config.interact_callbacks.remove(rw_pe_olhar)
        assert eval next(c for nome, c in rw_pe_vistos if nome == tela) == 0.5

    testcase ja_sabe_que_fica_inteira:
        parameter caso = [("ligacao_tocando", ("edson_s7",), {}), ("app_vagas", (), {"aparelho": "notebook"})]
        parameter jeito = ["show", "call", "use"]
        $ rw_pe_vistos = []
        $ config.interact_callbacks.append(rw_pe_olhar)
        if eval (jeito == "show"):
            $ renpy.show_screen(caso[0], *caso[1], **caso[2])
            $ renpy.restart_interaction()
        elif eval (jeito == "use"):
            $ renpy.show_screen("rw_pe_usa", *caso)
            $ renpy.restart_interaction()
        else:
            run Call("rw_pe_chama", *caso)
        pause 0.3
        $ config.interact_callbacks.remove(rw_pe_olhar)
        assert eval next(c for nome, c in rw_pe_vistos if nome in (caso[0], "rw_pe_usa")) is None

    testcase dentro_de_outra_tela_fica_inteira:
        parameter tela = ["contacts_screen", "chat_with_backend", "ligacao_tocando", "app_agenda", "app_contas", "app_contatos", "app_copa", "app_fotos", "app_joice", "app_mapa", "app_notas", "app_papo", "app_portal", "app_tocador", "app_vagas", "app_wiki", "bastao_conversa", "curta_mandar", "curta_conversa"]
        $ rw_pe_vistos = []
        $ rw_pe_args, rw_pe_kwargs = rw_pe_pedido(tela)
        $ config.interact_callbacks.append(rw_pe_olhar)
        $ renpy.show_screen("rw_pe_usa", tela, rw_pe_args, rw_pe_kwargs)
        $ renpy.restart_interaction()
        pause 0.3
        $ config.interact_callbacks.remove(rw_pe_olhar)
        assert eval next(c for nome, c in rw_pe_vistos if nome == "rw_pe_usa") is None

    testcase erro_nao_derruba_a_partida:
        # No pacote publicado, o aviso que falha pede a tela inteira. Em desenvolvimento, o erro aparece.
        assert eval rw_pe_falha(False) == (None, None)
        assert eval rw_pe_falha(True) == "KeyError"

    testcase preferencia:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        # No computador a linha não existe.
        run ShowMenu("preferences", pagina="imagem")
        pause until screen "preferences"
        assert eval celular_pe_tem() or not renpy.get_widget("preferences", "pref_celular_pe_auto")
        $ rw_pe_tem = celular_pe_tem
        $ celular_pe_tem = lambda: True
        $ renpy.restart_interaction()
        pause until id "pref_celular_pe_auto"
        pause 0.3
        screenshot rw_insp.cap("pe_preferencias", maior)
        # A linha a mais não pode empurrar a última para cima do rodapé, nos dois idiomas.
        assert eval rw_pe_altura() <= 700
        $ renpy.change_language("english")
        pause 0.3
        screenshot rw_insp.cap("pe_preferencias_en", maior)
        assert eval rw_pe_altura() <= 700
        $ renpy.change_language(None)
        pause 0.3
        assert eval (persistent.rw_celular_pe == "auto" and celular_pe_estado()["modo"] == "auto")
        click id "pref_celular_pe_pedir"
        pause 0.2
        assert eval (persistent.rw_celular_pe == "pedir" and celular_pe_estado()["modo"] == "pedir")
        click id "pref_celular_pe_nao"
        pause 0.2
        assert eval (celular_pe_estado()["modo"] == "nao")
        click id "pref_celular_pe_auto"
        pause 0.2
        assert eval (persistent.rw_celular_pe == "auto")
        $ celular_pe_tem = rw_pe_tem
        # O motor de testes não consegue encerrar com um menu aberto: gira para sempre.
        keysym "K_ESCAPE"
        pause until not screen "preferences"
