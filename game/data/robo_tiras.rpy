# "O robô sou eu": as tiras são dado. Outra tira cabe aqui sem mexer na tela nem nas regras (logic/robo.rpy).
#
# Casas: (coluna, linha), com (0, 0) no canto de cima à esquerda. Direções: N é o alto da tela, L a direita.
# Ordens: ("anda", n) ou ("anda", None) até bater; ("vira", "L"); ("volta",) dá a volta inteira; ("passo", "tras")
# anda sem virar; ("pega", coisa); ("bota", lugar ou "chao"); ("tchau", quem ou None); ("se", (ordens)) só vale com
# o Pingo deitado.
# Cartão vago tem três leituras: "literal", "quis" e "travar". "segue" diz quantos cartões a leitura ao pé da letra
# ainda roda antes de alguém interromper; "junto" são os cartões que a Yasmin arruma na mesma hora.
# Passada: o que muda antes de voltar ao xis ("entra", "aceite", "pingo", "quem") e as falas de quando ela termina.
# Texto de fala em par: antes e depois das 17h, quando o Bento sai do trabalho.
# Com "pausa", o jogo devolve a vez à cena antes de seguir; as falas da volta ficam em "abre" da passada seguinte.

define NOME_YASMIN = _("Yasmin")
define yasmin = Character(NOME_YASMIN, color="#F0A35E", image="yasmin")
define NOME_SAMUEL = _("Samuel")
define samuel = Character(NOME_SAMUEL, color="#7FC4D6", image="samuel")
define robo_bilhete = _("O VARAL SUMIU!! A vizinha recolheu a roupa. Agora é pro lado da subida, que ninguém recolhe. Yasmin.")

init python:
    ROBO_TIRAS = {
        "sala": {
            "titulo": _("O robô sou eu"),
            "missao": _("Missão do robô: arrumar a mesa. O pote de lápis está na estante."),
            "quadro": "robo_sala",
            "passo": "walk_tile",
            "grade": (6, 5),
            "inicio": (1, 4), "frente": "N",
            "moveis": {(1, 0): "estante", (3, 2): "mesa", (4, 2): "mesa"},
            "nomes": {"estante": _("a estante"), "mesa": _("a mesa"), "borda": _("a parede")},
            "rumos": {"N": _("o fundo da sala"), "L": _("a porta da rua"), "S": _("a frente da sala"), "O": _("o mural")},
            "coisa": {"onde": "estante", "peca": "robo_pote", "nome": _("o pote de lápis")},
            "pisar": {},
            "aceite": {
                "mesa": (_("os lápis na mesa"), ("coisa", "mesa")),
                "bater": (_("sem bater em nada"), ("nunca", "bateu")),
                "outra": (_("outra pessoa consegue"), ("teve", "outra")),
            },
            "lista": ("mesa", "bater", "outra"),
            "ordem": ("anda1", "pega", "vira", "anda2", "bota"),
            "cartoes": {
                "anda1": {
                    "texto": _("ANDA"),
                    "literal": {"nome": _("Andar até bater"), "ordens": (("anda", None), ("derruba",)), "falas": (
                        ("", _("Você anda até bater na estante. O pote vira e os lápis rolam pelo chão.")),
                        ("yasmin", _("Ei! Os lápis!")),
                        ("yasmin", _("Tá, tá. São três. Só três. E o outro ANDA é dois, já arrumo logo.")))},
                    "quis": {"nome": _("Andar três pisos e parar"), "ordens": (("anda", 3),)},
                    "travar": {"nome": _("Parar e perguntar quanto andar"), "pergunta": _("Andar quanto?"), "falas": (
                        ("yasmin", _("Até a estante, ué! Três. Vou botar o número.")),
                        ("yasmin", _("E o outro ANDA é dois. Já arrumo logo.")))},
                    "conserto": {"texto": _("ANDA x3"), "ordens": (("anda", 3),), "junto": ("anda2",)},
                },
                "pega": {"texto": _("PEGA O POTE DE LÁPIS"), "ordens": (("pega", "coisa"),)},
                "vira": {
                    "texto": _("VIRA"), "botoes": ("literal", "travar", "quis"),
                    "literal": {"nome": _("Dar a volta inteira"), "ordens": (("volta",),), "falas": (
                        ("", _("Você dá a volta inteira e para olhando a estante de novo.")),
                        ("yasmin", _("Não é pra rodar! É pro lado do varal, lá fora.")))},
                    "quis": {"nome": _("Virar para a porta"), "ordens": (("vira", "L"),)},
                    "travar": {"nome": _("Parar e perguntar para onde virar"), "pergunta": _("Virar pra onde?"), "falas": (
                        ("yasmin", _("Pro lado do varal, ó. Dá pra ver daqui, na porta.")),)},
                    "conserto": {"texto": _("VIRA PRO LADO DO VARAL"), "ordens": (("vira", "L"),)},
                },
                "anda2": {
                    "texto": _("ANDA"),
                    "literal": {"nome": _("Andar até bater"), "ordens": (("anda", None),), "falas": (
                        ("", _("Você passa pela mesa e só para na parede.")),
                        ("yasmin", _("A mesa ficou lá atrás!")),
                        ("yasmin", _("Dois. É pra andar dois.")))},
                    "quis": {"nome": _("Andar dois pisos e parar"), "ordens": (("anda", 2),)},
                    "travar": {"nome": _("Parar e perguntar quanto andar"), "pergunta": _("Andar quanto?"), "falas": (
                        ("yasmin", _("De novo isso? Tá. Dois.")),)},
                    "conserto": {"texto": _("ANDA x2"), "ordens": (("anda", 2),)},
                },
                "bota": {
                    "texto": _("BOTA"), "botoes": ("quis", "literal", "travar"),
                    "literal": {"nome": _("Botar no chão"), "ordens": (("bota", "chao"),), "falas": (
                        ("", _("Você bota o pote no chão, ali mesmo.")),
                        ("yasmin", _("No chão, não! Na mesa!")),
                        ("aline", _("Tá escrito mesa aí?")),
                        ("yasmin", _("Agora tá.")))},
                    "quis": {"nome": _("Botar na mesa"), "ordens": (("bota", "mesa"),)},
                    "travar": {"nome": _("Parar e perguntar onde botar"), "pergunta": _("Botar onde?"), "falas": (
                        ("yasmin", _("Na mesa, ué. Peraí que eu escrevo.")),)},
                    "conserto": {"texto": _("BOTA NA MESA"), "ordens": (("bota", "mesa"),)},
                },
            },
            "abre": (("aline", _("Faz só o que tá escrito, tá?")),),
            "passadas": (
                {"botao": _("Começar no xis"), "fecha": (
                    ("yasmin", _("O robô arrumou a mesa!")),
                    ("aline", _("Falta uma linha da tua lista. Outra pessoa consegue?")),
                    ("bento", (_("Tô no intervalo. Que que é isso no chão?"), _("Cheguei. Que que é isso no chão?"))),
                    ("yasmin", _("Um robô. Agora é você.")))},
                {"botao": _("Dar a tira para {bento}"), "quem": "bento",
                 "trava": (
                    ("yasmin", _("Com você funcionou!")),
                    ("bento", _("Eu acabei de chegar. Como é que eu ia saber?")),
                    ("yasmin", _("Tu tava me ajudando escondido.")),
                    ("", _("{yasmin} ri, puxa a tira para perto e conserta tudo de uma vez."))),
                 "fecha": (
                    ("bento", _("Tá na mesa. Era isso?")),
                    ("yasmin", _("Era! E ninguém falou nada!")))},
            ),
            "fim": (_("Outra pessoa conseguiu"), (_("{bento} leu a mesma tira, sem ajuda, e o pote foi parar na mesa."),)),
        },
        "largo": {
            "titulo": _("O robô sou eu"),
            "missao": _("Missão do robô: chegar na birosca."),
            "quadro": "robo_largo",
            "passo": "walk_sidewalk",
            "grade": (6, 5),
            "inicio": (0, 4), "frente": "N",
            "moveis": {(5, 1): "birosca", (5, 2): "birosca"},
            "nomes": {"birosca": _("a birosca"), "borda": _("o muro"), "pingo": _("o Pingo")},
            "rumos": {"N": _("a casa rosa"), "L": _("a subida"), "S": _("o mar"), "O": _("a janela da avó")},
            "coisa": None,
            # O Samuel põe uma tampinha numerada onde cada robô chegou.
            "tampas": True,
            "pisar": {(3, 3): "amarelinha", (4, 3): "amarelinha"},
            "pingo": {"deitado": (3, 2), "de_pe": (5, 4)},
            "avo": 2,
            "aceite": {
                "birosca": (_("chegar na birosca"), ("junto", "birosca")),
                "amarelinha": (_("sem pisar na amarelinha"), ("nunca", "pisou")),
                "outra": (_("outra pessoa consegue"), ("teve", "outra")),
                "vo": (_("a vó recebeu tchau"), ("teve", "vo")),
            },
            "lista": ("birosca", "amarelinha", "outra"),
            "ordem": ("anda1", "vira", "anda2"),
            "cartoes": {
                "anda1": {"texto": _("ANDA x2"), "ordens": (("anda", 2),)},
                "tchau": {
                    "texto": _("DÁ TCHAU"), "botoes": ("literal", "travar", "quis"),
                    "literal": {"nome": _("Acenar para a frente"), "ordens": (("tchau", None),), "falas": (
                        ("", _("Você acena para a frente. Na frente só tem muro.")),
                        ("yasmin", _("Pro muro? É pra minha vó!")))},
                    "quis": {"nome": _("Acenar para a janela"), "ordens": (("tchau", "vo"),)},
                    "travar": {"nome": _("Parar e perguntar para quem acenar"), "pergunta": _("Tchau pra quem?"), "falas": (
                        ("yasmin", _("Pra minha vó, ué! Quem mais tá na janela?")),)},
                    "conserto": {"texto": _("DÁ TCHAU PRA VÓ"), "ordens": (("tchau", "vo"),)},
                },
                "se": {
                    "texto": _("SE O PINGO TÁ AÍ, DESVIA"), "confere": True, "botoes": ("quis", "literal", "travar"),
                    "literal": {"nome": _("Dar um passo para trás"), "ordens": (("passo", "tras"),), "segue": 2, "falas": (
                        ("yasmin", _("Pisou na amarelinha! Os pequenos vão me matar.")),
                        ("aline", _("Desviou, ué.")),
                        ("yasmin", _("É pra frente! Um pra frente, e só se ele tá deitado.")))},
                    "quis": {"nome": _("Dar um passo para a frente"), "ordens": (("se", (("anda", 1),)),)},
                    "travar": {"nome": _("Parar e perguntar por onde desviar"), "pergunta": _("Desviar por onde?"), "falas": (
                        ("yasmin", _("Pela frente. Anda um. Mas só se ele tá deitado.")),)},
                    "conserto": {"texto": _("SE O PINGO TÁ DEITADO: ANDA x1"), "ordens": (("se", (("anda", 1),)),)},
                },
                "vira": {
                    "texto": _("VIRA PRO LADO DO VARAL"),
                    "literal": {"nome": _("Girar apontando os varais"), "ordens": (("volta",),), "segue": 1, "falas": (
                        ("", _("Você aponta um varal, outro varal, mais um, e acaba de frente para a casa rosa. Aí anda até o muro.")),
                        ("yasmin", _("Pra onde tu foi?!")),
                        ("yasmin", _("Aqui tem varal pra todo lado. Subida. Subida só tem uma.")))},
                    "quis": {"nome": _("Virar para a subida"), "ordens": (("vira", "L"),)},
                    "travar": {"nome": _("Parar e perguntar qual varal"), "pergunta": _("Qual varal?"), "falas": (
                        ("yasmin", _("Aquele! Não, pera. Tem três.")),
                        ("yasmin", _("Subida só tem uma. Vou botar subida.")))},
                    "conserto": {"texto": _("VIRA PRO LADO DA SUBIDA"), "ordens": (("vira", "L"),)},
                },
                "anda2": {"texto": _("ANDA x4"), "ordens": (("anda", 4),)},
            },
            "abre": (
                ("yasmin", _("É só chegar na birosca. Tá tudo escrito.")),
                ("samuel", _("Atenção, largo! Vai sair o robô!"))),
            "passadas": (
                {"botao": _("Começar no xis"), "fecha": (
                    ("samuel", _("Chegou! Tampinha número um!")),
                    ("yasmin", _("Pera. E minha vó ficou lá dando tchau pra parede?")),
                    ("", _("{yasmin} encaixa um cartão novo depois do primeiro e põe mais uma linha na lista.")))},
                {"botao": _("Voltar pro xis"), "entra": ("tchau", "anda1"), "aceite": "vo", "pausa": True, "fecha": (
                    ("yasmin", _("Agora sim.")),
                    ("samuel", _("Volta, volta! Quero ver de novo!")))},
                {"botao": _("Voltar pro xis"), "pingo": "deitado",
                 "abre": (
                    ("samuel", _("Ih, deitou! Vale!")),
                    ("yasmin", _("Não vale. Ele chegou depois!")),
                    ("samuel", _("Ontem tinha uma moto bem aqui. Chão muda, ué.")),
                    ("bento", _("E dali ele não sai."))),
                 "bate": {"entra": ("se", "tchau"), "falas": (
                    ("", _("Você para antes do Pingo. Ele nem abre o olho.")),
                    ("yasmin", _("Robô não pisa em bicho.")),
                    ("yasmin", _("Tá. Se ele tá aí, desvia.")))},
                 "fecha": (
                    ("yasmin", _("Deu a volta nele!")),
                    ("aline", _("E com outra pessoa?")),
                    ("bento", _("Segura a guia pra mim, {aline}. Deixa eu ir.")))},
                {"botao": _("Dar a tira para {bento}"), "quem": "bento", "pingo": "deitado",
                 "trava": (
                    ("yasmin", _("Com você funcionou!")),
                    ("bento", _("Você já tinha visto. Eu tava chegando com o Pingo.")),
                    ("yasmin", _("Tu ajudou escondido, né?")),
                    ("", _("{yasmin} puxa a tira para perto e conserta tudo de uma vez."))),
                 "fecha": (
                    ("bento", _("Birosca. Cheguei.")),
                    ("bento", _("Pingo, vem. Vem cá, rapaz.")),
                    ("yasmin", _("Vai de novo! Sem mexer em nada.")))},
                {"botao": _("Fazer a mesma tira"), "pingo": "de_pe", "fecha": (
                    ("samuel", _("Ih. Foi por outro caminho.")),
                    ("yasmin", _("E se ele deitar depois?")),
                    ("aline", _("Aí é a versão cinco.")))},
            ),
            "fim": (_("A mesma tira, dois caminhos"), (_("Com o Pingo deitado, o robô dá a volta. Sem ele no caminho, vai direto."), _("Nos dois, chega na birosca."))),
        },
    }
