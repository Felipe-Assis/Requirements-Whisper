label st_03_casa_sem1:
    $ cam_reset(0)
    # Fora do coworking: a equipe toda pode receber mensagem.
    $ set_available("all")
    if im_retorno_apresentado(1):
        scene bg quarto_noite
        with fade
        "{i}De volta à república, você guarda as coisas e descansa depois da semana.{/i}"
        jump .sabado
    # Um save antigo que pulou a intermissão ainda precisa voltar na sexta.
    jump .volta_pulada_legada
label .retorno_legado:
    $ set_time(19, 30)

    play music music_streets_focused fadein 1.5
    scene bg transito_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}Sexta-feira, sete e meia da noite. O ônibus de volta está cheio, mas você consegue um lugar na janela.{/i}"
    "{i}No colo, um pacote de biscoito comprado na saída do coworking: R$ 7. Hora de cumprir o combinado com a Tainá e lançar tudo no beta.{/i}"
    if not im_retorno_apresentado(1):
        $ advance_minutes(10)
    "{i}Você abre o GranaGo, toca no mais, digita 7,00, escolhe Lanche e toca em Salvar.{/i}"
    play sound "audio/effects/bus.ogg"
    $ cam25_foco(0.62, 0.42, 1.12, t=2.6)
    "{i}O ônibus entra no túnel. A tela congela, com a rodinha girando.{/i}"
    "{i}Cinco segundos. Dez. Nada. Você toca em Salvar de novo.{/i}"
    stop sound fadeout 1.0
    $ cam25_sai(1.6)
    "{i}Na saída do túnel, o sinal volta e a lista se atualiza.{/i}"
    "{i}Lanche, R$ 7,00. Logo abaixo, de novo: Lanche, R$ 7,00. O total do mês subiu R$ 14.{/i}"
    "{i}Você tenta apagar o segundo. Arrasta para o lado, segura o dedo em cima, abre o item. Não existe opção de excluir.{/i}"
    "{i}É a avaliação que a Lorena leu na segunda: “lancei o almoço duas vezes e não consigo apagar”. Só que agora o lanche é seu.{/i}"
    $ st_viu_duplicado = True
    "{i}Você anota no celular: “Sexta, 19h40, no túnel. Sem sinal, toquei Salvar duas vezes. Dois lançamentos de R$ 7. Subiu R$ 14 em vez de R$ 7.”{/i}"
    if not im_retorno_apresentado(1):
        $ advance_minutes(30)

label .chegou:
    play music music_home_reflecting fadein 2.0
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)

    "{i}Em casa, você larga a mochila na cadeira e abre o notebook para revisar a semana.{/i}"
    scene bg quarto_noite_mesa
    $ cam25_foco(0.2, 0.45, 1.12, t=0, desfoque=0.0)
    with corte_de_plano
    show screen memoria_do_dia
    with dissolve
    $ cam25_sai(3.0)
    pause 0.5
    $ anotacoes_disponiveis.add("st_doc_anotacoes_sem1")
    window hide
    call screen av_documento_tela(anotacoes_documento("st_doc_anotacoes_sem1"))
    window show
    "{i}Embaixo, você cola a anotação do ônibus. Tem horário, lugar e o que você fez. Do jeito que a Tainá pediu.{/i}"
    hide screen memoria_do_dia
    scene bg quarto_noite
    with corte_de_plano
    $ advance_minutes(15)

    call mensagem_recebida_entrada("st_mentora") from _st_s1_mensagem_mentora
    show st_mentora portrait at retrato_remoto
    with dissolve
    st_mentora "(mensagem) Oi, [player_name]! Primeira semana fechada. Segunda de manhã a gente prepara a entrevista com a Bia, uma estudante que usa o beta desde o começo, e com o Vinícius."
    "{i}Você responde contando o lanche duplicado no túnel, com o horário anotado.{/i}"
    st_mentora "(mensagem) Sério? Então você já sentiu na pele o que a gente leu nas avaliações. Guarda essa anotação, que segunda a gente vai usar. Bom descanso!"
    $ add_friendship_point("st_mentora", 1)
    hide st_mentora
    with dissolve
    $ advance_minutes(5)

    "Tem mais gente da equipe online. Talvez valha mandar uma mensagem para alguém."

    call screen contacts_screen

    scene bg cozinha_noite
    with dissolve
    $ advance_minutes(25)
    "{i}Na cozinha, o colega de república esquenta a janta e olha o celular ao mesmo tempo.{/i}"
    scene bg cozinha_noite_mesa
    show npc_roommate retorno at sa_lugar(right_zoom)
    with corte_de_plano
    "{i}Seu colega está de moletom verde e calça de malha, com a caneca na mão. Os fones descansam no pescoço.{/i}"
    show npc_roommate retorno_positive
    npc_roommate "E aí! Sobreviveu à primeira semana na startup?"
    call convivencia_trocar_contato("npc_roommate")
    show npc_roommate retorno_thinking
    "{i}Você conta do app e do lanche que apareceu duas vezes.{/i}"
    show npc_roommate retorno_positive
    $ cam25_foco(0.55, 0.34, 1.16)
    npc_roommate "Pô, por isso que eu controlo tudo numa planilha. App nenhum acerta! Na planilha, se der errado, pelo menos o erro é meu."
    $ cam25_sai()
    "{i}Ele mostra a planilha: uma aba por mês, cores para cada categoria e uma fórmula só para dividir o aluguel da república.{/i}"
    "{i}Você pensa nos 800 estudantes do beta. Quantos deles mantêm uma planilha escondida porque não confiam no total?{/i}"
    hide npc_roommate
    with dissolve
    $ advance_minutes(45)

    $ rw_player_pause(end_day=True)
    stop music fadeout 1.5
    # A última imagem da semana: a lista do ônibus, com o lanche repetido.
    scene black
    show st_lanche_repetido as ultima_imagem at Position(xalign=0.5, yanchor=0.5, ypos=330)
    with fade
    window hide
    pause 1.0
    window show

    "{i}Fim da Semana 1{/i}"
    scene black
    with dissolve

    return


label st_03_casa_sem1.volta_pulada_legada:
    $ time_at_least(19, 15)
    scene bg transito_noite
    with (fade if im_animacoes_ligadas() else None)
    "{i}Na sexta, você pega o ônibus para voltar do coworking à república.{/i}"
    $ advance_minutes(15)
    call cenario_chegada("republica", forcar=True) from _st_s1_casa_legada
    scene bg quarto_noite
    with (fade if im_animacoes_ligadas() else None)
    "{i}Em casa, você guarda as coisas e descansa depois da semana.{/i}"
    jump st_03_casa_sem1.sabado

label st_03_casa_sem1.sabado:
    if not st_viu_duplicado:
        $ cam_reset(0)
        $ set_time(9, 0)
        scene bg quarto_manha
        with (Dissolve(0.8) if im_animacoes_ligadas() else None)
        call im_indicador_dia("sabado", 1) from _st_s1_dia_sabado
        "{i}Sábado · Semana 1. Você acorda na república e sai para resolver assuntos pessoais em Botafogo.{/i}"
        $ set_time(19, 0)
        scene expression cenario_cobrir(cenario_fachada("casarao")) as bg
        with fade
        "{i}Ao anoitecer, você compra um pacote de biscoito perto do metrô e vai para o ponto de ônibus.{/i}"
        $ renpy.dynamic("st_sabado_desl", "st_sabado_minutos", "st_sabado_meio")
        $ st_sabado_minutos, st_sabado_meio = im_trajeto_lugares("casarao", "republica")
        $ set_time(*_im_hm(19 * 60 + 40 - st_sabado_minutos))
        $ st_sabado_desl = _im_desl_info({"minutos": st_sabado_minutos, "meio": st_sabado_meio, "de": "casarao", "para": "republica"}, __(MAPA_LUGARES["casarao"]["nome"]), __(MAPA_LUGARES["republica"]["nome"]), None, cobra=True)
        $ st_sabado_desl["marcador"] = False
        call im_trajeto_telas(st_sabado_desl) from _st_sabado_trajeto
        $ advance_minutes(st_sabado_minutos)
        scene expression im_transicao_fundo(st_sabado_desl) as bg
        call st_incidente_onibus from _st_sabado_incidente
        call cenario_chegada("republica", forcar=True) from _st_sabado_chegada
    jump st_03_casa_sem1.chegou

label st_incidente_onibus:
    $ cam25_foco(0.62, 0.42, 1.10, t=5.0)
    "{i}No ônibus, você abre o GranaGo para lançar o pacote de biscoito de R$ 7 que comprou nessa saída pessoal.{/i}"
    $ cam25_sai(0.8)
    # Quem joga dá os dois toques. No avanço rápido a cena continua narrada.
    if renpy.is_skipping():
        "{i}Você toca no mais, digita 7,00, escolhe Lanche e toca em Salvar. No túnel, a tela congela; depois de esperar, você toca em Salvar outra vez.{/i}"
    else:
        window hide
        call screen st_onibus_salvar
        window auto
    "{i}Quando o sinal volta, o lanche aparece duas vezes e o total subiu R$ 14. Arrastar, segurar e abrir o item não revela uma opção de excluir.{/i}"
    "{i}É a avaliação que a Lorena leu na segunda, agora com o seu próprio lanche. Você anota: sábado, 19h40, no túnel, sem sinal, dois toques em Salvar e gasto duplicado.{/i}"
    $ st_incidente_sabado = True
    $ st_viu_duplicado = True
    return


init python:
    def st_lanche_repetido(st, at):
        # A mesma lista de st_onibus_salvar, parada, para fechar a semana.
        tam = 32 if texto_maior_ativo() else 26
        def linha(a, b):
            return Window(HBox(Text(a, style="st_app_texto", size=tam), Text(b, style="st_app_texto", size=tam, xalign=1.0), xfill=True),
                style="miudo_cartao", xfill=True, yminimum=0)
        lanche = [linha(__("Lanche · 19h40"), __("R$ 7,00")) for _n in range(2)]
        topo = Window(Text(__("GranaGo"), style="miudo_marca", size=tam + 4), style="miudo_cabecalho", xfill=True, padding=(26, 14))
        corpo = Window(VBox(Text(__("Lançamentos de hoje"), style="st_app_titulo", size=tam + 8), *lanche, spacing=16),
            style="miudo_documento", xfill=True, yminimum=0)
        return Fixed(VBox(topo, corpo), xsize=640, yfit=True), None

image st_lanche_repetido = DynamicDisplayable(st_lanche_repetido)


# Piloto do sábado: o primeiro Salvar fica preso no túnel; o segundo gera o
# lançamento repetido. A tela não grava nada: as flags do incidente continuam
# no label que a chama.
screen st_onibus_salvar():
    modal True
    zorder 130
    default toques = 0
    default apontou = False
    $ tam = 32 if texto_maior_ativo() else 26
    # Clicar fora do botão ou avançar como numa fala também dá o próximo toque.
    key "dismiss" action If(toques < 2, SetScreenVariable("toques", toques + 1), Return(apontou))
    add Solid("#0b1016b0")
    vbox:
        align (0.5, 0.5)
        spacing 18
        frame:
            xalign 0.5
            xsize 600
            background Solid("#0c1216")
            padding (16, 16)
            vbox:
                xfill True
                frame:
                    style "miudo_cabecalho"
                    xfill True
                    padding (26, 14)
                    hbox:
                        xfill True
                        text _("GranaGo") style "miudo_marca" size (tam + 4)
                        if toques != 1:
                            text _("4G") style "miudo_marca" size tam xalign 1.0 yalign 0.5
                frame:
                    style "miudo_documento"
                    xfill True
                    vbox:
                        spacing 16
                        if toques < 2:
                            text _("Novo gasto") style "st_app_titulo" size (tam + 8)
                            frame:
                                style "miudo_cartao"
                                vbox:
                                    text _("Lanche · biscoito") style "st_app_texto" size tam
                                    text _("R$ 7,00") style "st_app_texto" size (tam + 14) bold True
                                    text _("Sábado · 19h40") style "miudo_meta" size (tam - 4)
                            hbox:
                                spacing 18
                                textbutton _("Salvar"):
                                    id "st_onibus_salvar_botao"
                                    style "miudo_botao"
                                    text_size (tam + 4)
                                    default_focus True
                                    action SetScreenVariable("toques", toques + 1)
                                if toques == 1:
                                    frame:
                                        yalign 0.5
                                        background Solid("#b3261e")
                                        padding (14, 8)
                                        text _("sem sinal") style "miudo_marca" size (tam - 4)
                        else:
                            text _("Lançamentos de hoje") style "st_app_titulo" size (tam + 8)
                            for _n in range(2):
                                button:
                                    style "miudo_botao"
                                    xfill True
                                    selected apontou
                                    id ("st_onibus_lancamento_%d" % _n)
                                    action SetScreenVariable("apontou", True)
                                    hbox:
                                        xfill True
                                        text _("Lanche · 19h40") style "miudo_botao_text" size tam
                                        text _("R$ 7,00") style "miudo_botao_text" size tam xalign 1.0
                            if apontou:
                                text _("Os dois são o mesmo biscoito: uma compra, dois lançamentos.") style "st_app_texto" size tam
                            frame:
                                style "miudo_cartao"
                                hbox:
                                    xfill True
                                    text _("Total de hoje") style "st_app_texto" size tam
                                    text _("R$ 14,00") style "st_app_texto" size (tam + 6) bold True xalign 1.0
        frame:
            xalign 0.5
            xmaximum 900
            background Solid("#101820e8")
            padding (24, 14)
            vbox:
                spacing 12
                if toques == 0:
                    text _("Toque em Salvar para registrar o lanche.") style "nb_texto" size tam text_align 0.5 xalign 0.5
                elif toques == 1:
                    text _("O ônibus entrou no túnel e a tela parou. Toque em Salvar de novo.") style "nb_texto" size tam text_align 0.5 xalign 0.5
                else:
                    text _("O sinal voltou. Toque num dos lançamentos para apontar o repetido, ou continue.") style "nb_texto" size tam text_align 0.5 xalign 0.5
                    textbutton _("Continuar"):
                        id "st_onibus_continuar"
                        style "nb_botao"
                        xalign 0.5
                        default_focus True
                        action Return(apontou)
