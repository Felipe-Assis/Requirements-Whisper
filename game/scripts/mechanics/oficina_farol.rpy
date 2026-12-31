# Papel claro para o chamado; navegação e foco seguem o notebook.
screen co_farol_chamado(registro, visao, tam, novidade=None):
    frame:
        style "compasso_documento"
        vbox:
            spacing 12
            use produto_assinatura("corporativo", _("Gestão interna") if visao == "interna" else _("Consulta do solicitante"), tam)
            text registro["titulo"] style "compasso_texto" size tam
            $ estado_visivel = registro["estado"] if visao == "interna" else registro["estado_publico"]
            text _("Estado: [estado_visivel]") style "compasso_texto" size tam
            text _("Atendente: [registro['atendente']]") style "compasso_texto" size tam
            text _("Solução: [registro['solucao']!q]") style "compasso_texto" size tam
            if visao == "interna":
                text _("Nota restrita: [registro['nota_interna']!q]") style "compasso_meta" size (tam - 3)
            else:
                text _("A nota interna não faz parte da consulta pública.") style "compasso_meta" size (tam - 3)
            text _("Histórico do chamado") style "compasso_texto" size tam bold True
            if novidade:
                $ antes, depois = novidade
                if antes == depois:
                    text _("Nada entrou no histórico nesta tentativa.") style "compasso_texto" size tam
                else:
                    text _("[antes] → [depois] entradas"):
                        id "co_farol_entradas"
                        style "compasso_titulo"
                        size (tam + 4)
                        alt __("O histórico foi de {antes} para {depois} entradas.").format(antes=antes, depois=depois)
            for i, evento in enumerate(registro["historico"]):
                hbox:
                    spacing 14
                    add Solid("#a85532") xysize (4, tam)
                    vbox:
                        spacing 6
                        if novidade and i >= novidade[0]:
                            hbox:
                                spacing 10
                                add rw_icone("mais", "#a85532", tam - 4, yalign=0.5)
                                text _("Nova nesta tentativa") style "compasso_titulo" size (tam - 2)
                        text (evento["autor"] + ": " + evento["evento"]) style "compasso_meta" size (tam - 3)
                        if "fechou_aos" in evento:
                            text co_limite_hora_gravada(evento) style "compasso_texto" size (tam - 3)
                        if "motivo" in evento:
                            $ motivo_literal = evento["motivo"]
                            text _("Motivo: [motivo_literal!q]") style "compasso_texto" size tam
                        if evento.get("solucao"):
                            $ solucao_literal = evento["solucao"]
                            text _("Solução registrada: [solucao_literal!q]") style "compasso_meta" size (tam - 3)
                        if evento.get("solucao_anterior"):
                            $ anterior_literal = evento["solucao_anterior"]
                            text _("Solução anterior: [anterior_literal!q]") style "compasso_meta" size (tam - 3)

style co_farol_linha is compasso_botao:
    hover_background Solid("#ebd6cc")
    selected_hover_background Solid("#d5b4cb")
    padding (14, 10)
    xfill True

screen co_oficina_farol(etapa="resolucao", em_cena=True):
    # O motivo digitado pode ser salvo antes de qualquer clique em operação.
    on "show" action Function(renpy.retain_after_load)
    modal True
    zorder 125
    default visao = "interna"
    default chamado_id = "48213"
    $ tam = 34 if texto_maior_ativo() else 28
    $ registros = co_farol_registros if etapa == "reabertura" else co_farol_amostra
    add Solid("#000000cc")
    key "game_menu" action (Return("pendente") if em_cena else Hide("co_oficina_farol"))
    key "K_n" action (Return("pendente") if em_cena else Hide("co_oficina_farol"))
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1840
        ysize 1010
        padding (32, 28)
        vbox:
            spacing 14
            hbox:
                xfill True
                text _("Compasso · bancada do Grupo Vértice") style "nb_titulo"
                text _("Amostra fictícia do SGC") style "nb_dica" size (tam - 4) align (1.0, 0.5)
            $ passos, passo_atual = co_farol_passos(etapa)
            use painel_passos(passos, passo_atual, tam - 2)
            hbox:
                spacing 24
                frame:
                    style "nb_cartao"
                    xsize 570
                    ysize 725
                    padding (20, 18)
                    vbox:
                        spacing 10
                        text (_("Retorno de uso") if etapa == "reabertura" else _("Operações do ensaio")) style "nb_secao" size tam
                        viewport:
                            id "co_farol_rolagem"
                            style_prefix "nb"
                            ysize 520
                            xfill True
                            mousewheel True
                            draggable True
                            pagekeys True
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus False
                            vbox:
                                spacing 14
                                xsize 500
                                if etapa != "reabertura":
                                    if etapa == "resolucao":
                                        textbutton _("Executar o fechamento antigo"):
                                            id "co_farol_legado"
                                            style "compasso_botao"
                                            text_size tam
                                            xfill True
                                            action Function(ui_manter_tela, co_farol_ensaiar, "normal", legado=True)
                                    text _("Mudança em ensaio") style "nb_texto" size tam bold True
                                    for patch, titulo in CO_FAROL_PATCHES:
                                        textbutton titulo:
                                            id ("co_farol_patch_" + patch)
                                            style "compasso_botao"
                                            text_size tam
                                            xfill True
                                            selected co_farol_patch == patch
                                            action Function(ui_manter_tela, co_farol_escolher_patch, patch)
                                    if etapa == "resolucao":
                                        $ casos = CO_FAROL_CASOS
                                    else:
                                        text _("Chamadas diretas: a operação deve negar o acesso mesmo com o botão oculto.") style "nb_texto" size tam
                                        $ casos = CO_FAROL_PERFIS
                                    text _("Casos da versão atual") style "nb_texto" size tam bold True
                                    # O caso das 72 h se testa na régua, com palpite.
                                    for caso, titulo in [c for c in casos if c[0] != "rotina72"]:
                                        $ prova = co_farol_testes.get(caso, "pendente")
                                        textbutton (titulo + " · " + prova):
                                            id ("co_farol_caso_" + caso)
                                            style "compasso_botao"
                                            text_size tam
                                            xfill True
                                            action Function(ui_manter_tela, co_farol_ensaiar, caso)
                                    if etapa == "resolucao":
                                        textbutton (__("Testar perto das 72 h") + " · " + co_farol_testes.get("rotina72", "pendente")):
                                            id "co_farol_limite"
                                            style "compasso_botao"
                                            text_size tam
                                            xfill True
                                            action Show("co_limite_tela")
                                else:
                                    text _("Edson / solicitante · #48213") style "nb_texto" size tam bold True
                                    text _("Descreva o que continua impedindo o uso. O motivo não comprova reparo.") style "nb_texto" size tam
                                    if teclado_virtual_ativo():
                                        # O teclado virtual cobriria o campo; o motivo é escrito no editor por toque.
                                        button:
                                            id "co_farol_motivo"
                                            style "compasso_documento"
                                            padding (18, 16)
                                            xfill True
                                            alt (_("Editar motivo: ") + co_farol_motivo)
                                            action Show("editor_toque", alvo=VariableInputValue("co_farol_motivo", default=False), titulo=_("Motivo da reabertura · #48213"), limite=500, excluir=None, multilinha=True)
                                            text (co_farol_motivo or _("Toque aqui para escrever o motivo.")) style "compasso_texto" size tam xmaximum 440
                                    else:
                                        frame:
                                            style "compasso_documento"
                                            padding (18, 16)
                                            input:
                                                id "co_farol_motivo"
                                                value VariableInputValue("co_farol_motivo")
                                                length 500
                                                multiline True
                                                style "compasso_texto"
                                                size tam
                                                xmaximum 440
                                    textbutton _("Reabrir com este motivo"):
                                        id "co_farol_reabrir"
                                        style "compasso_botao"
                                        text_size tam
                                        xfill True
                                        action Function(ui_manter_tela, co_farol_operar, "reabrir", "48213", "solicitante", "Campo", "Edson", co_farol_motivo)
                                    textbutton _("Limpar motivo"):
                                        id "co_farol_limpar_motivo"
                                        style "compasso_botao"
                                        text_size tam
                                        xfill True
                                        selected False
                                        action SetVariable("co_farol_motivo", "")
                        viewport:
                            id "co_farol_feedback_rolagem"
                            style_prefix "nb"
                            ysize 118
                            xfill True
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus False
                            text co_farol_feedback style "nb_texto" size tam xmaximum 500
                frame:
                    style "compasso_documento"
                    xsize 1182
                    ysize 725
                    padding (24, 18)
                    vbox:
                        spacing 10
                        text _("SGC / Compasso · chamados") style "compasso_titulo" size (tam + 4)
                        text _("Escolha um chamado e compare as visões.") style "compasso_meta" size tam
                        for numero, registro in registros.items():
                            button:
                                id ("co_farol_chamado_" + numero)
                                style "co_farol_linha"
                                selected chamado_id == numero
                                action SetScreenVariable("chamado_id", numero)
                                hbox:
                                    spacing 14
                                    text ("#" + numero) style "compasso_texto" size tam min_width 135 bold True
                                    text registro["titulo"] style "compasso_texto" size tam xmaximum 550 min_width 550
                                    text (registro["estado"] if visao == "interna" else registro["estado_publico"]) style "compasso_texto" size tam xsize 345
                        hbox:
                            spacing 14
                            textbutton _("Gestão interna"):
                                id "co_farol_visao_interna"
                                style "compasso_botao"
                                text_size tam
                                selected visao == "interna"
                                action SetScreenVariable("visao", "interna")
                            textbutton _("Consulta pública"):
                                id "co_farol_visao_publica"
                                style "compasso_botao"
                                text_size tam
                                selected visao == "publica"
                                action [SetScreenVariable("visao", "publica"), Function(ui_manter_tela, co_farol_conferir_consulta, chamado_id, etapa)]
                        viewport:
                            id "co_farol_chamado_rolagem"
                            style_prefix "nb"
                            ysize (225 if texto_maior_ativo() else 275)
                            xfill True
                            mousewheel True
                            draggable True
                            pagekeys False
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus True
                            vbox:
                                spacing 14
                                xsize 1100
                                use co_farol_chamado(registros[chamado_id], visao, tam, None if etapa == "reabertura" else co_farol_novidade(chamado_id))
                                if etapa == "perfis":
                                    text _("Tentativas na trilha de ensaio") style "compasso_titulo" size tam
                                    for evento in co_farol_auditoria[-8:]:
                                        text (evento["momento"] + " / " + evento["autor"] + " / " + evento["perfil"] + " / #" + evento["chamado"] + " / " + evento["operacao"] + ": " + evento["resultado"]) style "compasso_texto" size tam
                                text co_farol_resumo()["pendencia"] style "compasso_meta" size tam
            hbox:
                xfill True
                hbox:
                    spacing 14
                    textbutton (_("Guardar ensaio e voltar ao roteiro") if em_cena else _("Voltar ao documento")):
                        id "co_farol_sair"
                        style "painel_botao"
                        text_size tam
                        action (Return("guardado") if em_cena else Hide("co_oficina_farol"))
                    textbutton _("Material de apoio"):
                        id "co_farol_universidade"
                        style "painel_botao"
                        text_size tam
                        action Show("universidade_apoio", rota="corporativo")
                    textbutton _("Ver uma orientação"):
                        id "co_farol_resolver"
                        style "painel_botao"
                        text_size tam
                        alt _("Explica uma solução possível sem mudar seu ensaio.")
                        action [Function(aprendizagem_orientar, "oficina_corporativo_" + etapa), Show("aprendizagem_oficina_orientacao", rota="corporativo", etapa=etapa, em_cena=em_cena)]
                textbutton _("Revisar entrega"):
                    id "co_farol_entrega"
                    style "painel_botao"
                    text_size tam
                    xalign 1.0
                    action Show("projeto_painel", rota="corporativo", publicar=True)


label co_oficina_resolucao:
    $ renpy.dynamic("rw_audio_activity")
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ co_farol_iniciar()
    co_legado "Deixei três chamados na bancada. Compare o fechamento antigo com a mudança. Depois rode a RN-07 e confira o Histórico do chamado 48215. São 72 horas sem resposta. O fuso do Norte fica fora desta RFC." id co_oficina_resolucao_51e398db

label co_oficina_resolucao_bancada:
    $ rw_audio_activity = True
    window hide
    call screen co_oficina_farol("resolucao")
    window auto
    $ rw_audio_activity = rw_audio_activity_before
    if _return == "kaua":
        call co_limite_convite from _co_oficina_limite_convite
        jump co_oficina_resolucao_bancada
    if co_farol_testes_prontos():
        co_dev "Os quatro casos dessa versão passaram. Só mudou o chamado que a gente escolheu e, quando a RN-07 rodou, apareceu o texto com “sistema” como autor. Vou mandar esse ensaio em anexo pra Ingrid."
    elif not co_farol_reproduzido:
        co_dev "Guardei os resultados. Falta rodar o fechamento antigo pra comparar. Vou anotar isso e os outros casos que faltam no anexo. Agora vamos pro PR."
    else:
        co_dev "Guardei os testes que você rodou. Vou pôr no anexo o que falta testar nessa versão. Agora vamos pro PR."
    return

label co_oficina_perfis:
    $ renpy.dynamic("rw_audio_activity")
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ co_farol_iniciar()
    co_qualidade "Agora tente por fora da tela. O Edson consegue abrir o chamado de outra pessoa? E o atendente, consegue entrar em outro setor ou ver a trilha? Quero ver se recusa e se registra quem tentou."
    $ co_farol_perfis_abertos = True
    $ rw_audio_activity = True
    window hide
    call screen co_oficina_farol("perfis")
    window auto
    $ rw_audio_activity = rw_audio_activity_before
    if all(co_farol_testes.get(caso) == "passou" for caso, titulo in CO_FAROL_PERFIS):
        co_qualidade "Aqui na bancada o sistema barrou as três tentativas e registrou cada uma. Para a regressão da RFC, ainda precisamos seguir o roteiro que foi preparado para ela."
    else:
        co_qualidade "Ainda tem uma permissão que a gente não conferiu ou que deixou passar quem não devia. Anotei isso no anexo. Vamos continuar a revisão da RFC."
    return

label co_oficina_reabertura:
    $ renpy.dynamic("rw_audio_activity")
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ co_farol_preparar_reabertura()
    co_solicitante "Na amostra do Wellington eu consigo conferir o que aparece de cada lado. Vou escrever o motivo da reabertura, como fiz no celular."
    $ rw_audio_activity = True
    window hide
    call screen co_oficina_farol("reabertura")
    window auto
    $ rw_audio_activity = rw_audio_activity_before
    if co_farol_resumo()["reaberto"]:
        co_solicitante "Voltou Em atendimento, e a solução anterior ficou guardada. Agora a central tem o motivo para investigar."
        co_supervisora "Era disso que eu precisava, saber como foi quando você tentou usar. A gente anotou o que aconteceu, mas ainda precisa conferir com você se a VPN foi corrigida."
    else:
        co_supervisora "Dessa vez nenhum chamado foi reaberto. O que o [NOME_CO_SOLICITANTE] contou fica no roteiro, e no anexo a gente vê o que falta testar."
    return
