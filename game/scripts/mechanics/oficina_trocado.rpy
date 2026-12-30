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
            use produto_destaque("startup", _("Total do mês"), st_gastos_dinheiro(sum(l["valor"] for l in linhas)), tam - 6)
        elif modulo == "lancamentos":
            text _("Últimos lançamentos") style "st_app_titulo" size tam
            for linha in linhas[:2]:
                use produto_linha("startup", st_gastos_icone(linha["id"])):
                    text linha["id"] style "st_app_texto" size (tam - 4) min_width 320 yalign 0.5
                    text st_gastos_dinheiro(linha["valor"]) style "st_app_texto" size (tam - 4) bold True yalign 0.5
            text (_("{n} lançamentos na amostra").format(n=len(linhas))) style "miudo_meta" size (tam - 6)
        else:
            text _("Organizar meus gastos") style "st_app_titulo" size tam
            hbox:
                spacing 12
                add rw_icone("lixo", "#5b3bc4", tam, yalign=0.5)
                text _("Corrigir valor     ·     Excluir") style "st_app_texto" size (tam - 4)
            hbox:
                spacing 12
                add rw_icone("volta", "#5b3bc4", tam, yalign=0.5)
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

# O efeito da última ação da pessoa, ao lado do total.
screen st_gastos_efeito(tam):
    $ m = st_gastos_mudanca
    if m:
        vbox:
            id "st_gastos_efeito"
            spacing 4
            if m["antes"] != m["depois"]:
                $ antes, depois = st_gastos_dinheiro(m["antes"]), st_gastos_dinheiro(m["depois"])
                text "[antes] → [depois]":
                    style "st_app_texto"
                    size tam
                    bold True
                    alt __("O total foi de {antes} para {depois}.").format(antes=antes, depois=depois)
            if m["voltou"]:
                $ ids = ", ".join(m["voltou"])
                text (_("[ids] voltou") if len(m["voltou"]) == 1 else _("[ids] voltaram")) style "st_app_texto" size tam
            elif m["acao"] == "cancelar" and m["igual"]:
                text _("Nada mudou ao cancelar") style "st_app_texto" size tam

screen st_gastos_modulo(modulo, tam):
    $ estado = st_oficina_gastos
    if modulo == "total":
        use produto_destaque("startup", _("Total do mês"), st_gastos_dinheiro(st_gastos_total()), tam)
        use st_gastos_efeito(tam)
    elif modulo == "lancamentos":
        text _("Lançamentos · amostra fictícia") style "st_app_titulo" size tam
        for linha in estado["linhas"]:
            $ nome, separador, detalhe = __(linha["nome"]).partition(" · ")
            $ voltou = linha["id"] in st_gastos_mudanca.get("voltou", ())
            use produto_linha("startup", st_gastos_icone(linha["id"]), atual=voltou):
                vbox:
                    xsize 375
                    yalign 0.5
                    text nome style "st_app_texto" size tam
                    text (linha["id"] + (" · " + detalhe if detalhe else "")) style "miudo_meta" size (tam - 6)
                    if voltou:
                        text _("Voltou agora") style "st_app_titulo" size (tam - 6)
                text st_gastos_dinheiro(linha["valor"]) style "st_app_texto" size tam bold True yalign 0.5 min_width 205
                button:
                    style "miudo_icone_botao"
                    yalign 0.5
                    id ("st_gastos_excluir_" + linha["id"])
                    alt (__("Excluir ") + nome + " " + linha["id"])
                    action Function(ui_manter_tela, st_gastos_acao, "abrir", linha["id"])
                    add rw_icone("lixo", "#5b3bc4", 40)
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
                        use st_gastos_efeito(tam)
                        text (_("IDs presentes: {ids}").format(ids=", ".join(l["id"] for l in estado["linhas"]))) style "st_app_texto" size tam
                        text estado["feedback"] style "st_app_texto" size tam
                hbox:
                    spacing 24
                    textbutton _("Cancelar"):
                        style "painel_botao"
                        text_size tam
                        id "st_gastos_cancelar"
                        default_focus True
                        action Function(ui_manter_tela, st_gastos_acao, "cancelar")
                    textbutton _("Excluir este lançamento"):
                        style "painel_botao"
                        text_size tam
                        id "st_gastos_confirmar"
                        action Function(ui_manter_tela, st_gastos_acao, "confirmar")
                    textbutton _("Ver uma orientação"):
                        style "painel_botao"
                        text_size tam
                        id "st_gastos_resolver"
                        alt _("Explica uma solução possível sem mudar seu ensaio.")
                        action [Function(aprendizagem_orientar, "oficina_startup_exclusao"), Show("aprendizagem_oficina_orientacao", rota="startup", em_cena=em_cena)]
                text _("Esc cancela · S abre o salvamento. A confirmação mantém o mesmo ID ao carregar.") style "nb_texto" size tam
    else:
        frame:
            style "nb_painel"
            align (0.5, 0.5)
            xysize (1840, 1010)
            padding (32, 26)
            vbox:
                spacing 12
                hbox:
                    xfill True
                    text _("Bancada de exclusão") style "nb_titulo"
                    hbox:
                        spacing 24
                        align (1.0, 0.5)
                        text _("Amostra fictícia · recibo C-071") style "nb_dica" size (tam - 6) yalign 0.5
                        textbutton _("Salvar jogo"):
                            style "painel_botao"
                            text_size (tam - 4)
                            padding (30, 8, 18, 8)
                            action ShowMenu("save")
                use painel_passos([_("Testar a versão anterior"), _("Trocar a versão"), _("Repetir os testes")], st_gastos_passo(), tam - 4)
                hbox:
                    spacing 28
                    vbox:
                        xsize 850
                        use produto_assinatura("startup", _("Versão anterior") if estado["patch"] == "abrir" else _("Candidata"), tam)
                        viewport:
                            id "st_gastos_app"
                            style_prefix "nb"
                            ysize 560
                            mousewheel True
                            draggable True
                            pagekeys True
                            scrollbars "vertical"
                            vscrollbar_keyboard_focus False
                            frame:
                                style "miudo_documento"
                                padding (18, 16)
                                yminimum 560
                                vbox:
                                    spacing 12
                                    for modulo in st_interface_ordem:
                                        use st_gastos_modulo(modulo, tam)
                    viewport:
                        id "st_gastos_rolagem"
                        style_prefix "nb"
                        xsize 898
                        ysize 652
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vscrollbar_keyboard_focus False
                        vbox:
                            xsize 860
                            spacing 12
                            text (_("Revisão {rev} · escolha onde remover").format(rev=estado["revisao"])) style "nb_secao" size tam
                            for patch, titulo in (("abrir", _("Ao abrir a pergunta · versão anterior")), ("confirmar", _("Só ao confirmar · candidato"))):
                                textbutton titulo:
                                    style "painel_botao"
                                    text_size tam
                                    xfill True
                                    id ("st_gastos_patch_" + patch)
                                    selected estado["patch"] == patch
                                    action Function(ui_manter_tela, st_gastos_patch, patch)
                            text _("Três testes para fazer") style "nb_secao" size tam
                            for caso, titulo in ST_GASTOS_CASOS:
                                $ resultado = estado["testes"].get("casos", {}).get(caso)
                                frame:
                                    style "nb_cartao"
                                    padding (22, 10)
                                    hbox:
                                        xfill True
                                        text titulo style "nb_texto" size tam
                                        hbox:
                                            spacing 10
                                            align (1.0, 0.5)
                                            if resultado and resultado["ok"]:
                                                add rw_icone("visto", "#8dd694", 26, yalign=0.5)
                                                text _("passou") style "nb_texto" size (tam - 4) color "#8dd694"
                                            elif resultado:
                                                text _("falhou") style "nb_texto" size (tam - 4) color "#ffb3a8" bold True
                                            else:
                                                text _("ainda não testado") style "nb_dica" size (tam - 4)
                            textbutton _("Executar os três em cópias"):
                                style "painel_principal"
                                text_size tam
                                xfill True
                                id "st_gastos_testar"
                                action Function(ui_manter_tela, st_gastos_ensaiar)
                            text _("Ou toque na lixeira ao lado e veja o que acontece.") style "nb_dica" size (tam - 4)
                            text estado["feedback"]:
                                style "nb_texto"
                                id "st_gastos_feedback"
                                size tam
                            text _("Recibo C-071: um almoço. AL-18 repetiu AL-17; TR-09 é outra compra de mesmo valor.") style "nb_dica" size (tam - 4)
                            textbutton _("Repor amostra…"):
                                style "painel_botao"
                                text_size tam
                                id "st_gastos_repor"
                                action SetScreenVariable("repor", not repor)
                            if repor:
                                text _("Repor descarta as alterações da amostra e os testes atuais. O patch e o rastro anterior permanecem.") style "nb_texto" size tam
                                textbutton _("Repor e invalidar testes"):
                                    style "painel_botao"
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
                $ falta = st_gastos_falta()
                fixed:
                    ysize 42
                    if falta:
                        text falta id "st_gastos_falta" style "nb_texto" size tam color "#ffd45e" yalign 0.5
                hbox:
                    xfill True
                    hbox:
                        spacing 14
                        textbutton (_("Guardar pendente e voltar") if falta else _("Concluir ensaio e voltar")):
                            style "painel_botao"
                            text_size (tam - 2)
                            id "st_gastos_guardar"
                            action fechar
                        textbutton _("Material de apoio"):
                            style "painel_botao"
                            text_size (tam - 2)
                            id "st_gastos_universidade"
                            action Show("universidade_apoio", rota="startup")
                        textbutton _("Ver uma orientação"):
                            style "painel_botao"
                            text_size (tam - 2)
                            id "st_gastos_resolver"
                            alt _("Explica uma solução possível sem mudar seu ensaio.")
                            action [Function(aprendizagem_orientar, "oficina_startup_exclusao"), Show("aprendizagem_oficina_orientacao", rota="startup", em_cena=em_cena)]
                    textbutton _("Revisar entrega"):
                        style "painel_botao"
                        text_size (tam - 2)
                        xalign 1.0
                        action Show("projeto_painel", rota="startup", publicar=True)
                        id "st_gastos_entrega"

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
            text _("Organizar a lista do GranaGo") style "nb_titulo"
            text _("Escolha um módulo e depois sua posição. Os dois módulos trocam de lugar.") style "nb_texto" size tam
            hbox:
                spacing 38
                vbox:
                    spacing 20
                    xsize 690
                    text _("Qual módulo mover?") style "nb_secao" size tam
                    for modulo in ("total", "lancamentos", "acoes"):
                        textbutton ST_INTERFACE_MODULOS[modulo]:
                            style "painel_botao"
                            text_size tam
                            id ("st_interface_selecionar_" + modulo)
                            selected selecionado == modulo
                            action SetScreenVariable("selecionado", modulo)
                    null height 16
                    text _("Bia quer achar o lançamento e conferir o total. Experimente organizar a tela para essas duas tarefas.") style "nb_texto" size (tam - 2)
                    textbutton _("Ver uma sugestão"):
                        style "painel_botao"
                        text_size tam
                        id "st_interface_sugestao"
                        action Show("st_interface_sugestao")
                    text _("Selecione o módulo e clique na posição da prévia, ou pressione 1, 2 ou 3. Tab e Enter também funcionam. S salva o jogo.") style "nb_dica" size 24
                use st_interface_previa(tam, editavel=True, selecionado=selecionado)
            hbox:
                spacing 14
                textbutton _("Manter esta ordem e voltar"):
                    style "painel_botao"
                    text_size tam
                    id "st_interface_voltar"
                    action Return()
                textbutton _("Material de apoio"):
                    style "painel_botao"
                    text_size tam
                    id "st_interface_universidade"
                    action Show("universidade_apoio", rota="startup")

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
                    style "painel_botao"
                    id "st_interface_adotar"
                    action [Function(st_interface_adotar_sugestao), Hide("st_interface_sugestao")]
                textbutton _("Manter minha ordem"):
                    style "painel_botao"
                    action Hide("st_interface_sugestao")
