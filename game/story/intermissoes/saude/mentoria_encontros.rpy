# mentoria_encontros.rpy
# -------------------------------
# TEMPO LIVRE DA SAÚDE · MENTORIA "Um dia de ambulatório" (Dra. Nathalia)
# -------------------------------
# Os 5 encontros (docs/design/intermissoes-saude.md §5). O motor chama
# im_saude_mentoria_<k> em qualquer semana a partir de semana_min, e depois
# aplica a amizade, a pista do passo e, no 5º, a conquista. Aqui só há falas.
# Pacientes e recepcionista usam as definições centrais do elenco.



# 1 · Triagem e escala no papel (pista saude_p_had, só até a semana 2).
label im_saude_mentoria_1:
    "{i}Você atravessa a praça das palmeiras até o Instituto. A [NOME_DOUTORA_2] espera na porta do ambulatório, já de jaleco, com uma prancheta embaixo do braço.{/i}"
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    doutora_2 "Veio mesmo! Achei que o pessoal da computação tinha alergia a ambulatório. (risos)"
    doutora_2 "O combinado é esse: você fica no canto, não anota o nome de ninguém e, se o paciente não quiser você na sala, sai sem drama, tá?"
    doutora_2 "Lembra do que eu te contei na entrevista? Vem ver se na hora de atender dá pra fazer tudo daquele jeito."
    "{i}O paciente é novo no programa: um homem de uns quarenta anos, com um maço amassado no bolso da camisa. Ele olha para você, dá de ombros e diz que pode ficar.{/i}"
    "{i}A triagem é no papel. Primeiro, o teste de Fagerström: quanto tempo depois de acordar vem o primeiro cigarro, se ele fuma mesmo doente, quantos por dia.{/i}"
    doutora_2 "Cinco minutos depois de acordar? Então é antes até do café."
    "{i}Ele ri, sem graça. Ela anota sem comentar e passa para a escala HAD: catorze perguntas sobre ansiedade e depressão, cada uma com quatro respostas.{/i}"
    "{i}As primeiras vão rápido. Na oitava, 'Estou lento para pensar e fazer as coisas', ele para, olha para a janela e diz que prefere pular.{/i}"
    "{i}Na décima, 'Perdi o interesse em cuidar da minha aparência', ele nem lê até o fim. Só balança a cabeça.{/i}"
    "{i}A [NOME_DOUTORA_2] não insiste. Escreve 'incompleta' na margem da folha, com uma setinha, e segue a consulta como se nada tivesse acontecido.{/i}"
    "{i}Vinte minutos depois, o paciente sai com um folheto e o retorno marcado. A sala fica quieta.{/i}"
    doutora_2 "Viu as duas que ele pulou?"
    "{i}Você diz que viu, e que achou que ela fosse insistir.{/i}"
    doutora_2 "Se eu insisto, ele mente. Ou nem volta mais. Eu prefiro a escala pela metade e ele aqui no retorno."
    show doutora_2 serious at clinica_enquadramento(right_zoom)
    doutora_2 "O problema vem depois. Com duas em branco o escore não fecha, e eu fico sem saber se ele tá no limite ou longe dele."
    doutora_2 "E o papel não me avisa de nada. Daqui a três meses alguém pega essa folha e acha que o escore é baixo, quando na verdade tá faltando resposta."
    "{i}Você anota no notebook, sem nome: '2 perguntas da HAD em branco. Marcar como incompleta. Escore baixo é outra coisa'.{/i}"
    doutora_2 "Isso. Anota o que aconteceu e deixa o nome de fora. Ele confiou em deixar você na sala."
    $ cam25_foco(0.5, 0.32, 1.18)
    "{i}Na entrevista, a médica não falou dessas pequenas pausas, nem de como segue a consulta quando alguém pula uma pergunta. Talvez já faça isso tantas vezes que nem se dê conta.{/i}"
    $ cam25_sai()
    doutora_2 "Você volta outro dia? Tem muita coisa que eu nunca ia lembrar de te contar numa sala de reunião."
    hide doutora_2
    with dissolve
    return


# 2 · O retorno de um paciente.
label im_saude_mentoria_2:
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    doutora_2 "Hoje é dia de retorno! Vou te apresentar o paciente mais teimoso e mais querido do programa."
    if sa_balcao_saida:
        "{i}É o Seu Ivo do balcão, com o boné de time na mão. Ele reconhece você da porta e já vem apertando sua mão.{/i}"
    else:
        "{i}Seu Ivo tem setenta e poucos anos, um boné de time na mão e o jeito de quem conhece todo mundo no corredor. Ele aperta sua mão antes que você se apresente.{/i}"
    $ npc_encontro_registrar("saude_npc_ivo")
    show expression npc_sprite("saude_npc_ivo", "positive") as saude_npc_ivo at sa_lugar(left_zoom)
    if sa_balcao_saida:
        saude_npc_ivo "Ih, eu já conheço, doutora! Hoje eu trouxe o CPF, viu? Puxa uma cadeira, que a conversa é comprida! (risos)"
    else:
        saude_npc_ivo "É do pessoal do computador? Então puxa uma cadeira, que hoje a conversa é comprida! (risos)"
    "{i}É o terceiro retorno dele. A [NOME_DOUTORA_2] abre a pasta e espalha três fichas na mesa: a do primeiro atendimento, a do primeiro retorno e a do segundo.{/i}"
    "{i}Ela passa o dedo pela linha de cigarros por dia em cada uma. Vinte. Oito. Três. Depois, levanta os olhos.{/i}"
    doutora_2 "E agora, Seu Ivo?"
    show expression npc_sprite("saude_npc_ivo", "thinking") as saude_npc_ivo
    saude_npc_ivo "Voltei pros vinte, doutora. Meu irmão faleceu mês passado. No velório tava todo mundo fumando lá fora... e eu fui junto."
    "{i}Silêncio. Você espera um sermão, mas ele não vem.{/i}"
    doutora_2 "Sinto muito pelo seu irmão. E obrigada por me contar, viu? Muita gente some quando recai."
    doutora_2 "Vamos partir de como o senhor tá agora, então, e não de como tava antes."
    "{i}Ela pergunta sobre a vontade de parar hoje, não sobre a culpa. Anota o estágio de motivação numa ficha nova e compara com as outras três, folheando para frente e para trás.{/i}"
    show expression npc_sprite("saude_npc_ivo", "neutral") as saude_npc_ivo
    saude_npc_ivo "Da outra vez a senhora disse que eu tava quase lá."
    doutora_2 "E o senhor tava, Seu Ivo. Chegou a fumar só três por dia, lembra? O senhor já conseguiu fazer isso uma vez."
    call convivencia_trocar_contato("saude_npc_ivo")
    hide saude_npc_ivo
    "{i}Seu Ivo sai com o retorno marcado para dali a duas semanas e uma piada sobre o time dele.{/i}"
    doutora_2 "Reparou no que eu fiz com as fichas?"
    "{i}Você diz que ela passou quase tanto tempo procurando números quanto conversando com ele.{/i}"
    doutora_2 "Exato. E olha que ele é organizado, veio em todos os retornos."
    doutora_2 "O Seu Ivo teve uma recaída, mas o que ele já conseguiu continua valendo. Se eu só vejo o número de hoje, como é que eu vou comparar?"
    "{i}Você pergunta se um gráfico da evolução do consumo resolveria.{/i}"
    doutora_2 "Gráfico fica bonito no relatório. Aqui eu queria abrir a ficha e ver, numa linha só, o que mudou desde a última consulta."
    doutora_2 "Cigarro, estágio, remédio, o que aconteceu na vida dele. O resto eu descubro conversando."
    "{i}Você anota a diferença entre o que se pede e o que se precisa: não 'um gráfico', mas 'ver o que mudou desde o último retorno'.{/i}"
    show doutora_2 serious at clinica_enquadramento(right_zoom)
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    doutora_2 "E sabe do que eu mais tenho medo? Do paciente que recai e não volta mais. O Seu Ivo, pelo menos, voltou."
    doutora_2 "O outro eu só descubro semanas depois, quando alguém estranha a pasta parada."
    $ cam25_sai()
    "{i}Você lembra do aviso de falta ao retorno que ela pediu pelo app. Agora o pedido tem um rosto, e um boné de time.{/i}"
    hide doutora_2
    with dissolve
    hide saude_npc_ivo
    return


# 3 · Quem vê o quê (pista saude_p_papeis, até a semana 6).
label im_saude_mentoria_3:
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    doutora_2 "Hoje eu quero te mostrar o caminho que um prontuário faz, da porta até a pesquisa. Vem comigo."
    hide doutora_2
    with dissolve
    $ cenario_exibir("saude_recepcao")
    "{i}Vocês começam pela recepção. Atrás do balcão, Sônia atende o telefone, confere uma carteirinha e cadastra um paciente novo, tudo ao mesmo tempo.{/i}"
    "{i}A [NOME_DOUTORA_2] fala baixo, para não atrapalhar: a recepção precisa da agenda e do cadastro. Nome, contato, horário. Do histórico, nada.{/i}"
    $ im_mostrar_local({"poi": im_local})
    "{i}Depois, a sala da enfermagem: balança, aparelho de pressão e uma folha onde a técnica anota peso, pressão e o monóxido de carbono medido no sopro.{/i}"
    "{i}A enfermagem precisa dos sinais vitais e de saber quem é o paciente. O que ele conta na consulta não passa por ali.{/i}"
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    "{i}Na sala das médicas, as pastas com o histórico completo: tabagismo, outras substâncias, escalas, remédios, o que o paciente contou de porta fechada.{/i}"
    doutora_2 "Isso aqui, só a médica que acompanha pode ver. E a pesquisa da [NOME_DOUTORA_1] recebe os números, sem saber de quem são."
    "{i}Você desenha no notebook quatro colunas: recepção, enfermagem, médica, pesquisa. Embaixo de cada uma, o que precisa ver para trabalhar. Nada além.{/i}"
    doutora_2 "É o mínimo necessário. A LGPD fala bonito, mas na prática é isso: cada um vê só o que precisa pra fazer o próprio trabalho."
    hide doutora_2
    with dissolve
    $ cenario_exibir("saude_recepcao")
    "{i}Na volta, vocês passam de novo pela recepção. Sônia está no computador do balcão, com a agenda da semana aberta.{/i}"
    "{i}No canto de cima da tela, o nome de quem está logado: [NOME_DOUTORA_2].{/i}"
    "{i}Você pergunta, com cuidado, por que o sistema está aberto com o login da doutora.{/i}"
    $ npc_encontro_registrar("saude_npc_recepcao")
    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()
    saude_npc_recepcao "Ah, é que o meu perfil não abre a agenda."
    show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao
    saude_npc_recepcao "E sem agenda eu não marco retorno. Aí a doutora me passou a senha dela. Já faz tempo."
    show doutora_2 serious at clinica_enquadramento(right_zoom)
    with dissolve
    doutora_2 "Eu sei, eu sei."
    hide saude_npc_recepcao
    hide doutora_2
    $ im_mostrar_local({"poi": im_local})
    show doutora_2 serious at sa_lugar(right_zoom)
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    "{i}Ela fica vermelha e puxa você de volta para o corredor.{/i}"
    doutora_2 "Ninguém aqui tá querendo burlar nada, viu? Emprestar a senha foi o jeito que a gente achou de conseguir trabalhar."
    doutora_2 "Eu pedi três vezes pra abrirem a agenda no perfil da recepção. Três! Nunca veio."
    "{i}Você pensa no que isso quer dizer. Tudo o que a recepção faz fica registrado como se fosse a médica. E, com a senha da médica, o balcão abre o histórico inteiro.{/i}"
    "{i}Você anota o que levou ao empréstimo da senha, sem citar nomes nem culpar ninguém. O perfil da recepção não abria a agenda, e por isso passaram a usar o da médica, que abre o histórico inteiro. Falta um requisito aí.{/i}"
    doutora_2 "Você vai contar pro pessoal de segurança, né?"
    "{i}Você diz que sim, e que a ideia é dar à recepção o que ela precisa, para ninguém mais depender de senha emprestada.{/i}"
    $ cam25_sai()
    doutora_2 "Então pode contar! Se for pra Sônia ter a agenda dela, eu mesma levo o café na reunião."
    hide doutora_2
    with dissolve
    # A troca só é oferecida com a Sônia presente: o jogador volta ao balcão antes de sair.
    $ cenario_exibir("saude_recepcao")
    "{i}Antes de sair, você passa de novo pelo balcão. Sônia levanta os olhos da agenda.{/i}"
    "{i}Ela sai pela lateral do balcão para conversar com você.{/i}"
    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at sa_lugar(left_zoom)
    with dissolve
    call convivencia_trocar_contato("saude_npc_recepcao")
    hide saude_npc_recepcao
    with dissolve
    $ im_mostrar_local({"poi": im_local})
    return


# 4 · A consulta de 15 minutos.
label im_saude_mentoria_4:
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    if energia_cansaco():
        doutora_2 "Nossa, você tá com cara de fim de plantão! Senta aí, que hoje o trabalho é leve."
    doutora_2 "Eu quero te pedir um favor esquisito: cronometra a minha consulta. Inteira!"
    doutora_2 "Todo mundo me pergunta quanto tempo eu perco no sistema, e eu nunca sei responder."
    "{i}O paciente da vez concorda que você fique, desde que o nome dele não apareça em lugar nenhum. Você abre o cronômetro do celular e faz duas colunas no notebook: olhando o paciente, olhando a tela.{/i}"
    "{i}Minuto um: ela cumprimenta, pergunta da semana, ri de alguma coisa. Coluna do paciente.{/i}"
    "{i}Minuto três: ela se vira para o computador para abrir a ficha. Três cliques, uma tela que demora, uma senha que expirou. Coluna da tela.{/i}"
    "{i}Minuto seis: o paciente conta que tem dormido mal. Ela escuta, mas digita ao mesmo tempo, de costas para ele.{/i}"
    "{i}Minuto nove: o sistema pede um campo obrigatório que não tem nada a ver com a conversa. Ela volta duas telas para achar onde fica.{/i}"
    "{i}Minuto treze: receita, orientação, retorno marcado. Ela se vira de novo para ele, e a conversa fica boa justamente agora, no fim.{/i}"
    "{i}Minuto quinze: porta fechada. Você soma as colunas.{/i}"
    doutora_2 "E aí, qual é o veredito?"
    "{i}Você mostra: dos quinze minutos, seis foram olhando a tela e digitando. Quase metade da consulta, de costas para o paciente.{/i}"
    show doutora_2 thinking at clinica_enquadramento(right_zoom)
    doutora_2 "Seis..."
    doutora_2 "Eu ia chutar dois. Juro pra você, dois!"
    "{i}Você mostra também o minuto nove: o campo obrigatório que não tinha nada a ver com a conversa. Ela ri, sem humor.{/i}"
    doutora_2 "Esse campo é da época de outro programa, ninguém usa mais. Só que, se ficar em branco, o sistema não deixa salvar."
    doutora_2 "Reparou que eu quase não pergunto nada quando tô digitando? Aí ele vai ficando quieto também."
    doutora_2 "Se eu fico de costas pra ele olhando a tela, posso nem perceber que ele tá pensando em desistir. Às vezes eu vejo isso na cara da pessoa."
    "{i}Você anota quanto tempo a médica passou na tela. Até aqui, só dava para dizer que o cadastro parecia lento. Agora dá para medir de novo depois e comparar com os seis minutos de uma consulta de quinze.{/i}"
    "{i}Você lembra dos três minutos para registrar um retorno sem mudanças. Falta cronometrar só essa parte.{/i}"
    doutora_2 "Faz isso de novo quando o sistema novo estiver no ar? Eu quero ver esse seis virar três!"
    $ cam25_foco(0.5, 0.32, 1.18)
    "{i}Você anota: tempo de tarefa medido antes. Medir depois do mesmo jeito, com a mesma médica e o mesmo tipo de consulta.{/i}"
    show doutora_2 positive at clinica_enquadramento(right_zoom)
    $ cam25_sai()
    doutora_2 "Olha só, engenharia de software com cronômetro! Vou contar pra [NOME_DOUTORA_1], que adora um número."
    hide doutora_2
    with dissolve
    return


# 5 · A paciente testa o protótipo (na semana 8, a versão já está no ar).
label im_saude_mentoria_5:
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    if im_semana_atual >= 8:
        doutora_2 "Último encontro, e já com o sistema no ar! Hoje quem vai trabalhar é uma paciente, eu só olho."
        "{i}Na sala de espera, um tablet com a versão nova da escala HAD, a mesma que entrou em produção. O [NOME_DEVELOPER_TEST] deixou tudo pronto de manhã.{/i}"
    else:
        doutora_2 "Último encontro! Hoje quem vai trabalhar é uma paciente, eu só olho."
        "{i}Na sala de espera, um tablet com o protótipo clicável da escala HAD que o [NOME_DEVELOPER_TEST] montou. Ele deixou tudo pronto de manhã, com um bilhete: 'Pode quebrar'.{/i}"
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    doutora_2 "A Dona Célia topou responder a escala sozinha. Ela tem sessenta e dois anos e nunca mexeu num tablet."
    $ cam25_sai(3.5)
    doutora_2 "As regras: ela pensa em voz alta, você anota onde ela trava, e ninguém ajuda. Nem eu, nem você. Combinado?"
    "{i}Você concorda. É mais difícil do que parece.{/i}"
    hide doutora_2
    with dissolve
    "{i}Dona Célia senta, ajeita os óculos e segura o tablet com as duas mãos, longe do rosto.{/i}"
    $ npc_encontro_registrar("saude_npc_celia")
    show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia at sa_lugar(left_zoom)
    saude_npc_celia "Bom, vamos ver. Pergunta um... 'Eu me sinto tensa ou contraída.' Ah, às vezes, né? É esse aqui."
    "{i}Ela toca na resposta. Nada parece acontecer. Procura um botão para seguir, aproxima o tablet do rosto, afasta de novo.{/i}"
    show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia
    saude_npc_celia "Ué, cadê o próximo? Essa letra é tão pequenininha..."
    "{i}Você morde a língua. O botão 'Próximo' está no rodapé e só aparece se ela rolar a tela. Você anota: 'não achou o Próximo; letra pequena'.{/i}"
    "{i}Quase um minuto depois, ela arrasta a tela sem querer, e o botão aparece.{/i}"
    show expression npc_sprite("saude_npc_celia", "thinking") as saude_npc_celia
    saude_npc_celia "Ah, tava escondido! Por que é que esconderam?"
    "{i}Daí em diante ela vai mais rápido. Na pergunta sobre o interesse pela aparência, para.{/i}"
    show expression npc_sprite("saude_npc_celia", "neutral") as saude_npc_celia
    saude_npc_celia "Essa eu não vou responder, não. Pula."
    "{i}Ela toca em 'Próximo' sem escolher nada. No fim, a tela não dá erro nem fica vermelha. Mostra uma frase só: 'Faltam 2 respostas. Você pode voltar ou salvar e continuar depois.'{/i}"
    show expression npc_sprite("saude_npc_celia", "positive") as saude_npc_celia
    saude_npc_celia "Olha, que educado! Nem brigou comigo."
    "{i}Ela sorri, volta numa pergunta que tinha pulado sem perceber, responde e salva o resto para a consulta.{/i}"
    show expression npc_sprite("saude_npc_celia", "positive") as saude_npc_celia
    saude_npc_celia "Se até eu consegui, qualquer um consegue."
    call convivencia_trocar_contato("saude_npc_celia")
    hide saude_npc_celia
    "{i}Quando ela entra para a consulta, você mostra as anotações para a [NOME_DOUTORA_2]: onde travou, quanto tempo levou, o que disse em voz alta.{/i}"
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    doutora_2 "São duas coisas, então: a letra maior e o botão Próximo sempre ali embaixo, parado, sem precisar rolar."
    doutora_2 "Eu nunca ia descobrir isso, porque eu já sei usar o tablet. Ela não sabe, e é pra ela que a gente fez!"
    "{i}Você anota as duas sugestões para o [NOME_DEVELOPER_TEST] e quanto tempo ela levou para achar o botão. Ela entendeu a tarefa e pensou em voz alta. Você anotou onde ela travou e por pouco não apontou o Próximo.{/i}"
    show doutora_2 positive at clinica_enquadramento(right_zoom)
    doutora_2 "Cinco encontros, hein? Teve triagem, retorno, recepção, cronômetro e agora a Dona Célia."
    doutora_2 "E hoje foi você que me mostrou uma coisa que eu não tinha visto."
    hide doutora_2
    with dissolve
    hide saude_npc_celia
    return
