# "Todo mundo de olho aberto": correr a tira de vinte e quatro fotos e escolher a da equipe.

init 5 python:
    # As fotos são montadas na hora com as poses e os recortes de rosto do jogo; ficam guardadas por tamanho.
    class JcFotos(object):
        prontas = {}

    # Pé que toca o chão em cada pose de corrida, em pixels da figura: a sombra fica embaixo dele.
    FOTO_PE_CORRIDA = {"images/characters/st_ceo/corrida.png": (144, 1480), "images/characters/co_dev/corrida.png": (230, 1472),
        "images/characters/developer_coding/corrida.png": (224, 1494)}

    def _foto_pose(partes):
        arquivo = partes[0]
        pecas = [ROSTOS[arquivo][nome] for nome in partes[1:]]
        if not pecas:
            return arquivo
        return Composite((1024, 1536), (0, 0), arquivo, *[x for p in pecas for x in (tuple(p["pos"]), p["arquivo"])])

    def foto_montada(rota, i, largura):
        """A foto i da rota, com a largura pedida."""
        chave = (rota, i, largura)
        if chave in JcFotos.prontas:
            return JcFotos.prontas[chave]
        dados = JC["foto"][rota]
        cena = [Transform(dados["fundo"], xysize=(1920, 1080), fit="cover")]
        for n, p in enumerate(dados["gente"]):
            pronta = foto_pronta(p, i)
            pe_x, pe_y = 512, 1520
            # Ninguém fica imóvel entre uma foto e outra; a mesma foto sai sempre igual.
            x, z = p["x"] + (i * 7 + n * 5) % 5 * 4 - 8, p["z"] * (1 + (i * 3 + n) % 3 * 0.004)
            if pronta:
                partes = p["ok"]
            elif p["ritmo"] == "corre":
                partes = [p["corre"]]
                x += 60 + (FOTO_CHEGA - i) * 70
                pe_x, pe_y = FOTO_PE_CORRIDA[p["corre"]]
            else:
                partes = p["fora"][i % 2]
            cena.append(Transform(JC_PASTA + "sombra_pe.webp", anchor=(0.5, 0.5), pos=(int(x + (pe_x - 512) * z), int(p["y"] + (pe_y - 1536) * z)), zoom=z * (1.35 if pe_x == 512 else 0.9)))
            cena.append(Transform(_foto_pose(partes), anchor=(0.5, 1.0), pos=(int(x), p["y"]), zoom=z, matrixcolor=TintMatrix(dados["luz"])))
        foto = Transform(Fixed(*cena, xysize=(1920, 1080)), crop=(0, 0, 1920, 1080), zoom=largura / 1920.0)
        JcFotos.prontas[chave] = foto
        return foto

    def foto_apertado():
        return _jc_pygame.mouse.get_pressed()[0]

    def foto_passa(i):
        """Com o botão do mouse apertado, a foto acompanha o ponteiro na tira."""
        if foto_apertado():
            foto_vai(i)

# Quem armou o timer corre para dentro do quadro, da direita para o lugar dele na foto.
image st_ceo corrida = "images/characters/st_ceo/corrida.png"
image co_dev corrida = "images/characters/co_dev/corrida.png"
image developer_coding corrida = "images/characters/developer_coding/corrida.png"

transform foto_corre(x, y, z):
    subpixel True
    anchor (0.5, 1.0) ypos y zoom z
    xpos 2150
    easeout 0.9 xpos x

init python:
    def foto_vem(x, y, z):
        """Chega correndo; sem movimento, já aparece no lugar."""
        return foto_corre(x, y, z) if jc_movimento() else planos_pessoa(x, y, z)

transform foto_clarao:
    alpha 0.9
    easeout 0.5 alpha 0.0


label jc_foto_jogo(rota):
    $ renpy.dynamic("rw_audio_activity")
    $ rw_audio_activity = True
    $ jc_foto = foto_nova(rota)
    $ jc_boca(jc_foto["fala"])
    window hide
    # Passar as fotos muda o estado sem sair da tela: o save precisa guardar onde você parou.
    $ renpy.retain_after_load()
    call screen jc_foto_tela
    $ jc_concluir("foto", jc_foto["i"])
    $ rw_audio_sfx("camera_unica")
    call screen jc_foto_fim
    window auto
    return

screen jc_foto_tela():
    modal True
    zorder 120
    $ e = jc_foto
    $ i = e["i"]
    $ t = jc_tam()
    $ total = len(foto_ritmos(e["rota"]))
    add Solid("#101a1c")
    use jc_missao(_("Todo mundo de olho aberto"), _("Passe pelas vinte e quatro fotos e escolha a que vai ficar com a equipe."))
    frame:
        background Solid("#fbf7ee")
        pos (40, 108)
        padding (12, 12)
        add foto_montada(e["rota"], i, 1120) id "jc_foto_grande"
    frame:
        style "jc_painel"
        pos (1216, 108)
        xysize (664, 654)
        padding (28, 22)
        vbox:
            spacing 18
            text __("Foto {i} de {n}").format(i=i + 1, n=FOTO_N) style "jc_texto" size (t + 12) bold True color "#ffffff" id "jc_foto_numero"
            use jc_criterios(foto_criterios(e))
            text _("Qualquer foto serve. A lista só mostra quem saiu bem nesta. Na tira, 3/4 quer dizer três dos quatro.") style "jc_texto" size (t - 2) color "#cfe3dc"
            text _("Clique ou arraste na tira. No teclado: setas para os lados passam, Enter escolhe, seta para baixo vai à ajuda.") style "jc_texto" size (t - 3) color "#cfe3dc" id "jc_como"

    # A tira inteira na tela: cada quadro mostra o grupo e, depois de vista, quantos saíram bem.
    for k in range(FOTO_N):
        button:
            id "jc_quadro_%d" % k
            pos (24 + k * 78, 774)
            xysize (76, 90)
            padding (2, 4)
            background Solid("#ffe2a0" if k == i else "#0b2522")
            hover_background Solid("#ffe2a0" if k == i else "#24504a")
            keyboard_focus False
            # Percorrer a tira é olhar: o som fica para a foto escolhida.
            hover_sound None
            activate_sound None
            hovered Function(foto_passa, k)
            action Function(foto_vai, k)
            alt __("Foto {i}").format(i=k + 1)
            vbox:
                spacing 2
                add Transform(foto_montada(e["rota"], k, 100), crop=(14, 0, 72, 56))
                text ("%d/%d" % (foto_conta(e["rota"], k), total) if k in e["viu"] else "·") size (25 if texto_maior_ativo() else 21) xalign 0.5 bold True color ("#0b2522" if k == i else "#8fe0a8" if k in e["viu"] and foto_conta(e["rota"], k) == total else "#f4f0e2")

    fixed:
        pos (0, 902)
        use jc_voz(e["fala"], 1100)
    frame:
        style "jc_painel"
        pos (1116, 902)
        xysize (804, 178)
        padding (16, 14)
        vbox:
            spacing 10
            textbutton __("Ficar com a foto {i}").format(i=i + 1):
                style "jc_principal"
                text_size (t + 2)
                id "jc_fica"
                xsize 772
                default_focus True
                action Return(True)
            hbox:
                spacing 10
                textbutton _("Anterior"):
                    style "jc_botao"
                    text_size t
                    id "jc_anterior"
                    # No teclado, as setas já passam as fotos.
                    keyboard_focus False
                    activate_sound None
                    sensitive i > 0
                    action Function(foto_vai, i - 1)
                textbutton _("Próxima"):
                    style "jc_botao"
                    text_size t
                    id "jc_proxima"
                    keyboard_focus False
                    activate_sound None
                    sensitive i < FOTO_N - 1
                    action Function(foto_vai, i + 1)
                textbutton _("Ajuda para achar"):
                    style "jc_botao"
                    text_size t
                    id "jc_dica"
                    action Function(foto_dica)
    key ["K_LEFT", "repeat_K_LEFT"] action Function(foto_vai, i - 1)
    key ["K_RIGHT", "repeat_K_RIGHT"] action Function(foto_vai, i + 1)

screen jc_foto_fim():
    modal True
    zorder 120
    $ rota, i = jc_foto["rota"], jc_foto["i"]
    add foto_montada(rota, i, 1920)
    use jc_fim_painel(__("Foto {n} escolhida").format(n=i + 1), [
        __(foto_titulo(rota, i)) + ". " + foto_comentario(rota, i),
        __("Conquista: Foto da equipe. No fim da história, a foto pode ir para o mural do seu quarto.")],
        foto_montada(rota, i, 760), borda=At(Solid("#ffffff"), foto_clarao) if jc_movimento() else None)
