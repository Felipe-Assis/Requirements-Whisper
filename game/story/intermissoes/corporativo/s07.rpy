# s07.rpy
# Tempo livre da rota Corporativo, semana 7 (quinta, 14h às 17h), chamado no
# fim da co_17, depois do CAB aprovado. Amanhã à noite é a janela.
# Roteiro: docs/design/intermissoes-corporativo.md, seção 2.8.
# O motor (logic/intermissao.rpy) põe o fundo, cobra tempo e energia e dá a
# recompensa (inclusive a pista co_p_parada do "ajudar" e o extra
# co_extra_parada do "estudar") depois do label; aqui ficam só as falas.
# As falas não respondem à decisão da janela (co_18): só mostram os tempos.
# A mentoria com o Jorge fica em mentoria.rpy. Descansar tem label por semana.

label im_corporativo_abertura_7:
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    "{i}Quinta, duas da tarde. A RFC aprovada está presa no quadro da baia, com um visto vermelho no canto.{/i}"
    "{i}Tem novidade no mapa: a sala de servidores, no subsolo, abriu para os ensaios. A [NOME_CO_QUALIDADE] desceu para lá depois do almoço.{/i}"
    if energia_exaustao():
        show co_mentora serious at corp_pos(660, 0.68)
        with dissolve
        co_mentora "O CAB já aprovou. Pode sentar, que hoje ninguém vai te cobrar mais nada."
        hide co_mentora
        with dissolve
    elif energia_cansaco():
        show co_mentora neutral at corp_pos(660, 0.68)
        with dissolve
        co_mentora "A aprovação já está no quadro. O tempo hoje é curto, e eu gastaria um pedaço dele descansando."
        hide co_mentora
        with dissolve
    return

# ---------------- Baia do Compasso ----------------

label im_corporativo_s7_conversar_co_dev:
    $ corp_plano("compasso_escritorio_telas")
    with corte_de_plano
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    with dissolve
    $ corp_foco(0.52, 1.16)
    "{i}[NOME_CO_DEV] tem dois gráficos abertos e o fone no pescoço.{/i}"
    co_dev "O teste de carga rodou de madrugada, com mil e quinhentos usuários, igual ao pico das nove."
    co_dev "Deu 2,4 segundos no percentil 95. Passou com folga."
    $ corp_foco(0.30, 1.16, t=3.2, desfoque=0)
    "{i}Ele rola a tela até o script da carga do histórico e fica olhando.{/i}"
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    co_dev "Já esse aqui é meu. São duzentas mil descrições, e se der ruim no sábado, é o meu nome que tá no histórico do arquivo."
    $ corp_foco("co_dev", 1.20, t=2.0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_dev "Passou no teste, e mesmo assim eu sonhei com acento quebrado!" id im_corporativo_s7_conversar_co_dev_ceed6f62
        "Que acento?":
            co_dev "Um til. Enorme. Correndo atrás de mim."
        "E no sonho dava para voltar?":
            co_dev "Dava, só que o script de volta também tinha acento."
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    if co_senha_relato == "historia":
        co_dev "Pelo menos a senha de 2012 já virou história. E o [NOME_CO_LEGADO] contando foi melhor que qualquer log."
    elif co_senha_relato == "grupo":
        co_dev "E depois da senha de 2012 eu leio cada linha do repositório com lupa. Ainda bem que a [NOME_CO_QUALIDADE] segurou aquele post a tempo!"
    else:
        co_dev "Pelo menos a gente trocou a senha de 2012, e a nova já tá no cofre. É um pesadelo a menos."
    if energia_cansaco():
        co_dev "Você também tá com cara de quem sonhou com script. Bora nós dois dormir cedo hoje?"
    else:
        co_dev "À noite eu vou rodar mais uma vez. Nem precisa, mas aí eu durmo melhor."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

# ---------------- Central de atendimento ----------------

label im_corporativo_s7_conversar_co_supervisora:
    show co_supervisora neutral at corp_pos(840, 0.60)
    with dissolve
    $ corp_foco(0.44, 1.12)
    "{i}[NOME_CO_SUPERVISORA] está de pé ao lado do painel de filas, com uma planilha impressa cheia de setas.{/i}"
    co_supervisora "O treinamento é amanhã, quinze minutos por turno, do jeito que a [NOME_CO_QUALIDADE] registrou."
    co_supervisora "O da manhã eu faço às oito, antes do pico, e o da tarde às duas, quando a fila dá uma respirada."
    co_supervisora "Esses dois eu garanto. A minha dor de cabeça é a noite."
    "{i}Ela aponta a última linha da planilha. Turno da noite: em branco.{/i}"
    show co_supervisora thinking at corp_pos(840, 0.60)
    $ corp_foco("co_supervisora", 1.20, t=2.4, desfoque=4.0)
    co_supervisora "São doze atendentes que entram às seis, e às seis eu tô presa no trânsito da Presidente Vargas."
    co_supervisora "Se eles pegarem o Compasso sem nunca ter visto, vai ser uma confusão."
    $ cam25_sai()
    menu (tipo="conversa"):
        co_supervisora "Amanhã eu vou tentar uma sessão por vídeo, às seis e meia. Isso se a VPN deixar." id im_corporativo_s7_conversar_co_supervisora_8bf7c264
        "E se a VPN cair?":
            co_supervisora "Aí a noite fica sem treino, e eu falo disso na reunião de segunda. Pode anotar."
        "Quer ajuda para montar a sessão?":
            co_supervisora "Montada ela tá. Eu preciso é da VPN. Se a noite ficar sem treino, eu falo disso na segunda."
    if energia_cansaco():
        co_supervisora "E você, vai pra casa cedo hoje. Já cansei de ver gente com sono apertar a tecla errada aqui na central. Na TI também acontece, né?"
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s7_observar_central:
    "{i}Meio da tarde na central. A fila está baixa, e metade das cadeiras gira para o lado da janela na pausa.{/i}"
    "{i}Neusa não gira. Ela abriu a homologação do Compasso numa aba e treina sozinha, chamado por chamado.{/i}"
    "{i}Você puxa uma cadeira ao lado da Neusa e acompanha em silêncio.{/i}"
    $ corp_plano("central_atendimento_baia")
    show co_neusa baia at corp_tela zorder 41
    with corte_de_plano
    "Neusa" "Não é pro treinamento de amanhã, não. É pra eu não passar vergonha na frente do Paulo!"
    "{i}Ela escolhe o modelo de Reset de senha, troca duas palavras e resolve. Depois o de VPN. Depois o de notebook.{/i}"
    "Neusa" "Esses três tão lindos! Dá vinte segundos cada, no máximo."
    "{i}Ela abre a fila real em outra aba e conta os chamados de hoje com a ponta da caneta.{/i}"
    menu (tipo="conversa"):
        "Neusa" "Senha, VPN, notebook... E a impressora? É metade da minha fila de sexta!" id im_corporativo_s7_observar_central_0f2782fb
        "Não tem mesmo. O que você escreve hoje?":
            "Neusa" "Sexta à tarde eu escrevo 'impressora reiniciada' umas vinte vezes. Com o modelo, era um clique e duas palavras."
        "Não tem mesmo. Por que tanta na sexta?":
            "Neusa" "Sexta de tarde todo mundo quer imprimir relatório. Aí a do quarto andar trava e a do sexto come papel."
    "{i}Você anota no caderno, sem nome: \"Modelo de descrição para impressora. Pedido da central. Pico na sexta à tarde.\"{/i}"
    "Neusa" "E tem acesso a sistema de campo. Esse o pessoal do [NOME_CO_SOLICITANTE] pede toda segunda de manhã."
    "{i}Mais uma linha no caderno. Ela espia e aprova com a cabeça.{/i}"
    show co_supervisora neutral at corp_chega(1070, 0.58) behind co_neusa
    with dissolve
    $ corp_foco(0.56, 1.10)
    co_supervisora "Neusa, você tá na pausa."
    "Neusa" "Tô na pausa treinando, chefe. É diferente!"
    co_supervisora "E você, que anotou tudo, leva essa lista pra reunião de segunda, do jeito que ela falou, sem enfeite."
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    "{i}A pausa acaba. Neusa fecha a homologação e atende a próxima ligação.{/i}"
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

# ---------------- Café do térreo ----------------

label im_corporativo_s7_conversar_co_mentora:
    show co_mentora neutral at corp_pos(1120, 0.55)
    with dissolve
    $ corp_foco(0.57, 1.14)
    "{i}[NOME_CO_MENTORA] está no balcão do café com um pão de queijo e o tablet fechado.{/i}"
    co_mentora "O CAB aprovou! Senta aqui, que hoje eu me dou dez minutos de comemoração."
    $ cam25_sai(1.6)
    co_mentora "Já te contei da minha primeira janela? Foi em 2011, para trocar a versão do banco do SGC."
    co_mentora "A gente começou à meia-noite, e às três deu erro. Só que ninguém tinha combinado a hora de parar."
    show co_mentora thinking at corp_pos(1120, 0.55)
    menu (tipo="conversa"):
        co_mentora "Então ninguém parou, todo mundo foi tentando. Às sete da manhã a central chegou, e a gente ainda estava lá!" id im_corporativo_s7_conversar_co_mentora_0719f4f6
        "E o plano de volta?":
            co_mentora "Plano de volta não tinha. Tinha café e fé. Não recomendo."
        "Quem mandou continuar?":
            co_mentora "Ninguém. Nem plano de volta a gente tinha. Cada um achou que era o outro que mandava."
    co_mentora "No fim deu certo, mas ninguém lembra direito como. Isso me incomoda até hoje."
    $ corp_foco("co_mentora", 1.20, t=1.8)
    co_mentora "Por isso eu sou chata com roteiro, e a [NOME_CO_QUALIDADE] é chata com registro."
    show co_mentora neutral at corp_pos(1120, 0.55)
    if energia_cansaco():
        co_mentora "E você está com cara de quem não dormiu a semana inteira. Hoje vai cedo para casa, porque na sexta da janela eu quero você aqui com o sono em dia."
    else:
        co_mentora "Na sexta da janela, chega com o sono em dia, por favor."
    hide co_mentora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s7_descansar_cafe:
    "{i}Quinta à tarde, o café do térreo está quase vazio. Você pega um coado e senta na banqueta perto da porta giratória.{/i}"
    "{i}Lá fora, o Centro passa apressado.{/i}"
    if energia_cansaco():
        "{i}Você fecha os olhos por um instante e quase escorrega da banqueta. Você firma um pé no chão, o outro na barra de metal. Agora sim.{/i}"
    else:
        "{i}Você termina o café devagar e, pela primeira vez na semana, não pensa no sábado.{/i}"
    return

# ---------------- Refeitório ----------------

label im_corporativo_s7_conversar_co_solicitante:
    show co_solicitante neutral at corp_pos(760, 0.58)
    with dissolve
    $ corp_foco(0.42, 1.12)
    if co_negociacao_opcao == "investigar_agora":
        "{i}[NOME_CO_SOLICITANTE] está no refeitório com a botina ainda suja de barro e um café de máquina. Veio para a conversa do piloto da equipe dele.{/i}"
        co_solicitante "Fala! Acabei de sair da reunião do piloto. Meus técnicos vão ser os primeiros a usar o Compasso no sábado!"
        co_solicitante "Já avisei o pessoal: achou problema, abre chamado, nada de me ligar."
    else:
        "{i}[NOME_CO_SOLICITANTE] está no refeitório de camisa social e botina, uma combinação que só ele usa. Veio a uma reunião na diretoria.{/i}"
        co_solicitante "Fala! Tava numa reunião na diretoria. Me chamaram pra contar o caso do Wellington de novo."
        co_solicitante "Agora todo diretor sabe o nome dele."
    co_solicitante "E o notebook do Wellington ainda falha de vez em quando. Ontem perdeu a VPN duas vezes."
    co_solicitante "O chamado tá lá, Resolvido, com a solução escrita. Só que o notebook não leu a solução!"
    show co_solicitante thinking at corp_pos(760, 0.58)
    co_solicitante "Com esse notebook eu já nem sei mais. Se acontecer de novo, eu quero poder reabrir o chamado."
    $ corp_foco(0.70, 1.12, t=3.2, desfoque=0)
    show co_solicitante neutral at corp_pos(760, 0.58)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_solicitante "Com o Compasso dá, né? Eu escrevo o motivo e reabro, sem ligar pra ninguém." id im_corporativo_s7_conversar_co_solicitante_43f64be2
        "Dá. E a solução anterior fica no histórico.":
            co_solicitante "Fica? Vou caprichar no motivo, então."
        "Dá. Mas pode ligar, se quiser conversar.":
            co_solicitante "Ih, não fala isso que eu ligo!"
    $ corp_foco("co_solicitante", 1.16, t=2.0)
    co_solicitante "Então pode deixar. Se ele aprontar, eu testo isso na rua mesmo. Valeu!"
    call jogos_papo_edson from _jogos_papo_edson
    hide co_solicitante
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s7_descansar_refeitorio:
    "{i}Depois das duas, o refeitório esvazia.{/i}"
    "{i}Você pega um chá de máquina e escolhe a mesa mais longe do balcão.{/i}"
    if energia_cansaco():
        "{i}Você fecha os olhos por dez minutos. Quando abre, alguém já limpou a mesa em volta dos seus braços.{/i}"
    else:
        "{i}Você não abre o notebook. Um barco atravessa a baía devagar, e você acompanha até ele sumir atrás do morro.{/i}"
    return

# ---------------- Sala do arquivo ----------------

label im_corporativo_s7_conversar_co_legado:
    scene bg sala_arquivo_mesa
    with corte_de_plano
    show co_legado neutral at corp_pos(800, 0.62)
    with dissolve
    $ corp_foco(0.42, 1.16)
    "{i}[NOME_CO_LEGADO] está na mesa do arquivo, cercado de fichários, com a caneca de 2008 longe dos papéis.{/i}"
    if co_senha_relato == "historia":
        co_legado "Senta aqui. Antes de mais nada, obrigado por me perguntar antes de registrar."
        co_legado "Fui eu que deixei aquela senha no arquivo. Era para ficar 'só até segunda', e a segunda durou doze anos."
        co_legado "Como você perguntou, eu pude contar o porquê: integração com o RH, entrega numa sexta, pressa."
    else:
        co_legado "Senta aqui. Tenho uma confissão a fazer sobre a senha de 2012."
        co_legado "Fui eu que deixei ali. Era 'só até segunda', e a segunda durou doze anos."
        co_legado "Era a integração com o RH, entrega numa sexta, todo mundo com pressa. A desculpa de sempre."
        co_legado "Li o registro da [NOME_CO_QUALIDADE]. Está lá o que aconteceu, desde quando e o que foi feito. Nome, nenhum."
        co_legado "Gostei. Se tivesse o meu nome, eu ia querer me defender. Como não tinha, eu fui ajudar."
    show co_legado thinking at corp_pos(800, 0.62)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Aqui no Grupo Vértice, quando me falam que uma coisa é provisória, eu já pergunto se é por três dias ou por dezesseis anos." id im_corporativo_s7_conversar_co_legado_be6b8135
        "Em doze anos, ninguém percebeu?":
            co_legado "Eu percebi, umas três vezes. Sempre numa sexta."
        "O que mais aqui é provisório?":
            co_legado "A fita daquela prateleira. É de 2011, e eu confio mais nela do que no parafuso."
    co_legado "Agora a senha fica no cofre. A Tia Neide nunca teve cofre. Tinha um post-it."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s7_estudar_arquivo:
    "{i}Na sala do arquivo, você abre o roteiro aprovado no CAB. Seis passos, cada um com dono e horário.{/i}"
    "{i}Ao lado de cada passo, você escreve duas perguntas: o que faria voltar? E quem decide?{/i}"
    "{i}Passo um, backup verificado. Volta se a restauração de teste não bater. Quem decide: [NOME_CO_LEGADO].{/i}"
    "{i}Passos dois e três, Compasso desligado, camada e regra. Volta se a leitura em produção falhar. Quem decide: [NOME_CO_DEV], com a [NOME_CO_QUALIDADE].{/i}"
    "{i}Passo quatro, carga do histórico. A RFC já diz: zero registro corrompido. Quem decide: a [NOME_CO_QUALIDADE], dona do roteiro.{/i}"
    "{i}Passos cinco e seis, testes de fumaça e liberação. Volta se um teste de fumaça falhar. Quem decide: a [NOME_CO_MENTORA].{/i}"
    "{i}Duas coisas o roteiro ainda não diz em minutos: até que horas dá para tentar e quanto tempo leva cada volta.{/i}"
    "{i}Você marca as duas com um ponto de interrogação.{/i}"
    return

# ---------------- Sala de servidores ----------------

label im_corporativo_s7_conversar_co_qualidade:
    show co_qualidade neutral at corp_pos(700, 0.50)
    with dissolve
    $ corp_foco(0.38, 1.18)
    "{i}Na sala de servidores, o ar é frio e o zumbido não para. [NOME_CO_QUALIDADE] está numa mesa dobrável, com o notebook aberto no agendamento do backup.{/i}"
    co_qualidade "Oi. Estou só conferindo."
    "{i}Na tela, o agendamento tem três marcas de visto. As três de hoje.{/i}"
    co_qualidade "Está bem, é a terceira vez. Mas a terceira é a que conta."
    $ corp_foco("co_qualidade", 1.22, t=2.4, desfoque=4.0)
    show co_qualidade thinking at corp_pos(700, 0.50)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_qualidade "O backup roda às dez da noite de sexta. À meia-noite a gente confere a cópia, antes de qualquer outra coisa." id im_corporativo_s7_conversar_co_qualidade_da22f970
        "Você mandou todo mundo descansar.":
            co_qualidade "Mandei vocês. Eu não estava na lista."
        "Vamos conferir a quarta?":
            co_qualidade "Não. Com quatro já é mania."
    co_qualidade "Daqui a pouco eu subo, prometo. Está registrado, e você é testemunha."
    "{i}No canto, o rack bege da Tia Neide pisca devagar, como se também estivesse conferindo.{/i}"
    if energia_cansaco():
        show co_qualidade neutral at corp_pos(700, 0.50)
        co_qualidade "E você nem pensa em ficar aqui comigo. Com essa cara, quem precisa de backup é você."
    call jogos_papo_ingrid from _jogos_papo_ingrid
    hide co_qualidade
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s7_ajudar_co_qualidade:
    scene bg sala_servidores_neide
    with corte_de_plano
    show co_qualidade neutral at corp_pos(700, 0.62)
    with dissolve
    $ corp_foco(0.38, 1.10)
    "{i}[NOME_CO_QUALIDADE] puxa uma segunda cadeira para a mesa dobrável e vira o notebook para você.{/i}"
    co_qualidade "Quer me ajudar no último ensaio? É o da volta."
    # O mesmo tempo que o ensaio da semana 5 mediu para a reversão escolhida.
    $ renpy.dynamic(co_volta_min=__("quatro") if co_ensaio_reversao == "marca" else __("seis"))
    co_qualidade "Duas semanas atrás a gente ensaiou voltar só a carga. A janela inteira ninguém ensaiou, e eu não confio em plano que só foi lido."
    co_qualidade "Esta é uma cópia de produção, aqui no subsolo. Já está como estaria às duas da manhã de sábado, com os quatro primeiros passos aplicados."
    co_qualidade "São duas voltas possíveis. Eu executo e você cronometra."
    "{i}Ela entrega o celular com o cronômetro aberto. No notebook, o roteiro da janela, passo a passo.{/i}"
    co_qualidade "A primeira é desfazer a janela inteira: restaurar tudo pelo backup, como se nada tivesse acontecido. Pode soltar."
    $ cam25_sai(1.6)
    "{i}A barra de restauração anda devagar. [NOME_CO_QUALIDADE] lê cada mensagem do log e marca um visto no papel.{/i}"
    "{i}Vinte minutos. Ela levanta para pegar água. Trinta. Você confere se o cronômetro não travou.{/i}"
    "{i}Quarenta minutos. O banco volta inteiro, e a consulta de teste responde.{/i}"
    show co_qualidade thinking at corp_pos(700, 0.62)
    menu (tipo="conversa"):
        "Quarenta minutos. É muito.":
            co_qualidade "É. Numa janela de quatro horas, lá se vai um sexto da noite."
        "Quarenta minutos. Achei que ia demorar mais.":
            co_qualidade "Às três da manhã vai parecer mais. É um sexto da janela."
    co_qualidade "A segunda é só a carga do histórico, com o script de reversão do passo quatro, que o [NOME_CO_LEGADO] escreveu para o ensaio."
    co_qualidade "Antes eu ponho de volta na cópia a publicação, a camada e a regra. Aí rodo a carga de novo, para ter o que desfazer."
    "{i}A carga roda. Depois, o script de reversão. Você aperta o cronômetro.{/i}"
    "{i}A tabela de histórico volta ao estado de antes. O resto continua no lugar: a camada, a regra, a tela de consulta.{/i}"
    "{i}[co_volta_min!c] minutos.{/i}"
    co_qualidade "[co_volta_min!c], e sem tocar em mais nada."
    show co_qualidade neutral at corp_pos(700, 0.62)
    co_qualidade "Então são quarenta para voltar tudo e [co_volta_min] para voltar um passo."
    "{i}Ela escreve os dois tempos à caneta, na margem do roteiro impresso.{/i}"
    co_qualidade "Confere a minha anotação, por favor."
    "{i}Você compara com o cronômetro: quarenta minutos para a restauração completa, [co_volta_min] para a reversão da carga. Bate.{/i}"
    $ corp_foco("co_qualidade", 1.16, t=1.8)
    co_qualidade "Bateu! Então está registrado."
    if energia_cansaco():
        co_qualidade "E agora você sobe e vai para casa. Eu também preciso descansar, mas você vai primeiro."
    else:
        co_qualidade "Obrigada. Sozinha, eu ia executar e cronometrar ao mesmo tempo, e ia acabar errando um dos dois."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

# ---------------- Parque do Aterro ----------------

label im_corporativo_s7_descansar_aterro:
    $ mar_aterro()
    "{i}Quinze minutos a pé e a torre fica para trás. Quinta à tarde, o Aterro tem pouca gente: um grupo de idosos na ginástica, um cachorro correndo atrás de pombo.{/i}"
    if energia_cansaco():
        "{i}Você senta na grama, na sombra de uma árvore de copa larga, e fecha os olhos. O vento da baía faz o que o café não conseguiu.{/i}"
    else:
        "{i}Você anda pelo calçadão até a água e fica olhando o Pão de Açúcar.{/i}"
    return
