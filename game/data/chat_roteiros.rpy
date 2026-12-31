# Roteiros do celular. A semana organiza o cotidiano; acontecimentos têm gates próprios.
init 6 python:
    CHAT_ROTEIROS = {}

    # "continuar" ouve o resto e segue na conversa; "encerrar" é um tchau: a pessoa responde e não
    # puxa outro assunto até o celular ser aberto de novo (chat_despediu, em logic/chat_roteiro.rpy).
    def _chat_assunto(aid, titulo, resposta, continuacao, despedida, **gates):
        assunto = {"id": aid, "titulo": titulo, "pergunta": titulo, "resposta": resposta,
            "opcoes": [{"id": "continuar", "texto": _("Quero ouvir o resto."), "resposta": continuacao},
                       {"id": "encerrar", "texto": _("Vou deixar você seguir. Até mais!"), "resposta": despedida}]}
        assunto.update(gates)
        return assunto

    _CHAT_APRESENTACOES = {
        "developer_ai": (_("Você desliga das ideias de IA alguma hora?"), _("Desligo do computador. As ideias insistem em vir junto. Ultimamente estou aprendendo a deixar algumas só no caderno."), _("Tem desenho de coisa impossível ali. Nem é pro projeto, eu desenho pra me divertir."), _("Vou fechar o caderno por hoje. Até!")),
        "developer_requirements": (_("Como você prefere conversar por aqui?"), _("Pode mandar uma pergunta de cada vez 🙂 Já organizo reunião no trabalho. Pra tomar café com vc não preciso de pauta"), _("Às vezes eu também gosto de conversar sem sair com uma lista de tarefas."), _("Vou buscar um café. A gente se fala!")),
        "developer_coding": (_("Você responde mensagem fora do escritório?"), _("Respondo quando dá. Se eu sumir, provavelmente tô cuidando do jantar. Não é nada com a sua pergunta"), _("Molho e revisão de código, só um de cada vez. Aprendi do pior jeito."), _("Vou cuidar do jantar. Até depois.")),
        "developer_management": (_("Aqui também precisa marcar reunião?"), _("Por aqui não precisa marcar, não. Só posso demorar um pouco se estiver no meio de outro compromisso."), _("Eu gosto de deixar uma hora vazia na agenda. O difícil é ninguém marcar nada em cima."), _("Vou aproveitar minha pausa. Até!")),
        "developer_quality": (_("Você sempre gostou de ensinar?"), _("Gosto. Quando alguém discorda e faz uma pergunta boa, eu sei que a conversa andou."), _("Também erro explicando. Se meu exemplo atrapalhar, pode avisar."), _("Vamos deixar uma dúvida para amanhã. Boa pausa!")),
        "developer_project": (_("Pode conversar de outra coisa além de arquitetura?"), _("Pode. Tenho opiniões sobre bancos de praça também. Alguns parecem desenhados por quem nunca sentou."), _("Gosto dos que têm sombra e encosto. Minha lista de exigências é bem curta."), _("Vou dar uma volta. Até.")),
        "developer_security": (_("Você é tão calmo fora do trabalho?"), _("Nem sempre. No ônibus cheio eu fico quieto de tão cansado. Aí parece que estou calmo."), _("Depois gosto de caminhar um trecho sem fone. É meu intervalo entre o ônibus e casa."), _("Vou guardar o celular um pouco. Até mais.")),
        "developer_test": (_("Você topa conversa sem cronômetro?"), _("Topo. No escritório às vezes me empolgo em terminar rápido. No celular ninguém precisa disputar tempo."), _("Se eu demorar, é porque fui fazer outra coisa. Não precisa abrir chamado."), _("Vou fazer minha pausa sem medir os minutos. Até!")),
        "doutora_1": (_("Podemos conversar sem ser sobre o sistema?"), _("Podemos, sim. Fora do ambulatório eu também quero falar de coisas que não precisam de prontuário."), _("Gosto de ouvir de passeio, mesmo que seja aqui perto."), _("Vou aproveitar o fim do dia. Até a próxima.")),
        "doutora_2": (_("Como é conversar com você fora do ambulatório?"), _("Com menos interrupções, espero! E sem transformar o celular numa consulta. Há outros assuntos na vida."), _("Às vezes quero só uma boa indicação de lugar para sentar e olhar a rua."), _("Vou sair um pouco da tela. Até!")),
        "st_mentora": (_("Você ainda tem café para mais uma conversa?"), _("Tenho café e tenho água, que eu esqueço de beber. Pode falar sem montar um pitch."), _("Meu trabalho tem reunião demais. Uma conversa que não precisa decidir nada já me ajuda."), _("Vou buscar água dessa vez. Até!")),
        "st_techlead": (_("Você larga o computador alguma hora?"), _("Largo, sim. Deixo a caneca na mesa e saio pra caminhar um pouco. Tem me feito bem."), _("Às vezes volto com a solução de um bug. Juro que não saí para isso."), _("Vou caminhar um pouco. Até depois.")),
        "st_mobile": (_("Peguei você no meio de um build?"), _("Se pegou, ele aguenta esperar. Oi! Aqui também pode falar sem anexar log."), _("De vez em quando mando trocadilho ruim. Isso não vem com garantia de qualidade."), _("Fechou! Vou sair um pouco da cadeira.")),
        "st_qualidade": (_("Você consegue parar de ler avaliações?"), _("Consigo, oxe. Fecho a loja de apps e abro um livro. Se eu começar a avaliar o livro por estrelas, você me avisa."), _("Gosto de livro que acaba e me deixa com raiva, querendo saber o resto."), _("Vou ler mais umas páginas. Até!")),
        "st_ceo": (_("Aqui precisa vender uma ideia também?"), _("Não precisa! Já passo o dia tentando resumir tudo numa frase. Podemos deixar esta conversa durar mais."), _("Antes da startup eu já gostava de conversar no corredor. Só não devia chamar isso de networking."), _("Vou guardar o discurso um pouco. Até!")),
        "st_estudante": (_("Pode conversar entre as aulas?"), _("Pode! Se eu sumir é pq entrei na aula, tá? Falo com vc depois"), _("Tem dia que minha mochila está mais organizada que meu horário. E olha que tem papel de pão lá dentro."), _("Minha aula vai começar. A gente se fala!")),
        "co_mentora": (_("Sua caixa de mensagens também tem protocolo?"), _("Esta aqui não. Se você começar com 'venho por meio desta', vou responder pedindo um café."), _("Já atendi telefone o dia inteiro. Aprendi a gostar de uma pausa em que ninguém pede número de chamado."), _("Vou fazer minha pausa. Até depois!")),
        "co_legado": (_("A caneca de 2008 tem descanso?"), _("Tem, quando eu lavo. E ainda fico ali esperando secar pra usar de novo."), _("Não é peça de museu. É só a que encaixa bem na minha mão."), _("Hora de lavar a caneca. Até!")),
        "co_dev": (_("Você consegue fechar as abas de documentação?"), _("Consigo fechar algumas. As outras eu marco e finjo que vou ler domingo. Não recomendo o método."), _("Tô tentando passar o domingo na rua, sem abrir PL/SQL. Tô quase conseguindo."), _("Vou testar uma pausa. Até!")),
        "co_qualidade": (_("Pode mandar mensagem sem abrir um incidente?"), _("Pode. Só peço que não chame tudo de urgente. Às vezes eu estou só escolhendo o café."), _("Gosto quando uma pausa continua sendo pausa, sem reunião disfarçada."), _("Vou conferir meu café. Até.")),
        "co_supervisora": (_("Fora da central você também atende todo mundo?"), _("Estou aprendendo a não atender. Se eu demorar aqui, pode ser porque finalmente sentei para almoçar."), _("Gosto de ouvir uma conversa inteira sem o telefone tocando no meio."), _("Vou terminar meu almoço. Até depois.")),
        "co_solicitante": (_("Peguei você na estrada?"), _("Se eu estiver dirigindo, respondo só quando parar. Já deixo combinado para ninguém achar que foi a pergunta."), _("Nos intervalos eu gosto de procurar uma sombra que não seja a do carro."), _("Vou guardar o telefone. Até a próxima parada.")),
        "joice": (_("Podemos conversar sem levar trabalho?"), _("Claro! Gosto de falar com vc mesmo quando não tenho desenho novo pra mostrar 💛"), _("E se vc demorar pra responder, de boa. Eu também sumo quando tô desenhando 😅"), _("Vou guardar os lápis. A gente se fala.")),
        "npc_roommate": (_("Seu telefone serve para falar de algo além da casa?"), _("Serve! Só não manda 'precisamos conversar' e some. Eu já imagino que a geladeira quebrou."), _("Comida barata e ônibus é comigo mesmo! Lavar panela, aí eu tenho q ver a agenda 😅"), _("Vou conferir o que tem na cozinha. Até!")),
        "saude_npc_recepcao": (_("Posso falar com você fora do balcão?"), _("Pode. Aqui eu não estou com uma fila na frente e outra na tela. É outro ritmo."), _("Só não vamos resolver agenda de paciente pelo meu celular pessoal, combinado?"), _("Vou aproveitar meu intervalo. Até.")),
        "saude_npc_ivo": (_("Podemos conversar sem caderno de pesquisa?"), _("Até prefiro. Posso reclamar do meu time sem você ter que anotar nada."), _("E, se meu time ganhar, eu volto aqui para corrigir a reclamação. Não apaga a mensagem antiga."), _("Vou ver se meu time ajuda hoje. Até!")),
        "saude_npc_celia": (_("Você usa bastante mensagem?"), _("Uso quando consigo ler! Pode escrever uma coisa por vez, que eu respondo sem caçar o começo."), _("Áudio eu também gosto. Mas hoje o texto já serve para a gente prosear."), _("Vou descansar os olhos. Até depois!")),
        "st_npc_joana": (_("Você lê mensagens na velocidade dos livros?"), _("Depende da mensagem. Se for boa, releio. Se for enrolação, nem o leitor no dobro salva."), _("Em Letras também tem gente que gosta de frase curta. Eu, por exemplo."), _("Minha leitura me espera. Até!")),
        "st_npc_rayane": (_("Você responde pedalando?"), _("Nem pensar! Paro a bicicleta primeiro. Se eu demorar, devo estar subindo uma ladeira 😅"), _("A tela já é trincada. Não vou acrescentar o resto do celular à coleção."), _("Vou guardar o telefone e seguir. Até!")),
        "st_npc_italo": (_("Já se acostumou a conversar com tanta gente nova?"), _("Tô me acostumando. Ainda confundo prédio com nome de matéria. Mas no celular eu já salvo os nomes."), _("Vc tb pensa melhor escrevendo? Eu às vezes prefiro. Falando na hora, esqueço o que ia perguntar."), _("Vou procurar minha sala. Até!")),
        "favor_helena": (_("Pode conversar fora da optativa?"), _("Pode. Prometo não dar nota para a sua saudação. Nem para a pontuação, se eu conseguir me controlar."), _("Gosto de ouvir o que as pessoas foram ver sem obrigação de fazer relatório depois."), _("Vou sair da mesa um pouco. Até!")),
        "favor_nara": (_("Você também desenha enquanto troca mensagem?"), _("Às vezes. Se sair uma ave no canto do papel, não quer dizer que eu deixei de escutar."), _("Tenho um monte de desenho no verso de lista. Ninguém encomendou nenhum."), _("Vou voltar ao meu papel. Até!")),
        "favor_sergio": (_("Seu celular também é balcão?"), _("É telefone primeiro. Se eu começar a te oferecer um armário sem você pedir, pode me interromper."), _("Gosto das histórias dos objetos. Mas não preciso vender um para ter conversa."), _("Vou fechar uma gaveta aqui. Até depois.")),
        "favor_malu": (_("Pode conversar sem ser sobre treino?"), _("Claro. De vez em quando eu até sento pra conversar, acredita?"), _("Se aparecer mochila ocupando o banco, o problema é comigo, não com o banco."), _("Vou fazer minha pausa sentado. Até!")),
        "favor_aline": (_("Tem espaço para uma conversa sem escala?"), _("Tem, e eu estou precisando. Aqui ninguém ganha uma função só por dizer oi."), _("Se eu começar a contar tesouras, me lembra que já saí do Centro."), _("Vou guardar o barbante por hoje. Até!")),
        "favor_bento": (_("Você é sempre acompanhado pelo Pingo?"), _("Nem sempre. Às vezes ele fica no sofá e eu é que pareço ter perdido meu acompanhante."), _("Posso falar de outras coisas. Mas, se eu sumir no meio, pode ter sido pedido de passeio."), _("Vou ver se o sofá me devolve meu lugar. Até!")),
        "favor_nina": (_("Podemos conversar sem experimentar roupa?"), _("Podemos! Hj só quero uma roupa confortável pra sentar e ficar de papo com vc"), _("E pode perguntar o que eu acho. Só não precisa transformar cada careta numa ficha."), _("Vou sair para escolher meu próprio tecido. Até!")),
        "favor_nair": (_("Pode conversar sem levar nada para trocar?"), _("Pode conversar, sim. Nasci em Feira de Santana e minha irmã ainda mora lá. A gente troca foto das coisas que conserta."), _("Mostrei a ela o rádio por chamada de vídeo. Agora quer ver a feira toda 🙂"), _("Vou negociar com o rádio. Até, meu bem.")),
        "favor_lia": (_("Pode conversar sem estar na cozinha?"), _("Por favor. Gosto da cozinha, mas também gosto de sair dela antes de todo mundo terminar de comer."), _("Se eu falar de comida, é por vontade. Hoje ninguém me escalou para o molho."), _("Vou aproveitar minha pausa. Até!")),
        "favor_guto": (_("Você tem assunto sem convidar mais seis pessoas?"), _("Tenho. Esta conversa é para duas, conferi! Se eu convidar mais alguém, pergunto antes."), _("Estou aprendendo que dá para chamar alguém só para conversar, sem panela no meio."), _("Vou ler um pouco. Até depois!")),
        "favor_celina": (_("Dá para conversar sem testar o projetor?"), _("Dá, sim. Hoje eu queria só conversar sobre um filme sem ter que preparar a sessão."), _("Gosto de ouvir o que ficou depois da sessão, até quando não foi o que eu esperava."), _("Vou guardar os cabos. Até!")),
        "favor_ademar": (_("Podemos conversar sem ensaiar uma fala?"), _("Ainda bem. Prefiro começar a conversar e ver onde o assunto vai dar."), _("Não precisa começar com 'no seu tempo'. Eu também estive na rua hoje."), _("Vou dar uma volta por aqui. Até.")),
        "favor_dora": (_("Você tira folga da montagem?"), _("Tiro. Nesses dias eu consigo olhar uma parede sem calcular quantas obras cabem."), _("Às vezes só quero ver o que outra pessoa colocou e ficar quieta um pouco."), _("Vou olhar o céu antes de pensar no varal. Até.")),
        "favor_iara": (_("Você olha o mundo sem enquadrar?"), _("Tento. Às vezes eu reparo num risco de luz e já imagino a foto, mas deixo a câmera na bolsa."), _("Tenho um monte de imagens que só ficaram comigo. Não estraga nada não fotografar."), _("Vou abrir a janela de verdade. Até!")),
        "copa_tomas": (_("Dá para falar sem conferir a reserva do campo?"), _("Dá! Se eu começar a organizar o jogo de novo, me avisa. Às vezes só quero assistir tb"), _("Tem partida que eu acompanho sem saber a classificação. Só pela jogada."), _("Vou procurar uma sombra fora da lateral. Até.")),
        "copa_danilo": (_("Aqui também precisa conferir documento?"), _("Não, seu oi já veio completo. Depois de uma rodada eu gosto de conversar sem separar pilha de papel."), _("Às vezes demoro a responder porque ainda estou guardando tudo. É pausa, não pendência sua."), _("Vou guardar os papéis. Até!")),
        "copa_renato": (_("Mensagem sua sempre vira aviso no grupo?"), _("Esta não! Esta é só para você. Eu acho."), _("Se eu começar a narrar sua resposta como gol, pode pedir silêncio."), _("Vou largar o celular um pouco. Até!")),
    }
    for _cid, (_pergunta, _resposta, _continuacao, _tchau) in _CHAT_APRESENTACOES.items():
        CHAT_ROTEIROS[_cid] = [_chat_assunto("apresentacao", _pergunta, _resposta, _continuacao, _tchau)]

    # Retomadas não concluem favores nem garantem convites, sala ou adoção.
    _CHAT_OPCIONAIS = {
        "npc_roommate": [
            (_("Como vai a vida na república?"), _("Achei um pote sem tampa e uma tampa sem pote. Não servem um no outro, já tentei"), _("Dividir geladeira é isso: vc guarda meio queijo e acha um terço 😂")),
            (_("Você confia mesmo na sua planilha?"), _("Confio! Ela é feia, mas não inventa nada"), _("Tem até uma linha chamada \"sei lá\". Esse mês o sei lá tá alto")),
            (_("Qual seu programa de baixo orçamento?"), _("Pastel e volta a pé. Se chover, só o pastel"), _("Na volta eu pego outra rua e finjo q é outro passeio")),
        ],
        "saude_npc_recepcao": [
            (_("Como você prefere que eu fale com você no ambulatório?"), _("Se tiver gente esperando, pergunta antes se dá. Às vezes eu fico quieta porque estou procurando uma ficha."), _("Por aqui eu respondo depois. Não manda nome de paciente para abreviar a história.")),
            (_("O que faz depois do expediente?"), _("Gosto de ir à feira antes de voltar. Muda o barulho e ninguém pede que eu encontre uma ficha."), _("Nem sempre. Às vezes é só uma fruta. Tem dia que eu só quero sair de trás do balcão.")),
            (_("Você gosta de dias movimentados?"), _("Gosto de conversar. Gosto menos quando chamam correria de animação."), _("Meu intervalo preferido tem cadeira e uma conversa que pode ficar para amanhã.")),
        ],
        "saude_npc_ivo": [
            (_("Como prefere que a gente se encontre de novo?"), _("Um oi já está bom. Não precisa perguntar da minha saúde toda vez que me encontra."), _("Se eu quiser contar alguma coisa, conto. Se quiser falar do jogo, aí você se prepare.")),
            (_("E o seu time?"), _("Pergunta perigosa. Eu começo dizendo que não vou mais assistir e já estou procurando a transmissão."), _("Torcer é ter assunto até quando a gente devia ficar quieto. Hoje fico com a resenha.")),
            (_("Você gosta de passear por aqui?"), _("Gosto de um banco com gente passando. Depois de um tempo eu já reconheço quem sempre vai com pressa."), _("Hoje eu não tenho nada de importante para observar. Isso também é bom.")),
        ],
        "saude_npc_celia": [
            (_("O que ajuda na hora de conversar com você?"), _("Não precisa falar como se eu fosse criança. Só deixa eu terminar de ler antes de trocar a tela."), _("Perguntar onde eu parei ajuda mais do que segurar meu dedo e escolher por mim.")),
            (_("Você gosta de ler no celular?"), _("De mensagem eu gosto. Se o texto é comprido, apoio o celular e leio de mais longe."), _("E gosto de reler com calma. Quando a tela pula sozinha, eu me perco e começo tudo de novo.")),
            (_("Qual é uma pausa boa para você?"), _("Cadeira perto da janela e tempo para terminar uma história. Não uma lista de recomendações."), _("Se tiver alguém para contar o final comigo, melhor. Mas sem contar antes que eu chegue lá.")),
        ],
        "st_npc_joana": [
            (_("Que conversa você quer ter fora dos testes?"), _("Uma que não comece com 'já que você usa leitor de tela'. Também sei falar de livro ruim."), _("Se eu achar uma interface ruim, aviso quando estiver a fim. Hoje não abri expediente.")),
            (_("O que você anda lendo?"), _("Contos. Gosto da falta de espaço para enrolação. Um parágrafo pode mudar toda a história."), _("Às vezes volto para ouvir a primeira frase de novo. Boa abertura aguenta saber o final.")),
            (_("Você toparia um clube de leitura?"), _("Toparia se pudesse discordar sem pedir desculpa. E se o arquivo chegasse antes do encontro."), _("Camisa eu deixo para a outra parte do clube. Eu quero é o livro.")),
        ],
        "st_npc_rayane": [
            (_("O que você quer fazer fora do clube?"), _("Pedalar sem mochila de entrega. A mesma rua fica diferente quando não tem prazo na chegada."), _("Só não vou prometer passeio por mensagem. Preciso ver o dia e a energia das pernas.")),
            (_("Você pedala por gosto também?"), _("Sim! Mas tem diferença entre escolher uma volta e fazer mais uma entrega."), _("Gosto de parar para olhar a água sem conferir se chegou pedido. Esse trecho é meu.")),
            (_("A camisa do clube é assunto sério?"), _("Seríssimo. Passo a graduação inteira com camisa de evento que não escolhi. Nessa eu quero dar palpite."), _("Tem que ser confortável e dar para usar sem explicar meia hora de aplicativo.")),
        ],
        "st_npc_italo": [
            (_("Como está descobrindo o campus?"), _("Pergunto onde fica uma sala e descubro três atalhos que só funcionam para quem já sabe o caminho."), _("Ainda prefiro uma placa boa a alguém dizendo 'é só seguir'. Mas aceito a companhia.")),
            (_("O caderno continua na mochila?"), _("Continua. Tem conta, mapa e uma lista de coisas que eu ainda não achei no mercado."), _("Não é sistema alternativo de nada. Às vezes eu só preciso não esquecer um número.")),
            (_("O que você faz para descansar da Engenharia?"), _("Procuro uma partida ou sento com meus primos. Conversar sem acertar resposta já descansa."), _("E olho camisa de time. Nessa matéria eu cheguei sabendo algumas coisas.")),
        ],
        "favor_helena": [
            (_("O que gosta de ver quando visita uma mostra?"), _("Gosto de descobrir uma tentativa. A pessoa não precisa ter vencido alguma coisa para me interessar."), _("Se houver um desenho que ficou pelo caminho, geralmente é ali que eu paro.")),
            (_("Você consegue olhar sem corrigir?"), _("Consigo. Fico desconfiada quando começo uma visita procurando o que falta em vez do que está diante de mim."), _("Na optativa eu preciso avaliar. Numa galeria posso simplesmente gostar e continuar andando.")),
            (_("O que leva para um café?"), _("Um caderno pequeno. Não para trabalhar escondido; para não escrever na margem do guardanapo de alguém."), _("Às vezes nem abro. Se a conversa está boa, o caderno fica na bolsa.")),
        ],
        "favor_nara": [
            (_("Como você quer apresentar seu trabalho agora?"), _("Quero mostrar as histórias pequenas também. Gosto da arara, mas não é o meu único endereço."), _("Quero que a pessoa olhe a placa e saiba que a arara é minha. E que tem mais história ali. Só não sei ainda como escrever isso.")),
            (_("Por que desenhar casas?"), _("Porque uma janela acesa já inventa metade de uma história. Eu faço perguntas para as que não posso abrir."), _("Não quero explicar quem mora ali. Gosto do tanto que não sei.")),
            (_("Você guarda impressão que sai torta?"), _("Algumas. Tem erro que me irrita na terça e me dá uma ideia na sexta."), _("Não guardo tudo como se fosse descoberta. Senão fico sem espaço para pôr o papel novo.")),
        ],
        "favor_sergio": [
            (_("O que você mais gosta nas peças da galeria?"), _("Ver uma coisa ganhar outro uso sem fingir que acabou de sair da fábrica."), _("As marcas também contam. Só precisam ser mostradas antes de alguém atravessar a cidade para ver.")),
            (_("Você leva trabalho para casa?"), _("Às vezes levo uma gaveta, o que é bem literal. Estou tentando levar menos."), _("Tenho uma cadeira lá que ninguém pode comprar. Preciso de pelo menos um móvel que não seja anúncio.")),
            (_("Você prefere restaurar ou procurar peças?"), _("Procurar me dá surpresa. Restaurar me obriga a ficar com a surpresa até entender."), _("Gosto dos dois. Mas tem tarde em que só quero fechar a loja e olhar outras vitrines.")),
        ],
        "favor_malu": [
            (_("E aquela recepção da academia?"), _("Continua sendo lugar de perguntar antes de chegar ao grupo. Pelo telefone não vou prometer vaga que não conferi."), _("Pode vir só pra conversar. O banco foi comprado pra sentar. A turma das mochilas é que discorda.")),
            (_("Você passeia na orla para treinar?"), _("Também passeio para ver a água. Se toda volta virar treino, até o descanso ganha uniforme."), _("Gosto de sentar olhando o movimento sem contar repetição nenhuma.")),
            (_("Você se interessa por outra coisa além de exercício?"), _("Por comida, filme e conversa que não começa com 'qual série eu faço'. Sou uma pessoa de interesses vastíssimos."), _("E gosto de ver gente dançando só por gostar da música. Sem minha opinião de instrutor no meio.")),
        ],
        "favor_aline": [
            (_("O que ficou da manhã de oficinas?"), _("Aprendi a anotar o que a gente fez e o que ficou no papel. Senão, daqui a pouco eu tô contando de uma oficina que nem aconteceu."), _("Se quiser rever os combinados, a gente olha lá no Centro. Aqui também posso falar do meu caderno.")),
            (_("O que você faz quando não está no Centro?"), _("Gosto de visitar galeria e escolher uma coisa para olhar devagar. Sem calcular quantas pessoas cabem na sala."), _("Hoje eu queria sair sem levar fita adesiva na bolsa. Vamos ver se consigo.")),
            (_("Como seria um caderno só seu?"), _("Amarelo, meio torto, com páginas que eu não precise reservar para ninguém."), _("Não quero transformar todo interesse em oficina. Posso fazer uma capa só porque gostei da cor.")),
        ],
        "favor_bento": [
            (_("Como você prefere conversar sobre os animais?"), _("Com pergunta antes de promessa. Conhecer por uma foto não confirma visita nem adoção."), _("E, se você quiser falar comigo de outro assunto, o Pingo não exige ser pauta.")),
            (_("O que você observa num passeio?"), _("O Pingo lê o mesmo canto como se tivesse saído edição nova. Eu acabo reparando no que mudaram na calçada."), _("Tem dia em que sair com ele me faz olhar para a rua numa velocidade melhor.")),
            (_("Você faz alguma coisa sem companhia de bicho?"), _("Vou ver a água e sento um pouco. Às vezes esqueço de fazer isso até alguém me perguntar."), _("Gosto de ficar quieto sem ter de explicar se estou triste. Às vezes é só uma pausa.")),
        ],
        "favor_nina": [
            (_("O que achou de poder parar a prova da peça?"), _("Foi bom poder dizer onde puxava sem precisar ficar vestida até alguém terminar de anotar."), _("Também quero poder olhar tecido sem me transformar em demonstração. Gosto da parte de escolher.")),
            (_("Que tecido você escolheria para você?"), _("Quero sentir antes de decidir. Na foto eu escolho pela cor e depois descubro que a peça quer brigar com meu braço."), _("Gosto de cor forte, mas não de passar o dia ajeitando a roupa. Quero esquecer dela um pouco.")),
            (_("Qual seria um passeio sem prova de roupa?"), _("Café, uma volta e talvez um filme. Nada que precise me pedir para levantar o braço três vezes."), _("Posso implicar com o figurino do filme por vontade própria. A diferença é ótima.")),
        ],
        "favor_nair": [
            (_("Você sempre deixa olhar sem levar?"), _("Claro. Pode achar bonito e deixar aqui, viu? Não precisa levar nada."), _("Se tiver empréstimo, a gente combina. Se for só uma conversa, ela já aconteceu inteira.")),
            (_("O rádio acertou a estação?"), _("Acertou uma que eu não pedi. Estamos num acordo em que eu rodo o botão e ele dá a última palavra."), _("Tem tarde que deixo quieto. Um pouco de ruído não impede toda conversa.")),
            (_("Qual objeto você não põe para trocar?"), _("Tem uma xícara lascada que eu uso para separar botões. Não vale um café, mas vale o meu canto."), _("Não é que tudo antigo precise de discurso. Algumas coisas só cabem bem na nossa mão.")),
        ],
        "favor_lia": [
            (_("Como você prefere combinar outra refeição?"), _("Antes de chamar mais gente, me diz o que cada um vai trazer. Nada de 'a gente vê' dessa vez"), _("Não precisamos marcar nada agora. Conversar não te coloca automaticamente com uma faca na mão.")),
            (_("Você cozinha só o que sabe fazer?"), _("Às vezes experimento. Só não no dia em que me avisam de repente que vêm sete pessoas."), _("Gosto de tentar uma receita para mim sem virar responsável pelo jantar de todo mundo.")),
            (_("O que faz quando sai da cozinha?"), _("Caminho ou fico conversando num banco. Adoro lugar onde eu não conheço a localização da esponja."), _("Dá uma paz não enxergar uma panela esperando minha atenção no canto.")),
        ],
        "favor_guto": [
            (_("Como você pensa nos próximos convites?"), _("Quero perguntar primeiro o que a pessoa topa. 'Vai lá' não cozinha, não compra e não lava."), _("Dá para aprender isso sem parar de gostar de juntar gente. Só preciso pôr menos gente no automático.")),
            (_("O que você está lendo?"), _("Um livro que eu levo para a praça e leio devagar porque fico olhando o movimento."), _("Gosto de conto engraçado que termina com um desconforto pequeno. Dá assunto sem precisar fazer debate.")),
            (_("Qual filme você escolhe para ver com companhia?"), _("Um que eu ainda não vi. Se já sei tudo, fico com vontade de explicar antes da hora."), _("Prometo resistir à frase 'presta atenção nessa parte'. Se eu esquecer, pode me cutucar.")),
        ],
        "favor_celina": [
            (_("O que você confere primeiro numa sessão?"), _("A cópia que realmente chegou. Minha lembrança de um filme não é uma versão disponível para projetar."), _("Gostar de um final não faz ele aparecer no arquivo. Essa é a parte menos poética do cineclube.")),
            (_("Você revê filmes por vontade ou trabalho?"), _("Pelos dois. Mas gosto de rever depois, sentada em outra cadeira, sem ficar procurando onde passar o cabo."), _("Às vezes escuto uma risada atrás e descubro uma cena que nem tinha achado engraçada.")),
            (_("Você consegue só assistir em outro cinema?"), _("No começo olho a luz, o som, a saída. Depois tento devolver o trabalho para quem está trabalhando."), _("Quando consigo esquecer a prancheta imaginária, a sessão fica muito melhor.")),
        ],
        "favor_ademar": [
            (_("O que é bom combinar antes de uma conversa no cinema?"), _("Se querem que eu fale, gosto de saber. E gosto de poder sentar só para ouvir também."), _("Pode. Às vezes eu só quero sair de casa e ouvir a conversa.")),
            (_("O que você reparou na rua hoje?"), _("Num banco que agora pega sombra mais cedo. Mudei meu caminho por causa dele."), _("Não preciso estar comparando com antigamente toda hora. Hoje a sombra já deu assunto.")),
            (_("Que filme você escolheria agora?"), _("Um que eu ainda não conheço. Já tenho lembrança suficiente para levar para a sessão."), _("Se for comédia, melhor ainda. Gosto de rir sem precisar explicar o motivo para a fileira inteira.")),
        ],
        "favor_dora": [
            (_("O que mais ocupa você num varal?"), _("Ouvir quem fez e quem vai olhar. A montagem não pode parecer pronta se metade precisa ficar protegida."), _("Gosto de conversar antes de escolher posição. Depois que a gente pendura, parece que a decisão era óbvia.")),
            (_("Você vai à feira só para procurar material?"), _("Não. Gosto de encontrar uma coisa que eu não estava precisando e poder deixá-la lá."), _("Às vezes volto só com uma história que alguém contou junto da mesa. A sacola agradece.")),
            (_("Você prefere montar ou visitar uma exposição?"), _("Visitar sem ser chamada para salvar a parede. Dá para demorar numa obra sem olhar o relógio da equipe."), _("Se eu gostar da disposição, tento lembrar por quê. Se não lembrar, também não preciso escrever ata.")),
        ],
        "favor_iara": [
            (_("Por que você queria as três imagens juntas?"), _("Porque é o dia mudando. Uma sozinha pode ser bonita, mas já conta outra coisa."), _("Ainda posso gostar de uma cópia separada. Só quero decidir para que ela está sendo mostrada.")),
            (_("Você abre a janela quando não fotografa?"), _("Abro! Minha mãe desconfia porque nas fotos ela vira uma coleção de cortinas."), _("Gosto do barulho da rua quando ainda não escolhi que parte vou olhar.")),
            (_("Você fotografa todo passeio?"), _("Não. Às vezes levo a câmera e nem tiro da bolsa. Aproveito o passeio do mesmo jeito"), _("E nem toda foto precisa sair do meu caderno. Escolher não mostrar também faz parte.")),
        ],
        "copa_tomas": [
            (_("Como separar uma conversa de uma inscrição?"), _("Pelo combinado. Mandar um oi não reserva campo nem confirma time, felizmente."), _("Se houver pedido, Danilo precisa conferir e eu preciso confirmar o espaço. Aqui podemos só conversar.")),
            (_("Você ainda joga?"), _("Quando o joelho e a organização deixam. Tem dia em que ver uma boa troca de passes já basta."), _("Só não quero passar a partida toda fiscalizando até quando estou fora de serviço.")),
            (_("Qual seu melhor lugar no Aterro?"), _("Um pedaço de sombra de onde eu vejo o campo sem ficar no caminho de quem joga."), _("Levo água e deixo a prancheta guardada. Senão alguém encontra uma função para mim.")),
        ],
        "copa_danilo": [
            (_("Você consegue deixar uma pendência para depois?"), _("Se estiver anotada e avisada, consigo. O ruim é a pessoa achar que recebeu confirmação quando eu só recebi o papel."), _("Nesta conversa não tem uma inscrição escondida. Você pode falar sem entrar numa fila.")),
            (_("Você gosta mais do jogo ou da conversa depois?"), _("Da conversa depois, quando ainda lembram da jogada e ninguém concorda sobre o tamanho do gol."), _("Gosto de ouvir as versões. Na súmula eu preciso ser mais chato, infelizmente.")),
            (_("Como você descansa de organizar?"), _("Com uma coisa que eu possa terminar sozinho. Arrumar uma gaveta, ler um capítulo."), _("É bom quando não preciso esperar a resposta de mais três pessoas para fechar a noite.")),
        ],
        "copa_renato": [
            (_("O que você gosta de avisar fora do grupo?"), _("Uma coisa de cada vez, para a pessoa certa. Parece simples até eu escrever três parágrafos para dizer onde é a entrada."), _("Mensagem pessoal não vira autorização para publicar. O grupo que cuide da própria curiosidade.")),
            (_("Você narra jogo por diversão?"), _("Narro, mas gosto mesmo da resenha quando uma jogada pequena vira história enorme."), _("Estou tentando não chamar todo chute de histórico. Senão acaba o vocabulário na primeira rodada.")),
            (_("Você guarda fotos das partidas?"), _("Guardo as que combinaram comigo. Também gosto de uma imagem do campo vazio antes de começar."), _("Tem expectativa ali sem precisar transformar todo mundo que passou em personagem do grupo.")),
        ],
    }
    _CHAT_RETORNOS_FAVORES = {"favor_nara": ["portfolio","preparar"],"favor_sergio": ["catalogo","preparar"],"favor_malu": ["academia","preparar"],"favor_aline": ["voluntariado","retorno"],"favor_bento": ["animais","preparar"],"favor_nina": ["concurso_joice","preparar"],"favor_nair": ["feira","preparar"],"favor_lia": ["jantar","preparar"],"favor_guto": ["jantar","preparar"],"favor_celina": ["cineclube","preparar"],"favor_ademar": ["cineclube","preparar"],"favor_dora": ["varal_chuva","preparar"],"favor_iara": ["varal_chuva","preparar"]}
    for _cid, _conversas in _CHAT_OPCIONAIS.items():
        for _i, (_pergunta, _resposta, _continuacao) in enumerate(_conversas):
            _gates = {}
            if _i == 0 and _cid in _CHAT_RETORNOS_FAVORES:
                _gates = dict(zip(("favor", "etapa"), _CHAT_RETORNOS_FAVORES[_cid]))
            CHAT_ROTEIROS[_cid].append(_chat_assunto(("retomada" if _i == 0 else "pessoal_" + str(_i)),
                _pergunta, _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3], **_gates))

    _CHAT_SEMANAS = {
        "developer_ai": [
            (_("Qual ideia ficou só no caderno?"), _("Uma lista que recomenda o que eu já gosto. Percebi que ela era ótima em nunca me surpreender."), _("Guardei o desenho mesmo assim. Ficou bonito, vai.")),
            (_("Você faz algo sem recomendação automática?"), _("Escolho música pelo nome da faixa às vezes. O resultado é meio loteria, mas a loteria é minha."), _("Gosto de encontrar alguma coisa que eu não teria procurado.")),
            (_("Como é a sua pausa do almoço?"), _("Tento deixar o celular virado para baixo. Às vezes lembro que tenho comida antes de ter uma resposta."), _("O mundo aguenta uns minutos sem a minha próxima hipótese.")),
            (_("O que te anima em aprender uma coisa nova?"), _("O começo, quando ainda faço perguntas muito simples. Depois tento não perder o direito de fazê-las."), _("É bom ter alguém que aguente ouvir 'mas por quê?' sem achar afronta.")),
            (_("Você gosta de desenhar as ideias?"), _("Gosto. Minha seta faz curva até eu perceber que não sei onde queria chegar."), _("Tem desenho que esclarece. Tem desenho que denuncia. Os dois servem.")),
            (_("Você conversa com gente de outras áreas?"), _("Adoro! O difícil é ouvir até o fim sem já pensar nos dados 😅"), _("A pessoa não precisa sair da conversa com um modelo meu. Às vezes eu saio com uma pergunta dela.")),
            (_("O que você faria numa tarde sem prazo?"), _("Provavelmente inventaria um projeto curto e precisaria de alguém para me tirar de casa."), _("Estou ensaiando deixar a tarde sem projeto. Parece uma habilidade mais difícil.")),
            (_("Vai guardar algum hábito destas semanas?"), _("Quero guardar o de anotar sem prometer executar na mesma hora."), _("Minha lista ficou menos impressionante e muito mais possível de viver.")),
        ],
        "developer_requirements": [
            (_("Como foi começar na sua área?"), _("No começo eu queria fazer a pergunta perfeita. Acabava ouvindo pouco a resposta."), _("Hoje deixo uma pergunta mudar o caminho. Sem perder de vista por que estamos conversando.")),
            (_("Você gosta de caderno novo?"), _("Gosto, até precisar escrever na primeira página. Depois da primeira rasura melhora muito."), _("Um caderno usado me intimida menos que uma folha impecável.")),
            (_("O que você faz quando perde o fio?"), _("Peço para a pessoa voltar um pouco. Já tentei disfarçar e fiz perguntas para outra história."), _("Uma pausa pequena costuma poupar uma confusão bem maior.")),
            (_("Seu café tem hora marcada?"), _("Devia ter, mas eu deixo esfriar enquanto converso. Às vezes a caneca só participa da reunião."), _("Estou tentando terminar uma xícara antes de abrir outra conversa.")),
            (_("Você consegue descansar sem planejar?"), _("Preciso tentar de propósito. Se anoto três objetivos para a folga, percebo que passei do ponto."), _("Gosto de caminhar até algum lugar sem já decidir o caminho da volta.")),
            (_("O que deixa uma conversa boa?"), _("Ter espaço para dizer 'não entendi' sem todo mundo se apressar para encerrar."), _("Não precisa sair em acordo. Às vezes basta conseguir explicar a diferença.")),
            (_("Tem pergunta de que você se arrepende?"), _("Das que eu fiz só para ouvir a resposta que já esperava."), _("Hoje tento ouvir também o que atrapalha meu plano bonito. É onde a conversa começa.")),
            (_("O que você gostaria de levar destas semanas?"), _("O hábito de perguntar antes de preencher a resposta de outra pessoa."), _("E alguma conversa que não precise continuar no formato de reunião.")),
        ],
        "developer_coding": [
            (_("Você cozinha seguindo receita?"), _("Na primeira vez, tento. Na segunda começo a trocar coisa e digo que lembro da primeira."), _("O molho costuma me lembrar de que memória não é medida.")),
            (_("Você gosta de trabalhar em silêncio?"), _("Gosto de poder escolher. Silêncio obrigatório também vira uma forma de barulho."), _("Quando preciso me concentrar, prefiro avisar a parecer que estou ignorando alguém.")),
            (_("Qual é uma pergunta difícil de responder?"), _("'É só uma alteração pequena?' Me mostra a alteração primeiro. Pequena pra quem?"), _("Se a pessoa aceita esperar enquanto olho, a conversa já começa melhor.")),
            (_("Como você decide a hora de parar?"), _("Hoje eu tento parar antes de ficar irritado com uma linha inocente."), _("A linha geralmente continua igual amanhã. Eu é que volto diferente.")),
            (_("Você sente falta de algum hábito antigo?"), _("De almoçar longe da mesa. Parece pequeno, mas devolvia o resto da tarde para mim."), _("Estou tentando recuperar sem transformar isso num novo sistema de controle.")),
            (_("Você prefere explicar ou mostrar?"), _("Mostrar e deixar a pessoa mexer. Explicando eu pulo etapas que minhas mãos já decoraram."), _("Quando alguém para num lugar que eu nem vi, descubro o que eu estava omitindo.")),
            (_("Você começa muitos projetos por diversão?"), _("Começo. Termino os que ainda me divertem depois da parte em que escolho o nome."), _("Tenho pastas que são só um nome bom. Já aceitei a função decorativa.")),
            (_("Como você gostaria de encerrar este período?"), _("Sem prometer que ninguém mais terá dúvida. Quero deixar espaço para a próxima pergunta."), _("E chegar em casa a tempo de fazer um jantar sem pressa.")),
        ],
        "developer_management": [
            (_("Você já se perdeu na própria agenda?"), _("Já marquei tempo para organizar a agenda e ocupei esse horário com outra reunião."), _("Agora tento respeitar as janelas vazias como se tivessem alguém esperando. Eu, no caso.")),
            (_("Como você escolhe o almoço?"), _("Pelo tempo que posso sentar, não só pelo tempo que a comida leva para chegar."), _("Tem dia que o melhor prato é o que me deixa terminar a conversa.")),
            (_("Qual convite você gosta de receber?"), _("Um que diga o que vai acontecer e deixe eu recusar sem explicar o mês inteiro."), _("Fica muito mais fácil topar outro dia quando o primeiro não vira dívida.")),
            (_("Você consegue mudar um plano sem culpa?"), _("Fica mais fácil quando aviso cedo. Prefiro contar que o plano mudou a esconder isso só pra parecer organizado."), _("O que incomoda é deixar outra pessoa fazendo conta com uma certeza que eu já perdi.")),
            (_("Tem alguma coisa que você não põe no calendário?"), _("A vontade de conversar no corredor. Se eu marcar quinze minutos para espontaneidade, alguém vai rir."), _("Provavelmente eu mesmo. Ainda bem.")),
            (_("Como você reage a uma semana cheia?"), _("Vejo o que dá pra tirar. Antes eu só tentava fazer tudo mais depressa."), _("Não ganho uma noite extra só porque consegui colorir o calendário.")),
            (_("O que você gosta de fazer sem coordenar?"), _("Ir num passeio que outra pessoa marcou. Dá vontade de conferir tudo mesmo assim."), _("Aí tento só levar água e fazer companhia.")),
            (_("Vai fazer planos para depois?"), _("Vou, mas quero primeiro terminar o que está acontecendo. Também cabe comemorar sem já marcar a próxima coisa."), _("Estas semanas podem acabar sem a nossa conversa ganhar prazo de validade.")),
        ],
        "developer_quality": [
            (_("Você aprende bem ouvindo?"), _("Aprendo melhor quando posso tentar e explicar onde me perdi. Ouvindo, às vezes concordo cedo demais."), _("Tento lembrar disso quando sou eu que estou mostrando alguma coisa.")),
            (_("Qual dúvida você gosta de ouvir?"), _("A que começa com um exemplo. Não porque a pergunta precise estar pronta, mas porque aí consigo entrar nela."), _("Pode ser um exemplo bem simples. A dúvida não precisa impressionar.")),
            (_("Você também adia coisas?"), _("Adio escolher livro. Vou separar um e termino lendo a contracapa de seis."), _("Estou aprendendo a deixar os outros cinco sem parecer que perdi uma oportunidade.")),
            (_("Você prefere companhia numa caminhada?"), _("Se a pessoa topar andar sem transformar cada silêncio numa pergunta, sim."), _("Tem conversa que volta melhor depois de olhar uma esquina.")),
            (_("Como você diz que não sabe?"), _("Assim mesmo, e tento não emendar uma resposta inventada para aliviar o desconforto."), _("Às vezes eu sei o próximo lugar onde procurar. Isso já é uma ajuda honesta.")),
            (_("O que você faz quando um exemplo não ajuda?"), _("Troco. Não quero que a pessoa passe o resto da tarde tentando provar que o exemplo era bom."), _("Gosto de escutar a outra explicação. Pode ficar melhor que a minha.")),
            (_("Você guarda perguntas antigas?"), _("Guardo algumas para lembrar que já precisei aprender aquilo. Evita impaciência com quem está chegando."), _("E tem pergunta antiga que continua ótima porque eu ainda não sei responder direito.")),
            (_("O que você quer lembrar deste período?"), _("As vezes em que conseguimos conversar sobre uma dúvida sem transformar a pessoa no problema."), _("E os intervalos em que ninguém precisava ensinar nada.")),
        ],
        "developer_project": [
            (_("Qual banco de praça passa na sua avaliação?"), _("O que não me põe olhando direto para o sol. O encosto vem logo depois."), _("Uma árvore por perto resolve muita discussão que a pintura do banco não resolve.")),
            (_("Você gosta de montar coisas em casa?"), _("Às vezes. Demoro mais escolhendo onde pôr do que apertando parafuso."), _("O lugar continua importando depois que a empolgação de montar acaba.")),
            (_("Você fala pouco por escolha?"), _("Em geral, sim. Mas também preciso de tempo para perceber o que quero perguntar."), _("Se a conversa já tiver ido embora quando eu chegar lá, anoto para depois.")),
            (_("Como é um passeio bom?"), _("Tem onde parar. Não preciso fazer um circuito completo para achar que valeu."), _("Gosto de poder mudar o percurso por causa de uma sombra.")),
            (_("Você prefere desenho no papel ou na tela?"), _("Papel quando ainda não sei. A tela deixa minhas linhas inseguras com aparência de certeza."), _("Depois eu passo o que precisa ser compartilhado. A folha guarda a tentativa.")),
            (_("Você muda de opinião fácil?"), _("Não sei se fácil. Mudo melhor quando consigo ver o que eu estava deixando de fora."), _("Às vezes fico quieto porque estou fazendo essa mudança, não porque terminei a conversa.")),
            (_("O que você observa num lugar novo?"), _("Como as pessoas entram, param e saem. Depois descubro que já estou procurando um banco."), _("Tenho preferências muito consistentes para alguém que fala em alternativas o dia inteiro.")),
            (_("Quer fazer alguma coisa depois destas semanas?"), _("Dar uma volta sem usar o passeio como metáfora de arquitetura."), _("E sentar. Já deve ter ficado claro.")),
        ],
        "developer_security": [
            (_("Você escuta música no caminho?"), _("Na ida, às vezes. Na volta gosto de ouvir a rua e perceber que saí do escritório."), _("Não é uma regra para os outros. É só a forma que encontrei de chegar em casa.")),
            (_("O que você faz numa fila?"), _("Tento não ocupar a fila inteira com a minha pressa. Nem sempre consigo."), _("Quando levo um livro pequeno, a espera muda de tamanho.")),
            (_("Você gosta de conversar por mensagem?"), _("Gosto de poder terminar a frase antes de enviar. Falando eu também demoro, mas aí ninguém vê o rascunho."), _("Se eu responder curto, não quer dizer que achei sua pergunta sem valor.")),
            (_("Como você escolhe uma leitura?"), _("Por curiosidade e por caber na bolsa. Livro bom que fica em casa não me ajuda no ônibus."), _("Às vezes escolho um que eu consigo largar entre dois pontos sem perder a história.")),
            (_("Você consegue deixar o celular de lado?"), _("Consigo quando aviso que vou ficar fora. Aí não preciso conferir se alguém já está preocupado."), _("Uma pausa não precisa parecer desaparecimento.")),
            (_("O que te faz confiar numa conversa?"), _("A pessoa conseguir dizer o que não quer contar sem a conversa virar interrogatório."), _("Também gosto quando o outro respeita uma resposta que não veio na hora.")),
            (_("Você prefere manhã ou noite?"), _("O trecho em que a rua muda de barulho. Nem sempre cabe no meu horário, então aproveito quando dá."), _("Às vezes são cinco minutos. Não preciso transformar em ritual complicado.")),
            (_("O que gostaria de conservar desta convivência?"), _("A liberdade de perguntar e de pôr um limite sem estragar a conversa."), _("Também cabe seguir conversando sem um assunto de trabalho para justificar.")),
        ],
        "developer_test": [
            (_("Você joga para ganhar sempre?"), _("No começo digo que é só por diversão. Estou tentando fazer a segunda metade da frase ser verdade."), _("Tem jogo que fica melhor quando eu paro de calcular e escuto quem está comigo.")),
            (_("O que você faz enquanto espera?"), _("Pego o celular e esqueço até o que eu tava esperando. Era melhor olhar pela janela."), _("Estou testando não preencher todos os minutos. Sem relatório do teste.")),
            (_("Você gosta de explicar um jogo novo?"), _("Gosto. O difícil é não explicar as vinte situações que ainda nem apareceram."), _("Uma rodada curta costuma valer mais que minha palestra de abertura.")),
            (_("Tem alguma habilidade em que você é iniciante?"), _("Cozinhar sem procurar o tempo exato de tudo. O fogo aparentemente não leu meu cronômetro."), _("Ainda consigo comer. Meu critério de sucesso está ficando razoável.")),
            (_("Como você lida com uma partida ruim?"), _("Depende do dia. Às vezes preciso levantar antes de chamar azar de conspiração."), _("Voltar depois funciona melhor do que disputar com a cadeira.")),
            (_("Você prefere fazer algo sozinho?"), _("Gosto de alternar. Depois de um dia inteiro respondendo, ter uma tarefa sem conversa pode ser ótimo."), _("No outro dia sinto falta de alguém comentando o que deu errado no jogo.")),
            (_("Você se cansa de ser o rápido da turma?"), _("Um pouco. Se todo mundo já espera, eu começo a correr antes de saber para quê."), _("É bom conversar com alguém que não ficou olhando a hora da minha resposta.")),
            (_("Como você quer fechar essas semanas?"), _("Sem tratar a despedida como última fase de um jogo. Tem coisa que pode continuar depois."), _("Hoje eu topo terminar devagar.")),
        ],
        "doutora_1": [
            (_("Você prefere uma pausa curta ou um passeio longo?"), _("Uma pausa que realmente caiba. Já recusei descanso possível porque estava esperando uma folga perfeita."), _("Um café sentado pode mudar uma tarde sem exigir um roteiro inteiro.")),
            (_("O que você gosta de observar na cidade?"), _("As pessoas usando os mesmos lugares de formas diferentes. Um banco vira almoço, espera ou encontro."), _("Gosto de reconhecer isso sem imaginar que sei a história inteira de ninguém.")),
            (_("Você lê fora da sua área?"), _("Leio. Preciso de páginas que não me cobrem decorar nada para o dia seguinte."), _("Conto me ajuda quando o tempo é curto. Não porque seja menor por dentro.")),
            (_("Como você se desliga depois do trabalho?"), _("Levo um tempo. Estou tentando não pedir que a primeira conversa em casa resolva todo o meu dia."), _("Uma caminhada pequena às vezes faz essa passagem melhor.")),
            (_("Você gosta de feira?"), _("Gosto de perguntar de onde veio uma coisa e descobrir outra história que eu não esperava."), _("Também gosto de poder olhar sem levar mais peso para casa.")),
            (_("Você planeja as férias com antecedência?"), _("Planejo a possibilidade. O destino eu gosto de deixar um pouco aberto."), _("Depois de tanta hora marcada, escolher uma rua na hora já parece férias.")),
            (_("O que você faz quando alguém pede um conselho fora do trabalho?"), _("Pergunto se quer uma ideia ou companhia para pensar. Não é sempre a mesma coisa."), _("Às vezes a pessoa só precisava terminar de contar.")),
            (_("Que conversa você gostaria de continuar?"), _("As que lembram que existe uma vida entre o fim do expediente e a próxima manhã."), _("Este período termina; a curiosidade sobre a cidade pode continuar.")),
        ],
        "doutora_2": [
            (_("Você gosta de encontrar café novo?"), _("Gosto quando tem onde sentar sem correr. Se o lugar for bonito e a cadeira impossível, perco o encanto."), _("Posso ficar fiel a um balcão só porque alguém me deixa terminar a xícara.")),
            (_("Você acompanha séries?"), _("Às vezes. Sou ótima em começar no fim de uma semana e esquecer tudo até a próxima."), _("Prefiro quando alguém aceita conversar sem exigir que eu esteja no episódio certo.")),
            (_("O que tem na sua bolsa além do trabalho?"), _("Geralmente uma fruta e um livro que viaja mais do que é lido."), _("A fruta eu consigo terminar. O livro tem mais oportunidades de conhecer a cidade.")),
            (_("Você gosta de chuva?"), _("Gosto de ouvir quando não estou tentando chegar seca a algum lugar."), _("Tem dia em que ficar perto da janela já atende minha vontade de passeio.")),
            (_("Você prefere conversar andando ou sentada?"), _("Andando para começar, sentada quando a história fica boa."), _("Só não prometo um trajeto rápido. Se eu vejo uma vitrine interessante, muda o plano.")),
            (_("Qual é uma boa maneira de discordar de você?"), _("Me contar o que você viu que eu não vi. Eu também posso ter entendido pela metade."), _("Não precisa me dar razão primeiro para poder fazer a pergunta.")),
            (_("Você consegue celebrar coisas pequenas?"), _("Estou tentando. Às vezes espero uma notícia enorme e deixo passar uma tarde que foi boa."), _("Um encontro que coube no dia já merece ficar na memória.")),
            (_("O que você leva para depois destas semanas?"), _("A vontade de conversar sem precisar de uma urgência no começo da frase."), _("Espero que a gente se encontre também para olhar a rua.")),
        ],
        "joice": [
            (_("O que você desenha quando não tem entrega?"), _("Manga. Eu fico horas em manga que ninguém vai usar"), _("Fiz uma hj que não passa nem em porta 😅")),
            (_("Você gosta de escolher cor pela internet?"), _("Gosto, e erro quase sempre. Comprei um verde que chegou cinza"), _("Agora eu abro o pacote perto da janela, já esperando o pior")),
            (_("Como seria um canto bom para criar?"), _("Uma mesa que eu não precisasse limpar pra jantar"), _("Hj eu comi com o prato em cima do molde. O molde sobreviveu")),
            (_("Como você escolhe o que cabe na semana?"), _("Mal 😅 Ponho cinco coisas na segunda e na sexta ainda tem quatro"), _("A que eu fiz nem tava na lista")),
            (_("Você gosta de desenhar em dia de chuva?"), _("Gosto, mas rende menos do que parece. Fico olhando a janela"), _("A folha continua lá, em branco e sequinha")),
            (_("Você guarda versões antigas?"), _("Algumas. As feias eu guardo numa pasta sem nome"), _("De vez em quando abro pra rir. Uma delas tinha três bolsos no mesmo lugar")),
            (_("Como seria um passeio sem trabalho?"), _("Andar e não tirar foto da cortina dos outros"), _("Vc ia ter que me puxar. Eu paro na frente da vitrine e esqueço que tem gente comigo")),
            (_("Você quer comemorar alguma coisa pequena?"), _("Quero! Terminei uma coisa e não comecei outra no mesmo dia"), _("Um lanche já é festa pra mim. A gente combina o dia.")),
        ],
    }

    _CHAT_SEMANAS.update({
        "st_mentora": [
            (_("Você consegue fazer reunião sem café?"), _("Consigo, mas saio de pior humor 🙂"), _("Hoje teve uma que era só gente com sede. Levei água e acabou em dez minutos")),
            (_("Você já quis ter um aplicativo para tudo?"), _("Já! Tive um pra lembrar de beber água. Silenciei no segundo dia"), _("E olha que eu trabalho fazendo app. A garrafa em cima da mesa funciona melhor")),
            (_("Como você troca de assunto depois do trabalho?"), _("Vou um pedaço a pé, sem áudio de reunião no ouvido"), _("Se alguém me manda um meme ruim no caminho, pronto, já cheguei em casa")),
            (_("Você gosta de mercados?"), _("Feira, sim! Vou comprar banana e volto sabendo da vida de três pessoas"), _("Outro dia me ensinaram a escolher abacaxi. Levei um azedo do mesmo jeito")),
            (_("Qual é seu limite para uma ideia nova?"), _("Quando eu começo a distribuir tarefa pra quem só veio almoçar comigo"), _("Já fiz planilha de passeio, com responsável e tudo. Ninguém foi")),
            (_("Você consegue ficar sem responder na hora?"), _("Tô aprendendo. Ontem deixei o celular na outra sala e fui lá olhar três vezes"), _("Agora eu aviso que volto depois do almoço. Aí ninguém acha que eu sumi")),
            (_("O que dá vontade de fazer numa tarde livre?"), _("Sentar num café, sem notebook"), _("Se eu começar a montar pauta no guardanapo, vc tira a caneta da minha mão 🙂")),
            (_("O que você quer continuar depois do estágio?"), _("Isto aqui, ué. Conversar sem ter nada pra resolver"), _("E um dia tomar um café ainda quente. Faz tempo que não acontece")),
        ],
        "st_techlead": [
            (_("Você ainda se lembra de como começou?"), _("Lembro. Meu primeiro programa mandou imprimir duzentas páginas, todas em branco"), _("O papel virou rascunho do setor por um ano. Ninguém ficou bravo. Faltava rascunho")),
            (_("Você gosta de consertar coisas?"), _("Gosto. Já desmontei um liquidificador que só estava fora da tomada"), _("Montei de volta e funcionou. Sobrou um parafuso, que eu guardo até hoje")),
            (_("Você toma café trabalhando sempre?"), _("Nem sempre. Às vezes levo a caneca até a janela e fico vendo o ônibus passar"), _("Quando volto, esfriou. Tomo frio mesmo")),
            (_("Você escuta música para se concentrar?"), _("Se a letra é boa, eu paro pra escutar e lá se vai a concentração"), _("Então é silêncio. Música eu deixo pra quando estou cozinhando")),
            (_("Você aceita mudar um hábito antigo?"), _("Aceito, mas demoro. Passei anos pagando conta no caixa, com fila e tudo"), _("Um dia a moça do caixa me ensinou a usar o aplicativo. Fiquei com vergonha, mas ganhei a tarde")),
            (_("Como você guarda uma ideia fora de hora?"), _("Uma linha no papel da geladeira"), _("De manhã, metade não faz sentido. Semana passada estava escrito só \"o outro lado\". Continuo sem saber")),
            (_("Qual passeio você faria sem mapa?"), _("O caminho da feira, virando uma rua antes"), _("Da última vez achei um sapateiro. Voltei com o sapato consertado e sem a fruta")),
            (_("Como pretende fechar este período?"), _("Devagar. Quero uma semana sem ninguém me chamar de urgente"), _("Depois eu volto. Gosto desse pessoal, só não conta pra eles")),
        ],
        "st_mobile": [
            (_("Você tem mesmo trocadilho para todo dia?"), _("Tem dia que não presta. Aí é que eu conto mesmo kkk"), _("Quer um? O que o app falou pro usuário? Não me toca assim que eu travo")),
            (_("Você joga depois do expediente?"), _("Jogo, se sobrar energia. Ontem dormi na tela de carregamento"), _("Acordei e o pessoal já tinha perdido sem mim. Disseram que eu ajudei mais assim kkk")),
            (_("Como você escolhe o celular?"), _("Cabe no bolso e a bateria chega em casa. Pronto, escolhi"), _("O meu tá com a tela trincada. Eu, que trabalho com isso, andando por aí assim 😅")),
            (_("Você topa cozinhar?"), _("Topo! Tem ovo mexido. Esse é o cardápio, vc pode repetir"), _("Mas depois eu lavo a panela, pô. Isso ninguém divulga")),
            (_("Você trabalha ouvindo música?"), _("Lo-fi. Às vezes acaba e eu passo uma hora ouvindo o ventilador"), _("Fone sem música tb serve. Ninguém te chama kkk")),
            (_("Você tem dificuldade de largar uma ideia?"), _("Muita. Tenho uns cinco joguinhos começados, todos com a tela inicial linda"), _("Jogo mesmo não tem nenhum. Só o botão de começar 😅")),
            (_("Qual programa combina com seu sábado?"), _("Acordar tarde e jogar com hora pra parar. A hora de parar eu nunca acerto"), _("E salgadinho de colher, pra não sujar o controle. Pode rir, funciona")),
            (_("Vai ter conversa depois destas semanas?"), _("Claro, pô! Vou mandar trocadilho até vc trocar de número"), _("Aí eu descubro o novo kkk")),
        ],
        "st_qualidade": [
            (_("Você lê todas as avaliações mesmo?"), _("Leio, mas só no trabalho. Em casa a loja fica fechada"), _("Senão eu quero responder todo mundo. Tem gente que escreve um capítulo inteiro 😄")),
            (_("Qual livro prende você?"), _("Aquele que me faz perder o ponto de descer"), _("Já aconteceu duas vezes com o mesmo livro. Terminei sentada na calçada")),
            (_("Você gosta de café ou só da pausa?"), _("Da pausa! O café é desculpa pra levantar"), _("Se alguém puxa conversa na copa, eu nem lembro dele. Fica lá esfriando")),
            (_("O que você olha numa exposição?"), _("As pessoas olhando 👀 Tem gente que lê a plaquinha inteira e nem vê o quadro"), _("Eu faço o contrário. Depois volto pra ler e descubro que entendi tudo errado")),
            (_("Como você diz que mudou de ideia?"), _("Falo logo: oxe, eu tava errada"), _("Quando eu dava aula, os alunos adoravam. Teve um que anotou a data")),
            (_("Você aceita indicação de livro ruim?"), _("Aceito, se vc me contar o final antes. Ruim e com suspense já é demais 😄"), _("Tenho um aqui que detestei e não dei pra ninguém. Fico com pena de passar adiante")),
            (_("O que você prefere fazer sem tela?"), _("Banca de livro usado. Entro pra olhar e saio de sacola"), _("O bom é achar dedicatória. Tem uma de 1987 que eu queria muito saber se deu certo")),
            (_("O que você quer levar para depois?"), _("As mensagens do pessoal dos testes. Tem áudio ali que vale ouro"), _("E a pilha de livro, que só cresceu nessas semanas. Agora eu leio, vc vai ver")),
        ],
        "st_ceo": [
            (_("Você consegue contar uma história sem pitch?"), _("Consigo! Quer ver? Hoje eu perdi o ônibus. Fim"), _("Não falei o tamanho do mercado de ônibus nem nada. Tô evoluindo, meu")),
            (_("Você era organizado com dinheiro na faculdade?"), _("Nada! Eu contava os dias da bolsa no calendário da cozinha"), _("Na última semana era macarrão. Na outra também, mas sem queijo")),
            (_("Qual é uma pausa difícil para você?"), _("Almoço sem celular. Dura uns quatro minutos"), _("Ontem cheguei a dez. Ninguém aplaudiu, mas eu contei pra todo mundo")),
            (_("Você se perde falando de ideia nova?"), _("Direto. Começo no app e, quando vejo, já tô abrindo filial"), _("Aí alguém pergunta quem vai fazer. Três palavras, meu. Acaba comigo")),
            (_("Você tem medo de ficar para trás?"), _("Tenho, meu. Tem noite que eu fico olhando o app dos outros"), _("Aí eu fecho e vou dormir. Senão no dia seguinte eu chego pedindo dez coisas pro pessoal")),
            (_("Você gosta de contar como começou?"), _("Gosto, mas cada vez sai mais bonito. Já tem até pôr do sol"), _("Na verdade foi num dia comum e ninguém sabia se ia dar certo. Eu principalmente")),
            (_("O que faria sem precisar impressionar ninguém?"), _("Churrasco em Campinas, de chinelo, sem falar da empresa"), _("Quer dizer, vão perguntar. Mas aí eu respondo com a boca cheia")),
            (_("Como quer terminar essas semanas?"), _("Dormindo! Faz uma semana que eu apresento pro travesseiro"), _("Ele não faz pergunta difícil. Vou sentir falta")),
        ],
        "st_estudante": [
            (_("Sua mochila está muito cheia?"), _("Cheia de coisa que eu não uso. Tem um caderno do semestre passado passeando comigo"), _("Se eu tirar, é no dia seguinte que vou precisar. Já sei como funciona 😅")),
            (_("O que é um almoço bom para você?"), _("Bandejão sem fila. Vi uma vez só"), _("Se tiver farofa, então, eu sento e nem falo com ninguém por dez minutos")),
            (_("Você sai com as amigas da república?"), _("Sair, sair, quase nunca. A gente senta na cozinha e cada uma estuda uma coisa"), _("Aí alguém faz pipoca e pronto, acabou o estudo 😂")),
            (_("Qual é a melhor hora do campus?"), _("Umas cinco da tarde, pq o banco já tá na sombra"), _("Meio-dia vc senta ali e cozinha. Égua, sério 😅")),
            (_("Você guarda dinheiro para alguma coisa?"), _("Guardo um pouquinho. Toda vez que junta, quebra alguma coisa"), _("Esse mês foi a sandália. O mês nem acabou, então tô de olho no ventilador")),
            (_("Você gosta de dar opinião sobre aplicativo?"), _("Gosto quando perguntam e ficam quietos pra ouvir"), _("Quando já vem com \"ficou ótimo, né?\", eu falo da cor do botão e vou embora 😂")),
            (_("Qual passeio cabe no seu bolso?"), _("Sorvete e uma volta. Já saio de casa sabendo o preço do sorvete"), _("Caro mesmo é o \"a gente vê lá na hora\". Aí vc vê, e vê cada preço 😅")),
            (_("O que você quer continuar fazendo depois?"), _("Reclamar com vcs e dar certo. Nunca tinha acontecido"), _("E almoçar junto sem ninguém anotar onde eu toquei 😂")),
        ],
        "co_mentora": [
            (_("Você sente falta da época do telefone?"), _("Da conversa com algumas pessoas. Do telefone tocando no meio do almoço, não."), _("Começar por lá me ensinou a reconhecer o cansaço que uma reunião às vezes esconde.")),
            (_("Você consegue manter uma mesa organizada?"), _("Uma parte dela. A outra está sempre negociando com três papéis que ainda não ganharam lugar."), _("Não vou te mandar foto como exemplo. Prefiro preservar minha reputação parcial.")),
            (_("Qual história você gosta de escutar?"), _("A que vem com os detalhes que a pessoa acha que não importam. Às vezes é o melhor pedaço."), _("Sem obrigação de transformar tudo em lição para o trabalho.")),
            (_("Você gosta de rotina?"), _("Gosto da parte que abre espaço para eu não decidir o básico todo dia."), _("Quando a rotina começa a ocupar até o que eu faria por vontade, tento mudar uma coisa.")),
            (_("O que você faz para descansar a voz?"), _("Ando um pouco sem ligação. Depois de passar o dia conversando, silêncio não é falta de assunto."), _("Se tiver companhia que aceite isso, o passeio fica ótimo.")),
            (_("Você prefere combinar ou improvisar?"), _("Combinar o que afeta a outra pessoa e deixar algum espaço no resto."), _("Improviso fica menos romântico quando quem organiza fica com todo o trabalho.")),
            (_("Você ainda aprende com gente começando?"), _("Muito. Quem ainda não decorou o caminho percebe as portas que eu já parei de enxergar."), _("Só preciso tomar cuidado para não transformar toda curiosidade da pessoa em tarefa extra.")),
            (_("O que você espera depois destas semanas?"), _("Que pedir ajuda continue possível sem precisar chamar dúvida de crise."), _("E que a gente ache algum café em que ninguém esteja fechando uma ata.")),
        ],
        "co_legado": [
            (_("Por que você ainda usa aquela caneca?"), _("Porque é boa. O pessoal só fala da data, mas eu gosto é do jeito que ela encaixa na mão."), _("Se quebrar, vou ficar chateado. Mas aí eu migro o café pra outra e pronto.")),
            (_("Você guarda coisas demais?"), _("Às vezes. Tem cabo que eu guardo porque um dia foi importante. Nem sempre lembro para quê."), _("Estou tentando perguntar isso antes de dar outra gaveta para o cabo morar.")),
            (_("Você gosta de contar causos?"), _("Gosto quando ainda tem alguém na conversa e não só eu ocupando o espaço."), _("Se a história ficou longa, pode me pedir a versão que cabe antes do almoço.")),
            (_("Como é um sábado bom?"), _("Não precisar resolver um problema porque meu telefone é o único que alguém achou."), _("Prefiro passear e deixar o café esfriar por um motivo completamente meu.")),
            (_("Você se acostuma fácil com lugar novo?"), _("Demoro até descobrir onde dá para sentar. Depois o resto vai ficando familiar."), _("É bom ser o recém-chegado às vezes. A gente lembra por que pergunta não é inconveniência.")),
            (_("Você muda coisas da sua casa?"), _("Mudo uma e descubro que meu braço continua procurando a antiga por uma semana."), _("Não é argumento para deixar tudo igual. É argumento para não chamar meu braço de burro.")),
            (_("Que assunto não tem a ver com 2008?"), _("O que eu vou comer hoje. Ainda aceito ideias inéditas nessa área."), _("Se você sugerir café no lugar de jantar, eu vou fingir que foi brincadeira.")),
            (_("Como você gostaria de encerrar esse período?"), _("Sem virar cerimônia de museu. Ainda tenho coisas novas para aprender e coisas velhas para explicar melhor."), _("Pode continuar perguntando. Só não prometa ouvir todos os meus causos de uma vez.")),
        ],
        "co_dev": [
            (_("Quantas abas você tem abertas?"), _("O suficiente para meu navegador achar que eu tenho uma equipe. Sou só eu evitando fechar uma dúvida."), _("Às vezes salvo a página, fecho e descubro que sobrevivi.")),
            (_("Você escuta lo-fi fora do trabalho?"), _("Escuto. Mas tenho medo de ouvir o primeiro acorde e querer abrir o editor."), _("Estou tentando escolher música pela vontade de ouvir, não pelo tanto que rende.")),
            (_("Você gosta de aprender ferramenta nova?"), _("Da parte em que tudo parece possível, demais. Depois vem a configuração me pedir humildade."), _("Se eu conseguir fazer uma coisa pequena antes de planejar vinte, já melhorei.")),
            (_("Você consegue sair de casa sem levar notebook?"), _("Consigo, mas confiro a mochila como se tivesse esquecido um documento."), _("Depois de meia hora eu lembro que a praça não pediu uma demonstração.")),
            (_("O que você cozinha?"), _("Coisa com poucas panelas. Esse é meu principal critério antes de escolher o nome da receita."), _("Se disserem que ficou simples, eu recebo como elogio. Lavar também faz parte.")),
            (_("Você muda de opinião depois de conversar?"), _("Mudo, embora eu às vezes continue defendendo a frase antiga por mais dois minutos."), _("Estou tentando perceber esses dois minutos antes de gastar o café de alguém.")),
            (_("O que quer aprender sem usar no currículo?"), _("Alguma coisa que eu possa fazer mal na frente dos amigos e rir depois."), _("Talvez desenhar. Já pratico quando tento explicar o caminho até a empresa.")),
            (_("Vai descansar depois destas semanas?"), _("Vou tentar sem transformar o descanso num projeto que precise publicar."), _("Se eu mandar uma lista de metas para domingo, pode responder com um desenho de banco de praça.")),
        ],
        "co_qualidade": [
            (_("Você registra mesmo o café ruim como incidente?"), _("Só na conversa. Se eu formalizasse tudo que digo, não sobrava intervalo para beber o próximo."), _("Mas eu ainda gostaria que trocassem aquele pó.")),
            (_("Você gosta de fazer lista em casa?"), _("Para compra, sim. Para me lembrar de três coisas que eu ia esquecer na porta do mercado."), _("Não preciso de uma auditoria da geladeira. Uma lista já resolve a parte que eu quero resolver.")),
            (_("Qual lazer você consegue terminar?"), _("Livro curto e filme que eu escolhi antes de sentar. Se fico escolhendo, gasto a sessão nisso."), _("Também aceito abandonar quando não estou gostando. Não preciso provar resistência.")),
            (_("Você gosta de fazer algo de improviso?"), _("Gosto quando o improviso não depende de alguém ter preparado tudo sem me contar."), _("Chegar num passeio com água, horário e saída combinados deixa bastante espaço para surpresa.")),
            (_("O que você faz quando está cansada?"), _("Tento avisar antes de começar a responder como se cada frase fosse um problema para resolver."), _("Nem sempre consigo. Mas perceber cedo poupa muita má interpretação.")),
            (_("Você gosta de silêncio?"), _("Gosto de silêncio escolhido. Depois de reunião longa, uma mesa quieta é um luxo."), _("Não precisa perguntar três vezes se eu fiquei brava. Às vezes é só café.")),
            (_("Você tem uma coleção?"), _("De marcadores de página que saem dos livros e nunca voltam. Uma coleção pouco disciplinada."), _("Meu rigor aparentemente não chegou à gaveta. Está tudo bem.")),
            (_("O que você gostaria de levar deste período?"), _("A confiança de que dá para apontar uma pendência sem atacar quem trabalhou nela."), _("E algum café bom. Ainda temos esse assunto em aberto.")),
        ],
        "co_supervisora": [
            (_("Como você faz uma pausa na central?"), _("Aviso e saio da cadeira. Se eu fico sentada ali, sempre vem alguém me perguntar alguma coisa."), _("Também preciso lembrar o resto da equipe de que isso vale para eles.")),
            (_("Você gosta de conversar com gente fora do trabalho?"), _("Gosto quando não precisam que eu resolva alguma coisa antes do oi."), _("Posso até ouvir um problema. Só quero escolher se tenho tempo para entrar nele.")),
            (_("Qual é um almoço tranquilo?"), _("Um em que ninguém liga dizendo que já tá descendo antes de eu acabar de comer."), _("Se eu consigo ouvir o fim de uma história na mesa, percebo que a pausa aconteceu.")),
            (_("Você prefere feira ou mercado?"), _("Feira quando posso demorar. Mercado quando preciso resolver o básico e voltar."), _("Não são versões melhor e pior do mesmo passeio. Tem dia que eu preciso de cada um.")),
            (_("Você consegue delegar fora do trabalho?"), _("Estou aprendendo a não perguntar se a pessoa já fez antes de dar tempo de ela fazer."), _("A vontade de conferir acompanha a gente até em escolha de sobremesa.")),
            (_("Que assunto você evitaria numa folga?"), _("Indicador. Se alguém disser 'aproveitamento do fim de semana', vou embora para a cozinha."), _("Não quero medir se descansei direito. Quero descansar.")),
            (_("Você gosta de receber gente em casa?"), _("Gosto quando consigo sentar junto. Receber não devia significar ficar ouvindo a sala de longe."), _("Dividir o preparo costuma ser melhor que elogiar minha dedicação depois.")),
            (_("Como gostaria de terminar estas semanas?"), _("Com tempo de agradecer sem o telefone tocar no meio. Estou pedindo uma coisa ambiciosa."), _("E com vontade de continuar conversando, sem ser só sobre fila.")),
        ],
        "co_solicitante": [
            (_("Você conhece muito da cidade pelos trajetos?"), _("Conheço os lugares onde dá para parar. Às vezes são mais úteis que os atalhos que alguém recomenda."), _("Tem diferença entre ver um endereço no mapa e achar uma sombra para almoçar lá.")),
            (_("O que você leva para uma viagem curta?"), _("Água e uma coisa para comer. Meu otimismo com horário de almoço já me enganou bastante."), _("O rádio faz companhia, mas eu também gosto de ficar um trecho sem ele.")),
            (_("Você gosta de tirar foto na estrada?"), _("Só quando paro. Gosto de guardar uma vista sem transformar a chegada numa obrigação de registrar tudo."), _("Às vezes eu lembro melhor do lugar porque fiquei olhando em vez de procurar o enquadramento.")),
            (_("Como é voltar depois de um dia na rua?"), _("Preciso de um pedaço sem volante. Uma caminhada curta parece outra cidade."), _("Se eu sentar direto, demoro a perceber que o dia de trabalho terminou.")),
            (_("Você prefere conversa curta?"), _("Prefiro a que dá para continuar depois sem fingir que terminou só porque meu sinal sumiu."), _("Quando paro e volto a responder, gosto de encontrar a história no mesmo lugar.")),
            (_("O que você faz com um trajeto que mudou?"), _("Aviso quem está esperando antes de inventar uma previsão bonita."), _("Se sobrou tempo depois, aí procuro um caminho que eu ainda não conheço.")),
            (_("Tem algum lugar a que quer voltar sem trabalhar?"), _("A vários. Tem praça que eu só conheço pelo tempo de comer um lanche."), _("Quero ir a uma delas sem usar a palavra intervalo para explicar o passeio.")),
            (_("O que espera depois destas semanas?"), _("Continuar podendo dizer o que preciso sem achar que fiz uma pergunta absurda."), _("E voltar àquela praça com tempo para escolher um banco.")),
        ],
    })
    for _cid, _conversas in _CHAT_SEMANAS.items():
        for _semana, (_pergunta, _resposta, _continuacao) in enumerate(_conversas, 1):
            CHAT_ROTEIROS[_cid].append(_chat_assunto("semana_" + str(_semana), _pergunta,
                _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3], semana=_semana, semana_ate=_semana))

    # Os três estavam na discussão antes do registro de arquitetura. As falas
    # condicionais de implementação/deploy não concedem conhecimento por semana.
    for _fato in CHAT_FATOS["saude"]:
        if _fato["id"] == "saude_reg_arquitetura":
            _fato["contatos"] = _fato["contatos"] + ("developer_ai", "developer_coding", "developer_test")

    _CHAT_RETORNOS_FATOS = {
        "saude_reg_ciclo": {
            "developer_requirements": (_("Na reunião inicial a gente colocou as etapas lado a lado. Gosto de voltar ao começo quando a lista de tarefas parece ter perdido o motivo."), _("Não precisa decorar a ordem para me perguntar. Podemos partir do que ficou sem explicação.")),
        },
        "saude_reg_entrevista": {
            "developer_requirements": (_("Na entrevista, ouvir um episódio mudou mais a conversa do que pedir uma lista pronta. É esse tipo de detalhe que eu gosto de recuperar."), _("O registro não precisa guardar a vida de ninguém para preservar o que o sistema deve permitir.")),
            "doutora_1": (_("Na entrevista eu contei o trabalho que dá procurar informação espalhada. Meu pedido tem a ver com conseguir acompanhar uma história."), _("Se alguma anotação deixou isso parecendo só conveniência, vale perguntar de novo o que acontece no atendimento.")),
            "doutora_2": (_("Gostei de poder falar da rotina naquela entrevista. Às vezes uma palavra parece clara só porque a gente a usa todo dia."), _("Pode voltar com uma pergunta específica. Não precisa fingir que entendeu tudo na primeira conversa.")),
        },
        "saude_reg_classificacao": {
            "developer_requirements": (_("Classificar as anotações nos fez separar ação, condição e preferência. A conversa fica mais leve quando cada coisa não precisa disputar o mesmo nome."), _("E uma dúvida pode continuar dúvida. Mudar de coluna não confirma o que ninguém perguntou.")),
            "developer_quality": (_("Na classificação, eu queria que a diferença aparecesse no exemplo, não só no título da categoria."), _("Se duas pessoas colocam a mesma frase em lugares diferentes, esse desencontro já rende uma boa conversa.")),
        },
        "saude_reg_casos_uso": {
            "developer_requirements": (_("Nos fluxos de uso, o caminho alternativo às vezes mostra a pergunta que o caminho feliz escondeu."), _("Não precisa transformar toda exceção em falha de quem está atendendo. É uma situação que o sistema precisa tratar.")),
        },
        "saude_reg_inspecao": {
            "developer_requirements": (_("A inspeção foi um jeito de desconfiar do texto juntos. Uma frase pode soar natural e ainda deixar duas decisões diferentes para quem implementa."), _("Gosto quando podemos apontar a ambiguidade sem ter de apontar um culpado.")),
        },
        "saude_reg_arquitetura": {
            "developer_project": (_("Na discussão de arquitetura, cada alternativa trouxe um custo para depois. Eu queria deixar esses custos visíveis junto das caixas."), _("O desenho ajuda a pensar; ele não prova que a implantação já aguenta tudo.")),
            "developer_coding": (_("Naquela discussão eu insisti na manutenção porque alguém vai ficar com as decisões depois da novidade."), _("Prefiro explicar uma escolha simples a abandonar uma sofisticada que ninguém consegue operar.")),
            "developer_test": (_("Na arquitetura eu fiquei pensando onde conseguiríamos testar cada parte sem depender de tudo ao mesmo tempo."), _("É bom desenhar essas fronteiras cedo. Depois ainda precisamos executar os casos de verdade.")),
            "developer_ai": (_("Naquela reunião eu trouxe serverless para a mesa. Gosto de uma ideia nova, mas ela também carrega monitoramento e integração."), _("A empolgação abre a conversa; não devia encerrar a comparação.")),
        },
        "saude_reg_testes": {
            "developer_quality": (_("Na revisão de testes, eu queria uma evidência que outra pessoa conseguisse conferir sem adivinhar o que fizemos."), _("Conversar sobre o plano não torna todos os casos aprovados. A bancada conserva o que aconteceu.")),
            "developer_security": (_("Na revisão, o acesso de quem não pode agir era tão importante quanto o caminho permitido."), _("Gosto de conferir o limite em ação, sem chamar uma intenção de proteção pronta.")),
        },
        "saude_reg_implantacao": {
            "developer_management": (_("Na conversa do checklist, meu cuidado era não deixar o grande momento engolir o que ainda precisava de confirmação."), _("O combinado tem que conseguir dizer também 'ainda não', sem a equipe precisar esconder a pendência.")),
            "developer_quality": (_("O checklist de implantação me ajuda a olhar além de uma tela que abriu. Preciso saber o que foi verificado."), _("E quero que a pessoa seguinte encontre a mesma evidência que nós estamos usando.")),
        },
        "st_reg_mvp": {
            "st_mentora": (_("A gente cortou coisa pra dar tempo de ouvir quem usa. Doeu, mas cortou"), _("Prefiro pouca coisa funcionando na mão da Bia. Promessa a gente já tem bastante 🙂")),
            "st_techlead": (_("No começo eu só queria um caminho de dados que o time inteiro entendesse"), _("E que cada parte tivesse dono. Já te contei do sistema sem dono? Caiu numa sexta, às seis. Ninguém atendeu")),
            "st_mobile": (_("Eu gostei da parte de voltar logo pra ver se a pessoa conseguiu usar"), _("Só não dá pra pular o teste do cancelar, né. Rápido e errado eu já fiz muito 😅")),
            "st_qualidade": (_("Eu fiquei com uma pergunta só: como a gente vai saber que melhorou?"), _("Mudança pequena tb engana. Passo um tempão olhando onde o pessoal trava")),
        },
        "st_reg_elicitacao": {
            "st_mentora": (_("A Bia contou do gasto dela e valeu mais que qualquer lista de funcionalidade"), _("Quando bater a dúvida, volta nesse caso. É melhor que a gente completar com chute")),
            "st_estudante": (_("Eu só queria entender minha conta sem ter que adivinhar o que o app quis dizer"), _("Se ficou dúvida, me pergunta o que eu fiz naquele dia. Meu saldo eu não conto, tá? 😅")),
            "st_ceo": (_("Eu fui pra entrevista pensando em crescer. Ainda bem que vcs puxaram pro hoje"), _("Não adianta chamar gente nova se quem já entrou não consegue anotar um lanche")),
        },
        "st_reg_tipos": {
            "st_mentora": (_("Separar ajudou. Uma parte era o que o app faz, a outra era como ele tem que ser"), _("E \"rápido\" continua sem dizer nada até alguém falar em quantos segundos")),
            "st_qualidade": (_("Minha briga era com o \"fácil\". Fácil pra quem, oxe?"), _("Lançar um gasto em pé, no intervalo da aula, com uma mão só. Isso dá pra testar")),
        },
        "st_reg_criterio": {
            "st_mentora": (_("O que fez diferença foi dizer como começa. Sem isso, cada um imaginava um resultado"), _("Se outra pessoa repete e chega no mesmo lugar, blz, tá bom")),
            "st_mobile": (_("Eu só pensava em quem abre a tela, desiste e volta"), _("Apagar código eu adoro. Apagar o gasto de quem cancelou já é crime kkk")),
        },
        "st_reg_inspecao": {
            "st_mentora": (_("Tinha frase bem escrita escondendo decisão que ninguém tinha tomado"), _("Dúvida eu prefiro deixar escrita como dúvida. Pelo menos alguém vê")),
            "st_qualidade": (_("Eu procurei o que não tava escrito. É dali que sai a surpresa"), _("Perfeito não ficou, e nem precisa dizer que ficou. Mas a gente revisou de verdade")),
        },
        "st_reg_mudanca": {
            "st_mentora": (_("Antes de falar uma data, eu precisava ver o que cabia na semana do pessoal"), _("Ouvir não é prometer. E dizer não sem ouvir também não resolve")),
            "st_ceo": (_("Eu cheguei só com a novidade. Vcs me mostraram o que saía pra ela entrar"), _("Ainda gosto da ideia, meu. Só parei de querer pra hoje. Tô treinando")),
        },
        "st_reg_metricas": {
            "st_mentora": (_("Número eu só quero se ele me ajuda a escolher o que fazer amanhã"), _("Senão vira todo mundo trabalhando pro gráfico ficar bonito")),
            "st_qualidade": (_("Eu queria saber o que quer dizer \"pronto\". Cada um tinha o seu"), _("Gráfico bonito não me conta se a pessoa conseguiu usar. Eu vou lá e olho 👀")),
        },
        "st_reg_lgpd": {
            "st_techlead": (_("Eu fiquei pensando no que a gente nem precisava guardar"), _("Dado que você não guarda não vaza. Levei uns anos e um susto pra aprender")),
            "st_qualidade": (_("Eu brigo com campo a mais. Todo mundo quer pedir \"só mais um\""), _("E combinado não testa nada sozinho. Tem que excluir uma conta e ver se sumiu mesmo")),
            "st_estudante": (_("Eu só queria saber o que acontece com a minha conta, sem aula de contrato"), _("Quando me pedem pra confiar antes de explicar, aí é que eu desconfio")),
        },
        "co_reg_manutencao": {
            "co_mentora": (_("Na conversa inicial, manutenção não era só trocar uma tela. Tinha gente dependendo do que já estava em uso."), _("Gosto de começar lembrando isso antes de chamar qualquer coisa de passado.")),
            "co_legado": (_("Na apresentação do trabalho, eu queria que o SGC aparecesse como sistema em uso, com rotina e gente em volta."), _("Ele tem problema. Também tem motivo para algumas estranhezas que vale descobrir antes de tirar.")),
            "co_dev": (_("Na conversa inicial eu estava com vontade de código novo. Ainda tenho, mas isso não me dá licença para apagar o que não entendi."), _("É mais interessante perguntar por que existe do que declarar que já devia ter acabado.")),
            "co_qualidade": (_("Quando falamos de mudança controlada, minha intenção era poder conferir e voltar, se fosse preciso."), _("Não é um carimbo para impedir novidade. É uma forma de saber o que aconteceu.")),
        },
        "co_reg_legado": {
            "co_mentora": (_("Ler a rotina existente nos deu perguntas que uma apresentação do sistema não teria dado."), _("A regra escrita e o que está rodando precisam poder discordar na nossa anotação, até investigarmos.")),
            "co_legado": (_("Na leitura do legado, a rotina dizia uma coisa que o manual sozinho não explicava."), _("Não quero que confiem só na minha lembrança. Ela também envelheceu desde 2008.")),
        },
        "co_reg_elicitacao": {
            "co_mentora": (_("Na entrevista da central, pedir um episódio mudou o tamanho de palavras como 'resolvido'."), _("É a parte de ouvir que mais gosto: perceber que a mesma frase tinha duas histórias atrás.")),
            "co_supervisora": (_("Na entrevista eu estava pensando na fila e no trabalho de quem atende. Não era defesa de uma tela por apego."), _("Se a mudança melhora para uma pessoa e dobra o trabalho de outra, precisamos enxergar isso juntos.")),
            "co_solicitante": (_("Na entrevista eu queria saber o que fizeram sem precisar ligar de novo. Para mim o chamado não termina só porque ganhou um estado."), _("Se eu puder explicar a situação, já ajuda mais do que escolher uma palavra bonita no sistema.")),
        },
        "co_reg_classificacao": {
            "co_mentora": (_("Classificar as falas nos obrigou a separar uma necessidade de uma solução sugerida."), _("A pessoa pode estar certa sobre o problema mesmo quando a solução que imaginou não cabe.")),
            "co_qualidade": (_("Na classificação, um prazo e uma preferência não podiam acabar com a mesma aparência de obrigação."), _("Eu queria uma anotação que deixasse claro o que ainda precisava ser confirmado.")),
        },
        "co_reg_criterio": {
            "co_mentora": (_("Na história de consulta, o exemplo fez o critério parar de parecer só uma frase formal."), _("É bom quando alguém de fora da conversa consegue dizer como vai conferir o resultado.")),
            "co_dev": (_("Naquela conversa, discutimos que a solução vazia deveria manter o chamado Em atendimento e mostrar o que falta preencher."), _("A confirmação da regra continua com a supervisão da central. Gosto de deixar o comportamento esperado claro antes de escrever o código.")),
        },
        "co_reg_inspecao": {
            "co_mentora": (_("Na inspeção do Compasso, a falta de uma informação era tão interessante quanto uma frase contraditória."), _("A revisão funciona melhor quando ainda temos liberdade para admitir o buraco.")),
            "co_qualidade": (_("Na inspeção eu procurei perfis e passos que o texto deixava implícitos."), _("Um documento menor e conferível me ajuda mais do que um texto longo que concorda com tudo.")),
        },
        "co_reg_transicao": {
            "co_mentora": (_("Na conversa de transição, o desafio era manter a rotina reconhecível enquanto alguma parte mudava."), _("Avisar quem usa também faz parte do trabalho. Um diagrama não substitui essa conversa.")),
            "co_legado": (_("Na transição, eu queria que a fronteira dissesse quem ainda responde por cada coisa."), _("Trocar o nome do sistema na tela não muda sozinho a rotina que roda por trás.")),
            "co_dev": (_("Discutir a transição me fez pensar no adaptador como uma tradução com limites."), _("Posso gostar de código novo e ainda precisar conferir o que ele entendeu do velho.")),
        },
        "co_reg_verificacao": {
            "co_qualidade": (_("Na verificação, acesso negado também precisava aparecer como resultado esperado, não só como erro na tela."), _("A evidência tem que contar quem tentou fazer o quê, sem expor dado que não era necessário.")),
            "co_dev": (_("Na conversa de verificação, reabrir e fechar precisavam deixar a trilha coerente, não só mudar o rótulo."), _("Se eu executar de novo, quero poder explicar o que mudou e o que continuou igual.")),
        },
    }
    for _rota, _fatos in CHAT_FATOS.items():
        for _fato in _fatos:
            for _cid, (_resposta, _continuacao) in _CHAT_RETORNOS_FATOS.get(_fato["id"], {}).items():
                CHAT_ROTEIROS[_cid].append(_chat_assunto("fato_" + _fato["id"],
                    _("Podemos retomar: {tema}?").format(tema=_fato["titulo"]),
                    _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3], fato=_fato["id"]))

    _CHAT_DESPEDIDAS = {
        "developer_ai": _("Pode chamar quando tiver uma pergunta ou só uma ideia impossível para rabiscar. Nem toda conversa precisa sair do papel."),
        "developer_requirements": _("Pode aparecer com uma dúvida ou com vontade de tomar café. Se estas semanas estão acabando, a conversa não precisa ganhar um prazo também."),
        "developer_coding": _("Quando quiser conversar, pode mandar. Se eu estiver fazendo jantar, respondo depois."),
        "developer_management": _("Não vou agendar o próximo oi. Pode chamar quando tiver vontade, sem preparar um motivo que pareça produtivo."),
        "developer_quality": _("Se aparecer uma dúvida, podemos pensar juntos. E, se não aparecer, também cabe conversar sem transformar o encontro numa aula."),
        "developer_project": _("Se nos encontrarmos pela cidade, pode chamar para uma volta. Com um banco no caminho, melhor."),
        "developer_security": _("Pode chamar e pode dizer quando prefere deixar para outra hora. Quero que uma conversa continue tendo espaço para os dois limites."),
        "developer_test": _("Não precisa aparecer com um bug novo para ter assunto. Podemos falar de um jogo ou só fazer uma pausa sem cronômetro."),
        "doutora_1": _("Quando nos encontrarmos fora do ambulatório, podemos falar da cidade também. Uma conversa não precisa começar por um assunto de trabalho."),
        "doutora_2": _("Se quiser conversar de coisas pequenas depois, pode chamar. Eu continuo aceitando indicação de lugar com uma cadeira confortável."),
        "st_mentora": _("Bora marcar aquele café sem pauta? E me lembra da água, que eu não aprendi nada nessas semanas 🙂"),
        "st_techlead": _("Se ficar alguma dúvida, manda. Se for convite pra caminhar, manda também, que esse eu respondo mais rápido"),
        "st_mobile": _("Continua me chamando, hein! Nem precisa ter bug. O trocadilho eu mando por minha conta kkk"),
        "st_qualidade": _("Me chama pra pedir livro emprestado, pra conversar na pausa, pra nada tb. Eu gosto 😄"),
        "st_ceo": _("Manda um oi sem motivo de vez em quando. Prometo responder sem slide"),
        "st_estudante": _("Manda mensagem, tá? Se eu demorar é aula, não é vc. E nem precisa ser sobre o app 😂"),
        "co_mentora": _("Pode chamar, não precisa de protocolo. Se for para um café, melhor ainda."),
        "co_legado": _("Se quiser ouvir um causo, pode pedir. Se quiser outro assunto, também aceito; minha caneca não tem exclusividade sobre a conversa."),
        "co_dev": _("Pode chamar mesmo quando não tiver uma aba para me indicar. Eu preciso de bons motivos para fechar o navegador e olhar a rua."),
        "co_qualidade": _("Se me chamar para uma pausa, vou tentar deixar a ata de fora. Só não prometo ficar quieta se o café estiver ruim."),
        "co_supervisora": _("Pode chamar para conversar fora da central. Se eu estiver almoçando, respondo depois de terminar, sem puxar outra fila para a mesa."),
        "co_solicitante": _("O próximo oi pode esperar uma parada segura. Quando eu não estiver dirigindo, podemos falar dos caminhos ou de qualquer outra coisa."),
        "joice": _("Me chama mesmo quando não tiver assunto. Às vezes eu quero falar de desenho, às vezes só quero companhia"),
        "npc_roommate": _("O estágio acabando, pode continuar me chamando, hein! Não precisa nem inventar dúvida de ônibus"),
        "saude_npc_recepcao": _("Quando me vir fora do balcão, pode dar um oi. Não precisa trazer um problema de agenda para justificar a conversa."),
        "saude_npc_ivo": _("Pode continuar cumprimentando. Se quiser falar do meu time, eu provavelmente vou ter uma opinião; se não quiser, encontramos outro assunto."),
        "saude_npc_celia": _("Quando quiser prosear de novo, escreve com calma. Não precisa caber tudo de uma vez nessa telinha."),
        "st_npc_joana": _("Podemos conversar de livro qualquer hora, se você topar discordar. Esse assunto não precisa de conta de teste."),
        "st_npc_rayane": _("Pode chamar de novo. Respondo quando parar a bicicleta; se for uma ideia para a camisa, quero olhar com calma."),
        "st_npc_italo": _("Ainda tenho muito campus para conhecer. Se nos encontrarmos pelo caminho, pode fazer companhia, sem obrigação de saber todos os atalhos."),
        "favor_helena": _("Pode me procurar sem uma atividade para avaliar. Uma visita à mostra também pode ser só para olhar e conversar."),
        "favor_nara": _("Se passar na galeria, pode chamar para olhar uma página. A conversa não precisa caber numa placa nem virar apresentação de portfólio."),
        "favor_sergio": _("Se quiser conversar na loja, pode chegar sem intenção de comprar. Uma peça pode render história sem precisar sair daqui."),
        "favor_malu": _("Se me encontrar fora da recepção, pode chamar para conversar. Na orla também sei sentar sem contar repetição nenhuma."),
        "favor_aline": _("Na próxima conversa, podemos deixar a escala de lado. Se eu começar a falar de tesouras, você pode perguntar pelo caderno que é só meu."),
        "favor_bento": _("Se nos virmos na rua, podemos só dar um oi. Conversar comigo não precisa virar promessa de visita ou assunto sobre os animais."),
        "favor_nina": _("A próxima conversa pode começar pelo tecido que eu quero escolher ou por um passeio. Não preciso estar experimentando roupa para ter opinião."),
        "favor_nair": _("Pode voltar de mãos vazias. Para conversar comigo, não precisa escolher uma coisa da mesa nem inventar algo para trocar."),
        "favor_lia": _("Se quiser conversar, podemos procurar um lugar fora da cozinha. Gosto de sentar junto sem ficar de ouvido na panela."),
        "favor_guto": _("Podemos falar de livro, de filme ou de outra coisa que aparecer. Duas pessoas já fazem um encontro; não preciso convidar mais seis."),
        "favor_celina": _("Se quiser falar de cinema, pode chamar sem esperar uma sessão para organizar. Também aceito conversar sem conferir nenhum cabo."),
        "favor_ademar": _("Se me encontrar outra vez, pode perguntar pelo que vi na rua hoje. Não precisa trazer sempre uma pergunta sobre antigamente."),
        "favor_dora": _("A próxima visita pode ser só para olhar e depois sentar um pouco. Não precisa chegar com uma montagem para resolver."),
        "favor_iara": _("Se quiser conversar, pode chamar sem esperar uma foto nova. A luz muda na janela até quando eu deixo a câmera na bolsa."),
        "copa_tomas": _("Nossa conversa não precisa esperar o próximo campeonato. Se me encontrar longe da prancheta, pode chamar só para olhar o campo."),
        "copa_danilo": _("Se me encontrar sem papel na mão, não precisa arranjar um assunto administrativo. A conversa pode esperar eu terminar de guardar os pedidos."),
        "copa_renato": _("Pode chamar para uma resenha sem precisar anunciar no grupo. Uma conversa pessoal não precisa ganhar título de comunicado."),
    }
    # A resposta a "Então eu chamo mesmo, hein?", na despedida: cada pessoa do seu jeito.
    _CHAT_DESPEDIDAS_RESTO = {
        "developer_ai": _("Chama! Tenho uma página em branco aqui. Bora estragar ela juntos 😅"),
        "developer_requirements": _("Chama, sim 🙂 O primeiro café é por minha conta. O segundo a gente vê."),
        "developer_coding": _("Chama. Se eu demorar, é que o risoto não me deixa largar a colher."),
        "developer_management": _("Pode chamar. E, se eu propuser um horário, finja que não viu."),
        "developer_quality": _("Chama! E traz pergunta boba também. São as que eu mais gosto de responder."),
        "developer_project": _("Chame. Eu levo a lista dos bancos com encosto. São poucos."),
        "developer_security": _("Pode chamar. Se eu estiver no ônibus cheio, respondo com uma palavra só. Não é raiva."),
        "developer_test": _("Chama. E, se eu disser que é só uma partida, não acredita 👀"),
        "doutora_1": _("Chame, sim. Se eu estiver atendendo, respondo depois do último paciente. Mas respondo."),
        "doutora_2": _("Olha, eu vou gostar. E já vá pensando na cadeira, viu? 🙂"),
        "st_mentora": _("Chama, ué. Eu ponho a garrafa na mesa e vc confere se eu bebi 🙂"),
        "st_techlead": _("Chama. Só aviso que eu ando devagar e conto história no caminho."),
        "st_mobile": _("Chama, pô! Já tenho um trocadilho guardado aqui. É horrível kkk"),
        "st_qualidade": _("Oxe, chama! Vou até separar um livro pra te emprestar 😄"),
        "st_ceo": _("Chama mesmo, meu. E, se eu começar com 'imagina o seguinte', pode me cortar."),
        "st_estudante": _("Égua, chama mesmo! Só não repara se eu responder com a boca cheia 😂"),
        "co_mentora": _("Chame. Eu levo o café e você traz o assunto. Ninguém leva ata."),
        "co_legado": _("Pode chamar. Eu lavo a caneca e deixo um causo separado. É comprido, já vou avisando."),
        "co_dev": _("Chama, pô. Me tira da frente do computador. Eu finjo que reclamo kkk"),
        "co_qualidade": _("Chame. Eu chego na hora e provo o café primeiro. Se estiver ruim, você fica sabendo."),
        "co_supervisora": _("Olha, chama mesmo. E, se tocar um telefone perto, a gente finge que não ouviu."),
        "co_solicitante": _("Chama! Eu paro, desligo o carro e respondo. Padaria boa pra isso eu conheço."),
        "joice": _("Chama, vai. Se eu demorar é pq tô com a mão suja de tinta 😅"),
        "npc_roommate": _("Pô, eu moro no quarto do lado. Grita que eu ouço 😂"),
        "saude_npc_recepcao": _("Pode chamar. Só não grita 'próximo', que eu levanto na hora."),
        "saude_npc_ivo": _("Chame, sim. Se o time tiver perdido, só me dê uma horinha antes."),
        "saude_npc_celia": _("Ué, escreva mesmo! Eu ponho os óculos e respondo. Demoro, mas respondo."),
        "st_npc_joana": _("Chama. E vem com uma opinião bem errada, que rende mais."),
        "st_npc_rayane": _("Chama, chama! Eu encosto a bike e te respondo 😄"),
        "st_npc_italo": _("Chama! Se bem que, tipo, se eu me perder no campus, quem vai te chamar sou eu 😅"),
        "favor_helena": _("Pode chamar. Prometo deixar a caneta vermelha em casa."),
        "favor_nara": _("Chama, sim. Eu fico meio quieta no começo. Depois ninguém me para 😅"),
        "favor_sergio": _("Pode chamar. Só não repare se eu disser o preço de alguma coisa no meio. É costume."),
        "favor_malu": _("Chame, sim. Eu guardo um lugar no banco, sem mochila em cima 🙂"),
        "favor_aline": _("Chama! Se eu não responder, é pq o celular sumiu embaixo do material 😅"),
        "favor_bento": _("Chama, né. O Pingo não vai entender nada, mas vai querer ir junto."),
        "favor_nina": _("Chama mesmo. Eu levo um pedaço do tecido e vc me diz se é a minha cara 😅"),
        "favor_nair": _("Chame, meu bem. Eu já deixo uma cadeira do lado da minha 🙂"),
        "favor_lia": _("Chama. Vc escolhe o lugar. Só exijo que tenha comida e que não seja eu fazendo."),
        "favor_guto": _("Chama! Só a gente, juro. Tá, no máximo três 😅"),
        "favor_celina": _("Chame, sim. Só não me conte o final, se você tiver visto antes de mim."),
        "favor_ademar": _("Chame. Eu ando por aqui quase todo dia. É só vir sem pressa."),
        "favor_dora": _("Pode chamar. Me pegue num dia sem montagem, que aí eu sento de verdade."),
        "favor_iara": _("Chama. Se a luz ficar bonita, eu me distraio no meio da frase. É normal."),
        "copa_tomas": _("Fechou! Sem apito e sem prancheta. Se eu contar os jogadores em campo, me dá um toque."),
        "copa_danilo": _("Chama, pô. Se eu não responder, é que acabou a rodada e eu tô catando papel."),
        "copa_renato": _("Pode chamar. Prometo não narrar. Gol é outra história."),
    }
    for _cid, _resposta in _CHAT_DESPEDIDAS.items():
        CHAT_ROTEIROS[_cid].append(_chat_assunto("despedida", _("Antes de terminar estas semanas..."),
            _resposta, _CHAT_DESPEDIDAS_RESTO[_cid], _CHAT_APRESENTACOES[_cid][3], semana=8))
        CHAT_ROTEIROS[_cid][-1]["opcoes"][0]["texto"] = _("Então eu chamo mesmo, hein?")

    # Dois caminhos pessoais permanecem disponíveis fora da janela semanal.
    _CHAT_PESSOAIS_RECORRENTES = {
        "developer_ai": [
            (_("Você já criou alguma coisa só para rir?"), _("Uma lista de nomes para projetos que nunca existiram. O nome era ótimo, o resto totalmente dispensável."), _("Foi bom terminar algo que não precisava virar ferramenta para ninguém.")),
            (_("Você gosta de descobrir lugares?"), _("Gosto de entrar numa rua porque vi uma cor ou ouvi uma música. Nem sempre encontro mais que um muro."), _("Ainda assim volto com a sensação de ter saído do mesmo trajeto.")),
        ],
        "developer_requirements": [
            (_("Como você escolhe companhia para passear?"), _("Pelo tanto que podemos mudar de ideia sem estragar o passeio. Alguém que aceite sentar também."), _("Não preciso que a conversa renda. Gosto de descobrir o assunto no caminho.")),
            (_("Você guarda bilhetes?"), _("Alguns. Os de coisas pequenas me pegam mais do que os escritos para uma ocasião importante."), _("Às vezes é só uma indicação de padaria com uma seta torta.")),
        ],
        "developer_coding": [
            (_("Que prato você gosta de preparar?"), _("Risoto, quando tenho tempo de ficar ali mexendo o arroz. Gosto dessa parte."), _("Se estou com pressa, faço outra coisa. O arroz não tem culpa da minha agenda.")),
            (_("Você consegue deixar um problema para amanhã?"), _("Consigo melhor se anotar onde parei. A cabeça larga quando percebe que não vai ter de reconstruir tudo."), _("Não resolve o problema, mas devolve a noite para o resto da vida.")),
        ],
        "developer_management": [
            (_("Você gosta de ser surpreendido?"), _("Se não exigir que eu mude o dia de outras três pessoas, gosto. Surpresa também precisa caber."), _("Ganhar um convite para uma volta é bem diferente de descobrir que já confirmaram por mim.")),
            (_("O que você faz com um horário que ficou livre?"), _("Primeiro fico tentado a preencher. Depois tento lembrar que foi justamente o que eu queria."), _("Às vezes uso para almoçar com calma. Parece um plano pequeno até ele acontecer.")),
        ],
        "developer_quality": [
            (_("Você gosta de jogos em grupo?"), _("Gosto quando posso perguntar a regra de novo. Tem gente que trata o segundo 'como faz?' como desatenção."), _("Também prefiro quem aceita mudar de jogo se ninguém estiver se divertindo.")),
            (_("Você coleciona alguma coisa?"), _("Perguntas engraçadas em papel solto. Algumas eram de trabalho e perderam o contexto, então ficam ainda melhores."), _("Não mostro as que expõem alguém. A graça não precisa vir às custas da pessoa.")),
        ],
        "developer_project": [
            (_("Você é bom em dar direções?"), _("Sou bom em desenhar um caminho. Explicar de memória sem trocar esquerda e direita é outra habilidade."), _("Procuro um ponto que a pessoa consegue reconhecer sem já conhecer o lugar.")),
            (_("Você gosta de ter plantas?"), _("Gosto das que me deixam aprender o ritmo. Já reguei demais por confundir cuidado com fazer mais."), _("Hoje eu olho antes. A planta agradeceu ficando menos triste.")),
        ],
        "developer_security": [
            (_("Você prefere caminhar no mesmo caminho?"), _("Gosto de reconhecer o que mudou num lugar que já conheço. Não preciso trocar de bairro para descobrir uma coisa."), _("Também dá para encontrar gente sem o passeio virar uma busca.")),
            (_("Você se importa de ficar em silêncio junto?"), _("Não. Se houver liberdade de falar depois, o silêncio não me parece uma falha."), _("Às vezes gosto mais da conversa porque tivemos tempo de não produzir uma frase.")),
        ],
        "developer_test": [
            (_("Você corre para competir?"), _("Corro para limpar a cabeça. Se eu transformar toda saída em recorde, devolvo a pressão que fui tirar."), _("Gosto do momento em que paro de pensar no trabalho e percebo a rua.")),
            (_("Você prefere jogo rápido ou campanha longa?"), _("Depende da companhia. Um jogo curto pode render uma conversa longa depois."), _("Se a regra precisa de uma reunião maior que a partida, escolho com cuidado para quem vou explicar.")),
        ],
        "doutora_1": [
            (_("Você gosta de receber flores?"), _("Gosto, mas também gosto de ver a árvore florida sem precisar levar um pedaço para casa."), _("Tem presente que é alguém lembrar de me mostrar um canto do caminho.")),
            (_("Como você escolhe um passeio de descanso?"), _("Penso no tempo de ir e voltar. Se a volta já me deixa exausta antes de sair, escolho algo perto."), _("Não quero passar a folga me preparando para voltar a trabalhar.")),
        ],
        "doutora_2": [
            (_("Você guarda lugares para visitar depois?"), _("Guardo. A lista cresce mais depressa que as folgas. Estou tentando começar pelos que ficam perto."), _("Um lugar não precisa ser extraordinário para merecer uma tarde.")),
            (_("Você prefere doce ou salgado no café?"), _("Se a fome já chegou, salgado. Se fui pela conversa, posso ficar muito tempo olhando o doce."), _("Minha decisão não tem a estabilidade que essa resposta sugeriu.")),
        ],
        "st_mentora": [
            (_("Você guarda algum objeto sem utilidade aparente?"), _("Um caderno de ideias antigas. Abro quando preciso rir"), _("Tem uma página que só diz \"isso vai ser enorme\". Não faço ideia do que era")),
            (_("Você sai de casa sem destino?"), _("Saio, mas digo em casa a hora que volto"), _("Quase sempre acabo na padaria. Acho que isso já conta como destino")),
        ],
        "st_techlead": [
            (_("Você gosta de aprender com quem discorda?"), _("Gosto, se tiver tempo. Já discuti uma tarde inteira até ver que cada um falava de um problema"), _("A gente riu e foi jantar. Agora eu pergunto no começo de que problema é que estamos falando")),
            (_("Você tem paciência com jogo de tabuleiro?"), _("Tenho, se me ensinarem jogando. Manual de vinte páginas me dá sono"), _("Eu perco bem. O que eu gosto mesmo é de guardar as pecinhas no lugar")),
        ],
        "st_mobile": [
            (_("Qual é o seu lanche de intervalo?"), _("Pão com qualquer coisa. O teclado come junto 😅"), _("Virei ele de cabeça pra baixo ontem. Dava pra fazer uma torrada kkk")),
            (_("Você prefere passeio marcado ou chamado na hora?"), _("Na hora! Mas só se eu puder falar que hoje não"), _("Marcado com um mês eu esqueço e apareço no dia errado. Já aconteceu kkk")),
        ],
        "st_qualidade": [
            (_("Você marca páginas de livro?"), _("Marco com o que tiver na mão. Já achei conta de luz de dois anos atrás dentro de um romance"), _("Tava paga, eu conferi 😄")),
            (_("Qual é um bom lugar para conversar?"), _("Um sem música alta, que eu falo muito e ainda quero ouvir a resposta"), _("Rede tb serve. Só é ruim na hora de levantar pra ir embora 😄")),
        ],
        "st_ceo": [
            (_("Você gosta de cozinhar?"), _("Gosto, até a hora em que eu anuncio o prato. Aí desanda"), _("Ontem era risoto e virou arroz. Mas tava bom, meu")),
            (_("Você consegue assistir a alguma coisa sem multitarefa?"), _("Só com o celular do outro lado da sala"), _("Mesmo assim eu levanto rapidinho pra ver a hora. Tem relógio na parede")),
        ],
        "st_estudante": [
            (_("Você tem um canto preferido para estudar?"), _("Uma mesa que não balança, perto da tomada. É mais raro que vaga na república"), _("Achei uma na biblioteca e não conto pra ninguém. Bom, contei que existe 😅")),
            (_("Você prefere fazer planos com muita antecedência?"), _("Depende do preço 😂 Me fala quanto é e eu te falo o dia"), _("Convite caro eu recuso na lata. Já inventei prova. Agora só digo que não dá")),
        ],
        "co_mentora": [
            (_("Você gosta de organizar fotos?"), _("Gosto mais de encontrar sem querer. Vou procurar uma imagem e paro numa tarde que eu tinha esquecido."), _("Estou tentando não transformar isso em mais uma pasta que precisa de gestão.")),
            (_("O que faz uma visita valer a pena?"), _("Conseguir escutar alguma coisa sem olhar o relógio a cada frase. Pode ser uma visita curta."), _("Gosto de sair sabendo que a pessoa não ficou com todo o trabalho de receber.")),
        ],
        "co_legado": [
            (_("Você gosta de feira de usados?"), _("Gosto de perguntar para que servia uma coisa e descobrir que minha hipótese estava completamente errada."), _("Só não posso levar todo objeto curioso para disputar lugar com os cabos.")),
            (_("Você se acostuma com tecnologia fora do trabalho?"), _("Devagar. Quando sai coisa nova, eu espero alguém testar primeiro."), _("Se algo melhora minha vida, aprendo. Se só mudou o lugar do botão, eu reclamo um pouco antes.")),
        ],
        "co_dev": [
            (_("Você desenha bem?"), _("Desenho o suficiente para alguém perguntar que bicho é aquele. Nem sempre era bicho."), _("Estou tentando gostar da tentativa antes de pedir para a ferramenta endireitar tudo.")),
            (_("Você gosta de trabalhar com a mão?"), _("Às vezes monto coisas simples. Ver uma peça fora da tela me ajuda a parar de pensar em abas."), _("E o erro continua lá olhando para mim, sem ter botão de desfazer. Dá outra paciência.")),
        ],
        "co_qualidade": [
            (_("Você gosta de filme que deixa final em aberto?"), _("Gosto, se foi escolha da história. Se esqueceram de contar metade, fico menos simpática."), _("Não preciso de um laudo no fim, mas gosto de sair com alguma coisa para pensar.")),
            (_("Você gosta de escolher presente?"), _("Gosto quando ouvi a pessoa durante o ano e não preciso descobrir quem ela é na véspera."), _("Às vezes encontro uma coisa pequena que responde a uma frase antiga. Esses são os melhores.")),
        ],
        "co_supervisora": [
            (_("Você gosta de sentar na janela?"), _("Gosto de olhar sem precisar tomar decisão sobre o que está passando. Na central eu olho e já preciso agir."), _("É um prazer bem simples ficar sem responsabilidade sobre a paisagem.")),
            (_("Você tem alguma receita de família?"), _("Tenho algumas anotadas de um jeito que só faz sentido depois de perguntar de novo."), _("Gosto dessa desculpa para ligar, desde que a pessoa tenha paciência com a medida 'um pouco'.")),
        ],
        "co_solicitante": [
            (_("Você conhece as padarias do caminho?"), _("As que me deixaram sentar sem pressa eu lembro direitinho. Endereço bom tem esse tipo de referência."), _("Também lembro de quem me avisou antes que a cozinha já tinha fechado.")),
            (_("Você gosta de viajar sem ser a trabalho?"), _("Gosto, especialmente quando posso parar porque achei bonito e não porque alguém está esperando."), _("A distância sozinha não muda o passeio. O tempo disponível muda bastante.")),
        ],
        "joice": [
            (_("Você ouve música enquanto desenha?"), _("Ouço, e canto. Aí passam três músicas e a folha tá em branco 😅"), _("Tem dia que eu quero mesmo é a música. Desenhar é desculpa pra sentar")),
            (_("Você gosta de receber opinião sem pedir?"), _("Depende de quem e da hora. Se eu tô mostrando toda feliz, espera uns cinco minutos"), _("Depois pode falar. Eu mesma pergunto \"tá estranho, né?\" antes de vc abrir a boca")),
        ],
    }
    for _cid, _conversas in _CHAT_PESSOAIS_RECORRENTES.items():
        for _i, (_pergunta, _resposta, _continuacao) in enumerate(_conversas, 1):
            CHAT_ROTEIROS[_cid].append(_chat_assunto("pessoal_" + str(_i), _pergunta,
                _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3]))

    _CHAT_PERGUNTAS_APRESENTACAO = {
        "developer_ai": _("O que você desenha nesse caderno?"),
        "developer_requirements": _("Você gosta de conversar sem organizar tudo?"),
        "developer_coding": _("Você cozinha para descansar?"),
        "developer_management": _("Como você deixa esse espaço na agenda?"),
        "developer_quality": _("E quando a explicação não funciona?"),
        "developer_project": _("Qual é o seu tipo de banco?"),
        "developer_security": _("O que ajuda a fazer essa passagem para casa?"),
        "developer_test": _("Você consegue parar de medir o tempo?"),
        "doutora_1": _("Que histórias você gosta de ouvir fora do ambulatório?"),
        "doutora_2": _("Que lugar ajuda a descansar?"),
        "st_mentora": _("E dá pra conversar sem decidir nada?"),
        "st_techlead": _("Você leva as ideias para caminhar?"),
        "st_mobile": _("Devo me preparar para os trocadilhos?"),
        "st_qualidade": _("Que tipo de história você gosta?"),
        "st_ceo": _("Como era antes das apresentações?"),
        "st_estudante": _("Como você organiza esse intervalo?"),
        "co_mentora": _("Você trabalhou muito tempo no telefone?"),
        "co_legado": _("Por que essa caneca ficou?"),
        "co_dev": _("E o que você quer para o domingo?"),
        "co_qualidade": _("Você consegue proteger sua pausa?"),
        "co_supervisora": _("O que deixa esse almoço melhor?"),
        "co_solicitante": _("Qual é uma parada boa?"),
        "joice": _("Você se incomoda com um intervalo sem mensagem?"),
        "npc_roommate": _("Que assunto você prefere?"),
        "saude_npc_recepcao": _("Como você prefere separar as duas conversas?"),
        "saude_npc_ivo": _("Vai manter a reclamação se o time ganhar?"),
        "saude_npc_celia": _("Qual jeito de mensagem você prefere?"),
        "st_npc_joana": _("Você gosta de frase curta?"),
        "st_npc_rayane": _("A tela já sofreu bastante?"),
        "st_npc_italo": _("E pra conversar com gente nova, é mais fácil por mensagem?"),
        "favor_helena": _("O que você gosta de ouvir fora da aula?"),
        "favor_nara": _("Você desenha em qualquer papel?"),
        "favor_sergio": _("Dá para contar a história sem vender a peça?"),
        "favor_malu": _("E o banco da academia?"),
        "favor_aline": _("Como você percebe que já saiu do Centro?"),
        "favor_bento": _("Ele costuma interromper a conversa?"),
        "favor_nina": _("Você gosta que perguntem sua opinião?"),
        "favor_nair": _("Sua irmã já viu o rádio?"),
        "favor_lia": _("Você quer escolher o assunto hoje?"),
        "favor_guto": _("Duas pessoas já fazem um encontro?"),
        "favor_celina": _("Você gosta de ouvir depois do filme?"),
        "favor_ademar": _("Pode ser sobre o que aconteceu hoje?"),
        "favor_dora": _("Como você visita uma exposição de folga?"),
        "favor_iara": _("Você guarda imagens sem fotografar?"),
        "copa_tomas": _("Você assiste sem olhar a classificação?"),
        "copa_danilo": _("E o que fica depois de guardar os papéis?"),
        "copa_renato": _("Você também narra as conversas?"),
    }
    for _cid, _texto in _CHAT_PERGUNTAS_APRESENTACAO.items():
        CHAT_ROTEIROS[_cid][0]["opcoes"][0]["texto"] = _texto

    _CHAT_PERGUNTAS_OPCIONAIS = {
        "npc_roommate": (_("Você combina antes de usar as coisas?"), _("O que faz quando falta um número?"), _("Precisa planejar o caminho inteiro?")),
        "saude_npc_recepcao": (_("E por mensagem, como fica?"), _("Você compra alguma coisa sempre?"), _("Qual é um intervalo bom?")),
        "saude_npc_ivo": (_("Você prefere escolher o assunto?"), _("Você gosta da conversa depois do jogo?"), _("Pode ser só ficar um pouco olhando?")),
        "saude_npc_celia": (_("Você prefere que eu espere antes de ajudar?"), _("O que torna a leitura mais tranquila?"), _("Gosta de companhia para ler?")),
        "st_npc_joana": (_("Você prefere escolher quando testar?"), _("Você costuma reler?"), _("E o clube de leitura ia ter camisa também?")),
        "st_npc_rayane": (_("Passeio também precisa de combinado?"), _("Você consegue parar sem olhar pedidos?"), _("Como teria de ser essa camisa?")),
        "st_npc_italo": (_("Você prefere placa ou companhia?"), _("O que mais vai para esse caderno?"), _("E fora da Engenharia, o que mais você curte?")),
        "favor_helena": (_("O que faz você parar num trabalho?"), _("A visita pode ficar sem parecer?"), _("Você sempre abre o caderno?")),
        "favor_nara": (_("O que você quer que apareça na placa?"), _("Precisa saber quem mora na casa?"), _("Você guarda todas as tentativas?")),
        "favor_sergio": (_("E as marcas do uso?"), _("Tem alguma peça que é só sua?"), _("Você passeia olhando outras vitrines?")),
        "favor_malu": (_("Dá para ir só conversar?"), _("Você descansa sentado também?"), _("Você gosta de ver o pessoal dançar?")),
        "favor_aline": (_("Podemos falar do seu caderno?"), _("Você consegue deixar os materiais em casa?"), _("Precisa virar uma oficina?")),
        "favor_bento": (_("Podemos falar de você também?"), _("O passeio muda seu ritmo?"), _("Você gosta de ficar quieto?")),
        "favor_nina": (_("O que você gosta na escolha do tecido?"), _("Conforto pesa tanto quanto a cor?"), _("Você comentaria o figurino do filme?")),
        "favor_nair": (_("Como fica se for empréstimo?"), _("Você acaba deixando o rádio escolher?"), _("Precisa ter uma grande história?")),
        "favor_lia": (_("Precisa marcar a próxima agora?"), _("Dá para experimentar sem receber todo mundo?"), _("Você consegue esquecer as panelas?")),
        "favor_guto": (_("Dá para continuar gostando de convidar?"), _("Que tipo de história você prefere?"), _("Você consegue guardar o comentário para depois?")),
        "favor_celina": (_("A lembrança do filme já te enganou?"), _("A reação de outra pessoa muda o filme?"), _("Consegue deixar o trabalho com a equipe?")),
        "favor_ademar": (_("Posso só fazer companhia?"), _("Você precisa comparar com o passado?"), _("Você prefere alguma coisa leve?")),
        "favor_dora": (_("A posição muda depois de conversar?"), _("Dá para voltar só com uma história?"), _("Você precisa guardar uma explicação para tudo?")),
        "favor_iara": (_("Uma cópia sozinha ainda pode valer?"), _("O que você gosta quando abre a janela?"), _("Você escolhe o que não vai mostrar?")),
        "copa_tomas": (_("O que precisa acontecer para confirmar?"), _("Consegue parar de fiscalizar?"), _("A prancheta fica guardada?")),
        "copa_danilo": (_("Você pode só conversar também?"), _("Precisa escolher uma versão no fim?"), _("Gosta de uma tarefa que só depende de você?")),
        "copa_renato": (_("Você publica conversa pessoal?"), _("Precisa narrar tudo como decisão de título?"), _("Você gosta do campo antes de começar?")),
    }
    for _cid, _perguntas in _CHAT_PERGUNTAS_OPCIONAIS.items():
        for _aid, _texto in zip(("retomada", "pessoal_1", "pessoal_2"), _perguntas):
            _assunto = next(a for a in CHAT_ROTEIROS[_cid] if a["id"] == _aid)
            _assunto["opcoes"][0]["texto"] = _texto
