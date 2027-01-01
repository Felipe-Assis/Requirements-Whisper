# Frente 2B: a mesa do notebook, o caderno, o Papo e as frases guardadas.
init python in rw_nb2:
    import os
    from store import renpy, config, persistent

    def fala(wid):
        """O que a leitura em voz diz do botão."""
        return renpy.get_widget("notebook_registros", wid, base=True)._tts_all(False)

    def escopo(nome):
        return renpy.get_screen("notebook_registros").scope[nome]

    def tem(wid):
        return renpy.get_widget("notebook_registros", wid) is not None

    def largura(texto):
        """A linha mais larga, na medida da tela do jogo e não na da janela."""
        return texto.get_layout().size[0] / renpy.display.draw.draw_per_virt

    def barra_cabe():
        """O texto da esquerda cabe na altura da barra e termina antes do relógio."""
        def medida(wid, largura=1620):
            return renpy.render(renpy.get_widget("notebook_registros", wid), largura, 64, 0, 0).get_size()
        titulo, sub = medida("notebook_barra"), medida("notebook_progresso", 720)
        direita = medida("notebook_relogio")[0] + 20 + medida("notebook_fechar")[0] + 14
        esquerda = 18 + 50 + 16 + titulo[0] + 16 + sub[0]
        return sub[1] <= 64 and esquerda + 20 <= 1620 - direita

    BOTOES = [m + "_" + t for m in ("painel", "miudo", "byebyefumo", "compasso") for t in ("botao", "principal")] + ["caderno_principal"]

    def contraste_dos_botoes():
        """{estilo: (contraste desligado, contraste ligado, se o fundo é o mesmo)}."""
        def luz(cor):
            v = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in renpy.color.Color(cor).rgb]
            return .2126 * v[0] + .7152 * v[1] + .0722 * v[2] + .05
        def cores(nome, estado):
            fundo, letra = renpy.style.Style(nome), renpy.style.Style(nome + "_text")
            fundo.set_prefix(estado)
            letra.set_prefix(estado)
            fundo = fundo.background
            return renpy.color.Color(getattr(fundo, "color", None) or fundo.child.color).hexcode, renpy.color.Color(letra.color).hexcode
        def contraste(par):
            claro, escuro = sorted(map(luz, par), reverse=True)
            return round(claro / escuro, 2)
        achado = {}
        for nome in BOTOES:
            desligado, ligado = cores(nome, "insensitive_"), cores(nome, "idle_")
            achado[nome] = (contraste(desligado), contraste(ligado), desligado[0] == ligado[0])
        return achado

    def cap(nome):
        """Só captura quando a execução indica a pasta."""
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            renpy.screenshot(os.path.join(pasta, nome + ".png"))

    def cena(nome):
        """Põe a cena na pilha de retornos, como a história faz ao chamá-la."""
        renpy.game.contexts[0].return_stack[:] = [nome]

    def texto(wid):
        """O que está escrito na tela, já com os nomes trocados."""
        return "".join(t for t in renpy.get_widget("notebook_registros", wid).text if isinstance(t, str))

    def botoes(tela):
        """O que a leitura em voz diz de cada botão da tela, na ordem."""
        achados = []
        def olhar(d):
            if isinstance(d, renpy.display.behavior.Button):
                achados.append(d._tts_all(False))
        renpy.get_screen(tela).visit_all(olhar)
        return achados

    def marcas_e_nomes():
        """Fim e início de colunas vizinhas de cada fala, inclusive Guardar e Repetir."""
        pares = []
        for i, h in enumerate(renpy.store._history_list):
            if h.who:
                linha = renpy.get_widget("history", "historico_linha_%d" % i)
                for j, coluna in enumerate(linha.children[:-1]):
                    largura = renpy.render(coluna, 1588, 1000, 0, 0).get_size()[0]
                    pares.append((linha.offsets[j][0] + largura, linha.offsets[j+1][0]))
        return pares

    def lugar_da_conversa():
        """Posição da conversa ao lado da lista do Papo."""
        lista, achado = renpy.get_widget("notebook_registros", "notebook_papo_lista"), []
        def olhar(d):
            if isinstance(d, renpy.display.layout.MultiBox) and len(d.children) > 1 and d.offsets:
                dentro = []
                d.children[0].visit_all(dentro.append)
                if lista in dentro:
                    achado.append((len(d.children), d.offsets[-1][0]))
        renpy.get_screen("notebook_registros").visit_all(olhar)
        return min(achado)[1]

    def textos():
        """Todo texto à vista ou por rolar no notebook."""
        achados = []
        def olhar(d):
            if isinstance(d, renpy.text.text.Text):
                achados.append("".join(t for t in d.text if isinstance(t, str)))
        renpy.get_screen("notebook_registros").visit_all(olhar)
        return achados

    def letras_fora():
        """Textos do notebook que não leem gui.notebook_font."""
        from store import gui
        fora = []
        # O Ren'Py refaz o objeto da fonte a cada começo de jogo: compara o conteúdo, não o objeto.
        conteudo = lambda f: getattr(f, "map", f)
        certa = conteudo(gui.notebook_font)
        def olhar(d):
            if isinstance(d, renpy.text.text.Text) and conteudo(d.style.font) != certa:
                fora.append((d.style.font, str(d.text)[:60]))
        renpy.get_screen("notebook_registros").visit_all(olhar)
        return fora

    def fontes_fora_do_roteiro():
        """Citações de quem ensinou que ninguém diz no roteiro."""
        import re
        from store import CADERNO_FONTES
        falas = []
        for nome in renpy.list_files():
            if nome.startswith("story/") and nome.endswith(".rpy"):
                with renpy.open_file(nome, encoding="utf-8") as f:
                    falas += [l.strip() for l in f]
        return [r for r, (quem, fala, _p) in CADERNO_FONTES.items()
                if not any(l.split(" ", 1)[0] == quem and fala in l for l in falas)]

label rw_nb2_joice:
    $ chosen_job = ""
    $ player_name = "Duda"
    joice "Manda foto do [[caderno] depois, [player_name]."
    return

label rw_nb2_nomes:
    $ player_name = "Duda"
    doutora_2 "Obrigada por vir, [player_name]."
    doutora_2 "Obrigada por vir, gente, e esta segunda fala é comprida o bastante para passar para a outra linha do Histórico sem esbarrar em nada."
    co_supervisora "Esta é a terceira fala."
    return

# Cada botão ligado e desligado, lado a lado.
screen rw_nb2_desligados():
    zorder 130
    modal True
    add "#101820"
    vbox:
        spacing 14
        align (0.5, 0.5)
        for nome in rw_nb2.BOTOES:
            hbox:
                spacing 30
                text nome.replace("_", " ") xsize 460 color "#ffffff" size 26
                textbutton "Enviar" style nome action NullAction()
                textbutton "Enviar" style nome action None

# Aplicativo de mentira, para provar a moldura sem depender das telas das outras frentes.
screen rw_nb2_app(aparelho="celular"):
    zorder 115
    modal True
    use notebook_moldura("Portal", "#2f5d8a", sub="matrícula"):
        text "portal no [aparelho]" id "portal_teste" color "#202d33"

testsuite evo_notebook:
    before testcase:
        python hide:
            renpy._rw_nb2_antes = (_preferences.transitions, persistent.texto_maior)
            _preferences.transitions = 0
            persistent.texto_maior = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ chosen_job = "startup"

    after testcase:
        run Hide("notebook_registros")
        python hide:
            _preferences.transitions, persistent.texto_maior = renpy._rw_nb2_antes
            del renpy._rw_nb2_antes

    testcase aba_ativa_e_dita_na_leitura:
        # D10: antes, a aba aberta só se distinguia pela cor.
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        pause 0.2
        $ rw_nb2_vozes = {a: rw_nb2.fala("notebook_aba_" + a) for a in ("registros", "documentos", "mensagens", "conquistas", "favores")}
        $ print("D10 " + repr(rw_nb2_vozes))
        assert eval rw_nb2_vozes["documentos"] == "Documentos, aba aberta"
        assert eval all("aberta" not in v for a, v in rw_nb2_vozes.items() if a != "documentos")

    testcase mesa_abre_primeiro_e_reabre_onde_estava:
        $ registrar("st_reg_mvp")
        $ registrar("st_reg_elicitacao")
        $ cg_vistas = ["u1"]
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.escopo("aba") == "mesa"
        assert eval rw_nb2.texto("notebook_falta") == "A vaga escolhida é a da GranaGo. Falta se preparar para o primeiro dia."
        assert eval not rw_nb2.tem("notebook_continuar")
        # O exemplo do esboço: na entrevista, antes da primeira pergunta.
        $ rw_nb2.cena("_st_05_entrevista")
        $ renpy.restart_interaction()
        pause 0.2
        assert eval rw_nb2.texto("notebook_falta") == "A Bia vem às duas. Falta escolher a primeira pergunta."
        $ rw_nb2.cap("mesa_bia")
        pause 0.1
        $ aprendizagem = {d: True for d in ("st_d05_episodio", "st_d05_ambiguidade", "st_d05_conflito")}
        $ renpy.restart_interaction()
        pause 0.2
        assert eval rw_nb2.texto("notebook_falta") == "A entrevista está anotada. Falta separar cada pedido por tipo."
        $ rw_nb2.cap("mesa")
        pause 0.1
        click id "notebook_continuar"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "registros" and rw_nb2.escopo("registro_id") == "st_reg_elicitacao"
        assert eval "Égua" in renpy.get_widget("notebook_registros", "notebook_quem_ensinou").text[0]
        $ rw_nb2.cap("registros")
        pause 0.1
        click id "notebook_registro_st_reg_mvp"
        pause 0.2
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.escopo("aba") == "registros" and rw_nb2.escopo("registro_id") == "st_reg_mvp"

    testcase lugar_vai_no_save_e_jogo_novo_comeca_na_mesa:
        $ contato_st_mentora = True
        $ contato_st_qualidade = True
        $ registrar("st_reg_mvp")
        $ renpy.retain_after_load()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_documentos"
        click id "notebook_documento_st_doc_beta"
        pause 0.2
        $ rw_nb2_doc = rw_nb2.escopo("documento_id")
        click id "notebook_fechar"
        pause until not screen "notebook_registros"
        run FileSave("evo-notebook", slot=True, confirm=False)
        pause 0.3
        $ rw_notebook_lugar.clear()
        run FileLoad("evo-notebook", slot=True, confirm=False)
        pause until screen "say"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.escopo("documento_id") == "st_doc_beta"
        assert eval rw_nb2.tem("notebook_documento_corpo")
        run Hide("notebook_registros")
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.escopo("aba") == "mesa"

    testcase papo_e_correio_sao_separados:
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ conversa_entregar("st_mentora", "oi", "st_mentora", "Consegui a entrevista!")
        $ conversa_entregar("st_mentora", "hora", "st_mentora", "Ela sai de Cálculo às duas.", citacao="oi")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval renpy.get_widget("notebook_registros", "notebook_papo_nao_lidas").text[0] == "2"
        assert eval "2" in rw_nb2.fala("notebook_aba_papo")
        click id "notebook_aba_papo"
        pause 0.2
        assert eval conversa_nao_lidas("st_mentora") == 2
        click id "notebook_papo_st_mentora"
        pause 0.3
        assert eval conversa_nao_lidas("st_mentora") == 0
        $ rw_nb2.cap("papo")
        pause 0.1
        $ rw_nb2_assunto = chat_roteiro_assuntos("st_mentora")[0]["id"]
        $ rw_nb2_x = rw_nb2.lugar_da_conversa()
        click id ("notebook_papo_resposta_" + rw_nb2_assunto)
        pause 0.3
        # Enquanto a pessoa digita, a conversa fica no mesmo lugar.
        assert eval chat_roteiro_pendente("st_mentora") and rw_nb2.lugar_da_conversa() == rw_nb2_x
        pause 1.6
        assert eval len(conversa_mensagens("st_mentora")) == 4
        assert screen "notebook_registros"
        click id "notebook_aba_mensagens"
        pause 0.2
        assert eval not rw_nb2.tem("notebook_papo_st_mentora")

    # A conversa que já está na página conta como lida; montar a página na previsão, não.
    testcase papo_reaberto_conta_como_lido:
        $ contato_st_mentora = True
        $ conversa_entregar("st_mentora", "oi", "st_mentora", "Consegui a entrevista!")
        $ rw_notebook_lugar.update(aba="papo")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_papo_st_mentora"
        pause 0.3
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        $ conversa_entregar("st_mentora", "sexta", "st_mentora", "Até segunda!")
        run FileSave("evo-papo", slot=True, confirm=False)
        pause 0.3
        run FileLoad("evo-papo", slot=True, confirm=False)
        pause until screen "say"
        $ renpy.predict_screen("notebook_registros")
        pause 0.6
        assert eval conversa_nao_lidas("st_mentora") == 1
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.5
        assert eval conversa_nao_lidas("st_mentora") == 0 and not rw_nb2.tem("notebook_papo_nao_lidas")
        # Em outra aba, a novidade espera; ao voltar, está à vista.
        click id "notebook_aba_mesa"
        pause 0.2
        $ conversa_entregar("st_mentora", "domingo", "st_mentora", "Achei o caderno da Bia.")
        $ renpy.restart_interaction()
        pause 0.5
        assert eval conversa_nao_lidas("st_mentora") == 1 and rw_nb2.tem("notebook_papo_nao_lidas")
        click id "notebook_aba_papo"
        pause 0.5
        assert eval conversa_nao_lidas("st_mentora") == 0
        # Chegou com a conversa aberta.
        $ conversa_entregar("st_mentora", "segunda", "st_mentora", "Cheguei!")
        $ renpy.restart_interaction()
        pause 0.5
        assert eval conversa_nao_lidas("st_mentora") == 0
        assert screen "notebook_registros"

    testcase balao_segue_a_conversa_da_pagina:
        parameter pagina = ["grupo_startup", "st_mentora"]
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        python:
            for n in range(2):
                conversa_entregar(pagina, "m%d" % n, "st_mentora", "Mensagem %d" % n)
        # O celular ficou na outra conversa.
        $ chat_contato_ativo = "st_mentora" if pagina == "grupo_startup" else "grupo_startup"
        $ rw_notebook_lugar.update(aba="papo", contato_id=pagina)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.4
        # No grupo, o nome aparece uma vez por sequência; na conversa a dois, em cada balão e na lista.
        $ rw_nb2_q = rw_nb2.textos().count(im_nome("st_mentora"))
        $ print("BALAO %s %s" % (pagina, rw_nb2_q))
        $ rw_nb2.cap("papo_outro_aparelho_" + pagina)
        pause 0.1
        assert eval rw_nb2_q == (1 + bool(chat_roteiro_acessivel("st_mentora")) if pagina == "grupo_startup" else 3)
        $ chat_contato_ativo = None

    # A mensagem é a do celular (chat_balao), inclusive nos grupos.
    testcase papo_mostra_foto_e_audio:
        parameter cid = ["st_mentora", "grupo_startup"]
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ conversa_entregar(cid, "audio", "st_mentora", "Cheguei, já abro para você.", audio="audio/local/ambience/joice.ogg")
        $ conversa_entregar(cid, "foto", "st_mentora", "O café da esquina, agora há pouco", foto="images/bg/cafe_esquina_tarde.png")
        assert eval renpy.loadable(conversa_mensagens(cid)[1]["foto"]) and renpy.loadable(conversa_mensagens(cid)[0]["audio"])
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_papo"
        pause 0.2
        click id ("notebook_papo_" + cid)
        pause 0.3
        $ rw_nb2_v = " ".join(rw_nb2.botoes("notebook_registros"))
        assert eval papo_nome(cid) in rw_nb2_v and "Ouvir" in rw_nb2_v
        assert eval rw_nb2.tem("chat_mensagem_1") and rw_nb2.tem("chat_audio_0")
        $ rw_nb2.cap("papo_foto_" + cid)
        pause 0.1

    # No notebook a fala usa a largura da página, e a conversa ocupa o que as respostas deixam livre.
    testcase papo_ocupa_a_pagina:
        parameter maior = [False, True]
        parameter cid = ["st_mentora", "grupo_startup"]
        $ persistent.texto_maior = maior
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ rw_nb2_longa = "Falei com a Bia agora há pouco. Ela topa contar como anota os gastos do dia e traz o caderno dela."
        python:
            for n in range(3):
                conversa_entregar(cid, "longa%d" % n, "st_mentora", rw_nb2_longa)
        $ rw_notebook_lugar.update(aba="papo")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id ("notebook_papo_" + cid)
        pause 0.3
        $ rw_nb2_l = [renpy.get_widget("notebook_registros", w) for w in ("chat_mensagem_0", "notebook_papo_conversa", "notebook_papo_lista")]
        $ print("PAPO %s %s largura %s altura %s de %s" % (cid, maior, rw_nb2.largura(rw_nb2_l[0]), rw_nb2_l[1].height, rw_nb2_l[2].height))
        assert eval rw_nb2.largura(rw_nb2_l[0]) > 510
        # No grupo não há resposta: a conversa vai até o fim da página. Com respostas, ainda fica com a maior parte.
        assert eval (rw_nb2_l[1].height > rw_nb2_l[2].height * (0.96 if cid in CEL_GRUPOS else 0.6))
        $ rw_nb2.cap("papo_largo_%s_%s" % (cid, maior))
        pause 0.1
        run Hide("notebook_registros")
        # No celular, o balão continua na medida de sempre.
        $ chat_abrir(cid)
        run Show("chat_with_backend", char_name="Tainá")
        pause until screen "chat_with_backend"
        pause 0.3
        assert eval (rw_nb2.largura(renpy.get_widget("chat_with_backend", "chat_mensagem_0")) <= (424 if cid in CEL_GRUPOS else 474))
        $ rw_nb2.cap("papo_celular_%s_%s" % (cid, maior))
        pause 0.1
        run Hide("chat_with_backend")
        $ chat_fechar()

    # A foto inteira cabe no balão, deitada ou em pé.
    testcase foto_nao_passa_do_balao:
        parameter foto = ["bg/bandejao_universitario_noite.png", "favores/artefatos/aviso_prova.png"]
        parameter cid = ["st_mentora", "grupo_startup"]
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ conversa_entregar(cid, "foto", "st_mentora", "Olha isto", foto="images/" + foto)
        $ chat_abrir(cid)
        run Show("chat_with_backend", char_name="Tainá")
        pause until screen "chat_with_backend"
        pause 0.3
        $ rw_nb2_f = renpy.render(renpy.get_widget("chat_with_backend", "chat_foto_0"), 1920, 1080, 0, 0).get_size()
        $ print("FOTO %s %s %r" % (cid, foto, rw_nb2_f))
        $ rw_nb2.cap("foto_%s_%s" % (foto.split("/")[-1][:-4], cid))
        pause 0.1
        assert eval 200 <= rw_nb2_f[0] <= 421 and 200 <= rw_nb2_f[1] <= 421
        run Hide("chat_with_backend")
        $ chat_fechar()

    # A foto da câmera do jogo é um registro, e não um arquivo: em pé, também cabe no balão.
    testcase foto_da_camera_cabe_no_balao:
        parameter cid = ["st_mentora", "grupo_startup"]
        $ contato_st_mentora = True
        $ rw_nb2_foto = dict(img=foto_jpeg(renpy.load_surface("images/favores/artefatos/aviso_prova.png")), semana=1, data="semana 1", hora="10:00", lugar="Casa", tags=(), rosto=(), corpo=(), filtro=FOTO_FILTROS[0][0], vertical=True, legenda="Teste", mostrada_a=(), enviada_a=(), detalhe=None)
        $ conversa_entregar(cid, "foto", "user", "Teste", foto=rw_nb2_foto)
        $ rw_notebook_lugar.update(aba="papo")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id ("notebook_papo_" + cid)
        pause 0.3
        $ rw_nb2_f = renpy.render(renpy.get_widget("notebook_registros", "chat_foto_0"), 1920, 1080, 0, 0).get_size()
        $ print("FOTO_CAMERA %s %r" % (cid, rw_nb2_f))
        $ rw_nb2.cap("foto_camera_" + cid)
        pause 0.1
        assert eval 200 <= rw_nb2_f[0] <= 421 and 200 <= rw_nb2_f[1] <= 421

    # No celular, o recado sem resposta divide o lugar com os assuntos; aqui também.
    testcase recado_nao_esconde_os_assuntos:
        $ rw_msg.preparar("startup", 6)
        $ recados_entregar("st_s6_davi")
        $ rw_notebook_lugar.update(aba="papo")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_papo_st_mobile"
        pause 0.3
        $ rw_nb2_assuntos = [a["id"] for a in chat_roteiro_assuntos("st_mobile")]
        assert eval rw_nb2_assuntos and rw_nb2.tem("notebook_papo_resposta_cancelou")
        $ rw_nb2.cap("recado_e_assuntos")
        pause 0.1
        assert eval all(rw_nb2.tem("notebook_papo_resposta_" + a) for a in rw_nb2_assuntos)

    testcase botao_desligado_da_para_ler:
        $ rw_nb2_b = rw_nb2.contraste_dos_botoes()
        $ print("DESLIGADO " + repr(rw_nb2_b))
        assert eval all(desligado >= 4.5 and ligado >= 4.5 for desligado, ligado, _igual in rw_nb2_b.values())
        assert eval not any(igual for _desligado, _ligado, igual in rw_nb2_b.values())
        run Show("rw_nb2_desligados")
        pause until screen "rw_nb2_desligados"
        pause 0.3
        screenshot rw_insp.cap("botoes_desligados", False)
        run Hide("rw_nb2_desligados")

    # Celular e notebook leem o mesmo registro: a novidade vista num aparelho some dos dois.
    testcase novidade_some_dos_dois_aparelhos:
        $ rw_app_apresentar("chegada_startup", "startup", 1)
        $ conversa_entregar("st_mentora", "oi", "st_mentora", "Consegui a entrevista!")
        assert eval {a["app"] for a in cel_avisos()} == {"granago", "papo"}
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.tem("notebook_app_novo_granago") and "tem novidade" in rw_nb2.fala("notebook_app_granago")
        $ rw_nb2.cap("mesa_novidade")
        pause 0.1
        click id "notebook_app_granago"
        pause until screen "app_empresa"
        click id "notebook_voltar"
        pause until screen "notebook_registros"
        assert eval not rw_nb2.tem("notebook_app_novo_granago") and "tem novidade" not in rw_nb2.fala("notebook_app_granago")
        assert eval {a["app"] for a in cel_avisos()} == {"papo"}
        # Lida no celular, a mensagem também não conta mais no notebook.
        $ chat_abrir("st_mentora")
        $ renpy.restart_interaction()
        pause 0.2
        assert eval cel_avisos() == [] and not rw_nb2.tem("notebook_papo_nao_lidas")

    testcase aplicativo_so_aparece_com_tela:
        $ rw_apps_eventos = {"chegada_startup": 1}
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval not rw_nb2.tem("notebook_app_portal")
        $ rw_apps_eventos = {"chegada_startup": 1, "portal_aluno": 1}
        $ renpy.restart_interaction()
        pause 0.2
        assert eval rw_nb2.tem("notebook_app_portal") == renpy.has_screen("app_portal")
        assert eval rw_nb2.tem("notebook_app_granago") == renpy.has_screen("app_empresa")
        if eval renpy.has_screen("app_portal"):
            click id "notebook_app_portal"
            pause until screen "app_portal"
            keysym "K_ESCAPE"
            pause until not screen "app_portal"
        run Function(notebook_app_abrir, "portal_aluno", "rw_nb2_app")
        pause until screen "rw_nb2_app"
        assert eval renpy.get_widget("rw_nb2_app", "portal_teste").text[0] == "portal no notebook"
        $ rw_nb2.cap("moldura")
        pause 0.1
        keysym "K_ESCAPE"
        pause until not screen "rw_nb2_app"
        assert eval renpy.get_screen("notebook_registros") is not None

    # Metade das falas vem do roteiro novo da 1C: antes da junção dela, este caso acusa quais faltam.
    testcase citacoes_saem_do_roteiro:
        assert eval set(CADERNO_FONTES) == {r["id"] for rota in ROUTES for r in route_records(rota)}
        assert eval not rw_nb2.fontes_fora_do_roteiro()

    testcase paginas_nas_tres_rotas_com_texto_maior:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter maior = [False, True]
        python:
            chosen_job = rota
            persistent.texto_maior = maior
            registros = {r["id"] for r in route_records(rota)[:3]}
            cg_vistas = ["u1", "s1", "c1"]
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_aba_mesa"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "mesa"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_mesa%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        click id "notebook_aba_registros"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "registros"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_registros%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        click id "notebook_aba_documentos"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "documentos"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_documentos%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        click id "notebook_aba_mensagens"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "mensagens"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_mensagens%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        click id "notebook_aba_papo"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "papo"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_papo%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        click id "notebook_aba_favores"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "favores"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_favores%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        click id "notebook_aba_conquistas"
        pause 0.2
        assert eval rw_nb2.escopo("aba") == "conquistas"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("%s_conquistas%s" % (rota, "_maior" if maior else ""))
        pause 0.1
        # Nada da barra invade o relógio nem passa da altura dela.
        assert eval rw_nb2.barra_cabe()

    testcase favores_em_quatro_situacoes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        # A semana muda fora do bloco: dentro dele, a mudança só chega à partida no fim.
        $ im_semana_atual = 3
        python:
            for f in ("mostra", "feira", "concurso_joice", "portfolio"):
                favor_iniciar(f)
            for e in favor_etapas_ids("mostra"):
                favor_retornar("mostra", e)
            favor_entregar("mostra", "cartoes_mostra")
            favor_concluir("mostra", "pronto")
            favor_retornar("concurso_joice", favor_etapas_ids("concurso_joice")[0])
            favor_emprestar("feira", "feira_luminaria", "Nair", 6)
            rw_notebook_lugar.update(aba="favores")
        $ im_semana_atual = 5
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval len(favores_painel_dados()) == 4
        $ rw_nb2_s = repr([f["etapas"] + f["objetos"] for f in favores_painel_dados()])
        $ print("FAV " + rw_nb2_s)
        assert eval all(t in rw_nb2_s for t in ("feita na semana 3", "pendente", "Emprestado por Nair", "Seu, recebido na semana 3"))
        assert eval rw_nb2.letras_fora() == []
        # Fechado: quem e em que pé está. Só o favor em andamento diz o próximo passo.
        assert eval rw_nb2.texto("favor_situacao_mostra") == "Helena Duarte, concluído" and rw_nb2.texto("favor_situacao_feira") == "Dona Nair, em andamento"
        assert eval rw_nb2.tem("favor_mapa_feira") and rw_nb2.tem("favor_mapa_concurso_joice") and not rw_nb2.tem("favor_agora_mostra")
        assert eval not any("feita na semana" in t for t in rw_nb2.textos())
        pause 5.0
        $ rw_nb2.cap("quatro_favores_%s" % maior)
        pause 0.1
        # Pelo teclado, o cartão abre com as etapas e os objetos, e fecha de novo.
        run Function(renpy.set_focus, "notebook_registros", "notebook_favor_mostra")
        keysym "K_RETURN"
        pause 0.3
        assert eval "Fechar as etapas" in rw_nb2.fala("notebook_favor_mostra")
        $ rw_nb2_t = " | ".join(rw_nb2.textos())
        assert eval all(t + " · " + s in rw_nb2_t for t, s in favores_painel_dados()[0]["etapas"] + favores_painel_dados()[0]["objetos"])
        assert eval "Aceito · semana 3" in rw_nb2_t and __(FAVORES["mostra"]["resumo"]) in rw_nb2_t
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("favor_aberto_%s" % maior)
        pause 0.1
        keysym "K_RETURN"
        pause 0.3
        assert eval not any("feita na semana" in t for t in rw_nb2.textos())

    testcase etapa_vencida_nao_e_pendencia:
        # Fora do tempo livre, a semana vem da agenda.
        $ im_semana_atual = 0
        $ agenda_semana_atual = 8
        $ joice_conhecida = True
        $ favor_iniciar("concurso_joice")
        $ favor_iniciar("feira")
        $ favores_dados["feira"]["etapas"] = {favor_etapas_ids("feira")[0]: {"semana": 7}}
        $ rw_nb2_s = [s for _t, s in favores_painel_dados()[0]["etapas"]]
        $ print("VENCIDAS " + repr(rw_nb2_s))
        assert eval rw_nb2_s[0].startswith("já passou") and not any(s.startswith("pendente") for s in rw_nb2_s)
        assert eval favores_painel_dados()[0]["situacao"] == "já passou"
        # A última etapa da feira ainda cabe no tempo livre da semana 8.
        assert eval favores_painel_dados()[1]["etapas"][-1][1] == "pendente · semana 8"
        # Depois dele, também passou.
        $ im_blocos = {"startup": {8: {"principal": dict(_im_registro_novo(), concluida=True)}}}
        assert eval favores_painel_dados()[1]["etapas"][-1][1] == "já passou · semana 8"
        assert eval favor_aonde("feira") is None

    testcase semana_um_vai_ate_o_fim:
        parameter rota = ["startup", "saude", "corporativo"]
        $ chosen_job = rota
        $ agenda_semana_atual, im_semana_atual, im_noites_inicio = 1, 0, {}
        # O tempo livre da sexta acabou; a última cena da semana ainda não.
        $ im_feitas = {rota: {1: {"concluida": True}}}
        assert eval agenda_semana_visivel() == 1
        $ agenda_preparar_semana(2)
        assert eval agenda_semana_visivel() == 2

    testcase agenda_abre_dentro_do_notebook:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 0
        $ agenda_preparar_semana(3)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_agenda"
        pause 0.3
        assert not screen "agenda_semanal"
        assert eval rw_nb2.escopo("aba") == "agenda" and rw_nb2.tem("notebook_aba_mesa")
        assert eval "aba aberta" in rw_nb2.fala("notebook_agenda")
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("agenda_livre_%s" % maior)
        pause 0.1
        run Function(renpy.set_focus, "notebook_registros", "agenda_grupo_terca")
        keysym "K_RETURN"
        pause 0.3
        click id "agenda_aula_quinta"
        pause 0.3
        assert eval agenda_estado(3)["reservas"] == {"terca": "grupo", "quinta": "aula"}
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("agenda_reservada_%s" % maior)
        pause 0.1
        click id "agenda_liberar_terca"
        click id "notebook_agenda_proxima"
        pause 0.3
        assert eval agenda_estado(3)["reservas"] == {"quinta": "aula"} and "Agenda · semana 4" in rw_nb2.textos()
        click id "notebook_aba_mesa"
        pause 0.3
        assert eval rw_nb2.escopo("aba") == "mesa"
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        # Por outro caminho, a tela é a de sempre.
        run Show("agenda_semanal", semana=3, voltar="Voltar ao celular")
        pause until screen "agenda_semanal"
        pause 0.3
        $ rw_nb2.cap("agenda_celular_%s" % maior)
        pause 0.1
        click id "agenda_fechar"
        pause until not screen "agenda_semanal"

    # Na primeira semana, as noites ainda vão começar, em qualquer semana consultada.
    testcase agenda_da_primeira_semana_diz_quando_comeca:
        parameter rota = ["startup", "saude", "corporativo"]
        $ chosen_job = rota
        $ agenda_semana_atual, im_semana_atual, im_noites_inicio, im_feitas = 1, 0, {}, {}
        $ rw_nb2_p = 3 if rota == "saude" else 2
        $ rw_notebook_lugar.update(aba="agenda")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.2
        $ rw_nb2.cap("agenda_semana1_" + rota)
        pause 0.1
        $ rw_nb2_t = " ".join(rw_nb2.textos())
        assert eval "começam na semana %d," % rw_nb2_p in rw_nb2_t and "para trás" not in rw_nb2_t
        python:
            for n in range(2, 9):
                rw_nb2_t = agenda_motivo_semana(n) + agenda_proxima_oportunidade(n)
                assert "para trás" not in rw_nb2_t and "já começou" not in rw_nb2_t, (n, rw_nb2_t)
        # A virada confirma o que foi dito.
        $ agenda_preparar_semana(2)
        assert eval next(n for n in range(1, 9) if agenda_noite_disponivel(n, "terca")) == rw_nb2_p

    # Salvo e carregado com a página aberta, e reaberto depois.
    testcase agenda_reabre_na_semana_consultada:
        $ im_semana_atual = 0
        $ agenda_preparar_semana(3)
        $ rw_notebook_lugar.update(aba="agenda")
        $ renpy.retain_after_load()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_agenda_proxima"
        pause 0.3
        assert eval "Agenda · semana 4" in rw_nb2.textos()
        run FileSave("evo-agenda", slot=True, confirm=False)
        pause 0.3
        $ rw_notebook_lugar.clear()
        # Carregar volta à fala e fecha o notebook; a página fica guardada.
        run FileLoad("evo-agenda", slot=True, confirm=False)
        pause until screen "say"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.3
        assert eval "Agenda · semana 4" in rw_nb2.textos()
        click id "notebook_aba_mesa"
        click id "notebook_agenda"
        pause 0.3
        assert eval "Agenda · semana 4" in rw_nb2.textos()
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.2
        assert eval "Agenda · semana 4" in rw_nb2.textos()
        run Hide("notebook_registros")
        # A história andou: a Agenda volta a abrir na semana de agora.
        $ agenda_preparar_semana(5)
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.2
        assert eval "Agenda · semana 5" in rw_nb2.textos()

    testcase favor_reabre_aberto:
        $ im_semana_atual = 0
        $ agenda_preparar_semana(3)
        $ favor_iniciar("mostra")
        $ favor_iniciar("feira")
        $ rw_notebook_lugar.update(aba="favores")
        $ renpy.retain_after_load()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "notebook_favor_feira"
        pause 0.3
        run FileSave("evo-favor", slot=True, confirm=False)
        pause 0.3
        $ rw_notebook_lugar.clear()
        run FileLoad("evo-favor", slot=True, confirm=False)
        pause until screen "say"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.3
        assert eval "Fechar as etapas" in rw_nb2.fala("notebook_favor_feira") and "Ver as etapas" in rw_nb2.fala("notebook_favor_mostra")
        keysym "K_ESCAPE"
        pause until not screen "notebook_registros"
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.2
        assert eval "Fechar as etapas" in rw_nb2.fala("notebook_favor_feira")
        # Fechado também fica fechado.
        click id "notebook_favor_feira"
        pause 0.2
        run Hide("notebook_registros")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        pause 0.2
        assert eval "Ver as etapas" in rw_nb2.fala("notebook_favor_feira")

    testcase demo_day_so_passa_depois_da_bia:
        $ rw_nb2.cena("_st_18_lancamento")
        $ aprendizagem = {"st_d18_rollout": True}
        assert eval "Falta o demo day" in caderno_continuar()["texto"]
        # Vinícius mostrou os números; Bia ainda vai falar.
        $ st_metricas_apresentadas = True
        assert eval "Falta o demo day" in caderno_continuar()["texto"]
        # O projetor se apagou.
        $ _st_status = "consistente"
        assert eval "O demo day passou" in caderno_continuar()["texto"]

    # Sem a pista do Jorge, a exceção vem do teste que falha na cena, antes da bancada.
    testcase excecao_de_manaus_vem_do_teste:
        $ chosen_job = "corporativo"
        run Jump("co_16_codificacao")
        advance until screen "choice"
        click "Testo o que existe e mudo a regra."
        advance until "Segundo: a data de fechamento da rotina"
        assert eval caderno_excecao("co_reg_legado") == {}
        # A exceção cita as 73 horas, que só aparecem na fala seguinte à do teste que falha.
        advance until "O teste falha."
        assert eval caderno_excecao("co_reg_legado") == {}
        advance until "No relatório das filiais do Norte"
        pause 0.3
        assert eval caderno_excecao("co_reg_legado").get("contato") == "co_dev"
        assert eval not getattr(store, "co_av_mudanca", None)

    testcase excecao_so_aparece_depois_de_encontrada:
        $ registrar("st_reg_criterio")
        $ registrar("st_reg_mvp")
        $ rw_notebook_lugar.update(aba="registros", registro_id="st_reg_criterio")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval renpy.get_widget("notebook_registros", "notebook_excecao").text[0] == __("Ainda não sei.")
        $ rw_nb2.cap("excecao_antes")
        pause 0.1
        $ registrar("st_reg_mudanca")
        pause 0.2
        assert eval "almoço" in renpy.get_widget("notebook_registros", "notebook_excecao").text[0]
        $ rw_nb2.cap("excecao_depois")
        pause 0.1
        click id "notebook_registro_st_reg_mvp"
        pause 0.2
        assert eval not rw_nb2.tem("notebook_excecao")

    testcase sem_nada_pendente_vale_o_generico:
        $ rw_nb2.cena("_cena_sem_texto")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.texto("notebook_falta") == __("Retomar o trabalho com a equipe.")
        assert eval not rw_nb2.tem("notebook_continuar")

    testcase bilhete_nasce_do_que_aconteceu:
        parameter rota = ["startup", "saude", "corporativo"]
        $ chosen_job = rota
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval not rw_nb2.tem("notebook_bilhete")
        $ agenda_semana_atual = 2
        $ registros = {route_records(rota)[0]["id"]}
        $ renpy.restart_interaction()
        pause 0.2
        assert eval rw_nb2.tem("notebook_bilhete")
        $ rw_nb2.cap("bilhete_" + rota)
        pause 0.1

    testcase prazo_da_lei_so_para_quem_ouviu:
        $ registrar("st_reg_lgpd")
        $ aprendizagem = {"st_d17_exclusao": True}
        assert eval "seis meses" not in caderno_excecao("st_reg_lgpd")["texto"]
        $ aprendizagem = {"st_d17_exclusao": False}
        assert eval "seis meses" in caderno_excecao("st_reg_lgpd")["texto"]

    testcase excecao_do_legado_diz_quem_contou:
        assert eval caderno_excecao("co_reg_legado") == {}
        # O teste do fuso já aconteceu na história; na bancada, a pessoa não repetiu o fechamento antigo.
        $ co_av_mudanca = "qualquer"
        assert eval not co_farol_reproduzido
        assert eval caderno_excecao("co_reg_legado")["contato"] == "co_dev"
        $ pistas = {"co_p_norte"}
        assert eval caderno_excecao("co_reg_legado")["contato"] == "co_legado"
        assert eval all(quem in AMIGOS_DATA for _c, _t, quem, _s in CADERNO_EXCECOES.values())

    testcase licao_so_de_semana_encerrada:
        parameter rota = ["startup", "saude", "corporativo"]
        $ chosen_job = rota
        $ registros = {r["id"] for r in route_records(rota)[:3]}
        assert eval [len(s) for s in CADERNO_SEMANAS[chosen_job]] == [3] * 8
        $ agenda_semana_atual = 1
        assert eval caderno_semanas() == []
        $ agenda_semana_atual = 3
        assert eval caderno_semanas() == [2, 1]
        $ rw_notebook_lugar.update(aba="registros", pagina="semanas")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        assert eval rw_nb2.tem("notebook_semana_2") and rw_nb2.tem("notebook_semana_1") and not rw_nb2.tem("notebook_semana_3")
        assert eval "aberta" in rw_nb2.fala("notebook_pagina_semanas")
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("semanas_" + rota)
        pause 0.1
        click id "notebook_pagina_palavras"
        pause 0.2
        assert eval rw_nb2.escopo("pagina") == "palavras"
        assert eval rw_nb2.letras_fora() == []

    testcase frases_guardadas_com_nota:
        run Jump("st_05_entrevista")
        pause 0.3
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        $ rw_nb2_h = next(h for h in reversed(_history_list) if h.who)
        assert eval rw_nb2_h.rw_fala
        $ livro_guardar(rw_nb2_h)
        pause 0.2
        assert eval livro_indice(rw_nb2_h) == 0
        $ livro_abrir_no_notebook()
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        click id "livro_anotar_0"
        pause until screen "livro_nota"
        # O N entra no texto em vez de fechar o notebook.
        type "nada [de] novo"
        pause 0.2
        assert screen "notebook_registros"
        click id "livro_nota_guardar"
        pause 0.2
        assert eval rw_falas_marcadas[0]["nota"] == "nada [de] novo"
        assert eval rw_nb2.letras_fora() == []
        $ rw_nb2.cap("frases")
        pause 0.1
        run Hide("notebook_registros")
        # Voltar no texto não apaga; salvar, carregar e jogo novo se comportam como esperado.
        run Rollback()
        pause 0.3
        assert eval len(rw_falas_marcadas) == 1
        run FileSave("evo-frases", slot=True, confirm=False)
        pause 0.3
        $ rw_falas_marcadas.clear()
        run FileLoad("evo-frases", slot=True, confirm=False)
        pause until screen "say"
        assert eval len(rw_falas_marcadas) == 1
        run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        assert eval rw_falas_marcadas == []

    # A mensagem da Joice chega antes da escolha da vaga.
    testcase frase_de_antes_da_vaga_aparece:
        run Jump("rw_nb2_joice")
        pause until "Manda foto"
        run ShowMenu("history")
        pause until screen "history"
        click "Guardar"
        pause 0.3
        click id "historico_frases"
        pause until screen "notebook_registros"
        assert eval not notebook_projeto_escolhido()
        assert eval "Manda foto do [caderno] depois, Duda" in rw_nb2.texto("livro_frase_0")
        $ rw_nb2.cap("frases_sem_vaga")
        pause 0.1

    # O nome de quem joga entra na fala, no Histórico e na frase guardada. Sem nome, é só a partida de teste.
    testcase frase_leva_o_nome_de_quem_joga:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_nb2_nomes")
        pause until "Obrigada por vir, Duda"
        advance
        pause until "comprida o bastante"
        advance
        pause until "terceira fala"
        run ShowMenu("history")
        pause until screen "history"
        $ rw_nb2.cap("historico_nomes_%s" % maior)
        pause 0.1
        $ rw_nb2_vozes = [v for v in rw_nb2.botoes("history") if v.startswith("Guardar")]
        $ print("HIST " + repr(rw_nb2_vozes) + repr(rw_nb2.marcas_e_nomes()))
        assert eval len(set(rw_nb2_vozes)) == len(rw_nb2_vozes) >= 3
        assert eval any("Dra. Nathalia" in v and "Obrigada por vir, Duda" in v for v in rw_nb2_vozes)
        assert eval len(rw_nb2.marcas_e_nomes()) >= 6 and all(fim <= inicio for fim, inicio in rw_nb2.marcas_e_nomes())
        # A fala curta e a comprida deixam os botões na mesma coluna à direita.
        $ rw_nb2_marcas = [renpy.get_widget("history", "historico_linha_%d" % i).offsets[2][0] for i, h in enumerate(_history_list) if h.who]
        assert eval min(rw_nb2_marcas) >= 1100 and max(rw_nb2_marcas) - min(rw_nb2_marcas) <= 1
        $ livro_guardar(next(h for h in _history_list if h.what.startswith("Obrigada por vir")))
        pause 0.2
        assert eval rw_falas_marcadas[0]["texto"] == "Obrigada por vir, Duda."
        $ rw_nb2.cap("historico_guardada_%s" % maior)
        pause 0.1

    # O primeiro lote guardava a frase sem o idioma.
    testcase frase_guardada_sem_idioma:
        $ rw_nb2_e = renpy.character.HistoryEntry()
        $ rw_nb2_e.who, rw_nb2_e.what, rw_nb2_e.rw_fala, rw_nb2_e.rw_idioma = "Bia", "Oi de novo", "fala_1", None
        $ rw_falas_marcadas.append(dict(fala="fala_1", quem="Bia", texto="Oi", semana=1, assunto=None, nota=""))
        assert eval livro_indice(rw_nb2_e) is None
        $ rw_nb2_e.what = "Oi"
        assert eval livro_indice(rw_nb2_e) == 0
        $ rw_falas_marcadas.clear()

    testcase mesma_fala_em_outro_idioma_e_a_mesma_marca:
        python:
            rw_nb2_h = renpy.character.HistoryEntry()
            rw_nb2_h.who, rw_nb2_h.what, rw_nb2_h.rw_fala, rw_nb2_h.rw_semana, rw_nb2_h.rw_idioma = "Bia", "Oi, gente!", "st_x_1", 2, None
            livro_guardar(rw_nb2_h)
            rw_nb2_h.what, rw_nb2_h.rw_idioma = "Hi, everyone!", "english"
        assert eval livro_indice(rw_nb2_h) == 0
        # No mesmo idioma, a mesma linha com outro valor é outra fala.
        $ rw_nb2_h.what, rw_nb2_h.rw_idioma = "Oi, turma!", None
        assert eval livro_indice(rw_nb2_h) is None

    testcase historico_guarda_e_abre_as_frases:
        parameter maior = [False, True]
        run Jump("st_05_entrevista")
        pause 0.3
        $ persistent.texto_maior = maior
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        advance
        pause 0.2
        run ShowMenu("history")
        pause until screen "history"
        $ rw_nb2_lista = renpy.get_widget("history", "historico_lista").yadjustment
        assert eval rw_nb2_lista.value == rw_nb2_lista.range
        click "Guardar"
        pause 0.3
        assert eval len(rw_falas_marcadas) == 1
        $ rw_nb2.cap("historico_%s" % maior)
        pause 0.1
        click id "historico_frases"
        pause until screen "notebook_registros"
        assert eval rw_nb2.escopo("pagina") == "frases"
        $ rw_nb2.cap("historico_frases_%s" % maior)
        pause 0.1
        keysym "K_ESCAPE"
        pause until screen "say"

    testcase revisitar_bancada_ao_alcance_nos_dois_tamanhos:
        parameter maior = [False, True]
        parameter entrada = ["mouse", "teclado"]
        $ persistent.texto_maior = maior
        $ contato_st_mentora = True
        $ contato_st_qualidade = True
        $ st_gastos_iniciar()
        $ st_gastos_ensaiar()
        $ rw_notebook_lugar.update(aba="documentos", documento_id="st_doc_oficina_gastos")
        run Show("notebook_registros")
        pause until screen "notebook_registros"
        $ rw_nb2.cap("bancada_%s" % maior)
        pause 0.1
        if eval entrada == "mouse":
            click id "notebook_revisitar_bancada"
        else:
            run Function(renpy.set_focus, "notebook_registros", "notebook_documento_voltar")
            pause 0.1
            keysym "K_RIGHT"
            pause 0.1
            keysym "K_RETURN"
        pause until screen "st_gastos_tela"
        run Hide("st_gastos_tela")
