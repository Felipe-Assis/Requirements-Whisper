# co_08_casa_sem2.rpy
# Semana 2, sexta, 20h às 22h. Volta para casa, revisão do notebook e mensagem do
# Kauã. Termina com a tela de contatos e o cartão da semana.
# Fonte: docs/rotas/corporativo.md, co_08.

label co_08_casa_sem2:
    $ set_available('all')
    if im_retorno_apresentado(2):
        $ time_at_least(19, 10)
        play music music_home_dreamy fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        "{i}Sexta à noite. Em casa, você repassa a rotina de 2013, o manual desatualizado e o técnico que esperou um dia por uma resposta. Nada disso estava num único documento: estava nos dados, no código e na cabeça das pessoas.{/i}"
    else:
        $ set_time(20, 0)

        play music music_streets_focused fadein 1.0
        scene bg ponto_noite_onibus
        with (fade if im_animacoes_ligadas() else None)

        play sound "audio/effects/bus.ogg"
        "{i}O ônibus sai do centro devagar, preso no trânsito de sexta. Você encosta a cabeça na janela.{/i}"
        "{i}Uma rotina de 2013 fechando chamados sozinha. Um manual que ainda fala de um estado extinto. Um técnico parado um dia inteiro na base, esperando uma resposta que já existia.{/i}"
        "{i}O manual estava desatualizado. O resto só apareceu nos chamados, no código e na conversa com quem usa o SGC.{/i}"
        if not im_retorno_apresentado(2):
            $ advance_minutes(50)
            call cenario_chegada("republica", forcar=True) from _co_s2_casa_legada

        play music music_home_dreamy fadein 1.5
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)

    "{i}No quarto, você larga a mochila e abre o notebook.{/i}"
    scene bg quarto_noite_mesa
    $ cam25_foco(0.62, 0.55, 1.18, t=0, desfoque=3.0)
    with corte_de_plano
    $ cam25_sai(3.5)
    pause 0.7

    "{i}Você relê as anotações da semana:{/i}"
    $ anotacoes_disponiveis.add("co_doc_anotacoes_sem2")
    window hide
    call screen av_documento_tela(anotacoes_documento("co_doc_anotacoes_sem2"))
    window show
    "{i}Você sublinha uma pergunta no caderno: quando os chamados dizem uma coisa e quem atende diz outra, quem está certo?{/i}"
    scene bg quarto_noite
    with corte_de_plano
    $ advance_minutes(20)

    call mensagem_recebida_entrada("co_dev") from _feedback_co_08_casa_sem2_44
    show co_dev portrait at retrato_remoto
    with dissolve
    co_dev "(mensagem) Olha o que eu fiz kkk"
    "{i}É uma foto do comentário \"NAO MEXER - JT 2010\", agora dentro de uma moldura dourada desenhada. A plaquinha de baixo está em branco.{/i}"
    co_dev "(mensagem) Já mandei imprimir. Segunda vai pra parede, do lado do calendário da [NOME_CO_QUALIDADE]."

    co_dev "(mensagem) Só a plaquinha ainda dá pra mudar. O que eu escrevo nela?"

    menu (tipo="conversa"):
        "O que vai na plaquinha do [NOME_CO_DEV]?"

        "“Patrimônio tombado”":
            $ co_placa_kaua = "tombado"
            $ add_friendship_point("co_dev", 1)
            co_dev "(mensagem) kkkkk exatamente. Só com RFC e escolta armada."

        "“Era para trocar na semana seguinte”":
            $ co_placa_kaua = "semana"
            $ add_friendship_point("co_legado", 1)
            co_dev "(mensagem) kkkk aposto que era isso mesmo. Vou mandar pro [NOME_CO_LEGADO] pra ver se eu acertei"
            hide co_dev
            call mensagem_recebida_entrada("co_legado") from _feedback_co_08_casa_sem2_60
            show co_legado portrait at retrato_remoto
            with dissolve
            "{i}Dez minutos depois, chega uma mensagem do [NOME_CO_LEGADO]. É longa.{/i}"
            co_legado "(mensagem) Era sexta, 2010, onze da noite. O prazo do SLA estava contando o Carnaval como dia útil e a diretoria queria o relatório na segunda."
            co_legado "(mensagem) Escrevi os feriados à mão, testei com três chamados e deixei o aviso para ninguém estragar. Era para trocar na semana seguinte."
            co_legado "(mensagem) A semana seguinte ainda não chegou. Diz para o [NOME_CO_DEV] que a moldura podia ser de madeira. Dourado é exagero."
            hide co_legado

        "“Pergunte ao [NOME_CO_LEGADO] antes”":
            $ co_placa_kaua = "jorge"
            $ add_friendship_point("co_legado", 1)
            co_dev "(mensagem) boa, essa aí é até útil"
            hide co_dev
            call mensagem_recebida_entrada("co_legado") from _co_08_placa_jorge
            show co_legado portrait at retrato_remoto
            with dissolve
            co_legado "(mensagem) O [NOME_CO_DEV] me mandou a foto. Quer dizer que agora eu sou uma placa?"
            co_legado "(mensagem) Pode deixar assim. Mas põe o ramal embaixo, que perguntar para a parede não adianta."
            hide co_legado

        "Não respondo hoje.":
            $ co_placa_kaua = "tombado"
            "{i}A foto arranca uma risada. Você deixa o celular na mesa. Meia hora depois, chega outra: ele escreveu “Patrimônio tombado” por conta própria.{/i}"

    hide co_dev
    with dissolve

    $ advance_minutes(15)
    "{i}Antes de dormir, você pega o celular de novo.{/i}"
    call momento_mudei_de_numero from _momento_numero_corporativo
    "Quem será que ainda está online?"

    call screen contacts_screen

    window hide
    pause 0.8
    window show

    "{i}Na faculdade, levantar requisitos parecia perguntar o que as pessoas querem. Esta semana mostrou outra coisa: primeiro, perguntar o que aconteceu.{/i}"
    "{i}Você fecha o notebook e apaga a luz.{/i}"
    $ set_time(22, 0)

    scene black
    show ultima_imagem co_2
    with fade

    window hide
    pause 1.0
    window show

    "Fim da Semana 2\n\nO [NOME_CO_SOLICITANTE] ligou três vezes pelo mesmo chamado. Na terceira, já estava resolvido, e ninguém tinha escrito como."
    hide ultima_imagem
    with dissolve

    return
