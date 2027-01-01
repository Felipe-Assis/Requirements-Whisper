# ligacoes.rpy
# -------------------------------
# LIGAÇÕES: quem liga para você, e a Vó
# -------------------------------
# Até cinco por partida, contando a da Vó. Todas são opcionais: "Agora não" mostra outra versão
# da história e não muda amizade, registro, aprendizagem nem final. As ligações mais antigas
# (Joice, Dra. Michelle) continuam em chamada_recebida_aviso.
#
#   call ligacao_heitor_s4 from _lig_heitor_s4     # cada label confere sozinho se já aconteceu
#
# Semana, dia, hora, nome na tela e o que fica em Recentes: LIGACOES, em data/ligacoes.rpy.
# Telas e aparelho: scripts/mechanics/ligacoes_telas.rpy.
#
# Nunca duas no mesmo dia. A que colide com um encontro ou com uma ligação de Joice passa para o
# próximo dia livre (ligacao_cede e "depois", em LIGACOES), e o texto da cena diz o dia certo.

# As de domingo que cederam o dia tocam na segunda, antes da cena da semana. im_ponto_parada chama.
label ligacao_de_segunda(semana):
    if semana == 3:
        call ligacao_vo_s3 from _lig_segunda_vo
    elif semana == 5:
        call ligacao_rafa_s5 from _lig_segunda_rafa
    elif semana == 6 and current_route() == "saude":
        call ligacao_cesar_s6 from _lig_segunda_cesar
    elif semana == 7 and current_route() == "startup":
        call ligacao_vinicius_s7 from _lig_segunda_vinicius
    return

# ---------------- todas as rotas: Rafa, semana 5 ----------------

label ligacao_rafa_s5:
    if not ligacao_falta("rafa_s5"):
        return
    $ renpy.dynamic(**ligacao_quando("rafa_s5"))
    $ cam25_corta()
    if "rafa_s5" in ligacoes_mudaram:
        $ cena_dia("segunda")
        scene bg quarto_manha
        with dissolve
        "{i}Segunda, sete da manhã. Você está de fone, separando as coisas da semana. O celular acende.{/i}"
    else:
        $ cena_dia("domingo")
        scene bg quarto_noite
        with dissolve
        "{i}Domingo, sete da noite. Você está de fone, com o notebook no colo. O celular acende.{/i}"
    call ligacao_toca("rafa_s5") from _lig_rafa_toca
    if not _return:
        jump ligacao_rafa_s5_subiu

    show npc_roommate portrait at retrato_remoto
    with dissolve
    npc_roommate "(telefone) Oi, sou eu! Tô ligando da padaria. Troquei... Não, pô, não troquei de número! Ih, comecei mal, né?" id lig_rafa_01
    menu (tipo="conversa"):
        "Ele espera. Dá para ouvir alguém pedindo pão francês."
        "\"Prova que é você. Que primo seu dirige?\"":
            npc_roommate "(telefone) Nenhum! O Léo nem dirige! Tá, essa foi boa. Agora desce, que eu tô na padaria sem chave e sem celular." id lig_rafa_02
        "Ir até a janela":
            $ cam25_foco(0.62, 0.34, 1.14, t=2.0)
            "{i}Do outro lado da rua, [NOME_NPC_ROOMMATE] está encostado no balcão da padaria, com um telefone de fio no ouvido. Ele levanta o saco de pão.{/i}"
            npc_roommate "(telefone) Tá me vendo? Sou eu, o do pão. Saí sem a chave e sem o celular, os dois." id lig_rafa_03
            $ cam25_sai()
        "\"Já tô descendo.\"":
            npc_roommate "(telefone) Já? Você nem perguntou nada! E se fosse golpe? Não, desce, desce, que o pão tá esfriando." id lig_rafa_04
    npc_roommate "(telefone) E anda, que o moço quer o telefone dele de volta." id lig_rafa_05
    $ ligacao_desligar()
    hide npc_roommate
    with dissolve

    "{i}Você desce, abre o portão, e os dois sobem com o pão ainda quente.{/i}"
    show npc_roommate neutral at planos_pessoa(1180, 1180, 0.76)
    with dissolve
    npc_roommate "Toquei o interfone umas cinco vezes, você tava de fone, né? Aí eu liguei pra mim mesmo, pra ver se você ouvia." id lig_rafa_06
    "{i}Em cima da mesa, o celular dele mostra oito chamadas perdidas, todas da padaria.{/i}"
    npc_roommate "O seu número eu só sei de cor por causa do pix do mercado." id lig_rafa_07
    jump ligacao_rafa_s5_fim

label ligacao_rafa_s5_subiu:
    "{i}O número chama mais duas vezes e desiste. Vinte minutos depois, batem na porta.{/i}"
    show npc_roommate neutral at planos_pessoa(1180, 1180, 0.76)
    with dissolve
    $ ligacao_explicar("rafa_s5")
    npc_roommate "Era eu! Saí sem chave e sem celular. Fiquei vinte minutos acenando pra essa janela, e quem acenou de volta foi a vizinha." id lig_rafa_09
    npc_roommate "Foi ela que abriu o portão. O pão esfriou, mas eu guardei o seu." id lig_rafa_10

label ligacao_rafa_s5_fim:
    hide npc_roommate
    scene black
    with dissolve
    return


# ---------------- Startup ----------------

# Entra em st_14, na chegada ao casarão.
label ligacao_lorena_s4:
    if not ligacao_falta("lorena_s4"):
        return
    "{i}Aqui embaixo o casarão já está vazio, e a música vem do terraço. O celular toca antes da escada.{/i}"
    call ligacao_toca("lorena_s4") from _lig_lorena_toca
    if not _return:
        return
    show st_qualidade portrait at retrato_remoto
    st_qualidade "(telefone) Traz gelo!" id lig_lorena_01
    menu (tipo="conversa"):
        "A música está mais alta do que ela."
        "\"O quê?\"":
            st_qualidade "(telefone) Gelo! Ge-lo! O da cozinha!" id lig_lorena_02
        "\"Quanto gelo?\"":
            st_qualidade "(telefone) Não tô ouvindo nada! Se você ouviu, traz!" id lig_lorena_03
        "\"Já tô subindo.\"":
            st_qualidade "(telefone) Subindo com o quê?" id lig_lorena_04
    $ ligacao_desligar()
    hide st_qualidade
    "{i}Ela desliga. No congelador tem duas fôrmas cheias e um saco de pão de queijo com o nome do [NOME_ST_MOBILE].{/i}"
    return

label ligacao_davi_s6:
    if not ligacao_falta("davi_s6"):
        return
    $ renpy.dynamic(**ligacao_quando("davi_s6"))
    $ cam25_corta()
    scene bg quarto_manha
    with fade
    if "davi_s6" in ligacoes_mudaram:
        $ cena_dia("domingo")
        "{i}Domingo, sete e vinte da manhã. O celular está tocando em algum lugar do cobertor.{/i}"
    else:
        $ cena_dia("sabado")
        "{i}Sábado, sete e vinte da manhã. O celular está tocando em algum lugar do cobertor.{/i}"
    call ligacao_toca("davi_s6") from _lig_davi_toca
    if not _return:
        $ game_minute = 26
        call mensagem_recebida_entrada("st_mobile") from _lig_davi_nao
        show st_mobile portrait at retrato_remoto
        st_mobile "(mensagem) era nada não, tava testando um negócio no ônibus. dorme aí"
        $ papo_guardar("st_mobile", "lig_davi_s6")
        $ ligacao_explicar("davi_s6")
        jump ligacao_davi_s6_fim

    show st_mobile portrait at retrato_remoto
    with dissolve
    st_mobile "(telefone) Fala! Te acordei? Pô, te acordei. É rápido, eu tô no ônibus com o beta aberto." id lig_davi_01
    menu (tipo="conversa"):
        "Dá para ouvir o motor e uma campainha de parada."
        "\"São sete da manhã, [NOME_ST_MOBILE].\"":
            st_mobile "(telefone) Sete e vinte! É que depois enche, e em pé eu não consigo nem digitar." id lig_davi_02
        "\"Tá. O que você tá testando?\"":
            st_mobile "(telefone) O túnel! Vou lançar a passagem lá dentro, sem sinal nenhum." id lig_davi_03
    st_mobile "(telefone) Quatro e trinta, ida. Lancei. Agora é só sair do túnel e ver se ele aparece uma vez ou duas." id lig_davi_04
    st_mobile "(telefone) Ó, tá clareando ali na frente. Voltou o sinal. Apareceu u..." id lig_davi_05
    $ ligacao_desligar()
    show screen ligacao_faixa("davi_s6", caiu=True)
    "{i}A ligação cai.{/i}"
    hide st_mobile
    menu (tipo="conversa"):
        "Um ou dois?"
        "Ligar de volta":
            hide screen ligacao_faixa
            $ game_minute = 23
            call ligacao_ligar("davi_s6", "devolvida") from _lig_davi_volta
        "Virar para o lado e dormir":
            hide screen ligacao_faixa
            $ game_hour, game_minute = 9, 30
            "{i}Você acorda às nove e meia. Tem uma mensagem.{/i}"
            call mensagem_recebida_entrada("st_mobile") from _lig_davi_dormiu
            show st_mobile portrait at retrato_remoto
            st_mobile "(mensagem) UM!! apareceu um só. e vc dormiu né kkk"
            $ papo_guardar("st_mobile", "lig_davi_s6")
            jump ligacao_davi_s6_fim

    show st_mobile portrait at retrato_remoto
    st_mobile "(telefone) Um! Apareceu um só! Quatro e trinta, uma vez, bonitinho." id lig_davi_06
    menu (tipo="conversa"):
        "Ele está tão feliz que o ônibus inteiro deve estar sabendo."
        "\"E o total, mudou?\"":
            $ ligacoes["davi_s6"] = "total"
            st_mobile "(telefone) O total... tá igual. Deve ser o sinal ainda. Pera, fechei e abri. Foi, agora foi!" id lig_davi_07
        "\"Boa! Agora posso dormir?\"":
            st_mobile "(telefone) Pode, pode. Foi mal, viu? Segunda eu te pago um café." id lig_davi_08
    $ ligacao_desligar()

label ligacao_davi_s6_fim:
    hide st_mobile
    scene black
    with dissolve
    return

label ligacao_vinicius_s7:
    if not ligacao_falta("vinicius_s7"):
        return
    $ renpy.dynamic(**ligacao_quando("vinicius_s7"))
    $ cam25_corta()
    if "vinicius_s7" in ligacoes_mudaram:
        $ cena_dia("segunda")
        scene bg quarto_manha
        with dissolve
        "{i}Segunda, sete e meia da manhã.{/i}"
    else:
        $ cena_dia("domingo")
        scene bg quarto_noite
        with dissolve
        "{i}Domingo, oito e meia da noite.{/i}"
    call ligacao_toca("vinicius_s7") from _lig_vinicius_toca
    if not _return:
        call mensagem_recebida_entrada("st_ceo") from _lig_vinicius_nao
        "{i}Na conversa aparece \"Áudio apagado\". Depois, outra linha.{/i}"
        show st_ceo portrait at retrato_remoto
        st_ceo "(mensagem) Ignora, era pra minha mãe"
        $ papo_guardar("st_ceo", "lig_vinicius_s7")
        $ ligacao_explicar("vinicius_s7")
        jump ligacao_vinicius_s7_fim

    show st_ceo portrait at retrato_remoto
    with dissolve
    st_ceo "(telefone) Oi, mãe, sou eu. Escuta, na quinta não precisa levar nada, tá? Vai ter comida lá." id lig_vinicius_01
    menu (tipo="conversa"):
        "Ele nem respirou para você falar."
        "\"[NOME_ST_CEO], você ligou errado.\"":
            # Quem avisa logo só ouviu a parte da comida: a filmagem fica de fora na despedida.
            $ ligacoes["vinicius_s7"] = "avisou"
            st_ceo "(telefone) Errado como, mãe? Pera aí, deixa eu ver pra quem eu... Ai, meu Deus. Eu te chamei de mãe, né?" id lig_vinicius_02
        "Deixar ele falar":
            st_ceo "(telefone) Não é piquenique, mãe, é uma apresentação. Eu guardei lugar na frente pra você, no corredor." id lig_vinicius_03
            st_ceo "(telefone) E se for filmar, vira o celular de lado. De lado, mãe. Na formatura eu fiquei parecendo uma porta." id lig_vinicius_04
            st_ceo "(telefone) Mãe? Você tá quieta. Você nunca fica quieta." id lig_vinicius_05
            menu (tipo="conversa"):
                "Agora ele parou."
                "\"Não é a sua mãe.\"":
                    st_ceo "(telefone) Ai, não. Quanto você ouviu?" id lig_vinicius_06
                "\"De lado. Anotado.\"":
                    st_ceo "(telefone) Ai, não. Você ouviu tudo, né?" id lig_vinicius_07
            menu (tipo="conversa"):
                "Ele espera a resposta com medo."
                "\"Desde a comida.\"":
                    st_ceo "(telefone) Tudo, então. Ela vai levar do mesmo jeito, eu só falo pra depois poder dizer que falei." id lig_vinicius_08
                "\"Quase nada.\"":
                    st_ceo "(telefone) Mentira, mas obrigado." id lig_vinicius_09
                "\"Ela vai gostar do lugar na frente.\"":
                    st_ceo "(telefone) Vai. Na formatura ela pegou dois ônibus e chegou antes de mim." id lig_vinicius_10
    if "vinicius_s7" in ligacoes_mudaram:
        st_ceo "(telefone) Peraí, que eu vou conferir o nome dessa vez. Agora sim, é ela! Bom dia, viu? Desculpa te ligar tão cedo!" id lig_vinicius_12
    else:
        st_ceo "(telefone) Peraí, que eu vou conferir o nome dessa vez. Agora sim, é ela! Boa noite, viu? Desculpa te ligar no domingo!" id lig_vinicius_11
    $ ligacao_desligar()

label ligacao_vinicius_s7_fim:
    hide st_ceo
    scene black
    with dissolve
    return


# ---------------- Saúde ----------------

# Entra em scene_15, com o notebook já fechado, depois da festa.
label ligacao_heitor_s4:
    if not ligacao_falta("heitor_s4"):
        return
    $ time_at_least(21, 40)
    call ligacao_toca("heitor_s4") from _lig_heitor_toca
    if not _return:
        return
    show developer_project portrait at retrato_remoto
    with dissolve
    developer_project "(telefone) Ficou um guarda-chuva aqui. Preto, cabo torto. É seu?" id lig_heitor_01
    menu (tipo="conversa"):
        "Ele espera."
        "\"Não é meu.\"":
            developer_project "(telefone) Certo. Vou ligar para o próximo." id lig_heitor_02
        "\"Boa noite, [NOME_DEVELOPER_PROJECT].\"":
            developer_project "(telefone) Boa noite. É seu?" id lig_heitor_03
            "{i}Você diz que não.{/i}"
            developer_project "(telefone) Certo." id lig_heitor_04
        "\"Você tá ligando pra todo mundo?\"":
            developer_project "(telefone) Em ordem alfabética. Já foram três." id lig_heitor_05
    $ ligacao_desligar()
    "{i}Ele desliga. A ligação durou catorze segundos.{/i}"
    hide developer_project
    return

label ligacao_cesar_s6:
    if not ligacao_falta("cesar_s6"):
        return
    $ renpy.dynamic(**ligacao_quando("cesar_s6"))
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    if "cesar_s6" in ligacoes_mudaram:
        $ cena_dia("segunda")
        "{i}Segunda à noite. O nome do [NOME_DEVELOPER_TEST] aparece na tela, com foto e tudo.{/i}"
    else:
        $ cena_dia("domingo")
        "{i}Domingo à noite. O nome do [NOME_DEVELOPER_TEST] aparece na tela, com foto e tudo.{/i}"
    call ligacao_toca("cesar_s6") from _lig_cesar_toca
    if not _return:
        call mensagem_recebida_entrada("developer_test") from _lig_cesar_nao
        show developer_test portrait at retrato_remoto
        developer_test "(mensagem) Era trote"
        $ papo_guardar("developer_test", "lig_cesar_s6")
        developer_test "(mensagem) Um trote de trabalho"
        $ papo_guardar("developer_test", "lig_cesar_s6:2")
        $ ligacao_explicar("cesar_s6")
        jump ligacao_cesar_s6_fim

    show developer_test portrait at retrato_remoto
    with dissolve
    developer_test "(telefone) Boa noite. Eu sou um paciente. Tenho sessenta anos." id lig_cesar_01
    menu (tipo="conversa"):
        "Ele fez uma voz grossa. Mais ou menos."
        "\"[NOME_DEVELOPER_TEST], tá aparecendo o seu nome.\"":
            developer_test "(telefone) Não tá. ... Tá? Droga. Tá, finge que não tá, que eu preciso ensaiar." id lig_cesar_02
        "\"Pois não. Desde quando o senhor fuma?\"":
            developer_test "(telefone) Ótima pergunta. Desde... os quinze! Quinze. Anota isso." id lig_cesar_03
        "\"Sessenta anos e já tá ligando a essa hora?\"":
            developer_test "(telefone) O paciente não é bravo, tá? É só confuso. Me pergunta desde quando eu fumo." id lig_cesar_04
    menu (tipo="conversa"):
        "Ele está esperando a próxima pergunta."
        "\"E quantos por dia?\"":
            developer_test "(telefone) Vinte. Não, dez. E se ele falar vinte e depois mudar pra dez? Ah, essa eu vou usar." id lig_cesar_05
        "\"E o senhor já tentou parar?\"":
            developer_test "(telefone) Três vezes. Duas foram na segunda-feira. Olha, tô ficando bom nisso." id lig_cesar_06
    developer_test "(telefone) Valeu, viu? E não conta pro [NOME_DEVELOPER_CODING] que eu tô ensaiando." id lig_cesar_07
    $ ligacao_desligar()

label ligacao_cesar_s6_fim:
    hide developer_test
    scene black
    with dissolve
    return

# No meio do encontro com Joice (encontros_semana7.rpy): é ela quem se apresenta.
label ligacao_sonia_s7:
    $ time_at_least(19, 20)
    # Mais tarde do que isso, Recentes mostra a hora em que vocês ligaram.
    $ ligacao_mudar("sonia_s7", *ligacao_data("sonia_s7")[:2], hora=(game_hour, game_minute))
    call ligacao_ligar("sonia_s7", "devolvida") from _lig_sonia_liga
    saude_npc_recepcao "(no viva-voz) Ambulatório, boa noite. Nome completo, por favor." id lig_sonia_01
    joice "[NOME_SAUDE_NPC_RECEPCAO]? É a [NOME_JOICE], do arroz." id lig_sonia_joice_01
    saude_npc_recepcao "(no viva-voz) Ih, atendi no automático. O que foi que aconteceu com o arroz?" id lig_sonia_02
    joice "A colher tá em pé." id lig_sonia_joice_02
    menu (tipo="conversa"):
        "As duas esperam você falar alguma coisa."
        "\"Em pé sozinha, [NOME_SAUDE_NPC_RECEPCAO].\"":
            saude_npc_recepcao "(no viva-voz) Sozinha? Faz assim: desliga o fogo e não encosta mais." id lig_sonia_03
        "\"Dá pra salvar?\"":
            saude_npc_recepcao "(no viva-voz) Se a colher cair, dá. Desliga esse fogo." id lig_sonia_04
    saude_npc_recepcao "(no viva-voz) Eu tô saindo do balcão agora. Passo aí." id lig_sonia_05
    $ ligacao_desligar()
    return


# ---------------- Corporativo ----------------

# Entra em co_14, antes dos contatos. Ele não sabe que ligou: Recentes, o Histórico e o livro não guardam
# nada do que foi ouvido. A legenda e o voltar funcionam como nas outras.
label ligacao_jorge_s4:
    if not ligacao_falta("jorge_s4"):
        return
    $ time_at_least(21, 5)
    "{i}Você ainda está escolhendo pra quem mandar mensagem quando o celular toca.{/i}"
    call ligacao_toca("jorge_s4") from _lig_jorge_toca
    if not _return:
        return
    $ renpy.dynamic(_history=False)
    "{i}Ninguém diz alô. Tem um zumbido de ar-condicionado e uma cadeira de rodinha indo e voltando.{/i}"
    co_legado "(telefone, de longe) Contei para eles, Neide. Março." id lig_jorge_01
    menu (tipo="conversa"):
        "Ele não sabe que ligou."
        "Desligar":
            $ ligacoes["jorge_s4"] = "desligou"
            $ ligacao_desligar()
            "{i}Você desliga devagar, como se fizesse barulho.{/i}"
            return
        "\"[NOME_CO_LEGADO]?\"":
            jump ligacao_jorge_s4_chamou
        "Continuar ouvindo":
            $ ligacoes["jorge_s4"] = "ouviu"
            co_legado "(telefone, de longe) Ficou todo mundo quieto. Depois teve bolo." id lig_jorge_02
            co_legado "(telefone, de longe) A senhora fica com quem, hein? O [NOME_CO_DEV] tem mão boa. Aperta tudo, mas tem mão boa." id lig_jorge_03
            "{i}Um bipe. Depois outro.{/i}"
            co_legado "(telefone, de longe) Não apita para mim, que eu ainda não fui." id lig_jorge_04
            menu (tipo="conversa"):
                "A cadeira parou."
                "Desligar":
                    $ ligacao_desligar()
                    return
                "\"[NOME_CO_LEGADO]?\"":
                    jump ligacao_jorge_s4_chamou

label ligacao_jorge_s4_chamou:
    $ ligacoes["jorge_s4"] = "chamou"
    show screen ligacao_faixa("jorge_s4")
    "{i}Barulho de pano. A voz fica perto de repente.{/i}"
    show co_legado portrait at retrato_remoto
    co_legado "(telefone) Quem está aí? ... É você. Eu não liguei, o telefone estava no bolso." id lig_jorge_05
    co_legado "(telefone) Bom, já que a gente tá aqui, boa noite. A Neide também tá mandando um boa-noite." id lig_jorge_06
    $ ligacao_desligar()
    hide co_legado
    with dissolve
    return

# Na segunda da semana 5 (co_15), com ele ainda na sala.
label ligacao_jorge_segunda:
    if ligacoes.get("jorge_s4") == "perdida":
        $ ligacao_explicar("jorge_s4")
        co_legado "O telefone diz que eu te liguei na sexta. Eu não liguei. Então foi a Neide."
    elif ligacoes.get("jorge_s4") == "desligou":
        co_legado "O telefone diz que eu te liguei na sexta, por um minuto. Desculpe o minuto."
    elif ligacoes.get("jorge_s4") in ("ouviu", "chamou"):
        co_legado "Meu telefone diz que eu falei com você na sexta à noite. Engraçado. Eu lembro de ter puxado a cadeira pra conversar com a Neide."
        menu (tipo="conversa"):
            "Ele olha para a tela do celular, desconfiado."
            "\"Foi a Neide que ligou.\"":
                co_legado "Ela faz isso."
            "\"Ouvi um pedaço. Não contei para ninguém.\"":
                if ligacoes["jorge_s4"] == "ouviu":
                    co_legado "Então não conte ao [NOME_CO_DEV] que ele tem mão boa. Estraga."
                else:
                    co_legado "Obrigado. A Neide também é discreta."
    return

# Entra em co_17, depois da reunião do CAB. O jogo não mostra o elevador por dentro: é o saguão.
label ligacao_edson_s7:
    if not ligacao_falta("edson_s7"):
        return
    $ time_at_least(11, 50)
    scene expression bg_cobrir("images/bg/transicao_elevador.png") as bg
    show co_qualidade neutral at corp_pos(620, 0.58)
    show co_dev neutral at corp_pos(1300, 0.58)
    with dissolve
    "{i}Dez para o meio-dia. Vocês três descem para almoçar. No saguão ninguém fala, todo mundo olha para o próprio crachá.{/i}"
    call ligacao_toca("edson_s7") from _lig_edson_toca
    if not _return:
        co_dev "Era o [NOME_CO_SOLICITANTE]? Ele vai ligar para a central em três, dois..." id lig_edson_kaua_01
        co_qualidade "A Neusa já sabe o que dizer. Vamos almoçar." id lig_edson_ingrid_01
        return
    co_solicitante "(telefone) Fala! Tá me ouvindo? Eu tô na estrada! Passou? A mudança do Compasso, passou?" id lig_edson_01
    "{i}Você afasta o telefone da orelha. A recepcionista levanta a cabeça.{/i}"
    menu (tipo="conversa"):
        "O saguão inteiro está esperando a resposta."
        "\"Passou.\"":
            co_solicitante "(telefone) O quê? Cortou! Passou ou não passou?" id lig_edson_02
            co_qualidade "Passou, [NOME_CO_SOLICITANTE]." id lig_edson_ingrid_02
            co_solicitante "(telefone) Quem falou?" id lig_edson_03
        "\"O aviso sai às duas.\"":
            co_solicitante "(telefone) Às duas eu tô sem sinal! Fala agora, que eu não conto pra ninguém!" id lig_edson_04
            co_qualidade "Passou, [NOME_CO_SOLICITANTE]. E você acabou de contar para o prédio." id lig_edson_ingrid_03
        "\"Te ligo já.\"":
            $ ligacao_desligar()
            "{i}Você desliga. O saguão volta a olhar para os crachás.{/i}"
            jump ligacao_edson_s7_volta
    $ ligacao_desligar()
    co_dev "Isso tava no viva-voz?" id lig_edson_kaua_02
    co_qualidade "Não." id lig_edson_ingrid_04
    return

label ligacao_edson_s7_volta:
    $ cidade_mostrar("fachada", "torre_vertice")
    with dissolve
    "{i}Na calçada, você liga de volta.{/i}"
    $ advance_minutes(4)
    call ligacao_ligar("edson_s7", "devolvida") from _lig_edson_volta
    co_solicitante "(telefone) Agora sim, parei o carro. E aí, passou?" id lig_edson_05
    menu (tipo="conversa"):
        "Dá para ouvir o pisca-alerta."
        "\"Passou. O aviso sai às duas.\"":
            co_solicitante "(telefone) Aí sim! Então às duas eu finjo que não sabia. Valeu, viu?" id lig_edson_06
        "\"Passou. Sem nenhuma pergunta.\"" if co_ok_cab:
            co_solicitante "(telefone) Nenhuma? Eu fazia umas três. Mas tá bom, valeu!" id lig_edson_07
        "\"Passou. Fizeram duas perguntas.\"" if not co_ok_cab:
            co_solicitante "(telefone) Só duas? Eu fazia umas três. Mas tá bom, valeu!" id lig_edson_08
    $ ligacao_desligar()
    return

# Quinta da semana 8, véspera da implantação: im_ponto_parada chama antes do cartão de sexta.
label ligacao_ingrid_s8:
    if not ligacao_falta("ingrid_s8"):
        return
    $ renpy.dynamic(**ligacao_quando("ingrid_s8"))
    $ cena_dia("quinta")
    $ cam25_corta()
    scene bg quarto_noite
    with dissolve
    "{i}Quinta, dez e quarenta da noite. Amanhã é a noite da implantação.{/i}"
    call ligacao_toca("ingrid_s8") from _lig_ingrid_toca
    if not _return:
        "{i}O telefone para. Não chega mensagem nenhuma.{/i}"
        jump ligacao_ingrid_s8_fim
    show co_qualidade portrait at retrato_remoto
    co_qualidade "(telefone) Você atendeu." id lig_ingrid_01
    menu (tipo="conversa"):
        "Ela parece decepcionada."
        "\"Aconteceu alguma coisa?\"":
            co_qualidade "(telefone) Aconteceu. São vinte para as onze e você está com o telefone na mão." id lig_ingrid_02
        "\"Você também tá acordada.\"":
            co_qualidade "(telefone) Eu estou trabalhando. Falta só você na lista, depois eu durmo." id lig_ingrid_03
        "\"Eu tava quase dormindo.\"":
            co_qualidade "(telefone) Quase não entra no checklist." id lig_ingrid_04
    co_qualidade "(telefone) Faz o seguinte. Deixa o telefone lá na cozinha e vai dormir. Boa noite." id lig_ingrid_05
    $ ligacao_desligar()

label ligacao_ingrid_s8_fim:
    hide co_qualidade
    scene black
    with dissolve
    return
