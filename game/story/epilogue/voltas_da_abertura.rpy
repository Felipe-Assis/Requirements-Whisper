# voltas_da_abertura.rpy
# -------------------------------
# O que a manhã de janeiro deixou: a folha da candidatura e o papel da louça
# -------------------------------
# Save sem motivo ou sem o papel da semana 2 passa direto, sem frase vazia.

screen folha_candidatura(rota):
    zorder -1
    $ base = 1080 - altura_caixa_fala(texto_maior_ativo()) - 42
    $ motivo = motivo_dados()
    $ t = 34 if texto_maior_ativo() else 30
    fixed:
        at (papel_chega if im_animacoes_ligadas() else papel_parado)
        xysize (820, 660)
        # Do lado livre: na Startup, a mentora fica à esquerda.
        xpos (1480 if rota == "startup" else 480) xanchor 0.5
        ypos (base // 2 + 14) yanchor 0.5
        add "images/abertura/ficha.webp" zoom 1.0
        vbox:
            pos (78, 66)
            xsize 664
            spacing 12
            text _("Candidatura a estágio") style "nb_documento_titulo"
            text player_name style "papel_texto" size (t + 6) bold True substitute False id "folha_nome"
            text __(portal_vaga(rota)["titulo"]) style "nb_documento_meta" size t
            null height 8
            text _("Por que você quer este estágio?") style "papel_texto" size t bold True
            text __(motivo[2]) style "papel_texto" size (t + 4) id "folha_motivo"

label folha_da_candidatura(rota):
    if not motivo_dados():
        return
    $ rw_audio_sfx("paper_handle")
    show screen folha_candidatura(rota)
    with dissolve
    "{i}Ela tira uma folha da pasta e entrega para você. É a sua candidatura, de janeiro.{/i}"
    call finais_fala(rota, finais_txt(motivo_dados()[4])) from _folha_fala
    hide screen folha_candidatura
    with dissolve
    return

init python:
    def cozinha_no_epilogo_hora():
        """A cozinha é de noite, antes do quarto das 21h30. Se a rota acabou depois disso,
        o relógio sai da tela, para a mesma noite não voltar no tempo."""
        if (store.game_hour, store.game_minute) > (21, 30):
            store.show_clock = False
        else:
            time_at_least(20, 40)

label papel_no_epilogo:
    if papel_louca is None:
        return
    # A ligação é dele: a conversa espera.
    if "numero" in momentos_vistos:
        "{i}Você espera ele desligar.{/i}"
    show screen geladeira_papeis(("nova",))
    with dissolve
    if papel_louca == "rafa":
        "{i}O papel da geladeira é novo. O nome dele está lá, à caneta, bem grande. O QR code ficou pequeno, só para trocar o dia.{/i}"
        npc_roommate "Hoje sou eu. Li daqui, ó, com a mão molhada."
    elif papel_louca == "inicial":
        "{i}O papel da geladeira é novo. A sua inicial está lá, à caneta, bem grande. O QR code ficou pequeno, só para trocar o dia.{/i}"
        npc_roommate "Hoje é você. Li daqui, ó, com a mão molhada."
    else:
        "{i}O papel da geladeira é novo, e o lugar do nome está em branco, com uma caneta do lado. O QR code ficou pequeno, só para trocar o dia.{/i}"
        npc_roommate "Quem chega primeiro na pia escreve. Hoje a gente empatou."
    show screen geladeira_papeis(("contas_pagas",))
    with dissolve
    "{i}Do lado, na planilha das contas, março não tem mais ponto de interrogação. Está escrito “separado”.{/i}"
    hide screen geladeira_papeis
    $ geladeira_solta()
    scene black
    with dissolve
    return
