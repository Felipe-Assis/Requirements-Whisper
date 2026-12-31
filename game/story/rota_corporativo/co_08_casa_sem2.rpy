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
    co_dev "(mensagem) olha o que eu fiz kkk"
    $ papo_guardar("co_dev", "chega:co_s2_moldura")
    "{i}É uma foto do comentário \"NAO MEXER - JT 2010\", agora dentro de uma moldura dourada desenhada. A plaquinha de baixo está em branco.{/i}"
    $ conversa_entregar("co_dev", "co_s2_moldura:foto", "co_dev", __("📷 “NAO MEXER - JT 2010” numa moldura dourada. A plaquinha está em branco"), lida=True)
    co_dev "(mensagem) já mandei imprimir. Segunda vai pra parede, do lado do calendário da [NOME_CO_QUALIDADE]"
    $ papo_guardar("co_dev", "co_s2_moldura:2")

    co_dev "(mensagem) só a plaquinha ainda dá pra mudar. O que vc escreveria nela?"
    $ papo_guardar("co_dev", "co_s2_moldura:3")

    # Jorge responde no grupo: em particular, seria mais uma conversa que chega sozinha na semana.
    menu (tipo="conversa"):
        "O que vai na plaquinha do [NOME_CO_DEV]?"

        "“Patrimônio tombado”":
            $ co_placa_kaua = "tombado"
            $ papo_responder("co_dev", "co_s2_moldura:eu", _("“Patrimônio tombado”"))
            $ add_friendship_point("co_dev", 1)
            co_dev "(mensagem) kkkkk exatamente! Só com RFC e escolta armada"
            $ papo_guardar("co_dev", "co_s2_moldura:4")

        "“Era para trocar na semana seguinte”":
            $ co_placa_kaua = "semana"
            $ papo_responder("co_dev", "co_s2_moldura:eu", _("“Era para trocar na semana seguinte”"))
            $ add_friendship_point("co_legado", 1)
            co_dev "(mensagem) kkkk aposto que era isso msm. Vou mandar no grupo pra ver se o [NOME_CO_LEGADO] confirma"
            $ papo_guardar("co_dev", "co_s2_moldura:4")
            $ conversa_entregar("grupo_corporativo", "co_s2_placa", "co_dev", __("📷 “NAO MEXER - JT 2010” numa moldura dourada. Na plaquinha: “Era para trocar na semana seguinte”"), lida=True)
            hide co_dev
            $ advance_minutes(10)
            call mensagem_recebida_entrada("co_legado") from _feedback_co_08_casa_sem2_60
            show co_legado portrait at retrato_remoto
            with dissolve
            "{i}Dez minutos depois, [NOME_CO_LEGADO] responde no grupo da equipe. A mensagem é longa.{/i}"
            co_legado "(mensagem) Era sexta, 2010, onze da noite. O prazo do SLA estava contando o Carnaval como dia útil e a diretoria queria o relatório na segunda."
            $ papo_guardar("grupo_corporativo", "co_s2_placa:2", "co_legado")
            co_legado "(mensagem) Escrevi os feriados à mão, testei com três chamados e deixei o aviso para ninguém estragar. Era para trocar na semana seguinte."
            $ papo_guardar("grupo_corporativo", "co_s2_placa:3", "co_legado")
            co_legado "(mensagem) A semana seguinte ainda não chegou. E a moldura podia ser de madeira, [NOME_CO_DEV]. Dourado é exagero."
            $ papo_guardar("grupo_corporativo", "co_s2_placa:4", "co_legado")
            hide co_legado

        "“Pergunte ao [NOME_CO_LEGADO] antes”":
            $ co_placa_kaua = "jorge"
            $ papo_responder("co_dev", "co_s2_moldura:eu", _("“Pergunte ao Jorge antes”"))
            $ add_friendship_point("co_legado", 1)
            co_dev "(mensagem) boa, essa aí é até útil"
            $ papo_guardar("co_dev", "co_s2_moldura:4")
            $ conversa_entregar("grupo_corporativo", "co_s2_placa", "co_dev", __("📷 “NAO MEXER - JT 2010” numa moldura dourada. Na plaquinha: “Pergunte ao Jorge antes”"), lida=True)
            hide co_dev
            call mensagem_recebida_entrada("co_legado") from _co_08_placa_jorge
            show co_legado portrait at retrato_remoto
            with dissolve
            co_legado "(mensagem no grupo da equipe) Vi a foto do [NOME_CO_DEV]. Quer dizer que agora eu sou uma placa?"
            $ papo_guardar("grupo_corporativo", "co_s2_placa:2", "co_legado")
            co_legado "(mensagem) Pode deixar assim. Mas põe o ramal embaixo, que perguntar para a parede não adianta."
            $ papo_guardar("grupo_corporativo", "co_s2_placa:3", "co_legado")
            hide co_legado

        "Não respondo hoje.":
            $ co_placa_kaua = "tombado"
            "{i}A foto arranca uma risada. Você deixa o celular na mesa. Logo depois, chega outra: ele escreveu “Patrimônio tombado” por conta própria.{/i}"
            $ conversa_entregar("co_dev", "co_s2_moldura:4", "co_dev", __("📷 A mesma moldura. Na plaquinha: “Patrimônio tombado”"), lida=True)

    hide co_dev
    with dissolve

    $ advance_minutes(5 if co_placa_kaua == "semana" else 15)
    "{i}Antes de dormir, você pega o celular de novo.{/i}"
    call momento_mudei_de_numero from _momento_numero_corporativo
    "Só de ver o nome do [NOME_CO_DEV] no Papo, você lembra da moldura dourada em volta daquele aviso."

    call screen contacts_screen

    window hide
    pause 0.8
    window show

    "{i}Você lembra das aulas de requisitos. Na época, parecia que era só perguntar o que as pessoas queriam. Esta semana, o pedido só fez sentido depois que o [NOME_CO_SOLICITANTE] contou o que aconteceu com o Wellington.{/i}"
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
