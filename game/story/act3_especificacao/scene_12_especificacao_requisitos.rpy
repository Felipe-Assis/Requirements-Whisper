label scene_12_especificacao_requisitos:
    $ rw_audio_direct("social")
    $ set_available("developer_ai", "developer_coding", "developer_management", "developer_project", "developer_security", "developer_test")

    play music music_office_focused_2 fadein 1.0
    scene bg escritorio_interior_tarde_ocupado
    with dissolve

    $ advance_minutes(8)
    "{i}De volta à sala de trabalho, você e [NOME_DEVELOPER_REQUIREMENTS] se preparam para transformar todos os requisitos levantados em uma especificação formal.{/i}"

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

    # Nos quatro exemplos Emily fica à direita, ao lado da folha.
    show developer_requirements mesa neutral at sa_leitura_perto
    with corte_com_gente

    # EXEMPLO 1: informação ausente (resposta parcial)
    "\"RF05A: O sistema deve permitir o cálculo automático de escore da escala HAD, conforme a pontuação das respostas do paciente.\""
    developer_requirements "Tá claro pra você? O que será que falta aqui?"
    call pista_lembrar("saude_p_had") from _pl_s12_had

    show screen leitura_papel("RF05A", _("O sistema deve permitir o cálculo automático de escore da escala HAD, conforme a pontuação das respostas do paciente."))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_had", coluna=LEITURA_OPCOES):
        developer_requirements "1 de 4. Duas pessoas vão programar isso, cada uma no seu canto. Em que ponto a conta delas pode sair diferente?"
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

    developer_requirements "Lembra do UC5? A gente combinou salvar mesmo com pergunta em branco. Agora falta dizer quando sai o escore e o que aparece se faltar resposta."

    # EXEMPLO 2: informação ausente (lista e casos fora dela)
    window hide
    pause 0.3
    window show

    "\"RF06: O sistema deve permitir o cadastro da História de Uso de Outras Substâncias Psicoativas do paciente, conforme o formulário de história clínica.\""
    show developer_requirements mesa neutral
    developer_requirements "Esse parece completo, mas... será que tem alguma coisa estranha, ou faltando?" id scene_12_especificacao_requisitos_2cfdc286

    show screen leitura_papel("RF06", _("O sistema deve permitir o cadastro da História de Uso de Outras Substâncias Psicoativas do paciente, conforme o formulário de história clínica."))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_substancias", coluna=LEITURA_OPCOES):
        developer_requirements "2 de 4. O paciente usa uma substância que não tá no formulário. O que esse texto diz pra essa hora?"
        "Que ele entra numa linha chamada \"outra\".":
            $ decisao("saude_d12_substancias", False)
            show developer_requirements mesa thinking
            developer_requirements "Boa ideia, e a gente vai usar! Só que por enquanto ela tá na sua cabeça, e não no papel."
        "Que ele fica fora, por causa do formulário.":
            $ decisao("saude_d12_substancias", False)
            show developer_requirements mesa thinking
            developer_requirements "Não tá escrito. E a história dele ia ficar pela metade."
        "Ele para no formulário e deixa em aberto." (ajuda=True, orientacao=_("O texto manda seguir o formulário e não diz mais nada. Quando a substância não está nele, quem programa fica sem resposta.")):
            if decisao("saude_d12_substancias", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_requirements "Isso! Sem a lista, eu penso num formulário e quem vai programar pensa em outro."

    if not decisao_adequada("saude_d12_substancias"):
        call sa_caso_cerveja from _sa_caso_cerveja
    hide screen leitura_papel
    with dissolve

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
    developer_requirements "Esse tá mais detalhado, já vem com as faixas. Falta combinar como a gente confere se a conta respeita cada uma." id scene_12_especificacao_requisitos_17bfdf2e

    show screen leitura_papel("RF08A", _("0 a 2: muito baixa\n3 e 4: baixa\n5: média\n6 e 7: elevada\n8 a 10: muito elevada"))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_fagerstrom", coluna=LEITURA_OPCOES):
        developer_requirements "3 de 4. Quem programou trocou \"até 2\" por \"antes de 2\". Qual teste pega esse engano?"
        "Pontuação 2, esperando muito baixa." (ajuda=True, orientacao=_("Cada faixa começa e termina num número. Um engano na conta aparece primeiro nesses números, e não no meio da faixa.")):
            if decisao("saude_d12_fagerstrom", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_requirements "Isso é importantíssimo! É nas bordas que o cálculo costuma errar."
        "Pontuação 1, esperando muito baixa.":
            $ decisao("saude_d12_fagerstrom", False)
            show developer_requirements mesa thinking
            developer_requirements "O 1 vem antes do 2 dos dois jeitos. O teste passa, e o engano continua lá."
        "Pontuação 4, esperando baixa.":
            $ decisao("saude_d12_fagerstrom", False)
            show developer_requirements mesa thinking
            developer_requirements "O 4 continua em baixa. Ninguém mexeu nessa ponta."

    if not decisao_adequada("saude_d12_fagerstrom"):
        call sa_caso_faixas from _sa_caso_faixas
    hide screen leitura_papel
    with dissolve

    developer_requirements "No critério de aceitação entram os valores de fronteira: 2 e 3, 4 e 5, 5 e 6, 7 e 8. E um valor inválido, como 11, que o sistema tem que recusar." id scene_12_especificacao_requisitos_ca179d9f
    call screen av_documento_tela(av_ficha_fagerstrom())
    developer_requirements "A revisão fica na ficha, e na hora de testar a gente confere esses casos. Por enquanto o critério tá só escrito, o teste ainda ninguém rodou."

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

    show screen leitura_papel("DR01", _("Cadastro e prontuário em menos de 2 segundos, em 95% dos pedidos, com até 100 pessoas usando."))
    with dissolve
    menu (tipo="trabalho", questao="saude_d12_desempenho", coluna=LEITURA_OPCOES):
        developer_requirements "4 de 4. Faz de conta que eu medi e deu 1,4 segundo. A [NOME_DEVELOPER_QUALITY] mediu, e deu 2,6. O que esse texto deixou cada uma decidir?"
        "Qual é o limite de tempo das telas.":
            $ decisao("saude_d12_desempenho", False)
            show developer_requirements mesa thinking
            developer_requirements "Esse tá aí: 2 segundos, nas duas telas."
        "O que cada pessoa está fazendo nele." (ajuda=True, orientacao=_("O limite, a porcentagem e o número de pessoas estão escritos. Falta o que essas pessoas fazem durante a medição, e isso muda o resultado.")):
            if decisao("saude_d12_desempenho", True):
                $ add_friendship_point("developer_requirements", 1)
            show developer_requirements mesa positive
            developer_requirements "Boa! Sem isso, eu meço aqui, você mede aí, e cada número sai diferente."
        "Quantas pessoas usam ao mesmo tempo.":
            $ decisao("saude_d12_desempenho", False)
            show developer_requirements mesa thinking
            developer_requirements "Esse também tá aí: até 100."

    if not decisao_adequada("saude_d12_desempenho"):
        call sa_caso_medicao from _sa_caso_medicao
    hide screen leitura_papel
    with dissolve

    developer_requirements "E o que é \"carga normal\" a gente acerta com o Instituto, pra medir do jeito que elas vão usar."
    show developer_requirements mesa neutral at sa_lugar(left_zoom)
    with corte_com_gente
    $ advance_minutes(20)

    "{i}Vocês seguem aplicando o checklist nos próximos requisitos, encontrando e corrigindo detalhes ausentes ou ambíguos, e ajustando a linguagem técnica para a do usuário final.{/i}"
    $ registrar("saude_reg_inspecao")
    $ rw_audio_direct("social")

    show developer_quality serious at sa_lugar(right_zoom)
    $ cam25_foco(0.76, 0.34, 1.16)
    developer_quality "Posso inspecionar também? Requisito estranho ou fora do padrão a gente corta agora, antes que complique a vida do time!" id scene_12_especificacao_requisitos_91f141e1
    show developer_requirements mesa enthusiastic
    $ cam25_foco(0.32, 0.34, 1.12)
    developer_requirements "Combinado! Com mais gente olhando, passa menos erro." id scene_12_especificacao_requisitos_8f0d9c7d
    $ cam25_sai()

    show developer_quality thinking at sa_lugar(right_zoom)
    developer_quality "Aliás, já ouviu falar das categorias clássicas? Informação ausente, ambígua, inconsistente, redundante, estranha... Toda vez que for revisar, tenta achar pelo menos uma!" id scene_12_especificacao_requisitos_6e6784da
    "{i}Vocês debatem exemplos, e [NOME_DEVELOPER_QUALITY] destaca um erro clássico:{/i}"

    window hide
    pause 0.3
    window show

    "\"Requisito estranho: 'O sistema deve exibir gráficos 3D animados.' — Será mesmo necessário? Está alinhado ao contexto da clínica?\""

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
    developer_ai "(mensagem no grupo) Curti a revisão! Um dia ainda automatizo parte desse checklist com IA, podem esperar 😅" id scene_12_especificacao_requisitos_01edfd10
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
    show screen leitura_papel(_("Escala inventada, só para testar"), _("Pergunta 1: 2 pontos\nPergunta 2: em branco\nPergunta 3: 1 ponto"))
    with dissolve

label sa_caso_had.pergunta:
    menu (tipo="trabalho", questao="saude_d12_had", coluna=LEITURA_OPCOES):
        developer_requirements "Pra uma pessoa, branco vale zero. Pra outra, o sistema só soma depois de tudo respondido. O que aparece nas telas?"
        "As duas esperam a resposta.":
            if leitura_errar("esperam"):
                jump sa_caso_had.outra_vez
            developer_requirements "Uma espera, sim. Na outra o branco já virou zero, e a soma saiu."
            jump sa_caso_had.pergunta
        "As duas mostram 3 pontos.":
            if leitura_errar("mostram"):
                jump sa_caso_had.outra_vez
            developer_requirements "Uma mostra, sim, porque branco virou zero. E a que espera tudo?"
            jump sa_caso_had.pergunta
        "Uma mostra 3, a outra espera." (ajuda=True, orientacao=_("A regra do branco muda o resultado. Quem conta zero soma 2, 0 e 1. Quem espera todas as respostas ainda não mostra nada.")):
            $ leitura_certo()
    developer_requirements "Mesma ficha, dois resultados, e ninguém errou. Faltou a regra. É isso que a gente chama de informação ausente."
    return

label sa_caso_had.outra_vez:
    if leitura_dica():
        developer_requirements "Uma tela de cada vez. Na primeira, põe zero no lugar do branco e soma."
    else:
        call leitura_lembrar from _sa_caso_had_lembrar
    jump sa_caso_had.pergunta

label sa_caso_cerveja:
    $ leitura_enganos = []
    show screen leitura_papel(_("Duas fichas de teste"), _("Ficha 03. Substância: álcool\nFicha 08. Substância: outra, \"cerveja\""))
    with dissolve

label sa_caso_cerveja.pergunta:
    menu (tipo="trabalho", questao="saude_d12_substancias", coluna=LEITURA_OPCOES):
        developer_requirements "Agora tem a lista e tem o campo \"outra\". No relatório de álcool só saiu a ficha 03. O que a gente muda no requisito?"
        "Tirar o campo \"outra\" da ficha.":
            if leitura_errar("tirar"):
                jump sa_caso_cerveja.outra_vez
            developer_requirements "Aí quem usa uma coisa fora da lista some de novo."
            jump sa_caso_cerveja.pergunta
        "Pôr exemplos ao lado de cada nome." (ajuda=True, orientacao=_("A cerveja é álcool, mas quem preencheu não reconheceu o nome da lista. Exemplos ao lado do nome ajudam a achar o lugar certo, e o campo aberto continua para o resto.")):
            $ leitura_certo()
        "Trocar a lista por um campo aberto.":
            if leitura_errar("aberto"):
                jump sa_caso_cerveja.outra_vez
            developer_requirements "Cada um ia escrever de um jeito, e a conta nunca ia fechar."
            jump sa_caso_cerveja.pergunta
    developer_requirements "Álcool, e do lado: cerveja, vinho, cachaça. Quem preenche acha o lugar na hora."
    return

label sa_caso_cerveja.outra_vez:
    if leitura_dica():
        developer_requirements "A cerveja tinha lugar na lista. Por que quem preencheu não achou?"
    else:
        call leitura_lembrar from _sa_caso_cerveja_lembrar
    jump sa_caso_cerveja.pergunta

label sa_caso_faixas:
    $ leitura_enganos = []
    show screen leitura_papel("RF08A", _("0 a 2: muito baixa\n3 e 4: baixa\n5: média\n6 e 7: elevada\n8 a 10: muito elevada"), _("2, 3, 7 e 8"), rotulo=_("Testes que a gente tem"))
    with dissolve

label sa_caso_faixas.pergunta:
    menu (tipo="trabalho", questao="saude_d12_fagerstrom", coluna=LEITURA_OPCOES):
        developer_requirements "Com esses quatro testes, qual engano passa sem ninguém ver?"
        "O 5 aparecer como elevada." (ajuda=True, orientacao=_("Um engano só aparece quando o número errado está entre os testes. O 2, o 3, o 7 e o 8 já estão na lista. O 5 ainda não foi conferido.")):
            $ leitura_certo()
        "O 3 aparecer como muito baixa.":
            if leitura_errar("tres"):
                jump sa_caso_faixas.outra_vez
            developer_requirements "O 3 tá na lista de testes. Esse ia acusar na hora."
            jump sa_caso_faixas.pergunta
        "O 8 aparecer como elevada.":
            if leitura_errar("oito"):
                jump sa_caso_faixas.outra_vez
            developer_requirements "O 8 a gente testa. Ia dar vermelho."
            jump sa_caso_faixas.pergunta
    developer_requirements "O 5 mora sozinho numa faixa, com borda dos dois lados. E a gente não testou nenhuma."
    return

label sa_caso_faixas.outra_vez:
    if leitura_dica():
        developer_requirements "Risca da tabela os números que a gente testa. Quem sobrou?"
    else:
        call leitura_lembrar from _sa_caso_faixas_lembrar
    jump sa_caso_faixas.pergunta

label sa_caso_medicao:
    $ leitura_enganos = []
    show screen leitura_papel(_("Resultado da medição"), _("Uma pessoa abriu o prontuário 100 vezes.\nAs 100 levaram 1 segundo."))
    with dissolve

label sa_caso_medicao.pergunta:
    menu (tipo="trabalho", questao="saude_d12_desempenho", coluna=LEITURA_OPCOES):
        developer_requirements "O requisito pede 95%% em menos de 2 segundos, com 100 pessoas. O que esse resultado diz?"
        "Aprovado: as 100 ficaram no prazo.":
            if leitura_errar("aprovado"):
                jump sa_caso_medicao.outra_vez
            developer_requirements "As cem vezes, sim. Só que foi uma pessoa, uma vez atrás da outra. O texto fala de cem pessoas juntas."
            jump sa_caso_medicao.pergunta
        "Reprovado: passou dos 95%% pedidos.":
            if leitura_errar("reprovado"):
                jump sa_caso_medicao.outra_vez
            developer_requirements "Passar é bom! 95%% é o mínimo."
            jump sa_caso_medicao.pergunta
        "Em aberto: havia uma pessoa usando." (ajuda=True, orientacao=_("O requisito fala de até 100 pessoas usando ao mesmo tempo. A medição teve uma pessoa só, então ainda não responde se ele foi cumprido.")):
            $ leitura_certo()
    developer_requirements "Mediram o sistema vazio. Falta escrever a carga, a ferramenta e quem faz o quê na hora de medir."
    return

label sa_caso_medicao.outra_vez:
    if leitura_dica():
        developer_requirements "Olha o 100 do papel e o 100 do requisito. São cem do quê?"
    else:
        call leitura_lembrar from _sa_caso_medicao_lembrar
    jump sa_caso_medicao.pergunta
