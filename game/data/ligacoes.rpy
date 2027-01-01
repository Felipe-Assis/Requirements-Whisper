# Ligações da história (story/ligacoes.rpy). Uma pessoa liga no máximo uma vez por partida.
# cid: de quem é a foto. nome: o que o aparelho mostra; sem ele, o nome do contato.
# recentes: o nome na lista, quando muda depois que se sabe quem era. texto: ao lado do aparelho.
# {nome}: o colega de casa, que quem joga pode chamar de outro jeito.
# resumo: por estado guardado em ligacoes[id] ou por rota; "" serve para os que não têm frase própria.
# O de "perdida" só aparece depois de ligacao_explicar(id), na cena em que alguém conta o motivo.
# depois: a semana, o dia e a hora se o dia de costume já tiver um encontro com Joice ou outra ligação.
# Nenhuma outra ligação cai nesses dias. texto_depois: o "texto" que não serve mais.
# sub: a segunda linha da faixa. guarda=False não deixa transcrição.
init 6 python:
    LIGACOES = {
        "vo_s3": dict(cid="vo", semana=3, dia="domingo", hora=(10, 5), depois=(4, "segunda", (8, 5)), dura=_("6 min"), rosto=True, texto=_("É a Vó. Ela quase nunca liga."),
            resumo={"startup": _("A farmácia cobrou o remédio duas vezes, e ela queria saber se era o seu sistema."),
                    "saude": _("A tela do posto apagou, e ela queria saber se foi a moça."),
                    "corporativo": _("O telefone dela estava mudo, e o aviso dizia “resolvido”.")}),
        "rafa_s5": dict(cid="npc_roommate", nome=_("Número desconhecido"), recentes=_("Padaria ({nome})"),
            semana=5, dia="domingo", hora=(19, 0), depois=(6, "segunda", (7, 0)), dura=_("1 min"), texto=_("Número desconhecido. É daqui do bairro."),
            resumo={"": _("Ele estava na padaria, sem chave e sem celular."),
                    "perdida": _("Era o {nome}, com o telefone da padaria.")}),
        "lorena_s4": dict(cid="st_qualidade", semana=4, dia="sexta", hora=(19, 10), dura=_("20 s"),
            texto=_("Lorena está ligando do andar de cima."),
            resumo={"": _("Ela pediu gelo. A música estava mais alta do que ela."), "perdida": _("Ela queria gelo no terraço.")}),
        "davi_s6": dict(cid="st_mobile", semana=6, dia="sabado", hora=(7, 20), depois=(6, "domingo", (7, 20)), dura=_("1 min"),
            texto=_("Davi está ligando. É sábado."), texto_depois=_("Davi está ligando. É domingo."),
            resumo={"": _("Ele testou o gasto no túnel, e a ligação caiu na melhor parte."),
                    "devolvida": _("O gasto apareceu uma vez só."), "total": _("O gasto apareceu uma vez só. O total demorou."),
                    "perdida": _("Ele estava testando um negócio no ônibus.")}),
        "vinicius_s7": dict(cid="st_ceo", semana=7, dia="domingo", hora=(20, 30), depois=(8, "segunda", (7, 30)), dura=_("2 min"),
            texto=_("Vinícius está ligando. Num domingo."), texto_depois=_("Vinícius está ligando. Antes das oito."),
            resumo={"": _("Ele achou que estava falando com a mãe."), "perdida": _("Era para a mãe dele.")}),
        "heitor_s4": dict(cid="developer_project", semana=4, dia="sexta", hora=(21, 40), dura=_("14 s"),
            texto=_("Heitor está ligando."),
            resumo={"": _("Alguém esqueceu um guarda-chuva preto na festa."), "perdida": _("Ele procurava o dono de um guarda-chuva.")}),
        "cesar_s6": dict(cid="developer_test", semana=6, dia="domingo", hora=(19, 0), depois=(7, "segunda", (19, 0)), dura=_("2 min"),
            texto=_("César está ligando."),
            resumo={"": _("Ele ensaiou um paciente de sessenta anos."), "perdida": _("Era trote. Um trote de trabalho.")}),
        "sonia_s7": dict(cid="saude_npc_recepcao", nome=_("Ambulatório"), semana=7, dia=None, hora=(19, 20), dura=_("1 min"),
            sub=_("No viva-voz da cozinha"), resumo={"": _("Joice perguntou do arroz. Sônia saiu do balcão e veio.")}),
        "jorge_s4": dict(cid="co_legado", semana=4, dia="sexta", hora=(21, 5), sub=_("A voz vem de longe"), guarda=False,
            texto=_("Jorge está ligando."), resumo={"": _("Ligou sem querer. O telefone estava no bolso."), "perdida": _("Ele diz que não ligou. Então foi a Neide.")}),
        "edson_s7": dict(cid="co_solicitante", semana=7, dia="quinta", hora=(11, 50), dura=_("1 min"),
            texto=_("Edson está ligando. O toque ecoa no saguão."),
            resumo={"": _("Ele queria saber se a mudança do Compasso passou.")}),
        "ingrid_s8": dict(cid="co_qualidade", semana=8, dia="quinta", hora=(22, 40), dura=_("30 s"),
            texto=_("Ingrid está ligando. A luz já está apagada."),
            resumo={"": _("Ela ligou para saber quem ainda estava de pé."), "perdida": _("Era para ninguém atender mesmo.")}),
    }

    # O telefone de quem joga também toca fora de LIGACOES, sem passar por Recentes. Toda cena que chama
    # chamada_recebida_entrada ou chamada_feita_entrada entra aqui (o caso toda_chamada_tem_dia acusa a que faltar).
    # label: a cena. rota: None vale para as três. dia: (semana, dia), ou uma função que devolve isso, ou None
    # enquanto a chamada não está prevista nesta partida. O dia fica reservado assim que a função o diz.
    CHAMADAS = {
        "sa_recepcao": dict(label="saude_telefone", rota="saude", dia=(1, "primeiro_dia")),
        "joice_st_s3": dict(label="joice_cel_st_s3", rota="startup", dia=lambda: (3, "segunda") if joice_conhecida else None),
        "joice_sa_s5": dict(label="joice_cel_sa_s5", rota="saude", dia=lambda: (5, "sexta") if joice_conhecida else None),
        "tomas_copa": dict(label="gente_copa_pedido", rota=None, dia=lambda: gente_copa_dia()),
        # Do convite até o sim, é o encontro; depois do sim, é a ligação de quando vocês chegam em casa.
        "joice_encontro": dict(label="encontro_ligacao", rota=None, dia=lambda: encontro_dia_reservado()),
        "bia_plantao": dict(label="st_plantao_quarta", rota="startup", dia=(8, "quarta")),
        # A história não diz o dia da entrega na Saúde.
        "michelle_entrega": dict(label="scene_20_deploy_final", rota="saude", dia=(8, None)),
    }
