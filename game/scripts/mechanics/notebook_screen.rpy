# notebook_screen.rpy
# -------------------------------
# NOTEBOOK: registros, documentos, mensagens e lembranças da partida
# -------------------------------
# Aberto pelo tile "notebook" da Mochila. A Mesa é a primeira página; depois,
# o notebook reabre onde a pessoa parou. As páginas novas ficam em
# notebook_paginas.rpy; quem ensinou cada registro, em logic/caderno.rpy.
# Dados e registrar() em logic/learning.rpy; textos em ROUTES[rota]["records"].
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
    hover_background pal_caixa(gui.accent_color, "#101820", 4)
    selected_background pal_caixa("#285a85", barra="#ffffff")
    selected_hover_background pal_caixa(gui.accent_color, "#101820", 4, barra="#101820")
    insensitive_background Solid("#171f27")
    padding (28, 16)

style nb_botao_text is text:
    color "#ffffff"
    hover_color "#101820"
    selected_hover_color "#101820"
    insensitive_color "#a4adb7"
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


define NOTEBOOK_CORES = {
    # barra: alto da janela; cor: ação e título; clara e tinta: pastas e destaque; suave: item escolhido.
    "startup": {"barra": "#1c1b33", "nome": "GranaGo", "cor": "#5b3bc4", "clara": "#c9f27a", "tinta": "#241b3d", "suave": "#e6defa"},
    "saude": {"barra": "#14243f", "nome": "ByeByeFumo", "cor": "#2563eb", "clara": "#d6e4fb", "tinta": "#173b74", "suave": "#dbe7fb"},
    "corporativo": {"barra": "#2a1a29", "nome": "Compasso", "cor": "#42283f", "clara": "#e7c5b4", "tinta": "#42283f", "suave": "#eadfe6"},
    "neutro": {"barra": "#1b2326", "nome": "", "cor": "#1f4a52", "clara": "#ecd08a", "tinta": "#1b2326", "suave": "#dfe9ea"},
}

# "mensagens" é o correio de trabalho; as conversas ficam no Papo.
define NOTEBOOK_ABAS = (
    ("mesa", _("Mesa"), "pasta"),
    ("registros", _("Registros"), "livro"),
    ("documentos", _("Documentos"), "nota"),
    ("mensagens", _("Correio"), "carta"),
    ("papo", _("Papo"), "balao"),
    ("favores", _("Favores"), "prendedor"),
    ("agenda", _("Agenda"), "agenda"),
    ("conquistas", _("Conquistas"), "medalha"),
)

# A letra do notebook inteiro. O celular, as bancadas e o jogo leem outras variáveis.
define gui.notebook_font = gui.aparelho_text_font

style caderno_botao is nb_botao:
    background Solid("#eef3f3")
    hover_background pal_caixa("#ffffff", "#1f4a52", 5)
    selected_background Solid("#ecd08a")
    selected_hover_background pal_caixa("#ecd08a", "#1f4a52", 5)
    insensitive_background Solid("#dde4e5")
    hover_foreground rw_marcas("#1f4a52", foco=True)
    selected_foreground rw_marcas("#1b2326", marcado=True)
    selected_hover_foreground rw_marcas("#1f4a52", foco=True, marcado=True)
    padding (18, 14)
    selected_padding (46, 14, 16, 14)

style caderno_botao_text is nb_botao_text:
    font gui.notebook_font
    color "#1b2326"
    hover_color "#1b2326"
    selected_color "#1b2326"
    selected_hover_color "#1b2326"
    insensitive_color "#535b5e"

style caderno_principal is produto_principal:
    background rw_placa("#1f4a52")
    hover_background rw_placa("#163a41", "#ecd08a", foco=True)
    insensitive_background rw_placa("#dfe4e6")

style caderno_principal_text is produto_principal_text:
    font gui.notebook_font
    insensitive_color "#4f5d65"

# Os botões das empresas também aparecem nas bancadas: aqui só muda a letra.
style notebook_miudo_botao is miudo_botao
style notebook_miudo_botao_text is miudo_botao_text:
    font gui.notebook_font
style notebook_miudo_principal is miudo_principal
style notebook_miudo_principal_text is miudo_principal_text:
    font gui.notebook_font
style notebook_byebyefumo_botao is byebyefumo_botao
style notebook_byebyefumo_botao_text is byebyefumo_botao_text:
    font gui.notebook_font
style notebook_byebyefumo_principal is byebyefumo_principal
style notebook_byebyefumo_principal_text is byebyefumo_principal_text:
    font gui.notebook_font
style notebook_compasso_botao is compasso_botao
style notebook_compasso_botao_text is compasso_botao_text:
    font gui.notebook_font
style notebook_compasso_principal is compasso_principal
style notebook_compasso_principal_text is compasso_principal_text:
    font gui.notebook_font

style caderno_texto is text:
    font gui.notebook_font
    color "#202d33"
    size 28

style caderno_dica is caderno_texto:
    color "#4c5d63"

style caderno_titulo is caderno_texto:
    bold True

style caderno_vscrollbar is nb_vscrollbar:
    base_bar Solid("#00000018")
    thumb Solid("#5c6b70")
    hover_thumb Solid("#1f4a52")

init python:
    def notebook_ir(**campos):
        """Troca de página, com a leitura no começo, e guarda onde a pessoa está."""
        for nome, valor in campos.items():
            renpy.set_screen_variable(nome, valor, screen="notebook_registros")
            store.rw_notebook_lugar[nome] = valor
        renpy.get_screen_variable("rolagem", screen="notebook_registros").change(0)
        renpy.restart_interaction()

    def notebook_rolou(valor):
        store.rw_notebook_lugar["rolagem"] = valor

    def notebook_cartao(cores, marcado=False):
        """Fundo do item de lista: barra lateral e, no escolhido, a cor da empresa."""
        return pal_caixa(cores["suave"] if marcado else "#f6f7f8", barra=cores["cor"] if marcado else "#cfd6da")

    def notebook_cartao_foco(cores, marcado=False):
        return pal_caixa(cores["suave"] if marcado else "#ffffff", cores["cor"], 4)


screen notebook_registros():
    tag notebook
    modal True
    zorder 120

    default aba = rw_notebook_lugar.get("aba", "mesa")
    default documento_id = rw_notebook_lugar.get("documento_id")
    default mensagem_id = rw_notebook_lugar.get("mensagem_id")
    default registro_id = rw_notebook_lugar.get("registro_id")
    default pagina = rw_notebook_lugar.get("pagina", "registros")
    default contato_id = rw_notebook_lugar.get("contato_id")
    default rolagem = ui.adjustment(value=rw_notebook_lugar.get("rolagem", 0), changed=notebook_rolou)
    default rolagem_lista = ui.adjustment()
    default papo_rolagem = ui.adjustment(ranged=chat_rolar_para_o_fim)

    $ fechar = If(_menu, Return(), Hide("notebook_registros"))
    $ projeto_escolhido = notebook_projeto_escolhido()
    $ rota = current_route() if projeto_escolhido else "neutro"
    $ cores = NOTEBOOK_CORES[rota]
    $ estilo = "notebook_" + produto_prefixo(rota) if projeto_escolhido else "caderno"
    $ descobertos, total = registros_contagem() if projeto_escolhido else (0, 0)
    $ empresa = route_data()["empresa"]
    $ toque = renpy.variant("touch")
    $ tam_texto = menu_tam_toque()
    $ mensagens = notebook_mensagens()
    $ avisos = {"mensagens": sum(msg["id"] not in notebook_mensagens_lidas for msg in mensagens),
                "papo": sum(conversa_nao_lidas(cid) for cid in notebook_conversas())}

    key "K_n" action fechar

    use notebook_moldura(__("Notebook"), cores["barra"], sub=(__("{empresa} · {n} de {total} registros").format(empresa=__(empresa), n=descobertos, total=total) if projeto_escolhido else __("Projeto ainda não escolhido")), fundo=Transform("gui/notebook/fundo_" + rota + ".png", xysize=(1620, 966)), voltar=_("Fechar (Esc ou N)"), voltar_acao=fechar, voltar_id="notebook_fechar", toque=toque, icone=(HUD_ROTA_MARCA[rota][0] if projeto_escolhido else None)):
        # Sem a faixa escura, o branco dos rótulos não chega a 4,5:1 no fundo azul da Saúde.
        add Solid("#0b111566") xysize (196, 966)
        vbox:
            pos (10, 12)
            spacing (6 if toque else 8)
            for aba_id, aba_rotulo, aba_icone in NOTEBOOK_ABAS:
                $ aberta = aba == aba_id
                $ novas = avisos.get(aba_id, 0)
                $ rotulo_aba = __(aba_rotulo) + ((", " + str(novas) + " " + __("não lidas")) if novas else "")
                $ cor_aba = cores["cor"] if aberta else "#ffffff"
                button:
                    style "empty"
                    xysize (176, 112 if toque else 107)
                    background (rw_placa("#ffffff") if aberta else None)
                    hover_background (rw_placa("#ffffff", "#f0c35a", foco=True) if aberta else rw_placa(cores["barra"], "#ffffff"))
                    focus_mask None
                    id ("notebook_agenda" if aba_id == "agenda" else "notebook_aba_" + aba_id)
                    selected aberta
                    # Com selected_alt, a leitura em voz diz "aba aberta" em vez do "selected" do motor.
                    alt rotulo_aba
                    selected_alt (rotulo_aba + ", " + __("aba aberta"))
                    sensitive (projeto_escolhido or aba_id != "agenda")
                    action Function(notebook_ir, aba=aba_id, documento_id=None, mensagem_id=None)
                    vbox:
                        align (0.5, 0.5)
                        spacing 2
                        add rw_icone(aba_icone, cor_aba, 46, xalign=0.5, alpha=(1.0 if aba_id != "agenda" or projeto_escolhido else 0.5))
                        text __(aba_rotulo) font gui.notebook_font size (31 if toque else 24 if texto_maior_ativo() else 22) color cor_aba bold aberta xalign 0.5 alt "":
                            if toque:
                                layout "nobreak"
                                at app_aperta(.83 if len(__(aba_rotulo)) >= 10 else 1.0)
                    if novas:
                        frame:
                            background rw_placa("#d0332e")
                            padding (10, 1)
                            pos (112, 6)
                            text str(novas) font gui.notebook_font size (31 if toque else 22) color "#ffffff" bold True alt "" id ("notebook_nao_lidas" if aba_id == "mensagens" else "notebook_papo_nao_lidas")

        if aba == "mesa":
            use notebook_mesa(cores, estilo, tam_texto)
        else:
            frame:
                pos (200, 12)
                xysize (1408, 942)
                background rw_placa("#ffffff")
                padding (28, 20)
                vbox:
                    spacing 14
                    use notebook_pagina(aba, documento_id, mensagem_id, registro_id, pagina, contato_id, rolagem, rolagem_lista, papo_rolagem, mensagens, cores, estilo, tam_texto)


screen notebook_titulo(titulo, dica, cores, tam):
    vbox:
        text titulo style "caderno_texto" size (tam + 12) bold True color cores["cor"]
        if dica:
            text dica style "caderno_dica" size (tam - 4)


screen notebook_pagina(aba, documento_id, mensagem_id, registro_id, pagina, contato_id, rolagem, rolagem_lista, papo_rolagem, mensagens, cores, estilo, tam_texto):
    $ documentos = notebook_documentos()
    $ documento = notebook_documento(documento_id) if documento_id else None
    $ mensagem = next((msg for msg in mensagens if msg["id"] == mensagem_id), None)
    # Documento ou mensagem aberta: a lista fica ao lado, com rolagem própria,
    # e a leitura rola sozinha. Abrir outro item troca só a leitura.
    $ dividido = bool(documento) or (aba == "mensagens" and bool(mensagem))
    $ larg = 850 if dividido else 1326

    if aba == "documentos":
        hbox:
            xfill True
            use notebook_titulo(_("Documentos"), _("Cada um abre como folha."), cores, tam_texto)
            if notebook_projeto_escolhido():
                textbutton _("Ementa do curso aberto"):
                    style (estilo + "_botao")
                    text_size (tam_texto - 2)
                    xalign 1.0
                    id "notebook_ementa_curso"
                    action Show("universidade_ementa_tela", rota=current_route())
    elif aba == "mensagens":
        use notebook_titulo(_("Correio"), _("Mensagens de trabalho, com os anexos. As conversas ficam no Papo."), cores, tam_texto)

    if aba == "agenda":
        use notebook_agenda(cores, estilo, tam_texto)
    elif aba == "papo":
        use notebook_papo(contato_id, papo_rolagem, cores, estilo, tam_texto)
    elif aba == "registros":
        use notebook_caderno(pagina, registro_id, rolagem, cores, estilo, tam_texto)
    else:
        hbox:
            spacing 20
            if dividido:
                viewport:
                    style_prefix "caderno"
                    id "notebook_lista_lateral"
                    xsize 450
                    yadjustment rolagem_lista
                    mousewheel True
                    draggable True
                    pagekeys True
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vbox:
                        spacing 10
                        xsize 426
                        if aba == "mensagens":
                            for msg in mensagens:
                                $ atual = msg["id"] == mensagem_id
                                button:
                                    style "empty"
                                    background notebook_cartao(cores, atual)
                                    hover_background notebook_cartao_foco(cores, atual)
                                    xsize 426
                                    padding (22, 10, 12, 10)
                                    id ("notebook_lateral_msg_" + msg["id"])
                                    selected atual
                                    alt (msg["remetente"] + ". " + msg["assunto"])
                                    selected_alt (msg["remetente"] + ". " + msg["assunto"] + ". " + __("Aberta"))
                                    action [Function(ui_manter_tela, notebook_ler_mensagem, msg["id"]), Function(notebook_ir, mensagem_id=msg["id"], documento_id=None)]
                                    vbox:
                                        spacing 2
                                        text msg["remetente"] style "caderno_dica" size (tam_texto - 6)
                                        text msg["assunto"] style "caderno_texto" size (tam_texto - 4) bold True
                                        text (_("Lida") if msg["id"] in notebook_mensagens_lidas else _("Não lida")) style "caderno_dica" size (tam_texto - 8)
                        else:
                            for doc in documentos:
                                $ atual = doc["id"] == documento_id
                                button:
                                    style "empty"
                                    background notebook_cartao(cores, atual)
                                    hover_background notebook_cartao_foco(cores, atual)
                                    xsize 426
                                    padding (22, 10, 12, 10)
                                    id ("notebook_lateral_doc_" + doc["id"])
                                    selected atual
                                    alt (doc["titulo"] + ". " + doc["estado"])
                                    selected_alt (doc["titulo"] + ". " + doc["estado"] + ". " + __("Aberto"))
                                    action Function(notebook_ir, documento_id=doc["id"])
                                    vbox:
                                        spacing 2
                                        text doc["titulo"] style "caderno_texto" size (tam_texto - 4) bold True
                                        text doc["estado"] style "caderno_dica" size (tam_texto - 8)
            viewport:
                style_prefix "caderno"
                id "notebook_lista"
                yadjustment rolagem
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"

                vbox:
                    spacing 14
                    xsize larg

                    if documento:
                        hbox:
                            box_wrap True
                            spacing 12
                            box_wrap_spacing 10
                            textbutton (_("Voltar à mensagem") if aba == "mensagens" else _("Voltar aos documentos")):
                                style (estilo + "_botao")
                                id "notebook_documento_voltar"
                                action Function(notebook_ir, documento_id=None)
                            for acao in notebook_documento_acoes(documento_id):
                                textbutton acao["rotulo"]:
                                    style (estilo + "_principal")
                                    id acao["id"]
                                    action acao["acao"]
                        frame:
                            style "nb_documento"
                            vbox:
                                spacing 20
                                if "linhas" in documento:
                                    use av_documento_conteudo(documento, tam_texto)
                                else:
                                    text documento["titulo"] style "nb_documento_titulo" font gui.notebook_font size (tam_texto + 8)
                                    text documento["origem"] style "nb_documento_meta" font gui.notebook_font size tam_texto
                                    text documento["estado"] style "nb_documento_meta" font gui.notebook_font size tam_texto bold True
                                    add Solid("#82918d") ysize 2
                                    text documento["corpo"]:
                                        style "nb_documento_texto"
                                        font gui.notebook_font
                                        id "notebook_documento_corpo"
                                        size tam_texto
                                        xmaximum (larg - 80)

                    elif aba == "documentos":
                        if not documentos:
                            text _("Os materiais aparecem aqui conforme as conversas e o trabalho da sua rota avançam.") style "caderno_texto" size tam_texto
                        for linha in [documentos[i:i + 3] for i in range(0, len(documentos), 3)]:
                            hbox:
                                spacing 18
                                for doc in linha:
                                    # O destino da ação entra na mesma linha do estado, sem alongar o cartão.
                                    $ rotulos_acao = [__(x["rotulo"]) for x in notebook_documento_acoes(doc["id"])]
                                    $ estado_doc = doc["estado"] + ((" · " + __("Abre: ") + ", ".join(rotulos_acao)) if rotulos_acao else "")
                                    button:
                                        style "empty"
                                        background notebook_folha(cores, "#d9cfa8")
                                        hover_background notebook_folha(cores, cores["cor"], True)
                                        xsize 430
                                        yminimum 250
                                        padding (24, 30, 20, 20)
                                        id ("notebook_documento_" + doc["id"])
                                        alt (__("Abrir documento") + ". " + doc["titulo"] + ". " + doc["origem"] + ". " + estado_doc)
                                        action Function(notebook_ir, documento_id=doc["id"])
                                        vbox:
                                            spacing 10
                                            text doc["titulo"] style "caderno_texto" size (tam_texto + 1) bold True
                                            text doc["origem"] style "caderno_texto" size (tam_texto - 4)
                                            text estado_doc style "caderno_dica" size (tam_texto - 6)

                    elif aba == "mensagens" and mensagem:
                        textbutton _("Voltar às mensagens"):
                            style (estilo + "_botao")
                            id "notebook_mensagem_voltar"
                            action Function(notebook_ir, mensagem_id=None)
                        frame:
                            background pal_caixa("#fffdf5", "#e2dcc6")
                            padding (32, 26)
                            xfill True
                            vbox:
                                spacing 18
                                text mensagem["remetente"] style "caderno_dica" size tam_texto
                                text mensagem["assunto"] style "caderno_texto" size (tam_texto + 4) bold True
                                if mensagem["anexo_id"] and notebook_documento(mensagem["anexo_id"]):
                                    # Antes do texto: com letra maior, embaixo dele ficariam fora da tela.
                                    hbox:
                                        box_wrap True
                                        spacing 12
                                        box_wrap_spacing 10
                                        textbutton _("Abrir anexo"):
                                            style (estilo + "_principal")
                                            id "notebook_anexo"
                                            action Function(notebook_ir, documento_id=mensagem["anexo_id"])
                                        for acao in notebook_documento_acoes(mensagem["anexo_id"]):
                                            textbutton (_("Próxima ação: ") + __(acao["rotulo"])):
                                                style (estilo + "_botao")
                                                id ("notebook_msg_" + acao["id"])
                                                action acao["acao"]
                                text mensagem["corpo"]:
                                    style "caderno_texto"
                                    id "notebook_mensagem_corpo"
                                    size tam_texto
                                    xmaximum (larg - 64)

                    elif aba == "mensagens":
                        if not mensagens:
                            text _("Nenhuma mensagem recebida ainda. Continue a história para conhecer sua equipe e receber os materiais do projeto.") style "caderno_texto" size tam_texto
                        for msg in mensagens:
                            $ lida = msg["id"] in notebook_mensagens_lidas
                            button:
                                style "empty"
                                background notebook_cartao(cores, not lida)
                                hover_background notebook_cartao_foco(cores, not lida)
                                xfill True
                                padding (26, 14)
                                id ("notebook_mensagem_" + msg["id"])
                                alt (__("Ler mensagem") + ". " + msg["remetente"] + ". " + msg["assunto"] + ". " + (__("Lida") if lida else __("Não lida")))
                                action [Function(ui_manter_tela, notebook_ler_mensagem, msg["id"]), Function(notebook_ir, mensagem_id=msg["id"])]
                                vbox:
                                    spacing 4
                                    text msg["remetente"] style "caderno_dica" size (tam_texto - 4)
                                    text msg["assunto"] style "caderno_texto" size tam_texto bold (not lida)
                                    text (_("Lida") if lida else _("Não lida")) style "caderno_dica" size (tam_texto - 6)

                    elif aba == "conquistas":
                        use notebook_conquistas_pagina(cores, tam_texto)

                    elif aba == "favores":
                        use notebook_favores(cores, tam_texto)
