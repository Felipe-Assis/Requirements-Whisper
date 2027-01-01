# co_porta_luz.rpy
# Tela do minijogo "Porta fechada, luz acesa", chamada pelo gancho da co_16b.
# Regras em logic/co_porta_luz.rpy. Três fases na mesma tela: abertura, jogo e resumo.
# A pessoa pode ser arrastada, ou escolhida (clique, Enter) e depois o lugar.
# Sair ("Deixar com a equipe") sempre leva à versão contada: a história não depende do jogo.

label co_minijogo_porta_luz:
    $ renpy.dynamic("rw_audio_activity_before")
    $ rw_audio_activity_before = rw_audio_activity
    $ co_porta = co_porta_nova()
    $ set_time(7, 15)
    $ cam25_corta()
    scene bg compasso_escritorio_telas_manha
    with corte_de_plano
    window hide
    call screen co_porta_tela
    window auto
    $ rw_audio_activity = rw_audio_activity_before
    # O estado da partida não é mais lido: não precisa crescer no save.
    $ co_porta = {}
    if _return == "equipe":
        call co_16b_contencao from _co_16b_contencao_saida
    return

define CO_PORTA_FUNDOS = {
    "agenda": "bg compasso_escritorio_manha", "senhas": "bg central_atendimento_manha",
    "registro": "bg sala_arquivo_tarde", "telefone": "bg torre_cab_dia", "chave": "bg sala_servidores"}

# A Chave geral com o invasor dentro. Aqui a luz pulsa com a tela aberta: é dela que a tela fala.
init 920 python:
    _co_porta_alerta = RwVivo("sala_servidores_alerta", bg_cobrir("images/bg/sala_servidores.png"))
    _co_porta_alerta.alerta_segue = True
    renpy.image("co_porta_sala_alerta", _co_porta_alerta)

# Cantos dos lugares na área de jogo e das peças em espera. Peça de 128 px.
define CO_PORTA_CANTOS = {"agenda": (0, 0), "senhas": (420, 0), "registro": (840, 0), "telefone": (0, 312), "chave": (420, 312)}
define CO_PORTA_ESPERA = {"kaua": (872, 392), "jorge": (1066, 392)}

style co_porta_texto is nb_texto
style co_porta_botao is nb_botao:
    padding (20, 12)
style co_porta_botao_text is nb_botao_text
style co_porta_vscrollbar is nb_vscrollbar
style co_porta_viewport is viewport

style co_porta_lugar is button:
    background None
    hover_foreground Frame("gui/co_porta_foco.png", 8, 8)
    selected_hover_foreground Frame("gui/co_porta_foco.png", 8, 8)
    padding (0, 0)

transform co_porta_respira:
    yoffset 0
    ease 1.2 yoffset -5
    ease 1.2 yoffset 0
    repeat

transform co_porta_chegou:
    alpha 0.35
    ease 0.35 alpha 1.0

init python:
    def co_porta_solta_peca(pecas, lugar):
        # Callback do drag: não pode devolver valor, para não encerrar a tela.
        if pecas[0].drag_moved:
            ui_manter_tela(co_porta_soltar, pecas[0].drag_name, lugar.drag_name if lugar else None)
            renpy.restart_interaction()

    def co_porta_clica_peca(peca):
        ui_manter_tela(co_porta_pegar, peca.drag_name)
        renpy.restart_interaction()

    def co_porta_canto(s, p):
        """Onde a peça fica: no lugar escolhido ou esperando. O último pixel força a volta."""
        k = s["pos"].get(p)
        x, y = (CO_PORTA_CANTOS[k][0] + 266, CO_PORTA_CANTOS[k][1] + 88) if k else CO_PORTA_ESPERA[p]
        return (x, y + s["mov"] % 2)

# Marca do critério: forma e palavra, nunca só cor.
screen co_porta_marca(estado, tam):
    $ cor, sinal = {"ok": ("#7fc8a2", "✓"), "falta": ("#ffffff", ""), "nao": ("#f0785a", "×")}[estado]
    fixed:
        xysize (tam + 8, tam + 8)
        add Solid(cor)
        if estado == "falta":
            add Solid("#0b2522") xysize (tam + 2, tam + 2) pos (3, 3)
        else:
            text sinal font "DejaVuSans.ttf" size tam color "#0b2522" bold True align (0.5, 0.5)

screen co_porta_criterios(s, tam):
    $ lista = co_porta_criterios(s)
    $ prontos = sum(1 for c in lista if c[2] == "ok")
    vbox:
        spacing 2
        text ((__("Tudo pronto") if prontos == len(lista) else __("Critérios de aceite")) + ": " + __("{a} de {b}").format(a=prontos, b=len(lista))) style "co_porta_texto" size tam bold True color "#ffe2a0"
        for cid, frase, estado, motivo in lista:
            $ palavra = {"ok": __("Pronto"), "falta": __("Falta"), "nao": __("Não passou")}[estado]
            frame:
                background (Solid("#24564e") if cid in s["novos"] else None)
                padding (6, 2)
                xfill True
                hbox:
                    spacing 12
                    use co_porta_marca(estado, tam)
                    vbox:
                        xmaximum 486
                        text frase style "co_porta_texto" size tam
                        text (palavra + (": " + motivo if motivo else "")) style "co_porta_texto" size (tam - 2) color {"ok": "#a6e3c0", "falta": "#c3d3cc", "nao": "#ffbba6"}[estado]

screen co_porta_registro(s, tam):
    vbox:
        spacing 4
        text (__("Registro copiado: não some mais") if s["salvo"] else __("Registro: cabem 6 linhas, a mais velha some")) style "co_porta_texto" size tam color "#2e2412" bold True
        for hora, texto, rodada in s["registro"]:
            $ nova = bool(rodada and rodada == s["rodada"])
            $ lida = s["salvo"] or rodada
            hbox:
                spacing 10
                text hora style "co_porta_texto" size tam color "#2e2412"
                if lida:
                    frame:
                        background (Solid("#ffd27a") if hora == "3h52" else None)
                        padding (4, 0)
                        text (texto + (" " + __("(nova)") if nova else "")) style "co_porta_texto" size tam color "#2e2412" xmaximum 440
                else:
                    frame:
                        background Solid("#d8c79c")
                        padding (8, 0)
                        text __("não lida") style "co_porta_texto" size tam color "#2e2412"
        if not s["salvo"]:
            text __("Alguém precisa ir ao Arquivo para ler.") style "co_porta_texto" size tam color "#2e2412" italic True

screen co_porta_tela():
    on "show" action Function(renpy.retain_after_load)
    modal True
    zorder 125
    default focada = None
    $ s = co_porta
    $ maior = texto_maior_ativo()
    $ tam = 30 if maior else 24
    add Solid("#0b2522f2")
    if s["fase"] == "abre":
        use co_porta_abertura(s, 34 if maior else 28)
    elif s["fase"] == "fim":
        use co_porta_fim(s, 32 if maior else 27)
    else:
        $ pronta = co_porta_pronta(s)
        # Faixa do alto: hora e o que o invasor já levou.
        hbox:
            pos (30, 18)
            spacing 28
            text co_porta_hora(s["hora"]) style "co_porta_texto" size (tam + 14) bold True color "#ffe2a0" yalign 0.5
            text __("Contatos que o invasor já copiou: {n} dos 6.000 da empresa. Dentro do sistema, ele copia 300 por rodada.").format(n=co_porta_num(s["nomes"])) style "co_porta_texto" size tam yalign 0.5 xmaximum 1080

        draggroup:
            id "co_porta_grupo"
            pos (30, 92)
            xysize (1260, 624)
            for k in CO_PORTA_LUGARES:
                $ nome, tarefa, explica, estado = co_porta_lugar(s, k)
                $ quem = next((p for p in s["pos"] if s["pos"][p] == k), None)
                $ dito = (__("{nome} está aqui.").format(nome=co_porta_nome(quem)) + " " if quem else "") + estado
                drag:
                    drag_name k
                    id ("co_porta_drop_" + k)
                    draggable False
                    droppable True
                    drag_raise False
                    pos CO_PORTA_CANTOS[k]
                    xysize (410, 302)
                    button:
                        id ("co_porta_lugar_" + k)
                        style "co_porta_lugar"
                        xysize (410, 302)
                        sensitive (not pronta)
                        alt (nome + ". " + tarefa + ". " + dito)
                        action Function(ui_manter_tela, co_porta_tocar, k)
                        fixed:
                            add Transform("co_porta_sala_alerta" if k == "chave" and s["dentro"] else CO_PORTA_FUNDOS[k], crop=(227, 0, 1466, 1080), xysize=(410, 302), matrixcolor=(IdentityMatrix() if s["luz"] else SaturationMatrix(0.0) * BrightnessMatrix(-0.45)))
                            if (k == "agenda" and s["dentro"]) or (k == "senhas" and not s["dentro"] and not s["senha"] and s["luz"]):
                                add "images/artifacts/co_porta_invasor.png" zoom 0.42 pos (24, 92) at (co_porta_respira if hud_movimento() else transform_parada_porta)
                            frame:
                                background Solid("#0b2522e6")
                                padding (12, 5)
                                xfill True
                                vbox:
                                    text nome style "co_porta_texto" size tam bold True color "#ffe2a0"
                                    text tarefa style "co_porta_texto" size (tam - 3)
                            frame:
                                background Solid("#0b2522e6")
                                padding (12, 5)
                                xfill True
                                yalign 1.0
                                text dito style "co_porta_texto" size (tam - 3)
            for p in ("kaua", "jorge"):
                drag:
                    drag_name p
                    id ("co_porta_peca_" + p)
                    draggable (not pronta)
                    droppable False
                    mouse_drop True
                    pos co_porta_canto(s, p)
                    dragged co_porta_solta_peca
                    clicked co_porta_clica_peca
                    hovered SetScreenVariable("focada", p)
                    unhovered SetScreenVariable("focada", None)
                    fixed:
                        xysize (128, 128)
                        add Solid("#ffffff" if focada == p else "#f0785a" if s["mao"] == p else "#ffe2a0")
                        add Solid("#1a403c") xysize (120, 120) pos (4, 4)
                        $ rosto_peca = Transform(CO_PORTA_GENTE[p] + " serious", crop=(292, 10, 440, 440), xysize=(120, 120))
                        if p in s["pos"] and hud_movimento():
                            add rosto_peca pos (4, 4) at co_porta_chegou
                        else:
                            add rosto_peca pos (4, 4)
                        # Só para leitura em voz alta.
                        null alt (co_porta_nome(p) + ". " + (co_porta_lugar(s, s["pos"][p])[0] if p in s["pos"] else __("esperando ordem")))
        if focada:
            key ["K_RETURN", "K_KP_ENTER"] action Function(ui_manter_tela, co_porta_pegar, focada)
        if s["mao"]:
            key "game_menu" action Function(ui_manter_tela, co_porta_pegar, s["mao"])

        # Legenda das peças em espera.
        text __("Quem vai aonde?") style "co_porta_texto" size tam bold True color "#ffe2a0" pos (892, 412)
        for p, x in (("kaua", 966), ("jorge", 1160)):
            text (co_porta_nome(p) + "\n" + (__("escolhido") if s["mao"] == p else __("já tem lugar") if p in s["pos"] else __("esperando"))) style "co_porta_texto" size (tam - 2) text_align 0.5 xanchor 0.5 pos (x, 618)

        # Critérios e registro, sempre à vista.
        frame:
            background Solid("#12332f")
            pos (1306, 20)
            xysize (590, 570)
            padding (20, 14)
            viewport:
                id "co_porta_lista"
                style_prefix "co_porta"
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vscrollbar_keyboard_focus False
                use co_porta_criterios(s, tam - 1 if not maior else 27)
        frame:
            background Solid("#fff8e6")
            pos (1306, 602)
            xysize (590, 376)
            padding (20, 14)
            viewport:
                id "co_porta_papel"
                style_prefix "co_porta"
                mousewheel True
                draggable True
                scrollbars "vertical"
                vscrollbar_unscrollable "hide"
                vscrollbar_keyboard_focus False
                use co_porta_registro(s, tam - 1 if not maior else 27)

        # Quem reagiu e o que mudou no mundo.
        frame:
            background Solid("#12332f")
            pos (30, 728)
            xysize (1260, 250)
            padding (0, 0)
            hbox:
                fixed:
                    xysize (190, 250)
                    $ rosto = next((f[0] for f in s["falas"] if f[0]), None)
                    if rosto:
                        add Transform(rosto, crop=(262, 10, 500, 658), xysize=(190, 250))
                viewport:
                    id "co_porta_falas"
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
            if pronta:
                textbutton __("Concluir"):
                    id "co_porta_concluir"
                    style "co_porta_botao"
                    text_size tam
                    default_focus 10
                    action Function(ui_manter_tela, co_porta_concluir)
            else:
                $ n = len(s["pos"])
                textbutton (__("Mandar os dois agirem") if n == 2 else __("Mandar agir") if n else __("Religar e seguir") if not s["luz"] else __("Escolha um lugar para alguém")):
                    id "co_porta_agir"
                    style "co_porta_botao"
                    text_size tam
                    sensitive bool(n or not s["luz"])
                    action Function(ui_manter_tela, co_porta_mandar)
                textbutton co_porta_ajuda_rotulo(s):
                    id "co_porta_ajuda"
                    style "co_porta_botao"
                    text_size tam
                    action Function(ui_manter_tela, co_porta_ajudar)
            textbutton __("Voltar uma rodada"):
                id "co_porta_desfazer"
                style "co_porta_botao"
                text_size tam
                sensitive bool(s["pilha"])
                action Function(ui_manter_tela, co_porta_desfazer)
            if not pronta:
                textbutton __("Deixar com a equipe"):
                    id "co_porta_sair"
                    style "co_porta_botao"
                    text_size tam
                    action Return("equipe")

transform transform_parada_porta:
    yoffset 0

screen co_porta_abertura(s, tam):
    add Transform("co_dev serious", crop=(180, 0, 664, 1000), xysize=(716, 1080)) pos (30, 0)
    vbox:
        pos (780, 90)
        xsize 1070
        spacing 20
        text __("Quinta-feira, 7h15. Escritório do Compasso.") style "co_porta_texto" size tam color "#ffe2a0" bold True
        text __("Tem alguém na conta de Edson") style "nb_titulo" size (tam + 26) color "#ffe2a0"
        text __("O técnico Edson está na rua, longe de computador. Mesmo assim, a conta dele está copiando os contatos da empresa. Alguém ligou de madrugada, fingiu ser ele e ganhou uma senha nova.") style "co_porta_texto" size tam
        hbox:
            spacing 18
            add Solid("#ffe2a0") xysize (5, tam * 5)
            text ("{b}" + __("Você está no estágio.") + "{/b} " + __("{kaua}, ao seu lado, e {jorge}, pelo telefone, seguem as suas ordens. Leve cada um até um lugar e mande agir. Cada rodada gasta cinco minutos da história, e o invasor também age. Você pode pensar o quanto quiser.").format(kaua=__(NOME_CO_DEV), jorge=__(NOME_CO_LEGADO))) style "co_porta_texto" size tam xmaximum 1030
        hbox:
            spacing 18
            textbutton __("Começar"):
                id "co_porta_comecar"
                style "co_porta_botao"
                text_size tam
                default_focus 10
                action Function(ui_manter_tela, co_porta_comecar)
            textbutton __("Deixar com a equipe"):
                id "co_porta_pular"
                style "co_porta_botao"
                text_size tam
                action Return("equipe")
        text __("Critério de aceite é uma frase que dá para conferir. A lista ao lado do jogo se marca sozinha. Se preferir não jogar, a história conta como foi.") style "co_porta_texto" size (tam - 4) color "#c3d3cc"

screen co_porta_fim(s, tam):
    $ r = s["resumo"]
    vbox:
        pos (110, 60)
        xsize 1700
        spacing 18
        text __("Atividade concluída") style "co_porta_texto" size tam bold True color "#a6e3c0"
        text __("Porta fechada, luz acesa") style "nb_titulo" size (tam + 26) color "#ffe2a0"
        hbox:
            spacing 60
            vbox:
                xsize 820
                spacing 12
                text __("O que aconteceu") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text r["houve"] style "co_porta_texto" size tam
                text __("O que fica disso") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text __("Trocar só a senha deixaria o invasor lá dentro. Encerrar só a sessão deixaria ele voltar. Precisava dos dois. E, antes de desligar qualquer coisa, guarde o registro.") style "co_porta_texto" size tam
            vbox:
                xsize 800
                spacing 12
                text __("Como você foi") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text ("{b}" + r["titulo"] + "{/b} " + r["como"]) style "co_porta_texto" size tam
                text __("O que ficou com você") style "co_porta_texto" size tam bold True color "#ffe2a0"
                text ("{b}" + __("Anotado no notebook:") + "{/b} " + __("Porta fechada, luz acesa")) style "co_porta_texto" size tam
                text ("{b}" + __("Conquista:") + "{/b} " + __("Plantão das Sete e Quinze")) style "co_porta_texto" size tam
                text __("O que vale é a primeira vez: jogar de novo não apaga nem muda o que foi anotado.") style "co_porta_texto" size (tam - 3) color "#c3d3cc"
        null height 10
        hbox:
            spacing 18
            textbutton __("Seguir a história"):
                id "co_porta_seguir"
                style "co_porta_botao"
                text_size tam
                default_focus 10
                action Return("fim")
            textbutton __("Jogar de novo"):
                id "co_porta_denovo"
                style "co_porta_botao"
                text_size tam
                action Function(ui_manter_tela, co_porta_recomecar)
