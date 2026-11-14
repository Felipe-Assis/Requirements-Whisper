# Cadastros de pessoas encontradas na cidade. Não pertencem à equipe do estágio.
default contato_npc_roommate = False
default disponivel_npc_roommate = True
default amizade_npc_roommate = 0.0
default contato_saude_npc_recepcao = False
default disponivel_saude_npc_recepcao = True
default amizade_saude_npc_recepcao = 0.0
default contato_saude_npc_ivo = False
default disponivel_saude_npc_ivo = True
default amizade_saude_npc_ivo = 0.0
default contato_saude_npc_celia = False
default disponivel_saude_npc_celia = True
default amizade_saude_npc_celia = 0.0
default contato_st_npc_joana = False
default disponivel_st_npc_joana = True
default amizade_st_npc_joana = 0.0
default contato_st_npc_rayane = False
default disponivel_st_npc_rayane = True
default amizade_st_npc_rayane = 0.0
default contato_st_npc_italo = False
default disponivel_st_npc_italo = True
default amizade_st_npc_italo = 0.0
default contato_favor_helena = False
default disponivel_favor_helena = True
default amizade_favor_helena = 0.0
default contato_favor_nara = False
default disponivel_favor_nara = True
default amizade_favor_nara = 0.0
default contato_favor_sergio = False
default disponivel_favor_sergio = True
default amizade_favor_sergio = 0.0
default contato_favor_malu = False
default disponivel_favor_malu = True
default amizade_favor_malu = 0.0
default contato_favor_aline = False
default disponivel_favor_aline = True
default amizade_favor_aline = 0.0
default contato_favor_bento = False
default disponivel_favor_bento = True
default amizade_favor_bento = 0.0
default contato_favor_nina = False
default disponivel_favor_nina = True
default amizade_favor_nina = 0.0
default contato_favor_nair = False
default disponivel_favor_nair = True
default amizade_favor_nair = 0.0
default contato_favor_lia = False
default disponivel_favor_lia = True
default amizade_favor_lia = 0.0
default contato_favor_guto = False
default disponivel_favor_guto = True
default amizade_favor_guto = 0.0
default contato_favor_celina = False
default disponivel_favor_celina = True
default amizade_favor_celina = 0.0
default contato_favor_ademar = False
default disponivel_favor_ademar = True
default amizade_favor_ademar = 0.0
default contato_favor_dora = False
default disponivel_favor_dora = True
default amizade_favor_dora = 0.0
default contato_favor_iara = False
default disponivel_favor_iara = True
default amizade_favor_iara = 0.0
default contato_copa_tomas = False
default disponivel_copa_tomas = True
default amizade_copa_tomas = 0.0
default contato_copa_danilo = False
default disponivel_copa_danilo = True
default amizade_copa_danilo = 0.0
default contato_copa_renato = False
default disponivel_copa_renato = True
default amizade_copa_renato = 0.0

init 5 python:
    CONTATOS_CIDADE = {
        "npc_roommate": {"name": NOME_NPC_ROOMMATE, "portrait": "images/evolucao/figurinos/npc_roommate_base_positive.png",
            "assistant_id": None, "desc": _("Companheiro de república. Tem dicas de comida barata e uma planilha para as próprias contas."), "rota": ""},
        "saude_npc_recepcao": {"name": NOME_SAUDE_NPC_RECEPCAO, "portrait": "images/characters/saude_npc_recepcao/neutral.png",
            "assistant_id": None, "desc": _("Recepcionista do ambulatório. Conhece a rotina entre o balcão e a agenda."), "rota": "saude"},
        "saude_npc_ivo": {"name": NOME_SAUDE_NPC_IVO, "portrait": "images/characters/saude_npc_ivo/neutral.png",
            "assistant_id": None, "desc": _("Encontrado no ambulatório. Gosta de conversar sobre seu time, também fora das consultas."), "rota": "saude"},
        "saude_npc_celia": {"name": NOME_SAUDE_NPC_CELIA, "portrait": "images/characters/saude_npc_celia/neutral.png",
            "assistant_id": None, "desc": _("Encontrada no ambulatório. Curiosa, direta e pouco paciente com letras miúdas."), "rota": "saude"},
        "st_npc_joana": {"name": NOME_ST_NPC_JOANA, "portrait": "images/characters/st_npc_joana/neutral.png",
            "assistant_id": None, "desc": _("Estudante de Letras e participante do Clube das Testers. Lê e escuta no próprio ritmo."), "rota": "startup"},
        "st_npc_rayane": {"name": NOME_ST_NPC_RAYANE, "portrait": "images/characters/st_npc_rayane/neutral.png",
            "assistant_id": None, "desc": _("Estudante de Educação Física. Pedala, faz entregas e defende a camisa do Clube."), "rota": "startup"},
        "st_npc_italo": {"name": NOME_ST_NPC_ITALO, "portrait": "images/characters/st_npc_italo/neutral.png",
            "assistant_id": None, "desc": _("Calouro de Engenharia, primo de Rayane. Ainda está descobrindo a cidade e o campus."), "rota": "startup"},
        "favor_helena": {"name": NOME_FAVOR_HELENA, "portrait": "images/characters/helena/neutral.png",
            "assistant_id": None, "desc": _("Professora da optativa e organizadora da mostra. Gosta de deixar espaço para perguntas."), "rota": ""},
        "favor_nara": {"name": NOME_FAVOR_NARA, "portrait": "images/characters/nara/neutral.png",
            "assistant_id": None, "desc": _("Ilustradora da galeria. Faz estampas e histórias pequenas que cabem num caderno."), "rota": ""},
        "favor_sergio": {"name": NOME_FAVOR_SERGIO, "portrait": "images/characters/sergio/neutral.png",
            "assistant_id": None, "desc": _("Cuida das peças e do catálogo da galeria. Cada móvel tem uma história."), "rota": ""},
        "favor_malu": {"name": NOME_FAVOR_MALU, "portrait": "images/characters/malu/neutral.png",
            "assistant_id": None, "desc": _("Antônio, da academia e do grupo Passo Livre. Também gosta de sentar e conversar."), "rota": ""},
        "favor_aline": {"name": NOME_FAVOR_ALINE, "portrait": "images/characters/aline/neutral.png",
            "assistant_id": None, "desc": _("Organiza oficinas no Centro Pontes. Faz cadernos e procura pausas fora da escala."), "rota": ""},
        "favor_bento": {"name": NOME_FAVOR_BENTO, "portrait": "images/characters/bento/neutral.png",
            "assistant_id": None, "desc": _("Do Pátio Animal. Vive com Pingo e ajuda a apresentar animais como Jujuba."), "rota": ""},
        "favor_nina": {"name": NOME_FAVOR_NINA, "portrait": "images/characters/favor_nina/portrait.png",
            "assistant_id": None, "desc": _("Conhecida no ateliê. Tem opinião sobre roupas, tecidos e sobre quando parar a prova."), "rota": ""},
        "favor_nair": {"name": NOME_FAVOR_NAIR, "portrait": "images/characters/favor_nair/portrait.png",
            "assistant_id": None, "desc": _("Da feira de trocas. Guarda histórias, receitas e um rádio muito independente."), "rota": ""},
        "favor_lia": {"name": NOME_FAVOR_LIA, "portrait": "images/characters/favor_lia/portrait.png",
            "assistant_id": None, "desc": _("Da cozinha da república. Gosta de comer junto, depois de dividir o preparo."), "rota": ""},
        "favor_guto": {"name": NOME_FAVOR_GUTO, "portrait": "images/characters/favor_guto/portrait.png",
            "assistant_id": None, "desc": _("Da república. Convida com entusiasmo e está aprendendo a conferir os combinados."), "rota": ""},
        "favor_celina": {"name": NOME_FAVOR_CELINA, "portrait": "images/favores/personagens/celina_portrait.png",
            "assistant_id": None, "desc": _("Organiza o cineclube. Prefere conferir a cópia antes de anunciar a sessão."), "rota": ""},
        "favor_ademar": {"name": NOME_FAVOR_ADEMAR, "portrait": "images/characters/favor_ademar/portrait.png",
            "assistant_id": None, "desc": _("Frequentador do cineclube. Gosta da cidade de hoje tanto quanto de suas histórias."), "rota": ""},
        "favor_dora": {"name": NOME_FAVOR_DORA, "portrait": "images/characters/favor_dora/portrait.png",
            "assistant_id": None, "desc": _("Organiza o varal de arte. Cuida das obras e de quem chega para vê-las."), "rota": ""},
        "favor_iara": {"name": NOME_FAVOR_IARA, "portrait": "images/characters/favor_iara/portrait.png",
            "assistant_id": None, "desc": _("Fotógrafa do varal. Gosta de observar a luz mudando pela janela."), "rota": ""},
        "copa_tomas": {"name": NOME_COPA_TOMAS, "portrait": "images/characters/copa_tomas/a_aberto.png",
            "assistant_id": None, "desc": _("Organiza a Copa do Aterro e confere a reserva do campo."), "rota": ""},
        "copa_danilo": {"name": NOME_COPA_DANILO, "portrait": "images/characters/copa_danilo/a_escuta.png",
            "assistant_id": None, "desc": _("Confere os pedidos da Copa. Prefere resolver dúvidas antes do apito."), "rota": ""},
        "copa_renato": {"name": NOME_COPA_RENATO, "portrait": "images/characters/copa_renato/b_conversa.png",
            "assistant_id": None, "desc": _("Cuida dos avisos da Copa do Aterro. Gosta de contar o que acontece no campo."), "rota": ""},
    }
    AMIGOS_DATA.update(CONTATOS_CIDADE)
    # Alguns secundários só têm sprite. O recorte usa essa identidade real
    # e acompanha futuras revisões do asset, sem criar uma cópia no disco.
    for _info in CONTATOS_CIDADE.values():
        if not _info["portrait"].endswith("portrait.png"):
            _info["portrait_crop"] = (160, 0, 704, 704)
