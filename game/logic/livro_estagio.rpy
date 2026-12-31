# O livro do estágio: falas que a pessoa guardou do Histórico, com uma nota se quiser.
# Não conta ponto, não tem total e nada na história depende dele.

init -1 python:
    # Lista do próprio Python, como aprendizagem_apoios: voltar no texto não apaga uma frase guardada.
    from builtins import list as _livro_lista, dict as _livro_dict

default rw_falas_marcadas = _livro_lista()

define LIVRO_NOTAS = (
    _("Esperar antes de perguntar de novo."),
    _("Contar isso para a equipe."),
    _("Rir disso no fim."),
    _("Ainda não entendi."),
)

init python:
    def _livro_ao_falar(entrada):
        # O identificador só existe enquanto a fala está em cena; o Histórico é aberto depois.
        entrada.rw_fala = renpy.get_translation_identifier()
        entrada.rw_semana = agenda_semana_visivel()
        entrada.rw_idioma = _preferences.language

    config.history_callbacks.append(_livro_ao_falar)

    def _livro_texto(entrada):
        return renpy.filter_text_tags(entrada.what, allow=[])

    def livro_indice(entrada):
        """Posição da fala do Histórico no livro, ou None."""
        fala, texto = getattr(entrada, "rw_fala", None), _livro_texto(entrada)
        idioma = getattr(entrada, "rw_idioma", None)
        for i, frase in enumerate(store.rw_falas_marcadas):
            # Em outro idioma o texto muda e o identificador fica. No mesmo idioma, o texto separa
            # as falas que variam com um valor interpolado.
            if frase["fala"] == fala and (frase["texto"] == texto or (fala and frase.get("idioma") != idioma)):
                return i
        return None

    def livro_trecho(texto):
        """Começo da fala para a leitura em voz distinguir um botão do outro."""
        palavras = texto.split()
        return (" ".join(palavras[:8]) + ("…" if len(palavras) > 8 else "")).replace("[", "[[")

    def livro_guardar(entrada):
        """Guarda a fala ou, se já estiver no livro, retira. Só falas de alguém."""
        i = livro_indice(entrada)
        if i is not None:
            store.rw_falas_marcadas.pop(i)
        elif entrada.who:
            semana = getattr(entrada, "rw_semana", agenda_semana_visivel())
            trabalho = AGENDA_SEMANA_TRABALHO.get(current_route(), {}).get(semana) if store.chosen_job else None
            store.rw_falas_marcadas.append(_livro_dict(
                fala=getattr(entrada, "rw_fala", None), quem=renpy.filter_text_tags(entrada.who, allow=[]),
                texto=_livro_texto(entrada), idioma=getattr(entrada, "rw_idioma", None), semana=semana, assunto=trabalho, nota=""))
        renpy.retain_after_load()
        renpy.restart_interaction()

    def livro_retirar(i):
        store.rw_falas_marcadas.pop(i)
        renpy.retain_after_load()
        renpy.restart_interaction()

    def livro_anotar(i, nota):
        store.rw_falas_marcadas[i]["nota"] = nota.strip()
        renpy.retain_after_load()
        renpy.restart_interaction()

    def livro_abrir_no_notebook():
        """O próximo notebook aberto cai nas frases. Uso: [Function(livro_abrir_no_notebook), ShowMenu("notebook_registros")]."""
        store.rw_notebook_lugar.update(aba="registros", pagina="frases", documento_id=None, mensagem_id=None, rolagem=0)


# Botão de cada fala no Histórico (use livro_marca(h, tam), dentro do for de history).
screen livro_marca(entrada, tam=26):
    if entrada.who:
        $ guardada = livro_indice(entrada) is not None
        $ de_quem = renpy.filter_text_tags(entrada.who, allow=[]) + ": " + livro_trecho(_livro_texto(entrada))
        textbutton (_("Guardada") if guardada else _("Guardar")):
            style "painel_botao"
            text_size tam
            # Embaixo do nome: ao lado, o texto teria de estreitar e as falas longas sairiam da linha.
            xalign 1.0
            bottom_margin 14
            padding (20, 8)
            selected_padding (48, 8, 14, 8)
            selected guardada
            alt (__("Guardar nas minhas frases") + ". " + de_quem)
            selected_alt (__("Guardada. Retirar das minhas frases") + ". " + de_quem)
            action Function(livro_guardar, entrada)


screen livro_frases(cores, estilo, tam):
    text _("Frases que eu guardei") style "caderno_texto" size (tam + 6) bold True
    if not rw_falas_marcadas:
        text _("No Histórico, toque em Guardar ao lado de uma fala. Ela aparece aqui.") style "caderno_texto" size tam id "livro_vazio"
    $ anterior = None
    for i, frase in enumerate(rw_falas_marcadas):
        $ cabeca = (__("Semana {n}, {assunto}").format(n=frase["semana"], assunto=__(frase["assunto"])) if frase["assunto"] else __("Semana {n}").format(n=frase["semana"]))
        if cabeca != anterior:
            text cabeca style "caderno_dica" size (tam - 4) substitute False
        $ anterior = cabeca
        frame:
            background pal_caixa("#fffdf5", "#e2dcc6", 2)
            padding (30, 20)
            xfill True
            vbox:
                spacing 10
                hbox:
                    spacing 30
                    vbox:
                        spacing 4
                        xsize 800
                        text ("“" + frase["texto"] + "”") style "caderno_texto" size tam substitute False id ("livro_frase_%d" % i)
                        text frase["quem"] style "caderno_dica" size (tam - 4) substitute False
                    if frase["nota"]:
                        text chat_texto_literal(frase["nota"]) style "caderno_texto" size tam italic True color "#8a3b12" xmaximum 420 substitute False id ("livro_nota_%d" % i)
                hbox:
                    spacing 12
                    textbutton (_("Mudar a nota") if frase["nota"] else _("Pôr uma nota")):
                        style (estilo + "_botao")
                        text_size (tam - 4)
                        id ("livro_anotar_%d" % i)
                        action Show("livro_nota", indice=i)
                    textbutton _("Retirar"):
                        style (estilo + "_botao")
                        text_size (tam - 4)
                        id ("livro_retirar_%d" % i)
                        alt (__("Retirar das minhas frases") + ". " + frase["quem"] + ": " + livro_trecho(frase["texto"]))
                        action Function(livro_retirar, i)


# Janela própria: enquanto a pessoa digita, o N e o Esc não chegam ao notebook.
screen livro_nota(indice):
    modal True
    zorder 130
    default nota = rw_falas_marcadas[indice]["nota"]
    $ tam = 34 if texto_maior_ativo() else 28
    key "game_menu" action Hide("livro_nota")
    add Solid("#000000b0")
    frame:
        background pal_caixa("#fffdf5", "#857c68")
        align (0.5, 0.5)
        xsize 1240
        padding (44, 36)
        vbox:
            spacing 20
            text _("Uma nota sua") style "caderno_texto" size (tam + 8) bold True
            text ("“" + rw_falas_marcadas[indice]["texto"] + "”") style "caderno_dica" size tam substitute False
            hbox:
                box_wrap True
                spacing 12
                box_wrap_spacing 12
                for n, pronta in enumerate(LIVRO_NOTAS):
                    textbutton __(pronta):
                        style "caderno_botao"
                        text_size (tam - 2)
                        id ("livro_pronta_%d" % n)
                        action [Function(livro_anotar, indice, __(pronta)), Hide("livro_nota")]
            text _("Ou escreva a sua:") style "caderno_dica" size (tam - 2)
            if teclado_virtual_ativo():
                textbutton (chat_texto_literal(nota).replace("[", "[[") or _("Toque aqui para escrever.")):
                    style "caderno_botao"
                    xfill True
                    text_size tam
                    id "livro_campo"
                    action Show("editor_toque", alvo=ScreenVariableInputValue("nota", default=False), titulo=_("Uma nota sua"), limite=90, excluir="")
            else:
                frame:
                    background pal_caixa("#ffffff", "#5c6b70")
                    padding (20, 14)
                    xfill True
                    input:
                        id "livro_campo"
                        value ScreenVariableInputValue("nota", returnable=False)
                        length 90
                        exclude ""
                        size tam
                        color "#202d33"
                        xmaximum 1100
            hbox:
                spacing 16
                textbutton _("Guardar a nota"):
                    style "caderno_principal"
                    text_size tam
                    id "livro_nota_guardar"
                    default_focus True
                    action [Function(livro_anotar, indice, nota), Hide("livro_nota")]
                textbutton _("Cancelar"):
                    style "caderno_botao"
                    text_size tam
                    id "livro_nota_cancelar"
                    action Hide("livro_nota")
