# joice_visitas.rpy
# -------------------------------
# JOICE NA SEMANA 7: um encontro opcional por rota, com Joseph, Vinícius ou Kauã
# -------------------------------
# Ela traz um problema de fora com a mesma forma do que a equipe acabou de fazer.
# Nada daqui muda amizade, registros, aprendizagem ou final: as escolhas só ficam em
# joice_visitas. Cada cena entra por uma linha de call no fim da semana 7 da rota.

default joice_visitas = {}

init python:
    def joice_visita_feita(rota):
        # getattr: save de antes destes encontros.
        return rota in getattr(store, "joice_visitas", {})

    def joice_visita_pode(rota):
        return bool(store.joice_conhecida) and not joice_visita_feita(rota)

    def joice_visita_comecar(presente):
        """Quem está na conversa não recebe mensagem. Devolve a disponibilidade de antes.

        Não usa set_available: ele também renovaria a amizade ganha por conversa no celular."""
        antes = {c: getattr(store, "disponivel_" + c) for c in ("joice", presente)}
        for c in antes:
            setattr(store, "disponivel_" + c, False)
        return antes

    def joice_visita_devolver(antes, musica):
        for c, valor in (antes or {}).items():
            setattr(store, "disponivel_" + c, valor)
        if musica:
            renpy.music.play(musica, fadeout=1.0, fadein=1.0)
        else:
            renpy.music.stop(fadeout=1.0)


# -------------------------------
# SAÚDE: a receita de Joseph, testada por quem nunca tinha feito
# -------------------------------
label joice_visita_joseph:
    if not joice_visita_pode("saude"):
        return
    call mensagem_recebida_entrada("joice") from _joice_visita_joseph_msg
    show joice portrait at retrato_remoto
    joice "(mensagem) Lembra da receita de risoto que o seu colega bravo escreveu para você? Fiz. Virou parede."
    joice "(mensagem) Estou na cozinha da república. Tem uma colher em pé no meio da panela. Sozinha. Vem ver."
    hide joice
    menu (tipo="conversa"):
        "Passar lá e chamar [NOME_DEVELOPER_CODING]":
            pass
        "Rir e deixar para outro dia":
            show joice portrait at retrato_remoto
            joice "(mensagem) Tranquilo. Vou jantar pão e chamar a parede de escultura."
            hide joice
            return

    $ renpy.dynamic("jv_antes", "jv_musica")
    $ jv_antes, jv_musica = joice_visita_comecar("developer_coding"), renpy.music.get_playing()
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    # Ela ao fundo, junto do fogão; ele entra por perto da câmera.
    scene bg favor_republica_cozinha_noite
    show joice colher_thinking at visita_cozinha(620, 0.52)
    with fade
    show developer_coding bracos_cruzados at visita_entra(1390, 1395, 0.86)
    "{i}[NOME_DEVELOPER_CODING] chega com uma sacola e a expressão de quem foi chamado por causa de um servidor.{/i}"
    developer_coding "Boa noite. Onde está o corpo?"
    joice "Na panela. Eu segui tudo. Está escrito ‘arroz’, eu usei arroz. ‘Caldo aos poucos’, eu pus aos poucos."
    $ cam25_foco(0.66, 0.30, 1.12, t=2.2)
    developer_coding "Estranho. Na minha cozinha funciona."
    "{i}Ele ouve a própria frase. Fica parado um segundo com a sacola na mão.{/i}"
    developer_coding "Eu proibi essa frase no escritório."
    show joice casa_positive
    joice "Então ela é boa."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "Como descobrir o que deu errado?"
        "[NOME_JOICE] segue a receita de novo, em voz alta, e [NOME_DEVELOPER_CODING] só observa, sem ajudar":
            $ joice_visitas["saude"] = "observar"
            developer_coding "Eu não falo nada. Nem se ela puser fogo."
            joice "Se eu puser fogo, você pode falar."
        "[NOME_DEVELOPER_CODING] cozinha desta vez":
            $ joice_visitas["saude"] = "ele_faz"
            "{i}Ele cozinha. Fica ótimo. A receita, em cima da pia, continua exatamente igual.{/i}"
            show joice casa_thinking
            joice "Maravilhoso. E amanhã, quando você não estiver aqui, eu faço o quê? Ligo para o arroz?"
            developer_coding "Eu consertei o jantar. O defeito está no papel."
            "{i}Ainda sobra arroz. Agora é ela quem cozinha, lendo em voz alta, e ele assiste calado.{/i}"
        "Pôr mais caldo e mais queijo até melhorar":
            $ joice_visitas["saude"] = "remendo"
            "{i}Com mais caldo, vira sopa. Com mais queijo, vira sopa com queijo. Ninguém sabe mais o que estava errado no começo.{/i}"
            developer_coding "Três mudanças de uma vez. Eu devolveria isso na revisão."
            "{i}Vocês recomeçam com uma panela limpa. Ela lê e faz; ele assiste calado.{/i}"
    # O teste: ele perto e fora de foco, ela em foco lá no fogão.
    show joice colher_thinking
    show developer_coding bracos_cruzados at visita_desfocado(1390, 0.86)
    $ cam25_foco(0.36, 0.36, 1.14, t=2.4, desfoque=0.0)
    joice "‘Refogue a cebola.’ Certo. ‘Ponha o arroz.’ Este aqui, do pote."
    show developer_coding bracos_cruzados at visita_nitido(1390, 0.86)
    $ cam25_foco(0.62, 0.30, 1.12, t=1.6)
    "{i}[NOME_DEVELOPER_CODING] fecha os olhos.{/i}"
    joice "Ele fechou os olhos. Isso conta como falar."
    developer_coding "Anota: arroz arbóreo. Esse é o do feijão. Eu nunca escrevi porque, lá em casa, só existe um arroz na prateleira."
    show developer_coding bracos_cruzados at visita_desfocado(1390, 0.86)
    $ cam25_foco(0.36, 0.36, 1.14, t=1.6, desfoque=0.0)
    joice "‘Caldo aos poucos.’ Direto da geladeira."
    show developer_coding bracos_cruzados at visita_nitido(1390, 0.86)
    $ cam25_sai(1.6)
    developer_coding "Anota: quente. O caldo fica numa panela ao lado, no fogo baixo. Isso também não está escrito. Para mim, era óbvio demais."
    $ cg_mostrar("joice_visita_joseph")
    joice "Quanto é ‘aos poucos’?"
    developer_coding "Uma concha. Espera secar. Outra concha."
    joice "Concha de quem? A daqui parece um balde."
    "{i}Você anota ao lado da receita: arroz, temperatura do caldo e medida da concha. Três coisas que a cozinha dele sabia e o papel não.{/i}"
    $ cg_retirar()

    # À mesa, com os pratos servidos.
    $ advance_minutes(60)
    $ cam25_sai(0)
    scene bg cozinha_risoto_noite
    show joice casa_thinking at planos_pessoa(640, 1235, 0.78)
    show developer_coding retorno_positive at planos_pessoa(1290, 1235, 0.80)
    with corte_com_gente
    developer_coding "Quarenta minutos e nenhuma parede."
    show joice casa_positive
    joice "Hum. Tá. Agora eu entendi por que você fala disso como se fosse religião."
    show developer_coding retorno_thinking
    $ cam25_foco(0.64, 0.30, 1.16, t=2.6)
    developer_coding "Minha mãe fazia sem receita. Quando eu perguntava quanto, ela dizia: até ficar bom. Levei onze anos para chegar perto."
    show joice casa_neutral
    joice "Ela escreveu alguma vez?"
    developer_coding "Não. Por isso eu escrevi. E escrevi igualzinho a ela: para quem já sabe."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "O que entra na primeira linha da receita nova?"
        "‘Antes de começar, confira se você tem’, com o arroz, o caldo quente e a medida":
            $ joice_visitas["saude_linha"] = "antes"
            developer_coding "O que precisa existir antes do primeiro passo. Eu cobro isso de todo projeto. Da minha mãe, nunca tive coragem."
        "‘Testada por alguém que nunca tinha feito’, com o nome de [NOME_JOICE]":
            $ joice_visitas["saude_linha"] = "testada"
            show joice casa_positive
            joice "Meu nome numa receita! Minha avó vai pedir para ver a panela antes de acreditar."
            developer_coding "E logo embaixo o que precisa ter em mãos. Assinatura não esquenta caldo."
    show developer_coding retorno_positive
    developer_coding "Posso levar uma cópia? A minha versão está desatualizada."
    show joice casa_positive
    joice "Pode. Mas leva o papel com a mancha. O limpo fica na geladeira."
    call joice_visita_terminar from _joice_visita_joseph_fim
    return


# -------------------------------
# STARTUP: oitenta letras, com Vinícius
# -------------------------------
label joice_visita_vinicius:
    if not joice_visita_pode("startup"):
        return
    $ time_at_least(18, 30)
    # Num dos caminhos a cena já disse que você foi embora: o recado chega na escada.
    if game_hour >= 20:
        "{i}Você ainda está na escada do casarão, de mochila nas costas, quando o celular vibra outra vez.{/i}"
    call mensagem_recebida_entrada("joice") from _joice_visita_vinicius_msg
    show joice portrait at retrato_remoto
    joice "(mensagem) Estou na sua rua com uma sacola de aviamento e fome. Posso subir ou startup tem senha?"
    hide joice
    menu (tipo="conversa"):
        "Descer para abrir a porta":
            pass
        "Dizer que hoje não dá":
            show joice portrait at retrato_remoto
            joice "(mensagem) Tranquilo. O pastel da esquina não pede senha."
            hide joice
            return

    $ renpy.dynamic("jv_antes", "jv_musica")
    $ jv_antes, jv_musica = joice_visita_comecar("st_ceo"), renpy.music.get_playing()
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    # Ela chega perto da câmera; ele fala sozinho lá no fundo.
    scene bg startup_coworking_noite
    show st_ceo thinking at st_lugar("longe")
    show joice campus_thinking at visita_entra(250, 1412, 0.82)
    with fade
    "{i}O coworking está quase vazio. No fundo, Vinícius fala com a parede de vidro. A parede não parece convencida.{/i}"
    show screen loja_frase("xampu")
    st_ceo "Plataforma inteligente de saúde financeira para potencializar a jornada do universitário!"
    joice "Isso é um xampu?"
    show st_ceo neutral at st_lugar("longe")
    $ cam25_foco(0.30, 0.40, 1.14, t=2.2)
    st_ceo "Oi! É... não. É o texto da loja. Oitenta letras. A pessoa lê isso e decide se instala. Você é a [NOME_JOICE]!"
    if "startup" in joice_projetos:
        show joice campus_laugh
        joice "Sou. Já testei esse app com o Davi. E, se eu não tivesse testado, continuaria achando que é xampu."
    else:
        joice "Sou. Nunca vi o app. Pelo texto, achei que servia para cabelo oleoso."
    st_ceo "Você caiu do céu. Quem nunca viu é exatamente quem eu preciso. Senta! Quer água? Só tem água."
    hide screen loja_frase
    $ cam25_sai(0)
    scene bg startup_coworking_mesa_noite
    show joice campus_neutral at st_lugar("lado")
    show st_ceo mesa at st_lugar("sentada")
    with corte_com_gente
    joice "Na etiqueta de uma roupa eu tenho menos espaço que isso. E ninguém escreve ‘peça que potencializa a sua jornada’. Escreve ‘algodão’."
    menu (tipo="conversa"):
        "Que frase vocês tentam?"
        "Dizer o que a pessoa faz: ‘Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.’":
            $ joice_visitas["startup"] = "acao"
            show screen loja_frase("acao")
            st_ceo "Tem verbo! Dá para imaginar o dedo na tela. E é tudo verdade, eu vi funcionar hoje."
        "Prometer o resultado: ‘Nunca mais termine o mês no vermelho.’":
            $ joice_visitas["startup"] = "promessa"
            show screen loja_frase("promessa")
            st_ceo "Uau. Essa vende."
            show joice campus_thinking
            joice "E se eu instalar e terminar o mês no vermelho? O aluguel não leu o texto."
            st_ceo "Aí é uma estrela. E a pessoa tem razão. A gente soma gasto, não cria dinheiro."
            show screen loja_frase("acao")
            "{i}Vocês procuram uma frase que o app consiga cumprir: Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.{/i}"
        "Listar tudo: ‘Gastos, categorias, metas, gráficos, avisos, modo offline e mais.’":
            $ joice_visitas["startup"] = "lista"
            show screen loja_frase("lista")
            show joice campus_thinking
            joice "Li sete coisas e não sei para que serve nenhuma. Parece gaveta de costura."
            st_ceo "E ‘metas’ nem entra na 1.0. Eu acabei de anunciar uma coisa que não existe. Em voz alta. De novo."
            show screen loja_frase("acao")
            "{i}Vocês ficam com o que alguém faz no primeiro minuto: Anote um gasto em segundos. Errou? Exclua e veja o total corrigido.{/i}"
    "{i}O contador para em 67 caracteres. Cabe.{/i}"
    hide screen loja_frase
    $ cam25_foco(0.50, 0.28, 1.14, t=2.6)
    st_ceo "Sabe o que é engraçado? Eu falo difícil quando estou com medo de acharem pequeno."
    show joice campus_neutral
    joice "É pequeno?"
    st_ceo "É um total que está certo. Para quem conta moeda, isso é enorme."
    show joice campus_caring
    joice "Então era essa a frase. Eu levaria um casaco de você, se você falasse assim de casaco."
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "Pedir que ele diga de novo, para gravar":
            $ joice_visitas["startup_fim"] = "gravar"
            st_ceo "‘Um total que está certo.’ Não cabe na loja. Mas cabe em mim. Manda para mim depois?"
        "Perguntar quem mais podia ler antes de publicar":
            $ joice_visitas["startup_fim"] = "leitor"
            st_ceo "Minha mãe. Se ela perguntar ‘e para que serve?’, eu reescrevo. Ela não tem dó. É a melhor revisora que existe."
    st_ceo "A Tainá ainda lê antes de ir para a loja, eu não publico texto sozinho. Aprendi. Na segunda vez, mas aprendi."
    show joice campus_laugh
    joice "Agora vamos comer. O pastel da esquina se descreve numa palavra e tem fila."
    $ advance_minutes(30)
    call joice_visita_terminar from _joice_visita_vinicius_fim
    return


# -------------------------------
# CORPORATIVO: o campo errado, com Kauã
# -------------------------------
label joice_visita_kaua:
    if not joice_visita_pode("corporativo"):
        return
    $ time_at_least(18, 0)
    call mensagem_recebida_entrada("joice") from _joice_visita_kaua_msg
    show joice portrait at retrato_remoto
    joice "(mensagem) Entreguei um vestido no seu prédio. Estou no café do térreo com um menino que fala com um pato de borracha. Ele disse que te conhece."
    hide joice
    menu (tipo="conversa"):
        "Descer para o café":
            pass
        "Mandar um abraço para o pato e ir para casa":
            show joice portrait at retrato_remoto
            joice "(mensagem) O pato agradece. Descansa."
            hide joice
            return

    $ renpy.dynamic("jv_antes", "jv_musica")
    $ jv_antes, jv_musica = joice_visita_comecar("co_dev"), renpy.music.get_playing()
    play music music_home_reflecting fadein 1.0
    $ cam25_sai(0)
    scene bg cafe_torre_terreo_noite
    with fade
    pause (1.0 if im_animacoes_ligadas() else 0.1)
    scene bg cafe_torre_mesa_noite
    show co_dev mesa_neutral at visita_mesa_espelho(420, 120, 0.58)
    show joice mesa_positive at visita_mesa(1440, 120, 0.80)
    with corte_de_plano
    co_dev "Bora, senta! Eu não estou trabalhando. Isto é o salão da minha madrinha. É quase lazer."
    show joice mesa_laugh at visita_mesa(1440, 120, 0.80)
    joice "Ele me perguntou se um botão azul combina com salão. Vinte minutos depois, eu sei o nome de todas as funções."
    co_dev "Consertei a agenda dela. Agora estou limpando os dados. Olha a bagunça que ela faz no campo do nome."
    show joice mesa_neutral at visita_mesa(1440, 120, 0.80)
    show screen salao_clientes("sujo")
    co_dev "Os nomes aqui são inventados, tá? A bagunça é verdadeira. ‘Lourdes ALERGIA AMÔNIA.’ ‘Téia só quinta.’ ‘Rosa mãe da Rosinha.’"
    co_dev "Campo de nome é para nome! Vou passar um script que tira tudo depois da primeira palavra. Fica limpinho."
    show screen salao_clientes("limpo")
    show joice mesa_thinking at visita_mesa(1440, 120, 0.80)
    joice "E a Lourdes?"
    co_dev "Fica Lourdes."
    joice "Sem a alergia."
    hide screen salao_clientes
    show co_dev mesa_serious at visita_mesa_espelho(420, 120, 0.58)
    $ cam25_foco(0.28, 0.32, 1.14, t=2.4)
    "{i}[NOME_CO_DEV] tira a mão do teclado devagar, como quem percebe um degrau no escuro.{/i}"
    $ cam25_sai(1.6)
    menu (tipo="conversa"):
        "O que ele faz com o que está no campo errado?"
        "Descobrir por que ela escreve ali e criar um lugar para isso, antes de mexer":
            $ joice_visitas["corporativo"] = "perguntar"
            co_dev "Ela não está usando errado. Ela está me dizendo o que falta. Há oito anos. Em maiúsculas."
        "Rodar o script e avisar a madrinha para não escrever mais ali":
            $ joice_visitas["corporativo"] = "limpar"
            show screen salao_clientes("limpo")
            "{i}Na cópia, os nomes ficam alinhados e curtos. Ele procura quem não pode usar amônia. Não aparece ninguém.{/i}"
            co_dev "Ficou lindo. E perigoso. Agora ela teria que lembrar de cabeça, no meio de quatorze clientes."
            hide screen salao_clientes
            "{i}Ele volta a cópia. O texto fora do lugar era o jeito dela de guardar o que o sistema não perguntava.{/i}"
        "Deixar como está, porque sempre funcionou":
            $ joice_visitas["corporativo"] = "deixar"
            co_dev "Funcionou porque quem lê é ela. Mês passado entrou uma ajudante. Leu ‘só quinta’ e achou que era sobrenome."
            "{i}O improviso depende de uma pessoa. Vale guardar a informação num lugar que qualquer uma entenda.{/i}"
    show joice mesa_neutral at visita_mesa(1440, 120, 0.80)
    $ cam25_foco(0.72, 0.30, 1.14, t=2.4)
    joice "No ateliê, a cliente rabisca o molde. Eu ficava brava. Um dia vi que ela só rabiscava onde apertava."
    show co_dev mesa_thinking at visita_mesa_espelho(420, 120, 0.58)
    $ cam25_sai(1.6)
    show screen salao_clientes("campos")
    co_dev "Então um campo de cuidado, que aparece antes do horário. E um de preferência. O nome fica sendo o nome."
    hide screen salao_clientes
    show joice mesa_caring at visita_mesa(1440, 120, 0.80)
    joice "E você vai perguntar para ela se é isso ou vai adivinhar com muito carinho?"
    co_dev "Eu ia adivinhar. Com muito carinho."
    $ cg_mostrar("joice_visita_kaua")
    "{i}Ele liga. No viva-voz, por cima de um secador, a madrinha pergunta se é urgente, porque está com uma cliente na cadeira.{/i}"
    co_dev "Rapidinho, madrinha. Quando a senhora escreve ‘só quinta’, é porque a pessoa pediu ou porque a senhora prefere?"
    "{i}Uma pausa. Quinta é o dia em que a Téia consegue alguém para ficar com o pai dela. Ninguém tinha perguntado.{/i}"
    co_dev "Não era preferência. Era o único dia dela."
    $ cg_retirar()
    # O salão desligou. Fica o rosto dele.
    show co_dev mesa_serious at visita_mesa_espelho(420, 120, 0.58)
    show joice mesa_neutral at visita_mesa(1440, 120, 0.80)
    $ cam25_foco(0.24, 0.30, 1.18, t=3.0)
    co_dev "Sabe por que eu quero reescrever tudo? Porque código meu, novo, eu entendo. O dos outros, eu tenho que perguntar."
    joice "E perguntar dá mais trabalho que digitar."
    co_dev "Dá. Mas olha o que eu ia apagar."
    $ cam25_sai(1.8)
    menu (tipo="conversa"):
        "Perguntar quando ele vai mostrar a tela nova para a madrinha":
            $ joice_visitas["corporativo_fim"] = "mostrar"
            co_dev "Segunda, com o salão fechado. Eu levo um desenho no papel. Se eu levar pronto, ela diz que está ótimo só para me agradar."
        "Perguntar o que ele diria ao garoto de dezesseis anos":
            $ joice_visitas["corporativo_fim"] = "garoto"
            co_dev "Que ficou feio e que funcionou oito anos. E que da próxima vez ele assine e escreva o porquê. E que durma."
    show joice mesa_laugh at visita_mesa(1440, 120, 0.80)
    show co_dev mesa_neutral at visita_mesa_espelho(420, 120, 0.58)
    joice "Eu diria para ele que o botão azul não combina. Mas isso eu digo para o de agora."
    co_dev "Anotado. No campo certo."
    $ advance_minutes(30)
    call joice_visita_terminar from _joice_visita_kaua_fim
    return


# Usa jv_antes e jv_musica de quem chamou. Quem chamou troca o fundo em seguida.
label joice_visita_terminar:
    window hide
    scene black
    with fade
    $ cam25_sai(0)
    $ joice_visita_devolver(jv_antes, jv_musica)
    return
