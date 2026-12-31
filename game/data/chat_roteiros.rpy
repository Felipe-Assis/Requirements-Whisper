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
            (_("Qual ideia ficou só no caderno?"), _("Um app que indica música de que eu já gosto. Funcionava! Eu parei de ouvir coisa nova em uma semana"), _("Mas o desenho ficou bonito, vai. Guardei")),
            (_("Você faz algo sem recomendação automática?"), _("Às vezes escolho música só pelo nome da faixa. Já ouvi uns quarenta minutos de sapo"), _("Era relaxante até eu descobrir que tinha volume 2")),
            (_("Como é a sua pausa do almoço?"), _("Celular virado pra baixo. Dura até a primeira ideia"), _("Aí eu anoto no guardanapo, limpo a boca nele e perco a ideia 😅")),
            (_("O que te anima em aprender uma coisa nova?"), _("O começo, quando eu ainda posso perguntar \"tá, mas por quê?\""), _("Tem gente que cansa na terceira. Vc até que aguentou bem")),
            (_("Você gosta de desenhar as ideias?"), _("Gosto! Minhas setas fazem curva até eu notar que não sei pra onde ia"), _("Já apresentei um desenho de cabeça pra baixo. Entenderam igual")),
            (_("Você conversa com gente de outras áreas?"), _("Adoro! O difícil é ouvir até o fim sem já pensar nos dados 😅"), _("Outro dia o moço da padaria me explicou fermento. Fiquei meia hora e esqueci o pão")),
            (_("O que você faria numa tarde sem prazo?"), _("Ia começar um projeto às duas e precisar que alguém me tirasse de casa às seis"), _("Se vc quiser ser esse alguém, eu aceito")),
            (_("Tá conseguindo dormir, pelo menos?"), _("Tô! Agora eu anoto a ideia e não faço na mesma noite"), _("Já são nove na lista. Dois recordes na mesma semana 💡")),
        ],
        "developer_requirements": [
            (_("Como foi começar na sua área?"), _("Com medo de perguntar. Eu levava a pergunta tão pronta que nem ouvia a resposta"), _("Um dia esqueci a folha em casa. Foi a melhor entrevista do mês")),
            (_("Você gosta de caderno novo?"), _("Gosto, até a primeira página. Aí eu fico com dó de escrever"), _("Agora eu já faço um rabisco feio logo de cara. Resolve")),
            (_("O que você faz quando perde o fio?"), _("Peço pra pessoa voltar. Já tentei disfarçar e acabei perguntando sobre outra história"), _("Ela respondeu, coitada. Ficamos as duas perdidas")),
            (_("Seu café tem hora marcada?"), _("Tem, mas ele esfria me esperando"), _("Hoje esquentei a mesma xícara três vezes. Na quarta eu desisti dela")),
            (_("Você consegue descansar sem planejar?"), _("Mal. Na última folga eu fiz uma lista do que ia descansar"), _("Cumpri dois itens. O terceiro era \"não fazer lista\"")),
            (_("O que deixa uma conversa boa?"), _("Alguém dizer \"não entendi\" logo no começo. Aí todo mundo respira"), _("Quase sempre tinha mais gente sem entender. Eu, inclusive")),
            (_("Tem pergunta de que você se arrepende?"), _("As que eu fiz já sabendo a resposta que queria"), _("A pessoa percebe, vc acredita? Responde com aquela educação e muda de assunto")),
            (_("Já descobriu a receita daquele café?"), _("Ainda não. Se alguém te contar, me passa 🙂"), _("E queria uma conversa nossa que não terminasse com \"então ficamos assim\"")),
        ],
        "developer_coding": [
            (_("Você cozinha seguindo receita?"), _("Na primeira vez, sim. Na segunda eu já troco três coisas e digo que é a mesma"), _("Aí o molho sai outro. Eu falo que era a ideia")),
            (_("Você gosta de trabalhar em silêncio?"), _("Gosto, mas silêncio de sala cheia me incomoda. Dá pra ouvir alguém mastigando"), _("Prefiro avisar que vou sumir uma hora. Funciona melhor que cara feia")),
            (_("Qual é uma pergunta difícil de responder?"), _("\"É só uma alteração pequena?\" Me mostra primeiro. Pequena pra quem?"), _("Teve uma que era trocar uma palavra. Levei dois dias")),
            (_("Como você decide a hora de parar?"), _("Quando eu começo a xingar uma linha que não fez nada"), _("No outro dia ela continua igual, e eu acho o erro em outra")),
            (_("Você sente falta de algum hábito antigo?"), _("Almoçar longe da mesa. Tô tentando voltar"), _("Ontem consegui. Descobri que tem uma árvore ali fora. Dizem que é antiga")),
            (_("Você prefere explicar ou mostrar?"), _("Mostrar. Explicando eu pulo etapa sem perceber"), _("Outro dia alguém travou no passo dois. O passo dois só existia na minha cabeça")),
            (_("Você começa muitos projetos por diversão?"), _("Começo. Tenho pasta que é só o nome do projeto e mais nada"), _("Os nomes são bons, viu. Dava pra viver disso")),
            (_("Qual é o plano pra depois da entrega?"), _("Chegar em casa a tempo de fazer janta sem pressa"), _("E se sobrar dúvida, blz, pergunta. Eu não vou sumir")),
        ],
        "developer_management": [
            (_("Você já se perdeu na própria agenda?"), _("Já reservei uma hora para organizar a agenda e marquei outra reunião em cima"), _("Fui à reunião. A agenda continua como estava")),
            (_("Como você escolhe o almoço?"), _("Pelo tempo que eu tenho para ficar sentado"), _("Um dia pedi peixe com vinte minutos no relógio. Não recomendo. Tinha espinha")),
            (_("Qual convite você gosta de receber?"), _("Um que diga a hora de acabar"), _("Quando não diz, eu passo a festa calculando. Já me pediram para deixar o relógio na porta")),
            (_("Você consegue mudar um plano sem culpa?"), _("Consigo quando aviso cedo"), _("Uma vez deixei para avisar no dia. Três pessoas já estavam no ônibus. Eu lembro até hoje")),
            (_("Tem alguma coisa que você não põe no calendário?"), _("Conversa de corredor. Já tentei marcar quinze minutos para isso e ninguém apareceu"), _("Nem eu, para ser justo")),
            (_("Como você reage a uma semana cheia?"), _("Vejo o que dá para tirar. Antes eu só trocava as cores do calendário"), _("Ficava lindo. E continuava não cabendo")),
            (_("O que você gosta de fazer sem coordenar?"), _("Ir num passeio que outra pessoa organizou"), _("Eu só levo a água. Quase não pergunto a que horas voltamos. Quase")),
            (_("Vai fazer planos para depois?"), _("Vou, mas primeiro quero uma sexta inteira sem nada depois das cinco"), _("Se alguém marcar alguma coisa nela, eu finjo que não vi o convite")),
        ],
        "developer_quality": [
            (_("Você aprende bem ouvindo?"), _("Só ouvindo, não. Eu digo \"entendi\" e descubro em casa que não"), _("Preciso fazer com a mão e errar uma vez. Aí fica")),
            (_("Qual dúvida você gosta de ouvir?"), _("A que já vem com um caso. \"Aconteceu isso, por quê?\""), _("Pode ser um caso bobo. Os bobos costumam ser os que derrubam a gente, né")),
            (_("Você também adia coisas?"), _("Livro. Vou escolher um e leio a contracapa de seis"), _("No fim levo o primeiro. Os outros cinco eu conheço bem de costas")),
            (_("Você prefere companhia numa caminhada?"), _("Prefiro. Mas andar mesmo, sem parar a cada esquina para fazer foto"), _("Se for para parar, que seja por pastel")),
            (_("Como você diz que não sabe?"), _("Digo \"não sei, vou ver\". E tenho que ir ver, senão perguntam de novo"), _("Já ficaram três dias me cobrando uma resposta. Com razão")),
            (_("O que você faz quando um exemplo não ajuda?"), _("Troco. Já insisti num exemplo de elevador com quem tinha medo de elevador"), _("A pessoa não ouviu nada do que eu disse depois do segundo andar")),
            (_("Você guarda perguntas antigas?"), _("Guardo algumas minhas, do começo. São de dar vergonha 🙂"), _("Quando perco a paciência com alguém, releio duas. Passa na hora")),
            (_("Vai sentir falta de quê?"), _("Das suas perguntas no meio do café, quando eu já tinha guardado o caderno"), _("E dos cafés em que ninguém perguntou nada. Esses também foram bons")),
        ],
        "developer_project": [
            (_("Qual banco de praça passa na sua avaliação?"), _("O que tem encosto e fica na sombra"), _("Conheço um que tem os dois. Está sempre ocupado pelo mesmo senhor")),
            (_("Você gosta de montar coisas em casa?"), _("Às vezes. Levo mais tempo escolhendo a parede do que montando a estante"), _("Montei uma em uma hora. Ela ficou no corredor por dois meses")),
            (_("Você fala pouco por escolha?"), _("Em geral, sim. Penso devagar e a conversa anda"), _("Quando a minha resposta fica pronta, já estão pedindo a conta")),
            (_("Como é um passeio bom?"), _("Um que tem onde sentar. O resto eu negocio"), _("Já mudei um caminho inteiro por causa de uma sombra. Valeu a pena")),
            (_("Você prefere desenho no papel ou na tela?"), _("Papel. Na tela, até o que eu não sei parece decidido"), _("No papel dá para ver onde a mão tremeu")),
            (_("Você muda de opinião fácil?"), _("Não. Demoro, mas mudo"), _("Uma vez mudei no meio de uma frase. Tive de terminar discordando de mim")),
            (_("O que você observa num lugar novo?"), _("Por onde as pessoas cortam caminho. A grama gasta conta mais do que a placa"), _("Depois eu procuro um banco")),
            (_("Já sabe o que vai fazer na folga?"), _("Dar uma volta sem desenhar nada"), _("E sentar. Você já imaginava")),
        ],
        "developer_security": [
            (_("Você escuta música no caminho?"), _("Na ida, sim. Na volta eu tiro o fone um ponto antes de casa"), _("Gosto de ouvir a rua. Tem um cachorro que late sempre no mesmo portão")),
            (_("O que você faz numa fila?"), _("Leio. Quando a fila anda, perco a linha e leio a mesma página de novo"), _("Já terminei um capítulo no banco e não lembro como acabou")),
            (_("Você gosta de conversar por mensagem?"), _("Gosto. Escrevo, apago e escrevo de novo"), _("Quando chega \"está bem\", foram quatro tentativas")),
            (_("Como você escolhe uma leitura?"), _("Pelo tamanho do bolso. Livro bom que fica em casa não me ajuda no ônibus"), _("Tenho um que já fez mais viagens do que eu")),
            (_("Você consegue deixar o celular de lado?"), _("Consigo, se eu avisar antes. Sem aviso, alguém acaba ligando para o escritório"), _("Já ligaram. Eu estava no cinema")),
            (_("O que te faz confiar numa conversa?"), _("A pessoa poder dizer \"isso eu não quero contar\" e ninguém insistir"), _("Eu mesmo digo bastante. Você já deve ter reparado")),
            (_("Você prefere manhã ou noite?"), _("O fim da tarde, quando os ônibus enchem e as lojas fecham"), _("Dura uns vinte minutos. Se eu saio no horário, pego inteiro")),
            (_("E aí, o que você achou de trabalhar comigo?"), _("Você pergunta antes de mexer nas coisas. Isso é mais raro do que parece"), _("E, se quiser conversar sem ser de trabalho, eu também sei. Só preciso de um minuto para começar")),
        ],
        "developer_test": [
            (_("Você joga para ganhar sempre?"), _("Eu falo que é só por diversão. Aí eu perco e quero outra"), _("E se eu ganhar? Também quero outra. Acho que o problema é o jogo ser bom")),
            (_("O que você faz enquanto espera?"), _("Pego o celular e esqueço o que eu tava esperando"), _("Já perdi o ônibus olhando a que horas o ônibus passava 👀")),
            (_("Você gosta de explicar um jogo novo?"), _("Gosto, mas começo pela exceção da exceção. Ninguém aguenta"), _("Agora eu deixo jogar errado uma rodada. Aí a pessoa pergunta sozinha")),
            (_("Tem alguma habilidade em que você é iniciante?"), _("Cozinhar. A receita diz sete minutos e o fogão discorda"), _("E se o fogão estiver certo? Já testei com dois cronômetros. Queimou nos dois")),
            (_("Como você lida com uma partida ruim?"), _("Levanto e bebo água. Senão eu começo a achar que o dado é viciado"), _("Uma vez joguei o dado cem vezes pra conferir. Era só azar mesmo")),
            (_("Você prefere fazer algo sozinho?"), _("Às vezes. Depois de um dia inteiro falando, uma louça quieta é ótimo"), _("No dia seguinte já quero alguém reclamando da minha jogada")),
            (_("Você se cansa de ser o rápido da turma?"), _("Um pouco. Todo mundo me olha e eu saio correndo sem saber pra onde"), _("Outro dia respondi antes da pergunta acabar. Acertei, mas era outra pergunta")),
            (_("Vai cronometrar o último dia também?"), _("Não! Esse vai devagar, prometo"), _("Quer dizer, eu olhei a hora agora. Mas foi sem querer")),
        ],
        "doutora_1": [
            (_("Você prefere uma pausa curta ou um passeio longo?"), _("Uma pausa curta que aconteça. O passeio longo eu planejo desde o ano passado"), _("Hoje foram doze minutos e um café sentada. Contei como férias")),
            (_("O que você gosta de observar na cidade?"), _("Os bancos. De manhã alguém espera, ao meio-dia alguém almoça, de noite alguém namora"), _("O mesmo banco. Deve ter mais história do que o meu consultório")),
            (_("Você lê fora da sua área?"), _("Leio contos. Cabem entre o jantar e o sono"), _("Romance eu durmo na página nove. Faz um mês que estou na página nove")),
            (_("Como você se desliga depois do trabalho?"), _("Demoro. Chego em casa ainda falando alto, como no corredor"), _("Em casa já sabem: primeiro o banho, depois as notícias")),
            (_("Você gosta de feira?"), _("Gosto. Pergunto de onde veio a fruta e fico ouvindo"), _("Fui comprar limão e saí com a história de um sítio inteiro. Esqueci o limão")),
            (_("Você planeja as férias com antecedência?"), _("Marco os dias. O lugar eu decido quando chega perto"), _("No ano passado fiquei em casa e dormi. Foi a melhor viagem")),
            (_("O que você faz quando alguém pede um conselho fora do trabalho?"), _("Pergunto se quer conselho ou companhia. Quase sempre é companhia"), _("O difícil é não receitar nada")),
            (_("Ficou faltando a gente conversar alguma coisa?"), _("A que ficou pela metade no corredor, quando me chamaram"), _("Você ia me contar uma coisa. Eu lembro, viu? Pode terminar")),
        ],
        "doutora_2": [
            (_("Você gosta de encontrar café novo?"), _("Gosto, se a cadeira deixar. Já tomei um café ótimo quase de pé"), _("Tem um balcão perto de casa que me aceita há anos. O café é ruim, mas ninguém me apressa")),
            (_("Você acompanha séries?"), _("Começo muitas. Durmo no segundo episódio e acordo no quinto"), _("Aí peço para alguém me contar. Costuma ficar melhor do que a série")),
            (_("O que tem na sua bolsa além do trabalho?"), _("Uma fruta e um livro. A fruta eu como"), _("O livro já conhece a cidade toda. Só não foi aberto ainda")),
            (_("Você gosta de chuva?"), _("Gosto de ouvir da janela. Debaixo dela, com sapato novo, nem tanto"), _("Ontem voltei descalça da esquina. O porteiro não comentou, e eu agradeci")),
            (_("Você prefere conversar andando ou sentada?"), _("Andando para começar. Quando a história fica boa, eu preciso sentar"), _("Só não prometo chegar rápido. Eu paro em vitrine até de ferragem")),
            (_("Qual é uma boa maneira de discordar de você?"), _("Me conte o que você viu e eu não vi"), _("Um paciente fez isso comigo na terça, com toda a calma. Ele tinha razão, sabe?")),
            (_("Você consegue celebrar coisas pequenas?"), _("Estou aprendendo. Ontem comemorei ter saído no horário"), _("Comprei um pão doce e comi no caminho. Ninguém soube. Agora você sabe 🙂")),
            (_("Achou muito lugar bom para sentar?"), _("Poucos. Mas já fiz uma lista"), _("Quando a gente se sentar num deles, quero ouvir você reclamar de outra coisa que não seja prazo")),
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
            (_("Vai sumir uns dias depois da entrega?"), _("Vou. Quero uma semana sem ninguém me chamar de urgente"), _("Depois eu volto. Gosto desse pessoal, só não conta pra eles")),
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
            (_("E a pilha de livros, diminuiu?"), _("Cresceu! Comprei três nessas semanas e não abri nenhum"), _("Agora eu leio, vc vai ver. Já separei até o marcador")),
        ],
        "st_ceo": [
            (_("Você consegue contar uma história sem pitch?"), _("Consigo! Quer ver? Hoje eu perdi o ônibus. Fim"), _("Não falei o tamanho do mercado de ônibus nem nada. Tô evoluindo, meu")),
            (_("Você era organizado com dinheiro na faculdade?"), _("Nada! Eu contava os dias da bolsa no calendário da cozinha"), _("Na última semana era macarrão. Na outra também, mas sem queijo")),
            (_("Qual é uma pausa difícil para você?"), _("Almoço sem celular. Dura uns quatro minutos"), _("Ontem cheguei a dez. Ninguém aplaudiu, mas eu contei pra todo mundo")),
            (_("Você se perde falando de ideia nova?"), _("Direto. Começo no app e, quando vejo, já tô abrindo filial"), _("Aí alguém pergunta quem vai fazer. Três palavras, meu. Acaba comigo")),
            (_("Você tem medo de ficar para trás?"), _("Tenho, meu. Tem noite que eu fico olhando o app dos outros"), _("Aí eu fecho e vou dormir. Senão no dia seguinte eu chego pedindo dez coisas pro pessoal")),
            (_("Você gosta de contar como começou?"), _("Gosto, mas cada vez sai mais bonito. Já tem até pôr do sol"), _("Na verdade foi num dia comum e ninguém sabia se ia dar certo. Eu principalmente")),
            (_("O que faria sem precisar impressionar ninguém?"), _("Churrasco em Campinas, de chinelo, sem falar da empresa"), _("Quer dizer, vão perguntar. Mas aí eu respondo com a boca cheia")),
            (_("Já ensaiou o pitch até dormindo?"), _("Já! Faz uma semana que eu apresento pro travesseiro"), _("Ele não faz pergunta difícil. Vou sentir falta")),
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
            (_("Você sente falta da época do telefone?"), _("Das pessoas, sim. Do telefone tocando com a boca cheia, não"), _("Até hoje eu mastigo depressa. Ninguém mais liga, e eu continuo")),
            (_("Você consegue manter uma mesa organizada?"), _("Metade dela. A outra metade tem três papéis que ninguém quer assumir"), _("Um está lá desde agosto. Já virou descanso de copo")),
            (_("Qual história você gosta de escutar?"), _("A que vem com o detalhe que a pessoa pede desculpa por contar"), _("Costuma ser o melhor pedaço. O resto eu já li no chamado")),
            (_("Você gosta de rotina?"), _("Gosto. Café, janela, depois o mundo"), _("Quando me interrompem antes da janela, eu fico o dia inteiro procurando o que esqueci")),
            (_("O que você faz para descansar a voz?"), _("Ando quinze minutos calada. Passei o dia inteiro falando"), _("Se quiser vir, venha. Só não estranhe: eu sou ótima companhia muda")),
            (_("Você prefere combinar ou improvisar?"), _("Combinar, se tem mais gente. Já organizaram um improviso para mim e quem lavou a louça fui eu"), _("Sozinha eu improviso muito bem")),
            (_("Você ainda aprende com gente começando?"), _("Muito. Outro dia me perguntaram para que servia um formulário e eu não soube responder"), _("Fui descobrir. Não servia para nada desde 2016")),
            (_("A gente vai continuar se falando?"), _("Vai, sim! E eu quero um café sem ninguém escrevendo ata"), _("Eu prometo não anotar nada. Vai ser difícil")),
        ],
        "co_legado": [
            (_("Por que você ainda usa aquela caneca?"), _("Porque é boa. O pessoal fala da data, mas eu gosto é do jeito que ela encaixa na mão"), _("Já me deram três novas. Uso para guardar caneta")),
            (_("Você guarda coisas demais?"), _("Guardo cabo. Tem uma gaveta que não abre mais, de tão cheia"), _("Outro dia precisei de um cabo. Estava lá, com certeza. Comprei outro")),
            (_("Você gosta de contar causos?"), _("Gosto. Só peço que me avisem quando o elevador chegar"), _("Uma vez contei um inteiro para o porteiro. Ele estava de fone")),
            (_("Como é um sábado bom?"), _("Um em que o telefone não toca"), _("Teve um em 2014. Ainda lembro do pastel")),
            (_("Você se acostuma fácil com lugar novo?"), _("Demoro. Primeiro eu descubro onde fica o café, depois as pessoas"), _("No andar novo levei uma semana para achar o banheiro certo. O errado era mais perto")),
            (_("Você muda coisas da sua casa?"), _("Mudei o interruptor da cozinha de lugar. Meu braço ainda procura o antigo"), _("Faz dois anos. O braço é teimoso, puxou a mim")),
            (_("Que assunto não tem a ver com 2008?"), _("O jantar de hoje. Estou entre sopa e nada"), _("Se você disser café, eu vou fingir que o sinal caiu")),
            (_("Vai querer festa quando se aposentar?"), _("Sem placa e sem discurso. Um pão de queijo resolve"), _("E pode continuar perguntando. Eu tenho causo até a aposentadoria e uns dois para depois")),
        ],
        "co_dev": [
            (_("Quantas abas você tem abertas?"), _("Quarenta e uma. Fechei uma ontem e abri três pra ver se fiz certo"), _("O navegador já nem mostra o nome, só um risquinho kkk")),
            (_("Você escuta lo-fi fora do trabalho?"), _("Escuto. Mas toca a primeira nota e minha mão procura o teclado"), _("Tô tentando ouvir samba. Com samba eu não programo nem se quiser")),
            (_("Você gosta de aprender ferramenta nova?"), _("Adoro, até a parte de instalar. Aí eu passo a noite brigando com a versão"), _("Quando funciona já tem outra mais nova. Pô")),
            (_("Você consegue sair de casa sem levar notebook?"), _("Consigo, mas volto da esquina duas vezes pra ver se esqueci alguma coisa"), _("Era só a leveza da mochila mesmo 😅")),
            (_("O que você cozinha?"), _("O que der em uma panela. Macarrão, arroz, macarrão com arroz"), _("O último não recomendo. Mas foi uma panela só, né")),
            (_("Você muda de opinião depois de conversar?"), _("Mudo. Só que eu continuo defendendo a ideia velha mais uns dois minutos, por educação"), _("O Jorge já percebeu. Ele olha pro relógio e espera kkk")),
            (_("O que quer aprender sem usar no currículo?"), _("Desenhar. Hoje meu cachorro parece uma mesa"), _("Mostrei pra umas pessoas e perguntaram de que madeira era")),
            (_("Vai descansar depois destas semanas?"), _("Vou! Botei na agenda: domingo, não fazer nada, das nove às seis"), _("Tá, eu ouvi o que eu falei. Vou apagar o horário 😅")),
        ],
        "co_qualidade": [
            (_("Você registra mesmo o café ruim como incidente?"), _("Só em conversa. Se eu abrisse chamado, teria de anexar evidência"), _("E ninguém merece receber aquela evidência")),
            (_("Você gosta de fazer lista em casa?"), _("Só de mercado. Sem lista eu volto com quatro mostardas"), _("Tenho três em casa. Uma foi antes da lista")),
            (_("Qual lazer você consegue terminar?"), _("Filme curto, escolhido antes de sentar"), _("Se eu for escolher na hora, vejo quarenta trailers e durmo. Já aconteceu mais de uma vez")),
            (_("Você gosta de fazer algo de improviso?"), _("Gosto, se alguém levar água"), _("Improviso sem água eu só fiz uma vez. Tenho fotos, e ninguém está sorrindo")),
            (_("O que você faz quando está cansada?"), _("Aviso. \"Hoje estou curta.\" Funciona melhor do que as pessoas descobrirem sozinhas"), _("O Kauã já me trouxe café sem falar nada. Registrei como boa prática")),
            (_("Você gosta de silêncio?"), _("Gosto. Depois de reunião longa, uma mesa quieta é um presente"), _("E não estou brava. Quando eu estiver, você vai saber")),
            (_("Você tem uma coleção?"), _("Marcadores de livro. Compro, perco dentro do livro e compro outro"), _("Um dia abro todos e descubro que sou rica")),
            (_("Ficou alguma coisa boa dessa correria?"), _("Você avisando que faltava uma coisa antes de alguém perguntar"), _("Já o café decente continua pendente")),
        ],
        "co_supervisora": [
            (_("Como você faz uma pausa na central?"), _("Levanto e saio. Se eu fico sentada, vem alguém com uma duvidazinha"), _("Duvidazinha dura vinte minutos. Eu já contei")),
            (_("Você gosta de conversar com gente fora do trabalho?"), _("Gosto. É tão bom ouvir um problema que não é meu"), _("Eu escuto, digo \"olha, que coisa\" e volto para o meu suco")),
            (_("Qual é um almoço tranquilo?"), _("Aquele em que eu termino de mastigar antes de alguém dizer \"rapidinho\""), _("Aconteceu na terça. Contei para a central inteira")),
            (_("Você prefere feira ou mercado?"), _("Feira, se eu tiver a manhã. Mercado, se eu tiver o que fazer depois"), _("Na feira me chamam de freguesa. No mercado me chamam no alto-falante. Prefiro freguesa")),
            (_("Você consegue delegar fora do trabalho?"), _("Mal. Peço e já vou atrás ver se fizeram"), _("Em casa me deram uma tarefa só: ficar sentada. Levantei duas vezes")),
            (_("Que assunto você evitaria numa folga?"), _("Meta. Se alguém falar em meta no churrasco, eu vou para perto do carvão"), _("Lá pelo menos o barulho é de comida")),
            (_("Você gosta de receber gente em casa?"), _("Gosto, se me deixarem sentar. Já passei uma festa inteira na cozinha ouvindo todo mundo rir"), _("Agora eu faço uma travessa só. Acabou, acabou")),
            (_("Já conseguiu agradecer todo mundo?"), _("Estou tentando, mas o telefone sempre toca no meio"), _("Olha, hoje consegui dois")),
        ],
        "co_solicitante": [
            (_("Você conhece muito da cidade pelos trajetos?"), _("Conheço onde dá pra parar. Banheiro limpo eu sei de cor"), _("Tem um posto perto de Magé que devia ganhar prêmio")),
            (_("O que você leva para uma viagem curta?"), _("Água e biscoito. Já confiei em \"chego antes do almoço\" e almocei às quatro"), _("Agora o biscoito mora no porta-luvas. Tem um de emergência que eu não conto pra ninguém")),
            (_("Você gosta de tirar foto na estrada?"), _("Só parado. Tirei uma linda da serra e, quando fui ver, era o meu dedo"), _("Mas o dedo ficou com uma luz boa")),
            (_("Como é voltar depois de um dia na rua?"), _("Preciso andar um pouco. Se eu sento direto, fico ouvindo o motor"), _("Minha rua tem uns duzentos metros. Dou três voltas e o vizinho já acena")),
            (_("Você prefere conversa curta?"), _("Prefiro conversa que espera. O sinal cai, eu volto e ela continua lá"), _("Já respondi bom dia às seis da tarde. Era sincero")),
            (_("O que você faz com um trajeto que mudou?"), _("Aviso logo que vou atrasar. Já falei que tava chegando e ainda tava na garagem, né"), _("Uma vez avisei e cheguei antes. Ficaram desconfiados")),
            (_("Tem algum lugar a que quer voltar sem trabalhar?"), _("Uma praça onde eu só comi um salgado em pé"), _("Tinha um coreto e tudo. Vi de longe, com a mão cheia de guardanapo")),
            (_("E agora, vai parar de ligar?"), _("Pra reclamar, tomara! Se eu ligar, é pra conversar"), _("Já combinei comigo uma volta naquela praça. Dessa vez eu sento")),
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
            "developer_requirements": (_("Eu gosto de voltar naquelas etapas quando a lista de tarefas cresce e ninguém lembra mais por quê"), _("Não precisa decorar a ordem. Me diz onde vc se perdeu e a gente começa dali")),
        },
        "saude_reg_entrevista": {
            "developer_requirements": (_("Aquele caso que elas contaram valeu mais que a lista que a gente levou"), _("E olha que a lista era bonita. Ficou na pasta 🙂")),
            "doutora_1": (_("Eu contei o trabalho que dá procurar informação espalhada. No fim do dia são muitos minutos"), _("Se nas suas anotações isso parece só comodidade, venha ver um atendimento")),
            "doutora_2": (_("Gostei de falar da rotina. Tem palavra que a gente usa todo dia e só acha que é clara"), _("Se ficou alguma dúvida, volte. Eu conto de novo, com outro paciente na história")),
        },
        "saude_reg_classificacao": {
            "developer_requirements": (_("Separar as anotações ajudou. Tinha pedido, regra e palpite tudo na mesma pilha"), _("E o que era dúvida continua dúvida. Só mudou de coluna, coitada")),
            "developer_quality": (_("Eu queria ver a diferença no exemplo, não no nome da coluna"), _("Quando duas pessoas põem a mesma frase em lugares diferentes, aí a conversa fica boa, né")),
        },
        "saude_reg_casos_uso": {
            "developer_requirements": (_("Foi no caminho que dá errado que apareceu a pergunta que faltava"), _("Paciente sem documento não é erro de ninguém. Acontece toda manhã, e o sistema tem que saber o que fazer")),
        },
        "saude_reg_inspecao": {
            "developer_requirements": (_("A frase lia bem e cada um entendeu uma coisa. Foi bom descobrir isso em voz alta"), _("E ninguém perguntou quem escreveu. Ainda bem 🙂")),
        },
        "saude_reg_arquitetura": {
            "developer_project": (_("Cada alternativa cobra alguma coisa depois. Eu queria isso escrito ao lado das caixas"), _("No desenho, tudo aguenta. No servidor é outra conversa")),
            "developer_coding": (_("Eu insisti na manutenção porque alguém vai cuidar disso depois. Costuma ser eu"), _("Prefiro o simples que dá pra consertar numa sexta")),
            "developer_test": (_("Eu só pensava numa coisa: dá pra testar cada parte sem ligar tudo?"), _("E se não der? Aí a gente descobre no pior dia. Melhor desenhar agora")),
            "developer_ai": (_("Eu levei serverless pra mesa todo animado. Aí perguntaram quem ia monitorar 😅"), _("Era pra comparar, não pra ganhar. Mas bora admitir, o desenho era bom")),
        },
        "saude_reg_testes": {
            "developer_quality": (_("Eu queria que outra pessoa conseguisse conferir sem ter que me ligar"), _("Falar do plano não aprova nada. O que vale é o que ficou registrado, passando ou não")),
            "developer_security": (_("Eu fui direto em quem não pode entrar. O caminho permitido todo mundo já testa"), _("Só considero protegido depois de ver a porta recusar")),
        },
        "saude_reg_implantacao": {
            "developer_management": (_("Meu receio era o entusiasmo do dia passar por cima do que ainda faltava confirmar"), _("\"Ainda não\" também é resposta de checklist. Eu até reservei espaço para ela")),
            "developer_quality": (_("A tela abriu, ótimo. E o que foi que a gente conferiu?"), _("Quero que quem chegar depois encontre a mesma prova que nós vimos")),
        },
        "st_reg_mvp": {
            "st_mentora": (_("A gente cortou coisa pra dar tempo de ouvir quem usa. Doeu, mas cortou"), _("Prefiro pouca coisa funcionando na mão da Bia. Promessa a gente já tem bastante 🙂")),
            "st_techlead": (_("No começo eu só queria um caminho de dados que o time inteiro entendesse"), _("E que cada parte tivesse dono. Já te contei do sistema sem dono? Caiu numa sexta, às seis. Ninguém atendeu")),
            "st_mobile": (_("Eu gostei da parte de voltar logo pra ver se a pessoa conseguiu usar"), _("Só não pode ser na pressa. Já fui correndo corrigir uma tela e quebrei a do lado 😅")),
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
            "st_qualidade": (_("Eu queria saber o que quer dizer \"pronto\". Cada um tinha o seu"), _("Número eu até olho. Mas se a pessoa tocou em Salvar três vezes, eu quero ver onde travou 👀")),
        },
        "st_reg_lgpd": {
            "st_techlead": (_("Eu fiquei pensando no que a gente nem precisava guardar"), _("Dado que você não guarda não vaza. Levei uns anos e um susto pra aprender")),
            "st_qualidade": (_("Eu brigo com campo a mais. Todo mundo quer pedir \"só mais um\""), _("E combinado não testa nada sozinho. Tem que excluir uma conta e ver se sumiu mesmo")),
            "st_estudante": (_("Eu só queria saber o que acontece com a minha conta, sem aula de contrato"), _("Quando me pedem pra confiar antes de explicar, aí é que eu desconfio")),
        },
        "co_reg_manutencao": {
            "co_mentora": (_("Tem gente usando o SGC neste minuto. Eu gosto de começar por aí"), _("Quando alguém chama de sistema velho, eu pergunto quem vai avisar a fila das nove")),
            "co_legado": (_("Eu queria que vissem o SGC trabalhando, não numa foto antiga"), _("Defeito ele tem. Mas metade das esquisitices tem dono e motivo. A outra metade sou eu")),
            "co_dev": (_("Eu queria código novo. Ainda quero, tá? Só parei de querer apagar o que eu não entendi"), _("Agora eu pergunto por que existe. Às vezes a resposta é uma sexta-feira de 2010 kkk")),
            "co_qualidade": (_("Eu queria duas coisas: conferir e poder voltar"), _("Não é para barrar novidade. É para dormir depois dela")),
        },
        "co_reg_legado": {
            "co_mentora": (_("Ler a rotina rendeu pergunta que nenhuma apresentação ia render"), _("Se o manual diz uma coisa e o sistema faz outra, anote as duas. Depois a gente vai atrás")),
            "co_legado": (_("O manual dizia uma coisa e a rotina fazia outra. O manual fui eu que escrevi, então pode reclamar"), _("E não confie só na minha memória. Ela também é de 2008")),
        },
        "co_reg_elicitacao": {
            "co_mentora": (_("A gente pediu um caso, e \"resolvido\" passou a ter dois tamanhos"), _("É a parte de que eu mais gosto. A mesma palavra e duas pessoas se olhando")),
            "co_supervisora": (_("Eu falei da fila porque sou eu que vejo a fila. Não é amor por tela velha"), _("Se facilita para um e dobra para a minha equipe, olha, a gente precisa conversar antes")),
            "co_solicitante": (_("Eu só queria saber o que fizeram sem ligar de novo"), _("Pra mim \"resolvido\" sem explicação é só uma palavra. Eu ligo do mesmo jeito, né")),
        },
        "co_reg_classificacao": {
            "co_mentora": (_("Deu trabalho separar o que a pessoa precisa do que ela pediu"), _("Ela costuma ter razão no problema. Na solução, nem sempre. Nem eu")),
            "co_qualidade": (_("Prazo é obrigação. Preferência é preferência. Na mesma lista, os dois ficam com a mesma cara"), _("E o que falta confirmar tem de aparecer como pendente. Não some sozinho")),
        },
        "co_reg_criterio": {
            "co_mentora": (_("Com um exemplo, o critério deixou de ser enfeite"), _("Eu testo assim: dou para alguém de fora ler. Se a pessoa souber conferir, está bom")),
            "co_dev": (_("Ficou combinado: solução vazia não resolve nada. O chamado segue Em atendimento e a tela mostra o que falta"), _("Gosto de saber disso antes de escrever o código. Depois eu já me apeguei, pô")),
        },
        "co_reg_inspecao": {
            "co_mentora": (_("O que faltava no texto me interessou tanto quanto o que estava errado"), _("Achar o buraco agora custa uma conversa. Mais tarde custa um sábado")),
            "co_qualidade": (_("Procurei o perfil que ninguém citou e o passo que todo mundo achou óbvio"), _("Prefiro duas páginas que eu consigo conferir a vinte que concordam comigo")),
        },
        "co_reg_transicao": {
            "co_mentora": (_("O difícil era mudar uma parte sem a central acordar em outro sistema"), _("E alguém tem de avisar quem usa. O diagrama não telefona para ninguém")),
            "co_legado": (_("Eu queria saber de quem é cada pedaço enquanto os dois sistemas estiverem ligados"), _("Trocar o nome na tela é fácil. A rotina lá atrás nem fica sabendo")),
            "co_dev": (_("O adaptador é um tradutor, e tradutor também erra"), _("Então eu confiro o que ele entendeu do SGC. Até agora ele só me enganou uma vez 😅")),
        },
        "co_reg_verificacao": {
            "co_qualidade": (_("Eu queria ver a recusa. Acesso negado também é resultado esperado"), _("E o registro precisa dizer quem tentou. Sem mostrar dado que ninguém pediu")),
            "co_dev": (_("Reabrir e fechar tinha que deixar rastro na trilha, não só trocar o nome do estado"), _("Aí eu rodo de novo e consigo falar o que mudou. Antes eu falava \"ué\" kkk")),
        },
    }
    for _rota, _fatos in CHAT_FATOS.items():
        for _fato in _fatos:
            for _cid, (_resposta, _continuacao) in _CHAT_RETORNOS_FATOS.get(_fato["id"], {}).items():
                CHAT_ROTEIROS[_cid].append(_chat_assunto("fato_" + _fato["id"],
                    _("Podemos retomar: {tema}?").format(tema=_fato["titulo"]),
                    _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3], fato=_fato["id"]))

    _CHAT_DESPEDIDAS = {
        "developer_ai": _("Me chama, com ideia boa ou ruim. As ruins rendem mais desenho"),
        "developer_requirements": _("Aparece com dúvida, com café ou sem nada. Vc não precisa de pauta pra falar comigo"),
        "developer_coding": _("Manda mensagem quando quiser. Se eu demorar, é janta no fogo"),
        "developer_management": _("Não vou marcar o próximo oi. É a primeira vez que eu não marco uma coisa. Pode chamar quando quiser"),
        "developer_quality": _("Se aparecer dúvida, a gente pensa junto. Se não aparecer, a gente toma café, que também é bom"),
        "developer_project": _("Se você me vir pela cidade, chame. Eu devo estar sentado"),
        "developer_security": _("Pode chamar. E pode dizer que hoje não, que eu entendo. Eu também digo"),
        "developer_test": _("Não precisa ter bug pra me chamar. E se for jogo? Aí me chama mais rápido"),
        "doutora_1": _("Quando nos virmos fora do ambulatório, me conte da sua semana. Eu prometo não perguntar do sistema"),
        "doutora_2": _("Se quiser conversar, me chame. E se achar um lugar com cadeira boa, me chame na mesma hora"),
        "st_mentora": _("Bora marcar aquele café sem pauta? E me lembra da água, que eu não aprendi nada nessas semanas 🙂"),
        "st_techlead": _("Se ficar alguma dúvida, manda. Se for convite pra caminhar, manda também, que esse eu respondo mais rápido"),
        "st_mobile": _("Continua me chamando, hein! Nem precisa ter bug. O trocadilho eu mando por minha conta kkk"),
        "st_qualidade": _("Me chama pra pedir livro emprestado, pra conversar na pausa, pra nada tb. Eu gosto 😄"),
        "st_ceo": _("Manda um oi sem motivo de vez em quando. Prometo responder sem slide"),
        "st_estudante": _("Manda mensagem, tá? Se eu demorar é aula, não é vc. E nem precisa ser sobre o app 😂"),
        "co_mentora": _("Me chame quando quiser. Sem protocolo, sem assunto e, de preferência, com café"),
        "co_legado": _("Se quiser um causo, é só pedir. Se quiser outro assunto, também serve. Eu dou um jeito de chegar em 2008"),
        "co_dev": _("Me chama, pô! Se for pra sair de perto do computador, chama duas vezes, que na primeira eu falo que já vou"),
        "co_qualidade": _("Me chame para uma pausa. Eu deixo a ata na mesa. A opinião sobre o café vai comigo"),
        "co_supervisora": _("Me chame fora da central. Se eu demorar, é porque estou almoçando sentada. Comemore comigo"),
        "co_solicitante": _("Manda um oi quando quiser. Se eu estiver dirigindo, respondo na próxima padaria"),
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
            (_("Você já criou alguma coisa só para rir?"), _("Uma lista de nomes pra projeto que não existe. Tem uns trinta"), _("O melhor era um app de despertador chamado Só Mais Cinco. Ele não tocava")),
            (_("Você gosta de descobrir lugares?"), _("Gosto! Entro na rua porque ouvi uma música"), _("Quase sempre é obra com rádio alto. Mas já achei um samba bom assim")),
        ],
        "developer_requirements": [
            (_("Como você escolhe companhia para passear?"), _("Alguém que tope sentar no meio e mudar de ideia"), _("Já saí pra ver um museu e passei a tarde numa sorveteria. Foi melhor")),
            (_("Você guarda bilhetes?"), _("Alguns. O melhor é uma seta torta com \"padaria\" embaixo"), _("A padaria nem existe mais. A seta ainda aponta pra lá")),
        ],
        "developer_coding": [
            (_("Que prato você gosta de preparar?"), _("Risoto, quando dá pra ficar ali mexendo"), _("Com pressa eu faço ovo. O ovo não guarda mágoa")),
            (_("Você consegue deixar um problema para amanhã?"), _("Consigo, se eu anotar onde parei"), _("Uma vez anotei só \"é o três\". Passei a manhã procurando o três")),
        ],
        "developer_management": [
            (_("Você gosta de ser surpreendido?"), _("Gosto, se ninguém tiver confirmado por mim"), _("Fizeram uma festa surpresa uma vez. Eu tinha reunião. Fui das duas")),
            (_("O que você faz com um horário que ficou livre?"), _("Fico olhando para ele, desconfiado. Depois almoço com calma"), _("Semana passada sobrou meia hora e eu comi sobremesa. Foi um acontecimento")),
        ],
        "developer_quality": [
            (_("Você gosta de jogos em grupo?"), _("Gosto, se eu puder perguntar a regra de novo"), _("Na terceira vez já me olham torto. Mas aí eu descubro que ninguém sabia direito")),
            (_("Você coleciona alguma coisa?"), _("Perguntas engraçadas que me fizeram, em papel solto"), _("Tem uma que diz só \"e se for quinta?\". Perdi o contexto e ela ficou melhor, né")),
        ],
        "developer_project": [
            (_("Você é bom em dar direções?"), _("Com papel e lápis, sim. De memória eu troco esquerda com direita"), _("Já mandei uma pessoa para o lado errado com muita convicção. O mapa estava certo")),
            (_("Você gosta de ter plantas?"), _("Gosto. Matei uma de tanto regar"), _("A que sobrou eu olho antes. Ela está menos triste do que eu esperava")),
        ],
        "developer_security": [
            (_("Você prefere caminhar no mesmo caminho?"), _("Prefiro. Assim eu noto quando alguma coisa muda"), _("Trocaram a cor de um portão na minha rua. Fiquei dois dias incomodado e depois gostei")),
            (_("Você se importa de ficar em silêncio junto?"), _("Não. Tenho um amigo com quem quase não falo no caminho"), _("A gente se despede dizendo que a conversa foi boa. E foi")),
        ],
        "developer_test": [
            (_("Você corre para competir?"), _("Corro pra parar de pensar. Mas o relógio marca o tempo, né, aí complica"), _("Semana passada deixei ele em casa. Será que eu corri mais ou menos? Não sei, e tô bem com isso")),
            (_("Você prefere jogo rápido ou campanha longa?"), _("Rápido, se for com gente nova. Campanha longa é pra quem já brigou e fez as pazes"), _("A minha tá parada há dois meses. Ninguém lembra quem traiu quem")),
        ],
        "doutora_1": [
            (_("Você gosta de receber flores?"), _("Gosto, mas prefiro que me mostrem uma árvore florida"), _("Tem um ipê no caminho do ambulatório. Quando ele abre, eu chego cinco minutos atrasada")),
            (_("Como você escolhe um passeio de descanso?"), _("Pela volta. Se eu já fico cansada pensando nela, escolho outro"), _("O jardim aqui perto ganha quase sempre. Vou a pé e volto inteira")),
        ],
        "doutora_2": [
            (_("Você guarda lugares para visitar depois?"), _("Guardo. A lista já não cabe no papel"), _("Comecei pelos que ficam perto. O primeiro fechou na semana em que eu fui")),
            (_("Você prefere doce ou salgado no café?"), _("Salgado, se eu estiver com fome. Doce, se eu estiver com tempo"), _("Hoje foram os dois. Não pergunte pelo tempo")),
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
            (_("Você gosta de organizar fotos?"), _("Gosto de achar sem procurar. Fui atrás de um documento e passei a tarde em 2011"), _("O documento eu não achei. Mas eu tinha um corte de cabelo ótimo")),
            (_("O que faz uma visita valer a pena?"), _("Sair sem ninguém ter olhado o relógio"), _("E ajudar com a louça. Quem recebe sempre diz que não precisa. Precisa")),
        ],
        "co_legado": [
            (_("Você gosta de feira de usados?"), _("Gosto. Pergunto para que serve a peça e erro sempre"), _("Comprei um negócio de metal que o moço jurou que era de relógio. Está segurando a porta da cozinha")),
            (_("Você se acostuma com tecnologia fora do trabalho?"), _("Devagar. Quando mudam um botão de lugar, eu reclamo uma semana"), _("Depois acostumo e reclamo se mudarem de volta")),
        ],
        "co_dev": [
            (_("Você desenha bem?"), _("Não. Fiz um pato pra explicar uma ideia e acharam que era um gráfico"), _("E o pior: entenderam a ideia")),
            (_("Você gosta de trabalhar com a mão?"), _("Gosto! Montei uma prateleira. Ela é torta, mas é torta igual dos dois lados"), _("Lá não tem desfazer, né. Furou, furou 😅")),
        ],
        "co_qualidade": [
            (_("Você gosta de filme que deixa final em aberto?"), _("Gosto, se foi de propósito. Se acabou o dinheiro, dá para perceber"), _("Já saí do cinema e perguntei na bilheteria se faltava um rolo")),
            (_("Você gosta de escolher presente?"), _("Gosto. Eu anoto o que a pessoa fala em março e entrego em dezembro"), _("Em geral ela não lembra que falou. É a melhor parte")),
        ],
        "co_supervisora": [
            (_("Você gosta de sentar na janela?"), _("Gosto. Fico olhando a rua sem ter que resolver a rua"), _("Outro dia dois carros discutiram por uma vaga e eu nem levantei. Que delícia")),
            (_("Você tem alguma receita de família?"), _("Tenho, mas está escrito \"farinha até dar o ponto\""), _("O ponto de quem escreveu não é o meu. Já saiu bolo e já saiu tijolo")),
        ],
        "co_solicitante": [
            (_("Você conhece as padarias do caminho?"), _("Todas! Eu marco pela broa. Tem uma em Magé que vale o desvio"), _("O endereço eu não sei. Sei que é depois da ponte, do lado de um cachorro caramelo")),
            (_("Você gosta de viajar sem ser a trabalho?"), _("Gosto. Aí eu paro onde eu quiser e ninguém pergunta a que horas chego"), _("Da última vez parei em cinco lugares. Era uma viagem de quarenta minutos")),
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
