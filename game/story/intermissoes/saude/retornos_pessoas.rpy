# Segunda ocasião presencial; não altera tratamento nem registra teste clínico.
label im_saude_retorno_ivo:
    if not npc_retorno_disponivel("saude_npc_ivo"):
        return
    show saude_npc_ivo retorno_neutral at sa_lugar(left_zoom)
    with dissolve
    "{i}Em outra semana, você encontra [NOME_SAUDE_NPC_IVO] no corredor. Ele está com outra camisa, mas o boné de time continua dobrado entre as mãos. A consulta já terminou; ele espera a condução.{/i}"
    saude_npc_ivo "O pessoal do computador voltou. Hoje não vou dar entrevista sobre o meu time. Está difícil defender."
    show saude_npc_ivo retorno_positive
    "{i}Ele ri e aponta o caderno fechado no seu colo.{/i}"
    saude_npc_ivo "E aquilo das fichas? Você entendeu por que a doutora espalhou tudo na mesa?"
    menu (tipo="conversa"):
        "Dizer que uma consulta não substitui as anteriores":
            show saude_npc_ivo retorno_neutral
            saude_npc_ivo "Isso. O que eu contei naquele dia não apaga o resto. Nem dá para adivinhar como estou hoje só olhando um número antigo."
        "Perguntar o que ele gostaria de não ter que repetir":
            show saude_npc_ivo retorno_thinking
            saude_npc_ivo "O que já contei e ficou na outra folha. Agora, o que mudou, eu quero contar. São coisas diferentes."
    show saude_npc_ivo retorno_thinking
    saude_npc_ivo "Só não põe minha vida num gráfico para mostrar em palestra. Eu deixei você ficar na consulta, não virei cartaz."
    "{i}Você explica que suas anotações não têm nome nem história pessoal. O que ficou foi o problema de procurar a informação entre várias fichas.{/i}"
    saude_npc_ivo "Aí está certo. Anota o trabalho que deu, não a minha vida."
    if energia_cansaco():
        saude_npc_ivo "Pode guardar esse caderno. Sua cara está pedindo o mesmo ônibus que eu."
    show saude_npc_ivo retorno_positive
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    saude_npc_ivo "Quando você voltar, pode cumprimentar. Não precisa estar trabalhando toda vez."
    $ cam25_sai()
    "{i}Você se despede sem perguntar pelo tratamento. O encontro confirma uma necessidade de informação e um limite: acompanhar uma história não é tomar posse dela.{/i}"
    $ npc_retorno_concluir("saude_npc_ivo")
    hide saude_npc_ivo
    with dissolve
    call convivencia_trocar_contato("saude_npc_ivo")
    return


label im_saude_retorno_celia:
    if not npc_retorno_disponivel("saude_npc_celia"):
        return
    show saude_npc_celia retorno_neutral at sa_lugar(left_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    "{i}Numa semana posterior ao primeiro teste, [NOME_SAUDE_NPC_CELIA] reconhece você na sala de espera. A blusa é outra; os óculos e o cuidado ao segurar o tablet são os mesmos.{/i}"
    saude_npc_celia "Hoje eu já sei que esse negócio não morde. Posso olhar de novo? Sem responder pergunta de saúde, só os botões."
    "{i}Você abre a mesma demonstração com dados fictícios. Não é consulta e não há respostas pessoais para guardar.{/i}"
    show saude_npc_celia retorno_thinking
    saude_npc_celia "Da outra vez o Próximo estava escondido lá embaixo. Deixa eu ver se lembro..."
    "{i}Ela rola a página e encontra o controle. Você mantém as mãos longe da tela.{/i}"
    $ cam25_sai()
    saude_npc_celia "Achei. Mas achei porque já passei vergonha procurando antes."
    menu (tipo="conversa"):
        "Perguntar o que alguém usando pela primeira vez precisaria ver":
            show saude_npc_celia retorno_thinking
            saude_npc_celia "Um botão que apareça. Não um que só aparece para quem sabe o segredo."
        "Perguntar se conhecer o caminho resolveu a letra pequena":
            show saude_npc_celia retorno_thinking
            saude_npc_celia "Não. Lembrar onde fica não aumenta a letra. Continuo afastando e trazendo para perto."
    show saude_npc_celia retorno_neutral
    "{i}Você anota separadamente: ela lembrou o caminho; a versão mostrada continua com os mesmos controles. Um segundo uso não comprova que a interface ficou mais clara para quem chega agora.{/i}"
    saude_npc_celia "Se vocês mudarem, peçam para outra pessoa tentar sem dica. Eu já sei a resposta."
    if energia_cansaco():
        saude_npc_celia "Por hoje chega de tela. Até você está apertando os olhos."
    show saude_npc_celia retorno_positive
    saude_npc_celia "Da próxima eu cobro essa letra maior. Com carinho, mas cobro."
    "{i}Ela devolve o tablet. Você guarda a observação sem marcar uma melhoria que ninguém demonstrou.{/i}"
    $ npc_retorno_concluir("saude_npc_celia")
    hide saude_npc_celia
    with dissolve
    call convivencia_trocar_contato("saude_npc_celia")
    return
