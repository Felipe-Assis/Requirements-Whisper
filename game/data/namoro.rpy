# namoro.rpy (dados)
# -------------------------------
# UM CONVITE: programas, horários, lembranças e pendências do encontro com Joice
# -------------------------------
# Regras em logic/namoro.rpy; cenas em story/favores/22_um_convite.rpy.
# Cada lembrança só entra se a condição for verdadeira na partida: ela nunca cita o que não houve.
# Resposta: (texto do jogador, fala dela, pontos do dia de 0 a 2). Nenhuma é castigo.

init -1 python:
    ENCONTRO_AFINIDADE = 10

    ENCONTRO_HORAS = {
        "sabado_tarde": (_("Sábado à tarde"), 16, 50),
        "sabado_noite": (_("Sábado à noite"), 19, 30),
        "domingo_manha": (_("Domingo de manhã"), 9, 40),
    }

    # "base": sempre existe. Os outros abrem pelo que vocês viveram (ver encontro_programas).
    ENCONTRO_PROGRAMAS = {
        "praca": {"titulo": _("Café e caderno na praça"), "desc": _("Dois cafés, um caderno e o banco da sombra."),
                  "horas": ("sabado_tarde", "domingo_manha"), "cg": "encontro_praca"},
        "orla": {"titulo": _("Fim de tarde na orla"), "desc": _("Andar sem destino e parar quando der vontade."),
                 "horas": ("sabado_tarde",), "cg": "encontro_orla"},
        "orla_noite": {"titulo": _("Orla à noite, com uma vela"), "desc": _("A vela que salvou vocês da falta de luz ganha uma segunda função."),
                       "horas": ("sabado_noite",), "cg": "encontro_orla_noite"},
        "cinema": {"titulo": _("Uma sessão no cineclube"), "desc": _("Um filme curto, pipoca grande e conversa na saída."),
                   "horas": ("sabado_noite",), "cg": "encontro_cinema"},
        "casa": {"titulo": _("Tarde na casa dela"), "desc": _("Sofá, música baixa e o caderno que quase ninguém vê."),
                 "horas": ("sabado_tarde",), "cg": "encontro_casa"},
        "mostra": {"titulo": _("Os desenhos na galeria"), "desc": _("Ver o trabalho dela na parede, como quem não conhece a artista."),
                   "horas": ("sabado_tarde", "domingo_manha"), "cg": "encontro_mostra"},
    }

    # Objeto que o jogador pode levar: (nome, fala dela ao ver). "nada" sempre existe.
    ENCONTRO_OBJETOS = {
        "nada": (_("Ir de mãos livres"), _("Veio de mãos livres? Ótimo. Então segura isso aqui, que eu trouxe coisa demais.")),
        "caneta": (_("A caneta que vocês dividiram"), _("A caneta! Ela já me salvou uma vez. Hoje eu vou desenhar com ela, só pra ela saber que é da casa.")),
        "lapis": (_("Um lápis da cor que você escolheu"), _("Você lembrou da cor! Eu ainda misturo ela quando o desenho fica sério demais.")),
        "fotos": (_("Uma cópia das fotos do campus"), _("Olha o nosso banco! Eu passo por ele e até hoje fico procurando o ângulo.")),
        "bilhete": (_("O bilhete que ela escreveu"), _("Você guardou? Eu escrevi aquilo três vezes! Essa era a versão com menos ponto de exclamação.")),
        "sopa": (_("Um pote da sopa de quinta"), _("Você trouxe sopa pra um encontro! Eu nunca me senti tão compreendida.")),
        "vela": (_("Uma vela e uma caixa de fósforos"), _("Vela e fósforo! Agora pode até faltar luz.")),
    }
    # Look de Joice no encontro, pela cor que você escolheu (joice_cor); sem cor, "preto". "roupa" é o prefixo das poses
    # ("joice passeio_neutral"); "cgs" aponta as ilustrações que já existiam com aquela roupa, e as outras se chamam
    # <base>_<look>. Só o vermelho é roupa nova. A descrição usada para gerar a arte está em tools/arte/looks_encontro.py.
    ENCONTRO_LOOKS = {
        "preto": {"roupa": "casual_preto", "cgs": {}, "repara": None,
                  "fala": _("Eu troquei de roupa quatro vezes e voltei pra primeira. Preto nunca me deixou na mão.")},
        "amarelo": {"roupa": "passeio", "cgs": {c: c for c in ("encontro_praca", "encontro_orla", "encontro_orla_noite", "encontro_mostra", "encontro_sim")},
                    "repara": _("{i}O vestido é amarelo, a cor que você disse que era a sua.{/i}"),
                    "fala": _("Perguntei e fiz cara de quem não queria nada. Enganei bem?")},
        "vermelho": {"roupa": "vermelho", "cgs": {}, "repara": _("{i}O vestido é vermelho. Foi a cor que você respondeu.{/i}"),
                     "fala": _("Quase troquei umas três vezes. Aí pensei: não, foi você que escolheu.")},
        "azul": {"roupa": "praia", "cgs": {}, "repara": _("{i}A camisa é listrada de azul, a cor que você respondeu.{/i}"),
                 "fala": _("Revirei o armário inteiro atrás dessa camisa, e ela tava no varal!")},
        "rosa": {"roupa": "celebracao", "cgs": {"encontro_cinema": "encontro_cinema", "encontro_sim": "encontro_sim_cinema"},
                 "repara": _("{i}O vestido é rosa, com uma flor no ombro. Rosa, como você respondeu.{/i}"),
                 "fala": _("Exagerei? A vizinha perguntou de quem era o casamento.")},
        # A roupa de todo dia no campus, em poses sem o caderno no braço.
        "marrom": {"roupa": "campus_livre", "cgs": {}, "repara": _("{i}A blusa é marrom, a cor que você respondeu. É a mesma de todo dia no campus.{/i}"),
                   "fala": _("Tinha três vestidos em cima da cama. Aí lembrei que você falou marrom. Vim de mim mesma.")},
    }
    ENCONTRO_CORES = {"azul": _("azul"), "vermelho": _("vermelha"), "amarelo": _("amarela"), "rosa": _("rosa"), "marrom": _("marrom")}

    # (id, fala, respostas), da mais marcante para a mais leve. Condições em logic/namoro.rpy.
    ENCONTRO_LEMBRANCAS = [
        ("abraco", _("Sabe aquele abraço, na semana que tava tudo pesado? Naquele dia eu voltei pra casa mais devagar, de propósito."), [
            (_("Eu também lembro. Precisava dele."), _("Eu percebi. Fiquei com medo de soltar cedo demais."), 2),
            (_("Você abraça bem."), _("Treino com travesseiro. Mentira. Um pouco."), 2)]),
        ("concurso_foi", _("Quando a peça entrou no salão, eu te procurei antes de olhar pra ela. Só depois eu fui ver se a costura tinha aguentado."), [
            (_("A costura aguentou. Você também."), _("Pera. Deixa eu guardar essa frase. Pronto, guardei."), 2),
            (_("Meu coração estava mais rápido que o seu."), _("Impossível. O meu tava quase saindo pela boca."), 2)]),
        ("concurso_relato", _("No dia da apresentação você não foi, mas quis ouvir tudo depois. Eu levei até os dois desenhos, lembra?"), [
            (_("Eu queria ter estado lá."), _("Eu sei. Te contar depois foi quase um segundo desfile."), 2),
            (_("O desenho antigo era importante."), _("Era! Até que enfim alguém entende."), 2)]),
        ("versoes", _("Lembra do desenho que encolheu? Ainda abro a cópia de vez em quando. Pra lembrar que você ficou comigo até a gente achar o desenho de novo."), [
            (_("Você teria achado o arquivo sem mim."), _("Teria. Chorando. Com você, foi rindo."), 2),
            (_("E a cópia continua funcionando?"), _("Testei hoje cedo. Quem testa cópia antes de um encontro? Eu. Oi."), 2)]),
        ("pagina", _("Ontem uma moça comprou um desenho pela página e escreveu 'achei você fácil'. Fácil! Eu lembrei da gente brigando com a sombra na foto."), [
            (_("A sombra perdeu."), _("Perdeu feio. Eu devia ter guardado a foto pra rir da cara dela."), 2),
            (_("O nome na página é o seu. O mérito também."), _("Tá. Hoje eu vou aceitar esse elogio inteiro, sem devolver metade."), 2)]),
        ("sopa", _("Sabe o Guto? Agora ele faz a conta da sopa no papel antes de cobrar. Diz que aprendeu com a gente."), [
            (_("A gente faz uma boa dupla."), _("Faz, né? Eu reparei primeiro. Tava só esperando você."), 2),
            (_("Você teve paciência com aquela planilha."), _("Paciência? Com ela, nenhuma. Fiquei pela companhia."), 2)]),
        ("camisas", _("Eu vi o Danilo com a 23 na quinta. Ele foi explicar a conta da metade de dez pra uma pessoa no ônibus, e a pessoa desceu!"), [
            (_("Desceu convencida?"), _("Desceu antes do ponto dela, eu acho."), 2),
            (_("Foi você que bordou o código na camisa dele?"), _("Fui! A6, por dentro da barra. Tem um pontinho torto que só eu sei onde tá. Quer dizer, agora você também."), 2)]),
        ("plaquinha", _("Lembra do teste da plaquinha do Pingo? O Bento sabia que era teste, tava a dez metros e veio correndo assim mesmo!"), [
            (_("Ele nem esperou eu desligar."), _("É o melhor sistema que a gente já fez. Tem latido de confirmação."), 2),
            (_("Você viu a cara do Bento quando o telefone tocou?"), _("Vi. Eu sabia que era só um teste e mesmo assim quase chorei."), 2)]),
        ("pilha", _("Sabe a pilha de louça, na mesa do campus? Eu falei que parei porque tava bonita. Parei porque ia cair."), [
            (_("Eu sabia."), _("Sabia e não falou nada? Que pessoa boa."), 2),
            (_("Era bonita mesmo assim."), _("Era, né? Por uns três segundos foi a minha melhor obra."), 2)]),
        ("campus", _("Tem um banco no campus que eu só reparo por causa das nossas fotos. Antes era só um lugar pra largar a pasta."), [
            (_("Também comecei a reparar no remendo."), _("Pois é! Consertaram o banco e só fui reparar naquele dia."), 2),
            (_("Você acha ângulo em tudo."), _("É vício! Tô achando um agora. Fica aí."), 2)]),
        ("foto", _("Aquele retrato que a gente fez ficou comigo. É a única foto que eu não tô segurando um trabalho."), [
            (_("Você estava à vontade."), _("Tava. Com você eu fico. É até suspeito."), 2),
            (_("Posso tirar outra hoje?"), _("Pode, mas uma só. O resto a gente guarda sem foto."), 1)]),
        ("gato", _("O gato do jardim dormiu no meu capacho ontem. Eu contei pra ele que ia sair com você, e ele bocejou."), [
            (_("Bocejo é aprovação."), _("Foi o que eu decidi também!"), 2),
            (_("Ele merece um relatório depois."), _("Vai receber, com sachê e tudo."), 2)]),
        ("lanterna", _("Eu nunca torci pra faltar luz. Mas depois daquela noite eu olho pra lâmpada com um pouquinho de esperança."), [
            (_("Eu ainda sei onde você guarda a vela."), _("Essa é a coisa mais romântica que alguém já me disse sobre uma vela!"), 2),
            (_("Você desenhou quase sem olhar para o papel."), _("E a arara ficou com cara de visita! Foi o meu melhor retrato de móvel."), 2)]),
        ("bagunca", _("Lembra do primeiro desenho que eu te mostrei? Você me contou onde o seu olho parou, em vez de só dizer que tava bonito. Eu anotei."), [
            (_("Você queria destacar a cintura."), _("Você lembra! Eu ia perguntar, mas fiquei com medo da resposta."), 2),
            (_("Não lembro o detalhe. Me conta de novo?"), _("Conto! Era a linha da cintura, e o ombro não deixava. Que bom que você pergunta."), 1)]),
        ("mensagem_prazo", _("Sabe a mensagem do prazo, que você me ajudou a ensaiar? Eu uso até hoje! Só mudo o nome da pessoa e mando."), [
            (_("Então virou modelo."), _("Virou! Tá salvo como 'coragem, versão curta'."), 2),
            (_("Você só precisava de alguém ouvindo."), _("Precisava. E foi você. Repara que eu continuo te escolhendo."), 2)]),
        ("silencio", _("Eu gosto de ficar sem assunto com você. A gente nem precisa inventar um."), [
            (_("Quer testar agora?"), _("Quero, vai! Pronto, passou, eu ri."), 2),
            (_("Com você o silêncio não pesa."), _("Não pesa nada. Dá até pra dobrar e guardar no bolso."), 2)]),
        ("estagio", _("Eu fiquei pensando naquilo que você me contou do estágio, sobre ‘[encontro_fato!t]’. Do jeito que você conta, eu já fico do lado de quem usa a tela."), [
            (_("Você faz boas perguntas sobre isso."), _("É que eu faço roupa, né? É quase a mesma coisa, tem que caber na pessoa."), 2),
            (_("Hoje eu não queria falar de estágio."), _("Nem eu! Falei só pra você saber que eu escuto."), 1)]),
        ("mensagens", _("Fiquei nervosa de vir, acredita? Por mensagem ainda dá tempo de pensar."), [
            (_("Pode pensar. Eu espero."), _("Por mensagem você também espera. Eu vejo os três pontinhos sumirem."), 2),
            (_("Quer me mandar mensagem daqui?"), _("Quero. Pera... Pronto, mandei um oi. Agora sim, tô em casa."), 2)]),
    ]

    # Onde há três respostas, cada uma tem até 40 letras: em duas linhas, a lista cobre o rosto dela.
    # Pendência: (id, fala). O jogador pode reparar ali mesmo; a primeira que valer entra na conversa.
    ENCONTRO_PENDENCIAS = [
        ("concurso_joice", _("Posso falar uma coisa? Você tinha ficado de me ajudar a ver a peça andando, e eu acabei vendo sozinha, com o celular apoiado num vaso.")),
        ("versoes_joice", _("Posso falar uma coisa? A gente ia testar se a cópia dos desenhos voltava. Eu não testei, fiquei só olhando pro botão.")),
        ("pagina_joice", _("Posso falar uma coisa? A página dos desenhos parou no meio. Eu abro, vejo a foto torta e fecho. Eu achei que a gente ia terminar.")),
        ("campus_avesso", _("Posso falar uma coisa? As fotos do campus ficaram pela metade. Outro dia eu passei no banco, e ele tava lá, esperando.")),
        ("foto_joice", _("Posso falar uma coisa? A gente começou a escolher um retrato meu e não voltou no assunto. A moldura tá virada pra parede.")),
        ("conta_sopa", _("Posso falar uma coisa? O Guto me perguntou da conta da sopa. Eu disse que você ia voltar, e ele guardou um lugar na mesa, com guardanapo e tudo.")),
        ("camisas", _("Posso falar uma coisa? O time do Danilo ficou esperando a lista das camisas, e eu inventei que era suspense.")),
        ("plaquinha", _("Posso falar uma coisa? O Pingo ainda tá com a coleira sem plaquinha. O Bento escreveu o telefone num papel e colou com fita.")),
        ("recusou", _("Faz um tempo que eu te chamei pra uma coisa, e você não podia. Tudo bem! Só não te chamei de novo porque fiquei com vergonha de insistir.")),
        ("sumiu", _("Você some um pouco, sabia? A gente se fala por mensagem, e quando eu digo 'vem', fica pra semana que vem.")),
    ]
    ENCONTRO_REPARAR = [
        (_("Desculpa por ter deixado isso no ar."), _("Obrigada por não inventar desculpa. Eu já tinha até escolhido uma pra você."), 2, True),
        (_("Eu me enrolei e devia ter te avisado."), _("Entendi. Da próxima, manda um 'me enrolei'. Eu aceito mensagem de duas palavras."), 1, True),
        (_("Podemos falar disso outro dia?"), _("Pode ser. Eu só precisava te dizer isso. Pronto, falei."), 0, False),
    ]

    # O que vocês fazem no terceiro momento: (narração, fala, respostas).
    ENCONTRO_ATIVIDADES = {
        "praca": (_("{i}Ela arranca duas folhas do caderno e explica a regra: cada um desenha o outro sem olhar para o papel.{/i}"),
                  _("Não vale espiar, e não vale consertar depois!"), [
                      (_("Olhar só para ela, como manda a regra"), _("Você nem piscou! Olha isso, me deu três olhos. Eu tô ótima."), 2),
                      (_("Começar pelo cabelo, a parte difícil"), _("Começou pelo cabelo! Que coragem. Virou uma nuvem com brinco. Vou guardar."), 2),
                      (_("Espiar o papel só um pouquinho"), _("Eu vi! Isso é trapaça! Esse nariz ficou bom demais pra ser honesto."), 1)]),
        "orla": (_("{i}O sol já está baixo. Ela tira a sandália e anda na beira, onde a água quase alcança.{/i}"),
                 _("Quem se molhar primeiro paga o milho!"), [
                     (_("Andar do lado dela, no mesmo passo"), _("Você diminuiu o passo! Ninguém faz isso. Eu ando devagar porque fico olhando pra tudo."), 2),
                     (_("Desafiar a onda"), _("Perdeu! Perdeu bonito! Eu pago o milho mesmo assim, de pena."), 2),
                     (_("Ficar no calçadão, com o tênis seco"), _("Tá bom. Eu vou contando daqui como tá a água. Fria... fria... muito fria!"), 1)]),
        "orla_noite": (_("{i}Vocês sentam perto do muro, fora do vento. Ela acende a vela, protege a chama com o caderno e vira a parede de pedra num palco.{/i}"),
                       _("Vai, uma sombra de cada vez. A outra pessoa tem que adivinhar."), [
                           (_("Fazer um gato com a sombra"), _("É um gato! Olha a orelha! Até parece que tá com preguiça de escutar a gente."), 2),
                           (_("Pedir que ela comece"), _("Era um vestido! Tá, parecia um abajur. Mas um abajur com movimento."), 2),
                           (_("Cuidar para o vento não apagar a vela"), _("É, alguém tem que cuidar da parte técnica. Mas depois eu quero a minha sombra!"), 1)]),
        "cinema": (_("{i}A luz apaga. No meio do filme, ela chega perto para comentar o figurino e esquece de voltar para o lugar.{/i}"),
                   _("Aquele casaco não era da época. Tá, parei. Mas não era!"), [
                       (_("Pedir que ela explique o casaco na saída"), _("Você que pediu! Agora são vinte minutos de casaco, sem intervalo."), 2),
                       (_("Dividir a pipoca e ficar ali"), _("Você deixou o fundo do balde pra mim, eu vi. O fundo é a melhor parte!"), 2),
                       (_("Dizer que você perdeu a cena"), _("Era a cena do beijo! Depois eu conto. Ou não."), 1)]),
        "casa": (_("{i}Ela abre no tapete um caderno sem etiqueta. São desenhos que não viraram peça, nem página, nem trabalho.{/i}"),
                 _("Esse quase ninguém vê. Os desenhos não tão prontos, e é por isso que eu gosto deles."), [
                     (_("Virar as páginas e perguntar de uma"), _("Essa é a janela da casa da minha avó. E você foi parar logo nela! Que olho."), 2),
                     (_("Dizer qual você penduraria na parede"), _("Esse? Eu ia arrancar esse! Tá, agora ele fica."), 2),
                     (_("Sugerir que ela publique os desenhos"), _("Hoje não. Hoje eles são só nossos."), 1)]),
        "mostra": (_("{i}Dois desenhos dela dividem a parede com os de outras pessoas. Ela para a três passos e finge que está lendo a placa.{/i}"),
                   _("Finge que não me conhece e fala o que tá vendo. Mas não vale 'bonito'!"), [
                       (_("Dizer o que o desenho faz você sentir"), _("Pera, fala de novo, mais devagar? Eu quero lembrar disso da próxima vez que me der vontade de rasgar um."), 2),
                       (_("Perguntar à 'moça' se conhece a artista"), _("Conheço de vista. Dizem que ela é ótima, mas chega atrasada."), 2),
                       (_("Dizer que é bonito"), _("Eu falei que não valia 'bonito'! Mas você falou com uma cara tão boa que eu vou aceitar."), 1)]),
    }

    # Conversa final, pelo clima construído (logic/namoro.rpy: encontro_clima).
    ENCONTRO_FALAS_FINAIS = {
        "perto": [_("Eu ensaiei uma coisa no espelho, e a frase era ótima, mas sumiu."), _("Então vai a que sobrou: eu gosto de você. E não é só de ter você por perto, não.")],
        "leve": [_("Hoje foi bom. Sabe quando é tão bom que a gente percebe na hora?"), _("Fiquei com vontade de saber como é o próximo.")],
        "calma": [_("Eu me diverti! E ainda tô te conhecendo, sabe?"), _("Não queria fingir que eu já sei tudo.")],
    }

    # O ponto de ônibus, depois do "sim": uma fala pelo programa do dia.
    ENCONTRO_PONTO_FALAS = {
        "praca": _("Vou botar o desenho que você fez de mim na geladeira. Ninguém tira."),
        "orla": _("Tem areia no meu pé até agora."),
        "orla_noite": _("Meu caderno ficou cheirando a vela. Adorei."),
        "cinema": _("Ainda tô pensando naquele casaco. Não era da época, tô te falando."),
        "casa": _("Era só te levar até o portão e eu vim parar no ponto. Olha o nível."),
        "mostra": _("Eu li aquela plaquinha umas seis vezes, de nervoso. Não sei o que tava escrito."),
    }
    # Enquanto o próximo ônibus não vem: a primeira lembrança que ainda não entrou em nenhum encontro.
    ENCONTRO_PONTO_LEMBRANCAS = {
        "lanterna": _("Sabe aquela noite sem luz lá em casa? Eu quase te beijei. Aí fiquei falando da arara."),
        "abraco": _("Lembra daquele abraço? Fui embora pensando nele."),
        "concurso_foi": _("No dia do concurso eu te procurei antes de olhar a peça. Você nem viu."),
        "concurso_relato": _("Você quis saber até do botão da peça. Ninguém pergunta do botão."),
        "versoes": _("No dia que o desenho encolheu eu ia chorar. Aí você ficou."),
        "pagina": _("Quando alguém compra um desenho, eu já penso em te contar."),
        "sopa": _("Eu ia na sopa do Guto por sua causa, tá? A sopa também é boa."),
        "camisas": _("Tem um fio torto na 23 do Danilo. Foi porque chegou mensagem sua bem na hora."),
        "plaquinha": _("Se eu contar pro Bento que a gente tá junto, até o Pingo vai ficar sabendo."),
        "pilha": _("Ainda penso naquela pilha de louça. Ia cair, tá? Eu é que não quis ver."),
        "campus": _("Das fotos do campus, a minha preferida é a torta. Você sabe qual."),
        "foto": _("Aquele retrato que a gente fez tá do lado da minha cama. Pronto, falei."),
        "gato": _("Preciso contar pro gato do jardim. Ele vai bocejar na minha cara."),
        "bagunca": _("Na primeira semana você quis saber do meu desenho. Não foi ‘que lindo’ e tchau."),
        "mensagem_prazo": _("Ensaiei o que eu ia te dizer hoje, igual àquela mensagem do prazo. Não usei nada."),
        "silencio": _("Gosto que com você eu posso ficar quieta."),
        "estagio": _("Naquele dia que você me contou do estágio, eu fui embora pensando nisso. Mentira. Em você."),
        "mensagens": _("Eu apago umas três mensagens antes de te mandar uma. Agora você sabe."),
    }
    # Ilustração do beijo pela roupa do encontro. Roupa nova: uma linha aqui e os dois quadros em CGS.
    BEIJO_CGS = {"passeio": "beijo_passeio", "celebracao": "beijo_cinema", "casual_preto": "beijo_preto",
                 "vermelho": "beijo_vermelho", "praia": "beijo_azul", "campus_livre": "beijo_marrom"}

    # Mensagens e reações de quem está namorando. Uma por fim de semana, na ordem.
    NAMORO_REACOES = {
        "saude": ("developer_requirements", [_("Você tá cantarolando desde cedo. Alguma novidade?"), _("Eu sabia! Quer dizer, não sabia, mas fiquei feliz! Ela gosta de café?")]),
        "startup": ("st_mentora", [_("Até te vi sorrindo na reunião. O que houve?"), _("Ah! Que notícia boa! Pode continuar sorrindo, que isso não atrasa entrega nenhuma.")]),
        "corporativo": ("co_mentora", [_("Consta aqui que você assobiou no elevador. Vai querer registrar o motivo?"), _("Namoro. Entendi. Esse chamado eu fecho como resolvido, com satisfação alta.")]),
    }
