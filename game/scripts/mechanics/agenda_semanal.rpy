# Calendário do notebook: duas noites, reserva e acordo lado a lado.
screen agenda_semanal(semana=None, fechar_com_return=False):
    modal True
    zorder 180
    default pagina = semana if semana is not None else agenda_semana_visivel()
    $ estado = agenda_estado(pagina, criar=False) or {"reservas": {}, "acordo": None, "realizadas": {}, "pedido_quinta": False, "fechadas": [], "quinta_autorizada": False}
    $ tamanho = 32 if texto_maior_ativo() else 27
    add Solid("#070d13ed")
    frame:
        style "nb_painel"
        xalign 0.5
        yalign 0.5
        xsize 1740
        ysize 1000
        padding (36, 28)
        vbox:
            spacing 18
            hbox:
                spacing 20
                text _("Agenda da semana") style "nb_titulo"
                textbutton _("Anterior") style "nb_botao" sensitive pagina > 1 action SetScreenVariable("pagina", pagina - 1)
                text str(pagina) style "nb_titulo"
                textbutton _("Próxima") style "nb_botao" sensitive pagina < 8 action SetScreenVariable("pagina", pagina + 1)
            text _("CAMPUS · PLANEJAMENTO PESSOAL") style "nb_dica"
            text agenda_motivo_semana(pagina) style "nb_dica" size tamanho
            viewport:
                mousewheel True
                draggable True
                arrowkeys True
                scrollbars "vertical"
                style_prefix "nb"
                ysize 605
                vbox:
                    spacing 18
                    hbox:
                        spacing 24
                        for noite in AGENDA_NOITES:
                            frame:
                                style "nb_documento"
                                xsize 750
                                padding (28, 24)
                                vbox:
                                    spacing 12
                                    text agenda_noite_nome(noite) style "nb_documento_titulo" size 38
                                    text agenda_janela(pagina, noite) style "nb_documento_meta" size 24
                                    use agenda_faixa_horarios(estado["reservas"].get(noite), agenda_janela(pagina, noite))
                                    text _("Minha reserva") style "nb_documento_titulo" size tamanho
                                    text agenda_resumo_escolha(estado["reservas"].get(noite)) style "nb_documento_texto" size tamanho
                                    text _("Última combinação com a mentoria") style "nb_documento_titulo" size tamanho
                                    text (agenda_resumo_escolha(estado["acordo"].get(noite)) if estado["acordo"] is not None else _("Ainda não combinado")) style "nb_documento_texto" size tamanho
                                    if noite in estado["realizadas"]:
                                        text (_("Presença registrada: ") + agenda_resumo_escolha(estado["realizadas"][noite])) style "nb_documento_texto" size tamanho bold True
                                    elif noite in estado["fechadas"]:
                                        text _("Noite encerrada · sem presença registrada") style "nb_documento_texto" size tamanho
                                    else:
                                        text _("Presença: a registrar durante o encontro") style "nb_documento_meta" size tamanho
                                    if agenda_editavel(pagina, noite):
                                        if noite in estado["reservas"]:
                                            textbutton _("Liberar reserva") style "nb_botao" id ("agenda_liberar_" + noite) action Function(ui_manter_tela, agenda_liberar, pagina, noite)
                                        else:
                                            if noite == "terca" or estado["quinta_autorizada"]:
                                                textbutton _("Reservar estudo em grupo") style "nb_botao" id ("agenda_grupo_" + noite) action Function(ui_manter_tela, agenda_reservar, pagina, noite, "grupo")
                                            if noite == "quinta":
                                                textbutton _("Reservar curso aberto") style "nb_botao" id "agenda_aula_quinta" action Function(ui_manter_tela, agenda_reservar, pagina, noite, "aula")
                                                if not estado["quinta_autorizada"]:
                                                    textbutton _("Pedir estudo na quinta") style "nb_botao" sensitive not estado["pedido_quinta"] action Function(ui_manter_tela, agenda_solicitar_quinta, pagina)
                    if estado["pedido_quinta"]:
                        text _("Pedido de estudo na quinta: converse com seu mentor para autorizar. A reserva anterior continua valendo.") style "nb_texto" size tamanho
                    if agenda_pendente(pagina):
                        text _("Mudança a combinar. O acordo anterior continua visível até a próxima conversa com seu mentor.") style "nb_texto" size tamanho
                    text _("Reservar não marca presença. Nas semanas de planejamento, as atividades continuam nos encontros do roteiro.") style "nb_dica" size tamanho
            textbutton (_("Voltar à conversa") if fechar_com_return else _("Voltar ao notebook")) style "nb_botao" id "agenda_fechar" action (Return() if fechar_com_return else Hide("agenda_semanal"))
    key "game_menu" action (Return() if fechar_com_return else Hide("agenda_semanal"))

screen agenda_faixa_horarios(atividade, janela):
    # Escala da reserva, não uma barra de tempo já gasto.
    $ minutos = 60 if atividade == "aula" else (45 if atividade == "grupo" else 0)
    vbox:
        spacing 6
        fixed:
            xsize 680
            ysize 30
            text janela.split("–")[0] style "nb_documento_meta" xalign 0.0
            text janela.split("–")[1] style "nb_documento_meta" xalign 1.0
        fixed:
            xsize 680
            ysize 56
            add Solid("#dce8e1") xysize (680, 56)
            if minutos:
                add Solid("#235949") xysize (int(680 * minutos / 90.0), 56)
                text (_("Reservado · ") + str(minutos) + _(" min")) color "#fffdf7" size 24 xpos 16 yalign 0.5
            else:
                text _("Janela livre · 90 min") style "nb_documento_texto" size 24 xpos 16 yalign 0.5
        text _("Duração prevista · uma atividade por noite") style "nb_documento_meta" size 22

label agenda_conversa(semana):
    $ renpy.dynamic("agenda_mentor", "agenda_quinta_aceita", "agenda_mudanca")
    $ agenda_mentor = getattr(store, AGENDA_MENTORES[current_route()])
    $ agenda_quinta_aceita = False
    if agenda_estado(semana)["pedido_quinta"]:
        $ renpy.say(agenda_mentor, _("Você pediu para estudar na quinta. Podemos trocar o curso pelo grupo; a escolha fica no calendário e você ainda pode recusar."))
        menu:
            "Autorizar estudo na quinta, sem mudar a reserva anterior.":
                $ agenda_renegociar_quinta(semana, True)
                $ agenda_quinta_aceita = True
            "Manter a combinação anterior.":
                $ agenda_renegociar_quinta(semana, False)
    if agenda_quinta_aceita:
        $ renpy.say(agenda_mentor, _("Agora você pode escolher o estudo na quinta. Revise a reserva antes de confirmar a combinação."))
        call screen agenda_semanal(semana, fechar_com_return=True)
    if agenda_pendente(semana):
        $ agenda_mudanca = agenda_descrever_mudanca(semana)
        $ renpy.say(agenda_mentor, agenda_mudanca)
        menu:
            "Confirmar a agenda atual.":
                $ agenda_confirmar(semana)
                $ renpy.say(agenda_mentor, _("Combinado. Se precisar mudar, me conta antes. Se faltar, a gente reorganiza; isso não impede você de terminar o estágio."))
            "Deixar para conversar depois.":
                pass
    return

label agenda_planejar_proxima(semana):
    $ agenda_preparar_semana(semana)
    menu:
        "Revisar a agenda da próxima semana.":
            call screen agenda_semanal(semana, fechar_com_return=True)
            "{i}Pelo celular, você combina a agenda com seu mentor. O notebook conserva a reserva atual e a última combinação confirmada.{/i}"
            call agenda_conversa(semana) from _agenda_conversa_passagem
        "Continuar com a agenda atual.":
            pass
    return

label agenda_noite(semana, noite, mesmo_dia=False):
    if not agenda_noite_disponivel(semana, noite):
        return
    if im_bloco_concluido(semana, noite):
        return
    if persistent.im_pular:
        if not mesmo_dia:
            $ set_time(18, 30)
        $ im_iniciar(semana, bloco=noite)
        $ im_pular(semana)
        $ agenda_fechar_noite(semana, noite)
        $ im_encerrar(semana)
        return
    $ renpy.dynamic("agenda_dia", "agenda_musica", "agenda_sair")
    $ agenda_dia = agenda_noite_nome(noite)
    $ agenda_musica = renpy.music.get_playing()
    $ renpy.say(None, __("{dia} · semana {n}\nNoite no campus").format(dia=agenda_dia, n=semana))
    if not mesmo_dia:
        $ set_time(18, 30)
    $ im_iniciar(semana, bloco=noite)
    call cenario_chegada("predio_projeto") from _cenario_chegada_noite
    scene bg campus_sala_noite
    with fade
    "{i}Você chega à sala de estudo. Há noventa minutos livres. A reserva organiza a noite; participar continua sendo uma escolha.{/i}"
    if agenda_pendente(semana):
        "{i}Sua agenda mudou desde a última conversa. O acordo anterior continua no notebook; lembre de combinar a mudança com seu mentor.{/i}"
    $ agenda_sair = False
    while im_opcoes(semana) and not agenda_sair:
        call screen im_noite_escolha(semana, noite)
        $ agenda_sair = _return == "encerrar"
        if not agenda_sair:
            call im_executar(semana, _return) from _agenda_executar_noite
    if not agenda_estado(semana)["realizadas"].get(noite) and agenda_estado(semana)["reservas"].get(noite):
        "{i}Você não participou do compromisso reservado. A falta fica no calendário. Na próxima conversa, dá para organizar outra ocasião.{/i}"
    $ agenda_fechar_noite(semana, noite)
    $ im_encerrar(semana)
    $ im_restaurar_musica(agenda_musica)
    return

screen im_noite_escolha(semana, noite):
    modal True
    frame:
        style "nb_painel"
        xalign 0.5
        yalign 0.5
        xsize 1300
        ysize 850
        vbox:
            spacing 18
            text (agenda_noite_nome(noite) + _(" · campus")) style "nb_titulo"
            text (__ ("{n} min disponíveis · fim às {hora}").format(n=im_minutos, hora=im_hora_texto(im_fim))) style "nb_texto"
            viewport:
                mousewheel True
                draggable True
                arrowkeys True
                scrollbars "vertical"
                style_prefix "nb"
                ysize 520
                vbox:
                    spacing 12
                    for opcao in im_opcoes(semana, todas=True):
                        textbutton (opcao["rotulo"] + " · " + opcao["detalhe"] + ((" · " + opcao["motivo"]) if opcao["motivo"] else "")) style "nb_botao" xfill True sensitive opcao["ok"] action Return(opcao["valor"])
            textbutton _("Encerrar a noite") style "nb_botao" action Return("encerrar")
    key "game_menu" action Return("encerrar")

label campus_descansar:
    "{i}Você fecha o caderno, bebe água e descansa por uma hora. Não é preciso preencher todos os espaços do calendário.{/i}"
    return
