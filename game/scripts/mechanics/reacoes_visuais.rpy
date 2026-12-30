# Reações pontuais acompanham decisões já discutidas; não registram resultado.
define vn_reacao_suave = Dissolve(0.18)

# Pontos desenhados evitam depender de emoji ou de fonte colorida.
screen vn_sinal_releitura():
    zorder 10
    frame:
        style "doc_folha"
        pos (1400, 145)
        xysize (84, 48)
        padding (0, 0)
        fixed:
            for ponto in (23, 39, 55):
                add Solid(style.doc_texto.color) xpos ponto ypos 22 xysize (6, 6)

screen vn_folha(titulo, texto, origem):
    zorder 9
    $ maior = texto_maior_ativo()
    frame:
        style "doc_folha"
        xalign 0.5
        ypos VN_FOLHA_TOPO
        xsize VN_FOLHA_LARGURA
        vbox:
            spacing 14
            text _("TRECHO DO DOCUMENTO") style "doc_meta" size 21
            text titulo style "doc_titulo" size (38 if maior else 34) xmaximum 608 substitute False
            text texto style "doc_texto" size (34 if maior else 28) xmaximum 608 substitute False id "vn_folha_corpo"
            text origem style "doc_meta" size 22 xmaximum 608 substitute False

# A pose troca de uma vez (with None): num dissolve, as duas poses da mesma pessoa se misturam.
label vn_reacao_saude:
    show developer_requirements neutral
    show developer_quality thinking
    with None
    show screen vn_folha(_("Carga tabágica"), _("Entrada: cigarros por dia e anos de fumo.\n\nResultado: carga tabágica."), _("Resumo da entrevista · item 1"))
    show screen vn_sinal_releitura
    with vn_reacao_suave
    "{i}[NOME_DEVELOPER_REQUIREMENTS] gira o notebook para você. [NOME_DEVELOPER_QUALITY] acompanha a frase e confirma com a cabeça.{/i}"
    show developer_quality positive
    with None
    "{i}Aqui dá para ver o que entra no cálculo e qual resultado tem que sair. Já dá para montar um teste.{/i}"
    hide screen vn_folha
    hide screen vn_sinal_releitura
    with vn_reacao_suave
    return

label vn_reacao_startup:
    # Lorena continua sentada: as outras poses dela são de pé.
    show st_mentora neutral
    with None
    show screen vn_folha(_("RF05 · exclusão de gasto"), _("Se confirmar: tirar o gasto e recalcular o total.\n\nSe cancelar: manter a lista e o total."), _("Especificação GranaGo 1.0 · revisão"))
    show screen vn_sinal_releitura
    with vn_reacao_suave
    "{i}[NOME_ST_QUALIDADE] acompanha as linhas do documento com o dedo. [NOME_ST_MENTORA] relê a última e confirma com a cabeça.{/i}"
    "{i}Cancelar também é um resultado. O texto precisa dizer o que fica, não só o que some.{/i}"
    hide screen vn_folha
    hide screen vn_sinal_releitura
    with vn_reacao_suave
    return

label vn_reacao_corporativo:
    show co_qualidade serious
    with None
    show screen vn_folha(_("RF-03 · exceção da rotina RN-07"), _("Solução: “Encerrado automaticamente após 72 h sem retorno do solicitante”.\n\nNa trilha, autor: sistema."), _("Resposta de {nome} · anotação para revisão").format(nome=NOME_CO_SUPERVISORA))
    show screen vn_sinal_releitura
    with vn_reacao_suave
    "{i}[NOME_CO_QUALIDADE] volta à mensagem de [NOME_CO_SUPERVISORA], compara com o documento e relaxa os ombros.{/i}"
    show co_qualidade neutral
    with None
    "{i}Agora eu sei de quem é a decisão. Não preciso inventar a regra quando ela chegar ao código.{/i}"
    hide screen vn_folha
    hide screen vn_sinal_releitura
    with vn_reacao_suave
    return

# ---------------------------------------------------------------------------
# Emotes de personagem (E7). Sinal transitório acima da cabeça de quem reage.
# Só apresentação: não registra acerto, amizade, tempo nem posse, e nada disso
# entra em save. Vale apenas para a fala em que foi pedido; some ao avançar,
# em menus/telas modais, rollback, load e sem o personagem em cena.
# ---------------------------------------------------------------------------
default persistent.vn_emotes = True

init 1 python:
    import collections as _vn_colecoes
    import vn_sinais as _vn_sinais
    import json as _vn_json
    import re as _vn_re

    def _vn_dados(caminho):
        return _vn_json.loads(renpy.file(caminho).read().decode("utf-8"))

    VN_EMOTES_CONF = _vn_dados("data/emotes.json")
    VN_EMOTES = VN_EMOTES_CONF["emotes"]
    _vn_cabecas = _vn_dados("data/emotes_cabecas.json")
    VN_EMOTES_CABECAS = _vn_cabecas["tags"]
    VN_EMOTES_FAVOR_PESSOA = _vn_cabecas.get("arquivos_favor_pessoa", {})
    def _vn_favor_pessoa_em_cena():
        """(nome, expressão) da arte exibida como favor_pessoa, ou None.

        Lido da própria cena (a arte que favor_historia_pessoa mostrou), que
        entra em save e rollback; assim load/rollback que atravessem a troca
        de pessoa não usam uma pessoa anterior. Só apresentação.
        """
        if not renpy.showing("favor_pessoa", layer="master"):
            return None
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", "favor_pessoa")
        for _i in range(16):
            arquivo = getattr(d, "filename", None)
            if isinstance(arquivo, str):
                achado = _vn_re.match(r"images/characters/([^/]+)/([^/.]+)\.png$", arquivo.replace("\\", "/"))
                return (achado.group(1), achado.group(2)) if achado else None
            d = getattr(d, "child", None)
            if d is None:
                return None
        return None

    def _vn_emote_alvo(personagem):
        """Tag em cena que representa `personagem` (id canônico), ou None."""
        if renpy.showing(personagem, layer="master"):
            return personagem
        atual = _vn_favor_pessoa_em_cena()
        if atual and personagem == "favor_" + atual[0]:
            return "favor_pessoa"
        return None
    VN_EMOTES_CENAS = _vn_dados("data/emotes_cenas.json")["momentos"]
    VN_FOLHA_TOPO, VN_FOLHA_LARGURA = 175, 660
    VN_EMOTE_ARTE = "images/evolucao/jogabilidade/emotes/{}.png"
    VN_EMOTE_LEITURA = {
        "exclamacao": _("Surpresa"), "interrogacao": _("Pergunta em aberto"),
        "reticencias": _("Faz uma pausa"), "pensamento": _("Pensando"),
        "lampada": _("Ideia"), "rabisco": _("Confusão"),
        "gota": _("Sem graça"), "tensao": _("Fica sob tensão"), "coracao": _("Carinho"),
        "coracao_partido": _("Fica de coração partido"), "brilho": _("Se encanta"),
        "forca": _("Mostra confiança"), "maos_juntas": _("Junta as mãos"),
        "sono": _("Está com sono"), "irritado": _("Mostra irritação"),
        "bufando": _("Solta um bufo"), "suspiro": _("Suspira"),
        "nota": _("Cantarola"), "chuvinha": _("Desanima"),
        "foguinho": _("Mostra determinação"), "confete": _("Comemora"),
    }
    # Fora do store revertível: não vai para save nem volta com rollback.
    _vn_emote_itens = _vn_colecoes.deque()
    _vn_emote_cache = {}
    VN_EMOTE_LOG = _vn_colecoes.deque(maxlen=200)

    def _vn_emote_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0 and not renpy.is_skipping()

    def vn_emote_cabeca(tag):
        """Caixa (x0, y0, x1, y1) da cabeça visível de `tag`, ou None."""
        if not renpy.showing(tag, layer="master"):
            return None
        limites = renpy.get_image_bounds(tag, layer="master")
        if not limites:
            return None
        x, y, largura, altura = limites
        atual = _vn_favor_pessoa_em_cena() if tag == "favor_pessoa" else None
        if atual:
            nome, expressao = atual
            medida = VN_EMOTES_FAVOR_PESSOA.get(nome + "/" + expressao) or VN_EMOTES_FAVOR_PESSOA.get(nome + "/neutral")
        else:
            dados = VN_EMOTES_CABECAS.get(tag, {})
            atributos = " ".join(renpy.get_attributes(tag, layer="master") or ())
            medida = dados.get("poses", {}).get(atributos) or dados.get("default")
        cx, topo, cabeca = medida or (.5, .03, .22)
        meia = cabeca * largura / 2
        centro = x + cx * largura
        return (centro - meia, y + topo * altura, centro + meia, y + topo * altura + 2 * meia)

    def _vn_emote_obstaculos():
        """Caixas da interface que o emote não pode cobrir."""
        caixas = [tuple(o["box"]) for o in VN_EMOTES_CONF.get("obstaculos", ()) if renpy.get_screen(o["screen"])]
        if renpy.get_screen("vn_folha"):
            # A folha é centralizada e cresce com o texto.
            inicio = (config.screen_width - VN_FOLHA_LARGURA) // 2
            caixas.append((inicio, VN_FOLHA_TOPO, inicio + VN_FOLHA_LARGURA, config.screen_height))
        # Coluna de avisos da HUD (cartões à esquerda, abaixo da faixa superior).
        if renpy.get_screen("hud_avisos") and not renpy.get_screen("im_mapa"):
            try:
                quantos = len(hud_visiveis())
                topo = hud_avisos_topo()
            except Exception:
                quantos = 0
            if quantos:
                coluna = VN_EMOTES_CONF.get("hud_avisos", {"largura": 576, "altura_cartao": 108})
                caixas.append((0, topo, coluna["largura"], topo + quantos * coluna["altura_cartao"]))
        return caixas

    def _vn_emote_cameras():
        # Enquanto o sinal repousa, a câmera ainda pode estar se movendo.
        # Reservar a parte visível tanto agora quanto no destino do foco.
        cena = renpy.game.context().scene_lists
        estado = getattr(cena.camera_transform.get("master"), "state", None)
        distancia = config.perspective[1]
        if estado and estado.perspective:
            yield estado.xoffset, estado.yoffset, distancia / (distancia + estado.zpos)
        elif estado and estado.zoom != 1:
            k = 1.0 / estado.zoom
            yield -estado.xoffset*k, -.15*config.screen_height*(1-k), estado.zoom
        for transformacao in cena.camera_list.get("master", (None, []))[1]:
            atl = getattr(transformacao, "atl", None)
            if atl is cam25_move.atl:
                p = transformacao.context.context
                yield p["x"], p["y"], distancia / (distancia + p["z"])
            elif atl is cam_aproxima.atl:
                p = transformacao.context.context
                corte = 1 - 1.0 / p["z"]
                yield (p["x"]-.5)*config.screen_width*corte, -.15*config.screen_height*corte, p["z"]

    def vn_emote_lugar(tag, tipo, lado=None):
        # Em reações simultâneas, a ordem dos pedidos desempata o espaço
        # entre duas pessoas, mesmo se a tela as desenhar em outra ordem.
        ocupados = []
        for item in _vn_emote_itens:
            if item["tag"] == tag:
                break
            if item["fala"] == renpy.get_filename_line():
                anterior = _vn_emote_posicionar(item["tag"], item["tipo"], None, ocupados)
                if anterior:
                    ocupados.append(anterior.caixa)
        return _vn_emote_posicionar(tag, tipo, lado, ocupados)

    def _vn_emote_posicionar(tag, tipo, lado, ocupados):
        caixa = vn_emote_cabeca(tag)
        if caixa is None:
            return None
        largura, altura = config.screen_width, config.screen_height
        meio = (caixa[0] + caixa[2]) / 2
        if lado is None:
            lado = 1 if meio < largura/2 else -1
            if tipo == "tensao":
                olhar = next((i.get("olhar") for i in _vn_emote_itens if i["tag"] == tag), None)
                lado = {"direita": -1, "esquerda": 1}.get(olhar, -lado)
        maior = texto_maior_ativo()
        margem = VN_EMOTES_CONF["margem_lateral"]
        limites = (margem, margem, largura-margem, altura-altura_caixa_fala(maior))
        interface = _vn_emote_obstaculos()
        interface.append((largura - 200, 0, largura, VN_EMOTES_CONF["margem_topo"]))
        limites, obstaculos = _vn_sinais.enquadrar(limites, interface, (largura/2, altura/2), _vn_emote_cameras())
        obstaculos.extend(ocupados)
        for outro in renpy.get_showing_tags("master"):
            if outro == tag or (outro not in VN_EMOTES_CABECAS and outro != "favor_pessoa"):
                continue
            vizinha = vn_emote_cabeca(outro)
            if vizinha:
                obstaculos.append(vizinha)
        return _vn_sinais.lugar(tipo, VN_EMOTES[tipo], caixa, lado, maior, obstaculos, limites)

    def vn_emote_ancora(tag):
        """Centro da base visível, inclusive para os inspetores de cena."""
        tipo = next((i["tipo"] for i in _vn_emote_itens if i["tag"] == tag), None)
        if tipo:
            p = vn_emote_lugar(tag, tipo)
            if p:
                return p.x, p.caixa[3]
        return None

    def _vn_emote_partes(tipo):
        if tipo not in _vn_emote_cache:
            ficha = VN_EMOTES[tipo]
            a, b, c, d = ficha["visivel"]
            imagem = VN_EMOTE_ARTE.format(tipo)
            if tipo == "tensao":
                borda = AlphaMask(Solid("#fff6e8", xysize=(512, 512)), imagem)
                imagem = Composite((512, 512), (-6, 0), borda, (6, 0), borda,
                                   (0, -6), borda, (0, 6), borda, (0, 0), imagem)
            partes = {-1: Crop((a, b, c-a, d-b), imagem)}
            if tipo == "coracao_partido":
                partes[-2] = _vn_emote_partes("coracao")[-1]
            # As peças da mesma arte estão empilhadas com 2 px de respiro.
            linha = 2
            for i, (_, _, w, h) in enumerate(ficha.get("partes", ())):
                partes[i] = Crop((2, linha, w, h), "gui/emotes/%s.png" % tipo)
                linha += h+4
            _vn_emote_cache[tipo] = partes
        return _vn_emote_cache[tipo]

    def _vn_emote_pintar(tela, tipo, ficha, p, tempo):
        width, height = tela.get_size()
        partes = _vn_emote_partes(tipo)
        for i,x,y,sx,sy,giro,alfa in _vn_sinais.quadro(tipo, ficha, p, tempo):
            imagem = Transform(partes[i], xzoom=sx, yzoom=sy, rotate=giro,
                               rotate_pad=False, alpha=alfa, subpixel=True)
            r = renpy.render(imagem, width, height, tempo or 0, tempo or 0)
            w, h = r.get_size()
            tela.blit(r, (round(x-w/2), round(y-h/2)))

    class _VnSinal(renpy.Displayable):
        def __init__(self, tag, tipo, animado):
            super(_VnSinal, self).__init__()
            self.tag, self.tipo, self.animado = tag, tipo, animado

        def visit(self):
            return list(_vn_emote_partes(self.tipo).values())

        def render(self, width, height, st, at):
            tela = renpy.Render(width, height)
            ficha = VN_EMOTES[self.tipo]
            fim = ficha["duracao"]
            if st >= fim:
                return tela
            animar = self.animado and _vn_emote_movimento()
            p = vn_emote_lugar(self.tag, self.tipo)
            if p:
                _vn_emote_pintar(tela, self.tipo, ficha, p, st if animar else None)
            # Durante o repouso, só acordar para a saída. A câmera transforma a
            # camada inteira, sem precisar reposicionar o desenho quadro a quadro.
            if animar and (st < 1.2 or st >= fim-.22):
                renpy.redraw(self, 1/48.)
            elif not p and st < .2:
                renpy.redraw(self, .04)
            else:
                renpy.redraw(self, max(.001, fim-st-(.22 if animar else 0)))
            return tela

    def vn_emote_ativos():
        if not persistent.vn_emotes or renpy.in_rollback():
            return []
        if any(renpy.get_screen(nome) for nome in VN_EMOTES_CONF["modais"]):
            return []
        # CG em tela cheia (camada "cg") cobre os sprites: sem sinal solto.
        if "cg" in config.layers and renpy.get_showing_tags("cg"):
            return []
        agora = renpy.get_filename_line()
        return [item for item in _vn_emote_itens
                if item["fala"] == agora and renpy.showing(item["tag"], layer="master")]

    def vn_emote_item(item):
        # Mesmo displayable enquanto o item vive: a entrada não recomeça a
        # cada redesenho da tela.
        if "desenho" not in item:
            item["animado"] = _vn_emote_movimento()
            item["desenho"] = _VnSinal(item["tag"], item["tipo"], item["animado"])
        return item["desenho"]

    def vn_emote_mostrar(personagem, tipo):
        """Pede um emote de `tipo` para o personagem visível `personagem`.

        Vale para a próxima fala (ou a atual, se chamado no início dela).
        Devolve False sem efeito quando desativado, em rollback, com tipo
        desconhecido ou sem o personagem em cena: nunca há sinal solto.
        Não registra acerto, amizade, tempo ou posse.
        """
        if tipo not in VN_EMOTES:
            VN_EMOTE_LOG.append(("emote_desconhecido", personagem, tipo))
            return False
        if not persistent.vn_emotes or renpy.in_rollback():
            return False
        alvo = _vn_emote_alvo(personagem)
        if alvo is None:
            VN_EMOTE_LOG.append(("emote_sem_alvo", personagem, tipo))
            return False
        for item in list(_vn_emote_itens):
            if item["tag"] == alvo:
                _vn_emote_itens.remove(item)
        _vn_emote_itens.append({"tag": alvo, "pessoa": personagem, "tipo": tipo, "fala": None})
        # A animação conta o tempo desde que a tela foi mostrada; reabrir a
        # tela a cada pedido faz o sinal nascer agora, e não já "terminado"
        # quando a cena tem outro emote alguns segundos antes.
        if renpy.get_screen("vn_emotes"):
            renpy.hide_screen("vn_emotes")
        renpy.show_screen("vn_emotes")
        VN_EMOTE_LOG.append(("emote", personagem, tipo))
        return True

    def vn_emote_limpar():
        """Remove a apresentação transitória; não altera a partida."""
        _vn_emote_itens.clear()

    def _vn_emote_fala(event, interact=True, what=None, **kwargs):
        if event != "begin" or not interact:
            return
        agora = renpy.get_filename_line()
        for item in list(_vn_emote_itens):
            if item["fala"] is None:
                item["fala"] = agora
            elif item["fala"] != agora:
                _vn_emote_itens.remove(item)
        # Momentos editoriais por cena/fala (data/emotes_cenas.json); nunca
        # pela pontuação do texto.
        texto = _vn_re.sub(r"\{[^}]*\}", "", what or "").strip()
        arquivo = agora[0].replace("\\", "/")
        # Em tl/ o texto e o arquivo mudam. O ID da tradução aponta para a
        # fala original cuja linha o aplicador conferiu.
        original = renpy.get_translation_info() if "/tl/" in arquivo else None
        origem = ("%s:%s" % (original.filename.replace("\\", "/"), original.linenumber)) if original else None
        for momento in VN_EMOTES_CENAS:
            if (origem == momento["source"] or
                    (arquivo.endswith(momento["source"].rsplit(":", 1)[0]) and texto == renpy.substitute(momento["text"]))):
                if vn_emote_mostrar(momento["character"], momento["emote"]):
                    _vn_emote_itens[-1]["fala"] = agora
                    _vn_emote_itens[-1]["ler"] = momento.get("ler", False)
                    _vn_emote_itens[-1]["olhar"] = momento.get("olhar")

    def _vn_emote_interacao():
        # Pedido que não chegou a uma fala (menu, transição, tela) expira.
        for item in list(_vn_emote_itens):
            if item["fala"] is None:
                _vn_emote_itens.remove(item)

    def _vn_emote_apos_carregar():
        _vn_emote_itens.clear()

    config.all_character_callbacks.append(_vn_emote_fala)
    config.interact_callbacks.append(_vn_emote_interacao)
    config.after_load_callbacks.append(_vn_emote_apos_carregar)

screen vn_emotes():
    # Na camada dos sprites: a câmera (cam_foco, camera=True) e as coordenadas
    # de get_image_bounds valem igualmente para o personagem e o sinal.
    layer "master"
    zorder 4
    for item in vn_emote_ativos():
        add vn_emote_item(item)
        # A fala já identifica a pessoa. Só ler nuances ausentes do diálogo.
        if item.get("ler"):
            null alt __(VN_EMOTE_LEITURA[item["tipo"]])

init 1 python:
    # O celular anterior à 2A ainda pede os dois nomes antigos.
    VN_EMOTE_RETRATO = {"alegria": "exclamacao", "riso": "gota"}

    def vn_emote_icone(tipo, tamanho=48):
        """Emote como ícone estático (ex.: ao lado do retrato ou balão no celular).

        Não há cabeça no celular: quem usa decide o contexto. Respeita a
        preferência de emotes; tipo desconhecido ou desligado devolve Null().
        """
        tipo = VN_EMOTE_RETRATO.get(tipo, tipo)
        if not persistent.vn_emotes or tipo not in VN_EMOTES:
            return Null()
        caminho = VN_EMOTE_ARTE.format(tipo)
        return Transform(caminho, xysize=(tamanho, tamanho))

# Fragmento para a tela de Preferências (o dono de screens.rpy decide onde usar).
screen vn_emote_preferencia():
    textbutton (_("Emotes dos personagens: sim") if persistent.vn_emotes else _("Emotes dos personagens: não")):
        id "pref_vn_emotes"
        action ToggleField(persistent, "vn_emotes")
