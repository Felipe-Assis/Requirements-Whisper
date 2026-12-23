# cenarios_joice.rpy
# -------------------------------
# PLANOS E POSES DE JOICE: laboratório, café e escrivaninha
# -------------------------------
# Estes planos entram ao lado dos cenários originais, que continuam em cena como plano
# aberto. Usa os ajudantes de cenarios_g1.rpy. Arte: tools/cenarios/joice.py.

image bg laboratorio_monitor = "images/evolucao/campus/planos/laboratorio_monitor.webp"
# A mesma arte de laboratorio_*_ativo. O nome próprio deixa de fora o painel da aula de testes.
image bg laboratorio_visita_dia = bg_cobrir("images/evolucao/campus/laboratorio_dia_ativo.png")
image bg laboratorio_visita_noite = bg_cobrir("images/evolucao/campus/laboratorio_noite_ativo.png")
image bg joice_escrivaninha = "images/evolucao/joice/planos/escrivaninha.webp"
image bg joice_escrivaninha_tarde = "images/evolucao/joice/planos/escrivaninha_tarde.webp"
image bg joice_escrivaninha_noite = "images/evolucao/joice/planos/escrivaninha_noite.webp"
image bg joice_tapete_dia = "images/evolucao/joice/planos/tapete_dia.webp"
image bg joice_tapete_tarde = "images/evolucao/joice/planos/tapete_tarde.webp"
image bg joice_tapete_noite = "images/evolucao/joice/planos/tapete_noite.webp"
image bg joice_sofa_chuva = "images/evolucao/joice/planos/sofa_chuva.webp"
# A calçada do café já existia em arquivo e ainda não aparecia em nenhuma cena.
image bg cafe_esquina_exterior_dia = bg_cobrir("images/bg/cafe_esquina_exterior_dia.png")

image joice notebook_neutral = "images/characters/joice/notebook_neutral.png"
image joice lab_neutral = "images/characters/joice/lab_neutral.png"
image joice lab_thinking = "images/characters/joice/lab_thinking.png"
image joice lab_positive = "images/characters/joice/lab_positive.png"
image joice hd_neutral = "images/characters/joice/hd_neutral.png"
image joice hd_thinking = "images/characters/joice/hd_thinking.png"
image joice hd_positive = "images/characters/joice/hd_positive.png"
image joice escrivaninha_neutral = "images/characters/joice/escrivaninha_neutral.png"
image joice escrivaninha_thinking = "images/characters/joice/escrivaninha_thinking.png"
image joice escrivaninha_positive = "images/characters/joice/escrivaninha_positive.png"
image joice abraco_neutral = "images/characters/joice/abraco_neutral.png"
image joice selfie_neutral = "images/characters/joice/selfie_neutral.png"

# O que existe da coleção antes de mexer: (id, nome, medida e tamanho, imagem, o que se vê).
define JOICE_VERSOES = (
    ("hoje", _("Hoje, 7:50 · nesta pasta"), _("1080 × 764 pontos · 0,6 MB"), "versoes_reduzida",
     _("É o arquivo que ela salvou por cima. De perto, o laço do ombro vira uma escada de quadradinhos.")),
    ("ontem", _("Ontem, 22:40 · histórico"), _("7016 × 4961 pontos · 38 MB"), "versoes_inteira",
     _("O desenho inteiro, com o laço no ombro. Dá para ver cada dobra do tecido.")),
    ("pendrive", _("Pen drive, há três semanas"), _("7016 × 4961 pontos · 41 MB"), "versoes_antiga",
     _("Tem todo o detalhe, mas ainda é o vestido antigo, com as abas nos ombros.")),
)

init 8 python:
    G1_PISO["laboratorio"] = (400, 1000)
    # g1_pe e g1_vem usam o primeiro prefixo que casa: a calçada vem antes do salão do café.
    G1_PISO = dict([("cafe_esquina_exterior", (500, 1250)), ("cafe_torre_terreo", (330, 1158)),
                    ("startup_coworking_aberto", CENARIO_PLANOS["startup_coworking_aberto"]["piso"])] + list(G1_PISO.items()))
    # Sem móvel recortado: a mesa está atrás dela, no próprio fundo.
    JOICE_ESCRIVANINHA = (740, 1290, 0.86)
    JOICE_LUGARES["escrivaninha"] = (None, "joice_escrivaninha", "casa") + JOICE_ESCRIVANINHA + ((0.44, 0.30, 1.04),)
    FAVORES_TAGS_CENA = FAVORES_TAGS_CENA + ("versoes_tela",)
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("versoes_tela",)
    # Cantos da tela em cada plano, em 1920x1080, e o tamanho do material.
    VERSOES_TELAS = {
        "laboratorio_monitor": (((1187, 167), (1831, 68), (1802, 575), (1161, 531)), (1280, 860)),
        "joice_escrivaninha": (((1588, 466), (1850, 466), (1796, 692), (1542, 649)), (1120, 860)),
    }

    def versoes_material(estado, tamanho):
        """O que a tela mostra: um arquivo aberto, o aviso de substituição ou a lista com os recados."""
        w, h = tamanho
        barra = 92

        def janela(titulo, arquivo):
            return [(0, 0), Solid("#26343c", xysize=(w, h)),
                    (34, 20), Text(titulo, size=40, color="#ffffff", layout="nobreak"),
                    (0, barra), Transform("images/favores/artefatos/%s.webp" % arquivo, xysize=(w, h - barra), fit="cover")]

        if estado == "ampliada":
            partes = janela(_("teste.png · 7016 × 4961"), "versoes_ampliada")
        elif estado == "recuperada":
            partes = janela(_("ombro_recuperado.png · 7016 × 4961"), "versoes_inteira")
        elif estado == "pendrive":
            partes = janela(_("Pen drive · vestido antigo"), "versoes_antiga")
            partes += [(140, 250), Solid("#26343c", xysize=(1000, 420)), (146, 256), Solid("#fbf7ee", xysize=(988, 408)),
                       (190, 290), Text(_("Substituir 14 arquivos?"), size=60, bold=True, color="#26343c"),
                       (190, 390), Text(_("9 deles são mais novos nesta pasta do que no pen drive."), size=46, color="#26343c", xmaximum=900),
                       (190, 550), Solid("#b8322a", xysize=(380, 82)), (222, 562), Text(_("Substituir"), size=44, color="#ffffff"),
                       (610, 550), Solid("#d9d2c4", xysize=(380, 82)), (642, 562), Text(_("Cancelar"), size=44, color="#26343c")]
        elif estado in ("recados", "recado_escrito"):
            linhas = [(_("ontem"), _("Ombro solto: o braço levanta") if estado == "recado_escrito" else "…"),
                      (_("terça"), "…"), (_("há 3 semanas"), "…")]
            partes = [(0, 0), Solid("#fbf7ee", xysize=(w, h)), (0, 0), Solid("#26343c", xysize=(w, 120)),
                      (40, 30), Text(_("Versões da coleção"), size=54, color="#ffffff")]
            for i, (quando, recado) in enumerate(linhas):
                y = 160 + i * 225
                partes += [(40, y), Solid("#e6dcc8", xysize=(w - 80, 200)),
                           (70, y + 22), Text(quando, size=46, color="#8a5a2b", bold=True),
                           (70, y + 98), Text(recado, size=58, color="#26343c")]
        else:
            partes = janela(_("final_agora_vai.png · 1080 × 764"), "versoes_reduzida")
        return Composite(tamanho, *partes)

    def versoes_mostrar(estado=None):
        """Põe um estado na tela do plano atual. Sem estado, apaga."""
        nome = (plano_nome() or "").replace("_noite", "").replace("_tarde", "")
        if not estado or nome not in VERSOES_TELAS:
            renpy.hide("versoes_tela")
            return
        quad, tamanho = VERSOES_TELAS[nome]
        atores = [t for t in renpy.get_showing_tags("master") if t not in ("bg", "versoes_tela")]
        renpy.show("versoes_tela", what=Fixed(localidade_material_projetado(versoes_material(estado, tamanho), quad, (1920, 1080)),
                                             xysize=(config.screen_width, config.screen_height)), behind=atores)

    def joice_plano(nome):
        """Corta para um plano deste arquivo ou para o cenário original, na luz da hora."""
        cam25_sai(0)
        favor_cena_limpar()
        noite = time_period() == "noite"
        if nome == "laboratorio":
            nome = "laboratorio_visita_" + ("noite" if noite else "dia")
        elif nome == "casa":
            nome = "joice_casa_" + ("noite" if noite else "dia" if game_hour < 12 else "tarde")
        elif nome == "cafe":
            nome = "cafe_esquina_" + time_period()
        else:
            luz = "_noite" if noite else "_tarde" if game_hour >= 12 else ""
            if luz and renpy.has_image("bg " + nome + luz, exact=True):
                nome += luz
        renpy.show(("bg", nome))

    def joice_cafe_mesa():
        """A mesa do café passa na frente de quem está sentado."""
        arquivo = "images/evolucao/joice/planos/mesa_cafe_%s.webp" % (plano_nome() or "")[len("cafe_esquina_"):]
        if renpy.loadable(arquivo):
            renpy.show("joice_movel", what=renpy.displayable(arquivo), zorder=2)

# Os planos novos soam como o lugar a que pertencem. RW_AUDIO é lido em init 20.
init 21 python:
    for _j_bg, _j_base in (("laboratorio_monitor", "laboratorio_dia_ativo"), ("laboratorio_visita_dia", "laboratorio_dia_ativo"),
                           ("laboratorio_visita_noite", "laboratorio_noite_ativo"), ("joice_escrivaninha", "joice_casa_dia"),
                           ("joice_escrivaninha_tarde", "joice_casa_tarde"), ("joice_tapete_dia", "joice_casa_dia"),
                           ("joice_tapete_tarde", "joice_casa_tarde"), ("joice_tapete_noite", "joice_casa_noite"),
                           ("joice_sofa_chuva", "joice_casa_chuva"),
                           ("joice_escrivaninha_noite", "joice_casa_noite")):
        RW_AUDIO["bindings"]["bg " + _j_bg] = RW_AUDIO["bindings"]["bg " + _j_base]

# Comparar antes de decidir: a lista à esquerda, o arquivo escolhido em tamanho real à direita.
screen versoes_comparar():
    modal True
    zorder 130
    default atual = "hoje"
    $ tam = 34 if texto_maior_ativo() else 28
    $ _vid, _vnome, _vmedida, _varquivo, _vtexto = next(v for v in JOICE_VERSOES if v[0] == atual)
    key "game_menu" action Return()
    add Solid("#000000b0")
    frame:
        style "nb_painel"
        align (0.5, 0.5)
        xysize (1700, 970)
        vbox:
            spacing 20
            text _("A pasta da coleção") style "nb_titulo"
            hbox:
                spacing 28
                vbox:
                    xsize 600
                    spacing 18
                    for _i, (_oid, _onome, _omedida, _oarq, _otexto) in enumerate(JOICE_VERSOES):
                        textbutton _onome:
                            id ("versao_" + _oid)
                            style "nb_botao"
                            xfill True
                            text_size tam
                            selected atual == _oid
                            default_focus _i == 0
                            alt __(_onome) + ". " + __(_omedida)
                            action SetScreenVariable("atual", _oid)
                    text _("Escolha um arquivo para ver o mesmo detalhe em tamanho real. Olhar não altera nada.") style "nb_dica" size (tam - 2)
                frame:
                    style "nb_documento"
                    xysize (1000, 720)
                    vbox:
                        spacing 14
                        fixed:
                            xysize (930, 430)
                            clipping True
                            add Transform("images/favores/artefatos/%s.webp" % _varquivo, xsize=930, fit="contain"):
                                alt _vtexto
                        text _vmedida style "nb_documento_titulo" size (tam + 4)
                        text _vtexto style "nb_documento_texto" size tam xmaximum 930
            textbutton _("Voltar à conversa · Esc"):
                id "versoes_fechar"
                style "nb_botao"
                action Return()
