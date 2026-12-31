label im_startup_retorno_italo:
    if not npc_retorno_disponivel("st_npc_italo"):
        return
    show st_npc_italo retorno_neutral at planos_posicao(center_zoom)
    with dissolve
    "{i}[NOME_ST_NPC_ITALO] volta à mesa do clube com outra camiseta e o mesmo caderno. Desta vez ele vê você antes de procurar a prima.{/i}"
    st_npc_italo "Voltei! A [NOME_ST_NPC_RAYANE] disse que aqui pode errar de propósito. Na Engenharia ainda não me deram essa opção."
    show st_npc_italo retorno_positive
    "{i}Ele abre o caderno numa lista curta: almoço, ônibus, xerox. Você oferece repetir a tarefa com uma amostra fictícia, sem mostrar seus gastos reais.{/i}"
    st_npc_italo "É pra lançar um almoço e dizer quanto eu gastei no mês, igual da outra vez?"
    "{i}Você confirma. Ele procura o controle de adicionar e para com o dedo sobre a tela.{/i}"
    show st_npc_italo retorno_thinking
    $ cam25_foco(0.50, 0.36, 1.07, t=5.0)
    st_npc_italo "Eu lembro que o mais era gasto, e não depósito. Mas eu só lembro porque a gente conversou. Se um calouro chegar hoje, ele vai pensar o quê?"
    $ cam25_sai(1.2)
    menu (tipo="conversa"):
        "Anotar a diferença entre lembrar e entender na primeira vez":
            st_npc_italo "Então não põe que todo mundo entende só porque eu consegui agora. Eu já tinha treinado."
        "Pedir que ele explique a tarefa com as próprias palavras":
            show st_npc_italo retorno_neutral
            st_npc_italo "Eu comprei o almoço, aí eu quero guardar quanto foi e ver quanto já saiu esse mês. Só que sem adivinhar o nome de cada botão."
    show st_npc_italo retorno_neutral
    "{i}Você anota que ele lembrou do botão de mais e das duas tarefas. Falta ver o que alguém faz quando abre o app pela primeira vez.{/i}"
    st_npc_italo "Se quiser testar com outro calouro, eu pergunto se alguém topa. Só não manda as minhas contas pro grupo, combinado?"
    "{i}Você combina pedir autorização antes de qualquer convite ou gravação.{/i}"
    if energia_cansaco():
        st_npc_italo "Deixa o resto pra outro dia. Com esse sono, eu nem ia saber se errei por causa do app ou por causa de mim."
    show st_npc_italo retorno_positive
    st_npc_italo "Agora só falta decidir a camisa do clube. Essa tarefa eu faço sem cronômetro."
    $ npc_retorno_concluir("st_npc_italo")
    hide st_npc_italo
    with dissolve
    call convivencia_trocar_contato("st_npc_italo")
    return
