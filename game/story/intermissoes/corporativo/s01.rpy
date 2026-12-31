# s01.rpy
# Tempo livre da rota Corporativo, semana 1 (sexta, 15h às 17h, tutorial).
# Fonte: docs/design/intermissoes-corporativo.md, seções 2.1 e 2.2.
# O motor (logic/intermissao.rpy) chama estes labels por convenção de nome e
# aplica sozinho tempo, energia, amizade, pista e registro extra: aqui só há
# fala. Descansar tem label por semana (im_corporativo_s1_descansar_*) para
# não colidir com o label geral im_corporativo_descansar_<local>.

label im_corporativo_abertura_1:
    # Tutorial (guia: Valéria). Mostra o fundo do local de partida.
    $ im_mostrar_local({"poi": im_local})
    with dissolve
    show co_mentora neutral at corp_pos(660, 0.68)
    with dissolve
    co_mentora "Sexta à tarde a torre fica mais calma. Até as cinco, o tempo é seu."
    co_mentora "Vamos por partes. No mapa você vê quem está em cada lugar, o que dá para fazer lá e quanto tempo leva."
    show co_mentora thinking at corp_pos(660, 0.68)
    co_mentora "Não vai caber tudo, então você escolhe o que fica de fora."
    co_mentora "No mapa, a energia aparece ao lado do relógio. Quando você ajuda alguém ou estuda, ela diminui. Se descansar um pouco, você recupera."
    show co_mentora neutral at corp_pos(660, 0.68)
    co_mentora "E se você parar para ver alguém usando o sistema no dia a dia, pode sair de lá com uma pista. Ela vai servir numa conversa mais para a frente."
    co_mentora "Nada disso é obrigatório. O que você precisar aprender para o projeto a gente vê trabalhando."
    co_mentora "Eu vou descer para o café do térreo. Se quiser companhia, já sabe onde me achar."
    hide co_mentora
    with dissolve
    return


# -------------------------------
# Baia do Compasso
# -------------------------------
label im_corporativo_s1_conversar_co_dev:
    $ corp_plano("compasso_escritorio_janela")
    with corte_de_plano
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    with dissolve
    $ corp_foco(0.62, 1.14)
    "{i}[NOME_CO_DEV] está de fone, com três abas abertas sobre inteligência artificial para prever pico de chamados. O notebook prateado tem mais adesivo do que tampa.{/i}"
    co_dev "Bora, senta aí! Se o [NOME_CO_LEGADO] perguntar, eu tava lendo documentação do Oracle."
    co_dev "Olha esse aqui: é um modelo que tenta adivinhar a fila da central de manhã. Ia ser lindo! Inútil, provavelmente, mas lindo."
    "{i}Ele mostra os adesivos um por um: um foguete, um pato de borracha e um \"funciona na minha máquina\" meio descascado.{/i}"
    co_dev "O pato é pra eu explicar o código em voz alta. Às vezes ele acha o bug antes de mim."
    show co_dev mesa_thinking at corp_mesa(1215, 225, 0.33)
    $ corp_foco(0.30, 1.14, t=3.2, desfoque=0)
    co_dev "Sinceridade? Num fim de semana bem dormido, eu reescrevia o SGC inteiro."
    co_dev "Tá, talvez dois. E o [NOME_CO_LEGADO] ia me olhar daquele jeito."
    show co_dev mesa_neutral at corp_mesa(1215, 225, 0.33)
    $ corp_foco("co_dev", 1.18, t=2.0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_dev "E aí, o que você achou da Tia Neide? Pode falar a verdade." id im_corporativo_s1_conversar_co_dev_ec5c9151
        "Barulhenta. E gelada.":
            co_dev "Barulhenta, gelada e segurando dezesseis anos de chamado! Eu tenho respeito. Um pouco de medo também, mas respeito."
        "Simpática. Dá vontade de dar bom-dia.":
            co_dev "Eu dou! Todo dia. Vai que ela cai justo no dia em que eu esqueço."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return

label im_corporativo_s1_ajudar_co_dev:
    $ corp_plano("compasso_escritorio_telas")
    with corte_de_plano
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    with dissolve
    $ corp_foco(0.52, 1.14)
    co_dev "Sua máquina nova chegou, né? Então bora montar o ambiente. A gente faz em pair: eu digito e você pergunta."
    "{i}Vocês puxam duas cadeiras para a mesa dele.{/i}"
    "{i}Ele abre duas pastas lado a lado. Uma se chama farol: arquivos novos, nomes claros e uma pasta de testes cheia.{/i}"
    co_dev "Esse é o Compasso, tudo com teste. Se alguém quebra alguma coisa, a tela fica vermelha antes do café esfriar."
    show co_dev mesa_thinking at corp_mesa(1010, 230, 0.44)
    "{i}A outra pasta se chama sgc-ponte. Tem arquivos com nomes como ajuste_final_2.sql e ajuste_final_2_agora_vai.sql.{/i}"
    co_dev "Já esse conversa com o SGC, e quem escreveu metade já saiu da empresa."
    "{i}Você lê os passos da instalação em voz alta, um por um, e pergunta o que cada um faz.{/i}"
    co_dev "Esse configura o acesso ao banco de teste, esse outro baixa as dependências, e esse..."
    "{i}No quinto passo, a instalação para com um erro vermelho. Falta uma variável de ambiente que não aparece em lugar nenhum da lista.{/i}"
    "{i}Você pergunta de onde ela vem.{/i}"
    $ corp_foco("co_dev", 1.22, t=2.4, desfoque=4.0)
    co_dev "Peraí. Ela vem... Ih, ela vem de um arquivo que eu criei na minha máquina em março e nunca anotei no wiki!"
    show co_dev mesa_serious at corp_mesa(1010, 230, 0.44)
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_dev "Então todo mundo que chegou depois de mim passou uma tarde travado aqui, e ninguém reclamou." id im_corporativo_s1_ajudar_co_dev_b5718758
        "Deixa que eu escrevo esse passo no wiki.":
            "{i}Você escreve, com um exemplo e o nome do arquivo.{/i}"
            co_dev "Ficou melhor que o meu! Eu ia pôr só \"cria o arquivo\"."
        "Escreve você. Eu testo seguindo só o texto.":
            "{i}Ele escreve. Você segue o texto sem perguntar nada, e a instalação passa.{/i}"
            co_dev "Passou! E eu fiquei quieto. Quase morri, mas fiquei."
    co_dev "Pronto, tá no wiki. Se não está registrado, não aconteceu, como diz a [NOME_CO_QUALIDADE]."
    "{i}Depois de uma última tentativa, o Compasso roda na sua máquina pela primeira vez. Na tela de consulta, só tem um chamado de exemplo.{/i}"
    co_dev "Valeu, sério! Agora eu não preciso explicar esse erro pra próxima pessoa que chegar."
    $ cam25_corta()
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    return


# -------------------------------
# Central de atendimento
# -------------------------------
label im_corporativo_s1_conversar_co_supervisora:
    show co_supervisora neutral at corp_pos(790, 0.62)
    with dissolve
    $ corp_foco(0.42, 1.12)
    "{i}Ao lado do painel de filas, uma mulher de headset no pescoço confere as barras na TV e anota alguma coisa num relatório impresso.{/i}"
    co_supervisora "Você é da equipe do Compasso? Sou a [NOME_CO_SUPERVISORA], supervisora da central. Pode falar, mas tem que ser rapidinho que eu preciso voltar pra fila."
    $ cam25_sai(1.6)
    co_supervisora "Me avisaram que vem gente da TI conversar comigo na quarta."
    show co_supervisora thinking at corp_pos(790, 0.62)
    co_supervisora "Meu tempo médio de atendimento tá em seis minutos e quarenta. Cada minuto a mais vira fila às nove da manhã."
    menu (tipo="conversa"):
        co_supervisora "Já veio muita gente aqui com a tela pronta, perguntando se a gente gostou." id im_corporativo_s1_conversar_co_supervisora_5234be75
        "Tela eu nem tenho. Só caderno.":
            co_supervisora "Caderno eu aceito. Traz caneta reserva, que eu falo rápido."
        "É melhor eu vir depois do pico?":
            co_supervisora "Depois das dez. Antes disso eu nem te enxergo."
    show co_supervisora neutral at corp_pos(790, 0.62)
    $ corp_foco("co_supervisora", 1.18, t=1.8)
    co_supervisora "Quarta a gente conversa direito. Traz pergunta, e a solução pronta você deixa em casa, hein?"
    "{i}Um atendente levanta a mão do outro lado da fileira. Ela já está andando antes de terminar a frase.{/i}"
    hide co_supervisora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s1_observar_central:
    show co_supervisora neutral at corp_pos(870, 0.58)
    with dissolve
    "{i}Você pede para ver como é o atendimento de perto. A supervisora da central olha o crachá provisório e pensa um segundo.{/i}"
    co_supervisora "Pode, mas senta do lado do Paulo e não toca em nada. Hoje ele tá na fila de cobrança."
    co_supervisora "E não quero nome de ninguém no seu caderno, nem o dele nem o de quem liga."
    hide co_supervisora
    with dissolve
    $ corp_plano("central_atendimento_baia")
    show co_paulo baia at corp_tela zorder 41
    with corte_de_plano
    $ cam25_foco(0.62, y=0.40, z=1.10, t=6.0)
    "{i}Paulo é jovem, fala rápido e tem um post-it amarelo colado na borda do monitor. Ele aponta uma cadeira com o queixo e já atende.{/i}"
    "{i}Primeira ligação: \"E o meu chamado da impressora? Abri na segunda.\"{/i}"
    "{i}Paulo abre o chamado. Depois o histórico. Depois a fila técnica. Depois o e-mail do grupo de suporte. Quatro abas para uma resposta.{/i}"
    "{i}\"Está com o grupo de infraestrutura, senhora. Assim que tiver novidade, eles avisam.\"{/i}"
    "{i}Ele desliga e faz um risquinho no post-it.{/i}"
    "{i}Segunda ligação, sete minutos depois. Um gerente: \"E o meu chamado do notebook novo?\"{/i}"
    "{i}As mesmas quatro abas. Desta vez, o chamado diz Resolvido, e o campo Solução está vazio.{/i}"
    "{i}Paulo hesita. \"Consta como resolvido, senhor. O senhor recebeu o equipamento?\" Não recebeu.{/i}"
    "{i}Ele abre outro chamado para descobrir o que aconteceu com o primeiro. Outro risquinho.{/i}"
    "{i}Terceira ligação: \"E o meu chamado?\". Desta vez Paulo não acha resposta em aba nenhuma.{/i}"
    "{i}\"Vou verificar com a equipe e retorno para a senhora ainda hoje.\" Ele anota o número num papel separado. Terceiro risquinho.{/i}"
    $ cam25_sai()
    menu (tipo="conversa"):
        "Para que servem os risquinhos?":
            "{i}\"Só para eu saber quantas são\", ele responde, sem tirar os olhos da tela. \"Ninguém conta isso. Eu conto.\"{/i}"
        "Foram três iguais, né?":
            "{i}\"Iguaizinhas\", ele responde, e mostra os riscos com a caneta. \"Ninguém conta isso. Eu conto.\"{/i}"
    "{i}Vinte minutos. Três ligações. As três só queriam saber o que já tinha acontecido.{/i}"
    "{i}“Três. E só desde que você sentou aqui.” Ele bate a ponta da caneta no terceiro risco.{/i}"
    show co_supervisora thinking at corp_chega(1070, 0.60) behind co_paulo
    with dissolve
    "{i}Na saída, a supervisora passa por você com uma prancheta.{/i}"
    co_supervisora "Viu o post-it? Faz meses que ele marca isso, e eu nunca perguntei quanto dava."
    if energia_cansaco():
        "{i}Você sai com o caderno cheio e os ouvidos zumbindo de tanto telefone.{/i}"
    else:
        "{i}Você sai com o caderno cheio, sem nenhum nome escrito.{/i}"
    $ im_mostrar_local({"poi": im_local})
    with corte_de_plano
    call interior_examinar("farol_atendimento") from _interior_farol_atendimento
    return


# -------------------------------
# Café do térreo
# -------------------------------
label im_corporativo_s1_conversar_co_mentora:
    show co_mentora neutral at corp_pos(1010, 0.58)
    with dissolve
    $ corp_foco(0.52, 1.12)
    "{i}[NOME_CO_MENTORA] está numa mesinha perto da porta giratória, com um café coado e o caderno vinho fechado ao lado.{/i}"
    co_mentora "Senta aqui. Você sobreviveu à primeira semana! O que ficou de dúvida?"
    "{i}Você fala do chamado 48213, resolvido sem uma linha escrita.{/i}"
    show co_mentora thinking at corp_pos(1010, 0.58)
    $ corp_foco(0.30, 1.12, t=3.2, desfoque=0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_mentora "E por que você acha que ninguém escreveu?" id im_corporativo_s1_conversar_co_mentora_0ba20c06
        "Pressa. Já tinha outro chamado na fila.":
            co_mentora "Pode ser. Você viu a fila naquele dia, ou está imaginando?"
        "Acho que o sistema nem pediu.":
            co_mentora "Pode ser também. Essa a gente consegue conferir."
    co_mentora "Primeiro você me diz o que viu, depois o que acha."
    show co_mentora neutral at corp_pos(1010, 0.58)
    $ corp_foco("co_mentora", 1.16, t=2.0)
    co_mentora "Estou separando uns chamados de verdade para a gente ler na segunda. Sem dado pessoal, claro."
    $ cam25_sai()
    call objeto_emprestimo_caneta("co_mentora") from _objeto_caneta_corporativo
    "{i}Ela abre o caderno vinho e anota o número do chamado que você mencionou.{/i}"
    co_mentora "Se quiser adiantar alguma coisa, tem uma apostila velha de ITIL lá no arquivo. O melhor dela são as anotações a lápis na margem."
    co_mentora "Mas é sexta. Não precisa adiantar nada."
    $ cam25_sai()
    call objeto_devolver_caneta("co_mentora") from _objeto_caneta_corporativo_volta
    hide co_mentora
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s1_descansar_cafe:
    "{i}Você pega um café coado no balcão e senta perto da porta giratória.{/i}"
    "{i}Lá fora, o Centro passa apressado: pastas, crachás, um ambulante vendendo guarda-chuva antes da chuva.{/i}"
    if energia_cansaco():
        "{i}Sua cabeça pende para a frente. O atendente deixa um copo d’água perto da sua mão. Na calçada, o ambulante já abriu um guarda-chuva.{/i}"
    else:
        "{i}O café esfria devagar. Você deixa o celular virado para baixo e só olha a rua.{/i}"
    return


# -------------------------------
# Refeitório
# -------------------------------
label im_corporativo_s1_descansar_refeitorio:
    "{i}O refeitório está quase vazio a esta hora. Bandejas empilhadas e a copa das árvores na janela.{/i}"
    "{i}Você pega um chá de máquina e não abre o notebook.{/i}"
    if energia_cansaco():
        "{i}Você deita a cabeça nos braços por dez minutos. Ninguém repara.{/i}"
    else:
        "{i}Um barco atravessa a baía bem devagar. Você acompanha até ele sumir atrás de um prédio.{/i}"
    return


# -------------------------------
# Sala do arquivo
# -------------------------------
label im_corporativo_s1_conversar_co_legado:
    show co_legado thinking at corp_pos(560, 0.62)
    with dissolve
    $ corp_foco(0.34, 1.14)
    "{i}No subsolo, [NOME_CO_LEGADO] está de joelhos diante de uma estante, tirando e devolvendo caixas-arquivo.{/i}"
    co_legado "Chegou em boa hora, me empresta os seus olhos. Estou atrás de uma caixa de CDs com a etiqueta \"Renova 2016\"."
    co_legado "É o que sobrou da reescrita cancelada: código, ata, apresentação bonita. Tudo em CD, que em 2016 já era coisa de museu."
    "{i}Vocês procuram por uns dez minutos. Nada.{/i}"
    show co_legado neutral at corp_pos(560, 0.62)
    $ corp_foco("co_legado", 1.22, t=2.4, desfoque=4.0)
    $ cam25_sai()
    menu (tipo="conversa"):
        co_legado "Deixa para lá. Nem sei o que eu ia fazer com ela. Acho que era saudade." id im_corporativo_s1_conversar_co_legado_2731e0fc
        "Saudade da reescrita?":
            co_legado "Da equipe. A reescrita eu não desejo a ninguém."
        "Por que o servidor se chama Tia Neide?":
            co_legado "Ah, essa história é só com crachá definitivo. Regra é regra."
    co_legado "Isso aí tem história. A caixa sumida também, pelo jeito."
    hide co_legado
    with dissolve
    $ cam25_sai()
    return

label im_corporativo_s1_estudar_arquivo:
    "{i}Numa estante do arquivo, entre fichários de lombada colorida, uma apostila encadernada em espiral: \"Treinamento interno ITIL, 2012\".{/i}"
    "{i}Alguém leu com lápis na mão. Na margem, ao lado de um parágrafo: \"isso aqui vale\". Ao lado de outro: \"isso aqui ninguém faz\".{/i}"
    "{i}Você vai direto ao capítulo de incidente, problema e mudança e senta na mesa dos documentos.{/i}"
    "{i}Incidente é o que parou agora. Problema é a causa por trás. Mudança é o que se altera em produção, com pedido, janela e plano de volta.{/i}"
    "{i}Na margem do capítulo de problema, a mesma letra a lápis: \"todo mundo apaga o fogo, ninguém procura o fósforo\".{/i}"
    if energia_cansaco():
        "{i}Você relê o mesmo parágrafo três vezes antes de ele entrar. Mas entra.{/i}"
    "{i}Você pensa no chamado 48213.{/i}"
    "{i}Você copia no notebook as três definições com um exemplo de cada, nas suas palavras.{/i}"
    return
