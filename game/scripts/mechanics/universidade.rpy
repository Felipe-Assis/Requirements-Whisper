init python:
    # A folha começa pelo que a pessoa já viu: quem observou o defeito na
    # bancada abre a comparação com a versão corrigida.
    def universidade_tema_inicial():
        bancada = getattr(store, "laboratorio_defeito_visto", False) or getattr(store, "laboratorio_observado", False)
        if bancada and universidade_estado_tema("criterio") == "nova":
            return "criterio"
        return universidade_tema_sugerido()

    def universidade_comparar_bancada():
        a = store.universidade_atividade
        if not a or a.get("tema") != "criterio":
            return False
        if not a["modo"]:
            universidade_modo("experimentar")
        if a["defeito"]:
            universidade_experimentar("defeito")
        universidade_experimentar("cancelar")
        a["feedback"] = _("Na bancada sobraram dois de três. Nesta versão corrigida, os três continuam depois de cancelar. Escolha a ideia que quer guardar.")
        return True

    def universidade_custo_aula():
        dados = IM_ACOES.get("aula", {})
        return dados.get("min", 60), abs(dados.get("energia", -1))

    # Ação de fila e IA pela tela: guarda a última ação para a faixa de resultado.
    def universidade_agir(acao, valor=None):
        a = store.universidade_atividade
        ok = universidade_experimentar(acao, valor)
        if a:
            a["ultima"] = [acao, valor, bool(ok)]
        return ok

    # Trocar o modo (ou pedir o exemplo) recomeça a faixa a partir do estado da folha.
    def universidade_escolher_modo(modo):
        ok = universidade_modo(modo)
        if ok:
            store.universidade_atividade.pop("ultima", None)
        return ok

    # Frase curta da faixa fixa: espera, troca do 1º lugar ou custo dos alarmes.
    # Os detalhes ficam na área rolável e no texto do painel esquerdo.
    def universidade_resumo(a):
        if not a:
            return ""
        acao, valor, ok = (a.get("ultima") or [None, None, True])
        if a.get("tema") == "fila":
            rodadas = a.get("rodadas", {})
            p9, p12 = UNIVERSIDADE_FILA_EMPATE
            if acao == "rodar" and not ok:
                return __("Antes de rodar, escolha quem você chama: {a} ou {b}?").format(a=p9, b=p12)
            if acao == "hipotese":
                return __("Sua aposta: {id}. Agora rode a fila e veja quem espera.").format(id=valor)
            if acao == "juntar":
                return (__("Cartazes juntos. Rode a fila e veja o que acontece com a {quem}.").format(
                    quem=__(universidade_fila_pedido(UNIVERSIDADE_FILA_REPETIDO[1])["quem"]).lower()) if a.get("juntar")
                    else __("Cartazes separados: {a} e {b} voltam a ser dois pedidos.").format(a=UNIVERSIDADE_FILA_REPETIDO[0], b=UNIVERSIDADE_FILA_REPETIDO[1]))
            regra = valor if acao == "rodar" else ("chegada" if "chegada" in rodadas else next(iter(rodadas), None))
            if not regra or regra not in rodadas:
                return _("Aposte em quem vai primeiro e rode a fila. O resultado aparece aqui.")
            r = rodadas[regra]
            primeiro = r["ordem"][0]
            if r["fora"]:
                sumido = universidade_fila_pedido(r["fora"][0])
                return __("O {id} saiu sem atendimento: a {quem} ficou sem cartaz. 1º lugar: {p}.").format(
                    id=sumido["id"], quem=__(sumido["quem"]).lower(), p=primeiro)
            outra = next((rodadas[k] for k in rodadas if k != regra), None)
            if outra and outra["ordem"][0] != primeiro and not outra["fora"]:
                # Espaços não separáveis: a mudança "10 → 5 min" não quebra no meio.
                return __("1º lugar mudou: {antes} → {agora}. O {a} esperou {ea} → {eb} min.").format(
                    antes=outra["ordem"][0], agora=primeiro, a=p9, ea=outra["espera"][p9], eb=r["espera"][p9])
            if regra == "pilha":
                return __("Pela pilha, o {b} vai primeiro. O {a} chegou antes e esperou {e} min.").format(a=p9, b=p12, e=r["espera"][p9])
            return __("Por chegada, o {a} vai primeiro e espera {ea} min; o {b}, {eb}.").format(
                a=p9, b=p12, ea=r["espera"][p9], eb=r["espera"][p12])
        if a.get("tema") == "ia":
            if acao in ("abrir", "usar") and not ok:
                return _("Antes, faça sua aposta: A, B ou tanto faz?")
            if acao == "hipotese":
                return (_("Sua aposta: tanto faz. Agora abra os erros de cada uma.") if valor == "igual"
                    else __("Sua aposta: sugestão {s}. Agora abra os erros de cada uma.").format(s=valor.upper()))
            abertos = a.get("abertos", [])
            if (acao == "usar" or (acao is None and a.get("uso"))) and a.get("uso"):
                c = universidade_ia_conferencia(a["uso"])
                ultimo = c["posicoes_urgentes"][-1]
                if c["minutos_alarmes"]:
                    return __("Pela {s}, o último chamado urgente é conferido em {p}º, depois de {m} min. Os alarmes falsos tomam {f} min.").format(
                        s=a["uso"].upper(), p=ultimo, m=c["minutos_ultimo_urgente"], f=c["minutos_alarmes"])
                return __("Pela {s}, o último urgente só é conferido em {p}º, depois de {m} min.").format(
                    s=a["uso"].upper(), p=ultimo, m=c["minutos_ultimo_urgente"])
            if len(abertos) > 1:
                perdidos = len(universidade_ia_placar("a")["perdidos"])
                return __("Mesmo 6 de 8: A deixa {n} urgentes sem alerta; B gasta {m} min com alarmes falsos.").format(
                    n=perdidos, m=universidade_ia_conferencia("b")["minutos_alarmes"])
            if abertos:
                s = abertos[0]
                p = universidade_ia_placar(s)
                if p["perdidos"]:
                    return __("{s}: {n} de {t}, mas {k} urgentes ficaram sem alerta.").format(s=s.upper(), n=p["acertos"], t=p["total"], k=len(p["perdidos"]))
                return __("{s}: {n} de {t}, nenhum urgente perdido e {k} alarmes falsos.").format(s=s.upper(), n=p["acertos"], t=p["total"], k=len(p["alarmes"]))
            return _("Faça sua aposta e abra os erros. O resultado aparece aqui.")
        return ""

    def universidade_corpo_nota(tema, rota=None):
        rota = rota or current_route()
        alvo = "universidade_%s_%s" % (rota, tema)
        return next((d["corpo"] for d in universidade_documentos(rota) if d["id"] == alvo), "")

label universidade_aula_aberta:
    $ renpy.dynamic("uni_nova", "uni_convite")
    show campus_aula_material
    if campus_na_mesa():
        show campus_aula_folhas onlayer meio
    "{i}[NOME_DEVELOPER_QUALITY] conduz a atividade como convidada da aula aberta. A experiência dela com qualidade ajuda a propor os exemplos de hoje.{/i}"
    $ uni_convite = universidade_convite()
    $ uni_nova = universidade_iniciar(universidade_tema_inicial())
    show developer_quality positive at (campus_sentado if campus_na_mesa() else campus_pessoa)
    if uni_nova:
        developer_quality "[uni_convite] Os exemplos são fictícios: dá para testar uma ideia sem expor o projeto do estágio."
        hide developer_quality
        "{i}Na mesa, cada folha deixa você mexer, comparar e guardar o que viu. Uma delas cabe na hora de hoje.{/i}"
    else:
        developer_quality "Você já passou por todas as folhas. Hoje dá para rever o que guardou e escolher o que levar ao estágio."
        hide developer_quality
        "{i}Todas as folhas já estão no seu caderno. Rever não cria uma nota nova; preparar uma ideia deixa o apoio pronto para a próxima operação.{/i}"
    call screen universidade_aula(nova=uni_nova)
    if _return == "concluida":
        "{i}Você guarda uma ideia da aula. Ela ainda precisa encontrar uma situação real: a folha não alterou o projeto do estágio.{/i}"
    elif _return == "revisitada":
        "{i}Você fecha o caderno. O encontro usou o tempo da aula e conta como presença; as notas continuam como estavam.{/i}"
    else:
        "{i}Você deixa a folha para depois, sem guardar nota. O encontro já usou o tempo da aula e conta como presença; a folha continua nova para outra noite.{/i}"
    hide campus_aula_material
    hide campus_aula_folhas onlayer meio
    return

screen universidade_folha_hierarquia(a, tam):
    vbox:
        spacing 12
        text _("Caixa de lembretes · amostra da aula") style "nb_documento_titulo" size 30
        for modulo in a["ordem"]:
            button:
                xfill True
                background Solid("#e1e9e3" if modulo == "resposta" else "#f2e5c9" if modulo == "enfeite" else "#ffffff")
                hover_background Solid("#bfd9d0")
                padding (18, 12)
                id ("uni_modulo_" + modulo)
                sensitive bool(a["modo"])
                action Function(ui_manter_tela, universidade_experimentar, "organizar", modulo)
                vbox:
                    spacing 4
                    if modulo == "enfeite":
                        text _("MOSTRA DE IDEIAS") color "#725b2b" size 34 bold True
                        text _("Uma tarde para compartilhar trabalhos") style "nb_documento_meta" size 22
                    elif modulo == "lista":
                        text _("Meus lembretes") style "nb_documento_titulo" size tam
                        text _("• Separar a amostra\n• Levar o caderno") style "nb_documento_texto" size tam
                        if a["guardado"]:
                            text _("• Conferir a luz da mesa") style "nb_documento_texto" size tam
                    else:
                        text _("Resposta da ação") style "nb_documento_titulo" size tam
                        text (_("Lembrete guardado · confira a lista") if a["guardado"] else _("Ainda não houve um clique em Guardar")) style "nb_documento_texto" size tam
        textbutton _("Guardar um lembrete"):
            style "nb_botao"
            id "uni_guardar_lembrete"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "guardar")

screen universidade_folha_criterio(a, tam):
    vbox:
        spacing 18
        text _("Teste de cancelamento · três lembretes fictícios") style "nb_documento_titulo" size 30
        if a.get("laboratorio_anterior"):
            frame:
                background Solid("#f2e5c9")
                padding (18, 12)
                xfill True
                vbox:
                    spacing 8
                    text _("Da bancada do laboratório: Cancelar deixou dois dos três lembretes.") style "nb_documento_titulo" size tam
                    text _("Esta folha usa a versão corrigida. Cancele e compare com o que você viu.") style "nb_documento_texto" size tam
                    textbutton _("Comparar com a versão corrigida"):
                        style "nb_botao"
                        text_size 24
                        id "uni_comparar_bancada"
                        sensitive not a["testado"]
                        action Function(ui_manter_tela, universidade_comparar_bancada)
        text (_("Resultado do cancelamento nesta versão") if a["testado"] else _("Ainda sem cancelamento nesta versão")) style "nb_documento_meta" size 23
        hbox:
            spacing 35
            for lado, quantidade in ((_('Antes'), a["antes"]), (_('Depois'), a["depois"])):
                vbox:
                    spacing 10
                    text lado style "nb_documento_titulo" size tam
                    for n in range(quantidade):
                        frame:
                            background Solid("#dce8e1")
                            padding (18, 12)
                            xsize 330
                            text (__("Lembrete {n}").format(n=n + 1)) style "nb_documento_texto" size tam
        textbutton (_("Versão: cancela e preserva a lista") if not a["defeito"] else _("Versão: diz Cancelado, mas perde um item")):
            style "nb_botao"
            text_size 24
            id "uni_trocar_versao"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "defeito")
        textbutton _("Cancelar e conferir a lista"):
            style "nb_botao"
            id "uni_cancelar"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "cancelar")
        textbutton _("Critério: ao cancelar, conservar os mesmos lembretes"):
            style "nb_botao"
            text_size 24
            id "uni_criterio_observavel"
            sensitive bool(a["modo"])
            action Function(ui_manter_tela, universidade_experimentar, "criterio", "observavel")

screen universidade_folha_capacidade(a, tam):
    $ minutos = universidade_minutos_selecionados()
    $ escolhidos = [(cid, titulo, custo) for cid, titulo, custo in UNIVERSIDADE_CARTOES if cid in a["cartoes"]]
    $ cores = {"amostra": "#c7ddcf", "rotulos": "#edd4a0", "feedback": "#c9dceb"}
    vbox:
        spacing 14
        text _("Preparar uma mesa para a mostra") style "nb_documento_titulo" size 30
        hbox:
            spacing 24
            text (__("{n} / 90 min").format(n=minutos)) color ("#9b372e" if minutos > 90 else "#235949") size 34 bold True
            text (__("{n} min além do combinado").format(n=minutos - 90) if minutos > 90 else __("{n} min livres").format(n=90 - minutos)) style "nb_documento_meta" size 24 yalign 0.5
        fixed:
            xsize 960 ysize 112
            add Solid("#e3e6df") xpos 0 ypos 30 xsize 810 ysize 76
            add Solid("#f0d9d5") xpos 810 ypos 30 xsize 135 ysize 76
            for n in range(4):
                text (str(n * 30) + _(" min")) xpos (n * 270) ypos 0 size 20 color "#53645f"
            for indice, (cid, titulo, custo) in enumerate(escolhidos):
                $ inicio = sum(item[2] for item in escolhidos[:indice])
                frame:
                    xpos (inicio * 9) ypos 34
                    xsize (custo * 9 - 4) ysize 68
                    padding (10, 8)
                    background Solid(cores[cid])
                    text titulo color "#243b40" size 23 bold True
            add Solid("#973c35") xpos 808 ypos 27 xsize 3 ysize 82
        hbox:
            spacing 12
            for cid, titulo, custo in UNIVERSIDADE_CARTOES:
                button:
                    xsize 320 ysize 112
                    padding (15, 12)
                    background Solid(cores[cid] if cid in a["cartoes"] else "#ffffff")
                    hover_background Solid("#d6e4df")
                    id ("uni_cartao_" + cid)
                    alt (__(titulo) + ", " + str(custo) + _(" minutos") + (_(", escolhido") if cid in a["cartoes"] else _(", fora desta tarde")))
                    sensitive bool(a["modo"])
                    action Function(ui_manter_tela, universidade_experimentar, "cartao", cid)
                    vbox:
                        spacing 5
                        text titulo color "#243b40" size (27 if texto_maior_ativo() else 24) bold True
                        text (str(custo) + _(" min") + (_(" · escolhido") if cid in a["cartoes"] else _(" · fora do plano"))) color "#405a54" size 22
        text (_("O plano ultrapassa a linha vermelha. Retire um cartão ou renegocie antes de prometer.") if minutos > 90 else _("Clique nos cartões para incluir ou retirar tarefas. A linha marca o prazo combinado.")) style "nb_documento_texto" size 24

# Fila e IA dividem a folha em três partes: comandos e faixa de resultado ficam
# fixos (visíveis no toque sem rolar); os detalhes rolam embaixo.
# Prioridade e resultado vão também em texto: a cor só reforça.
screen universidade_fila_controles(a, tam):
    $ rodadas = a.get("rodadas", {})
    vbox:
        spacing 10
        hbox:
            spacing 14
            text _("Quem você chama agora?") style "nb_documento_titulo" size tam yalign 0.5
            for pid in UNIVERSIDADE_FILA_EMPATE:
                textbutton pid:
                    style "nb_botao"
                    text_size 25
                    selected a.get("hipotese") == pid
                    id ("uni_fila_hip_" + pid.replace("-", "").lower())
                    sensitive bool(a["modo"])
                    action Function(ui_manter_tela, universidade_agir, "hipotese", pid)
        hbox:
            spacing 12
            for regra, rotulo in ((UNIVERSIDADE_FILA_REGRAS[0][0], _("Rodar pela pilha")), (UNIVERSIDADE_FILA_REGRAS[1][0], _("Rodar por chegada"))):
                textbutton rotulo:
                    style "nb_botao"
                    text_size 23
                    selected regra in rodadas
                    id ("uni_fila_rodar_" + regra)
                    sensitive bool(a["modo"])
                    action Function(ui_manter_tela, universidade_agir, "rodar", regra)
            textbutton (_("Separar os cartazes") if a.get("juntar") else _("Juntar cartazes iguais")):
                style "nb_botao"
                text_size 23
                selected a.get("juntar")
                id "uni_fila_juntar"
                sensitive bool(a["modo"])
                action Function(ui_manter_tela, universidade_agir, "juntar")

screen universidade_folha_fila(a, tam):
    $ rodadas = a.get("rodadas", {})
    $ repetido = UNIVERSIDADE_FILA_REPETIDO[1]
    vbox:
        spacing 14
        if rodadas:
            hbox:
                spacing 24
                for regra, rotulo in UNIVERSIDADE_FILA_REGRAS:
                    if regra in rodadas:
                        $ r = rodadas[regra]
                        vbox:
                            id ("uni_fila_coluna_" + regra)
                            xsize 480
                            spacing 6
                            text (__("Rodada {regra}").format(regra=__(rotulo))) style "nb_documento_titulo" size (tam - 2)
                            for i, pid in enumerate(r["ordem"]):
                                text (__("{n}º {id} · {h} · esperou {e} min").format(n=i + 1, id=pid, h=universidade_hora(r["inicio"][pid]), e=r["espera"][pid])):
                                    style "nb_documento_texto"
                                    size (tam - 4)
                                    bold (pid in UNIVERSIDADE_FILA_EMPATE)
                            for pid in r["fora"]:
                                text (__("{id} · saiu sem atendimento").format(id=pid)) color "#9b372e" size (tam - 4) bold True
        text _("Balcão da mostra · cinco pedidos fictícios") style "nb_documento_titulo" size (tam - 2)
        text (__("Atendimento a partir das {h}, {n} min por pedido. Prioridade: Agora, Hoje ou Quando der.").format(
            h=universidade_hora(UNIVERSIDADE_FILA_INICIO), n=UNIVERSIDADE_FILA_ATENDIMENTO)) style "nb_documento_meta" size 22
        for p in UNIVERSIDADE_FILA:
            $ fora = a.get("juntar") and p["id"] == repetido
            frame:
                xfill True
                padding (16, 8)
                background Solid("#e9e6df" if fora else "#f2e5c9" if p["id"] in UNIVERSIDADE_FILA_EMPATE else "#ffffff")
                hbox:
                    spacing 16
                    text p["id"] color "#243b40" size tam bold True xsize 95
                    text (__(p["pedido"]) + " · " + __(p["quem"]) + (__(" · juntado ao {id}").format(id=UNIVERSIDADE_FILA_REPETIDO[0]) if fora else "")) style "nb_documento_texto" size (tam - 3) xsize 560
                    text (universidade_hora(p["chegada"]) + " · " + __(UNIVERSIDADE_FILA_PRIORIDADES[p["prioridade"]])) style "nb_documento_meta" size 22 yalign 0.5

screen universidade_ia_controles(a, tam):
    $ abertos = a.get("abertos", [])
    vbox:
        spacing 10
        hbox:
            spacing 12
            text _("Sua aposta:") style "nb_documento_titulo" size tam yalign 0.5
            for valor, rotulo in (("a", _("Usaria a A")), ("b", _("Usaria a B")), ("igual", _("Tanto faz: acertam igual"))):
                textbutton rotulo:
                    style "nb_botao"
                    text_size 23
                    selected a.get("hipotese") == valor
                    id ("uni_ia_hip_" + valor)
                    sensitive bool(a["modo"])
                    action Function(ui_manter_tela, universidade_agir, "hipotese", valor)
        hbox:
            spacing 10
            for acao, modelo in (("abrir", _("Ver erros da {s}")), ("usar", _("Ordenar pela {s}"))):
                for s, nome in UNIVERSIDADE_IA_SUGESTOES:
                    textbutton (__(modelo).format(s=s.upper())):
                        style "nb_botao"
                        text_size 22
                        selected ((s in abertos) if acao == "abrir" else (a.get("uso") == s))
                        id ("uni_ia_" + acao + "_" + s)
                        sensitive bool(a["modo"])
                        action Function(ui_manter_tela, universidade_agir, acao, s)

screen universidade_folha_ia(a, tam):
    $ abertos = a.get("abertos", [])
    $ chamados = {c["id"]: c for c in UNIVERSIDADE_CHAMADOS}
    vbox:
        spacing 14
        if abertos:
            hbox:
                spacing 24
                for s, nome in UNIVERSIDADE_IA_SUGESTOES:
                    if s in abertos:
                        $ placar = universidade_ia_placar(s)
                        vbox:
                            id ("uni_ia_erros_" + s)
                            xsize 480
                            spacing 6
                            text (__("{nome} · {n} de {t} certos").format(nome=__(nome), n=placar["acertos"], t=placar["total"])) style "nb_documento_titulo" size (tam - 2)
                            for cid in placar["perdidos"]:
                                text (__("Deixou passar · {id} {texto}").format(id=cid, texto=__(chamados[cid]["texto"]))) color "#9b372e" size (tam - 5)
                            for cid in placar["alarmes"]:
                                text (__("Alarme falso · {id} {texto}").format(id=cid, texto=__(chamados[cid]["texto"]))) color "#725b2b" size (tam - 5)
        if a.get("uso"):
            $ conf = universidade_ia_conferencia(a["uso"])
            vbox:
                id "uni_ia_conferencia"
                spacing 4
                text (__("Fila de conferência pela {s} · {n} min por chamado").format(s=a["uso"].upper(), n=UNIVERSIDADE_IA_CONFERENCIA)) style "nb_documento_titulo" size (tam - 2)
                for i, cid in enumerate(conf["ordem"]):
                    $ ch = chamados[cid]
                    text (__("{n}º {id} · {texto}").format(n=i + 1, id=cid, texto=__(ch["texto"])) + (_(" · urgente") if ch["urgente"] else "")):
                        style "nb_documento_texto"
                        size (tam - 5)
                        bold ch["urgente"]
        text _("Triagem de oito chamados fictícios do campus") style "nb_documento_titulo" size (tam - 2)
        text _("Três são urgentes. A sugestão só acende um alerta; nenhum chamado é fechado por ela.") style "nb_documento_meta" size 22
        for c in UNIVERSIDADE_CHAMADOS:
            hbox:
                spacing 14
                text c["id"] color "#243b40" size (tam - 3) bold True xsize 70
                text c["texto"] style "nb_documento_texto" size (tam - 4) xsize 600
                for s, nome in UNIVERSIDADE_IA_SUGESTOES:
                    text ((s.upper() + _(": alerta")) if c[s] else (s.upper() + ": —")) style "nb_documento_meta" size 21 xsize 120

# Altura fixa: a frase muda sem empurrar comandos nem detalhes. Antes da primeira
# ação, a faixa diz onde o resultado vai aparecer.
screen universidade_resumo_faixa(a, tam):
    $ pronto = bool(a.get("ultima") or a.get("rodadas") or a.get("abertos") or a.get("uso"))
    frame:
        id "uni_resumo_faixa"
        xfill True
        ysize (100 if texto_maior_ativo() else 88)
        padding (20, 10)
        background Solid("#dce8e1" if pronto else "#ece7da")
        hbox:
            spacing 16
            yalign 0.5
            text (_("Resultado") if pronto else _("Ainda sem resultado")) style "nb_documento_meta" size 20 bold True xsize 150 yalign 0.5
            text universidade_resumo(a):
                id "uni_resumo"
                style "nb_documento_texto"
                size (29 if texto_maior_ativo() else 26)
                bold pronto
                xmaximum 820
                yalign 0.5
                substitute False

# Só leitura: o caderno pode abrir com Show("universidade_ementa_tela", rota=...).
screen universidade_ementa_tela(rota=None):
    modal True
    # Acima do caderno, da aula (140) e da consulta do campus (190).
    zorder 200
    $ doc = universidade_ementa(rota)
    $ tam = 32 if texto_maior_ativo() else 27
    key "game_menu" action Hide("universidade_ementa_tela")
    add Solid("#000000ba")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1440 ysize 940
        vbox:
            spacing 18
            text doc["titulo"] style "nb_titulo"
            text (__(doc["origem"]) + " · " + __("consulta sem custo")) style "nb_dica" size 24
            viewport:
                ysize (560 if texto_maior_ativo() else 620)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    xsize 1270
                    text doc["corpo"] style "nb_texto" size tam substitute False
            textbutton _("Fechar a ementa · Esc"):
                style "nb_botao"
                id "uni_ementa_fechar"
                action Hide("universidade_ementa_tela")

# A ação fica fora da rolagem: com texto ampliado a nota ocupa mais que o quadro.
screen universidade_revisao(tema, tam):
    $ estado = universidade_estado_tema(tema)
    frame:
        style "nb_documento"
        xsize 1764 ysize 460
        padding (26, 20)
        vbox:
            spacing 12
            hbox:
                spacing 24
                text (__("Sua folha · {titulo}").format(titulo=__(UNIVERSIDADE_TEMAS[tema]["titulo"]))) style "nb_documento_titulo" size 30 yalign 0.5
                if estado == "guardada":
                    textbutton _("Levar esta ideia ao projeto"):
                        style "nb_botao"
                        text_size 25
                        id ("uni_rever_apoiar_" + tema)
                        action Function(ui_manter_tela, universidade_apoiar, tema)
                elif estado == "preparada":
                    text _("Preparada para a próxima operação no estágio") style "nb_documento_meta" size 25 yalign 0.5
                else:
                    text _("Já aplicada no estágio · primeira aplicação registrada") style "nb_documento_meta" size 25 yalign 0.5
            text _("Rever não cria outra nota e não muda o que você guardou.") style "nb_documento_meta" size 23
            viewport:
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    xsize 1680
                    text universidade_corpo_nota(tema) style "nb_documento_texto" size tam substitute False

# nova=False: todas as folhas já estão no caderno; a aula só permite rever e preparar.
# Esc abre o menu do jogo e volta à mesma folha. Adiar é sempre um botão explícito.
screen universidade_aula(nova=True):
    modal True
    zorder 140
    default revendo = (None if nova else next(iter(UNIVERSIDADE_TEMAS)))
    default ementa = False
    $ a = universidade_atividade
    $ tam = 32 if texto_maior_ativo() else 27
    $ custo_min, custo_energia = universidade_custo_aula()
    # As abas dividem a largura pelo número de folhas; a altura fixa mantém o alvo de toque.
    $ aba_espaco = 12
    $ aba_largura = (1780 - aba_espaco * (len(UNIVERSIDADE_TEMAS) - 1)) // len(UNIVERSIDADE_TEMAS)
    add Solid("#07131bd9")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1840 ysize 1020
        padding (30, 22)
        vbox:
            spacing 15
            hbox:
                spacing 24
                text (_("Aula aberta · uma ideia para experimentar") if nova else _("Aula aberta · rever as folhas guardadas")) style "nb_titulo" size 40 xsize 1220
                text (__("Encontro\nde {n} min").format(n=custo_min)) style "nb_dica" size 23
                textbutton (_("Fechar a ementa") if ementa else _("Ementa")) style "nb_botao" text_size 23 id "uni_ementa" selected ementa action ToggleScreenVariable("ementa")
                # No toque não há Esc: o menu abre e volta à mesma folha.
                textbutton _("Menu") style "nb_botao" text_size 23 id "uni_menu" action ShowMenu()
            hbox:
                spacing aba_espaco
                for tema, tema_dados in UNIVERSIDADE_TEMAS.items():
                    $ estado_tema = universidade_estado_tema(tema)
                    textbutton (__(tema_dados["titulo"]) + "\n" + __(universidade_rotulo_estado(estado_tema))):
                        style "nb_botao"
                        xsize aba_largura
                        ysize 104
                        text_size 21
                        text_yalign 0.5
                        selected ((revendo == tema) if revendo else (nova and a["tema"] == tema))
                        id ("uni_tema_" + tema)
                        action ([SetScreenVariable("revendo", None), SetScreenVariable("ementa", False), Function(ui_manter_tela, universidade_iniciar, tema)]
                                if estado_tema == "nova" else [SetScreenVariable("revendo", tema), SetScreenVariable("ementa", False)])
            if ementa:
                frame:
                    style "nb_documento"
                    xsize 1764 ysize 460
                    padding (26, 20)
                    viewport:
                        mousewheel True
                        draggable True
                        pagekeys True
                        scrollbars "vertical"
                        style_prefix "nb"
                        vbox:
                            xsize 1680
                            spacing 10
                            text _("Curso aberto de Computação Aplicada · ementa") style "nb_documento_titulo" size 30
                            text universidade_ementa()["corpo"] style "nb_documento_texto" size tam substitute False id "uni_ementa_corpo"
            elif revendo:
                use universidade_revisao(revendo, tam)
            else:
                $ dado = UNIVERSIDADE_TEMAS[a["tema"]]
                # Fila e IA ganham altura para a faixa fixa sem encolher os detalhes.
                $ alto_folha = 530 if a["tema"] in ("fila", "ia") else 460
                hbox:
                    spacing 24
                    frame:
                        style "nb_cartao"
                        xsize 630 ysize alto_folha
                        padding (22, 20)
                        viewport:
                            mousewheel True
                            draggable True
                            pagekeys True
                            scrollbars "vertical"
                            style_prefix "nb"
                            vbox:
                                xsize 565
                                spacing 18
                                text dado["pergunta"] style "nb_texto" size tam
                                for modo, _titulo_modo in UNIVERSIDADE_MODOS:
                                    textbutton universidade_rotulo_modo(a["tema"], modo):
                                        style "nb_botao"
                                        xfill True
                                        selected a["modo"] == modo
                                        id ("uni_modo_" + modo)
                                        action Function(ui_manter_tela, universidade_escolher_modo, modo)
                                textbutton _("Resolver comigo"):
                                    style "nb_botao"
                                    xfill True
                                    id "uni_resolver"
                                    alt _("Mostra uma solução e resolve este desafio para você continuar.")
                                    action Function(ui_manter_tela, universidade_escolher_modo, "exemplo")
                                text a["feedback"] style "nb_texto" size tam id "uni_feedback"
                    frame:
                        style "nb_documento"
                        xsize 1110 ysize alto_folha
                        padding (26, 20)
                        if a["tema"] in ("fila", "ia"):
                            vbox:
                                spacing 10
                                if a["tema"] == "fila":
                                    use universidade_fila_controles(a, tam)
                                else:
                                    use universidade_ia_controles(a, tam)
                                use universidade_resumo_faixa(a, tam)
                                viewport:
                                    id "uni_folha_detalhes"
                                    mousewheel True
                                    draggable True
                                    pagekeys True
                                    scrollbars "vertical"
                                    style_prefix "nb"
                                    vbox:
                                        xsize 1010
                                        if a["tema"] == "fila":
                                            use universidade_folha_fila(a, tam)
                                        else:
                                            use universidade_folha_ia(a, tam)
                        else:
                            viewport:
                                mousewheel True
                                draggable True
                                pagekeys True
                                scrollbars "vertical"
                                style_prefix "nb"
                                vbox:
                                    xsize 1010
                                    if a["tema"] == "hierarquia":
                                        use universidade_folha_hierarquia(a, tam)
                                    elif a["tema"] == "criterio":
                                        use universidade_folha_criterio(a, tam)
                                    else:
                                        use universidade_folha_capacidade(a, tam)
            if revendo and nova:
                hbox:
                    spacing 24
                    textbutton _("Voltar à folha nova"):
                        style "nb_botao"
                        text_size 25
                        id "uni_voltar_folha"
                        action SetScreenVariable("revendo", None)
                    text _("A folha nova continua aberta do jeito que você deixou.") style "nb_dica" size 22 yalign 0.5
            elif revendo:
                text _("Escolha uma folha acima para rever. Preparar uma ideia deixa o apoio pronto para a próxima operação no estágio; nenhuma folha nova é criada.") style "nb_texto" size 25 xmaximum 1760
                textbutton _("Encerrar a aula e voltar à sala"):
                    style "nb_botao"
                    text_size 25
                    id "uni_sair_revisita"
                    action Return("revisitada")
                text (__("O encontro já usou {n} min e {e} de energia. Rever e preparar não custam mais nada.").format(n=custo_min, e=custo_energia)) style "nb_dica" size 22
            else:
                text _("Que ideia você quer guardar?") style "nb_secao" size 27
                hbox:
                    spacing 20
                    for ideia, titulo in dado["ideias"]:
                        textbutton titulo:
                            style "nb_botao"
                            text_size 25
                            selected a["ideia"] == ideia
                            id ("uni_ideia_" + ideia)
                            action Function(ui_manter_tela, universidade_ideia, ideia)
                hbox:
                    spacing 24
                    textbutton _("Guardar ideia e encerrar"):
                        style "nb_botao"
                        text_size 25
                        sensitive universidade_pode_concluir()
                        id "uni_concluir"
                        action [Function(ui_manter_tela, universidade_concluir), Return("concluida")]
                    textbutton _("Guardar e levar ao projeto"):
                        style "nb_botao"
                        text_size 25
                        sensitive universidade_pode_concluir()
                        id "uni_concluir_apoiar"
                        action [Function(ui_manter_tela, universidade_concluir, True), Return("concluida")]
                    textbutton _("Deixar a folha para depois"):
                        style "nb_botao"
                        text_size 25
                        id "uni_adiar"
                        action Return("adiada")
                text (__("O encontro já usou {n} min e {e} de energia e conta como presença. Deixar a folha para depois não devolve esse tempo; ela continua nova para outra noite.").format(n=custo_min, e=custo_energia)) style "nb_dica" size 22 xmaximum 1760

# origem="campus": consulta na noite do campus, antes de decidir entrar na aula.
screen universidade_apoio(rota, origem="bancada"):
    modal True
    # Acima da escolha da noite (zorder 180) e das bancadas.
    zorder 190
    $ tam = 32 if texto_maior_ativo() else 27
    key "game_menu" action Hide("universidade_apoio")
    add Solid("#000000ba")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xsize 1440 ysize 940
        vbox:
            spacing 20
            text (_("Folhas da aula · consulta sem custo") if origem == "campus" else _("Material de apoio · opcional")) style "nb_titulo"
            if origem == "campus":
                hbox:
                    spacing 24
                    text _("Consultar e preparar uma ideia não usa minutos nem energia. A aplicação acontece depois, numa operação do estágio.") style "nb_texto" size tam xsize 1000
                    textbutton _("Ver a ementa") style "nb_botao" text_size 24 yalign 0.5 id "uni_apoio_ementa" action Show("universidade_ementa_tela", rota=rota)
            else:
                text UNIVERSIDADE_APOIO[rota] style "nb_texto" size tam
            viewport:
                # Altura fixa: com yfill o botão de voltar saía do painel no texto ampliado.
                ysize (520 if texto_maior_ativo() else 600)
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                style_prefix "nb"
                vbox:
                    xsize 1270
                    spacing 20
                    if not universidade_caderno.get(rota):
                        text _("Você ainda não guardou uma ideia da aula aberta. Pode continuar a bancada com o apoio da equipe; a aula não é obrigatória.") style "nb_texto" size tam
                    for tema, nota in universidade_caderno.get(rota, {}).items():
                        frame:
                            style "nb_cartao"
                            vbox:
                                spacing 14
                                text UNIVERSIDADE_TEMAS[tema]["titulo"] style "nb_secao" size tam
                                text UNIVERSIDADE_TEMAS[tema]["nota"] style "nb_texto" size tam
                                text (__("Ideia que escolhi: {ideia}").format(ideia=__(dict(UNIVERSIDADE_TEMAS[tema]["ideias"]).get(nota["ideia"], "")))) style "nb_dica" size 24
                                textbutton (_("Apoio preparado · faça a próxima operação") if tema in universidade_apoios.get(rota, set()) else _("Levar esta ideia à próxima operação")):
                                    style "nb_botao"
                                    text_size tam
                                    id ("uni_apoio_" + tema)
                                    action Function(ui_manter_tela, universidade_apoiar, tema, rota)
                                if tema == "capacidade" and origem == "bancada":
                                    text _("A aplicação acontece ao conferir um planejamento real. Esta bancada não muda o prazo por você.") style "nb_dica" size 24
                                if nota["aplicacao"]:
                                    text _("Primeira aplicação acompanhada guardada. Ela não aprova a revisão atual do produto.") style "nb_dica" size 24
            textbutton (_("Voltar à noite no campus · Esc") if origem == "campus" else _("Voltar à bancada · Esc")):
                style "nb_botao"
                id "uni_apoio_voltar"
                action Hide("universidade_apoio")
