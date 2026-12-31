# s08.rpy
# Tempo livre da rota Corporativo, semana 8 (sexta, 18h às 21h), entre o
# ponto de parada da semana 7 e a co_18. A janela começa às 23h30.
# Roteiro: docs/design/intermissoes-corporativo.md, seção 2.9.
# Sem registro extra nesta semana. Refeitório e sala de servidores fechados.
# O motor (logic/intermissao.rpy) põe o fundo (a baia na luz da hora), cobra tempo
# e energia e aplica a recompensa depois do label; aqui ficam só as falas.
# Ninguém discute o que fazer se o critério de parada estourar: isso é a
# decisão da co_18.

label im_corporativo_abertura_8:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    "{i}Esta semana foi de conferir e reconferir o roteiro.{/i}"
    "{i}Sexta, seis da tarde. O andar esvazia, as luzes do corredor vão apagando, e a baia do Compasso continua acesa.{/i}"
    "{i}Até as nove, o tempo é seu. A equipe se reúne às onze e meia. A janela abre à meia-noite.{/i}"
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Senta um pouco. Ainda dá para descansar antes da janela."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "Come alguma coisa enquanto dá tempo. Às onze e meia a gente se encontra aqui."
        hide co_mentora
        with dissolve
    return

# ---------------- Baia do Compasso ----------------

label im_corporativo_s8_conversar_co_dev:
    $ corp_plano("compasso_escritorio_telas")
    with corte_de_plano
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    with dissolve
    $ corp_foco(0.52, 1.14)
    "{i}[NOME_CO_DEV] tem o celular numa mão e o script da carga aberto na outra tela.{/i}"
    co_dev "Isso, duas grandes, meia calabresa, meia marguerita. E uma de frango com catupiry pro [NOME_CO_LEGADO], que finge que não gosta."
    co_dev "Chega às onze, e à meia-noite já tá fria. A [NOME_CO_QUALIDADE] diz que é tradição de sala de guerra."
    $ corp_foco(0.30, 1.14, t=3.2, desfoque=0)
    "{i}Ele desliga e volta ao script da carga. O cursor está parado no meio de uma linha.{/i}"
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)
    co_dev "É a quinta vez, eu sei. Toda vez eu acho uma vírgula que podia ficar em outro lugar, e não mudo nada."
    $ corp_foco("co_dev", 1.18, t=2.0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_dev "O ensaio passou, a reversão foi testada, o roteiro tá impresso. Não falta nada, né?" id im_corporativo_s8_conversar_co_dev_16a67a13
        "Não falta nada.":
            co_dev "Fala de novo? Não, tá bom. Uma vez serve."
        "Falta a pizza.":
            co_dev "Falta a pizza! Isso eu consigo resolver."
    co_dev "Bora... Bora! Falei duas vezes pra ver se eu acredito."
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    if energia_cansaco():
        co_dev "Você tá com cara de quem precisa de um cochilo antes. Tem um sofá na sala ao lado, e eu te acordo quando a pizza chegar."
    else:
        co_dev "Fica aí um pouco? Com alguém do lado eu paro de procurar defeito onde não tem."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s8_conversar_co_qualidade:
    show co_qualidade neutral at corp_pos(700, 0.66)
    with dissolve
    $ corp_foco(0.38, 1.12)
    "{i}A impressora do andar trabalha sem parar. [NOME_CO_QUALIDADE] tira as folhas ainda quentes e grampeia cada cópia com um estalo.{/i}"
    co_qualidade "Separei uma cópia do roteiro para cada pessoa. A sua está aqui, com o seu nome em cima."
    co_qualidade "Lê comigo o critério de parada da carga, em voz alta, do jeito que está na RFC."
    "{i}Você lê em voz alta: \"Critério de parada do passo quatro: zero registro corrompido.\"{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        "E se não der zero?":
            co_qualidade "Guarda essa pergunta para a hora em que a gente precisar dela. Se não precisar, melhor ainda."
        "Zero, em duzentas mil?":
            co_qualidade "Zero. Foi o que o CAB aprovou, e foi o que eu assinei."
    $ corp_foco("co_qualidade", 1.20, t=2.4, desfoque=4.0)
    co_qualidade "Hoje à noite ninguém inventa nada. A gente segue o roteiro como está escrito e registra cada passo assim que terminar."
    show co_qualidade thinking at corp_pos(700, 0.66)
    co_qualidade "Agora me ajuda a grampear o resto. São cinco cópias. Aliás, seis, com a da [NOME_CO_SUPERVISORA], que vai acompanhar por telefone."
    "{i}Vocês grampeiam as seis cópias sem conversar.{/i}"
    if energia_cansaco():
        show co_qualidade neutral at corp_pos(700, 0.66)
        co_qualidade "E hoje você só lê o roteiro, não digita. Com esse sono, você confere e deixa outra pessoa executar."
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return

# ---------------- Central de atendimento ----------------

label im_corporativo_s8_observar_central:
    "{i}O terceiro andar já trocou de turno. Metade das luzes está apagada. O turno da noite tem doze pessoas e um painel de fila que quase ninguém olha.{/i}"
    "{i}Você senta numa baia vazia e observa uma hora de atendimento: VPN de quem trabalha de casa, uma impressora, duas senhas.{/i}"
    "{i}Na baia da janela, um atendente pergunta baixinho para a colega: \"Esse Compasso começa hoje mesmo?\"{/i}"
    "{i}Ninguém aqui viu os modelos de descrição. O treinamento da noite ia ser por vídeo, na sexta passada, mas a VPN caiu duas vezes e não deu para remarcar.{/i}"
    "{i}Um supervisor da noite, de colete e caneca térmica, para do seu lado.{/i}"
    "Supervisor da noite" "Você é da equipe do Compasso, né?"
    menu (tipo="conversa"):
        "Supervisor da noite" "E esse Compasso muda o quê pra gente?" id im_corporativo_s8_observar_central_f53c0f30
        "Para resolver, ele pede uma descrição. Tem modelo pronto.":
            "Supervisor da noite" "Gasto uns segundos pra fechar, mas aí o pessoal lê a solução sem ligar, né?"
        "Quem abriu o chamado acompanha tudo sem ligar para cá.":
            "Supervisor da noite" "Então vai tocar menos telefone. E a gente escreve a solução naqueles modelos, né?"
    "Supervisor da noite" "Só que ninguém aqui viu os tais modelos de descrição. E às quatro da manhã quem cai na tela nova é a gente."
    "{i}Ele está cansado de ser o último a saber.{/i}"
    "Supervisor da noite" "Segunda, quando vocês sentarem com a [NOME_CO_SUPERVISORA], fala da noite. A gente também atende."
    "{i}Você anota, sem nome: \"Turno da noite sem treinamento: sessão cancelada pela VPN. Pedem um treino curto, no horário deles.\"{/i}"
    "{i}Quando você levanta, ele já está mostrando a uma atendente onde fica o botão de modelo, na tela de homologação.{/i}"
    return

# ---------------- Café do térreo ----------------

label im_corporativo_s8_conversar_co_mentora:
    show co_mentora neutral at corp_pos(1010, 0.58)
    with dissolve
    $ corp_foco(0.52, 1.12)
    "{i}O café do térreo está quase fechando. [NOME_CO_MENTORA] pede dois sanduíches e empurra um para você antes de qualquer pergunta.{/i}"
    co_mentora "Come agora, que às duas da manhã ninguém pensa direito com fome."
    $ cam25_sai(1.6)
    co_mentora "E se der, cochila uma hora no sofá da sala de reunião. Mas põe alarme no celular."
    show co_mentora thinking at corp_pos(1010, 0.58)
    co_mentora "Tem uma coisa que eu levei anos para entender."
    co_mentora "Pode ter alguém lá digitando rapidinho, mas sabe quem mais me ajuda na hora da mudança? Quem senta do meu lado e lê o roteiro com calma."
    $ corp_foco("co_mentora", 1.18, t=1.8)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_mentora "Então, se alguém pular uma linha hoje, eu quero que você fale: espera, o passo é este." id im_corporativo_s8_conversar_co_mentora_a6223a4d
        "Mesmo se for o [NOME_CO_LEGADO]?":
            co_mentora "Principalmente. Ele sabe tudo de cor, e é aí que se pula linha."
        "Falo. Nem que eu precise gritar.":
            co_mentora "Não precisa gritar. Levanta a folha, que todo mundo para."
    show co_mentora neutral at corp_pos(1010, 0.58)
    if energia_cansaco():
        co_mentora "Ainda mais hoje. Com a semana que você teve, ler com calma já é muita coisa."
    else:
        co_mentora "Agora termina o sanduíche. O resto fica para as onze e meia."
    hide co_mentora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s8_descansar_cafe:
    "{i}O café do térreo está fechando. O atendente vira as banquetas, mas deixa a sua no chão.{/i}"
    "{i}Pela porta giratória, você vê o pessoal de paletó saindo do trabalho e entrando no bar da esquina.{/i}"
    if energia_cansaco():
        "{i}Você encosta a cabeça na parede e cochila de verdade. Quando abre os olhos, tem um pão de queijo embrulhado ao lado da xícara.{/i}"
    else:
        "{i}Você toma um descafeinado, porque a noite vai ser longa, e deixa a cabeça vazia até o fim da xícara.{/i}"
    return

# ---------------- Sala do arquivo ----------------

label im_corporativo_s8_conversar_co_legado:
    show co_legado neutral at corp_pos(560, 0.62)
    with dissolve
    $ corp_foco(0.34, 1.14)
    "{i}[NOME_CO_LEGADO] está no arquivo com um casaco no encosto da cadeira. Trouxe de casa: diz que a sala de servidores à noite é o lugar mais frio do Rio.{/i}"
    co_legado "É a última janela antes de março. Já fiz mais de cem, e dessa eu quero lembrar direito."
    if mentoria_conq_corporativo:
        "{i}Ele aponta a estante. Preso com fita crepe entre dois fichários de 2009, está o mapa dos causos que vocês imprimiram. Embaixo, a assinatura dele.{/i}"
        co_legado "Pus aqui porque é onde o próximo curioso vai procurar primeiro. Quem acabou de chegar ainda não sabe o que procurar no wiki."
        co_legado "Agora cada causo tem uma segunda pessoa. Se amanhã eu não estiver aqui e precisarem saber alguma coisa do SGC, já sabem para quem ligar."
    elif mentoria_feitos() > 0:
        co_legado "Os nossos causos ainda estão pela metade, mas até março dá tempo."
        co_legado "Eu trago o café, você traz o caderno."
    else:
        co_legado "Tenho uma pilha de causo que ninguém pediu ainda. Até março dá tempo, se você quiser ouvir."
    show co_legado thinking at corp_pos(560, 0.62)
    $ corp_foco(0.70, 1.14, t=3.2, desfoque=0)
    co_legado "Hoje a Tia Neide fica de plantão comigo. Ela não sabe que é a última vez."
    $ corp_foco("co_legado", 1.18, t=2.0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Na próxima eu já não tenho crachá. Vou acompanhar de casa, de pijama." id im_corporativo_s8_conversar_co_legado_929ed2a5
        "Alguém te conta como foi.":
            co_legado "Com hora e com nome, por favor. Resumo eu não aceito."
        "Com o telefone do lado, aposto.":
            co_legado "Desligado. Está bem, no silencioso."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return

# ---------------- Parque do Aterro ----------------

label im_corporativo_s8_descansar_aterro:
    $ mar_aterro()
    if time_period() == "noite":
        "{i}Quinze minutos a pé até o Aterro. À noite, os postes acendem o caminho de pedras, e a baía vira um espelho escuro com as luzes de Niterói do outro lado.{/i}"
    else:
        "{i}Quinze minutos a pé até o Aterro. O sol está quase atrás dos prédios, e a luz baixa chega até Niterói, do outro lado da baía.{/i}"
    if energia_cansaco():
        "{i}Você senta num banco perto da água e fecha os olhos. O barulho das ondas pequenas faz o que o café não conseguiu.{/i}"
    else:
        "{i}Você anda até o fim do calçadão e volta, sem pressa. A torre de vidro aparece acesa lá atrás, um andar só: o seu.{/i}"
    return
