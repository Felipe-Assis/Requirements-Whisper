# {assunto: semana}: opiniões pedidas, recados levados de uma pessoa a outra e lembranças já contadas.
default gente_vistos = {}
# Escolhas da história da janela de Nara: {"janela": id, "hora": id}.
default gente_nara = {}

init 1 python:
    def gente_visto(assunto):
        return assunto in getattr(store, "gente_vistos", {})

    def gente_marcar(assunto):
        # Dicionário novo a cada mudança: o rollback volta ao anterior.
        if not gente_visto(assunto):
            store.gente_vistos = dict(getattr(store, "gente_vistos", {}), **{assunto: store.im_semana_atual})

    def gente_antes(assunto):
        """Aconteceu numa semana anterior a esta."""
        return getattr(store, "gente_vistos", {}).get(assunto, 99) < store.im_semana_atual

    def gente_viveu(favor_id, *etapas):
        feitas = favor_estado(favor_id)["etapas"]
        return all(e in feitas for e in etapas)

    def gente_na_copa():
        """O jogador ajudou a copa e o aviso das inscrições já saiu."""
        return gente_viveu("copa_aterro", "conferir")

    def gente_janela_1():
        # "antes", e não "visto": a própria cena marca o pedido e ainda precisa ser registrada na agenda.
        return store.im_semana_atual in (5, 6, 7) and not gente_antes("nara_janela") and gente_viveu("portfolio", "preparar")

    def gente_janela_2():
        return gente_antes("nara_janela") and not gente_antes("nara_hora")

    def gente_janela_3():
        return gente_antes("nara_janela")

    def gente_turma():
        return gente_viveu("academia", "retorno")

    def gente_encontro_pode(encontro, presentes):
        """Condições dos encontros que continuam outra conversa; os antigos passam sempre."""
        if any(cid in presentes or convivencia_primeira_semana(cid, "") is None for cid in encontro.get("junto", ())):
            return False
        if "depois" in encontro:
            memoria, semana = getattr(store, "convivencia_memoria", {}), store.im_semana_atual
            if not any(memoria.get(eid, 99) < semana for eid in encontro["depois"]):
                return False
        return True

    def gente_livre(cid):
        """Pessoa conhecida que não está ocupada nem passeando em outro lugar agora."""
        semana = store.im_semana_atual
        primeira = convivencia_primeira_semana(cid, "")
        return (primeira is not None and primeira < semana and cid not in convivencia_ocupados(semana)
                and all(e["cid"] != cid and cid not in e.get("junto", ()) for e in convivencia_agenda().values()))

    def g2_passeio_lugar_ao_lado(encontro_id, dx):
        """Quem acompanha a pessoa do encontro, no mesmo piso e um pouco para o lado."""
        x, z, _focos = G2_PASSEIOS[encontro_id]
        nome = plano_nome()
        piso = next(m for inicio, m in G2_PISOS_PASSEIO.items() if nome.startswith(inicio))
        return planos_pessoa(x + dx, int(piso[0] + piso[1] * z), z)

    # ---------------- pedir opinião ----------------
    # pessoa: (como o jogador puxa o assunto, label, condição). Só o que ele viveu e pode contar fora do trabalho.
    GENTE_OPINIOES = {
        "saude_npc_ivo": (_("Uma ficha que lembra o que a pessoa já contou"), "gente_opiniao_ivo", lambda: current_route() == "saude"),
        "favor_ademar": (_("O cartaz do campeonato"), "gente_opiniao_ademar", gente_na_copa),
        "st_npc_italo": (_("A tela que mostra o total do mês"), "gente_opiniao_italo", lambda: getattr(store, "cv_id", None) == "primos_bandejao"),
        "st_npc_joana": (_("O aviso do campeonato"), "gente_opiniao_joana", gente_na_copa),
        "favor_nina": (_("A roupa do concurso da Joice"), "gente_opiniao_nina", lambda: gente_viveu("concurso_joice", "preparar")),
        "favor_nara": (_("Uma tela com desenho e botão"), "gente_opiniao_nara", lambda: True),
    }

    def gente_opiniao(cid):
        """(pergunta, label) que ainda cabe fazer a esta pessoa, ou None."""
        dado = GENTE_OPINIOES.get(cid)
        if dado is None or gente_visto("opiniao_" + cid) or not dado[2]():
            return None
        return dado[:2]

    # ---------------- recados que passam de uma pessoa a outra ----------------

    def gente_recado(cid):
        """Label do recado que esta pessoa tem a ver agora, ou None. Quem não viveu o favor não ouve falar dele."""
        if cid == "favor_guto" and favor_historia_valor("feira", "escolha") == "receita" and not gente_visto("receita_guto"):
            return "gente_recado_receita_guto"
        if cid == "favor_nair" and gente_visto("receita_guto") and not gente_visto("receita_nair"):
            return "gente_recado_receita_nair"
        if (cid == ("st_npc_joana" if current_route() == "startup" else "favor_dora")
                and gente_viveu("catalogo", "preparar") and not gente_visto("catalogo_duvida")):
            return "gente_recado_catalogo_duvida"
        if cid == "favor_sergio" and gente_visto("catalogo_duvida") and not gente_visto("catalogo_medidas"):
            return "gente_recado_catalogo_medidas"
        if cid == "favor_sergio" and gente_zine_a_mostra() and not gente_visto("zine_sergio"):
            return "gente_recado_zine_sergio"
        if cid == "favor_nara" and gente_janela_1() and not gente_visto("nara_janela"):
            return "gente_nara_pedido"
        if cid == "favor_nara" and gente_visto("zine_sergio") and not gente_visto("zine_nara"):
            return "gente_recado_zine_nara"
        if cid == "developer_project" and gente_visto("ficha_ivo") and not gente_visto("ficha_projeto"):
            return "gente_recado_ficha"
        if (cid == "copa_danilo" and gente_na_copa() and gente_viveu("academia", "retorno")
                and favor_historia_valor("academia", "formato") == "pedido" and not gente_visto("recebido_danilo")):
            return "gente_recado_recebido"
        return None

    def gente_lembra_do_jogo(cid):
        return gente_foi_ao_jogo(cid) and not gente_visto("jogo_" + cid)

    def gente_assunto_pendente(cid):
        """Vale uma conversa curta mesmo com os encontros desta pessoa já gastos."""
        return bool(gente_lembra_do_jogo(cid) or gente_recado(cid) or gente_pode_convidar(cid))

    def gente_zine_a_mostra():
        return getattr(store, "favores_itens", {}).get("nara_zine", {}).get("estado") == "posse"

    # ---------------- o que muda nas páginas por causa de um recado ----------------

    def gente_item_nome(item_id):
        if item_id == "feira_receita" and gente_visto("receita_guto"):
            return __("Receita de Nair, com o tempo do forno")
        return __(FAVORES_HISTORIAS_ITENS[item_id]["nome"])

    def gente_receita_corpo(base):
        return __("{base}\n\nTempo do forno: quarenta minutos. Guto testou três vezes.").format(base=base)

    def gente_loja_medidas():
        """A linha nova da página da loja, lida no balcão. A folha dobrada de Sérgio é uma cópia datada e não muda."""
        return "\n" + __("Luminária verde: de mesa, 42 cm de altura.") if gente_visto("catalogo_medidas") else ""

    def gente_documentos(rota=None):
        if (rota or current_route()) != "saude" or not gente_visto("ficha_projeto"):
            return []
        return [{"id": "gente_doc_ficha", "titulo": _("ByeByeFumo · item novo na lista"),
                 "origem": _("Conversa com um paciente, fora do ambulatório"),
                 "estado": __("Aceito na semana {n}").format(n=store.gente_vistos["ficha_projeto"]),
                 "corpo": __("O que o paciente já contou aparece para quem atende depois, com a data. Ninguém precisa contar de novo uma perda na família só porque mudou quem está no balcão.\n\nHeitor guarda o relato uma vez, ligado ao histórico. O nome de quem deu a ideia não entra na lista.")}]

# ---------------- falta gente no time ----------------
# {"pedido": "joga"/"beira"/"nao", "convidados": (ids), "joice": "joga"/"torce", "placar": True, "feito": True}
default gente_copa = {}

init 1 python:
    # O elenco vai de cinco a oito: os quatro de Trilhos, o jogador e até três convidados.
    GENTE_VAGAS = 3
    # convidado: em que rota existe ("" é todas). Os primos vão juntos e ocupam duas vagas.
    GENTE_CONVIDAVEIS = {
        "favor_nina": "", "favor_malu": "", "npc_roommate": "", "joice": "",
        "st_npc_italo": "startup", "st_npc_rayane": "startup", "st_mobile": "startup",
        "developer_test": "saude", "co_dev": "corporativo",
    }
    GENTE_PRIMOS = ("st_npc_italo", "st_npc_rayane")

    def gente_copa_mudar(**dados):
        store.gente_copa = dict(getattr(store, "gente_copa", {}), **dados)

    def gente_convidados():
        return getattr(store, "gente_copa", {}).get("convidados", ())

    def gente_no_jogo():
        """O jogador disse sim, dentro do campo ou na beira."""
        return getattr(store, "gente_copa", {}).get("pedido") in ("joga", "beira")

    def gente_em_campo():
        return tuple(c for c in gente_convidados() if c != "joice" or gente_copa.get("joice") == "joga")

    def gente_elenco():
        return 4 + (gente_copa.get("pedido") == "joga") + len(gente_em_campo())

    def gente_copa_pode_pedir(semana):
        """Tomás só procura quem ajudou a copa, antes do sábado da segunda rodada. Se Joice já ligou hoje, ele liga na 6."""
        return (semana in (5, 6) and ligacao_dia_livre(semana, RW_TEMPO_DIA_LIVRE[current_route()][semana - 1]) and "pedido" not in getattr(store, "gente_copa", {}) and gente_na_copa()
                and favor_historia_valor("copa_aterro", "convite") != "recusado")

    def gente_copa_dia():
        """(semana, dia) em que Tomás deve ligar, enquanto ele ainda não ligou."""
        semana = chat_semana_contexto()
        return (semana, RW_TEMPO_DIA_LIVRE[current_route()][semana - 1]) if gente_copa_pode_pedir(semana) else None

    def gente_pode_convidar(cid):
        rota = GENTE_CONVIDAVEIS.get(cid)
        if (rota is None or rota not in ("", current_route()) or not gente_no_jogo() or gente_copa.get("feito")
                or cid in gente_convidados() or gente_visto("convite_" + cid)):
            return False
        # Um primo responde pelo outro: os dois já foram apresentados, e nenhum tem compromisso pendente.
        if cid in GENTE_PRIMOS and (any(convivencia_primeira_semana(c, "") is None for c in GENTE_PRIMOS)
                                    or convivencia_ocupados(store.im_semana_atual).intersection(GENTE_PRIMOS)):
            return False
        # Quem só assiste não ocupa vaga, então Joice sempre pode ir.
        vagas = GENTE_VAGAS - len(gente_em_campo())
        return cid in ("joice", "st_mobile") or vagas >= (2 if cid in GENTE_PRIMOS else 1)

    def gente_convidar(*cids):
        gente_copa_mudar(convidados=gente_convidados() + tuple(c for c in cids if c not in gente_convidados()))

    def gente_foi_ao_jogo(cid):
        return bool(getattr(store, "gente_copa", {}).get("feito")) and (
            cid in gente_convidados() or cid in COPA_TRIO or (cid == "favor_sergio" and gente_copa.get("placar")))

    def gente_placar():
        return gente_no_jogo() and not gente_copa.get("feito")

    def gente_jogo_agora(semana):
        return semana == 6 and gente_no_jogo() and not gente_copa.get("feito")

    def gente_jogo_inicio():
        """(minuto, remarcado) de Amendoeiras × Trilhos na tabela publicada da segunda rodada.
        Sem remarcação publicada, vale a proposta oficial das 16h; o rascunho da mesa não conta."""
        for registro in copa_estado()["historico"]:
            if registro["versao"] == 2:
                for jogo in registro["jogos"]:
                    if jogo["rodada"] == 2 and set(jogo["times"]) == {"A", "C"}:
                        return jogo["inicio"], True
        return 960, False

    def gente_hora_falada(minuto):
        return {960: __("quatro da tarde"), 990: __("quatro e meia da tarde")}.get(minuto) or im_hora_texto(_im_hm(minuto))

    def gente_uniforme(cid, pose="parado"):
        """Imagem da pessoa com a camisa do Trilhos; sem o desenho da pose, vale o da camisa parada."""
        tag = GENTE_UNIFORMES[cid]
        return tag + " " + (pose if renpy.has_image(tag + " " + pose, exact=True) else "parado")

    def gente_mostrar(cid, imagem, *lugar):
        """Mostra o desenho com o tag de quem fala: a caixa não repete o retrato, e a pessoa não aparece duas vezes."""
        config.show(imagem, tag=getattr(store, cid).image_tag, at_list=list(lugar))

    def gente_nina(pose, *lugar):
        """Muda a pose de Nina sem trocar a roupa que ela já usa em cena."""
        cinema = any(a.startswith("cinema_") for a in renpy.get_attributes("favor_nina") or ())
        gente_mostrar("favor_nina", "favor_nina " + ("cinema_" if cinema else NINA_DIA_A_DIA) + pose, *lugar)

    def nina_retrato():
        fundo = " ".join(renpy.get_attributes("bg") or ())
        return next((arte for inicio, arte in NINA_RETRATOS if fundo.startswith(inicio)),
            # Depois da prova do vestido, ela só volta com a roupa de passeio.
            "images/evolucao/gente/nina_passeio_portrait.png" if gente_viveu("concurso_joice", "preparar") else "images/characters/favor_nina/portrait.png")

    def gente_lugar():
        """O centro da sala, na perspectiva do plano quando ele tem um."""
        return planos_posicao(center_zoom) if "centro" in cenario_plano().get("pos", {}) else center_zoom

    def gente_detalhe(plano, vapor, x, y):
        """Plano próximo por cima da cena, com o vapor; quem está na padaria continua no lugar."""
        fumaca = Transform(vapor, anchor=(0.5, 1.0), pos=(x, y))
        renpy.show("gente_detalhe", what=Fixed("bg gente_padaria_" + plano,
            At(fumaca, gente_vapor_sobe) if persistent.vida_movimento else fumaca, xysize=(1920, 1080)), zorder=90)

# ---------------- encontros no caminho ----------------
# "viagens": trajetos feitos no tempo livre; "ultima": em qual deles alguém apareceu; "vistos": {encontro: semana}
default gente_caminho_memoria = {"viagens": 0, "ultima": -9, "vistos": {}}

init 1 python:
    def gente_caminho_opcoes(desl):
        """Quem pode aparecer neste trajeto, na ordem de GENTE_CAMINHO."""
        semana, memoria = store.im_semana_atual, store.gente_caminho_memoria
        # Uma pessoa por semana, nunca em dois trajetos seguidos.
        if (not 2 <= semana <= 8 or semana in memoria["vistos"].values() or len(memoria["vistos"]) >= GENTE_CAMINHO_LIMITE
                or memoria["viagens"] - memoria["ultima"] < 2):
            return []
        bairros = {_cidade_bairro(desl["de"]), _cidade_bairro(desl["para"])}
        ocupados = convivencia_ocupados(semana)
        esperando = {c for e in convivencia_agenda().values() if im_lugar_do_poi(e["poi"]) == desl["para"]
                     for c in (e["cid"],) + e.get("junto", ())}
        saida = []
        for eid, (cid, meio, onde, rota, ate) in GENTE_CAMINHO.items():
            if (eid in memoria["vistos"] or meio != desl["meio"] or semana > ate or rota not in ("", current_route())
                    or (onde and not bairros & set(onde)) or cid in ocupados or cid in esperando):
                continue
            primeira = convivencia_primeira_semana(cid, "")
            if primeira is None or primeira >= semana:
                continue
            # O ônibus foi desenhado de dia. A pancada de chuva da Iara também, e só depois do varal.
            if meio == "onibus" and time_period() == "noite":
                continue
            if eid == "iara" and (not gente_viveu("varal_chuva", "preparar") or time_period() == "noite"):
                continue
            if eid == "italo" and _cidade_bairro(desl["para"]) != "cidade_universitaria":
                continue
            saida.append(eid)
        return saida

    def gente_caminho_escolher(desl):
        """A pessoa deste trajeto, ou None. Sai do estado do jogo: carregar não muda quem aparece."""
        opcoes = gente_caminho_opcoes(desl)
        return opcoes[(store.im_semana_atual + len(store.gente_caminho_memoria["vistos"])) % len(opcoes)] if opcoes else None

    def gente_caminho_anotar(eid=None):
        m = store.gente_caminho_memoria
        store.gente_caminho_memoria = {"viagens": m["viagens"] + 1, "ultima": m["viagens"] if eid else m["ultima"],
            "vistos": dict(m["vistos"], **({eid: store.im_semana_atual} if eid else {}))}

    def gente_calcada(desl, chuva=False):
        """A rua do trajeto, parada: a pessoa fica na frente e o fundo não pode correr atrás dela.
        Sem desenho do bairro nessa hora, vale a rua residencial, nunca o largo do Centro."""
        pid = cidade_escolher("calcada", chuva=chuva, de=desl["de"], para=desl["para"]) or "calcada_manha"
        rua = Transform(cidade_arquivo(pid), xysize=(1920, 1080))
        renpy.show("bg cidade_" + pid, what=Fixed(rua, RwChuva(), xysize=(1920, 1080)) if chuva and persistent.vida_movimento else rua)
