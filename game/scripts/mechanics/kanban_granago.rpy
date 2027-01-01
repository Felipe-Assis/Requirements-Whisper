# Quadro do ciclo do GranaGo (Startup, semana 5).
# É outra apresentação do mesmo estado de atividade_planejamento: os cartões
# devolvem os retornos de planejamento_quadro (add/del/conferir/revisar/concluir)
# com os mesmos ids. O pré-quadro da manhã e o ensaio no celular da Bia não
# gravam nada no store; o ensaio usa uma cópia da amostra da bancada.

init python:
    # De onde veio cada cartão de ST_PLANO_ITENS. Lorena diz isso em voz alta;
    # o cartão só mantém a informação à vista, sem dizer qual escolher.
    ST_PLANO_ORIGENS = [
        _("Entrevista com a Bia · avaliações da loja"),
        _("Incidente do ônibus · avaliações da loja"),
        _("Proposta do Vinícius na entrevista"),
        _("Ideia de reunião · sem relato de estudante"),
    ]

    def st_kanban_origem(i):
        return __(ST_PLANO_ORIGENS[i]) if 0 <= i < len(ST_PLANO_ORIGENS) else ""

    def st_kanban_lotacao(usadas, limite):
        if usadas >= limite:
            return __("{usadas} de {limite} vagas · ciclo cheio").format(usadas=usadas, limite=limite)
        return __("{usadas} de {limite} vagas").format(usadas=usadas, limite=limite)

    def st_kanban_aviso(itens, sel, limite, escolha):
        # Uma linha que diz o que o último toque fez e o que dá para fazer agora.
        partes = []
        if escolha and escolha[0] == "add" and escolha[1] in sel:
            partes.append(__("Item {n} entrou na vaga {v}.").format(n=escolha[1] + 1, v=sel.index(escolha[1]) + 1))
        elif escolha and escolha[0] == "del" and escolha[1] not in sel:
            partes.append(__("Item {n} voltou para A decidir.").format(n=escolha[1] + 1))
        if len(sel) >= limite:
            partes.append(__("Ciclo cheio. Para trocar, tire um cartão do ciclo; ou confira o plano."))
        else:
            partes.append(__("Toque num cartão de A decidir para levá-lo a uma vaga livre."))
        return " ".join(partes)

    # ---------------- ensaio no celular da Bia ----------------
    # Mostra o sintoma do plano conferido, não a correção da semana 6.

    def st_kanban_ensaio_modo(selecionados):
        sel = set(selecionados or [])
        if 0 in sel and 1 in sel:
            return "completo"
        if 0 not in sel and 1 not in sel:
            return "sem_excluir"
        if 0 not in sel:
            return "sem_confirmar"
        return "sem_recalculo"

    def st_kanban_ensaio_novo(modo):
        linhas = st_gastos_fixture()
        return {"modo": modo, "linhas": linhas, "total": sum(l["valor"] for l in linhas),
                "aberta": False, "pergunta": False, "cancelou": False, "fim": None}

    def st_kanban_ensaio_passo(estado, acao):
        """Devolve um novo estado; nunca altera o recebido nem o store."""
        e = dict(estado, linhas=[dict(l) for l in estado["linhas"]])
        modo = e["modo"]
        if e["fim"]:
            return e
        if acao == "tocar":
            if modo == "sem_excluir":
                e["fim"] = modo
            else:
                e["aberta"] = True
        elif acao == "excluir" and e["aberta"] and not e["pergunta"]:
            if modo == "sem_confirmar":
                e["linhas"] = [l for l in e["linhas"] if l["id"] != "AL-18"]
                e["total"] -= 2000
                e["fim"] = modo
            else:
                e["pergunta"] = True
        elif acao == "cancelar" and e["pergunta"]:
            e["pergunta"] = False
            e["cancelou"] = True
        elif acao == "confirmar" and e["pergunta"]:
            e["pergunta"] = False
            e["linhas"] = [l for l in e["linhas"] if l["id"] != "AL-18"]
            if modo == "completo":
                e["total"] -= 2000
            e["fim"] = modo
        return e

    def st_kanban_ensaio_pular(estado):
        # O mesmo gesto da Bia, até o fim: tocar, excluir e, se houver, confirmar.
        e = estado
        for acao in ("tocar", "excluir", "confirmar"):
            e = st_kanban_ensaio_passo(e, acao)
        return e

    def st_kanban_ensaio_tarja(e):
        fim = e["fim"]
        if fim == "sem_excluir":
            return __("Tocar no almoço não abre nada. Sem opção de excluir, o almoço continua duas vezes.")
        if fim == "sem_confirmar":
            return __("Saiu sem perguntar. Se fosse o almoço certo, não teria volta.")
        if fim == "sem_recalculo":
            return __("A linha saiu. O total não mudou.")
        if fim == "completo":
            return __("Ao cancelar, o almoço ficou. Ao confirmar, ele saiu e o total caiu para R$ 80,00.")
        if e["pergunta"]:
            return __("O app pergunta antes. Experimente desistir uma vez, depois confirme.")
        if e["cancelou"]:
            return __("Cancelou: o almoço ficou e o total também. Agora exclua de verdade.")
        if e["aberta"]:
            return __("O almoço repetido está aberto. Faça o que a Bia faria.")
        return __("Faça o que a Bia faria com o almoço repetido.")


transform st_kanban_entra:
    alpha 0.0 xoffset -48
    easein 0.18 alpha 1.0 xoffset 0

transform st_kanban_acende:
    alpha 0.3
    easein 0.3 alpha 1.0

transform st_kanban_fixo:
    alpha 1.0

style st_kanban_cartao is button:
    background Solid("#ffffff")
    hover_background Solid("#c9f27a")
    insensitive_background Solid("#ece8f4")
    padding (20, 16)
    xfill True

style st_kanban_acao is miudo_botao:
    background Solid("#5b3bc4")
    hover_background Solid("#c9f27a")
    insensitive_background Solid("#e6e1ef")

style st_kanban_acao_text is miudo_botao_text:
    color "#ffffff"
    hover_color "#241b3d"
    insensitive_color "#66577d"

style st_kanban_secundario is miudo_botao:
    background Solid("#e2dcf5")

style st_kanban_secundario_text is miudo_botao_text

style st_kanban_viewport is viewport

style st_kanban_vscrollbar is vscrollbar:
    unscrollable "hide"
    xsize 12
    base_bar Solid("#d9d2ef")
    thumb Solid("#5b3bc4")

style st_kanban_coluna is frame:
    background Solid("#ebe6fb")
    padding (16, 14)

style st_kanban_rotulo is miudo_texto:
    bold True


# Pré-quadro da manhã: não modal, acima da caixa de fala. foco destaca a parte
# de que a Tainá está falando ("fazendo", "investigacao", "vagas", "origem").
screen st_kanban_previa(foco=None):
    zorder 5
    $ pequeno = renpy.variant("small")
    $ tam = (27 if pequeno else 30) if texto_maior_ativo() else 26
    $ alto = 1080 - altura_caixa_fala(texto_maior_ativo()) - 40
    frame:
        style "miudo_documento"
        xalign 0.5
        ypos 20
        xsize 1800
        ysize alto
        padding (24, 16)
        vbox:
            spacing 12
            use produto_assinatura("startup", _("Quadro do ciclo · semana 5"), tam)
            use st_kanban_colunas("previa", foco, ST_PLANO_ITENS, [], 2, tam, alto - 120 - (84 if pequeno else 0))


# Chamado de dentro de planejamento_quadro quando pid == "st_plano".
screen planejamento_kanban_granago(pid, itens, limite, conferido, necessarios, rolagem, orientacao):
    default postit = False
    $ tam = 34 if texto_maior_ativo() else 28
    $ sel = list(planejamento_sel)
    $ apoio = orientacao or "st_d15_plano" in aprendizagem_apoios
    if postit:
        key "game_menu" action SetLocalVariable("postit", False)
    frame:
        style "miudo_documento"
        align (0.5, 0.5)
        xsize 1800
        ysize 1000
        padding (24, 16)
        vbox:
            spacing 12
            use produto_assinatura("startup", _("Quadro do ciclo · semana 5"), tam)
            $ alto = (590 if conferido else 760) - (16 if tam > 28 else 0) - ((110 if tam > 28 else 70) if renpy.variant("small") else 0)
            use st_kanban_colunas(("conferido" if conferido else "editar"), None, itens, sel, limite, tam, alto, rolagem)
            if conferido:
                frame:
                    style "miudo_cartao"
                    xfill True
                    ysize 170
                    viewport:
                        style_prefix "st_kanban"
                        mousewheel True
                        pagekeys True
                        draggable "touch"
                        scrollbars "vertical"
                        vbox:
                            spacing 6
                            text _("Cobertura da necessidade: [planejamento_resultado['cobertura']] de [planejamento_resultado['total']]") style "st_kanban_rotulo" size tam
                            if planejamento_resultado["faltando"]:
                                text _("Fora do plano: [planejamento_resultado['faltando']]") style "miudo_texto" size (tam - 4) xmaximum 1640
                            else:
                                text _("O plano inclui todas as partes da necessidade confirmada para esta entrega.") style "miudo_texto" size (tam - 4) xmaximum 1640
                            text _("Extras podem voltar em outra rodada. A equipe ainda conferiria tamanho, dependências e riscos antes de assumir a entrega.") style "miudo_meta" size (tam - 6) xmaximum 1640
                hbox:
                    spacing 24
                    textbutton _("Revisar os itens escolhidos"):
                        style "st_kanban_secundario"
                        text_size tam
                        id "planejamento_revisar"
                        action Return("revisar")
                    textbutton _("Continuar com este plano"):
                        style "st_kanban_acao"
                        text_size tam
                        id "planejamento_concluir"
                        action Return("concluir")
            else:
                hbox:
                    spacing 20
                    xfill True
                    vbox:
                        xsize 1000
                        yalign 0.5
                        spacing 4
                        if apoio:
                            text (_("Solução possível: ") + ", ".join(__(itens[i]) for i in planejamento_indices(itens, necessarios or [])) + _(". Preserve as necessidades antes dos extras; selecione os cartões e confira o plano.")) style "miudo_meta" size (tam - 8) xmaximum 1000
                        text st_kanban_aviso(itens, sel, limite, planejamento_escolha) style "miudo_texto" size (tam - 4) xmaximum 1000 id "st_kanban_aviso"
                    hbox:
                        spacing 16
                        xalign 1.0
                        yalign 0.5
                        textbutton _("Ver uma orientação"):
                            style "st_kanban_secundario"
                            text_size (tam - 2)
                            id "planejamento_resolver"
                            alt _("Revela uma solução possível sem selecionar cartões nem conferir o plano.")
                            action [Function(aprendizagem_orientar, "st_d15_plano"), SetScreenVariable("orientacao", True)]
                        textbutton _("Conferir este plano"):
                            style "st_kanban_acao"
                            text_size (tam - 2)
                            id "planejamento_conferir"
                            sensitive (len(sel) == limite)
                            default_focus (len(sel) == limite)
                            action [Function(aprendizagem_submeter, "st_d15_plano"), Return(("conferir", None))]

    # Post-it da Bia: lembra a entrevista sem nomear cartões e não conta como apoio.
    if not conferido:
        if postit:
            frame:
                xpos 90
                ypos 330
                xsize 620
                background Solid("#f6df6b")
                padding (28, 24)
                vbox:
                    spacing 14
                    text _("Bia, na entrevista") style "st_kanban_rotulo" size (tam - 4)
                    text _("“Naquela hora? Apagar o almoço repetido, sem medo de apagar o certo. E ver o total voltar ao normal.”") style "miudo_texto" size tam xmaximum 560 id "st_kanban_postit_texto"
                    textbutton _("Fechar o post-it"):
                        style "miudo_botao"
                        text_size (tam - 4)
                        id "st_kanban_postit_fechar"
                        default_focus True
                        action SetLocalVariable("postit", False)
        else:
            button:
                xpos 1560
                ypos 22
                background Solid("#f6df6b")
                hover_background Solid("#c9f27a")
                padding (18, 10)
                id "st_kanban_postit"
                alt _("Abrir o post-it da Bia com a frase da entrevista.")
                action SetLocalVariable("postit", True)
                at Transform(rotate=-2, rotate_pad=False)
                text _("Post-it da Bia") style "st_kanban_rotulo" size (tam - 6)


# Colunas compartilhadas pelo pré-quadro e pelo quadro.
# modo: "previa" (só leitura, com destaque), "editar" ou "conferido".
screen st_kanban_colunas(modo, foco, itens, sel, limite, tam, alto, rolagem=None):
    $ pequeno = renpy.variant("small")
    $ anim = hud_movimento()
    $ editar = modo == "editar"
    $ mostrar_origem = modo != "previa" or foco == "origem"
    $ investigar = st_acordo_opcao == "investigar_agora"
    $ largura_decidir = 1100 if pequeno else 900
    $ largura_ciclo = 1752 - largura_decidir - 26 - (0 if pequeno else 356)
    $ largura_cartao = (largura_decidir - 32 - 18 - 14) // 2
    $ livres = [n for n in range(len(itens)) if n not in sel]
    vbox:
        spacing 12
        if pequeno:
            # No celular, Fazendo vira uma faixa de uma linha.
            frame:
                style "st_kanban_coluna"
                xfill True
                padding (16, 8)
                if foco in ("fazendo", "investigacao"):
                    at (st_kanban_acende if anim else st_kanban_fixo)
                    background Solid("#c9f27a")
                if investigar:
                    text _("Fazendo, fora das vagas: gasto duplicado sem sinal (Davi) · investigação do Open Finance (Otávio, uma semana)") style "miudo_texto" size (tam - 6) xmaximum 1700
                else:
                    text _("Fazendo, fora das vagas: gasto duplicado sem sinal (Davi). Importação só como investigação; protótipo do consentimento numa tarde.") style "miudo_texto" size (tam - 6) xmaximum 1700
        hbox:
            spacing 26
            if not pequeno:
                frame:
                    style "st_kanban_coluna"
                    xsize 330
                    ysize alto
                    vbox:
                        spacing 12
                        text _("Fazendo · fora das vagas") style "st_kanban_rotulo" size (tam - 4) xmaximum 290
                        frame:
                            style "miudo_cartao"
                            xfill True
                            if foco == "fazendo":
                                at (st_kanban_acende if anim else st_kanban_fixo)
                                background Solid("#c9f27a")
                            vbox:
                                spacing 6
                                text _("Corrigir o gasto duplicado sem sinal") style "miudo_texto" size (tam - 4) xmaximum 270
                                text _("Davi · id único na fila") style "miudo_meta" size (tam - 8) xmaximum 270
                        if investigar:
                            frame:
                                style "miudo_cartao"
                                xfill True
                                if foco == "investigacao":
                                    at (st_kanban_acende if anim else st_kanban_fixo)
                                    background Solid("#c9f27a")
                                vbox:
                                    spacing 6
                                    text _("Investigar a parceria do Open Finance") style "miudo_texto" size (tam - 4) xmaximum 270
                                    text _("Otávio · uma semana inteira") style "miudo_meta" size (tam - 8) xmaximum 270
                        else:
                            frame:
                                background (Solid("#c9f27a") if foco == "investigacao" else None)
                                padding (8, 8)
                                if foco == "investigacao":
                                    at (st_kanban_acende if anim else st_kanban_fixo)
                                vbox:
                                    spacing 4
                                    text _("Fora das colunas") style "miudo_meta" size (tam - 8)
                                    text _("Importação: só investigação. Protótipo do consentimento: uma tarde, sem dados reais.") style "miudo_texto" size (tam - 8) xmaximum 270

            # A decidir: cada cartão mantém sua posição; o que foi para o ciclo
            # deixa a marca de onde saiu.
            frame:
                style "st_kanban_coluna"
                xsize largura_decidir
                ysize alto
                vbox:
                    spacing 12
                    text (_("Depois da 1.0") if modo == "conferido" else _("A decidir · quatro pedidos")) style "st_kanban_rotulo" size (tam - 4)
                    viewport:
                        style_prefix "st_kanban"
                        id "planejamento_candidatos"
                        yadjustment rolagem
                        mousewheel True
                        draggable True
                        scrollbars ("vertical" if modo != "previa" else None)
                        vbox:
                            spacing 18
                            for linha in range(0, len(itens), 2):
                                hbox:
                                    spacing 18
                                    for i in range(linha, min(linha + 2, len(itens))):
                                        if i in sel:
                                            frame:
                                                xsize largura_cartao
                                                background Solid("#f7f5ff")
                                                padding (20, 16)
                                                text (__("Item {n} está na vaga {v} do ciclo.") if editar else __("Item {n} ficou no ciclo, vaga {v}.")).format(n=i + 1, v=sel.index(i) + 1) style "miudo_meta" size (tam - 6) xmaximum (largura_cartao - 40)
                                        elif editar:
                                            $ cabe = len(sel) < limite
                                            button:
                                                style "st_kanban_cartao"
                                                xsize largura_cartao
                                                id ("planejamento_item_%d" % i)
                                                sensitive cabe
                                                default_focus (cabe and i == livres[0])
                                                alt (__("{item}. Origem: {origem}. A decidir.").format(item=__(itens[i]), origem=st_kanban_origem(i)) + " " + (__("Mover para o ciclo.") if cabe else __("Sem vaga. Tire um cartão do ciclo.")))
                                                action Return(("add", i))
                                                vbox:
                                                    spacing 6
                                                    text (_("Item %d") % (i + 1)) style "miudo_meta" size (tam - 8)
                                                    text __(itens[i]) style ("miudo_texto" if cabe else "miudo_meta") size tam xmaximum (largura_cartao - 40)
                                                    text (_("Origem: ") + st_kanban_origem(i)) style "miudo_meta" size (tam - 8) xmaximum (largura_cartao - 40)
                                                    text (_("Mover para o ciclo") if cabe else _("Sem vaga · tire um cartão do ciclo")) style "st_kanban_rotulo" color ("#5b3bc4" if cabe else "#66577d") size (tam - 6) xmaximum (largura_cartao - 40)
                                        else:
                                            frame:
                                                style "miudo_cartao"
                                                xsize largura_cartao
                                                if foco == "origem":
                                                    at (st_kanban_acende if anim else st_kanban_fixo)
                                                vbox:
                                                    spacing 6
                                                    text (_("Item %d") % (i + 1)) style "miudo_meta" size (tam - 8)
                                                    text __(itens[i]) style "miudo_texto" size tam xmaximum (largura_cartao - 40)
                                                    if mostrar_origem:
                                                        text (_("Origem: ") + st_kanban_origem(i)) style "miudo_meta" size (tam - 8) xmaximum (largura_cartao - 40)

            # Neste ciclo: as vagas com a lotação ao lado.
            frame:
                style "st_kanban_coluna"
                background Solid("#e4f5c4")
                xsize largura_ciclo
                ysize alto
                if foco == "vagas":
                    at (st_kanban_acende if anim else st_kanban_fixo)
                    background Solid("#c9f27a")
                vbox:
                    spacing 12
                    hbox:
                        spacing 10
                        text _("Neste ciclo") style "st_kanban_rotulo" size (tam - 4) yalign 0.5
                        for vaga in range(limite):
                            frame:
                                yalign 0.5
                                background Solid("#5b3bc4")
                                padding (3, 3)
                                frame:
                                    background Solid("#5b3bc4" if vaga < len(sel) else "#f7f5ff")
                                    xysize (40, 36)
                                    padding (0, 0)
                                    text str(vaga + 1) color ("#ffffff" if vaga < len(sel) else "#5b3bc4") size (tam - 8) align (0.5, 0.5) bold True
                    text st_kanban_lotacao(len(sel), limite) style "miudo_texto" size (tam - 6) id "st_kanban_lotacao"
                    viewport:
                        style_prefix "st_kanban"
                        id "planejamento_selecionados"
                        mousewheel True
                        pagekeys (modo != "previa")
                        draggable "touch"
                        scrollbars ("vertical" if modo != "previa" else None)
                        vbox:
                            spacing 16
                            for vaga in range(limite):
                                if vaga < len(sel):
                                    $ i = sel[vaga]
                                    $ entrou = anim and editar and planejamento_escolha == ("add", i)
                                    if editar:
                                        button:
                                            style "st_kanban_cartao"
                                            padding (0, 0)
                                            id ("planejamento_item_%d" % i)
                                            alt __("Vaga {v} de {limite}: {item}. Tirar do ciclo.").format(v=vaga + 1, limite=limite, item=__(itens[i]))
                                            action Return(("del", i))
                                            at (st_kanban_entra if entrou else st_kanban_fixo)
                                            use st_kanban_vaga(vaga, itens, i, tam, largura_ciclo - 100, True)
                                    else:
                                        frame:
                                            background Solid("#ffffff")
                                            padding (0, 0)
                                            xfill True
                                            use st_kanban_vaga(vaga, itens, i, tam, largura_ciclo - 100, False)
                                else:
                                    frame:
                                        background Solid("#8b7bb8")
                                        padding (3, 3)
                                        xfill True
                                        frame:
                                            background Solid("#f7f5ff")
                                            padding (18, 14)
                                            xfill True
                                            vbox:
                                                spacing 4
                                                text (__("Vaga {v} · livre").format(v=vaga + 1)) style "st_kanban_rotulo" size (tam - 4)
                                                if editar:
                                                    text _("Toque num cartão de A decidir para trazê-lo.") style "miudo_meta" size (tam - 8) xmaximum (largura_ciclo - 90)


screen st_kanban_vaga(vaga, itens, i, tam, largura, editar):
    vbox:
        xfill True
        frame:
            background Solid("#5b3bc4")
            xfill True
            padding (18, 6)
            text (__("Vaga {v} · no ciclo").format(v=vaga + 1)) style "miudo_marca" size (tam - 8)
        frame:
            background None
            padding (18, 10)
            vbox:
                spacing 6
                text __(itens[i]) style "miudo_texto" size tam xmaximum largura
                text (_("Origem: ") + st_kanban_origem(i)) style "miudo_meta" size (tam - 8) xmaximum largura
                if editar:
                    text _("Tirar do ciclo") style "st_kanban_rotulo" color "#5b3bc4" size (tam - 6)


# Ensaio: a pessoa repete o gesto da Bia no app que o plano entregaria.
label st_kanban_ensaio_bia(selecionados):
    if renpy.is_skipping():
        if 0 not in selecionados and 1 not in selecionados:
            "{i}No ensaio, tocar no almoço repetido não abre nada: o app mostra uma medalha, e o almoço continua duas vezes no total.{/i}"
        elif 0 not in selecionados:
            "{i}No ensaio, o almoço repetido some no primeiro toque em Excluir, sem pergunta e sem volta.{/i}"
        elif 1 not in selecionados:
            "{i}No ensaio, o app pergunta antes de excluir. A linha sai, mas o total continua em R$ 100,00.{/i}"
    else:
        window hide
        call screen st_kanban_ensaio_bia(st_kanban_ensaio_modo(selecionados))
        window auto
    return


screen st_kanban_ensaio_bia(modo):
    modal True
    zorder 130
    default ensaio = st_kanban_ensaio_novo(modo)
    $ tam = 32 if texto_maior_ativo() else 26
    $ anim = hud_movimento()
    $ pequeno = renpy.variant("small")
    add Solid("#0b1016b0")
    vbox:
        align (0.5, 0.45)
        spacing 16
        text _("Ensaio com o plano que você montou. Nada fica gravado.") style "nb_texto" size (tam - 2) xalign 0.5 text_align 0.5
        frame:
            xalign 0.5
            xsize (780 if pequeno else 680)
            background Solid("#0c1216")
            padding (16, 16)
            vbox:
                xfill True
                frame:
                    style "miudo_cabecalho"
                    xfill True
                    padding (26, 12)
                    hbox:
                        xfill True
                        text _("GranaGo") style "miudo_marca" size (tam + 4)
                        text _("4G") style "miudo_marca" size tam xalign 1.0 yalign 0.5
                frame:
                    style "miudo_documento"
                    xfill True
                    vbox:
                        spacing 10
                        if ensaio["modo"] == "sem_excluir":
                            frame:
                                background Solid("#c9f27a")
                                xfill True
                                padding (16, 8)
                                hbox:
                                    xfill True
                                    text _("Medalha: 3 dias seguidos!") style "miudo_texto" size (tam - 2) yalign 0.5
                                    frame:
                                        xalign 1.0
                                        background Solid("#5b3bc4")
                                        padding (12, 4)
                                        text _("Compartilhar") style "miudo_marca" size (tam - 6)
                        hbox:
                            xfill True
                            vbox:
                                text _("Total do mês") style "miudo_meta" size (tam - 4)
                                text st_gastos_dinheiro(ensaio["total"]) style "st_app_titulo" size (tam + 10) id "st_kanban_ensaio_total"
                            if ensaio["fim"] == "sem_recalculo":
                                frame:
                                    xalign 1.0
                                    yalign 0.5
                                    background Solid("#b3261e")
                                    padding (12, 6)
                                    text _("não atualizado") style "miudo_marca" size (tam - 6)
                        for linha in ensaio["linhas"]:
                            if linha["id"] == "AL-18" and not ensaio["fim"] and not ensaio["pergunta"]:
                                button:
                                    style "miudo_botao"
                                    xfill True
                                    selected ensaio["aberta"]
                                    id "st_kanban_ensaio_linha"
                                    default_focus (not ensaio["aberta"])
                                    alt __("{nome}, {valor}. Tocar para abrir.").format(nome=__(linha["nome"]), valor=st_gastos_dinheiro(linha["valor"]))
                                    action SetScreenVariable("ensaio", st_kanban_ensaio_passo(ensaio, "tocar"))
                                    hbox:
                                        xfill True
                                        text __(linha["nome"]) style "miudo_botao_text" size tam xmaximum (380 if tam > 26 else 440)
                                        text st_gastos_dinheiro(linha["valor"]) style "miudo_botao_text" size tam xalign 1.0
                            else:
                                frame:
                                    style "miudo_cartao"
                                    xfill True
                                    padding (18, 12)
                                    hbox:
                                        xfill True
                                        text __(linha["nome"]) style "st_app_texto" size tam xmaximum (380 if tam > 26 else 440)
                                        text st_gastos_dinheiro(linha["valor"]) style "st_app_texto" size tam xalign 1.0
                        if ensaio["pergunta"]:
                            frame:
                                style "miudo_cartao"
                                xfill True
                                background Solid("#241b3d")
                                vbox:
                                    spacing 12
                                    text _("Excluir almoço de R$ 20,00?") style "miudo_marca" size tam
                                    hbox:
                                        spacing 16
                                        textbutton _("Cancelar"):
                                            style "miudo_botao"
                                            text_size tam
                                            id "st_kanban_ensaio_cancelar"
                                            default_focus True
                                            action SetScreenVariable("ensaio", st_kanban_ensaio_passo(ensaio, "cancelar"))
                                        textbutton _("Confirmar"):
                                            style "miudo_botao"
                                            text_size tam
                                            id "st_kanban_ensaio_confirmar"
                                            action SetScreenVariable("ensaio", st_kanban_ensaio_passo(ensaio, "confirmar"))
                        elif ensaio["aberta"] and not ensaio["fim"]:
                            textbutton _("Excluir"):
                                style "miudo_botao"
                                text_size tam
                                id "st_kanban_ensaio_excluir"
                                default_focus True
                                action SetScreenVariable("ensaio", st_kanban_ensaio_passo(ensaio, "excluir"))
        frame:
            xalign 0.5
            xmaximum 1000
            background Solid("#101820e8")
            padding (24, 14)
            if ensaio["fim"]:
                at (st_kanban_acende if anim else st_kanban_fixo)
            text st_kanban_ensaio_tarja(ensaio) style "nb_texto" size (tam + 2) text_align 0.5 xalign 0.5 id "st_kanban_ensaio_tarja"
        if ensaio["fim"]:
            textbutton _("Fechar o celular"):
                style "nb_botao"
                xalign 0.5
                id "st_kanban_ensaio_fechar"
                default_focus True
                action Return(ensaio["fim"])
        else:
            textbutton _("Pular ensaio"):
                style "nb_botao"
                xalign 0.5
                id "st_kanban_ensaio_pular"
                action SetScreenVariable("ensaio", st_kanban_ensaio_pular(ensaio))
