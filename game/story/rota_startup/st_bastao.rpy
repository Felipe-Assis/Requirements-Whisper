# J14: dois avisos num papel, para quem ficar com a mesa. A ordem conta: o epílogo mostra o efeito do
# primeiro (rw_bastao_ler, frente 3D). Os textos ficam aqui, com os ids que a rota guarda.
init 1 python:
    ST_BASTAO = {
        "tunel": _("Teste sem internet. O almoço duplicava quando o sinal caía."),
        "pico": _("Aplique a correção antes do pico do meio-dia."),
        "coorte": _("Espere trinta dias para dizer se os calouros voltaram."),
        "bia": _("Peça para a Bia contar um dia. Opinião ela dá por educação."),
    }
    # O que a Tainá conta dias depois: com o aviso no papel e sem ele. Quem ficou com a mesa sempre resolve.
    ST_BASTAO_DEPOIS = {
        "tunel": (_("Passou pelo túnel com o teste aberto. Deu um lançamento só."),
                  _("Ficou a tarde toda atrás de um gasto repetido. Só repetia sem internet.")),
        "pico": (_("Aplicou o ajuste às dez. Meio-dia passou e ninguém reparou."),
                 _("Deixou o ajuste para depois do almoço. A lista ficou lenta uns vinte minutos.")),
        "coorte": (_("Perguntaram se os calouros voltaram. Respondeu “em trinta dias”, sem tremer."),
                   _("Comemorou os calouros na primeira semana. O Otávio pediu para esperar trinta dias.")),
        "bia": (_("Pediu para a Bia contar o último dia ruim. Saiu com duas folhas anotadas."),
                _("Perguntou à Bia se ela gostava da tela. Ela disse que sim, né. Vão conversar de novo.")),
    }

default st_bastao_marcas = ()

init python:
    def st_bastao_marcar(aviso):
        marcas = [a for a in st_bastao_marcas if a != aviso]
        if aviso not in st_bastao_marcas and len(marcas) < 2:
            marcas.append(aviso)
        store.st_bastao_marcas = tuple(marcas)

# Quinta, depois do demo day: vocês passam no casarão para guardar as coisas.
label st_bastao_papel:
    $ renpy.dynamic("rw_audio_activity")
    $ time_at_least(18, 20)
    $ cam25_sai(0)
    $ localidades_conteudo_limpar()
    scene bg startup_coworking_tarde
    show st_mentora neutral at planos_posicao(right_zoom)
    with (fade if im_animacoes_ligadas() else None)
    "{i}Vocês passam no casarão para guardar o celular da demo. A sua mesa já está quase vazia.{/i}"
    st_mentora "Segunda tem gente nova nessa cadeira. Quer deixar um papel no monitor? Cabem dois avisos."
    menu (tipo="conversa"):
        "Deixar dois avisos.":
            $ rw_audio_activity = True
            window hide
            call screen st_bastao_escolha
            window auto
            $ rw_audio_activity = False
            if _return:
                $ rw_bastao_guardar(*st_bastao_marcas)
                "{i}Você cola o papel no canto do monitor. A fita segura de primeira.{/i}"
                st_mentora "Ficou bom. Quem chega lê o de cima antes."
            else:
                st_mentora "Então fica sem papel. Eu conto de boca o que eu lembrar."
        "Prefiro que a pessoa descubra do jeito dela.":
            st_mentora "Também funciona. Foi assim que você aprendeu metade."
    hide st_mentora
    with dissolve
    return

screen st_bastao_escolha():
    modal True
    zorder 100
    on "show" action Function(renpy.retain_after_load)
    key "game_menu" action Return(False)
    $ tam = 34 if texto_maior_ativo() else 29
    $ completo = len(st_bastao_marcas) == 2
    add Solid("#080b1299")
    frame:
        style "doc_painel"
        pos (70, 130)
        xsize 1060
        vbox:
            spacing 22
            text _("Para quem chegar na segunda") style "doc_titulo"
            text _("Escolha dois. O primeiro que você marcar fica em cima.") style "doc_meta" size (tam - 3)
            for i, (aviso, texto) in enumerate(ST_BASTAO.items()):
                $ marcado = aviso in st_bastao_marcas
                textbutton ((("✓ %d. " % (st_bastao_marcas.index(aviso) + 1)) if marcado else "") + __(texto)):
                    style "doc_botao"
                    text_size tam
                    xfill True
                    id "st_bastao_" + aviso
                    default_focus (i == 0)
                    selected marcado
                    sensitive (marcado or not completo)
                    action Function(ui_manter_tela, st_bastao_marcar, aviso)
    frame:
        style "doc_folha"
        pos (1210, 130)
        xysize (600, 440)
        at transform:
            rotate 2
            rotate_pad False
        vbox:
            spacing 26
            text _("Oi! Esta mesa era minha.") style "doc_secao" size (tam + 4)
            for aviso in st_bastao_marcas:
                text __(ST_BASTAO[aviso]) style "doc_texto" size (tam + 2)
    hbox:
        pos (1210, 650)
        spacing 20
        textbutton _("Sem papel") style "painel_botao" text_size tam id "st_bastao_sem" action Return(False)
        textbutton _("Colar no monitor") style "painel_botao" text_size tam id "st_bastao_colar" sensitive completo action Return(True)
