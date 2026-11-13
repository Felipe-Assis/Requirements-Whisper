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

screen notebook_registros():
    tag notebook
    modal True
    zorder 120

    default aba = "registros"
    default documento_id = None
    default mensagem_id = None
    default rolagem = ui.adjustment()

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

    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1500
        ysize 940

        vbox:
            spacing 14

            hbox:
                xfill True
                text _("Notebook") style "nb_titulo" yalign 0.5
                textbutton _("Fechar (Esc ou N)"):
                    style "nb_botao"
                    xalign 1.0
                    id "notebook_fechar"
                    default_focus True
                    action fechar

            text (_("[empresa!t] · [descobertos] de [total] registros") if projeto_escolhido else _("Projeto ainda não escolhido")):
                style "nb_texto"
                id "notebook_progresso"

            vbox:
                spacing 12
                hbox:
                    spacing 12
                    textbutton _("Registros"):
                        style "nb_botao"
                        text_size tam_texto
                        id "notebook_aba_registros"
                        selected aba == "registros"
                        action [SetScreenVariable("aba", "registros"), SetScreenVariable("documento_id", None), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                    textbutton _("Documentos"):
                        style "nb_botao"
                        text_size tam_texto
                        id "notebook_aba_documentos"
                        selected aba == "documentos"
                        action [SetScreenVariable("aba", "documentos"), SetScreenVariable("documento_id", None), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                    textbutton _("Mensagens · [nao_lidas] não lidas"):
                        style "nb_botao"
                        text_size tam_texto
                        id "notebook_aba_mensagens"
                        selected aba == "mensagens"
                        action [SetScreenVariable("aba", "mensagens"), SetScreenVariable("documento_id", None), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                hbox:
                    spacing 12
                    textbutton _("Conquistas"):
                        style "nb_botao"
                        text_size tam_texto
                        id "notebook_aba_conquistas"
                        selected aba == "conquistas"
                        action [SetScreenVariable("aba", "conquistas"), SetScreenVariable("documento_id", None), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                    textbutton _("Favores"):
                        style "nb_botao"
                        text_size tam_texto
                        id "notebook_aba_favores"
                        selected aba == "favores"
                        action [SetScreenVariable("aba", "favores"), SetScreenVariable("documento_id", None), SetScreenVariable("mensagem_id", None), Function(rolagem.change, 0)]
                    textbutton _("Agenda"):
                        style "nb_botao"
                        text_size tam_texto
                        id "notebook_agenda"
                        sensitive projeto_escolhido
                        action Show("agenda_semanal")

            viewport:
                style_prefix "nb"
                id "notebook_lista"
                ysize (470 if texto_maior_ativo() else 500)
                yadjustment rolagem
                xfill True
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"

                vbox:
                    spacing 14
                    xsize 1360

                    if documento:
                        textbutton (_("Voltar à mensagem") if aba == "mensagens" else _("Voltar aos documentos")):
                            style "nb_botao"
                            id "notebook_documento_voltar"
                            action [SetScreenVariable("documento_id", None), Function(rolagem.change, 0)]
                        if documento_id == current_route() + "_doc_artefato":
                            textbutton _("Ver artefato"):
                                style "nb_botao"
                                id "notebook_ver_artefato"
                                action Show("artefatos_vivos_tela", rota=current_route())
                        elif documento_id == current_route() + "_doc_entrega":
                            textbutton _("Abrir painel da entrega"):
                                style "nb_botao"
                                id "notebook_painel_entrega"
                                action Show("projeto_painel", rota=current_route(), em_cena=False)
                        elif documento_id == "sa_doc_oficina_cadastro":
                            textbutton _("Revisitar bancada"):
                                style "nb_botao"
                                id "notebook_revisitar_bancada"
                                action Show("sa_oficina_cadastro_tela", em_cena=False)
                        elif documento_id == "favor_doc_copa_casos":
                            textbutton _("Consultar site da copa"):
                                style "nb_botao"
                                id "notebook_consultar_copa"
                                action Show("copa_site", etapa="consulta", em_cena=False)
                        elif documento_id == "st_doc_oficina_gastos":
                            textbutton _("Revisitar bancada"):
                                style "nb_botao"
                                id "notebook_revisitar_bancada"
                                action Show("st_gastos_tela", em_cena=False)
                        elif documento_id == "co_doc_oficina_farol":
                            textbutton _("Revisitar bancada"):
                                style "nb_botao"
                                id "notebook_revisitar_bancada"
                                action Show("co_oficina_farol", etapa="resolucao", em_cena=False)
                            if co_farol_reabertura_preparada:
                                textbutton _("Revisitar reabertura"):
                                    style "nb_botao"
                                    id "notebook_revisitar_reabertura"
                                    action Show("co_oficina_farol", etapa="reabertura", em_cena=False)
                            if co_farol_perfis_abertos or any(caso in co_farol_testes for caso, titulo in CO_FAROL_PERFIS) or any(evento.get("ensaio") for evento in co_farol_auditoria):
                                textbutton _("Revisitar perfis de acesso"):
                                    style "nb_botao"
                                    id "notebook_revisitar_perfis"
                                    action Show("co_oficina_farol", etapa="perfis", em_cena=False)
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
                                        xmaximum 1260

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
                                    text doc["estado"] style "nb_dica" size tam_texto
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
                                    xmaximum 1300
                                if mensagem["anexo_id"] and notebook_documento(mensagem["anexo_id"]):
                                    textbutton _("Abrir anexo"):
                                        style "nb_botao"
                                        id "notebook_anexo"
                                        action [SetScreenVariable("documento_id", mensagem["anexo_id"]), Function(rolagem.change, 0)]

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
                                vbox:
                                    spacing 8
                                    if ok:
                                        text (__(rec["title"]) + __(" · registrado")):
                                            style "nb_texto"
                                            color gui.accent_color
                                            bold True
                                            size (tam_texto + 2)
                                        text rec["text"] style "nb_texto" size tam_texto xmaximum 1300
                                    else:
                                        text (__(rec["title"]) + __(" · pendente")):
                                            style "nb_texto"
                                            color "#c0c8d0"
                                            bold True
                                            size (tam_texto + 2)
                                        text _("Continue a história para registrar este conteúdo.") style "nb_texto" color "#c0c8d0" size tam_texto

            text _("Role com a roda do mouse ou Page Up / Page Down."):
                style "nb_dica"
