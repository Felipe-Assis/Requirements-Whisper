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
        config.show("favor_pessoa", what=rosto_vivo("images/characters/bento/positive.png", "favor_pessoa", "favor_bento"), at_list=[lugar])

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
    with corte_de_plano
    "{i}O recado no mural do Centro Pontes era de [NOME_FAVOR_BENTO]: ‘Procuro alguém que saiba cortar texto. É para um cachorro.’ Você passa os dias enxugando requisito. Respondeu que vinha.{/i}"
    "{i}Na sala, Pingo dorme de lado. Em volta do pescoço, no lugar da coleira, há um cadarço azul.{/i}"
    $ g2_cam25_animal(0.66, 0.38, 1.08, t=3.0)
    favor_bento "Tu veio mesmo, que maneiro! Não repara, é provisório. O cadarço é do meu tênis. A gente tá andando meio solto, eu e ele."
    call convivencia_trocar_contato("favor_bento") from _favor_plaquinha_contato
    "{i}Você pergunta o que houve com a coleira.{/i}"
    $ g2_bento("thinking")
    favor_bento "Arrebentou na terça, naquela chuva, e o Pingo sumiu. Foi vinte minutos, pô. Vinte minutos."
    favor_bento "Um senhor lá de baixo achou ele embaixo de um caminhão e saiu batendo de porta em porta. E o Pingo sem telefone nenhum no pescoço."
    $ g2_cam25_animal(0.74, 0.34, 1.16, t=2.4)
    favor_bento "Ele já voltou, já comeu, já esqueceu. Eu é que tô na terça até agora."
    $ g2_bento("neutral")
    $ g2_cam25_animal(0.66, 0.36, 1.06, t=2.0)
    favor_bento "Não contei pra ninguém não. Fiquei na minha, achando que o susto ia passar sozinho."
    favor_bento "Tu me dá uma moral? É coisa de quarenta e cinco minutos. Sozinho eu não consigo decidir o que botar nessa plaquinha."
    call favor_historia_convite("plaquinha") from _favor_plaquinha_convite
    if not _return:
        favor_bento "De boa! O cadarço aguenta mais um pouco. E hoje ele nem tem plano nenhum."
        return False

    # Vocês chegam mais perto da mesa, e a placa entra em primeiro plano.
    $ g2_corte()
    $ g2_animal("pingo_cadarco", 520, 736, 0.22)
    $ g2_bento("neutral", 1150, 1202, 0.70)
    with corte_de_plano
    $ trio_tela("placa_pingo", "vazia", "direita")
    $ g2_cam25_animal(0.48, 0.34, 1.05, t=2.4)
    "{i}O espaço é este: três centímetros. Você pede que ele leia o que quer pôr.{/i}"
    favor_bento "Pingo, [NOME_FAVOR_BENTO], Rua da Ladeira, número, apartamento, celular, trabalho das oito às cinco. Tem medo de guarda-chuva, não deixa mexer na pata esquerda e toma remédio às sete."
    $ g2_bento("thinking", 1150, 1202, 0.70)
    favor_bento "Ih, falando assim, isso nem é mais plaquinha. É uma toalha de mesa!"
    favor_bento "Por isso que eu botei o recado lá. Eu fico achando que vou tirar logo o que ia fazer falta."
    "{i}Você relê a lista pensando em quem acabou de achar o Pingo na rua.{/i}"
    menu (tipo="conversa", coluna=(560, 760)):
        favor_bento "Se fosse tu que achasse o Pingo, o que é que tinha que tá escrito?"
        "Na frente, só Pingo, um telefone e ‘tenho medo de guarda-chuva’":
            $ favor_escolher("plaquinha", "gravar", "minimo")
            $ trio_tela("placa_pingo", "minimo", "direita")
            $ g2_bento("positive", 1150, 1202, 0.70)
            favor_bento "Dá pra ligar, dá pra chamar pelo nome, e ninguém assusta ele. O remédio nem precisa ir no metal."
        "Tudo o que está na lista, em letra pequena":
            $ favor_escolher("plaquinha", "gravar", "tudo")
            $ trio_tela("placa_pingo", "tudo", "direita")
            "{i}Coube. Você dá dois passos para trás e pede que ele leia dali, sem encostar no cachorro.{/i}"
            favor_bento "Dá não... E olha o mole que eu ia dar! Quem ler isso fica sabendo onde eu moro e que das oito às cinco não tem ninguém em casa."
            $ trio_tela("placa_pingo", "minimo", "direita")
            "{i}Cada informação ali tinha uma boa intenção. Juntas, elas contam demais a quem só precisava de um telefone. Vocês cortam até sobrar o nome, um número e o aviso do guarda-chuva.{/i}"
        "Só um código QR, que abre uma página com tudo":
            $ favor_escolher("plaquinha", "gravar", "qr")
            $ trio_tela("placa_pingo", "qr", "direita")
            favor_bento "Caraca, moderno! Só que o senhor que achou ele na terça tem telefone de botão."
            $ trio_tela("placa_pingo", "minimo", "direita")
            "{i}O código ajuda, mas não pode ser o único caminho. Na frente entram o nome, um telefone e o aviso do guarda-chuva. O código vai para o verso.{/i}"
    $ g2_bento("neutral", 1150, 1202, 0.70)
    $ rw_audio_direct("climax")
    $ trio_tela("placa_pingo", "verso", "direita")
    favor_bento "E atrás vai um código que abre a página. Meu endereço e meu horário ficam de fora dela também, hein! Se o remédio mudar, eu mexo lá e pronto."
    "{i}Você resume: a frente é o que não pode falhar, e o verso é o que pode mudar.{/i}"
    $ g2_bento("positive", 1150, 1202, 0.70)
    favor_bento "Pô, tu devia trabalhar com isso!"
    call favor_plaquinha_coleira from _favor_plaquinha_coleira

    $ rw_audio_direct("calma")
    $ trio_cg("favor_plaquinha")
    "{i}[NOME_JOICE] passa a fita no pescoço do Pingo e dita a medida para você anotar. Ele abre um olho, aprova e volta a dormir.{/i}"
    favor_bento "Na terça eu gritei o nome dele em quatro ruas. Nunca tinha gritado aqui. Geral abriu a janela pra ver, e eu ainda pedi desculpa."
    favor_bento "E sou eu que ensino isso pros outros, sabia? O folheto é meu: ‘Se o seu animal fugir, avise os vizinhos.’ E eu não avisei ninguém."
    $ cg_retirar(animar=False)

    $ g2_animal("pingo_cadarco", 520, 736, 0.22)
    $ g2_bento("thinking", 1050, 1202, 0.70)
    show joice fita_neutral at g1_pe(1590, 0.62)
    with corte_de_plano
    $ g2_cam25_animal(0.52, 0.32, 1.10, t=2.6)
    menu (tipo="conversa", coluna=(560, 760)):
        favor_bento "E se fosse hoje? Se eu te ligasse no meio da chuva, ia incomodar?"
        "Não seria. Da próxima vez, me liga.":
            $ favor_escolher("plaquinha", "avisar", "liga")
            $ g2_bento("positive", 1150, 1202, 0.70)
            favor_bento "Olha que eu ligo, hein? Vou pedir desculpa antes, mas vou ligar!"
        "Quem mais você quer avisar da próxima vez?":
            $ favor_escolher("plaquinha", "avisar", "quem")
            $ g2_bento("neutral", 1150, 1202, 0.70)
            favor_bento "A Aline. A Marta, lá do prédio. E tu, se não for incômodo. Três já dá um grupo, e de grupo eu entendo!"
        "Ficar um pouco ali, sem dizer nada":
            $ favor_escolher("plaquinha", "avisar", "ficar")
            $ g2_cam25_animal(0.28, 0.56, 1.16, t=2.8)
            "{i}Pingo suspira no lugar de todo mundo.{/i}"
            $ g2_cam25_animal(0.58, 0.32, 1.08, t=2.4)
            favor_bento "Valeu, de coração. Isso também não tava no folheto."
    $ g2_cam25_animal(0.66, 0.34, 1.05, t=2.2)
    menu (tipo="conversa"):
        joice "E você, já perdeu alguma coisa que depois voltou sozinha?"
        "Um guarda-chuva. Três anos depois.":
            $ favor_escolher("plaquinha", "voltou", "guarda_chuva")
            favor_bento "Fala baixo! Essa palavra ele conhece."
        "Uma meia. Nunca tive explicação.":
            $ favor_escolher("plaquinha", "voltou", "meia")
            joice "Meia não volta. Ela manda outra parecida, e a gente aceita."
        "Nunca. Comigo só vai.":
            $ favor_escolher("plaquinha", "voltou", "nunca")
            joice "Então eu costuro o seu nome por dentro do casaco. Tô falando sério."
    joice "A coleira fica pronta na semana que vem, com costura dupla. E eu quero ver se ela funciona antes de ele precisar."
    favor_bento "Testar uma fuga?"
    joice "Testar a volta."
    $ favor_retornar("plaquinha", "preparar")
    return True


# A placa está resolvida, e falta a coleira: Bento pergunta, e quem joga chama Joice.
label favor_plaquinha_coleira:
    $ trio_tela()
    $ g2_bento("thinking", 1050, 1202, 0.70)
    $ g2_cam25_animal(0.50, 0.34, 1.06, t=2.0)
    favor_bento "Agora falta onde pendurar. Na loja só tinha coleira cheia de brilho, e o Pingo é na dele."
    menu (tipo="conversa"):
        favor_bento "Tu conhece alguém que costure pra um cliente que dorme no meio da prova?"
        "Joice. Ela não confia em costura simples.":
            $ favor_escolher("plaquinha", "chamou_joice", "costura")
            favor_bento "Então vão se dar bem. O Pingo não confia em pombo. Viu um, mete o pé e me arrasta junto!"
        "Joice. Ela vai medir tudo duas vezes.":
            $ favor_escolher("plaquinha", "chamou_joice", "medir")
            favor_bento "Pode medir até três. Ele faz charme, mas se amarra numa atenção."
        "Joice. Vou mandar uma foto do cadarço.":
            $ favor_escolher("plaquinha", "chamou_joice", "foto")
            favor_bento "Manda! O cadarço já conta a história toda."
    $ papo_responder("joice", "joice_plaquinha:eu", _("vem ajudar a fazer uma plaquinha? É pra um cachorro"))
    call mensagem_recebida_entrada("joice") from _favor_plaquinha_mensagem
    show joice portrait at retrato_remoto
    joice "(mensagem) um cachorro?? Tô comprando botão aqui perto. Chego aí em dez minutos"
    $ papo_guardar("joice", "joice_plaquinha:2")
    hide joice
    $ g2_bento("neutral", 1050, 1202, 0.70)
    show joice fita_neutral at g1_pe(1590, 0.62)
    with surge_g1
    $ g2_cam25_animal(0.66, 0.34, 1.06, t=2.0)
    menu (tipo="conversa"):
        joice "Oi! Cadê o meu cliente?"
        "Esse aí é o Pingo. E este é o Bento, que cuida dele.":
            $ favor_escolher("plaquinha", "apresentou", "pingo")
            favor_bento "Prazer. É nessa ordem mesmo, o Pingo primeiro."
        "Bento, esta é a Joice. A coleira fica com ela.":
            $ favor_escolher("plaquinha", "apresentou", "joice")
            favor_bento "Prazer, Joice! Não repara no cadarço, que é do meu tênis."
    # Quem fez o painel da página antes já ouviu falar da encomenda: os dois só se conheciam por mensagem.
    if "painel" in pagina_etapas():
        favor_bento "Caraca, a Joice das tulipas? A encomenda lá na página é minha!"
        joice "Então o Bento das tulipas é você! As suas eu já comecei. Hoje eu cuido da coleira."
    favor_bento "Essa pessoa aqui pegou a minha lista e cortou até caber em três centímetros."
    joice "Ah, você faz isso o dia inteiro no estágio! Hoje é hora extra pra cachorro."
    return


label favor_plaquinha_conferir:
    # A calçada de acesso, na luz da hora. O portão fica no fundo, à esquerda.
    $ placa_de_perto()
    with corte_de_plano
    $ g2_cam25_animal(0.42, 0.50, 1.10, t=2.8)
    "{i}[NOME_FAVOR_BENTO] precisa de alguém que o Pingo não conheça tão bem para fazer de conta que o encontrou. Pediu que fosse você. [NOME_JOICE] veio junto, para ver a costura funcionar.{/i}"
    "{i}Pingo usa a coleira nova com a naturalidade de quem sempre foi elegante. [NOME_FAVOR_BENTO] segura a guia com as duas mãos.{/i}"
    $ g2_corte("pontes_rua")
    $ g2_animal("pingo_sentado", 1130, 1000, 0.18)
    $ g2_bento("guia_neutral", 800, 1283, 0.62)
    show joice campus_neutral at g1_pe(1400, 0.58)
    with corte_de_plano
    $ g2_cam25_animal(0.52, 0.46, 1.08, t=2.8)
    menu (tipo="conversa", coluna=(330, 620)):
        favor_bento "Hoje a estrela é tu! Já achou um cachorro na rua?"
        "Já. Ele me seguiu até em casa.":
            $ favor_escolher("plaquinha", "achou", "sim")
            favor_bento "Então foi ele que te achou, pô! O Pingo faz igualzinho."
        "Nunca. É a minha estreia.":
            $ favor_escolher("plaquinha", "achou", "nunca")
            favor_bento "Então começa com um fácil. Esse aí já se acha encontrado."
    favor_bento "É assim: ele se perde de mentira, a dez metros, com você do lado. Eu fico no portão e não me meto."

    # Bento sai do primeiro plano e observa do portão.
    $ g2_corte()
    $ g2_animal("pingo_sentado", 1010, 1020, 0.20)
    $ g2_bento(*PLACA_PORTAO)
    show joice campus_neutral at g1_pe(1130, 0.58)
    with corte_de_plano
    $ g2_cam25_animal(0.50, 0.46, 1.06, t=2.4)
    joice "Ele já tá interferindo com os olhos."
    favor_bento "Qual foi? Eu só tô piscando! Piscar pode."
    # Na altura de quem se abaixa: Pingo de perto, Bento no portão.
    $ placa_de_perto()
    with corte_de_plano
    $ g2_cam25_animal(0.50, 0.58, 1.10, t=2.4)
    "{i}Você se abaixa como quem acabou de encontrar o Pingo. A plaquinha está virada para dentro. Precisa girar.{/i}"
    joice "Você achou o primeiro defeito! O peso ficou do lado errado. Anotei. Continua."
    $ trio_tela("placa_pingo", "minimo", "direita")
    $ foto_codigo = "pingo"
    "{i}Na frente, dá para ler: Pingo, um telefone, tenho medo de guarda-chuva. No verso, a câmera encontra o código e abre a página. A página diz: não encontrada.{/i}"
    $ trio_tela("placa_pingo", "quebrada", "direita")
    $ g2_corte("pontes_rua")
    $ g2_animal("pingo_sentado", 1010, 1020, 0.20)
    $ g2_bento(*PLACA_PORTAO)
    show joice campus_neutral at g1_pe(1130, 0.58)
    with corte_de_plano
    $ g2_cam25_animal(0.42, 0.44, 1.12, t=2.2)
    favor_bento "Ué, mas ontem abria!"
    favor_bento "Ontem ela se chamava ‘pingo’. De noite eu achei meio seco e botei ‘pingo, cão simpático’. Mas eu só mudei o nome!"
    show joice campus_thinking at g1_pe(1130, 0.58)
    $ foto_codigo = None
    joice "Só que aí mudou o endereço também. O código da plaquinha ainda abre o antigo."
    favor_bento "Caraca, então eu gravei o caminho e mudei a casa de lugar. Com o cachorro dentro!"
    menu (tipo="conversa", coluna=(330, 620)):
        favor_bento "E como é que a gente desenrola isso sem gravar outra plaquinha?"
        "Fixar um endereço que nunca muda, e deixar que ele leve à página da vez":
            $ favor_escolher("plaquinha", "endereco", "fixo")
            $ trio_tela("placa_pingo", "fixo", "direita")
            favor_bento "Ah, saquei! Na plaquinha fica sempre o mesmo endereço. Aí, se eu mudar a página de novo, é só fazer ele levar pra nova. Que nem trocar os móveis e deixar a caixa de correio no lugar!"
        "Gravar outra plaquinha com o endereço novo":
            $ favor_escolher("plaquinha", "endereco", "regravar")
            joice "Gravo. São quinze reais e três dias. E quando ele mudar pra ‘pingo, cão simpático e pontual’?"
            favor_bento "Pior que eu tinha pensado em pontual mesmo..."
            $ trio_tela("placa_pingo", "fixo", "direita")
            "{i}Cada mudança pediria outro metal, e o Pingo passaria três dias com o endereço errado. Vocês usam um endereço fixo, que leva à página atual, seja qual for o nome dela.{/i}"
        "Combinar que ninguém mais muda a página":
            $ favor_escolher("plaquinha", "endereco", "congelar")
            favor_bento "Já é! Não encosto em mais nada."
            joice "Mas o remédio não ia mudar em maio?"
            favor_bento "Ia... Pô, durei oito segundos!"
            $ trio_tela("placa_pingo", "fixo", "direita")
            "{i}A página existe justamente para poder mudar. Vocês escolhem um endereço fixo para o código e conferem se ele leva à página atual, mesmo depois de outra troca de nome.{/i}"
    show joice campus_neutral at g1_pe(1130, 0.58)
    $ trio_tela()
    $ g2_cam25_animal(0.62, 0.48, 1.10, t=2.0)
    joice "Só o verso dá pra gravar hoje mesmo. Ainda bem que eu trouxe outra, já com a frente pronta! Vou pôr o código novo nessa, com o furo do outro lado."
    $ g2_cam25_animal(0.42, 0.44, 1.10, t=2.0)
    favor_bento "Ainda bem que o telefone da frente funciona. Se fosse só o código, hoje ele ia tá perdido de verdade."
    favor_bento "Falta testar com pouca luz, molhada e com outro telefone, que o meu já sabe o caminho. Bora com o seu?"
    $ trio_tela()
    $ placa_de_perto()
    with corte_de_plano
    $ trio_tela("placa_pingo", "molhada", "direita")
    $ g2_cam25_animal(0.50, 0.58, 1.08, t=2.4)
    "{i}Na segunda plaquinha, a câmera do seu celular abre a página do Pingo. Você molha a plaquinha com a água da garrafa e apaga a lanterna. Na frente, os números continuam legíveis. Você liga.{/i}"
    # O celular de Bento toca a dez metros.
    $ trio_tela()
    $ g2_bento("telefone", *PLACA_LONGE)
    $ g2_cam25_animal(0.34, 0.40, 1.14, t=2.4)
    menu (tipo="conversa"):
        favor_bento "Alô? Quem é?"
        "Encontrei um cão caramelo, muito tranquilo.":
            $ favor_escolher("plaquinha", "ligacao", "encontrei")
            favor_bento "Tranquilo? É ele! Quer dizer, ele tava tranquilo..."
        "Estou com o Pingo aqui. Ele está bem.":
            $ favor_escolher("plaquinha", "ligacao", "bem")
            favor_bento "Ele tá bem! Repete essa parte? Só essa."
            "{i}Você repete.{/i}"
        "É da casa do Pingo, cão simpático?":
            $ favor_escolher("plaquinha", "ligacao", "simpatico")
            favor_bento "É! É da casa dele, sim! Simpático, isso, simpático pra caramba!"
    favor_bento "Ele é meu! Segura ele aí, por favor? Eu tô... eu tô chegando!"
    # Ele corre os dez metros. Quem não quer movimento já o vê perto.
    $ g2_corte("pontes_rua")
    $ g2_animal("pingo_sentado", 1010, 1020, 0.20)
    show joice campus_neutral at g1_pe(1130, 0.58)
    $ placa_bento_corre()
    with corte_de_plano
    "{i}São dez metros. [NOME_FAVOR_BENTO] vem correndo assim mesmo.{/i}"
    $ g2_cam25_animal(0.56, 0.48, 1.12, t=2.4)
    joice "Eu sei que era teste, mas eu quase chorei em cima do meu molde."
    favor_bento "Foi isso que faltou na terça. Alguém pra ficar com ele até eu chegar. Valeu por ter sido você."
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
    with corte_de_plano
    $ g2_cam25_animal(0.30, 0.44, 1.10, t=3.0)
    $ foto_codigo = "fixo"
    favor_bento "Tu veio! O combinado era o folheto, eu sei, mas deixa eu te contar uma parada primeiro. Aconteceu! Ontem, nove da noite, me ligaram de um número que eu não conhecia."
    $ g2_cam25_animal(0.24, 0.58, 1.20, t=2.6)
    "{i}Você olha para baixo. Pingo está ali, inteiro, com o queixo no seu tênis. [NOME_JOICE], que veio com você, confere a costura de longe.{/i}"
    favor_bento "Ele tava do meu lado, de boa! Era uma menina lá do ponto de ônibus. Mais cedo ela fez carinho nele e leu a plaquinha. Queria saber se com o guarda-chuva fechado podia."
    $ g2_cam25_animal(0.42, 0.40, 1.08, t=2.4)
    "{i}Você pergunta o que ele respondeu.{/i}"
    favor_bento "Falei que fechado tava liberado. E botei o telefone pertinho dele, por educação. Ele respirou."
    $ g2_cam25_animal(0.22, 0.40, 1.14, t=2.4)
    $ foto_codigo = None
    favor_bento "Agora, sim, o folheto que você veio ver. Tirei o ‘mantenha a calma’. Quem escreveu isso fui eu, três anos atrás, e eu nunca tinha perdido ninguém na chuva."
    menu (tipo="conversa", coluna=(1590, 620)):
        favor_bento "Tu passou por isso comigo. Botava o que no lugar?"
        "‘Escolha hoje três pessoas para avisar’":
            $ favor_escolher("plaquinha", "folheto", "tres")
            favor_bento "Hoje mesmo, antes de chover! Três nomes cabem na geladeira."
        "‘Peça a alguém para testar a plaquinha com você’":
            $ favor_escolher("plaquinha", "folheto", "testar")
            favor_bento "A gente finge que o Pingo se perdeu, e quem acha liga. Melhor teste da vida! E olha que eu quase nem corri."
    show joice campus_positive at g1_pe(1060, 0.62)
    $ g2_cam25_animal(0.52, 0.34, 1.08, t=2.2)
    joice "Eu faço dez coleiras com o furo do lado certo. O couro o Pátio Animal paga, e a paciência fica por minha conta."
    $ g2_cam25_animal(0.30, 0.42, 1.08, t=2.2)
    favor_bento "Pedir ajuda vicia, papo reto! Ontem eu pedi açúcar pra Marta, e eu nem tomo café doce. Era só pra treinar."
    menu (tipo="conversa", coluna=(1590, 620)):
        joice "E você? Já pediu ajuda pra alguém essa semana?"
        "Pedi. Doeu menos do que eu esperava.":
            $ favor_escolher("plaquinha", "pediu", "sim")
            favor_bento "Só dói na primeira frase. Quando tu vê, a pessoa já tá procurando a chave."
        "Ainda não. Estou devendo para mim.":
            $ favor_escolher("plaquinha", "pediu", "devendo")
            favor_bento "Começa pelo açúcar. É coisa pequena, e ninguém pergunta o motivo."
        "Vou pedir agora: alguém me arruma um café?":
            $ favor_escolher("plaquinha", "pediu", "cafe")
            joice "Arrumo! Viu? Nem precisou treinar."
    $ g2_cam25_animal(0.28, 0.56, 1.18, t=2.6)
    "{i}Pingo se levanta, dá uma volta e deita outra vez no mesmo lugar.{/i}"
    favor_bento "Olha lá o cria! Fugiu e voltou. Esse aí treina todo dia."
    $ favor_retornar("plaquinha", "continuidade")
    return True
