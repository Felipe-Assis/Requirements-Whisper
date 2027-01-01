# st_16_codificacao.rpy
# Rota Startup, ato 5, semana 6 (terça). Fonte: docs/rotas/startup.md, st_16.
# Testes primeiro, PR pequeno e code review com dados pessoais no log.

label st_16_codificacao:
    # Davi e Otávio estão na sala; Lorena chega no fim da tarde.
    $ set_available("st_mentora", "st_qualidade", "st_ceo", "st_estudante")
    $ set_time(10, 0)

    play music music_office_concentrated_1 fadein 1.0
    scene bg startup_coworking_manha
    with fade

    "{i}Semana 6, terça-feira. O coworking ainda está meio vazio. Alguém deixou a bicicleta encostada no sofá verde, e o cheiro de café vem da copa.{/i}"
    "{i}No quadro Kanban, um cartão tem o seu nome: \"Excluir gasto com confirmação\". Ele acaba de sair de \"Pronto para desenvolver\" e entrar em \"Fazendo\".{/i}"

    # A bancada do Davi: ele no teclado, Otávio lendo por cima do ombro.
    scene bg startup_coworking_janela
    show st_techlead neutral at st_lugar("atras")
    show st_mobile digitando at st_lugar("digitando")
    with corte_de_plano
    $ cam25_foco(0.55, 0.35, 1.10, t=2.6)

    st_mobile "Bom dia! Pô, chegou o dia. É o seu primeiro cartão indo pro código!"
    if energia_cansaco():
        st_mobile "Pera aí, que olheira é essa? Toma, peguei um café forte na copa. E hoje é só um PR pequeno, nada de maratona."
    st_techlead "O Davi tá mais empolgado do que você. Pode ser bom sinal, ainda não sei."
    $ cam25_sai()
    show st_mobile sentado at st_lugar("digitando")
    st_mobile "Dá uma olhada no protótipo de novo, pra gente lembrar do que combinou com a Bia."

    hide st_mobile
    hide st_techlead
    show expression "images/artifacts/st_app_gastos.png" as tela_app at corp_artefato zorder 45
    with dissolve

    "{i}Na tela da esquerda, a lista do mês: total de R$ 100,00 e dois almoços de R$ 20,00 no topo. Na da direita, a caixa que pergunta \"Excluir Almoço, R$ 20,00?\", com os botões Cancelar e Excluir.{/i}"
    st_mobile "São dois caminhos. Se ela confirmar, o almoço repetido sai e o total vai pra R$ 80. Se cancelar, não muda nada e o total fica em R$ 100."

    hide tela_app
    show st_mobile sentado at st_lugar("digitando")
    show st_techlead thinking at st_lugar("atras")
    with dissolve

    st_techlead "Se fosse uma obra, você ia começar pela fundação e deixar a pintura pro fim. E nesse cartão aqui, por onde você começa?"

    menu (tipo="trabalho", questao="st_d16_abordagem"):
        "Como você implementa o cartão?"

        "Escrevo primeiro os testes para ver se R$ 100 vira R$ 80 ao excluir e fica em R$ 100 ao cancelar. Abro um PR pequeno." (ajuda=True, orientacao=_("Testar a confirmação e o cancelamento primeiro registra o resultado esperado antes da implementação. Um PR pequeno permite revisar essa mudança e localizar a causa se algum caso falhar.")):
            $ st_escolher_abordagem("teste_pr")
            show st_techlead neutral at st_lugar("atras")
            st_techlead "Gosto disso. O teste é a planta da casa, ele diz o que tem que ficar de pé antes de você pôr o primeiro tijolo."
            st_mobile "E PR pequeno eu reviso hoje mesmo. Fechou."

        "Vou direto para o código para ganhar tempo e depois testo a exclusão no celular do Davi.":
            $ st_escolher_abordagem("rapida")
            show st_techlead serious at st_lugar("atras")
            st_techlead "E se a sincronização chegar depois da exclusão? Isso você só pega testando de propósito. Clicando no celular de alguém, passa batido."
            st_techlead "Se a Lorena só descobrir depois que o total não atualiza na sincronização, são dois dias de retrabalho. E logo na semana mais apertada."

        "Aproveito para reescrever a tela de gastos com uma biblioteca nova de animações.":
            $ st_escolher_abordagem("reescrever")
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "Mano, eu amo biblioteca nova. Mas olha o tamanho disso!"
            st_mobile "Vai virar um PR de 40 arquivos. Ninguém revisa direito, e o cancelamento se perde lá no meio."

    if st_abordagem != "teste_pr":
        show st_techlead neutral at st_lugar("atras")
        st_techlead "Calma. Ninguém escreveu código ainda, então trocar de caminho agora sai barato."
        st_techlead "Começa pelo que a Bia combinou com a gente: um teste pra confirmar e outro pra cancelar. Depois você escreve só o código que faz os dois passarem."

        menu (tipo="trabalho", questao="st_d16_abordagem"):
            "O que você ajusta no plano?"

            "Começo pelos dois testes da Bia e deixo o PR do tamanho do cartão." (ajuda=True, orientacao=_("Testar a confirmação e o cancelamento primeiro registra o resultado esperado antes da implementação. Um PR pequeno permite revisar essa mudança e localizar a causa se algum caso falhar.")):
                $ st_escolher_abordagem("teste_pr")
                st_techlead "Com isso a gente perdeu meio dia. Podiam ter sido dois."
                st_techlead "E o teste fica lá pra sempre. Quando alguém mexer na lista daqui a seis meses, ele avisa se o total quebrar."

    hide st_techlead
    hide st_mobile
    with dissolve

    $ advance_minutes(40)
    "{i}Você abre o editor e escreve o primeiro teste antes de qualquer linha da tela.{/i}"
    "\"Dado um total de R$ 100 com um almoço de R$ 20, quando a estudante confirma a exclusão, o almoço sai da lista e o total passa a R$ 80.\""
    "\"Dado o mesmo total, quando a estudante toca em Excluir e depois em Cancelar, o almoço continua na lista e o total continua em R$ 100.\""
    "{i}Você roda os dois. Vermelho e vermelho. Justo: a função ainda nem existe.{/i}"

    show st_techlead neutral at st_lugar("atras")
    show st_mobile sentado at st_lugar("digitando")
    with dissolve
    st_mobile "Nessa hora, vermelho é bom! Prova que o teste testa alguma coisa."
    st_mobile "Separei uma bancada com dados fictícios. O recibo é um só, mas AL-17 e AL-18 repetem o almoço. Já o transporte tem o mesmo preço e tá certo."
    st_mobile "Tenho duas versões aqui. Antes de eu rodar, me dá um palpite."
    call teste_animado("st_excluir") from _st16_teste_animado
    $ st_escolher_candidata(_return)
    show st_techlead neutral at st_lugar("atras")
    show st_mobile sentado at st_lugar("digitando")
    if st_candidata_original is None:
        st_mobile "Sem escolher, fica a antiga, que é a que tá no meu PR. Dá pra trocar depois."
    st_mobile "Na versão antiga, o erro tá na hora de remover: ela tira da lista e só depois pergunta."
    st_techlead "Agora tenta você. Abre a confirmação e cancela. Depois confirma, tenta desfazer e compara os resultados desses casos na versão candidata."
    if universidade_estado_tema("criterio", "startup") == "preparada":
        menu:
            "Reler a pergunta da aula antes de abrir a bancada.":
                if universidade_caderno["startup"]["criterio"]["ideia"] == "resposta_visivel":
                    "Na margem da folha você lê: “A tela diz que cancelou. O que a lista e o total da Bia mostram?”"
                else:
                    "Na margem da folha você lê: “O que acontece com o almoço e com o total quando eu comparo a lista antes e depois de cancelar?”"
            "Abrir a bancada.":
                pass
    hide st_techlead
    hide st_mobile
    with dissolve

    call st_oficina_exclusao from _st16_oficina_exclusao

    show st_mobile sentado at st_lugar("digitando")
    $ renpy.dynamic("_st_comparacao", "_st_alvo", "_st_antes", "_st_depois", "_st_concluido")
    $ _st_concluido = _return == "concluido"
    $ _st_comparacao = st_gastos_primeira_comparacao()
    if _st_comparacao:
        $ _st_alvo = _st_comparacao["alvo"]
        $ _st_antes = st_gastos_dinheiro(_st_comparacao["total_antes"])
        $ _st_depois = st_gastos_dinheiro(_st_comparacao["total_depois"])
        if _st_comparacao["presente"]:
            st_mobile "Olha o recibo do seu primeiro teste. Você cancelou, e o almoço [_st_alvo] ficou na lista. O total antes era [_st_antes], e depois, [_st_depois]."
        else:
            st_mobile "Olha o recibo do seu primeiro teste. A tela disse que cancelou, mas o almoço [_st_alvo] sumiu da lista! E o total foi de [_st_antes] pra [_st_depois]."
    if _st_concluido:
        st_mobile "Aí sim! Na versão antiga, era só abrir que já removia. No candidato, cancelar manteve as quatro linhas, confirmar tirou só a AL-18, e desfazer trouxe ela de volta. Tá tudo no rastro."
    else:
        st_mobile "Deixei a bancada como pendente, porque esse ensaio não terminou. O PR da equipe segue em revisão, e no rastro dá pra ver o que ainda falta você conferir."
    hide st_mobile
    with dissolve

    $ advance_minutes(90)
    if st_candidata_efetiva() == "A":
        "{i}Aos poucos, a exclusão toma forma. Pouco depois do meio-dia, o teste de confirmar fica verde. O de cancelar continua vermelho, e você escreve isso no PR: esperar a resposta fica para depois.{/i}"
    else:
        "{i}Aos poucos, a exclusão toma forma. Primeiro o caminho de confirmar, depois o de cancelar. Pouco depois do meio-dia, os dois testes ficam verdes.{/i}"
    "{i}O valor segue em centavos, como Otávio pediu na semana da arquitetura: 10000 menos 2000 dá 8000. Nenhum centavo some no caminho.{/i}"
    "{i}O PR fecha com quatro arquivos e menos de cem linhas: a função, a caixa de confirmação, os testes e o texto do botão.{/i}"

    $ telas_etapa = "codigo"
    scene bg startup_coworking_janela
    show st_mobile digitando at st_lugar("digitando")
    with dissolve
    $ set_time(14, 0)

    "{i}Depois do almoço, a luz entra pelas janelas em arco. Davi gira a cadeira na sua direção.{/i}"

    show st_mobile sentado at st_lugar("digitando")
    with None
    show st_techlead neutral at st_lugar("atras")
    with dissolve

    st_mobile "Seu PR tá na minha fila. Mas, antes, eu abri o meu, da fila de sincronização. Cada lançamento sai do celular com um id único, e o servidor ignora o que vier repetido."
    $ cam25_foco(0.38, 0.36, 1.10, t=2.0)
    st_mobile "É o fim do almoço duplicado da Bia! Revisa pra mim? Quem chegou agora vê coisa que a gente já nem enxerga."

    $ cam25_sai(1.2)
    "{i}Você abre o diff. São seis arquivos, e a lógica do id está clara. Até que uma linha chama sua atenção:{/i}"
    "log.info(\"sync\", estudante.email, gasto.descricao, gasto.valor)"
    "{i}Você procura nos testes. Só tem um: o celular envia o lançamento uma vez, e o servidor guarda um gasto.{/i}"

    show st_techlead thinking at st_lugar("atras")
    $ cam25_foco(0.65, 0.35, 1.10, t=1.6)
    st_techlead "Nem olha pra mim. Hoje quem revisa é você."

    $ cam25_corta()
    hide st_mobile
    show st_techlead thinking at st_lugar("perto")
    show screen leitura_papel(_("No PR do Davi"), _("log.info(\"sync\", estudante.email, gasto.descricao, gasto.valor)\nTeste: um envio, um gasto guardado."))
    with corte_com_gente
    menu (tipo="trabalho", questao="st_d16_review", coluna=LEITURA_OPCOES):
        "Que comentário você deixa no PR do Davi?"

        "No log, descrição e valor. No teste, dois gastos.":
            $ st_decidir("st_d16_review", False)
            show st_techlead serious at st_lugar("perto")
            st_techlead "Sem o e-mail, o log ainda conta onde a Bia almoça e quanto ela gasta."
            st_techlead "E dois gastos são dois almoços de verdade. Isso o servidor já sabe guardar."

        "No log, e-mail e estado. No teste, um envio que não chega.":
            $ st_decidir("st_d16_review", False)
            hide st_techlead
            show st_mobile sentado at st_lugar("sentada")
            with dissolve
            st_mobile "Com o e-mail ali, qualquer um da equipe sabe de quem é cada linha."
            st_mobile "Um envio só não testa o reenvio. No túnel da Bia, chegaram os dois."

        "No log, id e estado. No teste, um envio repetido." (ajuda=True, orientacao=_("O log expõe dados pessoais que não são necessários para diagnosticar a operação. Identificador e status reduzem essa exposição; repetir o mesmo ID no teste verifica se o envio duplicado cria outro gasto.")):
            $ st_decidir("st_d16_review", True)
            show st_techlead neutral at st_lugar("perto")
            st_techlead "O Davi lê isso e já sabe o que tirar do log e o que testar. Dá vontade de mandar emoldurar esse comentário."

    if not st_d16_review:
        call st_caso_review from _st_caso_review
    hide screen leitura_papel
    show st_techlead neutral at st_lugar("atras")
    show st_mobile sentado at st_lugar("digitando")
    with corte_com_gente
    st_mobile "Pô, nem vi! Botei esse log pra depurar e esqueci ele lá."
    st_mobile "E o teste do id repetido é, tipo, o motivo do PR existir. Já tô corrigindo."
    st_techlead "Antes de pôr qualquer coisa no log, pensa se você mostraria aquilo pra Bia. Se não mostraria, deixa de fora."

    $ advance_minutes(70)
    "{i}Mais tarde, chega uma notificação: Davi revisou o seu PR.{/i}"

    show st_mobile digitando at st_lugar("digitando")
    st_mobile "Teu PR tá ótimo, li em dez minutos. Só um comentário: a função se chama tratarExclusao(). Tratar como? Eu chamaria de excluirGasto()."
    st_mobile "Com nome ruim, alguém sempre acaba marcando reunião pra entender."
    if st_candidata_efetiva() == "A":
        st_mobile "E eu vi que você explicou na descrição por que o teste tá vermelho. Eu aprovo, mas ele fica ali, me olhando."

    menu (tipo="conversa"):
        "Como você responde ao review do Davi?"

        "\"Valeu, ajustei o nome.\"":
            $ add_friendship_point("st_mobile", 1)
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "Fechou! Aprovado."

        "Explico por que escolhi o nome e pergunto o que ele acha.":
            $ add_friendship_point("st_mobile", 1)
            "{i}Você responde que a função decide entre excluir e manter o gasto. Com o nome excluirGasto(), quem lê pensaria que ela sempre exclui.{/i}"
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "É, faz sentido. Fica o seu, com um comentário explicando os dois caminhos."

        "Ajusto sem responder.":
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "Tudo certo! Só me manda um \"ok\" da próxima, pra eu saber que você viu."

        "\"Ajustei. E lembrei do clube: no leitor de tela, a lixeira dizia só 'botão'.\"" (tipo="pista") if pista_tem("st_p_leitor"):
            $ pista_usar("st_p_leitor")
            $ add_friendship_point("st_mobile", 1)
            show st_mobile digitando at st_lugar("digitando")
            st_mobile "Pô, sério? Liguei o leitor de tela aqui... \"botão\". Só isso!"
            st_mobile "Põe o nome e o valor no rótulo: \"Excluir Almoço, R$ 20\". Aprovado com louvor."

    hide st_mobile
    hide st_techlead
    with dissolve

    # Quadro de rastreabilidade (docs/design/intermissoes-startup.md, seção 8):
    # depois do review, quando o teste do id repetido (T3) já existe.
    $ advance_minutes(20)
    show st_techlead thinking at st_lugar("atras")
    with dissolve
    st_techlead "Antes de mandar os dois PRs pra Lorena, vem cá comigo. A gente sempre dá uma conferida nesse quadro primeiro."
    st_techlead "Pra cada critério, a gente marca de qual requisito ele veio e qual teste cobre. Se falta uma ligação dessas, é por ali que o bug entra."
    hide st_techlead
    call rast_atividade("st_rast_exclusao") from _rast_st16
    show st_techlead neutral at st_lugar("atras")
    if rast_lacuna_achada("st_rast_exclusao"):
        st_techlead "Bem visto! Faltou um teste pra esse critério. Vamos fazer um cartão pra Lorena escrever o teste semana que vem, quando for montar o plano."
    else:
        st_techlead "Quadro conferido. Agora os PRs vão pra Lorena."
    hide st_techlead
    with dissolve

    $ set_time(17, 10)
    # Lorena chega e sai da lista de quem pode receber mensagem.
    $ set_available("st_mentora", "st_ceo", "st_estudante")

    # Ela atravessa a sala desde o sofá.
    scene bg startup_coworking_manha
    with corte_de_plano
    show st_qualidade neutral at st_anda("longe", "corredor")
    with dissolve

    st_qualidade "Cheguei! Tava no primeiro teste de usabilidade com o pessoal do primeiro ano. O segundo é sexta, e tem cadeira pra você."
    st_qualidade "Me passa os dois PRs, que eu trouxe o celular perfeito pra isso."
    "{i}Ela tira da bolsa um Android de entrada, com a tela trincada no canto e pouca memória.{/i}"
    show st_qualidade thinking at st_lugar("corredor")
    $ cam25_foco(0.32, 0.36, 1.12, t=2.4)
    st_qualidade "Vou testar com a rede lenta e depois com modo avião no meio da exclusão. E vou cancelar também, porque usuário desiste o tempo todo."
    $ cam25_sai(1.2)
    if st_oficina_gastos.get("concluido") and st_gastos_pronto():
        st_qualidade "Li o seu ensaio também. A AL-18 saiu pelo ID e a TR-09 ficou, porque ter o mesmo preço não era motivo pra excluir o transporte. Agora eu vou conferir no celular a integração do PR."
    else:
        st_qualidade "A sua bancada ainda tem pendência, e eu deixei isso separado no relatório. Esses testes no celular são da versão do PR da equipe."

    hide st_qualidade
    with dissolve
    scene bg startup_coworking_chegada
    show st_qualidade sentada at st_lugar("sentada")
    with dissolve
    $ advance_minutes(50)
    show bg startup_coworking_mesa_tarde
    hide cenario_meio
    with dissolve

    "{i}As luminárias acendem sobre a mesa longa. Lorena testa em silêncio e anota cada passo no tablet.{/i}"
    if st_brinde:
        # 41 é NO_MEIO_ZORDER: na frente da mesa, onde o notebook está pintado.
        show st_papel_brinde at st_papel_lugar zorder 41
        with dissolve
        $ cam25_foco(0.60, 0.52, 1.30, t=2.0)
        "{i}O papel do seu brinde continua no notebook, já com uma mancha de café num canto.{/i}"
        if st_brinde == "bug":
            st_qualidade "Eu falei que ia imprimir."
        else:
            st_qualidade "Esse eu não deixo ninguém tirar daí."

    show st_techlead neutral at st_lugar("ponta")
    show st_mobile sentado at st_lugar("lado")
    with dissolve
    $ cam25_foco(0.46, 0.35, 1.08, t=2.6)

    if st_candidata_efetiva() == "A":
        st_qualidade "Com a rede lenta, eu excluí o almoço de R$ 20 e o total foi pra R$ 80. Aí voltei a lista pro começo, toquei em Excluir e cancelei. O almoço sumiu do mesmo jeito."
    else:
        st_qualidade "Com a rede lenta, eu excluí o almoço de R$ 20 e o total foi pra R$ 80. Aí voltei a lista pro começo, toquei em Excluir e cancelei. O almoço ficou lá, e o total continuou em R$ 100."
    st_qualidade "Também lancei um café de R$ 5 e cortei a rede no meio do envio, igual no túnel. Quando a rede voltou, o app reenviou sozinho, e apareceu um café só!"
    if st_candidata_efetiva() == "A":
        st_qualidade "O resto passou. Pus no relatório que quem cancela perde o gasto, com o passo a passo."
        if "st_p_leitor" in pistas_usadas:
            st_qualidade "E o leitor de tela fala \"Excluir Almoço, R$ 20\". O Davi disse que a ideia veio do clube. A Joana vai gostar de saber."
            $ add_friendship_point("st_qualidade", 0.5)
    elif "st_p_leitor" in pistas_usadas:
        st_qualidade "Oxe, passou tudo! E o leitor de tela fala \"Excluir Almoço, R$ 20\". O Davi disse que a ideia veio do clube. A Joana vai gostar de saber."
        $ add_friendship_point("st_qualidade", 0.5)
    else:
        st_qualidade "Oxe, passou tudo! E o leitor de tela já fala \"Excluir Almoço, R$ 20\", em vez de só \"botão\"."

    if st_candidata_efetiva() == "A":
        st_techlead "Isso o teste de vocês já tinha avisado de manhã. Tá escrito, então não é surpresa. Mas continua sendo defeito."
    elif st_abordagem_primeira == "teste_pr":
        st_mobile "Os testes da manhã já tinham pegado o cancelamento antes de chegar na Lorena. Sobrou tempo até pra eu errar o meu log."
    else:
        st_techlead "A gente perdeu meio dia de manhã, mas ganhou de volta com os testes. A Lorena não achou nada pra devolver."

    $ cam25_sai()
    st_techlead "E olha que ninguém precisou virar a noite! Com os testes e um PR pequeno assim, deu tempo até de revisar tudo."

    hide st_papel_brinde
    # Caso opcional da reserva: mesma ideia do cancelamento, em outro contexto.
    hide st_mobile
    hide st_techlead
    with dissolve
    call st_reserva_transferencia from _st16_reserva_transferencia

    $ st_checar_conquistas()

    hide st_mobile
    hide st_qualidade
    hide st_techlead
    with dissolve

    # Tempo livre da semana 6, no mesmo dia (terça, 18h-21h).
    call im_intermissao(6) from _im_startup_s6

    stop music fadeout 1.0
    play music music_home_reflecting fadein 1.5
    $ time_at_least(21, 30)
    scene bg quarto_noite
    with fade
    $ set_available("all")

    "{i}Em casa, você deixa a mochila na cadeira e abre o beta no celular.{/i}"
    "{i}Você lembra do lanche de R$ 7 que apareceu duas vezes quando o sinal voltou. Agora tem um teste no PR para conferir isso.{/i}"
    call st_rafa_cozinha from _st16_rafa_cozinha
    scene bg quarto_noite
    with dissolve
    call recado_chegando from _recado_st_s6
    "{i}Os dois recibos da cozinha ainda estão na sua cabeça. Você abre os contatos da equipe. Quem costuma dividir as contas de casa pelo celular?{/i}"

    call screen contacts_screen

    call st_rafa_quarta from _st16_rafa_quarta
    call joice_projeto_startup from _joice_projeto_startup
    # A sexta da mesma semana: Vinícius e o app feito em duas noites. O dia fica até o fim da cena.
    $ cena_dia("sexta")
    call st_16b_duas_noites from _st_16b_duas_noites
    $ rw_player_pause(end_day=True)
    stop music fadeout 1.5
    scene black
    show ultima_imagem st_6
    with fade

    "{i}Fim da Semana 6\n\nO semestre está chegando. Ninguém sabe ainda se o app aguenta os calouros todos de uma vez.{/i}"
    hide ultima_imagem
    with dissolve

    window hide
    pause 1.0

    return


label st_caso_review:
    $ leitura_enganos = []
    hide st_mobile
    show st_techlead thinking at st_lugar("perto")
    show screen leitura_papel(_("No túnel"), _("A Bia lançou um almoço.\nO celular enviou duas vezes."))
    with dissolve

label st_caso_review.pergunta:
    menu (tipo="trabalho", questao="st_d16_review", coluna=LEITURA_OPCOES):
        st_techlead "Cada envio chega no servidor com um código. Depois do túnel, o que você quer encontrar lá?"
        "Códigos A7 e A7, um gasto." (ajuda=True, orientacao=_("Os dois envios são do mesmo almoço, então levam o mesmo código. O servidor reconhece a repetição e guarda um gasto só.")):
            $ leitura_certo()
            show st_techlead neutral at st_lugar("perto")
            st_techlead "Então é esse o teste que falta. E no log, id e estado do envio já bastam pra gente achar o erro."
        "Códigos A7 e A7, dois gastos.":
            if leitura_errar("guardou_dois"):
                jump st_caso_review.outra_vez
            st_techlead "O código é o mesmo, e o servidor guardou duas vezes. É o almoço dobrado de novo."
            jump st_caso_review.pergunta
        "Códigos A7 e B2, dois gastos.":
            if leitura_errar("dois_codigos"):
                jump st_caso_review.outra_vez
            st_techlead "Com dois códigos diferentes, o servidor entende que são dois almoços. Ela almoçou uma vez."
            jump st_caso_review.pergunta
    return

label st_caso_review.outra_vez:
    if leitura_dica():
        st_techlead "Vai por partes. Quantas vezes ela almoçou? Depois compara os códigos."
    else:
        call leitura_lembrar from _st_lembrar_review
    jump st_caso_review.pergunta


# P13: o brinde da semana 4, preso no notebook da mesa da semana 5 em diante.
define ST_BRINDES = {
    "mil": _("Aos mil, e aos que vão continuar usando."),
    "time": _("Ao time que me recebeu tão bem."),
    "bug": _("Ao próximo bug que a gente vai achar antes do usuário."),
}

init python:
    def st_papel(frase):
        return Fixed(Solid("#f7f1df"), Transform(Solid("#d8c58acc"), xysize=(44, 14), pos=(53, 0)),
            Text(frase, font="DejaVuSans.ttf", size=15, color="#2b2438", text_align=0.5, xmaximum=136, align=(0.5, 0.62), outlines=[]), xysize=(150, 96))

image st_papel_brinde = ConditionSwitch("st_brinde == 'mil'", st_papel(ST_BRINDES["mil"]),
    "st_brinde == 'time'", st_papel(ST_BRINDES["time"]), "True", st_papel(ST_BRINDES["bug"]))

transform st_papel_lugar:
    subpixel True
    anchor (0.5, 0.5)
    pos (1172, 596)
    rotate -3
    rotate_pad False
