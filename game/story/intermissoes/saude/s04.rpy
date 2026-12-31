# s04.rpy
# -------------------------------
# TEMPO LIVRE DA SAÚDE · SEMANA 4 (sexta, almoço estendido)
# -------------------------------
# Conteúdos próprios da semana (docs/design/intermissoes-saude.md, S4). As
# conversas de fio, os descansos e a mentoria ficam em comum.rpy e
# mentoria.rpy. Recompensas (amizade, pista, registro extra, energia) são
# aplicadas pelo motor depois de cada label: aqui só há falas. pista_tem()
# ainda reflete as semanas anteriores.

label im_saude_abertura_4:
    # O almoço é na sexta, depois da scene_14 (segunda), que termina à noite: sem
    # este fundo, a abertura do almoço apareceria sobre o escritório escuro.
    scene bg escritorio_interior_tarde_ocupado
    with dissolve
    "{i}Sexta. O [NOME_DEVELOPER_MANAGEMENT] liberou um almoço estendido até as três: a reunião de arquitetura de segunda rendeu.{/i}"
    if energia_cansaco():
        "{i}A semana foi puxada desde a reunião de segunda, e o corpo ainda lembra.{/i}"
    return


# Conversar com Mateus: "Um dia comum" (retorno na scene_15).
label im_saude_s4_conversar_developer_security:
    "{i}[NOME_DEVELOPER_SECURITY] almoça na própria mesa: marmita aberta, garfo trazido de casa e, ao lado do monitor, o bonsai de sempre.{/i}"
    show developer_security serious at sa_lugar(right_zoom)
    with dissolve
    developer_security "Senta aí. A cadeira do [NOME_DEVELOPER_CODING] tá livre, ele desceu pro refeitório."
    developer_security "Eu prefiro comer aqui. Sexta-feira o refeitório parece estação de metrô."
    "{i}Você pergunta como está o dia dele.{/i}"
    show developer_security thinking
    developer_security "Um dia comum. Log, café, mais log."
    $ rw_audio_sfx("cell_vibration_message", 1.0)
    "{i}O celular dele vibra em cima da mesa. Ele vira a tela para baixo rápido, mas não tão rápido.{/i}"
    stop sound fadeout .015
    "{i}Deu para ler: \"Parabéns, filho. Vem jantar?\"{/i}"
    show developer_security serious
    developer_security "Então... o log de acesso do sistema antigo."
    developer_security "Ele guarda quem entrou, a hora e o que a pessoa fez. De qual paciente era a ficha, ele não diz."
    developer_security "Se um prontuário vazar, a gente tem a lista de quem abriu algum. Quem abriu aquele, ninguém sabe."
    developer_security "No sistema novo, quando alguém abrir um histórico, vai ficar registrado quem abriu, a hora e de qual paciente era a ficha. Sem isso eu não consigo fazer a auditoria."
    "{i}Ele fala devagar, como sempre, e não olha mais para o celular.{/i}"
    $ cam25_foco(0.5, 0.32, 1.18)
    "{i}Você decide não comentar a mensagem. Se ele quisesse contar, teria contado.{/i}"
    $ cam25_sai()
    developer_security "Obrigado pela companhia. O bonsai é ótimo pra almoçar junto, mas não discute log."
    hide developer_security
    with dissolve
    return


# Conversar com a Dra. Michelle: o pedido do Adeus Cigarro, dias depois.
label im_saude_s4_conversar_doutora_1:
    "{i}Na sala das médicas, a [NOME_DOUTORA_1] separa uma pilha de planilhas impressas, com uma caneta marca-texto sem tampa na mão.{/i}"
    show doutora_1 retorno at clinica_enquadramento(right_zoom)
    "{i}Fora do atendimento, [NOME_DOUTORA_1] veste um cardigã castanho sobre a camisa clara. A conversa de hoje é sobre a pilha de relatórios.{/i}"
    with dissolve
    doutora_1 "Pode sentar. Só não mexe nessa pilha, que ela está em ordem. Na minha ordem."
    doutora_1 "Na segunda eu entrei na reunião de vocês pedindo a integração com o Adeus Cigarro. Eu sei, não foi o melhor momento."
    if s14_acordo_escopo == "base_primeiro":
        doutora_1 "Fiquei chateada, confesso. Mas à noite eu pensei melhor, e o autosave é mais urgente mesmo. A [NOME_DOUTORA_2] perde formulário toda semana."
    elif s14_acordo_escopo == "investigar_agora":
        doutora_1 "Obrigada por não me prometer uma coisa que ninguém sabia se dava. Melhor esperar uns dias pela investigação do que descobrir o problema na véspera."
    else:
        doutora_1 "Mas vocês me ouviram, e ninguém prometeu nada no impulso. Isso já é mais do que eu costumo ter."
    show doutora_1 retorno_thinking at clinica_enquadramento(right_zoom)
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    doutora_1 "Já ouvi muito 'sim' de fornecedor. Aí eu perguntava quando iam entregar e ninguém me dava uma data. O último sistema chegou um ano depois, sem metade do que tinham prometido."
    $ cam25_sai()
    doutora_1 "Eu prefiro ouvir um 'ainda não sei' do que ouvir 'sim' e esperar um ano."
    menu (tipo="conversa"):
        "Perguntar para que servem os números da pilha":
            doutora_1 "São da pesquisa do Instituto: recaídas por mês, por faixa de idade e por estágio de motivação."
            doutora_1 "Se um número sai errado aqui, sai errado num artigo. Com o meu nome em cima!"
        "Comentar que copiar tudo à mão deve tomar muito tempo":
            doutora_1 "São duas horas toda sexta. No mês, dá oito horas em que eu não atendo ninguém."
            doutora_1 "Por isso eu pedi a integração. Pode parecer capricho, mas enquanto eu copio número eu não estou atendendo ninguém."
    show doutora_1 retorno_positive
    doutora_1 "Agora vai almoçar. O [NOME_DEVELOPER_MANAGEMENT] deu até as três, e eu não quero levar a culpa pela sua fome."
    hide doutora_1
    with dissolve
    return


# Estudar na sala de reuniões: o cartão do autosave (extra saude_extra_estimativa).
label im_saude_s4_estudar_sala_reunioes:
    show developer_management thinking at sa_lugar(left_zoom)
    show developer_project serious at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    "{i}No quadro, os cartões dos casos de uso estão em fila, esperando estimativa. [NOME_DEVELOPER_MANAGEMENT] e [NOME_DEVELOPER_PROJECT] olham para o mesmo cartão: autosave do histórico.{/i}"
    developer_management "Eu diria 3. É só salvar um rascunho de tempos em tempos."
    developer_project "8."
    developer_management "8? Mas isso é quase o tamanho do cadastro inteiro!"
    "{i}Você abre no notebook um texto sobre planning poker: todos mostram a estimativa ao mesmo tempo, sem ver a dos outros, e as diferenças grandes viram conversa.{/i}"
    developer_project "A conexão cai no meio da gravação. O que fica salvo? Metade do formulário, a versão anterior, as duas?"
    show developer_management serious
    developer_management "Ah... Eu tava estimando o caminho feliz."
    developer_project "E eu, a internet do ambulatório."
    "{i}O número não era o ponto. A distância entre 3 e 8 mostrou um risco que só um dos dois estava vendo.{/i}"
    developer_management "Então fica 5, e a queda de conexão vira outro cartão. Isso é tamanho relativo, não é hora. Depois a gente compara com o que a equipe entrega numa semana."
    $ cam25_sai()
    developer_management "E na próxima rodada a gente vota junto. Você também mostra a carta."
    hide developer_management
    hide developer_project
    with dissolve
    return


# Ajudar César: "A massa de testes da HAD" (sem pista).
label im_saude_s4_ajudar_developer_test:
    "{i}No refeitório, [NOME_DEVELOPER_TEST] empurra a bandeja para o lado e abre um guardanapo na mesa como se fosse um mapa.{/i}"
    show developer_test enthusiastic at sa_lugar(right_zoom)
    with dissolve
    developer_test "Me salva! Segunda eu começo a escrever os testes do cálculo da HAD, antes do código, e quero chegar com a massa de testes pronta."
    developer_test "Você tava na especificação. Me lembra como é a regra?"
    "{i}Você explica: são duas subescalas, ansiedade e depressão, com sete perguntas cada. Cada resposta vale de 0 a 3, então cada subescala vai de 0 a 21.{/i}"
    "{i}E as faixas: de 0 a 7, normal; de 8 a 10, caso possível; de 11 a 21, caso provável.{/i}"
    show developer_test thinking
    developer_test "Beleza. Agora, o que eu quero saber: onde é que eu testo?"
    developer_test "Se eu testar 3, 9 e 15, passa tudo, e eu não aprendo nada."
    "{i}Você pega a caneta dele e marca no guardanapo os pontos onde uma faixa vira a outra: 7 e 8, 10 e 11. E as pontas: 0 e 21.{/i}"
    show developer_test confident
    developer_test "Isso! É bem na borda que eu mais acho bug. Alguém escreve 'menor que 7' quando queria 'até 7', e o 7 cai na faixa errada."
    developer_test "E o que não devia nem entrar?"
    "{i}Você completa a lista: escore 22, número negativo, uma resposta faltando.{/i}"
    developer_test "Essa da resposta faltando é a minha favorita. O que o sistema faz? Soma como zero?"
    "{i}Se somar como zero, o escore sai menor do que devia. Um paciente ansioso pode aparecer como normal.{/i}"
    show developer_test serious
    developer_test "Pois é. Esse é o tipo de erro que ninguém vê na tela, porque o número parece certinho."
    developer_test "Se faltar resposta, o sistema tem que avisar que a escala tá incompleta. Não dá pra inventar o que o paciente ia dizer!"
    show developer_test enthusiastic
    developer_test "Não adianta eu testar só pra ver funcionar, eu tenho que ir atrás de onde quebra."
    "{i}Quando o guardanapo acaba, tem duas colunas de casos, uma mancha de feijão e três setas que só vocês dois entendem.{/i}"
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_test "Esse aqui vai pro bolso! Segunda cedo vira teste automatizado."
    $ cam25_sai()
    "{i}Ele dobra o guardanapo com cuidado e guarda no bolso.{/i}"
    hide developer_test
    with dissolve
    return


# Observar no ambulatório: "Papel de garantia" (pista saude_p_autosave, se
# ainda não tem; quem é observada é a Dra. Michelle).
label im_saude_s4_observar_ambulatorio:
    "{i}Você atravessa a praça até o Instituto. A [NOME_DOUTORA_1] tem um último paciente antes do almoço e, com a permissão dele, você fica num canto da sala.{/i}"
    show doutora_1 mesa neutral at michelle_ambulatorio
    with dissolve
    "{i}Ela aplica a escala HAD no sistema antigo. Ao mesmo tempo, marca as mesmas respostas num formulário de papel, ao lado do teclado.{/i}"
    "{i}Pergunta, resposta, clique, risco de caneta. Pergunta, resposta, clique, risco de caneta.{/i}"
    "{i}O paciente sai um instante para buscar um exame na recepção. Você pergunta, baixinho, por que ela faz tudo duas vezes.{/i}"
    doutora_1 "Porque eu já perdi tanta coisa que agora faço tudo duas vezes."
    doutora_1 "O papel não trava, não cai e não me pede login de novo."
    "{i}O paciente volta, e ela retoma do ponto onde tinha parado.{/i}"
    "{i}Na décima pergunta, o ícone da rede no canto da tela ganha um xis. A página recarrega.{/i}"
    "{i}O formulário volta em branco.{/i}"
    doutora_1 "Pronto. Viu?"
    "{i}Ela não se altera. Puxa o papel, confere que está tudo ali e termina as últimas perguntas na caneta.{/i}"
    doutora_1 "Pelo menos não precisei perguntar tudo de novo para ele."
    "{i}Depois da consulta, ela guarda o formulário numa pasta já gorda.{/i}"
    show doutora_1 mesa serious at michelle_ambulatorio
    doutora_1 "À noite eu digito isso em casa, cansada, e erro número. Aí o relatório da pesquisa sai torto, e lá vou eu de volta para as fichas."
    doutora_1 "Perder já é ruim. O pior é o trabalho que vem depois."
    $ cam25_foco(0.59, 0.36, 1.18, prof=0, desfoque=0)
    "{i}Você anota no caderno, sem nome: paciente C, escala HAD, a rede caiu na pergunta 10, o sistema perdeu, o papel salvou. Custo: digitar tudo de novo à noite.{/i}"
    $ cam25_sai()
    doutora_1 "Sem nome, gostei. Nome de paciente não sai desta sala."
    if pista_tem("saude_p_autosave"):
        "{i}Já é a segunda vez que você vê isso acontecer, agora com outra médica. Nas duas consultas, bastou a rede cair para o formulário voltar em branco.{/i}"
    else:
        "{i}Você olha de novo para o papel ao lado do teclado. Quando a rede cai, é só com ele que ela pode contar.{/i}"
    hide doutora_1
    with dissolve
    call interior_examinar("saude_ficha") from _interior_saude_ficha
    return

# O tampo e o monitor fazem parte do fundo. A pose termina na borda do tampo.
transform michelle_ambulatorio:
    crop (0, 0, 1920, 870)
    zoom 0.54
    anchor (0.0, 0.0) pos (592, 110)
