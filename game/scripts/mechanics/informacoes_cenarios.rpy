# Informações de serviço acompanham o local; não registram visita ou resultado.
init python:
    def cenario_informacao_servico():
        if any(renpy.showing("bg central_atendimento_" + luz) for luz in ("manha", "tarde", "noite")):
            texto = _("Consulte o chamado e seu histórico antes de responder. RN-07: encerramento automático após 72 h sem retorno, no caso previsto pela regra.")
            if current_route() == "corporativo" and store.co_farol_iniciado:
                linhas = [_("Amostra local da bancada · revisão %s") % store.co_farol_revisao]
                for chamado, registro in sorted(store.co_farol_amostra.items()):
                    linhas.append("%s · %s" % (chamado, registro.get("estado_publico", "")))
                texto = "\n".join(linhas) + "\n" + _("Esta amostra não mede a fila real nem um SLA.")
            return (_("Central Farol"), texto)
        if ((store.cenario_local_ativo == "laboratorio" and not renpy.get_attributes("bg"))
                or renpy.showing("bg laboratorio_dia_ativo") or renpy.showing("bg laboratorio_noite_ativo")):
            return (_("Bancada didática · amostra fictícia"),
                    _("Antes: três lembretes.\nApós cancelar: dois lembretes.\nMensagem: Cancelado.\n\nCompare o estado, além da mensagem."))
        if any(renpy.showing("bg " + nome) for nome in ("favor_praca_feira_ocupada", "favor_praca_feira_ocupada_noite")):
            return (_("Feira das coisas que ainda servem"), _("Peças usadas e histórias · combine consultas e trocas com cada responsável. Olhar não leva um objeto embora."))
        if any(renpy.showing("bg " + nome) for nome in ("favor_pontes_sala_janela", "favor_pontes_sala_plantao", "favor_pontes_sala_janela_noite", "favor_pontes_sala_plantao_noite")):
            etapa = "retorno" if "retorno" in favor_estado("voluntariado")["etapas"] else "preparar"
            conteudo = localidades_conteudo("pontes", etapa)
            if conteudo:
                return (conteudo["titulo"], conteudo["cartoes"][0][1])
        if renpy.showing("bg refeitorio_tarde_perto") or any(renpy.showing("bg " + nome + "_ocupado") for nome in (
                "refeitorio_tarde", "refeitorio_noite", "refeitorio_torre_tarde",
                "refeitorio_torre_noite", "bandejao_universitario_tarde", "bandejao_universitario_noite")):
            return (_("Refeitório · serviço aberto"),
                    _("Arroz, feijão e legumes · consulte a equipe sobre a oferta. Devolva louça e bandejas no ponto de recolhimento."))
        if any(renpy.showing("bg " + nome) for nome in ("favor_academia_recepcao_manha", "favor_academia_recepcao_tarde", "favor_academia_recepcao_noite")):
            return (_("Passo Livre · primeira visita"),
                    _("Terça 10h · quarta 16h · sexta 15h. Horários demonstrativos; combine com Antônio antes de vir. Pedido recebido não confirma vaga."))
        if any(renpy.showing("bg " + nome) for nome in ("favor_galeria_balcao", "favor_galeria_balcao_noite")):
            return (_("Galeria Estação · peças únicas"),
                    __("Consulte Sérgio sobre disponibilidade e reservas. Fotos de reparos já entregues não representam estoque; a página não realiza compras.") + gente_loja_medidas())
        if store.cenario_local_ativo == "saude_recepcao" and not renpy.get_attributes("bg"):
            return (_("Recepção · atendimento"),
                    _("Apresente-se à recepção para conferir seu cadastro e a agenda com a equipe. Informações de pacientes não ficam expostas neste quadro."))
        return None

    def cenario_informacao_visivel():
        return not (store.main_menu or store._menu or store.cg_ativa or any(renpy.get_screen(s)
            for s in ("choice", "input", "favor_folha", "favor_explorar", "inventory_screen", "notebook_registros", "lugar_titulo")))

    config.overlay_screens.append("informacoes_cenarios")

    BANDEJAO_OFERTA = ((1119, 479), (1290, 498), (1290, 560), (1119, 529))

    def cenario_servico_material(st, at, contexto="cena"):
        informacao = cenario_informacao_servico()
        if not informacao:
            return Solid("#00000000"), None
        titulo, texto = informacao
        tamanho = (1536, 1024)
        if any(renpy.showing("bg central_atendimento_" + luz) for luz in ("manha", "tarde", "noite")):
            tamanho = (1672, 941)
            # O vidro e a cortiça pertencem à pintura. A regra fica no aviso,
            # enquanto a TV passa da orientação inicial à amostra da bancada.
            mensagem = __(texto).partition("RN-07")[0].strip()
            televisao = Composite((900, 420), (0, 0), Solid("#142b42d5", xysize=(900, 420)),
                (44, 18), letreiro_texto(titulo, 812, 68, 46, "#86dfd2", False),
                (44, 87), Solid("#78baca99", xysize=(812, 4)),
                (44, 96), letreiro_texto(mensagem, 812, 300, 39, "#f1f5f3", False))
            regra = _("RN-07 · 72 h\nConfira a regra antes de encerrar.")
            mural = Composite((700, 440), (0, 0), letreiro_suporte("aviso", 700, 440),
                (88, 72), letreiro_texto(regra, 510, 284, 62, "#463c34"))
            if renpy.showing("bg central_atendimento_noite"):
                mural = Transform(mural, matrixcolor=TintMatrix("#f4e4cf"))
            return Composite((1920, 1080), (0, 0), localidade_material_projetado(televisao,
                ((609, 251), (893, 251), (893, 382), (609, 382)), tamanho),
                (0, 0), localidade_material_projetado(mural,
                ((354, 290), (523, 294), (521, 401), (352, 398)), tamanho)), None
        elif ((store.cenario_local_ativo == "laboratorio" and not renpy.get_attributes("bg"))
                or renpy.showing("bg laboratorio_dia_ativo") or renpy.showing("bg laboratorio_noite_ativo")):
            tamanho = (1671, 941)
            quadro = letreiro_texto(texto, 650, 390, 42, "#2b494d", False)
            monitor = Composite((500, 320), (0, 0), Solid("#16344adc", xysize=(500, 320)),
                (30, 20), letreiro_texto(_("Cancelado\n\n1 · Lembrete A\n2 · Lembrete B"), 440, 280, 45, "#e2f2ec", False))
            return Composite((1920, 1080), (0, 0), localidade_material_projetado(quadro,
                ((699, 285), (901, 285), (901, 403), (699, 403)), tamanho),
                (0, 0), localidade_material_projetado(monitor,
                ((573, 375), (683, 375), (683, 447), (573, 447)), tamanho)), None
        elif renpy.showing("bg favor_praca_feira_ocupada") or renpy.showing("bg favor_praca_feira_ocupada_noite"):
            quad = ((1048, 274), (1261, 247), (1260, 331), (1047, 347))
            material = Composite((800, 260), (0, 0), Solid("#00000000", xysize=(800, 260)),
                (35, 30), Text(_("Feira das coisas\nque ainda servem"), font="DejaVuSans.ttf", size=68, color="#514131", xmaximum=730, text_align=0.5))
            return localidade_material_projetado(material, quad), None
        elif any(renpy.showing("bg " + nome) for nome in ("favor_pontes_sala_janela", "favor_pontes_sala_plantao", "favor_pontes_sala_janela_noite", "favor_pontes_sala_plantao_noite")):
            # O fundo diurno usa fit="cover" preso ao rodapé. O noturno tem recorte central.
            y = 410 if plano_nome().endswith("_noite") else (490 if contexto == "mapa" else 330)
            quad = ((203, y), (312, y + 4), (312, y + 92), (203, y + 103))
        elif renpy.showing("bg favor_academia_recepcao_manha") or renpy.showing("bg favor_academia_recepcao_tarde") or renpy.showing("bg favor_academia_recepcao_noite"):
            # A tela prende ao topo o fundo 1920 × 1280 que na cena fica no rodapé.
            y = 394 if contexto == "mapa" else 234
            quad = ((416, y), (567, y + 3), (565, y + 122), (414, y + 120))
            texto = _("Terça · 10h\nQuarta · 16h\nSexta · 15h\n\nCombine com Antônio.\nPedido não confirma vaga.")
        elif renpy.showing("bg favor_galeria_balcao") or renpy.showing("bg favor_galeria_balcao_noite"):
            # No balcão, a folha deitada duplicava a consulta e só mostrava riscos.
            return Null(), None
        elif store.cenario_local_ativo == "saude_recepcao":
            tamanho = (1672, 941)
            quad = ((1331, 204), (1415, 172), (1423, 291), (1340, 305))
            texto = _("Recepção\n\nConfira cadastro e agenda com a equipe.\n\nSem dados de pacientes neste painel.")
            monitor = Composite((440, 600), (0, 0), Solid("#193b43ca", xysize=(440, 600)),
                (32, 32), letreiro_texto(texto, 376, 536, 40, "#e2f2ec"))
            return localidade_material_projetado(monitor, quad, tamanho), None
        else:
            tamanho = (1671, 941) if renpy.showing("bg refeitorio_noite_ocupado") else (1672, 941)
            if renpy.showing("bg bandejao_universitario_tarde_ocupado") or renpy.showing("bg bandejao_universitario_noite_ocupado"):
                oferta = BANDEJAO_OFERTA
                devolucao = ((1536, 507), (1653, 517), (1653, 567), (1536, 553))
            elif renpy.showing("bg refeitorio_torre_tarde_ocupado") or renpy.showing("bg refeitorio_torre_noite_ocupado"):
                oferta = ((143, 523), (238, 523), (238, 570), (143, 570))
                devolucao = ((480, 352), (552, 352), (552, 381), (480, 381))
            elif renpy.showing("bg refeitorio_tarde_perto"):
                oferta = ((1323, 152), (1514, 152), (1514, 221), (1323, 221))
                devolucao = ((1591, 193), (1653, 189), (1653, 225), (1591, 229))
            else:
                oferta = ((580, 245), (695, 245), (695, 292), (580, 292))
                devolucao = ((1460, 470), (1550, 493), (1550, 540), (1460, 515))
            placas = []
            for texto_placa, pontos in ((_("OFERTA\nArroz · feijão · legumes"), oferta),
                                       (_("DEVOLUÇÃO\nLouça e bandejas"), devolucao)):
                placa = letreiro_lousa(texto_placa, distante=pontos[1][0] - pontos[0][0] < 155)
                if "noite" in plano_nome():
                    placa = Transform(placa, matrixcolor=TintMatrix("#dad8cf"))
                placas += [(0, 0), localidade_material_projetado(placa, pontos, tamanho)]
            return Composite((1920, 1080), *placas), None
        material = Composite((600, 490), (0, 0), letreiro_suporte("aviso", 600, 490),
            (76, 76), letreiro_texto(texto, 438, 329, 43, "#3e3732"))
        if plano_nome().endswith("_noite"):
            material = Transform(material, matrixcolor=TintMatrix("#e7caab"))
        return localidade_material_projetado(material, quad, tamanho), None

    def cenario_servico_mostrar():
        atores = [t for t in renpy.get_showing_tags("master") if t not in ("bg", "servico_local")]
        renpy.show("servico_local", what=DynamicDisplayable(cenario_servico_material), behind=atores)

    def demoday_telao(etapa="dados"):
        # O fundo traz um gráfico pintado no telão. A chegada cobre esse
        # gráfico com a marca da aceleradora; os dados só entram no pitch.
        if etapa == "marca":
            material = Fixed(Solid("#16324a"),
                Text(_("ACELERADORA MARÉ"), font="DejaVuSans.ttf", size=92, color="#f2efe6", xalign=0.5, ypos=170),
                Transform(Solid("#e8a45a"), xysize=(760, 6), xalign=0.5, ypos=300),
                Text(_("Demo Day · turma do semestre"), font="DejaVuSans.ttf", size=50, color="#a9d6ff", xalign=0.5, ypos=340),
                xysize=(1200, 620))
        elif etapa == "apagado":
            material = Solid("#2b2f36", xysize=(1200, 620))
        else:
            material = Composite((1200, 620), (0, 0), Solid("#e0edf3", xysize=(1200, 620)),
                (65, 50), Text(_("GranaGo · beta\n\nRetenção semanal: 41% → 57%\n312 estudantes conferiram o total do mês\n\nNovos calouros: coorte ainda sem resultado"),
                    font="DejaVuSans.ttf", size=46, color="#214b63", xmaximum=1060))
        # Marca e projetor apagado cobrem a tela inteira, inclusive a borda azul pintada.
        quad = (((618, 198), (1296, 198), (1296, 549), (618, 549)) if etapa == "dados"
                else ((608, 185), (1300, 185), (1300, 556), (608, 556)))
        tamanho = (1536, 1024)
        if renpy.showing("bg demo_day_coxia"):
            quad, tamanho = ST_COXIA_TELAO, (1920, 1080)
        atores = [t for t in renpy.get_showing_tags("master") if t not in ("bg", "demoday_slide")]
        renpy.show("demoday_slide", what=localidade_material_projetado(material, quad, tamanho), behind=atores)

    def demoday_slide_mostrar():
        demoday_telao("dados")

    def mostra_ordem_cartoes():
        primeira = favor_historia_valor("mostra", "ordem")
        return {"tentativa": ["tentativa", "problema", "resultado"],
                "resultado": ["resultado", "problema", "tentativa"]}.get(
                    primeira, ["problema", "tentativa", "resultado"])

    MOSTRA_PLANOS = {"mostra_auditorio": (
        (((1036, 484), (1093, 484), (1087, 552), (1027, 552)),
         ((1126, 484), (1185, 484), (1180, 552), (1119, 552)),
         ((1217, 484), (1275, 484), (1269, 552), (1210, 552))),
        ((620, 198), (1285, 198), (1285, 465), (620, 465)), (1536, 1024))}

    def mostra_cartoes_mostrar(corrigido=True):
        # Cartões e telão de cada plano do auditório (o próximo é de cenarios_g1.rpy).
        plano = MOSTRA_PLANOS.get(plano_nome())
        if not plano:
            return
        quads, telao, arte = plano
        cartoes = {"problema": (_("Problema"), _("Quais estão livres?")),
            "tentativa": (_("Tentativa"), _("Etiquetas no suporte")),
            "resultado": (_("Observado"), _("2 retiradas\nDevolução em aberto"))}
        partes = []
        for chave, quad in zip(mostra_ordem_cartoes(), quads):
            titulo, corpo = cartoes[chave]
            papel = Composite((300, 360), (0, 0), Solid("#00000000"),
                (8, 12), Text(titulo, font="DejaVuSans.ttf", size=49, color="#28322f", xmaximum=284),
                (10, 100), Text(corpo, font="DejaVuSans.ttf", size=40, color="#28322f", xmaximum=280))
            partes += [(0, 0), localidade_material_projetado(papel, quad, arte)]
        frase = _("Duas retiradas observadas\nDevolução: pergunta em aberto") if corrigido else _("Resolve o empréstimo")
        seta = favor_historia_valor("mostra", "formato") == "seta" and corrigido
        slide = Composite((1200, 480), (0, 0), Solid("#e0edf3"),
            (40, 25), Text(_("Mostra · grupo da optativa"), font="DejaVuSans.ttf", size=44, color="#28322f"),
            (40, 130), Text(frase, font="DejaVuSans.ttf", size=50, color="#28322f", xmaximum=1120),
            (40, 340), Text(_("Etiqueta → retirada"),
                font="DejaVuSans.ttf", size=65 if seta else 20, color="#28322f"))
        partes += [(0, 0), localidade_material_projetado(slide, telao, arte)]
        atores = [t for t in renpy.get_showing_tags("master") if t not in ("bg", "mostra_cartoes")]
        renpy.show("mostra_cartoes", what=Composite((1920, 1080), *partes), behind=atores)

# "aberto" fica na tela de fora, onde o fundo que se mexe o encontra (rw_movimento_lendo).
screen informacoes_cenarios():
    zorder 3
    default aberto = False
    $ informacao = cenario_informacao_servico()
    if informacao and cenario_informacao_visivel():
        use cenario_aviso(informacao[0], informacao[1], aberto)
    else:
        $ aberto = False

screen cenario_aviso(titulo, texto, aberto):
    # No centro da faixa superior: a coluna de avisos ocupa o alto à esquerda.
    textbutton (_("Fechar leitura") if aberto else _("Ler painel")):
        id "cenario_ler_painel"
        xalign 0.5
        ypos (HUD_TOPO + 12)
        padding (18, 8)
        background Solid("#16252de8")
        hover_background Solid("#31596bee")
        text_color "#ffffff"
        text_hover_color "#ffe3a1"
        action ToggleScreenVariable("aberto")
    if aberto:
        frame:
            xalign 0.5
            ypos (HUD_TOPO + 72)
            xsize 1000
            padding (20, 12)
            background Solid("#16252de8")
            vbox:
                spacing 4
                text titulo size (28 if texto_maior_ativo() else 24) color "#a9d6ff"
                text texto size (26 if texto_maior_ativo() else 22) color "#ffffff"

screen informacoes_mostra(etapa):
    zorder 3
    default aberto = False
    if cenario_informacao_visivel():
        use cenario_aviso(_("Mostra · três cartões"), _("Problema: guarda-chuvas livres. Tentativa: etiquetas no suporte. Observado: duas retiradas; devolução ainda não observada. Crédito: grupo da optativa."), aberto)
    else:
        $ aberto = False

# Quem apresenta no Demo Day: rosto entre a coluna de avisos e o texto do telão.
transform demoday_palco:
    xanchor 0.5
    xpos 0.31
    yalign 1.0
    zoom 0.6

# Luz da plateia no Demo Day. O telão é outra camada e continua aceso.
transform demoday_luz(luz=1.0):
    matrixcolor TintMatrix(Color(rgb=(luz, luz, luz)))

init python:
    def demoday_informacao_visivel():
        return cenario_informacao_visivel() and renpy.showing("bg demo_day_auditorio")

screen informacoes_demoday():
    zorder 3
    default aberto = False
    if demoday_informacao_visivel():
        use cenario_aviso(_("GranaGo · dados apresentados pela equipe"), _("Beta: retenção semanal de 41% para 57% · 312 estudantes conferiram o total do mês. Coorte dos novos calouros: ainda sem resultado."), aberto)
    else:
        $ aberto = False
