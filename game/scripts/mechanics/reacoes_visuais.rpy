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
# em menus/telas modais, skip, rollback, load e sem o personagem em cena.
# ---------------------------------------------------------------------------
default persistent.vn_emotes = True

transform vn_emote_entrada(duracao):
    # Entrada suave a partir da base (perto da cabeça) e saída sem espera.
    alpha 0.0 zoom 0.85
    easein 0.18 alpha 1.0 zoom 1.0
    pause duracao
    linear 0.25 alpha 0.0

transform vn_emote_estatico(duracao):
    alpha 1.0
    pause duracao + 0.43
    alpha 0.0

init 1 python:
    import collections as _vn_colecoes
    import functools as _vn_functools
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
    }
    # Fora do store revertível: não vai para save nem volta com rollback.
    _vn_emote_itens = _vn_colecoes.deque()
    _vn_emote_cache = {}
    VN_EMOTE_LOG = _vn_colecoes.deque(maxlen=200)

    def _vn_emote_movimento():
        return bool(persistent.vida_movimento) and _preferences.transitions != 0

    def vn_emote_tamanho():
        return 130 if texto_maior_ativo() else VN_EMOTES_CONF["tamanho"]

    def vn_emote_desenho(tipo, animado=None):
        """Arte da frente de arte quando existir; senão glifo de reserva."""
        if animado is None:
            animado = _vn_emote_movimento()
        tamanho = vn_emote_tamanho()
        caminho = VN_EMOTE_ARTE.format(tipo)
        if renpy.loadable(caminho):
            if tipo == "tensao":
                # Mais 1–2 px de marfim em torno dos traços sobre vigas claras.
                borda = AlphaMask(Solid("#fff6e8", xysize=(512, 512)), caminho)
                caminho = Composite((512, 512), (-6, 0), borda, (6, 0), borda,
                                    (0, -6), borda, (0, 6), borda, (0, 0), caminho)
            corpo = Transform(caminho, xysize=(tamanho, tamanho), anchor=(0.5, 488 / 512.0))
        else:
            corpo = Text(VN_EMOTES[tipo]["glifo"], size=int(tamanho * .62), bold=True,
                         color="#fff6e8", outlines=[(5, "#2b211c", 0, 0)], anchor=(0.5, 1.0), alt="")
        duracao = VN_EMOTES_CONF["duracao"]
        return At(corpo, vn_emote_entrada(duracao) if animado else vn_emote_estatico(duracao))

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

    def vn_emote_ancora(tag):
        """Ponto (x, y) da base do emote para a cabeça visível de `tag`.

        Usa os limites atuais do sprite (posição, zoom, transformações) e a
        proporção medida no alpha da pose. Fica acima e ao lado da cabeça; o
        lado preferido é o do centro da tela, mas cede para o lado livre quando
        a cabeça vizinha ficaria sob o sinal (quem reagiu não pode ser confundido).
        Sem espaço sob a HUD, o sinal vai para o lado da cabeça.
        """
        caixa = vn_emote_cabeca(tag)
        if caixa is None:
            return None
        x0, topo, x1, _ = caixa
        cabeca_x = (x0 + x1) / 2
        meia = (x1 - x0) / 2
        tamanho = vn_emote_tamanho()
        margem = VN_EMOTES_CONF["margem_lateral"]
        # Só sprites de pessoas com cabeça medida; a própria tela dos emotes
        # também vive em master e não pode ser medida aqui (recursão).
        vizinhas = [c for outro in renpy.get_showing_tags("master")
                    if outro != tag and outro != "vn_emotes" and outro in VN_EMOTES_CABECAS
                    for c in [vn_emote_cabeca(outro)] if c]
        interface = _vn_emote_obstaculos()
        folha = renpy.get_screen("vn_folha")
        acima = not folha and topo - 8 - tamanho >= VN_EMOTES_CONF["margem_topo"]
        preferido = 1 if cabeca_x < config.screen_width / 2 else -1

        # A faixa superior só precisa ficar livre junto ao relógio. No centro,
        # reservá-la inteira empurraria o sinal de uma pose alta até os olhos.
        interface.append((config.screen_width - 200, 0, config.screen_width, VN_EMOTES_CONF["margem_topo"]))
        lados = (preferido, -preferido, 0) if folha else (preferido, -preferido)
        for lado in lados:
            if lado == 0:
                # Num enquadramento central, as duas laterais ficam sob a folha.
                px, base = cabeca_x, min(topo, VN_FOLHA_TOPO) - 8
                if base - tamanho < margem:
                    continue
            elif acima:
                px, base = cabeca_x + lado * tamanho * .35, topo - 8
            else:
                px = cabeca_x + lado * (meia + tamanho / 2 + 2)
                base = max(margem + tamanho, topo + tamanho * .55)
            px = round(min(max(px, margem + tamanho / 2), config.screen_width - margem - tamanho / 2))
            base = int(base)
            # A âncora fica 24 px acima da borda inferior na arte de 512.
            fundo = base + tamanho * 24 / 512.0
            if folha and lado > 0:
                # Na mesa de Tainá, o lado livre ainda pode bater na plaquinha.
                for a, b, c, d in interface:
                    if a > cabeca_x and px + tamanho / 2 > a and fundo > b and fundo - tamanho < d:
                        px = max(px, int(c + tamanho / 2))
                if px + tamanho / 2 > config.screen_width - margem:
                    continue
            if fundo > config.screen_height - margem:
                continue
            if not any(px + tamanho / 2 > a and px - tamanho / 2 < c and
                       fundo > b and fundo - tamanho < d
                       for a, b, c, d in [caixa] + vizinhas + interface):
                return px, base
        return None

    def _vn_emote_posicionar(trans, st, at, tag=None):
        # Depois da saída o sinal já está invisível: para de pedir redesenho.
        if st > VN_EMOTES_CONF["duracao"] + .9:
            trans.alpha = 0.0
            return None
        ponto = vn_emote_ancora(tag)
        if ponto is None:
            trans.alpha = 0.0
        else:
            trans.alpha = 1.0
            trans.pos = ponto
        return 0

    def vn_emote_ativos():
        if not persistent.vn_emotes or renpy.is_skipping() or renpy.in_rollback():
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
            item["desenho"] = Transform(vn_emote_desenho(item["tipo"], item["animado"]),
                                        function=_vn_functools.partial(_vn_emote_posicionar, tag=item["tag"]))
        return item["desenho"]

    def vn_emote_mostrar(personagem, tipo):
        """Pede um emote de `tipo` para o personagem visível `personagem`.

        Vale para a próxima fala (ou a atual, se chamado no início dela).
        Devolve False sem efeito quando desativado, em skip/rollback, com tipo
        desconhecido ou sem o personagem em cena: nunca há sinal solto.
        Não registra acerto, amizade, tempo ou posse.
        """
        if tipo not in VN_EMOTES:
            VN_EMOTE_LOG.append(("emote_desconhecido", personagem, tipo))
            return False
        if not persistent.vn_emotes or renpy.is_skipping() or renpy.in_rollback():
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
    def vn_emote_icone(tipo, tamanho=48):
        """Emote como ícone estático (ex.: ao lado do retrato ou balão no celular).

        Não há cabeça no celular: quem usa decide o contexto. Respeita a
        preferência de emotes; tipo desconhecido ou desligado devolve Null().
        """
        if not persistent.vn_emotes or tipo not in VN_EMOTES:
            return Null()
        caminho = VN_EMOTE_ARTE.format(tipo)
        if not renpy.loadable(caminho):
            return Text(VN_EMOTES[tipo]["glifo"], size=int(tamanho * .7), bold=True,
                        color="#fff6e8", outlines=[(3, "#2b211c", 0, 0)], alt="")
        return Transform(caminho, xysize=(tamanho, tamanho))

# Fragmento para a tela de Preferências (o dono de screens.rpy decide onde usar).
screen vn_emote_preferencia():
    textbutton (_("Emotes dos personagens: sim") if persistent.vn_emotes else _("Emotes dos personagens: não")):
        id "pref_vn_emotes"
        action ToggleField(persistent, "vn_emotes")
