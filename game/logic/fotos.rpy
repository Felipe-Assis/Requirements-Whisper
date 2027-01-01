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
    # O que a pose mostra e em que ponto da imagem inteira: a fala só cita se esse ponto coube no quadro.
    # As outras poses do colega de casa são de moletom ou não mostram a calça listrada.
    FOTO_GESTOS = {
        ("npc_roommate", "neutral"): ("pijama", .5, .62),
        ("npc_roommate", "base_thinking"): ("pijama", .5, .62),
        ("npc_roommate", "base_positive"): ("pijama", .5, .62),
        ("npc_roommate", "celular"): ("pijama", .5, .62),
        ("npc_roommate", "mesa"): ("pijama", .72, .56),
        ("st_mobile", "neutral"): ("aceno", .34, .16),
        ("joice", "passeio_positive"): ("riso", .49, .17),
        ("joice", "campus_laugh"): ("riso", .49, .17),
        ("joice", "mesa_laugh"): ("riso", .48, .17),
    }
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
        "retrato": _("Agora só vale a foto que vocês combinaram."),
    }
    FOTO_CODIGOS = {
        "pingo": ("pingo.example/coleira", _("Página não encontrada.")),
        "fixo": ("pingo.example/placa", _("Pingo · Tenho medo de guarda-chuva. Ligue para o número na frente da placa.")),
        "rede": ("portal.universiidade", _("O cartaz leva a uma cópia da página de matrícula. Não digite sua senha.")),
    }

    class FotoResposta(NoRollback):
        # Vai no "set" dos menus: escolher a resposta encerra a conversa sobre a foto.
        # Antes disso, voltar ou carregar deixa mostrar de novo.
        def __init__(self, indice, pessoa):
            self.indice, self.pessoa = indice, pessoa

        def __contains__(self, opcao):
            return False

        def add(self, opcao):
            foto = fotos_minhas.fotos[self.indice]
            if self.pessoa not in foto["mostrada_a"]:
                fotos_minhas.alterar(self.indice, mostrada_a=foto["mostrada_a"] + (self.pessoa,))
            renpy.show_screen("foto_na_mao", foto, voltar=False)

    class AlbumFotos(NoRollback):
        # Voltar à fala anterior não desfaz uma foto. Cada partida recebe outro álbum.
        def __init__(self):
            self.fotos = ()
            self.avisos = frozenset()
            self.papel = None
            # A foto que saiu para caber a cópia de Joice: volta se a história voltar para antes da escolha.
            self.saiu = None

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
                if foto.get("so_com"):
                    self.saiu = (trocar, self.fotos[trocar], self.papel == trocar)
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
        return nome_fundo_em_cena() or store.cenario_local_ativo or ""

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
            foto_sem_interface(renpy.invoke_in_new_context, abrir_camera, foto_bloqueio(), pelo_app)

    def foto_lugar():
        fundo = foto_fundo()
        for trecho, nome in (
            ("orla", _("Orla")), ("cozinha", _("Cozinha")), ("quarto", _("Quarto")),
            ("copa_casarao", _("Copa do casarão")), ("copa_torre", _("Copa da torre")),
            ("cafe", _("Café")), ("refeitorio", _("Refeitório")), ("campus", _("Campus")),
            ("praca", _("Praça")), ("sala_aula", _("Sala de aula")), ("escritorio", _("Escritório")),
            ("casarao", _("Casarão")), ("torre", _("Torre")), ("instituto", _("Instituto")),
            ("laboratorio", _("Laboratório")), ("republica", _("República")), ("ladeira", _("Rua da Ladeira")),
            ("aterro", _("Aterro do Flamengo")),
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

    def foto_detalhes_no_quadro(quadro, rostos):
        """O que a imagem mostra e a fala pode citar: o gesto da pose ou a mureta atrás do vestido de Joice."""
        x, y, w, h = quadro
        def dentro(px, py):
            px, py = foto_ponto(px, py)
            return x <= px/1.5 < x+w and y <= py/1.5 < y+h
        detalhes = []
        for tag in rostos:
            pose = (renpy.get_attributes(tag) or ("",))[0]
            a, b, l, h2 = renpy.get_image_bounds(tag)
            if (tag, pose) in FOTO_GESTOS:
                nome, px, py = FOTO_GESTOS[tag, pose]
                if dentro(a + l*px, b + h2*py):
                    detalhes.append(nome)
            if (tag == "joice" and pose.startswith(("passeio", "banco")) and foto_fundo() in ("favor_orla_manha", "favor_orla_tarde", "favor_orla_poente")
                    and any(dentro(*p) and not a <= p[0] <= a+l for p in FOTO_MURO)):
                detalhes.append("muro")
        return tuple(detalhes)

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
        detalhe = foto_detalhes_no_quadro(quadro, rostos)
        if store.foto_detalhe and (store.foto_detalhe != "bolo" or foto_fundo() == "copa_casarao_mesa" and quadro == (0, 0, 1280, 720)
                                   and not renpy.game.context().scene_lists.camera_transform.get("master")):
            detalhe += (store.foto_detalhe,)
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

    def foto_nome(tag):
        # Quem joga escolhe como chamar o colega de casa; AMIGOS_DATA guarda o nome do começo.
        return __(store.NOME_NPC_ROOMMATE if tag == "npc_roommate" else AMIGOS_DATA[tag]["name"])

    def foto_descricao(foto):
        pessoas = [foto_nome(tag) for tag in foto["rosto"]]
        return " · ".join([foto["lugar"], foto["data"], foto["hora"]] + pessoas)

    def foto_apresentada(pessoa):
        # O colega de casa já mora com quem joga. Com os outros, só depois de saber o nome.
        return pessoa == "npc_roommate" or chat_pessoa_conhecida(pessoa)

    def foto_ja_mostrada(foto, pessoa):
        """Voltar a fala desfaz a mensagem no Papo, mas não o álbum. Se a foto enviada saiu de lá, dá para mostrar de novo."""
        return pessoa in foto["mostrada_a"] and (pessoa not in foto["enviada_a"] or any(
            m["foto"] and m["autor"] == "user" and m["foto"]["img"] == foto["img"] for m in conversa_mensagens(pessoa)))

    def foto_destinos(foto):
        # so_com: a foto que Joice deixou guardar com a condição de não circular.
        if store.cg_ativa or foto_bloqueio():
            return []
        return [tag for tag in FOTO_PESSOAS if not foto_ja_mostrada(foto, tag)
                and foto.get("so_com", tag) == tag and foto_presente(tag) and foto_apresentada(tag)]

    def foto_casa_se_conhece():
        """Joice e o colega de casa só se encontram na cozinha: na planilha da sopa ou no cartaz com ele à mesa."""
        return sopa_com_joice("retorno") or any(c in store.cg_vistas for c in ("j11_rafa", "j11_rafa_lia"))

    def foto_conhecido(foto, pessoa):
        """Nome de alguém que está na foto e que essa pessoa já conhece."""
        casa, equipe = ("joice", "npc_roommate"), route_team() + ["st_ceo"]
        grupo = casa if pessoa in casa and foto_casa_se_conhece() else equipe if pessoa in equipe else ()
        return next((foto_nome(t) for t in foto["rosto"] if t != pessoa and t in grupo), None)

    def foto_mostrar(indice, tag):
        if tag in foto_destinos(fotos_minhas.fotos[indice]):
            foto_sem_interface(renpy.call_in_new_context, "foto_retorno", indice, tag)

    def foto_mesma(a, b):
        """A mesma foto, do jeito que chega ao Papo. Outra legenda ou outro filtro já é outra."""
        return all(a.get(c) == b.get(c) for c in ("img", "legenda", "filtro", "data", "hora"))

    def foto_enviar(indice, pessoa):
        """Manda a foto pelo Papo. False: ela não pode ir para essa pessoa, ou já foi."""
        foto = fotos_minhas.fotos[indice]
        if foto.get("so_com", pessoa) != pessoa:
            return False
        if any(m["id"].startswith("foto_enviada:") and m["autor"] == "user" and foto_mesma(m["foto"], foto) for m in conversa_mensagens(pessoa)):
            return False
        if pessoa not in foto.get("enviada_a", ()):
            fotos_minhas.alterar(indice, enviada_a=foto.get("enviada_a", ()) + (pessoa,))
        entrega = "foto_enviada:%d" % sum(m["id"].startswith("foto_enviada:") for m in conversa_mensagens(pessoa))
        conversa_entregar(pessoa, entrega, "user", foto["legenda"] or foto_descricao(foto), foto=foto)
        if pessoa in FOTO_CHEGOU:
            conversa_entregar(pessoa, entrega + ":chegou", pessoa, __(FOTO_CHEGOU[pessoa]), lida=True)
        return True

    def foto_joice_guardar():
        """A foto que você tirou de Joice entra no álbum. None: álbum cheio, e você não quis tirar nenhuma."""
        foto = store.foto_joice_tirada
        if foto:
            # Carregar logo depois de guardar repete esta linha, e o álbum já tem a cópia.
            if any(f.get("so_com") == "joice" for f in fotos_minhas.fotos):
                return True
            troca = None
            if len(fotos_minhas.fotos) == FOTO_LIMITE:
                troca = foto_sem_interface(renpy.invoke_in_new_context, foto_tela, "foto_album", True)
                if troca is True:
                    return None
            if not fotos_minhas.guardar(dict(foto, so_com="joice"), troca):
                return None
        return True

    def foto_joice_conferir():
        """Voltar a fala não desfaz o álbum. Se a história voltou para antes de você guardar a cópia de Joice,
        ela sai, e a foto que tinha dado lugar a ela volta."""
        album = fotos_minhas
        if favor_historia_valor("foto_joice", "copia"):
            return
        indice = next((i for i, f in enumerate(album.fotos) if f.get("so_com") == "joice"), None)
        if indice is not None:
            album.apagar(indice)
        if album.saiu:
            (i, foto, papel), album.saiu = album.saiu, None
            # Quem apagou a cópia e pôs outra foto no lugar já escolheu o que fica.
            if len(album.fotos) >= FOTO_LIMITE:
                return
            i = min(i, len(album.fotos))
            album.fotos = album.fotos[:i] + (foto,) + album.fotos[i:]
            if papel:
                album.papel = i
            elif album.papel is not None and album.papel >= i:
                album.papel += 1

    config.start_interact_callbacks.append(foto_joice_conferir)
