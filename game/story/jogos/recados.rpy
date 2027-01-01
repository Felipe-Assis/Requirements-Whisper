# recados.rpy
# As mensagens sobre os joguinhos que chegam em casa, no fim da semana, no máximo uma por semana.
# Contam no limite de recados da semana (data/recados_semanais.rpy); sem lugar, a conversa não acontece.

image saude_npc_ivo portrait = "images/characters/saude_npc_ivo/portrait.png"
image st_npc_joana portrait = "images/characters/st_npc_joana/portrait.png"

# manha: True só as que chegam cedo, que vêm antes do resto do dia; False só as da noite; None, a que houver.
label jogos_fim_de_semana(semana, manha=None):
    if semana == 6 and not manha:
        # Virada para a semana 7: o Léo joga de novo, conte Rafa ou não.
        $ jogos_fixar_revanche()
    $ renpy.dynamic("jogos_recado", "jogos_relogio", "papo_sem_hora")
    $ jogos_recado = jogos_recado_da_semana(semana, manha)
    if not jogos_recado:
        return
    # O dia e a hora valem só aqui. Seu Ivo e Joana escrevem cedo, sem a história dizer a hora: no Papo, ficam sem ela.
    if jogos_recado in ("jogos_recado_ivo", "jogos_recado_joana"):
        $ cena_dia(cozinha_manha_seguinte() if semana == 7 else "sabado")
        $ cena_hora(8, 30)
        $ papo_sem_hora = True
    $ jogos_relogio = show_clock
    $ show_clock = False
    $ cam25_corta()
    call expression jogos_recado from _jogos_recado_cena
    scene black
    with fade
    $ show_clock = jogos_relogio
    return

label jogos_papo_davi:
    $ cena_dia("domingo")
    $ cena_hora(*domingo_a_noite(21, 0))
    $ jogos_conversas.add("davi")
    scene bg quarto_noite
    with fade
    "{i}Domingo à noite. O celular vibra em cima da mesa.{/i}"
    call mensagem_recebida_entrada("st_mobile") from _jogos_davi_mensagem
    show st_mobile portrait at retrato_remoto
    with dissolve
    st_mobile "(mensagem) fala! abri o joguinho da louça agora, primeira vez na semana"
    $ papo_guardar("st_mobile", "chega:jogos_davi")
    st_mobile "(mensagem) sabia q brilha quando a tampa acha o pote? fiquei olhando o brilho e caiu tudo kkk"
    $ papo_guardar("st_mobile", "jogos_davi:2")
    menu (tipo="conversa"):
        "Brilho, é?":
            $ papo_responder("st_mobile", "jogos_davi:eu", _("Brilho, é?"))
            st_mobile "(mensagem) é q eu desenhei um pão de queijo dourado pra gente. com brilho. ficou pra depois da 1.0"
            $ papo_guardar("st_mobile", "jogos_davi:3")
            st_mobile "(mensagem) tá guardado. ninguém mexe naquela pasta"
            $ papo_guardar("st_mobile", "jogos_davi:4")
        "Quanto você fez?":
            $ papo_responder("st_mobile", "jogos_davi:eu", _("Quanto você fez?"))
            st_mobile "(mensagem) nessa? 140. até o Tijolo joga melhor, e ele é o celular mais velho da mesa"
            $ papo_guardar("st_mobile", "jogos_davi:3")
    st_mobile "(mensagem) vou jogar mais uma, só pra não dormir com 140"
    $ papo_guardar("st_mobile", "jogos_davi:5")
    hide st_mobile
    return

# Quem encontrou Seu Ivo na semana 4 recebe o assunto por mensagem, em vez da conversa no banco.
label jogos_recado_ivo:
    $ jogos_conversas.add("ivo")
    scene bg quarto_manha
    with fade
    "{i}De manhã, antes de você levantar, o celular vibra.{/i}"
    call mensagem_recebida_entrada("saude_npc_ivo") from _jogos_ivo_mensagem
    show saude_npc_ivo portrait at retrato_remoto
    with dissolve
    saude_npc_ivo "(mensagem) Bom dia. Baixei um jogo de pombo. Pus o nome da árvore, SOMBRA BOA."
    $ papo_guardar("saude_npc_ivo", "chega:jogos_ivo")
    menu (tipo="conversa"):
        "Então era o senhor no primeiro lugar!" if "pombo" in jogos_tem and not jogos_passou_do_ivo():
            $ papo_responder("saude_npc_ivo", "jogos_ivo:eu", _("Então era o senhor no primeiro lugar!"))
            saude_npc_ivo "(mensagem) Era. Ninguém perguntou, eu também não falei."
        "O senhor não gosta de pombo?":
            $ papo_responder("saude_npc_ivo", "jogos_ivo:eu", _("O senhor não gosta de pombo?"))
            saude_npc_ivo "(mensagem) Gosto. Com os da praça eu me dou bem. É só no telefone que a gente briga."
        "Bom nome, Seu Ivo. A árvore merece mesmo":
            $ papo_responder("saude_npc_ivo", "jogos_ivo:eu", _("Bom nome, Seu Ivo. A árvore merece mesmo"))
            if jogos_passou_do_ivo():
                saude_npc_ivo "(mensagem) Merece. Ela não joga, mas aparece na lista."
            else:
                saude_npc_ivo "(mensagem) Merece. Ela não joga, mas aparece em primeiro."
    $ papo_guardar("saude_npc_ivo", "jogos_ivo:2")
    $ jogos_segredo = True
    hide saude_npc_ivo
    return

label jogos_recado_joana:
    $ jogos_conversas.add("joana")
    scene bg quarto_manha
    with fade
    "{i}De manhã, antes de você levantar, o celular vibra.{/i}"
    call mensagem_recebida_entrada("st_npc_joana") from _jogos_joana_mensagem
    show st_npc_joana portrait at retrato_remoto
    with dissolve
    st_npc_joana "(mensagem) me contaram que tem gente procurando truque no jogo do pombo"
    $ papo_guardar("st_npc_joana", "chega:jogos_joana")
    menu (tipo="conversa"):
        "NO DOBRO é você?" if "pombo" in jogos_tem:
            $ papo_responder("st_npc_joana", "jogos_joana:eu", _("NO DOBRO é você?"))
            st_npc_joana "(mensagem) quem mais ia ouvir pombo no dobro da velocidade?"
        "Que jogo é esse?" if "pombo" not in jogos_tem:
            $ papo_responder("st_npc_joana", "jogos_joana:eu", _("Que jogo é esse?"))
            st_npc_joana "(mensagem) um de espantar pombo do pão. eu jogo de ouvido, com a voz acelerada. meu nome lá é NO DOBRO"
        "E tem truque?":
            $ papo_responder("st_npc_joana", "jogos_joana:eu", _("E tem truque?"))
            st_npc_joana "(mensagem) nenhum. eu jogo de ouvido, com a voz no dobro. está até no meu apelido, NO DOBRO"
    $ papo_guardar("st_npc_joana", "jogos_joana:2")
    $ jogos_segredo = True
    hide st_npc_joana
    return
