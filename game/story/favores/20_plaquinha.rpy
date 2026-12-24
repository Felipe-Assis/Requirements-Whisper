# "A plaquinha do Pingo": Bento, o que um desconhecido precisa ler e, no meio, Joice, que quem joga chama.
# O corpo está em favor_historia_plaquinha_cena; este envelope limpa a cena em qualquer
# saída. As decisões ficam nas escolhas do favor e nunca entram na avaliação do estágio.

init python:
    # estado: (lado da placa, recado embaixo). O texto gravado está em placa_gravacao.
    PLACA_ESTADOS = {
        "vazia": ("frente", _("O espaço é este: três centímetros.")),
        "tudo": ("frente", _("Tudo coube. De longe, ninguém lê.")),
        "qr": ("verso", _("Só o código: sem câmera e internet, a placa não diz nada.")),
        "minimo": ("frente", _("Frente: o que não pode falhar.")),
        "verso": ("verso", _("Verso: o que pode mudar.")),
        "quebrada": ("verso", _("Página não encontrada.")),
        "fixo": ("verso", _("Endereço fixo, que leva à página da vez.")),
        "molhada": ("frente", _("Molhada, no escuro e com outro telefone.")),
    }

    # No portão, a uns dez metros da câmera.
    PLACA_PORTAO = ("guia_neutral", 730, 742, 0.255)

    PLACA_LONGE = (430, 618, 0.31)

    def placa_de_perto():
        """Corta para a calçada, na altura do cachorro."""
        g2_corte("pontes_calcada")
        trio_objeto("images/planos/sombra.webp", 970, 818, 330)
        g2_animal("pingo_sentado", 960, 790, 0.29)
        g2_bento("guia_neutral", *PLACA_LONGE)

    def placa_bento_corre():
        """Do portão até a coleira. Sem movimento, ele já chegou."""
        x, y, z = 760, 1253, 0.60
        lugar = g1_chega(*PLACA_PORTAO[1:], x, y, z, t=1.9) if gestos_movimento() else planos_pessoa(x, y, z)
        renpy.show("favor_pessoa", what=rosto_vivo("images/characters/bento/positive.png", "favor_pessoa", "favor_bento"), at_list=[lugar])

screen placa_gravacao(estado, e):
    # Medidas do metal desenhado: o texto foi medido numa placa de 460 pontos; e é a escala.
    if estado == "tudo":
        text _("PINGO · BENTO · Rua da Ladeira, número, apartamento · celular · trabalho das 8 às 5 · medo de guarda-chuva · não mexer na pata esquerda · remédio às 7"):
            font gui.interface_text_font
            size int(17 * e)
            color "#3a2c22"
            text_align 0.5
            xmaximum int(300 * e)
            align (0.5, 0.60)
    elif estado in ("minimo", "molhada"):
        vbox:
            align (0.5, 0.60)
            spacing int(6 * e)
            text "PINGO" font gui.interface_text_font size int(60 * e) bold True color "#3a2c22" xalign 0.5
            # Número que não existe: nenhum telefone fixo começa com 1.
            text "(21) 1555-0142" font gui.interface_text_font size int(36 * e) bold True color "#3a2c22" xalign 0.5
            text _("Tenho medo de guarda-chuva"):
                font gui.interface_text_font
                size int(27 * e)
                color "#3a2c22"
                text_align 0.5
                xmaximum int(300 * e)
                xalign 0.5

screen placa_pingo(estado, lado="direita"):
    zorder -1
    $ t = 31 if texto_maior_ativo() else 25
    $ e = 0.89
    $ _face, _recado = PLACA_ESTADOS[estado]
    use trio_folha(_("A plaquinha, de perto"), lado, 540, "#1f6670"):
        vbox:
            spacing 8
            fixed:
                xysize (410, 410)
                xalign 0.5
                add Transform("images/favores/objetos/placa_%s.webp" % _face, xysize=(410, 410),
                              matrixcolor=(TintMatrix("#9fb4d6") if estado == "molhada" else None))
                use placa_gravacao(estado, e)
            text _recado style "trio_nota" size t xalign 0.5 text_align 0.5 xmaximum 480


label favor_historia_plaquinha(etapa="preparar"):
    $ renpy.dynamic("fh_cena_ok", "fh_cena_antes")
    $ fh_cena_antes = favor_cena_guardar()
    call favor_historia_plaquinha_cena(etapa) from _favor_historia_plaquinha_cena
    $ fh_cena_ok = _return
    $ trio_fecha(fh_cena_antes)
    return fh_cena_ok

label favor_historia_plaquinha_cena(etapa="preparar"):
    $ set_available("all")
    if etapa == "preparar":
        call favor_plaquinha_procurar from _favor_plaquinha_procurar
    elif etapa == "retorno":
        call favor_plaquinha_conferir from _favor_plaquinha_conferir
    else:
        call favor_plaquinha_folheto from _favor_plaquinha_folheto
    return _return


label favor_plaquinha_procurar:
    # A câmera abre em quem dorme e só depois chega a quem fala.
    $ g2_corte("animais_sala", foco=(0.26, 0.56, 1.20))
    $ g2_animal("pingo_cadarco", 520, 736, 0.22)
    $ g2_bento("neutral")
    $ g2_cam25_animal(0.26, 0.56, 1.20, t=0)
    with g2_entra
    "{i}O recado no mural do Centro Pontes era de [NOME_FAVOR_BENTO]: ‘Procuro alguém que saiba cortar texto. É para um cachorro.’ Você passa os dias enxugando requisito. Respondeu que vinha.{/i}"
    "{i}Na sala, Pingo dorme de lado. Em volta do pescoço, no lugar da coleira, há um cadarço azul.{/i}"
    $ g2_cam25_animal(0.66, 0.38, 1.08, t=3.0)
    favor_bento "[player_name], você veio mesmo. Não repara. É provisório. O cadarço é do meu tênis. Estamos os dois andando meio soltos."
    call convivencia_trocar_contato("favor_bento") from _favor_plaquinha_contato
    "{i}Você pergunta o que houve com a coleira.{/i}"
    $ g2_bento("thinking")
    favor_bento "Arrebentou na terça, na chuva. Ele também foi. Vinte minutos."
    favor_bento "Um senhor da rua de baixo achou o Pingo embaixo de um caminhão e ficou perguntando de porta em porta. Não havia nada nele que dissesse para quem ligar."
    $ g2_cam25_animal(0.74, 0.34, 1.16, t=2.4)
    favor_bento "Já voltou, já comeu, já esqueceu. Eu é que ainda estou na terça."
    $ g2_bento("neutral")
    $ g2_cam25_animal(0.66, 0.36, 1.06, t=2.0)
    favor_bento "Não contei para ninguém. Estava esperando ficar pequeno."
    favor_bento "Você me ajuda uns quarenta e cinco minutos? O que escrever na plaquinha eu não consigo sozinho."
    call favor_historia_convite("plaquinha") from _favor_plaquinha_convite
    if not _return:
        favor_bento "Tudo bem. O cadarço aguenta mais um pouco, e hoje ele não tem planos."
        return False

    # Vocês chegam mais perto da mesa, e a placa entra em primeiro plano.
    $ g2_corte()
    $ g2_animal("pingo_cadarco", 520, 736, 0.22)
    $ g2_bento("neutral", 1150, 1202, 0.70)
    with g2_entra
    $ trio_tela("placa_pingo", "vazia", "direita")
    $ g2_cam25_animal(0.48, 0.34, 1.05, t=2.4)
    "{i}O espaço é este: três centímetros. Você pede que ele leia o que quer pôr.{/i}"
    favor_bento "Pingo. [NOME_FAVOR_BENTO]. Rua da Ladeira, número, apartamento. Celular. Trabalho das oito às cinco. Tem medo de guarda-chuva, não gosta que mexam na pata esquerda, toma remédio às sete."
    $ g2_bento("thinking", 1150, 1202, 0.70)
    favor_bento "Lendo assim, isso não é uma plaquinha. É uma toalha de mesa."
    favor_bento "Foi por isso que eu pus o recado, [player_name]. Fico achando que o que eu tirar vai ser justo o que ia fazer falta."
    "{i}Você lê a lista de novo, agora como um desconhecido que acabou de encontrar o Pingo na rua.{/i}"
    menu (tipo="conversa", coluna=(560, 760)):
        favor_bento "Se fosse você que achasse o Pingo, o que precisava estar escrito aí?"
        "Pingo, um telefone e ‘tenho medo de guarda-chuva’. O resto só para quem ligar":
            $ favor_escolher("plaquinha", "gravar", "minimo")
            $ trio_tela("placa_pingo", "minimo", "direita")
            $ g2_bento("positive", 1150, 1202, 0.70)
            favor_bento "Dá para ligar, dá para chamar pelo nome e dá para não assustar. O remédio eu conto por telefone, para uma pessoa só."
        "Tudo o que está na lista, em letra pequena":
            $ favor_escolher("plaquinha", "gravar", "tudo")
            $ trio_tela("placa_pingo", "tudo", "direita")
            "{i}Coube. Você dá dois passos para trás e pede que ele leia dali, sem encostar no cachorro.{/i}"
            favor_bento "Não consigo. E consigo pensar noutra coisa. Quem ler isso sabe onde eu moro e que das oito às cinco não tem ninguém."
            $ trio_tela("placa_pingo", "minimo", "direita")
            "{i}Cada informação ali tinha uma boa intenção. Juntas, elas contam demais a quem só precisava de um telefone. Vocês cortam até sobrar o nome, um número e o aviso do guarda-chuva.{/i}"
        "Só um código QR, que abre uma página com tudo":
            $ favor_escolher("plaquinha", "gravar", "qr")
            $ trio_tela("placa_pingo", "qr", "direita")
            favor_bento "Moderno. O senhor que achou o Pingo na terça tem um telefone de botão."
            $ trio_tela("placa_pingo", "minimo", "direita")
            "{i}O código ajuda, mas não pode ser o único caminho. Na frente entram o nome, um telefone e o aviso do guarda-chuva. O código vai para o verso.{/i}"
    $ g2_bento("neutral", 1150, 1202, 0.70)
    $ rw_audio_direct("climax")
    $ trio_tela("placa_pingo", "verso", "direita")
    favor_bento "E no verso eu queria uma página que eu pudesse mudar. Se um dia o remédio mudar, não quero gravar outro cachorro."
    "{i}Você resume: a frente é o que não pode falhar, e o verso é o que pode mudar.{/i}"
    $ g2_bento("positive", 1150, 1202, 0.70)
    favor_bento "Você devia trabalhar com isso."
    call favor_plaquinha_coleira from _favor_plaquinha_coleira

    $ rw_audio_direct("calma")
    $ trio_cg("favor_plaquinha")
    "{i}[NOME_JOICE] passa a fita no pescoço do Pingo e dita a medida para você anotar. Ele abre um olho, aprova e volta a dormir.{/i}"
    favor_bento "Na terça eu gritei o nome dele em quatro ruas. Nunca tinha gritado aqui. As pessoas abriram a janela e eu pedi desculpa."
    favor_bento "Eu ensino todo mundo a fazer isso, sabia? O folheto é meu. ‘Se o seu animal fugir, avise os vizinhos.’ Eu não avisei ninguém."
    $ cg_retirar(animar=False)

    $ g2_animal("pingo_cadarco", 520, 736, 0.22)
    $ g2_bento("thinking", 1050, 1202, 0.70)
    show joice fita_neutral at g1_pe(1590, 0.62)
    with corte_g1
    $ g2_cam25_animal(0.52, 0.32, 1.10, t=2.6)
    menu (tipo="conversa", coluna=(560, 760)):
        favor_bento "Se fosse hoje, e eu ligasse para você no meio da chuva, seria incômodo?"
        "Não seria. Da próxima vez, me liga.":
            $ favor_escolher("plaquinha", "avisar", "liga")
            $ g2_bento("positive", 1150, 1202, 0.70)
            favor_bento "Vou ligar. Vou pedir desculpa antes, mas vou ligar."
        "Quem mais você quer avisar da próxima vez?":
            $ favor_escolher("plaquinha", "avisar", "quem")
            $ g2_bento("neutral", 1150, 1202, 0.70)
            favor_bento "A Aline. A Marta, do prédio. E você, se não for incômodo. Três já é um grupo. Um grupo eu sei administrar."
        "Ficar um pouco ali, sem dizer nada":
            $ favor_escolher("plaquinha", "avisar", "ficar")
            $ g2_cam25_animal(0.28, 0.56, 1.16, t=2.8)
            "{i}Pingo suspira no lugar de todo mundo.{/i}"
            $ g2_cam25_animal(0.58, 0.32, 1.08, t=2.4)
            favor_bento "Obrigado. Isso também não estava no folheto."
    $ g2_cam25_animal(0.66, 0.34, 1.05, t=2.2)
    menu (tipo="conversa"):
        joice "E você, já perdeu alguma coisa que depois voltou sozinha?"
        "Um guarda-chuva. Três anos depois.":
            $ favor_escolher("plaquinha", "voltou", "guarda_chuva")
            favor_bento "Fala baixo. Ele conhece essa palavra."
        "Uma meia. Nunca tive explicação.":
            $ favor_escolher("plaquinha", "voltou", "meia")
            joice "Meia não volta. Ela manda outra parecida, e a gente aceita."
        "Nunca. Comigo só vai.":
            $ favor_escolher("plaquinha", "voltou", "nunca")
            joice "Então eu costuro o seu nome por dentro do casaco. Estou falando sério."
    joice "Coleira pronta na semana que vem. Com costura dupla. E eu quero ver se ela funciona antes de ele precisar."
    favor_bento "Testar uma fuga?"
    joice "Testar a volta."
    $ favor_retornar("plaquinha", "preparar")
    return True


# A placa está resolvida, e falta a coleira: Bento pergunta, e quem joga chama Joice.
label favor_plaquinha_coleira:
    $ trio_tela()
    $ g2_bento("thinking", 1050, 1202, 0.70)
    $ g2_cam25_animal(0.50, 0.34, 1.06, t=2.0)
    favor_bento "Agora falta onde pendurar. Na loja só havia coleira com brilho, e o Pingo é discreto."
    menu (tipo="conversa"):
        favor_bento "Você conhece alguém que costure para um cliente que dorme durante a prova?"
        "Joice. Ela não confia em costura simples.":
            $ favor_escolher("plaquinha", "chamou_joice", "costura")
            favor_bento "Ótimo. Ele também não confia em pombo e puxa a guia."
        "Joice. Ela vai medir tudo duas vezes.":
            $ favor_escolher("plaquinha", "chamou_joice", "medir")
            favor_bento "Que meça três. Ele finge que não gosta de atenção."
        "Joice. Vou mandar uma foto do cadarço.":
            $ favor_escolher("plaquinha", "chamou_joice", "foto")
            favor_bento "Manda. O cadarço se explica sozinho."
    call mensagem_recebida_entrada("joice") from _favor_plaquinha_mensagem
    show joice portrait at retrato_remoto
    joice "(mensagem) Um cachorro?? Tô comprando botão aqui perto. Dez minutos"
    hide joice
    $ g2_bento("neutral", 1050, 1202, 0.70)
    show joice fita_neutral at g1_pe(1590, 0.62)
    with surge_g1
    $ g2_cam25_animal(0.66, 0.34, 1.06, t=2.0)
    menu (tipo="conversa"):
        joice "Oi, [player_name]! Cadê o meu cliente?"
        "Esse aí é o Pingo. E este é o Bento, que cuida dele.":
            $ favor_escolher("plaquinha", "apresentou", "pingo")
            favor_bento "Prazer. Nessa ordem mesmo."
        "Bento, esta é a Joice. A coleira fica com ela.":
            $ favor_escolher("plaquinha", "apresentou", "joice")
            favor_bento "Prazer, Joice. Não repara no cadarço. É do meu tênis."
    # Quem fez o painel da página antes já ouviu falar da encomenda: os dois só se conheciam por mensagem.
    if "painel" in pagina_etapas():
        favor_bento "Espera. Joice das tulipas? A encomenda lá na página é minha."
        joice "Então o Bento das tulipas é você! As suas já estão começadas. Hoje eu cuido da coleira."
    favor_bento "[player_name] cortou a minha lista até caber em três centímetros."
    joice "Faz isso o dia inteiro no estágio. Hoje está fazendo hora extra para cachorro."
    return


label favor_plaquinha_conferir:
    # A calçada de acesso, na luz da hora. O portão fica no fundo, à esquerda.
    $ placa_de_perto()
    with g2_entra
    $ g2_cam25_animal(0.42, 0.50, 1.10, t=2.8)
    "{i}[NOME_FAVOR_BENTO] precisa de alguém que o Pingo não conheça tão bem para fazer de conta que o encontrou. Pediu que fosse você. [NOME_JOICE] veio junto, para ver a costura funcionar.{/i}"
    "{i}Pingo usa a coleira nova com a naturalidade de quem sempre foi elegante. [NOME_FAVOR_BENTO] segura a guia com as duas mãos.{/i}"
    $ g2_corte("pontes_rua")
    $ g2_animal("pingo_sentado", 1130, 1000, 0.18)
    $ g2_bento("guia_neutral", 800, 1283, 0.62)
    show joice campus_neutral at g1_pe(1400, 0.58)
    with g2_entra
    $ g2_cam25_animal(0.52, 0.46, 1.08, t=2.8)
    menu (tipo="conversa", coluna=(330, 620)):
        favor_bento "[player_name], hoje o papel principal é seu. Você já achou um cachorro na rua?"
        "Já. Ele me seguiu até em casa.":
            $ favor_escolher("plaquinha", "achou", "sim")
            favor_bento "Então quem achou foi ele. O Pingo trabalha do mesmo jeito."
        "Nunca. É a minha estreia.":
            $ favor_escolher("plaquinha", "achou", "nunca")
            favor_bento "Começa com um fácil. Ele já se acha encontrado."
    favor_bento "O plano é este. Ele se perde de mentira, a dez metros, com você do lado. Eu fico no portão e não interfiro."

    # Bento sai do primeiro plano e observa do portão.
    $ g2_corte()
    $ g2_animal("pingo_sentado", 1010, 1020, 0.20)
    $ g2_bento(*PLACA_PORTAO)
    show joice campus_neutral at g1_pe(1130, 0.58)
    with g2_entra
    $ g2_cam25_animal(0.50, 0.46, 1.06, t=2.4)
    joice "Ele já está interferindo com os olhos."
    favor_bento "Estou piscando. É permitido."
    # Na altura de quem se abaixa: Pingo de perto, Bento no portão.
    $ placa_de_perto()
    with g2_entra
    $ g2_cam25_animal(0.50, 0.58, 1.10, t=2.4)
    "{i}Você se abaixa como quem acabou de encontrar o Pingo. A plaquinha está virada para dentro. Precisa girar.{/i}"
    joice "Você achou o primeiro defeito. O peso ficou do lado errado. Anotado. Continua."
    $ trio_tela("placa_pingo", "minimo", "direita")
    "{i}Na frente, dá para ler: Pingo, um telefone, tenho medo de guarda-chuva. No verso, a câmera encontra o código e abre a página. A página diz: não encontrada.{/i}"
    $ trio_tela("placa_pingo", "quebrada", "direita")
    $ g2_corte("pontes_rua")
    $ g2_animal("pingo_sentado", 1010, 1020, 0.20)
    $ g2_bento(*PLACA_PORTAO)
    show joice campus_neutral at g1_pe(1130, 0.58)
    with g2_entra
    $ g2_cam25_animal(0.42, 0.44, 1.12, t=2.2)
    favor_bento "Mas ontem abria!"
    favor_bento "Ontem ela se chamava ‘pingo’. À noite achei seco e mudei para ‘pingo, cão simpático’. Só mudei o nome."
    show joice campus_thinking at g1_pe(1130, 0.58)
    joice "Mudou o endereço. O metal continua procurando o antigo."
    favor_bento "Então eu gravei um caminho e troquei a casa de lugar. Com o cachorro dentro."
    menu (tipo="conversa", coluna=(330, 620)):
        favor_bento "Como você resolveria, sem eu ter que gravar outro cachorro?"
        "Fixar um endereço que nunca muda, e deixar que ele leve à página da vez":
            $ favor_escolher("plaquinha", "endereco", "fixo")
            $ trio_tela("placa_pingo", "fixo", "direita")
            favor_bento "O endereço fica quieto e a página pode mudar. Como a caixa de correio e a mobília."
        "Gravar outra plaquinha com o endereço novo":
            $ favor_escolher("plaquinha", "endereco", "regravar")
            joice "Gravo. São quinze reais e três dias. E quando ele mudar para ‘pingo, cão simpático e pontual’?"
            favor_bento "Eu tinha pensado em pontual, sim."
            $ trio_tela("placa_pingo", "fixo", "direita")
            "{i}Cada mudança pediria outro metal, e o Pingo passaria três dias com o endereço errado. Vocês usam um endereço fixo, que leva à página atual, seja qual for o nome dela.{/i}"
        "Combinar que ninguém mais muda a página":
            $ favor_escolher("plaquinha", "endereco", "congelar")
            favor_bento "Combinado. Não mudo mais nada."
            joice "O remédio não ia mudar em maio?"
            favor_bento "Ia. Quebrei o combinado em oito segundos."
            $ trio_tela("placa_pingo", "fixo", "direita")
            "{i}A página existe justamente para poder mudar. O que precisa ficar parado é o endereço. Vocês gravam um endereço fixo, que leva à página atual.{/i}"
    show joice campus_neutral at g1_pe(1130, 0.58)
    $ trio_tela()
    $ g2_cam25_animal(0.62, 0.48, 1.10, t=2.0)
    joice "Regravo o verso hoje. E passo o furo para o outro lado, que ela para de virar."
    $ g2_cam25_animal(0.42, 0.44, 1.10, t=2.0)
    favor_bento "Enquanto isso o telefone da frente funciona. Se fosse só o código, hoje ele estaria perdido de verdade."
    favor_bento "Falta testar com pouca luz, molhada e com um telefone que não seja o meu. Você tenta com o seu? O meu já conhece o caminho."
    $ trio_tela()
    $ placa_de_perto()
    with g2_entra
    $ trio_tela("placa_pingo", "molhada", "direita")
    $ g2_cam25_animal(0.50, 0.58, 1.08, t=2.4)
    "{i}Você molha a plaquinha com a garrafa, apaga a lanterna e usa o seu telefone. Na frente, os números continuam legíveis. Você liga.{/i}"
    # O celular de Bento toca a dez metros.
    $ trio_tela()
    $ g2_bento("telefone", *PLACA_LONGE)
    $ g2_cam25_animal(0.34, 0.40, 1.14, t=2.4)
    menu (tipo="conversa"):
        favor_bento "Alô? Quem fala?"
        "Encontrei um cão caramelo, muito tranquilo.":
            $ favor_escolher("plaquinha", "ligacao", "encontrei")
            favor_bento "Tranquilo. É ele. Ele estava tranquilo..."
        "Estou com o Pingo aqui. Ele está bem.":
            $ favor_escolher("plaquinha", "ligacao", "bem")
            favor_bento "Está bem. Pode repetir essa parte? Só essa."
            "{i}Você repete.{/i}"
        "É da casa do Pingo, cão simpático?":
            $ favor_escolher("plaquinha", "ligacao", "simpatico")
            favor_bento "É. É da casa dele. Simpático, isso, muito simpático."
    favor_bento "Ele é meu. Fica com ele, por favor? Eu estou... eu estou chegando."
    # Ele corre os dez metros. Quem não quer movimento já o vê perto.
    $ g2_corte("pontes_rua")
    $ g2_animal("pingo_sentado", 1010, 1020, 0.20)
    show joice campus_neutral at g1_pe(1130, 0.58)
    $ placa_bento_corre()
    with g2_entra
    "{i}São dez metros. [NOME_FAVOR_BENTO] vem correndo assim mesmo.{/i}"
    $ g2_cam25_animal(0.56, 0.48, 1.12, t=2.4)
    joice "Eu sei que era teste. Mas eu quase chorei no meu molde."
    favor_bento "Era isso que faltava na terça. Alguém para ficar com ele até eu chegar. Obrigado por ter sido você."
    $ favor_retornar("plaquinha", "retorno")
    $ favor_concluir("plaquinha", "volta_testada")
    call favor_historia_presente("plaquinha", "bento_plaquinha_teste", _("Bento entrega a primeira plaquinha, a que virava para dentro. Fez dela um chaveiro. No verso, o código continua levando a lugar nenhum. ‘Para lembrar de testar’, ele explica.")) from _favor_plaquinha_presente
    call favor_historia_acesso("plaquinha", _("Bento quer refazer o folheto do plantão com o que aprendeu e pergunta se você passaria na sala outro dia. A plaquinha do Pingo já está pronta.")) from _favor_plaquinha_acesso
    return True


label favor_plaquinha_folheto:
    # Bento sentado ao lado da almofada, Joice de pé.
    $ g2_corte("animais_sala")
    $ g2_animal("pingo_deitado", 520, 736, 0.22)
    $ g2_bento_pose("bento_sentado", g2_bento_cadeira, zorder=42)
    show joice campus_neutral at g1_pe(1060, 0.62)
    with g2_entra
    $ g2_cam25_animal(0.30, 0.44, 1.10, t=3.0)
    favor_bento "[player_name]! O folheto era o combinado, eu sei. Mas eu queria que você soubesse disto primeiro. Aconteceu. Ligaram ontem, às nove da noite. Um número que eu não conhecia."
    $ g2_cam25_animal(0.24, 0.58, 1.20, t=2.6)
    "{i}Você olha para baixo. Pingo está ali, inteiro, com o queixo no seu tênis. [NOME_JOICE], que veio com você, confere a costura de longe.{/i}"
    favor_bento "Ele estava do meu lado. Era uma menina no ponto de ônibus. Leu a plaquinha enquanto fazia carinho e quis saber se o guarda-chuva dela, fechado, podia."
    $ g2_cam25_animal(0.42, 0.40, 1.08, t=2.4)
    "{i}Você pergunta o que ele respondeu.{/i}"
    favor_bento "Que fechado podia. Passei o telefone para perto dele, por educação. Ele respirou."
    $ g2_cam25_animal(0.22, 0.40, 1.14, t=2.4)
    favor_bento "Agora sim, o folheto que você veio ver. Tirei ‘mantenha a calma’. Eu escrevi isso há três anos. Quem escreveu nunca tinha perdido ninguém na chuva."
    menu (tipo="conversa", coluna=(1590, 620)):
        favor_bento "Você passou por isso comigo. O que você poria no lugar?"
        "‘Escolha hoje três pessoas para avisar’":
            $ favor_escolher("plaquinha", "folheto", "tres")
            favor_bento "Hoje. Antes da chuva. Três nomes cabem na geladeira."
        "‘Peça a alguém para testar a plaquinha com você’":
            $ favor_escolher("plaquinha", "folheto", "testar")
            favor_bento "A pessoa se perde de mentira e alguém liga. É o melhor teste que eu já fiz, e quase não precisei correr."
    show joice campus_positive at g1_pe(1060, 0.62)
    $ g2_cam25_animal(0.52, 0.34, 1.08, t=2.2)
    joice "Eu faço dez coleiras com o furo do lado certo. O Pátio Animal paga o couro, eu pago a paciência."
    $ g2_cam25_animal(0.30, 0.42, 1.08, t=2.2)
    favor_bento "Isso de pedir ajuda pega, [player_name]. Ontem pedi açúcar à Marta. Eu nem tomo café doce. Só queria treinar."
    menu (tipo="conversa", coluna=(1590, 620)):
        joice "E você? Já pediu ajuda para alguém esta semana?"
        "Pedi. Doeu menos do que eu esperava.":
            $ favor_escolher("plaquinha", "pediu", "sim")
            favor_bento "Dói na primeira frase. Depois a pessoa já está procurando a chave."
        "Ainda não. Estou devendo para mim.":
            $ favor_escolher("plaquinha", "pediu", "devendo")
            favor_bento "Começa pelo açúcar. É um pedido pequeno e ninguém pergunta o motivo."
        "Vou pedir agora: alguém me arruma um café?":
            $ favor_escolher("plaquinha", "pediu", "cafe")
            joice "Arrumo. Viu? Nem precisou treinar."
    $ g2_cam25_animal(0.28, 0.56, 1.18, t=2.6)
    "{i}Pingo se levanta, dá uma volta e deita outra vez no mesmo lugar.{/i}"
    favor_bento "Olha aí. Fugiu e voltou. Todo dia ele treina também."
    $ favor_retornar("plaquinha", "continuidade")
    return True
