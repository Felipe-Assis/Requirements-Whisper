# À noite a luz acaba e começa o jogo "Só a lanterna" (scripts/mechanics/jogo_lanterna.rpy). Quem veio de dia
# pode ficar até escurecer; quem não quiser encerra a visita como antes.
label joice_semana_5_noite:
    if im_semana_atual != 5 or joice_lugar != "sofa" or joice_roupa() != "chuva" or jc_feitos.get("lanterna"):
        return
    $ joice_camera()
    if not (plano_nome() or "").endswith("_noite"):
        show expression joice_sprite("neutral") as joice at joice_enquadramento()
        joice "A chuva apertou. Se quiser esperar passar aqui, tem manta e tem biscoito de polvilho."
        menu (tipo="conversa"):
            "Esperar a chuva aliviar aqui (usa o resto da tarde)":
                "{i}A tarde vai embora sem avisar. Vocês dividem o biscoito, discutem se nuvem tem lado e, quando você olha de novo, já é noite.{/i}"
                hide joice
                with dissolve
                $ cam25_sai(0)
                $ jc_espera_a_noite()
                $ joice_sentar()
                scene bg joice_casa_chuva_noite
                $ joice_sentar("sofa")
                show expression joice_sprite("neutral") as joice at joice_enquadramento()
                with fade
                $ joice_camera()
            "Ir embora antes que piore":
                joice "Vai, corre! Leva meu guarda-chuva e me devolve um dia. Ou nem devolve, que eu tenho um rosa."
                return
    joice "Eu gosto da minha casa com esse barulho. Parece que a cidade tá fritando alguma coisa."
    # A luz acaba: a figura sai antes de a sala mudar, para não aparecer dobrada.
    $ cam25_sai(0)
    $ rw_audio_story = "joice_semana_5_apagao"
    $ rw_audio_ui("epilogo_interruptor")
    scene bg joice_sofa_apagao
    show expression joice_sprite("thinking") as joice at joice_enquadramento(), jc_no_escuro
    with None
    pause 0.6
    joice "Ih, acabou a luz, e meu celular tá sem bateria. Ilumina com o seu?"
    menu (tipo="conversa"):
        "Procurar uma vela com ela":
            hide joice
            with dissolve
            call jc_lanterna_jogo from _jc_joice_lanterna
            if not _return:
                scene bg joice_sofa_apagao
                show expression joice_sprite("thinking") as joice at joice_enquadramento(), jc_no_escuro
                with dissolve
                jump joice_espera_a_luz
        "Esperar a luz voltar no sofá":
            label joice_espera_a_luz:
                joice "Também serve. No escuro ninguém repara que a manta é de três crochês diferentes."
                "{i}Vocês ficam ouvindo a chuva. Vinte minutos depois, a geladeira volta a fazer barulho e a sala acende.{/i}"
                $ jc_passa_tempo(20)
                scene bg joice_sofa_chuva_noite
                show expression joice_sprite("neutral") as joice at joice_enquadramento()
                with dissolve
                "{i}Lá fora, a chuva vai virando pingo.{/i}"
                return
    scene bg joice_sofa_vela
    with dissolve
    show joice desenha_neutral at joice_enquadramento(), jc_na_vela
    with dissolve
    $ cam25_foco(0.42, 0.34, z=1.10, t=3.0)
    "{i}[NOME_JOICE] ajeita os joelhos, apoia o caderno neles e começa a riscar. Ela olha para a sala, olha para você. Para o papel, quase nunca.{/i}"
    joice "Não mexe. Tô desenhando a arara. Sua cara tá fazendo a sombra."
    joice "No claro eu apago tudo. No escuro não dá pra ver o erro, então ele fica. Acho que eu gosto mais assim."
    $ cam25_sai(1.6)
    "{i}Ela vira o caderno. A sala saiu torta, a vela saiu bonita, e a arara está de visita.{/i}"
    call screen jc_desenho_tela(em_cena=True)
    joice "A arara aceitou um café. Eu achei educado oferecer."
    $ jc_passa_tempo(30)
    "{i}Meia hora depois, a geladeira volta a fazer barulho e a sala acende. [NOME_JOICE] olha para a lâmpada como quem olha para uma visita que chegou cedo.{/i}"
    hide joice
    with dissolve
    scene bg joice_sofa_chuva_noite
    show expression joice_sprite("positive") as joice at joice_enquadramento()
    with dissolve
    joice "Deixa a vela acesa mais um pouco. Eu sei que a luz voltou, mas tava tão bom assim..."
    "{i}Lá fora, a chuva vai virando pingo.{/i}"
    return
