# Caso da reserva (Startup, semana 6, terça): "Desistir da troca" com e sem reserva original.
# A cena st_16 só chama o label abaixo. O estado e as regras ficam em logic/oficina_trocado.rpy.

label st_reserva_transferencia:
    if st_reserva_resumo()["estado"] == "concluido":
        return
    $ renpy.dynamic("rw_audio_activity", "_st_res", "_st_resumo")
    show st_qualidade thinking at center_zoom
    with dissolve
    st_qualidade "Ah, antes que eu vá embora! Sexta tem o segundo teste com o pessoal do primeiro ano. Você viu que na agenda da sala de teste agora tem um botão de \"Desistir da troca\"?"
    st_qualidade "Ninguém testou ainda. São uns vinte minutos, e ninguém é obrigado. Quer olhar comigo?"

    menu:
        "Olhar a agenda da sala com [NOME_ST_QUALIDADE].":
            pass
        "Deixar com [NOME_ST_QUALIDADE].":
            st_qualidade "Beleza. Eu mesma confiro a agenda da sala antes de sexta."
            hide st_qualidade
            with dissolve
            return

    $ st_reserva_iniciar()
    $ st_reserva_cobrar_tempo()
    st_qualidade "Imagina a sala reservada na quinta, às 18h30. Alguém pede para trocar para as 19h e, no meio do caminho, desiste."
    st_qualidade "Antes de rodar, aposta: o que sobra? E se não houvesse reserva nenhuma antes do pedido, o que sobraria?"
    hide st_qualidade
    with dissolve

    $ rw_audio_activity = True
    window hide
    call screen st_reserva_tela
    window auto

    $ _st_res = st_reserva_guardar()
    $ _st_resumo = st_reserva_resumo()
    show st_qualidade neutral at center_zoom
    with dissolve

    if _st_resumo["estado"] == "nao_feito":
        st_qualidade "Sem problema. Eu mesma confiro a agenda da sala antes de sexta."
    elif _st_res != "concluido":
        st_qualidade "Rodou, mas ainda falta provar a versão corrigida nas duas situações. Deixo como pendente. Não vou dizer ao [NOME_ST_MOBILE] que a troca está testada."
    else:
        if _st_resumo["defeito_visto"]:
            st_qualidade "Olha só: com a reserva das 18h30, a versão da equipe mostrava Cancelado e perdia o horário. Sem reserva, passava lisa."
            st_qualidade "Se a gente só tivesse testado sem reserva, ia achar que estava tudo certo."
        else:
            st_qualidade "Na versão corrigida, as 18h30 ficam e, sem reserva, continua sem. Só não vimos o defeito acontecer. Da próxima, roda a antiga antes: ele só aparece com reserva."
        if _st_resumo["previu_certo"]:
            st_qualidade "E você apostou certo de primeira."
        else:
            st_qualidade "Você tinha apostado que ia acontecer outra coisa, né? Por isso eu gosto de perguntar antes. Aí fica mais fácil perceber quando dá errado."
        if st_reserva_acesso() == "aula":
            st_qualidade "Lembra da folha da aula? O que o Cancelar do gasto e o Desistir da troca têm em comum?"
            menu:
                "Os dois têm que deixar tudo como estava antes do pedido.":
                    $ st_reserva_registrar_relacao(True)
                    st_qualidade "Isso! Se a sala já tava reservada, continua reservada. Se não tinha reserva, continua sem nenhuma."
                "Os dois sempre apagam o item. Só muda o botão.":
                    $ st_reserva_registrar_relacao(False)
                    st_qualidade "Se fosse isso, o almoço e a sala teriam sumido. A gente conferiu o contrário."
                    st_qualidade "Se já tinha reserva, ela tem que continuar lá. Se não tinha, continua sem reserva."
                "Nos dois, o aviso na tela basta. Não preciso olhar a lista.":
                    $ st_reserva_registrar_relacao(False)
                    st_qualidade "O aviso dizia “Cancelado”. E a lista? E a agenda da sala? É lá que dá pra ver se ficou tudo como antes."
                    st_qualidade "Se já tinha reserva, ela tem que continuar lá. Se não tinha, continua sem reserva."
        else:
            st_qualidade "Quando você for testar um Cancelar em outro lugar, faz assim também. Depois que a pergunta fechar, olha a lista e confere se ficou tudo como estava antes. Só pelo aviso não dá pra saber."

    hide st_qualidade
    with dissolve
    return


screen st_reserva_caso(caso, titulo, linhas, tam, editando):
    $ estado = st_reserva
    $ ultima = estado["tentativas"][-1] if estado["tentativas"] else None
    frame:
        style "nb_cartao"
        xsize 820
        vbox:
            spacing 12
            text titulo style "nb_secao" size (tam + 2)
            for linha in linhas:
                text linha style "nb_texto" size tam
            if ultima:
                # O resultado vem antes das previsões; elas recolhem depois de rodar.
                add Solid("#d5ccef") ysize 2
                text _("Aviso do app · Cancelado") style "nb_texto" size tam bold True id ("st_reserva_aviso_" + caso)
                text (__("Resultado visível ({versao}): {texto}").format(
                    versao=(__("equipe") if ultima["versao"] == "equipe" else __("corrigida")),
                    texto=st_reserva_texto(ultima["resultado"][caso]))) style "nb_texto" size tam bold True id ("st_reserva_resultado_" + caso)
                text (_("Voltou ao que existia · passou") if ultima["app_ok"][caso]
                    else _("Não voltou ao que existia · falhou")) style "nb_texto" size tam
                text (__("Sua previsão: {texto} · estava certa.") if ultima["previsao_ok"][caso]
                    else __("Sua previsão: {texto} · era outra.")).format(
                    texto=__(dict(ST_RESERVA_OPCOES[caso])[ultima["previsao"][caso]])) style "nb_texto" size tam
                if not editando[caso]:
                    textbutton _("Mudar previsão"):
                        style "miudo_botao"
                        text_size tam
                        id ("st_reserva_mudar_" + caso)
                        action ToggleDict(editando, caso)
            if not ultima or editando[caso]:
                text _("Ao tocar em Desistir da troca, o que deve sobrar?") style "nb_texto" size tam bold True
                for codigo, texto in ST_RESERVA_OPCOES[caso]:
                    textbutton texto:
                        style "miudo_botao"
                        text_size tam
                        id ("st_reserva_prever_" + caso + "_" + codigo)
                        selected estado["previsoes"].get(caso) == codigo
                        action Function(ui_manter_tela, st_reserva_prever, caso, codigo)

screen st_reserva_tela():
    modal True
    zorder 130
    $ estado = st_reserva
    $ tam = 34 if texto_maior_ativo() else 30
    default editando = {"com": False, "sem": False}
    key "K_s" action ShowMenu("save")
    key "game_menu" action Return()
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1760
        ysize 1020
        vbox:
            spacing 12
            hbox:
                spacing 24
                vbox:
                    xsize 1160
                    text _("Agenda da sala de teste") style "nb_titulo"
                    text _("Amostra fictícia. Nada aqui muda a sua agenda, o caderno ou a entrega.") style "nb_dica" size 26
                textbutton _("Material de apoio"):
                    style "miudo_botao"
                    text_size 24
                    id "st_reserva_universidade"
                    action Show("universidade_apoio", rota="startup")
            viewport:
                style_prefix "nb"
                xsize 1680
                ysize 590
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vbox:
                    xsize 1620
                    spacing 18
                    hbox:
                        spacing 28
                        use st_reserva_caso("com", _("Com reserva · quinta, 18h30"),
                            [_("Reserva atual: 18h30."), _("Pedido de troca: 19h.")], tam, editando)
                        use st_reserva_caso("sem", _("Sem reserva · pedido novo"),
                            [_("Reserva atual: nenhuma."), _("Pedido de reserva: 19h.")], tam, editando)
                    if not set(estado["previsoes"]) == set(ST_RESERVA_OPCOES):
                        text _("Escolha uma previsão em cada situação para poder rodar.") style "nb_dica" size (tam - 4)
                    if estado["dica"]:
                        text st_reserva_dica_texto() style "nb_dica" size tam
            text estado["feedback"]:
                style "nb_texto"
                id "st_reserva_feedback"
                size tam
                ysize 100
            # Versão e botão de rodar ficam fora da rolagem: o resultado cresce a lista acima.
            hbox:
                spacing 22
                textbutton _("Versão da equipe"):
                    style "miudo_botao"
                    text_size tam
                    id "st_reserva_versao_equipe"
                    selected estado["versao"] == "equipe"
                    action Function(ui_manter_tela, st_reserva_versao, "equipe")
                textbutton _("Versão corrigida"):
                    style "miudo_botao"
                    text_size tam
                    id "st_reserva_versao_corrigida"
                    selected estado["versao"] == "corrigida"
                    action Function(ui_manter_tela, st_reserva_versao, "corrigida")
                textbutton _("Rodar nas duas situações"):
                    style "miudo_botao"
                    text_size tam
                    id "st_reserva_rodar"
                    sensitive set(estado["previsoes"]) == set(ST_RESERVA_OPCOES)
                    alt _("Roda Desistir da troca nas duas situações e compara com a sua previsão. Exige uma previsão em cada situação.")
                    action [Function(ui_manter_tela, st_reserva_rodar), SetDict(editando, "com", False), SetDict(editando, "sem", False)]
            hbox:
                spacing 22
                if not estado["dica"]:
                    textbutton _("Ver uma dica"):
                        style "miudo_botao"
                        text_size tam
                        id "st_reserva_dica"
                        alt _("Mostra uma dica. Ela fica registrada e não muda sua previsão.")
                        action Function(ui_manter_tela, st_reserva_dica)
                textbutton (_("Concluir e voltar") if st_reserva_pronto() else _("Guardar pendente e voltar")):
                    style "miudo_botao"
                    text_size tam
                    id "st_reserva_guardar"
                    action Return()
                textbutton _("Salvar jogo"):
                    style "miudo_botao"
                    text_size tam
                    action ShowMenu("save")
            text _("Tab/setas e Enter: escolher · Page Up/Down: rolar · Esc: voltar · S: salvar") style "nb_dica" size 24
