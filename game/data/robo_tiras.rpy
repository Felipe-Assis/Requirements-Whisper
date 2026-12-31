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
                        ("yasmin", _("Aaai, os lápis! Tu consegue pegar aquele ali? Tá rolando!")),
                        ("yasmin", _("Era só três! Peraí… aqui eu boto o três, né? E no outro eu tenho que botar o dois.")))},
                    "quis": {"nome": _("Andar três pisos e parar"), "ordens": (("anda", 3),)},
                    "travar": {"nome": _("Parar e perguntar quanto andar"), "pergunta": _("Andar quanto?"), "falas": (
                        ("yasmin", _("Até a estante, ó. Um, dois… três! Faltou o três.")),
                        ("yasmin", _("Deixa eu botar o dois no outro ANDA também.")))},
                    "conserto": {"texto": _("ANDA x3"), "ordens": (("anda", 3),), "junto": ("anda2",)},
                },
                "pega": {"texto": _("PEGA O POTE DE LÁPIS"), "ordens": (("pega", "coisa"),)},
                "vira": {
                    "texto": _("VIRA"), "botoes": ("literal", "travar", "quis"),
                    "literal": {"nome": _("Dar a volta inteira"), "ordens": (("volta",),), "falas": (
                        ("", _("Você dá a volta inteira e para olhando a estante de novo.")),
                        ("yasmin", _("Hahaha! Rodou tudo! Não, é pro varal, aquele lá fora.")))},
                    "quis": {"nome": _("Virar para a porta"), "ordens": (("vira", "L"),)},
                    "travar": {"nome": _("Parar e perguntar para onde virar"), "pergunta": _("Virar pra onde?"), "falas": (
                        ("yasmin", _("Tá vendo o varal lá fora pela porta? É pra virar pra lá, ó!")),)},
                    "conserto": {"texto": _("VIRA PRO LADO DO VARAL"), "ordens": (("vira", "L"),)},
                },
                "anda2": {
                    "texto": _("ANDA"),
                    "literal": {"nome": _("Andar até bater"), "ordens": (("anda", None),), "falas": (
                        ("", _("Você passa pela mesa e só para na parede.")),
                        ("yasmin", _("Ei, tu já passou da mesa! Volta aqui um pouquinho!")),
                        ("yasmin", _("Era pra andar só dois, ó. Um, dois… aí tu para bem aqui!")))},
                    "quis": {"nome": _("Andar dois pisos e parar"), "ordens": (("anda", 2),)},
                    "travar": {"nome": _("Parar e perguntar quanto andar"), "pergunta": _("Andar quanto?"), "falas": (
                        ("yasmin", _("Ahn? Dois! Ué, eu não botei o dois aqui?")),)},
                    "conserto": {"texto": _("ANDA x2"), "ordens": (("anda", 2),)},
                },
                "bota": {
                    "texto": _("BOTA"), "botoes": ("quis", "literal", "travar"),
                    "literal": {"nome": _("Botar no chão"), "ordens": (("bota", "chao"),), "falas": (
                        ("", _("Você bota o pote no chão, ali mesmo.")),
                        ("yasmin", _("No chão, não! É na mesa.")),
                        ("aline", _("Tá escrito mesa aí?")),
                        ("yasmin", _("Eu ia botar! Ó, agora tá.")))},
                    "quis": {"nome": _("Botar na mesa"), "ordens": (("bota", "mesa"),)},
                    "travar": {"nome": _("Parar e perguntar onde botar"), "pergunta": _("Botar onde?"), "falas": (
                        ("yasmin", _("Na mesa! Hummm… cabe aqui no cantinho.")),)},
                    "conserto": {"texto": _("BOTA NA MESA"), "ordens": (("bota", "mesa"),)},
                },
            },
            "abre": (("aline", _("Faz só o que tá escrito, tá?")),),
            "passadas": (
                {"botao": _("Começar no xis"), "fecha": (
                    ("yasmin", _("Aline, olha lá! Meu robô arrumou a mesa.")),
                    ("aline", _("Ainda falta essa linha aqui da tua lista, ó. Será que outra pessoa consegue também?")),
                    ("bento", (_("Tô no intervalo. Que que é isso no chão?"), _("Cheguei. Que que é isso no chão?"))),
                    ("yasmin", _("É o jogo do robô! Tu quer tentar também, Bento? Agora é tu!")))},
                {"botao": _("Dar a tira para {bento}"), "quem": "bento",
                 "trava": (
                    ("yasmin", _("Ué. Mas contigo deu certo…")),
                    ("bento", _("Eu acabei de chegar. Como é que eu ia saber?")),
                    ("yasmin", _("Aaah, tu tava me ajudando escondido!")),
                    ("", _("{yasmin} ri, puxa a tira para perto e conserta tudo de uma vez."))),
                 "fecha": (
                    ("bento", _("Tá na mesa. Era isso?")),
                    ("yasmin", _("Era! Aline, tu viu? Ninguém falou nada pra ele.")))},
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
                        ("yasmin", _("Pro muro? Hahaha! É pra minha vó!")))},
                    "quis": {"nome": _("Acenar para a janela"), "ordens": (("tchau", "vo"),)},
                    "travar": {"nome": _("Parar e perguntar para quem acenar"), "pergunta": _("Tchau pra quem?"), "falas": (
                        ("yasmin", _("Pra minha vó! Ó ela lá na janela!")),)},
                    "conserto": {"texto": _("DÁ TCHAU PRA VÓ"), "ordens": (("tchau", "vo"),)},
                },
                "se": {
                    "texto": _("SE O PINGO TÁ AÍ, DESVIA"), "confere": True, "botoes": ("quis", "literal", "travar"),
                    "literal": {"nome": _("Dar um passo para trás"), "ordens": (("passo", "tras"),), "segue": 2, "falas": (
                        ("yasmin", _("Ai, pisou na amarelinha! Os pequenos vão me matar.")),
                        ("aline", _("Desviou, ué.")),
                        ("yasmin", _("Pra frente, Aline! É só um pra frente, mas só se o Pingo tiver deitado!")))},
                    "quis": {"nome": _("Dar um passo para a frente"), "ordens": (("se", (("anda", 1),)),)},
                    "travar": {"nome": _("Parar e perguntar por onde desviar"), "pergunta": _("Desviar por onde?"), "falas": (
                        ("yasmin", _("É só um pra frente, mas espera… só se ele tiver deitado, tá?")),)},
                    "conserto": {"texto": _("SE O PINGO TÁ DEITADO: ANDA x1"), "ordens": (("se", (("anda", 1),)),)},
                },
                "vira": {
                    "texto": _("VIRA PRO LADO DO VARAL"),
                    "literal": {"nome": _("Girar apontando os varais"), "ordens": (("volta",),), "segue": 1, "falas": (
                        ("", _("Você aponta um varal, outro varal, mais um, e acaba de frente para a casa rosa. Aí anda até o muro.")),
                        ("yasmin", _("Ei, tu foi parar lá no muro!")),
                        ("yasmin", _("Quanto varal… Vou botar subida, que só tem uma.")))},
                    "quis": {"nome": _("Virar para a subida"), "ordens": (("vira", "L"),)},
                    "travar": {"nome": _("Parar e perguntar qual varal"), "pergunta": _("Qual varal?"), "falas": (
                        ("yasmin", _("Aquele ali, ó! Não, pera… caraca, tem três!")),
                        ("yasmin", _("Ah, já sei! Vou botar que é pro lado da subida, porque subida só tem uma!")))},
                    "conserto": {"texto": _("VIRA PRO LADO DA SUBIDA"), "ordens": (("vira", "L"),)},
                },
                "anda2": {"texto": _("ANDA x4"), "ordens": (("anda", 4),)},
            },
            "abre": (
                ("yasmin", _("É até a birosca. Dessa vez eu botei tudo.")),
                ("samuel", _("Atençããão! Lá vem o robô!"))),
            "passadas": (
                {"botao": _("Começar no xis"), "fecha": (
                    ("samuel", _("Chegou, chegou! Cadê a tampinha um? Ah, tá aqui!")),
                    ("yasmin", _("Gente, a minha vó… Ela lá dando tchau e a gente nem aí!")),
                    ("", _("{yasmin} encaixa um cartão novo depois do primeiro e põe mais uma linha na lista.")))},
                {"botao": _("Voltar pro xis"), "entra": ("tchau", "anda1"), "aceite": "vo", "pausa": True, "fecha": (
                    ("yasmin", _("Vó, tu viu? Esse foi pra senhora!")),
                    ("samuel", _("Mais uma, mais uma!")))},
                {"botao": _("Voltar pro xis"), "pingo": "deitado",
                 "abre": (
                    ("samuel", _("Iiih, deitou bem no meio! Vale, hein, Yasmin!")),
                    ("yasmin", _("Aaah, não vale, Samuca! Quando eu escrevi ele nem tava aqui!")),
                    ("samuel", _("E se fosse uma moto? Ontem tinha uma bem aí!")),
                    ("bento", _("E dali ele não sai."))),
                 "bate": {"entra": ("se", "tchau"), "falas": (
                    ("", _("Você para antes do Pingo. Ele nem abre o olho.")),
                    ("yasmin", _("Isso, aí tu para mesmo! Não pode pisar no Pingo, coitado.")),
                    ("yasmin", _("E se eu botar assim, ó? Se o Pingo tá aí, tu desvia dele!")))},
                 "fecha": (
                    ("yasmin", _("Viu, Samuca? Deu a volta no Pingo.")),
                    ("aline", _("E se outra pessoa tentar, será que consegue também?")),
                    ("bento", _("Segura a guia pra mim, {aline}. Deixa eu ir.")))},
                {"botao": _("Dar a tira para {bento}"), "quem": "bento", "pingo": "deitado",
                 "trava": (
                    ("yasmin", _("Ah, não… Contigo foi!")),
                    ("bento", _("Você já tinha visto. Eu tava chegando com o Pingo.")),
                    ("yasmin", _("Tu me ajudou escondido, né?")),
                    ("", _("{yasmin} puxa a tira para perto e conserta tudo de uma vez."))),
                 "fecha": (
                    ("bento", _("Birosca. Cheguei.")),
                    ("bento", _("Pingo, vem. Vem cá, rapaz.")),
                    ("yasmin", _("Bento, tu vai mais uma vez? Eu juro que dessa vez eu não vou mexer em nada!")))},
                {"botao": _("Fazer a mesma tira"), "pingo": "de_pe", "fecha": (
                    ("samuel", _("Ih, nem deu a volta! Foi reto.")),
                    ("yasmin", _("Hummm… E se ele deitar no meio do caminho?")),
                    ("aline", _("Ih, Yasmin! Aí já vai ter que fazer a versão cinco!")))},
            ),
            "fim": (_("A mesma tira, dois caminhos"), (_("Com o Pingo deitado, o robô dá a volta. Sem ele no caminho, vai direto."), _("Nos dois, chega na birosca."))),
        },
    }
