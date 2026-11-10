# O notebook continua dono dos estilos, foco e retorno das consultas.
screen av_cartao(texto, tam):
    frame:
        background Solid("#fffdf7")
        padding (22, 18)
        xfill True
        text texto style "nb_documento_texto" size tam

screen av_kanban(dados, tam):
    frame:
        background Solid("#235949")
        padding (24, 20)
        xfill True
        vbox:
            spacing 8
            text _("trocado / quadro do ciclo") color "#ffffff" size (tam + 10) bold True
            text (_("Capacidade adicional: {n} de {total} vagas ocupadas").format(n=dados["ocupadas"], total=dados["capacidade"])) color "#ffffff" size tam id "av_capacidade"
            text _("O plano reserva trabalho. Os casos da bancada mostram o que foi observado.") color "#e2eee7" size (tam - 2)
    hbox:
        spacing 24
        for titulo, itens in ((_("Pronto para desenvolver"), dados["no_ciclo"]), (_("Fora deste ciclo"), dados["adiados"])):
            frame:
                background Solid("#dce8e1")
                padding (20, 20)
                xsize 520
                vbox:
                    spacing 18
                    text titulo style "nb_documento_titulo" size (tam + 2)
                    for item in itens:
                        use av_cartao(item, tam)
                    if not itens:
                        text _("Nenhum cartão nesta coluna.") style "nb_documento_texto" size tam
        frame:
            style "nb_documento"
            xsize 520
            padding (20, 20)
            vbox:
                spacing 18
                text _("Evidência da bancada") style "nb_documento_titulo" size (tam + 2)
                text (_("Revisão {n}").format(n=dados["revisao"])) style "nb_documento_meta" size tam
                if dados["casos"]:
                    for caso, ok in dados["casos"]:
                        $ nome_caso = {"cancelar": _("Cancelar exclusão"), "confirmar": _("Confirmar exclusão"), "desfazer": _("Desfazer exclusão")}.get(caso, __(caso))
                        use av_cartao(nome_caso + (_(" · passou no ensaio") if ok else _(" · falhou no ensaio")), tam)
                else:
                    text _("Nenhum caso executado nesta revisão e amostra.") style "nb_documento_texto" size tam id "av_sem_ensaio"
                text _("Casos locais não comprovam lançamento nas lojas nem integração bancária.") style "nb_documento_meta" size (tam - 2)
    if dados["tem_app"]:
        text _("Composição atual do aplicativo / amostra da bancada") style "nb_secao" size (tam + 4)
        use st_interface_previa(tam)

screen av_fichas(fichas, tam):
    for ficha in fichas:
        frame:
            background Solid("#fffdf7")
            padding (20, 16)
            xfill True
            vbox:
                spacing 8
                text ficha["id"] style "nb_documento_texto" size tam bold True
                text (__("Nome preenchido") if ficha["nome"].strip() else __("Nome em branco")) style "nb_documento_texto" size tam
                text (__("Documento de demonstração: ") + ficha["documento"] if ficha["documento"] else __("Documento pendente")) style "nb_documento_meta" size (tam - 2)
                if ficha["id"] == "F-DEMO-03":
                    text _("Ficha da tentativa") style "nb_documento_texto" size tam bold True

screen av_cadastro(dados, tam):
    frame:
        style "nb_documento"
        padding (26, 22)
        vbox:
            spacing 16
            text _("ByeByeFumo / cadastro") style "nb_documento_titulo" size (tam + 8)
            text (_("Revisão {n} · amostras fictícias").format(n=dados["revisao"])) style "nb_documento_meta" size tam
            text _("Sequência escolhida") style "nb_documento_texto" size tam bold True
            text " → ".join(__(SA_CADASTRO_PASSOS[p]) for p in dados["ordem"]) style "nb_documento_texto" size tam id "av_cadastro_fluxo"
            text (_("CPF pendente: alternativa confirmada com a equipe") if dados["provisorio"] else _("CPF pendente: alternativa ainda sem confirmação")) style "nb_documento_meta" size tam
    if dados["ensaio"]:
        $ ensaio = dados["ensaio"]
        text (__(SA_CADASTRO_CASOS[dados["caso"]]) + " · " + __(SA_CADASTRO_SITUACOES[ensaio["resultado"]])) style "nb_texto" size tam bold True id "av_cadastro_resultado"
        hbox:
            spacing 24
            for titulo, fichas in ((_("Antes da tentativa"), ensaio["antes"]), (_("Depois da tentativa"), ensaio["depois"])):
                frame:
                    style "nb_documento"
                    xsize 800
                    padding (26, 22)
                    vbox:
                        spacing 14
                        text titulo style "nb_documento_titulo" size (tam + 2)
                        text (_("{n} fichas na cópia").format(n=len(fichas))) style "nb_documento_meta" size tam
                        use av_fichas(fichas, tam)
        text (_("Gravação indevida: a ficha da tentativa permaneceu mesmo após a recusa.") if ensaio["indevida"] else _("Fichas anteriores preservadas. Este resultado pertence apenas ao caso mostrado.")) style "nb_texto" size tam bold True
    else:
        frame:
            style "nb_documento"
            text _("Ainda não há tentativa válida selecionada nesta revisão. Execute um caso na bancada para comparar as fichas; alterar o fluxo ou o acordo sobre CPF exige novo ensaio.") style "nb_documento_texto" size tam id "av_sem_ensaio"

screen av_farol(dados, tam, chamado_id):
    text (_("Farol / revisão {n} · {mudanca}").format(n=dados["revisao"], mudanca=__(dict(CO_FAROL_PATCHES)[dados["patch"]]))) style "nb_texto" size tam bold True
    if dados["caso"]:
        text (_("Caso correspondente à amostra atual: ") + __(dict(CO_FAROL_CASOS + CO_FAROL_PERFIS)[dados["caso"]])) style "nb_texto" size tam
        $ chamado = dados["atual"].get(chamado_id)
        if chamado and chamado["estado"] != chamado["estado_publico"]:
            text (_("Estados divergentes: SGC — {interno}; portal — {publico}.").format(interno=__(chamado["estado"]), publico=__(chamado["estado_publico"]))) style "nb_texto" size tam bold True id "av_farol_divergencia"
        hbox:
            spacing 24
            for titulo, registros in ((_("Antes do ensaio"), dados["antes"]), (_("Depois / consulta pública"), dados["atual"])):
                vbox:
                    xsize 800
                    spacing 16
                    text titulo style "nb_secao" size (tam + 4)
                    if chamado_id in registros:
                        use co_farol_chamado(registros[chamado_id], "publica", tam)
                    else:
                        text _("Nenhum chamado registrado nesta cópia.") style "nb_texto" size tam
    else:
        frame:
            style "nb_documento"
            text _("Ainda não há um caso correspondente à mudança e à amostra atuais. Execute um caso na bancada para comparar o antes e o depois.") style "nb_documento_texto" size tam id "av_sem_ensaio"
    if chamado_id in dados["retorno"]:
        text _("Retorno de uso / cópia separada") style "nb_secao" size (tam + 4)
        use co_farol_chamado(dados["retorno"][chamado_id], "publica", tam)
    text _("A consulta mostra o que a bancada publicou. Selecionar uma mudança sem executar o caso não muda os chamados.") style "nb_dica" size tam

screen artefatos_vivos_tela(rota=None, em_cena=False):
    on "show" action Function(renpy.retain_after_load)
    modal True
    zorder 145
    default rolagem = ui.adjustment()
    default chamado_id = "48213"
    $ dados = artefato_vivo(rota)
    $ tam = 34 if texto_maior_ativo() else 28
    $ fechar = Return() if em_cena else Hide("artefatos_vivos_tela")
    key "game_menu" action fechar
    key "K_n" action fechar
    add Solid("#000000d0")
    frame:
        style "nb_painel"
        xsize 1800
        ysize 1000
        align (0.5, 0.5)
        padding (40, 28)
        vbox:
            spacing 18
            text _("Artefato do projeto") style "nb_titulo"
            text _("Estado atual da partida · consulta sem alterar o trabalho") style "nb_dica" size tam
            if dados and dados["rota"] == "corporativo":
                hbox:
                    spacing 16
                    for cid in sorted(set(dados["atual"]) | set(dados["retorno"])):
                        textbutton (_("Chamado #") + cid):
                            style "nb_botao"
                            text_size tam
                            id ("av_chamado_" + cid)
                            selected chamado_id == cid
                            action [SetScreenVariable("chamado_id", cid), Function(rolagem.change, 0)]
            viewport:
                style_prefix "nb"
                id "av_rolagem"
                ysize (590 if dados and dados["rota"] == "corporativo" else 660)
                xfill True
                yadjustment rolagem
                mousewheel True
                draggable True
                arrowkeys True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_keyboard_focus True
                vbox:
                    xsize 1640
                    spacing 22
                    if not dados:
                        text _("O instrumento ainda não está disponível nesta etapa da rota.") style "nb_texto" size tam id "av_indisponivel"
                    elif dados["rota"] == "startup":
                        use av_kanban(dados, tam)
                    elif dados["rota"] == "saude":
                        use av_cadastro(dados, tam)
                    else:
                        use av_farol(dados, tam, chamado_id)
            textbutton (_("Continuar") if em_cena else _("Voltar ao notebook")):
                style "nb_botao"
                text_size tam
                id "av_voltar"
                default_focus True
                action fechar
