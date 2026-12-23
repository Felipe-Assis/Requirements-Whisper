# notebook_screen.rpy
# -------------------------------
# NOTEBOOK: registros, documentos, mensagens e lembranças da partida
# -------------------------------
# Aberto pelo tile "notebook" da Mochila. Lista os registros da rota com o
# estado escrito ("registrado" / "pendente"), não só pela cor. Dados e
# registrar() em logic/learning.rpy; textos em ROUTES[rota]["records"].
# Conquistas e Favores são consultas: abrir a aba não concede nem aceita nada.
#
# A Mochila abre por ShowMenu (contexto de menu): ali, fechar = Return(), que
# encerra o menu. Fora dele (Show direto, testes), fechar = Hide.

# Estilos nb_*: painel das telas de mecânica (notebook, atividades, resumo do
# epílogo, Mochila, contatos e chat). Fundo opaco atrás de todo texto; o
# estado de botões e marcas vem escrito no texto, não só na cor.
style nb_painel is frame:
    background Solid("#101820")
    padding (48, 40)

style nb_titulo is text:
    color gui.accent_color
    size 44
    bold True

style nb_texto is text:
    color "#ffffff"
    size 28

style nb_secao is nb_texto:
    color gui.accent_color
    bold True

style nb_dica is nb_texto:
    size 22
    color "#c0c8d0"

style nb_cartao is frame:
    background Solid("#1f2730")
    padding (28, 22)
    xfill True

# Barra de rolagem desenhada com cores sólidas: as imagens gui/scrollbar só
# têm os estados idle/hover, e o motor também pede selected/insensitive.
style nb_vscrollbar is vscrollbar:
    xsize 14
    base_bar Solid("#ffffff1a")
    thumb Solid(gui.accent_color)
    unscrollable "hide"

# Foco (teclado ou mouse) = fundo na cor de destaque com texto escuro.
# Marcado = fundo azul-acinzentado; desabilitado = mais escuro, texto apagado.
# selected_hover é explícito para o foco continuar visível num item marcado.
style nb_botao is button:
    background Solid("#2a333d")
    hover_background Solid(gui.accent_color)
    selected_background Solid("#285a85")
    selected_hover_background Solid(gui.accent_color)
    insensitive_background Solid("#171f27")
    padding (28, 16)

style nb_botao_text is text:
    color "#ffffff"
    hover_color "#101820"
    selected_hover_color "#101820"
    insensitive_color "#7d8894"
    size 28

# A folha diferencia uma referência de trabalho dos cartões de navegação.
style nb_documento is frame:
    background Solid("#f4f0e6")
    padding (38, 32)
    xfill True

style nb_documento_titulo is nb_titulo:
    color "#293b43"
    size 38

style nb_documento_texto is nb_texto:
    color "#202d33"

style nb_documento_meta is nb_dica:
    color "#4c5d63"

init python:
    # Registro -> documento que o sustenta como evidência no projeto. O botão só
    # aparece quando o registro foi feito e o documento já está disponível; abrir
    # não concede nada nem altera registros.
    NOTEBOOK_EVIDENCIAS = {
        "saude_reg_ciclo": "sa_doc_acesso",
        "saude_reg_casos_uso": "sa_doc_uc1",
        "saude_reg_inspecao": "sa_doc_rascunho",
        "saude_reg_testes": "sa_doc_oficina_cadastro",
        "saude_reg_implantacao": "saude_doc_entrega",
        "st_reg_mvp": "st_doc_beta",
        "st_reg_criterio": "st_doc_rascunho",
        "co_reg_manutencao": "co_doc_acesso",
        "co_reg_criterio": "co_doc_rascunho",
        "co_reg_verificacao": "co_doc_oficina_farol",
        "co_reg_transicao": "corporativo_doc_entrega",
    }

    def notebook_evidencia_doc(registro_id):
        doc = NOTEBOOK_EVIDENCIAS.get(registro_id)
        if doc and any(d["id"] == doc for d in notebook_documentos()):
            return doc
        return None

    def notebook_documento_acoes(documento_id):
        """Ações do documento aberto: volta à bancada/artefato/painel que já existem."""
        rota = current_route()
        acoes = []
        if documento_id == rota + "_doc_artefato":
            acoes.append({"id": "notebook_ver_artefato", "rotulo": _("Ver artefato"),
                          "acao": Show("artefatos_vivos_tela", rota=rota)})
        elif documento_id == rota + "_doc_entrega":
            acoes.append({"id": "notebook_painel_entrega", "rotulo": _("Abrir painel da entrega"),
                          "acao": Show("projeto_painel", rota=rota, em_cena=False)})
        elif documento_id == "sa_doc_oficina_cadastro":
            acoes.append({"id": "notebook_revisitar_bancada", "rotulo": _("Revisitar bancada"),
                          "acao": Show("sa_oficina_cadastro_tela", em_cena=False)})
        elif documento_id == "jc_doc_desenho":
            acoes.append({"id": "notebook_ver_desenho", "rotulo": _("Ver o desenho"), "acao": Show("jc_desenho_tela")})
        elif documento_id == "favor_doc_copa_casos":
            acoes.append({"id": "notebook_consultar_copa", "rotulo": _("Consultar site da copa"),
                          "acao": Show("copa_site", etapa="consulta", em_cena=False)})
        elif documento_id == "st_doc_oficina_gastos":
            acoes.append({"id": "notebook_revisitar_bancada", "rotulo": _("Revisitar bancada"),
                          "acao": Show("st_gastos_tela", em_cena=False)})
        elif documento_id == "co_doc_oficina_farol":
            acoes.append({"id": "notebook_revisitar_bancada", "rotulo": _("Revisitar bancada"),
                          "acao": Show("co_oficina_farol", etapa="resolucao", em_cena=False)})
            if co_farol_reabertura_preparada:
                acoes.append({"id": "notebook_revisitar_reabertura", "rotulo": _("Revisitar reabertura"),
                              "acao": Show("co_oficina_farol", etapa="reabertura", em_cena=False)})
            if co_farol_perfis_abertos or any(caso in co_farol_testes for caso, titulo in CO_FAROL_PERFIS) or any(evento.get("ensaio") for evento in co_farol_auditoria):
                acoes.append({"id": "notebook_revisitar_perfis", "rotulo": _("Revisitar perfis de acesso"),
                              "acao": Show("co_oficina_farol", etapa="perfis", em_cena=False)})
        return acoes


# Ícones simples desenhados com formas do motor, sempre acompanhados de rótulo.
screen nb_icone(nome):
    fixed:
        xysize (24, 24)
        yalign 0.5
        if nome == "registros":
            add Solid("#d9e3ea") pos (2, 4) xysize (20, 3)
            add Solid("#d9e3ea") pos (2, 11) xysize (20, 3)
            add Solid("#d9e3ea") pos (2, 18) xysize (13, 3)
        elif nome == "documentos":
            add Solid("#d9e3ea") pos (5, 1) xysize (14, 22)
            add Solid("#2a333d") pos (7, 3) xysize (10, 18)
            add Solid("#d9e3ea") pos (9, 8) xysize (6, 2)
            add Solid("#d9e3ea") pos (9, 13) xysize (6, 2)
        elif nome == "mensagens":
            add Solid("#d9e3ea") pos (1, 4) xysize (22, 16)
            add Solid("#2a333d") pos (3, 6) xysize (18, 12)
            add Solid("#d9e3ea") pos (7, 10) xysize (10, 2)
        elif nome == "conquistas":
            add Transform(Solid("#d9e3ea"), xysize=(13, 13), rotate=45) pos (5, 5)
            add Solid("#d9e3ea") pos (10, 19) xysize (4, 4)
        elif nome == "favores":
            add Solid("#d9e3ea") pos (1, 8) xysize (13, 13)
            add Solid("#e8c26a") pos (10, 3) xysize (13, 13)
        else:
            add Solid("#d9e3ea") pos (2, 3) xysize (20, 6)
            add Solid("#d9e3ea") pos (2, 9) xysize (20, 14)
            add Solid("#2a333d") pos (4, 11) xysize (16, 10)
            add Solid("#d9e3ea") pos (6, 13) xysize (4, 3)
            add Solid("#d9e3ea") pos (13, 13) xysize (4, 3)


screen notebook_registros():
    tag notebook
    modal True
    zorder 120

    default aba = "registros"
    default documento_id = None
    default mensagem_id = None
    default rolagem = ui.adjustment()
    default rolagem_lista = ui.adjustment()

    $ fechar = If(_menu, Return(), Hide("notebook_registros"))
    $ projeto_escolhido = notebook_projeto_escolhido()
    $ dados = registros_rota() if projeto_escolhido else []
    $ descobertos, total = registros_contagem() if projeto_escolhido else (0, 0)
    $ empresa = route_data()["empresa"]
    $ tam_texto = 34 if texto_maior_ativo() else 28
    $ documentos = notebook_documentos()
    $ mensagens = notebook_mensagens()
    $ nao_lidas = sum(msg["id"] not in notebook_mensagens_lidas for msg in mensagens)
    $ documento = notebook_documento(documento_id) if documento_id else None
    $ mensagem = next((msg for msg in mensagens if msg["id"] == mensagem_id), None)

    key "game_menu" action fechar
    key "K_n" action fechar

    add Solid("#000000b0")

    # Aparelho: corpo, barra de título com o projeto e faixa na cor da rota.
    # Os ids e as ações das abas continuam os mesmos; só a apresentação muda.
    $ cor_rota = HUD_ROTA_MARCA[current_route()][1] if projeto_escolhido else gui.accent_color
    add Solid("#05080b") pos (196, 6) xysize (1528, 1018)
    frame:
        pos (210, 20)
        xysize (1500, 46)
        background Solid("#1c2833")
        padding (22, 8)
        text _("Notebook") size 24 color "#d9e3ea" yalign 0.5 id "notebook_barra"
    add Solid(cor_rota) pos (210, 66) xysize (1500, 4)

    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1500
        ysize 940

        vbox:
            spacing 14

            hbox:
                xfill True
                text (_("[empresa!t] · [descobertos] de [total] registros") if projeto_escolhido else _("Projeto ainda não escolhido")):
                    style "nb_texto"
                    id "notebook_progresso"
                    yalign 0.5
                if aba == "documentos" and projeto_escolhido:
                    textbutton _("Ementa do curso aberto"):
                        style "nb_botao"
                        id "notebook_ementa_curso"
                        action Show("universidade_ementa_tela", rota=current_route())
                textbutton _("Fechar (Esc ou N)"):
                    style "nb_botao"
                    xalign 1.0
                    id "notebook_fechar"
                    default_focus True
                    action fechar

            # Seis destinos em uma linha: ícone próprio, rótulo escrito e barra
            # sob a aba atual. Mensagens mostra o número de não lidas.
            hbox:
                spacing 10
                for aba_id, aba_rotulo, aba_alt in (("registros", _("Registros"), _("Registros")), ("documentos", _("Documentos"), _("Documentos")), ("mensagens", _("Mensagens"), _("Mensagens")), ("conquistas", _("Conquistas"), _("Conquistas")), ("favores", _("Favores"), _("Favores"))):
                    button:
                        style "nb_botao"
                        padding (14, 10)
                        id ("notebook_aba_" + aba_id)
                        selected aba == aba_id
                        alt ((__(aba_alt) + ", " + str(nao_lidas) + " " + __("não lidas")) if aba_id == "mensagens" else __(aba_alt))
                        action [SetScreenVariable("aba", aba_id), SetScreenVariable("documento_id", None), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                        hbox:
                            spacing 10
                            yalign 0.5
                            use nb_icone(aba_id)
                            text __(aba_rotulo) style "nb_botao_text" size (tam_texto - 4) bold (aba == aba_id)
                            if aba_id == "mensagens" and nao_lidas:
                                frame:
                                    background Solid("#e8c26a")
                                    padding (8, 0)
                                    yalign 0.5
                                    text str(nao_lidas) size (tam_texto - 8) color "#101820" bold True id "notebook_nao_lidas"
                button:
                    style "nb_botao"
                    padding (14, 10)
                    id "notebook_agenda"
                    sensitive projeto_escolhido
                    alt _("Agenda")
                    action Show("agenda_semanal")
                    hbox:
                        spacing 10
                        yalign 0.5
                        use nb_icone("agenda")
                        text _("Agenda") style "nb_botao_text" size (tam_texto - 4)

            # Documento ou mensagem aberta: a lista fica ao lado, com rolagem própria,
            # e a leitura rola sozinha. Abrir outro item troca só a leitura.
            $ dividido = bool(documento) or (aba == "mensagens" and bool(mensagem))
            $ larg = 840 if dividido else 1360
            hbox:
                spacing 20
                if dividido:
                    viewport:
                        style_prefix "nb"
                        id "notebook_lista_lateral"
                        xsize 470
                        ysize (470 if texto_maior_ativo() else 500)
                        yadjustment rolagem_lista
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_unscrollable "hide"
                        vbox:
                            spacing 10
                            xsize 430
                            if aba == "mensagens":
                                for msg in mensagens:
                                    button:
                                        style "nb_botao"
                                        xsize 430
                                        padding (16, 10)
                                        id ("notebook_lateral_msg_" + msg["id"])
                                        selected msg["id"] == mensagem_id
                                        alt (msg["remetente"] + ". " + msg["assunto"])
                                        action [Function(ui_manter_tela, notebook_ler_mensagem, msg["id"]), SetScreenVariable("mensagem_id", msg["id"]), SetScreenVariable("documento_id", None), Function(rolagem.change, 0)]
                                        vbox:
                                            spacing 2
                                            text msg["remetente"] style "nb_botao_text" size (tam_texto - 6) xmaximum 390
                                            text msg["assunto"] style "nb_botao_text" size (tam_texto - 4) bold True xmaximum 390
                                            text (_("Lida") if msg["id"] in notebook_mensagens_lidas else _("Não lida")) style "nb_botao_text" size (tam_texto - 8) xmaximum 390
                            else:
                                for doc in documentos:
                                    button:
                                        style "nb_botao"
                                        xsize 430
                                        padding (16, 10)
                                        id ("notebook_lateral_doc_" + doc["id"])
                                        selected doc["id"] == documento_id
                                        alt (doc["titulo"] + ". " + doc["estado"])
                                        action [SetScreenVariable("documento_id", doc["id"]), Function(rolagem.change, 0)]
                                        vbox:
                                            spacing 2
                                            text doc["titulo"] style "nb_botao_text" size (tam_texto - 4) bold True xmaximum 390
                                            text doc["estado"] style "nb_botao_text" size (tam_texto - 8) xmaximum 390
                viewport:
                    style_prefix "nb"
                    id "notebook_lista"
                    ysize (470 if texto_maior_ativo() else 500)
                    yadjustment rolagem
                    xsize (920 if dividido else 1420)
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"

                    vbox:
                        spacing 14
                        xsize larg

                        if documento:
                            textbutton (_("Voltar à mensagem") if aba == "mensagens" else _("Voltar aos documentos")):
                                style "nb_botao"
                                id "notebook_documento_voltar"
                                action [SetScreenVariable("documento_id", None), Function(rolagem.change, 0)]
                            for acao in notebook_documento_acoes(documento_id):
                                textbutton acao["rotulo"]:
                                    style "nb_botao"
                                    id acao["id"]
                                    action acao["acao"]
                            frame:
                                style "nb_documento"
                                vbox:
                                    spacing 20
                                    if "linhas" in documento:
                                        use av_documento_conteudo(documento, tam_texto, papel=True)
                                    else:
                                        text documento["titulo"] style "nb_documento_titulo" size (tam_texto + 8)
                                        text documento["origem"] style "nb_documento_meta" size tam_texto
                                        text documento["estado"] style "nb_documento_meta" size tam_texto bold True
                                        add Solid("#82918d") ysize 2
                                        text documento["corpo"]:
                                            style "nb_documento_texto"
                                            id "notebook_documento_corpo"
                                            size tam_texto
                                            xmaximum (larg - 80)

                        elif aba == "documentos":
                            if not documentos:
                                text _("Os materiais aparecem aqui conforme as conversas e o trabalho da sua rota avançam.") style "nb_texto" size tam_texto
                            for doc in documentos:
                                frame:
                                    style "nb_cartao"
                                    vbox:
                                        spacing 10
                                        text doc["titulo"] style "nb_secao" size (tam_texto + 2)
                                        text doc["origem"] style "nb_texto" size tam_texto
                                        # O destino da ação entra na mesma linha do estado, sem alongar o cartão.
                                        $ rotulos_acao = [__(x["rotulo"]) for x in notebook_documento_acoes(doc["id"])]
                                        text (doc["estado"] + ((" · " + __("Abre: ") + ", ".join(rotulos_acao)) if rotulos_acao else "")) style "nb_dica" size tam_texto
                                        textbutton _("Abrir documento"):
                                            style "nb_botao"
                                            id ("notebook_documento_" + doc["id"])
                                            action [SetScreenVariable("documento_id", doc["id"]), Function(rolagem.change, 0)]

                        elif aba == "mensagens" and mensagem:
                            textbutton _("Voltar às mensagens"):
                                style "nb_botao"
                                id "notebook_mensagem_voltar"
                                action [SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                            frame:
                                style "nb_cartao"
                                vbox:
                                    spacing 18
                                    text mensagem["remetente"] style "nb_secao" size tam_texto
                                    text mensagem["assunto"] style "nb_texto" size (tam_texto + 2) bold True
                                    text mensagem["corpo"]:
                                        style "nb_texto"
                                        id "notebook_mensagem_corpo"
                                        size tam_texto
                                        xmaximum (larg - 40)
                                    if mensagem["anexo_id"] and notebook_documento(mensagem["anexo_id"]):
                                        textbutton _("Abrir anexo"):
                                            style "nb_botao"
                                            id "notebook_anexo"
                                            action [SetScreenVariable("documento_id", mensagem["anexo_id"]), Function(rolagem.change, 0)]
                                        for acao in notebook_documento_acoes(mensagem["anexo_id"]):
                                            textbutton (_("Próxima ação: ") + __(acao["rotulo"])):
                                                style "nb_botao"
                                                id ("notebook_msg_" + acao["id"])
                                                action acao["acao"]

                        elif aba == "mensagens":
                            if not mensagens:
                                text _("Nenhuma mensagem recebida ainda. Continue a história para conhecer sua equipe e receber os materiais do projeto.") style "nb_texto" size tam_texto
                            for msg in mensagens:
                                frame:
                                    style "nb_cartao"
                                    vbox:
                                        spacing 10
                                        text msg["remetente"] style "nb_secao" size tam_texto
                                        text msg["assunto"] style "nb_texto" size (tam_texto + 2) bold True
                                        text (_("Lida") if msg["id"] in notebook_mensagens_lidas else _("Não lida")) style "nb_dica" size tam_texto
                                        textbutton _("Ler mensagem"):
                                            style "nb_botao"
                                            id ("notebook_mensagem_" + msg["id"])
                                            action [Function(ui_manter_tela, notebook_ler_mensagem, msg["id"]), SetScreenVariable("mensagem_id", msg["id"]), Function(rolagem.change, 0)]

                        elif aba == "conquistas":
                            use conquistas_consulta()

                        elif aba == "favores":
                            use favores_lista()

                        else:
                            if not projeto_escolhido:
                                text _("Escolha uma vaga na história para abrir a agenda e os registros do projeto."):
                                    style "nb_texto"
                                    size tam_texto
                                    id "notebook_sem_projeto"
                            elif not dados:
                                text _("Esta rota ainda não tem registros.") style "nb_texto"
                            for rec, ok in dados:
                                frame:
                                    style "nb_cartao"
                                    padding (28, (22 if ok else 8))
                                    vbox:
                                        spacing 8
                                        if ok:
                                            text (__(rec["title"]) + __(" · registrado")):
                                                style "nb_texto"
                                                color gui.accent_color
                                                bold True
                                                size (tam_texto + 2)
                                            text rec["text"] style "nb_texto" size tam_texto xmaximum 1300
                                            $ evidencia = notebook_evidencia_doc(rec["id"])
                                            if evidencia:
                                                textbutton _("Ver evidência no projeto"):
                                                    style "nb_botao"
                                                    text_size (tam_texto - 2)
                                                    id ("notebook_evidencia_" + rec["id"])
                                                    action [SetScreenVariable("aba", "documentos"), SetScreenVariable("documento_id", evidencia), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                                        else:
                                            # Pendente fica compacto: uma linha, sem dominar a primeira tela.
                                            text (__(rec["title"]) + __(" · pendente")):
                                                style "nb_texto"
                                                color "#c0c8d0"
                                                size tam_texto

            text _("Role com a roda do mouse ou Page Up / Page Down."):
                style "nb_dica"
