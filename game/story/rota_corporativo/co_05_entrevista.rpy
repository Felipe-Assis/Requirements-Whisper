# co_05_entrevista.rpy
# Semana 2, quarta, 10h às 12h. Entrevista com Rosângela e Edson. Decisões 3, 4 e 5
# (co_ok_episodio, co_ok_ambiguidade, co_ok_conflito), registro co_reg_elicitacao,
# contatos dos stakeholders e conquista co_conq_escuta. Fonte: docs/rotas/corporativo.md, co_05.

label co_05_entrevista:
    $ set_available("co_legado", "co_dev", "co_qualidade")
    $ set_time(9, 20)
    call cidade_trajeto("republica", "torre_vertice", hora=(10, 0)) from _cv_co_quarta
    $ set_time(10, 0)

    play music music_office_relaxed fadein 1.0
    scene bg torre_reuniao_dia
    with fade

    "{i}Quarta-feira, 10h, na sala de reuniões. [NOME_CO_MENTORA] abre o caderno vinho. Você abre o notebook com o roteiro de segunda.{/i}"

    show co_mentora neutral at torre_aberto_perto
    with dissolve
    co_mentora "Lembra do combinado: você conduz e eu vou anotando. Se precisar, eu entro."

    show co_supervisora neutral at torre_aberto_porta
    with dissolve
    "{i}[NOME_CO_SUPERVISORA] chega primeiro, com o headset no pescoço e o relatório de SLA impresso e dobrado na mão.{/i}"
    co_supervisora "Bom dia! Eu tenho até meio-dia, que a minha equipe tá no pico e eu deixei a fila com o Paulo."
    co_mentora "SLA é o prazo combinado de atendimento. Na central, ele manda em tudo."

    hide co_supervisora with dissolve
    show co_supervisora neutral at torre_aberto_meio
    show co_solicitante neutral at torre_aberto_porta
    with dissolve
    "{i}[NOME_CO_SOLICITANTE] entra logo depois, de colete refletivo e capacete debaixo do braço.{/i}"
    co_solicitante "Fala, pessoal! Desculpa o colete, é que eu vim direto de uma subestação em Nova Iguaçu."

    co_mentora "[player_name] está no estágio do Projeto Compasso e é quem vai conduzir a conversa hoje. Pode começar."
    # Todos à mesa: o plano fecha e fica aqui até a despedida.
    hide co_mentora
    hide co_supervisora
    hide co_solicitante
    with dissolve
    scene bg torre_reuniao_mesa
    show co_mentora neutral at torre_mesa_de_pe
    show co_supervisora mesa_neutral at torre_mesa_centro
    show co_solicitante mesa_neutral at torre_mesa_direita
    with dissolve
    "{i}Três pares de olhos se viram para você.{/i}"

    menu (tipo="trabalho", questao="co_ok_episodio"):
        "Como você abre a conversa?"

        "Pergunto se preferem um aplicativo ou uma página web.":
            $ co_erro("co_ok_episodio")
            show co_mentora thinking at torre_mesa_de_pe
            "{i}[NOME_CO_MENTORA] se inclina e fala baixo:{/i}"
            co_mentora "Isso já é solução. A gente ainda nem sabe o que precisa mudar para eles. Se responderem \"aplicativo\", a gente vai construir uma coisa sem saber para quê."

        "Pergunto da última vez que um chamado deu errado." (ajuda=True, orientacao=_("Pedir um episódio de acompanhamento que falhou revela o percurso, a informação ausente e o impacto no trabalho, antes de transformar o pedido em uma lista de funcionalidades.")):
            $ co_acerto("co_ok_episodio")
            show co_mentora neutral at torre_mesa_de_pe
            "{i}[NOME_CO_MENTORA] faz um sinal discreto de aprovação.{/i}"
            co_mentora "Boa. Agora deixa eles contarem. Assim a gente descobre quem teve o problema, o que aconteceu e quanto isso custou."

        "Pergunto se um aviso automático de chamado resolvido já ajudaria.":
            $ co_erro("co_ok_episodio")
            show co_mentora thinking at torre_mesa_de_pe
            "{i}[NOME_CO_MENTORA] se inclina e fala baixo:{/i}"
            co_mentora "Essa pergunta já leva a resposta junto. O [NOME_CO_SOLICITANTE] pode dizer que sim por educação, e a gente continua sem saber qual é o problema."

    if not co_ok_episodio:
        co_mentora "Volta um passo. Em vez de pedir opinião, pede para eles contarem uma vez que aconteceu."
        menu (tipo="trabalho", questao="co_ok_episodio"):
            "Como você reformula a abertura?"
            "[NOME_CO_SOLICITANTE], quando foi a última vez que você precisou saber de um chamado e não conseguiu?" (ajuda=True, orientacao=_("Pedir um episódio de acompanhamento que falhou revela o percurso, a informação ausente e o impacto no trabalho, antes de transformar o pedido em uma lista de funcionalidades.")):
                show co_mentora neutral at torre_mesa_de_pe
                co_mentora "Isso. Agora deixa ele falar."

    show co_solicitante mesa_thinking at torre_mesa_direita
    co_solicitante "Foi semana retrasada. O notebook do Wellington, um técnico meu, ficou sem VPN. E sem VPN ele não baixa as ordens de serviço."
    co_solicitante "Liguei pra central de manhã e me disseram que tava com o grupo de rede. Liguei de tarde, aí já tava em análise."
    $ cam25_foco(0.8, y=0.6, z=1.12)
    co_solicitante "No outro dia cedo eu liguei de novo, e a terceira pessoa me disse que tinha sido resolvido na véspera. Na véspera! E ninguém tinha escrito nada."
    co_solicitante "E o Wellington ficou um dia inteiro parado na base, esperando. Um dia de campo perdido!"
    show co_supervisora mesa_thinking at torre_mesa_centro
    $ cam25_sai()
    "{i}[NOME_CO_SUPERVISORA] franze a testa e anota alguma coisa na margem do relatório.{/i}"

    $ advance_minutes(25)
    show co_solicitante mesa_neutral at torre_mesa_direita
    co_solicitante "Olha, eu não entendo de sistema. Eu só quero acompanhar fácil, sabe?"

    menu (tipo="trabalho", questao="co_ok_ambiguidade"):
        "O que fazer com \"fácil\"?"

        "Registro \"o acompanhamento deve ser fácil\".":
            $ co_erro("co_ok_ambiguidade")
            show co_mentora thinking at torre_mesa_de_pe
            co_mentora "Assim a equipe entende \"fácil\" de um jeito, o [NOME_CO_SOLICITANTE] entende de outro, e ninguém consegue testar."

        "Troco por \"intuitivo e moderno\".":
            $ co_erro("co_ok_ambiguidade")
            show co_mentora thinking at torre_mesa_de_pe
            co_mentora "Se o Edson ligar de novo, o que ele queria ter descoberto sozinho sobre o chamado?"

        "Pergunto o que ele precisa fazer." (ajuda=True, orientacao=_("Perguntar o que precisava acontecer esclarece o resultado esperado. Assim uma expressão vaga vira uma tarefa que o solicitante e a equipe conseguem conferir do mesmo modo.")):
            $ co_acerto("co_ok_ambiguidade")
            show co_solicitante mesa_thinking at torre_mesa_direita
            co_solicitante "Conseguir fazer? Hum... Abrir o chamado pelo número e ver o estado, quem pegou e o que foi feito."
            co_solicitante "Se eu tivesse visto isso, não tinha ligado nenhuma vez."

    if not co_ok_ambiguidade:
        co_mentora "Ele falou que quer que seja \"fácil\". O que a gente ainda não sabe é o que ele precisa conseguir fazer."
        menu (tipo="trabalho", questao="co_ok_ambiguidade"):
            "Como você pergunta de novo?"
            "O que precisava acontecer para você não ter ligado três vezes?" (ajuda=True, orientacao=_("Perguntar o que precisava acontecer esclarece o resultado esperado. Assim uma expressão vaga vira uma tarefa que o solicitante e a equipe conseguem conferir do mesmo modo.")):
                show co_solicitante mesa_thinking at torre_mesa_direita
                co_solicitante "Eu conseguir abrir o chamado pelo número e ver o estado, quem pegou e o que foi feito. Só isso!"

    show co_mentora neutral at torre_mesa_de_pe
    co_mentora "Então vamos combinar: quando o protótipo ficar pronto, você procura um chamado na nossa frente, e ninguém ajuda. Aí a gente descobre se ficou fácil."

    $ advance_minutes(20)
    show co_supervisora mesa_thinking at torre_mesa_centro
    co_supervisora "Posso falar? Pra ele ver o que foi feito, o atendente vai ter que escrever a solução. E eu já sei onde isso vai parar."
    co_supervisora "Descrição obrigatória aumenta o TMA. A minha equipe hoje tá em seis minutos e quarenta por chamado, já tá no limite."
    co_mentora "TMA é o tempo médio de atendimento de cada chamado."
    co_supervisora "Eu preciso é de um relatório de SLA em que dê pra confiar. Mais um campo pra preencher, não!"
    show co_solicitante mesa_neutral at torre_mesa_direita
    co_solicitante "Mas se ninguém escreve, eu ligo! E cada ligação minha também é tempo da sua equipe, [NOME_CO_SUPERVISORA]."
    co_supervisora "E cada minuto que o atendente passa escrevendo é um minuto a menos na próxima ligação!"
    "{i}Silêncio. Os dois olham para você.{/i}"

    # Pista da observação na central (tempo livre da semana 1). Fora da contagem.
    call pista_lembrar("co_p_ligacoes") from _pl_co05_conflito

    menu (tipo="trabalho", questao="co_ok_conflito"):
        "[NOME_CO_SUPERVISORA] e [NOME_CO_SOLICITANTE] puxam para lados opostos. Como você conduz?"

        "Pergunto o que cada um quer evitar e busco um dado em comum." (ajuda=True, orientacao=_("Entender o prejuízo que cada pessoa quer evitar permite negociar com um objetivo e uma evidência compartilhados, em vez de escolher um lado apenas pela posição de quem pediu.")):
            $ co_acerto("co_ok_conflito")
            co_supervisora "Evitar? Eu quero evitar fila. E retrabalho, atendente respondendo a mesma coisa três vezes."
            co_solicitante "Eu quero parar de ter que ligar. E não quero mais técnico meu perdendo o dia."

        "A [NOME_CO_SUPERVISORA] é a gestora do processo. Ela decide.":
            $ co_erro("co_ok_conflito")
            show co_solicitante mesa_thinking at torre_mesa_direita
            "{i}[NOME_CO_SOLICITANTE] cruza os braços e se cala.{/i}"
            show co_mentora serious at torre_mesa_de_pe
            co_mentora "E onde a gente vai anotar o que o [NOME_CO_SOLICITANTE] precisa? Se ele continuar tendo que ligar, para que a gente está fazendo o Compasso?"

        "Anoto os dois pedidos como estão e deixo a equipe decidir depois.":
            $ co_erro("co_ok_conflito")
            show co_mentora serious at torre_mesa_de_pe
            co_mentora "Aí ficam duas regras que se contradizem e a decisão vai para quem nem conhece a central. Quando isso aparecer na inspeção, vai dar muito mais trabalho para corrigir."

    if not co_ok_conflito:
        show co_mentora neutral at torre_mesa_de_pe
        co_mentora "Cada um quer uma coisa, mas talvez os dois estejam com medo da mesma. Pergunta isso para eles."
        menu (tipo="trabalho", questao="co_ok_conflito"):
            "Como você retoma?"
            "O que cada um de vocês quer evitar?" (ajuda=True, orientacao=_("Entender o prejuízo que cada pessoa quer evitar permite negociar com um objetivo e uma evidência compartilhados, em vez de escolher um lado apenas pela posição de quem pediu.")):
                show co_solicitante mesa_neutral at torre_mesa_direita
                co_supervisora "Fila, claro. E retrabalho, atendente respondendo a mesma coisa três vezes."
                co_solicitante "Pra mim, é ter que ficar ligando. E técnico meu perdendo o dia."

    show co_supervisora mesa_thinking at torre_mesa_centro
    "{i}Você pergunta quantas ligações da central são de gente cobrando andamento. [NOME_CO_SUPERVISORA] folheia o relatório e corre o dedo por uma coluna.{/i}"
    co_supervisora "Cobrança de andamento... 18\%. É quase uma em cada cinco ligações."
    if "co_p_ligacoes" in pistas_usadas:
        "{i}Você lembra dos risquinhos no post-it do Paulo. Alguém já estava contando.{/i}"
    co_supervisora "Isso é fila, é retrabalho... Olha, eu nunca tinha visto por esse lado."
    show co_solicitante mesa_neutral at torre_mesa_direita
    co_solicitante "Então, se a pessoa vê o que foi feito, ela não liga. E a sua fila diminui!"
    show co_supervisora mesa_neutral at torre_mesa_centro
    co_supervisora "Tá, descrição obrigatória eu aceito, se for curta e se já tiver modelo pronto pros casos de sempre: senha, VPN, notebook."
    co_solicitante "Fechado! Três linhas já tá ótimo, hoje não vem nenhuma."
    show co_mentora neutral at torre_mesa_de_pe
    co_mentora "Anotei: descrição curta e obrigatória, com modelo pronto. E o motivo, que são os 18\% das ligações."

    $ advance_minutes(30)
    "{i}Com o clima mais leve, outros pedidos aparecem. Você anota cada um.{/i}"
    co_solicitante "Tem outra coisa. Às vezes o chamado aparece como resolvido, e no dia seguinte o problema volta. Eu quero poder reabrir."
    co_supervisora "E eu quero saber quem mudou o quê. Na auditoria interna de 2021 eu passei uma semana inteira montando planilha, só pra explicar chamado fechado."
    co_supervisora "Atendente não pode ver o mesmo que supervisor, e admin já é outra história."
    co_supervisora "E a consulta tem que aguentar as nove da manhã, que é quando todo mundo liga ao mesmo tempo."
    show co_solicitante mesa_thinking at torre_mesa_direita
    co_solicitante "Ah, e se der, um aviso pelo WhatsApp! Técnico de campo não abre intranet, abre o celular."
    co_mentora "Está tudo anotado. Só um ponto importante: o SGC continua sendo o sistema de registro. O Compasso mostra o que está nele, mas não substitui."

    $ set_time(11, 50)
    co_supervisora "Bom, gente, meio-dia eu preciso estar na fila."
    show co_solicitante mesa_neutral at torre_mesa_direita
    co_solicitante "E eu na estrada. Olha, gostei. O pessoal da TI sempre me pergunta o que eu quero. Hoje quiseram saber o que aconteceu."

    menu (tipo="conversa"):
        "Como você se despede?"

        "Agradeço à [NOME_CO_SUPERVISORA] pelo dado e peço para observar a central de novo.":
            $ add_friendship_point("co_supervisora", 1)
            show co_supervisora mesa_neutral at torre_mesa_centro
            co_supervisora "Pode vir! Senta do lado da Neusa de novo, que ela gostou de você. Só não marca nada às nove."

        "Peço ao [NOME_CO_SOLICITANTE] que teste o protótipo com a equipe de campo.":
            $ add_friendship_point("co_solicitante", 1)
            show co_solicitante mesa_neutral at torre_mesa_direita
            co_solicitante "Opa, manda que eu testo! O Wellington vai ser o primeiro."

        "Agradeço aos dois juntos e encerro.":
            co_supervisora "Obrigada por ouvirem a gente."
            co_solicitante "Valeu, pessoal!"

    # De pé, a caminho da porta.
    hide co_mentora
    hide co_supervisora
    hide co_solicitante
    with dissolve
    scene bg torre_reuniao_dia
    show co_mentora neutral at torre_aberto_perto
    show co_supervisora neutral at torre_aberto_meio
    show co_solicitante neutral at torre_aberto_porta
    with dissolve
    "{i}Antes de sair, os dois passam o contato.{/i}"
    $ add_contact("co_supervisora")
    $ add_contact("co_solicitante")

    hide co_supervisora
    hide co_solicitante
    with dissolve

    co_mentora "Que bom que ele contou o caso do Wellington! Deu para entender o que ele chama de \"fácil\". E você viu como eles chegaram a um acordo quando olharam aquele número?"
    co_mentora "Agora passa tudo para o notebook, enquanto está fresco."

    $ co_registrar("co_reg_elicitacao")
    $ co_conceder("co_conq_escuta")

    $ set_time(12, 0)
    hide co_mentora
    with dissolve

    return
