# s06.rpy
# Tempo livre da rota Corporativo, semana 6 (sexta, 15h às 18h), chamado no
# fim da co_16. Na segunda vieram os testes de caracterização, o fuso do
# Norte e a revisão de pull request; na quarta, a consulta em homologação.
# Roteiro: docs/design/intermissoes-corporativo.md, seção 2.7.
# O motor (logic/intermissao.rpy) põe o fundo, cobra tempo e energia e dá a
# recompensa (pistas co_p_senha e co_p_botao dos "ajudar") depois do label.
# As duas ajudas mostram o que foi visto, sem dizer como agir na semana 7.
# Descansar tem label por semana (im_corporativo_s6_descansar_*).

label im_corporativo_abertura_6:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    "{i}Sexta, três da tarde. No quadro da equipe, a coluna Implementação está quase vazia. A próxima se chama Testes, e já tem cartão com o seu nome.{/i}"
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Vamos sentar? Depois da quinta que a gente teve, eu também estou precisando."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Você passou a semana na frente da tela. O tempo hoje é curto, mas dá para esticar as pernas."
        hide co_mentora
        with dissolve
    return


# ---------------- Baia do Compasso ----------------

label im_corporativo_s6_conversar_co_dev:
    "{i}[NOME_CO_DEV] está de fone, balançando a cabeça no ritmo de alguma coisa. Tira um lado quando vê você.{/i}"
    $ corp_plano("compasso_escritorio_janela")
    with corte_de_plano
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    with dissolve
    $ corp_foco(0.62, 1.14)
    co_dev "Bora, senta! Tô montando o teste de carga: mil e quinhentos usuários de mentira abrindo a consulta ao mesmo tempo."
    $ cam25_sai(1.6)
    co_dev "Ele roda semana que vem, de madrugada. Se eu rodar no expediente, a [NOME_CO_SUPERVISORA] me demite antes da [NOME_CO_QUALIDADE]."
    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)
    if co_ok_review:
        co_dev "E valeu de novo pela revisão de segunda! Eu tava tão preocupado com o botão da tela que nem olhei a API."
        co_dev "Se você não pega, a integração do SGC ia mandar chamado sem descrição direto pro Compasso. Imagina isso na frente do CAB!"
    else:
        co_dev "E segunda, hein? A gente demorou, mas chegou lá junto. Eu também não vi a API na primeira olhada."
        co_dev "Ainda bem que tinha mais gente olhando."
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    co_dev "Agora toda regra nova eu ponho nos dois lugares, na tela e no servidor, e com teste nos dois."
    $ corp_foco("co_dev", 1.20, t=1.8)
    call im_corporativo_s6_explica_a_linha from _im_corporativo_s6_explica_a_linha
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s6_ajudar_co_dev:
    "{i}[NOME_CO_DEV] puxa uma segunda cadeira para a mesa dele e vira um dos monitores para você.{/i}"
    $ corp_plano("compasso_escritorio_telas")
    with corte_de_plano
    show co_dev mesa_thinking at corp_mesa(1000, 230, 0.44)
    with dissolve
    $ corp_foco(0.52, 1.16)
    co_dev "Me ajuda numa coisa chata? Tenho que conferir a configuração da integração pros testes de segunda, e sozinho eu esqueço metade."
    co_dev "A credencial nova do Compasso já tá no cofre de segredos da homologação. Ninguém vê a senha, nem eu."
    co_dev "Falta ver se o build tá pegando tudo do lugar certo. Você lê e eu explico."
    "{i}Vocês abrem o script de build da integração. Você lê em voz alta, linha por linha: compila, roda os testes, copia os arquivos, carrega a configuração do Compasso.{/i}"
    "{i}Mais abaixo, uma linha carrega outro arquivo: config/sgc-integracao.properties. Do lado, um comentário antigo.{/i}"
    "{i}\"senha provisória - 2012\".{/i}"
    co_dev "Peraí, peraí. Lê de novo."
    "{i}Você lê de novo. [NOME_CO_DEV] tira os fones do pescoço e coloca na mesa.{/i}"
    $ corp_foco(0.30, 1.16, t=3.2, desfoque=0)
    co_dev "Esse arquivo é do usuário de serviço do SGC. Sempre ficou aí, eu é que nunca abri. Nunca precisei."
    co_dev "Provisória de 2012! Ela é provisória há mais tempo do que eu tenho de carteira assinada."
    "{i}A mão dele vai até o arquivo na árvore de pastas e para no meio do caminho.{/i}"
    show co_dev mesa_neutral at corp_mesa(1000, 230, 0.44)
    $ cam25_sai()
    menu (tipo="conversa"):
        "Não abre. Vamos registrar o que a gente viu.":
            co_dev "É, tem razão. Se eu abrir, só vão lembrar que o [NOME_CO_DEV] viu a senha. Melhor registrar o que a gente achou e chamar a equipe pra ver junto."
        "E se você abrir, o que acontece?":
            co_dev "Eu viro o cara que viu a senha. Não, melhor registrar, que aí é trabalho da equipe."
    "{i}Ele abre um registro novo: \"Verificar segredo em arquivo da integração\". Escreve o caminho do arquivo, a linha do script e o comentário, sem copiar mais nada.{/i}"
    "{i}Marca para segunda de manhã, com a [NOME_CO_QUALIDADE]. Você confere o texto e acrescenta a hora em que viram.{/i}"
    $ corp_foco("co_dev", 1.20, t=2.0)
    co_dev "Então ninguém abre, ninguém copia e ninguém manda print. Segunda a gente vê isso com a [NOME_CO_QUALIDADE] de testemunha."
    if energia_cansaco():
        co_dev "E depois disso vai descansar. Com sono, a pessoa acha uma coisa dessas e manda print no grupo errado. Já vi acontecer."
    else:
        co_dev "Agora bora ler o resto do script, porque se tinha um, pode ter dois."
    "{i}Vocês leem o resto até o fim. Nenhum outro comentário com senha. O registro fica aberto, com os dois nomes.{/i}"
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s6_conversar_co_mentora:
    "{i}Na mesa ao lado da do [NOME_CO_DEV], [NOME_CO_MENTORA] cola um post-it novo no quadro: Testes, semana 7.{/i}"
    $ corp_plano("compasso_escritorio_quadro")
    with corte_de_plano
    show co_mentora neutral at corp_pos(1010, 0.62)
    with dissolve
    $ corp_foco(0.52, 1.12)
    co_mentora "O [NOME_CO_LEGADO] me contou que fez dois comentários na sua revisão de segunda. Aposto que no meio ainda contou um causo! Ele faz isso desde 2008 e nunca dá nota."
    $ cam25_sai()
    menu (tipo="conversa"):
        co_mentora "E para você, como foi receber a revisão?" id im_corporativo_s6_conversar_co_mentora_8aa79b03
        "Achei bobeira trocar o nome do teste. Aí ele explicou.":
            show co_mentora thinking at corp_pos(1010, 0.62)
            $ corp_foco("co_mentora", 1.20, t=2.4, desfoque=4.0)
            co_mentora "É que quem for ler esse nome daqui a uns anos não vai ter para quem perguntar. Ele sabe bem como é isso."
        "Deu um frio na barriga.":
            show co_mentora thinking at corp_pos(1010, 0.62)
            $ corp_foco("co_mentora", 1.20, t=2.4, desfoque=4.0)
            co_mentora "Dá em todo mundo. Na minha primeira, eu li os comentários em pé."
    co_mentora "Semana que vem a [NOME_CO_QUALIDADE] traz o plano de testes. O que tem nele eu não vou contar."
    co_mentora "Leva as perguntas que você já tem, que a gente começa por elas."
    show co_mentora neutral at corp_pos(1010, 0.62)
    co_mentora "E não se chateia com comentário, agradece e corrige."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# ---------------- Central de atendimento ----------------

label im_corporativo_s6_conversar_co_supervisora:
    "{i}[NOME_CO_SUPERVISORA] está de headset no pescoço, com uma folha impressa na mão. Ela mostra para você de longe.{/i}"
    show co_supervisora neutral at corp_pos(1110, 0.56)
    with dissolve
    $ corp_foco(0.56, 1.14)
    co_supervisora "Aprovados, os três modelos! A equipe votou ontem e a Neusa ganhou, ficou a versão dela."
    show co_supervisora thinking at corp_pos(1110, 0.56)
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        co_supervisora "Agora quem pergunta sou eu: quanto o Compasso vai somar no meu TMA? E não me responde \"pouco\"." id im_corporativo_s6_conversar_co_supervisora_9b4f7975
        "Segundos, com o modelo pronto. O teste de aceitação diz quantos.":
            co_supervisora "Semana passada a Neusa chegou a vinte e três segundos, e isso eu aguento. Mas quero ver no pico das nove, com a fila cheia."
        "Ainda não sei. O teste de aceitação vai medir.":
            co_supervisora "Prefiro assim do que chute. A Neusa fez em vinte e três segundos. Mede no pico das nove, hein?"
    show co_supervisora neutral at corp_pos(1110, 0.56)
    $ corp_foco("co_supervisora", 1.20, t=1.8)
    co_supervisora "Hoje eu tô em seis e quarenta. Se virar sete, quero saber por quê antes da diretoria."
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s6_observar_central:
    $ renpy.dynamic("telas_etapa")
    $ telas_etapa = "vpn"
    "{i}Sexta à tarde. O painel da central está vermelho. Todas as barras com o mesmo assunto: VPN.{/i}"
    "{i}[NOME_CO_SUPERVISORA] passa por você sem parar e aponta uma cadeira atrás do Paulo.{/i}"
    $ corp_plano("central_atendimento_baia")
    show co_paulo baia at corp_tela zorder 41
    with corte_de_plano
    show co_supervisora serious at corp_pos(1070, 0.60) behind co_paulo
    with dissolve
    $ corp_foco(0.50, 1.12)
    co_supervisora "Senta aí e escuta, que hoje é dia de VPN caindo."
    "{i}O Paulo atende. Técnico de campo, sem VPN. Ele pede para reiniciar o notebook, conferir o cabo, tentar de novo. Conectou. Chamado resolvido.{/i}"
    "{i}Toca de novo. Outro técnico, mesma coisa. Mesmo roteiro. Conectou.{/i}"
    "{i}Na quarta ligação, o Paulo já fala o roteiro antes de a pessoa terminar de explicar.{/i}"
    co_supervisora "Paulo, quantos?"
    "{i}Ele mostra o post-it colado no monitor: onze risquinhos.{/i}"
    $ corp_foco(0.30, 1.12, t=3.2, desfoque=0)
    co_supervisora "Onze desde o almoço! O pessoal todo conseguiu se conectar de novo, mas até agora ninguém sabe por que a VPN caiu."
    "{i}Você anota um exemplo de incidente, como se diz em ITIL. A VPN cai. O trabalho da central é fazer o acesso voltar.{/i}"
    show co_supervisora thinking at corp_pos(1070, 0.60) behind co_paulo
    $ cam25_sai()
    menu (tipo="conversa"):
        "Será que é o mesmo motivo nas onze?":
            co_supervisora "Desconfio que sim. Quando vem essa enxurrada de ligações, é sempre sexta à tarde. Vou mandar os horários juntos, pra conferirem."
        "Quem descobre por que ela cai?":
            co_supervisora "Alguém com mais tempo do que eu."
    co_supervisora "Fazer voltar, a minha equipe faz até de olho fechado."
    co_supervisora "Descobrir por que cai já não é com a central. Eu abro o problema e mando pra infraestrutura, com os onze números."
    "{i}Ela digita rápido. No campo de descrição, cola a lista de chamados e escreve: \"VPN cai às sextas à tarde. Onze casos. Mesmo sintoma.\"{/i}"
    show co_supervisora neutral at corp_pos(1070, 0.60) behind co_paulo
    $ corp_foco("co_supervisora", 1.16, t=2.0)
    co_supervisora "Hoje a gente atende o que aparecer. Segunda, com a infraestrutura, a gente vê de onde isso vem."
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    "{i}Você anota no caderno: onze incidentes resolvidos, um problema aberto.{/i}"
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# ---------------- Café do térreo ----------------

label im_corporativo_s6_conversar_co_solicitante:
    "{i}No café do térreo, [NOME_CO_SOLICITANTE] toma um café em pé, com o capacete branco embaixo do braço.{/i}"
    show co_solicitante neutral at corp_pos(1100, 0.56)
    with dissolve
    $ corp_foco(0.56, 1.12)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_solicitante "Fala! Passei na diretoria e me disseram que o Compasso já tá rodando na homologação. Eu quero testar!" id im_corporativo_s6_conversar_co_solicitante_fb9764dd
        "Semana que vem quem testa é a central.":
            co_solicitante "A central na frente, de novo! Tá certo, quem vai escrever são eles."
        "Depois da central. Já separa um chamado difícil.":
            co_solicitante "Já tenho: o notebook do Wellington!"
    show co_solicitante thinking at corp_pos(1100, 0.56)
    if co_negociacao_opcao == "investigar_agora":
        co_solicitante "E o meu pessoal? O piloto entra na janela, né?"
        "{i}Você confirma: a equipe dele entra no piloto na janela da semana 8, junto com a central.{/i}"
        co_solicitante "Então eu separo o Wellington e mais dois. É gente que reclama com educação, coisa rara."
    else:
        co_solicitante "E o meu pessoal? Também vê a consulta depois da janela, né?"
        "{i}Você confirma: depois da janela, a consulta vale para todo mundo, campo incluído. O aviso por WhatsApp é que fica para a próxima rodada.{/i}"
        co_solicitante "Tá bom, já vou avisar o Wellington. E vou falar pra ele não ficar dando F5 no sábado de madrugada."
    show co_solicitante neutral at corp_pos(1100, 0.56)
    $ corp_foco("co_solicitante", 1.20, t=2.4, desfoque=4.0)
    co_solicitante "Sabe o que eu falo pra eles? Que agora o chamado vai ter que ter descrição, e que isso é bom pra gente."
    hide co_solicitante
    with dissolve
    $ cam25_sai()
    return


# ---------------- Sala do arquivo ----------------

label im_corporativo_s6_conversar_co_legado:
    "{i}Na sala do arquivo, [NOME_CO_LEGADO] tem o relatório das filiais do Norte aberto na mesa, de 2015. Alguém circulou um número a caneta, há muito tempo: 73 h.{/i}"
    scene bg sala_arquivo_mesa
    with corte_de_plano
    show co_legado neutral at corp_pos(800, 0.62)
    with dissolve
    $ corp_foco(0.44, 1.12)
    co_legado "Achei! É a reclamação da supervisora de Manaus. Primeiro ela ligou, depois circulou o número e mandou por malote."
    co_legado "A gente desconfiando esse tempo todo, e bastou um teste com nome decente."
    show co_legado thinking at corp_pos(800, 0.62)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "E por falar em nome decente, você trocou o nome do teste_fechamento_2?" id im_corporativo_s6_conversar_co_legado_008e5720
        "\"Troquei. Agora o nome diz o comportamento: resolver sem descrição mantém Em atendimento.\"":
            show co_legado neutral at corp_pos(800, 0.62)
            co_legado "Agora sim! Daqui a cinco anos alguém vê isso falhar e já sabe o que quebrou, sem precisar me ligar."
        "\"Segunda eu confiro. Se ainda estiver com aquele número, eu troco.\"":
            co_legado "Faz isso. Daqui a um ano ninguém mais vai saber o que era esse dois."
            co_legado "E segunda eu pergunto de novo. Estou velho, mas não esqueço."
    if "co_p_norte" in pistas_usadas:
        co_legado "Abri o registro do problema e anexei o teste que mostra o erro, junto com a reclamação de 2015. Agora dá para ver desde quando o fuso do Norte dá problema e quem cuida disso."
    else:
        co_legado "Abri o registro do problema com o teste que mostra o erro, e vou anexar esta folha de 2015. Assim dá para ver o histórico do fuso do Norte e quem cuida disso."
    call jogos_papo_jorge from _jogos_papo_jorge
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s6_estudar_arquivo:
    "{i}Você leva para o arquivo a lista dos testes de segunda e senta na mesa do canto, longe da janela basculante.{/i}"
    "{i}Relê um por um. O de Reset de senha, que fotografou o defeito mais famoso do prédio. O do fuso, que falhou e virou registro.{/i}"
    "{i}Numa folha em branco, você escreve o roteiro como gostaria de ter recebido na segunda de manhã.{/i}"
    "{i}Um: escolher uma entrada real, de um chamado que existiu. Dois: rodar o código como está, sem mexer.{/i}"
    "{i}Três: copiar a saída para a verificação, mesmo que pareça errada. Quatro: dar ao teste o nome do comportamento, não um número.{/i}"
    "{i}Cinco: se o comportamento for um defeito, o teste continua igual, e um registro de problema guarda a correção para depois.{/i}"
    "{i}Você olha a lista e entende o que o [NOME_CO_LEGADO] quis dizer: primeiro os testes para segurar o que já funciona, depois a mudança.{/i}"
    return


# ---------------- Sala do CAB ----------------

label im_corporativo_s6_conversar_co_qualidade:
    "{i}Na sala do CAB, [NOME_CO_QUALIDADE] tem o plano de testes impresso, seis folhas grampeadas, e uma fileira de canetas coloridas na mesa.{/i}"
    show co_qualidade neutral at corp_pos(760, 0.56)
    with dissolve
    $ corp_foco(0.40, 1.14)
    co_qualidade "Esta é a versão final: seis blocos, cada um com dono, data e evidência. Segunda eu apresento para a equipe."
    "{i}Enquanto fala, ela alinha as canetas pela cor. Depois desalinha e alinha de novo.{/i}"
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "Está nervosa com o CAB?":
            show co_qualidade thinking at corp_pos(760, 0.56)
            co_qualidade "Nervosa, eu? Eu devolvo RFC dos outros toda quinta. Sou a chata do CAB, lembra?"
        "É a segunda vez que você arruma essas canetas.":
            show co_qualidade thinking at corp_pos(760, 0.56)
            co_qualidade "Caneta fora de ordem atrapalha. Não tem nada a ver com o CAB."
    "{i}Ela alinha as canetas pela terceira vez.{/i}"
    co_qualidade "É que desta vez eu assino a RFC também. Se eu faço pergunta chata para os outros, vou ter que aguentar na minha."
    show co_qualidade neutral at corp_pos(760, 0.56)
    $ corp_foco("co_qualidade", 1.20, t=1.8)
    co_qualidade "Eu não estou nervosa, estou preparada. Tudo bem, vou registrar como ansiedade, prioridade baixa."
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s6_ajudar_co_qualidade:
    "{i}[NOME_CO_QUALIDADE] fecha as persianas até a metade e aponta a cadeira da cabeceira para você.{/i}"
    show co_qualidade neutral at corp_pos(640, 0.66)
    with dissolve
    $ corp_foco(0.34, 1.12)
    co_qualidade "Vamos ensaiar. Você é o CAB. Eu apresento a RFC do Compasso e você faz as perguntas que eu não quero ouvir."
    co_qualidade "E sem dó. Se o comitê achar um buraco que você não achou, eu volto aqui e cobro de você."
    "{i}Ela apresenta: o que muda, o impacto, a janela de sábado, o ensaio da carga, o plano de volta. Leva doze minutos. Você anota três perguntas.{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        "Qual pergunta você faz primeiro?"
        "\"Quanto tempo leva para voltar, se der errado às 3h?\"":
            co_qualidade "Boa. A volta da carga o ensaio já mediu. A do sistema inteiro, ninguém cronometrou. Vou fazer isso antes da janela e mostrar o número na tela."
        "\"Quem decide parar a carga, e até que horas dá para tentar?\"":
            co_qualidade "Boa. O critério está escrito, mas quem decide estava só na minha cabeça. Vou pôr o nome no slide."
        "\"O que acontece com a central se o Compasso travar no pico das nove?\"":
            co_qualidade "Boa. Se o Compasso travar, a central continua atendendo pelo SGC. Vou abrir a apresentação com isso."
    show co_qualidade thinking at corp_pos(640, 0.66)
    co_qualidade "Agora a parte de perfis. Pode perguntar."
    "{i}Você pergunta como ela sabe que um atendente não consegue mexer em chamado de outro setor.{/i}"
    if not pista_tem("co_p_botao"):
        co_qualidade "É uma pergunta justa. Deixa eu te mostrar o risco no sistema de hoje, que é o melhor exemplo que eu tenho."
        "{i}Ela entra na homologação do SGC com um usuário de teste do perfil atendente e abre um chamado da equipe de campo. O botão Reabrir não aparece.{/i}"
        "{i}Depois abre um chamado da central, copia o endereço da ação do botão e troca só o número do chamado. Cola na barra do navegador.{/i}"
        "{i}A tela pisca. O chamado da equipe de campo aparece como Reaberto.{/i}"
        show co_qualidade serious at corp_pos(640, 0.66)
        co_qualidade "Interessante."
        "{i}Ela devolve o chamado ao estado de antes e anota a hora no tablet.{/i}"
        co_qualidade "Anota só o que você viu. O que você acha que aconteceu a gente deixa para a semana de testes."
        "{i}Você escreve cinco linhas: perfil, chamado, botão, endereço, resultado. Ela copia para a pasta da RFC.{/i}"
    else:
        co_qualidade "Lembra do que a gente viu na homologação semana passada? Está aqui, na seção de perfis, palavra por palavra."
        "{i}Vocês leem juntos a seção. Ela mudou desde a semana passada: tem um parágrafo novo, com o que foi visto e a data.{/i}"
        co_qualidade "Por causa daquela tarde, eu acrescentei uma linha: os testes de perfil vão ser planejados com o que a gente viu no SGC aberto do lado."
        co_qualidade "Como planejar a gente decide segunda. Hoje eu só não quero esquecer."
    show co_qualidade neutral at corp_pos(640, 0.66)
    co_qualidade "Mais uma, e agora bem chata. O CAB não vai ser mais gentil que você."
    "{i}Você pergunta o que acontece se o CAB disser não. Ela respira fundo.{/i}"
    co_qualidade "Aí a gente vai para a janela seguinte, com o motivo registrado. Perder a janela é ruim, mas subir sem aprovação é pior."
    if energia_cansaco():
        co_qualidade "Chega por hoje, você já está fazendo pergunta de olho fechado. Obrigada, de verdade."
    else:
        co_qualidade "Obrigada! Foram três perguntas que eu não tinha previsto. Se alguém fizer na quinta, eu já tenho a resposta."
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return


# ---------------- Descansar ----------------

label im_corporativo_s6_descansar_cafe:
    "{i}O café do térreo está calmo. Na vitrine da lojinha, as canecas de faixa azul acabaram: alguém comprou a última.{/i}"
    "{i}Você pede um coado e senta perto da porta giratória. Lá fora, o Centro começa a desacelerar para o fim de semana.{/i}"
    if energia_cansaco():
        "{i}Você apoia a cabeça na parede e cochila no banco alto. Quando acorda, o café está morno e alguém deixou um guardanapo dobrado do seu lado.{/i}"
    else:
        "{i}Por meia hora você não pensa em teste nem em senha.{/i}"
    return

label im_corporativo_s6_descansar_refeitorio:
    "{i}O refeitório tem só você e a máquina de chá. Pela janela, a baía e um navio parado no meio dela.{/i}"
    if energia_cansaco():
        "{i}Você fecha os olhos por dez minutos. Ao abrir, procura o navio. Continua no mesmo lugar.{/i}"
    else:
        "{i}O notebook fica fechado. Você tenta adivinhar o destino do navio pelo rumo da proa. Daqui, tanto pode ser Niterói quanto o resto do mundo.{/i}"
    return

label im_corporativo_s6_descansar_aterro:
    $ mar_aterro()
    "{i}Quinze minutos a pé e você chega ao Aterro. Na sexta à tarde, tem gente saindo do trabalho direto para correr.{/i}"
    if energia_cansaco():
        "{i}Você senta na grama, encosta numa árvore e deixa o vento da baía fazer o trabalho.{/i}"
    else:
        $ rw_bondinho_sobe()
        "{i}Você anda pelo calçadão até a mureta. O Pão de Açúcar está nítido hoje, e o bondinho sobe devagar.{/i}"
    return
