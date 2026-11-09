# As ações ficam fora da prévia: olhar não executa operação de oficina.
screen joice_previa_cadastro(dados, tam):
    frame:
        style "nb_documento"
        xsize 760
        padding (26, 22)
        vbox:
            spacing 18
            frame:
                background Solid("#265d61")
                padding (18, 14)
                xfill True
                vbox:
                    spacing 4
                    text "ByeByeFumo" color "#ffffff" size (tam + 6) bold True
                    text _("Cadastro / ficha de demonstração") color "#e4f1ee" size (tam - 4)
            if dados["caso"]:
                text __(SA_CADASTRO_CASOS[dados["caso"]]) style "nb_documento_titulo" size tam
                text _("Amostra registrada · valores pessoais omitidos") style "nb_documento_meta" size (tam - 2)
                for campo, titulo in (("nome", _("Nome")), ("documento", _("Documento")), ("nascimento", _("Data de nascimento")), ("mae", _("Nome da mãe"))):
                    vbox:
                        spacing 6
                        text titulo style "nb_documento_texto" size (tam - 2) bold True
                        frame:
                            background Solid("#c9d8d1" if dados["campos"][campo] else "#dec9b5")
                            padding (2, 2)
                            xfill True
                            frame:
                                background Solid("#fffdf8")
                                padding (16, 12)
                                xfill True
                                text (_("Preenchido · conteúdo oculto") if dados["campos"][campo] else _("Em branco")) style "nb_documento_texto" size tam
            else:
                text _("Nenhum caso já registrado está selecionado nesta cópia. Nenhuma ficha foi criada para esta conversa.") style "nb_documento_texto" size tam
            text _("Fluxo configurado") style "nb_documento_texto" size tam bold True
            for posicao, passo in enumerate(dados["ordem"], 1):
                text (str(posicao) + ". " + __(SA_CADASTRO_PASSOS[passo])) style "nb_documento_texto" size tam
            text (_("Alternativa sem documento: acordo registrado") if dados["provisorio"] else _("Alternativa sem documento: acordo pendente")) style "nb_documento_meta" size tam

screen joice_previa_farol(dados, tam):
    vbox:
        xsize 760
        spacing 18
        frame:
            background Solid("#344e73")
            padding (22, 16)
            xfill True
            vbox:
                spacing 4
                text "FAROL" color "#ffffff" size (tam + 8) bold True
                text _("Portal / meus chamados") color "#e3eafa" size (tam - 2)
        for chamado in dados["chamados"]:
            frame:
                style "nb_documento"
                padding (26, 22)
                xfill True
                vbox:
                    spacing 14
                    text (_("Chamado de demonstração #") + chamado["id"]) style "nb_documento_texto" size tam bold True
                    frame:
                        background Solid("#c4dacb" if chamado["estado"] == "Resolvido" else "#e8d7b7")
                        padding (14, 8)
                        text __(chamado["estado"]) style "nb_documento_texto" size (tam - 2) bold True
                    text _("Resposta ao solicitante") style "nb_documento_titulo" size tam
                    frame:
                        background Solid("#ffffff")
                        padding (18, 14)
                        xfill True
                        text (_("Descrição registrada · texto omitido nesta cópia") if chamado["tem_solucao"] else _("Ainda sem descrição de solução.")) style "nb_documento_texto" size tam
                    text (_("Histórico · 1 atualização registrada") if chamado["eventos"] == 1 else _("Histórico · {n} atualizações registradas").format(n=chamado["eventos"])) style "nb_documento_meta" size (tam - 2)

screen joice_previa_projeto(previa=None):
    modal True
    zorder 140
    default recorte = deepcopy(previa)
    $ valida = _joice_previa_valida(recorte)
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action Return(False)
    key "K_n" action Return(False)
    key "K_s" action ShowMenu("save")
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        xsize 1760
        ysize 1000
        align (0.5, 0.5)
        padding (32, 26)
        vbox:
            spacing 16
            text _("Mostrar a interface") style "nb_titulo"
            if valida:
                $ origem = _("Rascunho da bancada") if recorte["origem"] == "bancada" else _("Cópia demonstrada")
                text (_("{produto} · {origem} · revisão {revisao}").format(produto=__(route_data(recorte["rota"])["produto"]), origem=origem, revisao=recorte["revisao"])) style "nb_texto" size tam id "joice_previa_origem"
                hbox:
                    spacing 26
                    viewport:
                        id "joice_previa_rolagem"
                        style_prefix "nb"
                        xsize 840
                        ysize 650
                        mousewheel True
                        draggable True
                        arrowkeys True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        vbox:
                            xsize 780
                            spacing 16
                            if recorte["rota"] == "startup":
                                use st_interface_previa(tam, copia={"configuracao": recorte["dados"]})
                            elif recorte["rota"] == "saude":
                                use joice_previa_cadastro(recorte["dados"], tam)
                            else:
                                use joice_previa_farol(recorte["dados"], tam)
                    frame:
                        style "nb_documento"
                        xsize 790
                        ysize 650
                        padding (26, 22)
                        viewport:
                            style_prefix "nb"
                            xfill True
                            yfill True
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus True
                            vbox:
                                xsize 710
                                spacing 20
                                hbox:
                                    spacing 22
                                    add Transform("images/characters/joice/portrait.png", xysize=(154, 154), fit="contain")
                                    vbox:
                                        yalign 0.5
                                        spacing 8
                                        text NOME_JOICE style "nb_documento_titulo" size (tam + 4)
                                        text _("Uma conversa sobre design") style "nb_documento_meta" size (tam - 2) xmaximum 480
                                text _("Por onde o olhar começa?") style "nb_documento_titulo" size (tam + 2)
                                text _("Mostre sua versão e ouça o que ela percebe ao olhar para a tela.") style "nb_documento_texto" size tam
                                text _("Ela vai lembrar desta revisão, mesmo se você mudar a interface depois.") style "nb_documento_texto" size tam
                                text _("Cópia de demonstração · dados pessoais ocultos. A conversa não publica nem aprova o projeto.") style "nb_documento_meta" size (tam - 2)
                                if recorte["origem"] == "entrega":
                                    text _("Você está mostrando a versão incorporada à entrega.") style "nb_documento_meta" size (tam - 2)
            else:
                text _("Ainda não há uma prévia disponível. Nada foi inicializado ou compartilhado.") style "nb_texto" size tam
                null height 620
            hbox:
                spacing 22
                textbutton _("Mostrar a {nome}").format(nome=NOME_JOICE):
                    id "joice_previa_mostrar"
                    style "nb_botao"
                    text_size tam
                    sensitive _joice_previa_pode_mostrar(recorte)
                    action [Function(ui_manter_tela, joice_previa_confirmar, recorte), Return(True)]
                textbutton _("Voltar sem mostrar"):
                    id "joice_previa_voltar"
                    style "nb_botao"
                    text_size tam
                    action Return(False)
                textbutton _("Salvar jogo"):
                    style "nb_botao"
                    text_size tam
                    action ShowMenu("save")
