# co_cartao_confirmacao.rpy
# Cartão da co_16b: o estado novo de um pedido de senha por telefone. Só leitura, sem foco,
# acima da caixa de fala, com os estilos dos outros cartões do Compasso.

screen co_cartao_confirmacao():
    zorder 20
    $ tam = 32 if texto_maior_ativo() else 26
    frame:
        style "compasso_documento"
        xsize 1480
        ymaximum 640
        xalign 0.5
        ypos 34
        vbox:
            spacing 20
            use produto_assinatura("corporativo", _("Homologação · chamado de exemplo"), tam)
            hbox:
                spacing 40
                vbox:
                    xsize 720
                    spacing 14
                    text _("Reset de senha por telefone") style "compasso_titulo" size (tam + 4)
                    frame:
                        style "co_monitor_selo"
                        text _("Estado: Aguardando confirmação") style "co_monitor_selo_text" size tam
                    text _("Aberto às 3h38 · chamar o plantão às 3h53") style "compasso_texto" size tam
                    text _("Tempo de espera: contado à parte do tempo de atendimento") style "compasso_texto" size tam
                vbox:
                    spacing 14
                    text _("Para trocar a senha") style "compasso_titulo" size (tam + 4)
                    text _("1. Ligar para o número do cadastro") style "compasso_texto" size tam
                    text _("2. Ou confirmar com o gestor") style "compasso_texto" size tam
                    text _("3. Sem confirmação: não troca, chama o plantão") style "compasso_texto" size tam
