# bastao_depois.rpy
# -------------------------------
# O BILHETE, DIAS DEPOIS (J14): quem ficou na empresa conta o que os dois avisos fizeram
# -------------------------------
# Só existe para quem deixou o papel na mesa (rw_bastao_guardar). O primeiro aviso mostra o efeito; o
# segundo desta conversa é o que ficou fora do papel e fez falta. Os textos moram com cada rota.
# Sem nota, sem ponto de amizade.

init 2 python:
    BASTAO_VOZ = {
        "startup": {"quem": "st_mentora", "bg": "startup_coworking_manha",
            "abre": _("Seu papel ainda tá no monitor. Quem ficou com a sua mesa não deixa ninguém tirar."),
            "fecha": _("Já escreveu isso embaixo do seu."),
            "respostas": (_("Já está na segunda folha!"), _("Falei. A resposta foi um joinha e um suspiro 🙂"))},
        "saude": {"quem": "developer_requirements", "bg": "escritorio_interior_manha",
            "abre": _("Seu papel continua colado aqui, viu? Já arrumei aquela ponta duas vezes."),
            "fecha": _("Aí pegou a caneta e escreveu embaixo do seu."),
            "respostas": (_("Mando, sim! Do jeito que vai, falta pouco."), _("Falei agora. Acho que ajudou, porque parou de pedir desculpa 😅"))},
        "corporativo": {"quem": "co_dev", "bg": "compasso_escritorio_manha",
            "abre": _("teu papel tá no monitor até hoje. o Jorge passou fita em volta"),
            "junta": "\n", "fecha": _("aí escreveu embaixo do teu, com a letra pequenininha"),
            "respostas": (_("mando. mas vai precisar de outro monitor kkk"), _("falei. respondeu “o meu ainda não passou” kkk"))},
    }
    BASTAO_RESPOSTAS = (_("Me manda uma foto do papel quando encher."), _("Fala que o primeiro dia passa."))

    def bastao_conta(rota=None):
        """O que a conversa usa, ou None sem bilhete: dois avisos do papel, o efeito do primeiro e o que faltou."""
        rota = rota or current_route()
        dados = rw_bastao_avisos.get(rota, ())
        if len(dados) != 2:
            return None
        if rota == "startup":
            avisos, depois = getattr(store, "ST_BASTAO", None), getattr(store, "ST_BASTAO_DEPOIS", None)
            if not avisos or not depois:
                return None
            falta = next(a for a in avisos if a not in dados)
            aviso, efeito, faltou = avisos.get, depois[dados[0]][0], depois[falta][1]
        else:
            textos = getattr(store, {"saude": "SA_BASTAO", "corporativo": "CO_BASTAO"}[rota], None)
            if not textos:
                return None
            falta = getattr(store, {"saude": "sa_bastao_faltou", "corporativo": "co_bastao_faltou"}[rota])()
            aviso = lambda a: textos[a]["aviso"]
            efeito, faltou = textos[dados[0]]["efeito"], textos[falta]["falta"]
        return {"avisos": [finais_txt(aviso(a)) for a in dados], "efeito": finais_txt(efeito),
                "faltou": finais_txt(faltou), "novo": finais_txt(aviso(falta))}

    def bastao_resumo():
        """Uma frase para o quadro do que a partida guardou. Vazia sem bilhete."""
        conta = bastao_conta()
        return [__("No monitor da sua mesa ficaram dois avisos. O de cima: “{aviso}”").format(aviso=conta["avisos"][0])] if conta else []

    def bastao_mensagens():
        conta, voz = bastao_conta(), BASTAO_VOZ[current_route()]
        return [__(voz["abre"]), "“%s”\n%s" % (conta["avisos"][0], conta["efeito"]), conta["faltou"] + voz.get("junta", " ") + __(voz["fecha"])]

    def bastao_chegar():
        quem = BASTAO_VOZ[current_route()]["quem"]
        for i, texto in enumerate(bastao_mensagens()):
            conversa_entregar(quem, "bastao:%d" % i, quem, texto, lida=True)
            advance_minutes(1)

    def bastao_responder(i):
        voz = BASTAO_VOZ[current_route()]
        conversa_entregar(voz["quem"], "bastao:minha", "user", __(BASTAO_RESPOSTAS[i]), lida=True)
        advance_minutes(1)
        conversa_entregar(voz["quem"], "bastao:volta", voz["quem"], __(voz["respostas"][i]), lida=True)

label bastao_dias_depois:
    if not bastao_conta():
        return
    $ renpy.dynamic("bd_quem", "bd_relogio")
    $ bd_quem = BASTAO_VOZ[current_route()]["quem"]
    $ bd_relogio = (game_hour, game_minute, show_clock)
    $ curta_voltou = True
    $ show_clock = False
    $ set_time(19, 28)
    scene bg quarto_noite
    show screen epi_parede
    with fade
    $ rw_audio_sfx("cell_vibration")
    $ bd_nome = im_nome(bd_quem)
    "{i}Dias depois, o celular vibra no criado-mudo. Mensagem de [bd_nome].{/i}"
    $ bastao_chegar()
    window hide
    call screen bastao_conversa(bd_quem)
    if _return in ("r0", "r1"):
        $ rw_audio_ui("message_send")
        $ bastao_responder(0 if _return == "r0" else 1)
        call screen curta_conversa(bd_quem)
    hide screen epi_parede
    $ renpy.scene()
    $ renpy.show("bg " + BASTAO_VOZ[current_route()]["bg"])
    show screen bastao_papel
    with fade
    window auto
    "{i}No monitor da mesa que era sua, o papel ganhou mais uma linha.{/i}"
    "{i}Você deixou dois avisos. Agora são três.{/i}"
    hide screen bastao_papel
    $ game_hour, game_minute, show_clock = bd_relogio
    scene bg quarto_noite
    show epi_escuro
    with fade
    return

default bd_nome = ""

screen bastao_conversa(cid):
    modal True
    zorder 110
    $ mensagens = conversa_mensagens(cid)
    $ tam = 30 if texto_maior_ativo() else 25
    use celular_moldura(im_nome(cid), cor=cel_cor(), fundo="#e8ecec", voltar=_("Fechar"), voltar_acao=Return("fechar"), voltar_id="bastao_fechar"):
        vbox:
            pos (18, 14)
            spacing 14
            viewport:
                id "bastao_lista"
                xysize (580, 560 if texto_maior_ativo() else 600)
                yinitial 1.0
                mousewheel True
                draggable True
                pagekeys True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vbox:
                    xsize 560
                    spacing 12
                    for i, m in enumerate(mensagens):
                        use chat_balao(m, i, mensagens, tam)
            text _("Responder") style "cel_escuro" size (tam - 4) bold True
            for i, texto in enumerate(BASTAO_RESPOSTAS):
                textbutton __(texto):
                    style "cel_folha_botao"
                    background rw_placa("#ffffff", cel_cor())
                    id ("bastao_resposta_%d" % i)
                    xsize 572
                    text_size tam
                    text_xalign 0.0
                    text_textalign 0.0
                    default_focus (i == 0)
                    action Return("r%d" % i)

screen bastao_papel():
    zorder 5
    $ conta = bastao_conta()
    $ tam = epi_tam(29)
    if conta:
        add Solid("#05080b77")
        frame:
            background pal_caixa("#fffcf4", "#5e5444", 3)
            padding (48, 38)
            xsize 860
            anchor (0.5, 0.0)
            pos (960, 60)
            at Transform(rotate=-1.0, rotate_pad=False)
            vbox:
                spacing 22
                text _("Oi! Esta mesa era minha.") style "nb_documento_titulo" size (tam + 5)
                for aviso in conta["avisos"]:
                    text aviso style "nb_documento_texto" size tam xmaximum 760 substitute False
                text conta["novo"] style "nb_documento_texto" size tam italic True color "#8a3b12" xmaximum 760 substitute False id "bastao_papel_novo"
                text _("Aprendi na terça.") style "nb_documento_texto" size tam italic True color "#8a3b12"
