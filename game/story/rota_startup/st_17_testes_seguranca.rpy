# st_17_testes_seguranca.rpy
# Rota Startup, ato 5, semana 7 (quarta). Fonte: docs/rotas/startup.md, st_17.
# Pirâmide de testes, teste de carga, token do Open Finance e exclusão de conta.

label st_17_testes_seguranca:
    # Lorena e Otávio estão na sala.
    $ set_available("st_mentora", "st_mobile", "st_ceo", "st_estudante")
    $ set_time(9, 0)

    play music music_office_concentrated_2 fadein 1.0
    $ telas_etapa = "plano"
    scene bg startup_coworking_manha
    with fade

    "{i}Semana 7, quarta-feira. Falta uma semana para o começo do semestre. No quadro Kanban, a coluna \"Revisão\" está cheia e a \"Fazendo\" quase vazia.{/i}"
    scene bg startup_coworking_chegada
    show st_techlead sentado at st_lugar("ponta_sentada")
    show st_qualidade sentada at st_lugar("lado")
    if st_brinde:
        show st_papel_brinde at st_papel_lugar zorder 41
    with corte_de_plano
    $ cam25_foco(0.66, 0.35, 1.10, t=0)
    $ cam25_foco(0.34, 0.35, 1.10, t=5.0)
    "{i}Lorena já está na mesa longa, com o tablet apoiado numa pilha de livros e três celulares de teste em fila. Otávio, na ponta, lê alguma coisa com a caneca na mão.{/i}"

    $ cam25_sai()
    st_qualidade "Bom dia! Senta aqui, que hoje é dia de plano de testes, e eu trouxe desenho."
    st_qualidade "E uma notícia boa: o conserto do almoço repetido entrou no beta na quinta passada. Agora dá pra medir se o pessoal volta mais."
    if _fetapa("robo", "preparar"):
        "{i}Você conta à [NOME_ST_QUALIDADE] como era ser o robô da [NOME_YASMIN]. Ela escrevia BOTA e você tinha que descobrir onde deixar o pote de lápis.{/i}"
        st_qualidade "Oxe, eu tenho um desses aqui! Tá escrito ‘confere o total’. Se eu não botar o valor que eu espero, qualquer número serve."
    if st_oficina_gastos:
        if st_oficina_gastos.get("concluido") and st_gastos_pronto():
            st_qualidade "O rastro da sua bancada continua valendo: cancelar, confirmar pelo ID e desfazer. Só que ele cobre a amostra. Hoje a gente testa também rede, carga e segurança."
        else:
            st_qualidade "Anotei o que falta na sua bancada de exclusão. Tem que rodar os três casos nessa versão antes de dizer que passou. Os testes do PR ficam à parte."
    if st_candidata_efetiva() == "A":
        st_qualidade "E tá escrito no plano: na versão que vai pra loja, quem cancela ainda perde o gasto. Consertar isso ficou pra depois."
    if energia_cansaco():
        st_qualidade "Tô vendo esse cansaço daqui! Bebe uma água, a gente começa pelo que é rápido, e hoje ninguém fica depois das seis."
    show st_qualidade sentada at st_lugar("lado")
    "{i}Ela vira o tablet. Na tela, um triângulo dividido em três faixas.{/i}"
    st_qualidade "Primeiro, a base: muito teste de unidade. É rápido e roda a cada PR. É ali que mora o \"R$ 100 vira R$ 80\" que você escreveu."
    st_qualidade "Segundo, o meio: alguns testes de integração, com o app falando com a API de verdade. É onde a gente pega o id repetido chegando duas vezes."
    st_qualidade "E terceiro, o topo: uns poucos testes de ponta a ponta no celular. Eles são lentos e quebram à toa, então a gente só faz pros caminhos que não podem falhar."
    st_qualidade "E tem o que fica fora do triângulo: teste exploratório em modo avião, leitor de tela no botão Excluir e um teste de carga."
    if rast_lacuna_achada("st_rast_exclusao"):
        st_qualidade "Ah, e o C4, que você achou no quadro? Falta testar o total depois da sincronização. Eu escrevo à tarde, depois do exploratório."
    st_qualidade "O teste de carga é seu. Quarta que vem o semestre começa, e eu fiz a conta com o Otávio: num dia comum são três mil lançamentos. Na quarta, a gente espera trinta mil."
    call pista_lembrar("st_p_conexoes") from _pl_st17_carga

    hide st_papel_brinde
    hide st_techlead
    show st_qualidade sentada at st_lugar("ponta_sentada")
    show screen leitura_papel(_("Meta da lista"), _("Abrir em até 2 segundos em 95 de cada 100 vezes.\nDia comum: 3 mil lançamentos.\nQuarta: 30 mil, quase tudo no almoço."))
    with corte_com_gente
    st_qualidade "A meta quer dizer o seguinte: de cada cem vezes que alguém abre a lista, só cinco podem passar de dois segundos. E isso num celular baratinho, no 4G."
    menu (tipo="trabalho", questao="st_d17_carga", coluna=LEITURA_OPCOES):
        "Como montar o teste de carga?"

        "Trinta mil no dia, medindo o tempo.":
            $ st_decidir("st_d17_carga", False)
            hide st_qualidade
            show st_techlead sentado at st_lugar("ponta_sentada")
            with dissolve
            st_techlead "Espalhado, o banco nem sente. O problema é todo mundo chegar na mesma hora."
            st_techlead "Se mil funções abrem conexão ao mesmo tempo, elas derrubam o banco. É como abrir mil torneiras numa casa com um cano só."

        "Trinta mil no almoço, medindo o tempo." (ajuda=True, orientacao=_("O teste precisa reproduzir volume e concentração do almoço, quando o problema acontece. Medir a abertura da lista contra a meta de dois segundos verifica desempenho sob esse cenário, não apenas em uso vazio.")):
            $ st_decidir("st_d17_carga", True)
            show st_qualidade sentada at st_lugar("ponta_sentada")
            st_qualidade "Isso! A gente simula a quantidade que espera receber bem na hora do almoço. E com a meta dá pra conferir o resultado sem ficar discutindo se foi rápido ou devagar."
            st_qualidade "O bandejão abre às 11h30, e é ali que todo mundo lança o almoço ao mesmo tempo."

        "Três mil por hora, contando os erros.":
            $ st_decidir("st_d17_carga", False)
            show st_qualidade sentada at st_lugar("ponta_sentada")
            st_qualidade "Três mil a gente já recebe num dia comum. E se a lista ficar lenta sem dar erro, esse teste nem percebe."

    if not st_d17_carga:
        call st_caso_carga from _st_caso_carga
    hide screen leitura_papel
    show st_techlead sentado at st_lugar("ponta_sentada")
    show st_qualidade sentada at st_lugar("lado")
    with corte_com_gente

    if st_d17_carga:
        $ advance_minutes(100)
        "{i}O teste roda enquanto vocês seguem com a lista. Às 10h40, no meio do almoço simulado, o gráfico do banco encosta no teto.{/i}"
        show st_techlead sentado at st_lugar("ponta_sentada")
        st_techlead "Limite de conexões, era bem isso que eu temia. Melhor descobrir hoje do que na quarta que vem."
        st_techlead "Vou pôr um limite nas funções. Elas esperam a vez e não afogam o banco."
    else:
        $ advance_minutes(60)

    # Otávio se levanta: a conversa passa a ser dele.
    hide st_techlead
    with dissolve
    show st_techlead neutral at st_lugar("ponta")
    with dissolve
    $ cam25_foco(0.76, 0.32, 1.10, t=2.0)
    st_techlead "Agora vem a parte que me dá mais medo."

    if st_acordo_opcao == "investigar_agora":
        st_techlead "A investigação da parceria terminou. A importação bancária não entra na 1.0, mas a gente já deixa o desenho dela pronto, e ele começa pela segurança."
    else:
        st_techlead "A importação bancária ainda é só um protótipo, fica de fora da 1.0. Mesmo assim, antes de programar, eu já quero saber onde a gente vai guardar a chave de acesso."

    st_techlead "A Bia nunca digita a senha do banco no nosso app. Nunca! O app manda ela pro próprio banco, e é lá que ela autoriza o que vai compartilhar, pra quê e por quanto tempo."
    st_techlead "Isso é o consentimento do Open Finance. Tem finalidade, tem prazo, e ela pode revogar quando quiser."
    $ cam25_sai()
    st_techlead "Em troca, a gente recebe um token, que é uma chave temporária. Ela só abre o extrato, e só pelo tempo combinado. A pergunta é onde a gente guarda essa chave."

    hide st_qualidade
    show screen leitura_papel(_("O acordo com a Bia"), _("A senha do banco fica com ela. O token do aplicativo só abre o extrato, e só pelo tempo combinado."))
    with dissolve
    menu (tipo="trabalho", questao="st_d17_token", coluna=LEITURA_OPCOES):
        "Onde guardar o token de acesso da importação bancária?"

        "Na área de chaves do sistema." (ajuda=True, orientacao=_("O cofre do sistema do celular protege o token melhor que um campo comum do aplicativo. A chave tem prazo curto e só dá o acesso que a Bia autorizou no banco. O app não deve pedir a senha dela.")):
            $ st_decidir("st_d17_token", True)

        "Num arquivo de texto do aplicativo.":
            $ st_decidir("st_d17_token", False)
            show st_techlead serious at st_lugar("ponta")
            st_techlead "Esse arquivo é texto comum, sem proteção nenhuma. Se alguém ler uma cópia dele, pode ver o extrato da Bia."

        "No nosso servidor, com a senha dela.":
            $ st_decidir("st_d17_token", False)
            show st_techlead serious at st_lugar("ponta")
            st_techlead "Aí a gente teria que pedir a senha. O Open Finance existe justamente pra ninguém precisar dela."
            st_techlead "Guardar senha de banco é o pior risco que a gente podia criar. E acaba com a confiança que a Bia pede desde a entrevista."

    if not st_d17_token:
        call st_caso_token from _st_caso_token
    show st_techlead neutral at st_lugar("ponta")
    st_techlead "Isso. Essa área é o cofre do celular, feito pra guardar chave. E, se a Bia perder o aparelho, ela revoga no banco, e a chave não abre mais nada."
    hide screen leitura_papel
    with dissolve

    $ advance_minutes(25)
    "{i}Seu celular vibra. É a Bia.{/i}"

    call mensagem_recebida_entrada("st_estudante") from _feedback_st_17_testes_seguranca_128
    show st_estudante portrait at retrato_remoto
    with dissolve
    st_estudante "(mensagem) Oi! Uma amiga da república perguntou e eu fiquei sem saber. Se eu apagar minha conta, meus gastos somem mesmo?"
    $ papo_guardar("st_estudante", "chega:st_s7_conta")
    hide st_estudante
    with dissolve

    show st_qualidade sentada at st_lugar("lado")
    st_qualidade "Ótima pergunta! E não adianta só responder, o app tem que fazer. O que acontece quando ela apaga a conta?"

    menu (tipo="trabalho", questao="st_d17_exclusao"):
        "O que acontece quando a Bia apaga a conta?"

        "Apagar a conta e os dados financeiros no prazo do RNF02, revogar os consentimentos que houver, guardar só o que a lei exige e explicar isso à Bia." (ajuda=True, orientacao=_("Excluir só na tela deixa cópias e acessos ativos. O procedimento combinado precisa tratar aparelho, servidor e consentimentos, observando o prazo registrado e explicando o que ainda precisa ser mantido.")):
            $ st_decidir("st_d17_exclusao", True)
            st_techlead "Exato. Em até 15 dias, como tá no RNF02. Se tiver consentimento com banco, ele é revogado junto. Só fica o que a lei manda guardar, tipo os registros de acesso, e mais nada."
            st_qualidade "E a gente diz isso pra ela na tela de exclusão, com essas mesmas palavras. Se tá prometido ali, tem que cumprir."

        "Desativar a conta da Bia e continuar usando os gastos dela para medir como o pessoal usa o aplicativo.":
            $ st_decidir("st_d17_exclusao", False)
            show st_techlead serious at st_lugar("ponta")
            st_techlead "Isso vai contra o RNF02 e a LGPD. Lembra da inspeção? O conflito foi bem esse."
            st_techlead "E as lojas exigem que app com cadastro deixe a pessoa excluir a conta de verdade. Sem isso, a 1.0 nem passa na revisão."

        "Apagar a conta e os gastos só do celular da Bia, onde ela abre o aplicativo para conferir o total do mês.":
            $ st_decidir("st_d17_exclusao", False)
            show st_qualidade sentada at st_lugar("lado")
            st_qualidade "Mas no servidor continua tudo! Ela acha que apagou, e não apagou."
            st_qualidade "Isso é pior do que nem ter o botão."

    if not st_d17_exclusao:
        show st_techlead thinking at st_lugar("ponta")
        st_techlead "Olha onde tá cada coisa. Os gastos da Bia ficam no celular e no servidor. Se um dia ela importar o extrato, tem também o consentimento no banco. E a lei manda guardar os registros de acesso por seis meses, é o Marco Civil, e quase nada além disso."

        menu (tipo="trabalho", questao="st_d17_exclusao"):
            "Como fica a exclusão de conta?"

            "Apago nos dois lugares, revogo o consentimento, se houver, e confirmo para a Bia." (ajuda=True, orientacao=_("Excluir só na tela deixa cópias e acessos ativos. O procedimento combinado precisa tratar aparelho, servidor e consentimentos, observando o prazo registrado e explicando o que ainda precisa ser mantido.")):
                show st_techlead neutral at st_lugar("ponta")
                st_techlead "Isso. E vira uma tela de verdade: Configurações, Minha conta, Excluir conta. Com o prazo escrito lá."

    "{i}Você responde à Bia: a conta e os gastos são apagados em até 15 dias, qualquer autorização de banco é cancelada junto, e o app vai mostrar isso antes de ela confirmar.{/i}"
    $ papo_responder("st_estudante", "st_s7_conta:eu", _("Somem, sim. A conta e os gastos são apagados em até 15 dias, e qualquer autorização de banco é cancelada junto. O app vai mostrar isso antes de você confirmar."))

    call mensagem_recebida_entrada("st_estudante") from _feedback_st_17_testes_seguranca_170
    show st_estudante portrait at retrato_remoto
    with dissolve
    st_estudante "(mensagem) Égua, que bom. Então apaga de verdade. Posso falar pras meninas sem medo."
    $ papo_guardar("st_estudante", "st_s7_conta:2")
    call st_aviso_bia from _st17_aviso_bia
    hide st_estudante
    with dissolve

    $ registrar("st_reg_lgpd")
    $ st_checar_conquistas()

    st_techlead "Esses dados são da Bia, a gente só tá tomando conta. Então guarda o mínimo, e com cuidado, porque uma hora ela pode pedir de volta."

    hide st_qualidade
    hide st_techlead
    with dissolve

    # Tempo livre da semana 7, no almoço (quarta, 11h30-14h30).
    call im_intermissao(7) from _im_startup_s7

    # O teste exploratório é na bancada da janela.
    scene bg startup_coworking_janela
    show st_qualidade sentada at st_lugar("digitando")
    with dissolve
    $ time_at_least(14, 30)

    if not st_d17_carga:
        "{i}O teste de carga, agora no volume do almoço, acaba de terminar: o banco chega ao limite de conexões. Otávio anota o ajuste na fila da semana que vem.{/i}"
    "{i}À tarde, Lorena passa para o teste exploratório. Liga e desliga o modo avião, lança, exclui, confere o total.{/i}"
    $ time_at_least(15, 20)
    "{i}Às 15h20, ela para.{/i}"

    $ cam25_foco(0.40, 0.35, 1.10, t=1.6)
    st_qualidade "Achei uma! Lancei o bandejão, R$ 4,50, em modo avião, e depois liguei a rede. O gasto aparece na lista, mas o total continua o de antes."
    st_qualidade "Só atualiza se eu fechar e abrir o app. Pra Bia, é o \"meu total tá errado\" de novo."
    if not rast_lacuna_achada("st_rast_exclusao"):
        st_qualidade "Oxe, espera! Lembra do quadro da semana passada? O C4 era o total depois da sincronização offline, e nenhum teste cobria. O bug tava bem ali."

    $ cam25_sai()
    if ligacoes.get("davi_s6") == "total":
        "{i}Você manda uma mensagem pro [NOME_ST_MOBILE] contando o que aconteceu com o total.{/i}"
        $ papo_responder("st_mobile", "st_s7_davi:eu", _("A Lorena achou um erro: o gasto entra na lista, mas o total só muda depois de fechar e abrir o app"))
        call mensagem_recebida_entrada("st_mobile") from _st17_ligacao_davi
        if "davi_s6" in ligacoes_mudaram:
            st_mobile "(mensagem) pô, eu vi isso no domingo. vc até perguntou. eu botei a culpa no túnel"
        else:
            st_mobile "(mensagem) pô, eu vi isso no sábado. vc até perguntou. eu botei a culpa no túnel"
        $ papo_guardar("st_mobile", "chega:st_s7_davi")
        "{i}Você vira a tela pra [NOME_ST_QUALIDADE] ler.{/i}"
        st_qualidade "Ele viu? Primeiro eu brigo com o túnel, segundo eu brigo com ele."
    menu (tipo="conversa"):
        "Como você ataca o bug do modo avião?"

        "Peço à Lorena para reproduzirmos juntos.":
            $ add_friendship_point("st_qualidade", 1)
            show st_qualidade sentada at st_lugar("digitando")
            st_qualidade "Bora! Eu te mostro o que eu fiz, o que aconteceu e o que eu esperava que acontecesse."
            "{i}Na terceira tentativa vocês veem o padrão: a sincronização termina, mas a tela do total não fica sabendo. Ela só calcula quando abre.{/i}"
            "{i}Você faz o total recalcular quando a sincronização termina e escreve um teste para esse caminho. Às 18h, o bandejão aparece e o total sobe na hora.{/i}"
            st_qualidade "Com o passo a passo na mão, metade do trabalho já tava feita."
            $ set_time(18, 30)

        "Peço ao Otávio para olhar os logs da sincronização comigo.":
            $ add_friendship_point("st_techlead", 1)
            show st_techlead neutral at st_lugar("atras")
            with dissolve
            st_techlead "Vamos ver. E repara que, graças ao seu review, o log só tem id e status. Dá pra ler sem ver a vida de ninguém."
            "{i}Os logs mostram que o gasto chega ao servidor e volta confirmado. O problema está no celular: a tela do total não escuta o fim da sincronização.{/i}"
            "{i}Você faz o total recalcular nesse momento e escreve um teste para esse caminho. Às 18h, o bug está corrigido.{/i}"
            st_techlead "Viu? O log contou o que aconteceu, e a gente nem precisou saber de quem era o gasto."
            $ set_time(18, 30)

        "Tento resolver por conta própria até tarde.":
            "{i}Você mergulha no código. Lorena vai embora às 18h, Otávio logo depois. A luz laranja some das janelas.{/i}"
            scene bg startup_coworking_noite
            with dissolve
            $ set_time(20, 0)
            $ energia_gastar(2, _("ficou até tarde sozinho"))
            $ im_hora_extra_somar(60)
            # Se os lugares da semana já têm dono, Lorena deixa um papel em vez de escrever.
            if not recados_cabe():
                "{i}Às 20h, o bug continua lá. Debaixo da sua caneca tem um post-it da Lorena: “Pode me chamar mais cedo, viu? A gente também aprende a hora de pedir ajuda. Amanhã às 9h a gente reproduz junto”.{/i}"
            else:
                "{i}Às 20h, o bug continua lá. O celular vibra.{/i}"
                call mensagem_recebida_entrada("st_qualidade") from _feedback_st_17_testes_seguranca_233
                show st_qualidade portrait at retrato_remoto
                with dissolve
                st_qualidade "(mensagem) Ainda aí? Pode me chamar mais cedo, viu? A gente também aprende a hora de pedir ajuda. Amanhã às 9h a gente reproduz o erro junto."
                $ papo_guardar("st_qualidade", "chega:st_s7_ainda")
                hide st_qualidade
                with dissolve
            "{i}Você fecha o notebook e pega a mochila. O bug fica para amanhã, agora com companhia.{/i}"
            $ st_bug_adiado = True

        "Rodar o teste que você pediu na semana passada" (tipo="pista") if rast_lacuna_achada("st_rast_exclusao"):
            $ add_friendship_point("st_qualidade", 0.5)
            "{i}A Lorena tinha acabado de escrever o teste do C4. Ele falha em três segundos, sempre no mesmo passo: a sincronização termina e a tela do total não fica sabendo.{/i}"
            "{i}Às 16h, o total sobe na hora e o teste fica verde. Ele fica no conjunto de testes de vez.{/i}"
            st_qualidade "Se esse bug voltar, o teste pega. E ainda sobrou a tarde pro leitor de tela."
            $ set_time(18, 30)

        "Peço os logs ao Otávio e conferimos também o relatório de falhas que mandava o e-mail" (tipo="pista") if pista_tem("st_p_logs"):
            $ pista_usar("st_p_logs")
            $ add_friendship_point("st_techlead", 1)
            show st_techlead neutral at st_lugar("atras")
            with dissolve
            "{i}Os logs mostram que o gasto chega ao servidor e volta confirmado. O problema está no celular: a tela do total não escuta o fim da sincronização.{/i}"
            "{i}Você faz o total recalcular nesse momento e escreve um teste para esse caminho. Enquanto isso, Otávio abre o relatório de falhas do app.{/i}"
            st_techlead "E o relatório de falhas... Olha aí, o e-mail vai em cada erro, direto pro monitoramento. O log o Davi limpou, mas esse aqui ficou."
            st_techlead "Vou corrigir agora, antes da 1.0. Esse e-mail nem precisava sair do app."
            "{i}Às 18h, o bug está corrigido e o relatório de falhas passa a mandar só o tipo do erro e a versão do app.{/i}"
            $ set_time(18, 30)

    if sol_baixo():
        show bg startup_coworking_janela_tarde
        # A bancada acompanha a luz da janela, sem tirar as pessoas de cena.
        hide cenario_meio
        with dissolve
    call st_17_envio_atrasa from _st17_envio_atrasa
    call encontro_vinicius from _st17_encontro_vinicius

    stop music fadeout 1.0
    play music music_home_reflecting fadein 1.5
    scene bg quarto_noite
    with fade
    $ advance_minutes(30)
    $ set_available("all")

    "{i}Em casa, você pensa na pergunta da Bia. Uma frase curta, de quem só quer ter certeza.{/i}"
    "{i}Na faculdade, você estudou a LGPD para uma prova. Hoje precisou dela para responder a uma estudante que queria saber se os gastos somem mesmo.{/i}"
    call recado_chegando from _recado_st_s7
    "{i}Você abre o Papo para reler a resposta que mandou à [NOME_ST_ESTUDANTE]. Lá estão os quinze dias que ela vai contar para as amigas.{/i}"

    call screen contacts_screen

    $ rw_player_pause(end_day=True)
    stop music fadeout 1.5
    scene black
    with fade

    $ telas_etapa = "teste"
    # A semana termina aqui: o dia fica depois da chamada.
    $ cena_dia("quinta")
    call st_17_envio_quinta from _st17_envio_quinta
    $ st_enviar_revisao()

    show ultima_imagem st_7
    with dissolve
    "{i}Fim da Semana 7\n\nO total está certo e a 1.0 foi para as lojas. Agora é esperar a aprovação.{/i}"
    hide ultima_imagem
    with dissolve

    window hide
    pause 1.0

    return


# O plano era enviar na quarta. O post-it só aparece para quem ajudou o Davi no almoço.
label st_17_envio_atrasa:
    if st_bug_adiado:
        return
    if im_ja_feita(7, "ajudar", "sala_vidro", "st_mobile"):
        "{i}O total está certo, mas o dia acabou. Davi risca \"hoje\" do post-it e escreve \"amanhã\".{/i}"
    else:
        "{i}O total está certo, mas o dia acabou. O envio da 1.0 fica para amanhã.{/i}"
    return

label st_17_envio_quinta:
    $ set_time(9, 0)
    if st_bug_adiado:
        "{i}Na quinta, às nove, você e Lorena reproduzem o erro e acertam o cálculo do total.{/i}"
        $ set_time(15, 0)
        if im_ja_feita(7, "ajudar", "sala_vidro", "st_mobile"):
            "{i}Tainá lê o texto da página e aprova. À tarde, com o post-it \"enviar hoje\" um dia atrasado no monitor, Davi envia a 1.0 para as lojas.{/i}"
        else:
            "{i}Tainá lê o texto da página e aprova. À tarde, com um dia de atraso, Davi envia a 1.0 para as lojas.{/i}"
    else:
        "{i}Na quinta de manhã, Tainá lê o texto da página e aprova. À tarde, Davi envia a 1.0 para as lojas.{/i}"
        $ set_time(15, 0)
    return


label st_caso_carga:
    $ leitura_enganos = []
    hide st_techlead
    show st_qualidade sentada at st_lugar("ponta_sentada")
    show screen leitura_papel(_("Ensaio do teste"), _("Meta: 95 em cada 100 aberturas em até 2 segundos.\nNo almoço, com trinta mil: 92 em cada 100.\nNenhum erro."))
    with dissolve
    st_qualidade "Bora montar do jeito da quarta: trinta mil, quase tudo no almoço, olhando o tempo da lista."

label st_caso_carga.pergunta:
    menu (tipo="trabalho", questao="st_d17_carga", coluna=LEITURA_OPCOES):
        st_qualidade "Faz de conta que o resultado foi esse aqui. Quantas aberturas faltaram pra bater a meta?"
        "Cinco em cada cem.":
            if leitura_errar("folga"):
                jump st_caso_carga.outra_vez
            st_qualidade "Cinco é a folga que a meta já dá. A pergunta é quanto faltou pra chegar nela."
            jump st_caso_carga.pergunta
        "Três em cada cem." (ajuda=True, orientacao=_("A meta pede 95 aberturas no prazo em cada 100, e o ensaio teve 92. Faltaram 3. A lista não cumpriu a meta, mesmo sem nenhum erro.")):
            $ leitura_certo()
        "Oito em cada cem.":
            if leitura_errar("lentas"):
                jump st_caso_carga.outra_vez
            st_qualidade "Oito passaram dos dois segundos, é verdade. Mas a meta não pede cem em cem."
            jump st_caso_carga.pergunta
    st_qualidade "Três. Então não passou, mesmo sem dar erro nenhum. O teste de verdade roda à tarde, depois dos outros."
    return

label st_caso_carga.outra_vez:
    if leitura_dica():
        st_qualidade "Põe os dois números lado a lado: o que a meta pede e o que o ensaio deu."
    else:
        call leitura_lembrar from _st_lembrar_carga
    jump st_caso_carga.pergunta

label st_caso_token:
    $ leitura_enganos = []
    show st_techlead thinking at st_lugar("ponta")
    st_techlead "Imagina que a Bia esqueceu o celular no ônibus. De casa, ela entrou no banco e revogou o nosso acesso."

label st_caso_token.pergunta:
    menu (tipo="trabalho", questao="st_d17_token", coluna=LEITURA_OPCOES):
        st_techlead "O celular tá com outra pessoa, e o token ainda tá guardado nele. O que acontece quando o app pedir o extrato?"
        "O banco entrega até o prazo vencer.":
            if leitura_errar("prazo"):
                jump st_caso_token.outra_vez
            st_techlead "O prazo é o máximo que ela deixou. Ela pode encerrar antes."
            jump st_caso_token.pergunta
        "O banco pede a senha, e o app envia.":
            if leitura_errar("senha"):
                jump st_caso_token.outra_vez
            st_techlead "Que senha? O app nunca teve a senha dela. Essa ficou com a Bia."
            jump st_caso_token.pergunta
        "O banco recusa a consulta ao extrato." (ajuda=True, orientacao=_("Revogar encerra a autorização no banco. O token pode continuar guardado no celular, mas deixa de abrir o extrato.")):
            $ leitura_certo()
    return

label st_caso_token.outra_vez:
    if leitura_dica():
        st_techlead "Olha a última coisa que ela fez, lá no banco. O extrato mora lá, não no celular."
    else:
        call leitura_lembrar from _st_lembrar_token
    jump st_caso_token.pergunta
