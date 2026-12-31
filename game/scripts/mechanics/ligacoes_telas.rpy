# O aparelho tocando e a faixa de quem está na linha. A lista fica em Contatos (contacts_screen.rpy).

init python:
    def ligacao_foto(lid, lado):
        """A foto do contato; número que não está na agenda não tem foto."""
        cid = LIGACOES[lid]["cid"]
        if LIGACOES[lid].get("nome") or cid not in AMIGOS_DATA:
            return Fixed(rw_placa_redonda("#dfe5ec", lado),
                         rw_icone("pessoa", "#3b4a5c", int(lado * .56), align=(.5, .5)), xysize=(lado, lado))
        return contato_redondo(cid, lado)

    def ligacao_papel():
        return AlphaMask(Fixed(Solid("#22414b"), Solid(cel_cor(), ysize=50), xysize=(612, 1008)), "gui/celular/mascara.png")

transform ligacao_treme:
    xoffset 0
    linear 0.05 xoffset -6
    linear 0.05 xoffset 6
    linear 0.05 xoffset -4
    linear 0.05 xoffset 4
    linear 0.05 xoffset 0
    1.4
    repeat 3

transform ligacao_onda(t):
    yzoom 1.0
    block:
        ease t yzoom 0.4
        ease t yzoom 1.0
        repeat

style ligacao_botao is button:
    background None
    hover_background cel_vidro("#0c0f1a", "#ffffff", .7)
    padding (10, 14)
    xsize 240

style ligacao_botao_text is cel_texto:
    xalign 0.5
    text_align 0.5

# Sem contagem de tempo: toca até a pessoa escolher.
screen ligacao_tocando(lid):
    modal True
    zorder 130
    $ maior = texto_maior_ativo()
    use celular_corpo(papel=ligacao_papel()):
        text ligacao_hora(lid) style "cel_texto" size 21 bold True pos (34, 14)
        vbox:
            xalign 0.5
            ypos 200
            spacing 16
            fixed:
                xysize (240, 240)
                xalign 0.5
                if hud_movimento():
                    add ligacao_foto(lid, 240) at ligacao_treme
                else:
                    add ligacao_foto(lid, 240)
            null height 6
            text ligacao_nome(lid) style "cel_texto" size (52 if maior else 46) bold True xalign 0.5 text_align 0.5 xmaximum 560 id "ligacao_nome" substitute False
            text _("chamando") style "cel_texto" size (32 if maior else 26) xalign 0.5
        hbox:
            xalign 0.5
            ypos 690
            spacing 40
            for wid, nome, cor, giro, valor in (("ligacao_nao", _("Agora não"), "#a3262f", 135, False), ("ligacao_atender", _("Atender"), "#1f7a44", 0, True)):
                button:
                    style "ligacao_botao"
                    id wid
                    alt nome
                    action Return(valor)
                    vbox:
                        xalign 0.5
                        spacing 12
                        fixed:
                            xysize (128, 128)
                            xalign 0.5
                            add rw_placa_redonda(cor, 128)
                            add rw_icone("fone", "#ffffff", 62, rotate=giro) align (0.5, 0.5)
                        text nome style "ligacao_botao_text" size (32 if maior else 26)
    if LIGACOES[lid].get("texto"):
        frame:
            style "empty"
            background Solid("#101c24f2")
            pos (60, 400)
            xsize 560
            padding (28, 24)
            vbox:
                spacing 8
                text ligacao_dia(lid).capitalize() style "cel_texto" size (30 if maior else 25) color "#ffd36b" bold True substitute False
                text __(LIGACOES[lid].get("texto_depois" if lid in ligacoes_mudaram else "texto") or LIGACOES[lid]["texto"]) style "cel_texto" size (34 if maior else 28) id "ligacao_texto" substitute False

# A etiqueta é a do aviso antigo: a câmera fecha e as mensagens não apitam durante qualquer ligação.
screen ligacao_faixa(lid, ligando=False, caiu=False):
    tag chamada_recebida_aviso
    zorder 140
    $ titulo = __("A ligação caiu") if caiu else (__("Ligando para {nome}") if ligando else __("Em ligação com {nome}")).format(nome=ligacao_nome(lid))
    $ sub = ligacao_nome(lid) if caiu else __("Chamando…") if ligando else __(LIGACOES[lid].get("sub") or _("Viva-voz desligado"))
    frame:
        style "empty"
        xalign 0.5
        ypos 22
        background rw_placa("#6d1f27" if caiu else "#14222c", "#ffffff40")
        padding (26, 12)
        hbox:
            spacing 18
            if LIGACOES[lid].get("rosto"):
                add ligacao_foto(lid, 68) yalign 0.5
            if caiu:
                add rw_icone("sem_sinal", "#ffffff", 44) yalign 0.5
            else:
                hbox:
                    yalign 0.5
                    spacing 4
                    for i, alto in enumerate((14, 28, 40, 22, 34, 44, 26, 38, 18, 30, 12)):
                        fixed:
                            xysize (5, 46)
                            if hud_movimento() and not ligando:
                                add Solid("#9fe0b4", xysize=(5, alto)) at Transform(yanchor=0.5, ypos=0.5), ligacao_onda(0.35 + i % 4 * .11)
                            else:
                                add Solid("#9fe0b4", xysize=(5, alto)) yalign 0.5
            vbox:
                yalign 0.5
                text titulo style "cel_texto" size hud_tam(27) id "ligacao_faixa_nome" substitute False
                text sub style "cel_texto" size hud_tam(21) color "#d5dde3" substitute False
