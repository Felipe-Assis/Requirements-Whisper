# momentos_curtos.rpy
# Momentos que toda rota vê: a lista na geladeira e a blusa (semana 1), mudei de número e a louça
# de hoje (2), o pudim (3), a fórmula (passagem para a 5) e o aviso (caminho da 6). Entram em
# im_ponto_parada, por onde as três rotas passam mesmo com o tempo livre pulado; mudei de número
# entra na noite em casa da semana 2.
# Nenhum tem resposta certa nem recompensa, e o dia e a hora de cada um valem só na cena. Só a louça volta depois: o
# epílogo mostra o que ficou no papel (papel_louca). momentos_vistos evita repetir. Junto, o cartaz da sopa (semana 6, opcional)
# e as ligações de domingo (story/ligacoes.rpy, story/vo.rpy).

default momentos_vistos = []
default momento_pudim = {}
# A foto da blusa que está aberta e se o ponto já foi achado.
default momento_foto_braco = False
default momento_foto_achou = False

init python:
    def momento_falta(mid):
        return mid not in store.momentos_vistos

    def momento_marcar(mid):
        if mid not in store.momentos_vistos:
            store.momentos_vistos.append(mid)

    def momento_mural_novo(copa):
        """O mural do quadro depois que o cartaz falso saiu: o aviso do balcão e uma notícia que todo mundo pode ler."""
        noticia = _("COPA DO ATERRO\nA segunda rodada mudou:\ndas 14h para as 16h") if copa else _("ACHADOS E PERDIDOS\n14 guarda-chuvas\nna secretaria")
        recado = _("leva água!") if copa else _("o meu é o preto")
        campus_mural(Composite((1000, 740),
            (70, 40), letreiro_suporte("nota", 400, 340, "#fff8eb"),
            (100, 85), letreiro_texto(_("Confirme pedidos de matrícula no balcão"), 340, 250, 54, "#1b3f8a"),
            (490, 270), letreiro_suporte("nota", 480, 420, "#ffe9ab"),
            (525, 320), letreiro_texto(noticia, 410, 230, 50, "#42382d"),
            (525, 580), letreiro_texto(recado, 410, 60, 44, "#77706a", uma_linha=True)))

# Os dois de sábado vêm antes do encontro com Joice, que pode ser no domingo.
label momentos_do_sabado(semana):
    $ renpy.dynamic(show_clock=False)
    if semana == 3 and momento_falta("pudim"):
        call momento_o_pudim from _momento_o_pudim
    elif semana == 5 and momento_falta("aviso"):
        call momento_o_aviso from _momento_o_aviso
    return

label momentos_da_semana(semana):
    $ renpy.dynamic("momento_relogio")
    $ momento_relogio = show_clock
    $ show_clock = False
    if semana == 1 and momento_falta("lista"):
        call momento_a_lista from _momento_a_lista
    if semana == 1 and momento_falta("mangas") and joice_conhece():
        call momento_tres_mangas from _momento_tres_mangas
    elif semana == 2 and momento_falta("louca"):
        call momento_louca_de_hoje from _momento_louca_de_hoje
    elif semana == 3 and not ligacao_cede("vo_s3"):
        call ligacao_vo_s3 from _momento_ligacao_vo
    elif semana == 4 and momento_falta("formula"):
        # O mar vira o mês mesmo quando a conversa de Rafa fica para o domingo seguinte.
        call mar_virada from _momento_mar_virada
        if recados_cabe(de="npc_roommate"):
            call momento_a_formula from _momento_a_formula
    elif semana == 5:
        if not ligacao_cede("rafa_s5"):
            call ligacao_rafa_s5 from _momento_ligacao_rafa
        # Com a semana 4 cheia de conversa, Rafa escreve no domingo seguinte.
        if momento_falta("formula"):
            call momento_a_formula from _momento_a_formula_s5
    elif semana == 6:
        if current_route() == "saude" and not ligacao_cede("cesar_s6"):
            call ligacao_cesar_s6 from _momento_ligacao_cesar
        if not cartaz_sopa_visto and joice_conhece():
            call cartaz_sopa from _cartaz_sopa
    elif semana == 7 and current_route() == "startup" and not ligacao_cede("vinicius_s7"):
        call ligacao_vinicius_s7 from _momento_ligacao_vinicius
    $ show_clock = momento_relogio
    return


# ---------------- semana 1: a lista por cima da escala ----------------

# Também é por aqui que quem foi direto ao currículo conhece os dois papéis.
label momento_a_lista:
    $ cena_dia("domingo")
    $ cena_hora(*domingo_a_noite(20, 0))
    $ momento_marcar("lista")
    $ cam25_corta()
    scene bg cozinha_noite
    $ geladeira_prende("noite")
    with dissolve
    show screen geladeira_papeis(("lista", "escala"), cafe=True)
    with dissolve
    "{i}Domingo à noite, na cozinha. A lista de compras ganhou café e continua presa por cima da escala da louça.{/i}"
    "{i}Você fez a escala em novembro, com QR code e tudo. Pessoas cadastradas: por enquanto, você.{/i}"
    hide screen geladeira_papeis
    $ geladeira_solta()
    scene black
    with dissolve
    return


# ---------------- semana 1: a blusa que só serve parada ----------------

# O nome do label e a marca "mangas" vêm da primeira versão da cena e continuam nos saves.
label momento_tres_mangas:
    $ cena_dia("domingo")
    $ cena_hora(*domingo_a_noite(20, 40))
    $ momento_marcar("mangas")
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    "{i}Domingo à noite. O celular acende em cima da cama.{/i}"
    call mensagem_recebida_entrada("joice") from _momento_mangas_mensagem
    show joice portrait at retrato_remoto
    with dissolve
    joice "(mensagem) oii, pedi pra IA adaptar o molde de uma blusa minha de malha pra um tecido que não estica. Testei num lençol velho"
    $ papo_guardar("joice", "chega:joice_blusa", foto="images/momentos/blusa_parada.webp")
    joice "(mensagem) parada eu sou uma modelo. Aí fui me mexer e pronto 😅"
    $ papo_guardar("joice", "joice_blusa:2", foto="images/momentos/blusa_braco.webp")
    window hide
    call screen momento_foto
    window auto
    menu (tipo="conversa"):
        "O que você responde a Joice?"
        "O que mudou de uma pra outra?":
            $ papo_responder("joice", "joice_blusa:eu", _("O que mudou de uma pra outra?"))
            joice "(mensagem) a velha estica nas costas quando eu levanto o braço. O lençol não estica nada. Ó, foi aí que abriu o ponto"
            $ papo_guardar("joice", "joice_blusa:3")
        "Solta aí atrás e experimenta de novo":
            $ papo_responder("joice", "joice_blusa:eu", _("Solta aí atrás e experimenta de novo"))
            joice "(mensagem) soltei. Agora alcanço a fita! Tô com um buraco na blusa, mas alcancei a fita kkk"
            $ papo_guardar("joice", "joice_blusa:3")
    joice "(mensagem) vou dar mais espaço nas costas e provar de novo. Ainda bem que o algodão bonito tá dobrado"
    $ papo_guardar("joice", "joice_blusa:4")
    hide joice
    with dissolve
    scene black
    with dissolve
    return

# As duas fotos de Joice. Dá para responder sem achar o ponto que abriu.
screen momento_foto():
    modal True
    zorder 125
    # Sem isto, carregar no meio voltaria à primeira foto.
    on "show" action Function(renpy.retain_after_load)
    $ braco, achou = momento_foto_braco, momento_foto_achou
    $ tam = 34 if texto_maior_ativo() else 28
    add Solid("#0a0e12e6")
    fixed:
        pos (330, 40)
        xysize (930, 950)
        add Transform(("images/momentos/blusa_braco.webp" if braco else "images/momentos/blusa_parada.webp"), xysize=(930, 950), fit="cover", align=(0.5, 0.0)):
            alt (__("Joice de costas no espelho, com um braço esticado até a fita métrica. A blusa faz rugas nas costas e a costura abriu embaixo do braço.") if braco else __("Joice de costas no espelho, com os braços abaixados. A blusa cai lisa."))
        if braco:
            button:
                id "momento_foto_ponto"
                pos (488, 470)
                xysize (130, 130)
                padding (0, 0)
                background Transform("images/momentos/blusa_ponto.png", alpha=(1.0 if achou else 0.8))
                hover_background "images/momentos/blusa_ponto_foco.png"
                alt __("Onde a blusa puxa")
                action SetVariable("momento_foto_achou", True)
    vbox:
        pos (1320, 150)
        xsize 520
        spacing 26
        textbutton (__("Ver com os braços abaixados") if braco else __("Ver com o braço esticado")):
            id "momento_foto_ver"
            style "co_porta_botao"
            text_size tam
            default_focus 10
            action [ToggleVariable("momento_foto_braco"), SetVariable("momento_foto_achou", False)]
        if achou:
            text __("O lençol não estica. Quando o braço sobe, ele puxa as costas inteiras, e o ponto solta aqui.") style "co_porta_texto" size (tam + 2)
        else:
            text (__("O que mudou nas costas?") if braco else __("Foto 1 de 2")) style "co_porta_texto" size tam
        textbutton __("Responder à Joice"):
            id "momento_foto_voltar"
            style "co_porta_botao"
            text_size tam
            action Return(True)


# ---------------- semana 2: mudei de número ----------------

label momento_mudei_de_numero:
    if not momento_falta("numero"):
        return
    $ momento_marcar("numero")
    $ cam25_corta()
    scene bg quarto_noite
    show npc_roommate base_thinking at planos_pessoa(1180, 1180, 0.76)
    with corte_de_plano
    $ cam25_foco(0.60, 0.34, 1.10, t=2.4)
    "{i}[NOME_NPC_ROOMMATE] entra no quarto com uma caneca na mão. O café já esfriou.{/i}"
    npc_roommate "E aí, você ainda tá de pé? Meu primo trocou de número e bateu o carro. Ele precisa de quatrocentos reais agora!"
    npc_roommate "É a foto dele, é o jeito dele, ele até me chamou de Rafinha. Eu mando, né?"
    menu (tipo="conversa"):
        "[NOME_NPC_ROOMMATE] já está com o aplicativo do banco aberto."
        "Espera. Você ouviu a voz dele?":
            npc_roommate "Não. Ele disse que tá sem áudio. Pô, falando assim fica esquisito."
        "Liga para ele antes, só para ter certeza":
            npc_roommate "Ele pediu pra não ligar. Mas tá, eu ligo. Se for ele mesmo, eu escuto a bronca."
    $ cam25_sai()
    "{i}Ele te entrega o celular para você escolher o número. O antigo, do primo, ainda está salvo.{/i}"
    window hide
    call screen momento_contatos
    window auto
    show npc_roommate celular at planos_pessoa(1180, 1180, 0.76)
    with None
    $ cam25_foco(0.60, 0.32, 1.14, t=2.0)
    "{i}Chama três vezes. Alguém atende, com uma televisão ligada ao fundo.{/i}"
    npc_roommate "Alô? Léo? Você tá em casa? ... Vendo novela? E o carro? ... Que carro?"
    "{i}[NOME_NPC_ROOMMATE] fica um tempo só ouvindo.{/i}"
    npc_roommate "Tá. Não, nada. Depois eu te explico. Dá um beijo na tia."
    show npc_roommate base_thinking at planos_pessoa(1180, 1180, 0.76)
    npc_roommate "O Léo tá vendo novela! Eu nem perguntei se era ele antes de abrir o banco."
    $ cam25_sai()
    "{i}Ele bloqueia o número novo e avisa a família no grupo. Depois volta para a cozinha, onde a água do macarrão já estava fervendo.{/i}"
    hide npc_roommate
    with dissolve
    return

screen momento_contatos():
    modal True
    zorder 125
    default dito = ""
    $ tam = 32 if texto_maior_ativo() else 26
    add Solid("#0b2522e6")
    frame:
        background Solid("#10201e")
        align (0.30, 0.42)
        xysize (640, 800)
        padding (18, 18)
        frame:
            background Solid("#fff8e6")
            xysize (604, 764)
            padding (22, 18)
            vbox:
                spacing 14
                text __("Número desconhecido") style "co_porta_texto" size tam bold True color "#2e2412"
                text __("agora há pouco") style "co_porta_texto" size (tam - 6) color "#6a5730"
                for t in (__("Oi Rafinha, é o Léo! troquei de número, salva esse aqui"), __("Bati o carro 😭 preciso de R$ 400 pro guincho AGORA"), __("Não liga q to sem áudio. Te devolvo amanhã cedo")):
                    frame:
                        background Solid("#dcebc8")
                        padding (16, 10)
                        xmaximum 520
                        text t style "co_porta_texto" size tam color "#2e2412"
    vbox:
        pos (1080, 130)
        xsize 700
        spacing 18
        text __("Para quem ligar?") style "nb_titulo" size (tam + 18) color "#ffe2a0"
        for cid, nome, extra in (("novo", __("Número da mensagem"), __("chegou hoje")), ("leo", __("Léo (primo)"), __("salvo há quatro anos")), ("vo", __("Vó Lúcia"), __("salva desde sempre"))):
            button:
                id ("momento_ligar_" + cid)
                xfill True
                padding (22, 16)
                background Solid("#1a403c")
                hover_background Solid("#2a6a60")
                alt (nome + ", " + extra)
                default_focus (10 if cid == "leo" else False)
                action (Return("leo") if cid == "leo" else SetScreenVariable("dito", cid))
                vbox:
                    text nome style "co_porta_texto" size tam bold True
                    text extra style "co_porta_texto" size (tam - 4) color "#c3d3cc"
        if dito == "novo":
            text __("Chama e cai. Logo depois chega outra mensagem: “falei q to sem áudio, faz logo”. Por este número, quem responde é sempre quem está pedindo.") style "co_porta_texto" size tam color "#ffe2a0"
        elif dito == "vo":
            text __("A avó atende feliz e pergunta se ele jantou. Do Léo ela só sabe que ele foi ao mercado a pé.") style "co_porta_texto" size tam color "#ffe2a0"


# ---------------- semana 2: a louça de hoje ----------------

label momento_louca_de_hoje:
    $ cena_dia("domingo")
    $ cena_hora(*domingo_a_noite(20, 0))
    $ momento_marcar("louca")
    $ renpy.dynamic("rw_audio_moment")
    $ rw_audio_direct("pia_louca")
    $ cam25_corta()
    scene bg cozinha_noite
    $ geladeira_prende("noite")
    show npc_roommate base_positive at planos_pessoa(1010, 1230, 0.74)
    with dissolve
    "{i}Domingo à noite. [NOME_NPC_ROOMMATE] está na pia, lavando a própria caneca, com espuma até o pulso. O resto da louça ainda não tem dono.{/i}"
    menu:
        "{i}Você olha a escala, embaixo da lista de compras. Desta vez, pergunta.{/i}"
        "Quando foi a última vez que você abriu a escala que eu fiz?":
            pass
    show npc_roommate base_thinking
    npc_roommate "Em novembro! Pediu senha, e eu assim, com a mão cheia de espuma. Só queria saber se era a minha vez."
    show npc_roommate base_positive
    menu (tipo="conversa"):
        npc_roommate "Mas e o estágio, tá como?"
        "Cansa, mas estou gostando":
            npc_roommate "Dá pra ver. Você chega em casa falando dele antes de tirar o tênis."
        "Ainda não sei se levo jeito":
            npc_roommate "Duas semanas, pô! Eu levei mais que isso pra acertar o arroz, e você come até hoje."
        "Hoje eu não quero pensar nisso":
            npc_roommate "Fechou. Pega o pano, então. Secar não exige pensamento nenhum."
    $ rw_audio_direct(None)
    "{i}Com a mão pingando, ele aponta a geladeira com o cotovelo.{/i}"
    npc_roommate "Escreve aí quem lava hoje. À caneta, bem grande, que é pra eu ler daqui."
    $ papel_louca = "branco"
    show screen geladeira_papeis(("escala_nome",), 1400)
    with dissolve
    menu (coluna=(500, 700)):
        "{i}Tem uma caneta em cima da geladeira. O lugar que sobrou no papel é por cima do QR code.{/i}"
        "Escrever [NOME_NPC_ROOMMATE!tu]":
            $ papel_louca = "rafa"
            $ rw_audio_sfx("pen_mark")
            npc_roommate "Pô, o meu nome, e à caneta! Nem dá pra recorrer."
        "[louca_opcao_inicial()]":
            $ papel_louca = "inicial"
            $ rw_audio_sfx("pen_mark")
            npc_roommate "Assumiu por escrito! Agora não tem senha que te salve."
        "Deixar em branco":
            npc_roommate "Em branco? Então quem escolhe é a louça."
    hide screen geladeira_papeis
    $ geladeira_prende("noite", "nome")
    with dissolve
    if papel_louca == "branco":
        "{i}O papel continua na geladeira, com o QR code inteiro e nenhum nome.{/i}"
    else:
        "{i}A lista de compras vai para o lado. Da pia, dá para ler quem lava, sem encostar em nada.{/i}"
    $ geladeira_solta()
    hide npc_roommate
    scene black
    with dissolve
    return


# ---------------- semana 3: o pudim ----------------

init python:
    # Contas de quatro almoços de R$ 20 e um pudim de R$ 8.
    PUDIM_GENTE = (("colega", _("Colega")), ("voce", _("Você")), ("ana", _("Ana")), ("beto", _("Beto")))

    def pudim_por(quem):
        s = store.momento_pudim
        if s["vez"] < 2:
            s["mudou"] = quem != s["quem"]
            s["quem"], s["vez"] = quem, s["vez"] + 1
        s["mov"] += 1

    def pudim_solta(pecas, lugar):
        if pecas[0].drag_moved:
            if lugar:
                ui_manter_tela(pudim_por, lugar.drag_name)
            else:
                store.momento_pudim["mov"] += 1
            renpy.restart_interaction()

label momento_o_pudim:
    $ cena_dia("sabado")
    $ cena_hora(12, 30)
    $ momento_marcar("pudim")
    $ momento_pudim = {"vez": 0, "quem": "", "mov": 0}
    $ cam25_corta()
    scene bg bandejao_universitario_tarde_ocupado
    with dissolve
    "{i}No sábado, você almoça no bandejão com Ana, Beto e um colega de turma. Quando as bandejas já estão vazias, ele apoia o celular no copo, virado para a mesa.{/i}"
    "Colega" "Esse é o Rachaí, ele divide a conta. Fiz ontem, entre o almoço e a aula, pedindo pra uma IA."
    "Colega" "São quatro almoços de vinte reais e um pudim de oito. Fala pra ele quem comeu o pudim."
    window hide
    call screen momento_pudim_mesa
    window auto
    $ momento_pudim = {}
    "Colega" "Eu só tinha testado com quatro almoços iguais. Nem pensei em testar com alguém pedindo uma coisa a mais. Você usaria mesmo assim?"
    menu (tipo="conversa"):
        "Ele parece querer saber de verdade."
        "Para dividir igual, usaria":
            "Colega" "Então hoje ninguém pede sobremesa!"
        "Só depois que ele cobrar de quem comeu":
            "Colega" "É, ele até anota de quem é o pudim. Só não usa isso na conta."
    "{i}Vocês fazem a conta do pudim de cabeça. Leva uns dez segundos.{/i}"
    "Colega" "Pra dividir igual, entre nós quatro, ele serve. Mas pra passar pra outras pessoas eu ia ter que ler o que ele fez, e eu não li nada."
    scene black
    with dissolve
    return

screen momento_pudim_mesa():
    modal True
    zorder 125
    $ s = momento_pudim
    $ tam = 32 if texto_maior_ativo() else 26
    $ vez = s["vez"]
    add Solid("#0b2522f0")
    text (__("Arraste o pudim até quem comeu, ou toque na pessoa.") if vez == 0 else __("Tente de novo: leve o pudim até quem comeu.") if vez == 1 else __("O pudim já tem dono, e o app continua cobrando dos quatro.")) style "co_porta_texto" size (tam + 4) color "#ffe2a0" xalign 0.5 ypos 40
    draggroup:
        id "pudim_grupo"
        pos (80, 120)
        xysize (1080, 860)
        for i, (p, nome) in enumerate(PUDIM_GENTE):
            drag:
                drag_name p
                id ("pudim_prato_" + p)
                draggable False
                droppable True
                drag_raise False
                pos (i % 2 * 540, i // 2 * 330)
                xysize (520, 310)
                button:
                    id ("pudim_bt_" + p)
                    style "co_porta_lugar"
                    xysize (520, 310)
                    sensitive (vez < 2)
                    alt (__("{nome} comeu o pudim").format(nome=__(nome)))
                    action Function(ui_manter_tela, pudim_por, p)
                    fixed:
                        add Solid("#5a4330")
                        add Transform("images/minijogos/recorte_prato.webp", fit="contain", xysize=(330, 220)) align (0.5, 0.2)
                        text __(nome) style "co_porta_texto" size tam bold True align (0.5, 0.96)
        if vez < 2 or s["quem"]:
            $ i = next((n for n, g in enumerate(PUDIM_GENTE) if g[0] == s["quem"]), None)
            drag:
                drag_name "pudim"
                id "pudim_peca"
                draggable (vez < 2)
                droppable False
                mouse_drop True
                pos ((440, 665 + s["mov"] % 2) if i is None else (i % 2 * 540 + 160, i // 2 * 330 + 40 + s["mov"] % 2))
                dragged pudim_solta
                fixed:
                    xysize (200, 180)
                    add Transform("images/minijogos/recorte_pudim.webp", fit="contain", xysize=(200, 170)) align (0.5, 0.5)
                    null alt __("Pudim")
    frame:
        background Solid("#10201e")
        pos (1220, 120)
        xysize (620, 700)
        padding (18, 18)
        frame:
            background Solid("#fff8e6")
            xysize (584, 664)
            padding (26, 20)
            vbox:
                spacing 14
                text __("Rachaí") style "co_porta_texto" size (tam + 10) bold True color "#14695f"
                text __("Total da mesa: R$ 88") style "co_porta_texto" size tam color "#2e2412"
                if vez:
                    text __("Pudim: {nome}").format(nome=__(dict(PUDIM_GENTE)[s["quem"]])) style "co_porta_texto" size tam bold True color "#14695f"
                    for p, nome in PUDIM_GENTE:
                        text ("%s: R$ 22" % __(nome)) style "co_porta_texto" size tam color "#2e2412"
                    text __("Ele dividiu o pudim por quatro.") style "co_porta_texto" size tam italic True color "#6a5730"
                    text (__("Colega: “Ué. Parece que todo mundo comeu. Tenta de novo.”") if vez == 1 else __("Colega: “Mudou de prato. O valor ficou.”") if s["mudou"] else __("Colega: “Você confirmou, e o valor ficou.”")) style "co_porta_texto" size tam color "#2e2412"
                else:
                    text __("Quem comeu o quê?") style "co_porta_texto" size tam italic True color "#6a5730"
    if vez == 2:
        textbutton __("Seguir"):
            id "pudim_seguir"
            style "co_porta_botao"
            text_size (tam + 2)
            align (0.88, 0.93)
            default_focus 10
            action Return(True)


# ---------------- passagem para a semana 5: a fórmula ----------------

label momento_a_formula:
    $ cena_dia("domingo")
    $ cena_hora(*domingo_a_noite(20, 30))
    $ momento_marcar("formula")
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    "{i}Domingo à noite. O celular vibra em cima da mesa.{/i}"
    call mensagem_recebida_entrada("npc_roommate") from _momento_formula_mensagem
    show npc_roommate portrait at retrato_remoto
    with dissolve
    npc_roommate "(mensagem) a IA me deu uma fórmula pra planilha das contas e o total veio certinho"
    $ papo_guardar("npc_roommate", "chega:rafa_formula")
    npc_roommate "(mensagem) só q a luz do mês passado ainda tava na planilha, e ela somou as duas. Te cobrei 30 a mais, já devolvi, blz?"
    $ papo_guardar("npc_roommate", "rafa_formula:2")
    menu (tipo="conversa"):
        "O que você responde a [NOME_NPC_ROOMMATE]?"
        "Blz! Como vc descobriu?":
            $ papo_responder("npc_roommate", "rafa_formula:eu", _("Blz! Como vc descobriu?"))
            npc_roommate "(mensagem) somei no papel pq achei caro. O papel ganhou 😂"
            $ papo_guardar("npc_roommate", "rafa_formula:3")
        "Valeu por devolver! Confere o mês q vem tb":
            $ papo_responder("npc_roommate", "rafa_formula:eu", _("Valeu por devolver! Confere o mês q vem tb"))
            npc_roommate "(mensagem) pode deixar, agora eu olho linha por linha. São só nove kkk"
            $ papo_guardar("npc_roommate", "rafa_formula:3")
    hide npc_roommate
    scene black
    with dissolve
    return


# ---------------- caminho da semana 6: o aviso ----------------

label momento_o_aviso:
    $ cena_dia("sabado")
    $ cena_hora(9, 30)
    $ momento_marcar("aviso")
    $ cam25_corta()
    scene bg campus_sala_dia
    with dissolve
    "{i}Sábado de manhã, na sala de estudo da faculdade. Duas pessoas olham um papel novo no mural, e uma delas já está com o celular na mão.{/i}"
    $ foto_codigo = "rede"
    "Estudante" "Oi! Você é daqui também? Isso é verdade? Eu paguei tudo, e aqui diz que vão cancelar hoje!"
    window hide
    $ foto_codigo = None
    call screen momento_aviso_papel
    window auto
    if _return == "tirinha":
        "{i}Você arranca uma tirinha e leva até a secretaria. A atendente compara com um papel dela e balança a cabeça.{/i}"
        "Atendente" "Esse aqui não é nosso, não. Que bom que você trouxe, eu já aviso o pessoal."
        "{i}Quando você volta, alguém já está tirando o cartaz do mural.{/i}"
        "Estudante" "Era falso mesmo? Eu ia botar a senha! Ainda bem que você apareceu."
    else:
        "{i}Você mostra o endereço, com uma letra sobrando, e diz que não apontaria o celular para aquilo.{/i}"
        "Estudante" "Nossa, eu nem li o endereço! Vou passar na secretaria antes da aula."
        "{i}Mais tarde, a estudante passa de novo pela sala. O cartaz não está mais no mural.{/i}"
        "Estudante" "Mostrei o endereço pra atendente, e ela veio aqui na mesma hora e tirou."
    scene bg campus_sala_quadro
    $ momento_mural_novo(False)
    with dissolve
    "{i}Quando você sai, há um aviso escrito à mão no lugar: \"Confirme pedidos de matrícula no balcão\".{/i}"
    "{i}Ao lado prenderam outro papel: catorze guarda-chuvas esperam os donos na secretaria. Alguém escreveu embaixo: \"o meu é o preto\".{/i}"
    scene black
    with dissolve
    return

# A primeira ida à faculdade depois que a mudança de horário da copa foi publicada de verdade.
label momento_mural_copa:
    if not momento_falta("mural_copa") or copa_estado()["publica"] < 2:
        return
    $ momento_marcar("mural_copa")
    $ cam25_corta()
    $ cenario_mostrar("bg campus_sala_quadro_noite" if time_period() == "noite" else "bg campus_sala_quadro")
    $ momento_mural_novo(True)
    with dissolve
    if im_semana_atual == 6:
        "{i}No mural, trocaram o papel dos guarda-chuvas pelo da Copa do Aterro: a segunda rodada mudou das duas para as quatro. É o horário que você ajudou a publicar. Alguém escreveu embaixo: \"leva água!\".{/i}"
    else:
        "{i}No mural, o papel da Copa do Aterro ficou no lugar dos guarda-chuvas. O sábado já passou, e ninguém teve coragem de tirar. Embaixo do horário que você ajudou a publicar está escrito: \"leva água!\".{/i}"
    $ renpy.hide("campus_mural")
    $ im_mostrar_local({"poi": "campus_sala"})
    return

screen momento_aviso_papel():
    modal True
    zorder 125
    default foco = None
    default saiu = False
    $ tam = 32 if texto_maior_ativo() else 26
    $ pontos = (
        ("pressa", (60, 60, 690, 160), __("O título"), __("Cancelada hoje, sem dizer por quê nem dar prazo. Quem lê com medo aponta o celular antes de pensar.")),
        ("endereco", (60, 470, 690, 90), __("O endereço"), __("É quase o da faculdade. Sobra uma letra em “universiidade”.")),
        ("codigo", (100, 680, 150, 140), __("O código"), __("Dá para fazer um desses em um minuto e colar em qualquer parede. O código não diz de quem é.")),
        ("carimbo", (510, 625, 210, 210), __("O carimbo"), __("Está borrado e não tem o nome de nenhum setor.")),
        ("lapis", (260, 760, 240, 90), __("A frase a lápis"), __("Alguém passou antes de você: “a secretaria não conhece este cartaz”.")))
    add Solid("#0b2522e6")
    fixed:
        pos (110, 0)
        xysize (810, 1080)
        add Transform("images/momentos/aviso.webp", xysize=(810, 1080))
        if saiu:
            add Transform("images/movimento/gesto_vao.webp", zoom=0.9) pos (438, 859)
            add At(Transform("images/movimento/gesto_tirinha.webp", zoom=0.9), rw_tirinha_sai) pos (437, 866)
            timer 0.85 action Return("tirinha")
        text __("SUA MATRÍCULA SERÁ CANCELADA HOJE") size 44 bold True color "#ffffff" text_align 0.5 xanchor 0.5 pos (405, 82) xmaximum 560
        text __("Para continuar estudando, entre agora pelo código abaixo e confirme seu CPF e sua senha.") size 34 color "#2e2412" text_align 0.5 xanchor 0.5 pos (405, 270) xmaximum 600
        text "portal.universiidade" size 38 bold True color "#1b3f8a" xanchor 0.5 pos (405, 490)
        text __("a secretaria não\nconhece este cartaz") size 24 italic True color "#77706a" text_align 0.5 xanchor 0.5 pos (380, 775)
        for pid, (x, y, l, a), nome, texto in pontos:
            button:
                id ("aviso_" + pid)
                pos (x, y)
                xysize (l, a)
                background None
                hover_background Solid("#ffd27a55")
                selected_background Solid("#ffd27a40")
                selected (foco == pid)
                alt (nome + ". " + texto)
                hovered SetScreenVariable("foco", pid)
                action SetScreenVariable("foco", pid)
    vbox:
        pos (1010, 130)
        xsize 800
        spacing 24
        text __("Um cartaz no mural") style "nb_titulo" size (tam + 18) color "#ffe2a0"
        text __("Passe o ponteiro ou toque nas partes do papel para olhar de perto.") style "co_porta_texto" size tam color "#c3d3cc"
        frame:
            background Solid("#12332f")
            xysize (800, 360)
            padding (28, 24)
            vbox:
                spacing 12
                $ visto = next((p for p in pontos if p[0] == foco), None)
                if visto:
                    text visto[2] style "co_porta_texto" size (tam + 2) bold True color "#ffe2a0"
                    text visto[3] style "co_porta_texto" size (tam + 2)
                else:
                    text __("Um papel com faixa vermelha, um código e tirinhas para levar. Uma tirinha já saiu.") style "co_porta_texto" size (tam + 2)
        textbutton __("Levar uma tirinha à secretaria"):
            id "aviso_tirinha"
            style "co_porta_botao"
            text_size (tam + 2)
            default_focus 10
            sensitive not saiu
            action If(im_animacoes_ligadas(), SetScreenVariable("saiu", True), Return("tirinha"))
        textbutton __("Responder que parece falso"):
            id "aviso_passar"
            style "co_porta_botao"
            text_size (tam + 2)
            sensitive not saiu
            action Return("passar")
