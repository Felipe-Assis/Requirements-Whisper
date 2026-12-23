label im_startup_retorno_italo:
    if not npc_retorno_disponivel("st_npc_italo"):
        return
    show st_npc_italo retorno_neutral at planos_posicao(center_zoom)
    with dissolve
    "{i}Numa semana depois do primeiro teste, [NOME_ST_NPC_ITALO] chega à mesa do clube com outra camiseta e o mesmo caderno. Desta vez ele reconhece você antes de procurar a prima.{/i}"
    st_npc_italo "Voltei. A [NOME_ST_NPC_RAYANE] disse que aqui pode errar de propósito. Na Engenharia ainda não me deram essa opção."
    show st_npc_italo retorno_positive
    "{i}Ele abre o caderno numa lista curta: almoço, ônibus, xerox. Você oferece repetir a tarefa com uma amostra fictícia, sem mostrar seus gastos reais.{/i}"
    st_npc_italo "Lançar um almoço e dizer quanto eu gastei no mês, igual da outra vez?"
    "{i}Você confirma. Ele procura o controle de adicionar e para com o dedo sobre a tela.{/i}"
    show st_npc_italo retorno_thinking
    $ cam25_foco(0.50, 0.36, 1.07, t=5.0)
    st_npc_italo "Eu lembro que o mais era gasto, não depósito. Mas lembro porque a gente conversou. Um calouro que chegar hoje vai pensar o quê?"
    $ cam25_sai(1.2)
    menu (tipo="conversa"):
        "Anotar a diferença entre lembrar e entender na primeira vez":
            st_npc_italo "Então não coloca que todo mundo entende só porque eu consegui agora. Eu treinei."
        "Pedir que ele explique a tarefa com as próprias palavras":
            show st_npc_italo retorno_neutral
            st_npc_italo "Eu comprei o almoço. Quero guardar quanto foi e conferir quanto já saiu neste mês. Sem adivinhar o nome de cada botão."
    show st_npc_italo retorno_neutral
    "{i}Você escreve a frase dele ao lado da tarefa antiga. As duas descrevem o mesmo objetivo, com palavras diferentes. A nova conversa é uma observação; não substitui um teste com alguém que nunca usou a versão.{/i}"
    st_npc_italo "Se quiser testar com outro calouro, eu pergunto se alguém topa. Sem mandar minhas contas para o grupo, combinado?"
    "{i}Você combina pedir autorização antes de qualquer convite ou gravação.{/i}"
    if energia_cansaco():
        st_npc_italo "Guarda o resto para outro dia. Testar com sono só prova que a gente está com sono."
    show st_npc_italo retorno_positive
    st_npc_italo "Agora falta decidir a camisa do clube. Essa tarefa eu faço sem cronômetro."
    $ npc_retorno_concluir("st_npc_italo")
    hide st_npc_italo
    with dissolve
    call convivencia_trocar_contato("st_npc_italo")
    return
