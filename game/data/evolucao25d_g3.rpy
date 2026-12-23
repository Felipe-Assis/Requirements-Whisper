# evolucao25d_g3.rpy
# -------------------------------
# CENAS INTERNAS DOS FAVORES EM PLANOS (jantar, cineclube, portfólio, catálogo, academia, voluntariado, epílogo)
# -------------------------------
# Escolhas de encenação em docs/evolucao25d/g3.md; as imagens saem de tools/cenarios/internas_g3.py.
#
#     $ g3_plano("favor_galeria_artistas_g3")     # tira a câmera, troca o fundo e limpa os objetos soltos
#     $ favor_historia_pessoa("nara", "mesa", lugar=NARA_MESA)
#     with corte_de_plano
#
# O plano em uso é o nome do bg: save, carregamento e rollback não precisam de variável.
# planos_pessoa(x, y, zoom) põe os pés em y; quem está mais longe é menor e pisa mais alto.
# Quem chama a história espera o fundo e a câmera de antes: g3_fecha(antes) cuida dos dois em toda saída.

image favor_lia mesa = "images/characters/favor_lia/mesa.png"
image favor_guto mesa = "images/characters/favor_guto/mesa.png"
image npc_roommate jantar = "images/characters/amigo/mesa.png"
image favor_ademar poltrona = "images/characters/favor_ademar/poltrona.png"
# Do tamanho da tela: a câmera refaz a posição do que recua com o fundo, e uma imagem com "at" seria cortada.
image g3_grupo academia = Composite((1920, 1080), (446, 278), Transform("images/planos/g3/academia_grupo.webp", zoom=0.5))

init python:
    G3_PASTA = "images/planos/g3/"
    # Fundo novo: (arquivo, fundo de origem, muda à noite?). A origem dá o som do lugar.
    G3_PLANOS = {
        "favor_cozinha_mesa_g3": ("cozinha_mesa", "favor_republica_cozinha", True),
        # Sala e cabine não têm janela: a luz é a mesma a qualquer hora.
        "favor_cine_plateia_g3": ("cine_plateia", "favor_cine_sala_acesa", False),
        "favor_cine_cabine_g3": ("cine_cabine", "favor_cine_foyer", False),
        "favor_galeria_artistas_g3": ("galeria_artistas", "favor_galeria_corredor", True),
        "favor_galeria_balcao_g3": ("galeria_balcao", "favor_galeria_balcao", True),
        "favor_galeria_oficina_g3": ("galeria_oficina", "favor_galeria_bancada", True),
        "favor_pontes_fazer_g3": ("pontes_fazer", "favor_pontes_sala_fazer", True),
    }
    # Objetos soltos destas cenas: saem no corte de plano e no fim.
    G3_TAGS = ("g3_objeto", "g3_objeto_b", "g3_movel", "g3_grupo", "favor_banco", "catalogo_expositor")
    # Área desenhada de cada objeto; o resto da imagem é margem transparente.
    G3_AREAS = {
        "academia_banco": (133, 126, 1267, 780),
        "sergio_luminaria": (419, 70, 711, 875),
        "jantar_panela_funda": (204, 50, 1129, 936),
        "nara_banca": (86, 25, 1364, 974),
        # Desenhadas no quadro da banca: mesma área, para cobrir a folha dela.
        "nara_folha_tema": (86, 25, 1364, 974),
        "nara_folha_processo": (86, 25, 1364, 974),
    }

    for _g3_nome, (_g3_arquivo, _g3_origem, _g3_noite) in G3_PLANOS.items():
        renpy.image("bg " + _g3_nome, G3_PASTA + _g3_arquivo + "_fundo.webp")
        if _g3_noite:
            # Sem arte própria de noite, o mesmo escurecimento dos fundos noturnos dos favores.
            _g3_escuro = G3_PASTA + _g3_arquivo + "_fundo_noite.webp"
            renpy.image("bg " + _g3_nome + "_noite", _g3_escuro if renpy.loadable(_g3_escuro) else
                Transform(G3_PASTA + _g3_arquivo + "_fundo.webp", matrixcolor=TintMatrix("#aab8ff") * BrightnessMatrix(-0.12)))

    def g3_plano(nome):
        """Corta para outro plano: mostre as pessoas e use "with corte_de_plano" em seguida."""
        cam25_sai(0)
        if time_period() == "noite" and renpy.has_image("bg " + nome + "_noite", exact=True):
            nome += "_noite"
        for tag in G3_TAGS:
            renpy.hide(tag)
        # Esconder antes: senão o fundo novo herda o enquadramento do anterior.
        renpy.hide("bg")
        renpy.show("bg " + nome, behind=[t for t in renpy.get_showing_tags("master")])

    def g3_fecha(antes):
        """Fim da história, em qualquer saída. antes é o que favor_cena_guardar devolveu."""
        cam25_sai(0)
        if antes is None:
            # Save feito no meio da cena antes destes planos: volta ao fundo do lugar.
            fundo = " ".join(renpy.get_attributes("bg") or ())
            origem = G3_PLANOS.get(fundo.replace("_g3_noite", "_g3"), ("", fundo))[1]
            if fundo.endswith("_noite") and renpy.has_image("bg " + origem + "_noite", exact=True):
                origem += "_noite"
            antes = {"tags": {}, "bg": tuple(origem.split())}
        for tag in G3_TAGS:
            if not antes["tags"].get(tag):
                renpy.hide(tag)
        if antes["bg"] and tuple(renpy.get_attributes("bg") or ()) != antes["bg"]:
            renpy.hide("bg")
            renpy.show(("bg",) + antes["bg"], behind=[t for t in renpy.get_showing_tags("master")])

    def g3_objeto(nome, x, y, largura, tag="g3_objeto", zorder=0, no_piso=False, chega=False):
        """Objeto da história no cenário: centro em x, base em y, largura desenhada em pixels.
        chega: vem mais de perto e se acomoda quando a cena abre."""
        caminho = "images/favores/objetos/%s.png" % nome
        area = G3_AREAS.get(nome) or (0, 0) + tuple(renpy.image_size(caminho))
        objeto = Crop(area, caminho)
        if no_piso:
            sombra = Transform("images/planos/sombra.webp", xysize=(int(area[2] * 1.12), 190))
            objeto = Composite((area[2], area[3]), (int(area[2] * -0.06), area[3] - 130), sombra, (0, 0), objeto)
        if (renpy.get_attributes("bg") or ("",))[0].startswith(("favor_galeria", "favor_academia")) and time_period() == "noite":
            # Nesses fundos a noite é um escurecimento: sem ele, o móvel pareceria aceso.
            objeto = Transform(objeto, matrixcolor=TintMatrix("#aab8ff") * BrightnessMatrix(-0.12))
        lugar = planos_objeto
        if chega and persistent.vida_movimento and _preferences.transitions != 0:
            lugar = planos_objeto_chega
        renpy.show(tag, what=objeto, at_list=[lugar(x, y, float(largura) / area[2])], zorder=zorder)

    def g3_balcao_academia():
        """O balcão da recepção na frente de quem está atrás dele. Recua com o fundo, de onde foi recortado."""
        fundo = " ".join(renpy.get_attributes("bg") or ())
        luz = {"favor_academia_recepcao_manha": "manha", "favor_academia_recepcao_tarde": "tarde",
               "favor_academia_recepcao_noite": "tarde_noite"}.get(fundo)
        if luz:
            renpy.show("g3_movel", what=Image(G3_PASTA + "academia_balcao_" + luz + ".webp"), zorder=40)

# Uma transição nunca funde duas poses da mesma pessoa (apareceriam mãos em dobro):
# - quem está em cena muda de pose ou de lugar no mesmo fundo: corte seco, sem "with";
# - muda o plano e a pessoa continua: g3_passagem, que escurece e abre;
# - a pessoa não estava, ou fica igual: corte_de_plano.
define g3_passagem = Fade(0.3, 0.0, 0.5, color="#12100e")

transform planos_objeto(ox, oy, oz):
    subpixel True
    xanchor 0.5 xpos ox
    yanchor 1.0 ypos oy
    zoom oz

transform planos_objeto_chega(ox, oy, oz):
    subpixel True
    xanchor 0.5 xpos ox + 150
    yanchor 1.0 ypos oy + 130
    zoom oz * 1.25
    easein_quad 2.8 xpos ox ypos oy zoom oz

default fh_cena_antes = None

# Depois de CENARIO_PLANOS (escritorios_profundidade.rpy).
init 2 python:
    for _g3_nome, (_g3_arquivo, _g3_origem, _g3_noite) in G3_PLANOS.items():
        for _g3_luz in ("", "_noite"):
            _g3_meio = [a for a in (G3_PASTA + _g3_arquivo + "_meio" + _g3_luz + ".webp", G3_PASTA + _g3_arquivo + "_meio.webp") if renpy.loadable(a)]
            if _g3_meio:
                CENARIO_PLANOS[_g3_nome + _g3_luz] = {"meio": _g3_meio[0], "piso": (0, 0), "pos": {}}

    # Folhagem desfocada na porta da rua, só no plano da bancada.
    for _g3_luz in ("", "_noite"):
        CENARIO_FRENTE["favor_pontes_fazer_g3" + _g3_luz] = {"arquivo": G3_PASTA + "pontes_fazer_frente" + _g3_luz + ".webp",
            "perto": 300.0, "desfoque": 0.0, "chega": (90.0, 0.0, 1.14)}

    # Save feito antes destes planos: quando alguém aparece num lugar que só existe no plano novo e o fundo
    # ainda é o antigo, o fundo troca. Partidas novas não passam por isto (ver planos_save_antigo.rpy).
    def g3_save_antigo():
        fundo = " ".join(renpy.get_attributes("bg", layer="master") or ())
        for plano, antigo, lugares in (
                ("favor_galeria_balcao_g3", "favor_galeria_balcao",
                 {"favor_pessoa": (SERGIO_BALCAO, SERGIO_VOLTA, SERGIO_DEPOSITO)}),
                ("favor_cine_plateia_g3", "favor_cine_sala_acesa",
                 {"favor_ademar": (CINE_ADEMAR_FRENTE, CINE_ADEMAR_SENTADO), "celina": (CINE_CELINA_CORREDOR,)})):
            if "_g3" in fundo or not fundo.startswith(antigo):
                continue
            novos = [t for t in lugares if any(l in lugares[t] for l in renpy.get_at_list(t, layer="master") or [])]
            if not novos:
                continue
            cam25_sai(0)
            # Quem ainda está no lugar antigo passa para o do plano novo.
            for tag in lugares:
                if tag not in novos and renpy.showing(tag, layer="master"):
                    d = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
                    while isinstance(d, renpy.display.motion.Transform):
                        d = d.child
                    renpy.show((tag,) + (renpy.get_attributes(tag, layer="master") or ()), what=d, at_list=[lugares[tag][0]])
            if fundo.endswith("_noite") and renpy.has_image("bg " + plano + "_noite", exact=True):
                plano += "_noite"
            renpy.hide("bg")
            renpy.show("bg " + plano, behind=[t for t in renpy.get_showing_tags("master")])

    config.start_interact_callbacks.insert(0, g3_save_antigo)

    # Programa na parede do saguão, quadro da recepção e gente no fundo do salão recuam com o fundo.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("foyer_cartaz", "g3_movel", "g3_grupo")

# Depois do manifesto de áudio (audio_local.rpy, init 20): sem isto o plano novo ficaria mudo.
init 21 python:
    for _g3_nome, (_g3_arquivo, _g3_origem, _g3_noite) in G3_PLANOS.items():
        for _g3_luz in ("", "_noite"):
            _g3_som = RW_AUDIO["bindings"].get("bg " + _g3_origem + _g3_luz) or RW_AUDIO["bindings"]["bg " + _g3_origem]
            RW_AUDIO["bindings"]["bg " + _g3_nome + _g3_luz] = _g3_som
