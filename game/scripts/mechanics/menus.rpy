# Painel dos menus (T01 e T02) e as quatro páginas de Preferências (T02, T03 e o toque de H12).
# As páginas cabem na tela nos dois tamanhos de texto. Ao somar uma linha, confira as duas.

# Voz das cenas começa desligada. Quem tocar uma gravação de cena confere antes esta escolha.
default persistent.rw_voz_cenas = False
# Riso, "hã?", suspiro: rw_audio_speak confere.
default persistent.rw_reacoes_curtas = True
# O celular sempre vibra. O toque é escolha: rw_audio_chamada confere.
default persistent.rw_toque_celular = False

# Espaço entre as linhas de cada página: o maior que cabe sem rolagem, no texto normal e no maior.
define PREF_RESPIRO = {"texto": (12, 6), "som": (18, 11), "imagem": (28, 24), "imagem_celular": (16, 12), "salvar": (36, 34)}

init python:
    def menu_tam():
        return 34 if texto_maior_ativo() else 28

    def menu_tam_toque():
        return max(31, menu_tam()) if renpy.variant("touch") else menu_tam()

    def pref_reacao_exemplo():
        return rw_audio_voice_file("developer_requirements", "duvida")

style menu_painel is frame:
    background Solid("#101820")
    padding (48, 28, 48, 22)
    xysize (1760, 950)
    xalign 0.5
    ypos 20

style menu_navegacao_button is button:
    padding (22, 8)
    selected_padding (46, 8, 18, 8)
    background Solid("#101820cc")
    hover_background pal_caixa("#101820", "#99ccff", 4)
    selected_background Solid("#285a85")
    selected_hover_background pal_caixa("#285a85", "#ffffff", 4)
    hover_foreground rw_marcas("#99ccff", foco=True)
    selected_foreground rw_marcas("#ffffff", marcado=True)
    selected_hover_foreground rw_marcas("#ffffff", foco=True, marcado=True)

style menu_navegacao_button_text is text:
    font gui.interface_text_font
    size 25
    color "#dce5ea"
    hover_color "#ffffff"
    selected_color "#ffffff"

style pref_barra is slider:
    xsize 620
    yalign 0.5

style menu_navegacao_button:
    variant "touch"
    yminimum 110

style menu_navegacao_button_text:
    variant "touch"
    size 31
    yalign 0.5

style menu_botao is painel_botao
style menu_botao_text is painel_botao_text

style menu_botao:
    variant "touch"
    padding (12, 6)
    selected_padding (44, 6, 12, 6)
    xminimum 112
    yminimum 112

style menu_botao_text:
    variant "touch"
    align (0.5, 0.5)
    text_align 0.5

style pref_barra:
    variant "touch"
    xysize (440, 112)
    thumb Transform("gui/phone/slider/horizontal_idle_thumb.png", ysize=112)
    hover_thumb Transform("gui/phone/slider/horizontal_hover_thumb.png", ysize=112)

define PAINEL_VEU = Solid("#080b12b8")

# A saída não rola com o conteúdo. A agenda põe a troca de semana junto do título.
screen painel_cabecalho(titulo, voltar, ident, rotulo=None, foco=False):
    fixed:
        ysize 72
        hbox:
            yalign 0.5
            spacing 40
            text titulo style "nb_titulo" yalign 0.5
            transclude
        textbutton (rotulo or _("Voltar (Esc)")):
            style "painel_botao"
            text_size menu_tam()
            align (1.0, 0.5)
            id ident
            default_focus foco
            action voltar
    key "game_menu" action voltar


screen menu_cabecalho(titulo, abas=False):
    fixed:
        ysize (112 if abas else 64)
        text titulo style "nb_titulo" yalign 0.5
        transclude
        textbutton (_("Voltar") if renpy.variant("touch") else _("Voltar (Esc)")):
            style ("menu_botao" if abas else "painel_botao")
            text_size (menu_tam_toque() if abas else menu_tam())
            align (1.0, 0.5)
            id "menu_voltar"
            action Return()

# Fundo da tela em que a pessoa estava, escurecido, com o painel por cima e os outros menus embaixo.
screen menu_painel(titulo, abas=False):
    if main_menu:
        add gui.main_menu_background fit "cover" align (0.5, 0.5)
    else:
        # Depois de rever o guia não há foto da tela, e o motor não converte um caminho dado em empty.
        add Transform(FileCurrentScreenshot(empty=renpy.displayable(gui.game_menu_background)), xysize=(config.screen_width, config.screen_height))
    add Solid("#05080bb8")
    frame:
        style "menu_painel"
        # O conteúdo começa a 128 da borda (80 de margem e 48 de preenchimento).
        xoffset (min(80, max(0, titulo_margem() - 128)) if renpy.variant("touch") else 0)
        vbox:
            spacing (8 if abas else 16)
            if not abas:
                use menu_cabecalho(titulo)
            transclude
    hbox:
        style_prefix "menu_navegacao"
        align (0.5, 1.0)
        yoffset (0 if renpy.variant("touch") else -22)
        spacing 12
        use navegacao_itens
    if main_menu:
        key "game_menu" action ShowMenu("main_menu")

# Linha e fio são dois itens da lista: quem dá o respiro é o vbox da página. Sem o fio, a linha
# forma grupo com a de baixo.
screen pref_linha(rotulo, dica=None, fio=True, largura=760):
    $ coluna = largura if renpy.variant("touch") else 760
    $ tam = menu_tam_toque()
    hbox:
        spacing (12 if coluna < 760 else 30)
        vbox:
            xsize coluna
            yalign 0.5
            text rotulo style "nb_texto" size tam bold True
            if dica:
                text dica style "nb_dica" size (31 if renpy.variant("touch") else tam - 6)
        hbox:
            spacing 14
            yalign 0.5
            transclude
    if fio and not renpy.variant("touch"):
        add Solid("#3a4652") ysize 2

# Duas escolhas lado a lado. A da direita leva o id da preferência; a da esquerda, id + "_nao".
screen pref_par(ident, ligado, ligar, desligar, nao=_("Desligado"), sim=_("Ligado"), rotulo=""):
    hbox:
        spacing 2
        for texto, marcado, acao, final in ((nao, not ligado, desligar, "_nao"), (sim, ligado, ligar, "")):
            textbutton texto:
                style "menu_botao"
                text_size menu_tam_toque()
                id (ident + final)
                selected marcado
                action acao
                alt (__(rotulo) + ": " + __(texto) + (__(", escolhido") if marcado else ""))

screen pref_abas(aberta):
    $ tam = menu_tam_toque()
    hbox:
        if renpy.variant("touch"):
            xalign 0.5
        spacing 8
        for chave, nome in (("texto", _("Texto")), ("som", _("Som")), ("imagem", _("Imagem")), ("salvar", _("Salvar"))):
            textbutton nome:
                style "menu_botao"
                text_size tam
                id ("pref_pagina_" + chave)
                selected aberta == chave
                action SetScreenVariable("aberta", chave)

screen preferences(pagina="texto"):
    tag menu
    default aberta = pagina
    $ tam = menu_tam_toque()
    $ toque = renpy.variant("touch")
    $ chave = "imagem_celular" if aberta == "imagem" and celular_pe_tem() else aberta
    $ respiro = 2 if chave == "imagem_celular" else 4
    use menu_painel(_("Preferências"), abas=toque):
        if toque:
            use menu_cabecalho(_("Preferências"), abas=True):
                use pref_abas(aberta)
        else:
            use pref_abas(aberta)
        fixed:
            yfill False
            ysize 700
            vbox:
                id "pref_conteudo"
                # No celular, a página Imagem tem uma linha a mais.
                spacing (respiro if toque else PREF_RESPIRO[chave][texto_maior_ativo()])
                if aberta == "texto":
                    use pref_pagina_texto
                elif aberta == "som":
                    use pref_pagina_som
                elif aberta == "imagem":
                    use pref_pagina_imagem
                else:
                    use pref_pagina_salvar
        if aberta == "som":
            $ dica = _("Pular corta a voz. As mudanças valem na hora.")
        elif toque:
            $ dica = _("As mudanças valem na hora.")
        else:
            $ dica = _("As mudanças valem na hora. Setas movem o foco, Enter confirma, Esc volta.")
        text dica:
            style "nb_dica"
            size (31 if renpy.variant("touch") else tam - 6)

screen pref_pagina_texto():
    fixed:
        fit_first True
        vbox:
            if renpy.variant("touch"):
                xsize 1664
            spacing (4 if renpy.variant("touch") else PREF_RESPIRO["texto"][texto_maior_ativo()])
            use pref_linha(_("Tamanho do texto"), _("Maior aumenta falas, escolhas e telas."), fio=False):
                use pref_par("pref_texto_maior", persistent.texto_maior, SetField(persistent, "texto_maior", True),
                             SetField(persistent, "texto_maior", False), _("Normal"), _("Maior"), _("Tamanho do texto"))
            use pref_linha(_("Caixa de fala"), _("Sem ela, a fala fica direto sobre o cenário.")):
                use pref_par("pref_so_texto", persistent.rw_so_texto, SetField(persistent, "rw_so_texto", True),
                             SetField(persistent, "rw_so_texto", False), _("Com caixa"), _("Só o texto"), _("Caixa de fala"))
        # Um exemplo só para as duas escolhas.
        add fala_exemplo(persistent.texto_maior, persistent.rw_so_texto) xalign 1.0
    if renpy.variant("touch"):
        hbox:
            spacing 24
            vbox:
                xsize 820
                spacing 4
                use pref_avanco
            vbox:
                xsize 820
                spacing 12
                use pref_leitura
    else:
        use pref_avanco
        use pref_leitura

screen pref_avanco():
    $ tam = menu_tam_toque()
    use pref_linha(_("A fala aparece"), fio=False, largura=345):
        use pref_par("pref_texto_instantaneo", _preferences.text_cps == 0, Preference("text speed", 0),
                     If(_preferences.text_cps == 0, Preference("text speed", 40)), _("Letra por letra"), _("De uma vez"), _("A fala aparece"))
    use pref_linha(_("Velocidade das letras"), largura=345):
        bar value Preference("text speed") style "pref_barra" alt _("Velocidade das letras")
    use pref_linha(_("Tempo do avanço automático"), largura=345):
        bar value Preference("auto-forward time") style "pref_barra" alt _("Tempo do avanço automático")
    use pref_linha(_("Pular também"), largura=345):
        textbutton _("Texto não lido") style "menu_botao" text_size tam action Preference("skip", "toggle") id "pref_pular_nao_lido":
            if renpy.variant("touch"):
                xsize 188
        textbutton _("Depois das escolhas") style "menu_botao" text_size tam action Preference("after choices", "toggle") id "pref_pular_escolhas"

screen pref_leitura():
    $ tam = menu_tam_toque()
    use pref_linha(_("Destacar nomes e lugares"), fio=False, largura=345):
        use pref_par("pref_destaque_nomes", persistent.destaque_nomes, SetField(persistent, "destaque_nomes", True),
                     SetField(persistent, "destaque_nomes", False), rotulo=_("Destacar nomes e lugares"))
    use pref_linha(_("Palavras pontilhadas"), _("Toque na palavra para ler o que ela quer dizer."), largura=345):
        use pref_par("pref_glossario", persistent.rw_glossario_ativo, SetField(persistent, "rw_glossario_ativo", True),
                     SetField(persistent, "rw_glossario_ativo", False), rotulo=_("Palavras pontilhadas"))
    use pref_linha(_("Idioma"), _("As vozes são em português."), largura=345):
        textbutton _("Português") style "menu_botao" text_size tam action Language(None) id "pref_idioma_pt"
        textbutton _("English") style "menu_botao" text_size tam action Language("english") id "pref_idioma_en"

screen pref_pagina_som():
    $ tam = menu_tam_toque()
    if renpy.variant("touch"):
        hbox:
            spacing 20
            use pref_volumes
    else:
        use pref_volumes
    use pref_linha(_("Voz das cenas"), _("Algumas falas têm voz sintética em português. O texto continua na tela.")):
        use pref_par("pref_voz_cenas", persistent.rw_voz_cenas, SetField(persistent, "rw_voz_cenas", True),
                     SetField(persistent, "rw_voz_cenas", False), rotulo=_("Voz das cenas"))
        $ exemplo = rw_voz_amostra()
        textbutton _("Testar") style "menu_botao" text_size tam id "pref_voz_cenas_testar" action (Play("voice", exemplo) if exemplo else None) alt _("Testar: voz das cenas")
    use pref_linha(_("Reações curtas"), _("Um riso, um “hã?”, um suspiro.")):
        use pref_par("pref_reacoes", persistent.rw_reacoes_curtas, SetField(persistent, "rw_reacoes_curtas", True),
                     SetField(persistent, "rw_reacoes_curtas", False), rotulo=_("Reações curtas"))
        textbutton _("Testar") style "menu_botao" text_size tam id "pref_reacoes_testar" action Play("voice", pref_reacao_exemplo()) alt _("Testar: reações curtas")
    use pref_linha(_("Celular"), _("Vale para as ligações que você recebe.")):
        use pref_par("pref_toque_celular", persistent.rw_toque_celular, SetField(persistent, "rw_toque_celular", True),
                     SetField(persistent, "rw_toque_celular", False), _("Só vibra"), _("Vibra e toca"), _("Celular"))
        textbutton _("Testar") style "menu_botao" text_size tam id "pref_toque_testar" action Function(rw_audio_chamada, teste=True) alt _("Testar: celular")
    use pref_linha(_("Todo o som do jogo")):
        use pref_par("pref_mudo", not all(_preferences.get_mute(m) for m in ("music", "sfx", "voice")), Preference("all mute", "disable"),
                     Preference("all mute", "enable"), _("Sem som"), _("Com som"), _("Todo o som do jogo"))

screen pref_volumes():
    for rotulo, nome, amostra in ((_("Volume da música"), "music volume", None),
            (_("Volume dos efeitos"), "sound volume", Play("sound", config.sample_sound)),
            (_("Volume da voz"), "voice volume", Play("voice", config.sample_voice))):
        if renpy.variant("touch"):
            vbox:
                xsize 540
                text rotulo style "nb_texto" size menu_tam_toque() bold True
                hbox:
                    spacing 12
                    use pref_volume(rotulo, nome, amostra)
        else:
            use pref_linha(rotulo):
                use pref_volume(rotulo, nome, amostra)

screen pref_volume(rotulo, nome, amostra):
    bar value Preference(nome) style "pref_barra" alt rotulo:
        if renpy.variant("touch"):
            xsize 370
    if amostra:
        textbutton _("Testar") style "menu_botao" text_size menu_tam_toque() action amostra alt (__("Testar") + ": " + __(rotulo))

screen pref_pagina_imagem():
    $ tam = menu_tam_toque()
    if renpy.variant("pc") or renpy.variant("web"):
        use pref_linha(_("Tela")):
            textbutton _("Janela") style "menu_botao" text_size tam action Preference("display", "window") id "pref_janela"
            textbutton _("Tela cheia") style "menu_botao" text_size tam action Preference("display", "fullscreen") id "pref_tela_cheia"
    if celular_pe_tem():
        use pref_linha(_("Smartphone do jogo em pé"), _("Ele cresce quando o seu está em pé.")):
            for modo, nome in (("auto", _("Automático")), ("pedir", _("Quando eu pedir")), ("nao", _("Desligado"))):
                textbutton nome:
                    style "menu_botao"
                    text_size tam
                    id ("pref_celular_pe_" + modo)
                    selected persistent.rw_celular_pe == modo
                    action SetField(persistent, "rw_celular_pe", modo)
                    alt (__("Smartphone do jogo em pé") + ": " + __(nome) + (__(", escolhido") if persistent.rw_celular_pe == modo else ""))
    # Em inglês a explicação ocupa mais espaço e os dois botões são curtos.
    use pref_linha(_("Movimento na tela"), _("Cenário, chuva, câmera e personagens. Desligado, tudo aparece parado e no mesmo tempo. Nos personagens, vale para quem entrar em cena depois."), largura=(1230 if _preferences.language == "english" else 1100)):
        use pref_par("pref_vida_movimento", persistent.vida_movimento, SetField(persistent, "vida_movimento", True),
                     SetField(persistent, "vida_movimento", False), rotulo=_("Movimento na tela"))
        textbutton _("Testar") style "menu_botao" text_size tam id "pref_movimento_testar" action Show("pref_exemplo_movimento") alt _("Testar: movimento na tela")
    use pref_linha(_("Transições"), _("As passagens entre uma imagem e outra.")):
        use pref_par("pref_transicoes", _preferences.transitions != 0, Preference("transitions", "all"),
                     Preference("transitions", "none"), rotulo=_("Transições"))
    use pref_linha(_("Destacar quem fala"), _("Escurece um pouco quem está em silêncio.")):
        use pref_par("pref_fala_destaque", persistent.fala_destaque, SetField(persistent, "fala_destaque", True),
                     SetField(persistent, "fala_destaque", False), rotulo=_("Destacar quem fala"))
    use pref_linha(_("Emotes dos personagens")):
        use pref_par("pref_vn_emotes", persistent.vn_emotes, SetField(persistent, "vn_emotes", True),
                     SetField(persistent, "vn_emotes", False), rotulo=_("Emotes dos personagens"))

screen pref_pagina_salvar():
    $ tam = menu_tam_toque()
    use pref_linha(_("Salvamento automático"), _("Guarda uma partida ao concluir cada semana e a cada conquista.")):
        use pref_par("pref_autosave_marcos", persistent.autosave_marcos, SetField(persistent, "autosave_marcos", True),
                     SetField(persistent, "autosave_marcos", False), rotulo=_("Salvamento automático"))
    use pref_linha(_("Ao voltar, mostrar onde parei"), _("Um resumo curto depois de carregar uma partida.")):
        use pref_par("pref_retomada", persistent.rw_retomada_ativa, SetField(persistent, "rw_retomada_ativa", True),
                     SetField(persistent, "rw_retomada_ativa", False), rotulo=_("Ao voltar, mostrar onde parei"))
    if renpy.has_screen("tutorial_rever_botao"):
        use pref_linha(_("Guia de uso"), _("Mochila, celular e notebook. Não altera a partida.")):
            textbutton _("Rever guia de uso"):
                style "menu_botao"
                text_size tam
                id "pref_rever_guia"
                sensitive not main_menu
                action Function(tutorial_rever_acao)

# Exemplo na própria tela: mexe ou fica parado conforme a escolha de agora.
transform pref_exemplo_fundo:
    subpixel True
    xoffset 0
    ease 3.0 xoffset -60
    ease 3.0 xoffset 0
    repeat

screen pref_exemplo_movimento():
    modal True
    zorder 210
    $ mexe = im_animacoes_ligadas()
    key "game_menu" action Hide("pref_exemplo_movimento")
    add Solid("#05080bb8")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        vbox:
            spacing 20
            text (_("Com movimento") if mexe else _("Parado")) style "nb_secao" size menu_tam_toque()
            fixed:
                xysize (900, 480)
                add Crop((0, 0, 900, 480), pref_exemplo_cena(mexe))
            if not mexe and persistent.vida_movimento:
                text _("As transições estão desligadas, e por isso o cenário fica parado.") style "nb_dica" size (menu_tam_toque() - 6)
            textbutton (_("Fechar") if renpy.variant("touch") else _("Fechar (Esc)")):
                style "menu_botao"
                text_size menu_tam_toque()
                id "pref_exemplo_fechar"
                default_focus True
                action Hide("pref_exemplo_movimento")

init python:
    def pref_exemplo_cena(mexe):
        fundo = Transform("bg escritorio_tarde_bancada", xysize=(980, 653), yoffset=-60)
        pessoa = Transform("developer_requirements neutral", zoom=0.62, align=(0.5, 0.0), yoffset=20)
        if mexe:
            fundo, pessoa = At(fundo, pref_exemplo_fundo), At(pessoa, vida_respira(t1=1.3, t2=1.9, amp=0.012, dx=4))
        return Fixed(fundo, pessoa, xysize=(980, 480))
