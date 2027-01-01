# Roteiros do celular. A semana organiza o cotidiano; acontecimentos têm gates próprios.
init 6 python:
    CHAT_ROTEIROS = {}

    # "continuar" ouve o resto e segue na conversa; "encerrar" é um tchau: a pessoa responde e não
    # puxa outro assunto até o celular ser aberto de novo (chat_despediu, em logic/chat_roteiro.rpy).
    def _chat_assunto(aid, titulo, resposta, segue, continuacao, despedida, **gates):
        assunto = {"id": aid, "titulo": titulo, "pergunta": titulo, "resposta": resposta,
            "opcoes": [{"id": "continuar", "texto": segue, "resposta": continuacao},
                       {"id": "encerrar", "resposta": despedida}]}
        assunto.update(gates)
        return assunto

    # Na ordem da conversa: quem joga abre, a pessoa responde, quem joga segue, a pessoa completa; por último, o tchau dela.
    _CHAT_APRESENTACOES = {
        "developer_ai": (_("hj minha torrada queimou de um lado só. isso a sua IA resolve?"), _("resolve! Só preciso de umas dez mil torradas pra treinar 😅 Já abri o caderno aqui e desenhei a bichinha"), _("kkk eu quero ver esse desenho"), _("tem coisa bem mais impossível nesse caderno, vc ia rir. Nem é pro projeto, eu desenho pra me divertir"), _("vou fechar o caderno por hoje. Até!")),
        "developer_requirements": (_("Escrevi três perguntas pra te mandar e apaguei as três"), _("Manda uma de cada vez 🙂 E pode vir sem pergunta tb. Já organizo reunião no trabalho, pra tomar café com vc não preciso de pauta"), _("Bora tomar aquele café depois? Hoje eu queria só jogar conversa fora"), _("Adorei! É bom sair de uma conversa sem uma lista de coisas pra fazer"), _("Vou buscar um café. A gente se fala!")),
        "developer_coding": (_("Jantei miojo em pé, na frente da pia. Não me julga"), _("Não julgo. Minha janta tá no fogo agora, então se eu sumir é ela me chamando"), _("Vai lá! Ou vc consegue mexer o molho e digitar?"), _("Digitar dá. Já tentei revisar código e mexer o molho ao mesmo tempo. Queimou"), _("Vou cuidar do jantar. Até depois")),
        "developer_management": (_("Sonhei que eu chegava na daily de pijama"), _("E chegou na hora? Então está tudo certo. Por aqui não tem daily. Se eu estiver em reunião, respondo assim que acabar."), _("Cheguei na hora, pelo menos! E você, dorme com a agenda do lado?"), _("Do lado, não. Mas eu reservo uma hora do dia só pra mim. O difícil é ninguém marcar nada em cima."), _("Vou aproveitar minha pausa. Até!")),
        "developer_quality": (_("Tentei explicar seu trabalho pra um amigo e saiu “ela prova o bolo antes da festa”"), _("Vou roubar essa! E ele discordou? Gosto até quando alguém discorda. É aí que vêm as melhores perguntas"), _("Ele perguntou quem come o bolo que deu errado. Travei"), _("A gente mesmo, né 🙂 Quando vc travar, me avisa. Às vezes sou eu que complico o exemplo"), _("Amanhã a gente continua. Até!")),
        "developer_project": (_("Tem um banco de praça aqui virado pra um muro. Alguém desenhou isso e alguém aprovou"), _("E ninguém sentou para testar. Eu respondo dúvida de banco de dados também, mas dou mais palpite em banco de praça."), _("Me diz pelo menos que tem um banco decente por aí. Como é ele?"), _("Sombra e encosto. São dois requisitos. Você ia se espantar com quantos não entregam nenhum."), _("Vou dar uma volta. Até.")),
        "developer_security": (_("O ônibus veio tão cheio que eu só consegui descer dois pontos depois"), _("Conheço bem. No ônibus cheio eu fico quieto de tão cansado. Aí parece que estou calmo."), _("Me enganou direitinho. Jurava que você era calmo até no ponto"), _("Disfarço bem. Eu desço um pouco antes e vou andando um pedaço sem fone. Quando chego em casa, já melhorei."), _("Vou guardar o celular um pouco. Até mais.")),
        "developer_test": (_("Cronometrei o micro-ondas. Os 30 segundos dele são 34"), _("E se o errado for o seu celular? Mede de novo! Brincadeira. No escritório eu quero acabar tudo rápido, aqui não tem pressa"), _("Medi três vezes. O micro-ondas mente"), _("Sabia! Agora eu preciso testar o meu. Se eu sumir, é pq fui lá medir. Nem precisa abrir chamado"), _("Vou dar uma pausa. Até!")),
        "doutora_1": (_("Doutora, vi um casal dançando forró na praça hoje. Sem música nenhuma!"), _("Que bom que você me contou. Já passo o dia inteiro no ambulatório. Eles dançavam bem?"), _("Muito bem. Um contava o passo e o outro ria."), _("Gosto quando me contam uma coisa dessas, mesmo que seja aqui por perto. Vou passar mais devagar por essa praça."), _("Vou aproveitar o fim do dia. Até a próxima.")),
        "doutora_2": (_("Doutora, conseguiu terminar o café hoje?"), _("Metade! Me chamaram no meio da frase e no meio da xícara. Por aqui espero que dê pra terminar a frase, pelo menos. Só não vale fazer consulta, viu?"), _("Nada de consulta, prometo. Amanhã vai ser a xícara inteira."), _("Tomara! E num lugar bom de sentar e ver a rua. Hoje era só o que eu queria"), _("Vou largar o celular um pouco. Até!")),
        "st_mentora": (_("Tainá, sua garrafa ainda tá cheia? Nem te vi beber água hoje"), _("Ai, a água! Eu tenho café e tenho água, e só lembro do café. Pode falar, e sem montar um pitch 🙂"), _("Eu só vim te lembrar da água mesmo. Posso te cobrar depois?"), _("Pode cobrar! E eu tô precisando de conversa que não vira reunião. Já tem reunião demais por aqui"), _("Vou buscar água dessa vez. Até!")),
        "st_techlead": (_("Otávio, sua caneca está sozinha na mesa faz um tempão. Aconteceu alguma coisa?"), _("Nada. Deixo a caneca guardando o lugar e saio pra caminhar um pouco. Tem me feito bem."), _("Então caneca sozinha quer dizer que você fugiu"), _("Isso mesmo. E às vezes volto com a solução de um bug. Juro que não saí pra isso."), _("Vou caminhar um pouco. Até depois.")),
        "st_mobile": (_("meu celular travou abrindo a câmera. tem vaga pra ele naquele seu suporte de teste?"), _("kkk tem! Ele fica do lado do que trava se olhar torto. Tô no meio de um build aqui, mas ele que espere. E aí, voltou?"), _("voltou. era birra"), _("então tá na equipe 😅 E se ele travar de novo, me chama. Só não garanto que o conserto venha sem trocadilho ruim"), _("fechou! Vou sair um pouco da cadeira")),
        "st_qualidade": (_("Dei três estrelas pro pastel da esquina. Faltou recheio e sobrou simpatia"), _("Oxe, cadê a evidência? 😄 Eu já larguei as estrelas por hoje. Fechei a loja de apps e abri um livro"), _("A evidência eu comi. E o livro, leva quantas?"), _("Me recuso! Se eu avaliar livro por estrela, vc me para. Só digo que gosto do que acaba e me deixa com raiva, querendo saber o resto"), _("Vou ler mais umas páginas. Até!")),
        "st_ceo": (_("Tem um cara vendendo bala no ônibus com um discurso melhor que muito slide"), _("Meu, me conta como ele começou! Eu passo o dia tentando dizer tudo numa frase, e ele faz isso com o ônibus andando"), _("Pediu desculpa pelo incômodo e em dez segundos o ônibus inteiro tava rindo"), _("Tá vendo? É papo de gente. Eu já adorava isso nos corredores. Só não devia ter chamado de networking"), _("Vou dar um descanso pra voz. Até!")),
        "st_estudante": (_("o ônibus passou direto no ponto e eu fiquei lá, de mão levantada, dando tchau"), _("égua, isso é toda semana 😂 Eu corro da aula pro ponto e do ponto pra aula. Se eu sumir é pq entrei numa, tá?"), _("e vc dá conta desse horário como?"), _("nem sei 😅 Tem dia que minha mochila tá mais organizada que meu horário. E olha que tem papel de pão lá dentro"), _("minha aula vai começar. A gente se fala!")),
        "co_mentora": (_("Venho por meio desta desejar um bom café"), _("Recebido. Se tivesse número de protocolo, eu responderia em três dias úteis. Como é café, respondo agora."), _("Pior que eu só queria mesmo te dar um oi"), _("Assim eu gosto. Já passei muito tempo no telefone, o dia inteiro atendendo. Hoje eu quero tomar meu café sem ninguém pedir o número do chamado."), _("Vou fazer minha pausa. Até depois!")),
        "co_legado": (_("Jorge, quebrei a asa da minha caneca hoje. A sua está em segurança?"), _("Meus sentimentos. A minha está escorrendo na pia. Eu lavo e fico ali esperando secar para usar de novo."), _("Mas com tanta caneca no mundo, você espera logo essa secar?"), _("Espero. Não é peça de museu. É só a que encaixa bem na minha mão."), _("Vou lá pegar minha caneca. Até!")),
        "co_dev": (_("abri uma aba pra ver receita de bolo e terminei lendo sobre polvo"), _("kkk eu sou assim com documentação! Umas abas eu fecho, as outras eu salvo pra ler domingo. Finjo que vou ler, né"), _("domingo não é dia disso, pô"), _("não é mesmo! Tô tentando passar o domingo na rua, sem abrir PL/SQL. Tô quase conseguindo. Polvo pode"), _("vou dar uma volta. Até!")),
        "co_qualidade": (_("Tomei um café horrível no caminho. Se não está registrado, não aconteceu, né?"), _("Agora está registrado. Gravidade alta. Eu também estava escolhendo um café quando você chamou."), _("Aqui basta eu pegar um café bom que alguém chama pra reunião. Como você escapa dessa?"), _("Peço para esperar até eu terminar. Só não chame tudo de urgente, que aí eu tomo mais devagar."), _("Vou tomar meu café. Até.")),
        "co_supervisora": (_("Ontem só lembrei de almoçar às três. Também acontece com você?"), _("Olha, já aconteceu de eu só lembrar na hora de ir embora. Agora faço uma pausa e sento pra comer. E você, comeu?"), _("Comi! E você, conseguiu chegar até a sobremesa em paz da última vez?"), _("Dessa vez sim. Gosto de ouvir uma conversa inteira sem o telefone tocando no meio."), _("Vou terminar meu intervalo. Até depois.")),
        "co_solicitante": (_("Edson, tem sinal aí? Caiu a internet aqui e eu já ia ligar pra reclamar"), _("Aqui tem duas barrinhas! Viu como é? Depois falam que eu ligo demais. Se eu estiver dirigindo, só respondo quando parar, viu?"), _("Ainda bem que vc parou. Achou uma sombra aí pelo menos?"), _("Já achei uma! Gosto de sair um pouco do carro. A vista de hoje é um caminhão de melancia."), _("Vou guardar o telefone. Até a próxima parada.")),
        "joice": (_("vi uma moça com uma bolsa feita de guarda-chuva. quase fui atrás dela pra perguntar como fez"), _("mentira!! Era de que cor? Pera, eu tenho dois quebrados atrás da porta e agora vou ter que tentar 😅"), _("vermelha! a alça era o cabo do guarda-chuva. depois me conta se deu certo"), _("vou tentar com o azul primeiro! Se eu sumir é pq tô aqui brigando com as varetas 😅"), _("vou guardar as coisas aqui. a gente se fala")),
        "npc_roommate": (_("precisamos conversar. é sobre o que sumiu da cozinha"), _("pô, não manda isso e some! Já fui olhar se a geladeira quebrou 😂 Que foi?"), _("calma kkk sobrou pão ou eu compro na volta?"), _("sobrou uma ponta dura kkk traz dois da padaria do ponto? Se tiver aquele pão de queijo baratinho, traz também que eu faço o café"), _("vou ver se sobrou alguma coisa na cozinha. Fui!")),
        "saude_npc_recepcao": (_("Sônia, peguei a senha 87 no banco e acabaram de chamar a 12"), _("Faz assim: senta longe da porta e bebe uma água. Aqui eu respondo com calma. Não tem uma fila na minha frente e outra na tela."), _("Sentei. Ainda bem que com você não precisa de senha"), _("Para conversar, não precisa mesmo. Agenda de paciente é que a gente não resolve pelo meu celular pessoal, combinado?"), _("Vou aproveitar meu intervalo. Até.")),
        "saude_npc_ivo": (_("Seu Ivo, aqui é do pessoal do computador. Passei só para dar um oi. Como o senhor está?"), _("Estou bem, brigando com a televisão. Por aqui eu posso reclamar do meu time sem você ter que anotar nada."), _("Pode reclamar à vontade. Foi tão ruim assim?"), _("Foi. Mas, se meu time ganhar a próxima, eu volto aqui para corrigir a reclamação. Não apague a mensagem antiga."), _("Vou ver se meu time ajuda hoje. Até!")),
        "saude_npc_celia": (_("Dona Célia, aumentei a letra do meu celular por sua causa. Eu vivia apertando os olhos."), _("Viu só? Não era só comigo. Pode escrever uma coisa por vez, que eu respondo sem caçar o começo."), _("Uma coisa por vez, então. Como foi o dia da senhora?"), _("Foi bom, e ficou melhor com a prosa. Também gosto de áudio, mas hoje dá pra gente conversar por escrito."), _("Vou descansar os olhos. Até depois!")),
        "st_npc_joana": (_("Acabei de ouvir um áudio de seis minutos que cabia em “chego às oito”"), _("Seis? Nem ouvindo no dobro da velocidade eu aguento. Mensagem boa eu releio. Enrolação eu fecho"), _("Anotado. Vou ser breve"), _("Agradeço. Em Letras também tem gente que gosta de frase curta. Eu, por exemplo"), _("Vou voltar pro livro. Até!")),
        "st_npc_rayane": (_("subi uma ladeira a pé e cheguei sem ar. vc faz isso pedalando??"), _("faço, faço! Com mochila e tudo 😅 Só não faço digitando. Paro a bicicleta primeiro e aí respondo"), _("melhor mesmo. seu celular agradece"), _("ah, tá, tarde demais! A tela já tá trincada. Foi por isso que eu aprendi a só mexer quando paro"), _("vou guardar o telefone e seguir. Até!")),
        "st_npc_italo": (_("entrei na sala errada e só percebi quando o professor começou a falar de peixe"), _("achei que era só comigo! Tipo, eu ainda confundo prédio com nome de matéria. Pelo menos no celular eu já salvo os nomes"), _("o pior é que eu fiquei até o fim, com vergonha de levantar"), _("eu tb ia ficar 😅 Falando na hora eu esqueço até o que ia perguntar. Ainda bem que aqui dá tempo de pensar"), _("vou procurar minha sala. Até!")),
        "favor_helena": (_("Professora, entrei numa exposição só para fugir do sol e acabei ficando uma hora."), _("Uma hora já é visita. Pode contar, que eu prometo não dar nota. O que segurou você lá?"), _("Uma pintura pequena, quase escondida. E o ar-condicionado, confesso."), _("Os dois motivos valem. Gosto quando alguém me conta de uma mostra que foi ver por vontade própria, sem relatório pra entregar depois."), _("Vou sair da mesa um pouco. Até!")),
        "favor_nara": (_("Tinha um peixe com pernas desenhado no verso do meu recibo do mercado. Lembrei de vc"), _("Ele tem nome? 😅 Eu faço isso até conversando. Se aparecer um passarinho no canto do papel, é que eu tô te ouvindo, viu?"), _("Não vi nome. A moça do caixa pegou o recibo de volta"), _("Que dó! Eu tenho um monte de desenho no verso de lista. Ninguém encomendou nenhum, e eu gosto deles assim mesmo"), _("Vou voltar pro desenho. Até!")),
        "favor_sergio": (_("Sérgio, tem uma cadeira de três pernas largada na minha calçada. Quase levei pra casa"), _("Olha, três pernas ainda é muita cadeira. Só cuidado, que comigo começou assim. E se eu te oferecer um armário sem você pedir, pode me cortar."), _("Armário não cabe aqui kkk já apareceu coisa mais esquisita que essa cadeira?"), _("Foi uma gaveta que chegou sem o móvel. Tem peça que eu gosto mais de contar a história do que de vender."), _("Vou atender aqui. Até mais.")),
        "favor_malu": (_("Antônio, o elevador quebrou e eu subi cinco andares. Conta como treino?"), _("Conta. E sentar depois também conta. De vez em quando eu até sento naquele banco pra conversar, acredita?"), _("Acredito. Guarda um lugar aí pra mim"), _("Guardo. Se tiver mochila em cima, pode falar comigo. Eu tiro de lá."), _("Vou sentar um pouco. Até!")),
        "favor_aline": (_("Achei um pedaço de fita adesiva grudado na minha manga. Deve ser seu"), _("É meu, sim 😅 Gruda em todo mundo que passa perto de mim! Pode ficar. Hoje eu também tô precisando de um papo"), _("Então larga esse material e senta um pouco"), _("Larguei! Mas, se eu começar a contar tesouras, me lembra que já saí do Centro"), _("Vou guardar o barbante por hj. Até!")),
        "favor_bento": (_("Passou um caramelo igualzinho ao Pingo aqui na rua. Cheguei a chamar"), _("Ele olhou? Se olhou, é parente! O meu tá aqui, largado no sofá. Tem dia que ele nem quer sair. Aí eu saio e estranho andar sem ele do lado"), _("Olhou com cara de quem não me devia nada"), _("É da família, né? Se eu sumir no meio do papo, já sabe. O Pingo acordou e tá na hora de passear 🐾"), _("Vou ver se o Pingo deixou um cantinho no sofá. Falou!")),
        "favor_nina": (_("Comprei uma calça que só serve se eu ficar em pé"), _("Ai, eu conheço essa calça 😅 Hj eu quero é o contrário, uma roupa confortável pra sentar e ficar de papo com vc"), _("Deixa eu adivinhar: moletom velho"), _("Acertou, e ele é feio, tá? Pode perguntar o que eu acho de qualquer roupa. Só não vale transformar cada careta minha numa ficha"), _("Vou escolher um tecido pra mim. Até!")),
        "favor_nair": (_("Dona Nair, a tampa da minha panela ficou sem o puxador e eu prendi uma rolha no lugar. Está funcionando!"), _("Ah, me manda uma foto! Nasci em Feira de Santana e minha irmã ainda mora lá. A gente troca foto das coisas que conserta."), _("Então pode mandar a minha para ela também. E o rádio, ela já viu?"), _("Viu por chamada de vídeo e riu do chiado. Agora quer ver a feira toda 🙂"), _("Vou mexer no rádio. Até, meu bem.")),
        "favor_lia": (_("Lavei a louça inteira, sequei a mão e apareceu um garfo"), _("Sempre aparece! Ele fica escondido esperando a gente secar a mão. Hj eu saí da cozinha antes de todo mundo terminar de comer, então nem me conta"), _("Não conto mais nada. O garfo fica pra amanhã"), _("Isso. Até falo de comida com vc, mas hj o molho e o garfo são por conta de outra pessoa"), _("Vou aproveitar minha pausa. Até!")),
        "favor_guto": (_("fiz arroz pra seis sem querer. se eu te chamar, vem só vc?"), _("só eu, juro 😅 Até abri a lista de contatos aqui e fechei. Se for chamar mais alguém, pergunto antes"), _("dois tá ótimo. o arroz eu congelo"), _("fechou! Tô descobrindo que dá pra chamar alguém só pra conversar. Sem panela no meio"), _("vou ler um pouco. Até depois!")),
        "favor_celina": (_("Celina, dormi no fim de um filme e inventei o final na hora de contar."), _("Isso acontece mais do que se confessa. Hoje eu queria mesmo só conversar sobre um filme, sem ter que preparar a sessão. Que final você inventou?"), _("Os dois se encontravam na estação. Acho que no filme ninguém nem pega trem."), _("Fico com o seu. Gosto de saber de que cena a pessoa se lembra. Quase nunca é a que eu imaginei."), _("Vou guardar os cabos. Até!")),
        "favor_ademar": (_("Seu Ademar, tinha um homem no ponto contando a vida inteira para um desconhecido. Perdi dois ônibus ouvindo."), _("Fez muito bem. Conversa sem ensaio é a que eu prefiro, a gente nunca sabe onde vai dar. E ônibus passa outro."), _("Passou mesmo. E o senhor, viu alguma coisa boa na rua?"), _("Vi um menino levando uma gaiola vazia, aí perguntei do passarinho. Ele disse que estava devolvendo a gaiola. Também saí hoje, tenho mais coisa pra contar."), _("Vou dar uma volta por aqui. Até.")),
        "favor_dora": (_("Pendurei um quadro em casa com nível e régua. Ficou torto"), _("Às vezes a torta é a parede. Hoje estou de folga, então consigo olhar para uma sem calcular quantas obras cabem."), _("E consegue mesmo só olhar?"), _("Consigo. Gosto de ver o que penduraram ali e ficar um pouco, em silêncio. Deixe o seu torto por uma semana. A gente se acostuma."), _("Vou tomar um ar. Até.")),
        "favor_iara": (_("O sol bateu num copo d'água aqui e fez um arco-íris no meu teto"), _("Que lindo! Vc tirou foto? Se não tirou, tb vale. Às vezes eu reparo num risco de luz assim e deixo a câmera na bolsa"), _("Não deu tempo. Quando achei o celular, já tinha sumido"), _("Então guarda na cabeça. Tem foto minha que ficou só lá e tá bom assim"), _("Vou abrir a janela. Até!")),
        "copa_tomas": (_("Tem uma pelada aqui na rua com três bolas e nenhum juiz. Tá lindo"), _("Pô, que sonho! Ninguém pedindo horário. Hj eu tô assim, só quero assistir. Se eu voltar a organizar jogo, me dá um toque"), _("Pode deixar que eu te seguro. Aqui ninguém nem sabe quem tá ganhando"), _("Melhor ainda! Tem jogo que eu nem olho quem tá na frente na tabela. Quero ver é a jogada"), _("Vou ali pra sombra. Valeu!")),
        "copa_danilo": (_("pediram nome, CPF e assinatura pra me vender um lanche. foi vc que treinou a moça?"), _("que isso, pô! Nem eu peço tudo isso. Depois da rodada eu quero é distância daquela pilha de papel"), _("vai descansar. se faltar assinatura minha em algum lugar, vc me acha"), _("pode deixar, tá tudo certo! Se eu sumir é pq tô guardando os papéis. Se faltar alguma coisa, eu te aviso, blz?"), _("vou guardar o resto aqui. Falou!")),
        "copa_renato": (_("Um cara aqui na padaria narrou o próprio café. Renato, era você?"), _("Desta vez não, mas respeito. E fique sem medo, que essa conversa não vira aviso no grupo. É só pra você."), _("Ele comemorou quando o pão de queijo chegou"), _("E foi gol! Viu? Já comecei. Às vezes sai uma narração no meio do papo. Pode mandar eu calar a boca."), _("Vou largar o celular um pouco. Valeu!")),
    }
    for _cid, (_pergunta, _resposta, _segue, _continuacao, _tchau) in _CHAT_APRESENTACOES.items():
        CHAT_ROTEIROS[_cid] = [_chat_assunto("apresentacao", _pergunta, _resposta, _segue, _continuacao, _tchau)]

    # Retomadas não concluem favores nem garantem convites, sala ou adoção.
    _CHAT_OPCIONAIS = {
        "npc_roommate": [
            (_("de quem é esse pote na pia?"), _("meu! Achei um pote sem tampa e uma tampa sem pote. Não servem um no outro, já tentei"), _("e o queijo na geladeira, a gente divide como mesmo?"), _("era pra ser metade pra cada um, né? Mas eu guardo meio queijo e quando vou ver sobrou um terço 😂")),
            (_("vi a sua planilha aberta na sala. tem uma linha em vermelho gritando"), _("confia nela, pô! Ela é feia, mas não inventa nada"), _("a vermelha chama “sei lá”"), _("é dos gastos que eu não lembro. Esse mês o sei lá tá alto")),
            (_("contei as moedas aqui. dá um pastel e meio"), _("fechou! Com a grana curta é pastel e volta a pé. Se chover, só o pastel"), _("de novo pela mesma rua?"), _("na volta eu pego outra e finjo q é outro passeio")),
        ],
        "saude_npc_recepcao": [
            (_("Passei pelo balcão e a fila tava na porta. Nem te dei oi"), _("Fez bem! Quando tem gente esperando, eu às vezes fico quieta porque estou procurando uma ficha."), _("E se eu precisar falar com você numa hora dessas?"), _("Pergunta antes se dá. Por aqui eu respondo quando der. Só não mande nome de paciente, viu?")),
            (_("Você vai à feira no fim da tarde? Quase me deram um cacho de banana"), _("Vou, é a melhor hora! Passo lá antes de ir pra casa. Também é barulhento, mas ninguém me pede ficha."), _("E volta com a sacola cheia?"), _("Nem sempre. Às vezes é só uma fruta. Tem dia que eu só quero sair de trás do balcão.")),
            (_("Me disseram que hoje o balcão tava animado"), _("Animado, sei. Quando falam isso, pode saber que estou lá na correria. Mas eu gosto de conversar com o pessoal."), _("Então senta um pouco agora"), _("Já sentei. E com uma conversa sem pressa, que possa continuar amanhã, melhor ainda.")),
        ],
        "saude_npc_ivo": [
            (_("Seu Ivo, hoje me perguntaram três vezes se eu estava melhor da gripe. Já estava."), _("Eu sei como é. Um oi já está bom. Não precisa perguntar da minha saúde toda vez que me encontra."), _("Combinado. Então quem escolhe o assunto é o senhor."), _("Se eu quiser contar alguma coisa, conto. Se quiser falar do jogo, aí você se prepare.")),
            (_("Seu Ivo, soltaram foguete aqui perto. Foi o seu time?"), _("Não me pergunte isso. Eu começo dizendo que não vou mais assistir e já estou procurando a transmissão."), _("Então o senhor está assistindo."), _("Estou. E depois eu tenho assunto até quando era melhor ficar quieto. Hoje fico só na resenha.")),
            (_("Seu Ivo, vi um banco vazio na sombra e me lembrei do senhor."), _("Devia ter guardado o meu lugar. Gosto de um banco com gente passando. Depois de um tempo eu já reconheço quem sempre vai com pressa."), _("Hoje quem passou com pressa fui eu."), _("Da próxima vez sente um pouco. Tem dia que eu sento ali só pra ver a vida passar.")),
        ],
        "saude_npc_celia": [
            (_("Dona Célia, foram me ajudar no celular e já saíram apertando tudo por mim."), _("Ah, isso eu conheço. Não precisa fazer como se a gente fosse criança. Só deixa eu terminar de ler antes de trocar a tela."), _("Comigo a senhora pode ler até o fim."), _("Que bom. E perguntar onde eu parei ajuda mais do que segurar meu dedo e escolher por mim.")),
            (_("Dona Célia, a senhora também lê com o braço esticado?"), _("Leio! De mensagem eu gosto. Se o texto é comprido, apoio o celular e leio de mais longe."), _("Me mandaram um enorme, e no meio a tela pulou sozinha."), _("Isso me tira do sério. Eu me perco e começo tudo de novo. Bom é poder reler com calma.")),
            (_("Dona Célia, caiu a luz aqui e eu li um capítulo inteiro perto da janela."), _("Que beleza! Eu também sento perto da janela pra terminar a história que eu tô lendo. É o meu sossego."), _("Aí chegou uma amiga e quase me contou o final."), _("Ah, isso não! Companhia pra ler eu gosto. Agora, se a pessoa já leu, nada de me contar o final!")),
        ],
        "st_npc_joana": [
            (_("Hoje me apresentaram como “a pessoa do estágio”. Eu tenho nome, né"), _("Sei bem. Comigo começam com 'já que você usa leitor de tela'. Também sei falar de livro ruim"), _("Livro ruim eu topo. Sem teste nenhum no meio"), _("Então vou te contar de um romance que me fez torcer pelo fim já na página dez. Teste eu deixo pra outro dia, hoje tô de folga")),
            (_("Vc já precisou parar tudo por causa de um conto de três páginas?"), _("Já. Conto não dá tempo de enrolar. Um parágrafo muda a história toda"), _("Fui reler o começo e parecia outro"), _("É outro. Às vezes eu volto só pra ouvir a primeira frase. Depois que sei o final, ela até muda de sentido")),
            (_("Fui a um clube de leitura e só eu não gostei do livro. Deu um climão"), _("Nesse eu entrava. Só topo clube se puder discordar sem pedir desculpa. E se o arquivo chegar antes do encontro"), _("Tinha até camisa com o nome do clube"), _("Pra mim basta o livro. Se tiver que escolher camisa também, vou precisar de mais uma reunião")),
        ],
        "st_npc_rayane": [
            (_("passou um monte de bike na orla agora, todo mundo sem pressa nenhuma"), _("ai, que inveja! É o que eu quero: pedalar sem a mochila de entrega. Até a rua parece outra quando eu não tô com pressa"), _("bora um dia desses?"), _("pra marcar uma volta, só vendo como tá o dia. E as minhas pernas 😅")),
            (_("quanto tempo dura essa dor de pedalar? aluguei uma bike no domingo"), _("passa, tá? Eu pedalo por gosto tb. Mas tem diferença entre escolher uma volta e ter que fazer mais uma entrega"), _("e vc consegue não olhar os pedidos?"), _("consigo! Paro pra olhar a água e nem vejo se chegou pedido")),
            (_("ganhei mais uma camisa de evento. três tamanhos maior e com doze logos"), _("kkk passo a graduação inteira com camisa que não escolhi. Por isso a do clube é assunto seríssimo, tá? Nessa eu quero dar palpite"), _("bota um bolso"), _("boto! E tem que ser confortável. Eu quero poder usar sem passar meia hora explicando o app")),
        ],
        "st_npc_italo": [
            (_("me ensinaram um atalho hj e eu saí num estacionamento"), _("é isso! Eu pergunto onde fica uma sala e me ensinam três atalhos que só funcionam pra quem já sabe o caminho 😅"), _("faltou uma placa ali"), _("pois é. Prefiro uma placa boa a alguém dizendo 'é só seguir'. Mas aceito a companhia")),
            (_("achei uma lista de mercado no meio das anotações da aula, no meu caderno"), _("o meu é assim! Continua na mochila. Tem conta, mapa e uma lista de coisas que eu ainda não achei no mercado"), _("tudo na mesma folha?"), _("quase! Tipo, às vezes é só um número que eu não posso esquecer. Pra isso o caderno dá conta")),
            (_("fui ver um jogo com uns amigos e a gente mais conversou do que viu"), _("é assim que eu descanso da Engenharia! Procuro uma partida ou sento com meus primos. É bom pq dá pra conversar sem ter que acertar a resposta"), _("tinha uma camisa antiga lá que era linda"), _("ah, camisa de time eu olho sempre. Nessa matéria eu cheguei sabendo algumas coisas")),
        ],
        "favor_helena": [
            (_("📷 Olha esse desenho pela metade. De tudo que tá nessa parede, foi o que eu mais gostei"), _("Eu também paro nesses. Gosto de ver o que a pessoa tentou fazer, mesmo que não tenha ganhado prêmio nenhum."), _("Dava para ver onde mudaram de ideia"), _("É aí que eu demoro. Se houver um desenho que ficou pelo caminho, geralmente é nele que eu fico.")),
            (_("Achei um erro numa placa e passei o dia mostrando para todo mundo"), _("Conheço a mania. Quando me pego procurando defeito, paro e olho de novo."), _("Nem na galeria você descansa?"), _("Lá eu descanso. Na optativa eu preciso avaliar. Numa galeria posso simplesmente gostar e continuar andando.")),
            (_("Anotei uma ideia num guardanapo e levaram junto com a xícara"), _("Por isso eu saio com um caderninho. Senão acabo escrevendo até no guardanapo dos outros."), _("Vou comprar um para mim"), _("Compre. Às vezes o meu nem abre. Se a conversa está boa, o caderno fica na bolsa.")),
        ],
        "favor_nara": [
            (_("Uma amiga viu sua arara e perguntou se tinha mais"), _("Tem! Quero mostrar as histórias pequenas tb. Eu gosto da arara, mas tem tanta coisa além dela"), _("Ela nem sabia de quem era"), _("Viu só? Quero que a pessoa olhe a placa e saiba que a arara é minha. E que tem mais história ali. Só não sei ainda como escrever isso")),
            (_("Passei por uma casa com uma luz verde acesa e inventei a família inteira"), _("Por isso que eu desenho casa! Vejo uma janela acesa e já fico imaginando o que acontece lá dentro"), _("Quase toquei a campainha pra conferir"), _("Não faz isso! Se eu souber, perde a graça")),
            (_("Impressora faz isso de propósito? Engoliu metade da minha folha e ficou bonito"), _("Deve fazer! Guarda essa. Eu guardo algumas assim. Tem erro que me irrita na terça e me dá uma ideia na sexta"), _("Já tenho uma gaveta só disso"), _("Eu parei de guardar todas. Não dá. Falta espaço pro papel novo")),
        ],
        "favor_sergio": [
            (_("📷 Uma escada que virou estante. Ninguém tentou esconder nada"), _("É disso que eu mais gosto. Ver uma coisa ganhar outro uso sem fingir que acabou de sair da fábrica."), _("Tinha até respingo de tinta velha"), _("Eu mostro até os arranhões. Imagina a pessoa atravessar a cidade pra descobrir só aqui.")),
            (_("Trouxe trabalho para casa e ele passou a noite na cadeira, me olhando"), _("Às vezes eu levo até uma gaveta. Tô tentando levar menos."), _("Sua casa deve parecer a loja"), _("Quase. Tenho uma cadeira lá que ninguém pode comprar. Preciso de pelo menos um móvel que não seja anúncio.")),
            (_("Entrei em todas as lojas de uma rua de antiguidade e não comprei nada"), _("Procurar é a melhor parte. Nunca sei o que vou achar. Mas também gosto de descobrir como é que vou consertar a peça."), _("Achei que só cliente fizesse isso"), _("Eu faço! Tem tarde que eu fecho a loja só pra ir olhar a vitrine dos outros.")),
        ],
        "favor_malu": [
            (_("Passei agora na porta da academia. Pra entrar no grupo eu falo com quem lá dentro?"), _("Passa na recepção primeiro. Por aqui não vou te prometer vaga sem conferir."), _("E sentar no banco, pode?"), _("Pode vir só pra conversar. O banco foi comprado pra sentar. A turma das mochilas é que discorda.")),
            (_("Fui correr na orla e fiquei só olhando o mar"), _("Faço muito isso. Às vezes vou só pra ver, sem treino nenhum."), _("Nem amarrei o tênis"), _("Melhor ainda. Eu sento, descanso e fico ali vendo o movimento, sem contar repetição nenhuma.")),
            (_("Hoje só me perguntaram de trabalho. Ninguém quis saber do filme que eu vi"), _("Sei como é. Comigo toda conversa começa com 'qual série eu faço?'. E eu gosto de comida, de filme…"), _("E de dança? Tinha uma roda na praça agora"), _("Gosto. Principalmente quando o pessoal dança só porque gostou da música e eu não preciso dar palpite.")),
        ],
        "favor_aline": [
            (_("Fui contar da manhã de oficinas pra uma amiga e já aumentei duas coisas"), _("Ih, cuidado! Eu aprendi a anotar o que a gente fez e o que ficou no papel. Senão, daqui a pouco eu tô contando de uma oficina que nem aconteceu"), _("Me empresta esse caderno?"), _("Emprestar, não 😅 Se quiser rever o que a gente combinou, a gente olha lá no Centro")),
            (_("Entrei numa galeria vazia e fiquei num quadro só, sem pressa"), _("Ai, que delícia! Eu gosto de escolher uma coisa para olhar devagar. Sem calcular quantas pessoas cabem na sala"), _("Aposto que tem fita adesiva na sua bolsa agora"), _("Tem 😅 Hj eu queria sair sem ela. Vamos ver se consigo")),
            (_("Vi um caderno todo torto na papelaria e pensei em vc"), _("Era amarelo? Um caderno só meu ia ser amarelo, meio torto, com páginas que eu não precise reservar para ninguém"), _("Nem reparei na cor! Mas já sei, daqui a pouco vira oficina"), _("Esse não! Posso fazer uma capa só porque gostei da cor")),
        ],
        "favor_bento": [
            (_("Me apaixonei pela foto de um cachorro. Já tem até nome"), _("Ih, calma! Pode me chamar pra perguntar dele, sim. Mas só a foto não garante visita nem adoção, tá?"), _("Tá bom. E vc, como é que tá?"), _("Tô bem! Eu gosto quando perguntam de mim tb. Quase sempre é só do bicho")),
            (_("Um cachorro parou no meio da calçada e a rua inteira teve que dar a volta"), _("O Pingo faz isso! Ele para pra cheirar o mesmo cantinho como se tivesse novidade todo dia. Aí eu vou vendo o que mudou na calçada"), _("Vcs devem levar uma hora pra virar a esquina"), _("Quase. Mas eu acabo prestando mais atenção na rua. Até que é bom, sabe?")),
            (_("Fiquei uma hora olhando o mar sem falar com ninguém"), _("Eu tb vou, quando o Pingo fica em casa. Sento um pouco. Às vezes até esqueço que eu gosto de fazer isso"), _("Já vieram perguntar se eu tava triste"), _("Comigo é igual! O pessoal logo pergunta. Às vezes só quero ficar de boa")),
        ],
        "favor_nina": [
            (_("Nina, ainda bem que vc falou onde a roupa puxava"), _("Foi bom poder dizer o que eu senti e decidir a hora de tirar a peça, sem ficar esperando vocês terminarem de anotar"), _("Da próxima vez vc fica só com a parte boa"), _("Que é o tecido! Gosto de pegar, escolher com calma. Sem ter que servir de modelo")),
            (_("Tem jeito pra blusa que pinica? A minha é linda"), _("Às vezes não tem. Por isso eu quero sentir antes de decidir. Na foto eu escolho pela cor e depois descubro que a peça quer brigar com meu braço"), _("Mas a cor é tão bonita…"), _("Eu sei, tb gosto de cor forte! Só não gosto de passar o dia ajeitando a roupa. Quero esquecer dela um pouco")),
            (_("Vi um filme em que a moça corre a cidade toda de salto. Pensei em vc"), _("Me leva no próximo! Um café, uma volta e quem sabe um filme. Só não me pede pra levantar o braço três vezes"), _("Vc ia passar o filme todo olhando a costura"), _("Claro! Mas aí eu implico com a roupa porque eu quero")),
        ],
        "favor_nair": [
            (_("Dona Nair, fiquei olhando uma banca na rua e o moço perguntou se eu ia levar ou não."), _("Comigo não tem isso. Pode achar bonito e deixar aqui, viu? Não precisa levar nada."), _("Eu sei. A senhora até empresta."), _("Empresto, é só a gente combinar. E se veio só pra conversar, melhor ainda.")),
            (_("Dona Nair, liguei um rádio velho e ele só quis pegar uma estação de missa."), _("O meu também acertou uma que eu não pedi. Eu rodo o botão, ele dá a última palavra."), _("Deixei na missa mesmo. Estava bonita."), _("Fez bem. Tem tarde que eu também deixo. Dá pra conversar mesmo com aquele chiadinho.")),
            (_("📷 Dona Nair, olhe este copo. Trincou e eu não tive coragem de jogar fora."), _("Nem jogue. Eu tenho uma xícara lascada onde guardo os botões. Pra café já não serve, mas daqui não sai."), _("O meu nem tem história nenhuma."), _("Precisa nada, meu bem. Às vezes a gente gosta porque cabe direitinho na mão.")),
        ],
        "favor_lia": [
            (_("Me chamaram pra um almoço e disseram “traz qualquer coisa”"), _("Ai, não! Antes de chamar mais gente, tem que dizer o que cada um vai trazer. Nada de 'a gente vê'"), _("Vou levar gelo. E o nosso próximo?"), _("Agora não. Dá pra conversar sem eu te passar uma faca e pedir pra cortar alguma coisa")),
            (_("Vc já botou canela no feijão? Não sei o que me deu"), _("Nunca! Ficou bom? Às vezes eu tb experimento. Só não no dia em que me avisam de repente que vêm sete pessoas"), _("Ficou estranho. Comi sem contar pra ninguém"), _("Essa é a parte boa! Gosto de tentar uma receita para mim sem virar responsável pelo jantar de todo mundo")),
            (_("Jantei na casa de uma amiga e ela não me deixou nem levantar"), _("Que sonho! Adoro ir a um lugar onde nem sei onde fica a esponja"), _("Mas a pia tava cheia, me olhando"), _("Não olha pra ela! Se não tiver uma panela suja me esperando ali no canto, eu consigo caminhar, sentar num banco, conversar")),
        ],
        "favor_guto": [
            (_("mandei “quem anima?” no grupo e vieram onze pessoas. ninguém levou nada"), _("conheço essa 😅 Agora eu vou perguntar quem topa fazer o quê. Se eu só falo 'vem', depois fica todo mundo se olhando pra ver quem compra as coisas, quem cozinha, quem lava"), _("mas foi divertido"), _("aí é que tá! Eu adoro juntar gente. Só tenho que parar de contar com todo mundo antes de perguntar")),
            (_("levei um livro pra praça e li duas páginas em uma hora"), _("tamo junto! Levo um livro pra praça e leio devagar pq fico mais é olhando o movimento"), _("o meu é de conto, dá pra largar onde quiser"), _("é o que eu mais gosto! Conto que faz rir e no fim dá um incômodo, sabe? Aí fico querendo comentar com alguém")),
            (_("vc é de avisar o que vai acontecer no filme? vi um com um amigo assim"), _("sou 😅 Por isso prefiro um que eu ainda não vi. Se eu já sei tudo, fico com vontade de explicar pra vc antes da hora"), _("ele falava “olha agora, olha agora”"), _("prometo resistir à frase 'presta atenção nessa parte'. Se eu esquecer, vc me cutuca, blz?")),
        ],
        "favor_celina": [
            (_("Anunciaram um filme e começou outro. Todo mundo continuou sentado. Pode isso?"), _("Comigo, não. Antes de anunciar, eu vejo se a cópia que chegou é o mesmo corte que tenho na memória."), _("E se quem errar for a memória?"), _("O final que eu lembro pode nem estar na cópia que chegou. Já pensou anunciar o errado?")),
            (_("Revi um filme que eu amava e ri em lugares diferentes"), _("Por isso eu gosto de rever. Mas sentada em outra cadeira, sem ficar procurando onde passar o cabo."), _("Teve gente atrás de mim rindo na hora triste"), _("Às vezes escuto uma risada atrás e descubro uma cena que nem tinha achado engraçada.")),
            (_("Acenderam a luz antes de o filme acabar e a sala toda reclamou"), _("Eu ia levantar na hora! Em outro cinema, no começo ainda olho a luz, o som, a saída. Depois lembro que tem gente cuidando disso."), _("E aí você consegue ficar na cadeira?"), _("Na maioria das vezes, sim. Aí aproveito bem mais o filme.")),
        ],
        "favor_ademar": [
            (_("Seu Ademar, me puseram para falar na frente de todo mundo sem avisar. Gaguejei."), _("Isso não se faz. Se querem que eu fale, gosto de saber. E gosto de poder sentar só para ouvir também."), _("Da próxima vez eu me sento ao seu lado e a gente só escuta."), _("Fica combinado. Às vezes eu só quero sair de casa e ouvir a conversa.")),
            (_("Seu Ademar, podaram a árvore do meu ponto e agora bate sol em todo mundo."), _("Isso muda a rua. Hoje eu reparei num banco que agora pega sombra mais cedo. Mudei meu caminho por causa dele."), _("O senhor já deve ter visto essa rua mudar muito."), _("De vez em quando eu comparo com a de antigamente. Mas hoje a sombra já deu assunto.")),
            (_("Seu Ademar, ri tão alto no cinema que a fileira da frente se virou."), _("Que bom! Era filme que eu não conheço? De filme antigo eu já tenho bastante lembrança."), _("Era uma comédia nova. Fiquei até com vergonha."), _("Não fique. Gosto de comédia, e de rir sem precisar explicar o motivo para a fileira inteira.")),
        ],
        "favor_dora": [
            (_("Mudei meu varal de fotos três vezes. Na galeria, quem te ajuda a decidir onde vai cada uma?"), _("Eu escuto quem fez as obras e quem vai ver. Dá trabalho. Ainda mais quando metade das peças precisa ficar protegida."), _("E se alguém mudar de ideia com a foto já pendurada, você troca de lugar?"), _("Às vezes mudo. Por isso prefiro ouvir todo mundo antes de pendurar.")),
            (_("Fiquei dez minutos na feira com um prato lindo na mão e devolvi"), _("Faço isso. Às vezes vejo uma coisa bonita, penso bem e deixo lá."), _("A dona me contou de onde ele veio"), _("Então você levou a melhor parte. Já voltei de sacola vazia, só com uma história que me contaram na banca.")),
            (_("Fui a uma exposição com uma obra só em cada parede. Que descanso"), _("Que bom ser visita, não é? Quando a montagem é por conta dos outros, posso olhar uma obra o tempo que quiser."), _("Só não sei dizer por que eu gostei tanto"), _("Eu tento descobrir. Quando gosto do jeito que arrumaram a sala, quero saber o motivo. Às vezes esqueço no caminho.")),
        ],
        "favor_iara": [
            (_("Fui escolher uma foto só do meu domingo e lembrei das suas três"), _("É difícil, né? As três juntas são o dia mudando. Uma sozinha pode ser bonita, mas já conta outra coisa"), _("Mandei só a do fim da tarde"), _("Tb pode. Com as minhas, só quero decidir pra que vão mostrar aquela foto sozinha")),
            (_("Abri a janela pra ouvir a rua e entrou uma mariposa do tamanho da minha mão"), _("Que susto! Eu abro a minha pra ouvir a rua tb. Minha mãe até duvida, pq nas minhas fotos só aparecem as cortinas"), _("Agora ela mora aqui"), _("Deixa ela ouvir a rua! Eu gosto de ficar ouvindo o barulho um pouquinho antes de escolher pra onde olhar")),
            (_("Fui à praia e voltei sem nenhuma foto"), _("Que bom! Às vezes levo a câmera e nem tiro da bolsa. Aproveito o passeio do mesmo jeito"), _("Ninguém acreditou que eu fui"), _("Nem precisa. Tem foto que eu tiro e prefiro deixar no caderno, sem mostrar")),
        ],
        "copa_tomas": [
            (_("Falei pro pessoal que o campo tava garantido, já que eu ia te mandar mensagem"), _("Calma aí! Só mandar mensagem não reserva o campo nem confirma o time"), _("Eita. E como eu conserto isso?"), _("Tem que fazer o pedido, blz? O Danilo confere e eu confirmo se tem campo")),
            (_("Joguei dez minutos e tô andando igual caranguejo"), _("Sei como é! Eu jogo quando o joelho deixa e sobra tempo. Tem dia que já fico feliz só de ver a bola rolando"), _("Teve um lateral invertido que só vc ia ver"), _("Tô tentando não ver! Não quero passar o jogo todo de olho na regra até na folga")),
            (_("Tomei uma bolada até na sombra. Qual é o teu canto lá no Aterro?"), _("Eu fico num pedaço de sombra atrás do banco, de onde eu vejo o campo sem ficar no caminho de quem joga"), _("Me mostra um dia. Sem prancheta"), _("Guardadinha ela fica. Só levo água. Se eu aparecer de prancheta, arrumam serviço pra mim na hora")),
        ],
        "copa_danilo": [
            (_("deixei um pedido pela metade e agora o papel tá me olhando. posso terminar depois?"), _("se a gente combinou e eu anotei o que falta, blz. Só não vale achar que tá confirmado pq eu peguei o papel"), _("era da pilha aqui de casa kkk posso só reclamar um pouco?"), _("pô, claro! Pra bater papo comigo não tem fila, não")),
            (_("ouvi três versões do mesmo gol hj. em uma foi de bicicleta"), _("é a melhor parte, pô! Eu gosto é da resenha. Mal acaba o jogo e cada um já conta o gol de um jeito"), _("e eu acredito em qual?"), _("na resenha eu ouço todas. Pra botar na súmula, aí tem que ser o que rolou msm")),
            (_("arrumei uma gaveta hj. uma só. que sensação boa"), _("pô, é assim que eu descanso! Arrumo uma gaveta, leio um capítulo. Alguma coisa que eu consiga acabar sozinho"), _("e sem esperar resposta de ninguém"), _("bom demais, vc nem imagina. Não tenho que esperar mais três pessoas responderem pra poder ir dormir")),
        ],
        "copa_renato": [
            (_("Mandei um recado de uma linha e foi pro grupo errado"), _("Acontece! Quando é pra uma pessoa só, eu mando no privado. Só que, pra dizer onde é a entrada, eu escrevo três parágrafos."), _("E a nossa conversa, vai pro grupo?"), _("Só se você deixar. O grupo que fique curioso.")),
            (_("Vi uma pelada de criança e o goleiro narrava o próprio frango"), _("Esse tem futuro! Eu também narro. Mas bom mesmo é a resenha. Até um toquinho de lado vira uma história danada."), _("Pra ele era final de campeonato"), _("Eu entendo o menino. Mas tô tentando maneirar. Se todo chute for histórico, o que eu vou dizer na final?")),
            (_("Passei cedo por um campo vazio e fiquei um tempão olhando de fora"), _("Eu também paro! Das partidas só guardo as fotos que combinei com o pessoal. Mas curto tirar uma do campo vazio, antes do jogo."), _("Tava um silêncio bom"), _("Demais. Aquele silêncio antes da bola rolar… E ninguém sai na foto sem querer.")),
        ],
    }
    _CHAT_RETORNOS_FAVORES = {"favor_nara": ["portfolio","preparar"],"favor_sergio": ["catalogo","preparar"],"favor_malu": ["academia","preparar"],"favor_aline": ["voluntariado","retorno"],"favor_bento": ["animais","preparar"],"favor_nina": ["concurso_joice","preparar"],"favor_nair": ["feira","preparar"],"favor_lia": ["jantar","preparar"],"favor_guto": ["jantar","preparar"],"favor_celina": ["cineclube","preparar"],"favor_ademar": ["cineclube","preparar"],"favor_dora": ["varal_chuva","preparar"],"favor_iara": ["varal_chuva","preparar"]}
    for _cid, _conversas in _CHAT_OPCIONAIS.items():
        for _i, (_pergunta, _resposta, _segue, _continuacao) in enumerate(_conversas):
            _gates = {}
            if _i == 0 and _cid in _CHAT_RETORNOS_FAVORES:
                _gates = dict(zip(("favor", "etapa"), _CHAT_RETORNOS_FAVORES[_cid]))
            CHAT_ROTEIROS[_cid].append(_chat_assunto(("retomada" if _i == 0 else "pessoal_" + str(_i)),
                _pergunta, _resposta, _segue, _continuacao, _CHAT_APRESENTACOES[_cid][-1], **_gates))

    _assunto = _chat_assunto("robo_sala", _("Contei os pisos da minha cozinha hoje. Culpa do robô de vcs"),
        _("A Yasmin tb me fez contar! Quantos pisos tem entre a mesa e a estante, pra montar o jogo de novo"),
        _("E se vc esquecer o número?"),
        _("Tá no rolo da fita! Se eu perder a conta é só olhar por dentro"),
        _("Vou guardar a fita antes que ela resolva medir o Centro todo. Até!"), favor="robo", etapa="preparar")
    CHAT_ROTEIROS["favor_aline"].append(_assunto)

    _assunto = _chat_assunto("robo_largo", _("pisei num risco de giz no largo e saí andando em linha reta"),
        _("kkk é do robô! O pessoal risca o chão inteiro e o Pingo escolhe justo o meio pra deitar"),
        _("e ele sai quando vc pede?"),
        _("Eu chamo, ele levanta. Aí eu saio do lugar e adivinha onde o Pingo deita de novo 🐾"),
        _("Vou levar ele pra dar uma volta. Falou!"), favor="robo", etapa="retorno")
    CHAT_ROTEIROS["favor_bento"].append(_assunto)

    _CHAT_SEMANAS = {
        "developer_ai": [
            (_("agora fiquei com vontade de ver o resto do caderno. qual foi o app que deu mais errado?"), _("disputado, hein! Acho que um app que indica música que eu já gosto de ouvir. Funcionou até demais! Em uma semana parei de ouvir coisa nova"), _("uma semana ouvindo a mesma coisa?"), _("mas o desenho ficou bonito, vai. Guardei")),
            (_("o aleatório aqui tocou forró, metal e um sermão. nessa ordem"), _("melhor que a minha IA kkk Às vezes eu escolho a música só pelo nome da faixa. Já ouvi uns quarenta minutos de sapo assim"), _("quarenta?? e não trocou?"), _("era relaxante, vrdd. Até eu descobrir que tinha volume 2")),
            (_("vc almoça com o celular virado pra baixo. tá se escondendo de quem?"), _("de mim kkk Viro pra descansar. Fica assim até eu ter a primeira ideia"), _("e quando ela vem?"), _("aí eu anoto no guardanapo, limpo a boca nele e perco a ideia 😅")),
            (_("perguntei “por quê” quatro vezes hj e acho que cansei alguém"), _("é a parte que eu mais gosto de aprender! O começo, quando ainda dá pra perguntar \"tá, mas por quê?\""), _("na quarta já me olharam torto"), _("tem gente que cansa na terceira. Eu ainda tô no começo")),
            (_("achei uma folha com uma seta que dá a volta e chega nela mesma. é sua, né"), _("é minha, sim! Minhas setas fazem curva até eu notar que não sei pra onde ia"), _("de cabeça pra baixo fez mais sentido"), _("já apresentei um desenho de cabeça pra baixo, acredita? Entenderam igual")),
            (_("um senhor no ponto me deu uma aula de pombo. dez minutos. adorei"), _("adoro gente assim! O difícil é ouvir até o fim sem já pensar nos dados 😅"), _("dados de pombo?"), _("pior, de pão. Outro dia o moço da padaria foi me explicar fermento. Fiquei meia hora lá e esqueci o pão kkk")),
            (_("se te dessem uma tarde sem prazo nenhum, vc ia saber o que fazer? eu não"), _("eu ia começar um projeto às duas e precisar que alguém me tirasse de casa às seis"), _("pode deixar que eu bato na porta"), _("olha que eu aceito, hein! Bate forte, que eu vou tá de fone")),
            (_("nenhuma ideia sua de madrugada essa semana. vc tá bem?"), _("tô dormindo, juro! Agora eu anoto a ideia e não faço na mesma noite"), _("quero ver o tamanho dessa lista"), _("dormi e deixei nove ideias pra depois. Dois recordes na mesma semana 💡")),
        ],
        "developer_requirements": [
            (_("Ensaiei uma pergunta no ônibus e na hora ela saiu pela metade"), _("Eu era assim no começo! Morria de medo de perguntar. Levava a pergunta tão pronta que nem ouvia a resposta"), _("E como passou?"), _("Um dia esqueci a folha em casa. Foi a melhor entrevista do mês")),
            (_("Vc tb fica com pena de estrear caderno? Comprei um ontem e não abri"), _("Fico! Gosto de caderno novo até a primeira página. Aí eu fico com dó de escrever"), _("Então vai ficar em branco pra sempre"), _("Nada disso! Agora eu já faço um rabisco feio logo de cara. Resolve")),
            (_("Me perdi no meio de uma história hoje e fui concordando com tudo"), _("Ih, perigoso 🙂 Eu peço pra pessoa voltar. Já tentei disfarçar e acabei perguntando sobre outra história"), _("E responderam a outra?"), _("Ela respondeu, coitada. Ficamos as duas perdidas")),
            (_("Tem uma xícara na copa, cheia e fria. Só pode ser sua"), _("É minha 🙂 O café tem hora marcada, mas ele esfria me esperando"), _("Dessa vez ainda dá pra salvar?"), _("Hj esquentei a mesma xícara três vezes. Na quarta eu desisti dela")),
            (_("Como é que se passa uma folga sem pensar no que falta fazer?"), _("Se descobrir, me conta! Na última eu fiz uma lista com tudo que eu ia fazer pra relaxar"), _("E relaxou?"), _("Cumpri dois itens. O terceiro era \"não fazer lista\"")),
            (_("Falei “não entendi” na frente de todo mundo. Deu um silêncio…"), _("Esse silêncio é o pessoal respirando 🙂 Conversa boa tem alguém que diz isso logo no começo"), _("Respirando? Achei que era raiva"), _("Quase sempre tinha mais gente sem entender tb. Eu, inclusive")),
            (_("Fiz uma pergunta hoje e no meio percebi que eu só queria ouvir “sim”"), _("Dessas eu me arrependo até hoje. As que eu fiz já sabendo a resposta que queria"), _("Dá pra perceber de fora?"), _("A pessoa percebe, vc acredita? Responde com aquela educação e muda de assunto")),
            (_("E a receita daquele café, alguém já te contou? Na copa ninguém abre a boca"), _("Eu tb ainda não descobri. Se alguém contar pra vc, me passa 🙂"), _("Passo, mas aí a gente toma junto"), _("Fechado! E nesse dia ninguém pode terminar com \"então ficamos assim\"")),
        ],
        "developer_coding": [
            (_("Fui repetir um macarrão que deu certo e saiu outra coisa"), _("Comigo é de propósito. Na primeira vez eu sigo a receita. Na segunda eu já troco três coisas e digo que é a mesma"), _("E alguém acredita?"), _("Ninguém. O molho sai outro e eu falo que era a ideia")),
            (_("Tem alguém mastigando gelo do meu lado. Me dá forças"), _("Gosto de silêncio, mas silêncio de sala cheia me incomoda por isso. Dá pra ouvir alguém mastigando"), _("Já fiz cara feia. Nada"), _("Cara feia não resolve. Eu aviso que vou sumir uma hora e saio. Funciona melhor")),
            (_("Me pediram “só uma mudancinha” hoje e eu lembrei da sua cara"), _("\"É só uma alteração pequena?\" Me mostra primeiro. Pequena pra quem?"), _("Era só trocar uma palavra, vai"), _("Teve uma que era trocar uma palavra. Levei dois dias")),
            (_("Vc xinga o computador tb ou é só aqui?"), _("Xingo. Mas, quando eu começo a xingar uma linha que não fez nada, eu sei que é hora de parar"), _("E ela te perdoa?"), _("No outro dia ela continua igual, e eu acho o erro em outra")),
            (_("Almocei na frente do teclado de novo. Tem arroz na letra G"), _("Larga isso. Eu tô tentando voltar a almoçar longe da mesa"), _("E tá conseguindo?"), _("Ontem consegui. Descobri que tem uma árvore ali fora. Dizem que é antiga")),
            (_("Fui ensinar minha tia a mandar foto, por telefone. Foi uma hora"), _("Por telefone é covardia. Eu prefiro mostrar. Explicando eu pulo etapa sem perceber"), _("Ela travou no “aperta ali”"), _("Outro dia alguém travou no meu passo dois. O passo dois só existia na minha cabeça")),
            (_("Criei uma pasta chamada “projeto novo”, me animei e fechei o notebook"), _("Já tá no meu nível. Tenho pasta que é só o nome do projeto e mais nada"), _("Então me empresta um nome"), _("Só se vc fizer o resto. Os nomes são bons, viu. Dava pra viver disso")),
            (_("Falta tão pouco pra entrega que eu só penso em dormir"), _("Eu só penso em chegar em casa a tempo de fazer janta sem pressa"), _("E se eu travar depois que isso acabar?"), _("Aí, blz, pergunta. Eu não vou sumir")),
        ],
        "developer_management": [
            (_("Perdi uma reunião porque eu estava em outra reunião"), _("Já fiz pior. Reservei uma hora para organizar a agenda e marquei outra reunião em cima."), _("E em qual das duas você foi?"), _("Fui à reunião. A agenda continua como estava.")),
            (_("Almocei em oito minutos. Acho que era frango"), _("Se foi em oito, frango é boa escolha. Eu decido pelo tempo que tenho para ficar sentado."), _("Tem prato proibido?"), _("Peixe. Um dia pedi com vinte minutos no relógio. Não recomendo. Tinha espinha.")),
            (_("Me chamaram para uma festa “a partir das duas”. E vai até quando? Ninguém sabe"), _("Esse convite me tira o sono. Eu gosto do que diz a hora de acabar."), _("Você vai embora de festa com alarme?"), _("Com alarme, não. Mas passo a festa calculando. Já me pediram para deixar o relógio na porta.")),
            (_("Desmarquei um cinema hoje e estou com a consciência pesada"), _("Avisou cedo? Quando aviso cedo, eu mudo o plano sem culpa."), _("Umas duas horas antes"), _("Serve. Uma vez deixei para avisar no dia. Três pessoas já estavam no ônibus. Eu lembro até hoje.")),
            (_("Já reparou que a melhor conversa do dia é sempre esperando o café?"), _("Já. E essas não cabem no calendário. Tentei marcar quinze minutos de conversa de corredor e ninguém apareceu."), _("Nem você?"), _("Nem eu, pra falar a verdade.")),
            (_("Minha semana no calendário está tão colorida que parece bandeira"), _("Conheço essa fase. Antes eu só trocava as cores. Agora eu vejo o que dá para tirar."), _("Mas ficou tão bonito"), _("O meu ficava lindo. E continuava não cabendo.")),
            (_("Vão me levar para uma trilha e não me disseram nem a hora de acordar"), _("Que inveja. Em passeio eu prefiro assim, ir sem ter que organizar nada."), _("Você? Sem perguntar nada?"), _("Eu só levo a água. Quase não pergunto a que horas voltamos. Quase.")),
            (_("Sua sexta depois da entrega também está vazia? A minha está. Olhei duas vezes"), _("Vai estar. Não conte para ninguém, mas eu quero uma sexta inteira sem nada depois das cinco."), _("E se aparecer um convite?"), _("Se alguém marcar alguma coisa nela, eu finjo que não vi o convite.")),
        ],
        "developer_quality": [
            (_("Me ensinaram um jogo ontem, eu disse “entendi” e perdi em três minutos"), _("Somos iguais, né? Só ouvindo, eu digo \"entendi\" e descubro em casa que não"), _("E como você aprende, então?"), _("Preciso tentar fazer e errar uma vez. Aí fica")),
            (_("Tenho uma dúvida, mas ela é meio boba. O portão lá de casa abriu sozinho"), _("Gosto dessas! Já veio com o caso junto. \"Aconteceu isso, por quê?\""), _("Até agora ninguém sabe"), _("Pode ser um caso bobo. Os bobos costumam ser os que derrubam a gente, né")),
            (_("Você consegue sair de livraria sem nada na mão? Entrei só pelo ar-condicionado"), _("Sem nada, não. E ainda demoro! Vou escolher um e leio a contracapa de seis"), _("E leva os seis?"), _("No fim levo o primeiro. Os outros cinco eu conheço bem de costas")),
            (_("Fui andar na Lagoa com uma turma. Paramos onze vezes pra foto"), _("Ah, não. Eu até prefiro companhia, mas pra andar mesmo, sem parar a cada esquina para fazer foto"), _("Nem um coco no caminho?"), _("Coco eu tomo andando. Se for para parar, que seja por pastel")),
            (_("Me perguntaram uma coisa hoje e eu chutei com muita segurança"), _("Eu já fiz isso e me dei mal. Agora digo \"não sei, vou ver\". E tenho que ir ver, senão perguntam de novo"), _("E quando você esquece de ir ver?"), _("Já ficaram três dias me cobrando uma resposta. Com razão")),
            (_("Fui explicar juros com uma pizza e a pessoa só ficou com fome"), _("Quando o exemplo não ajuda, eu troco. Já insisti num de elevador com quem tinha medo de elevador"), _("Ai, coitada da pessoa"), _("Ela não ouviu nada do que eu disse depois do segundo andar")),
            (_("Achei um caderno meu da escola. Eu perguntava cada coisa…"), _("Não joga fora! Eu guardo algumas perguntas minhas, do começo. São de dar vergonha 🙂"), _("E vc relê isso de propósito?"), _("Quando perco a paciência com alguém, releio duas. Passa na hora")),
            (_("Prometi pra mim que hoje eu não te faço nenhuma pergunta"), _("Ah, não! É disso que eu vou sentir falta. É só eu guardar o caderno que vem uma boa"), _("Tá, só uma: tem café?"), _("Tem! E tem dia em que a gente só toma café. Vou sentir falta disso tb")),
        ],
        "developer_project": [
            (_("Sentei num banco de praça e levantei com a calça verde. Tinta fresca"), _("Faltou o aviso. Eu só recomendo o que tem encosto e fica na sombra. Seco, de preferência."), _("Existe algum assim por aqui?"), _("Conheço um que tem os dois. Está sempre ocupado pelo mesmo senhor.")),
            (_("Fiz um furo na parede e estou sem coragem de fazer o segundo"), _("Entendo. Eu levo mais tempo escolhendo a parede do que montando a estante."), _("E depois de montada ela vai logo para o lugar?"), _("Montei uma em uma hora. Ela ficou no corredor por dois meses.")),
            (_("Você ficou calado a conversa inteira e no fim falou uma frase só. Era a certa"), _("Dei sorte. Penso devagar e a conversa anda."), _("E quando a conversa não espera?"), _("Quando a minha resposta fica pronta, já estão pedindo a conta.")),
            (_("Andei no Aterro ao meio-dia. Não faça isso"), _("Não faria. Para mim, passeio bom tem onde sentar. O resto eu negocio."), _("Tinha sombra do outro lado e eu só vi na volta"), _("Já mudei um caminho inteiro por causa de uma sombra. Valeu a pena.")),
            (_("Anotei o caminho num guardanapo e ajudou mais do que o mapa do celular"), _("Não me espanta. Na tela, até o que eu não sei parece decidido."), _("O meu tinha um borrão bem na hora de virar"), _("É a vantagem do papel. Dá para ver onde a mão tremeu.")),
            (_("Passei a vida falando mal de jiló. Hoje repeti o prato"), _("Acontece. Eu demoro, mas também mudo de opinião."), _("Agora estou sem moral em casa"), _("Uma vez mudei no meio de uma frase. Tive de terminar discordando de mim.")),
            (_("📷 Olha o caminho que fizeram na grama, bem do lado da calçada"), _("É o que eu olho primeiro num lugar novo. A placa manda para um lado e a grama gasta vai para o outro."), _("E você vai por onde?"), _("Pela grama. Depois eu procuro um banco.")),
            (_("Sonhei com caixinha e seta. Acho que eu preciso de folga"), _("Eu também. Na minha vou dar uma volta sem desenhar nada."), _("Só andar?"), _("E sentar. Você já imaginava.")),
        ],
        "developer_security": [
            (_("Esqueci o fone e vim ouvindo a rua inteira"), _("Eu gosto disso. Na volta tiro o fone um ponto antes de casa, só para ouvir."), _("Hoje teve um galo. No meio da cidade"), _("Na minha rua não tem galo. Tem um cachorro que late sempre no mesmo portão.")),
            (_("Uma hora na fila da lotérica. Já sei o palpite de todo mundo"), _("Eu levo um livro. Quando a fila anda, perco a linha e leio a mesma página de novo."), _("Assim você nunca termina"), _("Já terminei um capítulo no banco e não lembro como acabou.")),
            (_("Você ficou cinco minutos digitando para mandar “está bem”?"), _("Fiquei. Escrevo, apago e escrevo de novo."), _("O que tinha nas outras versões?"), _("Nada grave. Quando chega \"está bem\", foram quatro tentativas.")),
            (_("Meu livro caiu no ônibus e voltou pra mim de mão em mão"), _("Que bom que voltou. Eu escolho o meu pelo tamanho do bolso. Livro que fica em casa não me ajuda no ônibus."), _("Agora ele conhece mais gente do que eu"), _("Tenho um que já fez mais viagens do que eu.")),
            (_("Desliguei o celular por duas horas e voltei com três parentes preocupados"), _("Faltou avisar antes. Comigo, sem aviso, alguém acaba ligando para o escritório."), _("Já ligaram mesmo?"), _("Já ligaram. Eu estava no cinema.")),
            (_("Me perguntaram quanto eu ganho. Na fila do pão"), _("Eu diria \"isso eu não quero contar\". Confio em quem ouve isso e não insiste."), _("Eu ri e mudei de assunto"), _("Também resolve. Eu mesmo digo a frase bastante. Você já deve ter reparado.")),
            (_("Viu como o céu ficou laranja ontem no fim da tarde?"), _("Vi. É a minha hora preferida. Os ônibus enchem e as lojas fecham."), _("Quando olhei de novo já tinha passado"), _("Dura uns vinte minutos. Se eu saio no horário, pego inteiro.")),
            (_("Hoje eu ia mexer num arquivo e ouvi a sua voz na minha cabeça"), _("Você já pergunta antes de mexer nas coisas. É mais raro do que parece."), _("Ela disse “tem cópia disso?”"), _("Então era a minha mesmo. E, se quiser conversar sem ser de trabalho, eu também sei. Só preciso de um minuto para começar.")),
        ],
        "developer_test": [
            (_("Falei que era a última partida faz três partidas"), _("Eu falo que é só por diversão. Aí eu perco e quero outra"), _("E quando vc ganha?"), _("Quero outra tb. Acho que o problema é o jogo ser bom")),
            (_("Botei a água pra ferver, peguei o celular e esqueci por que eu tava na cozinha"), _("Sou eu! Pego o celular pra esperar e esqueço o que eu tava esperando"), _("A panela quase secou"), _("Já perdi o ônibus olhando a que horas o ônibus passava 👀")),
            (_("Foram me ensinar truco e começaram pelo blefe"), _("Eu faria pior. Começo pela exceção da exceção. Ninguém aguenta"), _("Aí eu saí blefando sem saber o que eu tinha na mão"), _("Tá certo! Agora eu deixo jogar errado uma rodada. Aí a pessoa pergunta sozinha")),
            (_("📷 Meu arroz. Ele saiu da panela no formato da panela"), _("Te entendo. Ainda tô aprendendo a cozinhar. A receita diz sete minutos e o fogão discorda"), _("A minha dizia quinze. Mentira"), _("E se o fogão estiver certo? Já testei com dois cronômetros. Queimou nos dois")),
            (_("Tem como viciar um dado? Perdi cinco partidas seguidas aqui"), _("Levanta e bebe água! Eu faço isso, senão começo a achar que o dado é viciado"), _("E se for mesmo?"), _("Uma vez joguei o dado cem vezes pra conferir. Era só azar mesmo")),
            (_("Falei tanto hoje que enjoei da minha voz"), _("Depois de um dia desses, até lavar a louça em silêncio é bom"), _("Então hoje não te chamo pra nada"), _("Hoje não. Mas amanhã já quero alguém reclamando da minha jogada")),
            (_("Fizeram uma pergunta hoje e a sala inteira olhou pra vc"), _("Eu vi! Cansa um pouco. Todo mundo me olha e eu saio correndo sem saber pra onde"), _("Mas vc responde rápido"), _("Outro dia respondi antes da pergunta acabar. Acertei, mas era outra pergunta")),
            (_("Quer saber quantos dias faltam? Eu contei"), _("Não conta! O último vai ser devagar, prometo. Sem cronômetro"), _("Duvido muito"), _("Quer dizer, eu olhei a hora agora. Mas foi sem querer")),
        ],
        "doutora_1": [
            (_("Hoje consegui tomar um café sem ninguém me chamar. Cinco minutos inteiros."), _("Já é muito. Eu prefiro uma pausa curta que aconteça. O passeio longo eu planejo desde o ano passado."), _("E a de hoje, aconteceu?"), _("Aconteceu. Foram doze minutos e um café sentada. Contei como férias.")),
            (_("O banco perto do meu ponto muda de dono o dia todo. De manhã é um senhor, de tarde são dois estudantes."), _("Gosto muito de observar os bancos. De manhã alguém espera, ao meio-dia alguém almoça, de noite alguém namora."), _("E o banco lá, sem reclamar."), _("O mesmo banco. Deve ter mais história do que o meu consultório.")),
            (_("Estou há uma semana na mesma página do mesmo livro."), _("Por isso eu leio contos. Cabem entre o jantar e o sono."), _("O meu é um romance enorme."), _("Romance eu durmo na página nove. Faz um mês que estou na página nove.")),
            (_("Cheguei em casa ontem respondendo todo mundo como se ainda fosse reunião."), _("Também demoro a desligar. Chego em casa ainda falando alto, como no corredor."), _("E em casa aguentam?"), _("Em casa já sabem: primeiro o banho, depois as notícias.")),
            (_("A moça da feira me fez provar três mangas antes de vender uma."), _("Ela está certa. Eu pergunto de onde veio a fruta e fico ouvindo."), _("Soube até da briga de família por causa da mangueira."), _("Fui comprar limão e saí com a história de um sítio inteiro. Esqueci o limão.")),
            (_("Doutora, já sabe onde vai passar as férias? Por aqui só se fala nisso."), _("Ainda não. Eu marco os dias. O lugar eu decido quando chega perto."), _("E dá certo assim?"), _("No ano passado fiquei em casa e dormi. Foi a melhor viagem.")),
            (_("Uma amiga me pediu um conselho e eu falei por meia hora. Acho que ela só queria reclamar."), _("Acontece muito. Eu pergunto se a pessoa quer conselho ou companhia. Quase sempre é companhia."), _("Da próxima vez eu pergunto antes."), _("O difícil é não receitar nada.")),
            (_("Doutora, chamaram a senhora bem no meio daquela história do corredor. Fiquei sem saber o fim."), _("No corredor é sempre assim. É só a conversa ficar boa que alguém me chama."), _("Passei o dia imaginando como terminava."), _("Então me conte o que imaginou. Se ficou melhor do que a verdade, eu adoto.")),
        ],
        "doutora_2": [
            (_("Achei um café com uma cadeira tão boa que quase perdi a hora."), _("Quero o endereço! Já tomei um café ótimo quase de pé"), _("O café é fraco, confesso."), _("Não faz mal. Tem um balcão perto de casa onde vou há anos. O café é ruim, mas ninguém me apressa")),
            (_("Cochilei no meio da série e acordei com todo mundo de luto."), _("Comigo é sempre assim. Durmo no segundo episódio e acordo no quinto"), _("Até agora não sei quem morreu."), _("Peça para alguém contar. Eu faço isso, e costuma ficar melhor do que a série")),
            (_("Fui procurar a chave na mochila e achei uma banana de ontem."), _("Na minha bolsa também tem sempre uma fruta. Uma fruta e um livro. A fruta eu como"), _("E o livro?"), _("O livro já conhece a cidade toda. Só não foi aberto ainda")),
            (_("Doutora, a chuva de ontem também pegou a senhora? Foram cinco minutos, bem na hora em que eu saí."), _("Pegou! Da janela eu gosto de ouvir. Debaixo dela, com sapato novo, nem tanto"), _("E o sapato, sobreviveu?"), _("Voltei descalça da esquina. O porteiro não comentou, e eu agradeci")),
            (_("Fui andando e conversando com uma amiga e a gente passou três quadras do lugar."), _("Eu também prefiro começar andando. Quando a história fica boa, eu preciso sentar"), _("A culpa foi de uma vitrine no caminho."), _("Então não me chame com pressa. Eu paro em vitrine até de ferragem")),
            (_("Doutora, e se um dia eu discordar da senhora? Fico sem jeito só de pensar."), _("Me conte o que você viu e eu não vi"), _("Mesmo que seja na frente de todo mundo?"), _("Mesmo assim. Um paciente fez isso comigo na terça, com toda a calma. Ele tinha razão, sabe?")),
            (_("Abri um pote de palmito de primeira. Estou comemorando até agora."), _("Faz muito bem! Estou aprendendo a comemorar as pequenas. Ontem foi ter saído no horário"), _("Essa merecia festa."), _("Comprei um pão doce e comi no caminho. Ninguém soube. Agora você sabe 🙂")),
            (_("Doutora, achei um banco livre na sombra. Quer que eu mande o endereço?"), _("Quero! Eu só achei uns poucos até hoje. Já fiz uma lista"), _("Esse tem até encosto."), _("Então entra na lista. Quando a gente se sentar nele, quero ouvir você reclamar de outra coisa que não seja prazo")),
        ],
        "joice": [
            (_("vi uma manga tão bufante no metrô que ela ocupava dois lugares"), _("quero!! Eu passo horas desenhando uma manga que ninguém vai usar"), _("essa usaram, hein"), _("fiz uma hj que não passa nem em porta 😅")),
            (_("por que azul de internet nunca é azul? chegou uma camisa roxa aqui"), _("nunca é!! Eu erro quase sempre 😅 Comprei um verde que chegou cinza"), _("e devolveu?"), _("fiquei com ele. Mas agora eu abro o pacote perto da janela, já esperando o pior")),
            (_("pinguei molho num papel importante. vou dizer que é carimbo"), _("kkk eu queria uma mesa que eu não precisasse limpar pra jantar"), _("vc come em cima dos desenhos, né"), _("hj eu comi com o prato em cima do molde. O molde sobreviveu")),
            (_("minha lista dessa semana é a da semana passada. não mudei nem a letra"), _("kkk igual! Ponho cinco coisas na segunda e na sexta ainda tem quatro"), _("uma já foi, tá ótimo"), _("foi nada, essa eu passei pra semana que vem 😅 a única que eu fiz nem tava na lista, acredita?")),
            (_("chuva e mesa perto da janela. hj vc deve ter desenhado muito"), _("vou te falar, rende menos do que parece 😅 Fico olhando a janela"), _("e a folha?"), _("continua lá, em branco e sequinha")),
            (_("achei um trabalho meu antigo e quis me esconder"), _("guarda! As minhas versões feias eu guardo tb, numa pasta sem nome"), _("pra que, meu deus"), _("de vez em quando abro pra rir. Uma delas tinha três bolsos no msm lugar")),
            (_("📷 loja de cortina no meu caminho. lembrei de vc"), _("não me conta onde fica 😅 Passeio sem trabalho, pra mim, era andar e não tirar foto da cortina dos outros"), _("eu te puxo pelo braço"), _("vai precisar. Eu paro na frente da vitrine e esqueço que tem gente comigo")),
            (_("achei o par de uma meia que eu já tinha desistido. tô em festa"), _("tem que comemorar!! Eu terminei uma coisa e não comecei outra no mesmo dia"), _("aí sim kkk isso merece um lanche pra comemorar"), _("um lanche já é festa pra mim, vrdd. A gente combina o dia")),
        ],
    }

    _CHAT_SEMANAS.update({
        "st_mentora": [
            (_("Sobrevivi a uma reunião sem café. Quero uma medalha"), _("Merece! Eu até consigo, mas saio de pior humor 🙂"), _("Metade da sala tava bocejando"), _("Hj teve uma que era só gente com sede. Levei água e acabou em dez minutos")),
            (_("Baixei um app que me manda beber água. Já tô com raiva dele"), _("Tive um desses! Silenciei no segundo dia"), _("Logo vc, que faz app?"), _("Pois é! Eu trabalho com isso e a garrafa em cima da mesa funciona melhor")),
            (_("Passei do meu ponto respondendo mensagem de trabalho"), _("Ai, não! Eu vou um pedaço a pé, sem áudio de reunião no ouvido"), _("E desliga mesmo?"), _("Se alguém me manda um meme ruim no caminho, pronto, já cheguei em casa")),
            (_("Como é que se escolhe abacaxi? Trouxe um lindo e tá azedo que só"), _("Nem me pergunta! Na feira eu vou comprar banana e volto sabendo da vida de três pessoas"), _("E nenhuma das três te ensinou?"), _("Outro dia me ensinaram a escolher abacaxi. Levei um azedo do mesmo jeito")),
            (_("Chamei duas amigas pra praia e quando vi tinha dividido quem levava o quê"), _("Ih, conheço! Eu sei que me empolguei quando começo a distribuir tarefa pra quem só veio almoçar comigo"), _("Uma já desistiu"), _("Já fiz planilha de passeio, com responsável e tudo. Ninguém foi")),
            (_("Demorei duas horas pra responder uma amiga e ela perguntou se eu tava bem"), _("Tô aprendendo a fazer isso! Ontem deixei o celular na outra sala e fui lá olhar três vezes"), _("Três é quase nenhuma, vai"), _("Agora eu aviso que volto depois do almoço. Aí ninguém acha que eu sumi")),
            (_("Quer conhecer um café onde ninguém leva computador? Juro que existe"), _("Quero! Tudo o que eu queria numa tarde livre era sentar num café, sem notebook"), _("Duvido que vc aguente"), _("Se eu começar a montar pauta no guardanapo, vc tira a caneta da minha mão 🙂")),
            (_("Tô fazendo a lista do que eu quero levar daqui. Já botei a cadeira boa"), _("Bota isso aqui tb, ué. Conversar sem ter nada pra resolver"), _("Isso é o primeiro item"), _("E o meu é tomar um café ainda quente um dia. Faz tempo que não acontece")),
        ],
        "st_techlead": [
            (_("Mandei imprimir uma página e saíram catorze"), _("Ainda está no lucro. Meu primeiro programa mandou imprimir duzentas páginas, todas em branco."), _("E o que fizeram com tanto papel?"), _("Virou rascunho do setor por um ano. Ninguém ficou bravo. Faltava rascunho.")),
            (_("Passei meia hora mexendo no ventilador e era a tomada"), _("Já desmontei um liquidificador por causa disso. Inteiro. Só estava fora da tomada."), _("E voltou a funcionar?"), _("Montei de volta e funcionou. Sobrou um parafuso, que eu guardo até hoje.")),
            (_("Você ficou um tempão na janela com a caneca. Passou alguma coisa boa?"), _("Passou ônibus. Às vezes eu levo a caneca até lá e fico vendo."), _("Seu café já devia estar gelado"), _("Estava. Quando volto, sempre esfriou. Tomo frio mesmo.")),
            (_("Como alguém programa ouvindo música? Eu só decorei a letra"), _("Eu não consigo. Se a letra é boa, eu paro pra escutar e lá se vai a concentração."), _("Então você trabalha sem nada?"), _("No silêncio. Música eu deixo pra quando estou cozinhando.")),
            (_("Você ainda paga conta no caixa? Fui hoje e me olharam como se eu tivesse vindo de charrete"), _("Paguei assim por anos, com fila e tudo. Mudo um hábito, mas demoro."), _("E o que te convenceu?"), _("Um dia a moça do caixa me ensinou a usar o aplicativo. Fiquei com vergonha, mas ganhei a tarde.")),
            (_("Acordei de madrugada com uma ideia ótima. De manhã não lembrava de nada"), _("Eu anoto. Uma linha no papel da geladeira."), _("E de manhã dá para entender?"), _("Metade não faz sentido. Semana passada estava escrito só \"o outro lado\". Continuo sem saber.")),
            (_("Errei a rua hoje e achei uma loja que só vende botão"), _("Esse é o meu passeio. O caminho da feira, virando uma rua antes."), _("E você já achou alguma coisa boa assim?"), _("Da última vez achei um sapateiro. Voltei com o sapato consertado e sem a fruta.")),
            (_("Contei quantas vezes ouvi “urgente” hoje. Parei no nove"), _("Depois da entrega quero passar uma semana sem ouvir essa palavra."), _("Vai fugir da gente?"), _("Só uns dias. Depois eu volto. Gosto desse pessoal, só não conta pra eles.")),
        ],
        "st_mobile": [
            (_("ainda tô com raiva do seu trocadilho de hj"), _("e olha que esse prestava! Tem dia que não presta. Aí é que eu conto mesmo kkk"), _("tá, manda o pior logo"), _("o que o app falou pro usuário? Não me toca assim que eu travo")),
            (_("que horas vc foi dormir ontem? eu apaguei com o controle na mão"), _("kkk sei lá, eu dormi na tela de carregamento, pô"), _("e o seu time?"), _("acordei e o pessoal já tinha perdido sem mim. Disseram que eu ajudei mais assim kkk")),
            (_("minha bateria morre às duas da tarde. tô querendo trocar de celular"), _("cabe no bolso e a bateria dura até vc chegar em casa? Pronto, escolhe esse"), _("e o seu, tá inteiro ainda?"), _("o meu tá com a tela trincada. Eu, que trabalho com isso, andando por aí assim 😅")),
            (_("o que dá pra fazer com um ovo e meia cebola?"), _("ovo mexido, pô! Esse é o cardápio aqui, vc pode repetir"), _("e quem lava a panela?"), _("eu lavo, pô! Isso ninguém divulga")),
            (_("tô de fone há uma hora e só percebi agora que a música acabou"), _("kkk direto! Eu boto um lo-fi, ele acaba e eu passo uma hora ouvindo o ventilador"), _("até que é um som bom"), _("fone sem música tb serve. Ninguém te chama kkk")),
            (_("comecei um livro, um curso e uma dieta essa semana. já larguei os três"), _("entendo, pô. Tenho uns cinco joguinhos começados, todos com a tela inicial linda"), _("dá pra jogar algum?"), _("jogo mesmo não tem nenhum. Só o botão de começar 😅")),
            (_("sábado eu não quero nem saber que horas são"), _("isso! Acordar tarde e jogar com hora pra parar. A hora de parar eu nunca acerto"), _("aposto que tem salgadinho nessa história"), _("tem, e é de colher, pra não sujar o controle. Pode rir, funciona")),
            (_("quem vai me mandar trocadilho ruim depois do estágio?"), _("eu, pô! Vou mandar trocadilho até vc trocar de número"), _("já vou pedir o número novo"), _("aí eu descubro o novo kkk")),
        ],
        "st_qualidade": [
            (_("Vc ri sozinha lendo as avaliações, sabia?"), _("Tem umas ótimas! Mas é só no trabalho. Em casa a loja fica fechada"), _("Nem uma olhadinha antes de dormir?"), _("Nem uma, senão eu quero responder todo mundo. Tem gente que escreve um capítulo inteiro 😄")),
            (_("Passei do ponto lendo hoje. Voltei quatro quadras a pé"), _("Então o livro é bom! O que me prende é sempre esse que me faz perder o ponto de descer"), _("Já fez isso tb?"), _("Já aconteceu duas vezes com o mesmo livro. Terminei sentada na calçada")),
            (_("Fui buscar um café e voltei meia hora depois. Sem o café"), _("Tá certíssimo isso! Eu gosto é da pausa. O café é desculpa pra levantar"), _("Tinha gente boa na copa"), _("Se alguém puxa conversa na copa, eu nem lembro dele. Fica lá esfriando")),
            (_("Fui a uma exposição e fiquei mais tempo vendo um casal discutir o quadro"), _("Eu faço isso! Olho as pessoas olhando 👀 Tem gente que lê a plaquinha inteira e nem vê o quadro"), _("Eles discutiam a plaquinha"), _("Eu faço o contrário. Depois volto pra ler e descubro que entendi tudo errado")),
            (_("Teimei a semana toda que a padaria fechava às oito. Fecha às nove"), _("Fala logo! Eu digo na hora: oxe, eu tava errada"), _("Já falei. Riram da minha cara"), _("Quando eu dava aula, os alunos adoravam. Teve um que anotou a data")),
            (_("Li um livro tão ruim que fui até o fim só de raiva"), _("Me conta o final, então! Ruim e com suspense já é demais 😄"), _("Era tudo um sonho"), _("Ai, que castigo! Tenho um aqui que detestei e não dei pra ninguém. Fico com pena de passar adiante")),
            (_("📷 Banca de livro usado bem no meu caminho. Perigo"), _("Perigo mesmo! Entro pra olhar e saio de sacola"), _("Abri um e tinha dedicatória"), _("É a melhor parte! Tem uma de 1987 que eu queria muito saber se deu certo")),
            (_("Com quantos livros a pilha cai? A minha caiu de madrugada e eu achei que era ladrão"), _("A minha ainda tá de pé, mas só cresce! Comprei três nessas semanas e não abri nenhum"), _("E vai ler quando?"), _("Agora eu leio, vc vai ver. Já separei até o marcador")),
        ],
        "st_ceo": [
            (_("Levei dez minutos pra contar que perdi o ônibus"), _("Eu conto em uma frase, quer ver? Hoje eu perdi o ônibus. Fim"), _("Até achei que vinha um gráfico de quantas pessoas perdem o ônibus"), _("Meu, eu quase fui pesquisar. Aí lembrei que era só pra contar a história")),
            (_("Fim do mês. Meu almoço hoje foi biscoito"), _("Meu, na faculdade eu contava os dias da bolsa no calendário da cozinha"), _("E comia o quê?"), _("Na última semana era macarrão. Na outra tb, mas sem queijo")),
            (_("Esqueci o celular na mesa e almocei sem ele. Sobrevivi"), _("Que coragem! Eu, sem celular, aguento uns quatro minutos"), _("Não dá nem pra salada"), _("Ontem cheguei a dez. Ninguém aplaudiu, mas eu contei pra todo mundo")),
            (_("Fui contar uma ideia pra uma amiga e no fim eu já tava escolhendo a sede"), _("Sou eu, direto! Começo no app e, quando vejo, já tô abrindo filial"), _("E quem te traz de volta?"), _("Aí alguém pergunta quem vai fazer. Três palavras, meu. Acaba comigo")),
            (_("Vc tb fica vendo a vida dos outros no celular até uma da manhã?"), _("Fico, meu. Mas é o app dos outros. Tem noite que bate o medo de ficar pra trás"), _("E como vc para?"), _("Eu fecho e vou dormir. Senão no dia seguinte eu chego pedindo dez coisas pro pessoal")),
            (_("Fui contar do estágio pra minha mãe e quando vi eu já tinha salvado a empresa"), _("Boa! Quando eu conto como comecei, cada vez sai mais bonito. Já tem até pôr do sol"), _("E como foi de verdade?"), _("Foi num dia comum e ninguém sabia se ia dar certo. Eu principalmente")),
            (_("Domingo eu não explico meu trabalho pra ninguém. Decidi"), _("Tô contigo. Churrasco em Campinas, de chinelo, sem falar da empresa"), _("Alguém sempre pergunta"), _("Vão perguntar, eu sei. Mas aí eu respondo com a boca cheia")),
            (_("Vc tava falando sozinho no corredor hoje. Com as mãos"), _("Era o pitch, meu! Faz uma semana que eu apresento até pro travesseiro"), _("E ele investiu?"), _("Não, mas tb não faz pergunta difícil. Vou sentir falta")),
        ],
        "st_estudante": [
            (_("minha bolsa tá pesando uns quatro quilos e eu não uso nada que tem dentro"), _("a minha mochila tb! Cheia de coisa que eu não uso. Tem um caderno do semestre passado passeando comigo"), _("tira ele daí, ué"), _("se eu tirar, é no dia seguinte que vou precisar. Já sei como funciona 😅")),
            (_("vi o tamanho da fila do almoço e fui embora"), _("bandejão sem fila eu só vi uma vez na vida 😂"), _("e tava bom nesse dia, pelo menos?"), _("tinha farofa! Aí, égua, eu sento e nem falo com ninguém por dez minutos")),
            (_("marquei de estudar com uma amiga e a gente viu três vídeos de receita"), _("lá na república é assim. A gente senta na cozinha e cada uma estuda uma coisa"), _("e funciona?"), _("por um tempo. Aí alguém faz pipoca e pronto, acabou o estudo 😂")),
            (_("quem foi que botou aquele banco no sol de meio-dia? levantei no susto"), _("égua, meio-dia vc cozinha ali! Tem que ir umas cinco da tarde, pq o banco já tá na sombra"), _("vou colar um aviso nele"), _("cola, sério 😅 Cinco horas é a melhor hora do campus e quase ninguém sabe")),
            (_("juntei um dinheirinho e o chuveiro queimou no mesmo dia"), _("é sempre assim! Eu guardo um pouquinho e, toda vez que eu junto alguma coisa, quebra outra 😅"), _("elas conversam entre si, só pode"), _("esse mês foi a sandália. O mês nem acabou, então tô de olho no ventilador")),
            (_("a vizinha me deu um bolo pra provar e já veio com “ficou bom, né?”"), _("aí nem é pergunta 😂 Eu gosto quando perguntam e ficam quietos pra ouvir"), _("falei que tava ótimo. tava cru"), _("com app eu faço isso. Quando já vem com \"ficou ótimo, né?\", eu falo da cor do botão e vou embora 😂")),
            (_("quanto pode custar uma água? me chamaram pra um lugar sem falar o preço"), _("égua, depende do lugar! Meu passeio é sorvete e uma volta. Já saio de casa sabendo o preço do sorvete"), _("falaram “a gente vê lá”"), _("é esse que é o caro! Aí vc vê, e vê cada preço 😅")),
            (_("o estágio tá acabando e eu espero que vc continue avisando quando o app te der raiva"), _("eu quero continuar reclamando com vcs e vendo que adianta. Nunca tinha acontecido"), _("pode mandar, que eu anoto"), _("sem anotar 😂 Quero almoçar junto sem ninguém olhar onde eu toquei")),
        ],
        "co_mentora": [
            (_("Liguei para o banco, a moça espirrou, eu disse saúde e a gente acabou conversando"), _("Sinto falta disso. Das pessoas, sim. Do telefone tocando com a boca cheia, não."), _("Acho que ela estava no meio do lanche"), _("Até hoje eu mastigo depressa. Ninguém mais liga, e eu continuo.")),
            (_("De quem são os papéis que ninguém nunca busca? Sobraram três na minha mesa"), _("Mistério. Metade da minha mesa está em ordem. A outra metade tem três papéis que ninguém quer assumir."), _("Deixei quietos, vai que fazem falta"), _("Um dos meus está lá desde agosto. Já virou descanso de copo.")),
            (_("O motorista me contou uma história ótima e depois pediu desculpa por falar demais"), _("Dessas eu gosto. As que vêm com o detalhe que a pessoa pede desculpa por contar."), _("O detalhe era um papagaio"), _("Está vendo? Na central também era assim. O melhor vinha no fim, e o resto eu já tinha lido no chamado.")),
            (_("Saí sem tomar café e passei o dia procurando uma coisa que eu não tinha perdido"), _("Faz falta. Primeiro eu tomo o meu e fico um pouco na janela. Só depois é que vou cuidar do resto."), _("E se alguém chama bem nessa hora?"), _("Aí eu passo o dia com a sensação de que esqueci alguma coisa. Igual a você hoje.")),
            (_("Perdi metade da voz de tanto telefone"), _("Descanse. Depois de um dia inteiro falando, eu ando quinze minutos calada."), _("Será que eu consigo ir com você sem abrir a boca?"), _("Consegue. Se quiser vir, venha. Só não estranhe se eu fizer o caminho inteiro sem dizer nada.")),
            (_("Combinaram de “cada um levar alguma coisa”. Tem cinco farofas"), _("Por isso eu prefiro combinar. Já organizaram um improviso para mim e quem lavou a louça fui eu."), _("Nunca mais improvisou?"), _("Sozinha eu improviso muito bem.")),
            (_("Preenchi um formulário hoje que pedia o número do fax"), _("Não me surpreende. Outro dia me perguntaram para que servia um dos nossos e eu não soube responder."), _("E servia para quê?"), _("Fui descobrir. Não servia para nada desde 2016.")),
            (_("Aviso desde já que eu vou continuar mandando mensagem"), _("Mande, sim! E eu quero um café sem ninguém escrevendo ata."), _("Nem você?"), _("Eu prometo não anotar nada. Vai ser difícil.")),
        ],
        "co_legado": [
            (_("Colei a asa da minha caneca. Ficou torta e eu gostei mais"), _("Agora ela é sua mesmo. Da minha o pessoal comenta a data, mas eu gosto é do jeito que ela encaixa na mão."), _("Já quiseram me dar uma nova"), _("Já me deram três novas. Uso para guardar caneta.")),
            (_("Por que a gente guarda pilha que não funciona? Achei nove"), _("Pelo mesmo motivo que eu guardo cabo. Tem uma gaveta que não abre mais, de tão cheia."), _("E quando você precisa de um?"), _("Outro dia precisei de um cabo. Estava lá, com certeza. Comprei outro.")),
            (_("Como terminava aquele causo? O elevador chegou bem no fim"), _("Está vendo? Por isso eu peço que me avisem quando o elevador chegar. Pelo final eu não começo."), _("Vou descer com você da próxima vez"), _("Desça. Uma vez contei um causo inteiro para o porteiro. Ele estava de fone.")),
            (_("Sábado o telefone tocou às sete da manhã. Era engano"), _("Que crime. Sábado bom é aquele em que o telefone não toca."), _("E isso já aconteceu?"), _("Teve um em 2014. Ainda lembro do pastel.")),
            (_("Entrei numa padaria nova e fui parar na cozinha"), _("Lugar novo é assim. Eu demoro a me acostumar. Primeiro descubro onde fica o café, depois as pessoas."), _("O café eu achei. O caixa, não"), _("No andar novo levei uma semana para achar o banheiro certo. O errado era mais perto.")),
            (_("Mudei a lixeira de lugar e joguei uma casca de banana no chão"), _("Normal. Mudei o interruptor da cozinha de lugar e meu braço ainda procura o antigo."), _("Mas faz quanto tempo isso?"), _("Faz dois anos. O braço é teimoso, puxou a mim.")),
            (_("Aposto um café que você não passa um dia sem falar de 2008"), _("Apostado. O jantar de hoje. Estou entre sopa e nada. Viu?"), _("Sopa. E o café, quem paga?"), _("Café? Vou fingir que o sinal caiu.")),
            (_("Se fizerem uma placa para você um dia, o que vai escrito nela?"), _("Nada. Quando eu me aposentar, sem placa e sem discurso. Um pão de queijo resolve."), _("Um só?"), _("Dois. E pode continuar perguntando. Eu tenho causo até a aposentadoria e uns dois para depois.")),
        ],
        "co_dev": [
            (_("abri tanta aba que o navegador desistiu de mim"), _("kkk aqui são quarenta e uma 😅 Ontem fechei uma e abri mais três pra ver se fiz certo"), _("e vc acha alguma coisa aí?"), _("o navegador já nem mostra o nome, só um risquinho kkk")),
            (_("tocou um lo-fi na farmácia e me deu vontade de abrir o notebook"), _("é maldição, pô! É tocar a primeira nota que minha mão já procura o teclado"), _("e tem cura?"), _("tô tentando ouvir samba. Com samba eu não programo nem se quiser")),
            (_("é normal passar a noite instalando um programa e não usar ele nem uma vez?"), _("normal, pô! Eu adoro ferramenta nova, até essa parte. Aí eu passo a noite brigando com a versão"), _("abriu e já pediu pra atualizar"), _("quando funciona já tem outra mais nova. Pô")),
            (_("saí sem nada na mão hj e voltei duas vezes achando que esqueci alguma coisa"), _("eu quando saio sem o notebook! Volto da esquina pra conferir"), _("e tinha esquecido?"), _("nada! era só a leveza da mochila mesmo 😅")),
            (_("sujei cinco panelas pra fazer um arroz"), _("cinco?? Aqui é o que der em uma. Macarrão, arroz, macarrão com arroz"), _("os dois juntos?"), _("juntos. Esse eu não recomendo pra vc. Mas foi uma panela só, né")),
            (_("defendi um filme por dez minutos e no meio lembrei que eu nem gostei dele"), _("kkk eu mudo de opinião e continuo defendendo a ideia velha mais uns dois minutos, por educação"), _("e ninguém percebe?"), _("o Jorge já percebeu. Ele olha pro relógio e espera kkk")),
            (_("me mandaram um desenho de um cavalo. achei que era um sofá"), _("kkk eu entendo quem fez! Do jeito que eu desenho hj, meu cachorro parece uma mesa"), _("olhei de novo e o sofá tinha rabo"), _("mostrei pra umas pessoas e me perguntaram de que madeira era, pô")),
            (_("domingo depois da entrega eu vou virar uma planta"), _("eu tb! Até botei na agenda que domingo, das nove às seis, eu não vou fazer nada"), _("vc marcou hora pra não fazer nada"), _("tá, eu ouvi o que eu falei. Vou apagar o horário 😅")),
        ],
        "co_qualidade": [
            (_("Tomei outro café horrível. Já são dois incidentes"), _("Em conversa eu aceito. Se fosse chamado, você teria de anexar evidência."), _("Eu guardei o copo"), _("Guarde longe. Ninguém merece receber aquela evidência.")),
            (_("Fui ao mercado sem lista e voltei com dois detergentes e nenhuma comida"), _("Lista eu só faço de mercado, por isso mesmo. Sem ela eu volto com quatro mostardas."), _("Quatro? E o que você faz com tanta?"), _("Ainda tenho três em casa. Uma foi antes da lista.")),
            (_("Passei quarenta minutos escolhendo um filme e dormi na abertura"), _("Eu escolho antes de sentar. E tem que ser curto."), _("Você nunca caiu nessa?"), _("Já, mais de uma vez. Vi quarenta trailers e dormi.")),
            (_("Quem marca trilha de última hora e não leva água?"), _("Quem nunca fez uma. Improviso eu até aceito, se alguém levar água."), _("Voltou todo mundo sem se falar"), _("Improviso sem água eu só fiz uma vez. Tenho fotos, e ninguém está sorrindo.")),
            (_("Hoje eu acordei sem paciência nenhuma. Estou avisando"), _("Obrigada pelo aviso. Faço igual. Melhor do que deixar os outros descobrirem sozinhos."), _("Funcionou, me deram até um chocolate"), _("O Kauã já me trouxe café sem falar nada. Registrei como boa prática.")),
            (_("Acabou a reunião e eu fiquei cinco minutos na sala vazia, sem fazer nada"), _("Fez bem. Depois de reunião longa, uma mesa quieta é um presente."), _("Acharam que eu estava com raiva"), _("De mim também acham, e não estou brava. Quando eu estiver, você vai saber.")),
            (_("Achei três marcadores no mesmo livro. Nenhum na página certa"), _("Parece a minha coleção. Compro, perco dentro do livro e compro outro."), _("Deve ter uma fortuna em marcador na sua estante"), _("Um dia abro todos e descubro que sou rica.")),
            (_("Hoje avisei que faltava um anexo antes de alguém perguntar. Pensei em você"), _("Isso foi o que ficou de bom dessa correria. Você avisa antes."), _("E o café, melhorou?"), _("Não. O café decente continua pendente.")),
        ],
        "co_supervisora": [
            (_("Levantei para beber água e me pediram três coisas no caminho"), _("Mesmo assim, levante. Se eu fico sentada, vem alguém com uma duvidazinha."), _("Duvidazinha é rápida, vai"), _("Duvidazinha dura vinte minutos. Eu já contei.")),
            (_("A moça que corta o meu cabelo me contou o divórcio inteiro"), _("Olha, eu adoro. É tão bom ouvir um problema que não é meu."), _("Eu nem sabia o que dizer"), _("Eu escuto, digo \"olha, que coisa\" e volto para o meu suco.")),
            (_("Me chamaram três vezes no almoço. Todas eram “rapidinho”"), _("Conheço bem essa palavra. Almoço tranquilo é terminar de mastigar antes de alguém dizer \"rapidinho\"."), _("E isso existe?"), _("Aconteceu na terça. Contei para a central inteira.")),
            (_("Ganhei uma tangerina na feira só porque dei bom dia"), _("Feira é outra coisa. Se eu tenho a manhã, vou nela. Mercado é para quando eu tenho o que fazer depois."), _("No mercado não me dão nem sacola"), _("Na feira me chamam de freguesa. No mercado me chamam no alto-falante. Prefiro freguesa.")),
            (_("Pedi para lavarem a louça e depois fui lá e lavei de novo"), _("Eu faço isso! Peço e já vou atrás ver se fizeram."), _("Me proibiram de entrar na cozinha"), _("Em casa me deram uma tarefa só: ficar sentada. Levantei duas vezes.")),
            (_("Começaram a falar de trabalho no churrasco e eu fui buscar gelo"), _("Fez certo. Se alguém falar em meta no churrasco, eu vou para perto do carvão."), _("E a fumaça?"), _("Prefiro a fumaça. Lá pelo menos o barulho é de comida.")),
            (_("Como é que se recebe gente em casa sem passar a noite na cozinha?"), _("Olha, eu demorei a aprender. Já passei uma festa inteira na cozinha ouvindo todo mundo rir."), _("E qual é a técnica?"), _("Agora eu faço uma travessa só. Acabou, acabou.")),
            (_("Fui agradecer uma pessoa na central e o telefone dela tocou. Duas vezes"), _("Estou tentando agradecer todo mundo, mas o telefone sempre toca no meio."), _("Vai ter que ser por bilhete"), _("Olha, hoje consegui agradecer a duas pessoas. Ao vivo.")),
        ],
        "co_solicitante": [
            (_("Parei num posto hoje e o banheiro dava medo. Lembrei de quem vive na rua"), _("Nem me fale! Eu conheço onde dá pra parar. Banheiro limpo eu sei de cor."), _("Isso vale ouro. Me diz um"), _("Tem um posto perto de Magé que devia ganhar prêmio.")),
            (_("Falei “chego antes do almoço” e almocei às três"), _("Eu já confiei nisso e almocei às quatro. Agora levo água e biscoito."), _("Biscoito não chega inteiro comigo"), _("O meu mora no porta-luvas. Tem um de emergência que eu não conto pra ninguém.")),
            (_("Fui fotografar a lua e saiu um poste"), _("Tirei uma linda da serra e, quando fui ver, era o meu dedo. E olha que eu só tiro parado."), _("Pelo menos o poste estava aceso"), _("Mas o dedo ficou com uma luz boa.")),
            (_("Desci do ônibus e continuei balançando por uns dez minutos"), _("Sei bem como é. Preciso andar um pouco. Se eu sento direto, fico ouvindo o motor."), _("E anda até onde?"), _("Minha rua tem uns duzentos metros. Dou três voltas e o vizinho já acena.")),
            (_("Ontem o seu bom dia só chegou aqui às seis da tarde"), _("Era sincero! O sinal cai, eu volto e a conversa tá lá. Por isso eu gosto de mensagem."), _("Então boa noite, que é bom dia pra você amanhã"), _("Essa foi boa. Uma hora dessas a gente se acerta no boa tarde.")),
            (_("Você também diz que está chegando e ainda está procurando o sapato?"), _("Já falei isso e ainda tava na garagem, né. Agora aviso logo que vou atrasar."), _("E acreditam em você?"), _("Uma vez avisei e cheguei antes. Ficaram desconfiados.")),
            (_("Passei por uma praça linda e o ônibus não me deixou nem olhar direito"), _("Eu tenho uma dessas. Uma praça onde eu só comi um salgado em pé."), _("E nem deu uma volta?"), _("Tinha um coreto e tudo. Vi de longe, com a mão cheia de guardanapo.")),
            (_("Seu nome apareceu aqui e eu já fui procurar o número do chamado"), _("Pra reclamar, tomara que nunca mais! Se eu ligar, é pra conversar."), _("Liga de onde?"), _("De uma praça onde eu comi em pé e quero voltar. Dessa vez eu sento e te ligo de lá.")),
        ],
    })
    for _cid, _conversas in _CHAT_SEMANAS.items():
        for _semana, (_pergunta, _resposta, _segue, _continuacao) in enumerate(_conversas, 1):
            CHAT_ROTEIROS[_cid].append(_chat_assunto("semana_" + str(_semana), _pergunta,
                _resposta, _segue, _continuacao, _CHAT_APRESENTACOES[_cid][-1], semana=_semana, semana_ate=_semana))

    # Os três estavam na discussão antes do registro de arquitetura. As falas
    # condicionais de implementação/deploy não concedem conhecimento por semana.
    for _fato in CHAT_FATOS["saude"]:
        if _fato["id"] == "saude_reg_arquitetura":
            _fato["contatos"] = _fato["contatos"] + ("developer_ai", "developer_coding", "developer_test")

    _CHAT_RETORNOS_FATOS = {
        "saude_reg_ciclo": {
            "developer_requirements": (_("Tentei lembrar as etapas do projeto no ônibus e travei na terceira. Misturei tudo"), _("Acontece! Eu gosto de voltar naquelas etapas quando a lista de tarefas cresce e ninguém lembra mais por quê"), _("Queria saber a ordem de cor, que nem vc"), _("Não precisa decorar a ordem. Me diz onde vc se perdeu e a gente começa dali")),
        },
        "saude_reg_entrevista": {
            "developer_requirements": (_("Reli minhas anotações da entrevista. Metade é uma história só"), _("E que história! Aquele caso que elas contaram valeu mais que a lista que a gente levou"), _("Coitada da lista"), _("Ela era bonita, vai. Ficou na pasta 🙂")),
            "doutora_1": (_("Doutora, reli a nossa entrevista e parei na parte do tempo perdido."), _("Contei quanto tempo perco procurando informação em vários lugares. No fim do dia, esses minutos fazem falta."), _("Eu tinha anotado só “mais rápido”."), _("Se nas suas anotações isso parece só comodidade, venha ver um atendimento.")),
            "doutora_2": (_("Doutora, na entrevista eu fiz que sim com a cabeça e uma palavra passou sem eu entender."), _("Tem palavra que a gente usa tanto no ambulatório que nem percebe que só é clara pra gente."), _("Fiquei sem jeito de perguntar na hora."), _("Não fique. Se ficou alguma dúvida, volte. Posso dar outro exemplo do atendimento.")),
        },
        "saude_reg_classificacao": {
            "developer_requirements": (_("Achei aquela folha de antes da gente separar os requisitos. Que bagunça"), _("Separar as anotações ajudou. Tinha pedido, regra e palpite tudo na mesma pilha"), _("Ainda tem uns com interrogação do lado"), _("E o que era dúvida continua sendo dúvida. Só mudou de coluna")),
            "developer_quality": (_("Botei a mesma frase em duas colunas da classificação hoje"), _("Ótimo! Eu queria ver a diferença no exemplo, não no nome da coluna"), _("E se outra pessoa discordar de mim?"), _("Quando duas pessoas põem a mesma frase em lugares diferentes, aí a conversa fica boa, né")),
        },
        "saude_reg_casos_uso": {
            "developer_requirements": (_("No papel aquele caso de uso parecia tão certinho…"), _("Parecia! Quando a gente saiu do caminho mais comum, apareceu a pergunta que faltava"), _("Agora eu vejo exceção até na padaria"), _("Na clínica tem mais! Pensa num paciente que chega sem documento. Acontece toda manhã. Como é que o sistema vai lidar com isso?")),
        },
        "saude_reg_inspecao": {
            "developer_requirements": (_("Reli aquela frase da inspeção e continuo entendendo de dois jeitos"), _("Ela parecia clara, né? Aí cada um leu em voz alta e entendeu uma coisa"), _("Tomara que não tenha sido eu que escrevi"), _("E ninguém perguntou quem escreveu. Ainda bem 🙂")),
        },
        "saude_reg_arquitetura": {
            "developer_project": (_("No quadro daquela reunião todas as opções pareciam boas"), _("Pareciam. Eu queria anotar do lado de cada uma o que ela vai custar depois."), _("No papel parecia que todas davam conta do movimento da clínica"), _("No desenho, tudo aguenta. No servidor é outra conversa.")),
            "developer_coding": (_("Lembrei de vc na reunião. Quem vai mexer nesse código daqui a um ano?"), _("Insisti porque alguém vai ter que cuidar disso depois. Geralmente sobra pra mim"), _("Pelo jeito já sobrou muita coisa pra vc consertar, né?"), _("Já perdi muita sexta com isso. Hoje eu prefiro o simples que dá pra consertar sem virar a noite")),
            "developer_test": (_("Aquela reunião da arquitetura não sai da minha cabeça"), _("Nem da minha. Eu só pensava numa coisa: dá pra testar cada parte sem ligar tudo?"), _("E se não der?"), _("Aí eu prefiro descobrir agora, com o desenho na mão")),
            "developer_ai": (_("tava lembrando de vc defendendo o serverless naquela reunião"), _("eu levei pra mesa todo animado. Aí veio o lembrete de que era mais coisa pra monitorar 😅"), _("a sua cara nessa hora…"), _("era pra comparar, não pra ganhar, eu sei. Mas bora admitir, o desenho era bom")),
        },
        "saude_reg_testes": {
            "developer_quality": (_("Fui repetir um teste nosso e não lembrava nem por onde começava"), _("Por isso eu queria que outra pessoa conseguisse conferir sem ter que me ligar"), _("Confesso que eu quase te liguei"), _("Viu? Só discutir o plano não aprova nada. Tem que registrar o que passou e o que falhou")),
            "developer_security": (_("Você sempre começa pela porta trancada?"), _("Quase sempre. Comecei por quem não tem permissão. O acesso de quem pode entrar todo mundo testa."), _("Eu ia testar o meu login e dar por feito"), _("Quero ver o sistema negar o acesso antes de dizer que está protegido.")),
        },
        "saude_reg_implantacao": {
            "developer_management": (_("Aquele checklist da implantação me deu um frio na barriga"), _("Em mim também. Fiquei com medo de a gente se empolgar e pular um item que ainda faltava conferir."), _("Eu já ia marcando tudo de uma vez"), _("\"Ainda não\" também é resposta de checklist. Eu até reservei espaço para ela.")),
            "developer_quality": (_("Quando a tela abriu eu já queria comemorar"), _("Se a tela abrir, ótimo. E o que a gente vai conferir nela?"), _("Tá, guardei o bolo. Vou anotar"), _("Quero que a próxima pessoa consiga ver o que a gente conferiu")),
        },
        "st_reg_mvp": {
            "st_mentora": (_("Ainda sinto falta de umas coisas que a gente cortou do app"), _("Eu tb. A gente cortou coisa pra dar tempo de ouvir quem usa. Doeu, mas cortou"), _("Tinha umas tão bonitas no desenho"), _("Prefiro ver alguém usando de verdade o pouquinho que a gente fez. Promessa a gente já tem bastante 🙂")),
            "st_techlead": (_("Achei um desenho do começo do app. Era uma seta e umas caixinhas"), _("No começo eu só queria isso. Um caminho de dados que o time inteiro entendesse."), _("Hoje tem mais caixinha do que gente"), _("E cada uma precisa ter dono. Já te contei do sistema sem dono? Caiu numa sexta, às seis. Ninguém atendeu.")),
            "st_mobile": (_("fico imaginando a cara da primeira pessoa que vai mexer nisso sem a gente do lado"), _("eu tb! Eu gostei da parte de voltar logo pra ver se a pessoa conseguiu usar"), _("vc ia querer consertar tudo na hora"), _("só não pode ser na pressa. Já fui correndo corrigir uma tela e quebrei a do lado 😅")),
            "st_qualidade": (_("Mudaram um botão num app que eu uso e chamaram de melhoria"), _("Melhorou pra quem? Com o nosso eu fiquei com uma pergunta só: como a gente vai saber que melhorou?"), _("Agora eu erro o botão duas vezes por dia"), _("Mudança pequena tb engana. Passo um tempão olhando onde o pessoal trava")),
        },
        "st_reg_elicitacao": {
            "st_mentora": (_("Fui explicar o requisito em voz alta. Quando usei o exemplo da Bia, até eu entendi"), _("Tá vendo? O que ela contou sobre aquele gasto me ajudou mais do que uma lista de funções"), _("Já o requisito eu escrevi três vezes"), _("Se bater dúvida, volta no que ela contou. Senão a gente acaba chutando o resto")),
            "st_estudante": (_("fui anotar um gasto hj e lembrei da história que vc contou"), _("tadinha de mim 😂 Eu só queria entender minha conta sem ter que adivinhar o que o app quis dizer"), _("às vezes eu releio e ainda me perco"), _("me pergunta o que eu fiz naquele dia, ué. Meu saldo eu não conto, tá? 😅")),
            "st_ceo": (_("Achei que vc ia falar de crescimento a entrevista inteira"), _("Eu fui pra lá pensando nisso! Ainda bem que vcs perguntaram como o pessoal usa o app hoje"), _("Um gasto pequeno da Bia rendeu mais que tudo"), _("Pois é, meu. Não adianta chamar gente nova se quem já entrou não consegue anotar um lanche")),
        },
        "st_reg_tipos": {
            "st_mentora": (_("Escrevi “rápido” numa anotação e quase ouvi vc suspirar"), _("Suspirei mesmo 🙂 Separar ajudou. Uma parte era o que o app faz, a outra era como ele tem que ser"), _("Mas rápido é rápido, ué"), _("\"Rápido\" continua sem dizer nada até alguém falar em quantos segundos")),
            "st_qualidade": (_("Comprei uma estante “fácil de montar”. Tô no chão há duas horas"), _("Fácil pra quem, oxe? Tive essa mesma briga com a palavra “rápido” na nossa lista"), _("Pro moço sorrindo na caixa, só pode"), _("Pra lista a gente combinou até dois segundos em 95 de cada 100 vezes, no 4G e num celular de entrada. Isso dá pra testar")),
        },
        "st_reg_criterio": {
            "st_mentora": (_("Fui explicar um critério nosso pra um amigo e ele imaginou outra coisa"), _("Vc disse como começa? Foi o que fez diferença. Sem isso, cada um imaginava um resultado"), _("Comecei pelo meio, confesso"), _("Começa do começo e pede pra outra pessoa repetir. Se chegar ao mesmo resultado, aí sim")),
            "st_mobile": (_("fui apagar uma foto, toquei em cancelar e o app apagou mesmo assim"), _("pô, é o meu pesadelo! Eu só pensava em quem abre a tela, desiste e volta"), _("e ainda disseram que eu apertei errado"), _("nada disso! Se a pessoa tocou em Cancelar e o gasto sumiu, aí quem fez besteira fui eu 😅")),
        },
        "st_reg_inspecao": {
            "st_mentora": (_("Reli o documento e achei uma frase linda que não decide nada"), _("Tinha várias! Frase bem escrita escondendo decisão que ninguém tinha tomado"), _("Botei uma interrogação do lado"), _("Boa. Se a gente ainda tá em dúvida, prefiro escrever isso. Pelo menos fica à vista")),
            "st_qualidade": (_("Li o documento inteiro e não achei nada errado. Fiquei com medo"), _("Medo certo 😄 Eu procurei o que não tava escrito. É dali que sai a surpresa"), _("Vou ter que ler de novo, né"), _("Ainda tem coisa pra acertar, mas a gente parou pra conferir de verdade")),
        },
        "st_reg_mudanca": {
            "st_mentora": (_("Como vc responde a um “é pra ontem”? Eu quase prometi sem olhar a semana"), _("Olhando a semana! Com a mudança foi isso. Antes de falar uma data, eu precisava ver o que cabia na semana do pessoal"), _("Dá uma vontade de dizer sim…"), _("Quero ouvir o pedido antes de dizer que não dá. Só não posso prometer nada nessa hora")),
            "st_ceo": (_("Confessa: vc ainda pensa naquela novidade"), _("Penso, meu! Eu cheguei só com ela. Vcs me mostraram o que saía pra ela entrar"), _("E já parou de querer?"), _("Ainda gosto da ideia. Só parei de querer pra hoje. Tô treinando")),
        },
        "st_reg_metricas": {
            "st_mentora": (_("Tem um gráfico subindo num relatório aqui e ninguém sabe dizer por quê"), _("Número eu só quero se ele me ajuda a escolher o que fazer amanhã"), _("Mas ele é tão bonito"), _("Senão vira todo mundo trabalhando pro gráfico ficar bonito")),
            "st_qualidade": (_("Perguntaram se o app tava pronto e eu respondi “quase”"), _("Eu queria saber o que quer dizer \"pronto\". Cada um tinha o seu"), _("O meu é “abriu no meu celular”"), _("Oxe! Número eu até olho. Mas se a pessoa tocou em Salvar três vezes, eu quero ver onde travou 👀")),
        },
        "st_reg_lgpd": {
            "st_techlead": (_("Para que uma loja quer saber o meu signo? Estava no cadastro"), _("E guarda onde, não é? No nosso, eu fiquei pensando no que a gente nem precisava guardar."), _("Inventei um"), _("Boa saída. Dado que você não guarda não vaza. Levei uns anos e um susto pra aprender.")),
            "st_qualidade": (_("Por que um site precisa de nove campos pra me mandar um e-mail?"), _("Não precisa! Eu brigo com campo a mais. Todo mundo quer pedir \"só mais um\""), _("E se eu pedir pra apagar, será que apagam?"), _("Só conferindo. Tem que excluir uma conta e ver se os dados sumiram mesmo")),
            "st_estudante": (_("apareceu um “aceito os termos” aqui com quarenta páginas"), _("égua, quem lê? Eu só queria saber o que acontece com a minha conta, sem aula de contrato"), _("no topo tava escrito “confie na gente”"), _("quando me pedem pra confiar antes de explicar, aí é que eu desconfio")),
        },
        "co_reg_manutencao": {
            "co_mentora": (_("Falaram mal do SGC no elevador e eu defendi sem nem perceber"), _("Fez bem. Tem gente usando o SGC neste minuto. Eu gosto de começar por aí."), _("Disseram que é velho"), _("Quando alguém diz que é velho, eu pergunto o que a gente faz com a fila das nove.")),
            "co_legado": (_("Passei um dia inteiro sem falar mal do SGC"), _("Já é progresso. Queria que vocês vissem ele funcionando hoje."), _("Mas que ele tem umas manias, tem"), _("Defeito ele tem. Mas metade das esquisitices tem dono e motivo. A outra metade sou eu.")),
            "co_dev": (_("quase joguei fora um papel que eu não sabia o que era. era a garantia da tv"), _("kkk eu com o SGC! Ainda quero código novo, tá? Só parei de querer apagar o que eu não entendi"), _("e quem te segurou?"), _("o Jorge, ué. Agora eu pergunto pra ele antes de sair apagando. Ele já até puxa uma cadeira kkk")),
            "co_qualidade": (_("Atualizei o celular e agora não dá para voltar"), _("É o que eu pergunto antes. Como conferir a mudança e como desfazer se der errado."), _("Comigo já era tarde"), _("Da próxima vez pergunte. Se eu souber isso, durmo bem depois da mudança.")),
        },
        "co_reg_legado": {
            "co_mentora": (_("Tentei ler o manual do SGC antes de dormir. Dormi rápido"), _("Ele serve para isso também. Mas foi lendo a rotina que a gente percebeu o que precisava perguntar."), _("No manual parece tudo tão certo"), _("Se o manual diz uma coisa e o sistema faz outra, anote as duas. Depois a gente vai atrás.")),
            "co_legado": (_("Segui o manual do SGC à risca e a tela fez outra coisa"), _("Faz mesmo. O manual dizia uma coisa e a rotina fazia outra. Fui eu que escrevi, então pode reclamar."), _("Então vou perguntar direto para você"), _("Pergunte. Mas não confie só na minha memória. Ela também é de 2008.")),
        },
        "co_reg_elicitacao": {
            "co_mentora": (_("Me disseram “resolvido” no telefone hoje e eu já desconfiei"), _("Aprendeu rápido. Foi só pedir um exemplo e apareceu a diferença. Para a central, 'resolvido' era uma coisa. Para quem ligou, outra."), _("E cada lado tinha certeza"), _("É por isso que eu peço um caso. Quem ligou ainda tinha dúvida.")),
            "co_supervisora": (_("Fiquei pensando naquela fila que você contou. Eu só via a tela"), _("Falei da fila porque sou eu que vejo o tamanho dela todo dia. Não é apego à tela velha."), _("Tem gente que acha que um botão novo resolve"), _("Se facilita para um e dobra o trabalho da minha equipe, olha, precisamos conversar antes.")),
            "co_solicitante": (_("Me ligaram hoje só para dizer “resolvido” e desligaram"), _("Viu como é? Eu só queria saber o que fizeram sem ligar de novo."), _("Tive que ligar de volta"), _("Pra mim \"resolvido\" sem explicação é só uma palavra. Eu ligo do mesmo jeito, né.")),
        },
        "co_reg_classificacao": {
            "co_mentora": (_("Minha mãe me pediu um celular novo. No fim ela só queria a letra maior"), _("É isso mesmo. Aqui também deu trabalho separar o que a pessoa precisa do que ela pediu."), _("E eu já estava olhando preço"), _("A pessoa sabe onde aperta. Agora, qual é a melhor solução? Às vezes nem eu sei.")),
            "co_qualidade": (_("Na minha lista tem “pagar a luz” e “comprar uma planta”, uma embaixo da outra"), _("Cuidado. Se a gente mistura prazo obrigatório com preferência, parece que os dois têm o mesmo peso."), _("E o que eu nem sei se preciso fazer?"), _("O que falta confirmar fica marcado como pendente. Inclusive a planta.")),
        },
        "co_reg_criterio": {
            "co_mentora": (_("Li um critério nosso em voz alta em casa e entenderam de primeira"), _("Com o exemplo ficou claro como conferir."), _("Nem precisei explicar nada"), _("Então passou. Eu testo assim: dou para alguém de fora ler. Se a pessoa souber conferir, está bom.")),
            "co_dev": (_("mandei um formulário pela metade e ele aceitou numa boa"), _("aqui não! A gente combinou que, se a pessoa deixar a solução vazia, o chamado continua Em atendimento e a tela avisa o que falta"), _("e vc anotou isso antes de fazer?"), _("antes! Gosto de saber disso antes de escrever o código, pq depois eu já me apeguei, pô")),
        },
        "co_reg_inspecao": {
            "co_mentora": (_("Achei mais um buraco no texto hoje e fiquei feliz. Isso é normal?"), _("Aqui é. O que faltava no texto me interessou tanto quanto o que estava errado."), _("Melhor achar agora, né"), _("Se a gente percebe agora que faltou alguma coisa, dá tempo de perguntar. Se passar, é capaz de a gente perder um sábado inteiro com isso.")),
            "co_qualidade": (_("Recebi um documento de vinte páginas e na quarta eu já concordava com tudo"), _("É assim que passa erro. No nosso, procurei o perfil que ninguém citou e o passo que todo mundo achou óbvio."), _("Nas vinte eu não acharia nunca"), _("Prefiro duas páginas que eu possa conferir a vinte que só repetem o que eu já penso.")),
        },
        "co_reg_transicao": {
            "co_mentora": (_("Trocaram a catraca do meu prédio de um dia para o outro. Deu fila na rua"), _("Era o meu medo aqui. O difícil era mudar uma parte sem a central ter de reaprender tudo de um dia para o outro."), _("E ninguém tinha avisado ninguém"), _("Pois alguém tem de avisar quem usa. O diagrama não telefona para ninguém.")),
            "co_legado": (_("Sonhei que os dois sistemas brigavam pelo mesmo chamado"), _("Acordado eu penso nisso também. Queria saber de quem é cada pedaço enquanto os dois sistemas estiverem ligados."), _("No sonho eu só trocava o nome na tela e dava certo"), _("Trocar o nome na tela é fácil. A rotina lá atrás nem fica sabendo.")),
            "co_dev": (_("o tradutor do celular trocou o nome da rua. lembrei do que vc falou do SGC"), _("kkk do adaptador, né? Eu penso nele como um tradutor. Só que às vezes ele traduz errado o que vem do SGC"), _("e como vc descobre?"), _("eu confiro o que chegou do SGC e como ficou depois da tradução. Sem ver isso eu não confio, não 😅")),
        },
        "co_reg_verificacao": {
            "co_qualidade": (_("Tentei abrir uma tela que não era para mim e levei um não"), _("Ótimo. Eu queria ver a recusa. Acesso negado também é resultado esperado."), _("Ficou registrado que fui eu?"), _("Espero que sim. O registro precisa dizer quem tentou. Sem mostrar dado que ninguém pediu.")),
            "co_dev": (_("apagaram uma mensagem no grupo e agora todo mundo quer saber o que era"), _("kkk por isso a trilha! Reabrir e fechar tinha que deixar rastro, não só trocar o nome do estado"), _("e se vc rodar o mesmo teste e o histórico mudar?"), _("aí eu rodo de novo e consigo falar o que mudou. Antes eu falava \"ué\" kkk")),
        },
    }
    for _rota, _fatos in CHAT_FATOS.items():
        for _fato in _fatos:
            for _cid, (_pergunta, _resposta, _segue, _continuacao) in _CHAT_RETORNOS_FATOS.get(_fato["id"], {}).items():
                CHAT_ROTEIROS[_cid].append(_chat_assunto("fato_" + _fato["id"], _pergunta,
                    _resposta, _segue, _continuacao, _CHAT_APRESENTACOES[_cid][-1], fato=_fato["id"]))

    _CHAT_DESPEDIDAS = {
        "developer_ai": (_("o estágio acaba essa semana e eu ainda não tive uma ideia genial"), _("me chama, com ideia boa ou ruim. As ruins rendem mais desenho, vc sabe"), _("olha que eu chamo de madrugada, hein"), _("chama! Tem uma página em branco aqui. Bora rabiscar? 😅")),
        "developer_requirements": (_("Última semana de estágio. A ficha ainda não caiu"), _("Aparece com dúvida, com café ou sem nada. Vc não precisa de pauta pra falar comigo"), _("Vou cobrar esse café"), _("Pode cobrar 🙂 O primeiro é por minha conta. O segundo a gente vê")),
        "developer_coding": (_("Semana que vem eu já não tô mais por aqui. Estranho, né"), _("Manda mensagem quando quiser. Se eu demorar, é pq tem janta no fogo"), _("Se demorar, já vou imaginar vc mexendo aquele risoto"), _("Acertou. Se sair bom dessa vez, te mando a receita. Mas tem que mexer sem parar, hein")),
        "developer_management": (_("Abri a agenda da semana que vem e ela está em branco. Tá acabando mesmo, né?"), _("Mande mensagem quando quiser. Dessa vez vou deixar a data em aberto."), _("Data em aberto? Você está bem?"), _("Estou. Pode chamar. E, se eu propuser um horário, finja que não viu.")),
        "developer_quality": (_("Minha lista de dúvidas não vai acabar junto com o estágio"), _("Se aparecer dúvida, a gente pensa junto. Se não aparecer, a gente toma café, que também é bom"), _("Vai vir muita dúvida, tá avisada"), _("Pode vir! E traz pergunta boba tb. São as que eu mais gosto de responder")),
        "developer_project": (_("Última semana. Vou sentir falta até da cadeira que range"), _("Se você me vir pela cidade, chame. Eu devo estar sentado."), _("Vou procurar nos bancos, então"), _("Procure. Eu levo a lista dos que têm encosto. São poucos.")),
        "developer_security": (_("Já estou treinando devolver o crachá sem fazer drama"), _("Quando quiser conversar, mande mensagem. Se um dia não der, é só dizer. Eu também aviso."), _("Então fica combinado assim"), _("Combinado. Se eu estiver no ônibus cheio, respondo com uma palavra só. Não é raiva.")),
        "developer_test": (_("Depois dessa última semana ainda dá pra te chamar pra jogar? Até sem cronômetro?"), _("Não precisa ter bug pra me chamar. E se for jogo? Aí vc me chama mais rápido"), _("Só uma partida, então"), _("Chama. E, se eu disser que é só uma partida, não acredita")),
        "doutora_1": (_("Doutora, esta é a minha última semana de estágio."), _("Quando nos virmos fora do ambulatório, me conte da sua semana. Eu prometo não perguntar do sistema."), _("Então eu mando notícias. Nenhuma sobre o sistema."), _("Mande, sim. Se eu estiver atendendo, respondo depois do último paciente. Mas respondo.")),
        "doutora_2": (_("Doutora, o estágio termina esta semana e eu já estou com saudade do corredor."), _("Se quiser conversar, me chame. E se achar um lugar com cadeira boa, me chame na mesma hora"), _("Vou começar a procurar essa cadeira."), _("Olha, eu vou gostar. Mas procure com calma e sente para testar, viu? 🙂")),
        "st_mentora": (_("Última semana! Já tô ensaiando sair sem chorar"), _("Bora marcar aquele café sem pauta? E me lembra da água, que eu não aprendi nada nessas semanas 🙂"), _("Marcado. Vou levar uma garrafa de água pra dividir com vc"), _("Traz mesmo 🙂 Se a garrafa ficar bem na minha frente, quem sabe eu lembro de beber")),
        "st_techlead": (_("Semana que vem a sua caneca fica sem a minha vigilância"), _("Se ficar alguma dúvida, manda. Se for convite pra caminhar, manda também, que esse eu respondo mais rápido."), _("Aceito a caminhada"), _("Então chama. Só aviso que eu ando devagar e conto história no caminho.")),
        "st_mobile": (_("última semana de estágio e ninguém me deu um celular de teste de lembrança"), _("continua me chamando, hein! Nem precisa ter bug. O trocadilho eu mando por minha conta kkk"), _("vou cobrar esse trocadilho"), _("cobra, pô! Já tenho um trocadilho guardado aqui. É horrível, vc vai odiar")),
        "st_qualidade": (_("O estágio acaba essa semana. Cinco estrelas, faltou só o pastel"), _("Me chama pra pedir livro emprestado, pra conversar na pausa, pra nada tb. Eu gosto 😄"), _("O livro eu aceito já"), _("Oxe, então vou separar um pra te emprestar 😄")),
        "st_ceo": (_("Semana que vem eu já não tô aqui. Sem discurso, por favor"), _("Manda um oi sem motivo de vez em quando. Prometo responder sem slide"), _("Vou mandar oi só pra conferir isso"), _("Manda mesmo, meu. E, se eu começar com 'imagina o seguinte', pode me cortar")),
        "st_estudante": (_("acaba o estágio essa semana e eu fiquei sem desculpa pra te mandar mensagem"), _("manda mensagem, tá? Se eu demorar é pq tô na aula, não é nada com vc. E nem precisa ser sobre o app 😂"), _("combinado, sem desculpa nenhuma"), _("égua, chama mesmo! Só não repara se eu responder com a boca cheia 😂")),
        "co_mentora": (_("Semana que vem já vou estar com saudade do café com você"), _("Me chame quando quiser. Com você eu até esqueço de olhar a hora e o café esfria."), _("Então sábado eu te chamo. Você leva o café?"), _("Pode chamar. Eu levo o café e você traz alguma coisa para comer. Assunto a gente arruma na hora.")),
        "co_legado": (_("Última semana de estágio. Vou sentir falta até do frio do décimo segundo andar"), _("Se quiser um causo, é só pedir. Se quiser outro assunto, também serve. Eu dou um jeito de chegar em 2008."), _("Separa um causo, então"), _("Já vou separar. É comprido, estou avisando. Enquanto isso eu lavo a caneca.")),
        "co_dev": (_("minha última semana aqui e eu ainda não vi nem metade das suas abas"), _("me chama, pô! Se for pra sair de perto do computador, chama duas vezes, que na primeira eu falo que já vou"), _("vou chamar três, por garantia"), _("chama, pô. Me tira da frente do computador. Eu finjo que reclamo kkk")),
        "co_qualidade": (_("Pode registrar: esta é a minha última semana de estágio"), _("Registrado. O café continua ruim. A companhia melhorou."), _("Vou procurar um café que preste e te chamo"), _("Chame. Eu chego na hora e provo primeiro. Se estiver ruim, você fica sabendo.")),
        "co_supervisora": (_("O estágio está acabando e eu ainda almoço correndo. Não aprendi nada com você"), _("Me chame fora da central. Se eu demorar, é porque estou almoçando sentada. Comemore comigo."), _("Comemoro com sobremesa"), _("Olha, chama mesmo. E, se tocar um telefone perto, a gente finge que não ouviu.")),
        "co_solicitante": (_("Edson, meu estágio acaba essa semana. Ainda posso te mandar mensagem, né?"), _("Manda um oi quando quiser. Se eu estiver dirigindo, respondo na próxima padaria."), _("Tranquilo, eu espero você parar. Conhece uma boa por aí?"), _("Espera mesmo! Eu paro, desligo o carro e respondo. Padaria boa pra isso eu conheço.")),
        "joice": (_("acaba o estágio essa semana e eu vou ter uma tarde livre. nem lembro como usa"), _("me chama msm quando não tiver assunto. Às vezes eu quero falar de desenho, às vezes só quero companhia"), _("e se vc tiver no meio de uma manga?"), _("chama igual. Se eu demorar é pq tô com a mão suja de tinta 😅")),
        "npc_roommate": (_("semana que vem eu acordo sem despertador. tá acabando o estágio"), _("olha a vida boa! Vc pode continuar me chamando, hein! Não precisa nem inventar dúvida de ônibus"), _("vou te mandar mensagem da sala"), _("pô, eu moro no quarto do lado. Grita que eu ouço 😂")),
        "saude_npc_recepcao": (_("Sônia, esta é a minha última semana de estágio. Quem vai me dar senha agora?"), _("Ih, senha acabou! Quando me vir fora do balcão, dê um oi. Pode ser só pra conversar, viu?"), _("Vou chegar chamando seu nome"), _("Pode chamar. Só não grita 'próximo', que eu levanto na hora.")),
        "saude_npc_ivo": (_("Seu Ivo, o meu estágio termina esta semana."), _("Me dê um oi quando passar. Se não quiser ouvir falar do meu time, é só avisar."), _("Pode falar do time, que eu aguento."), _("Olhe que eu falo. Se ele tiver perdido, só me dê uma horinha antes.")),
        "saude_npc_celia": (_("Dona Célia, o estágio está acabando, mas a letra do meu celular vai continuar grande."), _("A minha também! Quando quiser prosear de novo, escreve com calma. Não precisa caber tudo de uma vez nessa telinha."), _("Então eu escrevo um pedaço por vez."), _("Ué, escreva mesmo! Eu ponho os óculos e respondo. Demoro, mas respondo.")),
        "st_npc_joana": (_("O estágio acaba essa semana. Resumi bem, né?"), _("Resumiu. Se quiser discordar de mim sobre um livro, pode chamar. Nem precisa de conta de teste"), _("Vou chegar discordando até do título"), _("Chama. E vem com uma opinião bem errada, que rende mais")),
        "st_npc_rayane": (_("já é minha última semana de estágio! depois te mando uma ideia pra camisa"), _("manda! Assim que eu parar a bike, olho com calma. Tô torcendo pra essa camisa ter bolso 😅"), _("bolso pro celular ou pra mochila inteira? kkk"), _("o celular já tá ótimo! A mochila eu quero é deixar em casa 😄")),
        "st_npc_italo": (_("última semana de estágio e eu ainda erro a entrada do campus"), _("ainda tô conhecendo o campus. Se me encontrar por lá, vem comigo. Não precisa saber o caminho 😅"), _("a gente se perde junto, então"), _("fechou! Se bem que, tipo, se eu me perder no campus, quem vai te chamar sou eu 😅")),
        "favor_helena": (_("Professora, o estágio termina esta semana e vai sobrar tempo para exposição"), _("Pode aparecer na mostra só pra olhar e conversar. Nem precisa trazer trabalho."), _("Vou sem relatório nenhum"), _("Assim é melhor. Prometo deixar a caneta vermelha em casa.")),
        "favor_nara": (_("O estágio acaba essa semana. Ainda lembro daquele peixe que veio no meu recibo"), _("Se vc passar na galeria, me chama. Posso te mostrar uma página sem ter que apresentar o portfólio inteiro"), _("Uma página já tá ótimo. Se tiver peixe, melhor ainda"), _("Então chama. Eu fico meio quieta no começo. Depois ninguém me para 😅")),
        "favor_sergio": (_("Meu estágio termina esta semana. Perigo: vou ter tempo de olhar cadeira"), _("Passa na loja pra ouvir as histórias das peças. Pode sair de mão vazia, viu?"), _("De mão vazia? Duvido"), _("Eu também. Só não repare se eu disser o preço de alguma coisa no meio. É costume.")),
        "favor_malu": (_("Última semana de estágio. Depois disso, só quero um banco de frente pro mar"), _("Se me vir na orla, chega junto. Também sei sentar e conversar sem contar repetição."), _("Chego com água e sem tênis"), _("Pode vir. Eu guardo um lugar no banco, sem mochila em cima 🙂")),
        "favor_aline": (_("Vou ter uma manhã livre! O estágio acaba essa semana"), _("Da próxima vez, deixa a escala pra lá. Se eu começar a falar de tesoura, pergunta pelo meu caderno"), _("Vou te chamar bem no meio da escala"), _("Chama! Se eu não responder, é pq o celular sumiu embaixo do material 😅")),
        "favor_bento": (_("Avisa o Pingo que o meu estágio acaba essa semana"), _("Aviso, pô! E, se me vir na rua, dá um alô. Pode ser só pra bater papo. Nem precisa falar de bicho ou combinar visita"), _("Vou chamar o seu nome, não o dele"), _("Aí sim! O Pingo não vai entender nada, mas vai querer ir junto")),
        "favor_nina": (_("Última semana de estágio. Já posso aposentar a calça que não senta"), _("Pode! Me chama pra escolher um tecido ou só pra dar uma volta. Não preciso provar a roupa pra saber do que gosto"), _("Eu carrego a sacola"), _("Fechou. Eu levo um pedaço do tecido e vc me diz se é a minha cara 😅")),
        "favor_nair": (_("Dona Nair, o meu estágio termina esta semana."), _("Volte quando quiser, meu bem. Pode vir de mãos vazias, só pra conversar."), _("Então eu vou só para me sentar um pouco."), _("Venha, meu bem. Eu já deixo uma cadeira do lado da minha 🙂")),
        "favor_lia": (_("Quero comemorar o fim do estágio bem longe de um fogão"), _("Vamos sentar em algum lugar longe da cozinha? Quero conversar com vc sem ficar de ouvido na panela"), _("Eu entro com a fome"), _("Perfeito. Vc escolhe o lugar. Só exijo que tenha comida e que não seja eu fazendo")),
        "favor_guto": (_("semana que vem eu tô sem estágio e com a noite livre"), _("bora falar de filme, de livro, do que der vontade. Só eu e vc, prometo que não vou chamar mais seis 😅"), _("só dois mesmo? duvido"), _("duvida não! Vou até guardar o celular pra não convidar mais ninguém, vc vai ver")),
        "favor_celina": (_("Vai sobrar noite para filme. O estágio acaba esta semana"), _("Quando vir um filme bom, me conte. Gosto de falar de cinema mesmo nos dias em que não tem sessão."), _("Conto tudo, menos o final"), _("Fechado. Só me conte o final se eu tiver visto antes de você.")),
        "favor_ademar": (_("Seu Ademar, o meu estágio termina esta semana."), _("Quando me encontrar, pergunte o que eu vi na rua. Nem toda história minha é antiga."), _("Então o senhor já pode ir separando uma."), _("Tenho sempre. Eu ando por aqui quase todo dia. É só vir sem pressa.")),
        "favor_dora": (_("Meu quadro continua torto e o estágio já está acabando"), _("Deixe torto. Na próxima visita, venha só para olhar. Depois a gente senta um pouco, sem montagem para resolver."), _("Você, sentada, sem medir nada?"), _("Pode chamar e conferir. Em dia sem montagem eu até consigo sentar com calma.")),
        "favor_iara": (_("Última semana de estágio. Semana que vem eu vejo a tarde inteira da janela"), _("Quando tiver uma tarde assim, me chama. Às vezes eu fico só olhando a luz mudar na janela e nem tiro a câmera da bolsa"), _("Se o céu ficar rosa eu te aviso na hora"), _("Me avisa! Se o céu ficar bonito eu me distraio olhando pela janela e esqueço até de terminar a frase 😅")),
        "copa_tomas": (_("Já posso ver jogo no meio da semana. O estágio tá acabando"), _("Pra que esperar o próximo campeonato? Me chama pra ver um jogo qualquer dia. Deixo a prancheta em casa!"), _("Se aparecer prancheta eu vou embora"), _("Fechou! Sem apito e sem prancheta. Se eu contar os jogadores em campo, me dá um toque")),
        "copa_danilo": (_("meu estágio tá acabando e agora eu lembrei da copa. faltou eu assinar alguma coisa aí?"), _("nada, pô! Nem precisa falar de inscrição. Me dá só o tempo de guardar os pedidos e bora bater papo"), _("eu espero vc fechar a pasta"), _("blz! Se eu não responder, é pq acabou a rodada e eu tô catando papel")),
        "copa_renato": (_("Pode narrar: última semana de estágio"), _("Atenção, torcida! E a resenha, bora marcar? Fica entre a gente. Essa eu não anuncio no grupo."), _("Sem narração no meio do lanche"), _("Prometo não narrar o lanche. Gol é outra história.")),
    }
    for _cid, (_pergunta, _resposta, _segue, _continuacao) in _CHAT_DESPEDIDAS.items():
        CHAT_ROTEIROS[_cid].append(_chat_assunto("despedida", _pergunta,
            _resposta, _segue, _continuacao, _CHAT_APRESENTACOES[_cid][-1], semana=8))

    # Dois caminhos pessoais permanecem disponíveis fora da janela semanal.
    _CHAT_PESSOAIS_RECORRENTES = {
        "developer_ai": [
            (_("preciso de um nome pra um projeto que não existe"), _("veio falar com a pessoa certa! Tenho uma lista só disso, de nome pra projeto que não existe. Já tem uns trinta kkk"), _("me vende o melhor"), _("o melhor era um app de despertador chamado Só Mais Cinco. Ele não tocava")),
            (_("segui um batuque por três ruas ontem. era ensaio de bloco"), _("assim que é bom! Eu entro na rua só pq ouvi uma música"), _("e sempre dá certo?"), _("quase sempre é obra com rádio alto. Mas já achei um samba bom assim")),
        ],
        "developer_requirements": [
            (_("Saí pra comprar um chinelo e fui parar na praia. Sem chinelo"), _("Esse é o meu passeio preferido! Com alguém que tope sentar no meio e mudar de ideia"), _("Troquei a loja por um mate. Acho que ganhei"), _("Já saí pra ver um museu e passei a tarde numa sorveteria. Foi melhor")),
            (_("Achei um bilhete meu no bolso da calça. Só dizia “lembrar”"), _("Guarda! Eu guardo alguns. O melhor é uma seta torta com \"padaria\" embaixo"), _("Pelo menos o seu diz pra onde ir"), _("A padaria nem existe mais. A seta ainda aponta pra lá")),
        ],
        "developer_coding": [
            (_("Como é que vc não queima o alho? O meu foi embora de novo"), _("Fogo baixo, e não sai de perto. Por isso eu gosto de risoto, quando dá pra ficar ali mexendo"), _("E quando não dá?"), _("Com pressa eu faço ovo. O ovo não guarda mágoa")),
            (_("Larguei um problema pela metade e agora tô pensando nele no banho"), _("Só consigo deixar pra amanhã se eu anotar onde parei. Anotou?"), _("Anotei: “ver aquilo”"), _("Ih. Uma vez anotei só \"é o três\". Passei a manhã procurando o três")),
        ],
        "developer_management": [
            (_("Cantaram parabéns para a mesa errada no almoço. A pessoa agradeceu e comeu o bolo"), _("Eu faria o mesmo. Gosto de surpresa, se ninguém tiver confirmado por mim."), _("Já aprontaram uma dessas com você?"), _("Fizeram uma festa surpresa para mim uma vez. Eu tinha reunião. Fui às duas.")),
            (_("Cancelaram um compromisso e eu ganhei uma hora. Estou sem saber o que fazer com ela"), _("Eu fico olhando para ela, desconfiado. Depois almoço com calma."), _("Já gastei vinte minutos só desconfiando"), _("Semana passada sobrou meia hora e eu comi sobremesa. Foi um acontecimento.")),
        ],
        "developer_quality": [
            (_("Jogaram mímica aqui e ninguém acertou a minha geladeira"), _("Eu ia pedir pra explicar a regra de novo, só pra ganhar tempo! Gosto de jogo em grupo assim"), _("E quantas vezes você pergunta?"), _("Na terceira vez já me olham torto. Mas aí eu descubro que ninguém sabia direito")),
            (_("Uma criança me perguntou no ônibus se o motorista mora ali"), _("Essa vai pro papelzinho! Eu coleciono pergunta engraçada que me fizeram"), _("Pode ficar com ela. Qual é a sua melhor?"), _("Tem uma que diz só \"e se for quinta?\". Perdi o contexto e ela ficou melhor, né")),
        ],
        "developer_project": [
            (_("Me pediram informação na rua e eu mandei a pessoa para o lado errado. Percebi tarde"), _("Acontece comigo. Com papel e lápis eu explico bem. De memória eu troco esquerda com direita."), _("E alguém já seguiu a sua indicação?"), _("Já mandei uma pessoa para o lado errado com muita convicção. O mapa estava certo.")),
            (_("Planta gosta mesmo de conversa? Eu falava com a minha todo dia e ela morreu"), _("Meus sentimentos. Acho que elas preferem água na medida. Eu matei uma de tanto regar."), _("E desistiu de ter planta?"), _("A que sobrou eu olho antes. Ela está menos triste do que eu esperava.")),
        ],
        "developer_security": [
            (_("Trocaram a fachada da farmácia e eu passei direto pela minha rua"), _("Eu também me guio assim. Faço sempre o mesmo caminho e noto quando alguma coisa muda."), _("Ainda não perdoei"), _("Trocaram a cor de um portão na minha rua. Fiquei dois dias incomodado e depois gostei.")),
            (_("Voltei com uma amiga hoje e a gente não trocou uma palavra no ônibus. Foi ótimo"), _("Sei como é. Tenho um amigo com quem quase não falo no caminho."), _("E ninguém fica sem graça?"), _("A gente se despede dizendo que a conversa foi boa. E foi.")),
        ],
        "developer_test": [
            (_("Corri pra pegar o ônibus e passei dez minutos sem conseguir falar"), _("Já conta! Eu corro pra parar de pensar. Mas o relógio marca o tempo, né, aí complica"), _("Deixa o relógio em casa, ué"), _("Semana passada deixei. Será que eu corri mais ou menos? Não sei, e tô bem com isso")),
            (_("Tem um jogo aberto na mesa aqui há uma semana. Ninguém pode nem limpar"), _("Respeito! Com gente nova eu prefiro jogo rápido. Campanha longa é pra quem já brigou e fez as pazes"), _("Ninguém lembra de quem é a vez"), _("A minha tá parada há dois meses. Ninguém lembra quem traiu quem")),
        ],
        "doutora_1": [
            (_("Tinha um flamboyant todo vermelho no caminho e o ônibus nem diminuiu."), _("Que pena. Eu gosto de receber flores, mas prefiro que me mostrem uma árvore florida."), _("Desci no ponto seguinte e voltei a pé só para olhar."), _("Tem um ipê no caminho do ambulatório. Quando ele abre, eu chego cinco minutos atrasada.")),
            (_("Existe passeio que não termine com duas horas em pé no ônibus, doutora?"), _("Poucos, e é pela volta que eu escolho. Se já fico cansada pensando nela, escolho outro."), _("Na hora do convite ninguém fala da volta."), _("O jardim aqui perto ganha quase sempre. Vou a pé e volto inteira.")),
        ],
        "doutora_2": [
            (_("Fui conhecer uma confeitaria que eu queria visitar há meses. Fechou."), _("Ai, que dó! A minha lista de lugares para visitar já não cabe no papel"), _("Agora vou começar pelos que ficam perto."), _("Eu comecei assim. O primeiro fechou na semana em que eu fui")),
            (_("Pedi só um café e trouxeram um bolo por engano. Fiquei com os dois."), _("Fez muito bem. Eu vou de salgado, se estiver com fome. De doce, se estiver com tempo"), _("E hoje, qual foi?"), _("Hoje foram os dois. Não pergunte pelo tempo")),
        ],
        "st_mentora": [
            (_("Achei uma anotação minha antiga: “vender guarda-chuva pra cachorro”"), _("Guarda isso! Eu tenho um caderno de ideias antigas. Abro quando preciso rir"), _("Me conta uma, pra eu não passar vergonha só"), _("Tem uma página que só diz \"isso vai ser enorme\". Não faço ideia do que era")),
            (_("Saí só pra dar uma volta e voltei com três pães"), _("Eu tb saio sem destino, mas digo em casa a hora que volto"), _("O destino me achou pelo cheiro"), _("Quase sempre acabo na padaria. Acho que isso já conta como destino")),
        ],
        "st_techlead": [
            (_("Discuti meia hora com um amigo e no fim a gente concordava"), _("Já discuti uma tarde inteira assim, até ver que cada um falava de um problema."), _("E terminou em briga?"), _("A gente riu e foi jantar. Agora eu pergunto no começo de que problema é que estamos falando.")),
            (_("Abri um jogo novo e o manual tem trinta páginas. Fechei a caixa"), _("Fez bem. Me dá sono. Eu só tenho paciência se me ensinarem jogando."), _("E você é de ganhar?"), _("Eu perco bem. O que eu gosto mesmo é de guardar as pecinhas no lugar.")),
        ],
        "st_mobile": [
            (_("caiu um farelo no meu teclado que dava pra dividir com alguém"), _("kkk aqui é pão com qualquer coisa no intervalo. O teclado come junto 😅"), _("quando foi que vc limpou o seu?"), _("virei ele de cabeça pra baixo ontem. Dava pra fazer uma torrada kkk")),
            (_("me chamaram pra um aniversário que é daqui a dois meses. quem planeja assim?"), _("eu não! Me chama na hora. Mas só se eu puder falar que hj não"), _("já esqueci até de quem é"), _("marcado com um mês eu esqueço e apareço no dia errado. Já aconteceu kkk")),
        ],
        "st_qualidade": [
            (_("Achei um cupom de padaria marcando um livro que eu nem lembro de ter lido"), _("Eu marco com o que tiver na mão. Já achei conta de luz de dois anos atrás dentro de um romance"), _("Ai. E tava paga?"), _("Tava paga, eu conferi 😄")),
            (_("Fui conversar num bar com música tão alta que concordei com tudo"), _("Deus me livre! Tem que ser lugar sem música alta, que eu falo muito e ainda quero ouvir a resposta"), _("Da próxima eu escolho um com rede"), _("Rede serve! Só é ruim na hora de levantar pra ir embora 😄")),
        ],
        "st_ceo": [
            (_("Anunciei um strogonoff pra casa toda e não tinha creme de leite"), _("Foi o anúncio! Eu cozinho bem até a hora em que eu anuncio o prato. Aí desanda"), _("Virou carne com arroz"), _("O meu de ontem era risoto e virou arroz. Mas tava bom, meu")),
            (_("Vi um filme inteiro sem pegar no celular. Chorei no fim, e era comédia"), _("Parabéns, meu! Eu só consigo com o celular do outro lado da sala"), _("E ele fica lá mesmo?"), _("Mesmo assim eu levanto rapidinho pra ver a hora. Tem relógio na parede")),
        ],
        "st_estudante": [
            (_("existe mesa que não balança nessa cidade?"), _("existe! Mas uma que não balança e fica perto da tomada é mais rara que vaga na república"), _("vc já achou alguma?"), _("achei uma na biblioteca e não conto pra ninguém. Bom, contei que existe 😅")),
            (_("me chamaram pra viajar em março e a minha resposta foi “quanto?”"), _("é a pergunta certa 😂 Me fala quanto é e eu te falo o dia"), _("era caro. falei que ia ver"), _("convite caro eu recuso na lata. Já inventei prova, vrdd. Agora só digo que não dá")),
        ],
        "co_mentora": [
            (_("Fui procurar um documento e achei uma foto minha com um cabelo horrível"), _("Cuidado. Eu fui atrás de um documento assim e passei a tarde em 2011."), _("E o documento?"), _("O documento eu não achei. Mas eu tinha um corte de cabelo ótimo.")),
            (_("Fui visitar uma tia e só percebi a hora quando acenderam a luz"), _("Então valeu a pena. Visita boa é sair sem ninguém ter olhado o relógio."), _("Ela não me deixou lavar nem um copo"), _("Quem recebe sempre diz que não precisa. Precisa. Da próxima vez, ajude com a louça.")),
        ],
        "co_legado": [
            (_("📷 Comprei uma peça de metal com três furos na feira. Alguma ideia do que é?"), _("Nenhuma ideia. Eu sempre pergunto para que serve a peça e erro."), _("O moço jurou que é de barco"), _("Comprei um negócio de metal que o moço jurou que era de relógio. Está segurando a porta da cozinha.")),
            (_("Meu celular atualizou de madrugada e o despertador mudou de lugar"), _("Sem perguntar nada. Quando mudam um botão, eu reclamo uma semana."), _("Ainda estou no primeiro dia"), _("Depois você se acostuma. E aí reclama se mudarem de volta.")),
        ],
        "co_dev": [
            (_("me deram um mapa pra chegar aqui. juro que parecia uma galinha"), _("kkk fiz um pato pra explicar uma ideia e acharam que era um gráfico"), _("gráfico de quê?"), _("de pato, sei lá. E o pior é que entenderam a ideia msm assim")),
            (_("montei um banquinho e sobrou uma perna"), _("kkk montei uma prateleira. Ela é torta, mas é torta igual dos dois lados"), _("então tá reta"), _("vou usar essa! Lá não tem desfazer, né. Furou, furou 😅")),
        ],
        "co_qualidade": [
            (_("Acabou o filme, acendeu a luz e ninguém levantou. Parecia que faltava um pedaço"), _("Gosto de final em aberto, se foi de propósito. Se acabou o dinheiro, dá para perceber."), _("Esse eu acho que foi o dinheiro"), _("Já saí do cinema e perguntei na bilheteria se faltava um rolo.")),
            (_("Dei um presente que a pessoa já tinha. Da mesma cor"), _("Faltou anotar. Eu anoto o que a pessoa fala em março e entrego em dezembro."), _("E ninguém desconfia?"), _("Em geral ela não lembra que falou. É a melhor parte.")),
        ],
        "co_supervisora": [
            (_("Vim na janela do ônibus e passou um cachorro numa moto"), _("Ah, que beleza. Gosto de olhar a rua sem ter que resolver a rua."), _("De capacete e tudo"), _("Outro dia dois motoristas discutiram por uma vaga e eu nem levantei. Que delícia.")),
            (_("Fui fazer o bolo da minha avó e ela só escreveu “farinha até dizer chega”"), _("A nossa é igual. Está escrito \"farinha até dar o ponto\"."), _("A minha não disse chega"), _("O ponto de quem escreveu não é o meu. Já saiu bolo e já saiu tijolo.")),
        ],
        "co_solicitante": [
            (_("Onde tem broa boa de verdade? A de hoje era só farinha"), _("Tem uma em Magé que vale o desvio! Eu marco as padarias do caminho pela broa."), _("Me passa o endereço"), _("O endereço eu não sei. Sei que é depois da ponte, do lado de um cachorro caramelo.")),
            (_("Fui passear em Niterói e parei para foto, para pastel e para outra foto"), _("Assim que é bom. A passeio eu paro onde eu quiser e ninguém pergunta a que horas chego."), _("Era para ser uma tarde, foi o dia todo"), _("Da última vez parei em cinco lugares. Era uma viagem de quarenta minutos.")),
        ],
        "joice": [
            (_("que música é aquela que faz tururu e depois some? tá na minha cabeça desde cedo"), _("canta aí que eu descubro! Eu canto enquanto desenho. Aí passam três músicas e a folha tá em branco 😅"), _("pelo menos teve show"), _("tem dia que eu quero mesmo é a música. Desenhar é desculpa pra sentar")),
            (_("minha tia falou do meu cabelo antes de falar oi"), _("affs, nem um oi antes? Quando eu mostro uma roupa toda feliz, eu quero uns cinco minutos antes do primeiro palpite"), _("e depois dos cinco?"), _("aí pode falar. Eu mesma pergunto \"tá estranho, né?\" antes de vc abrir a boca")),
        ],
    }
    for _cid, _conversas in _CHAT_PESSOAIS_RECORRENTES.items():
        for _i, (_pergunta, _resposta, _segue, _continuacao) in enumerate(_conversas, 1):
            CHAT_ROTEIROS[_cid].append(_chat_assunto("pessoal_" + str(_i), _pergunta,
                _resposta, _segue, _continuacao, _CHAT_APRESENTACOES[_cid][-1]))

    # O tchau de quem joga reveza na ordem das conversas de cada contato. A resposta da pessoa é a mesma,
    # então ele não pode pedir nem contar nada que peça outra.
    _CHAT_TCHAUS = {
        "developer_ai": (_("fui! depois a gente continua, beleza?"), _("vou comer alguma coisa. até!"), _("minha bateria tá morrendo, fui"), _("deixa eu ir. até mais, Lucas!"), _("valeu pelo papo, Lucas. já tô de saída")),
        "developer_requirements": (_("Deixa eu ir. Um abraço, Emily!"), _("Me chamaram aqui. Valeu por me ouvir, Emily!"), _("Preciso largar esse celular. Beijo!"), _("Vou lá. Até mais tarde!"), _("Fui! Depois eu te escrevo")),
        "developer_coding": (_("Joseph, tô saindo. Depois a gente se fala com calma!"), _("Fui, que a fome bateu aqui"), _("Deixa eu ir. Até mais, Joseph!"), _("Vou tentar dormir cedo hoje. Boa janta, Joseph!"), _("Já vou. Depois a gente continua")),
        "developer_management": (_("Vou liberar a sua agenda. Até!"), _("Vou lá. Um abraço, Robert!"), _("Deixa eu ir, Robert. Até mais!"), _("Deixa eu voltar pras minhas coisas, Robert. Até!"), _("Também vou conferir item por item. Valeu, Robert!")),
        "developer_quality": (_("Tenho que ir. Depois pergunto o resto!"), _("Vou lá. Um beijo, Daiana!"), _("Fui, antes que eu invente outra dúvida"), _("Já vou indo. A gente se fala!"), _("Vou nessa, Daiana. Até mais!")),
        "developer_project": (_("Vou esticar as pernas. Até mais!"), _("Preciso ir, Heitor. Bom descanso!"), _("Deixo você em paz. Até!"), _("Tá na minha hora, Heitor. Um abraço!"), _("Vou comer alguma coisa. A gente se fala!")),
        "developer_security": (_("Preciso ir. Até mais, Mateus!"), _("Vou nessa, Mateus. Até a próxima!"), _("Me distraí aqui, Mateus. A gente se fala depois!"), _("Valeu pelo papo, Mateus. Até mais tarde"), _("Fico por aqui, Mateus. Bom descanso!")),
        "developer_test": (_("Deixa eu ir, César. Até mais!"), _("Preciso comer alguma coisa. Até!"), _("Fui, depois te conto o resto"), _("César, tenho que correr aqui. Falou!"), _("Vou lá. Um abraço, César!")),
        "doutora_1": (_("Não tomo mais o seu tempo, doutora. Até logo."), _("Preciso ir, doutora. Bom descanso."), _("Foi bom falar com a senhora. Até mais!"), _("Vou deixar a senhora descansar. Até mais, doutora."), _("Já vou indo, doutora. Um abraço.")),
        "doutora_2": (_("Bom descanso, doutora. Até a próxima."), _("Preciso ir agora, doutora. Até logo."), _("Vou indo, doutora. A gente se fala."), _("A gente continua na próxima pausa, doutora. Até!"), _("Até logo, doutora. Um abraço.")),
        "st_mentora": (_("Vou encher minha garrafa antes que eu esqueça. Beijo!"), _("Preciso ir, depois te conto mais"), _("Fui! Te mando notícia depois, tá?"), _("Vou nessa. Um beijo, Tainá!"), _("Já vou! Descansa um pouco aí")),
        "st_techlead": (_("Vou indo, Otávio. Bom descanso!"), _("Já tô de saída. Se cuida, Otávio!"), _("Vou nessa, Otávio. A gente se fala!"), _("Vou lá. Um abraço!"), _("Deixa eu largar o celular. Até mais!")),
        "st_mobile": (_("fui, Davi! depois te mando um oi"), _("vou esticar as costas. até!"), _("tenho que ir. falou, Davi!"), _("blz, Davi. vou dar uma folga pro celular"), _("deixa eu ir. um abraço!")),
        "st_qualidade": (_("Valeu, Lorena! Agora vou largar o celular um pouco"), _("Ih, Lorena, já deu minha hora. Beijo!"), _("Fui, que a fome não espera"), _("Vou nessa, Lorena. Um beijo!"), _("Já vou. A gente se fala depois!")),
        "st_ceo": (_("Vou lá, Vinícius. Até mais!"), _("Preciso sair agora. Até depois!"), _("Deixa eu ir. Depois a gente se fala!"), _("Fui! Bom descanso aí"), _("Vou nessa. Um abraço!")),
        "st_estudante": (_("bjs, Bia! te chamo outra hora"), _("vou pôr o celular pra carregar. tchau, Bia!"), _("tenho que ir. bjs, Bia!"), _("vou nessa, Bia. até mais!"), _("deixa eu ir. depois te escrevo")),
        "co_mentora": (_("Vou indo, Valéria. Um beijo!"), _("Valeu, Valéria. Um abraço pra você!"), _("Vou lá. A gente se fala depois!"), _("Vou deixar você descansar. Até mais!"), _("Ih, olha a hora! Até mais, Valéria")),
        "co_legado": (_("Deixa eu ir, Jorge. Mais tarde a gente se fala"), _("Preciso ir. A gente continua depois, Jorge"), _("Um dia desses eu te pago um café, Jorge. Até!"), _("Vou lá. Um abraço, Jorge!"), _("Deixa eu ir. Bom descanso!")),
        "co_dev": (_("fui, Kauã! a gente se fala"), _("vou tomar um ar agora. até!"), _("tenho que ir, pô. falou!"), _("vou sair da frente da tela um pouco. fui, Kauã!"), _("deixa eu ir. depois a gente continua")),
        "co_qualidade": (_("Já vou, Ingrid. Até mais tarde!"), _("Valeu, Ingrid! Vou voltar pro que eu tava fazendo"), _("Deixa eu guardar o celular, Ingrid. Até depois!"), _("Vou lá. A gente se fala!"), _("Chegou gente aqui, Ingrid. Depois a gente continua!")),
        "co_supervisora": (_("Vou te deixar em paz. Até!"), _("Vou indo. Bom descanso pra você!"), _("Ih, me distraí aqui com a conversa. Já vou indo!"), _("Preciso ir, Rosângela. Um beijo!"), _("Vou lá. Depois a gente conversa mais")),
        "co_solicitante": (_("Vou lá. Boa estrada, Edson!"), _("Um abraço, Edson. Se cuida por aí!"), _("Deixa eu ir. Dirige com calma, hein?"), _("Vou nessa, Edson. Um abraço!"), _("Boa viagem, Edson. Até outra hora!")),
        "joice": (_("pera que eu vou gravar esse tururu kkk bjo!"), _("vou comer alguma coisa. até mais tarde!"), _("fui, Joice! se cuida aí"), _("deixa eu arrumar essa bagunça aqui, Joice. bjo!"), _("vou largar o celular um pouco. até!")),
        "npc_roommate": (_("minha bateria tá acabando. depois te mando um áudio, falou!"), _("vou largar o celular. qualquer coisa me grita!"), _("blz, te encontro na cozinha")),
        "saude_npc_recepcao": (_("Vou deixar você descansar. Até!"), _("Pode deixar, Sônia. Na próxima eu te dou um oi!"), _("Sônia, já vou indo. Um abraço pra você!")),
        "saude_npc_ivo": (_("Vou indo, Seu Ivo. Boa sorte para o seu time!"), _("Combinado, Seu Ivo. Quando eu passar por aí dou um oi."), _("Preciso ir, Seu Ivo. Fique bem.")),
        "saude_npc_celia": (_("Vou deixar a senhora descansar. Até logo."), _("Até mais, Dona Célia. Um abraço!"), _("Vou indo que já escrevi demais. Até, Dona Célia!")),
        "st_npc_joana": (_("Já falei demais por hoje kkk até, Joana!"), _("Já vou, Joana. Um beijo!"), _("Agora fiquei com vontade de reler. Fui!")),
        "st_npc_rayane": (_("vou nessa. pedala com cuidado!"), _("fui! nada de digitar na ladeira"), _("tenho que ir. boa volta pra vc!")),
        "st_npc_italo": (_("fui! se passar pelo campus me dá um toque"), _("vou lá. a gente se vê no campus!"), _("tenho que ir. até mais, Ítalo!")),
        "favor_helena": (_("Deixo você em paz. Até mais!"), _("Vou lá. Depois te conto de outra mostra"), _("Preciso ir, professora. Bom descanso!")),
        "favor_nara": (_("Vou nessa, Nara. Até mais tarde!"), _("Fui, depois quero ver mais"), _("Preciso ir. Bom desenho aí!")),
        "favor_sergio": (_("Vou indo, antes que eu compre alguma coisa"), _("Depois eu passo aí pra ver as peças. Até, Sérgio!"), _("Preciso ir. Boas vendas, Sérgio!")),
        "favor_malu": (_("Vou nessa. Bom descanso, Antônio!"), _("Qualquer hora eu apareço aí, Antônio. Até!"), _("Preciso ir. Depois eu apareço na orla")),
        "favor_aline": (_("Beijo, Aline. Mais tarde a gente conversa direito!"), _("Fui! Depois a gente continua"), _("Preciso ir. Bom descanso, Aline!")),
        "favor_bento": (_("Fui! Um carinho no Pingo por mim"), _("Vou lá. Até mais, Bento!"), _("Bom descanso pra vocês dois, Bento. Até mais!")),
        "favor_nina": (_("Vou nessa. Um beijo, Nina!"), _("Nina, me chamaram aqui. Um beijo pra vc!"), _("Preciso ir, depois me conta mais")),
        "favor_nair": (_("Vou indo, Dona Nair. Um abraço."), _("Até logo, Dona Nair. Fique bem."), _("Preciso ir agora. Até mais, Dona Nair!")),
        "favor_lia": (_("Lia, vou deixar você aproveitar seu sossego. Beijo!"), _("Fui, que tem louça me chamando"), _("Preciso ir. Aproveita essa folga!")),
        "favor_guto": (_("bateram na porta aqui. a gente se fala, Guto!"), _("vou lá, depois a gente continua"), _("tenho que ir. até mais, Guto!")),
        "favor_celina": (_("Até mais, Celina. Bom descanso!"), _("Vou lá. Depois comento o que eu vir"), _("Qualquer dia você me indica um, Celina. Até!")),
        "favor_ademar": (_("Vou indo, Seu Ademar. Bom passeio."), _("Guarde a próxima história para mim. Até logo."), _("Preciso ir agora. Até logo, Seu Ademar.")),
        "favor_dora": (_("Vou indo. Bom descanso, Dora!"), _("Depois eu te mando uma foto de como ficou aqui. Até, Dora!"), _("Preciso ir. Depois eu volto")),
        "favor_iara": (_("Um beijo, Iara! Até qualquer hora"), _("Fui, Iara! A gente se fala mais tarde"), _("Preciso ir. Até mais, Iara!")),
        "copa_tomas": (_("Vou nessa. Bom jogo, Tomás!"), _("Fui. Nada de organizar, hein!"), _("Agora eu vou descansar as pernas, Tomás. Valeu!")),
        "copa_danilo": (_("vou te deixar quieto aí, Danilo. valeu!"), _("vou lá. até mais, Danilo!"), _("tenho que ir. boa resenha!")),
        "copa_renato": (_("Valeu pela conversa, Renato. Até a próxima!"), _("Te chamo no privado depois, Renato. Valeu!"), _("Preciso ir. Até mais, Renato!")),
    }
    for _cid, _tchaus in _CHAT_TCHAUS.items():
        for _i, _assunto in enumerate(CHAT_ROTEIROS[_cid]):
            _assunto["opcoes"][1]["texto"] = _tchaus[_i % len(_tchaus)]

    # Aqui a pessoa acabou de perguntar alguma coisa, e o tchau do rodízio sairia sem responder.
    _CHAT_TCHAUS_DO_ASSUNTO = {
        ("developer_management", "apresentacao"): _("Cheguei na hora, sim! Até depois, Robert!"),
        ("developer_quality", "apresentacao"): _("Ele quis saber quem come o bolo que dá errado kkk depois te conto"),
        ("doutora_1", "apresentacao"): _("Dançavam bem demais, doutora! Vou indo, um abraço."),
        ("st_mobile", "apresentacao"): _("voltou sim! vou aproveitar e pôr pra carregar. fui"),
        ("st_qualidade", "apresentacao"): _("Comi a evidência kkk boa leitura, Lorena!"),
        ("st_ceo", "apresentacao"): _("Começou pedindo desculpa pelo incômodo. Depois te conto o resto!"),
        ("co_legado", "apresentacao"): _("Cuida dessa caneca, Jorge! Até mais"),
        ("co_supervisora", "apresentacao"): _("Comi sim! Bom descanso pra você, Rosângela"),
        ("joice", "apresentacao"): _("vermelha! depois me conta se conseguiu fazer a sua. bjo"),
        ("npc_roommate", "apresentacao"): _("era só pra saber do pão kkk tô sem bateria, te falo depois"),
        ("favor_helena", "apresentacao"): _("Foi um quadro pequenininho, professora. Depois eu conto melhor!"),
        ("favor_nara", "apresentacao"): _("Não vi nome nenhum kkk vou nessa, Nara!"),
        ("favor_malu", "apresentacao"): _("Acredito! Guarda meu lugar, Antônio. Até mais!"),
        ("favor_bento", "apresentacao"): _("Olhou sim kkk faz um carinho no Pingo por mim"),
        ("favor_nair", "apresentacao"): _("Vou tentar tirar uma boa, Dona Nair. Um abraço!"),
        ("favor_celina", "apresentacao"): _("Os dois se encontravam na estação. Depois te conto o resto, Celina!"),
        ("favor_ademar", "apresentacao"): _("Lá vem meu ônibus, Seu Ademar. Até a próxima!"),
        ("favor_iara", "apresentacao"): _("Não deu tempo! Se aparecer de novo te mando. Beijo!"),
        ("saude_npc_ivo", "retomada"): _("Então fica só o meu oi de hoje, Seu Ivo. Até mais!"),
        ("favor_aline", "pessoal_2"): _("Não reparei na cor! Na volta eu olho, Aline"),
        ("favor_lia", "pessoal_1"): _("Ficou esquisito demais kkk vou nessa, Lia"),
        ("favor_ademar", "pessoal_2"): _("Era uma comédia nova, Seu Ademar. Depois conto qual!"),
        ("copa_tomas", "retomada"): _("Ih, deixa eu avisar o pessoal que ainda não tá garantido!"),
        ("developer_coding", "semana_3"): _("Pra mim kkk era uma palavra só. Te mostro depois!"),
        ("developer_management", "semana_4"): _("Avisei umas duas horas antes. Valeu, Robert, até mais!"),
        ("doutora_2", "semana_1"): _("Te passo o endereço quando achar aqui, doutora. Até!"),
        ("doutora_2", "semana_8"): _("Mando sim! Até mais, doutora."),
        ("joice", "semana_5"): _("vou aproveitar a chuva pra fazer um café. bjo!"),
        ("st_qualidade", "semana_6"): _("Era tudo um sonho kkk agora vou nessa, beijo!"),
        ("developer_quality", "fato_saude_reg_implantacao"): _("Primeiro vou anotar o que tem que aparecer ali. Até, Daiana!"),
        ("st_qualidade", "fato_st_reg_mvp"): _("Pra mim piorou. Vou lá tentar acertar esse botão de novo kkk"),
        ("st_qualidade", "fato_st_reg_tipos"): _("Pra mim é que não foi kkk vou voltar pra estante"),
        ("st_mentora", "fato_st_reg_criterio"): _("Comecei pelo meio 😅 vou tentar de novo, valeu!"),
        ("st_mentora", "despedida"): _("Bora! Já vai buscar sua água que eu vou pegar a minha. Beijo!"),
        ("st_estudante", "despedida"): _("vou chamar sim, Bia. bjs e boa aula!"),
        ("favor_lia", "despedida"): _("Bora! Te mando umas opções de lugar mais tarde"),
        ("favor_iara", "despedida"): _("Se a luz ficar bonita eu te aviso. Até, Iara!"),
        ("copa_tomas", "despedida"): _("Fechado, vou ver quando tem jogo e te chamo!"),
        ("copa_renato", "despedida"): _("Bora! Depois a gente combina no privado. Valeu, Renato!"),
        ("developer_coding", "pessoal_2"): _("Anotei sim! Agora vou terminar meu banho kkk"),
    }
    for (_cid, _aid), _tchau in _CHAT_TCHAUS_DO_ASSUNTO.items():
        for _assunto in CHAT_ROTEIROS[_cid]:
            if _assunto["id"] == _aid:
                _assunto["opcoes"][1]["texto"] = _tchau
    for _assunto in CHAT_ROTEIROS["developer_project"]:
        if _assunto["id"] == "semana_8":
            _assunto["opcoes"][1]["resposta"] = _("Depois eu te conto por onde andei. Até!")
