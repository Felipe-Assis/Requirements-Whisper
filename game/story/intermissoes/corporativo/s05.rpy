# s05.rpy
# Tempo livre da rota Corporativo, semana 5 (sexta, 15h às 18h), chamado no
# fim da co_15. O Jorge já anunciou a aposentadoria (co_14); a RFC está
# pronta e houve o ensaio de quarta (2,7 por cento de acentos quebrados).
# Roteiro: docs/design/intermissoes-corporativo.md, seção 2.6.
# O motor (logic/intermissao.rpy) põe o fundo, cobra tempo e energia e dá a
# recompensa (inclusive a pista co_p_botao do "ajudar") depois do label.
# Não se sabe aqui quem ficou no ensaio de quarta: as falas não supõem.
# Descansar tem label por semana (im_corporativo_s5_descansar_*).

label im_corporativo_abertura_5:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    "{i}Sexta, três da tarde. A RFC voltou da [NOME_CO_QUALIDADE] com dois comentários pequenos, e a baia inteira respira.{/i}"
    "{i}Tem novidade no mapa: a sala do CAB, no 15º andar. A [NOME_CO_QUALIDADE] passa a tarde lá.{/i}"
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Por hoje chega de planilha. Senta aqui um minuto."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "A RFC voltou quase sem marca nenhuma. Aproveita e toma um café, que o tempo hoje é curto."
        hide co_mentora
        with dissolve
    return

# ---------------- Baia do Compasso ----------------

label im_corporativo_s5_conversar_co_dev:
    "{i}Na baia, [NOME_CO_DEV] está com o script da carga aberto em uma tela e o relatório do ensaio na outra.{/i}"
    $ corp_plano("compasso_escritorio_telas")
    with corte_de_plano
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)
    with dissolve
    $ corp_foco(0.52, 1.12)
    if energia_cansaco():
        co_dev "Opa, que cara de quem dormiu pouco! Pega o meu café, que eu já tomei três."
    co_dev "Dois vírgula sete por cento. Esse número não sai da minha cabeça."
    co_dev "Quarta, quando a validação acusou os acentos quebrados, eu jurava que o erro era meu. Fiquei uma hora caçando."
    $ cam25_sai(1.6)
    co_dev "E era um bug de 2014! Mas o script é meu, então quem tem que tratar sou eu."
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    co_dev "Agora ele confere cada descrição antes de gravar. Se achar caractere estranho, separa e avisa."
    co_dev "A minha primeira RFC voltou três vezes, sabia? Primeiro faltava o impacto, depois o responsável, depois o plano de volta."
    $ corp_foco("co_dev", 1.18, t=1.8)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_dev "Dessa vez a [NOME_CO_QUALIDADE] devolveu só com dois comentários pequenos. Pra mim isso é medalha!" id im_corporativo_s5_conversar_co_dev_b472ec48
        "Pendura na parede, então.":
            co_dev "Vou imprimir os dois e colar do lado do pato."
        "Ela elogiou alguma coisa?":
            co_dev "Ela escreveu \"ok\". Com ponto final! Dela, isso é festa."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# ---------------- Central de atendimento ----------------

label im_corporativo_s5_conversar_co_supervisora:
    "{i}Numa baia vazia da central, [NOME_CO_SUPERVISORA] e a Neusa espalharam folhas impressas. Cada uma tem um título: Senha, VPN, Notebook.{/i}"
    $ corp_plano("central_atendimento_baia")
    show co_neusa baia at corp_tela zorder 41
    with corte_de_plano
    show co_supervisora neutral at corp_pos(1070, 0.60) behind co_neusa
    with dissolve
    $ corp_foco(0.50, 1.12)
    co_supervisora "São os modelos de descrição. Eu pedi na entrevista e acabei escrevendo eu mesma."
    co_supervisora "Me faz um favor: lê esse aqui em voz alta, como se fosse atendente, com cliente na linha."
    "{i}Ela aperta o cronômetro do relógio dourado. Você lê o modelo de VPN: o que foi feito, o que o técnico precisa fazer, quando ligar de novo.{/i}"
    show co_supervisora thinking at corp_pos(1070, 0.60) behind co_neusa
    $ corp_foco(0.30, 1.12, t=3.2, desfoque=0)
    co_supervisora "Vinte e oito segundos. Passou de vinte, tem que reescrever."
    co_supervisora "Neusa, corta esse \"prezado colaborador\"! Ninguém fala assim com a fila cheia."
    "{i}A Neusa risca a linha. Você lê de novo. Dezenove segundos.{/i}"
    show co_supervisora base_positive at corp_pos(1070, 0.60) behind co_neusa
    $ corp_foco("co_supervisora", 1.16, t=2.0)
    co_supervisora "Agora sim, Neusa! Dá pra ler de um fôlego só."
    call im_corporativo_s5_robo_da_fila from _im_corporativo_s5_robo_da_fila
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s5_conversar_co_solicitante:
    "{i}Encostado numa pilastra da central, [NOME_CO_SOLICITANTE] mostra alguma coisa no celular para quem passa.{/i}"
    show co_solicitante neutral at corp_pos(1110, 0.56)
    with dissolve
    $ corp_foco(0.56, 1.14)
    co_solicitante "Fala! Olha isso aqui. O Wellington pegou aquele print do Compasso e mostrou pra dois colegas lá na base."
    $ cam25_sai()
    menu (tipo="conversa"):
        co_solicitante "Um perguntou se dava pra ver quem atendeu, e dava. O outro quis saber o que fazer se o problema voltasse, aí eu mostrei o Reabrir." id im_corporativo_s5_conversar_co_solicitante_58791dd1
        "Ninguém reclamou de nada?":
            co_solicitante "Um achou que reabrir ia dar bronca. Falei que é pra usar mesmo."
        "Um print só rendeu tudo isso?":
            co_solicitante "E olha que tava cortado! Na base a gente se vira."
    show co_solicitante thinking at corp_pos(1110, 0.56)
    if co_negociacao_opcao == "investigar_agora":
        co_solicitante "E o WhatsApp? O [NOME_CO_DEV] me disse que o jurídico pediu vinte dias."
        "{i}Você explica: o piloto da equipe dele entra na janela da semana 8; a liberação para todos fica para a janela seguinte.{/i}"
        co_solicitante "Piloto já tá bom demais. Meu pessoal vai ser o primeiro a apanhar do sistema novo, mas melhor a gente do que a central inteira."
    else:
        co_solicitante "E o WhatsApp? Eu sei que ficou pra depois, mas toda segunda o meu pessoal me pergunta."
        "{i}Você explica: primeiro a consulta e o bloqueio para todos. O WhatsApp vai ser investigado na próxima rodada, antes de alguém prometer data.{/i}"
        co_solicitante "Tá certo, melhor esperar. Data inventada eu já ouvi bastante."
    show co_solicitante neutral at corp_pos(1110, 0.56)
    hide co_solicitante
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s5_observar_central:
    "{i}Meio da tarde. A fila está média.{/i}"
    "{i}[NOME_CO_SUPERVISORA] coloca uma cadeira atrás da Neusa e outra para você. Na mesa, ao lado do teclado, a folha do modelo de senha.{/i}"
    $ corp_plano("central_atendimento_baia")
    show co_neusa baia at corp_tela zorder 41
    with corte_de_plano
    show co_supervisora thinking at corp_pos(1070, 0.58) behind co_neusa
    with dissolve
    $ corp_foco(0.52, 1.12)
    co_supervisora "Hoje é teste de verdade, com a fila andando e o modelo no papel. Ela atende e eu marco o tempo."
    "{i}Toca a primeira ligação. Senha bloqueada. A Neusa resolve o problema rápido, mas trava na hora de escrever. Olha o papel, digita, apaga, olha de novo.{/i}"
    co_supervisora "Quarenta e um segundos só na descrição."
    "{i}Segunda ligação, outra senha. A Neusa já não lê o papel inteiro: copia só a primeira linha e troca o nome do sistema.{/i}"
    co_supervisora "Trinta e dois. Melhorou."
    "{i}Entre uma ligação e outra, a Neusa vira a folha para você e aponta com a caneta.{/i}"
    "{i}Ela riscou \"conforme solicitado\" e escreveu por cima, à mão: \"Senha nova enviada por SMS. Trocar no primeiro acesso.\"{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        "Assim quem ligou também entende.":
            "Neusa" "E já sabe o que fazer quando entrar."
            "{i}Neusa levanta o polegar e já puxa a próxima ligação.{/i}"
        "\"Conforme solicitado\" não dizia nada.":
            "{i}Neusa ri sem som e risca a frase de novo, com mais força.{/i}"
            "Neusa" "Pois é. E ainda ocupava uma linha inteira."
    "{i}Terceira ligação. Desta vez ela nem olha o papel.{/i}"
    show co_supervisora neutral at corp_pos(1070, 0.58) behind co_neusa
    $ corp_foco("co_supervisora", 1.20, t=2.4, desfoque=4.0)
    co_supervisora "Vinte e três segundos! Cabe no meu TMA."
    co_supervisora "Viu só? Na minha mesa eu achava que o modelo tava pronto. Ele só ficou bom agora, na terceira ligação, na mão dela."
    co_supervisora "Segunda eu passo pro [NOME_CO_DEV] a versão da Neusa. A minha pode jogar fora."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# ---------------- Café do térreo ----------------

label im_corporativo_s5_conversar_co_mentora:
    "{i}No café do térreo, [NOME_CO_MENTORA] segura a caneca com as duas mãos e olha a porta giratória girar.{/i}"
    show co_mentora neutral at corp_pos(700, 0.60)
    with dissolve
    $ corp_foco(0.38, 1.14)
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        co_mentora "Que semana cheia! Foi calendário, capacidade, RFC, ensaio... Como é que você está?" id im_corporativo_s5_conversar_co_mentora_cf62d0cf
        "Ainda pensando na lista de quatro que virou dois.":
            co_mentora "Eu também saio de reunião de corte assim. Na segunda passa."
        "Com vontade de dormir até domingo.":
            co_mentora "Dorme mesmo. Você cortou uma lista de quatro itens para dois, isso cansa."
    if co_plano_cobertura == 2:
        co_mentora "Eu vi que você cortou o tema de cores sem dó."
        co_mentora "Você lembrou do que o [NOME_CO_SOLICITANTE] contou na entrevista e escolheu o que ia ajudar no caso dele."
    else:
        show co_mentora thinking at corp_pos(700, 0.60)
        co_mentora "O plano de segunda não fechou de primeira, e tudo bem. Me conta: o que você olhou primeiro, os itens ou o problema?"
        "{i}Você admite que olhou os itens.{/i}"
        co_mentora "Da próxima vez, lembra do problema que eles contaram na entrevista. Aí olha a lista e vê qual item ajuda a resolver aquilo."
    show co_mentora neutral at corp_pos(700, 0.60)
    $ corp_foco("co_mentora", 1.20, t=1.8)
    co_mentora "Semana que vem você mexe no fechamento. Pergunta bastante para o [NOME_CO_LEGADO], que ele gosta mais do que admite."
    hide co_mentora
    with dissolve
    $ cam25_sai()
    return


# ---------------- Sala do arquivo ----------------

label im_corporativo_s5_conversar_co_legado:
    "{i}Na sala do arquivo, [NOME_CO_LEGADO] tira caixas da estante e lê as etiquetas uma por uma, sem pressa.{/i}"
    show co_legado arquivo_neutral at corp_pos(560, 0.62)
    with dissolve
    $ corp_foco(0.34, 1.12)
    co_legado "Março está chegando rápido. Mais rápido que RFC no CAB, pelo menos."
    if co_homenagem_jorge == "wiki" and co_conq_memoria:
        co_legado "Quarta eu gravei o primeiro causo, o da Tia Neide, claro. A [NOME_CO_QUALIDADE] levou o gravador e criou a página no wiki."
        show co_legado arquivo_thinking at corp_pos(560, 0.62)
        co_legado "Ontem eu ouvi de novo. Ficou divertido e meio inútil, porque quem ouvir não vai saber o que fazer com aquilo."
        co_legado "Tem que ter um jeito melhor de contar."
    else:
        show co_legado arquivo_thinking at corp_pos(560, 0.62)
        co_legado "Desde a festa eu ando pensando em como guardar o que eu sei. Está tudo aqui, ó, na cabeça e nessas caixas."
        co_legado "Se eu escrever um documento gigante, ninguém lê. Se eu gravar vídeo, ninguém acha depois."
        co_legado "O jeito certo eu ainda não sei."
    "{i}Ele levanta uma caixa com a etiqueta \"SGC 2010\" e sopra a poeira da tampa.{/i}"
    show co_legado arquivo_positive at corp_pos(560, 0.62)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Isso aí tem história. Aliás, tudo aqui tem. O difícil é saber qual eu conto primeiro." id im_corporativo_s5_conversar_co_legado_40ac9c0e
        "Conta a mais perigosa.":
            co_legado "Os feriados do SLA, então. Todo ano eu lembro deles em cima da hora."
        "Conta a que fizer rir.":
            co_legado "Aí é a da Tia Neide. Quem ri pelo menos lembra."
    hide co_legado
    with dissolve
    return

label im_corporativo_s5_estudar_arquivo:
    "{i}Numa pasta com a etiqueta \"Mudanças 2019\", você encontra o pedido daquela sexta-feira. O do fechamento que zerou o relatório da diretoria.{/i}"
    "{i}Não chega a ser uma RFC: é um e-mail impresso, de meia página. O que muda: \"ajuste no fechamento\". Motivo: \"melhoria\". Quando: \"sexta, 17h\".{/i}"
    "{i}Ao lado, você abre no celular o modelo atual da [NOME_CO_QUALIDADE] e vai marcando com um lápis o que faltava na velha.{/i}"
    "{i}Impacto: nenhuma linha. Ninguém escreveu que o relatório mensal lia aquela mesma tabela.{/i}"
    "{i}Testes: nenhum. Plano de volta: nenhum. Responsável: um nome, sem plantão.{/i}"
    "{i}Tipo da mudança: nem existia o campo. E não passou pelo CAB.{/i}"
    "{i}Você entende a fama da [NOME_CO_QUALIDADE]. Cada campo do modelo novo é uma pergunta que alguém deixou de fazer em 2019.{/i}"
    return


# ---------------- Sala do CAB ----------------

label im_corporativo_s5_conversar_co_qualidade:
    "{i}A sala do CAB fica no 15º andar, com persianas pela metade e um calendário enorme na parede. [NOME_CO_QUALIDADE] monta a pauta da próxima reunião.{/i}"
    show co_qualidade neutral at corp_pos(700, 0.60)
    with dissolve
    $ corp_foco(0.38, 1.12)
    co_qualidade "Boas-vindas ao templo! Brincadeira, é só uma sala com uma mesa comprida e café ruim."
    co_qualidade "A RFC do Compasso só entra na quinta da semana 7. Hoje eu estou montando a pauta das outras."
    "{i}Você pergunta como o comitê separa uma mudança da outra.{/i}"
    show co_qualidade thinking at corp_pos(700, 0.60)
    co_qualidade "São três tipos. Trocar a senha de um usuário de integração, por exemplo, é mudança padrão. O risco é baixo, e o passo a passo, aprovado uma vez, vale para as próximas."
    $ corp_foco(0.70, 1.12, t=3.2, desfoque=0)
    co_qualidade "A normal é o caso do Compasso: passa por aqui, com evidência, e espera a janela."
    co_qualidade "E a emergencial é quando o SGC cai às dez da manhã, e a correção precisa subir no mesmo dia para a central voltar a atender."
    show co_qualidade serious at corp_pos(700, 0.60)
    co_qualidade "Mas é só para restaurar serviço. Estar com pressa não conta."
    $ corp_foco("co_qualidade", 1.16, t=2.0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_qualidade "Toda semana alguém tenta, e toda semana eu devolvo. Registro como tentativa, prioridade baixa." id im_corporativo_s5_conversar_co_qualidade_1ca11241
        "E se for o [NOME_CO_DEV] pedindo?":
            co_qualidade "Devolvo mais rápido. As desculpas dele eu já conheço."
        "E se for a diretoria?":
            co_qualidade "Devolvo com mais educação."
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s5_ajudar_co_qualidade:
    "{i}[NOME_CO_QUALIDADE] gira o tablet para você. A seção da RFC chamada Perfis e acessos está em branco.{/i}"
    show co_qualidade thinking at corp_pos(640, 0.66)
    with dissolve
    $ corp_foco(0.36, 1.16)
    co_qualidade "Antes de escrever como o Compasso vai controlar o acesso, eu quero ver como o SGC faz hoje. No sistema mesmo, não no manual."
    co_qualidade "Tem um usuário de teste na homologação, com perfil de atendente. Entra com ele e me mostra o que um atendente vê."
    "{i}Você entra. A tela cinza do SGC, as abas em degradê. A lista mostra chamados de vários setores.{/i}"
    "{i}Você abre um chamado da própria central. Lá embaixo, o botão Reabrir.{/i}"
    co_qualidade "Agora abre um de outro setor. Pode ser da manutenção de campo."
    "{i}Você abre um chamado da equipe do [NOME_CO_SOLICITANTE]. O botão Reabrir não aparece.{/i}"
    co_qualidade "Hum. Volta no da central."
    "{i}Ela passa o mouse sobre o botão Reabrir, copia o endereço da ação e cola num bloco de notas.{/i}"
    "{i}Depois troca só o número do chamado pelo da equipe de campo, cola na barra do navegador e aperta Enter.{/i}"
    "{i}A tela pisca. O chamado da manutenção de campo aparece como Reaberto.{/i}"
    show co_qualidade serious at corp_pos(640, 0.66)
    $ corp_foco("co_qualidade", 1.22, t=2.4, desfoque=4.0)
    co_qualidade "Interessante."
    "{i}Ela não diz mais nada por alguns segundos. Depois devolve o chamado ao estado de antes e anota a hora no tablet.{/i}"
    show co_qualidade neutral at corp_pos(640, 0.66)
    $ cam25_sai()
    menu (tipo="conversa"):
        "Posso dizer o que eu acho que aconteceu?":
            co_qualidade "Na semana de testes. Hoje eu só quero o que você viu."
        "Quer que eu repita, para confirmar?":
            co_qualidade "Não precisa. Você viu, e eu já desfiz."
    co_qualidade "Escreve para mim: perfil, chamado, botão, endereço e resultado. Nessa ordem."
    "{i}Você escreve. Cinco linhas, sem adjetivo. Ela lê, corrige o horário e copia para a pasta da RFC.{/i}"
    if energia_cansaco():
        co_qualidade "E agora chega. Você está piscando devagar demais, e anotação de quem não dormiu eu não aceito."
    else:
        co_qualidade "Boa. Vou terminar a seção de perfis com isso aberto do lado."
    co_qualidade "Obrigada pela ajuda."
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return


# ---------------- Descansar ----------------

label im_corporativo_s5_descansar_cafe:
    "{i}No café do térreo, o atendente levanta duas xícaras para você escolher. Você aponta a grande e pede um coado sem açúcar.{/i}"
    "{i}Você senta perto da porta giratória.{/i}"
    if energia_cansaco():
        "{i}A semana pesa nos ombros. Você fecha os olhos com a xícara entre as mãos, e o atendente baixa o volume do rádio.{/i}"
    else:
        "{i}Você termina o café devagar, sem olhar o celular.{/i}"
    return

label im_corporativo_s5_descansar_refeitorio:
    "{i}O refeitório está vazio a esta hora. Só a máquina de chá faz barulho.{/i}"
    "{i}Você senta de frente para a janela. A baía está parada, cor de cobre.{/i}"
    if energia_cansaco():
        "{i}Você apoia a testa no braço. Dez minutos depois, passa a mão no rosto e sente até a costura da manga marcada na bochecha.{/i}"
    else:
        "{i}Você não abre o notebook. Fica olhando uma barca atravessar até sumir atrás do morro.{/i}"
    return

label im_corporativo_s5_descansar_aterro:
    $ mar_aterro()
    "{i}Quinze minutos a pé até o Aterro. O fim da tarde de sexta tem cheiro de grama cortada e de mar.{/i}"
    if energia_cansaco():
        "{i}Você deita num banco à sombra e olha as folhas mexendo. Quando percebe, passou meia hora.{/i}"
    else:
        "{i}Você anda até a mureta da baía. Um grupo joga altinha na areia, e a bola não cai nunca.{/i}"
    return
