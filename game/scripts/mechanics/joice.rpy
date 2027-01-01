# O caderno é uma ilustração dos estudos de roupa de Joice.
# Navegação e papel seguem os mesmos estilos do notebook do jogador.
screen joice_mensagem_abertura():
    zorder 8
    frame:
        background Solid("#f9f4e9f8")
        padding (30, 18)
        # À direita dos avisos da mochila e antes do notebook na mesa.
        xpos 500 ypos (104 if texto_maior_ativo() else 170)
        xsize 1120
        vbox:
            spacing 12
            hbox:
                spacing 18
                vbox:
                    text "[NOME_JOICE]" color "#244750" size 32 bold True
                    text _("Mensagem de voz · transcrição no diálogo") color "#53645f" size 24
            hbox:
                spacing 30
                # A foto que ela mandou: o rosto pisca e fala enquanto o áudio toca.
                fixed:
                    xysize (430, 390)
                    clipping True
                    add Transform("images/evolucao/joice/casa_dia.png", xysize=(430, 390), fit="cover", blur=6.0)
                    add Transform("joice selfie_neutral", crop=(60, 0, 904, 820), xysize=(430, 390))
                add Transform("images/evolucao/joice/caderno_colecao.png", xysize=(600, 390), fit="contain") yalign 0.5
            text _("Anexo · os rascunhos de hoje") color "#53645f" size 24

screen joice_caderno():
    modal True
    zorder 130
    $ tam = 34 if texto_maior_ativo() else 28
    $ tem_pagina = bool(pagina_etapas())
    add PAINEL_VEU
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1540 ysize 970
        vbox:
            spacing 18
            use painel_cabecalho(_("Caderno da Joice"), Return(), "joice_caderno_fechar", _("Voltar à conversa (Esc)"), foco=True)
            viewport:
                style_prefix "nb"
                ysize (696 if tem_pagina else 800)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                frame:
                    style "nb_documento"
                    xsize 1400
                    vbox:
                        spacing 18
                        text _("Estudos da mesma peça") style "nb_documento_titulo"
                        text _("Caderno pessoal · desenho de moda") style "nb_documento_meta" size tam
                        if renpy.loadable("images/evolucao/joice/caderno_colecao.png"):
                            add Transform("images/evolucao/joice/caderno_colecao.png", xysize=(1324, 490), fit="contain") xalign 0.5
                        text _("Duas versões de uma roupa: uma com mais recortes e detalhes, outra com linhas mais simples. O desenho permite comparar onde o olhar começa e como a peça parece acompanhar o corpo."):
                            style "nb_documento_texto"
                            size tam
                            xmaximum 1324
                        if 1 in joice_encontros and joice_encontros[1]["escolha"] == "ouvir":
                            text _("Você comentou o recorte do ombro quando ela queria destacar a cintura. Essa diferença ficou na conversa de vocês.") style "nb_documento_texto" size tam
                        elif 1 in joice_encontros and joice_encontros[1]["escolha"] == "estudar":
                            text _("Vocês compararam o desenho a uma tela: quando tudo pede atenção ao mesmo tempo, fica difícil saber por onde começar.") style "nb_documento_texto" size tam
                        if favor_estado("versoes_joice")["concluido"]:
                            text _("Num canto da página, uma lista a lápis: guardar o original, salvar o pequeno com outro nome, abrir a cópia de vez em quando para ver se ela volta.") style "nb_documento_texto" size tam xmaximum 1324
                        text _("Joice mantém os rascunhos juntos para contar o que quis mudar. São desenhos em estudo; experimentar a roupa é outra etapa do trabalho dela.") style "nb_documento_meta" size tam
            if tem_pagina:
                textbutton _("Ver a página dos desenhos"):
                    style "painel_botao"
                    text_size tam
                    id "joice_caderno_pagina"
                    action Return("pagina")
