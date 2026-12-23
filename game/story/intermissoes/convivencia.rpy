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
    $ renpy.dynamic("cv_encontro", "cv_id", "cv_disponivel")
    $ cv_id = encontro_id or im_op["alvo"]
    $ cv_encontro = convivencia_agenda().get(cv_id)
    if cv_encontro is None or convivencia_encerrado(cv_id):
        return
    $ cv_disponivel = getattr(store, "disponivel_" + cv_encontro["cid"], False)
    $ setattr(store, "disponivel_" + cv_encontro["cid"], False)
    $ convivencia_mostrar(cv_encontro["cid"], cv_id)
    # Reabertura: o passeio já foi vivido sem esta novidade; entra só a conversa curta, se houver.
    if cv_id in convivencia_memoria and renpy.has_label(cv_encontro["label"] + "_reabertura"):
        call expression cv_encontro["label"] + "_reabertura"
    else:
        call expression cv_encontro["label"]
    $ convivencia_registrar(cv_id)
    $ convivencia_assunto_registrar(cv_id)
    call convivencia_trocar_contato(cv_encontro["cid"])
    "{i}Vocês conversam mais um pouco e se despedem.{/i}"
    $ setattr(store, "disponivel_" + cv_encontro["cid"], cv_disponivel)
    $ cam25_corta()
    $ favor_cena_limpar()
    return


label convivencia_nina_cafe:
    "{i}[NOME_FAVOR_NINA] compara dois salgados na vitrine. Ao reconhecer você, afasta a mochila da cadeira ao lado.{/i}"
    favor_nina "Senta um minuto? Vim buscar um lanche antes de sair. Se eu decidir pelo cheiro, compro a vitrine inteira."
    favor_nina "Hoje não tem peça para experimentar. Trouxe um retalho meu na bolsa e prometi não transformar o intervalo em trabalho."
    $ g2_passeio_camera("nina_cafe", 1)
    menu (tipo="conversa"):
        "Você também gosta de costurar para si?":
            favor_nina "Gosto quando posso escolher uma coisa só porque quero usar. Estou pensando numa saia com bolsos enormes."
            favor_nina "Não aqueles que cabem só uma chave. Bolsos de sair sem bolsa. É uma ambição muito séria."
        "Eu escolheria um salgado e guardaria o retalho":
            favor_nina "Finalmente uma orientação que cabe no meu intervalo. Vou seguir essa."
            favor_nina "Só não me deixa acrescentar 'olhar uma costura rapidinho' depois do café."
    $ g2_passeio_camera("nina_cafe", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nina_cafe")
    if cv_lembranca == "repetir":
        favor_nina "Aliás, combinei de repetir o braço uma vez só, devagar, e foi só uma. Hoje o único movimento dele é alcançar a vitrine."
    elif cv_lembranca == "relato":
        favor_nina "Aliás, gostei de só poder contar onde a roupa puxava, sem levantar o braço de novo. Hoje ele só vai até a vitrine."
    favor_nina "E você, conseguiu descansar um pouco essa semana? Pode sentar aqui mesmo sem ter terminado nada."
    "{i}Você conta uma coisa pequena do seu dia. Ela ouve antes de voltar à disputa da vitrine.{/i}"
    return


label convivencia_nina_cine:
    "{i}[NOME_FAVOR_NINA] está no foyer com a programação aberta. Ela acompanha uma sinopse com o dedo.{/i}"
    favor_nina "Hoje escolho pelo filme. Se alguém perguntar da roupa, vou responder que o figurino da plateia já está resolvido."
    favor_nina "Gosto quando uma história deixa uma pergunta no ar. Só não gosto quando o som não deixa a gente ouvir qual era a pergunta."
    $ g2_passeio_camera("nina_cine", 1)
    menu (tipo="conversa"):
        "Você prefere sair discutindo o final?":
            favor_nina "Muito. Até quando eu e a outra pessoa vimos filmes completamente diferentes na mesma tela."
            favor_nina "Melhor se tiver um banco do lado de fora. Discussão de pé vira despedida em três frases."
        "Eu gosto de terminar a sessão em silêncio":
            favor_nina "Também vale. A gente pode guardar a primeira impressão sem defender uma tese na porta."
            favor_nina "Depois, se quiser, me manda uma cena que ficou na cabeça. Uma cena já dá conversa."
    $ g2_passeio_camera("nina_cine", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nina_cine")
    if cv_lembranca == "repetir":
        favor_nina "Já fui peça de prova uma vez, repetindo o braço devagar. Hoje só quero ser plateia: poltrona boa é a que não puxa costura."
    elif cv_lembranca == "relato":
        favor_nina "Já tive minha rodada de contar onde a roupa puxava. Hoje só quero ser plateia e não apontar nada para ninguém."
    favor_nina "Ainda vou conferir o horário antes de comprar. Ter vontade de ir e ter ingresso são duas etapas diferentes."
    return


label convivencia_aline_galeria:
    "{i}[NOME_FAVOR_ALINE] se afasta para olhar uma gravura de longe. Não há caixa de materiais nem lista de turnos com ela.{/i}"
    favor_aline "Hoje vim comprar um presente. Se eu oferecer uma oficina sem perceber, pode me devolver à condição de visitante."
    favor_aline "Quero uma imagem que a pessoa tenha vontade de deixar perto da mesa. Mas só sei escolher as que eu colocaria na minha."
    $ g2_passeio_camera("aline_galeria", 1)
    menu (tipo="conversa"):
        "Qual detalhe te fez parar nesta?":
            favor_aline "Essa janela torta. Parece que alguém abriu para ouvir a rua, não para mostrar uma casa perfeita."
            favor_aline "Pronto. Você perguntou uma coisa e eu descobri por que fiquei aqui tanto tempo."
        "Você pode contar por que escolheu, junto do presente":
            favor_aline "Uma dedicatória sem explicar como a pessoa deve gostar da imagem. Isso eu consigo fazer."
            favor_aline "E nada de escrever no verso sem perguntar à galeria. Aprendi a desconfiar das minhas ideias com cola."
    return


label convivencia_aline_orla:
    "{i}[NOME_FAVOR_ALINE] apoia um caderno fechado no colo. O vento vira uma ponta da capa.{/i}"
    favor_aline "Desta vez ele veio passear fechado. Nem tudo que cabe num caderno precisa entrar nele hoje."
    favor_aline "Desde aquele sábado, tenho tentado guardar também o tempo de não organizar nada para ninguém."
    $ g2_passeio_camera("aline_orla", 1)
    menu (tipo="conversa"):
        "Como está sendo?":
            favor_aline "No começo eu fazia uma lista de coisas para descansar. Virou mais uma lista para cumprir."
            favor_aline "Agora tento começar sentando. O resto eu vejo depois."
        "Podemos ficar um pouco olhando a água":
            favor_aline "Boa proposta. E se aparecer uma ideia, ela pode esperar a água terminar o que estava fazendo."
            "{i}Vocês passam um momento sem preencher o silêncio.{/i}"
    $ g2_passeio_camera("aline_orla", 2)
    favor_aline "Obrigada por parar. Gostei de uma conversa que não terminou comigo distribuindo tarefa."
    return


label convivencia_guto_praca:
    "{i}[NOME_FAVOR_GUTO] marca a página do livro com um papel dobrado.{/i}"
    favor_guto "Eu vinha só ler um capítulo. Aí um pombo começou a fiscalizar meu lanche. Estou tentando negociar sem abrir o pacote."
    $ g2_passeio_camera("guto_praca", 1)
    menu (tipo="conversa"):
        "O que você está lendo?":
            favor_guto "Um romance emprestado. Eu disse que devolvia logo, então tenho evitado a pessoa com muita educação."
            favor_guto "Vou terminar. Só não consigo correr por uma história que estou gostando."
        "Qual vai ser a próxima invenção na cozinha?":
            favor_guto "Quero aprender uma massa que eu possa fazer sem ocupar todas as panelas da casa."
            favor_guto "Receita em que a pia aparece antes do prato principal não me representa esta semana."
    $ g2_passeio_camera("guto_praca", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("guto_praca")
    if cv_lembranca == "prato":
        favor_guto "Depois daquele jantar de um prato só, aprendi a perguntar quem cozinha antes de chamar gente. Até para ler na praça eu pergunto se o banco é de alguém."
    elif cv_lembranca == "partes":
        favor_guto "Desde o jantar, eu pergunto o que cada um traz antes de mandar o convite. Promessa não entra na conta do pão."
    elif cv_lembranca == "turnos":
        favor_guto "Desde o jantar, combino o segundo grupo antes de mandar o convite. É bem mais fácil do que correr atrás de cadeira depois."
    favor_guto "Se conhecer um livro curto, me indica depois. Curto de verdade, sem contar o tamanho da letra."
    return


label convivencia_guto_cine:
    "{i}No saguão do cineclube, [NOME_FAVOR_GUTO] lê os cartazes e acena quando vê você.{/i}"
    favor_guto "Hoje eu escolhi a sessão. Não vale dizer que vim só para acompanhar a [NOME_FAVOR_LIA]. Ela nem decidiu se vem."
    favor_guto "Tenho uma teoria: comédia boa começa numa situação que alguém teria vergonha de contar."
    $ g2_passeio_camera("guto_cine", 1)
    menu (tipo="conversa"):
        "Tipo que situação?":
            favor_guto "Mandar um áudio para o grupo errado. Esperar que ninguém ouça e receber uma resposta de seis minutos."
            favor_guto "Estou usando um exemplo totalmente hipotético. Por favor, respeite a pesquisa."
        "Eu escolheria pelo cartaz":
            favor_guto "Eu já fiz isso e saí de um filme muito diferente. O cartaz sabia guardar segredo."
            favor_guto "Hoje vou ler a sinopse. Pelo menos saber em que tipo de confusão estou entrando."
    $ g2_passeio_camera("guto_cine", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("guto_cine")
    if cv_lembranca == "prato":
        favor_guto "O jantar de um prato só me deixou um hábito: antes de chamar alguém para qualquer coisa, pergunto quem vem. Até para sessão de filme."
    elif cv_lembranca == "partes":
        favor_guto "Outro hábito do jantar: perguntar o que cada um traz. Para o cinema, a pergunta vira quem leva a pipoca."
    elif cv_lembranca == "turnos":
        favor_guto "Desde o jantar, eu combino o horário antes de convidar. Sessão com chegada combinada é outro nível de conforto."
    return


label convivencia_ademar_galeria:
    "{i}[NOME_FAVOR_ADEMAR] olha uma gravura e inclina a cabeça, comparando-a com outra.{/i}"
    favor_ademar "Esta tem uma cozinha inteira em três linhas. Na minha, para achar uma colher, preciso de bem mais."
    favor_ademar "Quero levar uma para perto da mesa de casa. Hoje estou comprando para mim mesmo, sem ocasião especial."
    $ g2_passeio_camera("ademar_galeria", 1)
    menu (tipo="conversa"):
        "Qual das duas combina mais com a sua mesa?":
            favor_ademar "A mais clara. De manhã bate um sol ali que muda tudo. Vou perguntar como fica a impressão naquela luz."
        "Gosto da que parece uma conversa interrompida":
            favor_ademar "Você viu isso também? Tem uma cadeira meio virada. Parece que a pessoa levantou só para atender a porta."
    $ g2_passeio_camera("ademar_galeria", 2)
    favor_ademar "No cinema eu aceito uma história que já escolheram. Aqui vou passar um tempo escolhendo a minha parede."
    return


label convivencia_antonio_orla:
    "{i}[NOME_FAVOR_MALU] fecha o pote do lanche e deixa espaço na mureta.{/i}"
    favor_malu "Se você veio pedir uma série de exercícios, aviso que a colher encerrou meu expediente. Hoje eu sou o homem comendo na paisagem."
    $ g2_passeio_camera("antonio_orla", 1)
    menu (tipo="conversa"):
        "O que veio no pote?":
            favor_malu "Uma sobra muito bem tratada. A parte boa de cozinhar demais é o eu de hoje agradecer ao eu de ontem."
            favor_malu "A parte ruim é comer a mesma coisa até parar de ter opinião sobre ela."
        "Você costuma vir aqui?":
            favor_malu "Quando consigo sair sem arrastar uma conversa de trabalho comigo. Gosto de ouvir os barcos e errar o nome deles."
            favor_malu "Não repare: todos os barcos, para mim, acabam se chamando 'aquele ali'."
    $ g2_passeio_camera("antonio_orla", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("antonio_orla")
    if cv_lembranca == "horarios":
        favor_malu "A página do grupo agora mostra horário e contato antes de qualquer botão. Meu dedo ainda procura o botão no lugar antigo, mas está aprendendo."
    elif cv_lembranca == "pedido":
        favor_malu "Na página do grupo, o pedido fica registrado e a resposta vem depois. Quem pede sabe que aquilo ainda não é vaga. Aqui na mureta, pelo menos, ninguém me pede confirmação."
    return


label convivencia_antonio_cafe:
    "{i}[NOME_FAVOR_MALU] está numa mesa do café, com um fone só no ouvido. Tira o fone e puxa uma cadeira para você.{/i}"
    favor_malu "Estou montando uma lista de músicas para ouvir no caminho de casa. Não é para a aula, juro."
    $ g2_passeio_camera("antonio_cafe", 1)
    menu (tipo="conversa"):
        "Uma música calma para desacelerar":
            favor_malu "Boa. Se eu sair marcando tempo no ponto de ônibus, volto para o modo instrutor sem querer."
            favor_malu "Vou deixar uma bem lenta no fim. Só para o corpo entender o recado."
        "Uma música para cantar junto":
            favor_malu "A janela do ônibus vai conhecer minha carreira. Prometo cantar baixo no primeiro refrão."
            favor_malu "Me manda a sua sugestão depois. Vale música que você gosta, não precisa impressionar ninguém."
    $ g2_passeio_camera("antonio_cafe", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("antonio_cafe")
    if cv_lembranca == "observar":
        favor_malu "Lembrei da sua visita ao grupo: você só observou a montagem, sem atrapalhar a circulação. Foi um ótimo jeito de chegar."
    elif cv_lembranca == "conversa":
        favor_malu "Lembrei da sua visita ao grupo: você entrou na conversa sem precisar contar nada de saúde. Foi um ótimo jeito de chegar."
    return


label convivencia_sergio_feira:
    "{i}[NOME_FAVOR_SERGIO] examina uma peça sobre a mesa e a devolve com cuidado.{/i}"
    favor_sergio "Hoje estou deste lado do balcão. É bom lembrar que dá para olhar uma coisa sem precisar consertá-la."
    $ g2_passeio_camera("sergio_feira", 1)
    menu (tipo="conversa"):
        "O que te chamou atenção?":
            favor_sergio "Essa emenda. A pessoa deixou a junção aparecendo. Não fingiu que o objeto nunca tinha quebrado."
        "Você consegue passear sem avaliar tudo?":
            favor_sergio "Consigo. Às vezes demora uns cinco minutos. Depois encontro uma coisa de que gosto e perco o rigor."
    $ g2_passeio_camera("sergio_feira", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("sergio_feira")
    if cv_lembranca == "catalogo":
        favor_sergio "Lembra da luminária verde? Já passei pro arquivo. A caixa continua lá na frente."
    elif cv_lembranca == "vitrine":
        favor_sergio "A luminária verde já foi. Deixei a história lá e escrevi ‘Já entregue’ do lado."
    else:
        favor_sergio "Não comprei nada ainda. Estou fazendo a parte mais demorada, que é escolher uma só."
    return


label convivencia_bento_aterro:
    "{i}Você encontra [NOME_FAVOR_BENTO] parado embaixo de uma árvore do Aterro. Ele chega para o lado e divide a sombra.{/i}"
    favor_bento "Hoje saí sem uma pauta. Já é a segunda árvore em que paro só porque achei a sombra boa."
    $ g2_passeio_camera("bento_aterro", 1)
    menu (tipo="conversa"):
        "Você também precisa passear sem organizar passeio?":
            favor_bento "Muito. Gosto de conversar sobre os bichos, mas tenho outras qualidades. Sei escolher um banco excepcional, por exemplo."
            favor_bento "Esse perde pontos porque o vento leva o guardanapo. A vista está tentando compensar."
        "Qual é a melhor parte deste caminho?":
            favor_bento "O pedaço em que não preciso atravessar rua. Posso pensar numa coisa até o fim sem procurar sinal."
            favor_bento "Hoje a coisa é o que vou fazer para o jantar. Nada grandioso."
    $ g2_passeio_camera("bento_aterro", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("bento_aterro")
    if cv_lembranca == "caminhar":
        favor_bento "O Pingo ainda relê aquele cantinho da rua de acesso. Hoje a guia ficou em casa, e a pressa também."
    elif cv_lembranca == "curto":
        favor_bento "Naquele trechinho que você acompanhou, o Pingo escolheu o ritmo. Hoje o ritmo é meu, e eu escolhi esta sombra."
    elif cv_lembranca == "banco":
        favor_bento "Aquele dia no banco, só conversando, foi bom. Não registrei passeio nenhum por isso, e ninguém ficou devendo nada ao Pingo."
    return


label convivencia_nara_aterro:
    "{i}[NOME_FAVOR_NARA] acompanha a sombra de uma árvore com o lápis, sem tentar copiar a copa inteira.{/i}"
    favor_nara "A sombra muda mais rápido do que eu desenho. Acho que ela sabe e está fazendo de propósito."
    $ g2_passeio_camera("nara_aterro", 1)
    menu (tipo="conversa"):
        "Você pode guardar só um pedaço dela":
            favor_nara "É o que vou fazer. Uma curva que eu consiga reconhecer depois, sem precisar levar o parque inteiro."
        "Posso olhar o desenho?":
            favor_nara "Pode. Mas sem procurar a árvore certa: eu já misturei três. Isso aqui não serve de mapa."
    $ g2_passeio_camera("nara_aterro", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nara_aterro")
    if cv_lembranca == "tema":
        favor_nara "A plaquinha da galeria abre pela janela às seis. Desde então eu olho sombra de árvore como se fosse começo de história."
    elif cv_lembranca == "processo":
        favor_nara "A plaquinha da galeria abre pelas duas impressões, a torta e a outra. Sombra de árvore também é tentativa: nenhuma sai igual."
    favor_nara "Gosto de desenhar uma coisa que não precisa virar vitrine. Posso errar e continuar gostando dela."
    return


label convivencia_dora_feira:
    "{i}Na feira da praça, [NOME_FAVOR_DORA] vira uma xícara de cabeça para baixo e mostra para você.{/i}"
    favor_dora "Vim olhar as mesas e já achei uma xícara que não preciso. A feira começou forte."
    $ g2_passeio_camera("dora_feira", 1)
    menu (tipo="conversa"):
        "O que ela tem de especial?":
            favor_dora "Cabe bem na mão. Parece pouco até você ter uma que é linda e quase impossível de segurar."
        "Se combinar com uma que você já tem, vira um par":
            favor_dora "Gostei dessa ideia. Par que combina sem ser igual dá menos trabalho à minha cristaleira imaginária."
    $ g2_passeio_camera("dora_feira", 2)
    favor_dora "Vou dar outra volta antes de decidir. Se ela ainda estiver aqui, a gente continua a conversa."
    return


label convivencia_iara_cine:
    "{i}No saguão do cineclube, [NOME_FAVOR_IARA] compara a programação com a tabela de ônibus no celular.{/i}"
    favor_iara "Estou escolhendo uma sessão que termine antes do último ônibus que me serve. Meu gosto por filme também sabe ler tabela de horário."
    $ g2_passeio_camera("iara_cine", 1)
    menu (tipo="conversa"):
        "Você prefere um filme curto?":
            favor_iara "Curto se ele tiver o que dizer naquele tempo. Filme comprido também pode passar rápido. O trajeto depois é que não encurta."
        "O que você gosta de reparar na tela?":
            favor_iara "Na luz das janelas. Tenho uma distração muito específica. Às vezes preciso rever uma fala porque fiquei olhando a parede."
    $ g2_passeio_camera("iara_cine", 2)
    favor_iara "Se a gente assistir à mesma sessão, depois me conta o que eu perdi olhando uma janela."
    return


label convivencia_lia_praca:
    "{i}[NOME_FAVOR_LIA] guarda a garrafa de água e solta os ombros.{/i}"
    favor_lia "Saí da cozinha e consegui passar uma hora sem pensar em onde guardar uma panela. Estou comemorando."
    $ g2_passeio_camera("lia_praca", 1)
    menu (tipo="conversa"):
        "Com o que você gosta de ocupar essa hora?":
            favor_lia "Andar sem escolher o caminho mais curto. Descobri uma rua de que eu gosto porque uma vez errei a saída."
        "A cozinha vai sobreviver sem você":
            favor_lia "Espero que sim. E se ninguém achar uma tampa, é uma oportunidade de investigação independente."
    $ g2_passeio_camera("lia_praca", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("lia_praca")
    if cv_lembranca == "mesa":
        favor_lia "Sabe o que ficou daquele jantar? Agora olho o caminho até a pia antes de sentar em qualquer mesa. A passagem livre foi mérito seu."
    elif cv_lembranca == "lavar":
        favor_lia "Fiquei com uma mania do jantar: se os utensílios do preparo já estão secando quando a gente levanta, a noite foi boa. Você deixou o padrão alto."
    favor_lia "E você, está passeando ou atravessando a praça no caminho de outra tarefa? Pode me dar a resposta honesta."
    return


label convivencia_helena_cafe:
    "{i}[NOME_FAVOR_HELENA] fecha o livro quando você entra no café.{/i}"
    favor_helena "Pode sentar. Hoje o livro é por gosto, não tem questão escondida na última página."
    $ g2_passeio_camera("helena_cafe", 1)
    menu (tipo="conversa"):
        "O que faz você abandonar um livro?":
            favor_helena "Quando percebo que estou lendo só para poder dizer que terminei. Já tenho compromisso suficiente sem transformar a estante em obrigação."
        "Você consegue ler com esse barulho?":
            favor_helena "Consigo até alguém começar uma história interessante na mesa ao lado. Aí perco a concentração com muita dignidade."
    $ g2_passeio_camera("helena_cafe", 2)
    favor_helena "Guarde algum assunto de que você goste fora do estágio. Ele também vai merecer tempo quando as entregas acabarem."
    return


label convivencia_nair_galeria:
    "{i}No corredor da galeria, [NOME_FAVOR_NAIR] mede uma moldura com a mão aberta e chama você para opinar.{/i}"
    favor_nair "Estou procurando uma moldura. O desenho é pequeno, mas quero conseguir olhar de longe sem ele desaparecer na parede."
    $ g2_passeio_camera("nair_galeria", 1)
    menu (tipo="conversa"):
        "Uma moldura clara deixaria o desenho aparecer":
            favor_nair "Vou pôr do lado para comparar. Se eu escolher só pela moldura, acabo comprando um lugar para pendurar um lugar."
        "Onde ele vai ficar?":
            favor_nair "Perto da cadeira em que tomo café. É onde tenho tempo de olhar. Não vou enfeitar só a passagem."
    $ g2_passeio_camera("nair_galeria", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("nair_galeria")
    if cv_lembranca == "devolvida":
        favor_nair "Obrigada por trazer a luminária de volta. Hoje eu só quero carregar uma moldura."
    elif cv_lembranca == "pendente":
        favor_nair "Da luminária a gente ainda precisa combinar a entrega. Hoje eu vim escolher a moldura."
    else:
        favor_nair "Hoje ninguém precisa carregar nada para mim. Vim com a bolsa vazia justamente para não sair daqui com uma estante."
    return


label convivencia_celina_praca:
    "{i}[NOME_FAVOR_CELINA] descansa num banco da praça e abre espaço para você sentar.{/i}"
    favor_celina "Se ouvir um estalo, hoje é o banco da praça. Minha cabeça ainda está tentando achar a origem de cada ruído."
    $ g2_passeio_camera("celina_praca", 1)
    menu (tipo="conversa"):
        "Você consegue assistir a um filme sem trabalhar?":
            favor_celina "Consigo, mas primeiro passo cinco minutos pensando no som. Depois uma cena me pega e eu lembro por que gosto disso."
        "Hoje o som está vindo das árvores":
            favor_celina "E não fui eu que precisei ligar. Essa parte é excelente."
    $ g2_passeio_camera("celina_praca", 2)
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("celina_praca")
    if cv_lembranca == "curta":
        favor_celina "A sessão curta fechou como o cartaz prometia: doze minutos, o ônibus encerrando, nenhum minuto escondido. Gosto de programa que cumpre o que diz."
    elif cv_lembranca == "comentada":
        favor_celina "Na sessão comentada, o intervalo ficou à mostra: de um lado o filme da Rita, do outro o trecho autorizado depois dos créditos. Eu gosto de programa que não mistura as coisas."
    elif cv_lembranca == "roda":
        favor_celina "A roda aconteceu, e é isso que está no cartaz. A longa da Rita segue sem cópia e sem data. Não marco como assistida o que ninguém viu."
    favor_celina "Vou ficar mais um pouco aqui. O programa de hoje aceita atraso e ninguém precisa correr para uma cabine."
    return


label convivencia_tomas_orla:
    "{i}[NOME_COPA_TOMAS] caminha pela orla e diminui o passo para acompanhar você.{/i}"
    copa_tomas "Saí sem a prancheta. Minha mão demorou um quarteirão para aceitar que não estava faltando nada."
    $ g2_passeio_camera("tomas_orla", 1)
    menu (tipo="conversa"):
        "O que você faz quando não está organizando jogo?":
            copa_tomas "Gosto de caminhar ouvindo música. Só preciso não transformar a caminhada numa competição comigo mesmo."
        "Você também gosta de jogar sem organizar?":
            copa_tomas "Gosto mais ainda. Quero aparecer, jogar e deixar outra pessoa decidir onde fica a garrafa d'água."
    $ g2_passeio_camera("tomas_orla", 2)
    copa_tomas "Hoje o único horário que estou olhando é o do pôr do sol. Esse eu não vou remarcar."
    return


label convivencia_danilo_cafe:
    "{i}No balcão do café, [NOME_COPA_DANILO] olha a vitrine e pede a sua ajuda.{/i}"
    copa_danilo "Estou comparando dois bolos. Gostaria de registrar que esta análise tem consequências imediatas para o meu café."
    $ g2_passeio_camera("danilo_cafe", 1)
    menu (tipo="conversa"):
        "Qual é o seu critério?":
            copa_danilo "O que eu estiver com vontade de comer. Se eu começar a montar uma planilha, pode tomar a caneta."
        "Podemos pedir dois pedaços e dividir":
            copa_danilo "Essa é uma proposta forte. Só vamos conferir o tamanho antes de prometer metade de uma lasca."
    $ g2_passeio_camera("danilo_cafe", 2)
    call convivencia_danilo_cafe_lembranca
    return


label convivencia_danilo_cafe_reabertura:
    copa_danilo "Chegou na hora certa. Ainda estou entre os dois bolos, mas queria te contar uma coisa."
    call convivencia_danilo_cafe_lembranca
    return


label convivencia_danilo_cafe_lembranca:
    $ renpy.dynamic("cv_lembranca")
    $ cv_lembranca = convivencia_lembranca("danilo_cafe")
    if cv_lembranca == "ordem_completos":
        copa_danilo "Lembra do time que ficou na fila? Mostrei a hora em que cada pedido ficou completo. Agora, se me dá licença, é a minha vez de pedir bolo."
    elif cv_lembranca == "janela_sorteio":
        copa_danilo "Mostrei o registro do sorteio pro quinto time. Eles ainda queriam a vaga, claro. Bom, de bolo acho que tem pra todo mundo."
    else:
        copa_danilo "Brincadeiras à parte, gostei de sair para conversar sem precisar conferir uma tabela antes."
    return


label convivencia_renato_galeria:
    "{i}No corredor da galeria, [NOME_COPA_RENATO] está de frente para uma imagem, com o celular guardado no bolso.{/i}"
    copa_renato "Hoje não vim fazer relato nem tirar foto para grupo nenhum. Estou tentando olhar uma imagem sem pensar na legenda."
    $ g2_passeio_camera("renato_galeria", 1)
    menu (tipo="conversa"):
        "Qual imagem te segurou aqui?":
            copa_renato "Aquela porta entreaberta. Parece que alguma coisa aconteceu fora do quadro. Estou inventando uma história inteira."
        "Você pode guardar a impressão só para você":
            copa_renato "É o plano. Se eu começar a falar 'pessoal, atualização rápida', você aponta outra parede."
    $ g2_passeio_camera("renato_galeria", 2)
    copa_renato "Quer dar uma volta? Eu prometo não transformar o passeio numa cobertura ao vivo."
    return


label convivencia_rafa_praca:
    "{i}[NOME_NPC_ROOMMATE] está num banco da praça, com um livro aberto no joelho. Quando vê você, marca a página com o dedo.{/i}"
    npc_roommate "Eu ia direto para casa. Aí achei um banco com sombra e lembrei que ninguém estava cronometrando meu caminho."
    $ g2_passeio_camera("rafa_praca", 1)
    menu (tipo="conversa"):
        "Você está lendo alguma coisa boa?":
            npc_roommate "Estou. O problema é que comprei no impulso e agora quero comentar com alguém que ainda nem começou."
        "Já decidiu o que vai jantar?":
            npc_roommate "Ainda não. Se eu disser 'qualquer coisa', me lembra que essa frase sempre acaba numa ida ao mercado."
    $ g2_passeio_camera("rafa_praca", 2)
    npc_roommate "Se a gente se desencontrar em casa, me manda mensagem. Posso até responder antes de dormir no sofá."
    return


label convivencia_sonia_cafe:
    "{i}Você entra no café e vê [NOME_SAUDE_NPC_RECEPCAO], da recepção do Instituto, sentada perto da janela.{/i}"
    saude_npc_recepcao "Hoje o café veio numa xícara de verdade. No balcão eu quase sempre percebo que esfriou antes de lembrar de beber."
    $ g2_passeio_camera("sonia_cafe", 1)
    menu (tipo="conversa"):
        "Qual é a sua escolha aqui?":
            saude_npc_recepcao "Café pequeno e um pedaço de bolo. Simples, mas só se eu puder comer sentada. Isso faz diferença."
        "Está conseguindo descansar um pouco?":
            saude_npc_recepcao "Agora estou. Não vou trocar uma fila por uma lista de coisas para resolver no intervalo."
    $ g2_passeio_camera("sonia_cafe", 2)
    saude_npc_recepcao "Senta, se tiver tempo. Aqui dá para terminar uma frase sem atender outra chamada no meio."
    return


label convivencia_ivo_praca:
    "{i}[NOME_SAUDE_NPC_IVO] está na praça, olhando para a copa de uma árvore. Ele cumprimenta você sem tirar os olhos dela.{/i}"
    saude_npc_ivo "Estou tentando descobrir o nome dessa árvore. Se eu chamar só de 'a da sombra boa', vai ficar difícil procurar depois."
    $ g2_passeio_camera("ivo_praca", 1)
    menu (tipo="conversa"):
        "Podemos procurar a plaquinha":
            saude_npc_ivo "Boa. Mas sem perder o banco enquanto a gente resolve a curiosidade. A sombra também tem concorrência."
        "A da sombra boa já é um ótimo começo":
            saude_npc_ivo "É um nome muito respeitável. Diz exatamente o que me trouxe até aqui."
    $ g2_passeio_camera("ivo_praca", 2)
    saude_npc_ivo "Gosto de vir devagar. A praça não é só o caminho até outro lugar."
    return


label convivencia_celia_galeria:
    "{i}[NOME_SAUDE_NPC_CELIA] vira os cartões de um expositor da galeria, um por um, e mostra dois para você.{/i}"
    saude_npc_celia "Quero um cartão bonito, mas com espaço para escrever. Tem uns que já disseram tudo e ainda ocuparam a folha inteira."
    $ g2_passeio_camera("celia_galeria", 1)
    menu (tipo="conversa"):
        "Para alguém que gosta de receber cartas?":
            saude_npc_celia "Para alguém que guarda os bilhetes dentro dos livros. Uma hora acha de novo e me telefona rindo."
        "O cartão mais simples deixa espaço para a sua mensagem":
            saude_npc_celia "Esse aqui, então. A figura fica de um lado e eu ainda consigo contar uma novidade do outro."
    $ g2_passeio_camera("celia_galeria", 2)
    saude_npc_celia "Você também guarda algum bilhete? Tem papel pequeno que ocupa um lugar enorme na gaveta."
    return


label convivencia_joana_cafe:
    "{i}[NOME_ST_NPC_JOANA] lê numa mesa do café e baixa o livro quando você chega.{/i}"
    st_npc_joana "Parei num trecho do livro que eu quero reler com calma. Não é dificuldade: às vezes uma frase merece duas passagens."
    $ g2_passeio_camera("joana_cafe", 1)
    menu (tipo="conversa"):
        "Você prefere ler aqui ou em casa?":
            st_npc_joana "Aqui eu consigo esquecer o monte de coisa que deixei sobre a mesa. Em casa elas ficam me olhando."
        "Você gosta de conversar sobre o que lê?":
            st_npc_joana "Gosto. Só não me pede a moral da história antes de eu acabar. Eu também estou descobrindo."
    $ g2_passeio_camera("joana_cafe", 2)
    st_npc_joana "Depois me indica alguma coisa de que você gostou. Pode ser conto, crônica, o que tiver ficado na cabeça."
    return


label convivencia_rayane_orla:
    "{i}[NOME_ST_NPC_RAYANE] está sentada na mureta da orla, com a bicicleta encostada ao lado.{/i}"
    st_npc_rayane "Hoje eu deixei a bicicleta de lado e vim descansar um pouco. Não tenho entrega pra fazer."
    $ g2_passeio_camera("rayane_orla", 1)
    menu (tipo="conversa"):
        "Você ainda gosta de pedalar por passeio?":
            st_npc_rayane "Gosto, se eu puder escolher parar. Agora mesmo achei uma paisagem excelente para não fazer nada."
        "Qual é seu caminho favorito por aqui?":
            st_npc_rayane "O que tem menos disputa por espaço. Gosto de voltar com a perna cansada e a cabeça tranquila."
    $ g2_passeio_camera("rayane_orla", 2)
    st_npc_rayane "Quando a gente se encontrar de novo, pode perguntar de outra coisa além do celular. Eu tenho até histórias sem bateria acabando."
    return


label convivencia_italo_cafe:
    "{i}[NOME_ST_NPC_ITALO] está na fila do café, ainda com a mochila da aula, e guarda um lugar para você.{/i}"
    st_npc_italo "Saí da aula e continuei pensando na discussão. Aí bateu a fome. Vou comer antes de voltar a discutir sozinho."
    $ g2_passeio_camera("italo_cafe", 1)
    menu (tipo="conversa"):
        "Conseguiu chegar a alguma conclusão?":
            st_npc_italo "Que eu devia ter feito uma pergunta em vez de ensaiar cinco respostas na cabeça. Semana que vem eu tento de novo."
            st_npc_italo "Posso pensar um pouco e te responder depois? Se eu tentar falar agora, vou esquecer a pergunta que eu queria fazer."
        "Escolheu um lanche ou continua discutindo as opções?":
            st_npc_italo "Fui descoberto. Vou pegar o primeiro que eu estava com vontade de comer, antes de inventar outra reunião."
    $ g2_passeio_camera("italo_cafe", 2)
    st_npc_italo "Senta um pouco? Prometo uma conversa que não vale nota."
    return


label convivencia_rosangela_praca:
    "{i}[NOME_CO_SUPERVISORA] vira uma capa de disco na mesa da feira e passa o dedo pela lista de faixas.{/i}"
    co_supervisora "Minha irmã gravou uma fita pra mim com esse disco. Bem no meio da minha música preferida, entrou a voz dela pedindo pra virar o lado."
    $ g2_passeio_camera("rosangela_praca", 1)
    menu (tipo="conversa"):
        "Você lembra qual era a música?":
            co_supervisora "Eu sei cantar até o ponto em que ela fala. Depois dali, alguém vai ter que me ensinar."
        "E a fita, ainda toca?":
            co_supervisora "Toca, mas o radinho agora mastiga a fita. Já tive que salvar minha irmã com uma caneta duas vezes."
    $ g2_passeio_camera("rosangela_praca", 2)
    "{i}Ela pede para ouvir o disco. Quando chega o refrão, você vê os lábios dela formando as palavras da irmã.{/i}"
    return
