# Imagens da partida. A câmera não escreve no disco nem usa a galeria do aparelho.
default fotos_minhas = AlbumFotos()
default foto_restricao = None
default foto_codigo = None
default foto_detalhe = None

init python:
    FOTO_LIMITE = 12
    FOTO_FILTROS = (
        ("normal", _("Sem filtro"), IdentityMatrix()),
        ("pb", _("Preto e branco"), SaturationMatrix(0)),
        ("antiga", _("Foto antiga"), SepiaMatrix()),
        ("cor", _("Mais cor"), SaturationMatrix(1.6)),
        ("tarde", _("Fim de tarde"), TintMatrix("#ffca92") * BrightnessMatrix(0.08)),
        ("noite", _("Noite fria"), TintMatrix("#95b1ed") * BrightnessMatrix(-0.08)),
    )
    FOTO_PESSOAS = ("joice", "npc_roommate", "st_mobile", "developer_coding", "co_dev")
    FOTO_MOTIVOS = {
        "ficha": _("Câmera desligada. Tem ficha de paciente aqui."),
        "restrita": _("Câmera desligada. Área restrita."),
        "pedido": _("Alguém pediu para não aparecer."),
        "privada": _("Câmera desligada. É uma conversa particular."),
    }
    FOTO_CODIGOS = {
        "pingo": ("pingo.example/coleira", _("Página não encontrada.")),
        "fixo": ("pingo.example/placa", _("Pingo · Tenho medo de guarda-chuva. Ligue para o número na frente da placa.")),
        "rede": ("matricula-urgente.example/aluno", _("O cartaz leva a uma cópia da página de matrícula. Não digite sua senha.")),
    }

    class AlbumFotos(NoRollback):
        # Voltar à fala anterior não desfaz uma foto. Cada partida recebe outro álbum.
        def __init__(self):
            self.fotos = ()
            self.avisos = frozenset()
            self.papel = None

        def guardar(self, foto, trocar=None):
            if trocar is None:
                if len(self.fotos) >= FOTO_LIMITE:
                    return False
            else:
                self.apagar(trocar)
            self.fotos += (foto,)
            return True

        def apagar(self, indice):
            self.fotos = self.fotos[:indice] + self.fotos[indice + 1:]
            if self.papel == indice:
                self.papel = None
                if store.rw_papel_parede == "foto_camera":
                    rw_app_papel(None, ())
            elif self.papel is not None and self.papel > indice:
                self.papel -= 1

        def alterar(self, indice, **dados):
            self.fotos = (self.fotos[:indice] + (dict(self.fotos[indice], **dados),)
                          + self.fotos[indice + 1:])

    def foto_fundo():
        atributos = renpy.get_attributes("bg") or ()
        return atributos[0] if atributos else (store.cenario_local_ativo or "")

    def foto_bloqueio():
        fundo = foto_fundo()
        if store.foto_restricao:
            return store.foto_restricao
        if (fundo.startswith(("escritorio_medica", "saude_consultorio", "saude_recepcao", "saude_atendimento"))
                or renpy.get_screen("sa_cadastro_demonstracao")):
            return "ficha"
        if (fundo.startswith(("sala_servidores", "central_atendimento", "farol_central"))
                or store.cg_ativa == "c1" or renpy.showing("tela_sgc")):
            return "restrita"
        if (store.cg_ativa or "").startswith("beijo_"):
            return "privada"

    def foto_disponivel():
        return (not main_menu and not renpy.get_ongoing_transition()
                and not any(renpy.get_screen(t) for t in
                    ("choice", "input", "im_transicao", "im_deslocamento", "rede_tela"))
                and (renpy.get_screen("say") or renpy.get_screen("app_fotos")) is not None)

    def foto_abrir():
        if foto_disponivel():
            # Ler os bloqueios antes de limpar a camada de telas.
            visiveis = store.quick_menu, store.show_clock, store.inventory_enabled
            try:
                store.quick_menu = store.show_clock = store.inventory_enabled = False
                renpy.invoke_in_new_context(abrir_camera, foto_bloqueio())
            finally:
                store.quick_menu, store.show_clock, store.inventory_enabled = visiveis

    def foto_lugar():
        fundo = foto_fundo()
        for trecho, nome in (
            ("orla", _("Orla")), ("cozinha", _("Cozinha")), ("quarto", _("Quarto")),
            ("copa_casarao", _("Copa do casarão")), ("copa_torre", _("Copa da torre")),
            ("cafe", _("Café")), ("refeitorio", _("Refeitório")), ("campus", _("Campus")),
            ("praca", _("Praça")), ("sala_aula", _("Sala de aula")), ("escritorio", _("Escritório")),
            ("casarao", _("Casarão")), ("torre", _("Torre")), ("instituto", _("Instituto")),
            ("laboratorio", _("Laboratório")), ("republica", _("República")),
        ):
            if trecho in fundo:
                return __(nome)
        return __("Rio de Janeiro")

    def foto_sugestoes(foto):
        lugar = foto["lugar"]
        if lugar == __("Orla"):
            return (_("O morro torto"), _("Um banco na sombra"), _("De frente pra água"))
        if lugar == __("Cozinha"):
            return (_("Café em casa"), _("De quem é a louça?"), _("Na cozinha da república"))
        if lugar == __("Copa do casarão"):
            return (_("Uma pausa na copa"), _("Hora do café"), _("No casarão"))
        return (lugar, __("Uma pausa · %s") % lugar, __("Pra lembrar de hoje · %s") % lugar)

    def foto_quadro(zoom, vertical, x, y):
        # O visor e a cópia guardada usam exatamente o mesmo recorte.
        w, h = (270, 480) if vertical else (960, 540)
        w, h = round(w / zoom), round(h / zoom)
        return (round(x * (960 - w)), round(y * (540 - h)), w, h)

    def foto_rostos():
        if store.cg_ativa:
            return {}
        rostos = {}
        camera = renpy.game.context().scene_lists.camera_transform.get("master")
        for tag in FOTO_PESSOAS:
            bounds = renpy.get_image_bounds(tag)
            if not bounds:
                continue
            x, y, w, h = bounds
            x, y = x + w * .5, y + h * .18
            if camera and camera.state.perspective:
                c = camera.state
                z = config.perspective[1] / (config.perspective[1] + c.zpos)
                x = 960 + (x - 960 - c.xoffset) * z
                y = 540 + (y - 540 - c.yoffset) * z
            if 0 <= x < 1920 and 0 <= y < 1080:
                rostos[tag] = (x / 2, y / 2)
        return rostos

    def foto_capturar():
        # Como a tecla H. Uma interação limpa antes da leitura do último quadro.
        ui.pausebehavior(0.03)
        ui.interact(suppress_overlay=True, suppress_window=True)
        return renpy.screenshot_to_bytes((960, 540))

    def foto_revelar(imagem, quadro, vertical, filtro, rostos):
        import io
        import renpy.pygame as pg
        from renpy.display.module import save_png
        superficie = pg.image.load(io.BytesIO(imagem), "visor.png")
        tamanho = (270, 480) if vertical else (480, 270)
        recorte = pg.transform.smoothscale(superficie.subsurface(quadro), tamanho)
        with io.BytesIO() as fluxo:
            save_png(recorte, fluxo, 6)
            dados = fluxo.getvalue()
        x, y, w, h = quadro
        dentro = tuple(tag for tag, (a, b) in rostos.items() if x <= a < x+w and y <= b < y+h)
        return dict(img=dados, semana=agenda_semana_visivel(), data=cel_dia_texto(),
                    hora="%02d:%02d" % (game_hour, game_minute),
                    lugar=foto_lugar(), tags=tuple(rostos), rosto=dentro, filtro=filtro, vertical=vertical,
                    legenda="", mostrada_a=(), detalhe=store.foto_detalhe)

    def foto_matriz(filtro):
        return next(m for chave, nome, m in FOTO_FILTROS if chave == filtro)

    def foto_imagem(foto, largura, altura):
        return Transform(im.Data(foto["img"], "foto.png"), xysize=(largura, altura),
                         fit="contain", matrixcolor=foto_matriz(foto["filtro"]))

    def foto_usar_papel(indice):
        fotos_minhas.papel = indice
        rw_app_papel("foto_camera", ("foto_camera",))

    def foto_papel():
        i = fotos_minhas.papel
        if i is not None and rw_papel_parede == "foto_camera":
            foto = fotos_minhas.fotos[i]
            return Transform(im.Data(foto["img"], "foto.png"), matrixcolor=foto_matriz(foto["filtro"]))

    def foto_descricao(foto):
        pessoas = [__(AMIGOS_DATA[tag]["name"]) for tag in foto["rosto"]]
        return " · ".join([foto["lugar"], foto["data"], foto["hora"]] + pessoas)

    def foto_destinos(foto):
        return [tag for tag in foto["tags"] if tag not in foto["mostrada_a"]
                and renpy.showing(tag) and not store.cg_ativa and not foto_bloqueio()]

    def foto_mostrar(indice, tag):
        foto = fotos_minhas.fotos[indice]
        if tag in foto_destinos(foto):
            fotos_minhas.alterar(indice, mostrada_a=foto["mostrada_a"] + (tag,))
            renpy.call_in_new_context("foto_retorno", foto, tag)
