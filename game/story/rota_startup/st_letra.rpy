# J12: a frase de ajuda do Excluir, montada com pedaços prontos. A Bia faz o que está escrito e só o que
# está escrito; é a graça, e ela sabe disso. Trocar um pedaço e mandar de novo não custa nada.
default st_letra = None

init python:
    ST_LETRA_PEDACOS = {
        "onde": (_("toque no gasto."), _("toque na lixeira ao lado do gasto.")),
        "qual": (_("(não falar do recibo repetido)"), _("Se o mesmo recibo aparecer duas vezes, escolha o de baixo.")),
        "fim": (_("(parar por aqui)"), _("Depois, confirme em Excluir.")),
    }
    # Onde o dedo para: no gasto que a frase mandou tocar, entre as duas lixeiras ou ao lado do Excluir da pergunta.
    ST_LETRA_DEDO = {"AL-17": ((1330, 357), (1330, 372)), "AL-18": ((1330, 446), (1330, 490)),
                     "lixeira": ((1828, 402), (1828, 430)), "pergunta": ((1800, 742), (1800, 764))}

    def st_letra_por(parte, valor):
        store.st_letra = dict(st_letra or dict(onde=0, qual=0, fim=0, lida=None, mexeu=False), **{parte: valor, "mexeu": False})

    def st_letra_ler():
        """A Bia leu esta versão. Enquanto você troca um pedaço, continua valendo a última que ela leu."""
        store.st_letra = dict(st_letra, lida={p: st_letra[p] for p in ST_LETRA_PEDACOS}, mexeu=False)

    def st_letra_mexer(uso, fase, acao, valor=None):
        """O celular está na mão da Bia. Quem toca nele no lugar dela ouve um protesto."""
        store.st_letra = dict(st_letra, mexeu=True)
        return False

    def st_letra_frase(versao=None):
        versao = versao or st_letra
        partes = [__("Para apagar um gasto,") + " " + __(ST_LETRA_PEDACOS["onde"][versao["onde"]])]
        partes += [__(ST_LETRA_PEDACOS[p][1]) for p in ("qual", "fim") if versao[p]]
        return " ".join(partes)

    def st_letra_resultado():
        """(onde o dedo para, o que a Bia diz, chegou ao fim)"""
        if not st_letra["onde"]:
            if st_letra["qual"]:
                return "AL-18", _("Toquei no almoço de baixo e ele ficou marcado, bonito. Tá, e agora eu faço o quê? Aqui não diz."), False
            return "AL-17", _("Toquei no gasto e ele ficou marcado, bonito. Tá, e agora eu faço o quê? Aqui não diz."), False
        if not st_letra["qual"]:
            return "lixeira", _("Achei a lixeira! Só que o almoço repetido tem duas, e a frase não diz qual. Tô com o dedo parado aqui."), False
        if not st_letra["fim"]:
            return "pergunta", _("Toquei na de baixo e ele perguntou se eu quero mesmo apagar. E agora? Sua frase acabou aqui, vou esperar."), False
        return None, _("Apagou o de baixo. Oitenta reais, certinho! E olha que eu li com o celular numa mão e a outra segurando a barra."), True

    def st_letra_vista():
        fase = dict(linhas=st_amostra_granago("bia"), versao="B", acoes=("abrir", "cancelar", "confirmar", "desfazer"),
                    ordem=("total", "lancamentos"), patch="confirmar", reenvio_unico=True)
        uso = app_st_inicio(fase)
        dedo, _fala, pronto = st_letra_resultado()
        if dedo in ("AL-17", "AL-18"):
            uso["aberto"] = dedo
        elif dedo == "pergunta":
            app_st_operar(uso, fase, "abrir", "AL-18")
        elif pronto:
            app_st_operar(uso, fase, "abrir", "AL-18")
            app_st_operar(uso, fase, "confirmar")
        return st_vista_granago("st_letra", fase, _("Cópia com a ajuda"), "frasco", st_letra_mexer, uso)

    def st_letra_documentos():
        if not st_letra or not st_letra["lida"]:
            return []
        return [{"id": "st_doc_ajuda", "titulo": _("Como apagar um gasto"), "origem": _("Ajuda do GranaGo, semana 8"),
                 "estado": _("Lida pela Bia no ponto de ônibus"), "corpo": st_letra_frase(st_letra["lida"])}]

    ST_DOCUMENTOS.append(st_letra_documentos)


# Quarta, fim da tarde, no casarão.
label st_letra_escreve:
    $ renpy.dynamic("rw_audio_activity")
    $ st_letra_por("onde", 0)
    $ time_at_least(17, 10)
    $ cam25_sai(0)
    scene bg startup_coworking_janela
    show st_mentora neutral at planos_posicao(left_zoom)
    with (fade if im_animacoes_ligadas() else None)
    if st_plantao and st_plantao["decisao"] == "desligar":
        st_mentora "O botão continua desligado. Vamos aproveitar a cópia de teste pra ver se a ajuda explica como apagar um gasto?"
    else:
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
            for parte, titulo in (("onde", _("Para apagar um gasto,")), ("qual", _("E o recibo repetido?")), ("fim", _("E quando o app perguntar?"))):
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
