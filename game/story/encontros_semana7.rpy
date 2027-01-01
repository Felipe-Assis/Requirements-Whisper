# encontros_semana7.rpy
# -------------------------------
# SEMANA 7: um encontro opcional por rota, depois do expediente
# -------------------------------
# Saúde: a receita de Sônia, testada por Joice. Startup: o texto da loja, com Vinícius.
# Corporativo: o campo errado, com Kauã. Quem conversa com os dois últimos é o jogador, que
# não tem fala própria: o que ele diz aparece na narração.
# Nada daqui muda amizade, registros, aprendizagem ou final: a escolha só fica em
# encontros_semana7. Cada cena entra por uma linha de call no fim da semana 7 da rota.
# O almoço da semana 5, em que Sônia escreve a receita, também fica aqui.

default encontros_semana7 = {}

init python:
    def encontro_feito(rota):
        # getattr: save de antes destes encontros.
        return rota in getattr(store, "encontros_semana7", {})

    def encontro_comecar(*presentes):
        """Quem está na conversa não recebe mensagem. Devolve a disponibilidade de antes.

        Não usa set_available: ele também renovaria a amizade ganha por conversa no celular."""
        antes = {c: getattr(store, "disponivel_" + c) for c in presentes}
        for c in antes:
            setattr(store, "disponivel_" + c, False)
        return antes

    def encontro_devolver(antes, musica):
        for c, valor in (antes or {}).items():
            setattr(store, "disponivel_" + c, valor)
        if musica:
            renpy.music.play(musica, fadeout=1.0, fadein=1.0)
        else:
            renpy.music.stop(fadeout=1.0)


# -------------------------------
# SAÚDE, SEMANA 5: o almoço em que Sônia escreve a receita
# -------------------------------
# No caminho de toda partida. O papel sai sem o tipo de arroz, o caldo quente e a medida da concha:
# ela faz isso de memória, e só a semana 7 mostra a falta. A mão que alcança a segunda panela é a pista.
label almoco_sonia:
    $ renpy.dynamic("enc_antes", "enc_musica")
    $ enc_antes, enc_musica = encontro_comecar("saude_npc_recepcao"), renpy.music.get_playing()
    play music music_coffee_break_friendly fadein 1.0
    $ cam25_sai(0)
    $ set_time(12, 55)
    scene bg refeitorio_tarde_perto
    $ cenario_servico_mostrar()
    show saude_npc_recepcao neutral at refeitorio_meio
    with fade
    "{i}Na hora do almoço, [NOME_DEVELOPER_REQUIREMENTS] chama você para comer com uma convidada: [NOME_SAUDE_NPC_RECEPCAO], da recepção do ambulatório. Ela veio trazer fichas de cadastro em branco para a equipe.{/i}"
    saude_npc_recepcao "Oi! Vamos pegar logo aquela mesa? Hoje eu quero almoçar sentada."
    $ cam25_sai(0)
    scene bg refeitorio_almoco_sonia
    show saude_npc_recepcao neutral at sa_lugar(right_zoom)
    with corte_com_gente
    "{i}[NOME_DEVELOPER_REQUIREMENTS] mal pousa a bandeja e sai para atender uma ligação. Ficam você, [NOME_SAUDE_NPC_RECEPCAO] e o arroz.{/i}"
    show saude_npc_recepcao thinking
    saude_npc_recepcao "Esse arroz tá bom, mas é só arroz. No domingo eu faço risoto lá em casa, e ninguém deixa nem um grão na panela."
    "{i}Você pergunta se é difícil de fazer.{/i}"
    show saude_npc_recepcao positive
    $ cam25_foco(0.68, 0.32, 1.10, t=2.4)
    saude_npc_recepcao "Difícil nada! Eu escrevo pra você, quer ver?"
    "{i}Ela tira do bolso um papel de rascunho do ambulatório e escreve em letra de forma, dizendo cada linha em voz alta.{/i}"
    show saude_npc_recepcao neutral
    saude_npc_recepcao "Refogue a cebola. Ponha o arroz. Caldo aos poucos. No fim, queijo."
    "{i}Enquanto fala, a mão livre mexe uma panela que não está ali e alcança outra, ao lado. No papel, entra só ‘Caldo aos poucos’.{/i}"
    show screen receita_sonia
    "{i}[NOME_SAUDE_NPC_RECEPCAO] vira o papel para você ler.{/i}"
    show saude_npc_recepcao positive
    saude_npc_recepcao "Pronto. Tá tudo aí."
    # O papel sai antes das respostas para não ficar por cima delas.
    hide screen receita_sonia
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "O que você responde?"
        "Avisar que você quase não cozinha":
            saude_npc_recepcao "Então é a receita certa pra começar. Eu faço isso de olho fechado."
        "Dizer que o papel vai direto para a porta da geladeira":
            saude_npc_recepcao "É o melhor lugar. Lá em casa, papel que não tá na geladeira some."
    show saude_npc_recepcao neutral
    "{i}Ela pega o papel de volta e anota o telefone no verso: ‘Se der errado, me chama.’{/i}"
    saude_npc_recepcao "Mas não vai dar errado, não. Agora come, que o seu tá esfriando."
    "{i}Você guarda a receita para prender na geladeira da república à noite.{/i}"
    hide saude_npc_recepcao
    with dissolve
    $ advance_minutes(35)
    call encontro_terminar from _almoco_sonia_fim
    return


# -------------------------------
# SAÚDE: a receita de Sônia, testada por quem nunca tinha feito
# -------------------------------
label encontro_sonia:
    if not joice_conhecida:
        return
    call mensagem_recebida_entrada("joice") from _encontro_sonia_msg
    show joice portrait at retrato_remoto
    joice "(mensagem) meu fogão quebrou. Posso cozinhar hoje aí na sua república? Levo os ingredientes e deixo um prato pra vc"
    $ papo_guardar("joice", "chega:joice_risoto")
    joice "(mensagem) quero fazer o risoto da receita que tá na sua geladeira. Aquela que a Sônia, da recepção, escreveu pra vc"
    $ papo_guardar("joice", "joice_risoto:2")
    hide joice
    menu (tipo="conversa"):
        "Dizer que pode e ir para lá":
            $ papo_responder("joice", "joice_risoto:eu", _("pode! Tô indo pra lá"))
        "Dizer que hoje não dá":
            $ papo_responder("joice", "joice_risoto:eu", _("hoje não dá"))
            show joice portrait at retrato_remoto
            joice "(mensagem) tranquilo, vou de pão hj. Amanhã eu resolvo o fogão"
            $ papo_guardar("joice", "joice_risoto:3")
            hide joice
            return

    $ renpy.dynamic("enc_antes", "enc_musica")
    $ enc_antes, enc_musica = encontro_comecar("joice", "saude_npc_recepcao"), renpy.music.get_playing()
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    # Ela ao fundo, junto do fogão; Sônia entra por perto da câmera.
    scene bg favor_republica_cozinha_noite
    show joice colher_thinking at visita_cozinha(620, 0.52)
    with fade
    joice "Eu segui tudo e virou parede! A colher fica em pé no meio da panela. Sozinha!"
    "{i}A receita está presa na geladeira, em letra de forma, num papel de rascunho do ambulatório. No verso, Sônia deixou o telefone: ‘Se der errado, me chama.’{/i}"
    menu (tipo="conversa"):
        "O número está no verso da receita."
        "Ligar e deixar no viva-voz":
            call ligacao_sonia_s7 from _encontro_sonia_ligacao
        "Mandar uma foto da panela":
            "{i}Você manda uma foto da panela. A resposta vem logo: ‘Estou saindo do balcão. Passo aí.’{/i}"
    show saude_npc_recepcao retorno_neutral at visita_entra(1390, 1395, 0.86)
    "{i}[NOME_SAUDE_NPC_RECEPCAO] chega ainda de crachá.{/i}"
    saude_npc_recepcao "Boa noite. Cadê a panela?"
    joice "Ali. Tá escrito ‘arroz’, eu usei arroz. Tá escrito ‘caldo aos poucos’, eu pus aos poucos."
    show saude_npc_recepcao retorno_thinking
    $ cam25_foco(0.66, 0.30, 1.12, t=2.2)
    saude_npc_recepcao "Ué, lá em casa dá certo toda vez!"
    "{i}Você já ouviu essa frase no escritório. Lá, era ‘na minha máquina funciona’.{/i}"
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "Como descobrir o que deu errado?"
        "[NOME_JOICE] segue a receita de novo, em voz alta, e [NOME_SAUDE_NPC_RECEPCAO] só observa, sem ajudar":
            $ encontros_semana7["saude"] = "observar"
            saude_npc_recepcao "Faz assim: você lê, e eu não falo nada."
            joice "Se eu puser fogo, você pode falar."
        "[NOME_SAUDE_NPC_RECEPCAO] cozinha desta vez":
            $ encontros_semana7["saude"] = "ela_faz"
            "{i}Ela cozinha. Fica ótimo. A receita, na geladeira, continua exatamente igual.{/i}"
            show joice casa_thinking
            joice "Maravilhoso! E amanhã, quando você não estiver aqui, eu faço o quê? Ligo pro arroz?"
            saude_npc_recepcao "É. O jantar eu resolvi, mas o papel continua errado."
            "{i}Ainda sobra arroz. Agora é [NOME_JOICE] quem cozinha, lendo em voz alta, e [NOME_SAUDE_NPC_RECEPCAO] assiste calada.{/i}"
        "Pôr mais caldo e mais queijo até melhorar":
            $ encontros_semana7["saude"] = "remendo"
            "{i}Com mais caldo, vira sopa. Com mais queijo, vira sopa com queijo. Ninguém sabe mais o que estava errado no começo.{/i}"
            saude_npc_recepcao "A gente mudou tudo de uma vez. Agora não dá pra saber qual era o problema."
            "{i}Vocês recomeçam com uma panela limpa. [NOME_JOICE] lê e faz; [NOME_SAUDE_NPC_RECEPCAO] assiste calada.{/i}"
    # O teste: Sônia perto e fora de foco, Joice em foco lá no fogão.
    show joice colher_thinking
    show saude_npc_recepcao retorno_neutral at visita_desfocado(1390, 0.86)
    $ cam25_foco(0.36, 0.36, 1.14, t=2.4, desfoque=0.0)
    joice "‘Refogue a cebola.’ Certo. ‘Ponha o arroz.’ Esse aqui, do pote."
    show saude_npc_recepcao retorno_thinking at visita_nitido(1390, 0.86)
    $ cam25_foco(0.62, 0.30, 1.12, t=1.6)
    "{i}[NOME_SAUDE_NPC_RECEPCAO] abre a boca, lembra do combinado e fecha.{/i}"
    joice "Ela quase falou! Isso conta como falar."
    saude_npc_recepcao "Esse é o do feijão! Pra risoto é o arbóreo. Lá em casa eu já separo antes, nem pensei em escrever."
    show saude_npc_recepcao retorno_neutral at visita_desfocado(1390, 0.86)
    $ cam25_foco(0.36, 0.36, 1.14, t=1.6, desfoque=0.0)
    joice "‘Caldo aos poucos.’ Direto da geladeira."
    show saude_npc_recepcao retorno_thinking at visita_nitido(1390, 0.86)
    $ cam25_sai(1.6)
    saude_npc_recepcao "Ah, mas é quente! Eu deixo o caldo numa panelinha do lado, em fogo baixo. Faço isso de memória, nem botei no papel."
    $ cg_mostrar("encontro_sonia")
    joice "E quanto é ‘aos poucos’?"
    saude_npc_recepcao "Uma concha. Espera secar e põe outra."
    joice "Concha de quem? A daqui parece um balde."
    "{i}Você anota ao lado da receita: arroz, temperatura do caldo e medida da concha. Três coisas que [NOME_SAUDE_NPC_RECEPCAO] fazia de memória e o papel não dizia.{/i}"
    $ cg_retirar()

    # À mesa, com os pratos servidos.
    $ advance_minutes(60)
    $ cam25_sai(0)
    scene bg cozinha_risoto_noite
    show joice casa_thinking at planos_pessoa(640, 1235, 0.78)
    show saude_npc_recepcao retorno_positive at planos_pessoa(1290, 1235, 0.78)
    with corte_com_gente
    saude_npc_recepcao "Agora sim! A colher caiu."
    show joice casa_positive
    joice "Hum... Tá. Agora eu entendi por que você quis passar isso adiante."
    show saude_npc_recepcao retorno_neutral
    $ cam25_foco(0.64, 0.30, 1.16, t=2.6)
    saude_npc_recepcao "Eu aprendi olhando minha mãe. Eu perguntava quanto, e ela dizia: até ficar bom."
    show joice casa_neutral
    joice "E ela chegou a escrever?"
    saude_npc_recepcao "Nunca. Aí eu escrevi do jeito que ela falava, pra quem já sabe fazer."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "O que entra na primeira linha da receita nova?"
        "‘Antes de começar, confira se você tem’, com o arroz, o caldo quente e a medida":
            saude_npc_recepcao "Isso. É que nem documento, melhor saber antes de entrar na fila."
        "‘Testada por alguém que nunca tinha feito’, com o nome de [NOME_JOICE]":
            show joice casa_positive
            joice "Meu nome numa receita! Minha avó vai pedir pra ver a panela antes de acreditar."
            saude_npc_recepcao "E embaixo bota o que precisa ter em mãos, que nome não esquenta caldo."
    show saude_npc_recepcao retorno_positive
    saude_npc_recepcao "Me dá uma cópia? A minha também tá sem essa parte."
    show joice casa_positive
    joice "Dou. Mas você leva o papel com a mancha. O limpo fica na geladeira."
    call encontro_terminar from _encontro_sonia_fim
    return


# -------------------------------
# STARTUP: oitenta letras, com Vinícius
# -------------------------------
# Ele chamou pessoalmente, porque o celular já tinha três conversas na semana.
default st_loja_ao_vivo = False

label encontro_vinicius:
    $ time_at_least(18, 50)
    if not recados_cabe("loja"):
        $ st_loja_ao_vivo = True
        if game_hour >= 20:
            "{i}Você ainda está na escada do casarão, de mochila nas costas, quando [NOME_ST_CEO] chama lá de cima.{/i}"
        else:
            "{i}Você já está com a mochila nas costas quando [NOME_ST_CEO] aparece do lado da mesa.{/i}"
        show st_ceo neutral at st_lugar("perto")
        with dissolve
        st_ceo "Ainda bem que eu te peguei! Dá um pulo aqui no fundo? Tô brigando pra fazer o texto caber em 80 caracteres."
        menu (tipo="conversa"):
            "Voltar e ver a briga de perto":
                "{i}Ele volta pro fundo do coworking, já ensaiando em voz alta. Você larga a mochila e vai atrás.{/i}"
                hide st_ceo
                jump encontro_vinicius_briga
            "Dizer que hoje não dá":
                st_ceo "Tranquilo! Amanhã eu tento cortar mais umas letras desse texto. Descansa."
                hide st_ceo
                with dissolve
                return
    # Num dos caminhos a cena já disse que você foi embora: o recado chega na escada.
    if game_hour >= 20:
        "{i}Você ainda está na escada do casarão, de mochila nas costas, quando o celular vibra outra vez.{/i}"
    call mensagem_recebida_entrada("st_ceo") from _encontro_vinicius_msg
    show st_ceo portrait at retrato_remoto
    st_ceo "(mensagem) Tá por perto? Dá um pulo no coworking? Tô aqui brigando pra fazer o texto caber em 80 caracteres"
    $ papo_guardar("st_ceo", "chega:st_s7_loja")
    hide st_ceo
    menu (tipo="conversa"):
        "Voltar e ver a briga de perto":
            $ papo_responder("st_ceo", "st_s7_loja:eu", _("Tô voltando. Quero ver essa briga"))
        "Dizer que hoje não dá":
            show st_ceo portrait at retrato_remoto
            $ papo_responder("st_ceo", "st_s7_loja:eu", _("Hoje não dá, já tô indo pra casa"))
            st_ceo "(mensagem) Tranquilo! Amanhã eu tento cortar mais umas letras desse texto. Descansa"
            $ papo_guardar("st_ceo", "st_s7_loja:2")
            hide st_ceo
            return

label encontro_vinicius_briga:
    $ renpy.dynamic("enc_antes", "enc_musica")
    $ enc_antes, enc_musica = encontro_comecar("st_ceo"), renpy.music.get_playing()
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    # Ele fala sozinho lá no fundo; a câmera só chega perto quando ele percebe você.
    $ time_at_least(19, 10)
    scene bg startup_coworking_noite
    show st_ceo thinking at st_lugar("longe")
    with fade
    "{i}O coworking está quase vazio. No fundo, Vinícius fala com a parede de vidro. A parede não parece convencida.{/i}"
    show screen loja_frase("xampu")
    st_ceo "Plataforma inteligente de saúde financeira para potencializar a jornada do universitário!"
    "{i}Da porta, você pergunta se isso é um xampu.{/i}"
    show st_ceo neutral at st_lugar("longe")
    $ cam25_foco(0.34, 0.40, 1.20, t=2.2)
    if st_loja_ao_vivo:
        # Ele acabou de chamar você: não cumprimenta de novo.
        st_ceo "É... não. É o texto da loja. Oitenta caracteres pra convencer alguém a instalar. E agora eu só consigo ler xampu!"
    else:
        st_ceo "Oi! É... não. É o texto da loja. Oitenta caracteres pra convencer alguém a instalar. E agora eu só consigo ler xampu!"
    "{i}Você trabalha no GranaGo há sete semanas. Só por esse texto, não saberia dizer o que ele faz.{/i}"
    st_ceo "Se você, que conhece o app, não entendeu, imagina quem nunca viu! Senta aí. Quer água? Só tem água."
    $ cam25_sai(0)
    scene bg startup_mesa_visita_noite
    show st_ceo mesa at st_lugar("sentada")
    with corte_com_gente
    st_ceo "E ainda passou do limite. São oitenta e nove caracteres pra não dizer nada."
    hide screen loja_frase
    "{i}Você olha a etiqueta da mochila. Ninguém escreveu ali ‘peça que potencializa a sua jornada’. Está escrito ‘algodão’.{/i}"
    menu (tipo="conversa"):
        "Que frase vocês tentam?"
        "Dizer o que a pessoa faz: ‘Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.’":
            $ encontros_semana7["startup"] = "acao"
            show screen loja_frase("acao")
            st_ceo "Agora tem verbo. Dá pra imaginar o dedo na tela. E é tudo verdade, eu vi funcionar hoje."
        "Prometer o resultado: ‘Nunca mais termine o mês no vermelho.’":
            $ encontros_semana7["startup"] = "promessa"
            show screen loja_frase("promessa")
            st_ceo "Uau! Essa vende."
            "{i}Você pergunta o que acontece se a pessoa instalar e, mesmo assim, terminar o mês no vermelho. O aluguel não leu o texto.{/i}"
            st_ceo "Aí é uma estrela. E a pessoa tem razão, a gente soma gasto, não cria dinheiro."
            show screen loja_frase("acao")
            "{i}Vocês procuram uma frase que o app consiga cumprir: Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.{/i}"
        "Listar tudo: ‘Gastos, categorias, metas, gráficos, avisos, modo offline e mais.’":
            $ encontros_semana7["startup"] = "lista"
            show screen loja_frase("lista")
            "{i}Você lê sete coisas e não consegue dizer para que serve nenhuma delas.{/i}"
            st_ceo "E ‘metas’ nem entra na 1.0. Eu acabei de anunciar uma coisa que não existe. Em voz alta. De novo!"
            show screen loja_frase("acao")
            "{i}Vocês ficam com o que alguém faz no primeiro minuto: Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.{/i}"
    "{i}O contador para em 67 caracteres. Cabe.{/i}"
    hide screen loja_frase
    $ cam25_foco(0.50, 0.28, 1.14, t=2.6)
    st_ceo "Sabe o que é engraçado? Eu falo difícil quando tô com medo de acharem pequeno."
    "{i}Você pergunta se é pequeno.{/i}"
    st_ceo "É um total que tá certo. Pra quem conta moeda, isso é enorme."
    "{i}Você diz que essa era a frase. Dita assim, sem enfeite, ela explica mais do que o texto inteiro.{/i}"
    st_ceo "Falei sem pensar. Acho que eu tenho que fazer sempre assim, falar antes de dar medo."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "Pedir que ele diga de novo, para gravar":
            st_ceo "‘Um total que tá certo.’ Na loja vão perguntar ‘total de quê?’, mas gostei. Me manda a gravação depois?"
        "Perguntar quem mais podia ler antes de publicar":
            st_ceo "Minha mãe. Se ela perguntar ‘e pra que serve?’, eu reescrevo. Ela não tem dó, é a melhor revisora que existe."
    st_ceo "A Tainá ainda lê antes de ir pra loja, eu não publico mais texto sozinho. Aprendi. Na segunda vez, mas aprendi."
    st_ceo "Agora vamos comer! O pastel da esquina se explica numa palavra só e tem fila. Que inveja daquele texto!"
    $ advance_minutes(30)
    call encontro_terminar from _encontro_vinicius_fim
    return


# -------------------------------
# CORPORATIVO: o campo errado, com Kauã
# -------------------------------
label encontro_kaua:
    $ time_at_least(18, 50)
    call mensagem_recebida_entrada("co_dev") from _encontro_kaua_msg
    show co_dev portrait at retrato_remoto
    co_dev "(mensagem) vc já foi embora? Tô no café do térreo com o pato. Ele concorda com tudo que eu digo, preciso de outra opinião kkk"
    $ papo_guardar("co_dev", "chega:co_s7_pato")
    hide co_dev
    menu (tipo="conversa"):
        "Descer para o café":
            $ papo_responder("co_dev", "co_s7_pato:eu", _("tô descendo"))
        "Mandar um abraço para o pato e ir para casa":
            show co_dev portrait at retrato_remoto
            $ papo_responder("co_dev", "co_s7_pato:eu", _("já tô indo pra casa. Abraço pro pato"))
            co_dev "(mensagem) o pato agradece! Vai descansar"
            $ papo_guardar("co_dev", "co_s7_pato:2")
            hide co_dev
            return

    $ renpy.dynamic("enc_antes", "enc_musica")
    $ enc_antes, enc_musica = encontro_comecar("co_dev"), renpy.music.get_playing()
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    $ time_at_least(19, 10)
    scene bg cafe_torre_terreo_noite
    with fade
    pause (1.0 if im_animacoes_ligadas() else 0.1)
    # A xícara da direita é a sua.
    scene bg cafe_torre_mesa_noite
    show co_dev mesa_neutral at visita_mesa_espelho(470, 120, 0.58)
    with corte_de_plano
    co_dev "Bora, senta! Eu não tô trabalhando, isso aqui é do salão da minha madrinha. É quase lazer."
    co_dev "Primeira pergunta: botão azul combina com salão? Pensa com calma. O pato já votou que sim."
    co_dev "Eu consertei a agenda dela e agora tô limpando os dados. Olha a bagunça que ela faz no campo do nome!"
    show screen salao_clientes("sujo")
    co_dev "Os nomes aqui são inventados, tá? A bagunça é que é verdadeira. ‘Lourdes ALERGIA AMÔNIA.’ ‘Téia só quinta.’ ‘Rosa mãe da Rosinha.’"
    co_dev "Campo de nome é pra nome! Vou passar um script que tira tudo depois da primeira palavra. Fica limpinho."
    show screen salao_clientes("limpo")
    "{i}Você pergunta como fica a Lourdes.{/i}"
    co_dev "Ué, fica Lourdes."
    "{i}Você lê a linha de novo. Lourdes. Sem a alergia.{/i}"
    hide screen salao_clientes
    show co_dev mesa_serious at visita_mesa_espelho(470, 120, 0.58)
    $ cam25_foco(0.30, 0.32, 1.14, t=2.4)
    "{i}[NOME_CO_DEV] tira a mão do teclado devagar, como quem percebe um degrau no escuro.{/i}"
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "O que ele faz com o que está no campo errado?"
        "Descobrir por que ela escreve ali e criar um lugar para isso, antes de mexer":
            $ encontros_semana7["corporativo"] = "perguntar"
            co_dev "Ela não tá usando errado. Tá me dizendo o que falta, há oito anos, em maiúsculas."
        "Rodar o script e avisar a madrinha para não escrever mais ali":
            $ encontros_semana7["corporativo"] = "limpar"
            show screen salao_clientes("limpo")
            "{i}Na cópia, os nomes ficam alinhados e curtos. Ele procura quem não pode usar amônia. Não aparece ninguém.{/i}"
            co_dev "Ficou lindo. E perigoso. Agora ela ia ter que lembrar de cabeça, no meio de quatorze clientes."
            hide screen salao_clientes
            "{i}Ele volta a cópia. O texto fora do lugar era o jeito dela de guardar o que o sistema não perguntava.{/i}"
        "Deixar como está, porque sempre funcionou":
            $ encontros_semana7["corporativo"] = "deixar"
            co_dev "Só funcionou porque quem lê é ela. Mês passado entrou uma ajudante que leu ‘só quinta’ e achou que era sobrenome."
            "{i}O improviso depende de uma pessoa. Vale guardar a informação num lugar que qualquer uma entenda.{/i}"
    "{i}Você comenta que, quando alguém escreve fora do lugar, costuma ser ali que o sistema aperta.{/i}"
    show co_dev mesa_thinking at visita_mesa_espelho(470, 120, 0.58)
    co_dev "E eu chamando de bagunça... Era um pedido, só não veio escrito ‘pedido’."
    show screen salao_clientes("campos")
    co_dev "Então eu faço um campo de cuidado, que aparece antes do horário, e um de preferência. E no nome fica só o nome."
    hide screen salao_clientes
    "{i}Você pergunta se ele vai confirmar com ela ou adivinhar com muito carinho.{/i}"
    co_dev "Eu ia adivinhar. Com muito carinho."
    # A ligação: a câmera fecha no rosto dele, com o telefone no viva-voz.
    show co_dev mesa_serious at visita_mesa_espelho(470, 120, 0.58)
    $ cam25_foco(0.26, 0.30, 1.22, t=2.6)
    "{i}Ele liga. No viva-voz, por cima de um secador, a madrinha pergunta se é urgente, porque está com uma cliente na cadeira.{/i}"
    co_dev "Rapidinho, madrinha. Quando a senhora escreve ‘só quinta’, é porque a pessoa pediu ou porque a senhora prefere?"
    "{i}Uma pausa. Quinta é o dia em que a Téia consegue alguém para ficar com o pai dela. Ninguém tinha perguntado.{/i}"
    co_dev "E eu achando que era preferência... É o único dia que ela tem."
    $ cam25_sai(1.8)
    co_dev "Sabe por que eu quero reescrever tudo? Porque código meu, novinho, eu entendo. O dos outros eu tenho que perguntar."
    "{i}Você comenta que perguntar dá mais trabalho que digitar.{/i}"
    co_dev "Dá mesmo. Mas olha o que eu ia apagar."
    menu (tipo="conversa"):
        "Perguntar quando ele vai mostrar a tela nova para a madrinha":
            co_dev "Segunda, com o salão fechado. E eu levo um desenho no papel, porque, se eu levar pronto, ela diz que tá ótimo só pra me agradar."
        "Perguntar o que ele diria ao garoto de dezesseis anos":
            co_dev "Que ficou feio e que funcionou oito anos. Que da próxima vez ele assine e escreva o porquê. E que vá dormir."
    show co_dev mesa_neutral at visita_mesa_espelho(470, 120, 0.58)
    "{i}Antes de levantar, você responde à primeira pergunta: o botão azul não combina.{/i}"
    co_dev "Anotado. E no campo certo."
    $ advance_minutes(30)
    call encontro_terminar from _encontro_kaua_fim
    return


# Usa enc_antes e enc_musica de quem chamou. Quem chamou troca o fundo em seguida.
label encontro_terminar:
    window hide
    scene black
    with fade
    $ cam25_sai(0)
    $ encontro_devolver(enc_antes, enc_musica)
    return
