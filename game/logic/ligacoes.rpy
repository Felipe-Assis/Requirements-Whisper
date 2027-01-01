# Estado das ligações e o que vai para Recentes. Textos em data/ligacoes.rpy.

# {id: "atendida" | "perdida" | "devolvida", ou um estado próprio da cena}.
default ligacoes = {}
# O que se ouviu na ligação que está aberta; None fora de ligação.
default ligacao_ouvido = None
# A ligação em curso, desde o toque ou a procura de um canto quieto até desligar.
default ligacao_em_curso = None
# Ligações que cederam o dia: {id: (semana, dia, hora)}. As outras seguem LIGACOES.
default ligacoes_mudaram = {}
# (semana, dia) de cada dia que já teve ligação, contando as de Joice.
default ligacoes_dias = []
# As perdidas cujo motivo a história já contou. Até lá, Recentes diz só que tocou.
default ligacoes_explicadas = []
define LIGACOES_RECENTES = 12

init python:
    def ligacao_falta(lid):
        return lid not in store.ligacoes

    def ligacao_data(lid):
        """(semana, dia, hora) em que ela acontece nesta partida."""
        lig = LIGACOES[lid]
        return store.ligacoes_mudaram.get(lid) or (lig["semana"], lig["dia"], lig["hora"])

    def ligacao_mudar(lid, semana, dia, hora):
        store.ligacoes_mudaram = dict(store.ligacoes_mudaram, **{lid: (semana, dia, hora)})

    def ligacao_dia_livre(semana, dia):
        return (semana, dia) not in store.ligacoes_dias

    def ligacao_dia_marcar(semana, dia):
        if dia and ligacao_dia_livre(semana, dia):
            store.ligacoes_dias = store.ligacoes_dias + [(semana, dia)]

    def ligacao_cede(lid):
        """Se o dia dela já tem dono, passa a ligação para o próximo dia livre e devolve True. O encontro fica onde está.
        No dia de um encontro ainda por vir, quem começa a namorar também fala com Joice à noite."""
        if not ligacao_falta(lid) or lid in store.ligacoes_mudaram:
            return False
        semana, dia, hora = ligacao_data(lid)
        no_dia = lambda e: e and e["semana"] == semana and e["hora"].startswith(dia)
        if (ligacao_dia_livre(semana, dia) and not no_dia(store.encontro_marcado)
                and not (hora < (12, 0) and any(no_dia(e) for e in store.encontros_feitos))):
            return False
        ligacao_mudar(lid, *LIGACOES[lid]["depois"])
        return True

    def ligacao_ocupado():
        """Alguém já está na linha, nas ligações daqui ou nas de Joice e da equipe."""
        return bool(store.ligacao_em_curso or renpy.get_screen("chamada_recebida_aviso")
                    or getattr(store, "rw_audio_story", None) == "encontro_ligacao")

    def ligacao_hoje():
        """(semana, dia) de agora. O dia do tempo livre muda com a rota."""
        semana, dia = cel_semana(), cel_dia_atual()
        return semana, RW_TEMPO_DIA_LIVRE[current_route()][semana - 1] if dia == "livre" else dia

    def chamada_dia(cid):
        """(semana, dia) de uma das CHAMADAS nesta partida; None se ela não está prevista."""
        chamada = CHAMADAS[cid]
        if chamada["rota"] not in (None, current_route()):
            return None
        return chamada["dia"]() if callable(chamada["dia"]) else chamada["dia"]

    def ligacao_dia_ocupado(lid):
        """Se hoje é de outra pessoa: já ligou, ainda vai ligar ou tem encontro marcado. Continuar a própria ligação pode."""
        hoje = ligacao_hoje()
        # Entre o tempo livre e o fim de semana a história não diz o dia: pode ser o mesmo da última ligação.
        if hoje[1] is None or any(chamada_dia(c) == hoje for c in CHAMADAS):
            return True
        rota = route_contact_ids()
        if any(l != lid and ligacao_falta(l) and (LIGACOES[l]["cid"] in rota or LIGACOES[l]["cid"] == "npc_roommate")
               and ligacao_data(l)[:2] == hoje for l in LIGACOES):
            return True
        propria = any(l.get("lid") == lid and (l["semana"], l["dia"]) == hoje for l in store.rw_ligacoes)
        return not propria and not ligacao_dia_livre(*hoje)

    def ligacao_quando(lid):
        """Para renpy.dynamic: o celular mostra o dia e a hora da ligação, e o relógio da história não anda."""
        semana, dia, hora = ligacao_data(lid)
        return dict(show_clock=False, game_hour=hora[0], game_minute=hora[1], cel_dia=(semana, dia))

    def ligacao_nome(lid):
        lig = LIGACOES[lid]
        return __(lig["nome"]) if lig.get("nome") else im_nome(lig["cid"])

    def ligacao_hora(lid):
        return "%02d:%02d" % ligacao_data(lid)[2]

    def ligacao_dia(lid):
        semana, dia, _hora = ligacao_data(lid)
        return __("{dia}, semana {n}").format(dia=__(CEL_DIAS[dia]), n=semana) if dia else __("semana {n}").format(n=semana)

    def ligacao_resumo(lid):
        resumo, estado = LIGACOES[lid]["resumo"], store.ligacoes.get(lid)
        if store.ligacao_em_curso == lid:
            texto = _("A ligação ainda está aberta.")
        elif estado == "perdida" and lid not in store.ligacoes_explicadas:
            texto = _("Tocou, e você não atendeu.")
        else:
            texto = resumo.get(estado) or resumo.get(current_route()) or resumo[""]
        return __(texto).format(nome=__(NOME_NPC_ROOMMATE))

    def _ligacao_nome_recentes(lid):
        lig = LIGACOES[lid]
        sabe = "recentes" in lig and (store.ligacoes.get(lid) != "perdida" or lid in store.ligacoes_explicadas)
        return __(lig["recentes"]).format(nome=__(NOME_NPC_ROOMMATE)) if sabe else lig.get("nome")

    def ligacao_explicar(lid):
        """A história contou por que o telefone tocou: a perdida ganha o resumo dela. Em quem atendeu, nada muda."""
        if store.ligacoes.get(lid) == "perdida" and lid not in store.ligacoes_explicadas:
            store.ligacoes_explicadas = store.ligacoes_explicadas + [lid]
            store.rw_ligacoes = [dict(l, nome=_ligacao_nome_recentes(lid)) if l.get("lid") == lid else l for l in store.rw_ligacoes]

    def ligacao_anotar(lid, como):
        """Guarda o que aconteceu. Ligar de volta troca a linha de Recentes, não acrescenta outra."""
        lig = LIGACOES[lid]
        semana, dia, hora = ligacao_data(lid)
        if como == "devolvida" and lid in store.ligacoes:
            # Vale o momento em que você ligou, e não o da chamada que ficou para trás.
            hora, (agora, hoje) = (game_hour, game_minute), ligacao_hoje()
            semana, dia = agora, hoje if hoje in CEL_DIAS else dia if agora == semana else None
        ligacao_dia_marcar(semana, dia)
        store.ligacoes[lid] = como
        tipo = {"perdida": "perdida", "devolvida": "feita"}.get(como, "recebida")
        store.rw_ligacoes = [l for l in store.rw_ligacoes if l.get("lid") != lid]
        rw_ligacao_registrar(lig["cid"], tipo, dia, "" if como == "perdida" else lig.get("dura", ""),
                             nome=_ligacao_nome_recentes(lid), lid=lid, semana=semana, hora="%02d:%02d" % hora)

    def ligacao_desligar():
        """Tira a faixa e leva a transcrição para Recentes. O que veio antes de cair continua lá."""
        renpy.hide_screen("ligacao_faixa")
        ouvido, store.ligacao_ouvido, store.ligacao_em_curso = store.ligacao_ouvido, None, None
        aberta = next((l for l in store.rw_ligacoes if l.get("lid") == store.ligacao_aberta), None)
        if ouvido and aberta:
            store.rw_ligacoes = [dict(l, ouvido=l.get("ouvido", []) + ouvido) if l is aberta else l for l in store.rw_ligacoes]

    def ligacao_escuta(event, interact=True, **kwargs):
        # Só o que vem do telefone, depois de dito. Pular a ligação também conta: dá para ler depois.
        if event != "end" or not interact or store.ligacao_ouvido is None:
            return
        fala = renpy.substitute(store._last_say_what or "", translate=False)
        if fala.startswith(("(telefone", "(no viva-voz", "(on the phone", "(on speaker")):
            store.ligacao_ouvido = store.ligacao_ouvido + [renpy.filter_text_tags(fala.split(") ", 1)[-1], allow=[])]

    config.all_character_callbacks.append(ligacao_escuta)

# Qual ligação a faixa mostra. Fica depois de desligar, e a próxima troca.
default ligacao_aberta = None

# O telefone toca. Devolve True para quem atende.
label ligacao_toca(lid):
    $ ligacao_em_curso = lid
    $ rw_audio_chamada()
    window hide
    call screen ligacao_tocando(lid)
    window auto
    if not _return:
        $ ligacao_em_curso = None
        $ ligacao_anotar(lid, "perdida")
        return False
    call ligacao_comeca(lid, "atendida") from _ligacao_toca_comeca
    return True

# Quem joga é que liga.
label ligacao_ligar(lid, como="devolvida"):
    $ ligacao_em_curso = lid
    $ rw_audio_sfx("phone_ring_soft")
    show screen ligacao_faixa(lid, ligando=True)
    $ renpy.pause(1.0)
    call ligacao_comeca(lid, como) from _ligacao_ligar_comeca
    return

label ligacao_comeca(lid, como):
    # A transcrição de antes de cair segue com a linha trocada.
    $ renpy.dynamic("lig_antes")
    $ lig_antes = next((l["ouvido"] for l in rw_ligacoes if l.get("lid") == lid and l.get("ouvido")), [])
    $ ligacao_anotar(lid, como)
    # guarda=False: nada do que for dito é recolhido, nem num jogo salvo no meio.
    $ ligacao_aberta, ligacao_ouvido = lid, list(lig_antes) if LIGACOES[lid].get("guarda", True) else None
    show screen ligacao_faixa(lid)
    return
