# comum.rpy
# -------------------------------
# TEMPO LIVRE DA ROTA SAÚDE: conversas em fios e descansos
# -------------------------------
# docs/design/intermissoes-saude.md §3 (ajuste A7). O motor chama
# im_saude_conversar_<cid> quando a semana não tem conversa própria
# (im_saude_s<N>_conversar_<cid>). Esse label chama a próxima conversa da
# série da pessoa (fio 1 a 3); depois do fio 3, o papo rápido
# (im_saude_papo_<cid>, se existir) ou a fala genérica do motor.
# Os fios não dependem da semana e não citam eventos futuros: podem cair em
# qualquer intermissão, inclusive no primeiro dia.
# Recompensas (amizade) são do motor: nada aqui soma ponto.

init 3 python:

    def saude_conversas(cid):
        """Quantas conversas já terminadas com cid em todas as intermissões."""
        total = 0
        for sem in store.im_feitas.get("saude", {}).values():
            total += sum(1 for p, a, t in sem.get("acoes", []) if a == "conversar" and t == cid)
        return total

    def saude_fio(cid):
        """Label da próxima conversa: fio 1..3, depois o papo rápido."""
        n = saude_conversas(cid) + 1
        fio = "im_saude_fio_%s_%d" % (cid, n)
        if n <= 3 and renpy.has_label(fio):
            return fio
        papo = "im_saude_papo_%s" % cid
        if renpy.has_label(papo):
            return papo
        return "im_generico_conversar"


# -------------------------------
# Despacho (um por pessoa com fio)
# -------------------------------
label im_saude_conversar_developer_requirements:
    call expression saude_fio("developer_requirements") from _im_saude_fio_req
    return

label im_saude_conversar_developer_ai:
    call expression saude_fio("developer_ai") from _im_saude_fio_ai
    return

label im_saude_conversar_developer_coding:
    call expression saude_fio("developer_coding") from _im_saude_fio_coding
    return

label im_saude_conversar_developer_management:
    call expression saude_fio("developer_management") from _im_saude_fio_management
    return

label im_saude_conversar_developer_quality:
    call expression saude_fio("developer_quality") from _im_saude_fio_quality
    return

label im_saude_conversar_developer_project:
    call expression saude_fio("developer_project") from _im_saude_fio_project
    return

label im_saude_conversar_developer_security:
    call expression saude_fio("developer_security") from _im_saude_fio_security
    call jogos_papo_mateus from _jogos_papo_mateus
    return

label im_saude_conversar_developer_test:
    call expression saude_fio("developer_test") from _im_saude_fio_test
    return

label im_saude_conversar_doutora_2:
    call expression saude_fio("doutora_2") from _im_saude_fio_doutora_2
    return


# -------------------------------
# Emily (developer_requirements)
# -------------------------------
label im_saude_fio_developer_requirements_1:
    # O caderno de frases
    show developer_requirements neutral at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_REQUIREMENTS] escreve num caderninho de capa verde. Quase tudo ali está entre aspas.{/i}"
    call objeto_emprestimo_caneta("developer_requirements") from _objeto_caneta_saude
    developer_requirements "Reparou nas aspas? Quando tem aspas, foi a própria pessoa que falou, palavra por palavra."
    show developer_requirements thinking
    developer_requirements "Olha essa aqui, de um projeto antigo: 'Perdi tudo de novo e ninguém acredita em mim.' Foi uma recepcionista que me disse, quase chorando."
    developer_requirements "E no relatório da equipe virou 'usuária relata instabilidade ao salvar'. Tá correto, mas quem lê isso não sente nada."
    menu (tipo="conversa"):
        "Perguntar por que a dor importa num requisito":
            show developer_requirements serious
            developer_requirements "Porque isso muda a ordem da fila. 'Instabilidade' todo mundo vai deixando pro fim. Agora, 'perdi tudo de novo', ninguém tem coragem de deixar pra depois."
        "Perguntar se copiar tudo não toma tempo demais":
            show developer_requirements positive
            developer_requirements "Uns cinco minutos, na hora. E me economiza uma semana quando alguém pergunta: 'mas foi isso mesmo que pediram?'"
    show developer_requirements neutral
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_requirements "Eu anoto do jeito que a pessoa falou. Resumo eu faço depois."
    $ cam25_sai()
    "{i}Ela arranca uma folha em branco do caderno e te entrega. No alto, com a letra dela: 'Frases dos usuários'.{/i}"
    call objeto_devolver_caneta("developer_requirements") from _objeto_caneta_saude_volta
    hide developer_requirements
    return

label im_saude_fio_developer_requirements_2:
    # Antes dos requisitos
    show developer_requirements campo_neutral at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    developer_requirements "Sabe onde eu aprendi a fazer entrevista? Nem foi na faculdade. Foi atendendo telefone, três anos no suporte!"
    "{i}Ela ri da sua cara de surpresa.{/i}"
    developer_requirements "Eram oito horas por dia de gente irritada. E ninguém ligava pra dizer 'preciso de um campo de data com validação'."
    show developer_requirements campo_thinking
    developer_requirements "A pessoa ligava e dizia: 'o sistema comeu meu relatório', 'apareceu uma tela vermelha', 'ontem tava funcionando'."
    $ cam25_sai()
    developer_requirements "Quem liga pro suporte conta o que deu errado. O requisito, a gente é que tem que descobrir."
    menu (tipo="conversa"):
        "Perguntar como ela tirava o requisito disso":
            show developer_requirements campo_neutral
            developer_requirements "Eu fazia uma pergunta só: 'o que você tava tentando fazer?'. E a resposta quase nunca era sobre a tela vermelha."
        "Perguntar se ela sente falta do suporte":
            show developer_requirements campo_neutral
            developer_requirements "Da pressa, não. Das pessoas eu sinto um pouco. Lá eu ouvia a reclamação inteira, antes de alguém transformar em documento."
    show developer_requirements campo_positive
    developer_requirements "Quando alguém chegar reclamando assim, escuta primeiro. Foi desse jeito que eu aprendi."
    hide developer_requirements
    return

label im_saude_fio_developer_requirements_3:
    # Dizer não com cuidado
    show developer_requirements serious at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_REQUIREMENTS] acaba de desligar uma chamada. Respira fundo antes de olhar para você.{/i}"
    developer_requirements "Pedido novo. Urgente, claro! E não cabe no que a gente combinou."
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_requirements "No começo da carreira eu dizia 'não dá' e me achava muito firme. Eu só tava batendo a porta na cara da pessoa."
    show developer_requirements thinking
    $ cam25_sai()
    developer_requirements "Hoje eu mostro a troca: 'se isso entrar agora, aquilo ali sai da entrega. Qual dos dois vale mais pra você?'"
    menu (tipo="conversa"):
        "Perguntar se a pessoa não fica chateada mesmo assim":
            show developer_requirements neutral
            developer_requirements "Às vezes fica. Só que fica chateada com a escolha, e quem escolheu foi ela. Comigo ela continua falando."
        "Perguntar o que ela faz quando a pessoa quer tudo":
            show developer_requirements neutral
            developer_requirements "Peço pra ela me dizer o que vem primeiro, vou anotando e marco até onde dá pra ir. Geralmente, quando ela vê a lista que acabou de montar, a gente se entende."
    show developer_requirements positive
    developer_requirements "Quando eu digo só 'não dá', a conversa morre ali. Com 'se entrar isso, sai aquilo', a pessoa começa a negociar."
    hide developer_requirements
    return


# -------------------------------
# Lucas (developer_ai)
# -------------------------------
label im_saude_fio_developer_ai_1:
    # O modelo de recaída
    show developer_ai positive at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    developer_ai "Posso te mostrar uma ideia? Promete não rir."
    $ cam25_sai(3.5)
    "{i}No celular dele, um rabisco: setas, caixas e a palavra RECAÍDA bem grande no meio.{/i}"
    developer_ai "É um modelo que avisa a médica antes do paciente recair. Sono, humor, cigarro por dia... a IA olha isso tudo e acende um alerta!"
    menu (tipo="conversa"):
        "Perguntar de onde viriam esses dados":
            show developer_ai thinking
            developer_ai "Do app, do prontuário... Pô, só que o prontuário a gente ainda vai construir, e o app ainda não manda nada."
        "Perguntar se os pacientes concordariam com isso":
            show developer_ai thinking
            developer_ai "Putz, o consentimento. Ninguém assinou nada dizendo que o sono dele podia virar alerta."
    show developer_ai concentrated
    developer_ai "É, nem dá pra começar pelo modelo. Primeiro eu preciso de dado limpo, com permissão, e de meses disso."
    developer_ai "Com dado ruim, a IA só vai errar mais rápido."
    show developer_ai positive
    developer_ai "Mas o rabisco eu vou guardar, hein? Daqui a um ano a gente conversa de novo."
    hide developer_ai
    return

label im_saude_fio_developer_ai_2:
    # IA e palavra vaga
    show developer_ai retorno at sa_lugar(center_zoom)
    with dissolve
    "{i}A jaqueta jeans está aberta sobre a camiseta ocre. [NOME_DEVELOPER_AI] puxa uma cadeira para mostrar o teste que fez.{/i}"
    developer_ai "Ontem à noite eu fiz um teste. Pedi pra uma assistente de IA revisar uns requisitos de exemplo."
    developer_ai "E botei um lá de propósito: 'O sistema deve ser rápido'. Queria ver se ela reclamava."
    show developer_ai retorno_thinking
    developer_ai "Ela devolveu assim: 'O sistema deve responder rapidamente às solicitações do usuário.' Trocou rápido por rapidamente! Eu ainda não sei o que medir."
    menu (tipo="conversa"):
        "Perguntar o que faltava na frase":
            show developer_ai retorno_thinking
            developer_ai "Pô, rápido pra quem? Fazendo o quê, em quantos segundos? Não tem como testar 'rápido'."
        "Perguntar se ele desistiu da IA por isso":
            show developer_ai retorno_positive
            developer_ai "Não! Só mudei a pergunta. Quando eu pedi 'aponte as palavras que não dá para medir', ela achou na hora!"
    show developer_ai retorno_positive
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_ai "Ela troca a palavra e segue em frente. Parece eu no primeiro mês."
    $ cam25_sai()
    developer_ai "Ajudar, ela ajuda. Mas quem tem que saber o que perguntar é a gente."
    hide developer_ai
    return

label im_saude_fio_developer_ai_3:
    # O hackathon
    show developer_ai thinking at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    developer_ai "Ficou sabendo do hackathon? O time da [NOME_DEVELOPER_QUALITY] ganhou. De novo!"
    $ cam25_sai()
    developer_ai "E o nosso app funcionava melhor, sério! Tinha até teste automatizado."
    menu (tipo="conversa"):
        "Perguntar o que o outro time fez de diferente":
            show developer_ai concentrated
            developer_ai "Eles começaram contando o problema de uma pessoa de verdade, com nome e história. Em três minutos o júri já tinha entendido pra que servia."
        "Dizer que funcionar melhor devia contar mais":
            show developer_ai concentrated
            developer_ai "Eu também achava. Só que, se ninguém entende pra que serve, ninguém nem chega a ver que funciona."
    show developer_ai positive
    developer_ai "Eles lá ensaiando a apresentação e a gente rodando o código mais uma vez pra ver se funcionava."
    developer_ai "Da próxima vez eu te chamo pra ensaiar com a gente. Você faz pergunta de quem não sabe nada, e isso ajuda muito."
    "{i}Você decide levar aquilo como elogio.{/i}"
    hide developer_ai
    return


# -------------------------------
# Joseph (developer_coding)
# -------------------------------
label im_saude_fio_developer_coding_1:
    # Risoto e revisão
    show developer_coding neutral at sa_lugar(center_zoom)
    with dissolve
    developer_coding "Já fez risoto? Mas risoto de verdade, não aquele de pacote."
    developer_coding "Não dá pra jogar o caldo todo de uma vez. É uma concha, mexe, espera secar, aí vem outra. São quarenta minutos prestando atenção."
    menu (tipo="conversa"):
        "Perguntar o que risoto tem a ver com código":
            show developer_coding thinking
            developer_coding "Tudo. Revisar código é igualzinho. Se alguém me manda duas mil linhas de uma vez, eu não reviso nada, eu passo o olho e aprovo."
        "Dizer que nunca teve paciência para cozinhar":
            show developer_coding thinking
            developer_coding "Então você vai sofrer com revisão. Brincadeira... Mais ou menos. Revisão também é de concha em concha."
    show developer_coding serious
    developer_coding "Duas mil linhas ninguém revisa. Vinte dá, e com atenção."
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_coding "É por isso que eu vivo pedindo mudança pequena. Parece chatice, mas é pra eu conseguir ler de verdade."
    show developer_coding neutral
    $ cam25_sai()
    developer_coding "Um dia eu trago risoto pra equipe e você vai entender."
    hide developer_coding
    return

label im_saude_fio_developer_coding_2:
    # A sexta-feira
    show developer_coding retorno at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    "{i}De cardigã azul-petróleo e camisa clara, [NOME_DEVELOPER_CODING] apoia a caneca.{/i}"
    $ cam25_sai(3.5)
    developer_coding "Todo mundo aqui já me ouviu falar 'nada de deploy na sexta à noite'. Sabe de onde veio isso?"
    developer_coding "Foi num emprego antigo, no sistema de uma rede de farmácias. Sexta, oito da noite, uma mudança 'pequena' no cálculo de desconto."
    show developer_coding retorno_thinking
    developer_coding "Às nove, nenhuma farmácia conseguia fechar venda. Às dez a gente foi atrás do gerente que aprovou, e ele tava num casamento, sem celular."
    developer_coding "A gente passou o fim de semana inteiro tentando voltar a versão. Ninguém tinha ensaiado como é que volta."
    menu (tipo="conversa"):
        "Perguntar o que mudou depois disso":
            show developer_coding retorno_positive
            developer_coding "Deploy agora é de manhã, com todo mundo acordado e um jeito de desfazer que já foi testado. Parece óbvio, né? Eu só achei óbvio depois."
        "Perguntar se ele ficou com medo de deploy":
            show developer_coding retorno_thinking
            developer_coding "Medo, não. Mas antes de subir qualquer coisa eu pergunto como é que volta."
    show developer_coding retorno_positive
    developer_coding "Desde então, sexta à noite eu só faço risoto."
    hide developer_coding
    return

label im_saude_fio_developer_coding_3:
    # Por que eu sou chato
    show developer_coding thinking at sa_lugar(center_zoom)
    with dissolve
    developer_coding "Posso te contar uma coisa? Não me orgulho muito dela."
    developer_coding "Uns anos atrás eu tinha um estagiário, bom, esforçado. E eu revisava o código dele com uma palavra só: 'refazer'."
    developer_coding "Eu achava que ele ia descobrir o porquê sozinho. Em dois meses ele pediu pra sair. Disse que não sabia o que eu queria."
    menu (tipo="conversa"):
        "Perguntar o que ele faz diferente hoje":
            show developer_coding serious
            developer_coding "Hoje todo comentário meu leva o motivo junto: 'troca esse nome, porque ninguém vai saber que x é a idade do paciente'."
        "Dizer que essa conversa deve ter custado":
            show developer_coding serious
            developer_coding "Custou, e ainda custa. Mas eu prefiro contar do que fazer de novo."
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_coding "Quem só lê 'refazer' não tem como adivinhar o resto. Eu demorei pra entender isso."
    show developer_coding neutral
    $ cam25_sai()
    developer_coding "Então, se eu comentar seu código e esquecer de dizer o porquê, me pergunta. Pode cobrar mesmo."
    hide developer_coding
    return


# -------------------------------
# Robert (developer_management)
# -------------------------------
label im_saude_fio_developer_management_1:
    # Gerente aos 28
    show developer_management thinking at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    developer_management "Sabe com quantos anos eu virei gerente? Vinte e oito! O [NOME_DEVELOPER_CODING] já programava há mais tempo do que eu."
    developer_management "E na primeira reunião eu quis parecer que sabia tudo. Decidi a arquitetura sozinho, em cinco minutos."
    $ cam25_sai()
    developer_management "O [NOME_DEVELOPER_PROJECT] ficou quieto. Duas semanas depois a gente tava refazendo tudo, do jeito que ele teria sugerido se eu tivesse perguntado."
    menu (tipo="conversa"):
        "Perguntar como ele decide hoje":
            show developer_management serious
            developer_management "Eu pergunto antes, e pra quem entende do assunto, mesmo que seja o mais quieto da sala. Depois eu decido, e a responsabilidade é minha."
        "Perguntar se ainda se sente inseguro":
            show developer_management serious
            developer_management "Toda semana. A diferença é que hoje eu falo. Quando eu escondia, acabava decidindo mal."
    developer_management "Eles sabem muito mais do que eu. O que eu sei é pra quem perguntar cada coisa."
    show developer_management thinking
    developer_management "E isso também é uma habilidade, pode anotar."
    hide developer_management
    return

label im_saude_fio_developer_management_2:
    # O quadro
    show developer_management retorno at sa_lugar(center_zoom)
    with dissolve
    "{i}Hoje [NOME_DEVELOPER_MANAGEMENT] trocou a camiseta listrada por uma camisa verde com bolso. A prancheta continua junto dele.{/i}"
    "{i}[NOME_DEVELOPER_MANAGEMENT] mostra no celular o quadro da equipe. Cada pessoa tem uma linha. Na coluna 'Fazendo', nunca há mais de dois cartões.{/i}"
    developer_management "Já reparou na regra? São dois cartões em andamento por pessoa, nem um a mais."
    menu (tipo="conversa"):
        "Perguntar se isso não deixa a equipe mais lenta":
            show developer_management retorno_thinking
            developer_management "Parece, mas é assim que as coisas terminam. Quando eu deixava seis pra cada um, chegava sexta com trinta cartões em andamento e nenhum pronto."
        "Perguntar o que acontece quando chega algo urgente":
            show developer_management retorno_thinking
            developer_management "Alguém para um cartão e escreve por quê. Se a urgência entra e nada sai, o trabalho só acumula."
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_management "Antes eu olhava pro quadro e via todo mundo trabalhando, e não tinha uma tarefa pronta pra entregar."
    show developer_management retorno_positive
    $ cam25_sai()
    developer_management "E cartão parado a gente chama de bloqueio. Bloqueio se fala na hora, não dá pra esperar a reunião da semana que vem."
    hide developer_management
    return

label im_saude_fio_developer_management_3:
    # O guarda-chuva
    show developer_management thinking at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    "{i}[NOME_DEVELOPER_MANAGEMENT] guarda o celular com um suspiro. A tela ainda mostrava um e-mail com três pontos de exclamação.{/i}"
    $ cam25_sai(3.5)
    if im_semana_atual < 8:
        developer_management "É a diretoria do Instituto. Querem saber por que o sistema não fica pronto 'logo'."
    else:
        developer_management "É a diretoria do Instituto. O sistema acabou de entrar no ar e já querem saber da próxima versão."
    developer_management "Sou eu que respondo a esses e-mails. Parte do meu trabalho é resolver isso com a diretoria antes que comecem a cobrar vocês também."
    menu (tipo="conversa"):
        "Perguntar o que ele responde para a diretoria":
            show developer_management serious
            developer_management "Com número: o que já tá pronto, o que falta, quanto a equipe entrega por semana. Quando eles veem o número, a ansiedade diminui."
        "Perguntar quem protege o próprio gerente":
            show developer_management serious
            developer_management "Boa pergunta. Eu corro no domingo, e tenho uma colega de outra empresa que escuta as minhas reclamações. Recomendo as duas coisas."
    developer_management "Prazo apertado eu ainda consigo negociar com eles. Agora, se vocês se esgotarem, aí eu não sei o que fazer."
    developer_management "Se a semana pesar demais, me fala. Isso também entra no planejamento."
    hide developer_management
    return


# -------------------------------
# Daiana (developer_quality)
# -------------------------------
label im_saude_fio_developer_quality_1:
    # Professora
    show developer_quality positive at sa_lugar(center_zoom)
    with dissolve
    developer_quality "Antes de trabalhar com QA eu dava aula, sabia? Matemática, no ensino médio, pra seis turmas."
    developer_quality "Logo no começo eu percebi uma coisa. Quando o aluno tava com pressa, pulava uma parte da conta e era ali que ele se enrolava."
    menu (tipo="conversa"):
        "Perguntar por que ela trocou a sala de aula pelo software":
            show developer_quality thinking
            developer_quality "O sistema de notas da escola fechou a média errada da turma inteira, e fui eu que achei o erro. Gostei de achar!"
        "Perguntar se ela ainda pensa como professora":
            show developer_quality thinking
            developer_quality "O tempo todo. Se alguém me diz 'era óbvio', eu já penso: óbvio pra quem?"
    show developer_quality serious
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_quality "Os meus checklists vêm daí. É uma aula curtinha, pra quem não tem tempo de assistir à aula inteira."
    show developer_quality positive
    developer_quality "Com a lista na mão, nem quem tá com pressa pula etapa."
    $ cam25_sai()
    developer_quality "Vou te mandar o meu de revisão de requisitos. São doze itens, e o décimo segundo é 'releia o primeiro'."
    hide developer_quality
    return

label im_saude_fio_developer_quality_2:
    # O pudim
    show developer_quality retorno at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    "{i}[NOME_DEVELOPER_QUALITY] chega com um cardigã terracota sobre a blusa clara e o caderno de sempre debaixo do braço.{/i}"
    developer_quality "Você já sabe da tradição? Quem conta o melhor bug do mês ganha pudim, e sou eu que faço!"
    developer_quality "E o recorde ainda é meu. Quer ouvir?"
    "{i}Ela não espera resposta.{/i}"
    developer_quality "Um sistema de agendamento aceitou consulta no dia 30 de fevereiro. Por dois anos!"
    show developer_quality retorno_thinking
    $ cam25_sai()
    developer_quality "O paciente recebia a confirmação, aparecia lá no dia 2 de março, e cadê a consulta? Ninguém tinha nada marcado."
    menu (tipo="conversa"):
        "Perguntar como ninguém percebeu por dois anos":
            show developer_quality retorno_thinking
            developer_quality "Porque ninguém testou uma data impossível. Todo mundo testou o que esperava que a pessoa digitasse."
        "Perguntar como ela achou o erro":
            show developer_quality retorno_thinking
            developer_quality "Lendo a regra da data. Ela dizia 'dia entre 1 e 31' e mais nada."
    developer_quality "E ninguém tinha escrito que não podia, né?"
    show developer_quality retorno_positive
    developer_quality "Se você achar um melhor, o pudim é seu. Mas já aviso que a régua tá alta."
    hide developer_quality
    return

label im_saude_fio_developer_quality_3:
    # Qualidade não é fase
    show developer_quality serious at sa_lugar(center_zoom)
    with dissolve
    developer_quality "Sabe por que eu vou nas reuniões desde a primeira do projeto? Tem muita gente que acha que eu só devia aparecer na semana de testes."
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_quality "Num emprego antigo era assim. Eu recebia o sistema pronto e uma lista de requisitos que ninguém conseguia testar."
    show developer_quality thinking
    $ cam25_sai()
    developer_quality "Eu achava o problema e ouvia: 'agora não dá mais pra mudar'."
    menu (tipo="conversa"):
        "Perguntar o que ela faz nas reuniões do começo":
            show developer_quality serious
            developer_quality "Eu repito a mesma pergunta: 'como é que a gente vai saber que isso tá certo?'. Se ninguém sabe responder, o requisito ainda não tá pronto."
        "Perguntar se a equipe estranhou no começo":
            show developer_quality positive
            developer_quality "Estranhou, até o primeiro mês sem bug grave em produção. Depois disso começaram a me chamar!"
    developer_quality "Hoje eu prefiro perguntar logo no começo, enquanto ainda dá pra mudar."
    hide developer_quality
    return


# -------------------------------
# Heitor (developer_project)
# -------------------------------
label im_saude_fio_developer_project_1:
    # O guardanapo
    show developer_project thinking at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    "{i}[NOME_DEVELOPER_PROJECT] desenha num guardanapo de papel. Duas caixas, uma linha entre elas, um traço e um tridente na ponta.{/i}"
    $ cam25_sai(3.5)
    "{i}Ele vira o guardanapo para você e espera.{/i}"
    menu (tipo="conversa"):
        "Perguntar o que é o tridente":
            show developer_project confident
            developer_project "Quer dizer 'muitos'. Um paciente, muitos atendimentos."
        "Perguntar por que só duas caixas":
            show developer_project confident
            developer_project "Porque essas duas vêm primeiro. O resto a gente pendura nelas."
    developer_project "O paciente tem muitos atendimentos, e cada atendimento é de um paciente só. O resto é detalhe."
    "{i}Ele acrescenta uma terceira caixa, 'Escala', ligada a 'Atendimento'. Olha para você de novo.{/i}"
    developer_project "E aqui, é uma escala por atendimento ou são várias?"
    "{i}Você pensa um pouco e responde que, numa consulta, a médica pode aplicar mais de uma. Ele desenha outro tridente.{/i}"
    developer_project "Isso. Pode ficar com o guardanapo."
    hide developer_project
    return

label im_saude_fio_developer_project_2:
    # Versionar o histórico
    show developer_project retorno at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_PROJECT] afrouxa o blazer azul-marinho e mostra uma anotação no celular.{/i}"
    developer_project "Uma pergunta: se a médica corrige o peso do paciente, o que o sistema faz com o peso antigo?"
    menu (tipo="conversa"):
        "Responder que troca pelo valor novo":
            show developer_project retorno_thinking
            developer_project "É o que quase todo sistema faz. E tá errado."
        "Responder que guarda os dois":
            show developer_project retorno_positive
            developer_project "Isso. Guarda os dois, com a data e com quem mudou."
    show developer_project retorno_positive
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_project "Prontuário a gente nunca sobrescreve. Mudou alguma coisa, vira uma versão nova, e a antiga continua lá."
    developer_project "Se daqui a um ano alguém perguntar 'o que a médica sabia naquele dia?', a resposta tem que existir."
    developer_project "Se alguém apaga, depois ninguém sabe o que aconteceu."
    $ cam25_sai()
    "{i}Ele volta para a tela. Para [NOME_DEVELOPER_PROJECT], foi uma conversa longa.{/i}"
    hide developer_project
    return

label im_saude_fio_developer_project_3:
    # Falar pouco
    show developer_project thinking at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_PROJECT] tira do bolso um tabuleiro de xadrez dobrável, com uma partida pela metade.{/i}"
    menu (tipo="conversa"):
        "Perguntar se ele joga muito":
            developer_project "Já joguei mais, campeonato e tudo, na adolescência. Hoje é só uma partida por semana, por correspondência."
        "Perguntar de quem é a vez":
            show developer_project confident
            developer_project "Minha. Faz três dias."
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_project "Olha aqui. Se eu mexer uma peça, já muda o que eu posso fazer com as outras. Por isso eu demoro."
    show developer_project serious
    developer_project "Em reunião é igual. Tudo que eu falo vira tarefa de alguém."
    developer_project "Tem gente que acha que eu sou tímido. Às vezes eu só tô pensando se vale a pena dar esse trabalho todo."
    $ cam25_sai()
    "{i}Ele move um bispo, anota o lance num papelzinho e, pela primeira vez, sorri.{/i}"
    hide developer_project
    return


# -------------------------------
# Mateus (developer_security)
# -------------------------------
label im_saude_fio_developer_security_1:
    # Devagar
    show developer_security serious at sa_lugar(center_zoom)
    with dissolve
    "{i}[NOME_DEVELOPER_SECURITY] fala devagar, como quem escolhe cada palavra.{/i}"
    developer_security "As pessoas acham que eu sou lento. Eu sou é devagar, e de propósito."
    developer_security "No meu primeiro incidente, invadiram um servidor, e todo mundo correu pra 'limpar' a máquina."
    show developer_security thinking
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_security "Reiniciaram, apagaram os arquivos estranhos, trocaram as senhas. Em uma hora o servidor tava limpo."
    $ cam25_sai()
    developer_security "E a gente nunca soube por onde a pessoa entrou."
    menu (tipo="conversa"):
        "Perguntar o que devia ter sido feito":
            show developer_security serious
            developer_security "Primeiro isolar e copiar tudo. Depois investigar, e só no fim limpar. Tem que ser nessa ordem."
        "Perguntar se a invasão se repetiu":
            show developer_security serious
            developer_security "Se repetiu. Três semanas depois."
    developer_security "Na pressa de limpar o servidor, a gente acabou apagando justamente o que precisava pra investigar."
    hide developer_security
    return

label im_saude_fio_developer_security_2:
    # O bonsai
    show developer_security retorno at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    "{i}O colete de bolsos está aberto sobre a camiseta cinza. [NOME_DEVELOPER_SECURITY] pega o celular para mostrar uma foto.{/i}"
    $ cam25_sai(3.5)
    "{i}[NOME_DEVELOPER_SECURITY] mostra no celular a foto de um bonsai pequeno, com uma tesoura minúscula ao lado. Fica na mesa dele, lá em cima.{/i}"
    developer_security "Esse aí tem doze anos. Era do meu avô."
    developer_security "Toda semana eu tiro um ou dois galhos. Se eu esqueço um mês, ele cresce torto e não volta mais."
    menu (tipo="conversa"):
        "Perguntar se dá para comparar com o trabalho dele":
            show developer_security retorno_thinking
            developer_security "Dá, sim. Permissão de acesso cresce igualzinho. Alguém precisa entrar num sistema por uma semana, e depois ninguém lembra de tirar."
        "Perguntar se ele não fica com pena de cortar":
            show developer_security retorno_thinking
            developer_security "No começo eu ficava. Mas o galho que eu não corto tira força do resto. Com acesso esquecido acontece a mesma coisa."
    developer_security "Se a gente não revisar os acessos, daqui a pouco a pessoa consegue entrar até onde não devia."
    show developer_security retorno_positive
    developer_security "Cada pessoa fica com o mínimo que precisa pro trabalho dela. Nem um galho a mais."
    hide developer_security
    return

label im_saude_fio_developer_security_3:
    # A planilha no e-mail
    show developer_security serious at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_security "Você já deve ter reparado que eu insisto muito nessa história de dado de paciente. Vou te contar por quê."
    developer_security "Num emprego antigo, uma colega mandou uma planilha pro e-mail errado. Tinha nome, telefone e diagnóstico de quatrocentas pessoas."
    show developer_security thinking
    developer_security "Ela não fez por mal. O nome do destinatário era parecido, e o sistema completou sozinho."
    $ cam25_sai()
    developer_security "Eu ajudei a ligar pra cada paciente, um por um, pra avisar. A gente levou duas semanas."
    menu (tipo="conversa"):
        "Perguntar o que ele aprendeu com as ligações":
            show developer_security serious
            developer_security "Uma senhora me perguntou se o patrão dela ia ver. E eu não sabia responder."
        "Perguntar o que mudou na empresa depois":
            show developer_security serious
            developer_security "Nunca mais saiu planilha de paciente por e-mail. Devia ter sido sempre assim."
    hide developer_security
    return


# -------------------------------
# César (developer_test)
# -------------------------------
label im_saude_fio_developer_test_1:
    # Corrida
    show developer_test enthusiastic at sa_lugar(center_zoom)
    with dissolve
    developer_test "Hoje eu corri dez quilômetros antes das seis da manhã! E ainda achei dois casos de teste no caminho."
    menu (tipo="conversa"):
        "Perguntar como se acha caso de teste correndo":
            show developer_test confident
            developer_test "Correndo, a cabeça fica solta. Aí eu imagino alguém usando o sistema e fazendo justo o que não devia."
        "Perguntar se ele não prefere dormir mais":
            show developer_test confident
            developer_test "Prefiro! Só que a minha cabeça pensa melhor depois do quinto quilômetro. Antes disso é só sofrimento."
    show developer_test thinking
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    developer_test "A de hoje foi: e se a médica abrir o mesmo paciente em duas abas e salvar nas duas? Qual é que vale?"
    developer_test "Ninguém tinha pensado nisso. Agora tem um teste só pras duas abas."
    show developer_test enthusiastic
    $ cam25_sai()
    developer_test "Tem gente que corre ouvindo música. Eu corro pensando: e se o usuário fizer o contrário?"
    hide developer_test
    return

label im_saude_fio_developer_test_2:
    # A base apagada
    show developer_test serious at sa_lugar(center_zoom)
    with dissolve
    developer_test "Já te contei que eu apaguei uma base de dados? Foi só metade, na verdade, mas na hora parecia que tinha sido tudo."
    developer_test "Eu achei que era a base de testes, e era a de produção! Os dois terminais eram idênticos."
    show developer_test thinking
    developer_test "Eu lembro do silêncio. Fiquei uns cinco segundos olhando pra tela, sem respirar."
    menu (tipo="conversa"):
        "Perguntar como eles recuperaram":
            show developer_test serious
            developer_test "Com o backup da noite anterior. A gente perdeu meio dia de cadastro, e eu liguei pra cada pessoa que tinha cadastrado alguma coisa."
        "Perguntar se ele levou bronca":
            show developer_test serious
            developer_test "O chefe só perguntou: 'o que a gente muda pra isso não acontecer de novo?'. Foi pior que bronca."
    $ cam25_foco(0.5, 0.32, 1.18)
    developer_test "Hoje, no meu terminal, produção tem fundo vermelho. Aprendi do pior jeito."
    show developer_test confident
    $ cam25_sai()
    developer_test "Agora eu conto rindo, mas na época não teve graça nenhuma."
    hide developer_test
    return

label im_saude_fio_developer_test_3:
    # Quem quebra
    show developer_test retorno at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.5, 0.32, 1.18, t=0)
    "{i}De moletom aberto e jeans, [NOME_DEVELOPER_TEST] já está com o celular na mão, pronto para inventar outro teste.{/i}"
    $ cam25_sai(3.5)
    developer_test "Quer saber qual é o meu teste favorito? Idade: duzentos anos!"
    developer_test "Tem também CPF com letra, nome com emoji, data de nascimento no ano que vem... E colar um texto de três páginas no campo 'telefone'."
    menu (tipo="conversa"):
        "Perguntar se alguém de verdade faria isso":
            show developer_test retorno_thinking
            developer_test "Faria, mas sem querer. A pessoa cola o que já tava copiado, o gato pisa no teclado..."
        "Perguntar se ele não está procurando problema":
            show developer_test retorno_positive
            developer_test "Tô! É isso mesmo que eu faço. Melhor eu achar agora do que a médica achar com o paciente na frente dela."
    show developer_test retorno_positive
    developer_test "O caminho feliz todo mundo testa. Eu fico com a bagunça."
    developer_test "Usuário não lê manual, ele sai apertando tudo!"
    hide developer_test
    return


# -------------------------------
# Dra. Nathalia (doutora_2)
# -------------------------------
label im_saude_fio_doutora_2_1:
    # Por que o tabagismo
    show doutora_2 neutral at sa_lugar(center_zoom)
    with dissolve
    doutora_2 "Quer saber por que eu escolhi tabagismo? Todo mundo pergunta. Não é a área mais charmosa, eu sei."
    doutora_2 "Meu avô parou de fumar sete vezes. Sete! A família inteira já tinha desistido de acreditar."
    show doutora_2 positive at sa_lugar(center_zoom)
    doutora_2 "E na sétima deu certo. Sabe o que mudou? Uma enfermeira do posto ligava pra ele toda semana, só pra perguntar como ele tava."
    menu (tipo="conversa"):
        "Perguntar se ele chegou a saber que ela virou médica por isso":
            doutora_2 "Soube! Ele foi na minha formatura, sem cigarro no bolso, e chorou mais do que eu."
        "Perguntar o que aquela enfermeira fazia de especial":
            doutora_2 "Ela não esquecia dele, só isso. Parece pouco, mas pra quem tá tentando parar é quase tudo."
    show doutora_2 serious at sa_lugar(center_zoom)
    $ cam25_foco(0.5, 0.34, 1.12, t=6.0)
    doutora_2 "Olha, parar de fumar é a coisa mais difícil que eu já vi alguém tentar."
    $ cam25_sai()
    doutora_2 "Quando eu peço um sistema que lembre dos pacientes, eu tô pensando naquela ligação de toda semana."
    hide doutora_2
    return

label im_saude_fio_doutora_2_2:
    # O café do plantão
    show doutora_2 neutral at sa_lugar(center_zoom)
    with dissolve
    $ cam25_foco(0.3, 0.42, 1.10, t=0)
    $ cam25_foco(0.7, 0.42, 1.10, t=8.0)
    "{i}A [NOME_DOUTORA_2] segura uma caneca enorme de café com as duas mãos.{/i}"
    doutora_2 "Ontem eu fiz plantão de vinte e quatro horas, e essa aqui já é a quarta caneca. Não conta pra ninguém, viu?"
    $ cam25_sai()
    doutora_2 "Sabe como é plantão? Eu esqueço de almoçar, esqueço de beber água... E às vezes eu esqueço um exame pendente."
    menu (tipo="conversa"):
        "Perguntar como ela faz para não esquecer hoje":
            doutora_2 "É post-it no monitor, lembrete no celular e sorte. Essa parte da sorte é que me preocupa."
        "Perguntar se foi por isso que ela pediu notificações":
            doutora_2 "Foi. A [NOME_DOUTORA_1] acha que é pressa minha, mas é cansaço. Cansada eu não lembro de nada."
    show doutora_2 serious at sa_lugar(center_zoom)
    doutora_2 "Se no plantão eu esqueço até o almoço, o sistema não pode ficar dependendo da minha memória."
    doutora_2 "Agora deixa eu tomar esse café antes que esfrie. Do café eu não esqueço nunca!"
    hide doutora_2
    return

label im_saude_fio_doutora_2_3:
    # A tela verdinha
    show doutora_2 retorno at sa_lugar(center_zoom)
    with dissolve
    "{i}Sem o jaleco, de camisa azul-clara, [NOME_DOUTORA_2] aproveita a pausa fora das consultas para rever os avisos da tela com você.{/i}"
    doutora_2 "Lembra da tela verdinha que eu pedi de brincadeira? Então, tem uma história por trás."
    show doutora_2 retorno_thinking
    doutora_2 "O Dr. Paulo, aqui do Instituto, é daltônico. Pra ele, vermelho e verde são quase a mesma cor."
    doutora_2 "E no sistema antigo o paciente atrasado ficava com o nome em vermelho, só isso, sem nada escrito."
    menu (tipo="conversa"):
        "Perguntar como ele se virava":
            doutora_2 "Ele pedia pra recepção ler a lista pra ele. Todo dia! E nunca reclamou, a gente é que demorou pra perceber."
        "Perguntar o que ela gostaria no lugar":
            doutora_2 "Uma palavrinha do lado do nome: 'Atrasado', 'Exame pendente'. A cor pode até continuar, mas sozinha não serve."
    $ cam25_foco(0.5, 0.32, 1.18)
    doutora_2 "Se o aviso for só a cor, o Dr. Paulo não vê. Escreve o que é, tá?"
    show doutora_2 retorno_positive
    $ cam25_sai()
    doutora_2 "E a tela inicial pode deixar verdinha, se quiser. Só não esquece de escrever o aviso."
    hide doutora_2
    return


# -------------------------------
# Descansar (§3.4). Valem para qualquer semana.
# -------------------------------
label im_saude_descansar_cafe:
    "{i}Você passa um café na cafeteira de vidro e se senta na banqueta perto da janela.{/i}"
    if im_semana_atual == 4:
        "{i}A copa está cheia de gente voltando do almoço. Você acha um canto e espera o movimento passar.{/i}"
    "{i}O barulho da cafeteira, o cheiro do pó fresco, a luz entrando de lado. Por alguns minutos, ninguém precisa de nada seu.{/i}"
    if energia_cansaco():
        "{i}Você quase cochila na banqueta. Alguém deixa uma xícara do seu lado e não diz nada.{/i}"
    return

label im_saude_descansar_praca:
    "{i}Você atravessa a rua e escolhe o banco à sombra de uma palmeira-imperial.{/i}"
    if im_semana_atual == 4:
        "{i}A praça está cheia de gente do campus com marmita no colo. Mesmo assim, o seu banco continua livre.{/i}"
    "{i}O vento vem da baía. Um bem-te-vi canta no galho de cima, insistente, como se cobrasse alguma coisa.{/i}"
    if energia_cansaco():
        "{i}Você fecha os olhos por dez minutos e acorda com o celular vibrando no bolso. Era só o grupo da equipe mandando meme.{/i}"
    "{i}Você volta andando devagar, sem pressa de chegar.{/i}"
    return
