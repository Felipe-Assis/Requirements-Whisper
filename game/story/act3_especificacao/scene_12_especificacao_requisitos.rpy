label scene_12_especificacao_requisitos:
    $ rw_audio_direct("social")
    # Emily, César, Lucas e Daiana estão na mesa.
    $ set_available("developer_coding", "developer_management", "developer_project", "developer_security")

    play music music_office_focused_2 fadein 1.0
    scene bg escritorio_interior_tarde_ocupado
    with dissolve

    $ advance_minutes(8)
    "{i}Enquanto a [NOME_DEVELOPER_QUALITY] lê os casos de uso, você e [NOME_DEVELOPER_REQUIREMENTS] abrem a especificação. A primeira coisa que ela faz é puxar uma cadeira para perto da sua.{/i}" id scene_12_especificacao_requisitos_10c63f56

    show developer_requirements thinking at sa_lugar(left_zoom)
    developer_requirements "Antes de fechar o documento, vamos inspecionar os requisitos. O que ficou sem resposta? O que dá pra ler de dois jeitos? Tem coisa que parece fora do lugar?"

    scene bg escritorio_tarde_quadro
    show developer_requirements thinking at sa_lugar(left_zoom)
    with corte_com_gente
    $ cam25_foco(0.1, 0.3, 1.16, t=3.0, desfoque=0.0)
    "{i}No quadro branco, [NOME_DEVELOPER_REQUIREMENTS] escreve os principais pontos do checklist de inspeção:{/i}"
    $ cam25_sai(0.4)
    window hide
    pause 0.4
    window show

    $ rw_audio_direct("foco")
    $ sa_checklist_disponivel = True
    window hide
    call screen av_documento_tela(sa_checklist_documento())
    window show

    scene bg escritorio_tarde_bancada
    show developer_requirements mesa thinking at sa_lugar(left_zoom)
    with corte_com_gente
    "{i}Vocês abrem juntos o documento de requisitos e começam a analisar linha por linha.{/i}"
    developer_requirements "Vamos revisar uns exemplos reais? Em cada um, procura o problema que mais pesa."

    window hide
    pause 0.4
    window show

    $ sa_revisao_documentos.add("sa_doc_revisao_rf01")
    window hide
    call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_rf01"))
    window show

    "{i}Você percebe que faltava detalhar quais campos são obrigatórios e como validar duplicidade de CPF, como a [NOME_DOUTORA_1] pediu na entrevista. Corrige no documento e sinaliza como melhoria.{/i}"

    show developer_requirements mesa neutral
    developer_requirements "Muito bom! Agora olha esse aqui." id scene_12_especificacao_requisitos_c09739a1

    window hide
    pause 0.4
    window show

    # César e Lucas foram chamados na scene_10 e no almoço (scene_11).
    "{i}[NOME_DEVELOPER_TEST] e [NOME_DEVELOPER_AI] voltam juntos do refeitório e puxam duas cadeiras para a bancada.{/i}"

    # Nos quatro exemplos Emily fica à direita, ao lado da folha. Quando um colega pergunta, ela ouve
    # um pouco atrás.
    show developer_requirements mesa neutral at sa_leitura_perto
    with corte_com_gente

    # EXEMPLO 1: informação ausente (resposta parcial)
    "\"RF05A: O sistema deve permitir o cálculo automático de escore da escala HAD, conforme a pontuação das respostas do paciente.\""
    developer_requirements "Tá claro pra você? O que será que falta aqui?"
    call pista_lembrar("saude_p_had") from _pl_s12_had

    show screen leitura_papel(_("RF05A · 1 de 4"), _("O sistema deve permitir o cálculo automático de escore da escala HAD, conforme a pontuação das respostas do paciente."))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_had", coluna=LEITURA_OPCOES):
        developer_requirements "Duas pessoas vão programar isso, cada uma no seu canto. Em que ponto a conta delas pode sair diferente?"
        "No nome da escala que aparece na tela.":
            $ decisao("saude_d12_had", False)
            show developer_requirements mesa thinking
            developer_requirements "O nome tá escrito aí, HAD. Nisso as duas acertam."
        "No paciente que para no meio da escala." (ajuda=True, orientacao=_("Sem uma regra para perguntas não respondidas, duas implementações podem calcular a HAD de maneiras diferentes. Registre essa exceção e confirme a regra antes de definir o cálculo.")):
            if decisao("saude_d12_had", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_requirements "Boa! É isso que a gente chama de informação ausente."
        "No dia em que a escala é preenchida.":
            $ decisao("saude_d12_had", False)
            show developer_requirements mesa thinking
            developer_requirements "O dia não entra na soma. O que entra são as respostas."

    if not decisao_adequada("saude_d12_had"):
        call sa_caso_had from _sa_caso_had
    hide screen leitura_papel
    with dissolve

    developer_requirements "Lembra do UC5? A gente combinou que dá pra salvar pela metade. E o escore, sai quando? O que aparece se faltar resposta? É essa a informação que falta." id scene_12_especificacao_requisitos_a0d6e79e

    # EXEMPLO 2: informação ausente (lista e casos fora dela)
    window hide
    pause 0.3
    window show

    "\"RF06: O sistema deve permitir o cadastro da História de Uso de Outras Substâncias Psicoativas do paciente, conforme o formulário de história clínica.\""
    show developer_requirements mesa neutral
    developer_requirements "Esse parece completo, mas... será que tem alguma coisa estranha, ou faltando?" id scene_12_especificacao_requisitos_2cfdc286
    "{i}Ela ainda lê o RF06 quando [NOME_DEVELOPER_AI] aponta para o formulário.{/i}"
    show developer_requirements at sa_leitura_ouve
    show developer_ai mesa positive at sa_leitura_colega
    with corte_com_gente

    show screen leitura_papel(_("RF06 · 2 de 4"), _("O sistema deve permitir o cadastro da História de Uso de Outras Substâncias Psicoativas do paciente, conforme o formulário de história clínica."))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_substancias", coluna=LEITURA_OPCOES):
        developer_ai "Peraí. E se o paciente usa uma substância que não tá no formulário? O que o texto manda fazer nesse caso?"
        "Ele pede um campo \"outra\".":
            $ decisao("saude_d12_substancias", False)
            show developer_requirements mesa thinking
            developer_ai "Gostei, bora usar! Agora me mostra onde tá escrito que vai ter esse campo, porque eu ainda não achei."
        "Ele manda deixar de fora.":
            $ decisao("saude_d12_substancias", False)
            show developer_requirements mesa thinking
            developer_ai "Isso não tá escrito, não. E a história dele ia ficar pela metade."
        "Ele manda ver o formulário." (ajuda=True, orientacao=_("O texto manda usar o formulário e não diz mais nada. Quando a substância não está nele, quem programa fica sem resposta.")):
            if decisao("saude_d12_substancias", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_ai "Isso! Eu ia pôr um campo \"outra\". E se quem for programar só deixar marcar o que tá na lista?" id scene_12_especificacao_requisitos_09a3b7f8

    if not decisao_adequada("saude_d12_substancias"):
        call sa_caso_cerveja from _sa_caso_cerveja
    hide screen leitura_papel
    with dissolve

    hide developer_ai
    show developer_requirements mesa neutral at sa_leitura_perto
    with corte_com_gente
    developer_requirements "Agora o requisito lista uns exemplos, como álcool, maconha e cocaína, e tem um campo \"outra\", com descrição."

    # EXEMPLO 3: valores de fronteira
    window hide
    pause 0.3
    window show

    $ sa_revisao_documentos.add("sa_doc_revisao_rf08a")
    window hide
    call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_rf08a"))
    window show
    show developer_requirements mesa neutral
    developer_requirements "Esse tá mais detalhado, já vem com as faixas. Como é que a gente confere se a conta respeita cada uma?" id scene_12_especificacao_requisitos_17bfdf2e
    show developer_requirements at sa_leitura_ouve
    show developer_test mesa confident at sa_leitura_colega
    with corte_com_gente

    show screen leitura_papel(_("RF08A · 3 de 4"), _("0 a 2: muito baixa\n3 e 4: baixa\n5: média\n6 e 7: elevada\n8 a 10: muito elevada"))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_fagerstrom", coluna=LEITURA_OPCOES):
        developer_test "E se quem programou trocou \"até 2\" por \"antes de 2\"? Qual teste pega isso?"
        "Pontuação 2, esperando muito baixa." (ajuda=True, orientacao=_("Cada faixa começa e termina num número. Um engano na conta aparece primeiro nesses números, e não no meio da faixa.")):
            if decisao("saude_d12_fagerstrom", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_test "Esse pega! É nas bordas que o cálculo costuma errar." id scene_12_especificacao_requisitos_be6cec15
        "Pontuação 1, esperando muito baixa.":
            $ decisao("saude_d12_fagerstrom", False)
            show developer_requirements mesa thinking
            developer_test "O 1 vem antes do 2 dos dois jeitos. O teste passa, e o engano continua lá."
        "Pontuação 4, esperando baixa.":
            $ decisao("saude_d12_fagerstrom", False)
            show developer_requirements mesa thinking
            developer_test "O 4 continua em baixa. Ninguém mexeu nessa ponta."

    if not decisao_adequada("saude_d12_fagerstrom"):
        call sa_caso_faixas from _sa_caso_faixas
    hide screen leitura_papel
    with dissolve

    developer_requirements "No critério de aceitação entram os valores de fronteira: 2 e 3, 4 e 5, 5 e 6, 7 e 8. E um valor inválido, como 11, que o sistema tem que recusar." id scene_12_especificacao_requisitos_ca179d9f
    call screen av_documento_tela(av_ficha_fagerstrom())
    developer_test "Vou deixar a revisão anotada na ficha. Quando a gente for testar, eu confiro esses casos. Por enquanto só escrevemos o critério. Ninguém rodou o teste ainda." id scene_12_especificacao_requisitos_396b071e
    hide developer_test
    show developer_requirements mesa neutral at sa_leitura_perto
    with corte_com_gente

    # EXEMPLO 4: não funcional, como medir
    window hide
    pause 0.3
    window show

    $ sa_revisao_documentos.add("sa_doc_revisao_dr01")
    window hide
    call screen av_documento_tela(sa_revisao_documento("sa_doc_revisao_dr01"))
    window show
    show developer_requirements mesa neutral
    developer_requirements "Agora um de desempenho. Dá pra ler de dois jeitos? Falta alguma informação?"
    "{i}[NOME_DEVELOPER_QUALITY] chega com os casos de uso que tinha pedido, já rabiscados.{/i}"
    show developer_requirements at sa_leitura_ouve
    show developer_quality mesa positive at sa_leitura_colega
    with corte_com_gente
    developer_quality "Já chegaram no tempo de resposta? Posso ver com vocês?"
    show developer_requirements mesa enthusiastic
    developer_requirements "Bem na hora! Puxa uma cadeira. Vê se tem alguma coisa aí que passou batido pra gente." id scene_12_especificacao_requisitos_8f0d9c7d
    show developer_quality mesa serious
    developer_quality "Deixa eu dar uma olhada! Se tiver algum requisito estranho ou fora do padrão, ainda dá tempo de tirar antes de dar trabalho pra equipe." id scene_12_especificacao_requisitos_91f141e1

    show screen leitura_papel(_("DR01 · 4 de 4"), _("Cadastro e prontuário devem abrir em menos de 2 segundos em pelo menos 95% dos pedidos, com até 100 pessoas ao mesmo tempo."))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_desempenho", coluna=LEITURA_OPCOES):
        developer_quality "Faz de conta que pra mim deu 1,4 segundo. Pra [NOME_DEVELOPER_REQUIREMENTS], 2,6. O que esse texto deixou a gente escolher na hora de medir?"
        "Quanto tempo a tela pode levar.":
            $ decisao("saude_d12_desempenho", False)
            show developer_requirements mesa thinking
            developer_quality "O limite tá escrito, né? 2 segundos, nas duas telas."
        "O que cada pessoa faz no sistema." (ajuda=True, orientacao=_("O tempo, a porcentagem e o máximo de pessoas estão escritos. Falta o que essas pessoas fazem durante a medição, e isso muda o resultado.")):
            if decisao("saude_d12_desempenho", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_quality "Isso! Eu meço de um jeito, ela mede de outro, e não dá pra comparar." id scene_12_especificacao_requisitos_5fbfa0ba
        "Qual o máximo de pessoas juntas.":
            $ decisao("saude_d12_desempenho", False)
            show developer_requirements mesa thinking
            developer_quality "Esse número também tá no papel: até 100."

    if not decisao_adequada("saude_d12_desempenho"):
        call sa_caso_medicao from _sa_caso_medicao
    hide screen leitura_papel
    with dissolve

    developer_requirements "E o que é \"carga normal\" eu pergunto no Instituto. Quero saber como é lá no horário de pico, pra gente medir do jeito que elas usam." id scene_12_especificacao_requisitos_393edd1e
    hide developer_quality
    show developer_requirements mesa neutral at sa_lugar(left_zoom)
    show developer_quality thinking at sa_lugar(right_zoom)
    with corte_com_gente
    $ advance_minutes(20)

    "{i}Vocês seguem aplicando o checklist nos próximos requisitos, encontrando e corrigindo detalhes ausentes ou ambíguos, e ajustando a linguagem técnica para a do usuário final.{/i}"
    $ registrar("saude_reg_inspecao")
    $ rw_audio_direct("social")

    $ cam25_foco(0.76, 0.34, 1.16)
    developer_quality "Aliás, já ouviu falar das categorias clássicas? Informação ausente, ambígua, inconsistente, redundante, estranha... Toda vez que for revisar, tenta achar pelo menos uma!" id scene_12_especificacao_requisitos_6e6784da
    developer_quality "Olha esse aqui. ‘O sistema deve exibir gráficos 3D animados.’ Quem pediu isso?" id scene_12_especificacao_requisitos_b83f4a1f

    window hide
    pause 0.3
    window show

    developer_requirements "Das entrevistas não veio. Eu ia lembrar! Deixa eu ver em que versão isso entrou." id scene_12_especificacao_requisitos_a67f9cf9

    menu (tipo="conversa"):
        "Como você reage ao processo de inspeção?"
        "Agradece e valoriza o olhar crítico do time.":
            $ add_friendship_point("developer_quality", 1)
            show developer_quality positive at sa_lugar(right_zoom)
            developer_quality "Que bom! Eu prefiro ser chata agora do que todo mundo ter dor de cabeça depois." id scene_12_especificacao_requisitos_43cfb098
        "Fica com receio de nunca acertar tudo.":
            show developer_quality enthusiastic at sa_lugar(right_zoom)
            developer_quality "Todo mundo já esqueceu um detalhe, eu também. Por isso a gente revisa em grupo!" id scene_12_especificacao_requisitos_985b42db
        "Acha cansativo, mas entende o valor.":
            show developer_quality thinking at sa_lugar(right_zoom)
            developer_quality "É chato mesmo, eu sei. Mas um requisito mal escrito dá problema por meses!" id scene_12_especificacao_requisitos_21a4c94c

    show developer_requirements mesa positive
    $ cam25_foco(0.35, 0.32, 1.16, t=4.0)
    developer_requirements "Ficou ótimo! Ainda bem que a gente parou pra ler tudo de novo." id scene_12_especificacao_requisitos_57d34577
    $ cam25_sai()

    hide developer_requirements
    hide developer_quality

    call mensagem_recebida_entrada("developer_ai") from _feedback_scene_12_especificacao_requisitos_223
    show developer_ai portrait at retrato_remoto
    developer_ai "(mensagem no grupo) Curti a revisão! Um dia ainda automatizo parte desse checklist com IA, podem esperar para ver!" id scene_12_especificacao_requisitos_01edfd10
    $ papo_guardar("grupo_saude", "sa_s3_checklist", "developer_ai")
    hide developer_ai
    $ advance_minutes(10)

    # Pedido novo: escrita livre de requisito e critério, com autoavaliação.
    call mensagem_recebida_entrada("doutora_2") from _feedback_scene_12_especificacao_requisitos_230
    show doutora_2 portrait at retrato_remoto
    doutora_2 "(mensagem pelo app) Oi, [player_name]! Lembrei de uma coisa. Quando um paciente falta ao retorno, a gente só percebe semanas depois. Queria ser avisada no mesmo dia, para tentar remarcar antes que ele desista do tratamento."
    $ papo_guardar("doutora_2", "chega:sa_s3_retorno")
    hide doutora_2
    show developer_requirements mesa thinking at sa_lugar(left_zoom)
    developer_requirements "Pedido novo, e chegou na hora certa! Quer escrever esse? Um requisito e um critério de aceitação, usando o checklist."
    if amb_resultados.get("saude_amb_historico", {}).get("concluido"):
        developer_requirements "É aquele alerta que a gente destrinchou na caça à ambiguidade. Agora ela contou o motivo, então escreve inteiro, com critério."
    developer_requirements "Não precisa ficar perfeito. Depois a gente revisa junto e confirma com ela."
    hide developer_requirements

    call exercicio_escrita("saude_escrita", _("Pedido da equipe clínica: quando um paciente faltar à consulta de retorno, a profissional que acompanha o caso quer ser avisada no mesmo dia, para tentar remarcar antes que ele abandone o tratamento."))

    show developer_requirements mesa positive at sa_lugar(left_zoom)
    if escritas.get("saude_escrita", {}).get("status") == "confirmado":
        developer_requirements "Ficou guardado. Vou mostrar pra [NOME_DOUTORA_2] e ver se o critério bate com o que ela imagina."
    else:
        developer_requirements "Pode deixar pendente, sem problema. O rascunho tá guardado, e depois a gente fecha junto."
    hide developer_requirements

    play music music_office_relaxed fadein 1.5
    scene bg escritorio_noite_bancada
    with fade
    $ advance_minutes(18)
    $ time_at_least(19, 10)
    $ energia_gastar(1, _("especificação até a noite"))
    "{i}Já escureceu quando vocês terminam. O checklist está completo, e o documento, revisado.{/i}" id scene_12_especificacao_requisitos_6e357087
    "{i}Você salva o checklist junto com o documento revisado para a equipe usar nos testes.{/i}"

    return

# Os casos de quem errou a primeira. Quem erra o caso ouve o porquê e responde de novo.
label sa_caso_had:
    $ leitura_enganos = []
    "{i}[NOME_DEVELOPER_TEST] vira a folha e desenha duas telas.{/i}"
    show developer_requirements at sa_leitura_ouve
    show developer_test mesa confident at sa_leitura_colega
    show screen leitura_papel(_("Escala inventada, só para testar"), _("Pergunta 1: 2 pontos\nPergunta 2: em branco\nPergunta 3: 1 ponto"))
    with corte_com_gente

label sa_caso_had.pergunta:
    menu (tipo="trabalho", questao="saude_d12_had", coluna=LEITURA_OPCOES):
        developer_test "Na tela A, o branco vale zero. Na B, só sai a soma com tudo respondido. O que aparece em cada uma?"
        "A tela A espera, a B mostra 3.":
            if leitura_errar("trocadas"):
                jump sa_caso_had.outra_vez
            developer_test "Aí você trocou as telas. É a A que põe zero no branco, então a soma dela já saiu."
            jump sa_caso_had.pergunta
        "A tela A mostra 3, a B também.":
            if leitura_errar("mostram"):
                jump sa_caso_had.outra_vez
            developer_test "Na A, sim, porque o branco virou zero. E a B, que ainda tá esperando uma resposta?"
            jump sa_caso_had.pergunta
        "A tela A mostra 3, a B espera." (ajuda=True, orientacao=_("A regra do branco muda o resultado. A tela A soma 2, 0 e 1. A tela B espera todas as respostas e ainda não mostra nada.")):
            $ leitura_certo()
    developer_test "Mesma ficha, dois resultados. E qual eu aprovo? Do jeito que tá escrito, as duas passam."
    hide developer_test
    show developer_requirements mesa neutral at sa_leitura_perto
    with corte_com_gente
    developer_requirements "Ninguém errou a conta. Faltou a regra. É isso que a gente chama de informação ausente."
    return

label sa_caso_had.outra_vez:
    if leitura_dica():
        developer_test "Faz uma tela de cada vez. Na A, põe zero no lugar do branco e soma."
    else:
        call leitura_lembrar from _sa_caso_had_lembrar
    jump sa_caso_had.pergunta

label sa_caso_cerveja:
    $ leitura_enganos = []
    developer_ai "Bora testar com aquele relatório que eu queria montar?"
    show screen leitura_papel(_("Duas fichas de teste"), _("Ficha 03. Substância: álcool\nFicha 08. Substância: outra, \"cerveja\""))
    with dissolve

label sa_caso_cerveja.pergunta:
    menu (tipo="trabalho", questao="saude_d12_substancias", coluna=LEITURA_OPCOES):
        developer_ai "Faz de conta que a ficha já tem a lista e o campo \"outra\". No relatório de álcool só saiu a 03. Cadê a cerveja? O que a gente muda no requisito?"
        "Tirar o campo \"outra\" da ficha.":
            if leitura_errar("tirar"):
                jump sa_caso_cerveja.outra_vez
            developer_ai "Aí quem usa uma coisa fora da lista some de novo."
            jump sa_caso_cerveja.pergunta
        "Pôr exemplos ao lado de cada nome." (ajuda=True, orientacao=_("A cerveja é álcool, mas quem preencheu não reconheceu o nome da lista. Exemplos ao lado do nome ajudam a achar o lugar certo, e o campo aberto continua para o resto.")):
            $ leitura_certo()
        "Trocar a lista por um campo aberto.":
            if leitura_errar("aberto"):
                jump sa_caso_cerveja.outra_vez
            developer_ai "Eu ia escrever de um jeito, você de outro, e a conta nunca ia fechar."
            jump sa_caso_cerveja.pergunta
    developer_ai "E se do lado de álcool a gente escrever cerveja, vinho, cachaça? Aí quem preenche já sabe onde marcar."
    return

label sa_caso_cerveja.outra_vez:
    if leitura_dica():
        developer_ai "A cerveja tinha lugar na lista. Então por que quem preencheu não achou?"
    else:
        call leitura_lembrar from _sa_caso_cerveja_lembrar
    jump sa_caso_cerveja.pergunta

label sa_caso_faixas:
    $ leitura_enganos = []
    show screen leitura_papel(_("RF08A · plano para 2, 3, 7 e 8"), _("0 a 2: muito baixa\n3 e 4: baixa\n5: média\n6 e 7: elevada\n8 a 10: muito elevada"))
    with dissolve

label sa_caso_faixas.pergunta:
    menu (tipo="trabalho", questao="saude_d12_fagerstrom", coluna=LEITURA_OPCOES):
        developer_test "O plano é testar esses quatro números. Se só um resultado sair errado, qual erro passa batido?"
        "O 5 aparecer como elevada." (ajuda=True, orientacao=_("Confira quais pontuações estão no plano. Se só o 5 sair errado, nenhum desses quatro testes acusa.")):
            $ leitura_certo()
        "O 3 aparecer como muito baixa.":
            if leitura_errar("tres"):
                jump sa_caso_faixas.outra_vez
            developer_test "O 3 tá na lista de testes. Esse ia acusar na hora."
            jump sa_caso_faixas.pergunta
        "O 8 aparecer como elevada.":
            if leitura_errar("oito"):
                jump sa_caso_faixas.outra_vez
            developer_test "O 8 tá no plano. Ia dar vermelho."
            jump sa_caso_faixas.pergunta
    developer_test "E o 5? Ele fica sozinho nessa faixa. É o começo e o fim dela, e ficou de fora do plano. Vou pôr ele também."
    return

label sa_caso_faixas.outra_vez:
    if leitura_dica():
        developer_test "Risca da tabela os quatro números do plano. Quem sobrou?"
    else:
        call leitura_lembrar from _sa_caso_faixas_lembrar
    jump sa_caso_faixas.pergunta

label sa_caso_medicao:
    $ leitura_enganos = []
    show screen leitura_papel(_("Resultado da medição"), _("Uma pessoa abriu o prontuário 100 vezes.\nAs 100 levaram 1 segundo."))
    with dissolve

label sa_caso_medicao.pergunta:
    menu (tipo="trabalho", questao="saude_d12_desempenho", coluna=LEITURA_OPCOES):
        developer_quality "São 95%% em menos de 2 segundos, e eu quero conferir no limite, com cem pessoas juntas. Aqui deu 1 segundo toda vez. Dá pra aprovar?"
        "Aprovado: as 100 ficaram no prazo.":
            if leitura_errar("aprovado"):
                jump sa_caso_medicao.outra_vez
            developer_quality "As cem vezes, sim. Só que era uma pessoa, uma vez atrás da outra. No limite são cem pessoas juntas."
            jump sa_caso_medicao.pergunta
        "Reprovado: passou dos 95%% pedidos.":
            if leitura_errar("reprovado"):
                jump sa_caso_medicao.outra_vez
            developer_quality "Passar de 95%% é bom! Esse é o mínimo."
            jump sa_caso_medicao.pergunta
        "Em aberto: havia uma pessoa usando." (ajuda=True, orientacao=_("O requisito vale até 100 pessoas ao mesmo tempo. A medição teve uma pessoa só, então ainda não mostra o que acontece no limite.")):
            $ leitura_certo()
    developer_quality "Pois é, uma pessoa só. E se entrarem cem de uma vez? Vamos combinar o que cada uma faz e qual ferramenta a gente usa pra medir."
    return

label sa_caso_medicao.outra_vez:
    if leitura_dica():
        developer_quality "Olha o 100 do papel e o 100 do requisito. São cem do quê?"
    else:
        call leitura_lembrar from _sa_caso_medicao_lembrar
    jump sa_caso_medicao.pergunta
