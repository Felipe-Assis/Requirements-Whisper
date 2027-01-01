# Conversas de passagem: a visita já cobre o deslocamento; não há prêmio
# de missão nem custo adicional por parar para conversar.
label convivencia_trocar_contato(cid):
    if cid not in CONTATOS_CIDADE:
        return
    $ chat_conhecer(cid)
    $ setattr(store, "disponivel_" + cid, False)
    if not chat_contato_pode_trocar(cid):
        return
    $ renpy.dynamic("cv_nome_contato")
    $ cv_nome_contato = AMIGOS_DATA[cid]["name"]
    menu (tipo="conversa"):
        "Trocar contato com [cv_nome_contato!t]":
            $ add_contact(cid)
            "{i}Vocês salvam os contatos. Depois dá para retomar a conversa pelo celular.{/i}"
        "Deixar a troca de contato para outra ocasião":
            pass
    return


label convivencia_encontro(encontro_id=None):
    $ renpy.dynamic("cv_encontro", "cv_id", "cv_disponivel", "cv_quem", "cv_passou", "cv_junto")
    $ cv_id = encontro_id or im_op["alvo"]
    $ cv_encontro = convivencia_agenda().get(cv_id)
    if cv_encontro is None or (convivencia_encerrado(cv_id) and not cv_encontro.get("retomada")):
        return
    $ cv_disponivel = getattr(store, "disponivel_" + cv_encontro["cid"], False)
    $ setattr(store, "disponivel_" + cv_encontro["cid"], False)
    $ convivencia_mostrar(cv_encontro["cid"], cv_id)
    # Reabertura: o passeio já foi vivido sem esta novidade; entra só a conversa curta, se houver.
    if cv_encontro.get("retomada"):
        call gente_retomada(cv_encontro) from _convivencia_retomada
    elif cv_id in convivencia_memoria and renpy.has_label(cv_encontro["label"] + "_reabertura"):
        call expression cv_encontro["label"] + "_reabertura"
    else:
        call expression cv_encontro["label"]
    $ cv_passou = _return == "passou"
    if not cv_passou:
        if cv_encontro.get("retomada"):
            $ convivencia_anotar_visita(cv_id)
        else:
            $ convivencia_registrar(cv_id)
            $ convivencia_assunto_registrar(cv_id)
        call gente_assuntos(cv_encontro["cid"], opiniao=not cv_encontro.get("gente"), retomada=cv_encontro.get("retomada")) from _gente_assuntos_convivencia
        $ cv_junto = list(cv_encontro.get("junto", ()))
        while cv_junto:
            call gente_assuntos(cv_junto.pop(0), opiniao=False, retomada=cv_encontro.get("retomada")) from _gente_assuntos_companhia
        call convivencia_trocar_contato(cv_encontro["cid"])
        if cv_id != "rafa_cozinha":  # em casa ninguém se despede
            "{i}Vocês conversam mais um pouco e se despedem.{/i}"
    $ setattr(store, "disponivel_" + cv_encontro["cid"], cv_disponivel)
    $ cam25_corta()
    $ favor_cena_limpar()
    python:
        for cv_quem in (cv_encontro["cid"],) + cv_encontro.get("junto", ()):
            renpy.hide(cv_quem)
    if plano_nome().startswith(tuple(G3_PLANOS)):
        $ g3_fecha(None)
    return "passou" if cv_passou else None


label convivencia_nina_cafe:
    "{i}[NOME_FAVOR_NINA] compara dois salgados na vitrine. Ao reconhecer você, afasta a mochila da cadeira ao lado.{/i}"
    favor_nina "Senta um minuto? Vim buscar um lanche antes de sair. Se eu for decidir pelo cheiro, levo a vitrine inteira."
    favor_nina "Hoje não tem peça pra experimentar. Eu até trouxe um retalho meu na bolsa, mas prometi que no intervalo eu não trabalho."
    $ g2_passeio_camera("nina_cafe", 1)
    menu (tipo="conversa"):
        "E pra você, gosta de costurar também?":
            favor_nina "Gosto, quando eu faço só porque quero usar. Tô pensando numa saia com uns bolsos enormes."
            favor_nina "Sabe bolso que só cabe uma chave? Esse não! Eu quero bolso de sair sem bolsa. Eu levo isso muito a sério."
        "Eu ia de salgado. Deixa o retalho pra depois":
            favor_nina "Finalmente um conselho que cabe no meu intervalo! Vou seguir."
            favor_nina "Só não me deixa inventar de 'olhar uma costura rapidinho' depois do café."
    $ g2_passeio_camera("nina_cafe", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nina_cafe")
    if cv_lembranca == "repetir":
        favor_nina "Aliás, eu combinei de levantar o braço mais uma vez, devagar. Uma só. Hoje ele só vai até a vitrine."
    elif cv_lembranca == "relato":
        favor_nina "Aliás, gostei de só contar onde a roupa puxava, sem ter que levantar o braço de novo. Hoje ele só vai até a vitrine."
    favor_nina "E você, conseguiu descansar um pouco essa semana? Pode sentar aqui mesmo sem ter terminado nada."
    "{i}Você conta uma coisa pequena do seu dia. Ela ouve antes de voltar à disputa da vitrine.{/i}"
    return


label convivencia_nina_cine:
    "{i}[NOME_FAVOR_NINA] está no foyer com a programação aberta. Ela acompanha uma sinopse com o dedo.{/i}"
    favor_nina "Hoje eu escolho pelo filme mesmo. Se alguém reparar na minha roupa, eu finjo que nem ouvi! Já passei a semana inteira pensando nisso." id convivencia_nina_cine_8a79d8c1
    favor_nina "Gosto quando a história deixa uma pergunta no ar. Só não gosto quando o som é tão ruim que a gente nem ouve qual era a pergunta."
    $ g2_passeio_camera("nina_cine", 1)
    menu (tipo="conversa"):
        "Você gosta de ficar na porta discutindo o final também?":
            favor_nina "Muito. Mesmo quando parece que eu e a outra pessoa vimos dois filmes diferentes na mesma tela."
            favor_nina "E se tiver um banco lá fora, melhor ainda. Se a gente fica em pé, mal começa a conversar e já tá todo mundo indo embora."
        "Eu saio sem falar nada até a esquina":
            favor_nina "Também vale. Dá pra guardar a primeira impressão sem ter que defender uma tese na porta."
            favor_nina "Depois, se quiser, me manda uma cena que ficou na cabeça. Uma só já dá conversa."
    $ g2_passeio_camera("nina_cine", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nina_cine")
    if cv_lembranca == "repetir":
        favor_nina "Já fui cobaia uma vez, levantando o braço devagar. Hoje eu só quero ser plateia, numa poltrona que não puxe costura nenhuma."
    elif cv_lembranca == "relato":
        favor_nina "Já tive minha vez de contar onde a roupa puxava. Hoje eu só quero ser plateia e não apontar nada pra ninguém."
    favor_nina "Ainda vou conferir o horário antes de comprar. Vontade de ir eu já tenho, só falta o ingresso."
    return


label convivencia_aline_galeria:
    "{i}[NOME_FAVOR_ALINE] se afasta para olhar uma gravura de longe. Não há caixa de materiais nem lista de turnos com ela.{/i}"
    favor_aline "Hoje eu vim comprar um presente. Se eu começar a oferecer oficina sem perceber, me lembra que eu tô de visita."
    favor_aline "Quero uma imagem que a pessoa tenha vontade de deixar perto da mesa dela. Mas eu só sei escolher as que eu botaria na minha."
    $ g2_passeio_camera("aline_galeria", 1)
    menu (tipo="conversa"):
        "O que foi que você viu nessa aí?":
            favor_aline "Essa janela torta. Parece que alguém abriu pra ouvir a rua, e nem ligou se a casa tava arrumada."
            favor_aline "Pronto, você perguntou uma coisa e eu descobri por que tô parada aqui há tanto tempo."
        "Põe um bilhete junto contando por que foi essa":
            favor_aline "Ah, posso escrever uma dedicatória. Eu conto por que escolhi essa aqui e deixo a pessoa gostar do jeito dela."
            favor_aline "E nada de escrever no verso sem perguntar pra galeria. Já aprendi a desconfiar das minhas ideias com cola."
    return


label convivencia_aline_orla:
    "{i}[NOME_FAVOR_ALINE] apoia um caderno fechado no colo. O vento vira uma ponta da capa.{/i}"
    favor_aline "Hoje o caderno só veio passear. Não vou anotar nada."
    favor_aline "Desde aquele sábado, eu tô tentando guardar também um tempo pra não organizar nada pra ninguém."
    $ g2_passeio_camera("aline_orla", 1)
    menu (tipo="conversa"):
        "E tá dando certo?":
            favor_aline "No começo eu fazia uma lista de coisas pra descansar. Aí virou mais uma lista pra cumprir."
            favor_aline "Agora eu tento começar sentando. O resto eu vejo depois."
        "Dá licença que eu vou olhar a água também":
            favor_aline "Boa. E se eu tiver alguma ideia agora, me lembra que eu vim aqui pra olhar a água."
            "{i}Vocês passam um momento sem preencher o silêncio.{/i}"
    $ g2_passeio_camera("aline_orla", 2)
    favor_aline "Obrigada por parar aqui. Foi bom ter uma conversa em que eu não terminei distribuindo tarefa."
    return


label convivencia_guto_praca:
    "{i}[NOME_FAVOR_GUTO] marca a página do livro com um papel dobrado.{/i}"
    favor_guto "Eu vim só ler um capítulo, aí um pombo começou a fiscalizar meu lanche. Tô tentando negociar sem abrir o pacote."
    $ g2_passeio_camera("guto_praca", 1)
    menu (tipo="conversa"):
        "O que você está lendo?":
            favor_guto "Um romance emprestado. Eu disse que devolvia logo, então eu tô fugindo da pessoa com muita educação."
            favor_guto "Vou terminar. Tô gostando da história, aí vou devagar."
        "Se o pombo ganhar, o que você vai fazer de janta?":
            favor_guto "Quero aprender uma massa que dê pra fazer sem ocupar todas as panelas da casa."
            favor_guto "Essa semana eu não encaro receita que enche a pia antes de encher o prato."
    $ g2_passeio_camera("guto_praca", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("guto_praca")
    if cv_lembranca == "prato":
        favor_guto "Depois daquele jantar de um prato só, eu aprendi a perguntar quem cozinha antes de chamar gente. Agora eu pergunto até se o banco da praça é de alguém!"
    elif cv_lembranca == "partes":
        favor_guto "Desde o jantar, antes de mandar o convite eu pergunto o que cada um vai trazer. Se me dizem ‘vou ver’, eu já sei que preciso comprar o pão."
    elif cv_lembranca == "turnos":
        favor_guto "Desde o jantar, eu combino o segundo grupo antes de mandar o convite. É bem mais fácil do que correr atrás de cadeira depois."
    favor_guto "Se você souber de um livro curto, me indica depois? Mas curto de verdade, sem roubar no tamanho da letra."
    return


label convivencia_guto_cine:
    "{i}No saguão do cineclube, [NOME_FAVOR_GUTO] lê os cartazes e acena quando vê você.{/i}"
    favor_guto "Hoje quem escolheu a sessão fui eu! Não vale dizer que eu só vim pra acompanhar a [NOME_FAVOR_LIA]. Ela nem decidiu se vem."
    favor_guto "Eu tenho uma teoria: comédia boa começa numa situação que a pessoa ia ter vergonha de contar."
    $ g2_passeio_camera("guto_cine", 1)
    menu (tipo="conversa"):
        "Tipo que situação?":
            favor_guto "Mandar um áudio pro grupo errado, torcer pra ninguém ouvir e receber uma resposta de seis minutos."
            favor_guto "É um exemplo totalmente hipotético, tá? Respeita a pesquisa."
        "Eu escolheria pelo cartaz":
            favor_guto "Já fiz isso uma vez. Fui pelo cartaz e, quando saí da sala, fiquei pensando se eu tinha entrado no filme certo!"
            favor_guto "Hoje eu vou ler a sinopse. Quero pelo menos saber em que tipo de confusão eu tô entrando."
    $ g2_passeio_camera("guto_cine", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("guto_cine")
    if cv_lembranca == "prato":
        favor_guto "Depois do jantar de um prato só, eu peguei o costume de perguntar quem vem antes de chamar alguém pra qualquer coisa. Até pra cinema."
    elif cv_lembranca == "partes":
        favor_guto "Outra coisa que ficou do jantar: eu pergunto o que cada um traz. No cinema, é quem leva a pipoca."
    elif cv_lembranca == "turnos":
        favor_guto "Desde o jantar, eu combino o horário antes de convidar. Nossa, chegar todo mundo na hora é outra vida!"
    return


label convivencia_ademar_galeria:
    "{i}[NOME_FAVOR_ADEMAR] olha uma gravura e inclina a cabeça, comparando-a com outra.{/i}"
    favor_ademar "Essa aqui tem uma cozinha inteira em três linhas. Na minha, só pra achar uma colher, eu preciso de bem mais."
    favor_ademar "Quero levar uma pra pôr perto da mesa, lá em casa. Hoje eu tô comprando pra mim mesmo, sem ocasião nenhuma."
    $ g2_passeio_camera("ademar_galeria", 1)
    menu (tipo="conversa"):
        "Qual delas o senhor já imaginou perto da mesa?":
            favor_ademar "A mais clara. De manhã bate um sol ali que muda tudo. Vou perguntar como a impressão fica com aquela luz."
        "Eu gosto da outra. Parece que alguém saiu no meio do papo":
            favor_ademar "Você também viu isso? Tem uma cadeira meio virada. Parece que a pessoa só levantou pra atender a porta."
    $ g2_passeio_camera("ademar_galeria", 2)
    favor_ademar "No cinema a história já vem escolhida. Aqui quem escolhe sou eu, e eu vou demorar."
    return


label convivencia_antonio_orla:
    "{i}[NOME_FAVOR_MALU] fecha o pote do lanche e deixa espaço na mureta.{/i}"
    favor_malu "Se você veio pedir uma série de exercícios, já aviso que meu expediente acabou quando eu peguei a colher. Hoje eu sou só um homem comendo na paisagem."
    $ g2_passeio_camera("antonio_orla", 1)
    menu (tipo="conversa"):
        "O que veio no pote?":
            favor_malu "Uma sobra muito bem tratada. O bom de cozinhar demais é que hoje eu agradeço a mim mesmo por ontem."
            favor_malu "O ruim é comer a mesma coisa até nem saber mais se é gostosa."
        "Sempre dá pra fugir pra cá depois da academia?":
            favor_malu "Quando eu consigo sair sem trazer conversa de trabalho comigo. Eu gosto de ouvir os barcos e errar o nome deles."
            favor_malu "Não repara, não. Pra mim, todo barco acaba se chamando 'aquele ali'."
    $ g2_passeio_camera("antonio_orla", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("antonio_orla")
    if cv_lembranca == "horarios":
        favor_malu "A página do grupo agora mostra horário e contato antes de qualquer botão. Meu dedo ainda vai no lugar antigo, mas tá aprendendo."
    elif cv_lembranca == "pedido":
        favor_malu "Na página do grupo, agora o pedido fica registrado e a resposta vem depois. Quem pede já sabe que ainda não é vaga. Aqui na mureta, pelo menos, ninguém me pede confirmação."
    return


label convivencia_antonio_cafe:
    "{i}[NOME_FAVOR_MALU] está numa mesa do café, com um fone só no ouvido. Tira o fone e puxa uma cadeira para você.{/i}"
    favor_malu "Tô montando uma lista de músicas pra ouvir no caminho de casa. Juro que não é pra aula."
    $ g2_passeio_camera("antonio_cafe", 1)
    menu (tipo="conversa"):
        "Põe uma bem calma no fim, pra ir relaxando":
            favor_malu "Boa. Se eu começar a marcar o tempo no ponto de ônibus, viro instrutor de novo sem querer."
            favor_malu "Vou deixar uma bem lenta no fim, só pro corpo entender o recado."
        "Precisa ter uma pra cantar junto":
            favor_malu "Ih, eu vou acabar cantando no ônibus! Pelo menos no primeiro refrão eu prometo cantar baixinho."
            favor_malu "Depois me manda a sua. Pode ser qualquer uma de que você goste, não precisa impressionar ninguém."
    $ g2_passeio_camera("antonio_cafe", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("antonio_cafe")
    if cv_lembranca == "observar":
        favor_malu "Lembrei de quando você veio conhecer o grupo. Você ficou ali vendo a gente montar tudo e deixou o caminho livre pro pessoal passar. Foi bom ter você lá."
    elif cv_lembranca == "conversa":
        favor_malu "Lembrei de quando você veio conhecer o grupo. Foi bom ter você lá na conversa, viu? E deu pra participar sem ter que contar nada sobre a sua saúde."
    return


label convivencia_sergio_feira:
    "{i}[NOME_FAVOR_SERGIO] examina uma peça sobre a mesa e a devolve com cuidado.{/i}"
    favor_sergio "Hoje eu tô do lado de cá do balcão. É bom lembrar que dá pra olhar uma coisa sem ter que consertar."
    $ g2_passeio_camera("sergio_feira", 1)
    menu (tipo="conversa"):
        "O que te chamou atenção?":
            favor_sergio "Essa emenda aqui. A pessoa deixou a junção aparecendo, nem tentou fingir que nunca tinha quebrado."
        "Duvido que você consiga olhar sem procurar defeito":
            favor_sergio "Consigo. Às vezes demora uns cinco minutos, aí eu acho uma coisa de que eu gosto e perco o rigor."
    $ g2_passeio_camera("sergio_feira", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("sergio_feira")
    if cv_lembranca == "catalogo":
        favor_sergio "Lembra da luminária verde? Já passei pro arquivo. A caixa continua lá na frente."
    elif cv_lembranca == "vitrine":
        favor_sergio "A luminária verde já foi. Deixei a história lá e escrevi ‘Já entregue’ do lado."
    else:
        favor_sergio "Ainda não comprei nada. Tô na parte mais demorada, que é escolher uma só."
    return


label convivencia_bento_aterro:
    "{i}Você encontra [NOME_FAVOR_BENTO] parado embaixo de uma árvore do Aterro. Ele chega para o lado e divide a sombra.{/i}"
    favor_bento "Hoje eu saí de bobeira, sem nada marcado. É a segunda árvore que eu paro só porque a sombra tava boa."
    $ g2_passeio_camera("bento_aterro", 1)
    menu (tipo="conversa"):
        "Tava precisando sair sem ter hora pra voltar, né?":
            favor_bento "Tava precisando muito. Eu gosto de falar dos bichos, mas também tenho outros talentos. Escolher banco, por exemplo. Nisso eu sou brabo!"
            favor_bento "Esse aqui perde ponto, que o vento leva o guardanapo. Mas olha essa vista, pô! A coitada tá se esforçando."
        "Qual pedaço do Aterro você mais gosta?":
            favor_bento "É o pedaço que não tem rua pra atravessar! Dá pra pensar numa coisa até o fim sem ficar procurando sinal."
            favor_bento "Hoje eu tô pensando no que vou fazer de janta. Nada chique."
    $ g2_passeio_camera("bento_aterro", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("bento_aterro")
    if cv_lembranca == "caminhar":
        favor_bento "O Pingo ainda para pra ler aquele cantinho da rua de acesso. Hoje eu deixei a guia em casa e tô sem pressa nenhuma."
    elif cv_lembranca == "curto":
        favor_bento "Naquele rolezinho que a gente deu junto, quem mandava no passo era o Pingo. Hoje sou eu, e eu escolhi essa sombra."
    elif cv_lembranca == "banco":
        favor_bento "Foi maneiro aquele dia no banco, só trocando ideia. Nem anotei como passeio, e ninguém ficou devendo nada pro Pingo."
    return


label convivencia_nara_aterro:
    "{i}[NOME_FAVOR_NARA] acompanha a sombra de uma árvore com o lápis, sem tentar copiar a copa inteira.{/i}"
    favor_nara "A sombra anda mais rápido do que a minha mão. Acho que ela sabe e tá fazendo de propósito!"
    $ g2_passeio_camera("nara_aterro", 1)
    menu (tipo="conversa"):
        "Pega só um pedacinho, antes que ela fuja":
            favor_nara "É o que eu vou fazer. Só uma curva que eu consiga reconhecer depois, sem precisar levar o parque inteiro."
        "Posso olhar o desenho?":
            favor_nara "Pode. Só não procura a árvore certa, que eu já misturei três. Isso aqui não serve de mapa."
    $ g2_passeio_camera("nara_aterro", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nara_aterro")
    if cv_lembranca == "tema":
        favor_nara "A plaquinha da galeria começa pela janela às seis. Desde então eu olho sombra de árvore como se fosse começo de história."
    elif cv_lembranca == "processo":
        favor_nara "A plaquinha da galeria começa pelas duas impressões, a torta e a outra. Com sombra de árvore é assim também, nenhuma sai igual."
    favor_nara "Eu gosto de desenhar uma coisa que não vai pra vitrine. Posso errar e continuar gostando dela."
    return


label convivencia_dora_feira:
    "{i}Na feira da praça, [NOME_FAVOR_DORA] vira uma xícara de cabeça para baixo e mostra para você.{/i}"
    favor_dora "Vim só olhar as mesas e já achei uma xícara de que eu não preciso. A feira começou forte!"
    $ g2_passeio_camera("dora_feira", 1)
    menu (tipo="conversa"):
        "O que ela tem de especial?":
            favor_dora "Ela cabe bem na mão. Parece bobagem, até você ter uma linda que é quase impossível de segurar."
        "Se combinar com uma que você já tem, vira um par":
            favor_dora "Ah, gostei. E nem precisa ser igualzinha à outra. Até parece que eu tenho cristaleira em casa pra guardar jogo de xícara."
    $ g2_passeio_camera("dora_feira", 2)
    favor_dora "Vou dar outra volta antes de decidir. Se ela ainda estiver aqui, a gente continua a conversa."
    return


label convivencia_iara_cine:
    "{i}No saguão do cineclube, [NOME_FAVOR_IARA] compara a programação com a tabela de ônibus no celular.{/i}"
    favor_iara "Tô vendo se dá tempo de pegar o último ônibus quando o filme acabar. Agora eu olho o horário do ônibus antes até de ver qual é o filme."
    $ g2_passeio_camera("iara_cine", 1)
    menu (tipo="conversa"):
        "Com esse horário, melhor um curta, né?":
            favor_iara "Gosto de curta quando dá tempo de contar a história. Tem filme comprido que eu nem vejo passar, mas depois ainda tem aquele caminho todo até em casa."
        "Na hora do filme, no que você fica reparando?":
            favor_iara "Na luz das janelas. É uma distração bem específica. Às vezes eu preciso rever uma fala porque fiquei olhando a parede."
    $ g2_passeio_camera("iara_cine", 2)
    favor_iara "Se a gente for na mesma sessão, depois me conta o que eu perdi olhando uma janela."
    return


label convivencia_lia_praca:
    "{i}[NOME_FAVOR_LIA] guarda a garrafa de água e solta os ombros.{/i}"
    favor_lia "Saí da cozinha e passei uma hora inteira sem pensar em onde guardar panela. Tô comemorando!"
    $ g2_passeio_camera("lia_praca", 1)
    menu (tipo="conversa"):
        "Uma hora só sua! O que tá dando vontade de fazer?":
            favor_lia "Andar sem pegar o caminho mais curto. Tem uma rua que eu adoro e só descobri porque errei a saída."
        "A cozinha vai sobreviver sem você":
            favor_lia "Espero que sim. E, se ninguém achar uma tampa, eles que investiguem."
    $ g2_passeio_camera("lia_praca", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("lia_praca")
    if cv_lembranca == "mesa":
        favor_lia "Sabe o que ficou daquele jantar? Agora, antes de sentar em qualquer mesa, eu olho se dá pra chegar na pia. A passagem livre foi mérito seu."
    elif cv_lembranca == "lavar":
        favor_lia "Fiquei com uma mania do jantar: se a louça do preparo já tá secando quando a gente levanta, a noite foi boa. A culpa é sua, que deixou o padrão alto."
    favor_lia "E você, tá passeando ou só cortando caminho pra outra tarefa? Pode falar a verdade."
    return


label convivencia_helena_cafe:
    "{i}[NOME_FAVOR_HELENA] fecha o livro quando você entra no café.{/i}"
    favor_helena "Pode sentar. Hoje eu tô lendo por gosto, não tem questão escondida na última página."
    $ g2_passeio_camera("helena_cafe", 1)
    menu (tipo="conversa"):
        "Quando é que a senhora larga um livro pela metade?":
            favor_helena "Quando eu percebo que só tô lendo pra poder dizer que terminei. Eu já tenho compromisso demais, a estante não precisa ser mais um."
        "A senhora consegue ler com esse barulho?":
            favor_helena "Consigo, até alguém começar uma história interessante na mesa do lado. Aí eu perco a concentração com muita dignidade."
    $ g2_passeio_camera("helena_cafe", 2)
    favor_helena "Guarda algum assunto de que você goste fora do estágio. Quando as entregas acabarem, você vai ter tempo pra ele."
    return


label convivencia_nair_galeria:
    "{i}No corredor da galeria, [NOME_FAVOR_NAIR] mede uma moldura com a mão aberta e chama você para opinar.{/i}"
    favor_nair "Tô procurando uma moldura. O desenho é pequeno, mas eu quero olhar de longe sem ele sumir na parede."
    $ g2_passeio_camera("nair_galeria", 1)
    menu (tipo="conversa"):
        "Nessa clara aqui, dá pra ver o desenho de longe?":
            favor_nair "Vou pôr do lado pra comparar. Vai que eu gosto tanto da moldura que nem reparo mais no desenho."
        "Onde ele vai ficar?":
            favor_nair "Perto da cadeira onde eu tomo café, que é onde eu tenho tempo de olhar. Enfeitar só a passagem, pra quê?"
    $ g2_passeio_camera("nair_galeria", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nair_galeria")
    if cv_lembranca == "devolvida":
        favor_nair "Obrigada por trazer a luminária de volta, meu bem. Hoje eu só quero carregar uma moldura."
    elif cv_lembranca == "pendente":
        favor_nair "A gente ainda precisa combinar a entrega da luminária. Mas hoje eu vim escolher a moldura."
    else:
        favor_nair "Hoje ninguém precisa carregar nada pra mim. Vim com a bolsa vazia justamente pra não sair daqui com uma estante."
    return


label convivencia_celina_praca:
    "{i}[NOME_FAVOR_CELINA] descansa num banco da praça e abre espaço para você sentar.{/i}"
    favor_celina "Se você ouvir um estalo, hoje é o banco da praça. Minha cabeça ainda quer saber de onde vem cada barulho."
    $ g2_passeio_camera("celina_praca", 1)
    menu (tipo="conversa"):
        "No cinema dos outros você consegue desligar um pouco?":
            favor_celina "Consigo, mas nos primeiros cinco minutos eu fico pensando no som. Depois uma cena me pega e eu lembro por que gosto disso."
        "Hoje o som tá vindo das árvores":
            favor_celina "E não fui eu que tive que ligar! Essa parte é excelente."
    $ g2_passeio_camera("celina_praca", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("celina_praca")
    if cv_lembranca == "curta":
        favor_celina "Doze minutos, o ônibus vira a esquina e pronto. Do jeitinho que tava no cartaz."
    elif cv_lembranca == "comentada":
        favor_celina "Na sessão comentada, dava pra ver bem o intervalo: de um lado o filme da Rita, do outro o trecho autorizado, depois dos créditos. Eu gosto assim, sem misturar as coisas."
    elif cv_lembranca == "roda":
        favor_celina "A roda teve, sim. Mas a cópia do longa da Rita ainda não chegou. Como é que eu vou marcar como visto um filme que ninguém viu?"
    favor_celina "Vou ficar mais um pouco aqui. Hoje eu posso me atrasar, ninguém tá me esperando na cabine."
    return


label convivencia_tomas_orla:
    "{i}[NOME_COPA_TOMAS] caminha pela orla e diminui o passo para acompanhar você.{/i}"
    copa_tomas "Hoje eu saí sem a prancheta. Andei um quarteirão inteiro com a mão vazia, achando que tinha esquecido alguma coisa!"
    $ g2_passeio_camera("tomas_orla", 1)
    menu (tipo="conversa"):
        "Sem jogo pra organizar, você vem aqui fazer o quê?":
            copa_tomas "Eu ando ouvindo música. O problema é que, do nada, eu tô apostando corrida comigo mesmo."
        "E quando é outra pessoa que organiza, é bom só jogar?":
            copa_tomas "Pô, me amarro mais ainda! Eu quero é chegar e jogar. Outra pessoa que decida onde fica a garrafa d'água."
    $ g2_passeio_camera("tomas_orla", 2)
    copa_tomas "Hoje eu só tô de olho num horário, o do pôr do sol. Esse ninguém me pede pra remarcar."
    return


label convivencia_danilo_cafe:
    "{i}No balcão do café, [NOME_COPA_DANILO] olha a vitrine e pede a sua ajuda.{/i}"
    copa_danilo "Tô num dilema brabo aqui, entre dois bolos. O futuro do meu café depende disso!"
    $ g2_passeio_camera("danilo_cafe", 1)
    menu (tipo="conversa"):
        "O que vai desempatar esses dois bolos?":
            copa_danilo "O que me der mais vontade. Se eu começar a montar planilha, pode tomar a caneta da minha mão."
        "Pede os dois e a gente divide, que tal?":
            copa_danilo "Já é! Só deixa eu ver o tamanho antes, pra não prometer metade de uma lasca."
    $ g2_passeio_camera("danilo_cafe", 2)
    call convivencia_danilo_cafe_lembranca
    return


label convivencia_danilo_cafe_reabertura:
    copa_danilo "Chegou na hora. Ainda tô entre os dois bolos, mas queria te contar uma parada."
    call convivencia_danilo_cafe_lembranca
    return


label convivencia_danilo_cafe_lembranca:
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("danilo_cafe")
    if cv_lembranca == "ordem_completos":
        copa_danilo "Lembra do time que ficou na fila? Mostrei pra eles a hora que cada pedido ficou completo. Agora dá licença, que é a minha vez de pedir bolo."
    elif cv_lembranca == "janela_sorteio":
        copa_danilo "Mostrei o registro do sorteio pro quinto time. Eles ainda queriam a vaga, claro. Mas bolo eu acho que tem pra geral!"
    else:
        copa_danilo "Agora na moral: é bom demais sair pra trocar ideia sem ter que conferir tabela antes."
    return


label convivencia_renato_galeria:
    "{i}No corredor da galeria, [NOME_COPA_RENATO] está de frente para uma imagem, com o celular guardado no bolso.{/i}"
    copa_renato "Hoje não tem relato nem foto pra grupo nenhum. Tô tentando olhar uma imagem sem pensar na legenda. Tá osso!" id convivencia_renato_galeria_c4595ebe
    $ g2_passeio_camera("renato_galeria", 1)
    menu (tipo="conversa"):
        "Qual delas quase ganhou legenda?":
            copa_renato "Aquela porta entreaberta ali. Parece que rolou alguma coisa fora do quadro. Já inventei a novela inteira."
        "Guarda essa só pra você. Eu não conto":
            copa_renato "É a ideia. Se eu soltar um 'pessoal, atualização rápida', você me vira pra outra parede."
    $ g2_passeio_camera("renato_galeria", 2)
    copa_renato "Bora dar um rolé? Juro que não faço cobertura ao vivo."
    return


label convivencia_rafa_praca:
    "{i}[NOME_NPC_ROOMMATE] está num banco da praça, com um livro aberto no joelho. Quando vê você, marca a página com o dedo.{/i}"
    npc_roommate "Eu tava indo direto pra casa, juro! Aí vi um banco na sombra e ninguém me cronometrando."
    $ g2_passeio_camera("rafa_praca", 1)
    menu (tipo="conversa"):
        "Tá lendo alguma coisa boa?":
            npc_roommate "Tô! Comprei no impulso, e agora quero comentar com gente que nem começou a ler."
        "Já decidiu o que vai jantar?":
            npc_roommate "Ainda não. Se eu falar 'qualquer coisa', me segura! Isso sempre acaba em mercado."
    $ g2_passeio_camera("rafa_praca", 2)
    npc_roommate "Se a gente se desencontrar em casa, manda mensagem. Eu respondo, se o sofá não me pegar antes."
    return


label convivencia_sonia_cafe:
    "{i}Você entra no café e vê [NOME_SAUDE_NPC_RECEPCAO], da recepção do Instituto, sentada perto da janela.{/i}"
    saude_npc_recepcao "Hoje o café veio numa xícara de verdade! No balcão, quando eu lembro de beber, já esfriou."
    $ g2_passeio_camera("sonia_cafe", 1)
    menu (tipo="conversa"):
        "O que você pediu hoje?":
            saude_npc_recepcao "Café pequeno e um pedaço de bolo. Mas só se eu puder comer sentada, hein?"
        "Tá conseguindo tomar o café em paz dessa vez?":
            saude_npc_recepcao "Agora eu tô. Não vou sair de uma fila pra ficar resolvendo lista no intervalo."
    $ g2_passeio_camera("sonia_cafe", 2)
    saude_npc_recepcao "Senta, se tiver tempo. Aqui dá pra terminar uma frase sem atender outra chamada no meio."
    return


label convivencia_ivo_praca:
    "{i}[NOME_SAUDE_NPC_IVO] está na praça, olhando para a copa de uma árvore. Ele cumprimenta você sem tirar os olhos dela.{/i}"
    saude_npc_ivo "Tô tentando descobrir o nome dessa árvore. Se eu chamar só de 'a da sombra boa', vai ser difícil procurar depois."
    $ g2_passeio_camera("ivo_praca", 1)
    menu (tipo="conversa"):
        "Será que tem uma plaquinha por aqui?":
            saude_npc_ivo "Boa. Mas sem perder o banco, hein? Essa sombra é disputada."
        "A da sombra boa já é um ótimo começo":
            saude_npc_ivo "É um nome muito respeitável. Diz exatamente o que me trouxe até aqui."
    $ g2_passeio_camera("ivo_praca", 2)
    saude_npc_ivo "Eu gosto de vir devagar. Tem gente que só passa pela praça, e eu venho pra ficar."
    call jogos_papo_ivo from _jogos_papo_ivo
    return


label convivencia_celia_galeria:
    "{i}[NOME_SAUDE_NPC_CELIA] vira os cartões de um expositor da galeria, um por um, e mostra dois para você.{/i}"
    saude_npc_celia "Quero um cartão bonito, mas com espaço pra escrever. Tem uns que já dizem tudo e ainda ocupam a folha inteira."
    $ g2_passeio_camera("celia_galeria", 1)
    menu (tipo="conversa"):
        "Quem vai ganhar esse cartão?":
            saude_npc_celia "É pra uma pessoa que guarda os bilhetes dentro dos livros. Uma hora ela acha de novo e me telefona rindo."
        "Olha o espaço que sobrou pra escrever nesse aqui":
            saude_npc_celia "Então é esse aqui. A figura fica de um lado, e do outro eu ainda consigo contar uma novidade."
    $ g2_passeio_camera("celia_galeria", 2)
    saude_npc_celia "E você, guarda algum bilhete? Tem papel pequeno que toma conta da gaveta."
    return


label convivencia_joana_cafe:
    "{i}[NOME_ST_NPC_JOANA] lê numa mesa do café e baixa o livro quando você chega.{/i}"
    st_npc_joana "Parei num trecho que eu quero reler com calma. E nem é difícil, é que a frase é boa mesmo."
    $ g2_passeio_camera("joana_cafe", 1)
    menu (tipo="conversa"):
        "Aqui dá pra ler com mais calma que em casa?":
            st_npc_joana "Aqui eu consigo esquecer o monte de coisa que deixei em cima da mesa. Em casa fica tudo me olhando."
        "Você gosta de comentar essas frases com alguém?":
            st_npc_joana "Gosto. Só não me pede a moral da história antes de eu acabar, que eu também tô descobrindo."
    $ g2_passeio_camera("joana_cafe", 2)
    st_npc_joana "Depois me indica alguma coisa de que você gostou. Conto, crônica, o que tiver ficado na cabeça."
    call jogos_papo_joana from _jogos_papo_joana
    return


label convivencia_rayane_orla:
    "{i}[NOME_ST_NPC_RAYANE] espera você na orla, de celular na mão.{/i}" id convivencia_rayane_orla_890aac83
    st_npc_rayane "Hoje não tem entrega! Nenhuma! Encostei a bicicleta e vim descansar um pouco."
    $ g2_passeio_camera("rayane_orla", 1)
    menu (tipo="conversa"):
        "E pedalar sem a mochila de entrega, você gosta?":
            st_npc_rayane "Gosto, se eu puder parar quando quiser. Agora mesmo achei uma paisagem ótima pra não fazer nada."
        "Sem pressa, qual caminho você pega pra voltar?":
            st_npc_rayane "O que tem menos gente brigando por espaço. Gosto de voltar com a perna cansada e a cabeça tranquila."
    $ g2_passeio_camera("rayane_orla", 2)
    st_npc_rayane "Da próxima vez, pode perguntar de outra coisa além do celular. Eu tenho até história em que a bateria não acaba."
    return


label convivencia_italo_cafe:
    "{i}[NOME_ST_NPC_ITALO] está na fila do café, ainda com a mochila da aula, e guarda um lugar para você.{/i}"
    st_npc_italo "Saí da aula ainda pensando na discussão, aí bateu a fome. Vou comer antes de voltar a discutir sozinho."
    $ g2_passeio_camera("italo_cafe", 1)
    menu (tipo="conversa"):
        "Chegou em alguma conclusão?":
            st_npc_italo "Que eu devia ter feito uma pergunta em vez de ensaiar cinco respostas na cabeça. Semana que vem eu tento de novo."
            st_npc_italo "Posso pensar um pouco e te responder depois? Se eu tentar falar agora, vou esquecer a pergunta que eu queria fazer."
        "Tá debatendo até com o cardápio agora?":
            st_npc_italo "Fui descoberto! Vou pegar o primeiro que me deu vontade, antes que eu invente outra reunião."
    $ g2_passeio_camera("italo_cafe", 2)
    st_npc_italo "Senta um pouco? Prometo uma conversa que não vale nota."
    return


label convivencia_rosangela_praca:
    "{i}[NOME_CO_SUPERVISORA] vira uma capa de disco na mesa da feira e passa o dedo pela lista de faixas.{/i}"
    co_supervisora "Minha irmã gravou uma fita pra mim com esse disco. Bem no meio da minha música preferida, entrou a voz dela pedindo pra virar o lado."
    $ g2_passeio_camera("rosangela_praca", 1)
    menu (tipo="conversa"):
        "Você lembra qual era a música?":
            co_supervisora "Eu sei cantar até a hora em que ela fala. Dali pra frente, alguém vai ter que me ensinar."
        "E a fita, ainda toca?":
            co_supervisora "Toca, mas o radinho agora mastiga a fita. Já tive que salvar minha irmã com uma caneta duas vezes."
    $ g2_passeio_camera("rosangela_praca", 2)
    "{i}Ela pede para ouvir o disco. Quando chega o refrão, você vê os lábios dela formando as palavras da irmã.{/i}"
    return
