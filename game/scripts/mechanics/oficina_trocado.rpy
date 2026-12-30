# Moldura do notebook e folha clara do documento: o app continua funcional.
style st_app_texto is miudo_texto:
    size 30

style st_app_titulo is miudo_titulo:
    size 38

label st_oficina_exclusao:
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    $ st_gastos_iniciar()
    window hide
    call screen st_gastos_tela
    window auto
    $ _st_resultado_oficina = st_gastos_guardar()
    return _st_resultado_oficina

label st_oficina_interface:
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    window hide
    call screen st_interface_tela
    window auto
    return

# A mesma composição reaparece na conversa com Bia e na bancada funcional.
screen st_interface_cartao(modulo, tam, linhas=None):
    $ linhas = linhas if linhas is not None else st_oficina_gastos.get("linhas", st_gastos_fixture())
    vbox:
        spacing 8
        if modulo == "total":
            text _("TOTAL DO MÊS") style "st_app_texto" size (tam - 6)
            text st_gastos_dinheiro(sum(l["valor"] for l in linhas)) style "st_app_titulo" size (tam + 12)
        elif modulo == "lancamentos":
            text _("Últimos lançamentos") style "st_app_titulo" size tam
            for linha in linhas[:2]:
                hbox:
                    spacing 14
                    text linha["id"] style "st_app_texto" size (tam - 4) xsize 160
                    text st_gastos_dinheiro(linha["valor"]) style "st_app_texto" size (tam - 4)
            text (_("{n} lançamentos na amostra").format(n=len(linhas))) style "miudo_meta" size (tam - 6)
        else:
            text _("Organizar meus gastos") style "st_app_titulo" size tam
            text _("Corrigir valor     ·     Excluir") style "st_app_texto" size (tam - 4)
            text _("Desfazer última alteração") style "miudo_meta" size (tam - 6)

screen st_interface_previa(tam, editavel=False, selecionado="total", entrega=False, copia=None):
    $ snapshot = copia if copia is not None else (projeto_entrega("startup") if entrega else None)
    $ ordem = snapshot["configuracao"]["ordem"] if snapshot else st_interface_ordem
    $ linhas = snapshot["configuracao"]["linhas"] if snapshot else None
    frame:
        style "miudo_documento"
        padding (22, 18)
        xsize 700
        vbox:
            spacing 12
            use produto_assinatura("startup", _("Prévia · dados de ensaio"), tam)
            for posicao, modulo in enumerate(ordem):
                if editavel:
                    button:
                        id ("st_interface_posicao_" + str(posicao))
                        style "miudo_botao"
                        background Solid("#ffffff")
                        hover_background Solid("#c9f27a")
                        padding (22, 14)
                        xfill True
                        action Function(ui_manter_tela, st_interface_colocar, selecionado, posicao)
                        alt (_("Posição {n}: {nome}. Colocar o módulo selecionado aqui.").format(n=posicao + 1, nome=ST_INTERFACE_MODULOS[modulo]))
                        use st_interface_cartao(modulo, tam, linhas)
                else:
                    frame:
                        style "miudo_cartao"
                        padding (22, 14)
                        xfill True
                        use st_interface_cartao(modulo, tam, linhas)

screen st_produto_previa():
    modal True
    zorder 130
    key "game_menu" action Return()
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        vbox:
            spacing 18
            text _("Composição atual do GranaGo") style "nb_titulo"
            if projeto_entrega("startup"):
                use st_interface_previa(34 if texto_maior_ativo() else 30, entrega=True)
                text _("Cópia incorporada à demonstração. Alterações posteriores na bancada ficam separadas.") style "nb_dica"
            else:
                text _("Ainda não há revisão incorporada à demonstração.") style "nb_texto"
            textbutton _("Voltar à conversa"):
                id "st_produto_voltar"
                style "miudo_botao"
                action Return()

screen st_gastos_modulo(modulo, tam):
    $ estado = st_oficina_gastos
    if modulo == "total":
        text _( "Total do mês") style "st_app_titulo" size (tam + 6)
        text st_gastos_dinheiro(st_gastos_total()) style "st_app_texto" size (tam + 14) bold True
    elif modulo == "lancamentos":
        text _("Lançamentos · amostra fictícia") style "st_app_titulo" size (tam + 2)
        for linha in estado["linhas"]:
            hbox:
                spacing 12
                vbox:
                    xsize 440
                    text linha["id"] style "st_app_texto" size tam bold True
                    text linha["nome"] style "st_app_texto" size tam
                    text st_gastos_dinheiro(linha["valor"]) style "st_app_texto" size tam
                textbutton _("Excluir"):
                    style "miudo_botao"
                    text_size tam
                    id ("st_gastos_excluir_" + linha["id"])
                    action Function(ui_manter_tela, st_gastos_acao, "abrir", linha["id"])
        if not estado["linhas"]:
            text _("Nenhum lançamento. Desfaça ou reponha a amostra.") style "st_app_texto" size tam
    elif modulo == "acoes":
        text _("Ações e recuperação") style "st_app_titulo" size (tam + 2)
        textbutton _("Desfazer última alteração"):
            style "miudo_botao"
            text_size tam
            id "st_gastos_desfazer"
            sensitive estado["desfazer"] is not None
            activate_sound (RW_AUDIO_ASSETS["sfx"]["paper_slide"] if len(estado["desfazer"] or []) > len(estado["linhas"]) else RW_AUDIO_ASSETS["ui"]["ui_confirm"])
            action Function(ui_manter_tela, st_gastos_acao, "desfazer")
        textbutton _("Ensaiar transporte a R$ 15,00"):
            style "miudo_botao"
            text_size tam
            sensitive any(l["id"] == "TR-09" for l in estado["linhas"])
            action Function(ui_manter_tela, st_gastos_acao, "editar", "TR-09", 1500)

screen st_gastos_tela(em_cena=True):
    modal True
    zorder 130
    default repor = False
    $ estado = st_oficina_gastos
    $ tam = 34 if texto_maior_ativo() else 30
    $ fechar = Return() if em_cena else [Function(ui_manter_tela, st_gastos_guardar), Hide("st_gastos_tela")]
    key "K_s" action ShowMenu("save")
    key "game_menu" action (Function(ui_manter_tela, st_gastos_acao, "cancelar") if estado["pendente"] else fechar)
    key "K_n" action (Function(ui_manter_tela, st_gastos_acao, "cancelar") if estado["pendente"] else fechar)
    add Solid("#000000c0")

    if estado["pendente"]:
        frame:
            style "nb_painel"
            align (0.5, 0.5)
            xsize 1200
            vbox:
                spacing 24
                text _("Confirmar exclusão") style "nb_titulo"
                frame:
                    style "miudo_documento"
                    vbox:
                        spacing 18
                        text (_("Excluir o lançamento {id}?").format(id=estado["pendente"])) style "st_app_titulo" size (tam + 4)
                        text (_("Total agora: {total}").format(total=st_gastos_dinheiro(st_gastos_total()))) style "st_app_texto" size tam
                        text (_("IDs presentes: {ids}").format(ids=", ".join(l["id"] for l in estado["linhas"]))) style "st_app_texto" size tam
                        text estado["feedback"] style "st_app_texto" size tam
                hbox:
                    spacing 24
                    textbutton _("Cancelar"):
                        style "miudo_botao"
                        text_size tam
                        id "st_gastos_cancelar"
                        default_focus True
                        action Function(ui_manter_tela, st_gastos_acao, "cancelar")
                    textbutton _("Excluir este lançamento"):
                        style "miudo_botao"
                        text_size tam
                        id "st_gastos_confirmar"
                        action Function(ui_manter_tela, st_gastos_acao, "confirmar")
                    textbutton _("Ver uma orientação"):
                        style "miudo_botao"
                        text_size tam
                        id "st_gastos_resolver"
                        alt _("Explica uma solução possível sem mudar seu ensaio.")
                        action [Function(aprendizagem_orientar, "oficina_startup_exclusao"), Show("aprendizagem_oficina_orientacao", rota="startup", em_cena=em_cena)]
                text _("Esc cancela · S abre o salvamento. A confirmação mantém o mesmo ID ao carregar.") style "nb_texto" size tam
    else:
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
                        xsize 1060
                        use produto_assinatura("startup", _("Bancada de exclusão"), tam)
                    textbutton _("Revisar entrega"):
                        style "miudo_botao"
                        text_size tam
                        action Show("projeto_painel", rota="startup", publicar=True)
                        id "st_gastos_entrega"
                    textbutton _("Ideias da aula"):
                        style "miudo_botao"
                        text_size 24
                        id "st_gastos_universidade"
                        action Show("universidade_apoio", rota="startup")
                text _("Recibo C-071: um almoço. AL-18 repetiu AL-17; TR-09 é outra compra de mesmo valor.") style "nb_texto" size 28
                hbox:
                    spacing 28
                    viewport:
                        style_prefix "nb"
                        xsize 830
                        ysize 490
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        frame:
                            style "miudo_documento"
                            padding (24, 22)
                            vbox:
                                spacing 20
                                for modulo in st_interface_ordem:
                                    use st_gastos_modulo(modulo, tam)
                                    add Solid("#d5ccef") ysize 2
                    viewport:
                        style_prefix "nb"
                        xsize 760
                        ysize 490
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vbox:
                            xsize 730
                            spacing 16
                            text (_("Revisão {rev} · escolha onde remover").format(rev=estado["revisao"])) style "nb_secao" size tam
                            textbutton _("Ao abrir a pergunta · versão anterior"):
                                style "miudo_botao"
                                text_size tam
                                id "st_gastos_patch_abrir"
                                selected estado["patch"] == "abrir"
                                action Function(ui_manter_tela, st_gastos_patch, "abrir")
                            textbutton _("Só ao confirmar · candidato"):
                                style "miudo_botao"
                                text_size tam
                                id "st_gastos_patch_confirmar"
                                selected estado["patch"] == "confirmar"
                                action Function(ui_manter_tela, st_gastos_patch, "confirmar")
                            text _("1. Rode a versão anterior. 2. Troque o patch. 3. Rode os mesmos casos na revisão nova.") style "nb_texto" size tam
                            textbutton _("Executar os três casos em cópias"):
                                style "miudo_botao"
                                text_size tam
                                id "st_gastos_testar"
                                action Function(ui_manter_tela, st_gastos_ensaiar)
                            textbutton _("Repor amostra…"):
                                style "miudo_botao"
                                text_size tam
                                id "st_gastos_repor"
                                action SetScreenVariable("repor", not repor)
                            if repor:
                                text _("Repor descarta as alterações da amostra e os testes atuais. O patch e o rastro anterior permanecem.") style "nb_texto" size tam
                                textbutton _("Repor e invalidar testes"):
                                    style "miudo_botao"
                                    text_size tam
                                    id "st_gastos_repor_confirmar"
                                    action [Function(ui_manter_tela, st_gastos_acao, "repor"), SetScreenVariable("repor", False)]
                            for titulo, rel in ((_("Antes"), estado["antes"]), (_("Revisão atual"), estado["testes"])):
                                text titulo style "nb_secao" size (tam + 2)
                                if not rel:
                                    text _("Sem evidência nesta revisão.") style "nb_texto" size tam
                                for caso, resultado in rel.get("casos", {}).items():
                                    text (caso + (_(" · passou") if resultado["ok"] else _(" · falhou"))) style "nb_texto" size tam bold True
                                    for passo in resultado["rastro"]:
                                        text passo style "nb_texto" size tam
                text estado["feedback"]:
                    style "nb_texto"
                    id "st_gastos_feedback"
                    size tam
                    ysize 84
                hbox:
                    spacing 22
                    textbutton _("Ver uma orientação"):
                        style "miudo_botao"
                        text_size tam
                        id "st_gastos_resolver"
                        alt _("Explica uma solução possível sem mudar seu ensaio.")
                        action [Function(aprendizagem_orientar, "oficina_startup_exclusao"), Show("aprendizagem_oficina_orientacao", rota="startup", em_cena=em_cena)]
                    textbutton (_("Concluir ensaio e voltar") if st_gastos_pronto() else _("Guardar pendente e voltar")):
                        style "miudo_botao"
                        text_size tam
                        id "st_gastos_guardar"
                        action fechar
                    textbutton _("Salvar jogo"):
                        style "miudo_botao"
                        text_size tam
                        action ShowMenu("save")
                text _("Tab/setas e Enter: escolher · Page Up/Down: rolar · Esc: voltar · S: salvar") style "nb_dica" size 26

screen st_interface_tela():
    modal True
    zorder 130
    default selecionado = "total"
    $ tam = 34 if texto_maior_ativo() else 30
    key "game_menu" action Return()
    key "K_1" action Function(ui_manter_tela, st_interface_colocar, selecionado, 0)
    key "K_2" action Function(ui_manter_tela, st_interface_colocar, selecionado, 1)
    key "K_3" action Function(ui_manter_tela, st_interface_colocar, selecionado, 2)
    key "K_s" action ShowMenu("save")
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1600
        ysize 1000
        padding (38, 28)
        vbox:
            spacing 18
            hbox:
                spacing 28
                vbox:
                    xsize 1050
                    use produto_assinatura("startup", _("Organizar a lista"), tam)
                textbutton _("Ideias da aula"):
                    style "miudo_botao"
                    text_size 24
                    id "st_interface_universidade"
                    action Show("universidade_apoio", rota="startup")
            text _("Escolha um módulo e depois sua posição. Os dois módulos trocam de lugar.") style "nb_texto" size tam
            hbox:
                spacing 38
                vbox:
                    spacing 20
                    xsize 690
                    text _("Qual módulo mover?") style "nb_secao" size tam
                    for modulo in ("total", "lancamentos", "acoes"):
                        textbutton ST_INTERFACE_MODULOS[modulo]:
                            style "miudo_botao"
                            text_size tam
                            id ("st_interface_selecionar_" + modulo)
                            selected selecionado == modulo
                            action SetScreenVariable("selecionado", modulo)
                    null height 16
                    text _("Bia quer achar o lançamento e conferir o total. Experimente organizar a tela para essas duas tarefas.") style "nb_texto" size (tam - 2)
                    textbutton _("Ver uma sugestão"):
                        style "miudo_botao"
                        text_size tam
                        id "st_interface_sugestao"
                        action Show("st_interface_sugestao")
                    text _("Selecione o módulo e clique na posição da prévia, ou pressione 1, 2 ou 3. Tab e Enter também funcionam. S salva o jogo.") style "nb_dica" size 24
                use st_interface_previa(tam, editavel=True, selecionado=selecionado)
            textbutton _("Manter esta ordem e voltar"):
                style "miudo_botao"
                text_size tam
                id "st_interface_voltar"
                action Return()

screen st_interface_sugestao():
    modal True
    zorder 150
    key "game_menu" action Hide("st_interface_sugestao")
    add Solid("#000000c0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1440
        padding (40, 30)
        vbox:
            spacing 22
            text _("Uma organização possível") style "nb_titulo"
            text _("Lançamentos → total do mês → ações e recuperação. A lista ajuda a encontrar a compra, o total permite conferir o efeito e as ações ficam próximas da tarefa. Outras ordens podem funcionar.") style "nb_texto" xmaximum 1340
            text _("Sua composição continua na bancada. Adotar muda a ordem e pede novos ensaios antes de incorporar outra entrega.") style "nb_dica" xmaximum 1340
            hbox:
                spacing 24
                textbutton _("Adotar esta ordem"):
                    style "miudo_botao"
                    id "st_interface_adotar"
                    action [Function(st_interface_adotar_sugestao), Hide("st_interface_sugestao")]
                textbutton _("Manter minha ordem"):
                    style "miudo_botao"
                    action Hide("st_interface_sugestao")
