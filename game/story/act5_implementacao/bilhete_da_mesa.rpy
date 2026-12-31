# J14: na última tarde, dois avisos para quem ficar com a sua mesa.
# A rota só guarda os dois IDs, na ordem (rw_bastao_guardar). Dias depois, no epílogo, a Emily conta o
# efeito do primeiro e o que fez falta. Os textos ficam aqui, para quem monta aquela conversa.
# O que está marcado antes de colar. Fica no store para sobreviver a um save no meio.
default sa_bastao_escolhidos = []

init python:
    SA_BASTAO = {
        "sem_cpf": {
            "aviso": _("Chegou alguém sem CPF? Pergunte na recepção antes de mexer no cadastro. Ninguém inventa número."),
            "efeito": _("Apareceu um cadastro sem CPF, e quem ficou na sua mesa atravessou a praça e foi perguntar na recepção."),
            "falta": _("Travou num cadastro sem CPF e quase pôs um número qualquer. Aí foi na recepção perguntar. Demorou, mas deu certo.")},
        "rascunho": {
            "aviso": _("Caiu a rede? O rascunho volta. Confira a última resposta, que ela pode vir cortada."),
            "efeito": _("A rede caiu num teste. Foi direto na última resposta, e era ela mesma que tinha vindo cortada."),
            "falta": _("Viu uma resposta cortada e passou a manhã atrás de defeito. A [NOME_DOUTORA_2] explicou: é só perguntar de novo.")},
        "mil": {
            "aviso": _("Mexeu no cadastro? Teste com mais de mil fichas. Com dez, tudo passa."),
            "efeito": _("Mudou o cadastro e rodou com mil e uma fichas antes de subir. O [NOME_DEVELOPER_TEST] ficou todo bobo."),
            "falta": _("Mudou o cadastro e testou com dez fichas. O [NOME_DEVELOPER_TEST] perguntou das outras mil. Rodou tudo de novo.")},
        "plantao": {
            "aviso": _("Vai atualizar o sistema? Ligue antes para a [NOME_DOUTORA_1] e pergunte do plantão."),
            "efeito": _("Ligou pra [NOME_DOUTORA_1] antes de atualizar. Era dia de plantão, e deixaram pro dia seguinte."),
            "falta": _("Marcou a atualização sem perguntar do plantão. A [NOME_DOUTORA_1] ligou, e mudaram o dia a tempo.")},
    }
    SA_BASTAO_ORDEM = ("sem_cpf", "rascunho", "mil", "plantao")

    def sa_bastao_marcar(aviso):
        """Marca ou desmarca. Quem foi marcado primeiro fica em cima."""
        marcados = store.sa_bastao_escolhidos
        store.sa_bastao_escolhidos = [a for a in marcados if a != aviso] if aviso in marcados else marcados + [aviso]

    def sa_bastao_faltou():
        """O aviso que fez falta: o primeiro da lista que ficou fora do bilhete. None sem bilhete."""
        dados = rw_bastao_avisos.get("saude", ())
        return next((c for c in SA_BASTAO_ORDEM if c not in dados), None) if dados else None

    def sa_bastao_frase():
        """Uma frase para o resumo do final, sem nota. Vazia para quem não deixou o bilhete."""
        dados = rw_bastao_avisos.get("saude", ())
        curtos = {"sem_cpf": __("quem chega sem CPF"), "rascunho": __("a resposta que volta cortada"),
                  "mil": __("o teste com mais de mil fichas"), "plantao": __("os dias de plantão")}
        return __("Na sua mesa ficou um bilhete sobre {a} e {b}.").format(a=curtos[dados[0]], b=curtos[dados[1]]) if dados else ""

screen sa_bastao_bilhete():
    modal True
    zorder 60
    $ escolhidos = sa_bastao_escolhidos
    $ tam = 32 if texto_maior_ativo() else 27
    add Solid("#05080bb8")
    frame:
        style "nb_painel"
        pos (90, 110)
        xysize (1080, 850)
        padding (44, 34)
        vbox:
            spacing 16
            text _("Para quem chegar na segunda") style "nb_titulo"
            text _("Escolha dois avisos. O primeiro fica em cima.") style "nb_dica" size tam
            for i, aviso in enumerate(SA_BASTAO_ORDEM):
                textbutton SA_BASTAO[aviso]["aviso"]:
                    id ("sa_bastao_" + aviso)
                    style "painel_botao"
                    xfill True
                    text_size tam
                    text_xmaximum 900
                    selected (aviso in escolhidos)
                    sensitive (aviso in escolhidos or len(escolhidos) < 2)
                    default_focus (i == 0)
                    action Function(ui_manter_tela, sa_bastao_marcar, aviso)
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
                    text SA_BASTAO[aviso]["aviso"] style "nb_documento_texto" size tam xmaximum 510
    textbutton _("Colar no monitor"):
        id "sa_bastao_colar"
        style "painel_principal"
        text_size (tam + 3)
        pos (1250, 850)
        sensitive (len(escolhidos) == 2)
        action Return(list(escolhidos))

label sa_bilhete_da_mesa:
    if rw_bastao_ler():
        return
    $ time_at_least(17, 20)
    $ cam25_corta()
    scene bg escritorio_tarde_bancada
    # Com x, o lugar é o de quem está de pé atrás da bancada, e não o da cadeira.
    show developer_requirements neutral at sa_lugar(left_zoom, x=760)
    with corte_com_gente
    $ cam25_foco(0.62, 0.42, 1.08, t=4.0)
    "{i}Vocês atravessam a praça para buscar o que ficou. Na sua mesa sobraram o monitor e um bloco de papel.{/i}"
    $ cam25_foco(0.32, 0.36, 1.14, t=2.0)
    developer_requirements "Segunda chega gente pra essa mesa. O que você queria que tivessem te contado no primeiro dia?"
    developer_requirements "Escreve dois avisos. No terceiro a pessoa já tá olhando pro celular."
    $ cam25_sai(0)
    window hide
    call screen sa_bastao_bilhete
    window auto
    $ rw_bastao_guardar(_return[0], _return[1])
    $ rw_audio_sfx("paper_handle")
    "{i}Você cola o papel no monitor. [NOME_DEVELOPER_REQUIREMENTS] ajeita uma ponta que soltou.{/i}"
    show developer_requirements positive at sa_lugar(left_zoom, x=760)
    developer_requirements "Assim, ó. Do jeito que você falou, sem resumir."
    hide developer_requirements
    with dissolve
    return
