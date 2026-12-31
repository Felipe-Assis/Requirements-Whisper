# J05: acertar pede leitura. O que está em discussão fica num papel na tela, as opções têm
# tamanho parecido e a certa muda de lugar à mão. Quem erra ouve a resposta ao próprio engano e
# decide de novo olhando um caso. O caso também pode ser errado: a pessoa explica e ele volta.
# A primeira tentativa é a que st_decidir guarda.
# Sem lugar pedido, o papel fica no alto, acima dos rostos: ao lado dos avisos ou, no texto maior, à esquerda.
screen st_regra(titulo, texto, novo=None, x=None, y=24, largura=None, rotulo=_("Entrou agora")):
    $ maior = texto_maior_ativo()
    $ tam = 36 if maior else 30
    frame:
        style "doc_folha"
        pos ((150 if maior else 500) if x is None else x, y)
        xsize (largura or (1180 if maior else 820))
        vbox:
            spacing 10
            text titulo style "doc_secao" size (tam + 2)
            text texto style "doc_texto" size tam id "st_regra_texto"
            if novo:
                frame:
                    background Fixed(Solid("#fdf0a6"), Solid("#8a6a00", xsize=6))
                    padding (20, 12, 14, 12)
                    vbox:
                        spacing 4
                        text rotulo style "doc_meta" size (tam - 5) bold True
                        text novo style "doc_texto" size tam id "st_regra_novo"

# O aparelho da Bia no caso do RF05: a pergunta aberta e o dedo em Cancelar. Só para olhar.
screen st_bia_cancelou():
    $ tam = 32 if texto_maior_ativo() else 27
    frame:
        background rw_placa("#0b0c12")
        padding (14, 14)
        pos (150, 112)
        xsize 560
        frame:
            background Solid(APP_CORES["startup"]["papel"])
            padding (0, 0)
            xfill True
            vbox:
                use produto_assinatura("startup", _("Celular da Bia"), tam - 2)
                frame:
                    background None
                    padding (22, 20)
                    vbox:
                        spacing 18
                        text (__("Excluir {nome}, {valor}?").format(nome=__("Almoço"), valor=app_st_dinheiro(2000))) style "miudo_texto" bold True size (tam + 4) language "western"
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
