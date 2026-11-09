# Reações pontuais acompanham decisões já discutidas; não registram resultado.
define vn_reacao_suave = Dissolve(0.18)

# Pontos desenhados evitam depender de emoji ou de fonte colorida.
screen vn_sinal_releitura():
    zorder 10
    frame:
        style "doc_folha"
        pos (1400, 145)
        xysize (84, 48)
        padding (0, 0)
        fixed:
            for ponto in (23, 39, 55):
                add Solid(style.doc_texto.color) xpos ponto ypos 22 xysize (6, 6)

screen vn_folha(titulo, texto, origem):
    zorder 9
    $ maior = texto_maior_ativo()
    frame:
        style "doc_folha"
        xalign 0.5
        ypos 175
        xsize 660
        vbox:
            spacing 14
            text _("TRECHO DO DOCUMENTO") style "doc_meta" size 21
            text titulo style "doc_titulo" size (38 if maior else 34) xmaximum 608 substitute False
            text texto style "doc_texto" size (34 if maior else 28) xmaximum 608 substitute False id "vn_folha_corpo"
            text origem style "doc_meta" size 22 xmaximum 608 substitute False

label vn_reacao_saude:
    show developer_requirements neutral
    show developer_quality thinking
    with vn_reacao_suave
    show screen vn_folha(_("Carga tabágica"), _("Entrada: cigarros por dia e anos de fumo.\n\nResultado: carga tabágica."), _("Resumo da entrevista · item 1"))
    show screen vn_sinal_releitura
    with vn_reacao_suave
    "{i}[NOME_DEVELOPER_REQUIREMENTS] gira o notebook para você. [NOME_DEVELOPER_QUALITY] acompanha a frase e confirma com a cabeça.{/i}"
    show developer_quality positive
    with vn_reacao_suave
    "{i}Agora eu consigo enxergar a entrada e o resultado na mesma frase. É por aí que alguém vai conferir o cálculo.{/i}"
    hide screen vn_folha
    hide screen vn_sinal_releitura
    with vn_reacao_suave
    return

label vn_reacao_startup:
    show st_qualidade thinking
    show st_mentora neutral
    with vn_reacao_suave
    show screen vn_folha(_("RF05 · exclusão de gasto"), _("Se confirmar: tirar o gasto e recalcular o total.\n\nSe cancelar: manter a lista e o total."), _("Especificação Trocado 1.0 · revisão"))
    show screen vn_sinal_releitura
    with vn_reacao_suave
    "{i}[NOME_ST_QUALIDADE] acompanha as linhas do documento com o dedo. [NOME_ST_MENTORA] relê a última e confirma com a cabeça.{/i}"
    show st_qualidade neutral
    with vn_reacao_suave
    "{i}Cancelar também é um resultado. O texto precisa dizer o que fica, não só o que some.{/i}"
    hide screen vn_folha
    hide screen vn_sinal_releitura
    with vn_reacao_suave
    return

label vn_reacao_corporativo:
    show co_qualidade serious
    with vn_reacao_suave
    show screen vn_folha(_("RF-03 · exceção da rotina RN-07"), _("Solução: “Encerrado automaticamente após 72 h sem retorno do solicitante”.\n\nNa trilha, autor: sistema."), _("Resposta de {nome} · anotação para revisão").format(nome=NOME_CO_SUPERVISORA))
    show screen vn_sinal_releitura
    with vn_reacao_suave
    "{i}[NOME_CO_QUALIDADE] volta à mensagem de [NOME_CO_SUPERVISORA], compara com o documento e relaxa os ombros.{/i}"
    show co_qualidade neutral
    with vn_reacao_suave
    "{i}Agora eu sei de quem é a decisão. Não preciso inventar a regra quando ela chegar ao código.{/i}"
    hide screen vn_folha
    hide screen vn_sinal_releitura
    with vn_reacao_suave
    return
