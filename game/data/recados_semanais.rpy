# recados_semanais.rpy
# -------------------------------
# RECADOS: mensagens que alguém manda para quem joga, e o que as cenas guardam no Papo
# -------------------------------
# Cada conversa que uma pessoa começa conta uma vez na semana, até três, namoro e apoio incluídos.
# Grupo, e-mail, resposta e aviso de aplicativo não contam. Também não contam a chamada perdida ("vo_perdida"),
# o recado que alguém deixa logo depois de ligar ("lig_"), o áudio que já se ouviu na abertura ("vo_gaveta") e
# o bilhete do epílogo ("bastao:"). Os áudios que a Vó manda por conta dela contam, com "chega:".
# Quem tem dia marcado na história reserva o lugar (recados_reservas); o recado de rotina que não coube tenta
# de novo até a semana 7. Se falta lugar para um marcado, a cena conta a mesma coisa ao vivo (Otávio na 2, Vinícius na 7).
#
# O ID que começa com "chega:" marca quem começou a conversa; os outros são a continuação dela.
#
#   st_mentora "(mensagem) Oi! Primeira semana fechada."
#   $ papo_guardar("st_mentora", "chega:st_s1_mentora")
#   $ papo_responder("st_mentora", "st_s1_mentora:eu", _("Aconteceu comigo também."))
#
#   $ recados_entregar()                       # entra na conversa sem abrir nada
#   call recado_chegando from _recado_st_s3    # em casa: aviso com "Ler agora" e "Depois"
#   call recado_chegando("st_s8_lorena") from _recado_st_s8    # um recado com dia marcado

define RECADOS_POR_SEMANA = 3

# de: contato. semana: a primeira em que pode chegar. rota None: nas três.
# jogo: o que "opcoes" baixa quando a resposta é "baixar". Só vai um convite de jogo por semana.
# depois: a resposta de quem só leu na semana seguinte.
# partida: o jogo de uma rodada marcada com quem escreveu. "bora" é de quem já tem o jogo; "baixar", de quem não tem.
# marcado: fica fora da fila e só chega quando a cena o chama pelo id. anexo: descrição e imagem.
init 7 python:
    RECADOS = (
        dict(id="joice_candidaturas", rota=None, semana=1, de="joice", marcado=True,
            textos=(_("é hj que vc manda as candidaturas, né? Tô torcendo 💛 Vai na vaga que te der mais vontade de conhecer"),
                    _("vou passar a semana fazendo uns estudos de roupa. Quando a gente acabar, bora tomar um café?")),
            anexo=(_("📷 O caderno aberto: dois vestidos amarelos, retalhos colados e bonecas a lápis"), "images/evolucao/joice/caderno_colecao.png"),
            opcoes=(("coracao", _("💛 Valeu pela torcida!"), _("vai lá! 💛💛")),
                    ("conto", _("Bora! Depois te conto como foi"), _("oba! Boa sorte hj 💛"))),
            depois=("depois", _("desculpa, não respondi! Valeu pela torcida 💛"), _("imagina! E deu certo, né? Eu sabia 💛"))),
        # As duas mensagens de Joice que a própria cena mostra: aqui ficam só as respostas de quem deixou para depois.
        dict(id="joice_co_s5", rota="corporativo", semana=5, de="joice", marcado=True, textos=(),
            opcoes=(("trinta", _("Trinta segundos! Quero essa bainha no trabalho"), _("te ensino! Só não vale deixar alinhavado pra sempre 😅")),
                    ("domingo", _("Ufa, salvou seu domingo"), _("salvou msm! Já marquei de não fazer nada kkk"))),
            depois=("depois", _("só vi agora! E a cliente, decidiu?"), _("decidiu! Voltou pra primeira ideia, vc acredita? Eu ri e costurei"))),
        # Chega na virada da semana 7, ou já no tempo livre da 8 (logic/jogos_conversas.rpy). Depois de aceitar no Papo, a rodada abre.
        dict(id="jogos_joice", rota=None, semana=7, de="joice", marcado=True, partida="frescobol",
            textos=(_("colei o forro da peça e tenho q ficar 10 min sem encostar. Eu vou encostar"),
                    _("baixei um de frescobol pra me segurar. Joga uma cmg?")),
            opcoes=(("bora", _("bora"), _("só aviso q eu corro pra bola errada")),
                    ("baixar", _("peraí que eu baixo"), _("espero. A cola tb")),
                    ("hoje_nao", _("hj não consigo"), _("tranquilo! Vou ficar aqui de olho na cola então. Já perdi a conta de quantas vezes quase pus o dedo pra ver se secou 😅"))),
            depois=("depois", _("só vi agora! Ainda dá pra jogar uma?"), _("dá! A cola já secou faz tempo. Agora é só pq eu gostei 😅"))),
        dict(id="sa_s8_risoto", rota="saude", semana=8, de="joice", marcado=True, textos=(),
            opcoes=(("pote", _("Vou guardar. O pote é seu"), _("oba! Devolvo lavado, prometo 😅")),
                    ("familia", _("Falei tanto assim deles?"), _("falou! E eu gostei de ouvir")))),
        dict(id="rafa_almoco", rota=None, semana=7, de="npc_roommate", marcado=True,
            textos=(_("apaguei um almoço e o outro ficou. O total bateu com a planilha 😂"),),
            opcoes=(("planilha", _("então a planilha perdeu o emprego?"), _("calma! Ela só ganhou um estagiário kkk")),
                    ("almoca", _("que bom. Agora almoça uma vez só"), _("aí já é pedir demais 😂")))),
        dict(id="louca", rota=None, semana=3, de="npc_roommate", jogo="louca",
            textos=jogos.CONVITE["louca"]["todas"][1] + (
                _("Cabe Mais Um. É de empilhar louça. Eu moro com a nossa pia e fui baixar isso 😂"),
                _("meu recorde é 720, só pra constar")),
            opcoes=(("baixar", _("baixei. aposto que passo dos seus 720"), _("boa. se cair tudo, culpa o copo")),
                    ("depois", _("agora não"), _("blz. é pequeno, depois vc vê")))),
        dict(id="st_frescobol", rota="startup", semana=4, de="st_ceo", jogo="frescobol",
            textos=jogos.CONVITE["frescobol"]["startup"][1],
            opcoes=(("baixar", _("Bora! Se a gente chegar na quarta já tá valendo"), _("Boa! Vou bater fraquinho. Se for forte, já peço desculpa")),
                    ("depois", _("Hoje não"), _("Tranquilo! O link fica aí. Eu treino contra a parede")))),
        dict(id="st_pombo", rota="startup", semana=5, de="st_estudante", jogo="pombo",
            textos=jogos.CONVITE["pombo"]["startup"][1] + (
                _("lá em casa virou guerra. E tem um apelido no topo que ninguém assume"),),
            opcoes=(("baixar", _("baixei. quero ver essa guerra de perto"), _("vai! E se descobrir quem é, me conta")),
                    ("depois", _("tô sem tempo"), _("eu tb! Era pra eu estar preparando a monitoria e tô aqui molhando pombo 😂")))),
        dict(id="sa_frescobol", rota="saude", semana=4, de="developer_ai", jogo="frescobol",
            textos=jogos.CONVITE["frescobol"]["saude"][1],
            opcoes=(("baixar", _("bora! o Robert que me desculpe"), _("aí sim! se eu mandar longe, foi sem querer")),
                    ("depois", _("hoje não"), _("blz! o link fica aí. vou insistir com ele")))),
        dict(id="sa_pombo", rota="saude", semana=5, de="developer_coding", jogo="pombo",
            textos=jogos.CONVITE["pombo"]["saude"][1] + (
                _("Tem um pão na chapa, eles descem pra pegar e vc espanta com água. Eu não consigo largar pão no fogo. Nem de mentira"),),
            opcoes=(("baixar", _("Manda aí, quero tentar salvar esse pão também"), _("Tá aí! Molha primeiro o que abrir a asa")),
                    ("depois", _("Eu ia torcer para o pombo"), _("Blz, vou fingir que não li. O link tá aí mesmo assim")))),
        dict(id="sa_s7_cesar", rota="saude", semana=7, de="developer_test",
            textos=(_("Sonhei que uma ficha sem nome gravava. Sem nome nenhum!"),
                    _("Acordei e fui testar. Recusou, tá tudo bem 👀")),
            opcoes=(("hora", _("Que horas foi isso?"), _("Cinco e pouco. Mas voltei a dormir, prometo")),
                    ("ferias", _("Vc precisa de férias, César"), _("Tb acho. E se eu sonhar com a praia sem nome?"))),
            depois=("depois", _("Só vi agora! Voltou a dormir?"), _("Voltei! Essa noite sonhei com praia. Com nome e tudo"))),
        dict(id="co_frescobol", rota="corporativo", semana=4, de="co_dev", jogo="frescobol",
            textos=jogos.CONVITE["frescobol"]["corporativo"][1] + (_("fizemos 14. perdi pq fiquei ouvindo ele contar"),),
            opcoes=(("baixar", _("manda aí. prometo não contar em voz alta"), _("boa. eu bato rápido. se ficar ruim me fala kkk")),
                    ("depois", _("depois eu vejo"), _("de boa, o link tá aí")))),
        dict(id="co_pombo", rota="corporativo", semana=5, de="co_solicitante", jogo="pombo",
            textos=jogos.CONVITE["pombo"]["corporativo"][1] + (
                _("É pombo atrás de pão na chapa. Meu número só sobe quando eu chego na cidade. Se aparecer do nada, fui eu."),),
            opcoes=(("baixar", _("Baixei! Vou testar sem sinal também"), _("Boa. Só não molha o pão.")),
                    ("depois", _("E você joga dirigindo?"), _("Eu paro, né? Acho uma sombra, pego um café e aí vou espantar pombo. O link tá aí.")))),
        dict(id="co_s8_edson", rota="corporativo", semana=8, de="co_solicitante", marcado=True,
            textos=(_("Fala! Me disseram que amanhã já dá pra ver o chamado pelo número. Vou tentar da estrada."),
                    _("Se abrir, vocês vão ter um dia sem ligação minha. Agora, se não abrir eu ligo, hein? Já tava com saudade da musiquinha de espera.")),
            opcoes=(("noite", _("Hoje eu viro a noite nisso."), _("Então toma um café por mim. Eu já tô de pijama.")),
                    ("estrada", _("Boa estrada, Edson."), _("Valeu! E boa noite aí pra vocês. Se é que dá.")))),
        dict(id="st_s6_davi", rota="startup", semana=6, de="st_mobile",
            textos=(_("pô, fui apagar uma foto aqui e o celular perguntou se eu tinha certeza"),
                    _("travei! Fiquei pensando se alguém lá testou o Cancelar kkk")),
            opcoes=(("cancelou", _("e vc cancelou?"), _("cancelei e fui conferir se a foto ainda tava lá 😅 Tava! Esse app é bom")),
                    ("encerrar", _("vai dormir, Davi"), _("tô indo! Só falta o travesseiro perguntar se eu tenho certeza"))),
            depois=("depois", _("só vi agora kkk E aí, cancelou?"), _("cancelei! A foto ainda tá aqui 😅"))),
        dict(id="st_s8_lorena", rota="startup", semana=8, de="st_qualidade", marcado=True,
            textos=(_("Oxe, chegou avaliação nova: “apaguei o suco repetido e o total baixou na hora”. Cinco estrelas 😄"),
                    _("Li três vezes. Queria que vc visse antes de dormir")),
            opcoes=(("suco", _("Cinco estrelas por um suco?"), _("Pelo suco que foi embora! Amanhã eu mostro pra Bia")),
                    ("guardar", _("Guarda essa junto das outras"), _("Já guardei. Ficou do lado daquela do almoço duas vezes 👀")))),
    )

    RECADO = {_r["id"]: _r for _r in RECADOS}

    def _recado_opcoes(r):
        return r["opcoes"] + ((r["depois"],) if "depois" in r else ())

    # A resposta usa o mesmo caminho das conversas do Papo. Nenhuma semana chega a 9: o recado não
    # aparece na lista de assuntos, só nas respostas de quem o recebeu (recado_respostas).
    for _r in RECADOS:
        CHAT_ROTEIROS[_r["de"]].append({"id": "recado_" + _r["id"], "titulo": "", "pergunta": "", "resposta": "", "semana": 9,
            # Jogar uma rodada, ou não jogar, não muda a amizade.
            "amizade": "partida" not in _r,
            "opcoes": [{"id": _oid, "texto": _texto, "resposta": _resposta} for _oid, _texto, _resposta in _recado_opcoes(_r)]})

    # O que escreve quem recebe uma foto da câmera, já com o celular na mão.
    FOTO_CHEGOU = {"joice": _("chegou 💛"), "st_mobile": _("chegou! Vou guardar essa kkk")}

    # Sinal no canto da foto, enquanto a mensagem for a última da conversa (chat_sinal).
    CHAT_SINAIS.update({
        ("joice", "joice_blusa:4"): "suspiro", ("joice", "namoro_bom_dia:2"): "coracao", ("joice", "namoro_apoio:3"): "coracao",
        ("developer_ai", "sa_frescobol:2"): "nota", ("developer_test", "sa_s7_cesar:2"): "gota", ("doutora_2", "fim_semana_5"): "brilho",
        ("co_dev", "co_s2_moldura:4"): "confete", ("co_solicitante", "co_s8_edson:2"): "nota",
        ("npc_roommate", "louca:3"): "brilho", ("npc_roommate", "rafa_formula:3"): "suspiro",
        ("st_ceo", "st_frescobol:2"): "gota", ("st_estudante", "chega:st_s4_mil"): "exclamacao",
        ("st_estudante", "st_pombo:2"): "foguinho", ("st_estudante", "st_s7_conta:2"): "suspiro",
        ("st_mobile", "st_s6_davi:2"): "tensao", ("st_qualidade", "st_s8_lorena:2"): "brilho",
    })

    # Consultado por conversa_entregar: dizer que baixou põe o jogo no aparelho.
    RECADOS_JOGOS = {"roteiro:recado_%s:baixar:user" % _r["id"]: _r["jogo"] for _r in RECADOS if _r.get("jogo")}
    RECADOS_JOGOS.update({"roteiro:recado_%s:%s:user" % (_r["id"], _oid): _r["partida"]
                          for _r in RECADOS if _r.get("partida") for _oid in ("baixar", "depois")})

init 7 python:
    def papo_guardar(cid, entrega, autor=None, foto=None, rotulo=None):
        """Leva ao Papo a mensagem que a cena acabou de mostrar, já lida. O texto é o que a pessoa viu;
        rotulo ("Áudio", "Enquete") diz o que não chegou digitado."""
        texto = renpy.substitute(store._last_say_what, translate=False)
        if texto.startswith("("):
            texto = texto.split(") ", 1)[-1]
        if rotulo:
            texto = "%s: %s" % (__(rotulo), texto)
        return conversa_entregar(cid, entrega, autor or cid, texto, foto=foto, lida=True)

    def papo_responder(cid, entrega, texto):
        return conversa_entregar(cid, entrega, "user", __(texto))

    def papo_entregue(cid, entrega):
        return any(m["id"] == entrega for m in conversa_mensagens(cid))

    def recados_da_semana():
        """[(contato, entrega)] de quem já começou conversa nesta semana."""
        semana = chat_semana_contexto()
        return [(cid, m["id"]) for cid, mensagens in store.rw_conversas.items() if cid in AMIGOS_DATA
                for m in mensagens if m["semana"] == semana and m["autor"] != "user" and m["id"].startswith(("chega:", "fim_semana_"))]

    def _namoro_ainda_cabe():
        """Se dá para ter um encontro neste fim de semana. Até lá ainda contam duas conversas pelo celular
        (a desta cena e a de casa) e o que já foi vivido com Joice e não entrou na conta."""
        situacao = encontro_situacao()
        vivido = sum(v for c, v in joice_pontos_vividos().items() if c not in store.joice_pontos_dados)
        return situacao in ("namoro", "marcado", "pode") or situacao == "fechado" and encontro_falta() <= 2 + vivido

    def recados_reservas():
        """{conversa: quem manda} do que a história já marcou para esta semana e ainda não chegou."""
        semana, saida = chat_semana_contexto(), {}
        if semana in (2, 8) and not papo_entregue("vo", "chega:vo_s%d" % semana):
            saida["vo"] = "vo"
        if semana == 2 and current_route() == "startup":
            if not papo_entregue("st_estudante", "chega:st_s2_caderno"):
                saida["caderno"] = "st_estudante"
            if not papo_entregue("st_techlead", "chega:st_s2_horario") and not store.st_horario_ao_vivo:
                saida["horario"] = "st_techlead"
        if semana == 1 and momento_falta("mangas") and joice_conhece():
            saida["blusa"] = "joice"
        # A foto do sábado. Quem já escolheu não guarda mais o lugar: ela chega na mesma noite.
        elif semana == 4:
            if current_route() == "startup" and st_sabado_pode():
                saida["sabado"] = "npc_roommate"
        # A semana 5 é a última em que a fórmula de Rafa pode chegar.
        elif semana == 5:
            if momento_falta("formula"):
                saida["formula"] = "npc_roommate"
            if current_route() == "saude" and not papo_entregue("doutora_2", "fim_semana_5"):
                saida["resumos"] = "doutora_2"
        elif semana == 6:
            if not store.cartaz_sopa_visto and joice_conhece():
                saida["cartaz"] = "favor_guto" if chat_pessoa_conhecida("favor_guto") else "npc_roommate"
            # Na semana 7 vem o apoio: o primeiro bom-dia não tem outra chance.
            if namorando() and "bom_dia" not in store.namoro_reacoes_vistas:
                saida["bom_dia"] = "joice"
            if current_route() == "startup" and joice_projeto_pode("startup") and not papo_entregue("st_qualidade", "chega:st_s6_sessao"):
                saida["sessao"] = "st_qualidade"
            elif current_route() == "corporativo" and joice_projeto_pode("corporativo") and not papo_entregue("joice", "chega:joice_botao"):
                saida["botao"] = "joice"
        elif semana == 7:
            # Quem começa a namorar no encontro deste fim de semana recebe o apoio na mesma noite.
            if "entrega" not in store.namoro_reacoes_vistas and _namoro_ainda_cabe():
                saida["apoio"] = "joice"
            # Davi só escreve se você perguntou do total na ligação da semana 6.
            if current_route() == "startup" and store.ligacoes.get("davi_s6") == "total" and not papo_entregue("st_mobile", "chega:st_s7_davi"):
                saida["davi"] = "st_mobile"
            if current_route() == "startup" and not papo_entregue("st_ceo", "chega:st_s7_loja") and not store.st_loja_ao_vivo:
                saida["loja"] = "st_ceo"
            elif current_route() == "saude" and joice_conhece() and not papo_entregue("joice", "chega:joice_risoto"):
                saida["risoto"] = "joice"
            elif current_route() == "corporativo" and not papo_entregue("co_dev", "chega:co_s7_pato"):
                saida["pato"] = "co_dev"
        return saida

    def recados_cabe(reserva=None, de=None):
        """reserva: a chave de quem pergunta, se já tem lugar guardado. de: quem não pode começar duas na semana."""
        chegaram = recados_da_semana()
        outras = [chave for chave in recados_reservas() if chave != reserva]
        return len(chegaram) + len(outras) < RECADOS_POR_SEMANA and not any(cid == de for cid, _entrega in chegaram)

    def recados_tem_jogo():
        """Se já chegou nesta semana uma mensagem sobre os joguinhos: convite daqui ou conversa de story/jogos."""
        convites = ["chega:" + r["id"] for r in RECADOS if r.get("jogo")]
        return any(e in convites or e.startswith("chega:jogos_") for _c, e in recados_da_semana())

    def recado_proximo():
        """O primeiro da fila que pode chegar agora, ou None."""
        semana, chegaram = chat_semana_contexto(), recados_da_semana()
        if not recados_cabe():
            return None
        ocupados = [cid for cid, _entrega in chegaram] + list(recados_reservas().values())
        for r in RECADOS:
            cid, jogo = r["de"], r.get("jogo")
            if r.get("marcado") or r["rota"] not in (None, current_route()) or r["semana"] > semana:
                continue
            if papo_entregue(cid, "chega:" + r["id"]):
                continue
            # Uma pessoa não começa duas conversas na mesma semana, e quem está na sala fala pessoalmente.
            if cid in ocupados or not chat_roteiro_acessivel(cid):
                continue
            if jogo and (jogo in store.jogos_tem or recados_tem_jogo()):
                continue
            return r
        return None

    def recados_entregar(rid=None):
        """Entrega o recado pedido, ou o próximo da fila, sem abrir tela. Devolve o contato, ou None."""
        r = RECADO[rid] if rid else recado_proximo()
        if r is None or papo_entregue(r["de"], "chega:" + r["id"]):
            return None
        cid = r["de"]
        for i, texto in enumerate(r["textos"]):
            conversa_entregar(cid, "chega:" + r["id"] if i == 0 else "%s:%d" % (r["id"], i + 1), cid, __(texto))
        if r.get("anexo"):
            conversa_entregar(cid, r["id"] + ":foto", cid, __(r["anexo"][0]), foto=r["anexo"][1])
        return cid

    def recado_respostas(cid):
        """Respostas do último recado que ainda aceita uma. O link de um jogo continua valendo depois do "agora não";
        os outros recados trocam as respostas pela de quem demorou ("depois"), ou perdem o assunto."""
        if cid == "vo":
            return vo_respostas()
        chegou = {m["id"]: m["semana"] for m in conversa_mensagens(cid)}
        for r in reversed(RECADOS):
            entrega = "chega:" + r["id"]
            if r["de"] != cid or entrega not in chegou or r["id"] + ":eu" in chegou:
                continue
            assunto = "recado_" + r["id"]
            todas = _recado_opcoes(r)
            faltam = [o for o in todas if "roteiro:%s:%s:user" % (assunto, o[0]) not in chegou]
            if r.get("jogo"):
                if r["jogo"] in store.jogos_tem:
                    continue
            elif len(faltam) < len(todas):
                continue
            else:
                faltam = r["opcoes"] if chegou[entrega] == chat_semana_contexto() else todas[len(r["opcoes"]):]
                if r.get("partida"):
                    fora = "baixar" if r["partida"] in store.jogos_tem else "bora"
                    faltam = [o for o in faltam if o[0] != fora]
                if not faltam:
                    continue
            return [{"id": oid, "texto": texto, "resposta": resposta, "assunto_id": assunto} for oid, texto, resposta in faltam]
        return []

    def jogo_mandado_por():
        """Nome de quem mandou o primeiro jogo baixado, ou None."""
        return im_nome(store.jogos_de) if store.jogos_de else None

    def recado_primeira(cid):
        """O começo do que ainda não foi lido."""
        return next((m["texto"] for m in conversa_mensagens(cid)
                     if m["autor"] != "user" and (cid, m["id"]) not in store.rw_conversas_lidas), "")

label recado_chegando(rid=None):
    $ renpy.dynamic("recado_de", "recado_nome")
    $ recado_de = recados_entregar(rid)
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
