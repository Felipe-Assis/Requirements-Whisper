# recados_semanais.rpy
# -------------------------------
# RECADOS: mensagens que alguém manda para quem joga, e o que as cenas guardam no Papo
# -------------------------------
# Cada conversa que uma pessoa começa conta uma vez na semana, até três. Grupo, ligação, e-mail,
# resposta e aviso de aplicativo não contam. O que não coube espera a semana seguinte e não some.
#
# O ID que começa com "chega:" marca quem começou a conversa; os outros são a continuação dela.
#
#   st_mentora "(mensagem) Oi! Primeira semana fechada."
#   $ papo_guardar("st_mentora", "chega:st_s1_mentora")
#   $ papo_responder("st_mentora", "st_s1_mentora:eu", _("Aconteceu comigo também."))
#
#   $ recados_entregar()                       # entra na conversa sem abrir nada
#   call recado_chegando from _recado_st_s3    # em casa: aviso com "Ler agora" e "Depois"

define RECADOS_POR_SEMANA = 3

# de: contato. semana: a primeira em que pode chegar. rota None: nas três.
# jogo: o que "opcoes" baixa quando a resposta é "baixar". Só vai um convite de jogo por semana.
init 7 python:
    RECADOS = (
        dict(id="louca", rota=None, semana=3, de="npc_roommate", jogo="louca",
            textos=jogos.CONVITE["louca"]["todas"][1] + (
                _("Cabe Mais Um. É de empilhar louça. Eu moro com a nossa pia e fui baixar isso 😂"),
                _("meu recorde é 720, só pra constar")),
            opcoes=(("baixar", _("Baixei. Deixa comigo"), _("boa. se cair tudo, culpa o copo")),
                    ("depois", _("Agora não"), _("blz. é pequeno, depois vc vê")))),
        dict(id="st_frescobol", rota="startup", semana=4, de="st_ceo", jogo="frescobol",
            textos=jogos.CONVITE["frescobol"]["startup"][1],
            opcoes=(("baixar", _("Eu jogo com você"), _("Boa! Vou bater fraquinho. Se for forte, já peço desculpa")),
                    ("depois", _("Hoje não"), _("Tranquilo! O link fica aí. Eu treino contra a parede")))),
        dict(id="st_pombo", rota="startup", semana=5, de="st_estudante", jogo="pombo",
            textos=jogos.CONVITE["pombo"]["startup"][1] + (
                _("Lá em casa virou guerra. E tem um apelido no topo que ninguém assume"),),
            opcoes=(("baixar", _("Quero ver isso"), _("Vai! E se descobrir quem é, me conta")),
                    ("depois", _("Estou sem tempo"), _("Eu também! Tenho sessenta calouros na monitoria e tô aqui molhando pombo")))),
        dict(id="st_s6_davi", rota="startup", semana=6, de="st_mobile",
            textos=(_("Mano, fui apagar uma foto aqui e o celular perguntou se eu tinha certeza"),
                    _("Travei! Fiquei pensando se alguém lá testou o Cancelar kkk")),
            opcoes=(("cancelou", _("E você cancelou?"), _("Cancelei e fui conferir se a foto ainda tava lá 😅 Tava! Esse app é bom")),
                    ("encerrar", _("Vai dormir, Davi"), _("Tô indo! Só falta o travesseiro perguntar se eu tenho certeza")))),
        dict(id="st_s8_lorena", rota="startup", semana=8, de="st_qualidade",
            textos=(_("Oxe, chegou avaliação nova: “apaguei o suco repetido e o total baixou na hora”. Cinco estrelas 😄"),
                    _("Li três vezes. Queria que vc visse antes de dormir")),
            opcoes=(("suco", _("Cinco estrelas por um suco?"), _("Pelo suco que foi embora! Amanhã eu mostro pra Bia")),
                    ("guardar", _("Guarda essa junto das outras"), _("Já guardei. Ficou do lado daquela do almoço duas vezes 👀")))),
    )

    # A resposta usa o mesmo caminho das conversas do Papo. Nenhuma semana chega a 9: o recado não
    # aparece na lista de assuntos, só nas respostas de quem o recebeu.
    for _r in RECADOS:
        CHAT_ROTEIROS[_r["de"]].append({"id": "recado_" + _r["id"], "titulo": "", "pergunta": "", "resposta": "", "semana": 9,
            "opcoes": [{"id": _oid, "texto": _texto, "resposta": _resposta} for _oid, _texto, _resposta in _r["opcoes"]]})

    # Consultado por conversa_entregar: dizer que baixou põe o jogo no aparelho.
    RECADOS_JOGOS = {"roteiro:recado_%s:baixar:user" % _r["id"]: _r["jogo"] for _r in RECADOS if _r.get("jogo")}

init 7 python:
    def papo_guardar(cid, entrega, autor=None, foto=None):
        """Leva ao Papo a mensagem que a cena acabou de mostrar, já lida. O texto é o que a pessoa viu."""
        texto = renpy.substitute(store._last_say_what, translate=False)
        if texto.startswith("("):
            texto = texto.split(") ", 1)[-1]
        return conversa_entregar(cid, entrega, autor or cid, texto, foto=foto, lida=True)

    def papo_responder(cid, entrega, texto):
        return conversa_entregar(cid, entrega, "user", __(texto))

    def recados_da_semana():
        """[(contato, entrega)] de quem já começou conversa nesta semana."""
        semana = chat_semana_contexto()
        return [(cid, m["id"]) for cid, mensagens in store.rw_conversas.items() if cid in AMIGOS_DATA
                for m in mensagens if m["semana"] == semana and m["id"].startswith(("chega:", "fim_semana_"))]

    def recados_cabe(guardar=0):
        """guardar: lugares da semana que já têm dono."""
        return len(recados_da_semana()) + guardar < RECADOS_POR_SEMANA

    def recado_de_domingo(semana):
        """1 se o momento curto do fim de semana ainda vai trazer uma conversa (story/momentos_curtos.rpy)."""
        return int(semana == 5 and momento_falta("formula") or semana == 6 and not store.cartaz_sopa_visto and joice_conhece())

    def recado_proximo():
        """O primeiro da fila que pode chegar agora, ou None."""
        semana, chegaram = chat_semana_contexto(), recados_da_semana()
        # Na semana 6 o primeiro bom-dia de Joice ainda não chegou para quem está com ela.
        if not recados_cabe(int(semana == 6 and namorando() and "bom_dia" not in store.namoro_reacoes_vistas)):
            return None
        jogos_da_semana = ["chega:" + r["id"] for r in RECADOS if r.get("jogo")]
        for r in RECADOS:
            cid, jogo = r["de"], r.get("jogo")
            if r["rota"] not in (None, current_route()) or r["semana"] > semana:
                continue
            if any(m["id"] == "chega:" + r["id"] for m in conversa_mensagens(cid)):
                continue
            # Uma pessoa não começa duas conversas na mesma semana, e quem está na sala fala pessoalmente.
            if any(c == cid for c, _entrega in chegaram) or not chat_roteiro_acessivel(cid):
                continue
            if jogo and (jogo in store.jogos_tem or any(e in jogos_da_semana for _c, e in chegaram)):
                continue
            # Conversa pela metade fica como está: o recado espera a vez dele.
            estado = store.chat_roteiro_progresso.get(cid, {})
            if estado.get("atual") or estado.get("pendente"):
                continue
            return r
        return None

    def recados_entregar():
        """Entrega um recado da fila, sem abrir tela. Devolve o contato, ou None."""
        r = recado_proximo()
        if r is None:
            return None
        cid = r["de"]
        for i, texto in enumerate(r["textos"]):
            conversa_entregar(cid, "chega:" + r["id"] if i == 0 else "%s:%d" % (r["id"], i + 1), cid, __(texto))
        if r["id"] == "louca":
            rw_app_apresentar("convite_rafa", current_route(), chat_semana_contexto())
        estado = store.chat_roteiro_progresso.get(cid, {"concluidos": set()})
        store.chat_roteiro_progresso[cid] = {"concluidos": set(estado["concluidos"]), "atual": "recado_" + r["id"]}
        return cid

    def recado_primeira(cid):
        """O começo do que ainda não foi lido."""
        return next((m["texto"] for m in conversa_mensagens(cid)
                     if m["autor"] != "user" and (cid, m["id"]) not in store.rw_conversas_lidas), "")

label recado_chegando:
    $ renpy.dynamic("recado_de", "recado_nome")
    $ recado_de = recados_entregar()
    if not recado_de:
        return
    $ recado_nome = im_nome(recado_de)
    $ mensagem_recebida_preparar(recado_de)
    show screen recado_aviso(recado_de)
    # Continuar a leitura vale por "Depois": a mensagem fica guardada.
    "{i}O celular vibra em cima da mesa. É mensagem de [recado_nome].{/i}"
    hide screen recado_aviso
    return

label recado_ler(cid):
    hide screen recado_aviso
    call chat_no_aparelho(cid) from _recado_ler_conversa
    return

screen recado_aviso(cid):
    zorder 120
    $ maior = texto_maior_ativo()
    frame:
        style "empty"
        pos (1250, 78)
        xsize 640
        background rw_placa("#fbfaf6", "#5d6472")
        padding (24, 20)
        vbox:
            spacing 14
            hbox:
                spacing 18
                add AlphaMask(Transform(AMIGOS_DATA[cid]["portrait"], xysize=(88, 88), fit="cover"), Transform("gui/celular/redondo.png", xysize=(88, 88)))
                vbox:
                    yalign 0.5
                    text im_nome(cid) style "cel_escuro" size (32 if maior else 26) bold True substitute False
                    text _("agora, no Papo") style "cel_escuro" size (26 if maior else 21) color "#4b5160"
            text chat_texto_literal(recado_primeira(cid)) style "cel_escuro" size (30 if maior else 25) substitute False id "recado_aviso_texto"
            hbox:
                spacing 14
                textbutton _("Ler agora"):
                    id "recado_ler_agora"
                    style "cel_folha_principal"
                    text_size (30 if maior else 25)
                    xsize 289
                    action Call("recado_ler", cid)
                textbutton _("Depois"):
                    id "recado_depois"
                    style "cel_folha_botao"
                    text_size (30 if maior else 25)
                    xsize 289
                    action Return(True)
