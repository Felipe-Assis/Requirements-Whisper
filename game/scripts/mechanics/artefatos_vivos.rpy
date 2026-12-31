# O notebook continua dono dos estilos, foco e retorno das consultas.
screen av_documento_conteudo(documento, tam, papel=False):
    # papel=True é a folha aberta dentro do notebook, que tem letra própria.
    $ fonte = gui.notebook_font if papel else gui.interface_text_font
    $ titulo = __(documento["titulo"])
    $ titulo_curto = titulo.partition(" · ")[2] or titulo
    use produto_assinatura(documento["rota"], titulo_curto, tam, fonte)
    text (__(documento["origem"]) + " · " + __(documento["estado"])) style ("nb_documento_meta" if papel else "nb_dica") font fonte size tam
    text documento["corpo"] style ("nb_documento_texto" if papel else "nb_texto") font fonte size tam id "av_documento_corpo"
    for titulo, conteudo in documento["linhas"]:
        frame:
            style "nb_documento"
            xfill True
            padding (22, 16)
            vbox:
                spacing 8
                text titulo style "nb_documento_titulo" font fonte size (tam + 2)
                text conteudo style "nb_documento_texto" font fonte size tam
    text documento["limite"] style ("nb_documento_meta" if papel else "nb_dica") font fonte size tam

screen av_documento_tela(documento):
    modal True
    zorder 145
    default rolagem = ui.adjustment()
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action Return()
    add PAINEL_VEU
    frame:
        style "nb_painel"
        xsize 1800
        ysize 1000
        align (0.5, 0.5)
        padding (40, 28)
        vbox:
            spacing 18
            viewport:
                style_prefix "nb"
                ysize 800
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
                    spacing 18
                    use av_documento_conteudo(documento, tam)
            textbutton _("Continuar"):
                style "painel_principal"
                text_size tam
                id "av_documento_voltar"
                default_focus True
                action Return()

screen av_cartao(texto, tam):
    frame:
        style "miudo_cartao"
        padding (22, 18)
        xfill True
        text texto style "miudo_texto" size tam

screen av_kanban(dados, tam):
    frame:
        style "miudo_documento"
        padding (24, 20)
        xfill True
        vbox:
            spacing 8
            use produto_assinatura("startup", _("Quadro do ciclo"), tam)
            text (_("Capacidade adicional: {n} de {total} vagas ocupadas").format(n=dados["ocupadas"], total=dados["capacidade"])) style "miudo_texto" size tam id "av_capacidade"
            text _("O plano reserva trabalho. Os casos da bancada mostram o que foi observado.") style "miudo_meta" size (tam - 2)
            text _("Adiar preserva a capacidade de duas vagas: itens fora do ciclo não foram implementados por aparecerem neste quadro.") style "miudo_meta" size (tam - 2)
            if "st_reg_metricas" in registros:
                text _("Definição de pronto acordada: cancelar a exclusão mantém R$ 100; o botão Excluir tem nome acessível. O ensaio abaixo cobre apenas os casos que declara.") style "miudo_texto" size tam id "av_definicao_pronto"
    hbox:
        spacing 24
        for titulo, itens in ((_("Pronto para desenvolver"), dados["no_ciclo"]), (_("Fora deste ciclo"), dados["adiados"])):
            frame:
                style "miudo_documento"
                padding (20, 20)
                xsize 520
                vbox:
                    spacing 18
                    text titulo style "miudo_titulo" size (tam + 2)
                    for item in itens:
                        use av_cartao(item, tam)
                    if not itens:
                        text _("Nenhum cartão nesta coluna.") style "miudo_texto" size tam
        frame:
            style "miudo_documento"
            xsize 520
            padding (20, 20)
            vbox:
                spacing 18
                text _("Evidência da bancada") style "miudo_titulo" size (tam + 2)
                text (_("Revisão {n}").format(n=dados["revisao"])) style "miudo_meta" size tam
                if dados["casos"]:
                    for caso, ok in dados["casos"]:
                        $ nome_caso = {"cancelar": _("Cancelar exclusão"), "confirmar": _("Confirmar exclusão"), "desfazer": _("Desfazer exclusão")}.get(caso, __(caso))
                        use av_cartao(nome_caso + (_(" · passou no ensaio") if ok else _(" · falhou no ensaio")), tam)
                else:
                    text _("Nenhum caso executado nesta revisão e amostra.") style "miudo_texto" size tam id "av_sem_ensaio"
                text _("Casos locais não comprovam lançamento nas lojas nem integração bancária.") style "miudo_meta" size (tam - 2)
    if dados["tem_app"]:
        text _("Composição atual do aplicativo / amostra da bancada") style "nb_secao" size (tam + 4)
        use st_interface_previa(tam)

screen av_fichas(fichas, tam):
    for ficha in fichas:
        frame:
            style "byebyefumo_documento"
            padding (20, 16)
            xfill True
            vbox:
                spacing 8
                text ficha["id"] style "byebyefumo_texto" size tam bold True
                text (__("Nome preenchido") if ficha["nome"].strip() else __("Nome em branco")) style "byebyefumo_texto" size tam
                text (__("Documento de demonstração: ") + ficha["documento"] if ficha["documento"] else __("Documento pendente")) style "byebyefumo_meta" size (tam - 2)
                if ficha["id"] == "F-DEMO-03":
                    text _("Ficha da tentativa") style "byebyefumo_texto" size tam bold True

screen av_cadastro(dados, tam):
    frame:
        style "byebyefumo_documento"
        padding (26, 22)
        vbox:
            spacing 16
            use produto_assinatura("saude", _("Cadastro · sequência e fichas"), tam)
            text (_("Revisão {n} · amostras fictícias").format(n=dados["revisao"])) style "byebyefumo_meta" size tam
            text _("Sequência escolhida") style "byebyefumo_texto" size tam bold True
            text " → ".join(__(SA_CADASTRO_PASSOS[p]) for p in dados["ordem"]) style "byebyefumo_texto" size tam id "av_cadastro_fluxo"
            text (_("CPF pendente: alternativa confirmada com a equipe") if dados["provisorio"] else _("CPF pendente: alternativa ainda sem confirmação")) style "byebyefumo_meta" size tam
    if dados["ensaio"]:
        $ ensaio = dados["ensaio"]
        text (__(SA_CADASTRO_CASOS[dados["caso"]]) + " · " + __(SA_CADASTRO_SITUACOES[ensaio["resultado"]])) style "nb_texto" size tam bold True id "av_cadastro_resultado"
        hbox:
            spacing 24
            for titulo, fichas in ((_("Antes da tentativa"), ensaio["antes"]), (_("Depois da tentativa"), ensaio["depois"])):
                frame:
                    style "byebyefumo_documento"
                    xsize 800
                    padding (26, 22)
                    vbox:
                        spacing 14
                        text titulo style "byebyefumo_titulo" size (tam + 2)
                        text (_("{n} fichas na cópia").format(n=len(fichas))) style "byebyefumo_meta" size tam
                        use av_fichas(fichas, tam)
        text (_("Gravação indevida: a ficha da tentativa permaneceu mesmo após a recusa.") if ensaio["indevida"] else _("Fichas anteriores preservadas. Este resultado pertence apenas ao caso mostrado.")) style "nb_texto" size tam bold True
    else:
        frame:
            style "byebyefumo_documento"
            text _("Ainda não há tentativa válida selecionada nesta revisão. Execute um caso na bancada para comparar as fichas; alterar o fluxo ou o acordo sobre CPF exige novo ensaio.") style "byebyefumo_texto" size tam id "av_sem_ensaio"

screen av_farol(dados, tam, chamado_id):
    frame:
        style "compasso_documento"
        padding (24, 18)
        xfill True
        vbox:
            spacing 10
            use produto_assinatura("corporativo", _("Regra e linha de eventos"), tam)
            text _("RN-07: Reset de senha sem resposta por 72 h pode ser resolvido pela rotina, com descrição padrão e autor sistema. Não é um SLA universal para todos os chamados.") style "compasso_texto" size tam
            text _("Antes e depois: os eventos abaixo pertencem à amostra e à revisão identificadas. Reabertura acrescenta um evento e conserva a solução anterior; entrega é uma cópia separada.") style "compasso_texto" size tam
    text (_("Compasso / revisão {n} · {mudanca}").format(n=dados["revisao"], mudanca=__(dict(CO_FAROL_PATCHES)[dados["patch"]]))) style "nb_texto" size tam bold True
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
            style "compasso_documento"
            text _("Ainda não há um caso correspondente à mudança e à amostra atuais. Execute um caso na bancada para comparar o antes e o depois.") style "compasso_texto" size tam id "av_sem_ensaio"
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
    key "K_n" action fechar
    add PAINEL_VEU
    frame:
        style "nb_painel"
        xsize 1800
        ysize 1000
        align (0.5, 0.5)
        padding (40, 28)
        vbox:
            spacing 16
            if em_cena:
                key "game_menu" action fechar
                text _("Artefato do projeto") style "nb_titulo"
            else:
                use painel_cabecalho(_("Artefato do projeto"), fechar, "av_voltar", _("Voltar ao notebook"), foco=True)
            text _("Estado atual da partida · consulta sem alterar o trabalho") style "nb_dica" size tam
            if dados and dados["rota"] == "corporativo":
                hbox:
                    spacing 16
                    for cid in sorted(set(dados["atual"]) | set(dados["retorno"])):
                        textbutton (_("Chamado #") + cid):
                            style "painel_botao"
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
            if em_cena:
                textbutton _("Continuar"):
                    style "painel_principal"
                    text_size tam
                    id "av_voltar"
                    default_focus True
                    action fechar
