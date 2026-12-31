# Segunda ocasião presencial; não altera tratamento nem registra teste clínico.
# A consulta acabou: as duas conversas são na recepção, e o consultório volta no fim.
label im_saude_retorno_ivo:
    if not npc_retorno_disponivel("saude_npc_ivo"):
        return
    $ cenario_exibir("saude_recepcao")
    show saude_npc_ivo retorno_neutral at sa_balcao_perto(520)
    with dissolve
    "{i}Você reencontra [NOME_SAUDE_NPC_IVO] na sala de espera. Ele está com outra camisa, mas o boné de time continua dobrado entre as mãos. A consulta já terminou; ele espera a condução.{/i}"
    saude_npc_ivo "Olha o pessoal do computador de volta! Só não me pede entrevista sobre o meu time, que tá difícil defender."
    show saude_npc_ivo retorno_positive
    "{i}Ele ri e aponta o caderno fechado no seu colo.{/i}"
    saude_npc_ivo "E aquela história das fichas? Você entendeu por que a doutora espalhou tudo na mesa?"
    menu (tipo="conversa"):
        "Dizer que uma consulta não substitui as anteriores":
            show saude_npc_ivo retorno_neutral
            saude_npc_ivo "Isso. O que eu contei naquele dia continua valendo. E como eu tô hoje, ninguém adivinha olhando um número antigo."
        "Perguntar o que ele gostaria de não ter que repetir":
            show saude_npc_ivo retorno_thinking
            saude_npc_ivo "O que eu já contei e ficou na outra folha. Agora, o que mudou, isso eu quero contar."
    show saude_npc_ivo retorno_thinking
    saude_npc_ivo "Só não vai botar minha vida num gráfico pra mostrar em palestra, hein? Eu deixei você ficar na consulta, não virei cartaz."
    "{i}Você explica que suas anotações não têm nome nem história pessoal. O que ficou foi o problema de procurar a informação entre várias fichas.{/i}"
    saude_npc_ivo "Aí tá certo. Anota o trabalho que deu e deixa a minha vida quieta."
    if energia_cansaco():
        saude_npc_ivo "Pode guardar esse caderno. Com essa cara, você tá precisando do ônibus mais do que eu."
    show saude_npc_ivo retorno_positive
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    saude_npc_ivo "E quando você voltar, pode vir me cumprimentar. Nem precisa ser a trabalho."
    $ cam25_sai()
    "{i}Você se despede sem perguntar pelo tratamento.{/i}"
    $ npc_retorno_concluir("saude_npc_ivo")
    hide saude_npc_ivo
    with dissolve
    call convivencia_trocar_contato("saude_npc_ivo")
    $ im_mostrar_local({"poi": im_local})
    return


label im_saude_retorno_celia:
    if not npc_retorno_disponivel("saude_npc_celia"):
        return
    $ cenario_exibir("saude_recepcao")
    show saude_npc_celia retorno_neutral at sa_balcao_perto(520)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    "{i}[NOME_SAUDE_NPC_CELIA] reconhece você na sala de espera. A blusa é outra; os óculos e o cuidado ao segurar o tablet são os mesmos.{/i}"
    saude_npc_celia "Hoje eu já sei que esse negócio não morde! Posso olhar de novo? Mas sem pergunta de saúde, só os botões."
    "{i}Você abre a mesma demonstração com dados fictícios. Não é consulta e não há respostas pessoais para guardar.{/i}"
    show saude_npc_celia retorno_thinking
    saude_npc_celia "Da outra vez o Próximo tava escondido lá embaixo. Deixa eu ver se eu lembro..."
    "{i}Ela rola a página e encontra o controle. Você mantém as mãos longe da tela.{/i}"
    $ cam25_sai()
    saude_npc_celia "Achei! Também, depois da vergonha que eu passei procurando da outra vez..."
    menu (tipo="conversa"):
        "Perguntar o que alguém usando pela primeira vez precisaria ver":
            show saude_npc_celia retorno_thinking
            saude_npc_celia "Um botão que apareça, ué! Do jeito que tá, só acha quem já sabe o segredo."
        "Perguntar se conhecer o caminho resolveu a letra pequena":
            show saude_npc_celia retorno_thinking
            saude_npc_celia "Resolveu nada! A letra continua pequena, e eu continuo afastando e trazendo pra perto."
    show saude_npc_celia retorno_neutral
    "{i}Você anota separadamente: ela lembrou o caminho; a versão mostrada continua com os mesmos controles. Um segundo uso não comprova que a interface ficou mais clara para quem chega agora.{/i}"
    saude_npc_celia "Se vocês mudarem, peçam pra outra pessoa tentar, sem dica nenhuma. Eu já sei a resposta."
    if energia_cansaco():
        saude_npc_celia "Por hoje chega de tela. Até você tá apertando os olhos."
    show saude_npc_celia retorno_positive
    saude_npc_celia "Da próxima eu cobro essa letra maior. Com carinho, mas cobro."
    "{i}Ela devolve o tablet. Você guarda a observação sem marcar uma melhoria que ninguém demonstrou.{/i}"
    $ npc_retorno_concluir("saude_npc_celia")
    hide saude_npc_celia
    with dissolve
    call convivencia_trocar_contato("saude_npc_celia")
    $ im_mostrar_local({"poi": im_local})
    return
