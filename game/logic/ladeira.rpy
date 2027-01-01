# Regras do alto da Rua da Ladeira: a luz da hora, até quando dá para chegar e quem passa pelo largo.

# {pessoa: semana} dos encontros no largo. O saco de salgado do Rafa sai daqui.
default ladeira_encontros = {}
# A conversa sobre o Pingo no "Xô, Pombo!" acontece uma vez.
default ladeira_pombo_falado = False
# A descida da pipa até o largo só passa inteira na primeira vez.
default ladeira_chegou = False
# Ligado por favor_executar durante a visita do robô, desde o primeiro fundo.
default ladeira_missao = False

init python:
    LADEIRA_CHEGADA_ATE = 19 * 60

    def ladeira_parou_hoje(etapa):
        """Quem para a tira no meio na última semana termina essa etapa no mesmo dia, sem a hora de chegada."""
        return (store.im_semana_atual == FAVORES_SEMANA_FINAL == _fe("robo", "parou")
                and bool(store.robo_estado) and store.robo_estado["tira"] == {"preparar": "sala", "retorno": "largo"}.get(etapa))

    def ladeira_sem_subida():
        """Na última semana, por que não dá mais para subir depois da sala: "noite", "tempo" ou None. A primeira visita
        à sala só é cobrada no fim da cena."""
        falta = favor_base("robo:preparar")["min"]
        if store.im_semana_atual != FAVORES_SEMANA_FINAL:
            return None
        if _im_minutos_do_dia() + falta > LADEIRA_CHEGADA_ATE:
            return "noite"
        return "tempo" if store.im_minutos - falta < favor_base("robo:retorno")["min"] else None

    def ladeira_luz():
        """O sufixo da luz da hora. A rua segue o relógio; a visita do robô cobra o tempo na entrada e nunca é de noite."""
        if time_period() != "noite":
            return "_dourada" if sol_baixo() else ""
        return "_dourada" if store.ladeira_missao else "_noite"

    def ladeira_titulo(pid):
        """O lugar do letreiro de quem chega. O largo fica no Pontes do mapa, mas se apresenta em ladeira_chegada."""
        return None if pid == "favor_ladeira_largo" else im_lugar_do_poi(pid)

    def ladeira_fundo(plano, luz, **k):
        """O plano montado agora, com o movimento ligado ou não; None usa a imagem registrada."""
        if plano == "favor_ladeira_largo":
            return ladeira_quadro(noite=luz == "_noite", dourada=luz == "_dourada", animar=True, **k)
        if plano == "ladeira_laje" and k.pop("perto", False):
            # A curva já no quadro, para quem joga sem a câmera.
            return Fixed(Transform(ladeira_laje(luz, **k), crop=(805, 453, 1115, 627), xysize=(1920, 1080)))
        monta = {"ladeira_escada": ladeira_escada, "ladeira_janela": ladeira_janela, "ladeira_rente": ladeira_rente,
                 "ladeira_laje": ladeira_laje, "ladeira_balcao": ladeira_balcao}.get(plano)
        return monta(luz, **k) if monta else None

    def ladeira_motivo(alvo, chegada):
        """Por que não dá para ir ver o robô agora, ou None. Yasmin entra às sete."""
        a = favor_alvo(alvo)
        if not a or a["favor"] != "robo" or a["etapa"] == "continuidade" or ladeira_parou_hoje(a["etapa"]):
            return None
        if a["etapa"] == "preparar" and store.im_semana_atual == FAVORES_SEMANA_FINAL:
            # Sem outra semana, as duas visitas são no mesmo dia: só começa quem ainda pode terminar.
            sala = favor_base(alvo)["min"]
            total = sala + favor_base("robo:retorno")["min"]
            if chegada > LADEIRA_CHEGADA_ATE - sala or store.im_minutos - (chegada - _im_minutos_do_dia()) < total:
                return __("Hoje são duas visitas seguidas: precisa de {n} min livres, chegando até as {hora}").format(
                    n=total, hora=im_hora_texto(_im_hm(LADEIRA_CHEGADA_ATE - sala)))
        if chegada > LADEIRA_CHEGADA_ATE:
            return __("Dá para ir em qualquer tempo livre, chegando até as 19h")
        return None

    def ladeira_ocupados(semana, sem_mural=False):
        """Quem o mapa ou a agenda já põe em outro lugar. Os favores abertos ficam em favor_locais."""
        reservas = favor_convivencia_ocupados(semana, sem_mural=True) if sem_mural else None
        ocupados = set(convivencia_ocupados(semana, reservas))
        ocupados.update(e["cid"] for e in convivencia_agenda().values())
        for pessoas in (im_dados(semana) or {}).get("agenda", {}).values():
            ocupados.update(pessoas)
        return ocupados

    def ladeira_visitante():
        """Quem está no largo neste passeio, ou None."""
        semana = store.im_semana_atual
        v = LADEIRA_VISITANTES.get(semana)
        if (not v or v["cid"] in store.ladeira_encontros or time_period() == "noite"
                or store.im_bloco_atual not in FAVORES_BLOCOS or v["cid"] in ladeira_ocupados(semana) | set(favor_locais(semana))):
            return None
        if store.game_hour * 60 + store.game_minute > v.get("ate", 24 * 60):
            return None
        return v["cid"]

    def ladeira_encontrar(cid):
        store.ladeira_encontros = dict(store.ladeira_encontros, **{cid: store.im_semana_atual})

    def ladeira_salgado_em_casa():
        """Na semana seguinte ao encontro com o Rafa no largo."""
        return store.ladeira_encontros.get("npc_roommate") == store.im_semana_atual - 1

    def ladeira_foco(x, y, z, t=1.4):
        """A câmera nos planos da ladeira: o recuo já está nas camadas da arte."""
        cam25_foco(x, y, z, t=t, prof=0.0, desfoque=0.0)

    def ladeira_corte(plano, foco=None, **k):
        """Troca de enquadramento dentro do largo; quem continua em cena é mostrado depois."""
        favor_cena_limpar()
        cam25_corta()
        luz = ladeira_luz()
        renpy.show("bg " + plano + luz, what=ladeira_fundo(plano, luz, **k))
        if foco:
            ladeira_foco(*foco, t=0)
        if k.get("aceno"):
            rw_audio_gesto("parapeito", .55, "" if persistent.vida_movimento and _preferences.transitions else "<from 0.37>")
        renpy.with_statement(corte_de_plano)

    def ladeira_observacoes():
        """As duas cenas do dia. A semana roda a lista, então a visita seguinte não repete o par."""
        coisas = LADEIRA_COISAS["dourada" if ladeira_luz() == "_dourada" else time_period()]
        k = store.im_semana_atual % len(coisas)
        return coisas[k], coisas[(k + 1) % len(coisas)]

    def ladeira_conhece(cid):
        if cid == "co_solicitante":
            return current_route() == "corporativo"
        if cid == "st_npc_rayane" and current_route() != "startup":
            return False
        return convivencia_primeira_semana(cid, "cineclube" if cid == "favor_ademar" else "") is not None

    def ladeira_nome(cid):
        if ladeira_conhece(cid):
            return im_nome(cid)
        return __({"co_solicitante": _("Pessoa do celular"), "favor_ademar": _("Senhor do toldo"), "st_npc_rayane": _("Pessoa da bicicleta")}[cid])

    def ladeira_pombo_pode():
        """Só para quem conhece as crianças, já jogou e vê o Pingo na tabela. A Aline precisa estar por perto."""
        return (not store.ladeira_pombo_falado and _fetapa("robo", "retorno") and ladeira_com_aline()
                and store.jogos.tem_contato("favor_bento") and store.jogos.recorde("pombo") is not None)

    def ladeira_sub(sala):
        """A linha do mapa: o horário da visita combinada ou o aviso de que tem gente. Sem dizer quem."""
        if favor_aceito("robo") and favor_etapa_bloqueio(favor_alvo("robo:retorno")) is None:
            return _("dá para ir em qualquer tempo livre, chegando até as 19h · depois das 17h30 o sol bate na cidade")
        abre = ladeira_primeira_semana()
        if abre and not ladeira_lembranca(4):
            if im_ja_feita(store.im_semana_atual, "visita_publica", "favor_ladeira_largo", "favor_ladeira_largo"):
                return _("O passeio desta semana já foi usado.")
            if store.im_semana_atual == 8:
                return _("Hoje ainda dá pra brincar no largo. É só chegar antes das 19h.")
            return __("Brincadeira no passeio livre a partir da semana {semana}. Uma por semana, até a 8ª, de dia e com Aline.").format(semana=abre)
        return _("tem gente na birosca") if ladeira_visitante() else sala["sub"]

    LADEIRA_TITULOS = {1: _("Três de quê?"), 2: _("Foi gol?"), 3: _("Os dois de uma vez"), 4: _("Corre, Tampa!")}
    LADEIRA_METAS = {"louca": 450, "frescobol": 600, "pombo": 900}

    def ladeira_primeira_semana():
        retorno = _favor_ref("robo")["etapas"].get("retorno", {}).get("semana")
        if retorno and _fe("robo", "convite") != "recusado":
            return min(retorno + 1, 8)

    def ladeira_lembranca(volta):
        return next((v for v in _fe("robo", "voltas_largo", []) if v["volta"] == volta), {})

    def ladeira_melhora(jogo, pontos):
        for visita in reversed(_fe("robo", "voltas_largo", [])):
            if visita.get("jogo") == jogo:
                return visita["pontos"] if pontos > visita["pontos"] else None

    def ladeira_proxima_volta():
        semana = store.im_semana_atual
        abre = ladeira_primeira_semana()
        if not abre or not abre <= semana <= 8 or store.im_bloco_atual not in FAVORES_BLOCOS:
            return None
        visitas = _fe("robo", "voltas_largo", [])
        if not visitas:
            return 1
        ultima = visitas[-1]
        if ultima["semana"] < semana and ultima["volta"] < 4:
            return 4 if semana == 8 else ultima["volta"] + 1

    def ladeira_com_aline(chegada=None):
        # O bilhete não precisa de Aline. Outras obrigações continuam valendo.
        semana = store.im_semana_atual
        if chegada is None:
            chegada = _im_minutos_do_dia()
        return (store.im_bloco_atual in FAVORES_BLOCOS and 360 <= chegada < LADEIRA_CHEGADA_ATE
                and "favor_aline" not in ladeira_ocupados(semana, sem_mural=True)
                and "favor_aline" not in favor_locais(semana, sem_mural=True))

    def ladeira_cartao(rotulo, motivo, feita, chegada):
        if feita:
            return rotulo, None, __("O passeio desta semana já foi usado.")
        volta = ladeira_proxima_volta()
        if not volta or not 360 <= chegada < LADEIRA_CHEGADA_ATE:
            return rotulo, None, motivo
        if not ladeira_com_aline(chegada):
            return rotulo, __("Aline está ocupada. Neste passeio não vai ter brincadeira."), motivo
        aviso = (__("Último passeio do estágio. Hoje só cabe esta brincadeira.") if store.im_semana_atual == 8
                 else __("Só dá pra passear aqui uma vez por semana. Na semana 8, quem já brincou vai direto a Corre, Tampa!"))
        return __("Brincar no largo · {titulo}").format(titulo=__(LADEIRA_TITULOS[volta])), aviso, motivo
