# H11: a ficha de teste que cai com a rede e volta com a última resposta cortada.
# (campo, resposta inteira, como ela volta do rascunho)
define SA_FICHA_LINHAS = (
    (_("Cigarros por dia"), _("20, já foi mais"), _("20, já")),
    (_("Tentativas de parar"), _("2, a maior durou três meses"), _("2, a maior dur")),
    (_("Por que voltou"), _("Numa festa, um amigo ofereceu"), _("Numa festa, um am")),
    (_("Pior hora do dia"), _("Depois do café da manhã"), _("Depois do ca")),
)

# César na cadeira do paciente: a base da figura passa do fim da tela.
transform saude_paciente_lugar:
    xanchor 0.0 xpos -70
    yanchor 0.0 ypos 175
    zoom 1.16

# situacao: "salvo", "fora" (sem rede), "volta" (última cortada) ou "completa".
screen saude_ficha_quadro(respostas, situacao="salvo"):
    $ tam = 30 if texto_maior_ativo() else 26
    $ hora = "14:59" if situacao == "completa" else "14:%d" % (50 + respostas)
    frame:
        background rw_placa("#f3f6fa", "#8fa3c2")
        padding (4, 4)
        # Com Texto maior, a caixa de fala sobe: a ficha e os botões precisam caber acima dela.
        pos (540, 60 if texto_maior_ativo() else 100)
        xsize 760
        vbox:
            fixed:
                fit_first True
                use produto_assinatura("saude", _("Consulta, paciente de teste 07"), tam)
                frame:
                    background Solid("#ffffff")
                    padding (12, 6)
                    align (0.98, 0.5)
                    text _("FICHA DE TESTE") style "byebyefumo_texto" size (tam - 6) bold True
            vbox:
                xoffset 18
                spacing 7
                null height 5
                for i, (campo, inteira, cortada) in enumerate(SA_FICHA_LINHAS):
                    $ voltou_cortada = situacao == "volta" and i == respostas - 1
                    $ valor = "" if i >= respostas else cortada if voltou_cortada else inteira
                    hbox:
                        spacing 12
                        text campo style "byebyefumo_texto" size (tam - 2) min_width 270 xmaximum 270 yalign 0.5 color ("#5d6b7c" if situacao == "fora" else "#203044")
                        frame:
                            background (pal_caixa("#fff3cd", "#b45309", 4) if voltou_cortada else pal_caixa("#eceff3" if situacao == "fora" else "#ffffff", "#8fa3c2", 2))
                            padding (12, 7)
                            xsize 434
                            hbox:
                                spacing 10
                                text (valor or " ") style "byebyefumo_texto" size tam color ("#5d6b7c" if situacao == "fora" else "#203044")
                                if voltou_cortada:
                                    text _("cortada") style "byebyefumo_texto" size (tam - 6) bold True color "#8a3d00" yalign 0.5
                frame:
                    background (Solid("#fbe3e0") if situacao == "fora" else None)
                    padding (12, 8)
                    xsize 716
                    hbox:
                        spacing 12
                        add rw_icone("relogio", "#a3172b" if situacao == "fora" else "#203044", 30, yalign=0.5)
                        if situacao == "fora":
                            text _("Sem conexão. Salvo às [hora]. O que você digitar agora não fica guardado.") style "byebyefumo_texto" size (tam - 2) color "#8f1626" bold True xsize 640
                        else:
                            text _("Rascunho. Salvo às [hora]") style "byebyefumo_texto" size (tam - 2)

# As escolhas ficam embaixo da ficha, com a última fala ainda na tela.
screen saude_ficha_acoes(respostas, situacao="salvo", acoes=()):
    modal True
    use saude_ficha_quadro(respostas, situacao)
    hbox:
        xpos 540 ypos (576 if texto_maior_ativo() and situacao != "fora" else 640)
        spacing 16
        for i, (codigo, texto) in enumerate(acoes):
            textbutton texto:
                default_focus (i == 0)
                style ("byebyefumo_principal" if codigo != "esperar" else "byebyefumo_botao")
                text_size (30 if texto_maior_ativo() else 26)
                id "sa_ficha_" + codigo
                yminimum 66
                action Return(codigo)

screen saude_ficha_lista(respostas):
    modal True
    $ tam = 32 if texto_maior_ativo() else 28
    $ hora = "14:%d" % (50 + respostas)
    frame:
        background rw_placa("#f3f6fa", "#8fa3c2")
        padding (4, 4)
        pos (540, 200)
        xsize 760
        vbox:
            use produto_assinatura("saude", _("Pacientes"), tam)
            vbox:
                xoffset 22
                spacing 14
                null height 8
                text _("Paciente de teste 07") style "byebyefumo_titulo" size (tam + 4)
                text _("Rascunho, salvo às [hora]. Consulta não terminada.") style "byebyefumo_texto" size tam xsize 700
                textbutton _("Continuar consulta"):
                    style "byebyefumo_principal"
                    text_size tam
                    id "sa_ficha_continuar"
                    default_focus True
                    action Return("continuar")
                null height 8
