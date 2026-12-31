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
        st_mobile "Pera. Tá com olheira de sprint, hein? Toma, café forte da copa. E hoje é um PR pequeno, nada de maratona."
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

    st_techlead "Veja bem, obra começa pela fundação, não pela pintura. Por onde você começa esse cartão?"

    menu (tipo="trabalho", questao="st_d16_abordagem"):
        "Como você implementa o cartão?"

        "Escrevo primeiro os testes do critério e do caso limite (R$ 100 vira R$ 80, e cancelar mantém R$ 100) e abro um PR pequeno." (ajuda=True, orientacao=_("Testar a confirmação e o cancelamento primeiro registra o resultado esperado antes da implementação. Um PR pequeno permite revisar essa mudança e localizar a causa se algum caso falhar.")):
            $ st_escolher_abordagem("teste_pr")
            show st_techlead neutral at st_lugar("atras")
            st_techlead "Gosto disso. O teste é a planta da casa, ele diz o que tem que ficar de pé antes de você pôr o primeiro tijolo."
            st_mobile "E PR pequeno eu reviso hoje mesmo. Fechou."

        "Codifico rápido e testo depois no celular do Davi.":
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

    show st_mobile sentado at st_lugar("digitando")
    with dissolve
    st_mobile "Nessa hora, vermelho é bom! Prova que o teste testa alguma coisa."
    st_mobile "Separei uma bancada com dados fictícios. O recibo é um só, mas AL-17 e AL-18 repetem o almoço. Já o transporte tem o mesmo preço e tá certo."
    st_mobile "Na versão antiga, o erro tá na hora de remover. Você pode abrir, cancelar, confirmar e desfazer, e depois comparar os casos no candidato."
    if universidade_estado_tema("criterio", "startup") == "preparada":
        menu:
            "Reler a pergunta da aula antes de abrir a bancada.":
                if universidade_caderno["startup"]["criterio"]["ideia"] == "resposta_visivel":
                    "Na margem da folha você lê: “A tela diz que cancelou. O que a lista e o total da Bia mostram?”"
                else:
                    "Na margem da folha você lê: “O que acontece com o almoço e com o total quando eu comparo a lista antes e depois de cancelar?”"
            "Abrir a bancada.":
                pass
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
    "{i}Você procura nos testes. Há o caminho feliz: um lançamento enviado uma vez. Não há nenhum teste que envie o mesmo id duas vezes, justamente o caso do túnel.{/i}"

    show st_techlead thinking at st_lugar("atras")
    $ cam25_foco(0.65, 0.35, 1.10, t=1.6)
    st_techlead "Nem olha pra mim. Hoje quem revisa é você."

    $ cam25_sai()
    menu (tipo="trabalho", questao="st_d16_review"):
        "Que comentário você deixa no PR do Davi?"

        "O log grava e-mail, descrição e valor do gasto, que são dados pessoais. Sugiro registrar só o id e o status, e incluir um teste enviando o mesmo id duas vezes." (ajuda=True, orientacao=_("O log expõe dados pessoais que não são necessários para diagnosticar a operação. Identificador e status reduzem essa exposição; repetir o mesmo ID no teste verifica se o envio duplicado cria outro gasto.")):
            $ st_decidir("st_d16_review", True)
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "Pô, nem vi! Botei esse log pra depurar e esqueci ele lá."
            st_mobile "E o teste do id repetido é, tipo, o motivo do PR existir. Já tô corrigindo."
            show st_techlead neutral at st_lugar("atras")
            st_techlead "Disse o problema, o motivo e ainda como arrumar. Dá vontade de mandar emoldurar esse comentário."

        "Aprovo: o CI passou e o Davi tem mais experiência.":
            $ st_decidir("st_d16_review", False)
            show st_techlead serious at st_lugar("atras")
            st_techlead "O CI passou porque ninguém escreveu o teste que ia falhar. Ele só confere o que a gente pede."
            st_techlead "E esse log ia pro serviço de monitoramento, fora da nossa base. É dado financeiro de mil estudantes num lugar que ninguém controla."

        "Comento \"isso está estranho, refaz\".":
            $ st_decidir("st_d16_review", False)
            show st_mobile sentado at st_lugar("digitando")
            st_mobile "Estranho onde? Se você não me diz o problema nem o motivo, eu fico no chute."
            st_mobile "Aí eu refaço tudo e o log pode continuar lá, do mesmo jeito."

    if not st_d16_review:
        show st_techlead neutral at st_lugar("atras")
        st_techlead "Lê aqui comigo. Essa linha do log, o que é que ela grava sobre a Bia?"
        st_techlead "E o túnel: qual teste ia mostrar que o mesmo lançamento, chegando duas vezes, vira um gasto só?"

        menu (tipo="trabalho", questao="st_d16_review"):
            "Como você reescreve o comentário?"

            "Aponto a linha, explico o risco e sugiro a correção." (ajuda=True, orientacao=_("O log expõe dados pessoais que não são necessários para diagnosticar a operação. Identificador e status reduzem essa exposição; repetir o mesmo ID no teste verifica se o envio duplicado cria outro gasto.")):
                "{i}Você escreve: \"Linha 42: o log grava e-mail, descrição e valor do gasto. São dados pessoais e iriam para o monitoramento. Sugestão: registrar só o id e o status. Falta também um teste que envie o mesmo id duas vezes.\"{/i}"
                show st_mobile sentado at st_lugar("digitando")
                st_mobile "Agora sim! Já sei onde é, por que é um problema e o que eu tenho que fazer. Corrigindo."

    show st_techlead neutral at st_lugar("atras")
    st_techlead "E guarda essa: se você não mostraria pra Bia, não põe no log."

    $ advance_minutes(70)
    "{i}Mais tarde, chega uma notificação: Davi revisou o seu PR.{/i}"

    show st_mobile digitando at st_lugar("digitando")
    st_mobile "Teu PR tá ótimo, li em dez minutos. Só um comentário: a função se chama tratarExclusao(). Tratar como? Eu chamaria de excluirGasto()."
    st_mobile "Com nome ruim, alguém sempre acaba marcando reunião pra entender."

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
    st_techlead "Antes de os dois PRs irem pra Lorena, tem um hábito da casa: o quadro."
    st_techlead "Pra cada critério, a gente marca de qual requisito ele veio e qual teste cobre. Se falta uma ligação dessas, é por ali que o bug entra."
    hide st_techlead
    call rast_atividade("st_rast_exclusao") from _rast_st16
    show st_techlead neutral at st_lugar("atras")
    if rast_lacuna_achada("st_rast_exclusao"):
        st_techlead "Bem visto! Critério sem teste é porta destrancada. Vira cartão, e a Lorena escreve esse teste semana que vem, junto com o plano."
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
    scene bg startup_coworking_mesa_tarde
    show st_qualidade sentada at st_lugar("sentada")
    with dissolve

    "{i}As luminárias acendem sobre a mesa longa. Lorena testa em silêncio e anota cada passo no tablet.{/i}"

    show st_techlead neutral at st_lugar("ponta")
    show st_mobile sentado at st_lugar("lado")
    with dissolve
    $ cam25_foco(0.46, 0.35, 1.08, t=2.6)

    st_qualidade "Com a rede lenta, eu excluí o almoço de R$ 20 e o total foi pra R$ 80. Aí voltei a lista pro começo, toquei em Excluir e cancelei. O almoço ficou lá, e o total continuou em R$ 100."
    st_qualidade "Também lancei um café de R$ 5 e cortei a rede no meio do envio, igual no túnel. Quando a rede voltou, o app reenviou sozinho, e apareceu um café só!"
    if "st_p_leitor" in pistas_usadas:
        st_qualidade "Oxe, passou tudo! E o leitor de tela fala \"Excluir Almoço, R$ 20\". O Davi disse que a ideia veio do clube. A Joana vai gostar de saber."
        $ add_friendship_point("st_qualidade", 0.5)
    else:
        st_qualidade "Oxe, passou tudo! E o leitor de tela já fala \"Excluir Almoço, R$ 20\", em vez de só \"botão\"."

    if st_abordagem_primeira == "teste_pr":
        st_mobile "Os testes da manhã já tinham pegado o cancelamento antes de chegar na Lorena. Sobrou tempo até pra eu errar o meu log."
    else:
        st_techlead "A gente perdeu meio dia de manhã, mas ganhou de volta com os testes. A Lorena não achou nada pra devolver."

    $ cam25_sai()
    st_techlead "E ninguém precisou virar a noite, hein? Foi teste, PR pequeno e revisão."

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
    "{i}O resto da semana segue no mesmo ritmo: um cartão de cada vez, um PR pequeno de cada vez.{/i}"
    call recado_chegando from _recado_st_s6
    "{i}Ainda tem gente online. Talvez valha mandar uma mensagem para alguém.{/i}"

    call screen contacts_screen

    call joice_projeto_startup from _joice_projeto_startup
    # A sexta da mesma semana: Vinícius e o app feito em duas noites.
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
