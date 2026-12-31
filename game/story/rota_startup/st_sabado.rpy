# J03: sábado da semana 4, 15h, dois convites no mesmo horário. A cena escolhida é a do favor, inteira; a
# outra acontece sem você e a pessoa conta no domingo. Só entra quando as duas visitas ainda estão abertas:
# com um convite só, vale o caminho de sempre, pelo mapa.
default st_sabado = None

init python:
    ST_SABADO = {
        "danilo": dict(alvo="copa_aterro:combinar", titulo=_("Danilo · Copa do Aterro"), lugar=_("Aterro do Flamengo"),
                       texto=_("Acertar a página de inscrição com o Tomás e o Renato."),
                       sem=_("Se você não for: os três acertam sem você, e o Danilo conta depois."),
                       foi=_("Acertou a página da copa com Danilo, Tomás e Renato."), saiu=_("Passou no Aterro e saiu antes de a página ficar pronta."),
                       contou=_("A página ficou pronta com o botão “Enviar pedido”.")),
        "guto": dict(alvo="jantar:preparar", titulo=_("Guto · Cozinha da República"), lugar=_("República, térreo"),
                     texto=_("Cozinhar com a Lia. O Guto jura que é coisa pequena."),
                     sem=_("Se você não for: a Lia ajuda, e o Guto conta depois."),
                     foi=_("Cozinhou com Guto, Lia e {nome}."), saiu=_("Passou na cozinha e saiu antes de o jantar ficar pronto."),
                     contou=_("O jantar saiu para sete. A Lia salvou o arroz.")),
    }

    # O som do áudio que o Rafa encaminha. Hoje são risadas que o jogo já tem; a gravação da cena entra no lugar.
    ST_SABADO_SOM = {"guto": "audio/local/sfx/group_laugh_soft.wav", "danilo": "audio/local/voice/copa_danilo/risada_aberta.wav"}

    def st_sabado_pode():
        # O encontro de sábado cabe depois da visita; o de domingo tomaria a tarde em que o Danilo conta.
        if st_sabado or (encontro_marcado and encontro_marcado["hora"].startswith("domingo")):
            return False
        return all(_favor_etapa_regra(favor_alvo(d["alvo"]), 4) is None for d in ST_SABADO.values())

    def st_sabado_marcar(escolha):
        store.st_sabado = dict(escolha=escolha, ficou=False, contou=())

    def st_sabado_faltou():
        """Quem ficou sem você: um, ou os dois para quem ficou em casa."""
        return [q for q in ("guto", "danilo") if q != st_sabado["escolha"]]

    def st_sabado_contou(quem):
        store.st_sabado = dict(st_sabado, contou=st_sabado["contou"] + (quem,))

    def st_sabado_copa_sem_voce():
        """Só depois do sim no domingo: a página já está combinada e a conferência da semana 5 fica aberta."""
        favor_iniciar("copa_aterro")
        copa_alterar("politica", "ordem_completos")
        copa_alterar("botao", "Enviar pedido")
        copa_ajuda("Danilo · redação")
        favor_entregar("copa_aterro", "copa_casos")
        favor_retornar("copa_aterro", "combinar")
        rw_app_apresentar("combinar_copa", "startup", 4)

    def st_sabado_documentos():
        if not st_sabado:
            return []
        partes = []
        if st_sabado["escolha"] in ST_SABADO:
            partes.append(__("Você foi") + "\n" + __(ST_SABADO[st_sabado["escolha"]]["foi" if st_sabado["ficou"] else "saiu"]).format(nome=NOME_NPC_ROOMMATE))
        else:
            partes.append(__("Você ficou em casa") + "\n" + __("E descansou."))
        nomes = {"guto": NOME_FAVOR_GUTO, "danilo": NOME_COPA_DANILO}
        for quem in st_sabado["contou"]:
            partes.append(__("{nome} contou").format(nome=__(nomes[quem])) + "\n" + __(ST_SABADO[quem]["contou"]))
        return [{"id": "st_doc_sabado", "titulo": _("Sábado da semana 4"), "origem": _("Aterro e República, 15h"),
                 "estado": _("O que você viveu e o que te contaram"), "corpo": "\n\n".join(partes)}]

    ST_DOCUMENTOS.append(st_sabado_documentos)


label st_sabado_semana4:
    if not st_sabado_pode():
        return
    $ renpy.dynamic("rw_audio_activity", "_st_escolha", "im_semana_atual", "_st_visita", "_st_cena")
    $ im_semana_atual = 4
    $ set_available("all")
    call encontro_da_sexta(tintas=False) from _st_sabado_sexta
    $ cam25_corta()
    $ set_time(11, 30)
    call im_indicador_dia("sabado", 4) from _st_sabado_dia
    play music music_home_dreamy fadein 1.0
    scene bg quarto_manha
    show npc_roommate retorno at sa_lugar(right_zoom)
    with (fade if im_animacoes_ligadas() else None)
    "{i}Sábado, onze e meia. [NOME_NPC_ROOMMATE] bate na porta aberta, de café na mão, com dois recados.{/i}"
    npc_roommate "O Guto e a Lia, que usam a nossa cozinha, vão fazer uma comida às três. Ele perguntou se você ajuda."
    npc_roommate "E deixaram um papel na portaria. É de um tal de Danilo, da copa do Aterro. Tão procurando quem ajude com uma página. Às três também."
    $ rw_audio_activity = True
    window hide
    call screen st_sabado_escolher
    $ _st_escolha = _return
    window auto
    $ rw_audio_activity = False
    $ st_sabado_marcar(_st_escolha)
    if _st_escolha == "danilo":
        npc_roommate "Vai lá. Eu fico de olho nas panelas. De longe."
    elif _st_escolha == "guto":
        npc_roommate "Boa. Eu ponho o papel do Danilo de volta no mural, alguém pega."
    else:
        npc_roommate "Tá certo. Sábado também serve pra isso."
        $ energia_ganhar(1, _("descansou no sábado"))
    hide npc_roommate
    with dissolve

    if _st_escolha in ST_SABADO:
        call st_sabado_visita(favor_alvo(ST_SABADO[_st_escolha]["alvo"])) from _st_sabado_visita

    # O outro lado, no mesmo horário.
    if not renpy.is_skipping():
        if "guto" in st_sabado_faltou():
            call st_sabado_corte_cozinha from _st_sabado_corte_cozinha
        if "danilo" in st_sabado_faltou():
            call st_sabado_corte_aterro from _st_sabado_corte_aterro

    # Sem lugar na conta de mensagens da semana, ou na noite com Joice, quem esperou conta no domingo.
    if recados_cabe("sabado", de="npc_roommate") and not encontro_marcado:
        call st_sabado_foto from _st_sabado_foto
    call encontro_do_fim_de_semana(4, sexta=False) from _st_sabado_encontro
    call st_sabado_domingo from _st_sabado_domingo
    scene black
    with dissolve
    return


# A cena é a mesma que o mapa abre. Quem escolheu ir já aceitou: o convite não se repete.
label st_sabado_visita(alvo):
    $ renpy.dynamic("_st_info", "_st_foi")
    $ _st_info = favor_etapa_info(alvo)
    $ set_time(15, 0)
    $ favor_iniciar(alvo["favor"])
    $ localidades_conteudo_limpar()
    scene expression "bg " + favor_sala_bg(_st_info["poi"], 4) as bg
    with (fade if im_animacoes_ligadas() else None)
    call expression alvo["label"] pass (etapa=alvo["arg"]) from _st_sabado_favor
    $ _st_foi = _return
    $ localidades_conteudo_limpar()
    $ favor_cena_limpar()
    if _st_foi is True:
        $ favor_retornar(alvo["favor"], alvo["etapa"])
        $ st_sabado = dict(st_sabado, ficou=True)
        if _st_info["energia"] < 0:
            $ energia_gastar(-_st_info["energia"], _st_info["titulo"])
    $ set_available("all")
    return


label st_sabado_corte_cozinha:
    $ cam25_corta()
    $ set_time(15, 40)
    scene bg favor_republica_cozinha
    show favor_guto explicando at jantar_guto(0)
    show favor_lia reacao at jantar_lia_fogao
    show screen st_enquanto_isso(_("Enquanto isso, na República"))
    with corte_de_plano
    $ cam25_foco(0.40, 0.36, 1.10, t=3.0)
    favor_lia "Guto, isso aí não é arroz. É cimento."
    favor_guto "É arroz de personalidade! Passa a água."
    hide screen st_enquanto_isso
    $ favor_cena_limpar()
    return

label st_sabado_corte_aterro:
    $ cam25_corta()
    $ set_time(15, 40)
    $ g2_corte("copa_mesa")
    show copa_renato a_sentado at planos_pessoa(320, 850, 0.36)
    show copa_danilo a_papel at planos_pessoa(1525, 1085, 0.61)
    show screen st_enquanto_isso(_("Enquanto isso, no Aterro"))
    with corte_de_plano
    $ cam25_foco(0.72, 0.36, 1.08, t=3.0)
    copa_danilo "Ficou ‘Enviar pedido’. Pô, se o botão disser que tem vaga e aí não tiver, vão achar que é caô!"
    copa_renato "E eu nunca mais copio a mesma resposta dezoito vezes!"
    hide screen st_enquanto_isso
    $ favor_cena_limpar()
    return


# À noite, o outro lado chega pelo celular. Abrir é opcional; no domingo a pessoa conta de qualquer jeito.
label st_sabado_foto:
    $ cam25_corta()
    $ localidades_conteudo_limpar()
    $ set_time(20, 30)
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)
    # Uma conversa só do Rafa, mesmo quando ele manda as duas fotos.
    if "guto" in st_sabado_faltou():
        $ conversa_entregar("npc_roommate", "chega:st_sabado", "npc_roommate", __("saiu torta pq eu tava segurando a panela com a outra mão 😂 Sobrou arroz e tem um prato com o seu nome"), foto="images/startup/sabado_jantar.webp")
        $ conversa_entregar("npc_roommate", "st_sabado:audio", "npc_roommate", __("Áudio: a cozinha inteira rindo."), audio=ST_SABADO_SOM["guto"])
    if "danilo" in st_sabado_faltou():
        $ conversa_entregar("npc_roommate", "st_sabado:danilo" if "guto" in st_sabado_faltou() else "chega:st_sabado", "npc_roommate", __("o Danilo passou aqui atrás do papel dele e me mandou essa. Cortou o amigo no meio, mas diz que a página ficou pronta"), foto="images/startup/sabado_copa.webp")
        $ conversa_entregar("npc_roommate", "st_sabado:audio2", "npc_roommate", __("Áudio: o Danilo rindo da própria foto."), audio=ST_SABADO_SOM["danilo"])
    call mensagem_recebida_entrada("npc_roommate") from _st_sabado_mensagem
    "{i}O celular vibra na cama. É o [NOME_NPC_ROOMMATE], com foto.{/i}"
    menu (tipo="vida"):
        "Abrir a foto.":
            $ conversa_ler("npc_roommate")
            window hide
            call screen st_sabado_papo
            window auto
        "Ver depois.":
            "{i}A mensagem fica no Papo, com a foto do lado de fora.{/i}"
    return

label st_sabado_domingo:
    $ cena_dia("domingo")
    $ set_time(10, 20)
    if "guto" in st_sabado_faltou():
        scene bg favor_republica_cozinha
        show favor_guto neutral at jantar_guto(30)
        with (fade if im_animacoes_ligadas() else None)
        $ cam25_foco(0.55, 0.34, 1.08, t=2.4)
        "{i}Domingo de manhã. Guto está na cozinha, com uma panela de molho desde ontem.{/i}"
        favor_guto "Você é do quarto do lado do [NOME_NPC_ROOMMATE], né? A Lia salvou o arroz ontem. Eu guardei um prato pra você, com o seu nome e tudo."
        call convivencia_trocar_contato("favor_guto") from _st_sabado_contato_guto
        menu (tipo="vida"):
            "Que bom! Me conta como foi.":
                favor_guto "Eram pra ser três pessoas. Foram sete. Eu só convidei quatro, não sei explicar a conta."
            "Na próxima eu fico com as panelas.":
                favor_guto "Fechado! Na próxima eu fico só com o convite. Que é onde mora o perigo."
        $ st_sabado_contou("guto")
        hide favor_guto
        with dissolve
    if "danilo" in st_sabado_faltou():
        $ time_at_least(14, 0)
        $ cam25_corta()
        scene expression "bg " + favor_sala_bg("favor_aterro", 4) as bg
        show copa_danilo a_papel at planos_pessoa(1310, 1105, 0.62)
        with (fade if im_animacoes_ligadas() else None)
        "{i}À tarde, a chuva empurra você para o abrigo do Aterro. Um rapaz de prancheta acena. É o Danilo, o do papel.{/i}"
        copa_danilo "Tu mora com o [NOME_NPC_ROOMMATE], né? Ele falou de tu. Ontem a página ficou pronta! Falta conferir com calma, e isso eu guardei pra semana que vem."
        call convivencia_trocar_contato("copa_danilo") from _st_sabado_contato_danilo
        menu (tipo="vida"):
            "Quero. Me mostra como ficou.":
                $ st_sabado_copa_sem_voce()
                copa_danilo "Aí, ó: ‘Enviar pedido’. Do lado, ‘recebido ainda não é confirmado’. Semana que vem a gente tenta quebrar ela juntos."
            "Conta comigo na semana que vem.":
                $ st_sabado_copa_sem_voce()
                copa_danilo "Fechou! Leva água, que o Tomás esquece."
            "Não sei se vou conseguir.":
                copa_danilo "Tranquilo. A gente confere do mesmo jeito, e a mesa continua ali."
        $ st_sabado_contou("danilo")
        hide copa_danilo
        with dissolve
    return


screen st_enquanto_isso(texto):
    zorder 60
    frame:
        pos (60, 18)
        background Solid("#101820e6")
        padding (28, 14)
        text texto style "nb_texto" size (36 if texto_maior_ativo() else 30)

screen st_sabado_papo():
    modal True
    zorder 100
    use st_conversa_ao_lado("npc_roommate", conversa_mensagens("npc_roommate"), _("Guardar"), True, "st_sabado")
    textbutton _("Guardar o celular") style "painel_botao" text_size (32 if texto_maior_ativo() else 27) pos (900, 960) id "st_sabado_guardar" default_focus True action Return(True)

screen st_sabado_escolher():
    modal True
    zorder 100
    default marca = None
    $ tam = 34 if texto_maior_ativo() else 28
    add Solid("#080b1299")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1600, 880)
        text _("Agenda · sábado da semana 4") style "nb_titulo"
        text _("Os dois começam às 15h. Só dá para ir a um. O outro acontece sem você.") style "nb_texto" size tam ypos 66
        hbox:
            ypos 150
            spacing 32
            for i, (quem, d) in enumerate(ST_SABADO.items()):
                button:
                    style "doc_botao"
                    xysize (736, 480)
                    padding (34, 28)
                    id "st_sabado_" + quem
                    default_focus (i == 0)
                    selected (marca == quem)
                    action SetScreenVariable("marca", quem)
                    alt "{}. {}. {}. {}".format(__(d["titulo"]), __(d["lugar"]), __(d["texto"]), __(d["sem"]))
                    vbox:
                        spacing 18
                        text (("✓ " if marca == quem else "") + __(d["titulo"])) style "doc_botao_text" size (tam + 8) bold True
                        text __(d["lugar"]) + " · 15h" style "doc_botao_text" size tam
                        text d["texto"] style "doc_botao_text" size tam
                        null height 12
                        text d["sem"] style "doc_botao_text" size tam
        hbox:
            yalign 1.0
            spacing 24
            textbutton _("Ficar em casa e descansar") style "nb_botao" text_size tam id "st_sabado_casa" action Return("casa")
            textbutton (_("Marque um dos dois") if not marca else _("Ir ao Aterro com o Danilo") if marca == "danilo" else _("Cozinhar com o Guto")) style "nb_botao" text_size tam id "st_sabado_ir" sensitive bool(marca) action Return(marca)
