# tutorial_guiado.rpy
# -------------------------------
# GUIA DE USO NAS TELAS REAIS (abertura e "Rever guia")
# -------------------------------
# Só apresentação. Cada etapa tem uma frase e um alvo: a tela real
# (Mochila, celular, notebook) fica visível por baixo, e uma camada modal
# por cima recebe os botões. Por isso nada do guia entrega item, amizade,
# contato nem minutos: os cliques não chegam às telas reais.
# - "Pular guia" fica sempre visível; Esc também pula.
# - A prévia de contato é ilustrativa e identificada; não existe contato novo.
# - Pelas Preferências o guia roda em contexto novo (tutorial_rever_acao): o
#   motor descarta qualquer mudança de variável ao sair.

init 2 python:
    # tela: tela real mostrada por baixo (ou None). alvo: (x, y, largura, altura).
    TUTORIAL_PASSOS = [
        {"id": "mochila", "tela": None, "alvo": (16, 10, 80, 80),
         "titulo": _("A Mochila"),
         "texto": _("A Mochila fica no canto superior esquerdo e guarda o que você leva com você.")},
        {"id": "kit", "tela": "inventory_screen", "alvo": (410, 165, 1110, 235),
         "titulo": _("O seu kit"),
         "texto": _("Aqui aparecem os objetos que você já tem, como notebook, celular e caneta.")},
        {"id": "celular", "tela": "celular_inicio", "alvo": None,
         "titulo": _("O celular"),
         "texto": _("O celular abre na tela de início: ali ficam as conversas, o mapa, a agenda, as notas e as pessoas que você for conhecendo.")},
        {"id": "disponibilidade", "tela": None, "alvo": None,
         "titulo": _("Quem está disponível"),
         "texto": _("Você só manda mensagem a quem está longe: quem está na mesma sala aparece como indisponível.")},
        {"id": "notebook", "tela": "notebook_registros", "alvo": None,
         "titulo": _("O notebook"),
         "texto": _("O notebook guarda registros, documentos e mensagens do seu projeto.")},
        {"id": "retorno", "tela": None, "alvo": (16, 10, 80, 80),
         "titulo": _("Voltar à história"),
         "texto": _("Na Mochila, no celular ou no notebook, Esc fecha a tela atual; para rever este guia, vá às Preferências.")},
    ]
    TUTORIAL_TELAS_REAIS = ("inventory_screen", "celular_inicio", "notebook_registros")

    def tutorial_preparar(indice):
        # Mostra só a tela real da etapa; as outras saem.
        tela = TUTORIAL_PASSOS[indice]["tela"]
        for nome in TUTORIAL_TELAS_REAIS:
            if nome != tela and renpy.get_screen(nome):
                renpy.hide_screen(nome)
        if tela and not renpy.get_screen(tela):
            renpy.show_screen(tela)

    def tutorial_limpar():
        for nome in TUTORIAL_TELAS_REAIS:
            renpy.hide_screen(nome)

    def tutorial_rever_acao():
        # Preferências: contexto novo, sem efeitos na partida.
        if store.main_menu:
            return
        renpy.call_in_new_context("tutorial_guiado", True)


# Faixas escuras em volta do alvo (o alvo fica em destaque, sem escurecer).
screen tutorial_foco(x, y, w, h):
    $ cor = "#000000a8"
    add Solid(cor) pos (0, 0) xysize (1920, y)
    add Solid(cor) pos (0, y + h) xysize (1920, 1080 - y - h)
    add Solid(cor) pos (0, y) xysize (x, h)
    add Solid(cor) pos (x + w, y) xysize (1920 - x - w, h)
    # Moldura do alvo: quatro lados na cor de destaque.
    add Solid("#99ccff") pos (x - 4, y - 4) xysize (w + 8, 4)
    add Solid("#99ccff") pos (x - 4, y + h) xysize (w + 8, 4)
    add Solid("#99ccff") pos (x - 4, y) xysize (4, h)
    add Solid("#99ccff") pos (x + w, y) xysize (4, h)


screen tutorial_previa_contato(tam):
    # Exemplo identificado: nenhum contato da partida é mostrado ou liberado.
    add Solid("#000000a0")
    frame:
        style "nb_painel"
        align (0.5, 0.3)
        xsize 1100
        vbox:
            spacing 16
            text _("Prévia ilustrativa · não é um contato da partida") style "nb_secao" size tam id "tutorial_previa_aviso"
            hbox:
                spacing 28
                frame:
                    style "nb_cartao"
                    xsize 500
                    vbox:
                        spacing 6
                        text _("Contato de exemplo") style "nb_texto" size tam
                        text _("Disponível: você pode conversar") style "nb_texto" size (tam - 4) color gui.accent_color
                frame:
                    style "nb_cartao"
                    background Solid("#171f27")
                    xsize 500
                    vbox:
                        spacing 6
                        text _("Contato de exemplo") style "nb_texto" size tam color "#7d8894"
                        text _("Indisponível: está na mesma sala") style "nb_texto" size (tam - 4) color "#7d8894"


screen tutorial_passo(i, rever=False):
    modal True
    zorder 300
    $ passo = TUTORIAL_PASSOS[i]
    $ tam = 32 if texto_maior_ativo() else 26
    $ ultimo = i == len(TUTORIAL_PASSOS) - 1

    key "game_menu" action Return("pular")

    if passo["alvo"]:
        use tutorial_foco(passo["alvo"][0], passo["alvo"][1], passo["alvo"][2], passo["alvo"][3])
    if passo["id"] == "disponibilidade":
        use tutorial_previa_contato(tam)

    frame:
        style "nb_painel"
        # O painel não cobre o que explica: fica ao lado do celular e à direita da coluna do notebook.
        xpos {"celular": 22, "notebook": 368}.get(passo["id"], 260)
        yalign (0.5 if passo["id"] == "celular" else 0.98)
        xsize {"celular": 600, "notebook": 1380}.get(passo["id"], 1400)
        padding ((26, 24) if passo["id"] == "celular" else (36, 24))
        vbox:
            spacing 10
            hbox:
                xfill True
                text (__("Guia de uso · passo {n} de {total}").format(n=i + 1, total=len(TUTORIAL_PASSOS)) + (__(" · revisão") if rever else "")) style "nb_dica" size (tam - 6) yalign 0.5 xmaximum (345 if passo["id"] == "celular" else 900)
                textbutton _("Pular guia"):
                    style "nb_botao"
                    text_size (tam - 4)
                    text_layout "nobreak"
                    xalign 1.0
                    id "tutorial_pular"
                    action Return("pular")
            text __(passo["titulo"]) style "nb_titulo" size (tam + 8)
            text __(passo["texto"]) style "nb_texto" size tam id "tutorial_texto"
            hbox:
                spacing 22
                if i > 0:
                    textbutton _("Voltar"):
                        style "nb_botao"
                        text_size tam
                        id "tutorial_voltar"
                        action Return("voltar")
                textbutton (_("Concluir") if ultimo else _("Próximo")):
                    style "nb_botao"
                    text_size tam
                    id "tutorial_proximo"
                    default_focus True
                    action Return("proximo")


# Componente para as Preferências (o hook em screens.rpy é do dono daquele
# arquivo): `use tutorial_rever_botao`. Só funciona com uma partida em curso.
screen tutorial_rever_botao():
    textbutton _("Rever guia de uso"):
        id "pref_rever_guia"
        sensitive not main_menu
        action Function(tutorial_rever_acao)
        alt _("Rever o guia de uso da Mochila, do celular e do notebook. Não altera a partida.")


label tutorial_guiado(rever=False):
    $ renpy.dynamic("tutorial_i", "tutorial_resposta")
    $ tutorial_i = 0
    window hide
    jump tutorial_guiado_passo

label tutorial_guiado_passo:
    $ tutorial_preparar(tutorial_i)
    call screen tutorial_passo(tutorial_i, rever)
    $ tutorial_resposta = _return
    if tutorial_resposta == "voltar" and tutorial_i > 0:
        $ tutorial_i -= 1
        jump tutorial_guiado_passo
    if tutorial_resposta == "proximo" and tutorial_i < len(TUTORIAL_PASSOS) - 1:
        $ tutorial_i += 1
        jump tutorial_guiado_passo
    $ tutorial_limpar()
    window auto
    return
