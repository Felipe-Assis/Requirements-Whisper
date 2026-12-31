# Estado das ligações e o que vai para Recentes. Textos em data/ligacoes.rpy.

# {id: "atendida" | "perdida" | "devolvida", ou um estado próprio da cena}.
default ligacoes = {}
# O que se ouviu na ligação que está aberta; None fora de ligação.
default ligacao_ouvido = None
define LIGACOES_RECENTES = 12

init python:
    def ligacao_falta(lid):
        return lid not in store.ligacoes

    def ligacao_quando(lid):
        """Para renpy.dynamic: o celular mostra o dia e a hora da ligação, e o relógio da história não anda."""
        lig = LIGACOES[lid]
        return dict(show_clock=False, game_hour=lig["hora"][0], game_minute=lig["hora"][1], cel_dia=(lig["semana"], lig["dia"]))

    def ligacao_nome(lid):
        lig = LIGACOES[lid]
        return __(lig["nome"]) if lig.get("nome") else im_nome(lig["cid"])

    def ligacao_hora(lid):
        return "%02d:%02d" % LIGACOES[lid]["hora"]

    def ligacao_dia(lid):
        lig = LIGACOES[lid]
        semana = __("semana {n}").format(n=lig["semana"])
        return __("{dia}, semana {n}").format(dia=__(CEL_DIAS[lig["dia"]]), n=lig["semana"]) if lig["dia"] else semana

    def ligacao_resumo(lid):
        resumo = LIGACOES[lid]["resumo"]
        return __(resumo.get(store.ligacoes.get(lid)) or resumo.get(current_route()) or resumo[""]).format(nome=__(NOME_NPC_ROOMMATE))

    def ligacao_anotar(lid, como):
        """Guarda o que aconteceu. Ligar de volta troca a linha de Recentes, não acrescenta outra."""
        lig = LIGACOES[lid]
        store.ligacoes[lid] = como
        tipo = {"perdida": "perdida", "devolvida": "feita"}.get(como, "recebida")
        store.rw_ligacoes = [l for l in store.rw_ligacoes if l.get("lid") != lid]
        rw_ligacao_registrar(lig["cid"], tipo, lig["dia"], "" if como == "perdida" else lig.get("dura", ""),
                             nome=__(lig["recentes"]).format(nome=__(NOME_NPC_ROOMMATE)) if "recentes" in lig else lig.get("nome"), lid=lid, semana=lig["semana"])

    def ligacao_desligar():
        """Tira a faixa e leva a transcrição para Recentes. O que veio antes de cair continua lá."""
        renpy.hide_screen("ligacao_faixa")
        ouvido, store.ligacao_ouvido = store.ligacao_ouvido, None
        aberta = next((l for l in store.rw_ligacoes if l.get("lid") == store.ligacao_aberta), None)
        if ouvido and aberta and LIGACOES[aberta["lid"]].get("guarda", True):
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
    $ rw_audio_chamada()
    window hide
    call screen ligacao_tocando(lid)
    window auto
    if not _return:
        $ ligacao_anotar(lid, "perdida")
        return False
    call ligacao_comeca(lid, "atendida") from _ligacao_toca_comeca
    return True

# Quem joga é que liga.
label ligacao_ligar(lid, como="devolvida"):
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
    $ ligacao_aberta, ligacao_ouvido = lid, list(lig_antes)
    show screen ligacao_faixa(lid)
    return
