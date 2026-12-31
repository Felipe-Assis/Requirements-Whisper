# s05.rpy
# -------------------------------
# TEMPO LIVRE DA SAÚDE · SEMANA 5 (sexta, depois da tarde de estudos)
# -------------------------------
# Conteúdos próprios da semana (docs/design/intermissoes-saude.md, S5). As
# conversas de fio, os descansos e a mentoria ficam em comum.rpy e
# mentoria.rpy. Recompensas (amizade, pista, registro extra, energia) são
# aplicadas pelo motor depois de cada label: aqui só há falas. pista_tem()
# ainda reflete as semanas anteriores.

label im_saude_abertura_5:
    "{i}A tarde de estudos rendeu. Ainda falta um pedaço do expediente, e ninguém está cobrando nada.{/i}"
    if energia_cansaco():
        "{i}Foi uma semana de cronograma, riscos e prazos. Se o corpo pedir pausa, o café e a praça estão logo ali.{/i}"
    return


# Ajudar Joseph: "O servidor que melhora de manhã" (pista saude_p_memoria).
# Sem semana no nome: vale para a S5 e a S6. Na S6, quem já ganhou a pista na
# S5 vê outra ajuda (.revisao), para não repetir a mesma descoberta.
label im_saude_ajudar_developer_coding:
    "{i}Na mesa da equipe, [NOME_DEVELOPER_CODING] encara o terminal com os braços cruzados.{/i}"
    show developer_coding serious at sa_lugar(right_zoom)
    with dissolve
    if im_semana_atual >= 6 and pista_tem("saude_p_memoria"):
        jump .revisao
    developer_coding "Chega aqui. Quero uma segunda opinião antes de botar a culpa no código errado."
    if im_semana_atual >= 6:
        developer_coding "O servidor de testes é rápido de manhã e lento à tarde. E hoje, com todo mundo subindo código, tá pior ainda."
    else:
        developer_coding "O servidor de testes é rápido de manhã e lento à tarde. Todo dia! Com o mesmo código e a mesma carga."
    developer_coding "Palpite eu já tenho vários, agora eu quero número."
    "{i}Vocês abrem o painel de monitoramento. O gráfico de memória sobe devagar o dia inteiro e despenca de uma vez durante a madrugada.{/i}"
    "{i}Sempre no mesmo horário: 3h.{/i}"
    show developer_coding thinking
    developer_coding "Três da manhã não tem ninguém mexendo em nada. Por que é que cai?"
    "{i}Você sugere olhar as tarefas agendadas do servidor. Ele abre a lista sem muita fé.{/i}"
    "{i}Na quarta linha, uma rotina que reinicia o servidor todo dia às 3h. Criada há quatro anos. O único comentário: 'para limpar'.{/i}"
    developer_coding "Pra limpar o quê?"
    "{i}Ninguém sabe. Quem criou a rotina já saiu da empresa, e o wiki não fala dela.{/i}"
    developer_coding "Então ele fica lento à tarde, reinicia de madrugada e amanhece novinho. E todo mundo acha normal!"
    show developer_coding serious
    developer_coding "Espera aí. Se ele reinicia todo dia, ninguém sabe como ele fica depois de dois, três dias ligado."
    developer_coding "Pode ter alguma coisa enchendo a memória aos poucos, e a gente nunca vê, porque o reinício limpa antes."
    menu (tipo="conversa"):
        "Perguntar se não é melhor desligar a rotina agora":
            developer_coding "Com a entrega chegando, e sem saber o que essa rotina segura em pé? Não vou mexer no escuro."
            developer_coding "Se eu desligo hoje e amanhã o servidor cai no meio dos testes do [NOME_DEVELOPER_TEST], ninguém vai me agradecer pela descoberta."
        "Perguntar o que ele vai fazer com isso":
            developer_coding "Anotar, com o gráfico, a rotina e o horário. Do jeito que a gente achou, porque daqui a um mês eu já vou lembrar errado."
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    "{i}Ele cria um cartão no quadro: 'Reinício das 3h: o que cresce durante o dia?'. Põe na coluna de depois do deploy.{/i}"
    developer_coding "Agora a prioridade é o módulo de cadastro. Mas isso aqui não sai do quadro."
    show developer_coding neutral
    $ cam25_sai()
    developer_coding "Valeu! Eu ia passar a tarde otimizando consulta que não tinha culpa nenhuma."
    hide developer_coding
    with dissolve
    return

label .revisao:
    developer_coding "Antes que você pergunte: a rotina das três continua lá. Tá no quadro, pra depois do deploy. Eu não esqueci."
    developer_coding "Hoje eu preciso de outra coisa, uma revisão. É pouco código, mas é do cadastro."
    "{i}São trinta linhas: a validação do CPF. Você começa pelo comportamento, não pelo estilo.{/i}"
    "{i}Os dígitos verificadores estão certos. Mas você testa de cabeça um CPF com os onze números iguais, e a conta fecha.{/i}"
    show developer_coding thinking
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_coding "Passa na conta e não existe. Bem lembrado."
    "{i}Mais abaixo, quando o CPF é inválido, a mensagem de erro vai para o log com o CPF inteiro.{/i}"
    developer_coding "Dado de paciente no log... Se o [NOME_DEVELOPER_SECURITY] vê isso, me olha daquele jeito dele, devagar."
    "{i}Ele corrige as duas coisas e escreve um teste para cada uma antes de subir de novo.{/i}"
    show developer_coding neutral
    $ cam25_sai()
    developer_coding "Era por isso que eu queria outra pessoa olhando. Eu não tinha nem pensado em perguntar isso."
    hide developer_coding
    with dissolve
    return


# Estudar na sala de reuniões: revisar o PR de outra equipe (extra saude_extra_revisao).
label im_saude_s5_estudar_sala_reunioes:
    "{i}[NOME_DEVELOPER_AI] aparece na porta da sala de reuniões com um café na mão.{/i}"
    show developer_ai positive at sa_lugar(left_zoom)
    with dissolve
    developer_ai "Bora olhar um PR comigo? O pessoal da agenda pediu alguém de fora pra revisar. Eu já arrumei dois!"
    developer_ai "Eles automatizaram o lembrete por SMS na véspera da consulta. Abre o roteiro de revisão no wiki aí."
    "{i}O roteiro tem quatro linhas. Primeiro o comportamento: o código faz o que o requisito pede, inclusive nas exceções? Depois nomes, entradas validadas, dado sensível fora do log e testes junto da mudança.{/i}"
    "{i}Você resiste à vontade de comentar a indentação e lê o requisito: avisar o paciente um dia antes, a não ser que a consulta tenha sido cancelada.{/i}"
    "{i}O código manda o lembrete. Mas não confere se a consulta foi cancelada. E, quando o telefone está vazio, tenta enviar mesmo assim e grava no log o nome e o telefone do paciente.{/i}"
    show developer_ai thinking
    developer_ai "E aí, o que você achou? Começa pelo pior."
    "{i}Você mostra os três pontos, nessa ordem.{/i}"
    developer_ai "Ih, imagina! Cancelei ontem, chega o SMS hoje. Primeira coisa que eu faço é ligar pra lá e cancelar de novo."
    "{i}Você escreve os comentários: o que acontece, em qual caso e uma sugestão. Nenhum começa com 'você esqueceu'.{/i}"
    show developer_ai positive
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_ai "Gostei! Você começou pelo que acontece com o paciente. Dá pra repetir o erro direitinho, e ninguém levou bronca."
    $ cam25_sai()
    developer_ai "E eu aqui com o cursor num espaço depois do parêntese... Vou deixar esse pro lint."
    hide developer_ai
    with dissolve
    return


# Ajudar Mateus na praça: "A médica em dois lugares" (pista saude_p_papeis).
label im_saude_s5_ajudar_developer_security:
    "{i}Na praça, [NOME_DEVELOPER_SECURITY] anda devagar entre as palmeiras, com as mãos nos bolsos. Quando vê você, para.{/i}"
    show developer_security thinking at sa_lugar(right_zoom)
    with dissolve
    developer_security "Eu ando pra pensar. Lá em cima, com o monitor na frente, eu tiro conclusão rápido demais."
    developer_security "Me ajuda com uma coisa que eu vi no log de acesso do sistema antigo? Vou contar de memória, sem nome de paciente."
    "{i}Vocês sentam num banco à sombra. Ele desenha uma linha do tempo com o dedo na palma da mão.{/i}"
    developer_security "Terça, às 7h02, o login da [NOME_DOUTORA_2] abre a agenda no computador da recepção."
    developer_security "Às 7h05, o mesmo login registra uma evolução no computador do plantão. Que fica no outro prédio."
    "{i}Três minutos. Não dá para atravessar a praça, subir dois andares e ligar outro computador em três minutos.{/i}"
    developer_security "Pois é. Ou a doutora tem uma irmã gêmea, ou não era ela na recepção."
    "{i}Você pergunta se o perfil da recepção consegue abrir a agenda.{/i}"
    developer_security "Boa pergunta. Deixa eu ver."
    "{i}Ele confere no celular a tabela de permissões do sistema antigo. O perfil da recepção cadastra paciente. A agenda, não abre.{/i}"
    show developer_security serious
    developer_security "Então pode ser alguém da recepção com a senha dela. Se for isso, tudo que essa pessoa faz fica registrado como se fosse a médica."
    developer_security "Até abrir histórico. Com senha de médica, abre o de qualquer um."
    developer_security "Ninguém empresta senha por maldade. Se emprestou, é sinal de que o perfil de alguém não deixa trabalhar."
    menu (tipo="conversa"):
        "Perguntar se isso não é caso de advertência":
            developer_security "Se eu brigo com a recepção, amanhã ela arruma outra senha. Se eu conserto o perfil, ela usa a dela."
        "Perguntar o que ele vai fazer agora":
            developer_security "Vou conferir o log mais uma vez. Quero ter certeza do que aconteceu antes de falar que foi alguém da recepção."
            developer_security "Primeiro eu anoto o que vi, do jeito que tava. Depois isso entra na revisão dos papéis de acesso."
    if pista_tem("saude_p_papeis"):
        "{i}Você conta, com cuidado, que já tinha visto a cena na recepção do ambulatório, ao lado da [NOME_DOUTORA_2].{/i}"
        developer_security "Então você já tinha visto isso de perto. Agora tem o log também."
        developer_security "São duas fontes dizendo a mesma coisa. Já deixou de ser palpite."
    else:
        developer_security "Se um dia você passar pela recepção do ambulatório, repara. Sem julgar ninguém, só repara."
    $ cam25_foco(0.5, 0.32, 1.18)
    "{i}Ele escreve uma linha no caderno de capa preta e fecha. Fica um tempo olhando um bem-te-vi na palmeira.{/i}"
    $ cam25_sai()
    developer_security "Obrigado. Eu já tava quase botando a culpa no relógio do servidor."
    hide developer_security
    with dissolve
    return


# Observar no ambulatório: "A fila da tarde" (só cena, sem pista).
label im_saude_s5_observar_ambulatorio:
    "{i}Quatro da tarde no ambulatório. A sala de espera está cheia: cadeiras azuis ocupadas, gente em pé perto do bebedouro, uma criança desenhando no verso de uma senha.{/i}"
    "{i}Você se senta num canto, perto do balcão, de caderno aberto.{/i}"
    "{i}Colado no balcão, virado para dentro, há um cartão plastificado com quatro linhas escritas à mão: gestantes; recaída na última semana; primeira consulta; retorno.{/i}"
    "{i}Um senhor se levanta e vai até o balcão.{/i}"
    "Paciente" "Eu cheguei antes daquela moça. Por que ela vai entrar primeiro?"
    $ npc_encontro_registrar("saude_npc_recepcao")
    show expression npc_sprite("saude_npc_recepcao", "neutral") as saude_npc_recepcao at clinica_recepcionista()
    saude_npc_recepcao "Ela tá grávida, senhor, e gestante entra antes. Tá escrito aqui, ó."
    "{i}Sônia, a recepcionista, vira o cartão para ele ler. Ele resmunga, mas volta para a cadeira.{/i}"
    show doutora_2 neutral at clinica_enquadramento(right_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    doutora_2 "Esse cartão já evitou muita briga, viu? E muita injustiça também."
    "{i}Você pergunta por que a recaída vem antes da primeira consulta.{/i}"
    show doutora_2 serious at clinica_enquadramento(right_zoom)
    doutora_2 "Quem recaiu essa semana tá por um fio. Se ficar duas horas esperando na cadeira, vai embora e não volta mais."
    doutora_2 "Já quem veio pela primeira vez ainda tá com a coragem do primeiro dia, aguenta esperar um pouquinho."
    "{i}Na meia hora seguinte, você conta seis pacientes chamados, todos na ordem do cartão.{/i}"
    show expression npc_sprite("saude_npc_recepcao", "thinking") as saude_npc_recepcao
    $ cam25_sai()
    "{i}Sônia confere o cartão antes de passar o balcão ao colega.{/i}"
    hide saude_npc_recepcao
    "{i}Quando Sônia sai para tomar um café, quem fica no balcão é um rapaz novo. Ele chama por ordem de chegada. Duas pessoas reclamam. Sônia volta, olha a fila e reorganiza sem dizer nada.{/i}"
    doutora_2 "Antes do cartão, dependia de quem tava no balcão e de quem reclamava mais alto."
    doutora_2 "Agora tá escrito, e ninguém decide pelo humor do dia."
    "{i}Você anota as quatro linhas do cartão, na ordem, e uma observação: se um dia o sistema mostrar a fila só por hora de chegada, ele desfaz o cartão.{/i}"
    doutora_2 "Isso. Se o sistema ignorar o cartão, a Sônia imprime outra lista e ignora o sistema."
    "{i}Você lembra do plano da manhã: duas vagas na primeira entrega, e o critério veio antes da vontade de cada um. Aqui é igual, só que com gente esperando na cadeira.{/i}"
    hide doutora_2
    with dissolve
    show expression npc_sprite("saude_npc_recepcao", "positive") as saude_npc_recepcao at clinica_recepcionista()
    saude_npc_recepcao "E o cartão tem que continuar valendo quando eu saio, hein? Se forem botar na tela, lembrem disso."
    hide saude_npc_recepcao
    with dissolve
    return
