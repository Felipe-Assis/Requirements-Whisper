# cenarios_corp.rpy
# -------------------------------
# ROTA CORPORATIVA: LUGARES EM PLANOS E ONDE CADA PESSOA FICA
# -------------------------------
# Cada lugar tem o plano aberto de sempre e um plano próximo, com o móvel numa imagem à parte
# na frente das pessoas (tools/cenarios/planos_corp.py). Os dados entram em CENARIO_PLANOS
# (escritorios_profundidade.rpy), que cuida do móvel, da sombra, do save e do rollback.
# Nas cenas:
#     show co_dev neutral at corp_pos(1240, 0.55)              # x na tela e distância (zoom)
#     show co_dev neutral at corp_chega(1240, 0.55)            # vem andando da porta do lugar
#     show co_legado mesa_neutral at corp_mesa(520, 250, 0.33) # sentado: x, topo da cabeça, zoom
#     $ corp_foco("co_legado", 1.16)                           # câmera 2.5D em quem fala; cam25_sai() volta
#     with corp_corte      # troca de plano com a mesma pessoa nos dois: não funde duas poses
# A altura dos pés sai da distância: mudar só o zoom faria a pessoa flutuar.
# O rosto de quem fala tem 110 px a partir de zoom 0.55 (0.50 com a câmera aproximada).
# Composição por cena e motivos: docs/evolucao25d/corporativo.md.

# Uma arte serve a dois horários quando a janela não aparece ou o céu é o mesmo.
image bg torre_reuniao_ilha = "images/planos/torre_ilha_fundo.webp"
image bg sala_servidores_neide = "images/planos/servidores_neide_fundo.webp"
image bg central_atendimento_baia = "images/planos/central_baia_fundo.webp"
image bg central_atendimento_baia_poente = "images/planos/central_baia_poente_fundo.webp"
image bg copa_torre_maquina = "images/planos/copa_maquina_fundo.webp"
image bg sala_arquivo_mesa = arquivo_luz("images/planos/arquivo_mesa_fundo_dia.png", "images/planos/arquivo_mesa_fundo.webp", "images/planos/arquivo_mesa_fundo_noite.png")
image bg refeitorio_torre_mesa = "images/planos/refeitorio_mesa_fundo.webp"
# A mesa do meio é a mesma arte espelhada: a janela passa para o outro lado.
image bg refeitorio_torre_mesa_meio = "images/planos/refeitorio_mesa_meio_fundo.webp"
image bg compasso_escritorio_janela_manha = "images/planos/compasso_janela_fundo.webp"
# À tarde o plano aberto ainda tem céu azul: o próximo usa a arte do dia. "poente" é o fim da tarde.
image bg compasso_escritorio_janela_tarde = "images/planos/compasso_janela_fundo.webp"
image bg compasso_escritorio_janela_poente = "images/planos/compasso_janela_poente_fundo.webp"
image bg compasso_escritorio_janela_noite = "images/planos/compasso_janela_noite_fundo.webp"
image bg compasso_escritorio_telas_manha = "images/planos/compasso_chegada_fundo.webp"
image bg compasso_escritorio_telas_tarde = "images/planos/compasso_chegada_fundo.webp"
image bg compasso_escritorio_telas_poente = "images/planos/compasso_telas_poente_fundo.webp"
image bg compasso_escritorio_telas_noite = "images/planos/compasso_telas_noite_fundo.webp"
image bg compasso_escritorio_festa_bolo = "images/planos/compasso_festa_bolo_fundo.webp"
image bg compasso_escritorio_quadro_manha = "images/planos/compasso_quadro_manha_fundo.webp"
image bg compasso_escritorio_quadro_tarde = "images/planos/compasso_quadro_tarde_fundo.webp"

# À mesa: da cabeça ao quadril, o móvel cobre o corte.
image co_mentora mesa_neutral = "images/characters/co_mentora/mesa_neutral.png"
image co_mentora mesa_thinking = "images/characters/co_mentora/mesa_thinking.png"
image co_mentora mesa_serious = "images/characters/co_mentora/mesa_serious.png"
image co_legado mesa_neutral = "images/characters/co_legado/mesa_neutral.png"
image co_legado mesa_thinking = "images/characters/co_legado/mesa_thinking.png"
image co_legado mesa_serious = "images/characters/co_legado/mesa_serious.png"
image co_dev mesa_neutral = "images/characters/co_dev/mesa_neutral.png"
image co_dev mesa_thinking = "images/characters/co_dev/mesa_thinking.png"
image co_dev mesa_serious = "images/characters/co_dev/mesa_serious.png"
image co_qualidade mesa_neutral = "images/characters/co_qualidade/mesa_neutral.png"
image co_qualidade mesa_thinking = "images/characters/co_qualidade/mesa_thinking.png"
image co_qualidade mesa_serious = "images/characters/co_qualidade/mesa_serious.png"

# Sentados dos dois lados da mesa comprida: desenhados na própria arte, do tamanho da tela.
image co_qualidade ilha_neutral = "images/characters/co_qualidade/ilha_neutral.png"
image co_qualidade ilha_thinking = "images/characters/co_qualidade/ilha_thinking.png"
image co_qualidade ilha_serious = "images/characters/co_qualidade/ilha_serious.png"
image co_legado ilha_neutral = "images/characters/co_legado/ilha_neutral.png"
image co_legado ilha_thinking = "images/characters/co_legado/ilha_thinking.png"
image co_legado ilha_serious = "images/characters/co_legado/ilha_serious.png"
# Neusa fala sem Character: o nome da fala diz quando a boca mexe.
image co_neusa baia = rosto_vivo("images/characters/figurantes_corp/neusa.png", "co_neusa", '"Neusa"')
image co_paulo baia = "images/characters/figurantes_corp/paulo.png"

image co_legado apoiado = "images/characters/co_legado/apoiado.png"
image co_qualidade quadro = "images/characters/co_qualidade/quadro.png"
image co_dev celular = "images/characters/co_dev/celular.png"

# Dissolver entre dois planos com a mesma pessoa mostraria mãos e rosto em dobro. Aqui um plano
# some antes de o outro entrar. Com gente diferente (ou ninguém) vale o corte_de_plano.
define corp_corte = Fade(0.16, 0.0, 0.34, color="#141c26")

init 2 python:

    # O que está escrito no quadro acompanha o fundo na câmera 2.5D.
    CAM25_NO_FUNDO = CAM25_NO_FUNDO + ("quadro_corp",)

    # Plano aberto: horizonte, quanto o pé desce por unidade de zoom e a porta por onde se chega.
    for _corp_piso, _corp_porta, _corp_fundos in (
        ((420, 1250), (740, 0.27), ["compasso_escritorio_%s%s" % (h, o) for h in ("manha", "tarde", "noite") for o in ("", "_ocupado")]
                      + ["compasso_escritorio_festa", "compasso_escritorio_aberto"]),
        ((546, 889), (330, 0.30), ["torre_reuniao_dia"]),
        ((420, 1000), (900, 0.30), ["torre_cab_dia", "torre_cab_noite", "sala_servidores", "sala_arquivo_tarde"]),
        ((420, 1000), (600, 0.34), ["copa_torre_tarde"]),
        ((400, 1000), (960, 0.34), ["central_atendimento_manha", "central_atendimento_tarde", "central_atendimento_noite"]),
        ((420, 1050), (980, 0.25), ["refeitorio_torre_%s%s" % (h, o) for h in ("tarde", "noite") for o in ("", "_ocupado")]),
        ((430, 1010), (960, 0.30), ["cafe_torre_terreo_dia", "cafe_torre_terreo_noite"]),
    ):
        for _corp_fundo in _corp_fundos:
            CENARIO_PLANOS.setdefault(_corp_fundo, {"piso": _corp_piso, "pos": {
                "esquerda": (560, 0.56), "centro": (960, 0.60), "direita": (1300, 0.50)}})["porta"] = _corp_porta

    # Plano próximo: olho da câmera a 1,20-1,50 m, então a cabeça de quem está de pé fica
    # perto do horizonte a qualquer distância.
    for _corp_fundo, _corp_piso, _corp_porta, _corp_movel in (
        ("torre_reuniao_ilha", (367, 1271), (1000, 0.24), "torre_ilha"),
        ("sala_servidores_neide", (389, 1271), (420, 0.22), "servidores_neide"),
        ("central_atendimento_baia", (356, 1052), (860, 0.30), "central_baia"),
        ("central_atendimento_baia_poente", (356, 1052), (860, 0.30), "central_baia_poente"),
        ("copa_torre_maquina", (367, 1200), (440, 0.30), "copa_maquina"),
        ("refeitorio_torre_mesa", (367, 1095), (1080, 0.26), "refeitorio_mesa"),
        ("refeitorio_torre_mesa_meio", (367, 1095), (840, 0.26), "refeitorio_mesa_meio"),
        ("sala_arquivo_mesa", (367, 1270), (1250, 0.24), "arquivo_mesa"),
        ("compasso_escritorio_janela_manha", (367, 1270), (1230, 0.24), "compasso_janela"),
        ("compasso_escritorio_janela_tarde", (367, 1270), (1230, 0.24), "compasso_janela"),
        ("compasso_escritorio_janela_poente", (367, 1270), (1230, 0.24), "compasso_janela_poente"),
        ("compasso_escritorio_janela_noite", (367, 1270), (1230, 0.24), "compasso_janela_noite"),
        ("compasso_escritorio_telas_manha", (380, 1196), (560, 0.24), "compasso_telas_manha"),
        ("compasso_escritorio_telas_tarde", (380, 1196), (560, 0.24), "compasso_telas_manha"),
        ("compasso_escritorio_telas_poente", (380, 1196), (560, 0.24), "compasso_telas_poente"),
        ("compasso_escritorio_telas_noite", (380, 1196), (560, 0.24), "compasso_telas_noite"),
        ("compasso_escritorio_quadro_manha", (420, 1250), (740, 0.27), None),
        ("compasso_escritorio_quadro_tarde", (420, 1250), (740, 0.27), None),
        ("compasso_escritorio_festa_bolo", (464, 1250), (441, 0.35), "compasso_festa_bolo"),
    ):
        CENARIO_PLANOS[_corp_fundo] = {"piso": _corp_piso, "porta": _corp_porta, "pos": {
            "esquerda": (560, 0.62), "centro": (960, 0.62), "direita": (1320, 0.58)}}
        if _corp_movel:
            CENARIO_PLANOS[_corp_fundo]["meio"] = "images/planos/%s_meio.webp" % _corp_movel
            # Quanto o móvel fica à frente das pessoas para a câmera 2.5D. Na ilha e na baia a
            # pessoa foi desenhada encostada no tampo: os dois andam juntos.
            CENARIO_PLANOS[_corp_fundo]["meio_perto"] = 0.0 if _corp_movel.startswith(("torre_ilha", "central_baia")) else 170.0
    del _corp_piso, _corp_porta, _corp_fundos, _corp_fundo, _corp_movel

    def corp_pe(z):
        """Altura do pé na tela para quem está a esta distância, no fundo em cena."""
        horizonte, por_zoom = cenario_plano().get("piso", (420, 1100))
        return int(horizonte + por_zoom * z)

    def corp_porta():
        return cenario_plano().get("porta", (960, 0.3))

    def corp_pos(x, z):
        return planos_pessoa(x, corp_pe(z), z)

    # Onde está o rosto na arte já desenhada no lugar.
    CORP_ROSTOS = {"co_legado": 0.72, "co_qualidade": 0.27, "co_neusa": 0.38, "co_paulo": 0.36}

    def corp_foco(alvo, z=1.14, t=1.4, y=None, desfoque=2.0):
        """cam25_foco em alguém em cena (pela tag) ou num x da tela (0 a 1). Chamada de novo
        com outra pessoa, a câmera desliza até ela."""
        if isinstance(alvo, str):
            x = CORP_ROSTOS.get(alvo, 0.5)
            for tr in renpy.get_at_list(alvo, layer="master") or []:
                x = getattr(getattr(tr, "context", None), "context", {}).get("x", x * config.screen_width) / float(config.screen_width)
            alvo = x
        if y is None:
            # Mirar alto esconderia o móvel atrás da caixa de fala.
            y = 0.47 if cenario_meio() else 0.34
        cam25_foco(alvo, y=y, z=z, t=t, desfoque=desfoque)

    def corp_movel_sincroniza():
        """Com a câmera 2.5D ligada o móvel vai para mais perto que as pessoas e corre mais que elas."""
        perto = cenario_plano().get("meio_perto")
        if not perto or not renpy.showing("cenario_meio"):
            return
        ligada = bool(cam_ativo and cam25_camera)
        if ligada == ("perto" in renpy.get_attributes("cenario_meio")):
            return
        nome = ("cenario_meio", "perto") if ligada else ("cenario_meio",)
        renpy.hide("cenario_meio")
        renpy.show(nome, what=rw_vivo(cenario_meio()), zorder=MEIO_ZORDER,
                   at_list=[corp_movel_perto(perto)] if ligada else [corp_movel_volta(perto)] if cam25_camera and cam_tempo(1) else [])

    config.start_interact_callbacks.append(corp_movel_sincroniza)

    # Save feito antes dos planos próximos: a cena segue no fundo aberto de antes, sem o móvel que
    # cobre o corte das poses sentadas. Quem tem par de pé fica de pé; os atendentes, que são só
    # da baia, não aparecem. A próxima troca de fundo da cena já acerta tudo.
    CORP_DE_PE = {"co_mentora": 560, "co_qualidade": 740, "co_legado": 920, "co_dev": 1100}

    def corp_save_antigo():
        if cenario_meio() or plano_nome() == "torre_reuniao_mesa":
            return
        for quem, x in CORP_DE_PE.items():
            pose = (renpy.get_attributes(quem, layer="master") or ("",))[0]
            if pose.startswith(("mesa_", "ilha_")):
                config.show((quem, pose.split("_", 1)[1]), at_list=[corp_pos(x, 0.54)])
        for quem in ("co_neusa", "co_paulo"):
            if renpy.showing(quem, layer="master"):
                renpy.hide(quem)

    config.start_interact_callbacks.insert(0, corp_save_antigo)

    def corp_ponta(x):
        """De pé na outra ponta da mesa comprida: o tampo cobre as pernas."""
        return planos_pessoa(x, 835, 0.48)

    def corp_vai(x, z):
        if not persistent.vida_movimento or not _preferences.transitions:
            return corp_pos(x, z)
        return corp_vai_andando(x, corp_pe(z), z)

    def corp_plano(nome):
        """Corta para um plano próximo na luz da hora (telas, janela, quadro ou baia da central).
        Usado no tempo livre, em que o relógio varia; depois dele vem o with corte_de_plano."""
        cam25_corta()
        renpy.scene()
        if nome == "central_atendimento_baia":
            # A baia só tem dia e sol baixo.
            renpy.show(("bg", nome + ("_poente" if sol_baixo() or time_period() == "noite" else "")))
            return
        fundo = nome + "_" + time_period()
        # O quadro não tem arte à noite; o plano aberto tem a mesma câmera.
        renpy.show(("bg", fundo if renpy.has_image("bg " + fundo) else "compasso_escritorio_noite_ocupado"))

    def corp_chega(x, z):
        """Vem andando da porta. Sem movimento ou sem transições, já aparece no lugar."""
        if not persistent.vida_movimento or not _preferences.transitions:
            return corp_pos(x, z)
        return corp_anda(x, corp_pe(z), z)

init 21 python:
    # O som é o do plano aberto do mesmo lugar.
    for _corp_novo, _corp_igual in (
        ("torre_reuniao_ilha", "torre_reuniao_dia"), ("sala_servidores_neide", "sala_servidores"),
        ("central_atendimento_baia", "central_atendimento_tarde"), ("central_atendimento_baia_poente", "central_atendimento_tarde"), ("copa_torre_maquina", "copa_torre_tarde"),
        ("refeitorio_torre_mesa", "refeitorio_torre_tarde_ocupado"), ("refeitorio_torre_mesa_meio", "refeitorio_torre_tarde_ocupado"),
        ("sala_arquivo_mesa", "sala_arquivo_tarde"),
        ("compasso_escritorio_janela_manha", "compasso_escritorio_manha"), ("compasso_escritorio_janela_tarde", "compasso_escritorio_tarde"),
        ("compasso_escritorio_janela_poente", "compasso_escritorio_tarde"), ("compasso_escritorio_telas_poente", "compasso_escritorio_tarde"),
        ("compasso_escritorio_janela_noite", "compasso_escritorio_noite"), ("compasso_escritorio_telas_manha", "compasso_escritorio_manha"),
        ("compasso_escritorio_telas_tarde", "compasso_escritorio_tarde"), ("compasso_escritorio_telas_noite", "compasso_escritorio_noite"),
        ("compasso_escritorio_quadro_manha", "compasso_escritorio_manha"), ("compasso_escritorio_quadro_tarde", "compasso_escritorio_tarde"),
        ("compasso_escritorio_festa_bolo", "compasso_escritorio_festa"),
    ):
        RW_AUDIO["bindings"]["bg " + _corp_novo] = RW_AUDIO["bindings"]["bg " + _corp_igual]
    del _corp_novo, _corp_igual

# Mesmos nomes de parâmetro de planos_pessoa: a sombra dos pés depende deles.
transform corp_anda(x, y, z):
    subpixel True
    xanchor 0.5 yanchor 1.0
    xpos corp_porta()[0] ypos corp_pe(corp_porta()[1]) zoom corp_porta()[1]
    easeout 1.5 xpos x ypos y zoom z

# Quem já está em cena anda até outro ponto.
transform corp_vai_andando(x, y, z):
    subpixel True
    xanchor 0.5 yanchor 1.0
    ease 1.4 xpos x ypos y zoom z

# zzoom: com a câmera parada o móvel tem o tamanho de sempre.
transform corp_movel_perto(d):
    subpixel True
    xalign 0.5 yalign 0.5
    zpos d zzoom True

# Termina antes de cam25_sai desligar a perspectiva.
transform corp_movel_volta(d):
    subpixel True
    xalign 0.5 yalign 0.5
    zpos d zzoom True
    ease 0.45 zpos 0.0
    zzoom False

# Quem está sentado: a arte vai até o quadril e o móvel da frente cobre o corte.
transform corp_mesa(x, topo, z):
    subpixel True
    xanchor 0.5 xpos x
    yanchor 0.0 ypos topo
    zoom z

# Arte já desenhada no tamanho e no lugar da tela.
transform corp_tela:
    anchor (0.0, 0.0)
    pos (0, 0)

# Mesmo enquadramento de artefato_tela, com o móvel do plano no lugar: use com zorder 45.
transform corp_artefato:
    fit "contain"
    xysize (1500, 620)
    xalign 0.5
    yanchor 0.0
    ypos 20

# -------------------------------
# QUADRO SOBRE RODAS
# -------------------------------
# O quadro mostra o que a conversa já decidiu: cada item só entra depois da fala que o resolve.
# É desenho do cenário; quem lê o texto da cena não perde nada.
init python:
    # Cantos da parte branca em compasso_escritorio_quadro_*, na tela de 1920x1080.
    CORP_QUADRO_CANTOS = ((248, 268), (882, 337), (882, 614), (248, 636))

    CORP_QUADROS = {
        "colunas": ([_("Funcional"), _("Não funcional"), _("Restrição"), _("Desejo")],
            # (etapa em que entra, coluna, texto)
            [(1, 0, _("Consulta com solução")), (2, 1, _("Até 3 s no pico das 9h")), (3, 2, _("CAB aprova tabela do SGC")),
             (4, 3, _("Tema com mascote")), (4, 3, _("Aviso no WhatsApp"))]),
        "historias": ([_("História"), _("Casos de uso"), _("Critério"), _("Dúvida")],
            [(0, 0, _("Consultar o chamado")), (0, 1, _("Cinco casos")), (0, 2, _("Um critério")), (0, 3, _("Rotina das 72 h?"))]),
        "equipe": ([_("A fazer"), _("Implementação"), _("Revisão"), _("Pronto")],
            [(0, 0, _("Tela de consulta")), (0, 1, _("Camada anticorrupção")), (1, 3, _("Camada anticorrupção")), (1, 3, _("Tela de consulta"))]),
        "testes": ([_("Unidade"), _("Integração"), _("Perfis"), _("Trilha"), _("Carga"), _("Regressão")], []),
    }
    CORP_POSTITS = ("#f2d65c", "#9fd3e6", "#f6a6c1", "#b9e08c")

    def _corp_quadro_material(qid, etapa):
        colunas, itens = CORP_QUADROS[qid]
        tinta = "#22406e"
        partes = [(0, 0), Solid("#00000000", xysize=(1280, 640))]
        if qid == "testes":
            # Os seis blocos do plano, em duas linhas: Ingrid escreve a segunda depois da primeira.
            for i, nome in enumerate(colunas[:3 + 3 * etapa]):
                x, y = 40 + (i % 3) * 410, 50 + (i // 3) * 290
                partes += [(x, y), _qc_contorno(380, 240, tinta, 6), (x + 24, y + 22), Text("%d" % (i + 1), font="DejaVuSans.ttf", size=70, bold=True, color="#c8402f"),
                           (x + 24, y + 130), Text(__(nome), font="DejaVuSans.ttf", size=54, bold=True, color=tinta)]
            return Composite((1280, 640), *partes)
        largura = 1280 // len(colunas)
        altura = [130] * len(colunas)
        for i, nome in enumerate(colunas):
            partes += [(i * largura + 18, 34), Text(__(nome), font="DejaVuSans.ttf", size=36 if len(__(nome)) < 12 else 31, bold=True, color=tinta)]
            if i:
                partes += [(i * largura, 30), Solid(tinta, xysize=(5, 580))]
        for entra, coluna, texto in itens:
            if etapa < entra or (qid == "equipe" and etapa and not entra):
                continue
            nota = Composite((280, 200), (0, 0), letreiro_suporte("nota", 280, 200, CORP_POSTITS[coluna % 4]),
                             (19, 12), letreiro_texto(__(texto), 228, 155, 38, "#37312c"))
            partes += [(coluna * largura + 24, altura[coluna]), nota]
            altura[coluna] += 220
        return Composite((1280, 640), *partes)

    def _corp_quadro_dd(st, at, qid, etapa):
        return localidade_material_projetado(_corp_quadro_material(qid, etapa), CORP_QUADRO_CANTOS, (1920, 1080)), None

image quadro_corp colunas_0 = DynamicDisplayable(_corp_quadro_dd, "colunas", 0)
image quadro_corp colunas_1 = DynamicDisplayable(_corp_quadro_dd, "colunas", 1)
image quadro_corp colunas_2 = DynamicDisplayable(_corp_quadro_dd, "colunas", 2)
image quadro_corp colunas_3 = DynamicDisplayable(_corp_quadro_dd, "colunas", 3)
image quadro_corp colunas_4 = DynamicDisplayable(_corp_quadro_dd, "colunas", 4)
image quadro_corp historias = DynamicDisplayable(_corp_quadro_dd, "historias", 0)
image quadro_corp equipe_0 = DynamicDisplayable(_corp_quadro_dd, "equipe", 0)
image quadro_corp equipe_1 = DynamicDisplayable(_corp_quadro_dd, "equipe", 1)
image quadro_corp testes_0 = DynamicDisplayable(_corp_quadro_dd, "testes", 0)
image quadro_corp testes_1 = DynamicDisplayable(_corp_quadro_dd, "testes", 1)
