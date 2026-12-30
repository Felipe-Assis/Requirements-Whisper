# Consulta complementar: os artefatos obrigatórios do roteiro continuam no lugar.
# Não há estado próprio persistido; a tela relê as escolhas após load e rollback.
# Estas telas redesenham o fundo e encobrem master; as camadas físicas precisam
# participar da mesma composição, antes dos painéis de navegação/inspeção.
screen localidade_camadas_visita(sala):
    add DynamicDisplayable(cenario_servico_material, contexto="mapa")
    if sala == "favor_cine_foyer":
        $ etapa_cartaz = "retorno" if "evento" in favor_estado("cineclube")["etapas"] else "preparar"
        add DynamicDisplayable(foyer_cartaz_dinamico, etapa_cartaz)
        add celina_imagem("preparo", "conferir", foyer=True)
    elif sala in ("favor_aterro", "copa_mesa") and favor_estado("varal_chuva")["concluido"]:
        # O fundo do mapa fica no topo da tela; o da cena, alinhado embaixo (ver materiais_cenas.rpy).
        add DynamicDisplayable(varal_exposicao_material, contexto="mapa")
    elif (im_poi_bg(sala, im_semana_atual) or "").startswith("startup_coworking_"):
        $ etapa_painel = "lancamento" if im_semana_atual == 8 else "kanban" if im_semana_atual >= 6 else "metricas"
        add DynamicDisplayable(coworking_tela_dinamica, etapa_painel)

init python:
    def localidades_conteudo(local, etapa):
        if local == "coworking":
            if etapa not in ("metricas", "kanban", "lancamento", "demonstracao"):
                return None
            if etapa == "demonstracao":
                return {"titulo": _("GranaGo · demonstração"), "cartoes": [],
                        "imagem": None, "consulta": "produto"}
            if etapa in ("kanban", "lancamento"):
                return {"titulo": _("GranaGo · quadro do ciclo"), "cartoes": [(_("Anotação no Kanban"), _("1.0 · quarta"))] if etapa == "lancamento" else [],
                        "imagem": None, "consulta": "quadro"}
            cartoes = [(_("Fonte"), _("Material apresentado pela equipe; não é uma medição nova da sua partida."))]
            if etapa == "lancamento":
                cartoes.insert(0, (_("Anotação no Kanban"), _("1.0 · quarta")))
            return {"titulo": _("GranaGo · painel da equipe"), "cartoes": cartoes,
                    "imagem": "images/artifacts/st_painel_metricas.png", "consulta": "folha"}

        if local == "foyer":
            if etapa not in ("preparar", "retorno", "continuidade"):
                return None
            estado = favor_estado("cineclube")
            escolhas = estado["escolhas"]
            formato = escolhas.get("formato")
            imagem = None
            cartoes = [(_("Cópia disponível"), _("Quando a rua acorda · 12 minutos. A cópia longa não foi recebida."))]
            if formato == "roda":
                imagem = favor_historia_asset("cine_cartaz_roda", "artefatos")
                cartoes.append((_("Programa"), _("Roda de relatos. A fotografia da rua é uma foto, não o final do filme.")))
            elif formato == "comentada":
                if escolhas.get("trecho_autorizado"):
                    imagem = favor_historia_asset("cine_cartaz_corrigido", "artefatos")
                    cartoes.append((_("Programa"), _("Filme de 12 minutos; depois dos créditos, intervalo e trecho separado autorizado por Rita e Ademar.")))
                else:
                    cartoes.append((_("Programa"), _("Sessão comentada proposta; autorização do trecho pendente. Não anunciar o trecho como confirmado.")))
            elif formato == "curta":
                imagem = favor_historia_asset("cine_cartaz_corte_curto", "artefatos")
                cartoes.append((_("Programa"), _("Versão curta. O ônibus encerra o filme; Ademar vem como espectador.")))
            else:
                cartoes.append((_("Programa"), _("Cartaz em preparação. O formato ainda não foi escolhido.")))
            cartoes.append((_("Registro"), _("Programa realizado, conservado no foyer.") if "evento" in estado["etapas"]
                            else _("Preparação da sessão; esta consulta não registra sua realização.")))
            return {"titulo": _("Programa do cineclube"), "cartoes": cartoes,
                    "imagem": imagem, "consulta": "folha"}

        if local == "atelie":
            if etapa not in ("preparar", "confirmar", "retorno", "continuidade"):
                return None
            estado = favor_estado("concurso_joice")
            if not estado["aceito"]:
                return None
            escolhas = estado["escolhas"]
            if etapa == "continuidade":
                asset = "amostra_tecido"
                texto = _("Retalho de Joice na mesa reservada: comparar a dobra. As máquinas continuam sob responsabilidade do ateliê.")
            elif etapa == "confirmar" or "confirmar" in estado["etapas"]:
                asset = "peca_cadeira_simplificada"
                texto = _("Versão simplificada, sem o recorte removido. A peça continua sendo de Joice.")
            else:
                asset = "peca_cadeira_original"
                texto = _("A mesma peça da semana 3, antes da revisão. O relato de Nina não autoriza outra prova nem outra foto.")
            cartoes = [(_("Material"), texto)]
            modalidade = escolhas.get("modalidade")
            if modalidade in ("acabada", "prototipo", "aberta"):
                cartoes.append((_("Modalidade escolhida"), {"acabada": _("Versão menor e acabada."),
                    "prototipo": _("Protótipo com limites declarados."), "aberta": _("Mostra sem julgamento.")}[modalidade]))
            return {"titulo": _("Estudo da peça de Joice"), "cartoes": cartoes,
                    "imagem": favor_historia_asset(asset), "consulta": "folha"}

        if local == "pontes":
            estado = favor_estado("voluntariado")
            if not estado["aceito"]:
                return None
            escolhas = estado["escolhas"]
            if etapa == "continuidade":
                # A reserva sozinha não autoriza apresentar a sessão como iniciada.
                if _fitem("pontes_chave") != "emprestado":
                    return None
                cartoes = [(_("Sessão acompanhada"), _("Papel e cola separados por Aline. A chave deve ser devolvida antes de sair."))]
                imagem = favor_historia_asset("pontes_arranjo_oficina_menor")
            elif etapa == "retorno":
                tarde = escolhas.get("tarde")
                if tarde == "adiada":
                    texto = _("De manhã houve cadernos. Davi não pôde ficar; não houve oficina extra à tarde.")
                elif tarde == "nao_programada":
                    texto = _("Oficina menor de manhã. Carimbos guardados para outra data ainda a combinar.")
                else:
                    texto = _("O relato de Aline ainda não foi registrado. Não presumir a realização dos turnos planejados.")
                cartoes = [(_("Relato"), texto), (_("Participação"), _("Ouvir o relato não registra presença na oficina de sábado."))]
                imagem = favor_historia_asset("pontes_caderno_amarelo") if tarde in ("adiada", "nao_programada") else None
            elif etapa == "preparar":
                plano = escolhas.get("plano")
                texto = (_("Cadernos, 10h–12h. Carimbos, 14h–16h: confirmação de Davi pendente.") if plano == "turnos" else
                         _("Cadernos, 10h–12h. Carimbos ficam para outra data.") if plano == "menor" else
                         _("Aline confirma manhã; Rosa confirma apoio de 10h–12h. Davi ainda não confirmou a tarde."))
                cartoes = [(_("Planejamento"), texto), (_("Calendário"),
                    _("Revisão entregue a Aline; ainda não é oficina realizada.") if escolhas.get("calendario_aprovado") else
                    _("Rascunho: não substitui o aviso confirmado."))]
                imagem = favor_historia_asset("pontes_cartoes_disponibilidade", "artefatos")
                if plano == "turnos":
                    imagem = favor_historia_asset("pontes_arranjo_dois_turnos")
                    cartoes.append((_("Proposta de materiais"), _("Ilustração do plano: a tarde depende de confirmação. Não registra oficina realizada.")))
            else:
                return None
            return {"titulo": _("Centro Pontes · oficina"), "cartoes": cartoes,
                    "imagem": imagem, "consulta": "folha"}
        return None

    def localidades_conteudo_mostrar(local, etapa):
        localidades_conteudo_limpar()
        if localidades_conteudo(local, etapa) is not None:
            if local == "coworking":
                coworking_tela_mostrar(etapa)
            elif local == "foyer":
                foyer_cartaz_mostrar(etapa)
            renpy.show_screen("conteudos_localidades", local=local, etapa=etapa)

    def localidades_conteudo_limpar():
        # Só remove nossa consulta; não fecha folhas abertas por outras histórias.
        renpy.hide_screen("conteudos_localidades")
        renpy.hide("coworking_conteudo")
        renpy.hide("foyer_cartaz")

    def localidades_conteudo_visivel(local):
        fundos = {
            "coworking": tuple(bg for bg in CENARIO_PLANOS if bg.startswith("startup_coworking_")),
            "foyer": ("favor_cine_foyer", "favor_cine_foyer_noite"),
            "atelie": ("favor_mercado_atelie", "favor_mercado_atelie_noite", "atelie_livre", "atelie_livre_noite", "atelie_mesa", "atelie_mesa_noite"),
            "pontes": ("favor_pontes_sala_janela", "favor_pontes_sala_plantao", "favor_pontes_sala_fazer",
                       "favor_pontes_sala_janela_noite", "favor_pontes_sala_plantao_noite", "favor_pontes_sala_fazer_noite",
                       "favor_pontes_fazer_g3", "favor_pontes_fazer_g3_noite"),
        }
        if store.main_menu or store._menu or store.cg_ativa:
            return False
        if any(renpy.get_screen(s) for s in ("choice", "input", "favor_folha", "artefatos_vivos_tela",
                "st_produto_previa", "inventory_screen", "notebook_registros", "favor_explorar", "game_menu")):
            return False
        # Não competir com os artefatos que a fala exige mostrar.
        if any(renpy.showing(tag) for tag in ("st_painel", "st_kanban", "tela_painel", "cg")):
            return False
        return any(renpy.showing("bg " + bg) for bg in fundos.get(local, ()))

screen conteudos_localidades(local, etapa):
    zorder 64
    $ conteudo = localidades_conteudo(local, etapa)
    if conteudo and localidades_conteudo_visivel(local):
        textbutton _("Consultar"):
            id "localidades_consultar"
            style "nb_botao"
            xalign 1.0
            xoffset -20
            ypos 105
            alt (_("Consultar: ") + conteudo["titulo"])
            text_size (30 if texto_maior_ativo() else 25)
            action Call("localidades_conteudo_inspecionar", local, etapa, _return, from_current=True)

label localidades_conteudo_inspecionar(local, etapa, resultado_anterior=None):
    $ renpy.dynamic("lc_documento")
    $ lc_documento = localidades_conteudo(local, etapa)
    if lc_documento:
        if lc_documento["consulta"] == "quadro":
            call screen artefatos_vivos_tela(rota="startup", em_cena=True)
        elif lc_documento["consulta"] == "produto":
            call screen st_produto_previa
        else:
            call screen favor_folha(lc_documento["titulo"], lc_documento["cartoes"], origem=_("Consulta do material desta cena"), imagem=lc_documento["imagem"])
    return resultado_anterior

# O painel "Outras salas" cobre a parte de baixo das fotos na tela do mapa; a série pode ser
# examinada aqui, na folha existente, sem mudar o que está na linha.
init python:
    config.overlay_screens.append("varal_serie_consulta")

screen varal_serie_consulta():
    zorder 64
    if (renpy.get_screen("im_interior") and im_local in ("favor_aterro", "copa_mesa") and im_bloco_atual in FAVORES_BLOCOS
            and varal_periodos() and favor_estado("varal_chuva")["concluido"]):
        if not any(renpy.get_screen(t) for t in ("say", "choice", "copa_site", "favor_folha", "inventory_screen", "notebook_registros", "game_menu")):
            textbutton _("Examinar a série da janela"):
                id "varal_serie_examinar"
                style "nb_botao"
                xpos 180 ypos 275
                xmaximum 820
                text_size (30 if texto_maior_ativo() else 25)
                action Call("varal_serie_inspecionar", _return, from_current=True)

label varal_serie_inspecionar(resultado_anterior=None):
    $ renpy.dynamic("vs_dados")
    $ vs_dados = varal_serie_dados()
    if vs_dados:
        call screen favor_folha(vs_dados["titulo"], vs_dados["cartoes"], origem=vs_dados["origem"], imagem=vs_dados["imagem"])
    return resultado_anterior
