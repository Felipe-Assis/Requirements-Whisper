label universidade_aula_aberta:
    show campus_aula_material
    "{i}[NOME_DEVELOPER_QUALITY] conduz a atividade como convidada da aula aberta. A experiência dela com qualidade ajuda a propor os exemplos de hoje.{/i}"
    show developer_quality positive at campus_pessoa
    developer_quality "Escolha uma folha para experimentar. Os exemplos são fictícios: você pode testar uma ideia sem expor o projeto do estágio."
    hide developer_quality
    "{i}Na mesa da aula aberta, três folhas convidam você a comparar, experimentar e escolher. Uma delas cabe na hora de hoje.{/i}"
    $ universidade_iniciar(universidade_tema_sugerido())
    call screen universidade_aula
    if _return == "concluida":
        "{i}Você guarda uma ideia da aula. Ela ainda precisa encontrar uma situação real: a folha não alterou o projeto do estágio.{/i}"
    else:
        "{i}Você fecha a folha por enquanto. A aula e o restante da noite continuam sendo escolhas suas.{/i}"
    hide campus_aula_material
    return

screen universidade_folha_hierarquia(a, tam):
    vbox:
        spacing 12
        text _("Caixa de lembretes · amostra da aula") style "nb_documento_titulo" size 30
        for modulo in a["ordem"]:
            button:
                xfill True
                background Solid("#e1e9e3" if modulo == "resposta" else "#f2e5c9" if modulo == "enfeite" else "#ffffff")
                hover_background Solid("#bfd9d0")
                padding (18, 12)
                id ("uni_modulo_" + modulo)
                sensitive bool(a["modo"])
                action Function(ui_manter_tela, universidade_experimentar, "organizar", modulo)
                vbox:
                    spacing 4
                    if modulo == "enfeite":
                        text _("MOSTRA DE IDEIAS") color "#725b2b" size 34 bold True
                        text _("Uma tarde para compartilhar trabalhos") style "nb_documento_meta" size 22
                    elif modulo == "lista":
                        text _("Meus lembretes") style "nb_documento_titulo" size tam
                        text _("• Separar a amostra\n• Levar o caderno") style "nb_documento_texto" size tam
                        if a["guardado"]:
                            text _("• Conferir a luz da mesa") style "nb_documento_texto" size tam
                    else:
                        text _("Resposta da ação") style "nb_documento_titulo" size tam
                        text (_("Lembrete guardado · confira a lista") if a["guardado"] else _("Ainda não houve um clique em Guardar")) style "nb_documento_texto" size tam
        textbutton _("Guardar um lembrete"):
            style "nb_botao"
            id "uni_guardar_lembrete"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "guardar")

screen universidade_folha_criterio(a, tam):
    vbox:
        spacing 18
        text _("Teste de cancelamento · três lembretes fictícios") style "nb_documento_titulo" size 30
        text (_("Resultado do cancelamento nesta versão") if a["testado"] else _("Ainda sem cancelamento nesta versão")) style "nb_documento_meta" size 23
        hbox:
            spacing 35
            for lado, quantidade in ((_('Antes'), a["antes"]), (_('Depois'), a["depois"])):
                vbox:
                    spacing 10
                    text lado style "nb_documento_titulo" size tam
                    for n in range(quantidade):
                        frame:
                            background Solid("#dce8e1")
                            padding (18, 12)
                            xsize 330
                            text (_("Lembrete {n}").format(n=n + 1)) style "nb_documento_texto" size tam
        textbutton (_("Versão: cancela e preserva a lista") if not a["defeito"] else _("Versão: diz Cancelado, mas perde um item")):
            style "nb_botao"
            text_size 24
            id "uni_trocar_versao"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "defeito")
        textbutton _("Cancelar e conferir a lista"):
            style "nb_botao"
            id "uni_cancelar"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "cancelar")
        textbutton _("Critério: ao cancelar, conservar os mesmos lembretes"):
            style "nb_botao"
            text_size 24
            id "uni_criterio_observavel"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "criterio", "observavel")

screen universidade_folha_capacidade(a, tam):
    $ minutos = universidade_minutos_selecionados()
    $ escolhidos = [(cid, titulo, custo) for cid, titulo, custo in UNIVERSIDADE_CARTOES if cid in a["cartoes"]]
    $ cores = {"amostra": "#c7ddcf", "rotulos": "#edd4a0", "feedback": "#c9dceb"}
    vbox:
        spacing 14
        text _("Preparar uma mesa para a mostra") style "nb_documento_titulo" size 30
        hbox:
            spacing 24
            text (_("{n} / 90 min").format(n=minutos)) color ("#9b372e" if minutos > 90 else "#235949") size 34 bold True
            text (_("{n} min além do combinado").format(n=minutos - 90) if minutos > 90 else _("{n} min livres").format(n=90 - minutos)) style "nb_documento_meta" size 24 yalign 0.5
        fixed:
            xsize 960 ysize 112
            add Solid("#e3e6df") xpos 0 ypos 30 xsize 810 ysize 76
            add Solid("#f0d9d5") xpos 810 ypos 30 xsize 135 ysize 76
            for n in range(4):
                text (str(n * 30) + _(" min")) xpos (n * 270) ypos 0 size 20 color "#53645f"
            for indice, (cid, titulo, custo) in enumerate(escolhidos):
                $ inicio = sum(item[2] for item in escolhidos[:indice])
                frame:
                    xpos (inicio * 9) ypos 34
                    xsize (custo * 9 - 4) ysize 68
                    padding (10, 8)
                    background Solid(cores[cid])
                    text titulo color "#243b40" size 23 bold True
            add Solid("#973c35") xpos 808 ypos 27 xsize 3 ysize 82
        hbox:
            spacing 12
            for cid, titulo, custo in UNIVERSIDADE_CARTOES:
                button:
                    xsize 320 ysize 112
                    padding (15, 12)
                    background Solid(cores[cid] if cid in a["cartoes"] else "#ffffff")
                    hover_background Solid("#d6e4df")
                    id ("uni_cartao_" + cid)
                    alt (__(titulo) + ", " + str(custo) + _(" minutos") + (_(", escolhido") if cid in a["cartoes"] else _(", fora desta tarde")))
                    sensitive bool(a["modo"])
                    action Function(ui_manter_tela, universidade_experimentar, "cartao", cid)
                    vbox:
                        spacing 5
                        text titulo color "#243b40" size (27 if texto_maior_ativo() else 24) bold True
                        text (str(custo) + _(" min") + (_(" · escolhido") if cid in a["cartoes"] else _(" · fora do plano"))) color "#405a54" size 22
        text (_("O plano ultrapassa a linha vermelha. Retire um cartão ou renegocie antes de prometer.") if minutos > 90 else _("Clique nos cartões para incluir ou retirar tarefas. A linha marca o prazo combinado.")) style "nb_documento_texto" size 24

screen universidade_aula():
    modal True
    zorder 140
    $ a = universidade_atividade
    $ dado = UNIVERSIDADE_TEMAS[a["tema"]]
    $ tam = 32 if texto_maior_ativo() else 27
    key "game_menu" action Return("adiada")
    add Solid("#07131bd9")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1840 ysize 1020
        padding (30, 22)
        vbox:
            spacing 15
            hbox:
                spacing 24
                text _("Aula aberta · uma ideia para experimentar") style "nb_titulo" size 40 xsize 1400
                text _("Encontro\nde 60 min") style "nb_dica" size 23
            hbox:
                spacing 15
                for tema, tema_dados in UNIVERSIDADE_TEMAS.items():
                    textbutton tema_dados["titulo"]:
                        style "nb_botao"
                        xsize 575
                        text_size 23
                        selected a["tema"] == tema
                        id ("uni_tema_" + tema)
                        action Function(ui_manter_tela, universidade_iniciar, tema)
            hbox:
                spacing 24
                frame:
                    style "nb_cartao"
                    xsize 630 ysize 460
                    padding (22, 20)
                    viewport:
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        style_prefix "nb"
                        vbox:
                            xsize 565
                            spacing 18
                            text dado["pergunta"] style "nb_texto" size tam
                            for modo, titulo in UNIVERSIDADE_MODOS:
                                textbutton titulo:
                                    style "nb_botao"
                                    xfill True
                                    selected a["modo"] == modo
                                    id ("uni_modo_" + modo)
                                    action Function(ui_manter_tela, universidade_modo, modo)
                            textbutton _("Resolver comigo"):
                                style "nb_botao"
                                xfill True
                                id "uni_resolver"
                                alt _("Mostra uma solução e resolve este desafio para você continuar.")
                                action Function(ui_manter_tela, universidade_modo, "exemplo")
                            text a["feedback"] style "nb_texto" size tam id "uni_feedback"
                frame:
                    style "nb_documento"
                    xsize 1110 ysize 460
                    padding (26, 20)
                    viewport:
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        style_prefix "nb"
                        vbox:
                            xsize 1010
                            if a["tema"] == "hierarquia":
                                use universidade_folha_hierarquia(a, tam)
                            elif a["tema"] == "criterio":
                                use universidade_folha_criterio(a, tam)
                            else:
                                use universidade_folha_capacidade(a, tam)
            text _("Que ideia você quer guardar?") style "nb_secao" size 27
            hbox:
                spacing 20
                for ideia, titulo in dado["ideias"]:
                    textbutton titulo:
                        style "nb_botao"
                        text_size 25
                        selected a["ideia"] == ideia
                        id ("uni_ideia_" + ideia)
                        action Function(ui_manter_tela, universidade_ideia, ideia)
            hbox:
                spacing 24
                textbutton _("Guardar ideia e encerrar"):
                    style "nb_botao"
                    text_size 25
                    sensitive universidade_pode_concluir()
                    id "uni_concluir"
                    action [Function(ui_manter_tela, universidade_concluir), Return("concluida")]
                textbutton _("Guardar e levar ao projeto"):
                    style "nb_botao"
                    text_size 25
                    sensitive universidade_pode_concluir()
                    id "uni_concluir_apoiar"
                    action [Function(ui_manter_tela, universidade_concluir, True), Return("concluida")]
                textbutton _("Deixar para depois · Esc"):
                    style "nb_botao"
                    text_size 25
                    id "uni_adiar"
                    action Return("adiada")
            text _("Guarde sua ideia no caderno. Depois, experimente-a na bancada do estágio.") style "nb_dica" size 22

screen universidade_apoio(rota):
    modal True
    zorder 155
    $ tam = 32 if texto_maior_ativo() else 27
    key "game_menu" action Hide("universidade_apoio")
    add Solid("#000000ba")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1440 ysize 940
        vbox:
            spacing 20
            text _("Ideias da aula · apoio opcional") style "nb_titulo"
            text UNIVERSIDADE_APOIO[rota] style "nb_texto" size tam
            viewport:
                yfill True
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    xsize 1270
                    spacing 20
                    if not universidade_caderno.get(rota):
                        text _("Você ainda não guardou uma ideia da aula aberta. Pode continuar a bancada com o apoio da equipe; a aula não é obrigatória.") style "nb_texto" size tam
                    for tema, nota in universidade_caderno.get(rota, {}).items():
                        frame:
                            style "nb_cartao"
                            vbox:
                                spacing 14
                                text UNIVERSIDADE_TEMAS[tema]["titulo"] style "nb_secao" size tam
                                text UNIVERSIDADE_TEMAS[tema]["nota"] style "nb_texto" size tam
                                textbutton (_("Apoio preparado · faça a próxima operação") if tema in universidade_apoios.get(rota, set()) else _("Levar esta ideia à próxima operação")):
                                    style "nb_botao"
                                    text_size tam
                                    id ("uni_apoio_" + tema)
                                    action Function(ui_manter_tela, universidade_apoiar, tema, rota)
                                if tema == "capacidade":
                                    text _("A aplicação acontece ao conferir um planejamento real. Esta bancada não muda o prazo por você.") style "nb_dica" size 24
                                if nota["aplicacao"]:
                                    text _("Primeira aplicação acompanhada guardada. Ela não aprova a revisão atual do produto.") style "nb_dica" size 24
            textbutton _("Voltar à bancada · Esc"):
                style "nb_botao"
                id "uni_apoio_voltar"
                action Hide("universidade_apoio")
