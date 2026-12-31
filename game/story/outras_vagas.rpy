# outras_vagas.rpy
# -------------------------------
# A OUTRA VAGA, NA COZINHA (sábado à noite da semana 7)
# -------------------------------
# Rafa mostra o produto de uma empresa em que você não entrou. Tudo com dado inventado, sem convite
# para trocar de rota, sem ponto e sem mudar o final. Telas em scripts/mechanics/outras_vagas_telas.rpy.

# A última empresa que a pessoa abriu com Rafa: "startup", "saude" ou "corporativo". Vazia para quem não
# abriu nenhuma. O epílogo usa isto para escolher a vaga que mostra.
default vaga_explorada = ""
# Quem apagou o almoço repetido recebe o recado de Rafa no domingo.
default rafa_almoco_apagado = False

label cozinha_outra_vaga:
    if not momento_falta("outra_vaga"):
        return
    $ momento_marcar("outra_vaga")
    $ renpy.dynamic("ov_abrir", ov_vistas=[], game_hour=21, game_minute=10, cel_dia=(7, "sabado"))
    $ cam25_corta()
    scene bg cozinha_noite
    show npc_roommate neutral at planos_pessoa(1210, 1500, 0.92)
    with dissolve
    if current_route() == "startup":
        call cozinha_vagas_startup from _cozinha_vagas_startup
    else:
        call cozinha_granago_rafa from _cozinha_granago_rafa
    hide npc_roommate
    scene black
    with dissolve
    return

# ---------------- Saúde e Corporativo: o GranaGo no celular dele ----------------

label cozinha_granago_rafa:
    $ ov_abrir = False
    npc_roommate "Baixei aquele GranaGo, o beta. Semana passada meu almoço entrou duas vezes, pô."
    menu (tipo="conversa"):
        "Ele empurra o celular pela mesa, sem soltar."
        "\"Deixa eu ver esse almoço repetido.\"":
            $ ov_abrir = True
        "\"E a planilha, você abandonou?\"":
            npc_roommate "Abandonar? A planilha continua mandando. Hoje saiu atualização do app, e eu só quero ver se ele aprendeu."
            menu (tipo="conversa"):
                "O café dele esfria do lado da pia."
                "\"Então me empresta o celular.\"":
                    $ ov_abrir = True
                "\"Fica com a planilha, [NOME_NPC_ROOMMATE].\"":
                    npc_roommate "Fico. Se der errado, pelo menos o erro é meu. Mas aperta aí, vai. Você mexe com isso o dia inteiro."
                    menu (tipo="conversa"):
                        "O celular chega mais perto."
                        "\"Tá bom, me empresta.\"":
                            $ ov_abrir = True
                        "\"Hoje não. Termina o seu café.\"":
                            pass
        "Agora não":
            pass
    if not ov_abrir:
        npc_roommate "Justo. O app fica aqui, e o almoço duplicado também."
        return
    $ vaga_explorada = "startup"
    window hide
    call screen rafa_granago
    window auto
    $ rafa_almoco_apagado = rafa_almocos() == 1
    if rafa_viu_pergunta():
        $ cam25_corta()
        scene bg quarto_noite
        with dissolve
        "{i}Já no quarto, você abre o notebook para fechar a semana.{/i}"
        $ game_hour, game_minute = 22, 5
        window hide
        call screen rafa_linha_notebook
        window auto
    return

# Domingo de manhã. Só para quem apagou, e só se Rafa ainda não escreveu nesta semana.
label recado_rafa_almoco:
    if not rafa_almoco_apagado or papo_entregue("npc_roommate", "chega:rafa_almoco") or not recados_cabe(de="npc_roommate"):
        return
    $ renpy.dynamic(game_hour=7, game_minute=58, cel_dia=(7, "domingo"))
    $ cam25_corta()
    scene bg quarto_manha
    with dissolve
    call recado_chegando("rafa_almoco") from _recado_rafa_almoco
    scene black
    with dissolve
    return

# ---------------- Startup: o que dá para ver das outras duas ----------------

label cozinha_vagas_startup:
    $ ov_abrir = ""
    npc_roommate "Lembra das outras vagas que saíram no mesmo dia da sua? Fui atrás pra ver no que deram."
    menu (tipo="conversa"):
        "O notebook dele está aberto do lado do escorredor."
        "\"E o ByeByeFumo?\"":
            $ ov_abrir = "saude"
        "\"E o do Grupo Vértice?\"":
            npc_roommate "Esse é de uso interno. A gente não entra. Só achei uma notícia."
            menu (tipo="conversa"):
                "Ele já está com a página aberta."
                "\"Me mostra a notícia.\"":
                    $ ov_abrir = "corporativo"
                "\"Então abre o ByeByeFumo.\"":
                    $ ov_abrir = "saude"
                "Agora não":
                    pass
        "Agora não":
            pass
    if not ov_abrir:
        npc_roommate "De boa. Vou é lavar essa caneca."
        return

label cozinha_vagas_startup_ver:
    $ vaga_explorada = ov_abrir
    $ ov_vistas = ov_vistas + [ov_abrir]
    window hide
    if ov_abrir == "saude":
        call screen outra_vaga_byebyefumo
    else:
        call screen outra_vaga_compasso
    window auto
    npc_roommate "Engraçado ver de fora, né?"
    menu (tipo="conversa"):
        "Ele deixa o notebook virado para você."
        "\"Mostra a do Grupo Vértice também.\"" if "corporativo" not in ov_vistas:
            $ ov_abrir = "corporativo"
            jump cozinha_vagas_startup_ver
        "\"Abre o ByeByeFumo também.\"" if "saude" not in ov_vistas:
            $ ov_abrir = "saude"
            jump cozinha_vagas_startup_ver
        "\"Boa noite, [NOME_NPC_ROOMMATE].\"":
            npc_roommate "Boa noite. E apaga a luz do corredor!"
    return
