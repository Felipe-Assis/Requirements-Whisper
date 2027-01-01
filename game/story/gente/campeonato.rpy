# Falta gente no time: o pedido de Tomás, os convites, o placar e o jogo do sábado da semana 6.
# Nenhum texto diz quem ganhou: o resultado oficial é assunto da página da copa.

label gente_copa_pedido(semana):
    if not gente_copa_pode_pedir(semana):
        return
    $ renpy.dynamic("gp_quando")
    $ gp_quando = __("no sábado da semana que vem") if semana == 5 else __("neste sábado")
    $ ligacao_dia_marcar(semana, RW_TEMPO_DIA_LIVRE[current_route()][semana - 1])
    call chamada_recebida_entrada("copa_tomas") from _gente_copa_chamada
    "{i}O celular toca. É [NOME_COPA_TOMAS], da copa do Aterro.{/i}"
    show screen chamada_recebida_aviso("copa_tomas", atendida=True, particular=True)
    if not contato_copa_tomas:
        copa_tomas "(no telefone) Oi! Peguei seu número na folha da organização. Eu guardo o papel, lembra?"
    copa_tomas "(no telefone) Tô com um problema. Falta gente no time! [gp_quando!c] os Trilhos jogam contra as Amendoeiras do Danilo, e só tem quatro pessoas confirmadas."
    copa_tomas "(no telefone) O elenco vai de cinco a oito. Você joga com a gente? E pode chamar até três pessoas."
    menu (tipo="conversa"):
        "Eu jogo!":
            $ gente_copa_mudar(pedido="joga")
            copa_tomas "(no telefone) Fechou! Com você são cinco, já dá pra entrar em campo. Se souber de mais gente à toa por aí, chama."
        "Eu fico na beira do campo, com a torcida":
            $ gente_copa_mudar(pedido="beira")
            copa_tomas "(no telefone) Já é! A beira do campo também tá precisando de gente. E, se souber de alguém que jogue, chama."
        "Nesse sábado eu não posso":
            $ gente_copa_mudar(pedido="nao")
            copa_tomas "(no telefone) Tranquilo! Eu ligo pro meu primo. Ele nunca pode, mas sempre vai."
    if gente_no_jogo():
        copa_tomas "(no telefone) O Danilo confere os nomes no sábado, na hora. Até lá dá tempo."
    hide screen chamada_recebida_aviso
    return


# ---------------- convites ----------------

label gente_convite(cid):
    if cid == "favor_nina":
        $ gente_nina("reacao")
        favor_nina "Goleira? Serve! A semana inteira me olham sentar e levantar o braço. Sábado eu levanto o braço e ninguém anota."
        $ gente_convidar(cid)
    elif cid == "favor_malu":
        favor_malu "Sábado eu tô livre! Mas eu aqueço antes, hein?"
        $ gente_convidar(cid)
    elif cid == "npc_roommate":
        npc_roommate "Jogar? Eu? Jogo! Só não me põe pra marcar ninguém rápido. Nem médio."
        $ gente_convidar(cid)
    elif cid in GENTE_PRIMOS:
        if cid == "st_npc_rayane":
            st_npc_rayane "A gente vai! Eu e o Ítalo. Ele só não sabe ainda."
        else:
            st_npc_italo "Posso pensar? Vou perguntar pra Rayane. ... Ih, ela já respondeu que a gente vai."
        $ gente_convidar(*GENTE_PRIMOS)
    elif cid == "developer_test":
        show developer_test enthusiastic at gente_lugar()
        with dissolve
        developer_test "Correr eu corro todo dia. Com bola é que eu nunca testei. Ih, agora eu quero testar!"
        hide developer_test
        with dissolve
        $ gente_convidar(cid)
    elif cid == "co_dev":
        show co_dev neutral at gente_lugar()
        with dissolve
        co_dev "Eu jogo! Quer dizer, eu corro pro lado certo. Já é metade."
        hide co_dev
        with dissolve
        $ gente_convidar(cid)
    elif cid == "st_mobile":
        show st_mobile neutral at gente_lugar()
        with dissolve
        st_mobile "Pô, sábado eu já tenho partida online. Fica pra próxima."
        hide st_mobile
        $ gente_marcar("convite_st_mobile")
        return
    elif cid == "joice":
        call gente_convite_joice from _gente_convite_joice
    $ renpy.dynamic("gv_n")
    $ gv_n = gente_elenco()
    "{i}Você avisa [NOME_COPA_TOMAS]. O elenco do Trilhos está com [gv_n] de oito.{/i}"
    return


label gente_convite_joice:
    $ renpy.dynamic("gv_roupa")
    $ gv_roupa = "joice " + favor_joice_roupa() + "_"
    $ config.show(gv_roupa + "positive", at_list=[gente_lugar()])
    if len(gente_em_campo()) < GENTE_VAGAS:
        joice "Sábado, no Aterro? Eu vou! Agora, jogar eu já não sei. Eu corro bem. Só que, quando a bola vem, eu fecho o olho."
        joice "Posso jogar assim mesmo, ou levar o caderno e gritar da beira. Qual você acha mais divertido?"
        menu (tipo="conversa"):
            "Joga! De olho fechado mesmo":
                $ gente_copa_mudar(joice="joga")
                joice "Tá bom! Mas, se eu fizer um gol, você me conta como foi."
            "Leva o caderno e grita da beira":
                $ gente_copa_mudar(joice="torce")
                joice "Então eu vou desenhar todo mundo correndo. Avisa que perna eu desenho errado."
    else:
        joice "Eu vou! Já chamou os três? Então levo o caderno e grito da beira."
        $ gente_copa_mudar(joice="torce")
    $ gente_convidar("joice")
    hide joice
    return


# ---------------- o placar, com Sérgio ----------------

label convivencia_sergio_placar:
    $ g3_plano("favor_galeria_balcao_g3")
    $ favor_historia_pessoa("sergio", "retorno_thinking", lugar=SERGIO_BALCAO)
    $ g3_mostrar_placar("gente_placar_quebrado")
    $ g2_passeio_camera("sergio_placar", 0)
    "{i}No balcão tem um cavalete de madeira com dois cartões, um vinho e um verde. O verde está pendurado por um aro só. [NOME_FAVOR_SERGIO] chama você com o martelo.{/i}"
    call gente_parada("favor_sergio") from _gente_sergio_placar
    if _return == "passou":
        return "passou"
    favor_sergio "É o placar do campeonato. Quem pregou isso aqui tava com raiva. Dá pra aprontar antes do jogo. Mas a emenda vai ficar aparecendo, hein?"
    $ g2_passeio_camera("sergio_placar", 1)
    favor_sergio "Me dá uma mão? Um segura e o outro aparafusa. Eu aparafuso, que eu sou desconfiado."
    menu (tipo="conversa"):
        "Segurar a madeira":
            "{i}Você segura as duas pontas. Ele põe por cima uma ripa bem mais clara e aperta quatro parafusos, contando em voz alta.{/i}"
            favor_sergio "Quatro! Agora só quebra se alguém sentar em cima. E sempre tem alguém que senta."
        "Testar se os cartões viram":
            "{i}Ele aparafusa uma ripa bem mais clara. Você vira o cartão verde, e o vinho vai junto. Na terceira vez, cada um vira na sua hora.{/i}"
            favor_sergio "Pronto! Agora dá pra virar um cartão sem mexer no outro. Se a bola entra ou não, já é com vocês."
    $ g3_mostrar_placar("gente_placar_consertado")
    $ favor_historia_pessoa("sergio", "retorno_positive", lugar=SERGIO_BALCAO)
    $ gente_copa_mudar(placar=True)
    $ g2_passeio_camera("sergio_placar", 2)
    menu (tipo="conversa"):
        "E jogar, você joga?":
            favor_sergio "Jogar, não. Sábado é o dia em que mais entra gente aqui. Mas depois me conta se a emenda apareceu."
        "Ficou bonito":
            favor_sergio "Ficou, né? Madeira boa ajuda."
    return


# ---------------- o sábado do jogo ----------------

init 1 python:
    def g3_mostrar_placar(nome):
        """O cavalete em cima do balcão de Sérgio, no meio, na frente dele."""
        renpy.show("g3_objeto", what=Transform(renpy.displayable(nome), crop=(60, 40, 1416, 944)), at_list=[planos_objeto(1340, 712, 0.21)], zorder=45)

    def gente_beira_mostrar():
        """A beira do campo. O placar fica em cima do banco: no chão, a caixa de fala o esconderia."""
        renpy.scene()
        renpy.show("bg gente_campo_beira")
        renpy.show("gente_torcida", at_list=[planos_objeto(1680, 770, 0.33)])
        renpy.show("gente_placar_consertado", at_list=[planos_objeto(480, 645, 0.2)])

    # Onde a bola espera a escolha, acima do menu e da caixa de fala.
    GENTE_BOLA_NO_PE = (980, 750, 0.075)

    def gente_bola_vai(de, *trechos):
        """Trechos: (x, y, zoom, segundos), até três. Sem movimento, a bola já aparece no fim."""
        trechos = list(trechos) + [trechos[-1][:3] + (0,)] * (3 - len(trechos))
        lugar = (gente_bola_rola(de, *([t[:3] for t in trechos] + [t[3] for t in trechos]))
                 if persistent.vida_movimento else planos_objeto(*trechos[-1][:3]))
        renpy.show("gente_bola", at_list=[lugar])

    def gente_placar_virar(estado):
        renpy.show("gente_placar_consertado", what=renpy.displayable("gente_placar_" + estado + ("_vivo" if persistent.vida_movimento else "")),
                   at_list=[planos_objeto(480, 645, 0.2)])

    def gente_agua_mostrar():
        if persistent.vida_movimento:
            renpy.show("gente_agua", at_list=[gente_agua_onda])

    def gente_corrida(x, y, z):
        """Jogadores ao fundo; com movimento, alternam os três momentos da corrida."""
        renpy.show("gente_corrida", what=renpy.displayable("gente_corrida_viva" if persistent.vida_movimento else "gente_corrida_1"),
                   at_list=[planos_objeto(x, y, z)])

label gente_campeonato(semana):
    if not gente_jogo_agora(semana):
        return
    $ cena_dia("sabado")
    $ renpy.dynamic("gj_hora", "gj_joga", "gj_n", "gj_i", "gj_quem", "gj_minutos", "gj_meio", "gj_desl", "gj_inicio", "gj_remarcado", "gj_quando", "gj_ordem")
    $ gj_hora = (game_hour, game_minute, show_clock)
    $ gj_inicio, gj_remarcado = gente_jogo_inicio()
    $ gj_quando = gente_hora_falada(gj_inicio)
    # A hora do jogo vale só aqui: o relógio da semana não anda.
    $ gj_minutos, gj_meio = im_trajeto_lugares("republica", "aterro")
    $ game_hour, game_minute = _im_hm(gj_inicio - gj_minutos)
    $ show_clock = False
    $ gj_desl = _im_desl_info({"minutos": gj_minutos, "meio": gj_meio, "de": "republica", "para": "aterro"}, __(MAPA_LUGARES["republica"]["nome"]), __(LUGAR_TITULOS["campo"][0]), None, cobra=True)
    call im_trajeto_telas(gj_desl) from _gente_campeonato_trajeto
    $ game_hour, game_minute = _im_hm(gj_inicio)
    $ gj_joga = gente_copa["pedido"] == "joga"
    $ gj_n = max(5, gente_elenco())
    $ cam25_corta()

    # 1. A chegada, com o campo inteiro.
    scene bg gente_campo_chegada
    $ gente_corrida(1050, 610, 0.18)
    with fade
    $ lugar_titulo_chegar("campo")
    $ cam25_foco(0.60, 0.42, 1.04, t=4.0)
    "{i}Sábado, [gj_quando]. No Aterro, os dois times disputam a única sombra antes de disputar a bola.{/i}"
    show copa_renato a_narrando at planos_pessoa(1480, 1010, 0.56)
    with dissolve
    copa_renato "Boa tarde, Aterro! De verde e ouro, os Trilhos! De vinho, as Amendoeiras! E, sem uma gota de água, este que vos fala!"

    # 2. A beira, com a lista, o placar e a prancheta.
    hide copa_renato
    with dissolve
    $ cam25_sai(0)
    $ gente_beira_mostrar()
    show copa_danilo camisa23_neutral at planos_pessoa(1420, 1035, 0.65)
    show copa_tomas b_reserva at planos_pessoa(960, 1019, 0.63)
    with corte_de_plano
    $ cam25_foco(0.68, 0.40, 1.08, t=2.4)
    if not gj_remarcado:
        copa_tomas "O pessoal da manutenção precisou do campo às duas. A gente abre a rodada às quatro!"
    if gente_elenco() < 5:
        copa_tomas "Agora são cinco! Meu primo veio. Disse que não podia e chegou antes de mim."
    copa_danilo "Trilhos, [gj_n] nomes. Todo mundo maior de idade, ninguém repetido. Aí, ó. Pode entrar!"
    copa_tomas "E a minha camisa verde ficou no varal, então eu vou de amarelo. Já avisei a organização. A organização sou eu."
    $ cam25_foco(0.26, 0.50, 1.22, t=2.4)
    if gente_copa.get("placar"):
        "{i}O placar está em cima do banco, com a ripa clara atravessada na madeira escura. Você reconhece os quatro parafusos.{/i}"
    else:
        "{i}O placar está em cima do banco, com uma ripa bem clara atravessada na madeira escura. Alguém da Galeria Estação consertou e não quis esconder a emenda.{/i}"
    $ cam25_foco(0.50, 0.36, 1.12, t=2.2)
    show copa_tomas b_banco
    if gj_joga:
        "{i}[NOME_COPA_TOMAS] olha para a prancheta, olha para o campo e deixa a prancheta no banco. Dá três passos e volta para conferir. Depois vai.{/i}"
        copa_tomas "Larguei! Vinte minutos sem ninguém me perguntar a hora. Vem!"
    else:
        "{i}[NOME_COPA_TOMAS] estende a prancheta para você. Demora um pouco para soltar.{/i}"
        copa_tomas "Fica com ela? Vinte minutos sem ninguém me perguntar a hora. Se ventar, segura a folha de baixo."
    $ cam25_sai(0)

    # 3. Quem você chamou, uma pessoa por vez.
    # O aquecimento de Antônio é antes do apito, e o balanço de César só cabe no fim.
    $ gj_ordem = sorted((c for c in gente_convidados() if c != "developer_test"), key=lambda c: c != "favor_malu")
    $ gj_i = 0
    while gj_i < len(gj_ordem):
        $ gj_quem = gj_ordem[gj_i]
        # Os primos entram na mesma cena.
        if gj_quem != "st_npc_rayane":
            call gente_jogo_momento(gj_quem) from _gente_jogo_momento
        $ gj_i += 1

    # 4. O lance.
    call gente_jogo_lance(gj_joga) from _gente_jogo_lance
    if "developer_test" in gente_convidados():
        call gente_jogo_momento("developer_test") from _gente_jogo_momento_cesar
    $ rw_audio_gesto("apito_campo")
    "{i}Aos vinte minutos, [NOME_COPA_DANILO] assobia com dois dedos.{/i}"
    copa_renato "Fim de jogo! E agora, pelo amor de Deus, alguém me arruma uma água?"

    # 5. A despedida, com o mar.
    # Vinte minutos de jogo e uma hora de conversa na beira.
    $ game_hour, game_minute = _im_hm(gj_inicio + 80)
    scene bg gente_campo_mar
    $ gente_agua_mostrar()
    show copa_tomas b_banco at planos_pessoa(1180, 1292, 0.55)
    show copa_danilo camisa23_neutral at planos_pessoa(1590, 1300, 0.56)
    with corte_de_plano
    $ cam25_foco(0.60, 0.42, 1.05, t=4.0)
    "{i}No fim da tarde, os dois times dividem a mesma mureta e a mesma garrafa de água, que já foi gelada.{/i}"
    copa_tomas "Passei vinte minutos sem olhar uma tabela! Vinte! Eu contei."
    menu (tipo="conversa"):
        "E como foi?":
            copa_tomas "Cansa mais do que organizar, viu? Mas ninguém reclamou do horário comigo. Só reclamaram do meu passe."
        "Sua prancheta está inteira" if not gj_joga:
            copa_tomas "Guarda mais um pouquinho. Só até eu acabar essa água."
        "Sua prancheta ficou lá no banco" if gj_joga:
            copa_tomas "Eu sei. Fiquei olhando pra ela o jogo inteiro. Mas de longe!"
    call gente_jogo_despedida from _gente_jogo_despedida
    if gj_joga:
        "{i}As Amendoeiras carregam as bolas, e o Trilhos carrega o placar. [NOME_COPA_TOMAS] volta correndo: a prancheta ia ficando no banco.{/i}"
    else:
        "{i}As Amendoeiras carregam as bolas, e o Trilhos carrega o placar. [NOME_COPA_TOMAS] volta correndo: a prancheta ainda está com você.{/i}"

    $ cam25_corta()
    scene black
    with fade
    $ gente_copa_mudar(feito=True)
    $ game_hour, game_minute, show_clock = gj_hora
    return


label gente_jogo_momento(quem):
    if quem == "favor_nina":
        scene bg gente_campo_gol
        $ rw_audio_gesto("rede_campo", .32)
        $ gente_mostrar(quem, gente_uniforme(quem, "jogando"), planos_pessoa(1010, 981, 0.50))
        # Vem de longe, no meio do gol, até as luvas.
        $ gente_bola_vai((1330, 330, 0.03), (1330, 330, 0.03, 0.9), (1015, 545, 0.075, 0.6))
        with corte_de_plano
        $ cam25_foco(0.52, 0.42, 1.10, t=2.6)
        "{i}[NOME_FAVOR_NINA] está no gol. Quatro bolas passam longe. A quinta vem no meio, e ela segura com as duas mãos e fica olhando para elas.{/i}"
        hide gente_bola
        $ gente_mostrar(quem, gente_uniforme(quem, "comemorando"))
        favor_nina "Eu peguei? Gente, eu peguei!"
    elif quem == "joice" and gente_copa.get("joice") != "joga":
        $ gente_beira_mostrar()
        show gente_joice torcendo as joice at planos_pessoa(1080, 1011, 0.62)
        with corte_de_plano
        $ cam25_foco(0.56, 0.40, 1.10, t=2.6)
        "{i}[NOME_JOICE] já encheu duas páginas de pernas. De vez em quando esquece o lápis na orelha e grita com as duas mãos.{/i}"
        joice "Corre! Não, corre mais bonito, que eu tô desenhando!"
    else:
        $ gente_beira_mostrar()
        if quem == "st_npc_italo":
            $ gente_mostrar("st_npc_rayane", gente_uniforme("st_npc_rayane", "jogando"), planos_pessoa(930, 1011, 0.60))
            $ gente_mostrar(quem, gente_uniforme(quem, "jogando"), planos_pessoa(1460, 1011, 0.60))
        else:
            $ gente_mostrar(quem, gente_uniforme(quem, "jogando"), planos_pessoa(1080, 1011, 0.62))
        with corte_de_plano
        $ cam25_foco(0.56, 0.40, 1.08, t=2.6)
        if quem == "favor_malu":
            "{i}Antes do apito, [NOME_FAVOR_MALU] aquece o time inteiro. Dois jogadores das Amendoeiras entram na fila.{/i}"
            favor_malu "Joelho, gente! Pode vir, camisa vinho também tem joelho."
        elif quem == "npc_roommate":
            "{i}[NOME_NPC_ROOMMATE] pede para sair e olha para o banco. Espera um pouco, com as mãos nos joelhos. Ninguém se levanta.{/i}"
            npc_roommate "Então eu fico! Mas eu fico parado. Parado também é posição."
        elif quem == "st_npc_italo":
            "{i}[NOME_ST_NPC_RAYANE] toca para o primo sem olhar. A bola passa por ele e sai de campo.{/i}"
            st_npc_rayane "Primo! Era pra você!"
            $ gente_mostrar(quem, gente_uniforme(quem, "parado"))
            st_npc_italo "Eu achei que você tinha um plano!"
        elif quem == "developer_test":
            "{i}[NOME_DEVELOPER_TEST] correu o jogo todo. Encostou na bola duas vezes e comemorou as duas.{/i}"
            $ gente_mostrar(quem, gente_uniforme(quem, "comemorando"))
            developer_test "Duas! Anota aí! Duas!"
        elif quem == "co_dev":
            "{i}[NOME_CO_DEV] corre para o lado certo até a virada. Aí os times trocam de campo, e ele demora a notar.{/i}"
            co_dev "Ué! Por que tá todo mundo indo pra lá?"
        elif quem == "joice":
            $ rw_audio_gesto("chute")
            "{i}[NOME_JOICE] fecha os olhos, chuta e acerta. A bola sai pela lateral, bem forte, na direção do carrinho de coco.{/i}"
            $ gente_mostrar(quem, gente_uniforme(quem, "comemorando"))
            joice "Acertei! Foi gol? Não foi, né? Mas acertei!"
    $ cam25_sai(0)
    return


label gente_jogo_lance(joga):
    if joga:
        scene bg gente_campo_gol
        $ rw_audio_gesto("rede_campo", .32)
        show copa_tomas b_banco at planos_pessoa(420, 733, 0.22)
        show copa_danilo camisa23_neutral at planos_pessoa(1680, 1010, 0.507)
        show gente_bola at planos_objeto(*GENTE_BOLA_NO_PE)
        with corte_de_plano
        $ cam25_foco(0.52, 0.50, 1.05, t=3.0)
        "{i}A bola sobra no seu pé, perto da área. [NOME_COPA_DANILO] vem na sua direção. Do outro lado, [NOME_COPA_TOMAS] está livre.{/i}"
        menu (tipo="conversa"):
            "Tocar para o Tomás":
                # Do passe ao pé de Tomás, dali à trave esquerda, e de volta.
                $ gente_bola_vai(GENTE_BOLA_NO_PE, (470, 738, 0.045, 0.7), (612, 560, 0.04, 0.4), (800, 712, 0.042, 0.6))
                $ rw_audio_gesto("chute")
                "{i}O passe sai torto, mas chega. [NOME_COPA_TOMAS] chuta de primeira. A bola bate na trave e volta.{/i}"
                copa_renato "Na trave! Na TRAVE! O mar ouviu essa!"
            "Chutar para o gol":
                $ gente_bola_vai(GENTE_BOLA_NO_PE, (1130, 470, 0.05, 0.45), (1180, 130, 0.045, 0.9))
                $ rw_audio_gesto("chute")
                "{i}O goleiro das Amendoeiras espalma para cima. Por um segundo os dois times param e olham a bola no céu.{/i}"
                copa_renato "Subiu! Continua subindo! Alguém avisa o aeroporto!"
            "Pisar na bola e esperar":
                hide copa_danilo
                with dissolve
                "{i}Você pisa na bola. [NOME_COPA_DANILO] passa direto e só consegue parar perto da mureta.{/i}"
                copa_renato "Passou lotado! Esse ônibus só para em Botafogo!"
    else:
        $ gente_beira_mostrar()
        show copa_danilo camisa23_neutral at planos_pessoa(1660, 1000, 0.60)
        show gente_bola at planos_objeto(*GENTE_BOLA_NO_PE)
        with corte_de_plano
        $ cam25_foco(0.52, 0.50, 1.05, t=3.0)
        "{i}A bola sai pela lateral e para no seu pé. Os dois times levantam a mão e olham para você.{/i}"
        menu (tipo="conversa"):
            "Devolver para as Amendoeiras, que era delas":
                $ gente_bola_vai(GENTE_BOLA_NO_PE, (1390, 715, 0.07, 0.7))
                copa_danilo "Era nossa mesmo! Valeu!"
                copa_renato "Lateral das Amendoeiras, marcado pela beira do campo! Tá melhor que juiz!"
            "Avisar o Tomás de quem vem por trás":
                $ gente_bola_vai(GENTE_BOLA_NO_PE, (1320, 590, 0.03, 0.8))
                "{i}Você devolve a bola e aponta. [NOME_COPA_TOMAS] gira na hora e escapa por um palmo.{/i}"
                copa_renato "Passe da torcida! Isso vale? Tô perguntando sério, isso vale?"
            "Virar o cartão do placar":
                $ gente_bola_vai(GENTE_BOLA_NO_PE, (1320, 590, 0.03, 0.8))
                $ cam25_foco(0.28, 0.56, 1.34, t=1.2)
                if gente_copa.get("placar"):
                    $ gente_placar_virar("virado")
                    "{i}Você devolve a bola e vira o cartão verde com um dedo. Dessa vez o outro fica quietinho.{/i}"
                    copa_renato "Mão firme no placar! Segue o jogo!"
                else:
                    $ gente_placar_virar("torto")
                    "{i}Você devolve a bola e vai virar o cartão. Um aro solta e o outro prende. O cartão fica torto, e ninguém reclama.{/i}"
                    copa_renato "O placar entortou! Vale! Vale, gente!"
    $ cam25_sai(0)
    return


label gente_jogo_despedida:
    if "favor_nina" in gente_convidados():
        $ gente_mostrar("favor_nina", gente_uniforme("favor_nina", "parado"), planos_pessoa(620, 1264, 0.53))
        favor_nina "Segunda, se alguém me pedir pra levantar o braço, eu vou querer uma bola."
        hide favor_nina
    if "joice" in gente_convidados():
        if gente_copa.get("joice") == "joga":
            $ gente_mostrar("joice", gente_uniforme("joice", "parado"), planos_pessoa(620, 1264, 0.53))
        else:
            show gente_joice torcendo as joice at planos_pessoa(620, 1264, 0.53)
        if encontro_marcado and encontro_marcado["hora"] == "sabado_noite" and gente_copa.get("joice") == "joga":
            joice "E mais tarde ainda tem a gente, hein? Me dá só uma hora, que eu tô com grama até na meia."
        elif encontro_marcado and encontro_marcado["hora"] == "sabado_noite":
            joice "E mais tarde ainda tem a gente, hein? Me dá só uma hora, que eu preciso largar esse caderno."
        elif encontro_marcado and encontro_marcado["hora"] == "domingo_manha":
            joice "Amanhã cedo ainda tem a gente, hein? Dorme bem, que hoje foi comprido."
        else:
            joice "Olha a cor desse mar! Eu ia levar uma semana pra acertar esse laranja."
        hide joice
    return


# ---------------- depois, cada um lembra do jogo uma vez ----------------

label gente_recado_jogo:
    $ gente_marcar("jogo_" + cid)
    if cid == "favor_nina":
        favor_nina "Segunda me pediram pra levantar o braço, e eu levantei que nem goleira. O pior é que anotaram."
    elif cid == "favor_malu":
        favor_malu "Três pessoas da turma já perguntaram quando tem outro jogo."
    elif cid == "npc_roommate":
        npc_roommate "Minha perna ainda tá lá no Aterro. Hoje eu desci a ladeira de costas."
    elif cid == "st_npc_italo":
        st_npc_italo "Ainda tô pensando naquele passe. A Rayane falou que era pra eu ter sentido a bola chegando."
    elif cid == "st_npc_rayane":
        st_npc_rayane "Marquei treino com o Ítalo. Ele tá achando que é almoço."
    elif cid == "developer_test":
        show developer_test enthusiastic at gente_lugar()
        with dissolve
        developer_test "Contei pra todo mundo que eu encostei duas vezes. A [NOME_DEVELOPER_QUALITY] perguntou se foi na bola."
        hide developer_test
    elif cid == "co_dev":
        show co_dev neutral at gente_lugar()
        with dissolve
        co_dev "Naquele jogo eu corri pro lado errado, né? E ninguém me falou nada! Muito gentis, vocês."
        hide co_dev
    elif cid == "joice":
        $ config.show("joice " + favor_joice_roupa() + "_positive", at_list=[gente_lugar()])
        if gente_copa.get("joice") == "joga":
            joice "Olha o roxo no meu joelho! Já desenhei ele em três cores."
        else:
            joice "Terminei o desenho do jogo. Tem um moço com três pernas no meio, e eu gostei dele assim."
        hide joice
    elif cid == "favor_sergio":
        favor_sergio "E o placar, aguentou? A emenda apareceu?"
        menu (tipo="conversa"):
            "Aguentou o jogo inteiro":
                favor_sergio "Ah, bom! Eu fiquei pensando nele a tarde toda."
            "Apareceu, sim. Dava para ver de longe":
                favor_sergio "Que bom! Era pra aparecer."
    elif cid == "copa_tomas":
        copa_tomas "Eu nem sei quantos minutos eu joguei. Mentira. Vinte em campo, dezoito jogando. Dois eu passei de mão no joelho, fingindo que amarrava o tênis."
    elif cid == "copa_danilo":
        copa_danilo "Seu time deu trabalho, hein? Da próxima vez eu confiro o elenco duas vezes."
    elif cid == "copa_renato":
        copa_renato "Fiquei sem voz até terça!"
    return
