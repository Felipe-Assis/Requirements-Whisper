# pausa.rpy
# No trabalho, uma rodada gasta a pausa. O motor já cobrou o tempo do descanso e dá a mesma energia
# depois; jogar só toma o lugar da cena. Quem não tem jogo nenhum descansa como sempre.

label jogos_pausa:
    menu (tipo="conversa"):
        "Como você usa a pausa?"
        "Descansar":
            pass
        "Jogar uma rodada no celular":
            call joguinhos_abrir(pausa=True) from _jogos_pausa_partida
            if _return:
                "{i}A rodada acaba e a pausa também.{/i}"
                jump .colega
    # Também para quem abriu a lista e desistiu antes de começar.
    call expression im_label_conteudo(dict(im_op, sem_jogo=True)) from _jogos_pausa_descanso

label .colega:
    $ renpy.dynamic("jogos_pausa_colega")
    $ jogos_pausa_colega = jogos_colega_da_pausa()
    if jogos_pausa_colega:
        call expression jogos_pausa_colega from _jogos_pausa_colega
    return

label louca_segunda_saude:
    $ jogos_conversas.add("segunda_developer_test")
    show developer_test thinking at sa_lugar(center_zoom)
    with dissolve
    "{i}Na volta da pausa, [NOME_DEVELOPER_TEST] repara no Cabe Mais Um na tela do seu celular.{/i}"
    developer_test "Cabe Mais Um? Nem me mostra. Abri na fila da padaria e a fila andou sem mim."
    menu (tipo="conversa"):
        "E o pão?":
            developer_test "Acabou. Levei biscoito e falei que era de propósito."
        "Quanto você fez?":
            developer_test "Novecentos e oitenta. Perdi a vez, mas a pilha ficou em pé."
    hide developer_test
    with dissolve
    return

label louca_segunda_startup:
    $ jogos_conversas.add("segunda_st_mobile")
    show st_mobile neutral at planos_posicao(center_zoom)
    with dissolve
    "{i}[NOME_ST_MOBILE] abre o Cabe Mais Um no celular dele, solta uma panela e vira a tela para você.{/i}"
    st_mobile "Olha como a peça amassa um tiquinho quando cai. É isso que eu quero aprender a fazer."
    menu (tipo="conversa"):
        "Eu nem tinha reparado":
            st_mobile "Então! Se tirar, você sente falta e nem sabe do quê."
        "Dava para pôr no nosso botão de salvar?":
            st_mobile "Um tiquinho só? Dava. Vou testar numa cópia antes de mostrar."
    hide st_mobile
    with dissolve
    return

label louca_segunda_corporativo:
    $ jogos_conversas.add("segunda_co_dev")
    show co_dev neutral at corp_chega(760, 0.58)
    with dissolve
    "{i}[NOME_CO_DEV] chega com o Cabe Mais Um aberto no celular dele.{/i}"
    co_dev "Baixei só pra ver como era feito. Fui dormir uma da manhã."
    menu (tipo="conversa"):
        "E descobriu como é feito?":
            co_dev "Descobri nada. Descobri que eu sou ruim de copo."
        "E como você acordou hoje?":
            co_dev "No terceiro despertador. Quando eu cheguei, o [NOME_CO_LEGADO] já tava na segunda caneca."
    hide co_dev
    with dissolve
    return
