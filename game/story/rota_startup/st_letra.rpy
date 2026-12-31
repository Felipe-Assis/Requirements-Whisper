# J12: a frase de ajuda do Excluir, montada com pedaços prontos. A Bia faz o que está escrito e só o que
# está escrito; é a graça, e ela sabe disso. Trocar um pedaço e mandar de novo não custa nada.
default st_letra = None

init python:
    ST_LETRA_PEDACOS = {
        "onde": (_("toque no gasto."), _("toque na lixeira ao lado do gasto.")),
        "qual": (_("(não falar de gastos iguais)"), _("Se houver dois iguais, escolha o de baixo.")),
        "fim": (_("(parar por aqui)"), _("Depois, confirme em Excluir.")),
    }
    # Na segunda linha da lista, que desce no texto maior.
    ST_LETRA_DEDO = {"gasto": ((1640, 470), (1640, 514)), "lixeira": ((1852, 477), (1854, 521)), "pergunta": ((1724, 885), (1724, 885))}

    def st_letra_por(parte, valor):
        store.st_letra = dict(st_letra or dict(onde=0, qual=0, fim=0, lida=False, mexeu=False), **{parte: valor, "mexeu": False})

    def st_letra_ler(lida=True):
        store.st_letra = dict(st_letra, lida=lida, mexeu=False)

    def st_letra_mexer(uso, fase, acao, valor=None):
        """O celular está na mão da Bia. Quem toca nele no lugar dela ouve um protesto."""
        store.st_letra = dict(st_letra, mexeu=True)
        return False

    def st_letra_frase():
        partes = [__("Para apagar um gasto,") + " " + __(ST_LETRA_PEDACOS["onde"][st_letra["onde"]])]
        partes += [__(ST_LETRA_PEDACOS[p][1]) for p in ("qual", "fim") if st_letra[p]]
        return " ".join(partes)

    def st_letra_resultado():
        """(onde o dedo para, o que a Bia diz, chegou ao fim)"""
        if not st_letra["onde"]:
            return "gasto", _("Toquei no gasto. Abriu o almoço, bonito, com a hora e tudo. E agora? Não diz."), False
        if not st_letra["qual"]:
            return "lixeira", _("Achei a lixeira! Achei duas, na verdade. A frase não diz qual almoço, então eu tô com o dedo parado aqui."), False
        if not st_letra["fim"]:
            return "pergunta", _("Toquei na de baixo, e ele perguntou se eu quero mesmo. A frase acabou antes. Eu espero."), False
        return None, _("Apagou o de baixo. Oitenta reais, certinho! E olha que eu li com uma mão só, segurando a barra."), True

    def st_letra_vista():
        fase = dict(linhas=st_amostra_granago("bia"), versao="B", acoes=("abrir", "cancelar", "confirmar", "desfazer"),
                    ordem=("total", "lancamentos"), patch="confirmar", reenvio_unico=True)
        uso = app_st_inicio(fase)
        dedo, _fala, pronto = st_letra_resultado()
        if dedo == "gasto":
            uso["aberto"] = "AL-17"
        elif dedo == "pergunta":
            app_st_operar(uso, fase, "abrir", "AL-18")
        elif pronto:
            app_st_operar(uso, fase, "abrir", "AL-18")
            app_st_operar(uso, fase, "confirmar")
        return st_vista_granago("st_letra", fase, _("Cópia com a ajuda"), "frasco", st_letra_mexer, uso)

    def st_letra_documentos():
        if not st_letra or not st_letra.get("lida"):
            return []
        return [{"id": "st_doc_ajuda", "titulo": _("Como apagar um gasto"), "origem": _("Ajuda do GranaGo, semana 8"),
                 "estado": _("Lida pela Bia no ponto de ônibus"), "corpo": st_letra_frase()}]

    ST_DOCUMENTOS.append(st_letra_documentos)


# Quarta, fim da tarde, no casarão.
label st_letra_escreve:
    $ renpy.dynamic("rw_audio_activity")
    $ st_letra_por("onde", 0)
    $ time_at_least(17, 10)
    $ cam25_sai(0)
    scene bg startup_coworking_janela_tarde
    show st_mentora neutral at planos_posicao(left_zoom)
    with (fade if im_animacoes_ligadas() else None)
    st_mentora "Falta a página de ajuda. Uma frase só, dizendo como apaga um gasto."
    st_mentora "A Bia vai ler no ponto de ônibus, com uma mão. Ela me prometeu fazer só o que estiver escrito."
    $ rw_audio_activity = True
    window hide
    call screen st_letra_monta
    window auto
    $ rw_audio_activity = False
    $ advance_minutes(10)
    st_mentora "Mandei na cópia de teste. À noite ela te mostra."
    hide st_mentora
    with dissolve
    return

# Continua a conversa do ponto: a cena já tem a Bia à esquerda.
label st_letra_ponto:
    if not st_letra:
        return
    $ renpy.dynamic("rw_audio_activity", "_st_pronto")
    show st_estudante base_positive at planos_posicao(left_zoom)
    st_estudante "Ah, e chegou a cópia com a sua ajuda! Eu vou fazer só o que tá escrito, hein? Nem uma vírgula a mais."
    $ rw_audio_activity = True
    window hide
    $ st_letra_ler()

label st_letra_ponto.tenta:
    call screen st_letra_bia
    if _return == "trocar":
        call screen st_letra_monta
        $ st_letra_ler()
        jump st_letra_ponto.tenta
    window auto
    $ rw_audio_activity = False
    $ _st_pronto = st_letra_resultado()[2]
    if _st_pronto:
        st_estudante "Essa eu consigo explicar pra minha mãe. Pode publicar!"
    else:
        st_estudante "Deixa assim que eu completo pra Tainá: escrevo embaixo onde eu parei. Amanhã ela arruma."
    return


screen st_letra_monta():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ tam = 34 if texto_maior_ativo() else 29
    add Solid("#080b1280")
    frame:
        style "doc_painel"
        align (0.5, 0.4)
        xsize 1360
        vbox:
            spacing 20
            text _("Como apagar um gasto") style "doc_titulo"
            frame:
                style "doc_margem"
                ysize (168 if texto_maior_ativo() else 140)
                text st_letra_frase() style "doc_texto" size (tam + 3) id "st_letra_frase"
            for parte, titulo in (("onde", _("Para apagar um gasto,")), ("qual", _("E os gastos iguais?")), ("fim", _("E quando o app perguntar?"))):
                text titulo style "doc_secao" size tam
                hbox:
                    spacing 16
                    for i, texto in enumerate(ST_LETRA_PEDACOS[parte]):
                        textbutton (("✓ " if st_letra[parte] == i else "") + __(texto)):
                            style "doc_botao"
                            text_size tam
                            xsize 616
                            id "st_letra_%s_%d" % (parte, i)
                            default_focus (parte == "onde" and i == 0)
                            selected (st_letra[parte] == i)
                            action Function(ui_manter_tela, st_letra_por, parte, i)
            textbutton _("Mandar para a Bia") style "doc_botao" text_size tam xalign 1.0 id "st_letra_mandar" action Return("mandou")

screen st_letra_bia():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    $ tam = 32 if texto_maior_ativo() else 27
    $ vista = st_letra_vista()
    $ dedo, fala, pronto = st_letra_resultado()
    frame:
        style "doc_folha"
        pos (590, 40)
        xsize 630
        vbox:
            spacing 8
            text _("Sua frase") style "doc_secao" size tam
            text st_letra_frase() style "doc_texto" size (tam + 2) id "st_letra_lida"
    fixed:
        pos ST_APARELHO
        xysize (646, 1042)
        use celular_moldura(_("GranaGo"), APP_CORES["startup"]["cor"], sub=__(vista["lado"]["rotulo"]), fundo=APP_CORES["startup"]["papel"], voltar=_("Celular da Bia"), voltar_acao=app_toque(vista, st_letra_mexer, "voltar"), voltar_id="st_letra_aparelho", veu=False):
            use app_granago(vista, tam)
    if dedo:
        # O dedo é desenho: a fala diz a mesma coisa para quem não vê a tela.
        add rw_icone("circulo", "#0b0f14", 104, alpha=0.55) pos ST_LETRA_DEDO[dedo][texto_maior_ativo()] anchor (0.5, 0.5)
        add rw_icone("circulo", "#ffd9b8", 84, alpha=0.75) pos ST_LETRA_DEDO[dedo][texto_maior_ativo()] anchor (0.5, 0.5)
    use st_fala_ao_lado("st_estudante", _("Ei, quem toca sou eu! Você escreve, eu obedeço.") if st_letra["mexeu"] else fala, _("Deixar assim"), Return("ficou"), "st_letra_ficar", (_("Trocar um pedaço"), Return("trocar"), "st_letra_trocar"))
