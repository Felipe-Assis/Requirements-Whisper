# Calendário: cabeçalho e retorno ficam fora da rolagem.
screen agenda_semanal(semana=None, fechar_com_return=False, voltar=None):
    modal True
    zorder 180
    default pagina = semana if semana is not None else agenda_semana_visivel()
    default historico = False
    $ estado = agenda_estado_tela(pagina)
    $ tamanho = 32 if texto_maior_ativo() else 27
    add PAINEL_VEU
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1740
        ysize 1000
        padding (40, 28)
        fixed:
            $ fechar = Return() if fechar_com_return else Hide("agenda_semanal")
            $ destino = voltar or (_("Voltar à conversa") if fechar_com_return else _("Voltar ao notebook"))
            use painel_cabecalho(__("Agenda · semana {n}").format(n=pagina), fechar, "agenda_fechar", __("{destino} (Esc)").format(destino=__(destino))):
                hbox:
                    spacing 12
                    # Limpar o histórico na troca não significa que a semana já esteja selecionada.
                    textbutton _("Anterior") style "painel_botao" text_size menu_tam() selected False sensitive pagina > 1 action [SetScreenVariable("pagina", pagina - 1), SetScreenVariable("historico", False)]
                    textbutton _("Próxima") style "painel_botao" text_size menu_tam() selected False sensitive pagina < 8 action [SetScreenVariable("pagina", pagina + 1), SetScreenVariable("historico", False)]
            text agenda_motivo_semana(pagina) style "nb_dica" size tamanho ypos 85 xmaximum 1600
            if not any(agenda_noite_disponivel(pagina, noite) for noite in AGENDA_NOITES):
                text agenda_proxima_oportunidade(pagina) style "nb_dica" size (tamanho - 2) ypos 130 xmaximum 1600
            hbox:
                ypos 180
                spacing 24
                for noite in AGENDA_NOITES:
                    vbox:
                        xsize 780
                        text agenda_noite_nome(noite) style "nb_titulo" size 38
                        text agenda_cabecalho_noite(pagina, noite, estado) style "nb_dica" size tamanho
            viewport:
                ypos 282
                ysize 568
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    spacing 18
                    hbox:
                        spacing 24
                        for noite in AGENDA_NOITES:
                            frame:
                                style "nb_documento"
                                xsize 780
                                padding (28, 24)
                                vbox:
                                    spacing 12
                                    use agenda_noite_conteudo(pagina, noite, estado, AGENDA_PAPEL, tamanho, 28, 680)
                    if agenda_pendente(pagina):
                        text (__("Mudança a combinar. O acordo anterior continua valendo até você falar com {nome}.").format(nome=agenda_mentora_nome())) style "nb_texto" size tamanho xmaximum 1540
                    textbutton (_("Ocultar notas históricas") if historico else _("Ver notas históricas")) style "painel_botao" text_size menu_tam() action ToggleScreenVariable("historico")
                    if historico:
                        text _("Reservar não custa minutos nem energia e não marca presença. Mudar uma combinação exige nova conversa. Participar usa o custo da atividade; acordos antigos sem noite jogável são apenas consulta.") style "nb_texto" size tamanho xmaximum 1540
            text _("Reservar organiza a noite. Comparecer registra a atividade e cobra seu custo.") style "nb_dica" size tamanho ypos 876

# O que vale para uma noite, dentro da folha. "e" diz os estilos: papel, na tela cheia, ou caderno, no notebook.
screen agenda_noite_conteudo(pagina, noite, estado, e, tam, tam_botao, largura, tam_faixa=24):
    if noite == "quinta" and agenda_editavel(pagina, noite) and not estado["quinta_autorizada"]:
        textbutton _("Pedir o grupo na quinta") style e["botao"] text_size tam_botao id "agenda_pedir_quinta" sensitive not estado["pedido_quinta"] action Function(ui_manter_tela, agenda_solicitar_quinta, pagina)
    if agenda_noite_disponivel(pagina, noite) and noite in estado["reservas"]:
        use agenda_faixa_horarios(estado["reservas"].get(noite), agenda_janela(pagina, noite), e, tam_faixa, largura)
    if agenda_editavel(pagina, noite):
        if noite in estado["reservas"]:
            text agenda_efeito(estado["reservas"][noite]) style e["meta"] size tam xmaximum largura + 20
            textbutton _("Liberar reserva") style e["botao"] text_size tam_botao id ("agenda_liberar_" + noite) action Function(ui_manter_tela, agenda_liberar, pagina, noite)
        else:
            if noite == "terca" or estado["quinta_autorizada"]:
                text agenda_efeito("grupo") style e["meta"] size tam xmaximum largura + 20
                textbutton _("Reservar estudo em grupo") style e["botao"] text_size tam_botao id ("agenda_grupo_" + noite) action Function(ui_manter_tela, agenda_reservar, pagina, noite, "grupo")
            if noite == "quinta":
                text agenda_efeito("aula") style e["meta"] size tam xmaximum largura + 20
                textbutton _("Reservar aula") style e["botao"] text_size tam_botao id "agenda_aula_quinta" action Function(ui_manter_tela, agenda_reservar, pagina, noite, "aula")
    if noite == "quinta" and agenda_editavel(pagina, noite):
        text agenda_dica_quinta(pagina, estado) style e["meta"] size tam xmaximum largura + 20
        if agenda_todas_folhas_guardadas():
            textbutton _("Abrir meu caderno · sem gastar tempo nem energia") style e["botao"] text_size tam_botao id "agenda_caderno" action Show("universidade_apoio", rota=current_route(), origem="campus")
    text _("Reserva · sua escolha") style e["titulo"] size tam
    text agenda_resumo_escolha(estado["reservas"].get(noite)) style e["texto"] size tam
    text (__("Combinado com {nome}").format(nome=agenda_mentora_nome())) style e["titulo"] size tam
    text (agenda_resumo_escolha(estado["acordo"].get(noite)) if estado["acordo"] is not None else _("Nada combinado ainda")) style e["texto"] size tam
    if noite in estado["realizadas"]:
        text (_("Presença registrada: ") + agenda_resumo_escolha(estado["realizadas"][noite])) style e["texto"] size tam bold True
    elif noite in estado["fechadas"]:
        text (_("Ausência · compromisso reservado não realizado") if agenda_falta_noite(pagina, noite) else _("Noite encerrada · sem presença registrada")) style e["texto"] size tam xmaximum largura + 20

screen agenda_faixa_horarios(atividade, janela, e, tam, largura):
    # Escala da reserva, não uma barra de tempo já gasto.
    $ minutos = 60 if atividade == "aula" else (45 if atividade == "grupo" else 0)
    vbox:
        spacing 6
        fixed:
            xsize largura
            ysize (tam + 6)
            text janela.split("–")[0] style e["meta"] size (tam - 2) xalign 0.0
            text janela.split("–")[1] style e["meta"] size (tam - 2) xalign 1.0
        fixed:
            xsize largura
            ysize 56
            add Solid("#dce8e1") xysize (largura, 56)
            if minutos:
                add Solid("#235949") xysize (int(largura * minutos / 90.0), 56)
                text (_("Reservado · ") + str(minutos) + _(" min")) style e["texto"] color "#fffdf7" size tam xpos 16 yalign 0.5
            else:
                text _("Janela livre · 90 min") style e["texto"] size tam xpos 16 yalign 0.5
        text _("Duração prevista · uma atividade por noite") style e["meta"] size (tam - 2)

label agenda_conversa(semana):
    # A mentora só entra quando há pedido ou mudança; recusar não tira nada.
    $ renpy.dynamic("agenda_mentor", "agenda_quinta_aceita", "agenda_mudanca", "agenda_falas", "agenda_fala")
    $ agenda_mentor = getattr(store, AGENDA_MENTORES[current_route()])
    $ agenda_falas = AGENDA_FALAS_MENTORA[current_route()]
    $ agenda_quinta_aceita = False
    if agenda_estado(semana)["pedido_quinta"]:
        # A pergunta fica na tela junto das respostas, na voz da mentora da rota.
        $ renpy.say(agenda_mentor, __(agenda_falas["pedido"]), interact=False)
        $ agenda_quinta_aceita = renpy.display_menu([(__("Quero poder escolher o grupo na quinta"), True), (__("Retirar o pedido"), False)])
        $ agenda_renegociar_quinta(semana, agenda_quinta_aceita)
        $ renpy.say(agenda_mentor, __(agenda_falas["aceito" if agenda_quinta_aceita else "retirado"]))
    if agenda_quinta_aceita:
        window hide
        call screen agenda_semanal(semana, fechar_com_return=True)
        window auto
    if agenda_pendente(semana):
        $ agenda_mudanca = agenda_descrever_mudanca(semana)
        menu:
            "[agenda_mudanca]"
            "Confirmar a semana":
                $ agenda_fala = agenda_fala_confirmacao(semana)
                $ agenda_confirmar(semana)
                $ renpy.say(agenda_mentor, agenda_fala)
            "Combinar depois":
                $ renpy.say(agenda_mentor, __(agenda_falas["depois"]))
    return

label agenda_planejar_proxima(semana):
    # Virada de semana: uma passagem com o compromisso. Rever e conversar só
    # aparecem quando há noite para decidir ou mudança a combinar.
    $ agenda_preparar_semana(semana)
    $ renpy.dynamic("agenda_virada_escolha")
    $ agenda_virada_escolha = None
    while agenda_virada_escolha != "comecar":
        window hide
        call screen agenda_virada(semana)
        window auto
        $ agenda_virada_escolha = _return if _return in ("rever", "mentora") else "comecar"
        if agenda_virada_escolha == "rever":
            window hide
            call screen agenda_semanal(semana, fechar_com_return=True)
            window auto
            if agenda_pendente(semana):
                call agenda_conversa(semana) from _agenda_conversa_passagem
        elif agenda_virada_escolha == "mentora":
            call agenda_conversa(semana) from _agenda_conversa_virada
    return

screen agenda_virada(semana):
    modal True
    zorder 180
    $ abertura = agenda_abertura(semana)
    $ tam = 32 if texto_maior_ativo() else 27
    add PAINEL_VEU
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1300
        padding (40, 32)
        vbox:
            spacing 18
            text abertura["titulo"] style "nb_titulo" xmaximum 1220
            text abertura["noites"] style "nb_dica" size tam xmaximum 1220
            frame:
                style "nb_cartao"
                xfill True
                padding (26, 22)
                vbox:
                    spacing 10
                    text agenda_mentora_nome() style "nb_secao" size tam
                    text ("“" + abertura["fala"] + "”") style "nb_texto" size tam xmaximum 1160 substitute False
                    if abertura["aviso"]:
                        text ("“" + abertura["aviso"] + "”") style "nb_texto" size tam xmaximum 1160 substitute False
            if abertura["proxima"]:
                text abertura["proxima"] style "nb_dica" size (tam - 4) xmaximum 1220
            if abertura["decisao"]:
                text _("Reservar não gasta tempo nem energia. Faltar a uma noite não impede você de terminar o estágio.") style "nb_dica" size (tam - 4) xmaximum 1220
                textbutton _("Rever as noites") style "painel_botao" text_size tam id "agenda_virada_rever" action Return("rever")
            if abertura["pendente"]:
                textbutton (__("Falar com {nome}").format(nome=agenda_mentora_nome())) style "painel_botao" text_size tam id "agenda_virada_mentora" action Return("mentora")
            textbutton (__("Começar a semana {n}").format(n=semana)) style "painel_botao" text_size tam id "agenda_virada_comecar" action Return("comecar")

label agenda_noite(semana, noite, mesmo_dia=False):
    if not agenda_noite_disponivel(semana, noite):
        return
    if im_bloco_concluido(semana, noite):
        return
    $ cena_dia(noite)
    $ renpy.dynamic("agenda_desl")
    if persistent.im_pular:
        if not mesmo_dia:
            $ set_time(*_im_hm(AGENDA_INICIO))
        else:
            $ agenda_desl = agenda_saida()
            if agenda_desl is not None:
                $ advance_minutes(agenda_desl["hora_fim"] - agenda_desl["hora_ini"])
        $ im_iniciar(semana, bloco=noite)
        $ im_pular(semana)
        $ agenda_fechar_noite(semana, noite)
        $ im_encerrar(semana)
        return
    $ renpy.dynamic("agenda_musica", "agenda_sair", "agenda_marcado")
    $ agenda_musica = renpy.music.get_playing()
    if not mesmo_dia:
        $ set_time(*_im_hm(AGENDA_INICIO))
        # O mesmo cartão que abre os outros dias; no mesmo dia, o trajeto já conta a mudança.
        scene black
        with fade
        call im_indicador_dia(noite, semana, "campus_sala_noite", _("Campus")) from _agenda_cartao_campus
    else:
        $ agenda_desl = agenda_saida()
        if agenda_desl is not None:
            call im_trajeto_telas(agenda_desl) from _agenda_trajeto_campus
            $ advance_minutes(agenda_desl["hora_fim"] - agenda_desl["hora_ini"])
    $ im_iniciar(semana, bloco=noite)
    call cenario_chegada("predio_projeto", dia=noite) from _cenario_chegada_noite
    scene bg campus_sala_noite
    $ cena_olhar_adereco_mostrar("campus_noite")
    with fade
    "{i}Você chega à sala de estudo com noventa minutos livres. Alguém deixou um bloquinho de post-its ao lado de um livro aberto. Você ainda decide se fica.{/i}"
    if agenda_pendente(semana):
        $ renpy.say(None, __("{{i}}Sua agenda mudou. O acordo anterior ainda está no notebook. Você pode rever a reserva na agenda e falar com {nome} na próxima conversa.{{/i}}").format(nome=agenda_mentora_nome()))
    $ agenda_sair = False
    while im_opcoes(semana) and not agenda_sair:
        window hide
        call screen im_noite_escolha(semana, noite)
        window auto
        $ agenda_sair = _return == "encerrar"
        if _return == "olhar":
            # Olhar a sala não gasta minutos nem conta presença.
            $ agenda_marcado = cena_olhar_feito("campus_noite", "marcar")
            call cena_olhar("campus_noite") from _cena_olhar_campus_noite
            if not agenda_marcado and cena_olhar_feito("campus_noite", "marcar"):
                "{i}A tira amarela fica para fora do livro. Seja qual for a escolha da noite, você sabe por onde recomeçar.{/i}"
        elif not agenda_sair:
            call im_executar(semana, _return) from _agenda_executar_noite
    if agenda_compromisso(semana, noite) and noite not in agenda_estado(semana)["realizadas"]:
        "{i}Você não participou do compromisso reservado. A falta fica no calendário. Na próxima conversa, dá para organizar outra ocasião.{/i}"
    "{i}A noite no campus termina, e você volta para casa.{/i}"
    scene black
    with fade
    $ agenda_fechar_noite(semana, noite)
    $ im_encerrar(semana)
    $ im_restaurar_musica(agenda_musica)
    return

init python:
    AGENDA_PAPEL = {"titulo": "nb_documento_titulo", "texto": "nb_documento_texto", "meta": "nb_documento_meta", "botao": "painel_botao"}

    def agenda_estado_tela(semana):
        return agenda_estado(semana, criar=False) or {"reservas": {}, "acordo": None, "realizadas": {},
            "pedido_quinta": False, "fechadas": [], "quinta_autorizada": False}

    def agenda_cabecalho_noite(semana, noite, estado):
        if not agenda_noite_disponivel(semana, noite):
            return __("Sem atividade marcada")
        janela = agenda_janela(semana, noite)
        if noite in estado["realizadas"]:
            return __("{janela} · presença registrada").format(janela=janela)
        if noite in estado["fechadas"]:
            return __("{janela} · noite encerrada").format(janela=janela)
        return __("{janela} · disponível").format(janela=janela)

    def agenda_noite_opcoes_tela(semana):
        # Ids estáveis por ação para teclado, testes e leitores de tela.
        vistos = {}
        linhas = []
        for opcao in im_opcoes(semana, todas=True):
            n = vistos.get(opcao["acao"], 0)
            vistos[opcao["acao"]] = n + 1
            linhas.append((("noite_" + opcao["acao"]) + (("_%d" % n) if n else ""), opcao))
        return linhas

    def agenda_noite_nota_aula(opcao):
        if opcao["acao"] != "aula":
            return ""
        tema = universidade_tema_inicial()
        if tema is None:
            return "\n" + __("Todas as folhas já estão no caderno · a aula não cria nota nova")
        return "\n" + __("Folha nova nesta aula: {titulo}").format(titulo=__(UNIVERSIDADE_TEMAS[tema]["titulo"]))

# Esc abre o menu do jogo e volta a esta escolha com os mesmos minutos e a
# mesma reserva. Só o botão explícito encerra a noite.
screen im_noite_escolha(semana, noite):
    modal True
    zorder 180
    default confirmar_saida = False
    default confirmar_aula = None
    $ estado = agenda_estado(semana, criar=False) or {"realizadas": {}}
    $ compromisso = agenda_compromisso(semana, noite)
    $ realizada = estado["realizadas"].get(noite)
    $ falta = bool(compromisso and not realizada)
    $ folhas = len(universidade_caderno.get(current_route(), {}))
    $ custo_min, custo_energia = universidade_custo_aula()
    $ tam = 34 if texto_maior_ativo() else 28
    frame:
        style "nb_painel"
        xalign 0.5
        yalign 0.5
        xsize 1300
        ysize 900
        vbox:
            spacing 16
            hbox:
                xfill True
                text (__("Semana {n} · {dia} · campus").format(n=semana, dia=agenda_noite_nome(noite))) style "nb_titulo"
                # No toque não há Esc: o menu abre e volta a esta mesma escolha.
                hbox:
                    xalign 1.0
                    spacing 12
                    textbutton _("Olhar a sala") style "painel_botao" text_size (tam - 6) id "noite_olhar" action Return("olhar")
                    textbutton _("Menu") style "painel_botao" text_size (tam - 6) id "noite_menu" action ShowMenu()
            text (__ ("{n} min disponíveis · fim às {hora}").format(n=im_minutos, hora=im_hora_texto(im_fim))) style "nb_texto"
            if realizada:
                text (__("Presença registrada: {atividade}. O restante da noite é livre.").format(atividade=agenda_resumo_escolha(realizada))) style "nb_dica" size (tam - 4) xmaximum 1220
            elif compromisso:
                text (__("Compromisso desta noite: {atividade}. A presença só conta ao participar.").format(atividade=agenda_resumo_escolha(compromisso))) style "nb_dica" size (tam - 4) xmaximum 1220
            else:
                text _("Sem compromisso para esta noite. A sala continua aberta para descanso e consulta.") style "nb_dica" size (tam - 4) xmaximum 1220
            if confirmar_saida:
                frame:
                    style "nb_cartao"
                    xfill True
                    padding (26, 22)
                    vbox:
                        spacing 16
                        text _("Encerrar a noite sem participar?") style "nb_secao" size tam
                        text (__("Se você voltar para casa agora, fica uma falta em “{atividade}”. Você não gasta tempo nem energia com essa atividade. O estágio segue, e dá para combinar outro dia com {nome}.").format(atividade=agenda_resumo_escolha(compromisso), nome=agenda_mentora_nome())) style "nb_texto" size tam xmaximum 1180
                        textbutton _("Encerrar e voltar para casa") style "painel_botao" text_size tam id "noite_encerrar_confirmar" action Return("encerrar")
                        textbutton _("Continuar no campus") style "painel_botao" text_size tam id "noite_continuar" action SetScreenVariable("confirmar_saida", False)
            elif confirmar_aula is not None:
                frame:
                    style "nb_cartao"
                    xfill True
                    padding (26, 22)
                    vbox:
                        spacing 16
                        text _("Revisitar a aula aberta?") style "nb_secao" size tam
                        text (__("Todas as folhas da aula já estão no seu caderno. Entrar usa {n} min e {e} de energia para rever o encontro, sem criar uma nota nova.").format(n=custo_min, e=custo_energia)) style "nb_texto" size tam xmaximum 1180
                        text _("Consultar as folhas e preparar uma ideia para o estágio não usa tempo nem energia.") style "nb_texto" size tam xmaximum 1180
                        textbutton (__("Entrar na aula · {n} min").format(n=custo_min)) style "painel_botao" text_size tam id "noite_aula_confirmar" action Return(confirmar_aula)
                        textbutton _("Consultar as folhas · sem custo") style "painel_botao" text_size tam id "noite_aula_consultar" action Show("universidade_apoio", rota=current_route(), origem="campus")
                        textbutton _("Voltar às opções da noite") style "painel_botao" text_size tam id "noite_aula_voltar" action SetScreenVariable("confirmar_aula", None)
            else:
                viewport:
                    mousewheel True
                    draggable True
                    arrowkeys True
                    scrollbars "vertical"
                    style_prefix "nb"
                    ysize (420 if folhas else 500)
                    vbox:
                        spacing 12
                        for wid, opcao in agenda_noite_opcoes_tela(semana):
                            textbutton (agenda_rotulo_atividade(opcao) + "\n" + opcao["detalhe"] + ((" · " + opcao["motivo"]) if opcao["motivo"] else "") + agenda_noite_nota_aula(opcao)):
                                style "painel_botao"
                                text_size tam
                                text_xmaximum 1150
                                xfill True
                                id wid
                                sensitive opcao["ok"]
                                action (SetScreenVariable("confirmar_aula", opcao["valor"]) if opcao["acao"] == "aula" and agenda_todas_folhas_guardadas() else Return(opcao["valor"]))
                if folhas:
                    textbutton _("Consultar as folhas da aula · sem custo") style "painel_botao" text_size (tam - 4) id "noite_consultar" action Show("universidade_apoio", rota=current_route(), origem="campus")
                textbutton _("Encerrar a noite") style "painel_botao" text_size (tam - 4) id "noite_encerrar" action (SetScreenVariable("confirmar_saida", True) if falta else Return("encerrar"))
                text (_("Sair agora registra uma falta. Não custa minutos nem energia.") if falta else __("Você volta para casa; os {n} min que sobram não são usados.").format(n=im_minutos)) style "nb_dica" size (tam - 6) xmaximum 1220

label campus_descansar:
    "{i}Você fecha o caderno, bebe água e descansa por uma hora.{/i}"
    return
