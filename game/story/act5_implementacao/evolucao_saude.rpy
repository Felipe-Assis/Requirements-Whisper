# Semana 6: duas fichas fictícias na mesma cópia do cadastro. A pessoa prevê o que
# sobra depois da recusa; a resposta vem da sequência que ela deixou na bancada.
# Só acontece uma vez por partida.
label sa_evo_comparar_fichas:
    if sa_evo_comparacao:
        return

    show developer_test thinking at right_zoom
    with dissolve
    developer_test "Antes de ir, vamos passar duas fichas novas numa cópia do cadastro. Já deixei duas fichas lá pra gente comparar."
    developer_test "A ficha A veio completa. A ficha B veio com o nome em branco. Com a sequência que está na bancada agora, o que sobra no cadastro depois da ficha B?"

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

    developer_test "Ficha A, completa: entrou. O cadastro foi de [_sa_antes] para [_sa_antes + 1] fichas."
    if _sa_cmp["intacto"]:
        developer_test "Ficha B, sem nome: recusada. O cadastro ficou com as [_sa_antes] fichas de antes, sem mexer em nenhuma."
    else:
        developer_test "Ficha B, sem nome: o aviso apareceu, mas ela já tinha entrado. O cadastro foi de [_sa_antes] para [_sa_depois] fichas."

    if _sa_previsao == "mensagem":
        developer_test "O aviso diz que recusou. Não diz o que ficou gravado. Só olhando as fichas de antes e de depois dá pra saber."
    elif sa_evo_comparacao["acertou"] and _sa_cmp["intacto"]:
        developer_test "Foi isso mesmo. Conferir antes de gravar deixa quem é recusado fora do cadastro."
    elif sa_evo_comparacao["acertou"]:
        developer_test "Você leu direito a sequência. O aviso vem, mas a ficha já estava gravada. Quem olha só a mensagem acha que deu certo."
    elif _sa_cmp["intacto"]:
        developer_test "Dessa vez a conferência vem antes da gravação, então a ficha B nem chegou a entrar."
    else:
        developer_test "Parecia razoável, mas nessa sequência a gravação vem antes da conferência. A ficha em branco ficou no cadastro."

    if not _sa_cmp["intacto"]:
        menu (tipo="trabalho"):
            "O que fazemos com a ficha que ficou?"
            "Voltar à bancada e trocar a ordem.":
                $ sa_cadastro_aberta = True
                window hide
                call screen sa_oficina_cadastro_tela(em_cena=True)
                window auto
                while _return == "resolver":
                    call sa_cadastro_ajuda
                    window hide
                    call screen sa_oficina_cadastro_tela(em_cena=True)
                    window auto
                $ _sa_cmp = sa_evo_reconferir()
                if _sa_cmp["intacto"]:
                    developer_test "Agora sim: a ficha B foi recusada e o cadastro ficou como estava."
                else:
                    developer_test "Ainda sobra uma ficha em branco. Fica anotado como pendência."
            "Deixar anotado como pendência.":
                developer_test "Anotado. Na demonstração, isso aparece como o que ainda precisa ser corrigido."

    hide developer_test
    with dissolve
    return
