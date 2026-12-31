# co_14_comemoracao.rpy
# Semana 4, sexta. Surpresa dos 25 anos de casa do Jorge, aposentadoria em
# março e a homenagem (conquista social Memória Viva). Volta para casa.
# Fonte: docs/rotas/corporativo.md, seção co_14.

label co_14_comemoracao:
    $ set_available("co_supervisora", "co_solicitante")
    $ time_at_least(17, 0)

    play music music_office_relaxed fadein 1.0
    scene bg compasso_escritorio_tarde_ocupado
    with fade

    "{i}Sexta-feira, fim da semana 4. O andar está no ritmo de sexta: menos telefone, mais conversa no corredor.{/i}"

    show co_mentora thinking at corp_pos(620, 0.70)
    with dissolve
    co_mentora "Você viu isso? A intranet está dizendo que o [NOME_CO_LEGADO] faz 25 anos de Grupo Vértice hoje!"
    co_mentora "E ele não falou nada para ninguém, claro. Vamos fazer uma surpresa? Ele está numa reunião na diretoria e só volta às 18h30."
    show co_dev neutral at corp_pos(1190, 0.56)
    with dissolve
    $ corp_foco("co_dev", 1.12)
    co_dev "Bora! Eu tenho uma ideia de bolo que vai entrar pra história."
    show co_qualidade neutral at corp_chega(930, 0.50) behind co_mentora, co_dev
    with dissolve
    $ cam25_foco(0.49, y=0.34, z=1.12)
    co_qualidade "A gente tem uma hora e meia. Dá tempo, se cada um pegar uma tarefa. Já estou montando a lista."

    $ cam25_sai()
    menu (tipo="conversa"):
        "Como você ajuda na surpresa?"
        "Ajudar o [NOME_CO_DEV] com o bolo: a tela do SGC em papel de arroz.":
            $ add_friendship_point("co_dev", 1)
            $ co_contribuicao_festa = "bolo"
            co_dev "Eu desenho a tela cinza e você confere se eu acertei as abas em degradê. Tem que ter fidelidade histórica!"
            "{i}Meia hora depois, o bolo tem até o chamado 48213 com a Solução vazia. Embaixo, em glacê, [NOME_CO_DEV] escreve: \"Resolvido\".{/i}"
        "Ajudar a [NOME_CO_MENTORA] com a vaquinha para uma caneca nova.":
            $ add_friendship_point("co_mentora", 1)
            $ co_contribuicao_festa = "vaquinha"
            co_mentora "Você consegue passar nas mesas para a vaquinha? Enquanto isso eu desço para comprar a caneca. Na loja do térreo eles gravam o nome."
            "{i}Em 40 minutos o andar inteiro contribui. A caneca nova é branca com uma faixa azul, igual à de 2008, só que sem lascas.{/i}"
        "Ajudar a [NOME_CO_QUALIDADE] a circular um cartão coletivo pela central.":
            $ add_friendship_point("co_qualidade", 1)
            $ co_contribuicao_festa = "cartao"
            co_qualidade "Você leva para a central e eu cuido do andar. A meta é 50 assinaturas, e já registrei como prioridade alta."
            "{i}O cartão volta com 83 assinaturas. Alguém da central desenhou o servidor Tia Neide de chapéu de festa.{/i}"

    hide co_mentora
    hide co_dev
    hide co_qualidade
    with dissolve

    $ set_time(18, 30)
    scene bg compasso_escritorio_festa
    with fade
    $ cg_mostrar("c2")

    "{i}Bandeirinhas no teto, luz apagada, todo mundo escondido atrás das divisórias. Quando [NOME_CO_LEGADO] abre a porta, o andar inteiro grita parabéns.{/i}"
    show co_legado thinking at corp_chega(760, 0.44)
    with dissolve
    co_legado "Mas o que é isso? Alguém quebrou o fechamento de novo?"
    $ cg_retirar(animar=False)
    scene bg compasso_escritorio_festa_bolo
    show co_legado neutral at corp_pos(700, 0.66)
    $ corp_foco(0.60, 1.12, t=0, desfoque=0)
    with corp_corte
    $ rw_audio_sfx("cell_vibration_message", 1.0)
    $ corp_foco("co_legado", 1.10, t=3.5)
    "{i}O grupo da equipe vibra. É um áudio da [NOME_CO_SUPERVISORA]: a central inteira cantando parabéns, desafinada, com o barulho dos headsets ao fundo.{/i}"
    stop sound fadeout .015
    "{i}[NOME_CO_LEGADO] ri, tira os óculos de leitura e fica um tempo olhando para a caneca.{/i}"

    show co_legado serious at corp_pos(700, 0.66)
    co_legado "Eu entrei aqui em 1999, consertando planilha de folha de pagamento. Em 2008 me deram um sistema novo para cuidar, e eu achei que ia ficar dois anos."
    $ objeto_foco("compasso", 0.37, y=0.32, z=1.20, t=2.5)
    co_legado "Já que estão todos aqui, vou aproveitar. Eu me aposento em março."
    $ renpy.hide("objeto_perto", layer="frente")

    $ rw_audio_direct("silencio")
    $ cam25_foco(0.37, y=0.32, z=1.27, t=2.0)
    call pausa_de_conversa from _co_14_pausa
    "{i}A sala fica em silêncio. Dá para ouvir o ar-condicionado.{/i}"
    show co_qualidade thinking at corp_pos(1010, 0.54)
    with dissolve
    $ corp_foco("co_qualidade", 1.14)
    co_qualidade "E as rotinas noturnas do SGC? Metade delas não está em documento nenhum."
    show co_mentora serious at corp_pos(300, 0.80)
    with dissolve
    $ corp_foco("co_mentora", 1.10)
    co_mentora "Na TI isso tem um nome feio, fator ônibus. Quer dizer o seguinte: se uma pessoa sair, o que vai embora junto com ela?"
    $ corp_foco("co_legado", 1.16, t=2.0)
    co_legado "Eu sei. Está tudo aqui na minha cabeça, e isso é um risco. Eu já devia ter resolvido."
    if jc_feitos.get("tapa"):
        $ corp_foco("co_qualidade", 1.14, t=1.8)
        co_qualidade "Nem tudo. A máquina de café tem bilhete, e já funciona sem você. É o único item da lista com teste de aceitação."
        $ corp_foco("co_legado", 1.14, t=1.8)
        co_legado "Então dá para anotar o resto também. Só vou precisar de mais papel."
    # Arco de mentoria (Causos do SGC): só texto, não muda a homenagem nem o final.
    $ cam25_sai()
    if mentoria_passos.get("corporativo", 0) >= 2:
        co_legado "Tem gente aqui que já ouviu alguns causos meus e anotou tudo com data. Foi aí que eu vi o tamanho do que não está escrito."

    menu (tipo="conversa"):
        "Que homenagem você propõe?"
        "\"Um wiki 'Causos do SGC': o [NOME_CO_LEGADO] conta, a gente grava e registra.\"":
            $ add_friendship_point("co_legado", 1)
            $ co_homenagem_jorge = "wiki"
            show co_legado neutral at corp_pos(700, 0.66)
            if get_friendship_point("co_legado") >= 5:
                $ corp_foco("co_legado", 1.18, t=2.4, desfoque=4.0)
                co_legado "Causos do SGC, gostei do nome. Tem a greve de 2013, tem a Tia Neide, tem o comentário de 2010..."
                co_legado "Fechado. A primeira sessão é na quarta, depois do almoço, e quem quiser ouvir leva café."
                $ corp_foco("co_qualidade", 1.12)
                co_qualidade "Eu levo o gravador e crio a página. Se não está registrado, não aconteceu."
                $ co_conceder("co_conq_memoria")
                $ cam25_sai()
            else:
                co_legado "A ideia é boa. Mas deixa eu pensar com calma, que hoje não é dia de prometer nada."
                co_mentora "Está anotada. Quando você quiser, a gente marca."
        "\"Um brinde ao [NOME_CO_LEGADO] e um agradecimento de toda a equipe.\"":
            $ add_friendship_point("co_legado", 1)
            $ co_homenagem_jorge = "brinde"
            show co_legado chegada at corp_pos(700, 0.66)
            "{i}Copos de refrigerante sobem. [NOME_CO_LEGADO] agradece com a voz um pouco embargada.{/i}"
            $ corp_foco("co_legado", 1.16, t=2.4)
            co_legado "Obrigado, gente. E até março eu prometo responder qualquer pergunta, até as bobas."
            co_mentora "Olha que eu vou cobrar essa promessa! A gente ainda tem que pensar em como guardar o que você sabe."
            $ cam25_sai()
        "\"E agora a Tia Neide se aposenta junto?\"":
            $ co_homenagem_jorge = "piada"
            show co_legado neutral at corp_pos(700, 0.66)
            "{i}A sala cai na risada. [NOME_CO_LEGADO] ri mais alto que todo mundo.{/i}"
            $ corp_foco("co_legado", 1.14)
            co_legado "A Tia Neide vai durar mais do que eu. Ela nem toma café."
            co_mentora "Você ri, mas a pergunta é séria. A gente precisa guardar o que vocês dois sabem."
            $ cam25_sai()

    if co_contribuicao_festa == "vaquinha":
        "{i}[NOME_CO_MENTORA] entrega a caneca nova. [NOME_CO_LEGADO] a põe ao lado da antiga e agradece.{/i}"
    elif co_contribuicao_festa == "cartao":
        "{i}[NOME_CO_QUALIDADE] entrega o cartão da central. [NOME_CO_LEGADO] lê as assinaturas uma por uma.{/i}"
    show co_dev neutral at corp_chega(1560, 0.58) behind co_mentora, co_legado, co_qualidade
    $ rw_audio_direct("celebracao")
    $ corp_foco("co_dev", 1.12)
    co_dev "Hora do bolo! E ninguém corta a parte da Solução vazia, que aquilo é patrimônio!"
    $ advance_minutes(30)

    hide co_legado
    hide co_mentora
    hide co_dev
    hide co_qualidade
    with dissolve
    $ cam25_sai()

    # Casa: toda a rota fica disponível para mensagens.
    $ set_available("all")
    $ set_time(21, 0)
    play music music_home_dreamy fadein 1.0
    scene bg quarto_noite
    with fade

    $ corp_foco(0.40, 1.10, t=7.0, y=0.4, desfoque=0)
    "{i}Em casa, você deixa a mochila na cadeira e pensa na sala em silêncio depois do anúncio.{/i}"
    $ conversa_entregar("grupo_corporativo", "co_s4_foto", "co_dev", __("Deixei o celular em cima do armário com o timer ligado. Olhem a cara do Jorge!"), foto="images/cgs/c2.png")
    $ conversa_entregar("grupo_corporativo", "co_s4_foto:2", "co_legado", __("Saí de olho aberto. Já é uma vitória."), audio="audio/voz/co_legado/papo_co_s4_foto_2.ogg")
    $ recados_entregar()
    "{i}Você pensa em quanta gente já passou pelo código do SGC nesses 16 anos. Na greve de 2013, no servidor com nome de tia, no comentário escrito numa sexta à noite.{/i}"
    "{i}Depois de março, quem vai saber explicar por que fizeram as coisas daquele jeito? Só de ler as regras no código do SGC, nem sempre dá para descobrir.{/i}"
    $ cam25_sai()
    "Talvez valha mandar uma mensagem para alguém antes de dormir."
    call ligacao_jorge_s4 from _co14_ligacao_jorge

    call screen contacts_screen

    scene black
    show ultima_imagem co_4
    with fade
    window hide
    pause 1.1
    window show

    "Fim da Semana 4\n\nO [NOME_CO_LEGADO] se aposenta em março. Metade das rotinas noturnas do SGC não está em documento nenhum."
    hide ultima_imagem
    with dissolve

    return
