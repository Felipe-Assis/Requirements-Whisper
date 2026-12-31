# A foto vive no save da partida. A câmera não usa a galeria do aparelho.
default fotos_minhas = AlbumFotos()
default foto_restricao = None
default foto_codigo = None
default foto_detalhe = None
# A foto do favor "Uma foto só minha", quando foi você quem enquadrou.
default foto_joice_tirada = None

init python:
    FOTO_LIMITE = 24
    FOTO_LIMITE_PNG = 6
    FOTO_FILTROS = (
        ("normal", _("Sem filtro"), IdentityMatrix()),
        ("pb", _("Preto e branco"), SaturationMatrix(0)),
        ("antiga", _("Foto antiga"), SepiaMatrix()),
        ("cor", _("Mais cor"), SaturationMatrix(1.6)),
        ("tarde", _("Fim de tarde"), TintMatrix("#ffca92") * BrightnessMatrix(0.08)),
        ("noite", _("Noite fria"), TintMatrix("#95b1ed") * BrightnessMatrix(-0.08)),
    )
    # Quem aparece na foto e tem fala em story/fotos_retorno.rpy.
    FOTO_PESSOAS = (
        "joice", "npc_roommate",
        "developer_ai", "developer_requirements", "developer_coding", "developer_management",
        "developer_quality", "developer_project", "developer_security", "developer_test",
        "st_mentora", "st_techlead", "st_mobile", "st_qualidade", "st_ceo", "st_estudante",
        "co_mentora", "co_legado", "co_dev", "co_qualidade",
    )
    # Meio da calça listrada, na imagem inteira. As outras poses de Rafa são de moletom ou não mostram a calça.
    FOTO_PIJAMA = {"neutral": (.5, .62), "base_thinking": (.5, .62), "base_positive": (.5, .62),
                   "celular": (.5, .62), "mesa": (.72, .56)}
    # Pontos da mureta nos dois fundos claros da orla, fora do banco.
    FOTO_MURO = tuple((x, 640) for x in (130, 620, 800, 1000, 1200, 1350, 1480))
    # Centro do rosto medido na imagem inteira, inclusive a margem transparente.
    FOTO_POSES = {
        ("st_mobile", "sentado"): (.52, .12),
        ("developer_coding", "mesa"): (.52, .20),
        ("co_dev", "mesa"): (.43, .21),
        ("npc_roommate", "mesa"): (.61, .13),
        ("npc_roommate", "jantar"): (.45, .12),
        ("joice", "mesa"): (.51, .15),
        ("joice", "banco"): (.35, .16),
        ("joice", "sofa"): (.42, .28),
        ("joice", "escrivaninha"): (.35, .22),
        ("joice", "tapete"): (.48, .28),
        ("joice", "desenha"): (.42, .28),
    }
    FOTO_MOTIVOS = {
        "ligacao": _("Agora não. Tem alguém falando com você."),
        "ficha": _("Câmera desligada. Tem ficha de paciente aqui."),
        "restrita": _("Câmera desligada. Área restrita."),
        "pedido": _("Alguém pediu para não aparecer."),
        "privada": _("Câmera desligada. É uma conversa particular."),
    }
    FOTO_CODIGOS = {
        "pingo": ("pingo.example/coleira", _("Página não encontrada.")),
        "fixo": ("pingo.example/placa", _("Pingo · Tenho medo de guarda-chuva. Ligue para o número na frente da placa.")),
        "rede": ("portal.universiidade", _("O cartaz leva a uma cópia da página de matrícula. Não digite sua senha.")),
    }

    class AlbumFotos(NoRollback):
        # Voltar à fala anterior não desfaz uma foto. Cada partida recebe outro álbum.
        def __init__(self):
            self.fotos = ()
            self.avisos = frozenset()
            self.papel = None

        def aceita_formato(self, foto, trocar=None):
            if not foto["img"].startswith(b"\x89PNG"):
                return True
            return sum(f["img"].startswith(b"\x89PNG") for i, f in enumerate(self.fotos)
                       if i != trocar) < FOTO_LIMITE_PNG

        def guardar(self, foto, trocar=None):
            if not self.aceita_formato(foto, trocar):
                return False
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
                    renpy.retain_after_load()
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
        if (store.rw_audio_story == "encontro_ligacao" or renpy.get_screen("chamada_recebida_aviso")
                or store.cg_ativa == "c4" or renpy.showing("co_solicitante campo")
                or renpy.showing("co_solicitante campo_serio")):
            return "ligacao"
        if fundo.startswith(("escritorio_medica", "saude_consultorio", "saude_recepcao", "saude_atendimento")):
            return "ficha"
        if (fundo.startswith(("sala_servidores", "central_atendimento", "farol_central"))
                or store.cg_ativa == "c1" or renpy.showing("tela_sgc")):
            return "restrita"
        if (store.cg_ativa or "").startswith("beijo_"):
            return "privada"

    def foto_disponivel(pelo_app=False):
        # Só o botão do próprio Fotos pode abrir a câmera dentro desse modal.
        # Uma caixa de fala vazia pode continuar aberta atrás do tempo livre.
        return (store.item_celular and not main_menu and not renpy.get_ongoing_transition()
                and renpy.get_screen("app_fotos" if pelo_app else "say") is not None
                and not any(renpy.get_screen(t) for t in ("choice", "input"))
                and not sala_modal_por_cima(ignorar=("app_fotos",) if pelo_app else ()))

    def foto_sem_interface(chamada, *args):
        # Os contextos da câmera já entram sem telas. Não recriar os overlays
        # neles nem desligar a barra, relógio ou inventário no save da partida.
        telas = config.overlay_screens
        try:
            config.overlay_screens = []
            return chamada(*args)
        finally:
            config.overlay_screens = telas

    def foto_abrir(pelo_app=False):
        if foto_disponivel(pelo_app):
            foto_sem_interface(renpy.invoke_in_new_context, abrir_camera, foto_bloqueio())

    def foto_lugar():
        fundo = foto_fundo()
        for trecho, nome in (
            ("orla", _("Orla")), ("cozinha", _("Cozinha")), ("quarto", _("Quarto")),
            ("copa_casarao", _("Copa do casarão")), ("copa_torre", _("Copa da torre")),
            ("cafe", _("Café")), ("refeitorio", _("Refeitório")), ("campus", _("Campus")),
            ("praca", _("Praça")), ("sala_aula", _("Sala de aula")), ("escritorio", _("Escritório")),
            ("casarao", _("Casarão")), ("torre", _("Torre")), ("instituto", _("Instituto")),
            ("laboratorio", _("Laboratório")), ("republica", _("República")), ("ladeira", _("Rua da Ladeira")),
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
        w, h = (396, 704) if vertical else (1280, 720)
        w, h = round(w / zoom), round(h / zoom)
        return (round(x * (1280 - w)), round(y * (720 - h)), w, h)

    def foto_presente(tag):
        # O retrato de quem manda mensagem usa o mesmo nome de imagem, mas a pessoa não está ali.
        return renpy.showing(tag) and retrato_remoto not in (renpy.get_at_list(tag, layer="master") or [])

    def foto_ponto(x, y):
        camera = renpy.game.context().scene_lists.camera_transform.get("master")
        if camera and camera.state.perspective:
            c = camera.state
            z = config.perspective[1] / (config.perspective[1] + c.zpos)
            x = 960 + (x - 960 - c.xoffset) * z
            y = 540 + (y - 540 - c.yoffset) * z
        return x, y

    def foto_rostos():
        if store.cg_ativa:
            return {}
        rostos = {}
        for tag in FOTO_PESSOAS:
            bounds = foto_presente(tag) and renpy.get_image_bounds(tag)
            if not bounds:
                continue
            x, y, w, h = bounds
            atributos = renpy.get_attributes(tag) or ("",)
            pose = atributos[0].split("_")[0]
            fx, fy = FOTO_POSES.get((tag, pose)) or luz_rosto(sombra_pose(tag)[0])[:2]
            (x, y), (x2, y2) = foto_ponto(x, y), foto_ponto(x+w, y+h)
            w, h = x2 - x, y2 - y
            if x < 1920 and x+w > 0 and y < 1080 and y+h > 0:
                rostos[tag] = ((x+w*fx)/1.5, (y+h*fy)/1.5, x/1.5, y/1.5, (x+w)/1.5, (y+h)/1.5)
        return rostos

    def foto_detalhe_no_quadro(quadro, rostos):
        """O que a imagem mostra e a fala pode citar: o pijama de Rafa ou a mureta atrás do vestido de Joice."""
        x, y, w, h = quadro
        def dentro(px, py):
            px, py = foto_ponto(px, py)
            return x <= px/1.5 < x+w and y <= py/1.5 < y+h
        if "npc_roommate" in rostos:
            calca = FOTO_PIJAMA.get((renpy.get_attributes("npc_roommate") or ("",))[0])
            if calca:
                a, b, l, h2 = renpy.get_image_bounds("npc_roommate")
                if dentro(a + l*calca[0], b + h2*calca[1]):
                    return "pijama"
        if "joice" in rostos and foto_fundo() in ("favor_orla_manha", "favor_orla_tarde"):
            if (renpy.get_attributes("joice") or ("",))[0].startswith(("passeio", "banco")):
                a, _, l, _ = renpy.get_image_bounds("joice")
                if any(dentro(*p) and not a <= p[0] <= a+l for p in FOTO_MURO):
                    return "muro"

    def foto_capturar():
        # Como a tecla H. Uma interação limpa antes da leitura do último quadro.
        ui.pausebehavior(0.03)
        ui.interact(suppress_overlay=True, suppress_window=True)
        return renpy.screenshot_to_bytes((1280, 720))

    def foto_remover_temporario(caminho):
        import os
        try:
            os.remove(caminho)
        except OSError:
            # O antivírus pode segurar o arquivo depois da leitura.
            pass

    def foto_limpar_temporarios():
        import os, re
        try:
            nomes = os.listdir(config.savedir)
        except OSError:
            return
        for nome in nomes:
            if re.fullmatch(r"rw_camera_[a-z0-9_]{8}\.jpg", nome):
                foto_remover_temporario(os.path.join(config.savedir, nome))

    def foto_jpeg(recorte):
        import renpy.pygame as pg
        import os, tempfile
        # pygame_sdl2 grava JPEG por caminho, mas não aceita BytesIO.
        fd, caminho = tempfile.mkstemp(prefix="rw_camera_", suffix=".jpg", dir=config.savedir)
        try:
            os.close(fd)
            pg.image.save(recorte, caminho)
            with open(caminho, "rb") as fluxo:
                dados = fluxo.read()
            if dados.startswith(b"\xff\xd8") and dados.endswith(b"\xff\xd9"):
                return dados
        finally:
            foto_remover_temporario(caminho)

    def foto_revelar(imagem, quadro, vertical, filtro, rostos):
        import io
        import renpy.pygame as pg
        from renpy.display.module import save_png
        superficie = pg.image.load(io.BytesIO(imagem), "visor.png").subsurface(quadro)
        tamanho = (360, 640) if vertical else (640, 360)
        recorte = pg.transform.smoothscale(superficie, tamanho)
        try:
            dados = foto_jpeg(recorte)
        except Exception:
            # Tanto o sistema de arquivos quanto o codificador podem falhar.
            dados = None
        if not dados:
            tamanho = (270, 480) if vertical else (480, 270)
            with io.BytesIO() as fluxo:
                save_png(pg.transform.smoothscale(superficie, tamanho), fluxo, 6)
                dados = fluxo.getvalue()
        x, y, w, h = quadro
        dentro = tuple(tag for tag, (a, b, *_) in rostos.items() if x <= a < x+w and y <= b < y+h)
        # A caixa inclui a margem transparente. Na dúvida, evitar dizer que alguém sumiu.
        corpo = tuple(tag for tag, (_, _, esq, topo, dir, base) in rostos.items()
                      if esq < x+w and dir > x and topo < y+h and base > y)
        detalhe = store.foto_detalhe
        if detalhe == "bolo" and (foto_fundo() != "copa_casarao_mesa" or quadro != (0, 0, 1280, 720)
                                  or renpy.game.context().scene_lists.camera_transform.get("master")):
            detalhe = None
        detalhe = detalhe or foto_detalhe_no_quadro(quadro, rostos)
        return dict(img=dados, semana=agenda_semana_visivel(), data=cel_dia_texto(),
                    hora="%02d:%02d" % (game_hour, game_minute),
                    lugar=foto_lugar(), tags=tuple(rostos), rosto=dentro, filtro=filtro, vertical=vertical,
                    legenda="", mostrada_a=(), enviada_a=(), corpo=corpo, detalhe=detalhe)

    def foto_matriz(filtro):
        return next(m for chave, nome, m in FOTO_FILTROS if chave == filtro)

    def foto_dados(foto):
        return im.Data(foto["img"], "foto.png" if foto["img"].startswith(b"\x89PNG") else "foto.jpg")

    def foto_imagem(foto, largura, altura):
        return Transform(foto_dados(foto), xysize=(largura, altura),
                         fit="contain", matrixcolor=foto_matriz(foto["filtro"]))

    def foto_usar_papel(indice):
        fotos_minhas.papel = indice
        rw_app_papel("foto_camera", ("foto_camera",))
        renpy.retain_after_load()

    def foto_papel():
        i = fotos_minhas.papel
        if i is not None and rw_papel_parede == "foto_camera":
            foto = fotos_minhas.fotos[i]
            return Transform(foto_dados(foto), matrixcolor=foto_matriz(foto["filtro"]))

    def foto_descricao(foto):
        pessoas = [__(AMIGOS_DATA[tag]["name"]) for tag in foto["rosto"]]
        return " · ".join([foto["lugar"], foto["data"], foto["hora"]] + pessoas)

    def foto_destinos(foto):
        # so_com: a foto que Joice deixou guardar com a condição de não circular.
        if store.cg_ativa or foto_bloqueio():
            return []
        return [tag for tag in FOTO_PESSOAS if tag not in foto["mostrada_a"]
                and foto.get("so_com", tag) == tag and foto_presente(tag)]

    def foto_conhecido(foto, pessoa):
        """Nome de alguém que está na foto e que essa pessoa conhece."""
        casa, equipe = ("joice", "npc_roommate"), route_team() + ["st_ceo"]
        grupo = casa if pessoa in casa else equipe if pessoa in equipe else ()
        return next((AMIGOS_DATA[t]["name"] for t in foto["rosto"] if t != pessoa and t in grupo), None)

    def foto_mostrar(indice, tag):
        foto = fotos_minhas.fotos[indice]
        # Só conta como mostrada depois da resposta. Quem volta antes, ou carrega no meio, pode mostrar de novo.
        if tag in foto_destinos(foto) and foto_sem_interface(renpy.call_in_new_context, "foto_retorno", indice, tag):
            fotos_minhas.alterar(indice, mostrada_a=foto["mostrada_a"] + (tag,))

    def foto_enviar(indice, pessoa):
        foto = fotos_minhas.fotos[indice]
        # Quem volta às fotos antes da resposta pode mostrar de novo: a mesma foto não chega duas vezes.
        if any(m["id"].startswith("foto_enviada:") and m["autor"] == "user" and m["foto"]["img"] == foto["img"] for m in conversa_mensagens(pessoa)):
            return
        if pessoa not in foto.get("enviada_a", ()):
            fotos_minhas.alterar(indice, enviada_a=foto.get("enviada_a", ()) + (pessoa,))
        entrega = "foto_enviada:%d" % sum(m["id"].startswith("foto_enviada:") for m in conversa_mensagens(pessoa))
        conversa_entregar(pessoa, entrega, "user", foto["legenda"] or foto_descricao(foto), foto=foto)
        if pessoa in FOTO_CHEGOU:
            conversa_entregar(pessoa, entrega + ":chegou", pessoa, __(FOTO_CHEGOU[pessoa]), lida=True)

    def foto_joice_copia(guardar):
        """A foto que você tirou de Joice entra no álbum ou sai dele. None: álbum cheio e nenhuma saiu."""
        foto = store.foto_joice_tirada
        indice = next((i for i, f in enumerate(fotos_minhas.fotos) if f.get("so_com")), None)
        if indice is not None and not (guardar and foto and fotos_minhas.fotos[indice]["img"] == foto["img"]):
            fotos_minhas.apagar(indice)
            indice = None
        if guardar and foto and indice is None:
            troca = None
            if len(fotos_minhas.fotos) == FOTO_LIMITE:
                troca = foto_sem_interface(renpy.invoke_in_new_context, foto_tela, "foto_album", True)
                if troca is True:
                    return None
            if not fotos_minhas.guardar(dict(foto, so_com="joice"), troca):
                return None
        return guardar
