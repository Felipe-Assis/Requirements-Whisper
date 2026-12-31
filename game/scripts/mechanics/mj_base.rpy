# mj_base.rpy
# Moldura das telas de "Fita e fio", "Passa o celular" e "Recortes": abertura, jogo (área própria de
# cada um, em mj_fio, mj_celular e mj_cartaz), critérios, falas e resumo. Mesma aparência de
# "Porta fechada, luz acesa", de onde vêm os estilos e a marca dos critérios.
# Toda peça pode ser arrastada, ou escolhida (clique, Enter) e depois o lugar.

default mj_jogo = ""

# Chamada pelas cenas: `call minijogo("fio")`. Devolve "fim" ou "equipe" (não quis jogar).
label minijogo(jogo):
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ mj_jogo = jogo
    $ mj_recomecar(jogo)
    $ rw_audio_activity = True
    $ cam25_corta()
    window hide
    call screen mj_tela
    window auto
    $ rw_audio_activity = rw_audio_activity_before
    # O estado da partida não é mais lido: não precisa crescer no save.
    $ setattr(store, MJ[mj_jogo]["var"], {})
    $ mj_jogo = ""
    return _return

init python:
    def mj_solta_peca(pecas, lugar):
        # Callback do drag: não pode devolver valor, para não encerrar a tela.
        p = pecas[0]
        if p.drag_moved:
            ui_manter_tela(mj_soltar, store.mj_jogo, p.drag_name, lugar.drag_name if lugar else None, (int(p.x), int(p.y)))
            renpy.restart_interaction()

    def mj_clica_peca(p):
        ui_manter_tela(mj_pegar, store.mj_jogo, p.drag_name)
        renpy.restart_interaction()

    def mj_onde(s, x, y):
        """Posição da peça. O pixel que alterna faz o drag obedecer à tela depois de cada soltura."""
        return (x, y + s["mov"] % 2)

    def mj_borda(s, p, focada):
        return Solid("#ffffff" if focada == p else "#f0785a" if s["mao"] == p else "#ffe2a0")

screen mj_criterios(jogo, tam):
    $ s = mj_s(jogo)
    $ lista = mj_crit(jogo)
    $ prontos = sum(1 for c in lista if c[2] == "ok")
    vbox:
        spacing 6
        text ((__("Tudo pronto") if prontos == len(lista) else __("Critérios de aceite")) + ": " + __("{a} de {b}").format(a=prontos, b=len(lista))) style "co_porta_texto" size tam bold True color "#ffe2a0"
        for cid, frase, estado, motivo in lista:
            $ palavra = {"ok": __("Pronto"), "falta": __("Falta"), "nao": __("Não passou")}[estado]
            frame:
                background (Solid("#24564e") if cid in s["novos"] else None)
                padding (6, 4)
                xfill True
                hbox:
                    spacing 12
                    use co_porta_marca(estado, tam)
                    vbox:
                        xmaximum 486
                        text frase style "co_porta_texto" size tam
                        text (palavra + (": " + motivo if motivo else "")) style "co_porta_texto" size (tam - 2) color {"ok": "#a6e3c0", "falta": "#c3d3cc", "nao": "#ffbba6"}[estado]

screen mj_tela():
    on "show" action Function(renpy.retain_after_load)
    modal True
    zorder 125
    default focada = None
    $ jogo = mj_jogo
    $ s = mj_s(jogo)
    $ maior = texto_maior_ativo()
    $ tam = 30 if maior else 24
    add Solid("#0b2522f2")
    if s["fase"] == "abre":
        use mj_abertura(jogo, 34 if maior else 28)
    elif s["fase"] == "fim":
        use mj_final(jogo, 32 if maior else 27)
    else:
        $ pronta = mj_pronta(jogo)
        text __(MJ[jogo]["abre"]["titulo"]) style "nb_titulo" size (tam + 12) color "#ffe2a0" pos (30, 20)
        text (__("Escolhido: agora toque no lugar. Esc devolve.") if s["mao"] else __("Arraste, ou escolha uma peça e depois o lugar.")) style "co_porta_texto" size tam color "#c3d3cc" xanchor 1.0 pos (1290, 32)

        if jogo == "fio" and s["parte"] == 1:
            use mj_fio_ficha(s, tam, focada, pronta)
        elif jogo == "fio":
            use mj_fio_fontes(s, tam, focada, pronta)
        elif jogo == "celular":
            use mj_celular_area(s, tam, focada, pronta)
        elif jogo == "cartaz":
            use mj_cartaz_area(s, tam, focada, pronta)

        if focada:
            key ["K_RETURN", "K_KP_ENTER"] action Function(ui_manter_tela, mj_pegar, jogo, focada)
        if s["mao"]:
            key "game_menu" action Function(ui_manter_tela, mj_pegar, jogo, s["mao"])

        # Critérios, sempre à vista.
        frame:
            background Solid("#12332f")
            pos (1306, 20)
            xysize (590, 958)
            padding (20, 18)
            viewport:
                id "mj_lista"
                style_prefix "co_porta"
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vscrollbar_keyboard_focus False
                use mj_criterios(jogo, tam + 1)

        # Quem reagiu e o que mudou.
        frame:
            background Solid("#12332f")
            pos (30, 728)
            xysize (1260, 250)
            padding (0, 0)
            hbox:
                fixed:
                    xysize (190, 250)
                    $ rosto = next((f[0] for f in reversed(s["falas"]) if f[0]), None)
                    if rosto:
                        use mj_rosto(rosto, 190, 250)
                viewport:
                    id "mj_falas"
                    style_prefix "co_porta"
                    xysize (1070, 250)
                    scrollbars "vertical"
                    vscrollbar_unscrollable "hide"
                    vscrollbar_keyboard_focus False
                    mousewheel True
                    draggable True
                    vbox:
                        xsize 1020
                        spacing 5
                        null height 8
                        for _pose, nome, texto in s["falas"]:
                            text ("{b}{color=#ffe2a0}" + nome + ":{/color}{/b} " + texto) style "co_porta_texto" size tam
                        for texto in s["ecos"]:
                            text texto style "co_porta_texto" size (tam - 1) color "#c9e6da" italic True

        # Ações.
        hbox:
            pos (30, 994)
            spacing 14
            style_prefix "co_porta"
            if pronta:
                textbutton __("Concluir"):
                    id "mj_concluir"
                    style "co_porta_botao"
                    text_size tam
                    default_focus 10
                    action Function(ui_manter_tela, mj_concluir, jogo)
            else:
                if jogo == "fio" and s["espera"]:
                    textbutton __("Ouvir a doutora"):
                        id "mj_ouvir"
                        style "co_porta_botao"
                        text_size tam
                        default_focus 10
                        action Function(ui_manter_tela, mj_fazer, jogo, "ouvir")
                if jogo == "fio" and s["parte"] == 1 and s["lugar"]:
                    textbutton __("Ir para a parte 2"):
                        id "mj_virar"
                        style "co_porta_botao"
                        text_size tam
                        default_focus 10
                        action Function(ui_manter_tela, mj_fazer, jogo, "virar")
                if jogo == "cartaz":
                    textbutton __("Pendurar"):
                        id "mj_pendurar"
                        style "co_porta_botao"
                        text_size tam
                        action Function(ui_manter_tela, mj_fazer, jogo, "pendurar")
                textbutton mj_ajuda_rotulo(jogo):
                    id "mj_ajuda"
                    style "co_porta_botao"
                    text_size tam
                    action Function(ui_manter_tela, mj_ajudar, jogo)
                textbutton __("Recomeçar"):
                    id "mj_recomecar"
                    style "co_porta_botao"
                    text_size tam
                    action Function(ui_manter_tela, mj_recomecar, jogo)
                textbutton __(MJ[jogo]["sair"]):
                    id "mj_sair"
                    style "co_porta_botao"
                    text_size tam
                    action Return("equipe")

# Cabeça de quem fala. Sentados têm outra tela: o recorte sai da medida da própria imagem.
screen mj_rosto(pose, larg, alto):
    $ x, y, l, a = MJ_ROSTOS.get(pose, (262, 10, 500, 658))
    add Transform(pose, crop=(x, y, l, a), xysize=(larg, alto))

define MJ_ROSTOS = {}

screen mj_abertura(jogo, tam):
    $ a = MJ[jogo]["abre"]
    $ x, y, l, h = MJ_ROSTOS.get(a["pose"], (180, 0, 664, 1000))
    add Transform(a["pose"], crop=(x, y, l, h), xysize=(716, int(716.0 * h / l))) xpos 30 yalign (1.0 if h < l * 1.5 else 0.0)
    vbox:
        pos (780, 90)
        xsize 1070
        spacing 20
        text __(a["onde"]) style "co_porta_texto" size tam color "#ffe2a0" bold True
        text __(a["titulo"]) style "nb_titulo" size (tam + 26) color "#ffe2a0"
        text __(a["historia"]) style "co_porta_texto" size tam
        hbox:
            spacing 18
            add Solid("#ffe2a0") xysize (5, tam * 5)
            text ("{b}" + __("O que você faz.") + "{/b} " + __(a["faca"])) style "co_porta_texto" size tam xmaximum 1030
        hbox:
            spacing 18
            textbutton __("Começar"):
                id "mj_comecar"
                style "jl_principal"
                text_size tam
                default_focus 10
                action Function(ui_manter_tela, mj_comecar, jogo)
            textbutton __(MJ[jogo]["sair"]):
                id "mj_pular"
                style "jl_botao"
                text_size tam
                action Return("equipe")
        text __("A lista ao lado do jogo mostra o que falta e se marca sozinha. Não tem tempo contando. Se preferir não jogar, a história segue do mesmo jeito.") style "co_porta_texto" size (tam - 4) color "#c3d3cc"

screen mj_final(jogo, tam):
    key "game_menu" action Return("fim")
    $ r = mj_s(jogo)["resumo"]
    vbox:
        pos (110, 60)
        xsize 1700
        spacing 18
        text __("Atividade concluída") style "co_porta_texto" size tam bold True color "#a6e3c0"
        text r["titulo"] style "nb_titulo" size (tam + 26) color "#ffe2a0"
        hbox:
            spacing 60
            vbox:
                xsize 820
                spacing 12
                text __("O que aconteceu") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text r["houve"] style "co_porta_texto" size tam
                text __("O que fica disso") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text r["fica"] style "co_porta_texto" size tam
            vbox:
                xsize 800
                spacing 12
                if r["avalia"]:
                    text __("Como você foi") style "co_porta_texto" size tam bold True color "#ffe2a0"
                    text ("{b}" + r["avalia"] + "{/b} " + r["como"]) style "co_porta_texto" size tam
                else:
                    if jogo == "cartaz":
                        add Transform(cartaz_sopa_imagem(cartaz_sopa_pronto), zoom=0.62)
                    text r["como"] style "co_porta_texto" size tam
                text __("O que ficou com você") style "co_porta_texto" size tam bold True color "#ffe2a0"
                if r["nota"]:
                    text ("{b}" + __("Anotado no notebook:") + "{/b} " + r["nota"]) style "co_porta_texto" size tam
                text ("{b}" + __("Conquista:") + "{/b} " + r["conquista"]) style "co_porta_texto" size tam
                if r["nota"]:
                    text __("O que vale é a primeira vez: jogar de novo não apaga nem muda o que foi anotado.") style "co_porta_texto" size (tam - 3) color "#c3d3cc"
        null height 10
        hbox:
            spacing 18
            textbutton __("Voltar à história"):
                id "mj_seguir"
                style "jl_principal"
                text_size tam
                default_focus 10
                action Return("fim")
            textbutton (__("Fazer outro cartaz") if jogo == "cartaz" else __("Jogar de novo")):
                id "mj_denovo"
                style "jl_botao"
                text_size tam
                action Function(ui_manter_tela, mj_recomecar, jogo)
