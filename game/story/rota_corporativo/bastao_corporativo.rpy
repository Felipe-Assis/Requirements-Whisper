# bastao_corporativo.rpy
# O último fim de tarde no 12º andar: dois avisos para quem ficar com a mesa.
# A rota só guarda os dois IDs, na ordem (rw_bastao_guardar). Dias depois, no epílogo, o Kauã conta o
# efeito do primeiro e o que fez falta: os textos ficam aqui, prontos para quem monta a conversa.

init python:
    # "arquivo" não tem "falta": é o último da ordem, e dois avisos nunca cobrem os três de cima.
    CO_BASTAO = {
        "modelo": {
            "aviso": _("Antes de reabrir chamado de senha, olhe o histórico. A rotina das 72 h deixa a descrição padrão."),
            "efeito": _("Achou a descrição padrão no histórico antes de reabrir um chamado de senha. Nem me chamou."),
            "falta": _("Reabriu três chamados de senha de uma vez. Aí abriu o histórico e viu que tinha sido a rotina.")},
        "manaus": {
            "aviso": _("No relatório de Manaus, a senha parece levar 73 horas. Confira o fuso."),
            "efeito": _("Viu 73 horas no relatório do Norte e foi direto no fuso. O [NOME_CO_LEGADO] ficou todo bobo."),
            "falta": _("Passou uma hora procurando o [NOME_CO_LEGADO] por causa daquela hora a mais.")},
        "espacos": {
            "aviso": _("No SGC, três espaços contam como descrição. Abra o chamado antes de acreditar em Resolvido."),
            "efeito": _("Abriu um Resolvido antigo do SGC e achou três espaços. Ligou pra pessoa antes de ela reclamar."),
            "falta": _("Acreditou num Resolvido do SGC, e eram três espaços. A pessoa ligou brava, mas deu tempo de arrumar.")},
        "arquivo": {
            "aviso": _("Achou uma regra velha no SGC? Passe na sala do arquivo antes de tirar. Leve café para o [NOME_CO_LEGADO]."),
            "efeito": _("Achou uma regra de 2012 e foi no arquivo antes de tirar. Voltou com poeira na manga e com o motivo.")},
    }
    CO_BASTAO_ORDEM = ("modelo", "manaus", "espacos", "arquivo")

    def co_bastao_faltou():
        """O aviso que fez falta: o primeiro da lista que não foi para o bilhete. None sem bilhete."""
        dados = rw_bastao_avisos.get("corporativo", ())
        return next((c for c in CO_BASTAO_ORDEM if c not in dados), None) if dados else None

    def co_bastao_frase():
        """Uma frase para o resumo do final, sem nota. Vazia para quem não deixou o bilhete."""
        dados = rw_bastao_avisos.get("corporativo", ())
        curtos = {"modelo": __("os chamados de senha"), "manaus": __("a hora de Manaus"),
                  "espacos": __("os três espaços"), "arquivo": __("as regras velhas do SGC")}
        return __("Na sua mesa ficou um bilhete sobre {a} e {b}.").format(a=curtos[dados[0]], b=curtos[dados[1]]) if dados else ""

    def co_bastao_marcar(aviso):
        lista = store.co_bastao_rascunho
        store.co_bastao_rascunho = [a for a in lista if a != aviso] if aviso in lista else (lista + [aviso])[:2]

    def co_bastao_alt(aviso):
        lista = store.co_bastao_rascunho
        lugar = "" if aviso not in lista else __("Primeiro aviso. ") if lista[0] == aviso else __("Segundo aviso. ")
        return lugar + renpy.substitute(__(CO_BASTAO[aviso]["aviso"]))

# O papel ainda na mão, na ordem. Fica no save: quem salva no meio volta com ele escrito.
default co_bastao_rascunho = []

screen co_bastao_bilhete():
    modal True
    zorder 60
    $ escolhidos = co_bastao_rascunho
    $ tam = 32 if texto_maior_ativo() else 27
    add Solid("#05080bb8")
    frame:
        style "nb_painel"
        pos (90, 110)
        xsize 1080
        padding (44, 34)
        vbox:
            spacing 16
            text _("Para quem chegar na segunda") style "nb_titulo"
            text _("Escolha dois avisos. O primeiro fica em cima.") style "nb_dica" size tam
            for i, aviso in enumerate(CO_BASTAO_ORDEM):
                textbutton CO_BASTAO[aviso]["aviso"]:
                    id ("co_bastao_" + aviso)
                    style "painel_botao"
                    xfill True
                    text_size tam
                    text_xmaximum 900
                    selected (aviso in escolhidos)
                    sensitive (aviso in escolhidos or len(escolhidos) < 2)
                    default_focus (i == 0)
                    action Function(ui_manter_tela, co_bastao_marcar, aviso)
                    alt co_bastao_alt(aviso)
    fixed:
        pos (1250, 110)
        xysize (580, 660)
        at Transform(rotate=2.0, rotate_pad=False)
        frame:
            background pal_caixa("#fffcf4", "#5e5444", 3)
            padding (34, 34)
            xysize (580, 660)
            vbox:
                spacing 24
                text _("Oi! Esta mesa era minha.") style "nb_documento_titulo" size (tam + 5)
                for aviso in escolhidos:
                    text CO_BASTAO[aviso]["aviso"] style "nb_documento_texto" size tam xmaximum 510
    textbutton _("Colar no monitor"):
        id "co_bastao_colar"
        style "painel_principal"
        text_size (tam + 3)
        pos (1250, 850)
        sensitive (len(escolhidos) == 2)
        action Return(list(escolhidos))

label co_18_sua_mesa:
    $ set_time(18, 40)
    $ cam25_corta()
    scene bg compasso_escritorio_telas_poente
    show co_dev mesa_neutral at corp_mesa(1010, 230, 0.44)
    with fade
    $ corp_foco(0.70, 1.12, t=4.0)
    "{i}Vinte para as sete, no décimo segundo andar. A sua mesa já está vazia. Sobraram o monitor e um bloco de papel.{/i}"
    $ corp_foco("co_dev", 1.14, t=2.0)
    co_dev "Segunda que vem chega gente nova pra essa mesa. Deixa uns avisos aí. Dois, que papel comprido ninguém lê."
    $ cam25_sai(0)
    $ co_bastao_rascunho = []
    window hide
    call screen co_bastao_bilhete
    window auto
    $ rw_bastao_guardar(_return[0], _return[1])
    $ rw_audio_sfx("paper_handle")
    "{i}Você cola o papel no monitor. [NOME_CO_DEV] lê de longe e faz que sim com a cabeça.{/i}"
    if co_placa_kaua:
        show co_legado thinking at corp_pos(600, 0.52)
        with dissolve
        $ corp_foco(0.27, 1.16, t=2.4, desfoque=0)
        "{i}Na saída, [NOME_CO_LEGADO] para na frente do quadro dourado e lê a plaquinha duas vezes.{/i}"
        show co_legado neutral at corp_pos(600, 0.52)
        co_legado "Eu pedi placa. Não pedi que ficasse bom."
        $ corp_foco("co_dev", 1.12, t=1.6)
        co_dev "Vou considerar elogio."
        hide co_legado
    hide co_dev
    with dissolve
    $ cam25_sai()
    return
