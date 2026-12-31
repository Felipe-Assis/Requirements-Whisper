# As peças comuns das perguntas (papel, enganos do caso e coluna das respostas) estão em
# scripts/mechanics/leitura.rpy. Aqui fica o que é só da Startup.
# Nas alternativas, a certa não junta pedaços das outras duas (tools/test_leitura_startup.py).

# O aparelho da Bia no caso do RF05: a pergunta aberta e o dedo em Cancelar. Só para olhar.
screen st_bia_cancelou():
    $ tam = 30 if texto_maior_ativo() else 27
    frame:
        id "st_bia_aparelho"
        background rw_placa("#0b0c12")
        padding (14, 14)
        # Em voz, o aparelho é uma cena só: os botões desenhados não são comandos.
        alt _("Celular da Bia. Ela tocou em Cancelar ao excluir Almoço, R$ 20.")
        pos (480, 205 if texto_maior_ativo() else 180)
        xsize 560
        frame:
            background Solid(APP_CORES["startup"]["papel"])
            padding (0, 0)
            xfill True
            vbox:
                # No texto maior, o nome do aplicativo sai para as opções caberem embaixo.
                if not texto_maior_ativo():
                    use produto_assinatura("startup", _("Celular da Bia"), tam - 2)
                frame:
                    background None
                    padding (22, 20)
                    vbox:
                        spacing 18
                        text (__("Excluir {nome}, {valor}?").format(nome=__("Almoço"), valor=app_st_dinheiro(2000))) style "miudo_texto" bold True size 31 language "western"
                        hbox:
                            spacing 14
                            fixed:
                                fit_first True
                                frame:
                                    background rw_placa("#ffffff", "#5b3bc4")
                                    padding (30, 14)
                                    xsize 236
                                    text _("Cancelar") style "miudo_texto" size tam bold True xalign 0.5
                                fixed:
                                    pos (186, 24)
                                    xysize (74, 74)
                                    use ta_dedo_marca
                            frame:
                                background rw_placa("#5b3bc4")
                                padding (30, 14)
                                xsize 236
                                text _("Excluir") style "miudo_texto" size tam bold True color "#ffffff" xalign 0.5
