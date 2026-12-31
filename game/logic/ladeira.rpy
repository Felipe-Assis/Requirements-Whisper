# Regras do alto da Rua da Ladeira: a luz da hora, até quando dá para chegar e quem passa pelo largo.

# {pessoa: semana} dos encontros no largo. O saco de salgado do Rafa sai daqui.
default ladeira_encontros = {}
# A conversa sobre o Pingo no "Xô, Pombo!" acontece uma vez.
default ladeira_pombo_falado = False
# A descida da pipa até o largo só passa inteira na primeira vez.
default ladeira_chegou = False

init python:
    LADEIRA_CHEGADA_ATE = 19 * 60

    def ladeira_luz():
        """O sufixo da luz da hora. A visita do robô cobra o tempo na entrada e começa até as 19h: nela nunca é noite."""
        noite = time_period() == "noite"
        if noite and (store.favores_ctx or {}).get("favor") != "robo":
            return "_noite"
        return "_dourada" if noite or sol_baixo() else ""

    def ladeira_fundo(plano, luz, **k):
        """O plano montado agora, com o movimento ligado ou não; None usa a imagem registrada."""
        if plano == "favor_ladeira_largo":
            return ladeira_quadro(noite=luz == "_noite", dourada=luz == "_dourada", animar=True, **k)
        if plano == "ladeira_laje" and k.pop("perto", False):
            # A curva já no quadro, para quem joga sem a câmera.
            return Fixed(Transform(ladeira_laje(luz, **k), crop=(805, 453, 1115, 627), xysize=(1920, 1080)))
        monta = {"ladeira_escada": ladeira_escada, "ladeira_janela": ladeira_janela, "ladeira_rente": ladeira_rente,
                 "ladeira_laje": ladeira_laje}.get(plano)
        return monta(luz, **k) if monta else None

    def ladeira_motivo(alvo, chegada):
        """Por que não dá para ir ver o robô agora, ou None. Yasmin entra às sete."""
        a = favor_alvo(alvo)
        if a and a["favor"] == "robo" and a["etapa"] != "continuidade" and chegada > LADEIRA_CHEGADA_ATE:
            return __("Dá para ir em qualquer tempo livre, chegando até as 19h")
        return None

    def ladeira_ocupados(semana):
        """Quem o mapa ou a agenda já põe em outro lugar. Os favores abertos ficam em favor_locais."""
        ocupados = set(convivencia_ocupados(semana))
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
        renpy.with_statement(g2_troca)

    def ladeira_observacoes():
        """As duas cenas do dia. A semana roda a lista, então a visita seguinte não repete o par."""
        coisas = LADEIRA_COISAS["dourada" if sol_baixo() else time_period()]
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
        if "favor_aline" in ladeira_ocupados(store.im_semana_atual):
            return False
        return (not store.ladeira_pombo_falado and time_period() != "noite" and _fetapa("robo", "retorno")
                and store.jogos.tem_contato("favor_bento") and store.jogos.recorde("pombo") is not None)

    def ladeira_sub(sala):
        """A linha do mapa: o horário da visita combinada ou o aviso de que tem gente. Sem dizer quem."""
        if favor_aceito("robo") and favor_etapa_bloqueio(favor_alvo("robo:retorno")) is None:
            return _("dá para ir em qualquer tempo livre, chegando até as 19h · depois das 17h30 o sol bate na cidade")
        return _("tem gente na birosca") if ladeira_visitante() else sala["sub"]
