# "Dois camisas 10": Danilo, a lista de uniformes das Amendoeiras e, no meio, Joice, que quem joga chama.
# O corpo está em favor_historia_camisas_cena; este envelope limpa a cena em qualquer
# saída. As decisões ficam nas escolhas do favor e nunca entram na avaliação do estágio.

init python:
    # Código, nome, número e tamanho das nove camisas. A3 é o João que se atrasa; A4, o goleiro.
    CAMISAS_NOVE = (
        ("A1", "Bruno", "4", "M"), ("A2", "Ruan", "5", "G"), ("A3", "João", "17", "G"), ("A4", "João", "7", "M"),
        ("A5", "Ícaro", "10", "M"), ("A6", "Danilo", "10", "M"), ("A7", "Léo", "8", "P"), ("A8", "Téo", "9", "M"), ("A9", "Vitor", "3", "G"),
    )
    CAMISAS_OITO = (
        ("", "Bruno", "4", "M"), ("", "Ruan", "5", "G"), ("", "Ícaro", "10", "M"), ("", "João", "7", "G"),
        ("", "Léo", "8", "P"), ("", "Vitor", "3", "G"), ("", "Téo", "9", "M"), ("", "Danilo", "10", "M"),
    )

    def camisas_troca(linhas, codigo, nome=None, numero=None):
        return tuple((c, nome or n, numero or num, t) if c == codigo else (c, n, num, t) for c, n, num, t in linhas)

    def camisas_lista(estado):
        """(linhas, linhas em destaque, recado embaixo) de cada momento da conversa."""
        atual = camisas_troca(CAMISAS_NOVE, "A6", numero="23")
        if estado == "oito":
            return CAMISAS_OITO, (), _("Uma linha por nome.")
        if estado == "sobrepos":
            return CAMISAS_OITO, (3,), _("O segundo João entrou por cima do primeiro.")
        if estado == "numero":
            ordem = (("4", "Bruno"), ("5", "Ruan"), ("17", "João"), ("7", "João"), ("10", "Ícaro"), ("10", "Danilo"))
            return tuple((n, nome, "", "") for n, nome in ordem), (4, 5), _("Na sexta linha, o 10 aparece de novo.")
        if estado == "sobrenome":
            return (("", "João Silva", "7", "M"), ("", "João Silva", "17", "G")), (0, 1), _("O sobrenome também se repete.")
        if estado == "codigo":
            return CAMISAS_NOVE, (4, 5), _("Nove códigos. O 10 ainda tem dois pedidos.")
        if estado == "trocou":
            return atual, (5,), _("A6 trocou de número. A camisa é a mesma.")
        if estado == "por_cima":
            return camisas_troca(atual, "A8", nome="Caíque"), (7,), _("A8 · sinal de 40 pago por: Caíque")
        if estado == "apagar":
            return tuple(l for l in atual if l[0] != "A8") + (("A10", "Caíque", "9", "M"),), (8,), _("A8 não existe nesta lista.")
        return camisas_troca(atual, "A8", nome="Caíque"), (7,), _("A8 · antes: Téo, saiu na sexta, sinal de 40 a devolver · agora: Caíque")

screen lista_camisas(estado, lado="esquerda"):
    zorder -1
    $ t = 28 if texto_maior_ativo() else 23
    $ _linhas, _marcadas, _recado = camisas_lista(estado)
    $ _codigo = bool(_linhas[0][0])
    use trio_folha(_("Uniformes das Amendoeiras"), lado, 540, "#6d2438"):
        vbox:
            spacing 3
            hbox:
                xoffset 10
                if _codigo:
                    text (_("Nº") if estado == "numero" else _("Cód.")) style "trio_texto" size t bold True min_width 85
                text _("Nome") style "trio_texto" size t bold True min_width 200
                if estado != "numero":
                    text _("Nº") style "trio_texto" size t bold True min_width 85
                    text _("Tam.") style "trio_texto" size t bold True
            for _i, (_c, _n, _num, _tam) in enumerate(_linhas):
                frame:
                    background Solid("#f3cfd4" if _i in _marcadas else "#fffdf6")
                    padding (10, 3)
                    xfill True
                    hbox:
                        if _codigo:
                            text _c style "trio_texto" size t bold True min_width 85
                        text _n style "trio_texto" size t bold (_i in _marcadas) min_width 200 substitute False
                        text _num style "trio_texto" size t bold (_i in _marcadas) min_width 85
                        text _tam style "trio_texto" size t
                        if _i in _marcadas:
                            text "  ◄" style "trio_texto" size t alt ""
            null height 4
            text _recado style "trio_nota" size t xmaximum 490


label favor_historia_camisas(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_camisas_cena(etapa) from _favor_historia_camisas_cena
    $ fh_cena_ok = _return
    $ trio_fecha(fh_cena_antes)
    return fh_cena_ok

label favor_historia_camisas_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        call favor_camisas_procurar from _favor_camisas_procurar
    elif etapa == "retorno":
        call favor_camisas_conferir from _favor_camisas_conferir
    else:
        call favor_camisas_sobra from _favor_camisas_sobra
    return _return


label favor_camisas_procurar:
    # A câmera abre na arara e só depois chega a quem conta.
    $ atelie_corte("livre_camisas")
    show copa_danilo a_pendencia at g1_pe(760, 0.70)
    with corte_de_plano
    $ cam25_foco(0.64, 0.36, z=1.18, t=0, desfoque=0.0)
    "{i}O recado de [NOME_COPA_DANILO] estava no mural do Mercado: ‘Preciso de alguém de fora que saiba ler uma lista. Não é urgente. É um pouco urgente.’ Você respondeu.{/i}"
    "{i}No ateliê do Mercado, oito camisas cor de vinho esperam na arara. Ele conta de novo, com a caneta no ar.{/i}"
    $ cam25_foco(0.42, 0.26, z=1.10, t=2.8)
    menu (tipo="conversa"):
        copa_danilo "Valeu por brotar! Preciso de mais um par de olhos aqui. Conta pra mim: tem quantas camisas?"
        "Oito.":
            $ favor_escolher("camisas", "contagem", "oito")
            copa_danilo "Oito... Que fase! Eu tava torcendo pra ser eu que não sei contar."
        "Oito e um cabide vazio.":
            $ favor_escolher("camisas", "contagem", "cabide")
            copa_danilo "Tu viu também? Tadinho do cabide, olha a cara de decepção dele!"
    copa_danilo "O time é de nove, pô. Pra Copa só dá pra inscrever oito, mas no treino vai todo mundo. Do jeito que tá, alguém vai treinar de casaco."
    call convivencia_trocar_contato("copa_danilo") from _favor_camisas_contato
    show copa_danilo a_papel at g1_pe(760, 0.70)
    if favor_aceito("copa_aterro"):
        copa_danilo "Tu só me conhece de prancheta na mão, né? Hoje eu sou o cliente. Papo reto, é bem pior!"
    else:
        copa_danilo "Prazer, eu sou o [NOME_COPA_DANILO]! Jogo nas Amendoeiras e ajudo a organizar a Copa do Aterro. Hoje eu sou só um cliente bolado."
    copa_danilo "A costureira foi na minha lista: oito linhas, oito camisas. A conta dela tá certa. O meu time é que não cabe nela."
    $ cam25_foco(0.50, 0.28, z=1.05, t=2.0)
    copa_danilo "Preciso de quarenta e cinco minutos e de alguém que não seja parente de nenhum jogador. Tu passa nessa peneira?"
    call favor_historia_convite("camisas") from _favor_camisas_convite
    if not _return:
        copa_danilo "Sem neurose! Na lista vai ficar que faltou uma camisa. Ninguém vai escrever que faltou você."
        return False

    # Corta para a mesa, com a lista ao lado.
    $ atelie_corte("mesa_camisas")
    show copa_danilo a_pendencia at g1_pe(1010, 0.76)
    with corte_de_plano
    $ trio_tela("lista_camisas", "oito")
    $ cam25_foco(0.62, 0.30, z=1.06, t=2.4)
    "{i}Você lê em voz alta: Bruno, Ruan, Ícaro, João, Léo, Vitor, Téo e Danilo. Cada nome com número e tamanho. O João é grande, camisa 7.{/i}"
    copa_danilo "Grande? Que caô! O João é médio, pô! Camisa 7, tamanho médio."
    "{i}Na margem há um recado com a letra dele: ‘João é grande. Favor corrigir.’{/i}"
    show copa_danilo a_escuta at g1_pe(1010, 0.76)
    copa_danilo "Ih, dei mole... Mandei o tamanho do outro João!"
    $ cam25_foco(0.60, 0.44, z=1.12, t=2.6)
    "{i}Silêncio. A caneta rola até a beira da mesa, e ele não se abaixa para pegar. Você pergunta se é sempre o mesmo João.{/i}"
    copa_danilo "Pera... São dois! O João goleiro e o João que se atrasa. No campo ninguém confunde, porque um deles tá sempre chegando."
    $ trio_tela("lista_camisas", "sobrepos")
    $ cam25_foco(0.44, 0.34, z=1.06, t=2.0)
    "{i}Você aponta a linha. O segundo João não entrou como pessoa nova. Entrou por cima do primeiro. A lista não reclamou: para ela, era a mesma linha.{/i}"
    copa_danilo "Então ninguém errou o nome. É que um nome só não dava conta dos dois."
    menu (tipo="conversa"):
        copa_danilo "Tu tá vendo de fora, isso ajuda. Como é que a gente separa uma camisa da outra na lista?"
        "Dar a cada camisa um código que nunca muda, e tratar nome, número e tamanho como informação dela":
            $ favor_escolher("camisas", "identificar", "codigo")
            $ trio_tela("lista_camisas", "codigo")
            copa_danilo "Um código só pra dizer qual é qual, sem significar nada? Sinistro! Ninguém arruma briga por causa de um código desses."
        "Usar o número da camisa, já que não se repete":
            $ favor_escolher("camisas", "identificar", "numero")
            $ trio_tela("lista_camisas", "numero")
            "{i}Vocês refazem a lista por número. Na sexta linha, para tudo: há dois pedidos de 10.{/i}"
            show copa_danilo a_pendencia at g1_pe(1010, 0.76)
            copa_danilo "Ué, qual foi? A regra diz que não repete e já repetiu! E se o cara trocar de número no meio do ano, vira outra camisa?"
            "{i}Número é uma escolha, e escolha muda. Vocês criam um código curto por camisa, que não quer dizer nada e por isso pode ficar quieto.{/i}"
        "Escrever nome e sobrenome":
            $ favor_escolher("camisas", "identificar", "sobrenome")
            $ trio_tela("lista_camisas", "sobrenome")
            copa_danilo "João Silva. E o outro é... João Silva! Os cara acha a maior graça. Eu não acho nenhuma."
            "{i}Sobrenome diminui a chance de repetir, mas não garante. Vocês criam um código curto por camisa, que não quer dizer nada e por isso não precisa mudar.{/i}"
    $ trio_tela("lista_camisas", "codigo")
    call favor_camisas_quem_costura from _favor_camisas_quem_costura
    $ cam25_foco(0.74, 0.28, z=1.08, t=2.0)
    joice "Eu corto a que falta e bordo o código na barra, por dentro. Ninguém vê, e ninguém mais é costurado em cima do outro!"
    show copa_danilo a_papel at g1_pe(1010, 0.76)
    $ cam25_foco(0.56, 0.30, z=1.08, t=1.8)
    copa_danilo "Agora foi, nove linhas! Os dois Joões existem. Um deles vai se emocionar quando chegar. Quando chegar, né?"
    $ rw_audio_direct("climax")
    "{i}Você confere linha por linha e para na sexta: há dois pedidos de 10.{/i}"
    "{i}[NOME_COPA_DANILO] arruma a prancheta, que já estava reta.{/i}"
    copa_danilo "Um é do Ícaro, tranquilo."
    "{i}Você pergunta pelo outro.{/i}"
    show copa_danilo a_escuta at g1_pe(1010, 0.76)
    $ cam25_foco(0.36, 0.36, z=1.10, t=2.0)
    menu (tipo="conversa"):
        copa_danilo "O outro é de um jogador que pediu pra não ser identificado. Por acaso tu conseguiu ler o nome?"
        "Consegui. É você.":
            $ favor_escolher("camisas", "nome_lido", "direto")
            copa_danilo "Eita, na lata! Eu respeito. Podia ser menos, mas eu respeito."
        "Está escrito Danilo. Deve ser outro Danilo.":
            $ favor_escolher("camisas", "nome_lido", "outro")
            copa_danilo "Fortaleceu! Valeu por tentar me salvar. Mas quem tem xará no time é o João."
        "Não. Mas a letra é igual à da sua prancheta.":
            $ favor_escolher("camisas", "nome_lido", "letra")
            copa_danilo "Caraca! A minha própria letra me dedurou!"

    $ rw_audio_direct("calma")
    $ trio_cg("favor_camisas")
    copa_danilo "Quem cuida da regra do time sou eu. Se eu chegar metendo que a 10 é minha, acabou a regra."
    copa_danilo "Era a camisa do meu irmão. Ele jogava aqui antes de ir morar no Norte. Eu ficava na grade, segurando a garrafa d'água dele."
    copa_danilo "Eu sei que isso não é critério. Por isso que eu escrevi pequenininho."
    joice "Tá escrito enorme, Danilo!"
    copa_danilo "Pra mim isso aí é pequeno."
    $ cg_retirar(animar=False)

    # De volta ao ateliê aberto: ele ainda está com a camisa nas mãos.
    $ atelie_corte("livre_camisas")
    show joice fita_neutral at g1_pe(1330, 0.60)
    show copa_danilo camisa_maos at g1_pe(640, 0.74)
    with corte_de_plano
    $ cam25_foco(0.36, 0.26, z=1.10, t=2.6)
    menu (tipo="conversa"):
        copa_danilo "E tu? No meu lugar, fazia o quê?"
        "Eu diria ao time que também quero a 10.":
            $ favor_escolher("camisas", "conversa", "contar")
            copa_danilo "Falar que eu quero antes de decidir... Pô, é o que eu ia cobrar de qualquer um! Dá mó raiva quando a regra vem atrás de mim."
        "Eu pediria para outra pessoa conduzir a escolha.":
            $ favor_escolher("camisas", "conversa", "outra_pessoa")
            copa_danilo "Vou botar o Bruno pra conduzir! O cara quer a 4 desde moleque, ambição zero na vida. Falo com todo o respeito!"
    $ cam25_foco(0.62, 0.28, z=1.08, t=2.2)
    joice "A nona eu corto hoje. Agora, o número dessas duas eu só ponho quando vocês decidirem, que eu não quero desmanchar tudo depois."
    menu (tipo="conversa"):
        joice "E você, tinha um número quando jogava na escola? Ou fugia da educação física?"
        "Tinha. Defendia aquele número com a vida.":
            $ favor_escolher("camisas", "escola", "numero")
            copa_danilo "Então tu sabe que o papo aqui é sério."
        "Eu era do banco. Com muita dignidade.":
            $ favor_escolher("camisas", "escola", "banco")
            copa_danilo "O banco é o melhor lugar pra ver o jogo. Foi por isso que eu comecei a organizar campeonato."
        "Fugia. Com atestado e tudo.":
            $ favor_escolher("camisas", "escola", "fugia")
            joice "Eu também! O meu era de tornozelo. Eu mudava de tornozelo toda semana."
    $ cam25_sai(2.0)
    copa_danilo "Fechou, então. O código a gente já tem. O número ainda tá pendente, mas já tem data, aí eu consigo dormir! Tamo junto! Valeu por vir contar camisa comigo."
    $ favor_retornar("camisas", "preparar")
    return True


# Falta quem corte a nona camisa e borde os códigos: Danilo pergunta, e quem joga chama Joice.
label favor_camisas_quem_costura:
    show copa_danilo a_pendencia at g1_pe(1010, 0.76)
    with dissolve
    $ cam25_foco(0.52, 0.28, z=1.06, t=2.0)
    copa_danilo "Vai de A1 até A9! Só que o código tem que ir na camisa, e ainda falta uma. E a costureira meteu o pé ontem, foi viajar. Deixou um beijo e a máquina!"
    menu (tipo="conversa"):
        copa_danilo "Tu conhece alguém que costure e não tenha medo de time de futebol?"
        "Joice. Ela gosta de costura que ninguém vê.":
            $ favor_escolher("camisas", "chamou_joice", "costura")
            copa_danilo "Costura que ninguém vê? Já é! A vaga é dela!"
        "Joice. Ela desmancha a mesma barra até acertar.":
            $ favor_escolher("camisas", "chamou_joice", "barra")
            copa_danilo "Mais alguém que confere tudo. Já tô me sentindo menos maluco."
        "Joice. Digo que é urgente?":
            $ favor_escolher("camisas", "chamou_joice", "urgente")
            copa_danilo "Não, não! Fala que não é urgente. É um pouco urgente."
    $ papo_responder("joice", "joice_camisas:eu", _("topa ajudar a costurar umas camisas de time? É um pouco urgente 😅"))
    call mensagem_recebida_entrada("joice") from _favor_camisas_mensagem
    show joice portrait at retrato_remoto
    joice "(mensagem) camisa de time? Nunca fiz! Tô indo. Guarda um retalho pra mim"
    $ papo_guardar("joice", "joice_camisas:2")
    hide joice
    show copa_danilo a_escuta at g1_pe(1010, 0.76)
    show joice fita_neutral at g1_pe(1590, 0.72)
    with surge_g1
    $ cam25_foco(0.72, 0.28, z=1.06, t=2.0)
    menu (tipo="conversa"):
        joice "Oi! Vim com a fita no pescoço. Quem é o cliente?"
        "Joice, este é o Danilo. Ele cuida da lista do time.":
            $ favor_escolher("camisas", "apresentou", "danilo")
            copa_danilo "Satisfação! Cuido da lista e dos pepinos da lista."
        "Danilo, esta é a Joice. Pode deixar a camisa com ela.":
            $ favor_escolher("camisas", "apresentou", "joice")
            copa_danilo "Prazer, Joice! São nove camisas, dois Joões e nenhum drama. Tá, um draminha."
    return


label favor_camisas_conferir:
    $ trio_objeto("images/planos_g2/pessoas/banco_vazio.webp", 1650, 905, 500, tag="trio_objeto_b")
    $ trio_objeto("sacola_camisas.webp", 1645, 736, 250, giro=-3)
    show joice campus_neutral at g1_pe(1080, 0.60)
    show copa_danilo a_escuta at g1_pe(660, 0.71)
    with corte_de_plano
    $ cam25_foco(0.78, 0.36, z=1.12, t=0, desfoque=0.0)
    "{i}[NOME_COPA_DANILO] pediu que você e [NOME_JOICE] conferissem os códigos na entrega.{/i}"
    "{i}Você e [NOME_JOICE] carregam a sacola até o abrigo do Aterro. Ela ocupa meio banco. As nove camisas saem dobradas, com o código virado para dentro.{/i}"
    $ cam25_foco(0.42, 0.24, z=1.08, t=2.8)
    copa_danilo "Boa, tu chegou! Deixa eu te passar a visão desde o começo. O sorteio foi ontem, e quem segurou o boné foi o Bruno. Eu fiquei lá do outro lado do campo, pra não dar ruim."
    if favor_historia_valor("camisas", "conversa") == "contar":
        copa_danilo "Antes eu mandei a real pra geral, que eu também queria. Achei que ia pegar mal, e o Ícaro falou que já sabia. Geral já sabia!"
    else:
        copa_danilo "O Bruno perguntou por que não era eu que ia conduzir, como eu sempre faço. Aí tive que abrir o jogo. Geral já sabia."
    menu (tipo="conversa"):
        copa_danilo "Manda o palpite: quem ficou com a 10?"
        "O Ícaro.":
            $ favor_escolher("camisas", "palpite", "icaro")
            copa_danilo "Acertou... Pô, nem pra fingir que tava pensando!"
        "Você. Pela sua cara, não. Mas eu torci.":
            $ favor_escolher("camisas", "palpite", "danilo")
            copa_danilo "Valeu pela moral! Não deu, mas a torcida tá anotada."
    copa_danilo "Foi o Ícaro, no sorteio, tudo certinho. Depois eu fui conferir o boné, e não tinha nada de errado com ele. Infelizmente."
    $ cam25_foco(0.40, 0.22, z=1.16, t=2.4, desfoque=4.0)
    copa_danilo "Fiquei com a 23. Meu irmão meteu essa: dois mais três dá cinco, e cinco é metade de dez. O cara nunca soube consolar ninguém."
    $ trio_tela("lista_camisas", "trocou", "direita")
    show copa_danilo a_papel at g1_pe(660, 0.71)
    show joice campus_neutral at g1_pe(1080, 0.60)
    $ cam25_foco(0.48, 0.28, z=1.05, t=2.2)
    joice "Na lista foi rápido. A camisa A6 trocou de número, mas continua a mesma, com o mesmo tamanho e o mesmo sinal pago."
    copa_danilo "Se a lista fosse por número, ontem à noite eu tinha virado outra pessoa. Dormi bem, mas nem tanto."
    show copa_danilo a_pendencia at g1_pe(660, 0.71)
    copa_danilo "Agora é que o bicho pega! Foi por isso que eu te chamei. O Téo saiu do time, vai trabalhar de sábado. Entrou o Caíque, que é do mesmo tamanho."
    show joice campus_thinking at g1_pe(1080, 0.60)
    joice "A camisa do Téo é a A8. Tá pronta, sem uso, e ele pagou quarenta de sinal."
    menu (tipo="conversa"):
        copa_danilo "Como é que tu deixava isso na lista?"
        "Marcar que o Téo saiu, guardar a data e o sinal, e registrar a A8 com o Caíque daqui em diante":
            $ favor_escolher("camisas", "saida", "historico")
            $ trio_tela("lista_camisas", "historico", "direita")
            copa_danilo "Boa! Se o Téo perguntar, eu sei quando ele saiu e quanto pagou. E aqui eu vejo com quem tá a camisa agora. Dá pra responder pros dois."
        "Apagar o Téo e escrever Caíque no lugar":
            $ favor_escolher("camisas", "saida", "por_cima")
            $ trio_tela("lista_camisas", "por_cima", "direita")
            "{i}Fica limpo. Dez minutos depois, chega uma mensagem do Téo perguntando do sinal. Na lista, quem pagou quarenta foi o Caíque.{/i}"
            copa_danilo "O Caíque se amarrou em saber que já pagou! O Téo, nem tanto. Volta, volta, por favor!"
            $ trio_tela("lista_camisas", "historico", "direita")
            "{i}Vocês desfazem. Téo continua na lista, com a data em que saiu. A camisa A8 passa para Caíque daquele dia em diante.{/i}"
        "Apagar a linha da A8 e criar uma A10 para o Caíque":
            $ favor_escolher("camisas", "saida", "apagar")
            $ trio_tela("lista_camisas", "apagar", "direita")
            joice "A lista diz que a A8 não existe. E eu tô com ela na mão!"
            copa_danilo "E o sinal do Téo foi pro ralo junto com a linha! Já vi time sumir de tabela por muito menos."
            $ trio_tela("lista_camisas", "historico", "direita")
            "{i}Vocês trazem a linha de volta. Téo fica registrado com a data em que saiu, e a mesma camisa passa para Caíque.{/i}"
    show joice campus_neutral at g1_pe(1080, 0.60)
    show copa_danilo a_papel at g1_pe(660, 0.71)
    copa_danilo "Hoje eu devolvo os quarenta do Téo, com comprovante. Ele vai meter um ‘não precisava’. Vou mandar igual!"
    $ trio_tela()
    $ cam25_foco(0.60, 0.30, z=1.04, t=2.0)
    call favor_camisas_chamar from _favor_camisas_chamar
    copa_danilo "Aquele ali é o João que se atrasa. A dele é a A3. Pode entregar que nem precisa perguntar o nome."
    show joice campus_laugh at g1_pe(1080, 0.60)
    joice "A3, grande, número 17. Serviu! Olha só, agora esse João tem uma linha só pra ele!"

    # Danilo volta vestido com a 23.
    hide joao_atrasado
    hide copa_danilo
    hide joice
    $ cam25_sai(0)
    with dissolve
    show joice campus_neutral at g1_pe(1290, 0.66)
    show copa_danilo camisa23_neutral at g1_pe(780, 0.71)
    with corte_de_plano
    $ cam25_foco(0.42, 0.24, z=1.12, t=2.6)
    menu (tipo="conversa"):
        copa_danilo "Manda a real, sem caô! Como é que ficou?"
        "Com cara de titular.":
            $ favor_escolher("camisas", "ficou", "titular")
            copa_danilo "Titular? Para de graça... Vou fingir que nem gostei de ouvir isso."
        "A 23 combina mais com você do que a 10.":
            $ favor_escolher("camisas", "ficou", "combina")
            copa_danilo "Nem sei se é verdade, mas vou anotar como se fosse."
        "Está apertada no ombro.":
            $ favor_escolher("camisas", "ficou", "ombro")
            copa_danilo "Aí sim! Até que enfim alguém respondeu o que eu perguntei."
    copa_danilo "Tá pegando um pouco aqui no ombro. Eu vou dizer que é a camisa, mas aposto que a Joice vai dizer que é o ombro."
    $ cam25_foco(0.56, 0.24, z=1.08, t=2.0)
    joice "É o ombro! Me dá aqui, que eu solto um ponto."
    show copa_danilo camisa23_positive at g1_pe(780, 0.71)
    $ favor_retornar("camisas", "retorno")
    $ favor_concluir("camisas", "nove_camisas")
    call favor_historia_presente("camisas", "danilo_etiqueta_a0", _("Danilo entrega uma etiqueta de pano bordada com A0. Diz que não é vaga no time nem cargo. É só para constar quem ajudou a fechar a lista.")) from _favor_camisas_presente
    call favor_historia_acesso("camisas", _("Sobrou tecido para mais uma camisa, e Danilo quer uma opinião. As entregas do time já terminaram.")) from _favor_camisas_acesso
    $ cam25_sai(1.2)
    return True


# O nome chama dois; a camisa trocada não muda isso; o código chama um só. É opcional: esperar
# leva ao mesmo ponto.
label favor_camisas_chamar:
    menu (tipo="conversa"):
        copa_danilo "A próxima é do João. Entrega pra mim? A minha voz já não bota medo em ninguém nesse campo."
        "Chamar ‘João!’ para entregar a camisa":
            $ favor_escolher("camisas", "chamou", "nome")
            show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)
            show joao_goleiro verde at trio_corre(860, 0.20, 270, 0.50)
            "{i}Você chama. No gramado, duas cabeças se viram ao mesmo tempo.{/i}"
            show joice campus_laugh at g1_pe(1080, 0.60)
            with dissolve
            joice "Dois! Na lista eu já sabia, mas ao vivo é muito melhor."
            show joice campus_neutral at g1_pe(1080, 0.60)
            menu (tipo="conversa"):
                copa_danilo "Pra tu os dois vêm voando! Pra mim, só depois de três mensagens. E agora, qual dos dois é?"
                "Entregar a camisa do goleiro e chamar ‘João!’ outra vez":
                    $ favor_escolher("camisas", "chamou", "camisa_nova")
                    hide joao_atrasado
                    hide joao_goleiro
                    with dissolve
                    show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)
                    show joao_goleiro vinho at trio_corre(860, 0.20, 270, 0.50)
                    "{i}O goleiro veste a dele e volta para o gramado. Você chama de novo. Vêm os dois.{/i}"
                    show joice campus_laugh at g1_pe(1080, 0.60)
                    joice "Mudou a camisa e não mudou nada. O nome continua chamando os dois!"
                    show joice campus_neutral at g1_pe(1080, 0.60)
                "Chamar pelo código":
                    pass
            hide joao_goleiro
            with dissolve
            "{i}Você confere a barra da camisa e chama: A3! O goleiro, que é o A4, volta para o gol. O outro fica, com um tênis na mão.{/i}"
        "Esperar o João que se atrasa":
            $ favor_escolher("camisas", "chamou", "esperar")
            show joao_atrasado correndo at trio_corre(1180, 0.20, 1530, 0.50)
            "{i}Um rapaz atravessa o gramado correndo, com um tênis na mão.{/i}"
    return


label favor_camisas_sobra:
    # Só os três e a câmera quase parada.
    $ atelie_corte("livre")
    show joice fita_neutral at g1_pe(1240, 0.66)
    show copa_danilo a_escuta at g1_pe(700, 0.72)
    with corte_de_plano
    $ cam25_foco(0.50, 0.30, z=1.05, t=4.0)
    "{i}Você combinou de passar no ateliê para dar uma opinião, e [NOME_JOICE] veio junto buscar a tesoura. A mesa está quase vazia. Sobrou um pedaço de pano cor de vinho, dobrado com cuidado demais para um resto.{/i}"
    joice "Olha isso! Esse pano dá mais uma. E ele acabou de me dizer que é economia de tecido."
    copa_danilo "Qual foi? É economia de tecido também! Mas eu te chamei por causa da outra parte."
    copa_danilo "Tô querendo fazer uma 10. Não é pra jogar, é pra mandar pro meu irmão. Só que aí vai ter duas 10, e eu passei três semanas buzinando pra todo mundo que não pode."
    menu (tipo="conversa"):
        copa_danilo "Tu me ajudou a escrever a regra, então dá o papo: eu tô furando a minha própria regra?"
        "Não. É outra camisa, com outro código e outro dono, fora do time.":
            $ favor_escolher("camisas", "sobra", "codigo")
            copa_danilo "A regra é não repetir dentro do time, e o cara nem tá no time! Tá lá no Norte, reclamando do calor. Li essa regra três vezes caçando essa brecha."
        "E o seu irmão, que número ele gostaria de ver na camisa?":
            $ favor_escolher("camisas", "sobra", "perguntar")
            copa_danilo "Caraca, vacilei! Decidi pelo cara e nem me toquei. Vou ligar! Mas antes eu mando a lista de assuntos, senão ele se assusta."
    joice "Eu bordo A10 na barra. O número fica esperando vocês dois decidirem. E já aviso que irmão não tem desconto, tem prazo maior."
    $ cam25_foco(0.42, 0.26, z=1.10, t=5.0)
    copa_danilo "Sabe o que eu mais gostava naquela grade? Ele vinha pegar a água e perguntava o que eu tinha visto do jogo. Eu tinha uns nove anos e respondia com lista."
    copa_danilo "Primeiro item: tu tá correndo torto! Ele ria e voltava correndo torto."
    joice "Então você já organizava campeonato aos nove."
    copa_danilo "Organizava um jogador só. Depois o bagulho saiu do controle."
    menu (tipo="conversa"):
        copa_danilo "E você? Quando era criança, quem é que ficava na grade por você?"
        "Alguém da família, gritando sempre na hora errada.":
            $ favor_escolher("camisas", "grade", "familia")
            copa_danilo "Gritava na hora errada, mas tava lá na grade. Vale presença."
        "Ninguém. Eu contava tudo depois, com efeitos sonoros.":
            $ favor_escolher("camisas", "grade", "contava")
            joice "Então conta uma, com os efeitos sonoros! A gente tem tempo."
            "{i}Você conta. [NOME_COPA_DANILO] faz duas perguntas sobre o placar e ri na hora certa.{/i}"
        "Eu é que ficava na grade, por outra pessoa.":
            $ favor_escolher("camisas", "grade", "eu")
            copa_danilo "Então tu sabe como é segurar a garrafa d'água. Esse cargo não tem reserva."
    $ cam25_sai(4.0)
    copa_danilo "Chamei meu irmão pra ver um jogo. Ele não prometeu nada, aí eu anotei ‘possível’. E olha, só de ser possível eu já fiquei feliz!"
    $ favor_retornar("camisas", "continuidade")
    return True
