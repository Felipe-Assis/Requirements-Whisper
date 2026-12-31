# A ficha ocupa o papel do notebook; o rastro mostra os efeitos da sequência.
style sa_cadastro_botao is byebyefumo_botao:
    xfill True

style sa_cadastro_botao_text is byebyefumo_botao_text:
    size 28

init python:
    def sa_cadastro_suspender_notebook():
        if not renpy.get_screen("notebook_registros"):
            return None
        navegacao = {campo: renpy.get_screen_variable(campo, screen="notebook_registros")
                     for campo in ("aba", "documento_id", "mensagem_id", "rolagem")}
        renpy.hide_screen("notebook_registros")
        return navegacao

    def sa_cadastro_restaurar_notebook(navegacao):
        if navegacao is None:
            return
        renpy.show_screen("notebook_registros")
        for campo, valor in navegacao.items():
            renpy.set_screen_variable(campo, valor, screen="notebook_registros")

label sa_oficina_cadastro:
    $ renpy.dynamic("rw_audio_activity")
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ sa_cadastro_aberta = True
    show developer_requirements thinking at sa_lugar(right_zoom2)
    if sa_cadastro_provisorio_confirmado():
        developer_requirements "No fluxo alternativo que discutimos, o CPF pode ficar pendente. Nome, data de nascimento e nome da mãe continuam obrigatórios. Vamos conferir isso na cópia."
    else:
        developer_requirements "Ainda falta confirmar com a clínica se o CPF pode ficar em branco. Anota a dúvida. A gente não vai inventar regra só pro teste ficar verde."
    if sa_balcao_ponto == "cpf":
        developer_requirements "E isso saiu da sua tarde no balcão. Aqui você confere se uma ficha sem CPF entra."
    elif sa_balcao_ponto == "aviso":
        developer_requirements "Lá no balcão você viu outra coisa, lembra? A gente precisava guardar o que já tinha sido digitado. Esse é o rascunho. Aqui vamos conferir o que acontece depois que a pessoa toca em Salvar."
    elif sa_balcao_ponto == "papel":
        developer_requirements "Lembra do que você viu no balcão? A gente precisa mostrar quem ficou com o cadastro por terminar. Se a ficha não entrar aqui, vão ter que anotar o nome no papel de novo."
    hide developer_requirements
    developer_coding "Você pode trocar a ordem das três etapas. Veja se a ficha chegou a ser gravada antes de uma recusa. Cada teste parte da mesma cópia."
    $ rw_audio_activity = True
    window hide
    call screen sa_oficina_cadastro_tela(em_cena=True)
    window auto
    while _return == "resolver":
        call sa_cadastro_ajuda
        window hide
        call screen sa_oficina_cadastro_tela(em_cena=True)
        window auto
    $ rw_audio_activity = rw_audio_activity_before
    if sa_cadastro_pronto():
        developer_test "Conferi o registro. A ficha nova entrou uma vez só, e as recusas não mexeram nas antigas. Mas isso foi na bancada. Os testes do módulo ainda tão na lista."
    elif any(r["indevida"] for r in sa_cadastro_resultados.values() if sa_cadastro_evidencia_atual(r)):
        developer_test "O sistema recusou a ficha, mas ela ficou na cópia. Anotei onde foi gravada. Vamos rever a ordem dos passos."
    else:
        developer_test "Anotei o que ficou pendente no ensaio. Dá pra continuar revisando o módulo, mas a bancada ainda não passou."
    return

label sa_cadastro_ajuda(reabrir=False):
    $ renpy.dynamic("sa_ajuda_navegacao")
    # Call conserva as telas mostradas: o notebook modal cobriria as falas.
    $ sa_ajuda_navegacao = sa_cadastro_suspender_notebook()
    hide screen sa_oficina_cadastro_tela
    if not sa_cadastro_provisorio_confirmado():
        "{i}Você liga para a equipe clínica e esclarece a dúvida do cadastro provisório antes de ordenar o ensaio.{/i}"
        doutora_1 "Sim, o paciente pode chegar sem CPF. Para abrir a ficha provisória, estes três dados são obrigatórios: nome, data de nascimento e nome da mãe. O CPF fica pendente até a próxima visita."
        developer_requirements "Anotei a confirmação da equipe clínica no fluxo alternativo. Falta de documento não pode ser tratada como documento duplicado."
        $ pista_usar("saude_p_cpf")
    $ sa_cadastro_resolver()
    developer_test "Primeiro a gente confere os dados, depois vê se já existe uma ficha e só aí grava. Rodei os cinco casos nessa ordem. Viu o rastro na bancada? Em Revisar entrega, você ainda precisa incluir essa revisão na demonstração."
    $ sa_cadastro_restaurar_notebook(sa_ajuda_navegacao)
    if reabrir:
        show screen sa_oficina_cadastro_tela
    return

screen sa_oficina_cadastro_tela(em_cena=False):
    modal True
    zorder 130
    $ fechar = Return() if em_cena else Hide("sa_oficina_cadastro_tela")
    $ tam = 34 if texto_maior_ativo() else 28
    $ caso = sa_cadastro_caso or "nome_ausente"
    $ antes, candidato = sa_cadastro_amostra(caso)
    $ relatorio = sa_cadastro_resultados.get(caso)
    $ atual = relatorio is not None and sa_cadastro_evidencia_atual(relatorio)

    key "game_menu" action fechar
    key "K_n" action fechar
    add Solid("#000000d0")
    frame:
        style "nb_painel"
        xalign 0.5 yalign 0.5
        xsize 1840 ysize 1010
        padding (32, 24)
        vbox:
            spacing 14
            hbox:
                xfill True
                text _("Bancada de cadastro") style "nb_titulo"
                text (__(NOME_INSTITUTO_SAUDE) + _(" / revisão ") + str(sa_cadastro_revisao) + _(" / amostras fictícias · nenhuma ficha de produção")) style "nb_dica" size (tam - 6) align (1.0, 0.5)
            use painel_passos([_("Ver o que a ordem atual grava"), _("Trocar a ordem"), _("Repetir os cinco casos")], sa_cadastro_passo(), tam - 2)
            hbox:
                spacing 24
                frame:
                    style "nb_cartao"
                    xsize 460
                    ysize 675
                    padding (20, 18)
                    viewport:
                        id "sa_cadastro_rolagem"
                        style_prefix "nb"
                        xfill True
                        ysize 639
                        mousewheel True
                        draggable True
                        arrowkeys True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus False
                        vbox:
                            xsize 395
                            spacing 12
                            text _("Sequência do cadastro") style "nb_secao" size (tam + 4)
                            text _("Selecione um passo; depois, a posição para trocar.") style "nb_dica" size tam
                            for passo in SA_CADASTRO_PASSOS:
                                textbutton (SA_CADASTRO_PASSOS[passo] + (_(" · selecionado") if sa_cadastro_selecionado == passo else "")):
                                    style "sa_cadastro_botao"
                                    text_size tam
                                    xfill True
                                    selected sa_cadastro_selecionado == passo
                                    action Function(ui_manter_tela, sa_cadastro_selecionar, passo)
                                    id ("sa_cadastro_passo_" + passo)
                            null height 8
                            for posicao, passo in enumerate(sa_cadastro_ordem):
                                textbutton (str(posicao + 1) + ". " + SA_CADASTRO_PASSOS[passo]):
                                    style "sa_cadastro_botao"
                                    text_size tam
                                    xfill True
                                    sensitive sa_cadastro_selecionado is not None
                                    # O papel encosta quando a ordem muda mesmo. O som não diz se ficou certa.
                                    activate_sound (RW_AUDIO_ASSETS["sfx"]["card_place"] if sa_cadastro_selecionado != passo else None)
                                    action Function(ui_manter_tela, sa_cadastro_posicionar, posicao)
                                    id ("sa_cadastro_posicao_" + str(posicao))
                            text _("Mudar a ordem limpa os testes anteriores. Cada caso começa com as fichas intactas.") style "nb_dica" size tam
                            null height 10
                            text _("Casos de teste") style "nb_secao" size (tam + 4)
                            for caso_id, titulo in SA_CADASTRO_CASOS.items():
                                $ feito = caso_id in sa_cadastro_resultados and sa_cadastro_evidencia_atual(sa_cadastro_resultados[caso_id])
                                textbutton (titulo + (_(" · executado") if feito else "")):
                                    style "sa_cadastro_botao"
                                    text_size tam
                                    xfill True
                                    selected sa_cadastro_caso == caso_id
                                    action Function(ui_manter_tela, sa_cadastro_ensaiar, caso_id)
                                    id ("sa_cadastro_teste_" + caso_id)
                frame:
                    style "byebyefumo_documento"
                    xsize 500
                    ysize 675
                    padding (24, 22)
                    viewport:
                        id "sa_cadastro_ficha_rolagem"
                        style_prefix "nb"
                        ysize 631
                        xfill True
                        mousewheel True
                        draggable True
                        arrowkeys False
                        pagekeys False
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        vbox:
                            xsize 425
                            spacing 14
                            use produto_assinatura("saude", _("Cópia de teste"), tam)
                            text _("Ficha da tentativa") style "byebyefumo_titulo" size (tam + 4)
                            text SA_CADASTRO_CASOS[caso] style "byebyefumo_texto" size tam bold True
                            for campo, titulo in (("nome", _("Nome")), ("documento", _("Documento de demonstração")), ("nascimento", _("Data de nascimento")), ("mae", _("Nome da mãe"))):
                                text titulo style "byebyefumo_meta" size tam
                                text (candidato[campo] if candidato[campo].strip() else _("(em branco)")) style "byebyefumo_texto" size tam
                                add Solid("#d6e0ec") xysize (425, 2)
                            text (_("CPF pendente: alternativa confirmada; exige os três dados.") if sa_cadastro_provisorio_confirmado() else _("CPF pendente: requisito ainda não confirmado.")) style "byebyefumo_meta" size tam
                            if sa_balcao_ponto:
                                text _("Você trouxe do balcão:") style "byebyefumo_titulo" size (tam + 4)
                                text SA_BALCAO_REQUISITOS[sa_balcao_ponto] id "sa_cadastro_do_balcao" style "byebyefumo_texto" size tam
                            null height 12
                            text _("Antes do teste") style "byebyefumo_titulo" size (tam + 4)
                            for ficha in antes:
                                text (ficha["id"] + " · " + (ficha["documento"] or _("sem documento"))) style "byebyefumo_texto" size tam
                            text _("Identificadores DEMO são fictícios. Ausência de documento não é duplicidade.") style "byebyefumo_meta" size tam
                frame:
                    style "byebyefumo_documento"
                    xsize 768
                    ysize 675
                    padding (26, 22)
                    viewport:
                        id "sa_cadastro_resultado_rolagem"
                        style_prefix "nb"
                        ysize 631
                        xfill True
                        mousewheel True
                        draggable True
                        arrowkeys False
                        pagekeys False
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus True
                        vbox:
                            xsize 690
                            spacing 16
                            text _("Rastro do ensaio") style "byebyefumo_titulo" size (tam + 4)
                            $ aviso = sa_cadastro_aviso()
                            if aviso:
                                frame:
                                    background pal_caixa("#fdf3d8", barra="#8a5a00")
                                    padding (26, 14, 16, 14)
                                    xfill True
                                    text aviso id "sa_cadastro_aviso" style "byebyefumo_texto" size tam
                            if atual:
                                text SA_CADASTRO_SITUACOES[relatorio["resultado"]] style "byebyefumo_texto" size tam bold True id "sa_cadastro_resultado"
                                for indice, linha in enumerate(relatorio["rastro"], 1):
                                    text (str(indice) + ". " + linha) style "byebyefumo_texto" size tam
                                add Solid("#d6e0ec") xysize (690, 2)
                                text _("Depois do teste") style "byebyefumo_titulo" size (tam + 4)
                                for ficha in relatorio["depois"]:
                                    text (ficha["id"] + " · " + (ficha["documento"] or _("sem documento")) + (_(" · tentativa") if ficha["id"] == "F-DEMO-03" else _(" · preservada"))) style "byebyefumo_texto" size tam
                                text (_("ATENÇÃO: a recusa chegou depois da gravação. A ficha indevida continua na cópia.") if relatorio["indevida"] else _("As fichas anteriores foram preservadas. Confira se a tentativa deveria ter entrado.")) style "byebyefumo_texto" size tam bold True
                            else:
                                text _("Execute um caso à esquerda. Aqui você confere cada etapa e as fichas que ficaram na cópia.") style "byebyefumo_texto" size tam
                                if relatorio:
                                    text _("O resultado anterior perdeu validade após uma mudança. Execute novamente.") style "byebyefumo_meta" size tam
            text sa_cadastro_resumo() style "nb_dica" size (tam - 6)
            hbox:
                xfill True
                hbox:
                    spacing 14
                    textbutton _("Guardar e continuar"):
                        style "painel_botao"
                        text_size tam
                        action fechar
                        id "sa_cadastro_continuar"
                    textbutton _("Material de apoio"):
                        style "painel_botao"
                        text_size tam
                        id "sa_cadastro_universidade"
                        action Show("universidade_apoio", rota="saude")
                    textbutton _("Ver uma orientação"):
                        style "painel_botao"
                        text_size tam
                        id "sa_cadastro_resolver"
                        alt _("Explica uma solução possível sem mudar seu ensaio.")
                        action [Function(aprendizagem_orientar, "oficina_saude_cadastro"), Show("aprendizagem_oficina_orientacao", rota="saude", em_cena=em_cena)]
                textbutton _("Revisar entrega"):
                    style "painel_botao"
                    text_size tam
                    xalign 1.0
                    action Show("projeto_painel", rota="saude", publicar=True)
                    id "sa_cadastro_entrega"
