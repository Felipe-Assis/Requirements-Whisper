# HUD superior e avisos temporários.
#
# A faixa do topo mostra só estado permanente: mochila, local atual (no tempo
# livre), mensagens novas, energia e relógio. Cada peça é um "chip" com posição
# fixa; inventory_button (PNG da mochila) fica em inventory_screen.rpy e as
# outras telas antigas (relogio_caixa, energia_caixa, mundo_notebook_status) fazem `use` destes chips, então mapa e interior
# (telas modais que desenham a HUD por conta própria) ficam iguais ao resto.
#
# Itens, amizade e conquistas aparecem numa camada à parte (screen hud_avisos),
# por alguns segundos, sem botões e fora da área do diálogo. Os avisos só nascem
# de eventos reais: ouvintes em INVENTARIO_EVENTOS, AMIZADE_EVENTOS e
# FAVORES_EVENTOS, e a comparação do que já foi obtido a cada interação. Exibir
# um aviso não concede nada. A fila não vai para o save nem volta no rollback.
# Design: docs/design/hud-conquistas.md

define HUD_TOPO = 10
define HUD_ALTURA = 80
define HUD_MOCHILA_CENTRO = (56, 50)
# Cartões visíveis por vez. A fila de pendentes não tem teto: os eventos de uma partida são finitos e um aviso
# guardado (por exemplo, sob uma tela modal) nunca é descartado em silêncio.
define HUD_VISIVEIS = 3
# No mapa os balões e o painel do lugar ocupam a arte inteira; o único espaço que o
# mapa reserva é o rodapé (os balões param acima de IM_RODAPE). O aviso usa o canto
# direito do rodapé, um por vez.
define HUD_MAPA_SLOT = (1904, 936, 456)
define HUD_COLUNA_W = 440
# Escala das durações dos avisos (1.0 no jogo; os testes usam valores maiores para capturar o voo).
define HUD_TEMPO = 1.0

# Cores dos símbolos dos favores (mesma paleta dos SVGs em gui/favores/).
define HUD_FAVOR_CORES = {
    "copa_aterro": "#9A5038",
    "mostra": "#2e6b73", "prova": "#3a5a8c", "concurso_joice": "#c8624d", "feira": "#244d53",
    "jantar": "#713c45", "cineclube": "#34345e", "varal_chuva": "#a8743c", "campus_avesso": "#8a5a2b",
    "foto_joice": "#4f7fa0", "convite_joice": "#c2527c", "portfolio": "#64418a", "catalogo": "#954a32", "academia": "#356747",
    "voluntariado": "#2857a2", "animais": "#713f67", "versoes_joice": "#3f6f62", "pagina_joice": "#b5486a",
    "conta_sopa": "#8a4b1f", "camisas": "#6d2438", "plaquinha": "#1f6670", "robo": "#23356b",
}

# Marca e cor do projeto de cada rota.
define HUD_ROTA_MARCA = {
    "saude": ("images/brands/byebyefumo_icon.png", "#2f7f76"),
    "startup": ("images/brands/granago_icon.png", "#b9772a"),
    "corporativo": ("images/brands/compasso_icon.png", "#3a64a4"),
}

define HUD_COR_TEMPO_LIVRE = "#5d6f3a"
define HUD_COR_MARCO = "#6b5a86"
define HUD_COR_ENTRADA = "#8dd6c1"
define HUD_COR_EMPRESTIMO = "#e8c26a"
define HUD_COR_SAIDA = "#e3a6a0"
define HUD_COR_AMIZADE = "#62cf86"
define HUD_COR_TEXTO = "#b9d4e0"
define HUD_COR_ENERGIA = "#f0c35a"
define HUD_COR_CONTATO = HUD_COR_TEXTO   # mesmo accent azul-acinzentado das mensagens
define HUD_TIPO_COR = {"entrada": HUD_COR_ENTRADA, "emprestimo": HUD_COR_EMPRESTIMO, "saida": HUD_COR_SAIDA, "amizade": HUD_COR_AMIZADE, "texto": HUD_COR_TEXTO, "energia": HUD_COR_ENERGIA, "contato": HUD_COR_CONTATO, "retorno": HUD_COR_EMPRESTIMO}
# Sinal escrito junto da cor: entrada ↓, saída ↑, amizade ♥.
define HUD_TIPO_SINAL = {"entrada": "↓", "emprestimo": "↓", "saida": "↑", "amizade": "♥", "texto": "•", "energia": "⚡", "contato": "☎", "retorno": "↓"}

# None até a primeira consulta: um save antigo marca o que já tinha sem aviso.
default hud_conquistas_vistas = None

init 10 python:
    import math

    class _HudFila(NoRollback):
        """Avisos em exibição. NoRollback e criada no init: não vai para o save."""
        def __init__(self):
            self.itens = []
            self.seq = 0
            # Resumo da mochila (hover/foco) aberto: a coluna de avisos desce abaixo dele.
            self.dica_mochila = False

    hud_fila = _HudFila()

    def hud_movimento():
        return persistent.vida_movimento and _preferences.transitions != 0

    def hud_tam(n):
        return n + (4 if texto_maior_ativo() else 0)

    def hud_curto(texto, limite=34):
        texto = __(texto)
        return texto if len(texto) <= limite else texto[:limite - 1].rstrip() + "…"

    def hud_num(v):
        return "{:g}".format(round(v, 2))

    # ---------------- faixa ----------------

    def hud_local_dados():
        """Local do tempo livre, se houver um. Fora do tempo livre a cena não informa o lugar."""
        # Mapa e interior têm cabeçalho próprio com o lugar; o chip serve às cenas do tempo livre.
        if (not store.im_semana_atual or not store.im_local
                or renpy.get_screen("im_mapa") or renpy.get_screen("im_interior")
                or renpy.get_screen("im_resumo")):
            return None
        poi = im_poi(store.im_local)
        if not poi:
            return None
        lugar = MAPA_LUGARES.get(im_lugar_do_poi(store.im_local) or "", {})
        return {"nome": __(poi["nome"]), "lugar": __(lugar["nome"]) if lugar else "",
                "semana": agenda_semana_visivel()}

    def hud_mensagens_novas():
        return sum(m["id"] not in store.notebook_mensagens_lidas for m in notebook_mensagens())

    _hud_larguras = {}

    def _hud_largura_texto(texto, tamanho):
        chave = (texto, tamanho)
        if chave not in _hud_larguras:
            try:
                r = renpy.render(Text(texto, style="hud_texto", size=tamanho), 1920, 200, 0, 0)
                _hud_larguras[chave] = int(r.width)
            except Exception:
                _hud_larguras[chave] = int(len(texto) * tamanho * 0.58)
        return _hud_larguras[chave]

    def hud_energia_largura():
        """Largura do chip de energia: o maior entre o texto e os dez quadrados, mais o padding."""
        quadrados = 10 * 14 + 9 * 4
        return max(_hud_largura_texto(energia_hud_texto(), hud_tam(18)), quadrados) + 28

    def hud_mensagens_x():
        # As mensagens encostam no próximo chip visível à direita.
        if store.energia_mostrar:
            return 1736 - 10 - hud_energia_largura() - 10 - 96
        return 1630

    # ---------------- avisos ----------------

    def hud_fora_da_cena():
        # Menus abertos por ShowMenu e o menu principal têm contexto próprio; ali o aviso
        # padrão do Ren'Py continua.
        return main_menu or store._menu or renpy.context_nesting_level() > 0

    def hud_avisar(dados):
        """Enfileira um aviso. Não altera nada da partida."""
        if renpy.game.after_rollback or renpy.is_skipping() or hud_fora_da_cena():
            return
        hud_fila.seq += 1
        dados = dict(dados)
        dados["id"] = hud_fila.seq
        # O escalonamento de 0,4 s vale só entre os cartões que aparecem juntos; mais atrás na fila ele não
        # cresce (o atraso é fixado ao enfileirar e a fila pode já ter esvaziado quando o aviso entra).
        voos = min(sum(1 for a in hud_fila.itens if a.get("voo")), HUD_VISIVEIS - 1)
        dados["atraso"] = 0.4 * HUD_TEMPO * voos if dados.get("voo") else 0.0
        hud_fila.itens.append(dados)
        if not renpy.get_screen("hud_avisos"):
            renpy.show_screen("hud_avisos")
        renpy.restart_interaction()

    def hud_aviso_remover(aviso_id):
        hud_fila.itens[:] = [a for a in hud_fila.itens if a["id"] != aviso_id]
        if not hud_fila.itens:
            renpy.hide_screen("hud_avisos")
        renpy.restart_interaction()

    def hud_marcar_voado(aviso_id):
        for a in hud_fila.itens:
            if a["id"] == aviso_id:
                a["voado"] = True

    def hud_visiveis():
        """Avisos desenhados agora; os demais esperam a vez, sem perder o tempo deles."""
        return hud_fila.itens[:1 if renpy.get_screen("im_mapa") else HUD_VISIVEIS]

    # Telas que ocupam a interface por conta própria: os avisos esperam (a fila fica intacta, sem perder, duplicar
    # nem consumir tempo) e voltam ao sair.
    HUD_TELAS_QUE_PAUSAM = ("notebook_registros", "inventory_screen", "contacts_screen", "choice",
                            "favor_explorar", "interior_explorar", "interior_observar", "quarto_objetos", "im_resumo",
                            "co_cartao_confirmacao", "lugar_titulo")

    # Modais que abrigam os avisos por projeto (posição própria no mapa e no interior): não os fazem esperar.
    HUD_TELAS_COM_AVISOS = ("im_interior", "im_mapa", "im_deslocamento", "im_transicao",
                            "im_parada", "im_abertura_cartao")

    def hud_avisos_esperam():
        # Qualquer outra tela modal (currículo, portal, convite, guia, documentos...) também os faz esperar;
        # sem isso os avisos (zorder 150) cobririam os campos e o texto delas.
        # Numa CG o rosto de quem fala pode estar bem onde fica a coluna: também esperam.
        # Um artefato na cena (quadro, painel, diagrama) também começa ali, e a pausa dramática para tudo.
        artefato = any(artefato_tela in (renpy.get_at_list(tag, layer="master") or [])
                       for tag in renpy.get_showing_tags("master"))
        return (bool(store.cg_ativa) or artefato or store.rw_pausa or any(renpy.get_screen(nome) for nome in HUD_TELAS_QUE_PAUSAM)
                or sala_modal_por_cima(HUD_TELAS_COM_AVISOS))

    # "Objetos desta sala" (favor_objetos_entrada em favores_interacao.rpy e interior_exploracao_entrada em
    # interiores_exploracao.rpy) usa xpos 180 e ypos 130 (155 no quarto), style nb_botao, texto 25 (30 com texto maior).
    # A coluna de avisos começa abaixo dele enquanto ele estiver na tela.
    _hud_altura_botao = {}

    def _hud_botao_objetos_altura():
        tam = 30 if texto_maior_ativo() else 25
        if tam not in _hud_altura_botao:
            try:
                r = renpy.render(Text(__("Objetos desta sala"), style="nb_botao_text", size=tam), 1000, 200, 0, 0)
                altura = int(r.height)
            except Exception:
                altura = int(tam * 1.25)
            try:
                margem = 2 * int(style.nb_botao.ypadding)
            except Exception:
                margem = 32   # padding (28, 16) de nb_botao
            _hud_altura_botao[tam] = altura + margem
        return _hud_altura_botao[tam]

    def hud_dica_altura():
        # Quadro do resumo da mochila: uma linha de texto e o padding vertical.
        return int(hud_tam(18) * 1.4) + 12

    def hud_dica_mochila(ativa):
        # Chamado pelo hover e pelo foco por teclado da mochila.
        if hud_fila.dica_mochila != ativa:
            hud_fila.dica_mochila = ativa
            renpy.restart_interaction()

    def hud_avisos_topo():
        """y da coluna de avisos na cena: abaixo da HUD e, se o botão de objetos da sala estiver na tela, abaixo dele."""
        topo = HUD_TOPO + HUD_ALTURA + (60 if renpy.get_screen("im_interior") else 14)
        if hud_fila.dica_mochila:
            # O resumo da mochila ocupa a faixa logo abaixo do chip: os avisos esperam abaixo dele.
            topo = max(topo, HUD_TOPO + HUD_ALTURA + 6 + hud_dica_altura() + 6)
        y_botao = None
        if favor_objetos_botao_visivel():
            y_botao = 130
        elif interior_exploracao_overlay_visivel():
            y_botao = 155 if interior_sala_atual() == "quarto" else 130
        if y_botao is None:
            return topo
        return max(topo, y_botao + _hud_botao_objetos_altura() + 8)

    def hud_notificar(mensagem):
        """config.notify: a mensagem entra na mesma fila, para não empilhar sobre os avisos."""
        if renpy.game.after_rollback or renpy.is_skipping() or hud_fora_da_cena():
            renpy.display_notify(mensagem)
            return
        hud_avisar({"tipo": "texto", "nome": mensagem})
        if renpy.get_screen("lugar_titulo"):
            # Quem salvou durante o letreiro vê a confirmação primeiro, assim que ele sai.
            hud_fila.itens.insert(0, hud_fila.itens.pop())

    def hud_avisos_limpar(*_args):
        hud_fila.dica_mochila = False
        del hud_fila.itens[:]
        renpy.hide_screen("hud_avisos")

    def hud_imagem(img, lado):
        """Sprite real do item no tamanho pedido. Tupla = várias peças lado a lado."""
        if not img:
            return None
        if isinstance(img, (tuple, list)):
            parte = int(lado / len(img))
            return HBox(*[Transform(p, xysize=(parte, lado), fit="contain") for p in img])
        return Transform(img, xysize=(lado, lado), fit="contain")

    def hud_ouvinte_inventario(item_name, detalhe=""):
        nome = ITENS_NOME.get(item_name, item_name.replace("_", " ").capitalize())
        img = "item " + item_name if renpy.has_image("item " + item_name) else None
        hud_avisar({"tipo": "entrada", "titulo": _("Na mochila"), "nome": __(nome), "detalhe": detalhe, "img": img,
                    "voo": img is not None})

    def hud_ouvinte_acesso(nome, item=None):
        # A mochila não entra nela mesma: aviso de texto. O kit chega junto do objeto que o completou.
        if nome == "mochila":
            hud_avisar({"tipo": "texto", "titulo": _("Acesso liberado"), "nome": _("Mochila disponível")})
        else:
            hud_ouvinte_inventario(item, __("Kit preparado"))

    def hud_ouvinte_movimento(evento, item, quem):
        # Empréstimo e devolução são movimentos, não aquisição de objeto novo.
        nome = ITENS_NOME.get(item, item)
        pessoa = im_nome(quem) if quem else ""
        img = "item " + item if renpy.has_image("item " + item) else None
        if evento == "emprestada":
            hud_avisar({"tipo": "emprestimo", "titulo": _("Caneta emprestada"), "nome": __(nome),
                        "detalhe": __("Com {pessoa}").format(pessoa=pessoa) if pessoa else "", "img": img, "voo": False})
        elif evento == "devolvida":
            hud_avisar({"tipo": "retorno", "titulo": _("Caneta devolvida"), "nome": __(nome),
                        "detalhe": _("De volta à mochila"), "img": img, "voo": img is not None})

    def hud_ouvinte_amizade(cid, antes, depois):
        delta = depois - antes
        if not delta:
            return
        dados = AMIGOS_DATA.get(cid)
        nome = __(dados["name"]) if dados else cid.replace("_", " ").capitalize()
        # O primeiro 10 do contato vira uma frase a mais no mesmo cartão: sem outro aviso nem som.
        hud_avisar({"tipo": "amizade", "nome": nome, "img": dados.get("portrait") if dados else None,
                    "delta": ("+" if delta > 0 else "−") + amizade_fmt(abs(delta)),
                    "total": amizade_fmt(depois), "laco": amizade_laco_novo(cid)})

    def hud_ouvinte_energia(antes, depois, motivo):
        delta = depois - antes
        hud_avisar({"tipo": "energia", "titulo": _("Energia"),
                    "delta": ("+" if delta > 0 else "−") + str(abs(int(delta))),
                    "antes": antes, "depois": depois, "nome": __(motivo) if motivo else ""})

    def hud_ouvinte_contato(cid):
        dados = AMIGOS_DATA.get(cid)
        nome = __(dados["name"]) if dados else cid.replace("_", " ").capitalize()
        hud_avisar({"tipo": "contato", "titulo": _("Contato adicionado"), "nome": nome,
                    "img": dados.get("portrait") if dados else None})

    def hud_icone_contato(retrato):
        """Retrato do contato com o celular da mochila sobreposto no canto."""
        celular = Transform(Transform("images/evolucao/objetos/celular.png", xysize=(30, 30), fit="contain"), rotate=-12)
        if retrato:
            return Fixed(Transform(retrato, xysize=(60, 60), fit="contain"), At(celular, Transform(pos=(36, 32))), xysize=(70, 66))
        return Fixed(Transform("images/evolucao/objetos/celular.png", xysize=(56, 56), fit="contain"), xysize=(60, 60))

    def hud_ouvinte_favor(evento, favor_id, item_id):
        if evento in ("aceito", "concluido"):
            # Aceite e conclusão entram na mesma fila, com o símbolo e a cor do favor.
            if favor_id in FAVORES:
                f = FAVORES[favor_id]
                if evento == "concluido":
                    autosave_solicitar(__("Favor concluído · {nome}").format(nome=__(f["titulo"])))
                hud_avisar({"tipo": "conquista", "rotulo": _("Favor aceito") if evento == "aceito" else _("Favor concluído"),
                            "titulo": "", "nome": __(f["titulo"]), "icone": f["icone"],
                            "cor": HUD_FAVOR_CORES.get(favor_id, "#44505c")})
            return
        if item_id not in FAVORES_HISTORIAS_ITENS:
            return
        dados = FAVORES_HISTORIAS_ITENS.get(item_id, {})
        nome = __(dados.get("nome", item_id))
        img = favor_item_imagem(item_id)
        registro = store.favores_itens.get(item_id, {}) if store.favores_itens else {}
        if evento == "recebido":
            aviso = {"tipo": "entrada", "titulo": _("Na mochila"), "voo": img is not None}
        elif evento == "emprestado":
            detalhe = __("Devolver até a semana {n}").format(n=registro.get("prazo")) if registro.get("prazo") else ""
            aviso = {"tipo": "emprestimo", "titulo": _("Emprestado"), "detalhe": detalhe, "voo": img is not None}
        elif evento == "devolvido":
            aviso = {"tipo": "saida", "titulo": _("Devolvido"), "voo": False}
        elif evento == "entregue":
            aviso = {"tipo": "saida", "titulo": _("Entregue"), "voo": False}
        elif evento == "saiu":
            aviso = {"tipo": "saida", "titulo": _("Saiu da mochila"), "voo": False}
        else:
            return
        aviso.update({"nome": nome, "img": img,
                      "icone": FAVORES.get(favor_id, {}).get("icone")})
        hud_avisar(aviso)

    # ---------------- conquistas ----------------

    def hud_pessoas_conhecidas():
        ids = set(store.contacts)
        if joice_conhece():
            ids.add("joice")
        return len(ids)

    def marcos_obtidos():
        """Marcos gerais lidos do estado salvo; aparecem só depois de alcançados."""
        if not notebook_projeto_escolhido():
            return []
        marcos = []
        if agenda_semana_visivel() >= 3:
            marcos.append({"id": "marco_semana_3", "title": _("Metade do caminho à vista"),
                           "desc": _("Você chegou à semana 3 do estágio.")})
        pessoas = hud_pessoas_conhecidas()
        for limite in (5, 10):
            if pessoas >= limite:
                marcos.append({"id": "marco_pessoas_%d" % limite,
                               "title": __("{n} pessoas conhecidas").format(n=limite),
                               "desc": __("Contatos que você realmente conheceu nesta partida.")})
        return marcos

    def _hud_cartao_projeto(c):
        rota = current_route()
        icone, cor = HUD_ROTA_MARCA.get(rota, (None, "#44505c"))
        if c["origem"] == _("Tempo livre"):
            icone, cor = c.get("icone") or "images/mapa/icones/cafe.png", HUD_COR_TEMPO_LIVRE
        return {"id": "conq_" + c["id"], "title": c["title"], "desc": c["desc"],
                "icone": icone, "cor": cor, "origem": c["origem"]}

    def conquistas_biblioteca():
        """Seções da tela de conquistas: só o que já foi obtido, sem total nem bloqueadas."""
        secoes = []
        projeto = [_hud_cartao_projeto(c) for c in notebook_conquistas()]
        empresa = __(route_data().get("empresa", "")) if notebook_projeto_escolhido() else ""
        do_projeto = [c for c in projeto if c["origem"] == _("Projeto")]
        do_livre = [c for c in projeto if c["origem"] == _("Tempo livre")]
        cenas = [c for c in projeto if c["origem"] == _("Cenas")]
        if do_projeto:
            secoes.append((_("Projeto") + (" · " + empresa if empresa else ""), do_projeto))
        if do_livre:
            secoes.append((_("Tempo livre"), do_livre))
        if cenas:
            secoes.append((_("Cenas"), cenas))
        favores = []
        if notebook_projeto_escolhido():
            for fid in store.favores_aceitos:
                if fid in FAVORES and favor_estado(fid)["concluido"]:
                    f = FAVORES[fid]
                    favores.append({"id": "favor_" + fid, "title": f["titulo"], "desc": f["resumo"],
                                    "icone": f["icone"], "cor": HUD_FAVOR_CORES.get(fid, "#44505c"),
                                    "origem": _("Favor concluído"), "alt": f.get("alt")})
        if favores:
            secoes.append((_("Favores concluídos"), favores))
        marcos = [dict(m, icone="images/mapa/voce.png", cor=HUD_COR_MARCO, origem=_("Marco"))
                  for m in marcos_obtidos()]
        if marcos:
            secoes.append((_("Marcos da partida"), marcos))
        return secoes

    def _hud_conquistas_atuais():
        cartoes = [_hud_cartao_projeto(c) for c in notebook_conquistas()]
        cartoes += [dict(m, icone="images/mapa/voce.png", cor=HUD_COR_MARCO, origem=_("Marco"))
                    for m in marcos_obtidos()]
        return cartoes

    def hud_conquistas_checar():
        """Interação a interação: avisa o que passou a constar como obtido."""
        # A fila visual é NoRollback. Ao voltar, descarte os avisos da linha
        # abandonada antes de ela poder ser percorrida de novo. Os ganhos no
        # store continuam seguindo o rollback normal, sem limite artificial.
        if renpy.in_rollback() or renpy.game.after_rollback:
            hud_avisos_limpar()
        # Voltar ao menu principal encerra a partida: avisos dela não passam para a próxima.
        if main_menu and hud_fila.itens:
            hud_avisos_limpar()
        # Menus (ShowMenu, call_in_new_context) revertem o store ao sair: marcar ali
        # faria a mesma conquista ser avisada de novo depois.
        if main_menu or store._menu or renpy.context_nesting_level() > 0:
            return
        atuais = _hud_conquistas_atuais()
        if store.hud_conquistas_vistas is None:
            store.hud_conquistas_vistas = set(c["id"] for c in atuais)
            return
        novos = [c for c in atuais if c["id"] not in store.hud_conquistas_vistas]
        if not novos:
            return
        store.hud_conquistas_vistas = store.hud_conquistas_vistas | set(c["id"] for c in novos)
        autosave_solicitar(__("Conquista · {nome}").format(nome=__(novos[0]["title"])))
        na_fila = set(a.get("conquista_id") for a in hud_fila.itens)
        for c in novos:
            if c["id"] in na_fila:
                continue
            hud_avisar({"tipo": "conquista", "conquista_id": c["id"], "titulo": c["origem"], "nome": __(c["title"]),
                        "icone": c["icone"], "cor": c["cor"]})

    # Com este aviso ativo, as rotas não repetem a conquista em texto.
    HUD_CONQUISTA_SPLASH = True

    INVENTARIO_EVENTOS.append(hud_ouvinte_inventario)
    INVENTARIO_ACESSO_EVENTOS.append(hud_ouvinte_acesso)
    INVENTARIO_MOVIMENTOS.append(hud_ouvinte_movimento)
    AMIZADE_EVENTOS.append(hud_ouvinte_amizade)
    ENERGIA_EVENTOS.append(hud_ouvinte_energia)
    CONTATO_EVENTOS.append(hud_ouvinte_contato)
    FAVORES_EVENTOS.append(hud_ouvinte_favor)
    config.notify = hud_notificar
    config.interact_callbacks.append(hud_conquistas_checar)
    config.after_load_callbacks.append(hud_avisos_limpar)


# ---------------- estilos ----------------

style hud_chip is empty:
    background Solid("#0f1a22d9")
    padding (14, 8)
    ysize HUD_ALTURA

style hud_texto is empty:
    font gui.interface_text_font
    color "#f2efe6"
    size 21
    outlines [(1, "#00000066", 0, 0)]

style hud_dica is hud_texto:
    color "#b9c6cd"
    size 17


# ---------------- chips da faixa ----------------

transform hud_mochila_escala:
    # 128 px do PNG original -> 68 px dentro do chip de 80 px.
    zoom 0.53

screen hud_local():
    $ local = hud_local_dados()
    # O letreiro já diz o lugar; a etiqueta volta quando ele sai.
    if local and not renpy.get_screen("lugar_titulo"):
        frame:
            style "hud_chip"
            xpos 106 ypos HUD_TOPO
            xmaximum 600
            hbox:
                spacing 10
                yalign 0.5
                add Transform("images/mapa/voce.png", xysize=(44, 44), fit="contain") yalign 0.5
                vbox:
                    yalign 0.5
                    spacing 2
                    text hud_curto(local["nome"]) style "hud_texto" size hud_tam(21)
                    text (__("Semana {n}").format(n=local["semana"]) + (" · " + hud_curto(local["lugar"], 30) if local["lugar"] else "")):
                        style "hud_dica" size hud_tam(17)

screen hud_mensagens():
    $ novas = hud_mensagens_novas()
    button:
        id "mundo_notebook"
        xpos hud_mensagens_x() ypos HUD_TOPO
        xysize (96, HUD_ALTURA)
        idle_background Solid("#0f1a22d9")
        hover_background Solid("#29505ce6")
        action Show("notebook_registros")
        alt (__("Notebook, {n} mensagens novas").format(n=novas) if novas else __("Notebook, sem mensagens novas"))
        # Conjunto dos sprites reais da mochila: notebook atrás, celular por cima em leve diagonal.
        fixed:
            xysize (78, 66)
            align (0.5, 0.5)
            add Transform(Image("images/evolucao/objetos/notebook.png", optimize_bounds=False), xysize=(60, 60), fit="contain") pos (0, 2)
            add Transform(Transform("images/evolucao/objetos/celular.png", xysize=(40, 40), fit="contain"), rotate=-16) pos (36, 20)
        if novas:
            frame:
                background Solid("#d9534f")
                xalign 1.0 yalign 0.0
                xoffset 6 yoffset -6
                padding (8, 2)
                text ("9+" if novas > 9 else str(novas)) style "hud_texto" size hud_tam(18) bold True

screen hud_energia():
    # Largura do conteúdo (texto ou quadrados), encostada no relógio.
    frame:
        style "hud_chip"
        xanchor 1.0 xpos 1726 ypos HUD_TOPO
        xsize hud_energia_largura()
        vbox:
            yalign 0.5
            xalign 1.0
            spacing 6
            text energia_hud_texto() style "hud_texto" size hud_tam(18) xalign 1.0
            # Cheio ou vazado: a diferença não depende de cor.
            hbox:
                spacing 4
                xalign 1.0
                for i in range(ENERGIA_MAX):
                    if i < energia_semana:
                        add Solid("#ffffff", xysize=(14, 14))
                    else:
                        fixed:
                            xysize (14, 14)
                            add Solid("#ffffff")
                            add Solid("#333b44", xysize=(10, 10)) pos (2, 2)

screen hud_relogio():
    frame:
        style "hud_chip"
        xpos 1736 ypos HUD_TOPO
        xsize 168
        hbox:
            spacing 10
            align (0.5, 0.5)
            add Transform("images/items/clock.png", xysize=(44, 44)) yalign 0.5
            text "[game_hour:02d]:[game_minute:02d]" style "hud_texto" size hud_tam(26) bold True yalign 0.5


# ---------------- avisos temporários ----------------

transform hud_voo(atraso=0.0, t=1.0):
    # Do centro livre, acima do diálogo, até o centro da mochila; encolhe sem distorcer.
    subpixel True
    anchor (0.5, 0.5) pos (960, 380) zoom 0.6 alpha 0.0
    pause atraso
    easeout 0.22 * t zoom 1.0 alpha 1.0
    pause 0.45 * t
    ease 0.65 * t pos HUD_MOCHILA_CENTRO zoom 0.26
    linear 0.12 * t alpha 0.0

transform hud_pulso(atraso=0.0, t=1.0):
    anchor (0.5, 0.5) pos HUD_MOCHILA_CENTRO alpha 0.0
    pause atraso + 1.32 * t
    alpha 1.0
    easeout 0.14 * t zoom 1.16
    easein 0.2 * t zoom 1.0
    linear 0.15 * t alpha 0.0

transform hud_aviso_entrada(atraso=0.0):
    alpha 0.0
    pause atraso
    linear 0.18 alpha 1.0

screen hud_aviso_cartao(a, w=HUD_COLUNA_W):
    $ tipo = a["tipo"]
    $ cor = HUD_TIPO_COR.get(tipo, "#ffffff")
    $ sinal = HUD_TIPO_SINAL.get(tipo, "")
    if tipo == "contato":
        $ img = hud_icone_contato(a.get("img"))
    elif tipo == "energia":
        $ img = None
    else:
        $ img = hud_imagem(a.get("img"), 60) or (Transform(a["icone"], xysize=(56, 56), fit="contain") if a.get("icone") else None)
    frame:
        background Solid("#0f1a22ee")
        # A barra acompanha o cartão quando o texto maior passa de duas linhas.
        foreground Transform(Solid(cor), xsize=6)
        xsize w
        yminimum 84
        padding (0, 0)
        hbox:
            yalign 0.5
            null width 18
            if tipo == "energia":
                # Ícone: os dez quadrados da faixa, cheios até o valor novo (forma, não só cor).
                grid 5 2:
                    yalign 0.5
                    spacing 3
                    for i in range(ENERGIA_MAX):
                        if i < a["depois"]:
                            add Solid("#ffffff", xysize=(10, 10))
                        else:
                            fixed:
                                xysize (10, 10)
                                add Solid("#ffffff")
                                add Solid("#333b44", xysize=(6, 6)) pos (2, 2)
                null width 12
            elif img:
                add img yalign 0.5
                null width 12
            vbox:
                yalign 0.5
                spacing 2
                xsize (w - (110 if (img or tipo == "energia") else 30))
                if tipo == "energia":
                    hbox:
                        spacing 8
                        text (sinal + " " + __(a["titulo"])) style "hud_texto" color cor size hud_tam(18) bold True prefer_emoji False
                        text a["delta"] style "hud_texto" color cor size hud_tam(20) bold True
                    if a["nome"]:
                        text a["nome"] style "hud_texto" size hud_tam(18)
                    text __("{a} → {d} de 10").format(a=a["antes"], d=a["depois"]) style "hud_dica" size hud_tam(16)
                elif tipo == "texto":
                    null height 8
                    text a["nome"] style "hud_texto" size hud_tam(19)
                    null height 8
                elif tipo == "amizade":
                    hbox:
                        spacing 8
                        text sinal style "hud_texto" color cor size hud_tam(26) prefer_emoji False
                        text a["delta"] style "hud_texto" color cor size hud_tam(26) bold True
                        text _("amizade") style "hud_texto" color cor size hud_tam(20) yalign 0.7
                    text hud_curto(a["nome"]) style "hud_texto" size hud_tam(20)
                    if a.get("laco"):
                        text _("Chegou a 10 de 10: laço firme") style "hud_dica" size hud_tam(16) bold True
                    else:
                        text __("Total {t} de 10").format(t=a["total"]) style "hud_dica" size hud_tam(16)
                else:
                    text (sinal + " " + __(a["titulo"])) style "hud_texto" color cor size hud_tam(18) bold True prefer_emoji False
                    text hud_curto(a["nome"]) style "hud_texto" size hud_tam(21)
                    if a.get("detalhe"):
                        text a["detalhe"] style "hud_dica" size hud_tam(16)

screen hud_conquista_splash(a, w=HUD_COLUNA_W):
    frame:
        background Solid("#101820f2")
        xsize w
        padding (0, 0)
        hbox:
            spacing 16
            fixed:
                xysize (92, 92)
                add Solid(a["cor"])
                if a.get("icone"):
                    add Transform(a["icone"], xysize=(60, 60), fit="contain") align (0.5, 0.5)
            vbox:
                yalign 0.5
                spacing 4
                xsize (w - 108)
                text (__(a["rotulo"]) if a.get("rotulo") else __("Conquista · {origem}").format(origem=__(a["titulo"]))) style "hud_dica" size hud_tam(17)
                text a["nome"] style "hud_texto" size hud_tam(23) bold True

screen hud_avisos():
    # Camada própria, sem botões (não captura cliques). Na cena: coluna à esquerda sob a
    # mochila, longe do diálogo, do rosto do sprite central e do cabeçalho do interior.
    # No mapa: canto direito do rodapé, um por vez. Some durante escolhas e com o
    # notebook, mochila, contatos ou a exploração da sala abertos; os avisos esperam e voltam depois.
    zorder 150
    $ mover = hud_movimento()
    $ t = HUD_TEMPO
    $ no_mapa = bool(renpy.get_screen("im_mapa"))
    if not hud_fora_da_cena() and not hud_avisos_esperam():
        if no_mapa:
            $ mx, my, mw = HUD_MAPA_SLOT
            vbox:
                id "hud_avisos_coluna"
                xanchor 1.0 xpos mx ypos my
                for a index a["id"] in hud_visiveis():
                    fixed:
                        fit_first True
                        at hud_aviso_entrada(0.0)
                        if a["tipo"] == "conquista":
                            use hud_conquista_splash(a, mw)
                        else:
                            use hud_aviso_cartao(a, mw)
                    timer (3.2 * t) action Function(hud_aviso_remover, a["id"])
        else:
            vbox:
                id "hud_avisos_coluna"
                xpos 16 ypos hud_avisos_topo()
                spacing 8
                for a index a["id"] in hud_visiveis():
                    $ voa = mover and a.get("voo") and a.get("img") and not a.get("voado")
                    fixed:
                        fit_first True
                        at hud_aviso_entrada(a["atraso"] + (0.9 * t if voa else 0.0))
                        if a["tipo"] == "conquista":
                            use hud_conquista_splash(a)
                        else:
                            use hud_aviso_cartao(a)
                    timer (a["atraso"] + (4.4 if voa else (4.2 if a["tipo"] == "conquista" else 3.6)) * t) action Function(hud_aviso_remover, a["id"])

        if mover:
            for a index a["id"] in hud_visiveis():
                if a.get("voo") and a.get("img") and not a.get("voado"):
                    add hud_imagem(a["img"], 220) at hud_voo(a["atraso"], t)
                    add Transform("item mochila_idle", xysize=(76, 76)) at hud_pulso(a["atraso"], t)
                    timer (a["atraso"] + 1.8 * t) action Function(hud_marcar_voado, a["id"])
