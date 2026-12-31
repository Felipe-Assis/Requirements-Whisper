# O alto da Rua da Ladeira: quem aparece por lá e o que acontece. Regras em logic/ladeira.rpy; cenas em
# story/favores/23_robo.rpy (a missão) e story/interiores/ladeira.rpy (o passeio); arte em data/planos_ladeira*.rpy.

init python:
    # Um conhecido por semana, uma vez cada, só no passeio. "ate" é o minuto do dia em que a pessoa já foi embora.
    LADEIRA_VISITANTES = {
        4: {"cid": "co_solicitante", "ate": 15 * 60 + 30},
        5: {"cid": "favor_ademar"},
        6: {"cid": "npc_roommate"},
        7: {"cid": "st_npc_rayane"},
    }

    # O que acontece no largo, por hora do dia. O passeio mostra duas de cada vez, e a semana escolhe quais.
    LADEIRA_COISAS = {
        "manha": (
            _("A porta de ferro da birosca sobe até a metade. Uma mão empurra três cadeiras para fora."),
            _("Alguém lava a escada de fora de cima para baixo e para no meio, porque vem gente subindo."),
            _("Uma senhora desce com duas sacolas vazias e volta duas casas para buscar a terceira."),
        ),
        "tarde": (
            _("Numa cadeira de plástico, uma trança vai ficando pronta. Quem trança e quem é trançada falam mal da mesma novela."),
            _("Uma moto está desmontada em cima de um jornal, com os parafusos em fila."),
            _("No dominó, uma pedra bate na mesa com força. O outro jogador nem pisca."),
        ),
        "dourada": (
            _("As roupas vão saindo dos varais. Uma camiseta amarela fica por último."),
            _("A mesa do dominó andou meio metro para fugir do sol. O jogo é o mesmo."),
            _("A moto pegou. Quem consertou desliga e liga outra vez, só para ouvir."),
        ),
        "noite": (
            _("Na birosca, a televisão passa o jogo sem som, e quem torce narra por cima."),
            _("As cadeiras são empilhadas. Sobra uma, para quem ainda está acabando de comer."),
            _("Alguém rega as plantas da laje no escuro, e pinga na escada."),
        ),
    }

image yasmin neutral = "images/characters/yasmin/neutral.png"
image yasmin positive = "images/characters/yasmin/positive.png"
image yasmin thinking = "images/characters/yasmin/thinking.png"
image yasmin teimando = "images/characters/yasmin/teimando.png"
image yasmin apontando = "images/characters/yasmin/apontando.png"
image yasmin giz = "images/characters/yasmin/giz.png"
image yasmin costas = "images/characters/yasmin/costas.png"
image yasmin costas_apontando = "images/characters/yasmin/costas_apontando.png"
image samuel neutral = "images/characters/samuel/neutral.png"
image samuel thinking = "images/characters/samuel/thinking.png"
image samuel discutindo = "images/characters/samuel/discutindo.png"
image samuel locutor = "images/characters/samuel/locutor.png"
image samuel rindo = "images/characters/samuel/rindo.png"
image samuel tampinha = "images/characters/samuel/tampinha.png"
image samuel costas = "images/characters/samuel/costas.png"
image samuel costas_apontando = "images/characters/samuel/costas_apontando.png"

# O pé da escada não tem pintura própria: é um recorte do largo.
image bg ladeira_escada = ladeira_escada("")
image bg ladeira_escada_dourada = ladeira_escada("_dourada")
