# joguinhos.rpy
# -------------------------------
# JOGUINHOS: o que fica salvo, quem joga, quem convida e os textos
# -------------------------------
# Os números dos outros não são salvos: saem de RECORDES, da rota e da semana.

# Quais jogos a pessoa já baixou: "louca", "frescobol" e "pombo".
default jogos_tem = set()
default jogos_de = None  # contato que mandou o primeiro jogo baixado
# "louca" e "pombo" guardam os pontos. "frescobol:<contato>" guarda (pontos, seguidas) da dupla.
default jogos_recorde = {}
default jogos_conversas = set()
# Já sabe de quem é o apelido da rota.
default jogos_segredo = False
default leo_revanche = None
default louca_sabe_leo = False
default louca_rodadas = 0
default louca_altura = 0
# A última partida desta visita ao aplicativo, ou None se nenhuma começou.
default jogos_ultima = None
# Ajudas que aparecem uma vez só, e as escolhas da pessoa.
default jogos_dicas = set()
default jogos_som = True
default jogos_dupla = "npc_roommate"
# O epílogo liga isto antes de abrir a tabela no quarto: o Rafa aparece com 730.
default jogos_epilogo = False

define jogos.ORDEM = ("louca", "frescobol", "pombo")
define jogos.NOMES = dict(louca=_("Cabe Mais Um"), frescobol=_("Frescobol"), pombo=_("Xô, Pombo!"))
define jogos.COMECO = dict(louca=3, frescobol=4, pombo=5)

# Quem manda cada jogo e o que escreveu.
define jogos.CONVITE = dict(
    louca=dict(todas=("npc_roommate", (_("baixa esse jogo aqui q eu preciso reclamar com alguém"),))),
    frescobol=dict(
        saude=("developer_ai", (_("e aí, bora de frescobol? no celular, calma 😅"),
            _("é de dupla, a bola não pode cair. chamei o Robert e ele perguntou q horas"))),
        startup=("st_ceo", (_("Meu, preciso de uma dupla. É frescobol, no celular"),
            _("Sou de Campinas, meu, não tem praia. Jogo no ônibus mesmo. Já tentei com a Tainá e a gente fez três trocas. Três!"))),
        corporativo=("co_dev", (_("fala. preciso de alguém pra testar uma parada"),
            _("é frescobol. joguei com o Jorge, ele segura o celular com as duas mãos e conta em voz alta")))),
    pombo=dict(
        saude=("developer_coding", (_("Fiz uma besteira. Baixei um jogo de pombo."),)),
        startup=("st_estudante", (_("Égua, olha esse jogo. É pombo querendo roubar pão na chapa 😂"),)),
        corporativo=("co_solicitante", (_("Fala! Achei um jogo que roda sem sinal. Isso é raro"),))))

# Seis posições, das semanas 3 a 8. None é quem ainda não aparece.
#   quem: contatos que precisam estar no celular, salvo quando "exige" diz outra regra.
#   parou: semanas em que o número fica igual e só a data envelhece.
define jogos.RECORDES = dict(
    louca=dict(
        todas=[
            dict(quem=("npc_roommate",), exige="sempre", pontos=(720,) * 6, sabendo=(510,) * 6, epilogo=730),
            dict(quem=("leo",), mostra=_("Léo"), exige="leo", pontos=(720,) * 6)],
        saude=[
            dict(quem=("developer_test",), pontos=(None, 640, 980, 980, 1010, 1050)),
            dict(quem=("saude_npc_recepcao",), pontos=(None, 760, 1120, 1240, 1310, 1340)),
            dict(quem=("developer_management",), pontos=(None, 0, 0, 0, 0, 30))],
        startup=[
            dict(quem=("st_mobile",), pontos=(None, 890, 890, 1010, 1010, 1160), parou=(5,)),
            dict(quem=("st_npc_rayane",), pontos=(None, 820, 1090, 1180, 1290, 1340)),
            dict(quem=("st_qualidade",), pontos=(None, 310, 420, 480, 520, 560))],
        corporativo=[
            dict(quem=("co_dev",), pontos=(None, None, 870, 1040, 1040, 1100), parou=(7,)),
            dict(quem=("co_solicitante",), pontos=(None, 430, 430, 1310, 1310, 1340)),
            dict(quem=("co_supervisora",), pontos=(None, None, 350, 350, 350, 610))]),
    frescobol=dict(
        todas=[],
        saude=[
            dict(quem=("doutora_1", "doutora_2"), mostra=_("Michelle e Nathalia"), parou=(6,),
                pontos=(None, 260, 720, 720, 1080, 1620), seguidas=(None, 6, 21, 21, 34, 50)),
            dict(quem=("developer_ai", "developer_management"),
                pontos=(None, None, 230, 410, 410, 520), seguidas=(None, None, 5, 11, 11, 15))],
        startup=[
            dict(quem=("st_techlead",), mostra=_("Otávio e filha"), quando=_("na sexta"),
                pontos=(None, 540, 760, 900, 960, 1240), seguidas=(None, 16, 22, 27, 29, 38)),
            dict(quem=("st_ceo", "st_mentora"),
                pontos=(None, 150, 300, 300, 690, 690), seguidas=(None, 3, 7, 7, 20, 20))],
        corporativo=[
            dict(quem=("co_supervisora", "co_solicitante"),
                pontos=(None, 230, 360, 360, 1010, 1390), seguidas=(None, 5, 9, 9, 31, 42)),
            dict(quem=("co_dev", "co_legado"), parou=(7,),
                pontos=(None, 480, 700, 880, 880, 1330), seguidas=(None, 14, 20, 25, 25, 40))]),
    pombo=dict(
        todas=[
            # O Pingo é o cachorro do Bento: abriu uma rodada com a pata.
            dict(quem=("pingo",), mostra=_("Pingo"), exige="favor_bento", quando=_("uma vez só"), cao=True,
                pontos=(None, None, 10, 10, 10, 10))],
        saude=[
            dict(quem=("saude_npc_ivo",), apelido="SOMBRA BOA", quando=_("de manhã"), pontos=(None, None, 1120, 1310, 1480, 1560)),
            dict(quem=("developer_coding",), pontos=(None, None, 1010, 1010, 1100, 1100)),
            dict(quem=("developer_ai",), pontos=(None, None, 760, 830, 830, 900))],
        startup=[
            dict(quem=("st_npc_joana",), apelido="NO DOBRO", pontos=(None, None, 1390, 1535, 1680, 1800)),
            dict(quem=("st_estudante",), pontos=(None, None, 880, 880, 960, 1190)),
            dict(quem=("st_techlead",), quando=_("ontem, 20h58"), pontos=(None, None, 790, 790, 870, 870))],
        corporativo=[
            dict(quem=("co_qualidade",), apelido="TIA NEIDE", quando=_("ontem, 23h10"), pontos=(None, None, 1480, 1760, 1760, 1760)),
            dict(quem=("co_solicitante",), pontos=(None, None, 920, 1130, 1130, 1180)),
            dict(quem=("co_legado",), pontos=(None, None, 430, 520, 520, 560))]))

# Com quem se joga Frescobol: três por rota, e quem você já conhece pela cidade.
define jogos.DUPLAS = dict(
    saude=("npc_roommate", "developer_management", "developer_ai"),
    startup=("npc_roommate", "st_estudante", "st_ceo"),
    corporativo=("npc_roommate", "co_qualidade", "co_dev"),
    cidade=("favor_lia", "favor_guto", "copa_danilo", "joice"))
# jeito: as regras de quem devolve a bola, em PAR (frescobol.rpy).
define jogos.PARCEIRO = dict(
    npc_roommate=("lia", _("Conversa no meio da rodada")),
    developer_management=("lia", _("Bate sempre igual")),
    developer_ai=("guto", _("Inventa efeito e ri")),
    st_estudante=("guto", _("Corre atrás de tudo")),
    st_ceo=("danilo", _("Bate forte e pede desculpa")),
    co_qualidade=("lia", _("Devolve no mesmo lugar")),
    co_dev=("danilo", _("Acelera sem perceber")),
    favor_lia=("lia", _("Pergunta antes de sacar")),
    favor_guto=("guto", _("Promete e a bola faz curva")),
    copa_danilo=("danilo", _("Joga para valer")),
    joice=("guto", _("Corre para a bola errada e ri")))
define jogos.JEITO = dict(
    lia=_("Manda sempre perto de você. Boa dupla para começar."),
    guto=_("A bola faz curva no caminho. Mais 2 pontos por troca."),
    danilo=_("Mais rápido e mais aberto. Mais 3 pontos por troca."))

define jogos.NIVEIS = dict(
    louca=(_("Deixa de molho"), _("Passa uma água"), _("Lava e seca"), _("Mão firme"), _("Lenda do escorredor")),
    frescobol=(_("Só busca a bola"), _("Já dá pra conversar"), _("Dupla de respeito"), _("Manda na beira-mar"), _("Patrimônio da areia")),
    pombo=(_("Café com pena"), _("Vigia do farelo"), _("Segurança da chapa"), _("Terror do beiral"), _("Até o Síndico respeita")))
define jogos.DIZEM = dict(
    louca=(_("A dica do cabo da panela."), _("A dica da sequência e o pote sem tampa."), _("A aposta da louça e a Louça azul."),
        _("O segredo do 720."), _("O áudio do Léo e a Louça dourada.")),
    frescobol=(_("Você passa mais tempo na água do que na raquete."), _("A bola já fica no ar o bastante para uma conversa."),
        _("Quem passa no calçadão diminui o passo. Sua raquete fica azul."), _("A turma do quiosque pergunta que horas vocês jogam amanhã."),
        _("O frescobol é patrimônio do Rio. Você também quase é. Raquete dourada.")),
    pombo=(_("O pão tem pena. Pena de pombo."), _("Sobra pão. Não sobra muito, mas sobra."),
        _("A chapa trabalha em paz. Seu borrifador fica vermelho."), _("Tem pombo atravessando a rua para não passar aqui."),
        _("Ele abriu uma ata só para falar de você. Borrifador dourado.")))

# As regras na capa: título, linhas e um texto solto. A primeira linha do Xô, Pombo! é a tabela de preços.
define jogos.REGRA = dict(
    louca=[
        (_("Empilhe a louça da república"), [
            (_("Soltar"), _("Toque na tela, ou espaço")),
            (_("Trocar"), _("Guarda a peça para depois. Botão Trocar, ou seta para cima")),
            (_("Encaixar"), _("Centro com centro. Em sequência, vale mais")),
            (_("Acaba"), _("Quando a visita chega, em 75 segundos, ou na terceira quebra. A última peça ainda vale: solte em 5 segundos, ou ela cai sozinha"))], None),
        (_("Sem pressa"), [], _("A peça espera a sua mão. Arraste ou use as setas, e solte quando quiser. São 24 peças, e os níveis são os mesmos."))],
    frescobol=[
        (_("Os dois jogam juntos"), [
            (_("Rebater"), _("É sozinho. Basta a raquete estar embaixo da bola")),
            (_("No meio"), _("A bola vai reta e vale mais")),
            (_("Na ponta"), _("A bola abre. Longe demais, a dupla não alcança")),
            (_("Forte"), _("Botão Forte, clique ou espaço. Mais 10 pontos, e a volta vem mais rápida")),
            (_("O dia muda"), _("Manhã calma, vento, maré alta, praia cheia e pôr do sol. Os três do meio trocam de ordem")),
            (_("Acaba"), _("Em 75 segundos. A última bola ainda vale. Bola no chão só zera a contagem")),
            (_("Sem pressa"), _("A bola espera você. São 36 trocas"))], None)],
    pombo=[
        (_("Cardápio de pombo"), [
            (_("O primeiro pombo de cada mesa"), "10"),
            (_("Os outros"), "4"),
            (_("Descendo, ou subindo com algo no bico"), "15"),
            (_("O Síndico, até ele ir embora"), "170"),
            (_("Mesa limpa, vezes o número dela"), "20")],
            _("Se levarem uma parte, a mesa vale menos. Acertar em seguida vale mais. No Sem pressa, cada acerto ganha 8 a mais.")),
        (_("Para que serve o pão"), [],
            _("É o que os pombos querem. Um desce, pega um pedaço e sobe com ele no bico. Molhe no caminho e ele devolve.\n\nNem toda mesa tem pão. Numa eles levam as coisas: óculos e açúcar são leves e sobem rápido, colher e chave pesam e sobem devagar. Na revoada não há nada a perder.")),
        (_("Como acaba"), [],
            _("Quando o café esfria, em 75 segundos. Se levarem tudo de uma mesa, vem a próxima. Em Sem pressa são quatro mesas, os pombos só andam quando você borrifa, e dá para jogar só de ouvido."))])

# O que fica ao lado do celular durante a partida: título, linhas e o texto do fim, por modo.
define jogos.COMANDOS = dict(
    louca=dict(
        tempo=(_("A visita vem aí"), [
            (_("Toque, ou espaço"), _("Solta")),
            (_("Trocar, ou seta para cima"), _("Troca com a guardada")),
            (_("P, ou Esc"), _("Pausa e volta. Para sair, use o botão Sair"))],
            _("O tempo só começa quando você começar. Sair da janela pausa sozinho.")),
        calma=(_("Sem pressa"), [
            (_("Arrastar, ou setas"), _("Move a peça")),
            (_("Soltar, ou espaço"), _("Solta")),
            (_("Trocar, ou seta para cima"), _("Troca com a guardada")),
            (_("P, ou Esc"), _("Pausa e volta. Para sair, use o botão Sair"))],
            _("A peça espera a sua mão. São 24 peças."))),
    frescobol=dict(
        tempo=(_("Antes que o sol se ponha"), [
            (_("Dedo, mouse ou setas"), _("Move a raquete")),
            (_("Botão Forte, clique ou espaço"), _("A próxima batida sai forte. Com o dedo, use o botão")),
            (_("P, ou Esc"), _("Pausa e volta. Para sair, use o botão Sair"))],
            _("O tempo só começa quando você começar. Sair da janela pausa sozinho.")),
        calma=(_("Sem pressa"), [
            (_("Dedo, mouse ou setas"), _("Move a raquete")),
            (_("Botão Rebater, clique ou espaço"), _("Bate quando a raquete estiver embaixo da bola. Com o dedo, use o botão")),
            (_("P, ou Esc"), _("Pausa e volta. Para sair, use o botão Sair"))],
            _("A bola espera no ar até você chegar. Um círculo mostra onde ela cai. São 36 trocas."))),
    pombo=dict(
        tempo=(_("Antes que o café esfrie"), [
            (_("Dedo, mouse ou setas"), _("Move")),
            (_("Segurar na tela, ou espaço"), _("Borrifa")),
            (_("P, ou Esc"), _("Pausa e volta. Para sair, use o botão Sair"))],
            _("O tempo só começa quando você começar. Sair da janela pausa sozinho.")),
        calma=(_("Sem pressa"), [
            (_("Dedo, mouse ou setas"), _("Move")),
            (_("Toque, ou espaço"), _("Um jato. Os pombos só andam nessa hora")),
            (_("1 a 7"), _("Vai para a coluna")),
            (_("O, ou o botão"), _("Ouve as colunas. A batida dupla é você. Depois, uma nota por coluna com pombo, grave na esquerda e aguda na direita. A comprida é a mais perto")),
            (_("P, ou Esc"), _("Pausa e volta. Para sair, use o botão Sair"))], None)))
