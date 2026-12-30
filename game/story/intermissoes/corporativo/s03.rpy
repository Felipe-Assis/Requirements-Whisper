# s03.rpy
# Tempo livre da rota Corporativo, semana 3 (sexta, 15h às 18h, depois da
# inspeção da co_11). Fonte: docs/design/intermissoes-corporativo.md, seções
# 2.1 e 2.4, e o Aterro aceito em docs/design/mapa-cidade.md §2.3.
# O motor aplica tempo, energia, amizade e registro extra; aqui só há fala.
# Observar na central não dá pista nesta semana (só cena).

label im_corporativo_abertura_3:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Vamos por partes, e a primeira é sentar. Hoje não vai dar para fazer muita coisa, e tudo bem."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Dá para ver na sua cara que a semana foi longa. Hoje o tempo livre é mais curto, e se eu fosse você começava pelo café do térreo."
        hide co_mentora
        with dissolve
    else:
        "{i}Sexta, três da tarde. Na mesa do canto ainda tem farelo do biscoito da inspeção e três cópias do documento cheias de marcas.{/i}"
    return


# -------------------------------
# Baia do Compasso
# -------------------------------
label im_corporativo_s3_conversar_co_mentora:
    $ corp_plano("compasso_escritorio_janela")
    with corte_de_plano
    show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
    with dissolve
    $ corp_foco(0.40, 1.12)
    "{i}[NOME_CO_MENTORA] está relendo o documento da inspeção, com o caderno vinho aberto ao lado.{/i}"
    co_mentora "Senta aqui. Ontem foram quatro horas de inspeção! Como você saiu de lá?"
    if co_escrita_status == "rascunho":
        co_mentora "Li o seu texto sobre reabrir chamado, e tem coisa boa ali."
        show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)
        co_mentora "Mas quem vai dizer se está claro é o [NOME_CO_SOLICITANTE]. Semana que vem ele lê e conta para a gente o que entendeu."
        co_mentora "Se ele entender o mesmo que você, ótimo. E se entender outra coisa, melhor ainda, porque a gente descobre antes de a tela ficar pronta."
    else:
        show co_mentora mesa_thinking at corp_mesa(740, 235, 0.34)
        co_mentora "O seu texto sobre reabrir chamado ficou pendente, e tudo bem."
        co_mentora "A pendência está anotada no seu nome, com o assunto. Assim ninguém esquece."
    show co_mentora mesa_neutral at corp_mesa(740, 235, 0.34)
    $ corp_foco(0.70, 1.12, t=3.2, desfoque=0)
    co_mentora "Ninguém acerta requisito de primeira. A gente escreve, alguém lê, a gente escreve de novo."
    co_mentora "Terça tem reunião de arquitetura, para decidir como o Compasso vai conversar com o SGC."
    $ corp_foco("co_mentora", 1.16, t=2.0)
    co_mentora "E já vou avisando que o [NOME_CO_DEV] vem com slide."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# -------------------------------
# Central de atendimento
# -------------------------------
label im_corporativo_s3_conversar_co_supervisora:
    show co_supervisora neutral at corp_pos(840, 0.60)
    with dissolve
    $ corp_foco(0.44, 1.14)
    "{i}[NOME_CO_SUPERVISORA] está de pé ao lado do painel de filas, com o celular na mão e a conversa de ontem aberta.{/i}"
    co_supervisora "Que bom que você apareceu. É sobre a rotina das 72 h."
    co_supervisora "Eu respondi correndo, pelo chat, no meio da tarde. Depois passei a noite inteira pensando se tinha decidido certo."
    show co_supervisora thinking at corp_pos(840, 0.60)
    co_supervisora "E decidi que sim. Sem a rotina, a minha fila de senha explode. E com a frase padrão e o \"sistema\" na trilha, a auditoria entende."
    $ corp_foco("co_supervisora", 1.22, t=2.4, desfoque=4.0)
    co_supervisora "Só que a minha equipe vai precisar de um treinamento curto, de quinze minutos, na troca de turno, com exemplo na tela."
    co_supervisora "Senão vão achar que foi um colega que fechou, e vêm me perguntar quem foi."
    show co_supervisora neutral at corp_pos(840, 0.60)
    co_supervisora "E olha, gostei que me perguntaram antes de decidir. Isso é raro."
    "{i}O painel apita. Ela guarda o celular no bolso e volta para a fila.{/i}"
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s3_conversar_co_solicitante:
    $ corp_plano("central_atendimento_baia")
    with corte_de_plano
    show co_solicitante retorno at corp_pos(1060, 0.58)
    "{i}Sob o colete refletivo, [NOME_CO_SOLICITANTE] veste uma camisa de trabalho clara, com as mangas dobradas.{/i}"
    with dissolve
    $ corp_foco(0.58, 1.12)
    "{i}[NOME_CO_SOLICITANTE] está em pé perto da mesa da supervisora, com o celular na mão e o capacete debaixo do braço.{/i}"
    co_solicitante "Fala! O [NOME_CO_DEV] me mandou um print da tela nova, e eu mandei na hora pro Wellington."
    show co_solicitante retorno_thinking at corp_pos(1060, 0.58)
    $ cam25_sai(1.6)
    co_solicitante "Ele olhou dois segundos e já perguntou: e se não resolver de novo?"
    co_solicitante "Nem falou da cor, do tamanho da letra, foi direto no botão de reabrir. Ele quer saber o que acontece depois que aperta. A solução velha some? Tem que explicar por quê?"
    "{i}Você conta que a inspeção de ontem fez essas mesmas perguntas sobre a reabertura.{/i}"
    show co_solicitante retorno_positive at corp_pos(1060, 0.58)
    co_solicitante "Olha só! Então vocês já tavam pensando nisso antes de ele perguntar."
    co_solicitante "É por isso que eu gosto de ver a tela. No quadro eu concordo com tudo, e só na tela eu vejo o que falta."
    $ corp_foco("co_solicitante", 1.18, t=1.8)
    co_solicitante "Quando der pra testar a reabertura, me avisa, que o Wellington vira testador oficial!"
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s3_observar_central:
    $ corp_plano("central_atendimento_baia")
    with corte_de_plano
    show co_supervisora neutral at corp_pos(900, 0.58)
    show co_solicitante neutral at corp_pos(1180, 0.54)
    with dissolve
    $ corp_foco(0.50, 1.08)
    "{i}Hoje [NOME_CO_SOLICITANTE] também veio observar. Pediu para sentar na central, ao lado da [NOME_CO_SUPERVISORA].{/i}"
    co_supervisora "É a primeira vez que alguém de campo pede pra ver isso aqui. Senta. Headset no ouvido e boca fechada."
    $ corp_foco("co_solicitante", 1.10)
    co_solicitante "Fechada. Prometo."
    "{i}Vocês três ouvem um atendente na fileira da frente. Um técnico do interior está sem VPN.{/i}"
    "{i}O atendente explica a correção passo a passo: desconectar, apagar o perfil, reconectar, testar. Com paciência.{/i}"
    "{i}Desliga. Faz uma anotação. Atende a próxima.{/i}"
    "{i}Outro técnico. Outra VPN. A mesma explicação, palavra por palavra.{/i}"
    show co_supervisora thinking at corp_pos(900, 0.58)
    $ corp_foco("co_supervisora", 1.10)
    co_supervisora "É a terceira vez hoje, e a tarde nem acabou."
    show co_solicitante thinking at corp_pos(1180, 0.54)
    "{i}[NOME_CO_SOLICITANTE] não diz nada. Fica olhando o atendente, depois o painel, depois o próprio celular.{/i}"
    "{i}Um bom tempo passa assim. Na tela do painel, a fila da tarde sobe e desce.{/i}"
    $ corp_foco("co_solicitante", 1.10)
    co_solicitante "Então é isso que acontece quando eu ligo."
    co_solicitante "Eu só via o meu lado, né? Eu ligo, alguém atende, demora... Nunca pensei que tinha essa fila toda do outro lado."
    co_supervisora "E eu nunca pensei que do seu lado tinha um técnico parado na base o dia inteiro."
    "{i}Os dois ficam em silêncio por um instante. Parece a primeira vez que concordam sem precisar de mediação.{/i}"
    show co_solicitante neutral at corp_pos(1180, 0.54)
    co_solicitante "Vamos fazer o seguinte: quando a VPN cair, meu técnico escreve no chamado o que já tentou, antes de ligar."
    show co_supervisora neutral at corp_pos(900, 0.58)
    co_supervisora "E quando a gente resolver, escreve o que fez. Aí ninguém precisa ligar de novo pra perguntar."
    co_solicitante "Ligar menos, escrever mais."
    co_supervisora "Gostei. Vou colar isso no painel!"
    if energia_cansaco():
        "{i}Você sai da central com a cabeça pesada, mas com uma frase anotada que vale a semana.{/i}"
    else:
        "{i}Você anota a frase no caderno. Parece pouco. É exatamente o que o Compasso tenta fazer.{/i}"
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# -------------------------------
# Café do térreo
# -------------------------------
label im_corporativo_s3_conversar_co_dev:
    show co_dev neutral at corp_pos(690, 0.60)
    with dissolve
    $ corp_foco(0.38, 1.14)
    "{i}[NOME_CO_DEV] ocupa uma mesinha do café com o notebook aberto. Na tela, um slide com fundo escuro e letras enormes: \"A Grande Virada\".{/i}"
    co_dev "Tô ensaiando a apresentação de terça, a dos microsserviços. Olha esse primeiro slide e fala que não arrepiou!"
    "{i}Ele passa os próximos: caixinhas coloridas, setas para todo lado, um foguete no último.{/i}"
    show co_dev thinking at corp_pos(690, 0.60)
    co_dev "Agora fala sério: o [NOME_CO_LEGADO] vai acabar comigo, não vai?"
    $ corp_foco(0.70, 1.14, t=3.2, desfoque=0)
    co_dev "Porque eu já sei a primeira pergunta dele: \"e a rotina das 72 h, vai pra qual caixinha?\""
    co_dev "Slide bonito eu tenho, só não tenho resposta pro [NOME_CO_LEGADO]."
    "{i}Você não opina sobre a arquitetura. Isso é para terça, com todo mundo na sala.{/i}"
    show co_dev neutral at corp_pos(690, 0.60)
    $ corp_foco("co_dev", 1.18, t=2.0)
    co_dev "Tudo bem, tudo bem. Mas o foguete fica! O foguete é inegociável."
    hide co_dev
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s3_descansar_cafe:
    "{i}Você pega um café coado no balcão e senta perto da porta giratória. Na vitrine da lojinha ao lado, uma fileira de canecas brancas espera alguém com motivo para comprar.{/i}"
    "{i}Depois da inspeção de ontem, o barulho da rua parece música. Ninguém pergunta se o requisito dá para testar.{/i}"
    if energia_cansaco():
        "{i}Você quase cochila na banqueta. O atendente do café deixa um copo d'água do seu lado sem perguntar nada.{/i}"
    else:
        "{i}Você toma o café inteiro ainda quente, coisa rara nesta semana.{/i}"
    return


# -------------------------------
# Refeitório
# -------------------------------
label im_corporativo_s3_conversar_co_qualidade:
    scene bg refeitorio_torre_mesa
    with corte_de_plano
    show co_qualidade mesa_neutral at corp_mesa(700, 215, 0.36)
    with dissolve
    $ corp_foco(0.38, 1.12)
    "{i}[NOME_CO_QUALIDADE] está numa mesa comprida do refeitório, tablet de lado, comendo uma salada com uma mão.{/i}"
    co_qualidade "O [NOME_CO_DEV] passou aqui faz dez minutos e reclamou do avatar 3D. Registrei a reclamação com prioridade baixa, como prometido."
    "{i}Ela ri sozinha.{/i}"
    co_qualidade "Sabe que eu gosto dele? Ele vive testando os limites do documento, e alguém tem que testar."
    show co_qualidade mesa_thinking at corp_mesa(700, 215, 0.36)
    "{i}Você pergunta da fama de \"chata do CAB\".{/i}"
    $ corp_foco("co_qualidade", 1.20, t=2.4, desfoque=4.0)
    co_qualidade "É de 2019. Uma mudança pequena, numa sexta, zerou o relatório da diretoria. Desde então eu prefiro incomodar na quinta a ver alguém trabalhando no sábado."
    co_qualidade "Quando a mudança é mal planejada, quem perde a madrugada é outra pessoa. Geralmente alguém que nem opinou."
    show co_qualidade mesa_neutral at corp_mesa(700, 215, 0.36)
    co_qualidade "Eu sou chata na quinta para ninguém chorar no sábado. É o meu acordo comigo mesma."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s3_descansar_refeitorio:
    "{i}O refeitório da tarde de sexta tem três pessoas e um rádio baixo tocando samba antigo.{/i}"
    "{i}Você pega um chá de máquina e senta de frente para a janela. A baía está cheia de veleiros.{/i}"
    if energia_cansaco():
        "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara.{/i}"
    else:
        "{i}Você não abre o notebook. O documento da inspeção pode esperar até segunda.{/i}"
    return


# -------------------------------
# Parque do Aterro (descansar, S2+)
# -------------------------------
label im_corporativo_s3_descansar_aterro:
    "{i}Você atravessa a avenida e caminha quinze minutos até o Aterro. A torre do Grupo Vértice vai diminuindo atrás de você.{/i}"
    "{i}No gramado, um grupo joga futevôlei. Mais perto da água, alguém lê deitado na sombra de uma árvore enorme.{/i}"
    if energia_cansaco():
        "{i}Você deita na grama e fica olhando a copa da árvore. Quando percebe, passou meia hora.{/i}"
    else:
        "{i}Você senta no muro do calçadão. O vento da baía leva embora o resto da semana.{/i}"
    return


# -------------------------------
# Sala do arquivo
# -------------------------------
label im_corporativo_s3_conversar_co_legado:
    if get_friendship_point("co_legado") >= 4:
        scene bg sala_arquivo_mesa
        with corte_de_plano
        show co_legado neutral at corp_pos(800, 0.62)
        with dissolve
        $ corp_foco(0.42, 1.14)
        "{i}[NOME_CO_LEGADO] puxou um monitor para a mesa do arquivo. Do lado, a caneca de 2008.{/i}"
        co_legado "Tem meia hora para um PL/SQL? Senta aí, que a rotina das 72 h merece."
        "{i}Na tela, o PL/SQL da TRG_FECHA_SENHA_72H. Quarenta linhas. No topo, um comentário: \"greve - JT 03/2013\".{/i}"
        show co_legado thinking at corp_pos(800, 0.62)
        co_legado "Isso é de março de 2013. A central em greve, a fila de senha passando de três mil, e eu escrevendo isso numa quinta à noite."
        co_legado "Olha a linha doze: setenta e duas horas. O que ela faz está aí. Quem pediu, o que a gente discutiu, o que ficou de fora, disso o código não fala."
        co_legado "Isso não está em tabela nenhuma. Está aqui."
        "{i}Ele bate de leve com o dedo na própria têmpora.{/i}"
        show co_legado neutral at corp_pos(800, 0.62)
        co_legado "Então aproveita e pergunta, enquanto eu ainda lembro."
    else:
        show co_legado neutral at corp_pos(800, 0.62)
        with dissolve
        "{i}[NOME_CO_LEGADO] está no scanner do arquivo, alinhando uma foto antiga com cuidado de restaurador.{/i}"
        co_legado "É do lançamento do SGC, em 2008. Achei no armário. Repara no cabelo, eu também tinha!"
        "{i}Você tenta ver a foto, mas ele cobre com a mão, rindo.{/i}"
        co_legado "Depois eu te mando. Tem gente aí que vai ficar brava se eu mostrar sem avisar."
        show co_legado thinking at corp_pos(800, 0.62)
        co_legado "Cada um nessa foto sabia um pedaço do sistema. Hoje tem pedaço que só existe na minha cabeça."
        co_legado "Então vai perguntando, enquanto eu ainda lembro."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s3_estudar_arquivo:
    "{i}Numa caixa-arquivo com a etiqueta \"SGC - casos de uso - 2008\", você acha uma pasta grossa, cheia de diagramas e passos numerados.{/i}"
    "{i}Você coloca do lado o UC01 que a equipe escreveu na segunda: consultar chamado pelo número.{/i}"
    "{i}Os casos de 2008 têm fluxo principal, fluxos alternativos, exceções. Alguns têm vinte e cinco passos.{/i}"
    "{i}Metade descreve telas que nunca foram feitas. Um deles termina com \"o sistema envia um fax ao solicitante\".{/i}"
    if energia_cansaco():
        "{i}Você para no décimo passo de um caso de uso e esfrega os olhos. Pula para o fim e volta depois.{/i}"
    "{i}O UC01 de segunda é curto e tem as exceções que importam: SGC fora do ar, chamado de outra pessoa.{/i}"
    "{i}A história do [NOME_CO_SOLICITANTE] cabe num cartão. O caso de uso mostra o caminho passo a passo, com os desvios.{/i}"
    "{i}Você anota no notebook quando usar cada um, e que os dois podem conviver.{/i}"
    return
