# cenarios_g1.rpy
# -------------------------------
# PLANOS DO CAMPUS E DAS HISTÓRIAS DE JOICE
# -------------------------------
# Cada plano é um bg com nome próprio, como em escritorios_profundidade.rpy: a camada
# da frente, o móvel e o piso saem do nome e acompanham save e rollback. Troca de plano:
#     $ campus_corte("quadro")
#     $ favor_pose("helena", "quadro_neutral", 1010, 0.62)
#     with corte_de_plano
# Arte e medidas: docs/evolucao25d/g1.md. Recorte: tools/cenarios/g1.py.

image bg campus_sala_estudo = "images/evolucao/campus/planos/sala_dia_fundo.webp"
image bg campus_sala_quadro = "images/evolucao/campus/planos/sala_quadro.webp"
image bg campus_sala_quadro_noite = "images/evolucao/campus/planos/sala_quadro_noite.webp"

image bg mostra_palco = "images/bg/planos/mostra_palco.webp"

image bg atelie_livre = "images/favores/bg/planos/atelie_livre.webp"
image bg atelie_livre_noite = "images/favores/bg/planos/atelie_livre_noite.webp"
image bg atelie_mesa = "images/favores/bg/planos/atelie_mesa.webp"
image bg atelie_mesa_noite = "images/favores/bg/planos/atelie_mesa_noite.webp"

# O celular entra pelo canto de baixo, como quem levanta a mão.
transform g1_sobe:
    subpixel True
    yoffset 520
    ease 0.6 yoffset 0

image g1_escuro = Solid("#1c1511")

init python:
    def _g1_gente(quadro):
        achou = []
        if quadro is not None:
            quadro.visit_all(lambda d: achou.append(d) if isinstance(d, RostoVivo) else None)
        return bool(achou)

    # corte_g1 e surge_g1 só servem aos encontros de story/joice.rpy.
    def corte_g1(old_widget=None, new_widget=None):
        """Troca de plano. Com gente nos dois quadros, passa por um escuro curto:
        um dissolve direto fundiria as duas poses e mostraria mãos em dobro."""
        if _g1_gente(old_widget) and _g1_gente(new_widget):
            return Fade(0.18, 0.0, 0.34, color="#1c1511")(old_widget=old_widget, new_widget=new_widget)
        return Dissolve(0.8)(old_widget=old_widget, new_widget=new_widget)

    def surge_g1(old_widget=None, new_widget=None):
        """Chegada de alguém. Quem já estava em cena troca de pose de uma vez."""
        if _g1_gente(old_widget) and _g1_gente(new_widget):
            return Dissolve(0.0)(old_widget=old_widget, new_widget=new_widget)
        return Dissolve(0.5)(old_widget=old_widget, new_widget=new_widget)

    def g1_escurece(cid=None):
        """Antes de cg_mostrar(cid) ou cg_retirar(): um escuro curto, para a CG não se
        fundir com o sprite da mesma pessoa. cg_retirar limpa a camada."""
        if store.cg_ativa == cid or (cid and not cg_disponivel(cid)) or not cg_transicao():
            return
        renpy.show("g1_escuro", layer="cg", zorder=10 if store.cg_ativa else -1)
        renpy.with_statement(Dissolve(0.18))

image favor_nina cadeira_neutral = "images/characters/favor_nina/cadeira_neutral.png"
# Quem visita a mostra está de costas, perto da câmera e um pouco fora de foco.
image concurso_visitante = Transform("images/favores/objetos/visitante_costas.webp", blur=2.0, matrixcolor=BrightnessMatrix(-0.12))

transform concurso_visita:
    subpixel True
    xanchor 0.5 yanchor 0.0 ypos 400 zoom 0.92
    xpos 60 alpha 0.0
    ease 1.1 xpos 250 alpha 1.0

image joice mural_neutral = "images/characters/joice/mural_neutral.png"
image joice celular_neutral = "images/characters/joice/celular_neutral.png"
image joice banco_neutral = "images/characters/joice/banco_neutral.png"
image joice banco_thinking = "images/characters/joice/banco_thinking.png"

image joice cafe_neutral = "images/characters/joice/cafe_neutral.png"
image joice cafe_positive = "images/characters/joice/cafe_positive.png"
image joice tapete_neutral = "images/characters/joice/tapete_neutral.png"
image joice tapete_thinking = "images/characters/joice/tapete_thinking.png"
image joice sofa_neutral = "images/characters/joice/sofa_neutral.png"
image joice sofa_thinking = "images/characters/joice/sofa_thinking.png"

# Onde Joice está sentada no encontro da semana ("" quando está de pé ou na mesa do campus).
default joice_lugar = ""

# Quem chega andando: do fundo até o lugar da conversa.
transform g1_chega(x0, y0, z0, x, y, z, t=2.4):
    subpixel True
    xanchor 0.5 yanchor 1.0
    xpos x0 ypos y0 zoom z0
    ease t xpos x ypos y zoom z

define favor_colega = Character(_("Colega da optativa"), color="#A9C7E8", image="colega_optativa")
image colega_optativa neutral = "images/characters/colega_optativa/neutral.png"

# Depois de CENARIO_FRENTE, CENARIO_PLANOS e FAVORES_TAGS_CENA (init 6).
init 7 python:
    # A mesa do dia com o livro no lugar do caderno de moda: serve às aulas e à prova.
    CENARIO_FRENTE["campus_sala_estudo"] = dict(CENARIO_FRENTE["campus_sala_dia"],
        meio="images/evolucao/campus/planos/sala_dia_mesa_livro.webp")
    # À noite o móvel fica na master (CENARIO_PLANOS), porque a tira que marca o livro é
    # pousada nele por cena_olhar_adereco_mostrar.
    CENARIO_FRENTE["campus_sala_noite"] = {"arquivo": "images/evolucao/campus/planos/sala_noite_frente.webp",
        "perto": 250.0, "desfoque": 0.0, "some_ao_olhar": True}
    CENARIO_PLANOS["campus_sala_noite"] = {"meio": "images/evolucao/campus/planos/sala_noite_mesa.webp",
        "piso": (380, 1056), "pos": {"esquerda": (560, 0.72), "centro": (960, 0.72), "direita": (1400, 0.72)}}
    for _g1_bg in ("campus_sala_quadro", "campus_sala_quadro_noite"):
        CENARIO_PLANOS[_g1_bg] = {"piso": (470, 835),
            "pos": {"esquerda": (560, 0.62), "centro": (1010, 0.62), "direita": (1420, 0.66)}}

    # O palco visto da primeira fila. A câmera fica parada (os cartões são pintados no
    # fundo): quem se move é a plateia, que se acomoda quando o plano abre.
    CENARIO_FRENTE["mostra_palco"] = {"arquivo": "images/bg/planos/mostra_palco_frente.webp",
        "perto": 420.0, "desfoque": 0.0, "chega": (0, 90, 1.06)}
    CENARIO_PLANOS["mostra_palco"] = {"piso": (432, 1143),
        "pos": {"esquerda": (610, 0.74), "centro": (760, 0.70), "direita": (1300, 0.66)}}
    MOSTRA_PLANOS["mostra_palco"] = (
        (((980, 535), (1146, 533), (1113, 688), (940, 682)),
         ((1212, 532), (1385, 531), (1355, 697), (1180, 690)),
         ((1451, 531), (1640, 529), (1611, 707), (1418, 698))),
        ((880, 176), (1850, 12), (1850, 478), (880, 500)), (1920, 1080))

    for _g1_luz in ("", "_noite"):
        CENARIO_PLANOS["atelie_livre" + _g1_luz] = {"piso": (390, 1006),
            "pos": {"esquerda": (560, 0.72), "centro": (960, 0.66), "direita": (1440, 0.62)}}
        CENARIO_PLANOS["atelie_mesa" + _g1_luz] = {"piso": (390, 1000),
            "meio": "images/favores/bg/planos/atelie_mesa_tampo%s.webp" % _g1_luz,
            "pos": {"esquerda": (300, 0.74), "centro": (900, 0.76), "direita": (1230, 0.78)}}
        CENARIO_PLANOS["favor_mercado_salao" + _g1_luz] = {"piso": (458, 891),
            "pos": {"esquerda": (560, 0.72), "centro": (1010, 0.74), "direita": (1420, 0.68)}}

    # O que está escrito ou preso na parede recua com ela.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("campus_quadro_texto", "campus_mural", "joice_movel", "mostra_cartoes")

    FAVORES_TAGS_CENA = FAVORES_TAGS_CENA + ("colega_optativa", "campus_quadro_texto", "campus_mural", "prova_folha", "mostra_cartoes", "concurso_objeto", "concurso_visitante",
        "g1_folhas", "g1_celular", "joice_movel")

    # Piso (horizonte, altura por zoom) dos fundos que outros grupos também usam. Fica aqui,
    # e não em CENARIO_PLANOS, para não mudar a posição de quem aparece neles em outras cenas.
    G1_PISO = {"favor_praca": (480, 1130), "favor_orla": (500, 934), "favor_jardim_joice": (440, 1040),
               "cafe_esquina": (400, 1040), "joice_casa": (400, 1071), "ponto_noite": (390, 1460)}

    # Lugar: móvel que passa na frente, fundo, roupa da pose, x, y do pé, zoom e câmera.
    # No café a cadeira recua com o fundo: a câmera mira perto do centro, senão ela sai do assento.
    JOICE_LUGARES = {
        "cafe": ("mesa_cafe", "cafe_esquina_", "casual_preto", 1270, 985, 0.50, (0.52, 0.53, 1.24)),
        # Afastado: o tapete e as pernas cruzadas ficam acima da caixa de fala, também com texto maior.
        "tapete": (None, "joice_chao_", "casa", 850, 658, 0.40, (0.45, 0.56, 1.0)),
        # Quadril e meias em cima da almofada, sem passar da borda da frente; a sombra vai no fundo.
        "sofa": (None, "joice_sofa_", "chuva", 700, 668, 0.49, (0.38, 0.28, 1.08)),
    }

    def joice_sentar(lugar=None):
        """Senta Joice, se o fundo e a roupa da semana são os da pose. Sem lugar, desfaz."""
        store.joice_lugar = ""
        renpy.hide("joice_movel")
        if not lugar:
            return
        movel, fundo, roupa = JOICE_LUGARES[lugar][:3]
        nome = plano_nome() or ""
        if not movel:
            # O lugar tem plano próprio, desenhado na escala dela: troca o fundo pela mesma hora.
            antes = "joice_tapete_" if nome.startswith("joice_tapete_") else "joice_casa_"
            plano = fundo + nome[len(antes):]
            if nome.startswith(antes) and joice_roupa() == roupa and renpy.has_image(("bg", plano), exact=True):
                store.joice_lugar = lugar
                renpy.show(("bg", plano))
            return
        arquivo = "images/evolucao/joice/planos/%s_%s.webp" % (movel, nome[len(fundo):])
        if nome.startswith(fundo) and joice_roupa() == roupa and renpy.loadable(arquivo):
            store.joice_lugar = lugar
            renpy.show("joice_movel", what=renpy.displayable(arquivo), zorder=2)

    def joice_enquadramento():
        """O lugar de Joice na cena. Toda pose repete este `at`: um save antigo voltaria com ela solta."""
        if store.joice_lugar in ("tapete", "sofa") and (plano_nome() or "").startswith(("joice_casa_", "joice_tapete_")):
            # Save feito quando ela ainda se sentava no quadro da sala inteira ou no tapete visto de perto.
            joice_sentar(store.joice_lugar)
        if store.joice_lugar:
            return planos_pessoa(*JOICE_LUGARES[store.joice_lugar][3:6])
        if store.im_local == "joice_casa":
            return g1_pe(1330, 0.66)
        if store.im_local == "joice_passeio":
            return g1_pe(1010, 0.74)
        if store.im_local == "joice_cafe":
            return g1_pe(800, 0.64)
        if (plano_nome() or "").startswith("campus_sala_quadro"):
            return g1_pe(980, 0.74)
        return campus_enquadramento()

    def joice_sofa_save_antigo():
        """Save feito com ela na frente do sofá: ao carregar, vai para o assento."""
        if store.joice_lugar != "sofa" or not renpy.showing("joice", layer="master"):
            return
        antes = renpy.get_at_list("joice", layer="master") or []
        antigo = [getattr(getattr(t, "context", None), "context", {}) == {"x": 720, "y": 873, "z": 0.62} for t in antes]
        if any(antigo):
            pose, figura = ("joice",) + (renpy.get_attributes("joice", layer="master") or ()), None
            if len(pose) == 1:
                # `show expression ... as joice` não guarda a pose: a figura está dentro dos `at` da cena.
                figura = renpy.game.context().scene_lists.get_displayable_by_tag("master", "joice")
                for _ in antes:
                    figura = figura.child
            # Sem tirar antes, ela herdaria o zoom antigo.
            renpy.hide("joice")
            renpy.show(pose, what=figura, at_list=[joice_enquadramento() if a else t for a, t in zip(antigo, antes)])

    # Ao carregar, a cena ainda não voltou; na primeira interação, já.
    config.start_interact_callbacks.insert(0, joice_sofa_save_antigo)

    def joice_aproxima():
        """O momento em que a conversa pesa: mais perto, com o fundo fora de foco."""
        if store.joice_lugar:
            x, y, z = JOICE_LUGARES[store.joice_lugar][6]
            cam25_foco(x, y - 0.06, z=z + 0.12, t=2.0, desfoque=5.0)
        else:
            cam25_foco({"joice_casa": 0.66, "joice_passeio": 0.53}.get(store.im_local, 0.55), 0.28, z=1.2, t=2.0, desfoque=5.0)

    def joice_janela():
        """Dela para a janela, onde a chuva cai."""
        if store.joice_lugar == "sofa":
            cam25_foco(0.68, 0.16, z=1.14, t=2.6, desfoque=0.0)
        elif store.im_local == "joice_casa":
            cam25_foco(0.42, 0.3, z=1.18, t=2.6, desfoque=0.0)
        else:
            cam25_foco(0.3, 0.3, z=1.12, t=2.6, desfoque=0.0)

    def joice_camera():
        """A câmera do lugar, depois da chegada."""
        if store.joice_lugar:
            x, y, z = JOICE_LUGARES[store.joice_lugar][6]
            cam25_foco(x, y, z=z, t=2.4)
        elif store.im_local == "joice_casa":
            cam25_foco(0.62, 0.25, z=1.12, t=2.4)
        elif store.im_local == "joice_passeio":
            cam25_foco(0.54, 0.28, z=1.08, t=3.0)
        else:
            cam25_sai()

    CAMPUS_PLANOS = {"quadro": ("campus_sala_quadro", "campus_sala_quadro_noite"),
                     "estudo": ("campus_sala_estudo", "campus_sala_noite"),
                     "mesa": ("campus_sala_dia", "campus_sala_noite")}

    def g1_tira_gente():
        """Quem está em cena sai antes de o plano mudar: no meio do dissolve, a mesma pessoa
        apareceria em duas poses. Os sprites de quem chamou o favor ficam."""
        havia = any(renpy.showing(tag) for tag in FAVORES_TAGS_CENA)
        favor_cena_limpar()
        # Sem ninguém, assenta o quadro: quem acabou de ser escondido ainda estaria no dissolve seguinte.
        renpy.with_statement(Dissolve(0.3) if havia else None)

    def campus_corte(plano):
        """Corta para outro plano da sala, na luz da hora. A cena mostra quem está nele."""
        g1_tira_gente()
        cam25_sai(0)
        renpy.show(("bg", CAMPUS_PLANOS[plano][time_period() == "noite"]))

    def atelie_corte(plano):
        g1_tira_gente()
        cam25_sai(0)
        renpy.show(("bg", "atelie_" + plano + ("_noite" if time_period() == "noite" else "")))

    def concurso_objeto(nome=None, x=0, y=0, zoom=1.0):
        """Peça na cadeira ou manequim, no piso da cena. Sem nome, tira o que estiver."""
        if not nome:
            renpy.hide("concurso_objeto")
            return
        ext = "webp" if nome == "manequim_joice" else "png"
        caminho = "images/favores/objetos/%s.%s" % (nome, ext)
        renpy.show("concurso_objeto", what=objeto_apoiado(caminho, OBJETOS_APOIO[caminho][0][2]),
                   at_list=[planos_pessoa(x, y, zoom)])

    def campus_joice_mesa(estado):
        """Joice sentada à mesa, se veste a roupa do campus; senão, a pose da roupa da semana."""
        if favor_joice_roupa() == "campus" and renpy.has_image("joice mesa_" + estado, exact=True):
            FAVORES_DIAG.joice = "joice mesa_" + estado
            return FAVORES_DIAG.joice
        return favor_joice_imagem(estado)

    def g1_pe(x, zoom):
        """Posição de quem está de pé no plano atual, na perspectiva do piso."""
        nome = plano_nome() or ""
        base = next((p for n, p in G1_PISO.items() if nome.startswith(n)), (380, 1056))
        horizonte, por_zoom = cenario_plano().get("piso", base)
        return planos_pessoa(x, int(horizonte + por_zoom * zoom), zoom)

    def g1_vem(x0, zoom0, x, zoom):
        """Chega andando do fundo; sem movimento, já está no lugar."""
        if not persistent.vida_movimento:
            return g1_pe(x, zoom)
        horizonte, por_zoom = next((p for n, p in G1_PISO.items() if (plano_nome() or "").startswith(n)), (380, 1056))
        return g1_chega(x0, int(horizonte + por_zoom * zoom0), zoom0, x, int(horizonte + por_zoom * zoom), zoom)

    def g1_folhas(nome=None):
        """Folhagem perto da câmera ("tufo" embaixo, "galho" em cima), nas cenas ao ar livre."""
        renpy.hide("g1_folhas")
        if nome:
            luz = "_noite" if time_period() == "noite" else ""
            renpy.show("g1_folhas", what=Transform("images/favores/bg/planos/folhas_%s%s.webp" % (nome, luz),
                       zoom=1.4 if nome == "tufo" else 1.0, xalign=1.0, yalign=1.0 if nome == "tufo" else 0.0), zorder=60)

    def g1_celular(arquivo=None, lado=0.5):
        """O celular na sua mão com a foto na tela. Sem arquivo, guarda. lado: o que a tela em pé mostra da foto."""
        if not arquivo:
            renpy.hide("g1_celular")
            return
        # A tela em pé recorta uma foto deitada: "lado" escolhe a parte que interessa.
        largura = 1131 if arquivo.startswith("images/cgs/") else 954
        # O recorte fica por fora: num Transform só, "crop" vale antes de "fit". Os 26 px somem com a borda branca.
        inteira = Transform(arquivo, xysize=(largura, 662), fit="cover")
        foto = Transform(inteira, crop=(int((largura - 326) * lado), 13, 326, 636), crop_relative=False)
        renpy.show("g1_celular", what=Composite((1920, 1080), (137, 132), foto, (-60, 0), "images/favores/objetos/mao_celular.webp"), zorder=61,
                    at_list=[g1_sobe] if persistent.vida_movimento and _preferences.transitions else [])

    def campus_joice_pose(pose):
        """Pose própria da cena, desenhada com a roupa do campus; nas outras semanas, a pose da roupa."""
        return "joice %s_neutral" % pose if favor_joice_roupa() == "campus" else favor_joice_imagem("neutral")

    def campus_folha_no_banco():
        """A folha entra no próprio fundo: em camada separada, a câmera a tiraria de cima do banco."""
        fundo = renpy.game.context().scene_lists.get_displayable_by_tag("master", "bg")
        while isinstance(fundo, renpy.display.motion.Transform):
            fundo = fundo.child
        folha = Transform("images/favores/objetos/folha_caida.webp", pos=(308, 797), anchor=(0.5, 0.5), zoom=0.72, rotate=75, subpixel=True)
        renpy.show(("bg",) + (renpy.get_attributes("bg", layer="master") or ()),
                   what=Fixed(fundo, folha, xysize=(config.screen_width, config.screen_height)))

    def _campus_foto_mural(arquivo, w, h):
        # O ajuste cover sozinho deixa sobrar imagem por fora do papel.
        largura, altura = renpy.image_size(arquivo)
        escala = min(largura / w, altura / h)
        cw, ch = round(w * escala), round(h * escala)
        recorte = ((largura - cw) // 2, (altura - ch) // 2, cw, ch)
        return Transform(Crop(recorte, arquivo), xysize=(w, h))

    def campus_mural_serie(ordem):
        """As três fotos na ordem escolhida, com o título embaixo."""
        partes = []
        for i, q in enumerate(ordem[:3]):
            partes += [(20 + i * 325, 170), letreiro_suporte("nota", 310, 330, "#fff8eb"),
                       (34 + i * 325, 185), _campus_foto_mural(CAMPUS_FOTO_QUADRO[q], 267, 218),
                       (34 + i * 325, 405), letreiro_texto(FAVOR_CAMPUS_QUADROS[q][0], 265, 65, 30, "#463932")]
        campus_mural(Composite((1000, 740), *partes))

    def campus_avesso_lugar(destino):
        """Onde vocês reveem a série, pelo destino que ela teve."""
        ordem = favor_historia_valor("campus_avesso", "ordem", ()) or ()
        if destino in ("concurso", "mural"):
            campus_corte("quadro")
            if len(ordem) == 3:
                campus_mural_serie(ordem)
            renpy.show(favor_joice_imagem("neutral"), at_list=[g1_pe(980, 0.70)])
            cam25_foco(0.6, 0.2, z=1.12, t=2.8)
            return
        campus_corte("mesa")
        renpy.show(campus_joice_mesa("neutral"), at_list=[campus_enquadramento()])
        if destino == "privado" and ordem:
            g1_celular(CAMPUS_FOTO_QUADRO[ordem[0]])

    def foto_joice_lugar(estado):
        """Depois da foto: sentada no banco da orla, ou de pé junto à janela do café."""
        if favor_historia_valor("foto_joice", "local") == "cafe":
            renpy.show("joice passeio_" + estado, at_list=[g1_pe(800, 0.72)])
        else:
            renpy.show("joice banco_thinking" if estado == "thinking" else "joice banco_neutral", at_list=[planos_pessoa(1130, 1060, 0.82)])

    def favor_pose(nome, pose, x, zoom, y=None):
        """favor_historia_pessoa com lugar próprio; y só para quem está sentado."""
        renpy.hide("favor_pessoa")
        renpy.hide("favor_banco")
        renpy.show("favor_pessoa", what=rosto_vivo("images/characters/%s/%s.png" % (nome, pose), "favor_pessoa", "favor_" + nome),
                   at_list=[g1_pe(x, zoom) if y is None else planos_pessoa(x, y, zoom)])

    def campus_quadro_prova(inteiro=True):
        """'COM CONSULTA' no quadro: a palavra termina com a segunda caneta."""
        texto = _("COM CON{color=#b8322a}SULTA{/color}") if inteiro else _("COM CON")
        letreiro = Text(texto, font="DejaVuSans.ttf", size=126, color="#26343c", italic=True, layout="nobreak")
        renpy.show("campus_quadro_texto", what=Fixed(
            localidade_material_projetado(Fixed(letreiro, xysize=(1100, 220)), ((318, 262), (776, 168), (776, 262), (318, 324)), (1920, 1080)),
            xysize=(config.screen_width, config.screen_height)))

    def campus_mural(material):
        """Prende um material de 1000x740 no mural do plano do quadro."""
        if plano_nome().endswith("_noite"):
            material = Transform(material, matrixcolor=TintMatrix("#f6c9b9"))
        renpy.show("campus_mural", what=Fixed(
            localidade_material_projetado(material, ((1290, 195), (1715, 125), (1715, 485), (1290, 480)), (1920, 1080)),
            xysize=(config.screen_width, config.screen_height)))

    def campus_mural_mostra():
        # A foto pronta mostra os dois lugares de fala; nos outros formatos ficam os cartões.
        if favor_historia_valor("mostra", "formato") == "dupla":
            foto = [(50, 40), letreiro_suporte("nota", 900, 520, "#fff8eb"),
                    (74, 56), _campus_foto_mural(CGS["favor_mostra"]["arquivo"], 814, 456)]
        else:
            foto = []
            for i, cor in enumerate(("petroleo", "amarelo", "branco")):
                foto += [(-55 + i * 320, 40), Transform("images/favores/objetos/cartoes_mostra_%s.png" % cor, xysize=(470, 470), fit="contain")]
        legenda = __(_("Mostra dos três minutos\ngrupo da optativa")).replace("\n", " · ")
        campus_mural(Composite((1000, 740), *foto,
            (45, 578), letreiro_suporte("nota", 910, 124, "#ffe9ab"),
            (81, 585), letreiro_texto(legenda, 807, 96, 39, "#42382d", uma_linha=True)))

# Os planos novos soam como a sala. RW_AUDIO é lido em init 20.
init 21 python:
    for _g1_bg, _g1_base in (("campus_sala_estudo", "campus_sala_dia"), ("campus_sala_quadro", "campus_sala_dia"),
                             ("campus_sala_quadro_noite", "campus_sala_noite"), ("mostra_palco", "mostra_auditorio"),
                             ("atelie_livre", "favor_mercado_atelie"), ("atelie_mesa", "favor_mercado_atelie"),
                             ("atelie_livre_noite", "favor_mercado_atelie_noite"), ("atelie_mesa_noite", "favor_mercado_atelie_noite")):
        RW_AUDIO["bindings"]["bg " + _g1_bg] = RW_AUDIO["bindings"]["bg " + _g1_base]
