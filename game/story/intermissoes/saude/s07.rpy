# s07.rpy
# -------------------------------
# TEMPO LIVRE DA SAÚDE · SEMANA 7 (Dia dos testes)
# -------------------------------
# Conteúdos próprios da semana (docs/design/intermissoes-saude.md, S7). As
# conversas de fio e os descansos ficam em comum.rpy. Recompensas (amizade,
# pista, registro extra, energia) são aplicadas pelo motor depois de cada
# label: aqui só há falas. pista_tem() ainda reflete as semanas anteriores.

label im_saude_abertura_7:
    "{i}Os bugs do dia estão anotados e as correções, divididas. Até o fim do expediente, o tempo é seu.{/i}"
    # im_iniciar já zerou im_hora_extra; o desconto fica no registro da semana.
    if any(d[0] == "hora extra" for d in im_registro_semana()["descontos"]):
        "{i}A noite em claro da semana passada ainda cobra: hoje o tempo livre é mais curto.{/i}"
    if energia_cansaco():
        "{i}Seus olhos ardem de tanto ler log. Talvez seja melhor parar um pouco.{/i}"
    return


# Ajudar César: "O teste das 3h" (pista saude_p_memoria, dada pelo motor).
label im_saude_s7_ajudar_developer_test:
    show developer_test thinking at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    "{i}Na mesa da equipe, [NOME_DEVELOPER_TEST] encara um gráfico que sobe, sobe, sobe e cai a zero sempre no mesmo ponto.{/i}"
    developer_test "Olha isso! É um teste de resistência no cadastro, um robô cadastrando paciente sem parar, quarenta e oito horas seguidas."
    developer_test "Só que ele nunca passa da madrugada. Deu três da manhã, morre! Foi assim anteontem, ontem e hoje."
    "{i}Você pergunta o que o log do teste diz às três horas.{/i}"
    developer_test "Nada, nenhum erro. Parece que alguém puxou a tomada."
    "{i}Vocês trocam de log: em vez do log do teste, o do servidor. Linha por linha, de trás para frente, a partir das 2h59.{/i}"
    show developer_test serious
    developer_test "Ali, ó! 'Rotina de manutenção: reinício agendado.' Toda madrugada, desde... desde sempre."
    developer_test "Alguém criou isso pro servidor não ficar lento e esqueceu de avisar o resto do mundo!"
    "{i}Você pensa alto: se o servidor reinicia toda noite, nenhum teste aqui dura mais de um dia.{/i}"
    developer_test "..."
    developer_test "Então a gente nunca testou o sistema por mais de um dia."
    developer_test "E produção não reinicia de madrugada, fica ligada semanas."
    show developer_test thinking
    developer_test "Se tiver alguma coisa crescendo devagar, tipo memória, conexão aberta, arquivo temporário, o reinício esconde. Ele limpa a sujeira todo dia, antes de alguém ver."
    "{i}Desligar a rotina não depende de vocês: o servidor de testes é da infraestrutura do Instituto. [NOME_DEVELOPER_TEST] escreve o pedido ali mesmo, com o trecho do log colado.{/i}"
    $ cam25_sai()
    developer_test "Pedido feito. Prioridade alta, pra semana do deploy. Se demorar, eu fico de olho na memória na mão mesmo."
    if pista_tem("saude_p_memoria"):
        developer_test "Peraí, é a mesma rotina que o [NOME_DEVELOPER_CODING] achou! Ninguém desligou."
        developer_test "Se ninguém fica com o problema, ele continua aí. Dessa vez eu boto o meu nome no pedido."
    else:
        show developer_test confident
        developer_test "Valeu! Eu já ia desmontar a configuração do robô inteira, achando que o problema era ele."
    developer_test "Eu vivo dizendo que o usuário não lê manual. E eu aqui, sem saber que o servidor reiniciava toda noite!"
    hide developer_test
    with dissolve
    return


# Ajudar Mateus, variação da semana 7: "O backup verde" (pista saude_p_backup).
# O label sem semana (im_saude_ajudar_developer_security) é o da semana 6.
label im_saude_s7_ajudar_developer_security:
    "{i}No subsolo, o ar-condicionado faz barulho de avião. [NOME_DEVELOPER_SECURITY] etiqueta cabos com uma caneta, devagar, um por um.{/i}"
    show developer_security serious at sa_lugar(right_zoom)
    with dissolve
    if pista_tem("saude_p_backup"):
        developer_security "Voltou pro subsolo? Senta aí. Hoje eu aceito ajuda e aceito cobrança."
        "{i}Você pergunta se ele conseguiu testar a restauração do backup.{/i}"
        developer_security "Não consegui. Semana passada foi só código, e essa tá sendo só teste."
        developer_security "O painel continua verde, e eu continuo sem saber se é verdade."
    else:
        developer_security "Chegou na hora. O servidor novo vem amanhã e esse rack tá uma bagunça."
        "{i}Na parede, um monitor mostra o painel do backup: uma fileira de quadradinhos verdes, um por dia, até onde a vista alcança.{/i}"
        developer_security "Dois anos sem falhar. É a única coisa nessa sala que nunca me deu trabalho."
        "{i}Você pergunta quando foi a última vez que alguém restaurou uma dessas cópias.{/i}"
        show developer_security thinking
        developer_security "..."
        "{i}Ele abre o wiki da equipe e procura: 'restauração', 'restore', 'recuperar'. Nada. Só a página que explica como configurar a rotina, escrita dois anos atrás.{/i}"
        developer_security "O verde só diz que o arquivo foi gravado. Se ele abre, eu não sei."
        developer_security "Se ninguém nunca restaurou, a gente só tá torcendo pra esse arquivo estar certo."
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    if pista_tem("saude_p_backup"):
        "{i}O rack da semana passada continua em ordem. Vocês passam a hora seguinte no armário do lado, que ficou de fora. Ele fala pouco, mas explica o motivo de cada etiqueta.{/i}"
    else:
        "{i}Vocês passam a hora seguinte arrumando o rack para o servidor novo. Ele fala pouco, mas explica o motivo de cada etiqueta.{/i}"
    show developer_security serious
    developer_security "Etiqueta parece bobagem, eu sei. Mas às três da manhã, com o sistema fora do ar, é por ela que você acha o cabo certo."
    developer_security "No meio de um incidente ninguém lembra de nada. A gente só segue o que já tava escrito."
    "{i}No fim, ele cola um post-it amarelo na borda do monitor do backup: 'Testar restauração'.{/i}"
    developer_security "Foram três noites lendo log de acesso. Eu já não confio nem no meu relógio."
    $ cam25_sai()
    developer_security "Semana que vem, sem falta."
    hide developer_security
    with dissolve
    return


# Estudar na sala de reuniões: rascunho do plano de rollback (extra saude_extra_rollback).
label im_saude_s7_estudar_sala_reunioes:
    show developer_management thinking at sa_lugar(left_zoom)
    show developer_project serious at sa_lugar(right_zoom)
    with dissolve
    "{i}O quadro ainda tem o checklist da manhã. [NOME_DEVELOPER_MANAGEMENT] apaga um canto e escreve uma pergunta só.{/i}"
    developer_management "Se o deploy da semana que vem der errado, quem é que decide voltar? E em quanto tempo?"
    developer_project "..."
    developer_management "Pois é, ninguém sabe. Nem eu!"
    "{i}Você puxa uma cadeira e começa o rascunho: para qual versão voltar, quem decide, o prazo para decidir e o que fazer com o que for gravado na versão nova.{/i}"
    developer_project "E os dados? Paciente cadastrado no dia do deploy não pode sumir na volta."
    developer_management "Deu quinze minutos de problema sem solução à vista, a gente volta. Quem decide sou eu. Se eu não atender, é o [NOME_DEVELOPER_PROJECT]."
    $ cam25_foco(0.5, 0.32, 1.18)
    "{i}No fim da hora, o rascunho cabe numa página. [NOME_DEVELOPER_MANAGEMENT] tira uma foto do quadro.{/i}"
    $ cam25_sai()
    developer_management "Antes do deploy a gente ensaia o rollback em homologação. Eu quero ter certeza de que dá pra voltar pra versão anterior."
    hide developer_management
    hide developer_project
    with dissolve
    return


# Observar no ambulatório: "A planilha da pesquisa" (só cena; quem é observada
# é a Dra. Michelle).
label im_saude_s7_observar_ambulatorio:
    "{i}Você atravessa a praça até o Instituto. Na sala das médicas, a [NOME_DOUTORA_1] está debruçada sobre o notebook, com uma pilha de fichas de um lado e um café frio do outro.{/i}"
    show doutora_1 neutral at sa_lugar(right_zoom)
    with dissolve
    doutora_1 "Pode sentar. Só não repara, que isso é planilha de pesquisa. É a parte chata da ciência."
    "{i}Ela explica: o Instituto vai mandar os dados do programa para um grupo de pesquisa de outra universidade. Antes, ela precisa tirar a identificação dos pacientes.{/i}"
    doutora_1 "Me pediram 'dados anonimizados'. Então eu apago os nomes."
    "{i}Ela seleciona a coluna de nomes e apaga, conferindo com as fichas de papel. Você observa em silêncio, como combinou.{/i}"
    "{i}Duzentas linhas depois, a coluna está vazia. Ao lado dela, a coluna de telefone continua cheia. Mais adiante, data de nascimento e bairro.{/i}"
    "{i}E, no fim, um campo de observações. Numa das linhas: 'Seu Ivo pediu para remarcar por causa do enterro do irmão'.{/i}"
    doutora_1 "Pronto, sem nome e sem CPF. Agora posso mandar."
    "{i}Você pergunta, com cuidado, se pode mostrar uma coisa antes.{/i}"
    "{i}Você aponta o telefone, a data de nascimento ao lado do bairro e a linha das observações.{/i}"
    "{i}Com o telefone, qualquer pessoa liga e descobre quem é. Data de nascimento e bairro juntos quase dizem o nome. E o Seu Ivo está ali, escrito por extenso.{/i}"
    doutora_1 "..."
    show doutora_1 serious at sa_lugar(right_zoom)
    doutora_1 "Nossa! Eu ia mandar isso hoje."
    doutora_1 "Sabe que ninguém nunca me explicou o que é 'anonimizar' na prática? Todo mundo fala, e ninguém mostra."
    "{i}Vocês fazem juntos uma lista curta na margem de uma ficha: tirar telefone e contato; trocar a data de nascimento por faixa de idade; trocar o bairro pela região; revisar o campo de observações linha por linha, ou nem mandar.{/i}"
    doutora_1 "Faixa de idade já serve para a pesquisa. Ninguém precisa saber o dia do aniversário de ninguém."
    show doutora_1 positive at sa_lugar(right_zoom)
    $ cam25_foco(0.5, 0.32, 1.18)
    doutora_1 "Obrigada. E obrigada por falar com jeito. Detesto quando me apontam um erro como se fosse crime."
    $ cam25_sai()
    "{i}Você anota no notebook, sem nomes. De manhã a pergunta era se dava para exportar com ou sem identificação. Agora você viu para quem isso faz falta: uma médica cansada, no fim da tarde, apagando nomes à mão.{/i}"
    hide doutora_1
    with dissolve
    return


# Conversar com a Dra. Michelle: a frase para as colegas.
label im_saude_s7_conversar_doutora_1:
    show doutora_1 neutral at sa_lugar(right_zoom)
    with dissolve
    doutora_1 "Me ajuda numa coisa? Depois da entrega, eu vou apresentar o sistema para as colegas do Instituto."
    doutora_1 "São doze médicas, meia hora de reunião e nenhuma paciência para slide."
    doutora_1 "Se eu não conseguir explicar em uma frase, elas não vão usar."
    show doutora_1 thinking at sa_lugar(right_zoom)
    doutora_1 "Então me diz: em uma frase, o que muda para elas?"
    menu (tipo="conversa"):
        "O formulário se salva sozinho. Ninguém mais perde uma consulta pela metade.":
            doutora_1 "Essa a [NOME_DOUTORA_2] vai contar com lágrimas nos olhos! Aqui todo mundo já perdeu um formulário."
        "Cada mudança num dado fica registrada: quem mudou, quando e o que era antes.":
            doutora_1 "Essa é a minha! Foram dois dias conferindo ficha de papel por causa de um número. Nunca mais."
        "O sistema foi feito ouvindo vocês, então ele segue a rotina do ambulatório.":
            doutora_1 "Bonito. Mas 'ouvimos vocês' não convence médica nenhuma. O que convence é economizar tempo."
            doutora_1 "Me dá um exemplo? Aí fica mais fácil explicar em uma frase."
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    doutora_1 "Vou começar contando um caso, antes de abrir a tela. Aprendi com vocês na entrevista como isso rende."
    $ cam25_sai()
    doutora_1 "Depois eu mostro um botão. Um só."
    call jogos_papo_michelle from _jogos_papo_michelle
    hide doutora_1
    with dissolve
    return


# Conversar com Mateus, semana 7: o fio dele, como sempre, e depois um convite opcional.
label im_saude_s7_conversar_developer_security:
    call im_saude_conversar_developer_security from _im_saude_s7_fio_security
    call im_saude_s7_ensaio from _im_saude_s7_ensaio
    return


# "Uma hora sem sistema": ensaio no papel, sem recompensa e sem efeito em outra cena.
label im_saude_s7_ensaio:
    show developer_security serious at sa_lugar(center_zoom)
    with dissolve
    developer_security "Tô indo pro Instituto agora. Combinei com a Sônia, da recepção, de simular uma hora sem sistema. Quer ver o começo?"
    menu (tipo="conversa"):
        "O que você responde?"
        "Ir com ele até a recepção":
            pass
        "Deixar para outro dia":
            developer_security "Tudo bem. Depois eu trago o papel de volta e te mostro."
            hide developer_security
            with dissolve
            return
    hide developer_security
    $ cam25_corta()
    $ cenario_exibir("saude_recepcao")
    # Câmera 2D: na 2.5D ela sairia de trás do balcão, que faz parte do fundo.
    $ npc_encontro_registrar("saude_npc_recepcao")
    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()
    show developer_security serious at clinica_enquadramento(right_zoom)
    with fade
    "{i}Na recepção do Instituto, [NOME_DEVELOPER_SECURITY] apaga a tela do balcão e põe uma pasta azul em cima do teclado.{/i}"
    $ cam_foco(0.32, 1.12, t=1.8)
    developer_security "O sistema caiu! É de mentira, pode respirar. Quem é o próximo da fila?"
    show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao
    $ cam_foco(0.56, 1.22, t=1.8)
    saude_npc_recepcao "É o seu Antônio, retorno das quatro. Eu sei porque eu imprimi a agenda hoje cedo. Isso vale?"
    developer_security "Vale, é isso mesmo. Todo dia, antes de abrir, a agenda no papel."
    "{i}Sônia anota nome, hora e telefone numa ficha. A fila anda. Ninguém na sala de espera percebe a tela apagada.{/i}"
    saude_npc_recepcao "E depois? Quem é que passa isso pro sistema?"
    $ cam_foco(0.32, 1.12, t=1.8)
    show developer_security thinking at clinica_enquadramento(right_zoom)
    developer_security "Boa pergunta, isso não tava escrito. Quem você acha que devia ser?"
    menu (tipo="conversa"):
        "Quem você sugere?"
        "Quem atendeu digita, e outra pessoa confere":
            developer_security "Combinado, agora tá escrito."
        "Quem voltar primeiro":
            developer_security "Pode ser. Mas outra pessoa confere, senão eu não durmo."
    show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao
    saude_npc_recepcao "Então deixa a pasta aqui. Se cair de verdade, eu já sei onde ela mora."
    show developer_security serious at clinica_enquadramento(right_zoom)
    developer_security "Um dia vai cair, por defeito, por ataque, por falta de luz. E o paciente continua chegando igual."
    "{i}Depois de meia hora, você deixa os dois com a pasta azul e volta para o escritório.{/i}"
    $ cam_reset(0)
    hide saude_npc_recepcao
    hide developer_security
    $ im_mostrar_local({"poi": im_local})
    with fade
    return
