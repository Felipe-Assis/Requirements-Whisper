# 22_um_convite.rpy
# -------------------------------
# UM CONVITE: o encontro com Joice, no fim de semana
# -------------------------------
# Regras em logic/namoro.rpy, textos variáveis em data/namoro.rpy. Três momentos (o que vocês
# lembram, o que ficou pendente, o que fazem juntos) e a conversa final. O histórico decide quais
# programas, lembranças e pendências existem e pesa mais do que as respostas do dia.
# Não há resposta errada: sem histórico, ela pede calma, e cabe mais um encontro.

default encontro_avisado = False

# Entre o tempo livre e a semana seguinte, em todas as rotas.
label encontro_do_fim_de_semana(semana, sexta=True):
    # Quem já passou pela sexta chama com sexta=False; o que veio depois dela ainda pode abrir o convite.
    if sexta:
        call encontro_da_sexta from _encontro_da_sexta
    else:
        $ cena_dia("sabado")
        $ cena_hora(18, 40)
    call encontro_convidar_na_semana from _encontro_convidar_semana
    if encontro_marcado:
        call encontro_joice from _encontro_joice_semana
    elif namorando():
        call namoro_fim_de_semana(semana) from _namoro_fim_de_semana
    return

# Sexta: a tarde das tintas e o convite, antes de qualquer ligação ou programa do fim de semana.
# tintas=False quando a sexta já teve tempo livre: a tarde passou, e as tintas cabiam nele (tintas_da_sexta).
label encontro_da_sexta(tintas=True):
    $ joice_pontos_acertar()
    $ cena_dia("sexta")
    if tintas and tintas_pode() and recados_cabe():
        call joice_tintas from _joice_tintas_semana
    $ cena_hora(*max((20, 30), (game_hour, game_minute)))
    call encontro_convidar_na_semana from _encontro_convidar_sexta
    return

label encontro_convidar_na_semana:
    $ joice_pontos_acertar()
    if encontro_situacao() == "pode" and not encontro_avisado:
        $ encontro_avisado = True
        call encontro_oferecer from _encontro_oferecer_semana
    return

# Última ocasião: antes de o epílogo começar a se despedir.
label encontro_antes_do_fim:
    $ renpy.dynamic("ef_antes")
    $ ef_antes = len(encontros_feitos)
    $ joice_pontos_acertar()
    if tintas_pode():
        call joice_tintas from _joice_tintas_fim
    if encontro_situacao() == "pode":
        call encontro_oferecer(ultima=True) from _encontro_oferecer_fim
    if encontro_marcado:
        call encontro_joice(ultima=True) from _encontro_joice_fim
    # Se o primeiro encontro ficou para cá e pediu mais um, ele ainda acontece antes da despedida.
    if len(encontros_feitos) > ef_antes and encontro_situacao() == "pode":
        "{i}A semana seguinte passa sem prazo. As mensagens dela continuam chegando.{/i}"
        call encontro_oferecer(ultima=True) from _encontro_oferecer_fim_segundo
        if encontro_marcado:
            call encontro_joice(ultima=True) from _encontro_joice_fim_segundo
    return

label encontro_oferecer(ultima=False):
    $ renpy.dynamic("eo_relogio")
    $ eo_relogio = show_clock
    $ show_clock = False
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    "{i}A conversa com [NOME_JOICE] está aberta no celular. Você já escreveu e apagou a mesma frase duas vezes.{/i}"
    if encontros_feitos:
        "{i}O último encontro ficou com vontade de mais um.{/i}"
    menu:
        "Convidar [NOME_JOICE] para um encontro":
            window hide
            call screen encontro_convite(chamada=True)
            window auto
            if encontro_marcado:
                call mensagem_recebida_entrada("joice") from _encontro_resposta
                show joice portrait at retrato_remoto
                if encontros_feitos:
                    joice "(mensagem) topo! Tava torcendo pra vc chamar de novo 💛"
                    joice "(mensagem) dessa vez eu não vou trocar de roupa quatro vezes. Três, no máximo"
                else:
                    joice "(mensagem) pera, um encontro ENCONTRO? 😅 Topo!"
                    joice "(mensagem) já tô escolhendo a roupa, me ignora. Até lá 💛"
                hide joice
            else:
                call encontro_adiar(ultima) from _encontro_adiar_tela
        "Deixar para outra hora":
            call encontro_adiar(ultima) from _encontro_adiar_menu
    scene black
    with dissolve
    $ show_clock = eo_relogio
    return

label encontro_adiar(ultima):
    if ultima:
        "{i}Você guarda o celular. O convite fica para depois destas oito semanas.{/i}"
    else:
        "{i}Você guarda o celular. O convite continua na conversa com ela, para quando der vontade.{/i}"
    return

label encontro_joice(ultima=False):
    $ renpy.dynamic("ej", "ej_hora", "ej_lembrancas", "ej_n", "ej_fala", "ej_respostas", "ej_escolha", "ej_pendencia", "ej_aceita", "ej_clima", "ej_look", "ej_roupa", "ej_cg", "ej_outra", "ej_fim", "ej_perdeu")
    $ ej = dict(encontro_marcado)
    $ ej_hora = (game_hour, game_minute, show_clock)
    if not ultima:
        $ cena_dia("domingo" if ej["hora"].startswith("domingo") else "sabado")
    $ encontro_dia = 0
    $ ej_lembrancas = encontro_lembrancas()
    # A hora do encontro vale só aqui: o relógio da semana não anda.
    $ game_hour, game_minute, show_clock = ENCONTRO_HORAS[ej["hora"]][1], ENCONTRO_HORAS[ej["hora"]][2], False
    $ set_available(*[c for c in route_contact_ids() if c != "joice"])
    $ disponivel_joice = False
    # A roupa é a da cor que você escolheu e vale do primeiro ao último quadro.
    $ ej_look = encontro_look()
    $ ej_roupa = ENCONTRO_LOOKS[ej_look]["roupa"]
    $ cam25_corta()
    call encontro_lugar(ej["programa"], ej_roupa) from _encontro_lugar_chegada
    call encontro_chegada(ej["programa"]) from _encontro_chegada
    call encontro_repara(ej_look) from _encontro_repara

    if caneta_emprestada_para == "joice":
        joice "Antes de tudo: a sua caneta! Eu ando com ela no bolso desde aquele dia. Virou meio amuleto."
        $ devolver_caneta("joice")
    $ ej_fala = finais_txt(ENCONTRO_OBJETOS[ej["objeto"]][1])
    if ej["objeto"] == "lapis":
        $ ej_escolha = finais_txt(ENCONTRO_CORES[joice_cor()])
        "{i}Você tira do bolso um lápis de ponta [ej_escolha].{/i}"
    $ renpy.show("joice " + ej_roupa + "_positive")
    joice "[ej_fala]"

    # Primeiro momento: o que vocês já viveram.
    $ ej_n = 0
    while ej_n < len(ej_lembrancas):
        $ ej_fala, ej_respostas = next((f, r) for l, f, r in ENCONTRO_LEMBRANCAS if l == ej_lembrancas[ej_n])
        $ renpy.show("joice " + ej_roupa + ("_thinking" if ej_n == 0 else "_neutral"))
        if ej_n == 0:
            $ cam25_foco(0.52, 0.28, z=1.10, t=2.4)
        $ ej_fala = finais_txt(ej_fala)
        # A fala fica na caixa enquanto o menu está aberto.
        $ renpy.say(joice, "[ej_fala]", interact=False)
        call encontro_responder(ej_respostas) from _encontro_responder_lembranca
        $ renpy.show("joice " + ej_roupa + "_positive")
        joice "[_return]"
        $ ej_n += 1

    # Segundo momento: uma pendência de verdade, se houver; sem nenhuma, uma folga.
    $ ej_pendencia = next(iter(encontro_pendencias()), None)
    if ej_pendencia:
        $ ej_fala = finais_txt(dict(ENCONTRO_PENDENCIAS)[ej_pendencia])
        $ renpy.show("joice " + ej_roupa + "_thinking")
        $ renpy.say(joice, "[ej_fala]", interact=False)
        $ ej_escolha = renpy.display_menu([(finais_txt(t), i) for i, (t, _f, _p, _r) in enumerate(ENCONTRO_REPARAR)], _kwargs={"tipo": "conversa"})
        $ encontro_somar(ENCONTRO_REPARAR[ej_escolha][2])
        if ENCONTRO_REPARAR[ej_escolha][3]:
            $ encontro_reparadas = encontro_reparadas + [ej_pendencia]
        $ ej_fala = finais_txt(ENCONTRO_REPARAR[ej_escolha][1])
        $ renpy.show("joice " + ej_roupa + ("_positive" if ENCONTRO_REPARAR[ej_escolha][3] else "_neutral"))
        joice "[ej_fala]"
    else:
        $ renpy.show("joice " + ej_roupa + "_neutral")
        menu (tipo="conversa"):
            joice "Fiquei procurando uma coisa pra reclamar de você, por educação. Não achei! Que situação."
            "Posso arrumar uma, se ajudar.":
                $ encontro_somar(2)
                joice "Arruma, vai! Uma pequena, de bolso."
            "Eu também não tenho nenhuma.":
                $ encontro_somar(2)
                joice "Então a gente tá em dia. Isso não acontece nem com o meu caderno."

    # Terceiro momento: o que vocês fazem ali.
    $ renpy.dynamic("rw_audio_story")
    $ rw_audio_story = "encontro_atividade"
    call encontro_atividade(ej["programa"], ej_roupa) from _encontro_atividade
    $ ej_perdeu = _return
    if mar_passeio(ej["programa"], ej["semana"], "sabado"):
        call mar_joice from _encontro_mar_joice

    $ rw_audio_story = "encontro_sim"
    # Conversa final.
    $ ej_clima = encontro_clima()
    $ ej_cg = encontro_cg(ENCONTRO_PROGRAMAS[ej["programa"]]["cg"])
    $ ej_aceita = encontro_joice_aceita()
    if ej_clima != "calma" and ej_cg:
        # Com história entre vocês, o quadro chega perto; sem ela, a cena fica no plano aberto.
        hide joice
        with dissolve
        $ cam25_sai(0)
        $ cg_mostrar(ej_cg)
        $ mar_encontro(ej_cg)
        window hide
        pause 1.0
        window auto
    else:
        $ cam25_sai(1.2)
    $ ej_fala = finais_txt(ENCONTRO_FALAS_FINAIS[ej_clima][0])
    joice "[ej_fala]"
    $ ej_fala = finais_txt(ENCONTRO_FALAS_FINAIS[ej_clima][1])
    joice "[ej_fala]"
    $ ej_outra = len(encontros_feitos) + 1 < ENCONTRO_LIMITE
    menu (tipo="conversa"):
        "Quero namorar você.":
            $ ej_fim = "namoro" if ej_aceita else "calma" if ej_outra else "amizade"
        "Quero mais um encontro. Vamos com calma." if ej_outra:
            $ ej_fim = "mais_um"
        "Gosto de ser seu par de amizade.":
            $ ej_fim = "par"
    if ej_fim == "namoro":
        joice "Então tá."
        joice "Pera. 'Então tá' é uma resposta horrível! Sim. Quero. Muito!"
        "{i}Ninguém quer ser a primeira pessoa a ir embora. Já é noite quando vocês vão andando para o ponto de ônibus, sem pressa nenhuma.{/i}"
        # Uma ilustração não atravessa label (cg_guarda_de_label): esta sai para o escuro, e o dia sai junto.
        $ g1_escurece()
        $ cam25_sai(0)
        scene black
        $ cg_retirar()
        # O dia já virou noite; o relógio da semana volta no fim, com o resto.
        $ game_hour, game_minute = (22, 20) if ej["programa"] == "cinema" else (21, 10)
        call encontro_sim(ej_roupa, ej_lembrancas) from _encontro_sim
        call encontro_ponto(ej["programa"], ej_roupa, ej_perdeu, ultima) from _encontro_ponto
        if not ultima:
            $ ligacao_dia_marcar(ej["semana"], "domingo" if ej["hora"].startswith("domingo") else "sabado")
        call encontro_ligacao(ej["programa"], ej["semana"], _return, ultima) from _encontro_ligacao
        # Quem começa a namorar na semana 7 também recebe o apoio de antes da entrega, meia hora depois da ligação.
        if ej["semana"] == 7 and not ultima:
            $ advance_minutes(30)
            call namoro_fim_de_semana(7, mesma_noite=True) from _namoro_fim_de_semana_encontro
    elif ej_fim == "calma":
        joice "Eu gosto dessa ideia. Só que... a gente pode ir um pouquinho mais devagar?"
        joice "A gente ainda se conhece pouco fora do celular. Me chama pra mais um? Eu escolho a comida, você escolhe o resto."
        "{i}Ela não solta a sua mão na hora de atravessar a rua. Só depois.{/i}"
    elif ej_fim == "amizade":
        joice "Eu pensei nisso também. E acho que a gente é tão bom nessa amizade... Não quero trocar uma coisa certa por uma que eu ainda não sei."
        joice "Mas não some, tá? Amizade minha tem visita obrigatória."
        "{i}Ela encosta o ombro no seu por um segundo. A volta tem mais risada do que silêncio.{/i}"
    elif ej_fim == "mais_um":
        $ ej_fim = "calma"
        joice "Com calma é a minha velocidade preferida. Depois de 'atrasada'."
        joice "Então me chama de novo! Eu já vou deixar a roupa separada, só pra você saber que eu levo a sério."
    else:
        $ ej_fim = "amizade"
        joice "Par de amizade! Gostei. Tem carteirinha?"
        joice "Eu também gosto da gente assim. E olha: hoje continua valendo como um dia ótimo."
    if ej_fim != "namoro":
        $ encontro_encerrar(ej_fim, ej_lembrancas)
    $ g1_escurece()
    $ cam25_sai(0)
    if cg_ativa:
        scene black
        $ cg_retirar()
    else:
        scene black
        with dissolve
    $ game_hour, game_minute, show_clock = ej_hora
    $ set_available("all")
    $ disponivel_joice = True
    return

label encontro_responder(respostas):
    $ renpy.dynamic("er_n")
    $ er_n = renpy.display_menu([(finais_txt(t), i) for i, (t, _f, _p) in enumerate(respostas)], _kwargs={"tipo": "conversa"})
    $ encontro_somar(respostas[er_n][2])
    return finais_txt(respostas[er_n][1])

label encontro_lugar(programa, roupa):
    if programa == "praca":
        if game_hour < 12:
            scene bg favor_praca_manha
        else:
            scene bg favor_praca_tarde
        # Mais perto do que nos outros lugares: no plano aberto da praça, a lista de respostas cobre o rosto.
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_chega(1240, 864, 0.34, 980, 1425, 0.86) if persistent.vida_movimento else planos_pessoa(980, 1425, 0.86)])
    elif programa == "orla":
        scene bg favor_orla_tarde
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_vem(1230, 0.36, 930, 0.70)])
    elif programa == "orla_noite":
        scene bg favor_orla_noite
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_vem(1230, 0.36, 930, 0.70)])
    elif programa == "cinema":
        scene bg favor_cine_foyer
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_pe(960, 0.52)])
    elif programa == "casa":
        scene bg joice_casa_tarde
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_pe(1000, 0.64)])
    else:
        scene bg favor_galeria_corredor
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_vem(1180, 0.40, 960, 0.64)])
    with fade
    return

label encontro_chegada(programa):
    if programa == "praca":
        "{i}[NOME_JOICE] já guardou o banco da sombra com a bolsa, o caderno e um olhar feroz para quem chega perto.{/i}"
        joice "Defendi esse banco com a minha vida! Um senhor quase ganhou de mim. Quer café?"
    elif programa == "orla":
        "{i}[NOME_JOICE] vem pelo calçadão com o sapato numa mão e dois copos de mate na outra.{/i}"
        joice "Trouxe mate! O seu é o que eu não provei. Quer dizer, provei só um pouquinho."
    elif programa == "orla_noite":
        "{i}A orla à noite tem mais barulho de mar e menos gente. [NOME_JOICE] acena debaixo do poste, como se você pudesse não ver.{/i}"
        joice "Você veio! Eu cheguei cedo e fiquei treinando uma cara de quem acabou de chegar."
    elif programa == "cinema":
        "{i}[NOME_JOICE] espera ao lado do cartaz, com dois ingressos na mão. Ela trocou o caderno por uma bolsa pequena demais para ele.{/i}"
        joice "Hoje eu vim sem caderno. Se eu começar a desenhar no guardanapo, me segura."
    elif programa == "casa":
        "{i}[NOME_JOICE] abre a porta antes de você tocar. A cadeira que vivia cheia de planos está vazia.{/i}"
        joice "Olha, eu liberei a cadeira! É a maior prova de carinho que essa casa já viu."
    else:
        "{i}Na Galeria Estação, [NOME_JOICE] espera perto da entrada, olhando para todos os lados menos para a parede com os desenhos.{/i}"
        joice "Eles estão ali. Eu ainda não olhei... Tava te esperando pra ter coragem."
    if encontros_feitos:
        joice "Segundo encontro! Eu contei pro espelho que agora eu sei como funciona. Ele não acreditou."
    elif encontro_historico() < 15:
        joice "Engraçado, a gente se fala tanto e se vê tão pouco. Eu precisei lembrar da sua altura."
    return

# O comentário sobre a roupa. No segundo encontro com o mesmo look, ela brinca com a repetição.
label encontro_repara(look):
    $ renpy.dynamic("er_repara", "er_fala")
    $ er_repara, er_fala = ENCONTRO_LOOKS[look]["repara"], finais_txt(ENCONTRO_LOOKS[look]["fala"])
    if encontros_feitos and encontros_feitos[-1].get("look") == look:
        joice "A roupa é a mesma, sim. Da outra vez deu sorte."
        return
    if er_repara:
        joice "Reparou?"
        $ er_repara = finais_txt(er_repara)
        "[er_repara]"
    joice "[er_fala]"
    return

label encontro_atividade(programa, roupa):
    $ renpy.dynamic("ea_narra", "ea_fala", "ea_respostas")
    $ ea_narra, ea_fala, ea_respostas = ENCONTRO_ATIVIDADES[programa]
    $ ea_narra, ea_fala = finais_txt(ea_narra), finais_txt(ea_fala)
    if programa == "cinema":
        $ g1_tira_gente()
        $ cam25_sai(0)
        scene bg favor_cine_sala_escura
        with fade
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_pe(1080, 0.60)])
        with dissolve
    else:
        $ cam25_foco(0.5, 0.36, z=1.05, t=2.6)
    "[ea_narra]"
    $ renpy.show("joice " + roupa + "_neutral")
    $ renpy.say(joice, "[ea_fala]", interact=False)
    call encontro_responder(ea_respostas) from _encontro_responder_atividade
    $ renpy.show("joice " + roupa + "_positive")
    joice "[_return]"
    # No cinema, quem disse que perdeu a cena ouve sobre ela no ponto.
    return programa == "cinema" and _return == finais_txt(ea_respostas[2][1])

label encontro_sim(roupa, lembrancas):
    $ renpy.dynamic("es_cg", "rw_audio_story")
    $ rw_audio_story = "encontro_sim"
    # A roupa do quadro é a do encontro; sem arte daquele look, a cena usa a pose dela.
    $ es_cg = encontro_cg("encontro_sim")
    if es_cg:
        $ cg_mostrar(es_cg)
    else:
        scene bg favor_praca_noite
        $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_pe(980, 0.62)])
        with dissolve
    "{i}No caminho do ponto, ela para embaixo de um poste e tira do bolso uma folha de caderno dobrada.{/i}"
    menu (tipo="conversa"):
        joice "Fiz enquanto você não olhava. É a gente. Minha mão tremeu nessa linha, e eu não vou consertar."
        "Minha boca é torta assim?":
            joice "Não é, não. É que você não parava de rir."
        "Posso ficar com ele?":
            joice "É seu, ué. Fiz pra você."
    $ encontro_encerrar("namoro", lembrancas)
    $ favor_entregar("convite_joice", "convite_desenho")
    if favor_item_destino("convite_desenho", "quarto"):
        "{i}O desenho vai para a parede do seu quarto. Também dá para levar na mochila.{/i}"
    else:
        "{i}O desenho fica na mochila, entre duas folhas, até sobrar um lugar na parede do quarto.{/i}"
    $ g1_escurece()
    $ cg_retirar()
    hide joice
    return

# O ônibus passa e vocês deixam ir. O beijo só acontece se quem joga quiser; esperar de mãos dadas
# não tira nada. Devolve True se houve beijo. Na casa dela, o ônibus é o de quem joga.
label encontro_ponto(programa, roupa, perdeu_cena=False, ultima=False):
    $ renpy.dynamic("ep_casa", "ep_fala", "ep_beijo", "rw_audio_story")
    $ ep_casa = programa == "casa"
    $ rw_audio_story = "encontro_ponto"
    $ rw_audio_direct("rua")
    scene bg ponto_noite
    $ g1_folhas("galho")
    $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_pe(1500, 0.42)])
    with dissolve
    "{i}O ponto está vazio. Vocês param debaixo da cobertura, ainda de mãos dadas.{/i}"
    if not ep_casa:
        joice "A gente mora perto e pega ônibus diferente. Que ódio!"
    $ renpy.show("joice " + roupa + "_positive")
    $ ep_fala = finais_txt(ENCONTRO_PONTO_FALAS[programa])
    joice "[ep_fala]"
    $ rw_audio_sfx("bus_brake")
    show bg ponto_noite_onibus
    with dissolve
    "{i}Farol no asfalto, freio, porta. O ônibus encosta.{/i}"
    $ renpy.show("joice " + roupa + "_thinking")
    if ep_casa:
        joice "Ah, não. É o seu."
    else:
        joice "Ah, não. É o meu."
    if ultima:
        joice "Acabou o estágio, acabou a semana... Não queria que hoje acabasse também."
    elif len(encontros_feitos) > 1:
        joice "Da outra vez eu queria ficar mais e não falei nada. Fiquei com uma raiva de mim..."
    if ep_casa:
        menu (tipo="conversa"):
            "Vou no próximo.":
                $ renpy.show("joice " + roupa + "_positive")
                joice "Era isso que eu queria ouvir."
            "Você quer que eu vá?":
                $ renpy.show("joice " + roupa + "_positive")
                joice "Quero nada. Fica aqui comigo."
        "{i}Você faz que não com a cabeça para o motorista. A porta fecha, e o ônibus vai embora.{/i}"
    else:
        menu (tipo="conversa"):
            "Fica. Pega o próximo.":
                $ renpy.show("joice " + roupa + "_positive")
                joice "Era isso que eu queria ouvir."
            "Você quer ir nesse?":
                $ renpy.show("joice " + roupa + "_positive")
                joice "Quero nada. Quero ficar aqui com você."
        "{i}Ela faz que não com a cabeça para o motorista. A porta fecha, e o ônibus vai embora.{/i}"
    $ rw_audio_sfx("bus_door")
    show bg ponto_noite
    with Dissolve(0.8)
    # Ela sai de debaixo da cobertura e vem para perto; no fim, o rosto fica acima das três respostas da deixa.
    $ renpy.show("joice " + roupa + "_neutral", at_list=[g1_chega(1500, 1003, 0.42, 1010, 1330, 0.80) if persistent.vida_movimento else planos_pessoa(1010, 1330, 0.80)])
    joice "O próximo demora uns vinte minutos. Que pena, né?"

    # A deixa.
    $ rw_audio_direct("espera")
    $ cam25_foco(0.52, 0.28, z=1.10, t=3.0)
    $ ep_fala = encontro_ponto_lembranca()
    if ep_fala:
        $ ep_fala = finais_txt(ep_fala)
        $ renpy.show("joice " + roupa + "_thinking")
        joice "[ep_fala]"
    $ renpy.show("joice " + roupa + "_positive")
    "{i}Ninguém fala por um tempo. [NOME_JOICE] olha para você, ri e olha para o outro lado.{/i}"
    joice "Vinte e nove anos na cara e eu com vergonha."
    $ renpy.show("joice " + roupa + "_neutral")
    menu (tipo="conversa"):
        joice "Se você quisesse me beijar, agora era uma boa hora. Só tô avisando."
        "Posso te beijar?":
            $ ep_beijo = True
            $ renpy.show("joice " + roupa + "_positive")
            joice "Pode. Pera, deixa eu tirar o cabelo da frente. Pronto. Pode."
        "Chegar mais perto e esperar por ela":
            $ ep_beijo = True
            "{i}Você chega mais perto e para. Ela vem o resto do caminho.{/i}"
        "Ainda não. Fica aqui comigo.":
            $ ep_beijo = False
            $ renpy.show("joice " + roupa + "_positive")
            joice "Fico. Vem cá."
            "{i}Ela encosta a cabeça no seu ombro. A mão dela continua na sua.{/i}"
            joice "Tá ótimo assim. Eu tava com vergonha mesmo."

    if ep_beijo:
        # Só aqui o pulo fica desligado e a pausa não aceita clique, por poucos segundos: o beijo é
        # rápido demais para passar batido. Voltar, salvar e o menu do jogo continuam funcionando.
        window hide
        $ renpy.stop_skipping()
        $ _skipping = False
        $ rw_audio_direct("beijo")
        # O ponto fica embaixo do escuro: é por ele que a direção de áudio sabe onde a cena está.
        scene bg ponto_noite
        show black
        with Dissolve(0.5)
        $ cam25_sai(0)
        $ beijo_pausa(0.4)
        # Uma ilustração não atravessa label: ela abre e fecha aqui dentro.
        $ cg_mostrar(beijo_cg(roupa))
        $ beijo_pausa(3.2)
        window auto
        "{i}É um beijo curto e meio torto. O nariz de vocês bate.{/i}"
        window hide
        $ cg_trocar(beijo_cg(roupa, abertos=True))
        $ beijo_pausa(0.8)
        $ _skipping = True
        window auto
        joice "Errei o ângulo. Eu, que vivo de ângulo."
        $ g1_escurece()
        scene bg ponto_noite
        $ g1_folhas("galho")
        $ renpy.show("joice " + roupa + "_positive", at_list=[planos_pessoa(1010, 1330, 0.80)])
        $ cg_retirar()
        menu (tipo="conversa"):
            "A gente pode treinar.":
                joice "Com régua, se precisar."
            "Pra mim, foi no lugar certo.":
                joice "Ai. Essa eu vou ter que desenhar."
        if perdeu_cena:
            joice "Viu? Era essa a cena que você perdeu."
        menu (tipo="conversa"):
            joice "Minha cara tá queimando. Tá muito vermelha?"
            "Está.":
                pass

    # O próximo.
    $ rw_audio_direct("despedida")
    $ cam25_sai(1.2)
    "{i}O outro ônibus aparece na esquina.{/i}"
    $ rw_audio_sfx("bus_brake")
    show bg ponto_noite_onibus
    with dissolve
    $ renpy.show("joice " + roupa + "_thinking")
    joice "Ué. Cadê meus vinte minutos?"
    $ renpy.show("joice " + roupa + "_positive")
    if ep_casa:
        joice "Agora vai, senão eu não deixo. Me avisa quando chegar, hein?"
    else:
        joice "Agora eu vou mesmo, senão não vou nunca. Me avisa quando chegar, hein?"
    $ rw_audio_sfx("bus_door")
    if ep_casa:
        scene bg onibus_noite
        with fade
        "{i}Pela janela, você vê [NOME_JOICE] dando tchau no ponto até o ônibus virar a esquina.{/i}"
    else:
        hide joice
        with dissolve
        "{i}Ela senta na janela e dá tchau até o ônibus virar a esquina. O seu passa logo depois.{/i}"
    scene black
    with Dissolve(1.0)
    return ep_beijo

# Já em casa, quem joga escolhe se liga ou se espera; a conversa é a mesma.
label encontro_ligacao(programa, semana, beijo, ultima=False):
    $ renpy.dynamic("el_casa", "rw_audio_story")
    $ el_casa = programa == "casa"
    $ rw_audio_story = "encontro_ligacao"
    $ rw_audio_direct("chegada")
    $ advance_minutes(40)
    scene bg quarto_noite
    with dissolve
    "{i}Você entra em casa sem fazer barulho e senta na cama. O celular está na sua mão.{/i}"
    # Aparece aqui, e não no ponto, para não cobrir o beijo. Vale também para quem só ficou de mãos dadas.
    $ ponto_joice_conq = True
    menu (tipo="conversa"):
        "Ligar para [NOME_JOICE]":
            call chamada_feita_entrada("joice") from _encontro_ligacao_feita
            $ renpy.pause(1.8)
            show joice portrait at retrato_remoto
            show screen chamada_recebida_aviso("joice", atendida=True, particular=True)
            joice "(no telefone) Oi! Eu ia te ligar agora. Tava com o celular na mão, juro."
            hide screen chamada_recebida_aviso
            menu (tipo="conversa"):
                "Só queria saber se você chegou bem.":
                    if el_casa:
                        joice "(no telefone) Eu só subi a rua, né? E você, tudo certo?"
                    else:
                        joice "(no telefone) Cheguei! Fui sentada e tudo. E você, tudo certo?"
                "Já tava com saudade.":
                    joice "(no telefone) Ai, para. Não faz nem uma hora. Eu também."
        "Deixar o celular do lado e esperar":
            "{i}Nem dá tempo de trocar de roupa.{/i}"
            call chamada_recebida_entrada("joice") from _encontro_ligacao_recebida
            $ renpy.pause(1.4)
            show joice portrait at retrato_remoto
            show screen chamada_recebida_aviso("joice", atendida=True, particular=True)
            joice "(no telefone) Chegou? Você não avisou! Eu falei pra avisar!"
            hide screen chamada_recebida_aviso
            menu (tipo="conversa"):
                "Acabei de entrar.":
                    joice "(no telefone) Ah, bom. Eu já tava olhando o celular de minuto em minuto."
                "Eu tava criando coragem pra ligar.":
                    joice "(no telefone) Coragem pra quê? Sou eu."
            if el_casa:
                joice "(no telefone) Eu voltei correndo pra casa. E eu nem corro!"
            else:
                joice "(no telefone) Eu cheguei agorinha. Nem tirei o sapato."
    $ rw_audio_direct("conversa")
    if not beijo:
        joice "(no telefone) A gente não fez nada lá no ponto e foi a melhor parte do dia."
    elif el_casa:
        joice "(no telefone) Passei direto do meu portão, acredita? Tive que voltar."
    else:
        joice "(no telefone) Passei do meu ponto, acredita? Fiquei rindo na janela que nem boba."
    menu (tipo="conversa"):
        "Eu também vim rindo no ônibus.":
            joice "(no telefone) Ai, que bom. Achei que era só eu."
        "Hoje foi muito bom.":
            joice "(no telefone) Foi, né? Tô até sem sono."
    if ultima:
        joice "(no telefone) Amanhã você devolve o crachá, né? Depois me conta tudo."
    elif semana == 7:
        joice "(no telefone) Agora dorme. E não abre esse notebook, que eu te conheço."
    else:
        joice "(no telefone) Outra hora você me conta do estágio. Hoje não quero saber de estágio, não."
    menu (tipo="conversa"):
        joice "(no telefone) Vai, desliga você."
        "Desliga você primeiro.":
            joice "(no telefone) Eu não. Você."
            "{i}Ninguém desliga. A ligação ainda dura uns dez minutos.{/i}"
        "Boa noite, [NOME_JOICE].":
            joice "(no telefone) Boa noite. Sonha com uma coisa boa. Comigo, no caso."
    hide joice
    $ rw_audio_direct("depois")
    "{i}A tela apaga. Você ainda fica um tempo olhando para o teto.{/i}"
    return


# ---------------- quem namora: um momento curto por fim de semana ----------------

label namoro_fim_de_semana(semana, mesma_noite=False):
    if semana == 7 and "entrega" not in namoro_reacoes_vistas:
        call namoro_apoio_entrega(mesma_noite) from _namoro_apoio_entrega
    # O bom-dia espera um fim de semana em que ainda caiba conversa.
    elif "bom_dia" not in namoro_reacoes_vistas and recados_cabe("bom_dia"):
        call namoro_bom_dia from _namoro_bom_dia
    elif "equipe" not in namoro_reacoes_vistas:
        call namoro_equipe from _namoro_equipe
    return

label namoro_bom_dia:
    $ cena_dia("domingo")
    $ cena_hora(7)
    $ namoro_reacoes_vistas = namoro_reacoes_vistas + ["bom_dia"]
    $ renpy.dynamic("nb_relogio")
    $ nb_relogio = show_clock
    $ show_clock = False
    $ cam25_corta()
    scene bg quarto_manha
    with dissolve
    "{i}O celular acende antes do despertador.{/i}"
    call mensagem_recebida_entrada("joice") from _namoro_bom_dia_mensagem
    show joice portrait at retrato_remoto
    if "mangas" in momentos_vistos:
        joice "(mensagem) Bom diaaa 💛 Sonhei que vc pegava a fita lá no alto com a minha blusa"
    else:
        joice "(mensagem) Bom diaaa 💛 Sonhei com vc"
    menu (tipo="conversa"):
        "O que você responde a Joice?"
        "Bom dia. E servia bem?" if "mangas" in momentos_vistos:
            $ namoro_mensagem("chega:namoro_bom_dia", _("Bom dia. E servia bem?"))
            joice "(mensagem) servia sim! No sonho eu acertei de primeira 😅 Vai, toma café. Café de vrdd, não vale só o cheiro"
        "Bom dia. O sonho foi bom?" if "mangas" not in momentos_vistos:
            $ namoro_mensagem("chega:namoro_bom_dia", _("Bom dia. O sonho foi bom?"))
            joice "(mensagem) foi, só acabou cedo 😅 Vai, toma café. Café de vrdd, não vale só o cheiro"
        "bom dia 💛 Dormi pensando em você":
            $ namoro_mensagem("chega:namoro_bom_dia", _("bom dia 💛 Dormi pensando em você"))
            joice "(mensagem) para, que eu tô no ônibus e fiquei rindo sozinha 😅 A moça do lado sorriu tb. Agora é de nós três"
    $ namoro_mensagem("namoro_bom_dia:2")
    hide joice
    show npc_roommate base_positive at right_zoom
    with dissolve
    menu (tipo="conversa"):
        npc_roommate "Você tá sorrindo pro celular às sete da manhã. Ou é meme, ou é a [NOME_JOICE]."
        "É a [NOME_JOICE].":
            npc_roommate "Pô, finalmente! Eu já tava escrevendo o discurso. Tem duas páginas."
        "É um meme da [NOME_JOICE].":
            npc_roommate "Os dois! Que fase boa! Chama ela pro jantar, mas avisa que a panela é uma só."
    hide npc_roommate
    scene black
    with dissolve
    $ show_clock = nb_relogio
    return

label namoro_equipe:
    # "No fim do expediente": a história não diz de que dia.
    $ cena_dia(None)
    $ cena_hora(18)
    $ namoro_reacoes_vistas = namoro_reacoes_vistas + ["equipe"]
    $ renpy.dynamic("ne_relogio", "ne_rota", "ne_a", "ne_b")
    $ ne_relogio = show_clock
    $ show_clock = False
    $ ne_rota = current_route()
    $ ne_a, ne_b = [finais_txt(f) for f in NAMORO_REACOES[ne_rota][1]]
    $ cam25_corta()
    if ne_rota == "saude":
        scene bg escritorio_interior_tarde_ocupado
        show developer_requirements neutral at sa_lugar(right_zoom)
    elif ne_rota == "startup":
        scene bg startup_coworking_tarde
        show st_mentora neutral at st_lugar("perto")
    else:
        scene bg compasso_escritorio_tarde_ocupado
        show co_mentora neutral at corp_pos(1180, 0.62)
    with dissolve
    "{i}No fim do expediente, com as telas já desligando.{/i}"
    $ renpy.say({"saude": developer_requirements, "startup": st_mentora}.get(ne_rota, co_mentora), "[ne_a]", interact=False)
    # Pelo Python, a pergunta continua na caixa; a instrução menu a esconderia.
    $ renpy.display_menu([(finais_txt(t), n) for n, t in enumerate((_("Contar que você está namorando a [NOME_JOICE]"),
        _("Dizer que a semana foi boa, e que ela tem nome")))], _kwargs={"tipo": "conversa"})
    call finais_pose_feliz(ne_rota) from _namoro_equipe_pose
    call finais_fala(ne_rota, ne_b) from _namoro_equipe_b
    scene black
    with dissolve
    $ show_clock = ne_relogio
    return

label namoro_apoio_entrega(mesma_noite=False):
    if not mesma_noite:
        $ cena_dia("sabado")
        $ cena_hora(22, 40)
    $ namoro_reacoes_vistas = namoro_reacoes_vistas + ["entrega"]
    $ renpy.dynamic("na_relogio")
    $ na_relogio = show_clock
    $ show_clock = False
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    if mesma_noite:
        "{i}Meia hora depois, o sono ainda não veio.{/i}"
    "{i}Falta uma semana para a entrega. A tela do notebook está fechada, e você continua olhando para ela.{/i}"
    call mensagem_recebida_entrada("joice") from _namoro_apoio_mensagem
    show joice portrait at retrato_remoto
    menu (tipo="conversa"):
        joice "(mensagem) Oi, meu bem. Aposto que vc tá aí encarando o notebook fechado"
        "Como você sabe?":
            $ namoro_mensagem("chega:namoro_apoio", _("Como você sabe?"))
            joice "(mensagem) pq eu tô encarando o tecido dobrado 😅 Fecha o olho 1 min. Eu fecho daqui tb"
        "Estou com medo de dar errado.":
            $ namoro_mensagem("chega:namoro_apoio", _("Estou com medo de dar errado."))
            joice "(mensagem) se der errado, vc conserta e me conta. E se der certo eu quero saber tb, viu? De qualquer jeito eu tô aqui com vc 💛"
    $ namoro_mensagem("namoro_apoio:2")
    joice "(mensagem) Vc fez um monte de coisa nessas semanas. Vai dormir um pouco. Amanhã a tela ainda vai estar lá, msm sem vc vigiando"
    $ namoro_mensagem("namoro_apoio:3")
    hide joice
    with dissolve
    scene black
    with dissolve
    $ show_clock = na_relogio
    return


# Trechos somados aos encontros das semanas 7 e 8 (story/joice.rpy); a cena de sempre continua igual.
label namoro_palmeiras:
    menu (tipo="conversa"):
        joice "Posso te dar a mão? Eu sei que posso, é que eu gosto de perguntar."
        "Dar a mão antes de responder":
            joice "Ah, então isso foi um sim! Nem deu tempo de você responder."
        "Pode. Eu gosto que você pergunte.":
            joice "Então eu vou perguntar até a gente ter cabelo branco. Pera. Falei alto?"
    return

label namoro_brinde:
    menu (tipo="conversa"):
        joice "Tem mais um brinde, e esse é só nosso: a quem mandou o convite!"
        "A quem respondeu 'topo'.":
            joice "Eu digitei 'topo' em meio segundo. Depois fingi que tinha pensado."
        "À linha torta do seu desenho.":
            joice "À linha torta! Que ela nunca seja consertada."
    return
