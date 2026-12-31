# Semana 6: duas fichas fictícias na mesma cópia do cadastro. A pessoa prevê o que
# sobra depois da recusa; a resposta vem da sequência que ela deixou na bancada.
# Só acontece uma vez por partida.
label sa_evo_comparar_fichas:
    if sa_evo_comparacao:
        return

    show developer_test thinking at sa_lugar(right_zoom)
    with dissolve
    developer_test "Antes de fechar o módulo, bora testar duas fichas novas, cada uma numa cópia do cadastro? Já deixei duas fichas em cada cópia, pra gente comparar."
    developer_test "A ficha A veio completa, e a B veio com o nome em branco. Com a sequência que tá na bancada agora, o que sobra no cadastro depois da ficha B?"

    menu (tipo="trabalho"):
        "Só as duas fichas de antes: a recusa não deixa nada.":
            $ _sa_previsao = "intacto"
        "As duas de antes mais a ficha em branco, porque ela chegou a ser gravada.":
            $ _sa_previsao = "gravada"
        "Depende só do aviso que aparecer na tela.":
            $ _sa_previsao = "mensagem"

    $ sa_evo_registrar_comparacao(_sa_previsao)
    $ decisao("saude_d18_recusa", sa_evo_comparacao["acertou"])
    $ _sa_cmp = sa_evo_comparar(sa_evo_comparacao["ordem"])
    $ _sa_antes = len(_sa_cmp["recusada"]["antes"])
    $ _sa_depois = len(_sa_cmp["recusada"]["depois"])

    # O notebook mostra as contagens; as falas ficam com a reação. Ao pular,
    # uma linha resume o resultado e a tela não abre.
    if renpy.is_skipping():
        developer_test "Na cópia da ficha B, o cadastro foi de [_sa_antes] para [_sa_depois] fichas."
    else:
        developer_test "Olha aqui. Na cópia A, eu tentei cadastrar a ficha completa. Na B, a ficha sem nome."
        window hide
        call screen sa_evo_notebook(_sa_cmp, sa_evo_comparacao["previsao"])
        window auto
        show developer_test confident at sa_lugar(right_zoom)

    if _sa_previsao == "mensagem":
        developer_test "O aviso diz que recusou, mas não diz o que ficou gravado. Pra saber, só olhando as fichas de antes e de depois."
    elif sa_evo_comparacao["acertou"] and _sa_cmp["intacto"]:
        developer_test "Foi isso mesmo! Se a gente confere antes de gravar, ficha recusada nem entra no cadastro."
    elif sa_evo_comparacao["acertou"]:
        developer_test "Você leu direitinho a sequência. O aviso vem, mas a ficha já tava gravada. Quem olha só a mensagem acha que deu certo."
    elif _sa_cmp["intacto"]:
        developer_test "Dessa vez a conferência vem antes da gravação, então a ficha B nem chegou a entrar."
    else:
        developer_test "Fazia sentido, mas nessa sequência a gravação vem antes da conferência. A ficha em branco ficou lá no cadastro."

    if not _sa_cmp["intacto"]:
        menu (tipo="trabalho"):
            "O que fazemos com a ficha que ficou?"
            "Voltar à bancada e trocar a ordem.":
                call sa_bancada_outra_vez from _sa_bancada_comparar
                $ _sa_cmp = sa_evo_reconferir()
                if _sa_cmp["intacto"]:
                    developer_test "Agora sim! A ficha B foi recusada, e o cadastro ficou como tava."
                else:
                    developer_test "Ih, ainda sobra uma ficha em branco. Vou deixar anotado como pendência."
            "Deixar anotado como pendência.":
                developer_test "Anotado. Na demonstração, isso aparece como coisa que ainda falta corrigir."

    hide developer_test
    with dissolve
    return


# C07: depois do resultado da bancada, a mesma recusa nas duas ordens, uma vez por partida.
label sa_recusa_animada:
    if "sa_recusa" in ta_vistos or renpy.is_skipping():
        return
    show developer_coding mesa serious at sa_lugar(left_zoom)
    show developer_test enthusiastic at sa_lugar(right_zoom)
    with dissolve
    developer_test "Quer ver a ordem fazendo diferença? Montei as duas, uma do lado da outra. A mesma ficha entra nas duas."
    call teste_animado("sa_recusa") from _sa_teste_recusa
    # A primeira tentativa já ficou guardada na comparação. Daqui para a frente é só treino.
    menu (tipo="trabalho"):
        developer_test "Quer tentar também? Troca a ordem na bancada, tenta salvar sem nome e conta as fichas. Aí você decide qual das duas sequências quer levar."
        "Fazer na bancada.":
            call sa_bancada_outra_vez from _sa_bancada_recusa
            $ sa_evo_reconferir()
        "Já deu pra ver. Vamos em frente.":
            pass
    show developer_coding mesa neutral
    developer_coding "Isso aí vai pro repositório como teste. Se alguém trocar a ordem, eu quero saber no mesmo dia."
    hide developer_test
    with dissolve
    return


# A bancada do cadastro aberta dentro de uma cena, com a orientação quando a pessoa pede.
label sa_bancada_outra_vez:
    $ sa_cadastro_aberta = True
    window hide
    call screen sa_oficina_cadastro_tela(em_cena=True)
    window auto
    while _return == "resolver":
        call sa_cadastro_ajuda from _sa_bancada_ajuda
        window hide
        call screen sa_oficina_cadastro_tela(em_cena=True)
        window auto
    return
