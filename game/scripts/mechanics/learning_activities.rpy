# learning_activities.rpy
# -------------------------------
# ATIVIDADES: escrita livre com autoavaliação e planejamento com capacidade
# -------------------------------
# Uso nas cenas:
#   call exercicio_escrita("st_escrita_exclusao", _("A estudante precisa ..."))
#   call atividade_planejamento("st_plan_v1", itens, [0, 1], capacidade=2)
#   $ cobertura = _return
# Estado (escritas, planejamentos) e escapar_texto em logic/learning.rpy.
# Estilos nb_* em notebook_screen.rpy.

# Rascunho em edição e respostas da autoavaliação (só durante a atividade).
default escrita_atual = {}
default escrita_marcas = [False, False, False, False]
default escrita_texto_editor = ""

# Itens escolhidos (índices), última escolha do menu e resultado da conferência.
default planejamento_sel = []
default planejamento_escolha = None
default planejamento_resultado = {}

init python:

    OFICINA_ORIENTACOES = {
        "saude": _("Confira os dados e a duplicidade antes de gravar. Se a ficha for recusada, a amostra deve permanecer igual. A alternativa sem CPF exige confirmação clínica; não deduza essa regra só pelo teste."),
        "startup": _("Compare a lista e o total ao cancelar, confirmar e desfazer. Uma solução possível só remove o lançamento depois da confirmação e restaura o mesmo ID ao desfazer. Cancelar deve preservar a amostra."),
        "corporativo": _("Compare chamado, perfil, solução e histórico antes e depois. A descrição vazia deve preservar o chamado. O perfil sem permissão não deve publicar. Ao reabrir, confira se o histórico mostra o motivo e a solução anterior."),
    }

    ESCRITA_PERGUNTAS = [
        _("Fica claro quem age?"),
        _("As condições que limitam a ação estão escritas?"),
        _("O critério tem um resultado que dá para observar?"),
        _("Há uma exceção ou um caso que deve ser recusado?"),
    ]

    def escrita_guardar(eid, status):
        # Grava o rascunho atual em escritas[eid]. "confirmado" só vale com
        # os dois campos preenchidos e os quatro pontos conferidos.
        req = store.escrita_atual.get("req", "")
        crit = store.escrita_atual.get("crit", "")
        checks = sum(1 for m in store.escrita_marcas if m)
        if status == "confirmado" and not (req.strip() and crit.strip() and checks == 4):
            status = "pendente"
        store.escritas[eid] = {"req": req, "crit": crit, "checks": checks, "status": status,
                               "marcas": [bool(m) for m in store.escrita_marcas]}
        texto_atual = desescapar_texto(req) + "\n" + desescapar_texto(crit)
        evidencias = {i: trecho for i, trecho in store.escrita_atual.get("evidencias", {}).items() if trecho and trecho in texto_atual}
        if evidencias:
            store.escritas[eid]["evidencias"] = evidencias
        return status

    def escrita_associar_evidencia(criterio, trecho):
        # Localizar um trecho não interpreta seu significado nem marca o checklist.
        texto = "\n".join(desescapar_texto(store.escrita_atual.get(campo, "")) for campo in ("req", "crit"))
        trecho = (trecho or "").strip()
        if criterio not in range(len(ESCRITA_PERGUNTAS)) or not trecho or trecho not in texto:
            return False
        store.escrita_atual.setdefault("evidencias", {})[criterio] = trecho
        if "renpy" in globals():
            renpy.retain_after_load()
        return True

    def escrita_conferir_associacao(criterio, trecho):
        if escrita_associar_evidencia(criterio, trecho):
            retorno = __("Trecho localizado e associado. Confira se ele sustenta o critério; o jogo não avalia o significado do texto.")
        else:
            retorno = __("Precisa revisar: o trecho deve aparecer no requisito ou no critério. Copie as palavras que sustentam sua análise.")
        renpy.set_screen_variable("retorno", retorno, screen="escrita_evidencias_tela")

    def escrita_marcas_salvas(eid):
        # Marcas da autoavaliação guardadas em escritas[eid]. Saves anteriores
        # só têm "checks": com 4, todas valem; com menos, não há como saber
        # quais eram, e a pessoa marca de novo.
        anterior = store.escritas.get(eid) or {}
        marcas = anterior.get("marcas")
        if marcas and len(marcas) == 4:
            return [bool(m) for m in marcas]
        return [anterior.get("checks", 0) == 4] * 4

    def escrita_sugestao(eid, etapa):
        exemplos = {
            "saude_escrita": (
                _("Quando um paciente faltar ao retorno, o sistema deve avisar no mesmo dia a profissional que acompanha o caso, para que ela tente remarcar."),
                _("Dado um retorno marcado, quando a ausência for registrada, a profissional responsável recebe o aviso no mesmo dia. Uma consulta realizada não gera aviso de falta.")),
            "st_escrita_valor": (
                _("A estudante pode corrigir o valor de um gasto para um valor maior que zero; ao confirmar, a lista e o total do mês refletem a alteração."),
                _("Dado um gasto de R$ 20 e total de R$ 100, ao confirmar a correção para R$ 25, a lista mostra R$ 25 e o total R$ 105. Zero ou valor negativo é recusado sem mudar o gasto.")),
            "co_reabrir": (
                _("A pessoa solicitante pode reabrir um chamado resolvido informando o motivo. O chamado volta a Em atendimento e preserva a solução anterior no histórico."),
                _("Dado um chamado resolvido da pessoa solicitante, ao informar o motivo e reabrir, o estado passa a Em atendimento e a solução anterior continua no histórico. Motivo vazio é recusado.")),
        }
        exemplo = exemplos.get(eid, (
            _("A pessoa responsável pode cancelar uma reserva futura; o horário volta a ficar disponível."),
            _("Dada uma reserva futura, ao confirmar o cancelamento, o horário fica disponível. Ao desistir, a reserva e o horário permanecem como estavam.")))
        return exemplo[etapa - 1]

    def escrita_adotar_sugestao(eid, etapa):
        store.escrita_texto_editor = escrita_sugestao(eid, etapa)

    def planejamento_indices(itens, necessarios):
        # Aceita índices ou os próprios textos dos itens.
        return [n if isinstance(n, int) else itens.index(n) for n in necessarios]

    def planejamento_rolar(ajuste, passo):
        # O limite só é conhecido depois de o viewport medir os cartões.
        ajuste.change(max(0, min(ajuste.range, ajuste.value + passo)))

    def planejamento_legenda(itens, capacidade):
        limite = min(capacidade, len(itens))
        return __("Plano da entrega: {usados} de {limite} vagas usadas. Cada item ocupa uma vaga.").format(
            usados=len(store.planejamento_sel), limite=limite)

    def planejamento_opcoes(itens, capacidade):
        sel = store.planejamento_sel
        limite = min(capacidade, len(itens))
        opcoes = []
        if len(sel) < limite:
            for i, item in enumerate(itens):
                if i not in sel:
                    opcoes.append((__("Adicionar: {item}").format(item=__(item)), ("add", i)))
        for i in sel:
            opcoes.append((__("Retirar: {item}").format(item=__(itens[i])), ("del", i)))
        if len(sel) == limite:
            opcoes.append((__("Conferir este plano"), ("conferir", None)))
        return opcoes

    def planejamento_aplicar(escolha):
        acao, i = escolha
        if acao == "add" and i not in store.planejamento_sel:
            store.planejamento_sel.append(i)
        elif acao == "del" and i in store.planejamento_sel:
            store.planejamento_sel.remove(i)

    def planejamento_conferir(pid, itens, necessarios):
        # Calcula a cobertura do plano atual, grava em planejamentos[pid] e
        # devolve {"cobertura", "total", "faltando": textos que ficaram de fora}.
        idx = planejamento_indices(itens, necessarios)
        sel = list(store.planejamento_sel)
        cobertura = sum(1 for n in idx if n in sel)
        faltando = [__(itens[n]) for n in idx if n not in sel]
        anterior = store.planejamentos.get(pid)
        questao = "st_d15_plano" if pid == "st_plano" else pid
        # No legado não há ordem temporal do apoio: None conserva essa lacuna.
        primeiro_apoio = anterior.get("primeira_com_apoio") if anterior else questao in getattr(store, "aprendizagem_apoios", set())
        store.planejamentos[pid] = {
            "selecionados": sel,
            "cobertura": cobertura,
            "total": len(idx),
            "primeira_cobertura": anterior["primeira_cobertura"] if anterior else cobertura,
            "primeira_com_apoio": primeiro_apoio,
        }
        if hasattr(store, "universidade_registrar_operacao"):
            universidade_registrar_operacao(current_route(), "planejamento", {
                "plano": pid, "selecionados": sel, "cobertura": cobertura, "total": len(idx)})
        return {"cobertura": cobertura, "total": len(idx), "faltando": ", ".join(faltando)}

    def planejamento_retomada(pid, itens, capacidade):
        # Seleção do último plano conferido, só se ainda for válida; senão, vazio.
        sel = (store.planejamentos.get(pid) or {}).get("selecionados")
        limite = min(capacidade, len(itens))
        if not isinstance(sel, (list, tuple)) or len(sel) > limite or len(set(sel)) != len(sel):
            return []
        if not all(type(i) is int and 0 <= i < len(itens) for i in sel):
            return []
        return list(sel)

    def planejamento_resolver(pid, itens, necessarios, capacidade):
        indices = planejamento_indices(itens, necessarios)
        limite = min(capacidade, len(itens))
        if len(set(indices)) != len(indices) or len(indices) > limite:
            raise ValueError("As necessidades precisam caber na capacidade da atividade")
        store.planejamento_sel = indices + [i for i in range(len(itens)) if i not in indices][:limite - len(indices)]
        return planejamento_conferir(pid, itens, necessarios)


# -------------------------------
# Escrita livre de requisito + critério, com revisão e autoavaliação
# -------------------------------
label exercicio_escrita(eid, pedido):
    $ renpy.dynamic("rw_audio_activity")
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ rw_audio_activity = True
    # Escrita livre de um requisito e de um critério de aceitação. Guarda em
    # escritas[eid] = {"req", "crit", "checks", "status", "marcas"}; chamado
    # de novo com o mesmo eid, retoma o rascunho e as marcas da autoavaliação.
    # O jogo não avalia o significado do texto: quem escreve confere os
    # quatro pontos.
    $ escrita_atual = dict(escritas.get(eid, {"req": "", "crit": ""}))
    $ escrita_marcas = escrita_marcas_salvas(eid)
    if escrita_atual["req"] or escrita_atual["crit"]:
        "Você retoma o rascunho guardado no notebook. Edite os campos e use o botão para seguir."
    else:
        "Escreva com suas palavras. Pode ser breve. Depois é você quem vai revisar o rascunho."

label .redigir:
    window hide
    $ escrita_texto_editor = desescapar_texto(escrita_atual["req"])
    call screen escrita_input(_("Quem pode fazer o quê, e sob quais condições?"), pedido, 1, desescapar_texto(escrita_atual["req"]), eid=eid)
    $ escrita_atual["req"] = escapar_texto(_return)
    $ escrita_texto_editor = desescapar_texto(escrita_atual["crit"])
    call screen escrita_input(_("Descreva a situação inicial, a ação e um resultado que dá para conferir."), pedido, 2, desescapar_texto(escrita_atual["crit"]), eid=eid)
    $ escrita_atual["crit"] = escapar_texto(_return)

    call screen escrita_revisao(pedido)
    if _return == "reescrever":
        window auto
        jump .redigir

    $ escrita_atual["status"] = escrita_guardar(eid, _return)
    $ rw_audio_activity = rw_audio_activity_before
    window auto
    if escrita_atual["status"] == "confirmado":
        "Rascunho guardado como confirmado por você. O jogo não avalia o significado do texto: o próximo passo seria revisar com a equipe e com quem fez o pedido."
    else:
        "Rascunho guardado como pendente. Faltou preencher um campo ou conferir algum dos quatro pontos."
    return


# -------------------------------
# Planejamento com capacidade (ex.: 2 de 4 itens)
# -------------------------------
label atividade_planejamento(pid, itens, necessarios, capacidade=2, retomar=False):
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    # O quadro mantém candidatos e compromisso da entrega lado a lado.
    # Devolve a cobertura (0..len(necessarios)) em _return e grava em
    # planejamentos[pid]. necessarios = índices (ou textos) de itens.
    # retomar=True reabre com o último plano conferido, quando ele ainda cabe.
    $ planejamento_sel = planejamento_retomada(pid, itens, capacidade) if retomar else []
    $ planejamento_escolha = None

label .escolher:
    window hide
    call screen planejamento_quadro(pid, itens, capacidade, necessarios=necessarios)
    $ planejamento_escolha = _return
    if planejamento_escolha[0] == "resolver":
        $ planejamento_resultado = planejamento_resolver(pid, itens, necessarios, capacidade)
    elif planejamento_escolha[0] != "conferir":
        $ planejamento_aplicar(planejamento_escolha)
        jump .escolher
    else:
        $ planejamento_resultado = planejamento_conferir(pid, itens, necessarios)
    call screen planejamento_quadro(pid, itens, capacidade, True, necessarios=necessarios)
    if _return == "revisar":
        jump .escolher
    window auto
    call universidade_conversar_plano(pid, itens) from _universidade_retorno_plano
    return planejamento_resultado["cobertura"]

screen aprendizagem_oficina_orientacao(rota, etapa="resolucao", em_cena=True):
    modal True
    zorder 190
    add Solid("#070d13ed")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1450
        padding (40, 32)
        vbox:
            spacing 24
            text _("Orientação · solução possível") style "nb_titulo"
            text OFICINA_ORIENTACOES[rota] style "nb_texto" size (34 if texto_maior_ativo() else 28) xmaximum 1320
            text _("Seu ensaio continua como estava. Você pode voltar e experimentar ou aplicar o exemplo com apoio. A evidência produzida será de ensaio; publicar exige Revisar entrega.") style "nb_dica" size (32 if texto_maior_ativo() else 27) xmaximum 1320
            textbutton _("Voltar e experimentar") style "nb_botao" id "oficina_orientacao_voltar" default_focus True action Hide("aprendizagem_oficina_orientacao")
            textbutton _("Aplicar exemplo e ensaiar com apoio"):
                style "nb_botao"
                id "oficina_orientacao_aplicar"
                if rota == "saude":
                    action [Hide("aprendizagem_oficina_orientacao"), (Return("resolver") if em_cena else Call("sa_cadastro_ajuda", reabrir=True, from_current=True))]
                elif rota == "startup":
                    action [Function(ui_manter_tela, st_gastos_resolver), Hide("aprendizagem_oficina_orientacao")]
                else:
                    action [Function(ui_manter_tela, co_farol_resolver, etapa), Hide("aprendizagem_oficina_orientacao")]
    key "game_menu" action Hide("aprendizagem_oficina_orientacao")


# -------------------------------
# Telas da escrita
# -------------------------------
screen escrita_input(prompt, pedido="", etapa=1, inicial="", eid=""):
    modal True
    zorder 130
    on "show" action Function(renpy.retain_after_load)
    # O store também preserva o campo ainda não entregue ao salvar/carregar.
    $ texto = escrita_texto_editor
    $ tam = 34 if texto_maior_ativo() else 28
    $ empresa = __(route_data()["empresa"])
    $ toque = teclado_virtual_ativo()
    add Solid("#101f24d9")
    frame:
        style "doc_painel"
        align (0.5, 0.5)
        xsize 1800
        ysize 1000
        fixed:
            vbox:
                spacing 10
                text _("Especificação de requisito") style "doc_titulo"
                text _("[empresa]  /  Documento de trabalho  /  Rascunho em edição") style "doc_meta" size (tam - 4)
            hbox:
                ypos 110
                spacing 28
                frame:
                    style "doc_folha"
                    xsize 1190
                    ysize 720
                    vbox:
                        spacing 12
                        viewport:
                            style_prefix "doc"
                            ysize 140
                            xfill True
                            mousewheel True
                            draggable True
                            scrollbars "vertical"
                            vbox:
                                spacing 10
                                text _("ORIGEM · pedido recebido") style "doc_secao" size (tam - 4)
                                text pedido style "doc_texto" size tam xmaximum 1090
                        add Solid("#d5ddd6") xsize 1110 ysize 2
                        text (_("RQ · Requisito") if etapa == 1 else _("CA · Critério de aceitação")) style "doc_secao" size tam
                        text prompt style "doc_meta" size (tam - 4) xmaximum 1100
                        frame:
                            background Solid("#e0e8e2")
                            padding (3, 3)
                            xfill True
                            if toque:
                                button:
                                    id "input"
                                    style "doc_folha"
                                    ysize 260
                                    xfill True
                                    hover_background Solid("#eef4ef")
                                    alt (_("Editar: ") + (texto or prompt))
                                    action Show("editor_toque", alvo=VariableInputValue("escrita_texto_editor", default=False), titulo=(_("RQ · Requisito") if etapa == 1 else _("CA · Critério de aceitação")), limite=400, excluir="")
                                    text (texto or _("Toque aqui para escrever.")) size tam color ("#24332f" if texto else "#6b7d75") xmaximum 1050
                            else:
                                frame:
                                    style "doc_folha"
                                    ysize 260
                                    input:
                                        id "input"
                                        value VariableInputValue("escrita_texto_editor", returnable=False)
                                        length 400
                                        exclude ""
                                        size tam
                                        color "#24332f"
                                        xmaximum 1050
                        text _("[len(texto)] / 400 caracteres") style "doc_meta" size (tam - 6)
                frame:
                    style "doc_margem"
                    xsize 478
                    ysize 720
                    viewport:
                        style_prefix "doc"
                        mousewheel True
                        scrollbars "vertical"
                        vbox:
                            spacing 20
                            text _("Roteiro de revisão") style "doc_secao" size tam
                            textbutton _("Ver uma sugestão"):
                                style "doc_botao"
                                text_size tam
                                id "escrita_sugestao"
                                action Show("escrita_exemplo", eid=eid, etapa=etapa)
                            text (_("1. Requisito · em edição\n2. Critério · a seguir\n3. Revisão e registro") if etapa == 1 else _("1. Requisito · preenchido\n2. Critério · em edição\n3. Revisão e registro")) style "doc_texto" size tam xmaximum 400
                            add Solid("#9fb6a9") xsize 380 ysize 2
                            text _("Confira antes de guardar") style "doc_secao" size (tam - 2)
                            for pergunta in ESCRITA_PERGUNTAS:
                                text ("• " + __(pergunta)) style "doc_texto" size (tam - 2) xmaximum 390
            vbox:
                ypos 850
                spacing 12
                if toque:
                    text _("Toque no campo para escrever. Concluir guarda o texto; depois use o botão para seguir.") style "doc_meta" size (tam - 6)
                else:
                    text _("Escreva livremente. Para seguir, use o botão ou Ctrl + Enter. Enter sozinho mantém este campo aberto.") style "doc_meta" size (tam - 6)
                textbutton (_("Ir para o critério →") if etapa == 1 else _("Revisar o documento →")):
                    style "doc_botao"
                    text_size tam
                    id "escrita_avancar"
                    action Return(texto)

    # As teclas recebem o evento antes do input, inclusive quando o IME está ativo.
    key "K_RETURN" action NullAction()
    key "K_KP_ENTER" action NullAction()
    key "ctrl_K_RETURN" action Return(texto)

screen escrita_exemplo(eid, etapa):
    modal True
    zorder 150
    key "game_menu" action Hide("escrita_exemplo")
    add Solid("#000000b0")
    frame:
        style "doc_painel"
        align (0.5, 0.5)
        xsize 1450
        padding (40, 30)
        vbox:
            spacing 20
            text _("Uma sugestão para revisar") style "doc_titulo"
            text escrita_sugestao(eid, etapa) style "doc_texto" xmaximum 1360
            text _("É um exemplo possível. Seu texto continua no editor; adotar substitui apenas este campo. Confira os quatro pontos na revisão.") style "doc_meta" xmaximum 1360
            hbox:
                spacing 24
                textbutton _("Adotar neste campo"):
                    style "doc_botao"
                    id "escrita_adotar_sugestao"
                    action [Function(escrita_adotar_sugestao, eid, etapa), Hide("escrita_exemplo")]
                textbutton _("Manter meu texto"):
                    style "doc_botao"
                    action Hide("escrita_exemplo")

screen escrita_revisao(pedido):
    modal True
    zorder 130
    on "show" action Function(renpy.retain_after_load)
    $ tam = 34 if texto_maior_ativo() else 28
    $ empresa = __(route_data()["empresa"])
    $ marcadas = sum(1 for m in escrita_marcas if m)
    $ pode_confirmar = bool(escrita_atual["req"].strip() and escrita_atual["crit"].strip() and marcadas == 4)
    add Solid("#101f24d9")
    frame:
        style "doc_painel"
        align (0.5, 0.5)
        xsize 1800
        ysize 1000
        fixed:
            vbox:
                spacing 8
                text _("Revisão da especificação") style "doc_titulo"
                text _("[empresa]  /  Revisão pelo autor  /  [marcadas] de 4 pontos conferidos") style "doc_meta" size (tam - 4)
            hbox:
                ypos 110
                spacing 28
                frame:
                    style "doc_folha"
                    xsize 1070
                    ysize 710
                    viewport:
                        style_prefix "doc"
                        id "escrita_revisao_texto"
                        xfill True
                        yfill True
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vbox:
                            spacing 18
                            xsize 980
                            text _("ORIGEM · pedido recebido") style "doc_secao" size (tam - 4)
                            text pedido style "doc_texto" size tam xmaximum 960
                            add Solid("#d5ddd6") xsize 960 ysize 2
                            text _("RQ · Requisito") style "doc_secao" size tam
                            text (escrita_atual["req"] or _("Campo ainda vazio")) style "doc_texto" size tam xmaximum 960
                            add Solid("#d5ddd6") xsize 960 ysize 2
                            text _("CA · Critério de aceitação") style "doc_secao" size tam
                            text (escrita_atual["crit"] or _("Campo ainda vazio")) style "doc_texto" size tam xmaximum 960
                            textbutton _("Associar critérios e evidências") style "doc_botao" text_size (tam - 2) id "escrita_evidencias" action Show("escrita_evidencias_tela")
                frame:
                    style "doc_margem"
                    xsize 598
                    ysize 710
                    viewport:
                        style_prefix "doc"
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        vbox:
                            spacing 16
                            xsize 530
                            text _("Checklist do autor") style "doc_secao" size tam
                            text _("Marque somente o que seu texto já atende.") style "doc_meta" size (tam - 4) xmaximum 510
                            for i, pergunta in enumerate(ESCRITA_PERGUNTAS):
                                textbutton ((_("CONFERIDO · ") if escrita_marcas[i] else _("PENDENTE · ")) + __(pergunta)):
                                    style "doc_botao"
                                    text_size (tam - 2)
                                    text_xmaximum 465
                                    xfill True
                                    id ("escrita_marca_%d" % i)
                                    selected escrita_marcas[i]
                                    action ToggleDict(escrita_marcas, i)
                            text _("A confirmação registra sua revisão. A equipe e quem fez o pedido ainda precisam validar o significado do texto.") style "doc_meta" size (tam - 4) xmaximum 510
            vbox:
                ypos 842
                spacing 12
                text (_("Documento pronto para registrar sua confirmação.") if pode_confirmar else _("Preencha os dois campos e confira os quatro pontos, ou guarde como pendente.")) style "doc_meta" size (tam - 4)
                hbox:
                    spacing 20
                    textbutton _("Reescrever"):
                        style "doc_botao"
                        text_size tam
                        id "escrita_reescrever"
                        action Return("reescrever")
                    textbutton _("Guardar como confirmado"):
                        style "doc_botao"
                        text_size tam
                        id "escrita_confirmar"
                        sensitive pode_confirmar
                        action Return("confirmado")
                    textbutton _("Guardar como pendente"):
                        style "doc_botao"
                        text_size tam
                        id "escrita_pendente"
                        action Return("pendente")

screen escrita_evidencias_tela():
    modal True
    zorder 185
    default criterio = 0
    default trecho = ""
    default retorno = ""
    $ tam = 34 if texto_maior_ativo() else 28
    add Solid("#070d13ed")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1600
        ysize 950
        padding (36, 28)
        fixed:
            text _("Checklist · critério e evidência") style "nb_titulo"
            viewport:
                ypos 85
                ysize 640
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    spacing 16
                    grid 2 2:
                        spacing 16
                        for i, pergunta in enumerate(ESCRITA_PERGUNTAS):
                            textbutton __(pergunta) style "nb_botao" text_size tam xsize 710 text_xmaximum 650 id ("evidencia_criterio_%d" % i) selected criterio == i action [SetScreenVariable("criterio", i), SetScreenVariable("trecho", escrita_atual.get("evidencias", {}).get(i, "")), SetScreenVariable("retorno", "")]
                    frame:
                        style "nb_documento"
                        xsize 1450
                        vbox:
                            spacing 12
                            text escrita_atual.get("req", "") style "nb_documento_texto" size tam xmaximum 1360
                            text escrita_atual.get("crit", "") style "nb_documento_texto" size tam xmaximum 1360
                    text _("Aponte um trecho exato do requisito ou do critério acima:") style "nb_texto" size tam
                    if teclado_virtual_ativo():
                        button:
                            id "evidencia_trecho"
                            style "nb_documento"
                            xsize 1450
                            hover_background Solid("#e8eef2")
                            alt (_("Editar trecho: ") + trecho)
                            action Show("editor_toque", alvo=ScreenVariableInputValue("trecho", default=False), titulo=_("Trecho exato do requisito ou do critério"), limite=400, excluir=None)
                            text (trecho or _("Toque aqui para escrever o trecho.")) style "nb_documento_texto" size tam xmaximum 1360
                    else:
                        input value ScreenVariableInputValue("trecho") length 400 size tam xmaximum 1370
                    textbutton _("Conferir associação") style "nb_botao" id "evidencia_conferir" action Function(ui_manter_tela, escrita_conferir_associacao, criterio, trecho)
            add Solid("#46606c") xysize (1450, 2) ypos 725
            text (retorno or _("Associe um trecho exato; localizar palavras não marca o checklist nem aprova seu significado.")) style "nb_texto" size tam xmaximum 1450 ypos 745 id "evidencia_resultado"
            textbutton _("Voltar à revisão") style "nb_botao" ypos 835 id "evidencia_voltar" action Hide("escrita_evidencias_tela")
    key "game_menu" action Hide("escrita_evidencias_tela")

screen planejamento_quadro(pid, itens, capacidade=2, conferido=False, necessarios=None):
    modal True
    zorder 130
    on "show" action Function(renpy.retain_after_load)
    default rolagem_candidatos = ui.adjustment()
    default orientacao = False
    key "alt_K_DOWN" action Function(planejamento_rolar, rolagem_candidatos, 360)
    key "alt_K_UP" action Function(planejamento_rolar, rolagem_candidatos, -360)
    $ tam = 34 if texto_maior_ativo() else 28
    $ limite = min(capacidade, len(itens))
    $ empresa = __(route_data()["empresa"])
    add Solid("#101f24d9")
    if pid == "st_plano":
        use planejamento_kanban_granago(pid, itens, limite, conferido, necessarios, rolagem_candidatos, orientacao)
    else:
        # O nome do Instituto e o contador ocupam duas linhas com Texto maior.
        $ extra_cabecalho = 36 if texto_maior_ativo() else 0
        frame:
            style "doc_painel"
            align (0.5, 0.5)
            xsize 1800
            ysize 1000
            fixed:
                vbox:
                    spacing 8
                    text _("Plano da próxima entrega") style "doc_titulo"
                    text _("[empresa]  /  Cada cartão ocupa uma vaga  /  [len(planejamento_sel)] de [limite] vagas usadas") style "doc_meta" size (tam - 4)
                hbox:
                    ypos (110 + extra_cabecalho)
                    spacing 26
                    for coluna in (False, True):
                        frame:
                            style "doc_folha"
                            xsize 846
                            ysize ((555 if conferido else 680) - extra_cabecalho)
                            vbox:
                                spacing 16
                                text (_("SELECIONADO · compromisso da entrega") if coluna else _("CANDIDATO · fora desta entrega")) style "doc_secao" size (tam - 2) xmaximum 780
                                if coluna:
                                    hbox:
                                        spacing 8
                                        for vaga in range(limite):
                                            frame:
                                                background Solid("#426a59" if vaga < len(planejamento_sel) else "#dce5e1")
                                                padding (12, 6)
                                                text str(vaga + 1) color ("#ffffff" if vaga < len(planejamento_sel) else "#4b625a") size (tam - 2)
                                viewport:
                                    style_prefix "doc"
                                    id ("planejamento_selecionados" if coluna else "planejamento_candidatos")
                                    yadjustment (None if coluna else rolagem_candidatos)
                                    ysize ((395 if conferido else 520) - extra_cabecalho)
                                    mousewheel True
                                    draggable True
                                    pagekeys True
                                    scrollbars "vertical"
                                    vbox:
                                        spacing 14
                                        xsize 765
                                        if not coluna and (orientacao or ("st_d15_plano" if pid == "st_plano" else pid) in aprendizagem_apoios):
                                            text (_("Solução possível: ") + ", ".join(__(itens[i]) for i in planejamento_indices(itens, necessarios or [])) + _(". Preserve as necessidades antes dos extras; selecione os cartões e confira o plano.")) style "doc_meta" size (tam - 4) xmaximum 710
                                        for i, item in enumerate(itens):
                                            if (i in planejamento_sel) == coluna:
                                                frame:
                                                    background Solid("#edf2ee")
                                                    padding (16, 10)
                                                    xfill True
                                                    vbox:
                                                        spacing 8
                                                        text (_("ITEM %02d") % (i + 1)) style "doc_meta" size (tam - 6)
                                                        text __(item) style "doc_texto" size tam xmaximum 710
                                                        if not conferido:
                                                            textbutton (_("Retirar deste plano") if coluna else _("Selecionar para entrega →")):
                                                                style "doc_botao"
                                                                text_size (tam - 4)
                                                                padding (14, 8)
                                                                id ("planejamento_item_%d" % i)
                                                                sensitive (coluna or len(planejamento_sel) < limite)
                                                                action Return(("del" if coluna else "add", i))
                                        if coluna and not planejamento_sel:
                                            text _("A entrega ainda está vazia. Selecione os cartões que atendem à necessidade confirmada.") style "doc_meta" size tam xmaximum 710
                                        if not coluna and len(planejamento_sel) == len(itens):
                                            text _("Todos os candidatos estão no plano.") style "doc_meta" size tam xmaximum 710
                vbox:
                    ypos (690 if conferido else 820)
                    spacing 12
                    if conferido:
                        frame:
                            style "doc_margem"
                            xsize 1718
                            ysize 164
                            viewport:
                                style_prefix "doc"
                                mousewheel True
                                pagekeys True
                                scrollbars "vertical"
                                vbox:
                                    spacing 8
                                    text _("Cobertura da necessidade: [planejamento_resultado['cobertura']] de [planejamento_resultado['total']]") style "doc_secao" size tam
                                    if planejamento_resultado["faltando"]:
                                        text _("Fora do plano: [planejamento_resultado['faltando']]") style "doc_aviso" size (tam - 2) xmaximum 1610
                                    else:
                                        text _("O plano inclui todas as partes da necessidade confirmada para esta entrega.") style "doc_texto" size (tam - 2) xmaximum 1610
                                    text _("Extras podem voltar em outra rodada. A equipe ainda conferiria tamanho, dependências e riscos antes de assumir a entrega.") style "doc_meta" size (tam - 4) xmaximum 1610
                        hbox:
                            spacing 24
                            textbutton _("Revisar os itens escolhidos"):
                                style "doc_botao"
                                text_size tam
                                id "planejamento_revisar"
                                action Return("revisar")
                            textbutton _("Continuar com este plano"):
                                style "doc_botao"
                                text_size tam
                                id "planejamento_concluir"
                                action Return("concluir")
                    else:
                        text (_("Capacidade preenchida. Retire um cartão para abrir vaga. Alt + setas rola candidatos.") if len(planejamento_sel) == limite else _("Preencha as vagas para conferir. Alt + setas rola candidatos; Page Up / Down rola selecionados.")) style "doc_meta" size (tam - 4) xmaximum 1680
                        hbox:
                            spacing 24
                            textbutton _("Ver uma orientação"):
                                style "doc_botao"
                                text_size tam
                                id "planejamento_resolver"
                                alt _("Revela uma solução possível sem selecionar cartões nem conferir o plano.")
                                action [Function(aprendizagem_orientar, ("st_d15_plano" if pid == "st_plano" else pid)), SetScreenVariable("orientacao", True)]
                            textbutton _("Conferir este plano"):
                                style "doc_botao"
                                text_size tam
                                id "planejamento_conferir"
                                sensitive (len(planejamento_sel) == limite)
                                action [Function(aprendizagem_submeter, ("st_d15_plano" if pid == "st_plano" else pid)), Return(("conferir", None))]
