# Roteiros do celular. A semana organiza o cotidiano; acontecimentos têm gates próprios.
init 6 python:
    CHAT_ROTEIROS = {}

    # "continuar" ouve o resto e segue na conversa; "encerrar" é um tchau: a pessoa responde e não
    # puxa outro assunto até o celular ser aberto de novo (chat_despediu, em logic/chat_roteiro.rpy).
    def _chat_assunto(aid, titulo, resposta, continuacao, despedida, **gates):
        assunto = {"id": aid, "titulo": titulo, "pergunta": titulo, "resposta": resposta,
            "opcoes": [{"id": "continuar", "texto": _("Conta mais."), "resposta": continuacao},
                       {"id": "encerrar", "texto": _("Vou nessa. Até mais!"), "resposta": despedida}]}
        assunto.update(gates)
        return assunto

    _CHAT_APRESENTACOES = {
        "developer_ai": (_("vc consegue se desligar um pouco dessas ideias de IA?"), _("do computador eu desligo, sim! Aí vem outra ideia e lá vou eu pegar o caderno 😅"), _("tem desenho de coisa impossível ali, vc ia rir. Nem é pro projeto, eu desenho pra me divertir"), _("vou fechar o caderno por hoje. Até!")),
        "developer_requirements": (_("Como você prefere conversar por aqui?"), _("Pode mandar uma pergunta de cada vez 🙂 Já organizo reunião no trabalho. Pra tomar café com vc não preciso de pauta"), _("Gosto! É bom sair de uma conversa sem uma lista de coisas pra fazer"), _("Vou buscar um café. A gente se fala!")),
        "developer_coding": (_("Você responde mensagem depois do trabalho?"), _("Quando dá. Se eu sumir, devo estar de olho no jantar"), _("Já tentei revisar código e mexer o molho ao mesmo tempo. Queimou"), _("Vou cuidar do jantar. Até depois")),
        "developer_management": (_("Aqui também precisa marcar reunião?"), _("Aqui não. Se eu estiver em outra reunião, respondo assim que acabar."), _("Eu reservo uma hora só pra mim. O difícil é ninguém marcar nada em cima."), _("Vou aproveitar minha pausa. Até!")),
        "developer_quality": (_("Você sempre gostou de ensinar?"), _("Sempre. Gosto até quando alguém discorda. É aí que vêm as melhores perguntas"), _("Aí vc me avisa. Às vezes sou eu que complico o exemplo"), _("Amanhã a gente continua. Até!")),
        "developer_project": (_("Você também fala de outra coisa além de arquitetura?"), _("Também dou palpite em banco de praça. Tem uns que parece que ninguém sentou pra testar."), _("Com sombra e encosto. Só isso."), _("Vou dar uma volta. Até.")),
        "developer_security": (_("Você é tão calmo fora do trabalho?"), _("Nem sempre. No ônibus cheio eu fico quieto de tão cansado. Aí parece que estou calmo."), _("Desço do ônibus e vou andando um pedaço sem fone. Quando chego em casa, já melhorei."), _("Vou guardar o celular um pouco. Até mais.")),
        "developer_test": (_("Você topa conversa sem cronômetro?"), _("Topo! No escritório eu quero acabar tudo rápido. Aqui não tem pressa"), _("Consigo. Se eu sumir, é pq fui fazer outra coisa. Nem precisa abrir chamado"), _("Vou dar uma pausa. Até!")),
        "doutora_1": (_("A gente pode falar de outra coisa além do sistema?"), _("Claro. Já passo o dia inteiro no ambulatório."), _("Gosto quando me contam de algum passeio, mesmo aqui por perto."), _("Vou aproveitar o fim do dia. Até a próxima.")),
        "doutora_2": (_("Como é conversar com você fora do ambulatório?"), _("Espero que dê pra terminar uma frase! Só não vale fazer consulta por aqui"), _("Num lugar bom de sentar e ver a rua. Hoje era só o que eu queria"), _("Vou largar o celular um pouco. Até!")),
        "st_mentora": (_("Você ainda tem café para mais uma conversa?"), _("Tenho café e tenho água, que eu esqueço de beber. Pode falar sem montar um pitch"), _("Dá, e eu tô precisando. Já tem reunião demais por aqui"), _("Vou buscar água dessa vez. Até!")),
        "st_techlead": (_("Você larga o computador alguma hora?"), _("Largo, sim. Deixo a caneca na mesa e saio pra caminhar um pouco. Tem me feito bem."), _("Às vezes volto com a solução de um bug. Juro que não saí pra isso."), _("Vou caminhar um pouco. Até depois.")),
        "st_mobile": (_("peguei vc no meio de um build?"), _("se pegou, ele que espere kkk oi!"), _("sim 😅 De vez em quando me escapa um bem ruim"), _("fechou! Vou sair um pouco da cadeira")),
        "st_qualidade": (_("Você consegue parar de ler avaliações?"), _("Consigo, oxe. Fecho a loja de apps e abro um livro. Se eu começar a avaliar o livro por estrelas, vc me avisa"), _("Gosto de livro que acaba e me deixa com raiva, querendo saber o resto"), _("Vou ler mais umas páginas. Até!")),
        "st_ceo": (_("Aqui precisa vender uma ideia também?"), _("Imagina! Já passo o dia tentando dizer tudo numa frase. Aqui dá pra conversar à vontade"), _("Meu, eu já adorava um papo de corredor. Só não devia ter chamado isso de networking"), _("Vou dar um descanso pra voz. Até!")),
        "st_estudante": (_("pode conversar entre as aulas?"), _("pode! Se eu sumir é pq entrei na aula, tá? Falo com vc depois"), _("nem sei 😅 Tem dia que minha mochila tá mais organizada que meu horário. E olha que tem papel de pão lá dentro"), _("minha aula vai começar. A gente se fala!")),
        "co_mentora": (_("Essa conversa também tem número de protocolo?"), _("Esta aqui não. Se você começar com 'venho por meio desta', vou responder pedindo um café."), _("Muito. Era o dia inteiro atendendo. Hoje eu gosto de tomar meu café sem ninguém pedir o número do chamado."), _("Vou fazer minha pausa. Até depois!")),
        "co_legado": (_("A caneca de 2008 tem descanso?"), _("Tem, quando eu lavo. E ainda fico ali esperando secar para usar de novo."), _("Não é peça de museu. É só a que encaixa bem na minha mão."), _("Hora de lavar a caneca. Até!")),
        "co_dev": (_("e aí, fechou as abas da documentação?"), _("algumas! As outras eu salvo pra ler domingo. Finjo que vou ler, né kkk"), _("tô tentando passar o domingo na rua, sem abrir PL/SQL. Tô quase conseguindo"), _("vou dar uma volta. Até!")),
        "co_qualidade": (_("Dá pra falar com você sem abrir um incidente?"), _("Dá. Só peço que não chame tudo de urgente. Às vezes eu estou só escolhendo o café."), _("Peço para esperar até eu terminar."), _("Vou tomar meu café. Até.")),
        "co_supervisora": (_("Fora da central você também atende todo mundo?"), _("Estou aprendendo a não atender. Se eu demorar aqui, pode ser porque finalmente sentei para almoçar."), _("Gosto de ouvir uma conversa inteira sem o telefone tocando no meio."), _("Vou terminar meu almoço. Até depois.")),
        "co_solicitante": (_("Peguei você na estrada?"), _("Se eu estiver dirigindo, só respondo quando parar, viu?"), _("Gosto de sair um pouco do carro e achar uma sombra."), _("Vou guardar o telefone. Até a próxima parada.")),
        "joice": (_("dá pra bater papo mesmo sem desenho novo?"), _("claro! Gosto de falar com vc mesmo quando não tenho nada pra mostrar"), _("de boa! Eu tb sumo quando tô desenhando 😅"), _("vou guardar os lápis. A gente se fala")),
        "npc_roommate": (_("esse celular serve pra falar de outra coisa além da casa?"), _("serve! Só não manda 'precisamos conversar' e some, pô. Eu já imagino que a geladeira quebrou"), _("comida barata e ônibus é comigo mesmo! Agora, lavar panela… aí eu tenho que ver a agenda 😂"), _("vou ver se sobrou alguma coisa na cozinha. Fui!")),
        "saude_npc_recepcao": (_("Posso falar com você fora do balcão?"), _("Pode. Aqui não tem uma fila na minha frente e outra na tela."), _("Aí não. Agenda de paciente a gente não resolve pelo meu celular pessoal, combinado?"), _("Vou aproveitar meu intervalo. Até.")),
        "saude_npc_ivo": (_("Podemos conversar sem caderno de pesquisa?"), _("Até prefiro. Posso reclamar do meu time sem você ter que anotar nada."), _("E, se meu time ganhar, eu volto aqui para corrigir a reclamação. Não apaga a mensagem antiga."), _("Vou ver se meu time ajuda hoje. Até!")),
        "saude_npc_celia": (_("A senhora usa bastante mensagem?"), _("Uso quando consigo ler! Pode escrever uma coisa por vez, que eu respondo sem caçar o começo."), _("Também gosto de áudio. Mas hoje dá pra gente prosear por escrito."), _("Vou descansar os olhos. Até depois!")),
        "st_npc_joana": (_("Vc lê mensagens na velocidade dos livros?"), _("Depende da mensagem. Se for boa, releio. Se for enrolação, nem o leitor no dobro salva"), _("Em Letras também tem gente que gosta de frase curta. Eu, por exemplo"), _("Vou voltar pro livro. Até!")),
        "st_npc_rayane": (_("vc responde pedalando?"), _("nem pensar! Paro a bicicleta primeiro. Se eu demorar, devo estar subindo uma ladeira 😅"), _("já tá trincada! Por isso agora eu só mexo quando paro"), _("vou guardar o telefone e seguir. Até!")),
        "st_npc_italo": (_("já se acostumou a conversar com tanta gente nova?"), _("tô me acostumando. Tipo, ainda confundo prédio com nome de matéria. Mas no celular eu já salvo os nomes"), _("vc tb pensa melhor escrevendo? Eu às vezes prefiro, pq falando na hora esqueço o que ia perguntar"), _("vou procurar minha sala. Até!")),
        "favor_helena": (_("Posso falar com você fora da aula?"), _("Pode. Prometo não dar nota pelo seu oi."), _("Gosto quando alguém me conta de uma mostra que foi ver por vontade própria, sem relatório pra entregar depois."), _("Vou sair da mesa um pouco. Até!")),
        "favor_nara": (_("Você também desenha enquanto troca mensagem?"), _("Às vezes. Se aparecer um passarinho no canto do papel, tô te ouvindo, viu?"), _("Tenho um monte de desenho no verso de lista. Ninguém encomendou nenhum"), _("Vou voltar pro desenho. Até!")),
        "favor_sergio": (_("Você vende pelo celular também?"), _("Vendo. Mas se eu te oferecer um armário sem você pedir, pode me cortar."), _("Dá. Tem peça que eu gosto mais de contar a história do que de vender."), _("Vou atender aqui. Até mais.")),
        "favor_malu": (_("Pode conversar sem ser sobre treino?"), _("Claro. De vez em quando eu até sento pra conversar, acredita?"), _("Se tiver mochila no banco, pode falar comigo. Eu tiro de lá."), _("Vou sentar um pouco. Até!")),
        "favor_aline": (_("Se eu der oi, já entro na escala?"), _("Pode dar oi à vontade. Hoje eu também tô precisando de um papo"), _("Se eu começar a contar tesouras, me lembra que já saí do Centro"), _("Vou guardar o barbante por hj. Até!")),
        "favor_bento": (_("O Pingo vai pra todo lado com você?"), _("Que nada. Tem dia que ele não larga o sofá. Aí eu saio e estranho andar sem ele do lado"), _("Se eu sumir no meio do papo, já sabe. Tá na hora de passear 🐾"), _("Vou ver se o Pingo deixou um cantinho no sofá. Falou!")),
        "favor_nina": (_("Podemos conversar sem experimentar roupa?"), _("Podemos! Hj só quero uma roupa confortável pra sentar e ficar de papo com vc"), _("E vc pode perguntar o que eu acho. Só não precisa transformar cada careta numa ficha"), _("Vou escolher um tecido pra mim. Até!")),
        "favor_nair": (_("Pode conversar sem levar nada para trocar?"), _("Pode conversar, sim. Nasci em Feira de Santana e minha irmã ainda mora lá. A gente troca foto das coisas que conserta."), _("Mostrei a ela o rádio por chamada de vídeo. Agora quer ver a feira toda 🙂"), _("Vou mexer no rádio. Até, meu bem.")),
        "favor_lia": (_("Pode conversar sem estar na cozinha?"), _("Por favor. Gosto da cozinha, mas também gosto de sair dela antes de todo mundo terminar de comer"), _("Quero. Até falo de comida, mas hj o molho é por conta de outra pessoa"), _("Vou aproveitar minha pausa. Até!")),
        "favor_guto": (_("se eu te chamar pra conversar, vêm mais seis?"), _("peraí, deixa eu contar… eu e vc. Dois 😅 Se for chamar mais alguém, pergunto antes"), _("fazem, ué. Tô descobrindo que dá pra chamar alguém só pra conversar. Sem panela no meio"), _("vou ler um pouco. Até depois!")),
        "favor_celina": (_("Hoje tem sessão ou dá pra conversar?"), _("Hoje eu queria só conversar sobre um filme, sem ter que preparar a sessão."), _("Gosto de saber de que cena a pessoa se lembra. Quase nunca é a que eu imaginei."), _("Vou guardar os cabos. Até!")),
        "favor_ademar": (_("Posso puxar assunto sem ensaiar antes?"), _("Melhor assim. Prefiro ver onde a conversa vai dar."), _("Pode. Também saí hoje, tenho coisa pra contar."), _("Vou dar uma volta por aqui. Até.")),
        "favor_dora": (_("Você tira folga da montagem?"), _("Tiro. Nesses dias eu consigo olhar uma parede sem calcular quantas obras cabem."), _("Gosto de ver o que penduraram ali e ficar olhando um pouco, em silêncio."), _("Vou tomar um ar. Até.")),
        "favor_iara": (_("Vc consegue sair sem ficar pensando em foto?"), _("Tento. Às vezes eu reparo num risco de luz e já imagino a foto, mas deixo a câmera na bolsa"), _("Guardo. Tem foto que ficou só na minha cabeça e tá bom assim"), _("Vou abrir a janela. Até!")),
        "copa_tomas": (_("Tá livre ou tá vendo a reserva do campo?"), _("Tô livre! Se eu voltar a organizar jogo, me dá um toque. Às vezes eu só quero assistir tb"), _("Claro! Tem jogo que eu nem sei quem tá na frente na tabela. Quero ver é a jogada"), _("Vou ali pra sombra. Valeu!")),
        "copa_danilo": (_("pra falar contigo tem que mostrar documento?"), _("que isso, pô! Depois da rodada quero é distância daquela pilha de papel"), _("nada a ver. Devo estar guardando os papéis ainda. Se faltar alguma coisa, eu te aviso, blz?"), _("vou guardar o resto aqui. Falou!")),
        "copa_renato": (_("Mensagem sua sempre vira aviso no grupo?"), _("Essa aqui não. É só pra você."), _("Às vezes sai uma narração de gol no meio do papo. Pode mandar eu calar a boca."), _("Vou largar o celular um pouco. Valeu!")),
    }
    for _cid, (_pergunta, _resposta, _continuacao, _tchau) in _CHAT_APRESENTACOES.items():
        CHAT_ROTEIROS[_cid] = [_chat_assunto("apresentacao", _pergunta, _resposta, _continuacao, _tchau)]

    # Retomadas não concluem favores nem garantem convites, sala ou adoção.
    _CHAT_OPCIONAIS = {
        "npc_roommate": [
            (_("como vai a vida na república?"), _("hj achei um pote sem tampa e uma tampa sem pote. Não servem um no outro, já tentei"), _("a gente combina, mas eu guardo meio queijo e quando vou ver sobrou um terço 😂")),
            (_("vc confia mesmo na sua planilha?"), _("confio, pô! Ela é feia, mas não inventa nada"), _("tem até uma linha chamada \"sei lá\". Esse mês o sei lá tá alto")),
            (_("e quando a grana tá curta, qual é o passeio?"), _("pastel e volta a pé. Se chover, só o pastel"), _("na volta eu pego outra rua e finjo q é outro passeio")),
        ],
        "saude_npc_recepcao": [
            (_("Quando tem fila no balcão, posso te chamar?"), _("Se tiver gente esperando, pergunta antes se dá. Às vezes eu fico quieta porque estou procurando uma ficha."), _("Por aqui eu respondo quando der. Só não mande nome de paciente, viu?")),
            (_("O que faz depois do expediente?"), _("Passo na feira antes de ir pra casa. Lá também é barulhento, mas ninguém me pede ficha."), _("Nem sempre. Às vezes é só uma fruta. Tem dia que eu só quero sair de trás do balcão.")),
            (_("Você gosta de dias movimentados?"), _("Gosto de conversar com o pessoal. Agora, quando falam que o balcão está animado, pode saber que estou lá na correria."), _("Sentada, de preferência. E com uma conversa sem pressa, que possa continuar amanhã.")),
        ],
        "saude_npc_ivo": [
            (_("Quando eu encontrar o senhor, pergunto como vai de saúde?"), _("Um oi já está bom. Não precisa perguntar da minha saúde toda vez que me encontra."), _("Se eu quiser contar alguma coisa, conto. Se quiser falar do jogo, aí você se prepare.")),
            (_("E o seu time?"), _("Pergunta perigosa. Eu começo dizendo que não vou mais assistir e já estou procurando a transmissão."), _("Rende. Eu tenho assunto até quando era melhor ficar quieto. Hoje fico só na resenha.")),
            (_("O senhor gosta de passear por aqui?"), _("Gosto de um banco com gente passando. Depois de um tempo eu já reconheço quem sempre vai com pressa."), _("Sento. Tem dia que eu sento ali só pra ver a vida passar.")),
        ],
        "saude_npc_celia": [
            (_("Como eu posso ajudar quando a gente olha a tela?"), _("Não precisa falar como se eu fosse criança. Só deixa eu terminar de ler antes de trocar a tela."), _("Perguntar onde eu parei ajuda mais do que segurar meu dedo e escolher por mim.")),
            (_("A senhora gosta de ler no celular?"), _("De mensagem eu gosto. Se o texto é comprido, apoio o celular e leio de mais longe."), _("Poder reler com calma. Quando a tela pula sozinha, eu me perco e começo tudo de novo.")),
            (_("E nas pausas, o que a senhora gosta de fazer?"), _("Sento perto da janela pra terminar a história que eu tô lendo. É o meu sossego."), _("Gosto. Agora, se a pessoa já leu, nada de me contar o final!")),
        ],
        "st_npc_joana": [
            (_("Que conversa você quer ter fora dos testes?"), _("Uma que não comece com 'já que você usa leitor de tela'. Também sei falar de livro ruim"), _("Sim. Se eu achar uma tela ruim, aviso quando estiver a fim. Hoje estou de folga")),
            (_("O que vc anda lendo?"), _("Contos. Não dá tempo de enrolar. Um parágrafo muda a história toda"), _("Às vezes volto pra ouvir a primeira frase. Depois que sei o final, ela até muda de sentido")),
            (_("Você toparia um clube de leitura?"), _("Toparia se pudesse discordar sem pedir desculpa. E se o arquivo chegasse antes do encontro"), _("Camisa eu deixo para a outra parte do clube. Eu quero é o livro")),
        ],
        "st_npc_rayane": [
            (_("o que vc quer fazer fora do clube?"), _("ah, pedalar sem a mochila de entrega. Até a rua parece outra quando eu não tô com pressa"), _("pra marcar uma volta, só vendo como tá o dia. E as minhas pernas 😅")),
            (_("vc pedala por gosto também?"), _("pedalo! Mas tem diferença entre escolher uma volta e ter que fazer mais uma entrega"), _("consigo! Paro pra olhar a água e nem vejo se chegou pedido")),
            (_("a camisa do clube é assunto sério?"), _("seríssimo, tá? Passo a graduação inteira com camisa de evento que não escolhi. Nessa eu quero dar palpite"), _("e tb tem que ser confortável. Eu quero poder usar sem passar meia hora explicando o app")),
        ],
        "st_npc_italo": [
            (_("já tá sabendo andar pelo campus?"), _("eu pergunto onde fica uma sala e me ensinam três atalhos que só funcionam pra quem já sabe o caminho 😅"), _("ainda prefiro uma placa boa a alguém dizendo 'é só seguir'. Mas aceito a companhia")),
            (_("o caderno continua na mochila?"), _("continua. Tem conta, mapa e uma lista de coisas que eu ainda não achei no mercado"), _("tipo, às vezes é só um número que eu não posso esquecer. Pra isso o caderno dá conta")),
            (_("o que vc faz para descansar da Engenharia?"), _("procuro uma partida ou sento com meus primos. É bom pq dá pra conversar sem ter que acertar a resposta"), _("e olho camisa de time. Nessa matéria eu cheguei sabendo algumas coisas")),
        ],
        "favor_helena": [
            (_("O que você gosta de ver numa mostra?"), _("Gosto de ver o que a pessoa tentou fazer, mesmo que não tenha ganhado prêmio nenhum."), _("Se houver um desenho que ficou pelo caminho, geralmente é ali que eu paro.")),
            (_("Você consegue olhar sem corrigir?"), _("Consigo. Quando me pego procurando defeito, paro e olho de novo."), _("Na optativa eu preciso avaliar. Numa galeria posso simplesmente gostar e continuar andando.")),
            (_("O que você leva quando sai pra tomar um café?"), _("Um caderninho. Senão acabo escrevendo até no guardanapo dos outros."), _("Às vezes nem abro. Se a conversa está boa, o caderno fica na bolsa.")),
        ],
        "favor_nara": [
            (_("Como você quer apresentar seu trabalho agora?"), _("Quero mostrar as histórias pequenas tb. Eu gosto da arara, mas tem tanta coisa além dela"), _("Quero que a pessoa olhe a placa e saiba que a arara é minha. E que tem mais história ali. Só não sei ainda como escrever isso")),
            (_("Por que desenhar casas?"), _("Vejo uma janela acesa e já fico imaginando o que acontece lá dentro"), _("Não. Se eu souber, perde a graça")),
            (_("Vc guarda impressão que sai torta?"), _("Algumas. Tem erro que me irrita na terça e me dá uma ideia na sexta"), _("Não dá. Falta espaço pro papel novo")),
        ],
        "favor_sergio": [
            (_("O que você mais gosta nas peças da galeria?"), _("Ver uma coisa ganhar outro uso sem fingir que acabou de sair da fábrica."), _("Mostro até os arranhões. Imagina a pessoa atravessar a cidade pra descobrir só aqui.")),
            (_("Você leva trabalho para casa?"), _("Às vezes levo até uma gaveta. Tô tentando levar menos."), _("Tenho uma cadeira lá que ninguém pode comprar. Preciso de pelo menos um móvel que não seja anúncio.")),
            (_("Você prefere restaurar ou procurar peças?"), _("Procurar. Nunca sei o que vou achar. Mas também gosto de descobrir como é que vou consertar a peça."), _("Tem tarde que eu fecho a loja só pra ir olhar a vitrine dos outros.")),
        ],
        "favor_malu": [
            (_("Pra entrar no grupo, falo na recepção da academia?"), _("Isso, passa lá primeiro. Por aqui não vou te prometer vaga sem conferir."), _("Pode vir só pra conversar. O banco foi comprado pra sentar. A turma das mochilas é que discorda.")),
            (_("Quando você vai à orla, é sempre pra treinar?"), _("Nem sempre. Às vezes vou só pra ver o mar."), _("Descanso. Fico ali vendo o movimento, sem contar repetição nenhuma.")),
            (_("E do que você gosta além de exercício?"), _("De comida, de filme… Qualquer conversa que não comece com 'qual série eu faço?'."), _("Gosto. Principalmente quando o pessoal dança só porque gostou da música e eu não preciso dar palpite.")),
        ],
        "favor_aline": [
            (_("O que ficou da manhã de oficinas?"), _("Aprendi a anotar o que a gente fez e o que ficou no papel. Senão, daqui a pouco eu tô contando de uma oficina que nem aconteceu"), _("Do caderno, sim. Se quiser rever o que a gente combinou, a gente olha lá no Centro")),
            (_("O que você faz quando não está no Centro?"), _("Gosto de visitar galeria e escolher uma coisa para olhar devagar. Sem calcular quantas pessoas cabem na sala"), _("Hj eu queria sair sem levar fita adesiva na bolsa. Vamos ver se consigo")),
            (_("Como seria um caderno só seu?"), _("Amarelo, meio torto, com páginas que eu não precise reservar para ninguém"), _("Não precisa. Posso fazer uma capa só porque gostei da cor")),
        ],
        "favor_bento": [
            (_("Se eu gostar de um bicho pela foto, te chamo?"), _("Chama pra perguntar, sim. Mas só a foto não garante visita nem adoção, tá?"), _("Dá, sim. Eu gosto quando perguntam de mim tb")),
            (_("No passeio com o Pingo, você repara em quê?"), _("Ele para pra cheirar o mesmo cantinho como se tivesse novidade todo dia. Aí eu vou vendo o que mudou na calçada"), _("Ando. Acabo prestando mais atenção na rua. Até que é bom, sabe?")),
            (_("E quando o Pingo fica em casa, o que você faz?"), _("Vou lá ver o mar, sento um pouco. Às vezes até esqueço que eu gosto de fazer isso"), _("Gosto. O pessoal logo pergunta se eu tô triste. Às vezes só quero ficar de boa")),
        ],
        "favor_nina": [
            (_("Fez diferença poder parar a prova da roupa?"), _("Foi bom poder dizer onde puxava sem precisar ficar vestida até alguém terminar de anotar"), _("Gosto de pegar no tecido, escolher com calma. Sem ter que servir de modelo")),
            (_("E se fosse pra vc, qual tecido ia escolher?"), _("Quero sentir antes de decidir. Na foto eu escolho pela cor e depois descubro que a peça quer brigar com meu braço"), _("Gosto de cor forte, mas não de passar o dia ajeitando a roupa. Quero esquecer dela um pouco")),
            (_("E se a gente sair sem levar roupa pra provar?"), _("Um café, uma volta e quem sabe um filme. Só não me pede pra levantar o braço três vezes"), _("Claro! Aí eu implico com a roupa porque eu quero")),
        ],
        "favor_nair": [
            (_("A senhora sempre deixa olhar sem levar?"), _("Claro. Pode achar bonito e deixar aqui, viu? Não precisa levar nada."), _("Se quiser emprestado, a gente combina. E se veio só pra conversar, melhor ainda.")),
            (_("O rádio acertou a estação?"), _("Acertou uma que eu não pedi. Eu rodo o botão, ele dá a última palavra."), _("Tem tarde que deixo, sim. Dá pra conversar mesmo com aquele chiadinho.")),
            (_("Qual objeto a senhora não põe para trocar?"), _("Tem uma xícara lascada onde guardo os botões. Pra café já não serve, mas daqui não sai."), _("Precisa nada, meu bem. Às vezes a gente gosta porque cabe direitinho na mão.")),
        ],
        "favor_lia": [
            (_("Como vc prefere combinar outra refeição?"), _("Antes de chamar mais gente, me diz o que cada um vai trazer. Nada de 'a gente vê' dessa vez"), _("Agora não. Dá pra conversar sem eu te passar uma faca e pedir pra cortar alguma coisa")),
            (_("Você cozinha só o que sabe fazer?"), _("Às vezes experimento. Só não no dia em que me avisam de repente que vêm sete pessoas"), _("Gosto de tentar uma receita para mim sem virar responsável pelo jantar de todo mundo")),
            (_("O que faz quando sai da cozinha?"), _("Caminho ou sento num banco pra conversar. Adoro ir a um lugar onde nem sei onde fica a esponja"), _("Se não tiver uma panela suja me esperando ali no canto, consigo")),
        ],
        "favor_guto": [
            (_("da próxima vez, como vc vai chamar o pessoal?"), _("vou perguntar quem topa fazer o quê. Se eu só falo 'vem', depois fica todo mundo se olhando pra ver quem compra as coisas, quem cozinha, quem lava"), _("claro! Eu adoro juntar gente. Só tenho que parar de contar com todo mundo antes de perguntar 😅")),
            (_("O que você está lendo?"), _("um livro que eu levo pra praça. Leio devagar pq fico mais é olhando o movimento"), _("gosto de conto que faz rir e no fim dá um incômodo, sabe? Aí fico querendo comentar com alguém")),
            (_("quando vai ver filme com alguém, qual vc escolhe?"), _("um que eu ainda não vi. Se eu já sei tudo, fico com vontade de explicar pra vc antes da hora"), _("prometo resistir à frase 'presta atenção nessa parte'. Se eu esquecer, vc me cutuca, blz?")),
        ],
        "favor_celina": [
            (_("O que você confere primeiro numa sessão?"), _("A cópia que chegou. Antes de anunciar, eu vejo se é o mesmo corte que tenho na memória."), _("O final que eu lembro pode nem estar na cópia que chegou. Já pensou anunciar o errado?")),
            (_("Você revê filme por gosto ou por trabalho?"), _("Pelos dois. Mas gosto de rever depois, sentada em outra cadeira, sem ficar procurando onde passar o cabo."), _("Às vezes escuto uma risada atrás e descubro uma cena que nem tinha achado engraçada.")),
            (_("Em outro cinema, você consegue só ver o filme?"), _("No começo ainda olho a luz, o som, a saída. Depois lembro que tem gente cuidando disso."), _("Na maioria das vezes, sim. Aí aproveito bem mais o filme.")),
        ],
        "favor_ademar": [
            (_("O senhor gosta de saber antes se vão pedir pra falar no cinema?"), _("Se querem que eu fale, gosto de saber. E gosto de poder sentar só para ouvir também."), _("Pode. Às vezes eu só quero sair de casa e ouvir a conversa.")),
            (_("No que o senhor reparou na rua hoje?"), _("Num banco que agora pega sombra mais cedo. Mudei meu caminho por causa dele."), _("De vez em quando comparo. Hoje a sombra já deu assunto.")),
            (_("Que filme o senhor escolheria agora?"), _("Um que eu não conheça. De filme antigo eu já tenho bastante lembrança."), _("Se for comédia, melhor ainda. Gosto de rir sem precisar explicar o motivo para a fileira inteira.")),
        ],
        "favor_dora": [
            (_("O que dá mais trabalho na hora de montar o varal?"), _("Ouvir quem fez as obras e quem vai ver. E não dizer que está pronto quando metade ainda precisa ficar protegida."), _("Às vezes mudo. Por isso prefiro ouvir todo mundo antes de pendurar.")),
            (_("Você vai à feira só para procurar material?"), _("Não. Às vezes vejo uma coisa bonita, penso bem e deixo lá."), _("Claro. Já voltei de sacola vazia, só com uma história que me contaram na banca.")),
            (_("Você prefere montar ou visitar uma exposição?"), _("Visitar. Quando a montagem é por conta dos outros, posso olhar uma obra o tempo que quiser."), _("Tento. Quando gosto do jeito que arrumaram a sala, quero saber o motivo. Às vezes esqueço no caminho.")),
        ],
        "favor_iara": [
            (_("Por que você queria as três imagens juntas?"), _("Porque é o dia mudando. Uma sozinha pode ser bonita, mas já conta outra coisa"), _("Pode. Só quero decidir pra que vão mostrar aquela foto sozinha")),
            (_("Você abre a janela quando não fotografa?"), _("Abro! Minha mãe até duvida. Nas minhas fotos só aparecem as cortinas"), _("Gosto de ficar ouvindo o barulho da rua um pouquinho antes de escolher pra onde olhar")),
            (_("Vc fotografa todo passeio?"), _("Não. Às vezes levo a câmera e nem tiro da bolsa. Aproveito o passeio do mesmo jeito"), _("Escolho. Tem foto que eu prefiro deixar no caderno")),
        ],
        "copa_tomas": [
            (_("Se eu te chamar aqui, já dá pra contar com a vaga?"), _("Calma aí! Só mandar mensagem não reserva o campo nem confirma o time"), _("Tem que fazer o pedido, blz? O Danilo confere e eu confirmo se tem campo")),
            (_("Você ainda joga?"), _("Quando o joelho deixa e sobra tempo! Tem dia que já fico feliz só de ver a bola rolando"), _("Tô tentando! Não quero passar o jogo todo de olho na regra até na folga")),
            (_("Qual é o melhor canto do Aterro?"), _("Um pedaço de sombra de onde eu vejo o campo sem ficar no caminho de quem joga"), _("Guardadinha. Só levo água. Se eu aparecer de prancheta, arrumam serviço pra mim na hora")),
        ],
        "copa_danilo": [
            (_("dá pra deixar uma pendência pra depois?"), _("se eu anotei e avisei, blz. O que não dá é a pessoa achar que tá confirmado só porque eu peguei o papel"), _("pô, claro! Pra bater papo comigo não tem fila, não")),
            (_("vc gosta mais do jogo ou da conversa depois?"), _("da resenha, pô! Mal acaba o jogo e cada um já conta o gol de um jeito"), _("na resenha eu ouço todas. Pra botar na súmula, aí tem que ser o que rolou msm")),
            (_("como vc descansa depois de organizar tudo?"), _("arrumo uma gaveta, leio um capítulo. Alguma coisa que eu consiga acabar sozinho"), _("bom demais, vc nem imagina. Não tenho que esperar mais três pessoas responderem pra poder ir dormir")),
        ],
        "copa_renato": [
            (_("E quando o aviso é só pra uma pessoa?"), _("Mando no privado. Só que, pra dizer onde é a entrada, eu escrevo três parágrafos."), _("Só se você deixar. O grupo que fique curioso.")),
            (_("Você narra jogo por diversão?"), _("Narro! Mas bom mesmo é a resenha. Até um toquinho de lado vira uma história danada."), _("Tô tentando maneirar. Se todo chute for histórico, o que eu vou dizer na final?")),
            (_("Você guarda fotos das partidas?"), _("Só as que combinei com o pessoal. Também curto tirar uma do campo vazio, antes do jogo."), _("Demais. Aquele silêncio antes da bola rolar… E ninguém sai na foto sem querer.")),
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

    _assunto = _chat_assunto("robo_sala", _("Como é que vcs montam o jogo do robô de novo?"),
        _("A Yasmin me fez contar quantos pisos tem entre a mesa e a estante"),
        _("No rolo da fita! Se eu perder a conta é só olhar por dentro"),
        _("Vou guardar a fita antes que ela resolva medir o Centro todo. Até!"), favor="robo", etapa="preparar")
    _assunto["opcoes"][0]["texto"] = _("E ela guardou a medida onde?")
    CHAT_ROTEIROS["favor_aline"].append(_assunto)

    _assunto = _chat_assunto("robo_largo", _("o Pingo gostou de brincar de robô?"),
        _("Pô, adorou! O pessoal risca o chão inteiro e ele escolhe justo o meio pra deitar"),
        _("Eu chamo, ele levanta. Aí eu saio do lugar e adivinha onde o Pingo deita de novo 🐾"),
        _("Vou levar ele pra dar uma volta. Falou!"), favor="robo", etapa="retorno")
    _assunto["opcoes"][0]["texto"] = _("e como vcs tiram ele do caminho?")
    CHAT_ROTEIROS["favor_bento"].append(_assunto)

    _CHAT_SEMANAS = {
        "developer_ai": [
            (_("qual ideia ficou só no caderno?"), _("um app que indica música que eu já gosto de ouvir. Funcionou até demais! Em uma semana parei de ouvir coisa nova"), _("mas o desenho ficou bonito, vai. Guardei")),
            (_("vc faz algo sem recomendação automática?"), _("às vezes escolho a música só pelo nome da faixa. Já ouvi uns quarenta minutos de sapo assim kkk"), _("era relaxante, vrdd. Até eu descobrir que tinha volume 2")),
            (_("como é a sua pausa do almoço?"), _("viro o celular pra baixo. Fica assim até eu ter a primeira ideia"), _("aí eu anoto no guardanapo, limpo a boca nele e perco a ideia 😅")),
            (_("o que te anima em aprender uma coisa nova?"), _("o começo, quando eu ainda posso perguntar \"tá, mas por quê?\""), _("tem gente que cansa na terceira pergunta. Eu ainda tô no começo")),
            (_("vc gosta de desenhar as ideias?"), _("gosto! Minhas setas fazem curva até eu notar que não sei pra onde ia"), _("já apresentei um desenho de cabeça pra baixo, acredita? Entenderam igual")),
            (_("vc conversa com gente de outras áreas?"), _("adoro! O difícil é ouvir até o fim sem já pensar nos dados 😅"), _("outro dia o moço da padaria foi me explicar fermento. Fiquei meia hora lá e esqueci o pão kkk")),
            (_("o que vc faria numa tarde sem prazo?"), _("ia começar um projeto às duas e precisar que alguém me tirasse de casa às seis"), _("se vc quiser ser esse alguém, eu aceito, hein")),
            (_("tá conseguindo dormir, pelo menos?"), _("tô, juro! Agora eu anoto a ideia e não faço na mesma noite"), _("dormi e deixei nove ideias pra depois. Dois recordes na mesma semana 💡")),
        ],
        "developer_requirements": [
            (_("Como foi começar na sua área?"), _("Eu morria de medo de perguntar. Levava a pergunta tão pronta que nem ouvia a resposta"), _("Um dia esqueci a folha em casa. Foi a melhor entrevista do mês")),
            (_("Você gosta de caderno novo?"), _("Gosto, até a primeira página. Aí eu fico com dó de escrever"), _("Agora eu já faço um rabisco feio logo de cara. Resolve")),
            (_("O que você faz quando perde o fio?"), _("Peço pra pessoa voltar. Já tentei disfarçar e acabei perguntando sobre outra história"), _("Ela respondeu, coitada. Ficamos as duas perdidas")),
            (_("Seu café tem hora marcada?"), _("Tem, mas ele esfria me esperando"), _("Hj esquentei a mesma xícara três vezes. Na quarta eu desisti dela")),
            (_("Você consegue descansar sem planejar?"), _("Mal. Na última folga fiz uma lista com tudo que eu ia fazer pra relaxar"), _("Cumpri dois itens. O terceiro era \"não fazer lista\"")),
            (_("O que deixa uma conversa boa?"), _("Alguém dizer \"não entendi\" logo no começo. Aí todo mundo respira"), _("Quase sempre tinha mais gente sem entender tb. Eu, inclusive")),
            (_("Tem pergunta de que vc se arrepende?"), _("As que eu fiz já sabendo a resposta que queria"), _("A pessoa percebe, vc acredita? Responde com aquela educação e muda de assunto")),
            (_("Já descobriu a receita do café?"), _("Ainda não. Se alguém contar pra vc, me passa 🙂"), _("E no dia desse café ninguém pode terminar com \"então ficamos assim\"")),
        ],
        "developer_coding": [
            (_("Você cozinha seguindo receita?"), _("Na primeira vez, sim. Na segunda eu já troco três coisas e digo que é a mesma"), _("Aí o molho sai outro. Eu falo que era a ideia")),
            (_("Você gosta de trabalhar em silêncio?"), _("Gosto, mas silêncio de sala cheia me incomoda. Dá pra ouvir alguém mastigando"), _("Prefiro avisar que vou sumir uma hora. Funciona melhor que cara feia")),
            (_("Que pergunta dá mais trabalho pra responder?"), _("\"É só uma alteração pequena?\" Me mostra primeiro. Pequena pra quem?"), _("Teve uma que era trocar uma palavra. Levei dois dias")),
            (_("Como você decide a hora de parar?"), _("Quando eu começo a xingar uma linha que não fez nada"), _("No outro dia ela continua igual, e eu acho o erro em outra")),
            (_("Você sente falta de algum hábito antigo?"), _("Almoçar longe da mesa. Tô tentando voltar"), _("Ontem consegui. Descobri que tem uma árvore ali fora. Dizem que é antiga")),
            (_("Vc prefere explicar ou mostrar?"), _("Mostrar. Explicando eu pulo etapa sem perceber"), _("Outro dia alguém travou no passo dois. O passo dois só existia na minha cabeça")),
            (_("Você começa muitos projetos por diversão?"), _("Começo. Tenho pasta que é só o nome do projeto e mais nada"), _("Os nomes são bons, viu. Dava pra viver disso")),
            (_("Qual é o plano pra depois da entrega?"), _("Chegar em casa a tempo de fazer janta sem pressa"), _("E se sobrar dúvida, blz, pergunta. Eu não vou sumir")),
        ],
        "developer_management": [
            (_("Você já se perdeu na própria agenda?"), _("Já reservei uma hora para organizar a agenda e marquei outra reunião em cima."), _("Fui à reunião. A agenda continua como estava.")),
            (_("Como você escolhe o almoço?"), _("Pelo tempo que eu tenho para ficar sentado."), _("Um dia pedi peixe com vinte minutos no relógio. Não recomendo. Tinha espinha.")),
            (_("Qual convite você gosta de receber?"), _("Um que diga a hora de acabar."), _("Quando não diz, eu passo a festa calculando. Já me pediram para deixar o relógio na porta.")),
            (_("Você consegue mudar um plano sem culpa?"), _("Consigo quando aviso cedo."), _("Uma vez deixei para avisar no dia. Três pessoas já estavam no ônibus. Eu lembro até hoje.")),
            (_("Tem alguma coisa que você não põe no calendário?"), _("Conversa de corredor. Já tentei marcar quinze minutos para isso e ninguém apareceu."), _("Nem eu, pra falar a verdade.")),
            (_("Como você reage a uma semana cheia?"), _("Vejo o que dá para tirar. Antes eu só trocava as cores do calendário."), _("Ficava lindo. E continuava não cabendo.")),
            (_("Quando é que você prefere deixar os outros organizarem tudo?"), _("Quando é passeio. Gosto de ir sem ter que organizar nada."), _("Eu só levo a água. Quase não pergunto a que horas voltamos. Quase.")),
            (_("Vai fazer planos para depois?"), _("Vou, mas primeiro quero uma sexta inteira sem nada depois das cinco."), _("Se alguém marcar alguma coisa nela, eu finjo que não vi o convite.")),
        ],
        "developer_quality": [
            (_("Vc aprende bem ouvindo?"), _("Só ouvindo, não. Eu digo \"entendi\" e descubro em casa que não"), _("Preciso tentar fazer e errar uma vez. Aí fica")),
            (_("Qual dúvida você gosta de ouvir?"), _("A que já vem com um caso. \"Aconteceu isso, por quê?\""), _("Pode ser um caso bobo. Os bobos costumam ser os que derrubam a gente, né")),
            (_("Você demora pra escolher um livro?"), _("Demoro. Vou escolher um e leio a contracapa de seis"), _("No fim levo o primeiro. Os outros cinco eu conheço bem de costas")),
            (_("Vc prefere companhia numa caminhada?"), _("Prefiro. Mas andar mesmo, sem parar a cada esquina para fazer foto"), _("Se for para parar, que seja por pastel")),
            (_("Como você diz que não sabe?"), _("Digo \"não sei, vou ver\". E tenho que ir ver, senão perguntam de novo"), _("Já ficaram três dias me cobrando uma resposta. Com razão")),
            (_("O que você faz quando um exemplo não ajuda?"), _("Troco. Já insisti num exemplo de elevador com quem tinha medo de elevador"), _("A pessoa não ouviu nada do que eu disse depois do segundo andar")),
            (_("Vc guarda perguntas antigas?"), _("Guardo algumas minhas, do começo. São de dar vergonha 🙂"), _("Quando perco a paciência com alguém, releio duas. Passa na hora")),
            (_("Vai sentir falta de quê?"), _("Das suas perguntas. É só eu guardar o caderno que vem uma boa"), _("E tem dia em que a gente só toma café. Vou sentir falta disso tb")),
        ],
        "developer_project": [
            (_("Que banco de praça você recomenda?"), _("O que tem encosto e fica na sombra."), _("Conheço um que tem os dois. Está sempre ocupado pelo mesmo senhor.")),
            (_("Você gosta de montar coisas em casa?"), _("Às vezes. Levo mais tempo escolhendo a parede do que montando a estante."), _("Montei uma em uma hora. Ela ficou no corredor por dois meses.")),
            (_("Você fala pouco por escolha?"), _("Em geral, sim. Penso devagar e a conversa anda."), _("Quando a minha resposta fica pronta, já estão pedindo a conta.")),
            (_("Como é um passeio bom?"), _("Um que tem onde sentar. O resto eu negocio."), _("Já mudei um caminho inteiro por causa de uma sombra. Valeu a pena.")),
            (_("Você prefere desenho no papel ou na tela?"), _("Papel. Na tela, até o que eu não sei parece decidido."), _("No papel dá para ver onde a mão tremeu.")),
            (_("Você muda de opinião fácil?"), _("Não. Demoro, mas mudo."), _("Uma vez mudei no meio de uma frase. Tive de terminar discordando de mim.")),
            (_("O que você observa num lugar novo?"), _("Por onde as pessoas cortam caminho. Às vezes a placa manda para um lado e a grama gasta vai para o outro."), _("Depois eu procuro um banco.")),
            (_("Já sabe o que vai fazer na folga?"), _("Dar uma volta sem desenhar nada."), _("E sentar. Você já imaginava.")),
        ],
        "developer_security": [
            (_("Você escuta música no caminho?"), _("Na ida, sim. Na volta eu tiro o fone um ponto antes de casa."), _("Gosto de ouvir a rua. Tem um cachorro que late sempre no mesmo portão.")),
            (_("O que você faz numa fila?"), _("Leio. Quando a fila anda, perco a linha e leio a mesma página de novo."), _("Já terminei um capítulo no banco e não lembro como acabou.")),
            (_("Você gosta de conversar por mensagem?"), _("Gosto. Escrevo, apago e escrevo de novo."), _("Quando chega \"está bem\", foram quatro tentativas.")),
            (_("Como você escolhe o que levar pra ler?"), _("Pelo tamanho do bolso. Livro bom que fica em casa não me ajuda no ônibus."), _("Tenho um que já fez mais viagens do que eu.")),
            (_("Você consegue deixar o celular de lado?"), _("Consigo, se eu avisar antes. Sem aviso, alguém acaba ligando para o escritório."), _("Já ligaram. Eu estava no cinema.")),
            (_("O que te faz confiar numa conversa?"), _("A pessoa poder dizer \"isso eu não quero contar\" e ninguém insistir."), _("Eu mesmo digo bastante. Você já deve ter reparado.")),
            (_("Você prefere manhã ou noite?"), _("O fim da tarde, quando os ônibus enchem e as lojas fecham."), _("Dura uns vinte minutos. Se eu saio no horário, pego inteiro.")),
            (_("E aí, o que você achou de trabalhar comigo?"), _("Gostei. Você pergunta antes de mexer nas coisas. É mais raro do que parece."), _("E, se quiser conversar sem ser de trabalho, eu também sei. Só preciso de um minuto para começar.")),
        ],
        "developer_test": [
            (_("Vc joga para ganhar sempre?"), _("Eu falo que é só por diversão. Aí eu perco e quero outra"), _("E se eu ganhar? Quero outra tb. Acho que o problema é o jogo ser bom")),
            (_("O que você faz enquanto espera?"), _("Pego o celular e esqueço o que eu tava esperando"), _("Já perdi o ônibus olhando a que horas o ônibus passava 👀")),
            (_("Você gosta de explicar um jogo novo?"), _("Gosto, mas começo pela exceção da exceção. Ninguém aguenta"), _("Agora eu deixo jogar errado uma rodada. Aí a pessoa pergunta sozinha")),
            (_("O que vc ainda tá aprendendo a fazer?"), _("Cozinhar. A receita diz sete minutos e o fogão discorda"), _("E se o fogão estiver certo? Já testei com dois cronômetros. Queimou nos dois")),
            (_("Como você lida com uma partida ruim?"), _("Levanto e bebo água. Senão eu começo a achar que o dado é viciado"), _("Uma vez joguei o dado cem vezes pra conferir. Era só azar mesmo")),
            (_("Às vezes você prefere ficar sozinho?"), _("Depois de um dia inteiro falando, até lavar a louça em silêncio é bom"), _("No dia seguinte já quero alguém reclamando da minha jogada")),
            (_("Cansa quando esperam que vc responda primeiro?"), _("Um pouco. Todo mundo me olha e eu saio correndo sem saber pra onde"), _("Outro dia respondi antes da pergunta acabar. Acertei, mas era outra pergunta")),
            (_("Vai cronometrar o último dia também?"), _("Não! Esse vai devagar, prometo"), _("Quer dizer, eu olhei a hora agora. Mas foi sem querer")),
        ],
        "doutora_1": [
            (_("Você prefere uma pausa curta ou um passeio longo?"), _("Uma pausa curta que aconteça. O passeio longo eu planejo desde o ano passado."), _("Hoje foram doze minutos e um café sentada. Contei como férias.")),
            (_("O que você gosta de observar na cidade?"), _("Os bancos. De manhã alguém espera, ao meio-dia alguém almoça, de noite alguém namora."), _("O mesmo banco. Deve ter mais história do que o meu consultório.")),
            (_("Você lê fora da sua área?"), _("Leio contos. Cabem entre o jantar e o sono."), _("Romance eu durmo na página nove. Faz um mês que estou na página nove.")),
            (_("Como você se desliga depois do trabalho?"), _("Demoro. Chego em casa ainda falando alto, como no corredor."), _("Em casa já sabem: primeiro o banho, depois as notícias.")),
            (_("Você gosta de feira?"), _("Gosto. Pergunto de onde veio a fruta e fico ouvindo."), _("Fui comprar limão e saí com a história de um sítio inteiro. Esqueci o limão.")),
            (_("Você planeja as férias com antecedência?"), _("Marco os dias. O lugar eu decido quando chega perto."), _("No ano passado fiquei em casa e dormi. Foi a melhor viagem.")),
            (_("O que você faz quando alguém pede um conselho fora do trabalho?"), _("Pergunto se quer conselho ou companhia. Quase sempre é companhia."), _("O difícil é não receitar nada.")),
            (_("Ficou alguma conversa pela metade?"), _("No corredor sempre fica. É só a conversa ficar boa que alguém me chama."), _("Se alguma conversa sua ficou pela metade, pode terminar agora.")),
        ],
        "doutora_2": [
            (_("Você gosta de conhecer cafés novos?"), _("Gosto, se a cadeira deixar. Já tomei um café ótimo quase de pé"), _("Tem um balcão perto de casa onde vou há anos. O café é ruim, mas ninguém me apressa")),
            (_("Você acompanha séries?"), _("Começo muitas. Durmo no segundo episódio e acordo no quinto"), _("Aí peço para alguém me contar. Costuma ficar melhor do que a série")),
            (_("O que tem na sua bolsa além do trabalho?"), _("Uma fruta e um livro. A fruta eu como"), _("O livro já conhece a cidade toda. Só não foi aberto ainda")),
            (_("Você gosta de chuva?"), _("Gosto de ouvir da janela. Debaixo dela, com sapato novo, nem tanto"), _("Ontem voltei descalça da esquina. O porteiro não comentou, e eu agradeci")),
            (_("Você prefere conversar andando ou sentada?"), _("Andando para começar. Quando a história fica boa, eu preciso sentar"), _("Só não prometo chegar rápido. Eu paro em vitrine até de ferragem")),
            (_("E se eu discordar de você, como eu falo?"), _("Me conte o que você viu e eu não vi"), _("Um paciente fez isso comigo na terça, com toda a calma. Ele tinha razão, sabe?")),
            (_("Você comemora até as coisas pequenas?"), _("Estou aprendendo. Ontem comemorei ter saído no horário"), _("Comprei um pão doce e comi no caminho. Ninguém soube. Agora você sabe 🙂")),
            (_("Achou algum lugar bom pra sentar?"), _("Achei uns poucos. Já fiz uma lista"), _("Quando a gente se sentar num deles, quero ouvir você reclamar de outra coisa que não seja prazo")),
        ],
        "joice": [
            (_("o que vc desenha quando não tem entrega?"), _("manga! Eu passo horas desenhando uma manga que ninguém vai usar"), _("fiz uma hj que não passa nem em porta 😅")),
            (_("vc gosta de escolher cor pela internet?"), _("gosto, e erro quase sempre 😅 Comprei um verde que chegou cinza"), _("agora eu abro o pacote perto da janela, já esperando o pior")),
            (_("onde vc queria desenhar?"), _("numa mesa que eu não precisasse limpar pra jantar"), _("hj eu comi com o prato em cima do molde. O molde sobreviveu")),
            (_("como vc decide o que dá pra fazer na semana?"), _("mal 😅 Ponho cinco coisas na segunda e na sexta ainda tem quatro"), _("e a que eu fiz nem tava na lista, acredita?")),
            (_("vc gosta de desenhar em dia de chuva?"), _("gosto, mas vou te falar, rende menos do que parece. Fico olhando a janela"), _("a folha continua lá, em branco e sequinha")),
            (_("vc guarda versões antigas?"), _("algumas. As feias eu guardo tb, numa pasta sem nome"), _("de vez em quando abro pra rir. Uma delas tinha três bolsos no msm lugar")),
            (_("como seria um passeio sem trabalho?"), _("pera, deixa eu pensar. Andar e não tirar foto da cortina dos outros"), _("vc ia ter que me puxar. Eu paro na frente da vitrine e esqueço que tem gente comigo")),
            (_("quer comemorar alguma coisa, por menor que seja?"), _("quero mto! Terminei uma coisa e não comecei outra no mesmo dia"), _("um lanche já é festa pra mim, vrdd. A gente combina o dia")),
        ],
    }

    _CHAT_SEMANAS.update({
        "st_mentora": [
            (_("Você consegue fazer reunião sem café?"), _("Consigo, mas saio de pior humor 🙂"), _("Hj teve uma que era só gente com sede. Levei água e acabou em dez minutos")),
            (_("Você já quis ter um aplicativo para tudo?"), _("Já! Tive um pra lembrar de beber água. Silenciei no segundo dia"), _("E olha que eu trabalho fazendo app. A garrafa em cima da mesa funciona melhor")),
            (_("Como vc desliga do trabalho?"), _("Vou um pedaço a pé, sem áudio de reunião no ouvido"), _("Se alguém me manda um meme ruim no caminho, pronto, já cheguei em casa")),
            (_("Você gosta de mercados?"), _("Feira, sim! Vou comprar banana e volto sabendo da vida de três pessoas"), _("Outro dia me ensinaram a escolher abacaxi. Levei um azedo do mesmo jeito")),
            (_("Como você sabe que se empolgou demais?"), _("Quando eu começo a distribuir tarefa pra quem só veio almoçar comigo"), _("Já fiz planilha de passeio, com responsável e tudo. Ninguém foi")),
            (_("Vc consegue ficar sem responder na hora?"), _("Tô aprendendo. Ontem deixei o celular na outra sala e fui lá olhar três vezes"), _("Agora eu aviso que volto depois do almoço. Aí ninguém acha que eu sumi")),
            (_("O que dá vontade de fazer numa tarde livre?"), _("Sentar num café, sem notebook"), _("Se eu começar a montar pauta no guardanapo, vc tira a caneta da minha mão 🙂")),
            (_("Depois do estágio, o que você quer manter?"), _("Isso aqui, ué. Conversar sem ter nada pra resolver"), _("E um dia tomar um café ainda quente. Faz tempo que não acontece")),
        ],
        "st_techlead": [
            (_("Você ainda se lembra de como começou?"), _("Lembro. Meu primeiro programa mandou imprimir duzentas páginas, todas em branco."), _("O papel virou rascunho do setor por um ano. Ninguém ficou bravo. Faltava rascunho.")),
            (_("Você gosta de consertar coisas?"), _("Gosto. Já desmontei um liquidificador que só estava fora da tomada."), _("Montei de volta e funcionou. Sobrou um parafuso, que eu guardo até hoje.")),
            (_("Você sempre toma café trabalhando?"), _("Nem sempre. Às vezes levo a caneca até a janela e fico vendo o ônibus passar."), _("Quando volto, esfriou. Tomo frio mesmo.")),
            (_("Você escuta música para se concentrar?"), _("Se a letra é boa, eu paro pra escutar e lá se vai a concentração."), _("Então é silêncio. Música eu deixo pra quando estou cozinhando.")),
            (_("Você aceita mudar um hábito antigo?"), _("Aceito, mas demoro. Passei anos pagando conta no caixa, com fila e tudo."), _("Um dia a moça do caixa me ensinou a usar o aplicativo. Fiquei com vergonha, mas ganhei a tarde.")),
            (_("Como você guarda uma ideia fora de hora?"), _("Uma linha no papel da geladeira."), _("De manhã, metade não faz sentido. Semana passada estava escrito só \"o outro lado\". Continuo sem saber.")),
            (_("Qual passeio você faria sem mapa?"), _("O caminho da feira, virando uma rua antes."), _("Da última vez achei um sapateiro. Voltei com o sapato consertado e sem a fruta.")),
            (_("Vai sumir uns dias depois da entrega?"), _("Vou. Quero passar uma semana sem ouvir que é urgente."), _("Depois eu volto. Gosto desse pessoal, só não conta pra eles.")),
        ],
        "st_mobile": [
            (_("vc tem mesmo trocadilho para todo dia?"), _("tem dia que não presta. Aí é que eu conto mesmo kkk"), _("quer um? O que o app falou pro usuário? Não me toca assim que eu travo")),
            (_("vc joga depois do expediente?"), _("jogo, se sobrar energia. Ontem eu dormi na tela de carregamento, pô"), _("acordei e o pessoal já tinha perdido sem mim. Disseram que eu ajudei mais assim kkk")),
            (_("como vc escolhe o celular?"), _("cabe no bolso e a bateria dura até eu chegar em casa? Pronto, escolhi"), _("o meu tá com a tela trincada. Eu, que trabalho com isso, andando por aí assim 😅")),
            (_("vc topa cozinhar?"), _("topo! Tem ovo mexido. Esse é o cardápio, vc pode repetir"), _("mas depois eu lavo a panela, pô. Isso ninguém divulga")),
            (_("vc trabalha ouvindo música?"), _("eu boto um lo-fi. Às vezes ele acaba e eu passo uma hora ouvindo o ventilador"), _("fone sem música tb serve. Ninguém te chama kkk")),
            (_("vc tem dificuldade de largar uma ideia?"), _("muita, pô. Tenho uns cinco joguinhos começados, todos com a tela inicial linda"), _("jogo mesmo não tem nenhum. Só o botão de começar 😅")),
            (_("sábado é dia de quê?"), _("acordar tarde e jogar com hora pra parar. A hora de parar eu nunca acerto"), _("e salgadinho de colher, pra não sujar o controle. Pode rir, funciona")),
            (_("a gente ainda vai se falar depois do estágio?"), _("claro, pô! Vou mandar trocadilho até vc trocar de número"), _("aí eu descubro o novo kkk")),
        ],
        "st_qualidade": [
            (_("Você lê todas as avaliações mesmo?"), _("Leio, mas só no trabalho. Em casa a loja fica fechada"), _("Senão eu quero responder todo mundo. Tem gente que escreve um capítulo inteiro 😄")),
            (_("Qual livro prende você?"), _("Aquele que me faz perder o ponto de descer"), _("Já aconteceu duas vezes com o mesmo livro. Terminei sentada na calçada")),
            (_("Vc gosta de café ou só da pausa?"), _("Da pausa! O café é desculpa pra levantar"), _("Se alguém puxa conversa na copa, eu nem lembro dele. Fica lá esfriando")),
            (_("O que você olha numa exposição?"), _("As pessoas olhando 👀 Tem gente que lê a plaquinha inteira e nem vê o quadro"), _("Eu faço o contrário. Depois volto pra ler e descubro que entendi tudo errado")),
            (_("Como você diz que mudou de ideia?"), _("Falo logo: oxe, eu tava errada"), _("Quando eu dava aula, os alunos adoravam. Teve um que anotou a data")),
            (_("Vc aceita indicação de livro ruim?"), _("Aceito, se vc me contar o final antes. Ruim e com suspense já é demais 😄"), _("Tenho um aqui que detestei e não dei pra ninguém. Fico com pena de passar adiante")),
            (_("O que você prefere fazer sem tela?"), _("Banca de livro usado. Entro pra olhar e saio de sacola"), _("O bom é achar dedicatória. Tem uma de 1987 que eu queria muito saber se deu certo")),
            (_("E a pilha de livros, diminuiu?"), _("Cresceu! Comprei três nessas semanas e não abri nenhum"), _("Agora eu leio, vc vai ver. Já separei até o marcador")),
        ],
        "st_ceo": [
            (_("Você consegue contar uma história sem pitch?"), _("Consigo! Quer ver? Hoje eu perdi o ônibus. Fim"), _("Não falei o tamanho do mercado de ônibus nem nada. Tô evoluindo, meu")),
            (_("Vc era organizado com dinheiro na faculdade?"), _("Nada! Eu contava os dias da bolsa no calendário da cozinha"), _("Na última semana era macarrão. Na outra tb, mas sem queijo")),
            (_("Você consegue parar mesmo na hora do almoço?"), _("Sem celular? Uns quatro minutos"), _("Ontem cheguei a dez. Ninguém aplaudiu, mas eu contei pra todo mundo")),
            (_("Você se perde falando de ideia nova?"), _("Direto. Começo no app e, quando vejo, já tô abrindo filial"), _("Aí alguém pergunta quem vai fazer. Três palavras, meu. Acaba comigo")),
            (_("Vc tem medo de ficar para trás?"), _("Tenho, meu. Tem noite que eu fico olhando o app dos outros"), _("Aí eu fecho e vou dormir. Senão no dia seguinte eu chego pedindo dez coisas pro pessoal")),
            (_("Você gosta de contar como começou?"), _("Gosto, mas cada vez sai mais bonito. Já tem até pôr do sol"), _("Na verdade foi num dia comum e ninguém sabia se ia dar certo. Eu principalmente")),
            (_("O que faria sem precisar impressionar ninguém?"), _("Churrasco em Campinas, de chinelo, sem falar da empresa"), _("Quer dizer, vão perguntar. Mas aí eu respondo com a boca cheia")),
            (_("Já ensaiou o pitch até dormindo?"), _("Já! Faz uma semana que eu apresento pro travesseiro"), _("Ele não faz pergunta difícil. Vou sentir falta")),
        ],
        "st_estudante": [
            (_("sua mochila está muito cheia?"), _("cheia de coisa que eu não uso. Tem um caderno do semestre passado passeando comigo"), _("se eu tirar, é no dia seguinte que vou precisar. Já sei como funciona 😅")),
            (_("o que é um almoço bom para vc?"), _("bandejão sem fila! Só vi uma vez na vida 😂"), _("se tiver farofa, então, égua, eu sento e nem falo com ninguém por dez minutos")),
            (_("vc sai com as amigas da república?"), _("sair, sair, quase nunca. A gente senta na cozinha e cada uma estuda uma coisa"), _("aí alguém faz pipoca e pronto, acabou o estudo 😂")),
            (_("que horas é mais gostoso ficar no campus?"), _("umas cinco da tarde, pq o banco já tá na sombra"), _("meio-dia vc senta ali e cozinha. Égua, sério 😅")),
            (_("vc guarda dinheiro para alguma coisa?"), _("guardo um pouquinho. Aí toda vez que eu junto alguma coisa, quebra outra 😅"), _("esse mês foi a sandália. O mês nem acabou, então tô de olho no ventilador")),
            (_("vc gosta de dar opinião sobre aplicativo?"), _("gosto quando perguntam e ficam quietos pra ouvir"), _("quando já vem com \"ficou ótimo, né?\", eu falo da cor do botão e vou embora 😂")),
            (_("qual passeio cabe no seu bolso?"), _("sorvete e uma volta. Já saio de casa sabendo o preço do sorvete"), _("caro mesmo é o \"a gente vê lá na hora\". Aí vc vê, e vê cada preço 😅")),
            (_("o que vc quer continuar fazendo depois?"), _("quero continuar reclamando com vcs e vendo que adianta. Nunca tinha acontecido"), _("e almoçar junto sem ninguém anotar onde eu toquei 😂")),
        ],
        "co_mentora": [
            (_("Você sente falta da época do telefone?"), _("Das pessoas, sim. Do telefone tocando com a boca cheia, não."), _("Até hoje eu mastigo depressa. Ninguém mais liga, e eu continuo.")),
            (_("Você consegue manter uma mesa organizada?"), _("Metade dela. A outra metade tem três papéis que ninguém quer assumir."), _("Um está lá desde agosto. Já virou descanso de copo.")),
            (_("Qual história você gosta de escutar?"), _("A que vem com o detalhe que a pessoa pede desculpa por contar."), _("Costuma ser o melhor pedaço. O resto eu já li no chamado.")),
            (_("Você gosta de rotina?"), _("Gosto. Primeiro tomo meu café e fico um pouco na janela. Só depois é que vou cuidar do resto."), _("Se alguém me chama e eu não consigo ficar ali um pouco, passo o dia com a sensação de que esqueci alguma coisa.")),
            (_("O que você faz para descansar a voz?"), _("Ando quinze minutos calada. Passei o dia inteiro falando."), _("Se quiser vir, venha. Só não estranhe se eu fizer o caminho inteiro sem dizer nada.")),
            (_("Você prefere combinar ou improvisar?"), _("Combinar, se tem mais gente. Já organizaram um improviso para mim e quem lavou a louça fui eu."), _("Sozinha eu improviso muito bem.")),
            (_("Você ainda aprende com gente começando?"), _("Muito. Outro dia me perguntaram para que servia um formulário e eu não soube responder."), _("Fui descobrir. Não servia para nada desde 2016.")),
            (_("A gente vai continuar se falando?"), _("Vai, sim! E eu quero um café sem ninguém escrevendo ata."), _("Eu prometo não anotar nada. Vai ser difícil.")),
        ],
        "co_legado": [
            (_("Por que você ainda usa aquela caneca?"), _("Porque é boa. O pessoal fala da data, mas eu gosto é do jeito que ela encaixa na mão."), _("Já me deram três novas. Uso para guardar caneta.")),
            (_("Você guarda coisas demais?"), _("Guardo cabo. Tem uma gaveta que não abre mais, de tão cheia."), _("Outro dia precisei de um cabo. Estava lá, com certeza. Comprei outro.")),
            (_("Você gosta de contar causos?"), _("Gosto. Só peço que me avisem quando o elevador chegar."), _("Uma vez contei um inteiro para o porteiro. Ele estava de fone.")),
            (_("Como é um sábado bom?"), _("Um em que o telefone não toca."), _("Teve um em 2014. Ainda lembro do pastel.")),
            (_("Você se acostuma fácil com lugar novo?"), _("Demoro. Primeiro eu descubro onde fica o café, depois as pessoas."), _("No andar novo levei uma semana para achar o banheiro certo. O errado era mais perto.")),
            (_("Você vive mudando as coisas de lugar em casa?"), _("Mudei o interruptor da cozinha de lugar. Meu braço ainda procura o antigo."), _("Faz dois anos. O braço é teimoso, puxou a mim.")),
            (_("Que assunto não tem a ver com 2008?"), _("O jantar de hoje. Estou entre sopa e nada."), _("Se você disser café, eu vou fingir que o sinal caiu.")),
            (_("Vai querer festa quando se aposentar?"), _("Sem placa e sem discurso. Um pão de queijo resolve."), _("E pode continuar perguntando. Eu tenho causo até a aposentadoria e uns dois para depois.")),
        ],
        "co_dev": [
            (_("quantas abas vc tem abertas?"), _("quarenta e uma 😅 Ontem fechei uma e abri mais três pra ver se fiz certo"), _("o navegador já nem mostra o nome, só um risquinho kkk")),
            (_("vc escuta lo-fi fora do trabalho?"), _("escuto. Mas é tocar a primeira nota que minha mão já procura o teclado"), _("tô tentando ouvir samba. Com samba eu não programo nem se quiser")),
            (_("vc gosta de aprender ferramenta nova?"), _("adoro, até a parte de instalar. Aí eu passo a noite brigando com a versão"), _("quando funciona já tem outra mais nova. Pô")),
            (_("vc consegue sair de casa sem levar notebook?"), _("consigo, mas volto da esquina duas vezes pra ver se esqueci alguma coisa"), _("era só a leveza da mochila mesmo 😅")),
            (_("o que vc cozinha?"), _("o que der em uma panela. Macarrão, arroz, macarrão com arroz"), _("o último eu não recomendo pra vc. Mas foi uma panela só, né")),
            (_("vc muda de opinião depois de conversar?"), _("mudo. Só que eu continuo defendendo a ideia velha mais uns dois minutos, por educação"), _("o Jorge já percebeu. Ele olha pro relógio e espera kkk")),
            (_("tem alguma coisa que vc quer aprender só por gosto?"), _("desenhar! Do jeito que eu desenho hj, meu cachorro parece uma mesa"), _("mostrei pra umas pessoas e me perguntaram de que madeira era, pô")),
            (_("vai descansar depois da entrega?"), _("vou! Até botei na agenda que domingo, das nove às seis, eu não vou fazer nada"), _("tá, eu ouvi o que eu falei. Vou apagar o horário 😅")),
        ],
        "co_qualidade": [
            (_("Você registra mesmo o café ruim como incidente?"), _("Só em conversa. Se eu abrisse chamado, teria de anexar evidência."), _("E ninguém merece receber aquela evidência.")),
            (_("Você gosta de fazer lista em casa?"), _("Só de mercado. Sem lista eu volto com quatro mostardas."), _("Tenho três em casa. Uma foi antes da lista.")),
            (_("O que você consegue ver até o fim?"), _("Filme curto, escolhido antes de sentar."), _("Se eu for escolher na hora, vejo quarenta trailers e durmo. Já aconteceu mais de uma vez.")),
            (_("Você gosta de fazer algo de improviso?"), _("Gosto, se alguém levar água."), _("Improviso sem água eu só fiz uma vez. Tenho fotos, e ninguém está sorrindo.")),
            (_("O que você faz quando está cansada?"), _("Aviso logo que hoje estou sem paciência. Melhor do que deixar os outros descobrirem sozinhos."), _("O Kauã já me trouxe café sem falar nada. Registrei como boa prática.")),
            (_("Você gosta de silêncio?"), _("Gosto. Depois de reunião longa, uma mesa quieta é um presente."), _("E não estou brava. Quando eu estiver, você vai saber.")),
            (_("Você tem uma coleção?"), _("Marcadores de livro. Compro, perco dentro do livro e compro outro."), _("Um dia abro todos e descubro que sou rica.")),
            (_("Ficou alguma coisa boa dessa correria?"), _("Ficou. Você avisa que falta alguma coisa antes de alguém perguntar."), _("Já o café decente continua pendente.")),
        ],
        "co_supervisora": [
            (_("Como você faz uma pausa na central?"), _("Levanto e saio. Se eu fico sentada, vem alguém com uma duvidazinha."), _("Duvidazinha dura vinte minutos. Eu já contei.")),
            (_("Você gosta de conversar com gente fora do trabalho?"), _("Gosto. É tão bom ouvir um problema que não é meu."), _("Eu escuto, digo \"olha, que coisa\" e volto para o meu suco.")),
            (_("Qual é um almoço tranquilo?"), _("Aquele em que eu termino de mastigar antes de alguém dizer \"rapidinho\"."), _("Aconteceu na terça. Contei para a central inteira.")),
            (_("Você prefere feira ou mercado?"), _("Feira, se eu tiver a manhã. Mercado, se eu tiver o que fazer depois."), _("Na feira me chamam de freguesa. No mercado me chamam no alto-falante. Prefiro freguesa.")),
            (_("Em casa você consegue deixar as tarefas com os outros?"), _("Mal. Peço e já vou atrás ver se fizeram."), _("Em casa me deram uma tarefa só: ficar sentada. Levantei duas vezes.")),
            (_("Que assunto você evitaria numa folga?"), _("Meta. Se alguém falar em meta no churrasco, eu vou para perto do carvão."), _("Lá pelo menos o barulho é de comida.")),
            (_("Você gosta de receber gente em casa?"), _("Gosto, se me deixarem sentar. Já passei uma festa inteira na cozinha ouvindo todo mundo rir."), _("Agora eu faço uma travessa só. Acabou, acabou.")),
            (_("Já conseguiu agradecer todo mundo?"), _("Estou tentando, mas o telefone sempre toca no meio."), _("Olha, hoje consegui agradecer a duas pessoas.")),
        ],
        "co_solicitante": [
            (_("Já conhece a cidade toda de tanto andar por aí?"), _("Conheço onde dá pra parar. Banheiro limpo eu sei de cor."), _("Tem um posto perto de Magé que devia ganhar prêmio.")),
            (_("O que você leva para uma viagem curta?"), _("Água e biscoito. Já confiei em \"chego antes do almoço\" e almocei às quatro."), _("Agora o biscoito mora no porta-luvas. Tem um de emergência que eu não conto pra ninguém.")),
            (_("Você gosta de tirar foto na estrada?"), _("Só parado. Tirei uma linda da serra e, quando fui ver, era o meu dedo."), _("Mas o dedo ficou com uma luz boa.")),
            (_("Como é voltar depois de um dia na rua?"), _("Preciso andar um pouco. Se eu sento direto, fico ouvindo o motor."), _("Minha rua tem uns duzentos metros. Dou três voltas e o vizinho já acena.")),
            (_("Você prefere conversa curta?"), _("Prefiro uma que dê pra retomar. O sinal cai, eu volto e a conversa tá lá."), _("Já respondi bom dia às seis da tarde. Era sincero.")),
            (_("E quando tem que mudar o caminho?"), _("Aviso logo que vou atrasar. Já falei que tava chegando e ainda tava na garagem, né."), _("Uma vez avisei e cheguei antes. Ficaram desconfiados.")),
            (_("Tem algum lugar aonde você quer voltar a passeio?"), _("Uma praça onde eu só comi um salgado em pé."), _("Tinha um coreto e tudo. Vi de longe, com a mão cheia de guardanapo.")),
            (_("E agora, vai parar de ligar?"), _("Pra reclamar, tomara! Se eu ligar, é pra conversar."), _("E quero voltar numa praça onde eu comi em pé. Dessa vez eu sento e te ligo de lá.")),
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
            "doutora_1": (_("Contei quanto tempo perco procurando informação em vários lugares. No fim do dia, esses minutos fazem falta."), _("Se nas suas anotações isso parece só comodidade, venha ver um atendimento.")),
            "doutora_2": (_("Tem palavra que a gente usa tanto no ambulatório que nem percebe que só é clara pra gente."), _("Se ficou alguma dúvida, volte. Posso dar outro exemplo do atendimento.")),
        },
        "saude_reg_classificacao": {
            "developer_requirements": (_("Separar as anotações ajudou. Tinha pedido, regra e palpite tudo na mesma pilha"), _("E o que era dúvida continua sendo dúvida. Só mudou de coluna")),
            "developer_quality": (_("Eu queria ver a diferença no exemplo, não no nome da coluna"), _("Quando duas pessoas põem a mesma frase em lugares diferentes, aí a conversa fica boa, né")),
        },
        "saude_reg_casos_uso": {
            "developer_requirements": (_("Quando a gente saiu do caminho mais comum, apareceu a pergunta que faltava"), _("Pensa num paciente que chega sem documento. Acontece toda manhã. Como é que o sistema vai lidar com isso?")),
        },
        "saude_reg_inspecao": {
            "developer_requirements": (_("A frase parecia clara. Aí cada um leu em voz alta e entendeu uma coisa"), _("E ninguém perguntou quem escreveu. Ainda bem 🙂")),
        },
        "saude_reg_arquitetura": {
            "developer_project": (_("Queria anotar do lado de cada opção o que ela vai custar depois."), _("No desenho, tudo aguenta. No servidor é outra conversa.")),
            "developer_coding": (_("Insisti na manutenção porque alguém vai ter que cuidar disso depois. Geralmente sobra pra mim"), _("Prefiro o simples que dá pra consertar numa sexta")),
            "developer_test": (_("Eu só pensava numa coisa: dá pra testar cada parte sem ligar tudo?"), _("E se não der? Prefiro descobrir agora, com o desenho na mão")),
            "developer_ai": (_("eu levei serverless pra mesa todo animado. Aí perguntaram quem ia monitorar 😅"), _("era pra comparar, não pra ganhar, eu sei. Mas bora admitir, o desenho era bom")),
        },
        "saude_reg_testes": {
            "developer_quality": (_("Eu queria que outra pessoa conseguisse conferir sem ter que me ligar"), _("Só discutir o plano não aprova nada. Tem que registrar o que passou e o que falhou")),
            "developer_security": (_("Comecei por quem não tem permissão. O acesso de quem pode entrar todo mundo testa."), _("Quero ver o sistema negar o acesso antes de dizer que está protegido.")),
        },
        "saude_reg_implantacao": {
            "developer_management": (_("Fiquei com medo de a gente se empolgar e pular um item que ainda faltava conferir."), _("\"Ainda não\" também é resposta de checklist. Eu até reservei espaço para ela.")),
            "developer_quality": (_("Se a tela abrir, ótimo. E o que a gente vai conferir nela?"), _("Quero que a próxima pessoa consiga ver o que a gente conferiu")),
        },
        "st_reg_mvp": {
            "st_mentora": (_("A gente cortou coisa pra dar tempo de ouvir quem usa. Doeu, mas cortou"), _("Prefiro pouca coisa funcionando na mão da Bia. Promessa a gente já tem bastante 🙂")),
            "st_techlead": (_("No começo eu só queria um caminho de dados que o time inteiro entendesse."), _("E que cada parte tivesse dono. Já te contei do sistema sem dono? Caiu numa sexta, às seis. Ninguém atendeu.")),
            "st_mobile": (_("eu gostei da parte de voltar logo pra ver se a pessoa conseguiu usar"), _("só não pode ser na pressa. Já fui correndo corrigir uma tela e quebrei a do lado 😅")),
            "st_qualidade": (_("Eu fiquei com uma pergunta só: como a gente vai saber que melhorou?"), _("Mudança pequena tb engana. Passo um tempão olhando onde o pessoal trava")),
        },
        "st_reg_elicitacao": {
            "st_mentora": (_("O que a Bia contou sobre aquele gasto me ajudou mais do que uma lista de funções"), _("Se bater dúvida, volta no que ela contou. Senão a gente acaba chutando o resto")),
            "st_estudante": (_("eu só queria entender minha conta sem ter que adivinhar o que o app quis dizer"), _("se ficou dúvida, me pergunta o que eu fiz naquele dia. Meu saldo eu não conto, tá? 😅")),
            "st_ceo": (_("Eu fui pra entrevista pensando em crescer. Ainda bem que vcs perguntaram como o pessoal usa o app hoje"), _("Não adianta chamar gente nova se quem já entrou não consegue anotar um lanche")),
        },
        "st_reg_tipos": {
            "st_mentora": (_("Separar ajudou. Uma parte era o que o app faz, a outra era como ele tem que ser"), _("E \"rápido\" continua sem dizer nada até alguém falar em quantos segundos")),
            "st_qualidade": (_("Minha briga era com o \"fácil\". Fácil pra quem, oxe?"), _("Lançar um gasto em pé, no intervalo da aula, com uma mão só. Isso dá pra testar")),
        },
        "st_reg_criterio": {
            "st_mentora": (_("O que fez diferença foi dizer como começa. Sem isso, cada um imaginava um resultado"), _("Se outra pessoa repetir e chegar ao mesmo resultado, aí sim")),
            "st_mobile": (_("eu só pensava em quem abre a tela, desiste e volta"), _("se a pessoa tocou em Cancelar e o gasto sumiu, aí quem fez besteira fui eu 😅")),
        },
        "st_reg_inspecao": {
            "st_mentora": (_("Tinha frase bem escrita escondendo decisão que ninguém tinha tomado"), _("Se a gente ainda tá em dúvida, prefiro escrever isso. Pelo menos fica à vista")),
            "st_qualidade": (_("Eu procurei o que não tava escrito. É dali que sai a surpresa"), _("Ainda tem coisa pra acertar, mas a gente parou pra conferir de verdade")),
        },
        "st_reg_mudanca": {
            "st_mentora": (_("Antes de falar uma data, eu precisava ver o que cabia na semana do pessoal"), _("Quero ouvir o pedido antes de dizer que não dá. Só não posso prometer nada nessa hora")),
            "st_ceo": (_("Eu cheguei só com a novidade. Vcs me mostraram o que saía pra ela entrar"), _("Ainda gosto da ideia, meu. Só parei de querer pra hoje. Tô treinando")),
        },
        "st_reg_metricas": {
            "st_mentora": (_("Número eu só quero se ele me ajuda a escolher o que fazer amanhã"), _("Senão vira todo mundo trabalhando pro gráfico ficar bonito")),
            "st_qualidade": (_("Eu queria saber o que quer dizer \"pronto\". Cada um tinha o seu"), _("Número eu até olho. Mas se a pessoa tocou em Salvar três vezes, eu quero ver onde travou 👀")),
        },
        "st_reg_lgpd": {
            "st_techlead": (_("Eu fiquei pensando no que a gente nem precisava guardar."), _("Dado que você não guarda não vaza. Levei uns anos e um susto pra aprender.")),
            "st_qualidade": (_("Eu brigo com campo a mais. Todo mundo quer pedir \"só mais um\""), _("E pra conferir, tem que excluir uma conta e ver se os dados sumiram mesmo")),
            "st_estudante": (_("eu só queria saber o que acontece com a minha conta, sem aula de contrato"), _("quando me pedem pra confiar antes de explicar, aí é que eu desconfio")),
        },
        "co_reg_manutencao": {
            "co_mentora": (_("Tem gente usando o SGC neste minuto. Eu gosto de começar por aí."), _("Quando alguém diz que é velho, eu pergunto o que a gente faz com a fila das nove.")),
            "co_legado": (_("Queria que vocês vissem o SGC funcionando hoje."), _("Defeito ele tem. Mas metade das esquisitices tem dono e motivo. A outra metade sou eu.")),
            "co_dev": (_("eu queria código novo. Ainda quero, tá? Só parei de querer apagar o que eu não entendi"), _("agora eu pergunto pro Jorge antes de sair apagando. Ele já até puxa uma cadeira kkk")),
            "co_qualidade": (_("Queria saber como conferir a mudança e como desfazer se der errado."), _("Se eu souber isso, durmo bem depois da mudança.")),
        },
        "co_reg_legado": {
            "co_mentora": (_("Foi lendo a rotina que a gente percebeu o que precisava perguntar."), _("Se o manual diz uma coisa e o sistema faz outra, anote as duas. Depois a gente vai atrás.")),
            "co_legado": (_("O manual dizia uma coisa e a rotina fazia outra. O manual fui eu que escrevi, então pode reclamar."), _("E não confie só na minha memória. Ela também é de 2008.")),
        },
        "co_reg_elicitacao": {
            "co_mentora": (_("Foi só pedir um exemplo e apareceu a diferença. Para a central, 'resolvido' era uma coisa. Para quem ligou, outra."), _("É por isso que eu peço um caso. Quem ligou ainda tinha dúvida.")),
            "co_supervisora": (_("Falei da fila porque sou eu que vejo o tamanho dela todo dia. Não é apego à tela velha."), _("Se facilita para um e dobra o trabalho da minha equipe, olha, precisamos conversar antes.")),
            "co_solicitante": (_("Eu só queria saber o que fizeram sem ligar de novo."), _("Pra mim \"resolvido\" sem explicação é só uma palavra. Eu ligo do mesmo jeito, né.")),
        },
        "co_reg_classificacao": {
            "co_mentora": (_("Deu trabalho separar o que a pessoa precisa do que ela pediu."), _("A pessoa sabe onde aperta. Agora, qual é a melhor solução? Às vezes nem eu sei.")),
            "co_qualidade": (_("Se a gente mistura prazo obrigatório com preferência, parece que os dois têm o mesmo peso."), _("O que falta confirmar fica marcado como pendente.")),
        },
        "co_reg_criterio": {
            "co_mentora": (_("Com o exemplo ficou claro como conferir o critério."), _("Eu testo assim: dou para alguém de fora ler. Se a pessoa souber conferir, está bom.")),
            "co_dev": (_("a gente combinou que, se a pessoa deixar a solução vazia, o chamado continua Em atendimento e a tela avisa o que falta"), _("gosto de saber disso antes de escrever o código, pq depois eu já me apeguei, pô")),
        },
        "co_reg_inspecao": {
            "co_mentora": (_("O que faltava no texto me interessou tanto quanto o que estava errado."), _("Se a gente percebe agora que faltou alguma coisa, dá tempo de perguntar. Se passar, é capaz de a gente perder um sábado inteiro com isso.")),
            "co_qualidade": (_("Procurei o perfil que ninguém citou e o passo que todo mundo achou óbvio."), _("Prefiro duas páginas que eu possa conferir a vinte que só repetem o que eu já penso.")),
        },
        "co_reg_transicao": {
            "co_mentora": (_("O difícil era mudar uma parte sem a central ter de reaprender tudo de um dia para o outro."), _("E alguém tem de avisar quem usa. O diagrama não telefona para ninguém.")),
            "co_legado": (_("Eu queria saber de quem é cada pedaço enquanto os dois sistemas estiverem ligados."), _("Trocar o nome na tela é fácil. A rotina lá atrás nem fica sabendo.")),
            "co_dev": (_("eu penso no adaptador como um tradutor. Só que às vezes ele traduz errado o que vem do SGC"), _("aí eu confiro o que chegou do SGC e como ficou depois da tradução. Sem ver isso eu não confio, não 😅")),
        },
        "co_reg_verificacao": {
            "co_qualidade": (_("Eu queria ver a recusa. Acesso negado também é resultado esperado."), _("E o registro precisa dizer quem tentou. Sem mostrar dado que ninguém pediu.")),
            "co_dev": (_("reabrir e fechar tinha que deixar rastro na trilha, não só trocar o nome do estado"), _("aí eu rodo de novo e consigo falar o que mudou. Antes eu falava \"ué\" kkk")),
        },
    }
    for _rota, _fatos in CHAT_FATOS.items():
        for _fato in _fatos:
            for _cid, (_resposta, _continuacao) in _CHAT_RETORNOS_FATOS.get(_fato["id"], {}).items():
                CHAT_ROTEIROS[_cid].append(_chat_assunto("fato_" + _fato["id"],
                    _("Podemos falar de novo sobre “{tema}”?").format(tema=_fato["titulo"]),
                    _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3], fato=_fato["id"]))

    _CHAT_DESPEDIDAS = {
        "developer_ai": _("me chama, com ideia boa ou ruim. As ruins rendem mais desenho, vc sabe"),
        "developer_requirements": _("Aparece com dúvida, com café ou sem nada. Vc não precisa de pauta pra falar comigo"),
        "developer_coding": _("Manda mensagem quando quiser. Se eu demorar, é pq tem janta no fogo"),
        "developer_management": _("Mande mensagem quando quiser. Dessa vez vou deixar a data em aberto."),
        "developer_quality": _("Se aparecer dúvida, a gente pensa junto. Se não aparecer, a gente toma café, que também é bom"),
        "developer_project": _("Se você me vir pela cidade, chame. Eu devo estar sentado."),
        "developer_security": _("Quando quiser conversar, mande mensagem. Se um dia não der, é só dizer. Eu também aviso."),
        "developer_test": _("Não precisa ter bug pra me chamar. E se for jogo? Aí vc me chama mais rápido"),
        "doutora_1": _("Quando nos virmos fora do ambulatório, me conte da sua semana. Eu prometo não perguntar do sistema."),
        "doutora_2": _("Se quiser conversar, me chame. E se achar um lugar com cadeira boa, me chame na mesma hora"),
        "st_mentora": _("Bora marcar aquele café sem pauta? E me lembra da água, que eu não aprendi nada nessas semanas 🙂"),
        "st_techlead": _("Se ficar alguma dúvida, manda. Se for convite pra caminhar, manda também, que esse eu respondo mais rápido."),
        "st_mobile": _("continua me chamando, hein! Nem precisa ter bug. O trocadilho eu mando por minha conta kkk"),
        "st_qualidade": _("Me chama pra pedir livro emprestado, pra conversar na pausa, pra nada tb. Eu gosto 😄"),
        "st_ceo": _("Manda um oi sem motivo de vez em quando. Prometo responder sem slide"),
        "st_estudante": _("manda mensagem, tá? Se eu demorar é pq tô na aula, não é nada com vc. E nem precisa ser sobre o app 😂"),
        "co_mentora": _("Me chame quando quiser. Sem protocolo, sem assunto e, de preferência, com café."),
        "co_legado": _("Se quiser um causo, é só pedir. Se quiser outro assunto, também serve. Eu dou um jeito de chegar em 2008."),
        "co_dev": _("me chama, pô! Se for pra sair de perto do computador, chama duas vezes, que na primeira eu falo que já vou"),
        "co_qualidade": _("O café continua ruim. A companhia melhorou."),
        "co_supervisora": _("Me chame fora da central. Se eu demorar, é porque estou almoçando sentada. Comemore comigo."),
        "co_solicitante": _("Manda um oi quando quiser. Se eu estiver dirigindo, respondo na próxima padaria."),
        "joice": _("me chama msm quando não tiver assunto. Às vezes eu quero falar de desenho, às vezes só quero companhia"),
        "npc_roommate": _("quando o estágio acabar, vc pode continuar me chamando, hein! Não precisa nem inventar dúvida de ônibus"),
        "saude_npc_recepcao": _("Quando me vir fora do balcão, dê um oi. Pode ser só pra conversar, viu?"),
        "saude_npc_ivo": _("Me dê um oi quando passar. Se não quiser ouvir falar do meu time, é só avisar."),
        "saude_npc_celia": _("Quando quiser prosear de novo, escreve com calma. Não precisa caber tudo de uma vez nessa telinha."),
        "st_npc_joana": _("Se quiser discordar de mim sobre um livro, pode chamar. Nem precisa de conta de teste"),
        "st_npc_rayane": _("me chama, blz? Assim que eu parar a bike, respondo. Se for ideia pra camisa, quero olhar com calma"),
        "st_npc_italo": _("ainda tô conhecendo o campus. Se me encontrar por lá, vem comigo. Não precisa saber o caminho 😅"),
        "favor_helena": _("Pode aparecer na mostra só pra olhar e conversar. Nem precisa trazer trabalho."),
        "favor_nara": _("Se vc passar na galeria, me chama. Posso te mostrar uma página sem ter que apresentar o portfólio inteiro"),
        "favor_sergio": _("Passa na loja pra ouvir as histórias das peças. Pode sair de mão vazia, viu?"),
        "favor_malu": _("Se me vir na orla, chega junto. Também sei sentar e conversar sem contar repetição."),
        "favor_aline": _("Da próxima vez, deixa a escala pra lá. Se eu começar a falar de tesoura, pergunta pelo meu caderno"),
        "favor_bento": _("Se me vir na rua, dá um alô, pô. Pode ser só pra bater papo. Nem precisa falar de bicho ou combinar visita"),
        "favor_nina": _("Me chama pra escolher um tecido ou só pra dar uma volta. Não preciso provar a roupa pra saber do que gosto"),
        "favor_nair": _("Volte quando quiser, meu bem. Pode vir de mãos vazias, só pra conversar."),
        "favor_lia": _("Vamos sentar em algum lugar longe da cozinha? Quero conversar com vc sem ficar de ouvido na panela"),
        "favor_guto": _("bora falar de filme, de livro, do que der vontade. Só eu e vc, prometo que não vou chamar mais seis 😅"),
        "favor_celina": _("Quando vir um filme bom, me conte. Gosto de falar de cinema mesmo nos dias em que não tem sessão."),
        "favor_ademar": _("Quando me encontrar, pergunte o que eu vi na rua. Nem toda história minha é antiga."),
        "favor_dora": _("Na próxima visita, venha só para olhar. Depois a gente senta um pouco, sem montagem para resolver."),
        "favor_iara": _("Pode me chamar mesmo sem foto nova. Às vezes eu fico só olhando a luz mudar na janela e nem tiro a câmera da bolsa"),
        "copa_tomas": _("Pra que esperar o próximo campeonato? Me chama pra ver um jogo qualquer dia. Deixo a prancheta em casa!"),
        "copa_danilo": _("pô, nem precisa falar de inscrição. Me dá só o tempo de guardar os pedidos e bora bater papo"),
        "copa_renato": _("Bora marcar uma resenha? Fica entre a gente. Essa eu não anuncio no grupo."),
    }
    # A resposta a "Então eu chamo mesmo, hein?", na despedida: cada pessoa do seu jeito.
    _CHAT_DESPEDIDAS_RESTO = {
        "developer_ai": _("chama! Tem uma página em branco aqui. Bora rabiscar? 😅"),
        "developer_requirements": _("Chama, sim 🙂 O primeiro café é por minha conta. O segundo a gente vê"),
        "developer_coding": _("Chama. Se eu demorar, é que o risoto não me deixa largar a colher"),
        "developer_management": _("Pode chamar. E, se eu propuser um horário, finja que não viu."),
        "developer_quality": _("Chama! E traz pergunta boba tb. São as que eu mais gosto de responder"),
        "developer_project": _("Chame. Eu levo a lista dos bancos com encosto. São poucos."),
        "developer_security": _("Pode chamar. Se eu estiver no ônibus cheio, respondo com uma palavra só. Não é raiva."),
        "developer_test": _("Chama. E, se eu disser que é só uma partida, não acredita"),
        "doutora_1": _("Chame, sim. Se eu estiver atendendo, respondo depois do último paciente. Mas respondo."),
        "doutora_2": _("Olha, eu vou gostar. E já vá pensando na cadeira, viu? 🙂"),
        "st_mentora": _("Chama, ué. Eu ponho a garrafa na mesa e vc confere se eu bebi 🙂"),
        "st_techlead": _("Chama. Só aviso que eu ando devagar e conto história no caminho."),
        "st_mobile": _("chama, pô! Já tenho um trocadilho guardado aqui. É horrível, vc vai odiar"),
        "st_qualidade": _("Oxe, chama! Vou até separar um livro pra te emprestar 😄"),
        "st_ceo": _("Chama mesmo, meu. E, se eu começar com 'imagina o seguinte', pode me cortar"),
        "st_estudante": _("égua, chama mesmo! Só não repara se eu responder com a boca cheia 😂"),
        "co_mentora": _("Chame. Eu levo o café e você traz o assunto. Ninguém leva ata."),
        "co_legado": _("Pode chamar. Eu lavo a caneca e já separo um causo. É comprido, vou avisando."),
        "co_dev": _("chama, pô. Me tira da frente do computador. Eu finjo que reclamo kkk"),
        "co_qualidade": _("Chame. Eu chego na hora e provo o café primeiro. Se estiver ruim, você fica sabendo."),
        "co_supervisora": _("Olha, chama mesmo. E, se tocar um telefone perto, a gente finge que não ouviu."),
        "co_solicitante": _("Chama! Eu paro, desligo o carro e respondo. Padaria boa pra isso eu conheço."),
        "joice": _("chama, vai. Se eu demorar é pq tô com a mão suja de tinta 😅"),
        "npc_roommate": _("pô, eu moro no quarto do lado. Grita que eu ouço 😂"),
        "saude_npc_recepcao": _("Pode chamar. Só não grita 'próximo', que eu levanto na hora."),
        "saude_npc_ivo": _("Chame, sim. Se o time tiver perdido, só me dê uma horinha antes."),
        "saude_npc_celia": _("Ué, escreva mesmo! Eu ponho os óculos e respondo. Demoro, mas respondo."),
        "st_npc_joana": _("Chama. E vem com uma opinião bem errada, que rende mais"),
        "st_npc_rayane": _("chama, chama! Eu encosto a bike e te respondo 😄"),
        "st_npc_italo": _("chama! Se bem que, tipo, se eu me perder no campus, quem vai te chamar sou eu 😅"),
        "favor_helena": _("Pode chamar. Prometo deixar a caneta vermelha em casa."),
        "favor_nara": _("Chama, sim. Eu fico meio quieta no começo. Depois ninguém me para 😅"),
        "favor_sergio": _("Pode chamar. Só não repare se eu disser o preço de alguma coisa no meio. É costume."),
        "favor_malu": _("Chame, sim. Eu guardo um lugar no banco, sem mochila em cima 🙂"),
        "favor_aline": _("Chama! Se eu não responder, é pq o celular sumiu embaixo do material 😅"),
        "favor_bento": _("Chama, né. O Pingo não vai entender nada, mas vai querer ir junto"),
        "favor_nina": _("Chama mesmo. Eu levo um pedaço do tecido e vc me diz se é a minha cara 😅"),
        "favor_nair": _("Chame, meu bem. Eu já deixo uma cadeira do lado da minha 🙂"),
        "favor_lia": _("Chama. Vc escolhe o lugar. Só exijo que tenha comida e que não seja eu fazendo"),
        "favor_guto": _("chama! Vou até guardar o celular pra não convidar mais ninguém, vc vai ver"),
        "favor_celina": _("Chame, sim. Só não me conte o final, se você tiver visto antes de mim."),
        "favor_ademar": _("Chame. Eu ando por aqui quase todo dia. É só vir sem pressa."),
        "favor_dora": _("Pode chamar. Em dia sem montagem eu até consigo sentar com calma."),
        "favor_iara": _("Chama. Se a luz ficar bonita, eu me distraio no meio da frase. Vc vai ver, é normal"),
        "copa_tomas": _("Fechou! Sem apito e sem prancheta. Se eu contar os jogadores em campo, me dá um toque"),
        "copa_danilo": _("chama, pô. Se eu não responder, é pq acabou a rodada e eu tô catando papel"),
        "copa_renato": _("Pode chamar. Prometo não narrar. Gol é outra história."),
    }
    for _cid, _resposta in _CHAT_DESPEDIDAS.items():
        CHAT_ROTEIROS[_cid].append(_chat_assunto("despedida", _("O estágio já tá acabando…"),
            _resposta, _CHAT_DESPEDIDAS_RESTO[_cid], _CHAT_APRESENTACOES[_cid][3], semana=8))
        CHAT_ROTEIROS[_cid][-1]["opcoes"][0]["texto"] = _("Então eu chamo mesmo, hein?")

    # Dois caminhos pessoais permanecem disponíveis fora da janela semanal.
    _CHAT_PESSOAIS_RECORRENTES = {
        "developer_ai": [
            (_("vc já criou alguma coisa só para rir?"), _("uma lista de nomes pra projeto que não existe. Já tem uns trinta kkk"), _("o melhor era um app de despertador chamado Só Mais Cinco. Ele não tocava")),
            (_("vc gosta de descobrir lugares?"), _("gosto! Entro na rua só pq ouvi uma música"), _("quase sempre é obra com rádio alto. Mas já achei um samba bom assim")),
        ],
        "developer_requirements": [
            (_("Você gosta de passear com que tipo de pessoa?"), _("Com alguém que tope sentar no meio e mudar de ideia"), _("Já saí pra ver um museu e passei a tarde numa sorveteria. Foi melhor")),
            (_("Vc guarda bilhetes?"), _("Alguns. O melhor é uma seta torta com \"padaria\" embaixo"), _("A padaria nem existe mais. A seta ainda aponta pra lá")),
        ],
        "developer_coding": [
            (_("Que prato vc gosta de preparar?"), _("Risoto, quando dá pra ficar ali mexendo"), _("Com pressa eu faço ovo. O ovo não guarda mágoa")),
            (_("Você consegue deixar um problema para amanhã?"), _("Consigo, se eu anotar onde parei"), _("Uma vez anotei só \"é o três\". Passei a manhã procurando o três")),
        ],
        "developer_management": [
            (_("Você gosta de ser surpreendido?"), _("Gosto, se ninguém tiver confirmado por mim."), _("Fizeram uma festa surpresa para mim uma vez. Eu tinha reunião. Fui às duas.")),
            (_("O que você faz com um horário que ficou livre?"), _("Fico olhando para ele, desconfiado. Depois almoço com calma."), _("Semana passada sobrou meia hora e eu comi sobremesa. Foi um acontecimento.")),
        ],
        "developer_quality": [
            (_("Você gosta de jogos em grupo?"), _("Gosto, se eu puder perguntar a regra de novo"), _("Na terceira vez já me olham torto. Mas aí eu descubro que ninguém sabia direito")),
            (_("Vc coleciona alguma coisa?"), _("Perguntas engraçadas que me fizeram, em papel solto"), _("Tem uma que diz só \"e se for quinta?\". Perdi o contexto e ela ficou melhor, né")),
        ],
        "developer_project": [
            (_("Você sabe explicar um caminho?"), _("Com papel e lápis, sim. De memória eu troco esquerda com direita."), _("Já mandei uma pessoa para o lado errado com muita convicção. O mapa estava certo.")),
            (_("Você gosta de ter plantas?"), _("Gosto. Matei uma de tanto regar."), _("A que sobrou eu olho antes. Ela está menos triste do que eu esperava.")),
        ],
        "developer_security": [
            (_("Você gosta de fazer sempre o mesmo caminho?"), _("Prefiro. Assim eu noto quando alguma coisa muda."), _("Trocaram a cor de um portão na minha rua. Fiquei dois dias incomodado e depois gostei.")),
            (_("Você se incomoda de andar com alguém sem conversar?"), _("Não. Tenho um amigo com quem quase não falo no caminho."), _("A gente se despede dizendo que a conversa foi boa. E foi.")),
        ],
        "developer_test": [
            (_("Você corre para competir?"), _("Corro pra parar de pensar. Mas o relógio marca o tempo, né, aí complica"), _("Semana passada deixei ele em casa. Será que eu corri mais ou menos? Não sei, e tô bem com isso")),
            (_("Vc prefere jogo rápido ou campanha longa?"), _("Rápido, se for com gente nova. Campanha longa é pra quem já brigou e fez as pazes"), _("A minha tá parada há dois meses. Ninguém lembra quem traiu quem")),
        ],
        "doutora_1": [
            (_("Você gosta de receber flores?"), _("Gosto, mas prefiro que me mostrem uma árvore florida."), _("Tem um ipê no caminho do ambulatório. Quando ele abre, eu chego cinco minutos atrasada.")),
            (_("Quando quer descansar, como você escolhe o passeio?"), _("Pela volta. Se eu já fico cansada pensando nela, escolho outro."), _("O jardim aqui perto ganha quase sempre. Vou a pé e volto inteira.")),
        ],
        "doutora_2": [
            (_("Você guarda lugares para visitar depois?"), _("Guardo. A lista já não cabe no papel"), _("Comecei pelos que ficam perto. O primeiro fechou na semana em que eu fui")),
            (_("Você prefere doce ou salgado no café?"), _("Salgado, se eu estiver com fome. Doce, se eu estiver com tempo"), _("Hoje foram os dois. Não pergunte pelo tempo")),
        ],
        "st_mentora": [
            (_("Tem alguma coisa que você guarda só pela lembrança?"), _("Um caderno de ideias antigas. Abro quando preciso rir"), _("Tem uma página que só diz \"isso vai ser enorme\". Não faço ideia do que era")),
            (_("Vc sai de casa sem destino?"), _("Saio, mas digo em casa a hora que volto"), _("Quase sempre acabo na padaria. Acho que isso já conta como destino")),
        ],
        "st_techlead": [
            (_("Você gosta de aprender com quem discorda?"), _("Gosto, se tiver tempo. Já discuti uma tarde inteira até ver que cada um falava de um problema."), _("A gente riu e foi jantar. Agora eu pergunto no começo de que problema é que estamos falando.")),
            (_("Você tem paciência com jogo de tabuleiro?"), _("Tenho, se me ensinarem jogando. Manual de vinte páginas me dá sono."), _("Eu perco bem. O que eu gosto mesmo é de guardar as pecinhas no lugar.")),
        ],
        "st_mobile": [
            (_("qual é o seu lanche de intervalo?"), _("pão com qualquer coisa. O teclado come junto 😅"), _("virei ele de cabeça pra baixo ontem. Dava pra fazer uma torrada kkk")),
            (_("prefere marcar com antecedência ou que te chamem na hora?"), _("na hora! Mas só se eu puder falar que hj não"), _("marcado com um mês eu esqueço e apareço no dia errado. Já aconteceu kkk")),
        ],
        "st_qualidade": [
            (_("Você marca páginas de livro?"), _("Marco com o que tiver na mão. Já achei conta de luz de dois anos atrás dentro de um romance"), _("Tava paga, eu conferi 😄")),
            (_("Qual é um bom lugar para conversar?"), _("Um sem música alta, que eu falo muito e ainda quero ouvir a resposta"), _("Rede tb serve. Só é ruim na hora de levantar pra ir embora 😄")),
        ],
        "st_ceo": [
            (_("Vc gosta de cozinhar?"), _("Gosto, até a hora em que eu anuncio o prato. Aí desanda"), _("Ontem era risoto e virou arroz. Mas tava bom, meu")),
            (_("Você consegue ver um filme sem fazer mais nada?"), _("Só com o celular do outro lado da sala"), _("Mesmo assim eu levanto rapidinho pra ver a hora. Tem relógio na parede")),
        ],
        "st_estudante": [
            (_("vc tem um canto preferido para estudar?"), _("uma mesa que não balança, perto da tomada. É mais raro que vaga na república"), _("achei uma na biblioteca e não conto pra ninguém. Bom, contei que existe 😅")),
            (_("vc prefere fazer planos com muita antecedência?"), _("depende do preço 😂 Me fala quanto é e eu te falo o dia"), _("convite caro eu recuso na lata. Já inventei prova, vrdd. Agora só digo que não dá")),
        ],
        "co_mentora": [
            (_("Você gosta de organizar fotos?"), _("Gosto de achar sem procurar. Fui atrás de um documento e passei a tarde em 2011."), _("O documento eu não achei. Mas eu tinha um corte de cabelo ótimo.")),
            (_("O que faz uma visita valer a pena?"), _("Sair sem ninguém ter olhado o relógio."), _("E ajudar com a louça. Quem recebe sempre diz que não precisa. Precisa.")),
        ],
        "co_legado": [
            (_("Você gosta de feira de usados?"), _("Gosto. Pergunto para que serve a peça e erro sempre."), _("Comprei um negócio de metal que o moço jurou que era de relógio. Está segurando a porta da cozinha.")),
            (_("Quando muda alguma coisa no celular, você se acostuma fácil?"), _("Devagar. Quando mudam um botão de lugar, eu reclamo uma semana."), _("Depois acostumo e reclamo se mudarem de volta.")),
        ],
        "co_dev": [
            (_("vc desenha bem?"), _("não. Fiz um pato pra explicar uma ideia e acharam que era um gráfico"), _("e o pior é que entenderam a ideia msm assim")),
            (_("vc gosta de trabalhar com a mão?"), _("gosto! Montei uma prateleira. Ela é torta, mas é torta igual dos dois lados"), _("lá não tem desfazer, né. Furou, furou 😅")),
        ],
        "co_qualidade": [
            (_("Você gosta de filme que deixa final em aberto?"), _("Gosto, se foi de propósito. Se acabou o dinheiro, dá para perceber."), _("Já saí do cinema e perguntei na bilheteria se faltava um rolo.")),
            (_("Você gosta de escolher presente?"), _("Gosto. Eu anoto o que a pessoa fala em março e entrego em dezembro."), _("Em geral ela não lembra que falou. É a melhor parte.")),
        ],
        "co_supervisora": [
            (_("Você gosta de sentar na janela?"), _("Gosto. Fico olhando a rua sem ter que resolver a rua."), _("Outro dia dois motoristas discutiram por uma vaga e eu nem levantei. Que delícia.")),
            (_("Você tem alguma receita de família?"), _("Tenho, mas está escrito \"farinha até dar o ponto\"."), _("O ponto de quem escreveu não é o meu. Já saiu bolo e já saiu tijolo.")),
        ],
        "co_solicitante": [
            (_("Você conhece as padarias do caminho?"), _("Todas! Eu marco pela broa. Tem uma em Magé que vale o desvio."), _("O endereço eu não sei. Sei que é depois da ponte, do lado de um cachorro caramelo.")),
            (_("Você gosta de viajar sem ser a trabalho?"), _("Gosto. Aí eu paro onde eu quiser e ninguém pergunta a que horas chego."), _("Da última vez parei em cinco lugares. Era uma viagem de quarenta minutos.")),
        ],
        "joice": [
            (_("vc ouve música enquanto desenha?"), _("ouço, e canto. Aí passam três músicas e a folha tá em branco 😅"), _("tem dia que eu quero mesmo é a música. Desenhar é desculpa pra sentar")),
            (_("vc gosta de receber opinião sem pedir?"), _("depende de quem e da hora. Se eu tô mostrando toda feliz, espera uns cinco minutos"), _("depois pode falar. Eu mesma pergunto \"tá estranho, né?\" antes de vc abrir a boca")),
        ],
    }
    for _cid, _conversas in _CHAT_PESSOAIS_RECORRENTES.items():
        for _i, (_pergunta, _resposta, _continuacao) in enumerate(_conversas, 1):
            CHAT_ROTEIROS[_cid].append(_chat_assunto("pessoal_" + str(_i), _pergunta,
                _resposta, _continuacao, _CHAT_APRESENTACOES[_cid][3]))

    _CHAT_PERGUNTAS_APRESENTACAO = {
        "developer_ai": _("o que vc desenha nesse caderno?"),
        "developer_requirements": _("Você gosta de conversar sem organizar tudo?"),
        "developer_coding": _("E dá pra trabalhar enquanto cozinha?"),
        "developer_management": _("E como você acha tempo pra você?"),
        "developer_quality": _("E quando a explicação não funciona?"),
        "developer_project": _("E qual banco você escolheria?"),
        "developer_security": _("E o que você faz pra relaxar na volta?"),
        "developer_test": _("Você consegue parar de medir o tempo?"),
        "doutora_1": _("Que histórias você gosta de ouvir fora do ambulatório?"),
        "doutora_2": _("Onde você gosta de descansar?"),
        "st_mentora": _("E dá pra conversar sem decidir nada?"),
        "st_techlead": _("E na caminhada dá pra esquecer o trabalho?"),
        "st_mobile": _("já vou me preparando pros trocadilhos?"),
        "st_qualidade": _("Que tipo de história você gosta?"),
        "st_ceo": _("Como era antes das apresentações?"),
        "st_estudante": _("como vc se organiza entre uma aula e outra?"),
        "co_mentora": _("Você trabalhou muito tempo no telefone?"),
        "co_legado": _("Por que justo essa caneca?"),
        "co_dev": _("e o que vc queria fazer no domingo?"),
        "co_qualidade": _("E se marcarem reunião na hora do café?"),
        "co_supervisora": _("O que você mais gosta na hora do almoço?"),
        "co_solicitante": _("Qual é uma parada boa?"),
        "joice": _("tudo bem se eu demorar pra responder?"),
        "npc_roommate": _("que assunto vc prefere?"),
        "saude_npc_recepcao": _("E se for pra marcar consulta?"),
        "saude_npc_ivo": _("Vai manter a reclamação se o time ganhar?"),
        "saude_npc_celia": _("Prefere texto ou áudio?"),
        "st_npc_joana": _("Vc gosta de frase curta?"),
        "st_npc_rayane": _("a tela já sofreu bastante?"),
        "st_npc_italo": _("e pra conversar com gente nova, é mais fácil por mensagem?"),
        "favor_helena": _("O que você gosta de ouvir fora da aula?"),
        "favor_nara": _("Você desenha em qualquer papel?"),
        "favor_sergio": _("Dá para contar a história sem vender a peça?"),
        "favor_malu": _("E o banco da academia?"),
        "favor_aline": _("E se você começar a falar de trabalho?"),
        "favor_bento": _("Ele costuma interromper a conversa?"),
        "favor_nina": _("Vc gosta que perguntem sua opinião?"),
        "favor_nair": _("Sua irmã já viu o rádio?"),
        "favor_lia": _("Você quer escolher o assunto hoje?"),
        "favor_guto": _("duas pessoas já fazem um encontro?"),
        "favor_celina": _("O que você gosta de saber de quem viu o filme?"),
        "favor_ademar": _("Pode ser sobre o que aconteceu hoje?"),
        "favor_dora": _("E quando você vai só pra ver a exposição?"),
        "favor_iara": _("Você guarda imagens sem fotografar?"),
        "copa_tomas": _("Você assiste sem olhar a classificação?"),
        "copa_danilo": _("se vc demorar, é porque faltou algum documento meu?"),
        "copa_renato": _("Você também narra as conversas?"),
    }
    for _cid, _texto in _CHAT_PERGUNTAS_APRESENTACAO.items():
        CHAT_ROTEIROS[_cid][0]["opcoes"][0]["texto"] = _texto

    _CHAT_PERGUNTAS_OPCIONAIS = {
        "npc_roommate": (_("e como vocês dividem a geladeira?"), _("e se vc não lembrar de um gasto?"), _("precisa planejar o caminho inteiro?")),
        "saude_npc_recepcao": (_("E por mensagem, como fica?"), _("Você sempre compra alguma coisa?"), _("E como você gosta de passar o intervalo?")),
        "saude_npc_ivo": (_("O senhor prefere escolher o assunto?"), _("E depois do jogo, ainda rende assunto?"), _("Às vezes o senhor só senta e fica olhando?")),
        "saude_npc_celia": (_("A senhora prefere que eu espere antes de ajudar?"), _("O que ajuda na hora de ler?"), _("Gosta de companhia para ler?")),
        "st_npc_joana": (_("Você prefere decidir quando testar?"), _("Vc costuma reler?"), _("E o clube de leitura ia ter camisa também?")),
        "st_npc_rayane": (_("dá pra combinar uma volta por aqui?"), _("vc consegue parar sem olhar pedidos?"), _("como teria de ser essa camisa?")),
        "st_npc_italo": (_("vc prefere placa ou companhia?"), _("e o que mais vc anota?"), _("e fora da Engenharia, o que mais vc curte?")),
        "favor_helena": (_("O que faz você parar num trabalho?"), _("E na galeria, também tem que dar nota?"), _("Você sempre abre o caderno?")),
        "favor_nara": (_("O que vc quer que apareça na placa?"), _("Precisa saber quem mora na casa?"), _("Você guarda todas as tentativas?")),
        "favor_sergio": (_("E as marcas do uso?"), _("Tem alguma peça que é só sua?"), _("Você também sai pra olhar vitrine?")),
        "favor_malu": (_("Dá para ir só conversar?"), _("E você senta pra descansar?"), _("Você gosta de ver o pessoal dançar?")),
        "favor_aline": (_("Podemos falar do seu caderno?"), _("Você consegue deixar os materiais em casa?"), _("E isso tem que virar oficina?")),
        "favor_bento": (_("E dá pra falar de você também?"), _("Com ele você anda mais devagar?"), _("Vc gosta de ficar quieto?")),
        "favor_nina": (_("O que você gosta na escolha do tecido?"), _("Conforto pesa tanto quanto a cor?"), _("Você comentaria o figurino do filme?")),
        "favor_nair": (_("Como fica se for empréstimo?"), _("A senhora acaba deixando o rádio escolher?"), _("Precisa ter uma grande história?")),
        "favor_lia": (_("Precisa marcar a próxima agora?"), _("E dá pra testar uma receita só pra você?"), _("Vc consegue esquecer as panelas?")),
        "favor_guto": (_("e ainda dá vontade de juntar todo mundo?"), _("que tipo de história vc prefere?"), _("vc consegue guardar o comentário para depois?")),
        "favor_celina": (_("E se você lembrar de outro final?"), _("E ouvir a reação dos outros, faz diferença?"), _("Consegue deixar o trabalho com a equipe?")),
        "favor_ademar": (_("Posso só fazer companhia?"), _("O senhor compara muito com a rua de antigamente?"), _("O senhor prefere alguma coisa leve?")),
        "favor_dora": (_("Você muda as obras de lugar depois de ouvir o pessoal?"), _("Dá para voltar só com uma história?"), _("Você tenta lembrar por que gostou da montagem?")),
        "favor_iara": (_("E se mostrar uma foto só?"), _("O que você gosta quando abre a janela?"), _("Você escolhe o que não vai mostrar?")),
        "copa_tomas": (_("E pra confirmar, como é que faz?"), _("Consegue assistir sem fiscalizar o jogo?"), _("A prancheta fica guardada?")),
        "copa_danilo": (_("e se eu só quiser bater papo?"), _("e qual versão vale no fim?"), _("é bom quando só depende de vc?")),
        "copa_renato": (_("E se for conversa nossa, você manda no grupo?"), _("Todo chute vira decisão de título?"), _("Você gosta do campo antes de começar?")),
    }
    for _cid, _perguntas in _CHAT_PERGUNTAS_OPCIONAIS.items():
        for _aid, _texto in zip(("retomada", "pessoal_1", "pessoal_2"), _perguntas):
            _assunto = next(a for a in CHAT_ROTEIROS[_cid] if a["id"] == _aid)
            _assunto["opcoes"][0]["texto"] = _texto
