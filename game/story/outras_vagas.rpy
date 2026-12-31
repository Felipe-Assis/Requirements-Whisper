# outras_vagas.rpy
# -------------------------------
# A OUTRA VAGA, NA COZINHA (sábado à noite da semana 7; sexta, se o sábado à noite for de Joice)
# -------------------------------
# Rafa mostra o produto de uma empresa em que você não entrou. Tudo com dado inventado, sem convite
# para trocar de rota, sem ponto e sem mudar o final. Telas em scripts/mechanics/outras_vagas_telas.rpy.

# A última empresa aberta fica em epi_vaga_explorada, que o convite do epílogo lê (epilogo_vivo.rpy).
# Quem apagou o almoço repetido recebe o recado de Rafa na manhã seguinte.
default rafa_almoco_apagado = False

init python:
    def cozinha_dia():
        """A véspera do encontro. Quem já namora recebe o apoio dela no sábado à noite."""
        marcado = store.encontro_marcado
        return "sexta" if (marcado["hora"].startswith("sabado") if marcado else namorando()) else "sabado"

    def cozinha_manha_seguinte():
        return "sabado" if cozinha_dia() == "sexta" else "domingo"

label cozinha_da_semana:
    $ renpy.dynamic(show_clock=False)
    call cozinha_outra_vaga from _cozinha_semana_vaga
    call recado_rafa_almoco from _cozinha_semana_recado
    return

label cozinha_outra_vaga:
    if not momento_falta("outra_vaga"):
        return
    $ momento_marcar("outra_vaga")
    $ renpy.dynamic("ov_abrir", ov_vistas=[], game_hour=21, game_minute=10)
    $ cena_dia(cozinha_dia())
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
    npc_roommate "Lembra daquele GranaGo que eu baixei? Semana passada ele contou meu almoço duas vezes, pô. Olha o que já dá pra fazer nessa demonstração."
    menu (tipo="conversa"):
        "Ele empurra o celular pela mesa, sem soltar."
        "\"Deixa eu ver esse almoço repetido.\"":
            $ ov_abrir = True
        "\"E a planilha, você abandonou?\"":
            npc_roommate "Abandonar? A planilha continua mandando. Me mandaram esse link hoje e eu só quero ver se o GranaGo aprendeu a fazer a conta."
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
    $ epi_vaga_explorada = "startup"
    window hide
    call screen rafa_granago
    window auto
    $ rafa_almoco_apagado = rafa_almocos() == 1
    $ ov_vistas = ["pergunta" if rafa_viu_pergunta() else "app"]
    jump vaga_linha_no_quarto

# Nas três rotas: o que você viu ao lado do seu projeto. Guardar é escolha.
label vaga_linha_no_quarto:
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    "{i}Já no quarto, você abre o notebook para fechar a semana.{/i}"
    $ game_hour, game_minute = 22, 5
    window hide
    call screen rafa_linha_notebook(ov_vistas)
    window auto
    return

# Na manhã seguinte. Só para quem apagou, e só se Rafa ainda não escreveu nesta semana.
label recado_rafa_almoco:
    if not rafa_almoco_apagado or papo_entregue("npc_roommate", "chega:rafa_almoco") or not recados_cabe(de="npc_roommate"):
        return
    $ renpy.dynamic(game_hour=7, game_minute=58)
    $ cena_dia(cozinha_manha_seguinte())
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
    $ epi_vaga_explorada = ov_abrir
    $ ov_vistas = ov_vistas + [ov_abrir]
    $ vaga_tela = {}
    window hide
    if ov_abrir == "saude":
        call screen outra_vaga_byebyefumo
    else:
        call screen outra_vaga_compasso
    window auto
    if ov_abrir == "saude":
        npc_roommate "Se eu fosse a médica, a primeira coisa que eu ia perguntar era se podia fechar isso aí pra ir almoçar."
    else:
        npc_roommate "Esse sistema é de 2008, pô. Imagina a quantidade de gente que usa isso todo dia."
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
    jump vaga_linha_no_quarto
