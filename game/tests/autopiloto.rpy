# autopiloto.rpy
# -------------------------------
# PILOTO AUTOMÁTICO DE PONTA A PONTA (só testes; game/tests/ fica fora do build)
# -------------------------------
# Joga uma rota inteira, sem rede, de label start até o menu final do
# epílogo, pelo fluxo real: nome e gênero em scene_1, escolha da vaga, todas
# as falas, menus, escrita livre, planejamento e as telas chamadas
# (contacts_screen, chat offline, resumo do epílogo).
#
# Funciona por um callback periódico (config.periodic_callbacks, ~20 vezes
# por segundo) que olha a interação atual e a encerra com o valor que o
# jogador produziria (renpy.end_interaction): True numa fala ou tela de
# fechar, o valor da opção num menu, o texto num input. Desligado, o
# callback só retorna: no jogo normal (de desenvolvimento) não muda nada.
#
# Modos de escolha (sempre entre as opções menos tentadas daquele menu):
#   primeira          a primeira delas
#   ultima            a última
#   aleatorio:<n>     sorteio com semente n
# Preferir a menos tentada evita laço infinito em menus de revisão que voltam
# ao mesmo ponto; um menu visitado mais de LIMITE_VISITAS vezes conta como laço.
# Planejamento e escrita têm roteiro próprio por modo (coberturas 0/1/2,
# revisão interna, confirmado/pendente/reescrever).
#
# Tempo livre (intermissões): no cartão de abertura escolhe "Abrir o mapa"
# ou, na estratégia "pular", "Pular o tempo livre"; no mapa devolve uma opção
# de im_opcoes() ou "encerrar"; pula as telas de deslocamento e transição e
# fecha o resumo e o ponto de parada. Estratégias do mapa:
#   prioridade   (padrão de "primeira") mentoria > observar > ajudar >
#                estudar > conversar > descansar, para cobrir pistas e mentoria
#   ultima       (padrão de "ultima") semanas pares encerram logo; ímpares
#                usam a prioridade invertida
#   aleatorio    (padrão de "aleatorio:n") sorteio, 15% de chance de encerrar
#   pular        pula todo tempo livre (prova de que nada obrigatório depende dele)
# RW_AUTOPILOTO_MAPA=prioridade|ultima|aleatorio|pular|ineditas sobrepõe o padrão.
# Para ineditas, RW_AUTOPILOTO_INEDITAS aponta para a saída de cenas_sem_visita.py
# ou uma lista de labels separados por espaços ou quebras de linha.
#
# Uso em testcase (ponta_a_ponta.rpy):
#     $ autopiloto.ligar("startup", "primeira")
#     run Start()
#     pause until eval autopiloto.terminou() timeout 900
# Erros de execução viram falha do teste (o motor de testes os captura).
#
# Uso avulso (registra TODOS os erros e segue, como "Ignorar"; ao fim grava
# um JSON e fecha o jogo):
#     set RW_AUTOPILOTO=startup:aleatorio:7
#     set RW_AUTOPILOTO_RELATORIO=C:\caminho\relatorio.json
#     set RW_AUTOPILOTO_FORCAR=Virar a noite|outra opção   (opcional)
#     python.exe renpy.py <projeto> --savedir <pasta>
# tests/autopiloto.ps1 roda a matriz de rotas x modos assim.

init 999 python in autopiloto:
    import os
    import sys
    import json
    import time
    import io
    import random as _random
    import types
    import store

    renpy = store.renpy
    config = store.config

    LIMITE_VISITAS = 25
    LIMITE_INTERACOES = 40000
    LIMITE_ERROS = 40
    LIMITE_VOLTAS_MAPA = 20
    PRIORIDADE_MAPA = ["mentoria", "observar", "ajudar", "estudar", "conversar", "descansar", "aula", "grupo", "visita_publica", "oficina"]

    # Índice da vaga no menu de scene_1 ("1. ...", "2. ...", "3. ...").
    VAGA = {"saude": "1. ", "startup": "2. ", "corporativo": "3. "}

    # Rótulos de cena esperados em cada rota (conferidos no relatório).
    CENAS = {
        "saude": [
            "scene_1_quarto", "scene_2_escritorio", "scene_3_reuniao_inicial",
            "scene_4_retorno_casa", "scene_5_preparacao_entrevista",
            "scene_6_entrevista_stakeholders", "scene_7_avaliacao_requisitos",
            "scene_8_cafe_informal", "scene_9_retorno_casa_sem2",
            "scene_10_criacao_casos_uso", "scene_11_almoco_equipe",
            "scene_12_especificacao_requisitos", "scene_13_retorno_casa_sem3",
            "scene_14_discussao_arquitetura", "scene_15_aniversario_surpresa",
            "scene_16_reuniao_gerenciamento", "almoco_sonia", "scene_17_tarde_estudos_tecnicos", "scene_17b_resumos_ia",
            "scene_18_codificacao_implementacao", "scene_19_testes_seguranca",
            "scene_20_deploy_final", "scene_21_avaliacao_final",
        ],
        "startup": ["scene_1_quarto", "scene_2_escritorio", "rota_startup"] + [
            "st_01_chegada", "st_02_reuniao_ciclo", "st_03_casa_sem1",
            "st_04_preparacao", "st_05_entrevista", "st_06_classificacao",
            "st_07_social", "st_08_casa_sem2", "st_09_historias", "st_10_almoco",
            "st_11_inspecao", "st_12_casa_sem3", "st_13_arquitetura",
            "st_14_comemoracao", "st_15_gestao", "st_16_codificacao", "st_16b_duas_noites",
            "st_17_testes_seguranca", "st_18_lancamento",
        ],
        "corporativo": ["scene_1_quarto", "scene_2_escritorio", "rota_corporativo"] + [
            "co_01_chegada", "co_02_ciclo_legado", "co_03_casa_sem1",
            "co_04_preparacao", "co_05_entrevista", "co_06_avaliacao", "co_07_cafe",
            "co_08_casa_sem2", "co_09_historias", "co_10_almoco", "co_11_inspecao",
            "co_12_casa_sem3", "co_13_arquitetura", "co_14_comemoracao",
            "co_15_gestao", "co_16_codificacao", "co_16b_incidente", "co_17_testes_seguranca",
            "co_18_implantacao_avaliacao",
        ],
    }

    TEXTOS_ESCRITA = [
        ("A pessoa responsável pode corrigir o valor de um registro, desde que o novo valor seja maior que zero.",
         "Dado um registro de R$ 20, quando a pessoa muda para R$ 15 e confirma, então a lista e o total mostram R$ 5 a menos."),
        ("Quem {b}corrige{/b} [valor] e 100% das vezes",
         "Dado [x], quando {i}confirma{/i}, então 50% muda"),
    ]

    # Estado do piloto: objeto comum (fora de save e rollback).
    ap = types.SimpleNamespace(ativo=False, avulso=False, fim=False)

    def _mapa_padrao(modo):
        if modo == "ultima":
            return "ultima"
        if modo.startswith("aleatorio"):
            return "aleatorio"
        return "prioridade"

    def _novo_estado(rota, modo, forcar=(), mapa=None, favores=(), pausar=False, joice=False):
        if rota not in CENAS:
            raise Exception("autopiloto: rota desconhecida %r" % (rota,))
        ap.rota = rota
        ap.modo = modo
        ap.forcar = list(forcar)
        semente = None
        if modo.startswith("aleatorio"):
            partes = modo.split(":")
            semente = int(partes[1]) if len(partes) > 1 else 0
        ap.rng = _random.Random(semente if semente is not None else 0)
        ap.ativo = True
        ap.fim = False
        ap.inicio = time.time()
        ap.interacoes = 0
        ap.visitas = {}
        ap.tentadas = {}
        ap.escolhas = []
        ap.labels = []
        ap.erros = []
        ap.imagens_ausentes = []
        ap.imagens_nao_encontradas = []
        ap.imagens_preditas_nao_encontradas = []
        ap.audios_ausentes = []
        ap.telas = {}
        ap.planos = {}
        ap.plano_atual = None
        ap.escrita_n = 0
        ap.escrita_reescreveu = set()
        ap.chat_enviado = False
        ap.chats = []
        ap.contatos_vistos = 0
        ap.resumo_registros = None
        ap.relatorio = None
        ap.iniciou = False
        ap.mapa = mapa or os.environ.get("RW_AUTOPILOTO_MAPA") or _mapa_padrao(modo)
        ap.ineditas = set()
        ap.papo = None
        ap.papo_feito = set()
        if ap.mapa == "ineditas":
            with open(os.environ["RW_AUTOPILOTO_INEDITAS"], encoding="utf-8-sig") as f:
                ap.ineditas = set(f.read().split()).intersection(renpy.get_all_labels())
        # Estratégia "favores": só abre o mapa onde uma etapa listada está oferecida, faz essa
        # etapa e encerra. Com pausar, o piloto para depois de cada etapa de favor concluída.
        ap.favores = list(favores)
        ap.pausar_em_favor = pausar
        ap.pausado = False
        ap.favor_etapas_vistas = 0
        # Com joice, a conversa semanal com Joice vem antes dos favores (ela precisa ser conhecida).
        ap.joice = joice
        # Conversas com Joice pelo celular, no máximo N por semana (0 = nenhuma).
        ap.celular_joice = 0
        ap.celular_feitas = {}
        ap.joice_eventos = []
        ap.voltas_mapa = {}
        ap.mapa_escolhas = []
        diag = store.IM_DIAG
        ap.diag_ini = (len(diag.genericos), len(diag.relogio_volta), len(diag.telas))

    def ligar(rota, modo="primeira", forcar=(), mapa=None, favores=(), pausar=False, joice=False):
        """
        Liga o piloto para `rota` e `modo` (ver o topo do arquivo). `forcar`:
        trechos de texto de opções que, quando aparecem num menu, são
        escolhidas antes de qualquer outra (para ramos raros). `mapa`:
        estratégia do tempo livre (padrão conforme o modo).
        """
        _novo_estado(rota, modo, forcar, mapa, favores, pausar, joice)
        _aplicar_prefs()

    def _joice_subiu(cid, antes, depois):
        if ap.ativo and not ap.fim and cid == "joice" and depois > antes:
            ap.joice_eventos.append([store.chat_semana_contexto(), antes, depois, _label_atual()])

    store.AMIZADE_EVENTOS.append(_joice_subiu)

    def joice_semana_dos(pontos):
        """Primeira semana em que a amizade com Joice chegou a `pontos`, ou None."""
        return next((s for s, _a, d, _l in ap.joice_eventos if d >= pontos), None)

    def _conversar_com_joice():
        """Uma conversa curta pelo celular, com as mesmas funções dos botões, quando o jogador poderia abri-lo."""
        semana = store.chat_semana_contexto()
        if (ap.celular_feitas.get(semana, 0) >= ap.celular_joice or not store.item_celular or not store.inventory_enabled
                or "joice" in store.chat_amizade_dada or not renpy.get_screen("say")):
            return
        assuntos = store.chat_roteiro_assuntos("joice")
        if not assuntos:
            return
        antes, store.chat_contato_ativo = store.chat_contato_ativo, "joice"
        store.chat_roteiro_escolher("joice", assuntos[0]["id"])
        store.chat_roteiro_entregar("joice", store.chat_roteiro_pendente("joice"))
        opcao = store.chat_roteiro_opcoes("joice")[0]
        store.chat_roteiro_escolher("joice", opcao["assunto_id"], opcao["id"])
        store.chat_roteiro_entregar("joice", store.chat_roteiro_pendente("joice"))
        store.chat_contato_ativo = antes
        ap.celular_feitas[semana] = ap.celular_feitas.get(semana, 0) + 1

    def retomar():
        """Continua depois de uma pausa em favor."""
        ap.pausado = False

    def alvos_de(favores):
        """Todas as etapas dos favores pedidos ("jardim" inclui as três visitas ao gato)."""
        alvos = []
        for fid in favores:
            if ":" in fid:
                alvos.append(fid)
            elif fid == "jardim":
                alvos += ["jardim_joice:" + e for e in store.FAVORES_JARDIM]
            else:
                alvos += ["%s:%s" % (fid, e) for e in store.favor_etapas_ids(fid)]
        return alvos

    def _prazo(alvo):
        return store.favor_etapa_info(store.favor_alvo(alvo))["semana_max"]

    def _favores_ofertados(sem):
        """Conversa com Joice (se pedida) e depois a etapa de favor de prazo mais curto."""
        ops = store.im_opcoes(sem)
        saida = [o for o in ops if ap.joice and o["acao"] == "conversar" and o["alvo"] == "joice"]
        ordem = {a: i for i, a in enumerate(ap.favores)}
        saida += sorted([o for o in ops if o["acao"] == "favor" and o["alvo"] in ordem],
                        key=lambda o: (_prazo(o["alvo"]), ordem[o["alvo"]]))
        return saida

    def cobertura():
        """O que a campanha realmente fez com cada favor (para a matriz de evidências)."""
        saida = {"rota": ap.rota, "motivo": (ap.relatorio or {}).get("motivo"), "favores": {},
                 "mapa_escolhas": [e for e in ap.mapa_escolhas if e[2] == "favor" or e[3] == "joice"]}
        for fid in store.FAVORES:
            e = store.favor_estado(fid)
            saida["favores"][fid] = {
                "aceito": e["aceito"], "etapas": e["etapas"], "semanas": e["semanas"],
                "concluido": e["concluido"], "resultado": e["resultado"], "acesso": e["escolhas"].get("acesso"),
                "escolhas": sorted(e["escolhas"]),
                "itens": {i: store.favores_itens.get(i, {}).get("estado") for i in e["itens"]},
                "destinos": {i: store.favores_itens.get(i, {}).get("destino") for i in e["itens"]},
                "foto": {k: e["escolhas"].get(k) for k in ("duracao", "local", "versao", "destino_presente")} if fid == "foto_joice" else None,
            }
        return saida

    def _pausar_se_favor():
        if not ap.pausar_em_favor or not ap.favores:
            return False
        feitas = sum(len(store.favor_estado(f)["etapas"]) for f in store.FAVORES)
        if feitas > ap.favor_etapas_vistas:
            ap.favor_etapas_vistas = feitas
            ap.pausado = True
            return True
        return False

    def concluir(motivo="ok"):
        """Fecha o percurso e monta o relatório (testes que não vão ao epílogo)."""
        _finalizar(motivo)

    def _aplicar_prefs():
        # Texto instantâneo e sem transições: o percurso fica rápido e as
        # telas são as mesmas. desligar() devolve os valores anteriores.
        # RW_AUTOPILOTO_EFEITOS=1 joga com transições e animações, como na partida de verdade.
        prefs = store._preferences
        ap.prefs_antigas = (prefs.text_cps, prefs.transitions, prefs.afm_enable)
        # Uma preferência de outra partida não pode pular o mapa que o teste pediu.
        ap.im_pular_antigo = store.persistent.im_pular
        if ap.mapa != "pular":
            store.persistent.im_pular = False
        prefs.text_cps = 0
        prefs.transitions = 2 if os.environ.get("RW_AUTOPILOTO_EFEITOS") else 0
        prefs.afm_enable = False
        ap.autosave_antigo = config.has_autosave
        config.has_autosave = False

    def desligar():
        if not ap.ativo:
            return
        ap.ativo = False
        prefs = store._preferences
        prefs.text_cps, prefs.transitions, prefs.afm_enable = ap.prefs_antigas
        store.persistent.im_pular = ap.im_pular_antigo
        config.has_autosave = ap.autosave_antigo

    def terminou():
        return ap.fim

    def relatorio():
        return ap.relatorio

    # ---------------- registro de problemas ----------------

    def _erro(tipo, texto):
        ap.erros.append({"tipo": tipo, "label": _label_atual(), "texto": texto})
        if len(ap.erros) >= LIMITE_ERROS:
            _finalizar("limite de erros")

    def _label_atual():
        return ap.labels[-1] if ap.labels else None

    def _label_callback(label, abnormal):
        if ap.ativo and not label.startswith("_"):
            ap.labels.append(label)
            ap.ineditas.discard(label)

    config.label_callbacks.append(_label_callback)

    _img_original = config.missing_image_callback

    def _img_ausente(fn):
        if ap.ativo and not fn.startswith("gui/"):
            ap.imagens_ausentes.append({"arquivo": fn, "label": _label_atual()})
        return _img_original(fn) if _img_original else None

    config.missing_image_callback = _img_ausente

    _ImageNotFound = renpy.display.image.ImageNotFound
    _inf_init = _ImageNotFound.__init__

    def _inf_init_registra(self, tag, *attributes):
        if ap.ativo:
            import traceback
            evento = {"imagem": " ".join((tag,) + attributes), "label": _label_atual(),
                "pilha": traceback.format_stack(limit=16), "fase": "construcao"}
            destino = ap.imagens_preditas_nao_encontradas if renpy.predicting() else ap.imagens_nao_encontradas
            destino.append(evento)
        _inf_init(self, tag, *attributes)

    _ImageNotFound.__init__ = _inf_init_registra

    _ImageReference = renpy.display.image.ImageReference
    _ref_find = _ImageReference.find_target
    _ref_render = _ImageReference.render

    def _ref_find_registra(self):
        # A previsão pode guardar um alvo de erro; seu render posterior não cria outra exceção.
        try:
            resultado = _ref_find(self)
        except _ImageNotFound:
            self._rw_alvo_ausente = self.name
            raise
        self._rw_alvo_ausente = self.name if resultado is False else None
        return resultado

    def _ref_render_registra(self, width, height, st, at):
        ausente = getattr(self, "_rw_alvo_ausente", None)
        if ap.ativo and not renpy.predicting() and ausente:
            nome = " ".join(ausente) if isinstance(ausente, (tuple, list)) else str(ausente)
            if not any(e["imagem"] == nome and e.get("fase") == "render" for e in ap.imagens_nao_encontradas):
                ap.imagens_nao_encontradas.append({"imagem": nome, "label": _label_atual(), "fase": "render"})
        return _ref_render(self, width, height, st, at)

    _ImageReference.find_target = _ref_find_registra
    _ImageReference.render = _ref_render_registra

    def _arquivo_audio(f):
        if not isinstance(f, str):
            return None
        if f.startswith("<"):
            f = f[f.find(">") + 1:]
        return f

    def _envolve_audio(func):
        def envolvida(filenames, *args, **kwargs):
            if ap.ativo:
                lista = filenames if isinstance(filenames, (list, tuple)) else [filenames]
                for f in lista:
                    f = _arquivo_audio(f)
                    if f and not renpy.loadable(f):
                        ap.audios_ausentes.append({"arquivo": f, "label": _label_atual()})
            return func(filenames, *args, **kwargs)
        return envolvida

    renpy.audio.music.play = _envolve_audio(renpy.audio.music.play)
    renpy.audio.music.queue = _envolve_audio(renpy.audio.music.queue)

    def _exception_handler(te):
        # Só no modo avulso: registra e segue como "Ignorar".
        if not (ap.ativo and ap.avulso):
            return False
        buf = io.StringIO()
        try:
            # renpy.error na store é a função; a classe está no módulo.
            modulo = sys.modules["renpy.error"]
            te.format(modulo.NonColoredExceptionPrintContext(buf, filter_private=True, emit_context=False))
            texto = buf.getvalue()
        except Exception as e:
            texto = "%r (falha ao formatar: %r)" % (te, e)
        _erro("excecao", texto[-3000:])
        return True

    # ---------------- escolhas ----------------

    def _ordenar(candidatos):
        # candidatos: lista de índices; devolve o escolhido conforme o modo.
        if ap.modo == "primeira":
            return candidatos[0]
        if ap.modo == "ultima":
            return candidatos[-1]
        return ap.rng.choice(candidatos)

    def _escolher_menu(itens):
        captions = tuple(str(i.caption) for i in itens)
        local = renpy.game.context().current
        chave = (str(local), captions)
        visitas = ap.visitas.get(chave, 0) + 1
        ap.visitas[chave] = visitas
        if visitas > LIMITE_VISITAS:
            _erro("laco", "menu visitado %d vezes: %r" % (visitas, captions))
            _finalizar("laço de menu")
            return None

        validos = [n for n, i in enumerate(itens) if i.action is not None]
        if not validos:
            _erro("menu", "menu sem opção válida: %r" % (captions,))
            return None

        # Menu final do epílogo: fim do percurso.
        if any(c.startswith("Encerrar") for c in captions) and any("créditos" in c for c in captions):
            if "creditos_finais" in ap.ineditas:
                return next(n for n in validos if "créditos" in captions[n])
            _finalizar("ok")
            return None

        # Escolha da vaga em scene_1.
        if all(c[:3] in ("1. ", "2. ", "3. ") for c in captions):
            for n, c in enumerate(captions):
                if c.startswith(VAGA[ap.rota]):
                    return n

        for trecho in ap.forcar:
            for n in validos:
                if trecho in captions[n]:
                    return n

        if ap.mapa == "ineditas":
            preferir = ["Aceitar este favor", "Quero ver se dá pra marcar", "Aceitar a lembrança",
                        "Aceitar combinar uma visita", "Trocar contato com", "Vou brincar!", "Vim brincar.",
                        "Ajudo. Futebol", "Pode usar meu nome"]
            if "scene_18_2_codificacao_final" in ap.ineditas:
                preferir += ["Tentar uma solução super inovadora", "Deixar para finalizar pela manhã"]
            if "vo_conversa_corporativo_dia" in ap.ineditas:
                preferir.append("Eu pergunto pra quem abriu")
            if any(l.startswith("gente_opiniao_") for l in ap.ineditas):
                preferir.extend(["Pedir uma opinião", "Parar para conversar"])
            if "encontro_joice" in ap.ineditas or any(l.startswith("namoro_") for l in ap.ineditas):
                preferir.extend(["para um encontro", "Quero namorar você.", "Emprestar a caneta"])
            elif "encontro_adiar" in ap.ineditas:
                preferir.append("Deixar para outra hora")
            for trecho in preferir:
                for n in validos:
                    if trecho in captions[n]:
                        return n

        # Entre as opções menos tentadas neste menu, escolhe conforme o modo.
        tentadas = ap.tentadas.setdefault(chave, {})
        menor = min(tentadas.get(n, 0) for n in validos)
        n = _ordenar([n for n in validos if tentadas.get(n, 0) == menor])
        tentadas[n] = tentadas.get(n, 0) + 1
        return n

    # ---------------- planejamento ----------------

    def _plano_alvo(pid):
        # Cobertura alvo da k-ésima chamada da atividade `pid`.
        info = ap.planos.setdefault(pid, {"chamadas": 0, "conferencias": [], "base": None})
        if info["base"] is None:
            if ap.modo == "primeira":
                info["base"] = 2
            elif ap.modo == "ultima":
                info["base"] = 0
            else:
                info["base"] = ap.rng.choice([0, 1, 2])
        alvo = min(2, info["base"] + info["chamadas"])
        info["chamadas"] += 1
        return alvo

    def _plano_desejado(alvo):
        itens = list(store.itens)
        cap = min(store.capacidade, len(itens))
        nec = store.planejamento_indices(itens, store.necessarios)
        extras = [i for i in range(len(itens)) if i not in nec]
        nec_ordem = list(nec)
        if ap.modo.startswith("aleatorio"):
            ap.rng.shuffle(nec_ordem)
            ap.rng.shuffle(extras)
        elif ap.modo == "ultima":
            nec_ordem.reverse()
            extras.reverse()
        alvo = min(alvo, cap)
        return set(nec_ordem[:alvo] + extras[:cap - alvo])

    def _quadro_plano(scope):
        pid = scope["pid"]
        if ap.plano_atual is None or ap.plano_atual["pid"] != pid or ap.plano_atual.get("concluido"):
            ap.plano_atual = {"pid": pid, "desejado": _plano_desejado(_plano_alvo(pid)),
                              "revisoes": 0, "concluido": False}
        atual = ap.plano_atual
        if scope.get("conferido"):
            revisar = ap.modo.startswith("aleatorio") and atual["revisoes"] == 0 and ap.rng.random() < 0.5
            if revisar:
                atual["revisoes"] += 1
                atual["desejado"] = _plano_desejado(ap.rng.choice([0, 1, 2]))
                return "revisar"
            atual["concluido"] = True
            return "concluir"
        sel = list(store.planejamento_sel)
        for i in sel:
            if i not in atual["desejado"]:
                return ("del", i)
        for i in sorted(atual["desejado"]):
            if i not in sel:
                return ("add", i)
        nec = store.planejamento_indices(list(scope["itens"]), store.necessarios)
        ap.planos[pid]["conferencias"].append(len([i for i in sel if i in nec]))
        return ("conferir", None)

    # ---------------- escrita ----------------

    def _texto_escrita(etapa):
        idx = 1 if (ap.modo.startswith("aleatorio") and ap.rng.random() < 0.5) else 0
        if ap.modo == "ultima":
            idx = 1
        return TEXTOS_ESCRITA[idx][etapa - 1]

    def _revisao_escrita():
        eid = store.eid
        if ap.modo == "primeira":
            acao = "confirmado"
        elif ap.modo == "ultima":
            acao = "pendente"
        else:
            if eid not in ap.escrita_reescreveu and ap.rng.random() < 0.4:
                ap.escrita_reescreveu.add(eid)
                acao = "reescrever"
            else:
                acao = ap.rng.choice(["confirmado", "pendente"])
        if acao == "confirmado":
            store.escrita_marcas = [True, True, True, True]
        elif acao == "pendente" and ap.modo.startswith("aleatorio"):
            store.escrita_marcas = [ap.rng.random() < 0.5 for i in range(4)]
        return acao

    # ---------------- caso da reserva (Startup) ----------------

    def _reserva():
        # Um passo por tick, com as mesmas funções dos botões. No modo "ultima" sai
        # pelo botão "Guardar pendente e voltar" sem rodar nada (a Lorena confere).
        # O ensaio completo (previsão, versão da equipe, versão corrigida) fica nos outros modos.
        if ap.modo == "ultima":
            return True
        estado = store.st_reserva
        if set(estado["previsoes"]) != set(store.ST_RESERVA_CASOS):
            for caso, situacao in store.ST_RESERVA_CASOS.items():
                store.st_reserva_prever(caso, store.ST_RESERVA_CODIGOS[caso][situacao["reserva"]])
            return None
        if not estado["tentativas"]:
            store.st_reserva_rodar()
            return None
        if store.st_reserva_pronto():
            return True
        if estado["versao"] != "corrigida":
            store.st_reserva_versao("corrigida")
        else:
            store.st_reserva_rodar()
        return None

    # ---------------- contatos e chat ----------------

    def _abrir_papo():
        if not (store.item_celular and store.inventory_enabled and renpy.get_screen("say")
                and not renpy.get_screen("choice") and not store.ligacao_ocupado()):
            return False
        if "ligacao_de_volta" in ap.ineditas and store.vo_pode_ligar():
            cid = "vo"
        elif ("jogos_papo_partida" in ap.ineditas and store.chat_roteiro_acessivel("joice")
              and any(o["assunto_id"] == "recado_jogos_joice" and o["id"] in ("bora", "baixar")
                      for o in store.chat_roteiro_opcoes("joice"))):
            cid = "joice"
        else:
            return False
        botao = renpy.get_widget("inventory_button", "hud_mochila")
        if cid in ap.papo_feito or botao is None:
            return False
        ap.papo_feito.add(cid)
        ap.papo = cid
        renpy.run(botao.action)
        return True

    def _papo():
        # Só conduz o menu que o próprio piloto abriu, pelos botões da mochila.
        if renpy.get_screen("inventory_screen"):
            renpy.run(renpy.get_widget("inventory_screen", "inv_celular").action)
        elif renpy.get_screen("celular_inicio"):
            renpy.end_interaction(("app", "papo") if ap.papo else "guardar")
        elif renpy.get_screen("app_papo"):
            cid = ap.papo
            if cid and renpy.get_widget("app_papo", "papo_" + cid) and store.chat_contato_disponivel(cid):
                ap.chats.append({"contato": cid, "label": _label_atual()})
                renpy.end_interaction(("conversa", cid))
            else:
                ap.papo = ""
                renpy.end_interaction(True)
        elif renpy.get_screen("chat_with_backend"):
            if store.chat_roteiro_pendente(store.amigo_selecionado):
                return
            cid, ap.papo = ap.papo, ""
            if cid == "vo" and renpy.get_widget("chat_with_backend", "chat_ligar"):
                renpy.end_interaction(("ligar", "vo_s3"))
            elif cid == "joice":
                botao = (renpy.get_widget("chat_with_backend", "chat_escolha_bora")
                         or renpy.get_widget("chat_with_backend", "chat_escolha_baixar"))
                if botao:
                    renpy.run(botao.action)
                else:
                    renpy.end_interaction(True)
            else:
                renpy.end_interaction(True)
        else:
            return False
        return True

    def _botoes_contato():
        scr = renpy.get_screen("contacts_screen")
        achados = []

        def visita(d):
            acao = getattr(d, "action", None)
            if isinstance(d, renpy.display.behavior.Button) and acao:
                lista = acao if isinstance(acao, (list, tuple)) else [acao]
                for a in lista:
                    if isinstance(a, store.SetVariable) and a.field == "amigo_selecionado":
                        achados.append((a.value, acao))
        if scr is not None:
            scr.visit_all(visita)
        return achados

    def _contatos():
        ap.contatos_vistos += 1
        if ap.rota == "saude" or not ap.modo.startswith("aleatorio"):
            return True
        if ap.rng.random() < 0.5:
            return True
        offline = [(cid, a) for cid, a in _botoes_contato() if store.chat_is_offline(cid)]
        if not offline:
            return True
        cid, acao = ap.rng.choice(offline)
        ap.chats.append({"contato": cid, "label": _label_atual()})
        ap.chat_enviado = False
        renpy.run(acao)
        return None

    def _chat():
        cid = store.amigo_selecionado
        if store.chat_roteiro_pendente(cid):
            return None
        if not ap.chat_enviado:
            ap.chat_enviado = True
            assuntos = store.chat_roteiro_assuntos(cid)
            if assuntos:
                store.chat_roteiro_escolher(cid, assuntos[0]["id"])
                return None
        opcoes = store.chat_roteiro_opcoes(cid)
        if opcoes:
            opcao = opcoes[0]
            store.chat_roteiro_escolher(cid, opcao["assunto_id"], opcao["id"])
            return None
        return True

    # ---------------- tempo livre ----------------

    def _destinos(op, agenda):
        acao, alvo = op["acao"], op["alvo"]
        if acao == "favor":
            return [store.favor_alvo(alvo)["label"]]
        if acao == "convivencia":
            encontro = agenda[alvo]
            nome = encontro["label"]
            if encontro.get("retomada"):
                nome = "gente_retomada"
            elif alvo in store.convivencia_memoria and renpy.has_label(nome + "_reabertura"):
                nome += "_reabertura"
            nomes = [nome, store.gente_recado(encontro["cid"])]
            opiniao = store.gente_opiniao(encontro["cid"])
            if opiniao:
                nomes.append(opiniao[1])
            elif alvo == "primos_bandejao":
                # A opinião de Ítalo só aparece depois de entrar no bandejão.
                nomes.append("gente_opiniao_italo")
            if alvo in ("ivo_praca", "joana_cafe"):
                pessoa = alvo.split("_")[0]
                nomes.extend(["jogos_papo_" + pessoa, "jogos_recado_" + pessoa])
            return nomes
        if acao == "conversar" and alvo == "joice":
            return ["joice_semana_%d" % store.im_semana_atual]
        if acao == "visita_publica" and alvo == "favor_ladeira_largo":
            volta = store.ladeira_proxima_volta()
            if volta and store.ladeira_com_aline(store._im_minutos_do_dia() + op["min_desloc"]):
                return ["ladeira_volta_%d" % volta]
            return ["ladeira_encontro_" + str(store.ladeira_visitante())]
        nomes = [store.im_label_conteudo(dict(op, sem_jogo=True))]
        if acao == "descansar" and store.jogos_pausa_pode(op):
            nomes.append(store.jogos_colega_da_pausa())
        if nomes[0] == "im_saude_s7_conversar_doutora_1":
            nomes.append("jogos_papo_michelle")
        if nomes[0] == "im_corporativo_s7_conversar_co_qualidade":
            nomes.append("jogos_papo_ingrid")
        if acao == "observar":
            nomes.extend("im_%s_retorno_%s" % (ap.rota, c.split("_")[-1])
                         for c in store.npc_retornos_no_local(op["poi"]))
        if nomes[0] == "im_saude_conversar_" + alvo:
            nomes.append(store.saude_fio(alvo))
        return nomes

    def _preferir_ineditas(sem):
        agenda = store.convivencia_agenda()
        opcoes = []
        for op in store.im_opcoes(sem):
            acao, alvo = op["acao"], op["alvo"]
            if [sem, op["poi"], acao, alvo] in ap.mapa_escolhas:
                continue
            destinos = _destinos(op, agenda)
            # O favor tem uma só entrada para várias etapas. Depois da primeira,
            # ainda pode haver cenas inéditas no mesmo arquivo.
            peso = 0
            if ap.ineditas.intersection(destinos):
                peso = 3
            elif acao == "favor":
                arquivo = renpy.game.script.lookup(destinos[0]).filename
                if any(renpy.game.script.lookup(l).filename == arquivo for l in ap.ineditas):
                    peso = 2
                elif any(e["label"] in ap.ineditas and e.get("favor") == alvo.split(":")[0]
                         for e in store.CONVIVENCIA_ENCONTROS.values()):
                    peso = 1
            elif acao == "conversar" and alvo == "joice" and any(
                    l.startswith(("namoro_", "encontro_", "joice_", "pagina_joice_")) for l in ap.ineditas):
                peso = 2
            elif acao == "mentoria" and any(l.startswith("im_%s_mentoria_" % ap.rota) for l in ap.ineditas):
                peso = 3
            elif (acao == "conversar" and ap.rota == "saude" and store.saude_conversas(alvo) < 2
                  and any(l.startswith("im_saude_fio_%s_" % alvo) for l in ap.ineditas)):
                peso = 2
            if peso:
                opcoes.append((peso, op))
        if not opcoes:
            return None
        melhor = max(p for p, op in opcoes)
        return ap.rng.choice([op for p, op in opcoes if p == melhor])

    def _escolher_mapa():
        sem = store.im_semana_atual
        ap.voltas_mapa[sem] = ap.voltas_mapa.get(sem, 0) + 1
        if ap.voltas_mapa[sem] > LIMITE_VOLTAS_MAPA:
            _erro("laco", "mapa da semana %s aberto %d vezes" % (sem, ap.voltas_mapa[sem]))
            return "encerrar"
        if ap.mapa == "ineditas":
            escolha = _preferir_ineditas(sem)
            if escolha is None:
                return "encerrar"
            ap.mapa_escolhas.append([sem, escolha["poi"], escolha["acao"], escolha["alvo"]])
            return escolha["valor"]
        if ap.mapa == "favores":
            ofertados = _favores_ofertados(sem)
            if not ofertados:
                return "encerrar"
            ap.mapa_escolhas.append([sem, ofertados[0]["poi"], ofertados[0]["acao"], ofertados[0]["alvo"]])
            return ofertados[0]["valor"]
        # Favores são opcionais e têm menus próprios: o piloto percorre só a campanha.
        # Quem só acena pode voltar ao mesmo encontro; o piloto passa por ele uma vez.
        ops = [o for o in store.im_opcoes(sem) if o["acao"] != "favor"
               and not (o["acao"] == "convivencia" and [sem, o["poi"], o["acao"], o["alvo"]] in ap.mapa_escolhas)]
        if not ops:
            return "encerrar"
        if ap.mapa == "ultima":
            if sem % 2 == 0:
                return "encerrar"
            ordem = PRIORIDADE_MAPA[::-1]
            escolha = min(ops, key=lambda o: ordem.index(o["acao"]) if o["acao"] in ordem else len(ordem))
        elif ap.mapa == "aleatorio":
            if ap.rng.random() < 0.15:
                return "encerrar"
            escolha = ap.rng.choice(ops)
        else:
            escolha = min(ops, key=lambda o: PRIORIDADE_MAPA.index(o["acao"]) if o["acao"] in PRIORIDADE_MAPA else len(PRIORIDADE_MAPA))
        ap.mapa_escolhas.append([sem, escolha["poi"], escolha["acao"], escolha["alvo"]])
        return escolha["valor"]

    def _dados_tempo_livre():
        regs = store.im_feitas.get(ap.rota, {})
        diag = store.IM_DIAG
        g, r, t = ap.diag_ini
        return {
            "intermissoes": ap.labels.count("im_intermissao"),
            "intermissoes_puladas": sum(1 for x in regs.values() if x.get("pulada")),
            "acoes_intermissao": {k: [list(a) for a in v["acoes"]] for k, v in regs.items()},
            "energia": {k: v.get("energia_fim") for k, v in regs.items()},
            "pistas": sorted(store.pistas),
            "pistas_usadas": sorted(store.pistas_usadas),
            "mentoria": store.mentoria_passos.get(ap.rota, 0),
            "conquistas_extra": [a["id"] for a in store.conquistas_extra_obtidas()],
            "joice": {"eventos": ap.joice_eventos, "semana_dos_10": joice_semana_dos(10), "conversas": ap.celular_feitas,
                "favores": {f: store.favor_estado(f)["semanas"] for f in store.FAVORES_COM_JOICE},
                "concluidos": {f: store._favor_ref(f)["conclusao_semana"] for f in store.FAVORES_COM_JOICE},
                "romance": {"estado": store.namoro_estado, "feitos": store.encontros_feitos},
                "encontros": sorted(store.joice_encontros), "fatos": store.joice_fatos},
            "ranking": dict(store.finais_ranking()),
            "finais": [store.finais_carreira(), store.finais_vida()],
            "extras": list(store.extras_contagem()),
            "conteudo_generico": sorted(set(diag.genericos[g:])),
            "relogio_volta": list(diag.relogio_volta[r:]),
            "telas_deslocamento": list(diag.telas[t:]),
            "mapa_estrategia": ap.mapa,
            "mapa_escolhas": ap.mapa_escolhas,
        }

    # ---------------- fim ----------------

    def _final_da_rota():
        if ap.rota == "saude":
            return getattr(store, "final_grade", None)
        if ap.rota == "startup":
            return store.st_final_grade()
        return getattr(store, "co_final_resultado", None)

    def _finalizar(motivo):
        if ap.fim:
            return
        ap.fim = True
        try:
            final = _final_da_rota()
        except Exception as e:
            final = "erro: %r" % (e,)
        try:
            final_rota = store.route_final_grade()
        except Exception as e:
            final_rota = "erro: %r" % (e,)
        visitadas = set(ap.labels)
        faltando = [c for c in CENAS[ap.rota] if c not in visitadas]
        rel = {
            "rota": ap.rota,
            "modo": ap.modo,
            "motivo": motivo,
            "chegou_epilogo": "scene_epilogo_conquistas_final" in visitadas,
            "cenas_faltando": faltando,
            "final_cena": final,
            "final_rota": final_rota,
            "resumo_registros": ap.resumo_registros,
            "registros": list(store.registros_contagem()),
            "decisoes": list(store.resumo_decisoes()),
            "escritas": list(store.resumo_escritas()),
            "escritas_detalhe": {k: dict(v) for k, v in store.escritas.items()},
            "planejamentos": {k: dict(v) for k, v in store.planejamentos.items()},
            "conquistas": [a["id"] for a in store.route_achievements() if store.achievement_unlocked(a)],
            "chosen_job": store.chosen_job,
            "amizade_equipe": {c: store.get_friendship_point(c) for c in store.route_team()},
            "interacoes": ap.interacoes,
            "escolhas": ap.escolhas,
            "segundos": round(time.time() - ap.inicio, 1),
            "efeitos": bool(store.im_animacoes_ligadas()),
            # O perfil é novo a cada partida: o que o motor já viu é o que ela visitou.
            "cenas_visitadas": sorted(l for l in renpy.get_all_labels() if not l.startswith("_") and renpy.seen_label(l)),
            "erros": ap.erros,
            "imagens_ausentes": ap.imagens_ausentes,
            "imagens_nao_encontradas": ap.imagens_nao_encontradas,
            "imagens_preditas_nao_encontradas": ap.imagens_preditas_nao_encontradas,
            "audios_ausentes": ap.audios_ausentes,
            "chats": ap.chats,
            "planos_piloto": ap.planos,
            "contatos_vistos": ap.contatos_vistos,
            "telas": ap.telas,
        }
        try:
            rel.update(_dados_tempo_livre())
        except Exception as e:
            rel["tempo_livre_erro"] = repr(e)
        ap.relatorio = rel
        if ap.mapa == "ineditas":
            rel["cenas_pendentes"] = sorted(ap.ineditas)
        destino = os.environ.get("RW_AUTOPILOTO_RELATORIO")
        if destino:
            with open(destino, "w", encoding="utf-8") as f:
                json.dump(rel, f, ensure_ascii=False, indent=1, default=str)
        if ap.avulso:
            renpy.quit()

    # ---------------- laço principal ----------------

    def _rastreabilidade(scope):
        # Quadro: liga cada critério ao requisito e ao teste certos. No modo "ultima" o piloto
        # liga a lacuna a um teste qualquer (não acha a falta), para exercitar o bug na semana de
        # testes; nos outros modos deixa a lacuna sem teste (acha a falta). Depois, continua.
        if scope.get("fase", "quadro") != "quadro":
            return True
        qid = scope["qid"]
        dados = store.rast_dados(qid)
        lig = {}
        for c in dados["criterios"]:
            teste = c["teste"]
            if c["id"] == dados["lacuna"] and ap.modo == "ultima" and dados["testes"]:
                teste = dados["testes"][0]["id"]
            lig[c["id"]] = [c["de"], teste]
        return ("conferir", lig)

    def _ambiguidade(scope):
        # Marca exatamente as palavras vagas; as reescritas passam pelo menu comum (choice).
        if scope.get("fase", "marcar") != "marcar":
            return True
        return ("conferir", list(store.amb_vagas(scope["aid"])))

    TELAS_SAUDE = ("sa_apontar", "sa_balcao_digitar", "saude_ficha_acoes", "saude_ficha_lista", "sa_bastao_bilhete")

    def _saude(nome):
        """O mesmo retorno dos botões de cada tela, escolhido como nos menus."""
        scope = renpy.get_screen(nome).scope
        if nome == "sa_apontar":
            return _ordenar(list(scope["pontos"]))
        if nome == "saude_ficha_acoes":
            return _ordenar([codigo for codigo, texto in scope["acoes"]])
        if nome == "sa_bastao_bilhete":
            primeiro = _ordenar(list(store.SA_BASTAO_ORDEM))
            return [primeiro, _ordenar([a for a in store.SA_BASTAO_ORDEM if a != primeiro])]
        return True

    def _tela(nome):
        ap.telas[nome] = ap.telas.get(nome, 0) + 1

    def _teste_animado():
        """Decide como nos menus: primeira, última ou sorteada. "Ainda não sei" não encerra a tela."""
        if not store.ta_caso().get("decisao"):
            return False
        codigo = _ordenar([o[0] for o in store.ta_caso()["decisao"][1] if o[0] is not None])
        store.ta_decidir(codigo)
        return codigo

    TELAS_STARTUP = ("st_sabado_escolher", "st_sabado_papo", "st_bia_celular", "st_bia_comparar", "st_bia_completar",
                     "st_casa_celular", "st_casa_marcar", "st_plantao_alcance", "st_plantao_repetir", "st_plantao_bia",
                     "st_tunel_cafe", "st_letra_monta", "st_letra_bia", "st_bastao_escolha")

    def _startup(nome):
        """O mesmo que a pessoa faria em cada tela: toca, escolhe e sai pelo botão."""
        if nome == "st_sabado_escolher":
            return _ordenar(["danilo", "guto", "casa"])
        if nome == "st_bia_comparar":
            store.st_bia_marcar(_ordenar([0, store.ST_BIA_NENHUMA, store.ST_BIA_NAO_SEI]))
            return _ordenar(["completar", "responder"])
        if nome == "st_bia_completar":
            store.st_bia_editor = "O total do mês muda junto com o gasto."
            return "guardar"
        if nome == "st_casa_celular":
            if renpy.get_screen(nome).scope.get("volta"):
                return "saiu"
            for acao, alvo in [("conta", "ME-01")] + [("tecla", int(d)) for d in "6200"] + [("lancar", None), ("abrir", "ME-01"), ("cancelar", None)]:
                store.app_usar(store.st_casa_vista(), store.st_casa_operar, acao, alvo)
            return "marcar" if store.st_ensaio_casa["sumiu"] else "saiu"
        if nome == "st_casa_marcar":
            store.st_casa_esperar(_ordenar(list(store.ST_CASA_ESPERADO)))
            return "guardou"
        if nome == "st_plantao_repetir":
            for acao, alvo in (("abrir", "AL-18"), ("cancelar", None)):
                store.app_usar(store.st_plantao_vista(), store.st_plantao_operar, acao, alvo)
        elif nome == "st_tunel_cafe" and store.st_tunel["etapa"] == "salvar":
            store.st_tunel_passo("preso", _ordenar(["tentou", "esperou"]))
        elif nome == "st_letra_monta":
            for parte in store.ST_LETRA_PEDACOS:
                store.st_letra_por(parte, _ordenar([1, 0]))
            return "mandou"
        elif nome == "st_letra_bia":
            return "ficou"
        elif nome == "st_bastao_escolha":
            for aviso in list(store.ST_BASTAO)[:2]:
                store.st_bastao_marcar(aviso)
        return True

    def _tick():
        if not ap.ativo or ap.fim or ap.pausado:
            return

        if renpy.get_screen("main_menu"):
            if ap.avulso and not ap.iniciou:
                # As preferências salvas carregam depois do init: reaplica.
                ap.iniciou = True
                _aplicar_prefs()
                renpy.run(store.Start())
            return

        # Não interfere em menus do jogo (Preferências, Mochila) abertos à mão.
        if renpy.context()._menu and ap.papo is None:
            return

        ap.interacoes += 1
        if ap.interacoes > LIMITE_INTERACOES:
            _erro("limite", "mais de %d interações" % LIMITE_INTERACOES)
            _finalizar("limite de interações")
            return

        if ap.mapa == "ineditas":
            if renpy.context()._menu:
                if _papo():
                    return
            else:
                ap.papo = None
                if _abrir_papo():
                    return
        if ap.celular_joice:
            _conversar_com_joice()

        valor = True
        choice = renpy.get_screen("choice")
        if choice is not None:
            itens = choice.scope.get("items") or []
            n = _escolher_menu(itens)
            if n is None:
                return
            item = itens[n]
            ap.escolhas.append((_label_atual(), str(item.caption)))
            valor = item.action()
        elif renpy.get_screen("rede_escolha"):
            # O tempo real tem suíte própria: o piloto joga no passo a passo ou recusa.
            _tela("rede_escolha")
            # Recusar não gasta a entrada: na segunda vez ele joga, para o mapa não voltar aqui sem fim.
            valor = "sair" if ap.modo == "ultima" and not getattr(ap, "rede_recusada", False) else "passo"
            ap.rede_recusada = True
        elif renpy.get_screen("rede_tela"):
            _tela("rede_tela")
            valor = store.rw_rede_passo()
        elif renpy.get_screen("encontro_convite"):
            # O primeiro programa e o primeiro horário que cabem; o objeto é o mais pessoal que existir.
            _tela("encontro_convite")
            programa = store.encontro_programas()[0 if ap.modo == "primeira" else -1][0]
            hora = next(h for h, motivo in store.encontro_horas(programa) if motivo is None)
            store.encontro_marcar(programa, hora, store.encontro_objetos()[-1])
        elif renpy.get_screen("quarto_objetos"):
            _tela("quarto_objetos")
            valor = renpy.get_screen("quarto_objetos").scope["alvo"]
        elif renpy.get_screen("epilogo_quarto") and not renpy.get_screen("epilogo_painel"):
            # O resumo virou consulta do notebook: o piloto o abre como o botão
            # faz, lê os registros, fecha e apaga a luz.
            _tela("epilogo_quarto")
            if renpy.get_screen("resumo_rota"):
                _tela("resumo_rota")
                w = renpy.get_widget("resumo_rota", "resumo_registros")
                if w is None:
                    return
                ap.resumo_registros = w.text[0]
                renpy.hide_screen("resumo_rota")
                renpy.restart_interaction()
                return
            if ap.resumo_registros is None:
                renpy.show_screen("resumo_rota", consulta=True, inicio="numeros")
                renpy.restart_interaction()
                return
            valor = "luz"
        elif renpy.get_screen("interior_observar"):
            _tela("interior_observar")
            valor = "seguir"
        elif renpy.get_screen("cena_olhar"):
            _tela("cena_olhar")
            valor = "seguir"
        elif store.rw_jogos.piloto():
            # Shiu!, a lâmpada e a sombra: a equipe resolve, uma jogada por vez.
            tela, valor = store.rw_jogos.piloto()
            _tela(tela)
        elif store.rw_convivio.piloto():
            # O tapa, a lanterna e a foto: a equipe ajuda, uma jogada por vez.
            tela, valor = store.rw_convivio.piloto()
            _tela(tela)
        elif renpy.get_screen("projeto_painel"):
            _tela("projeto_painel")
        elif renpy.get_screen("sa_oficina_cadastro_tela"):
            # O percurso cobre o retorno pendente. Os ensaios completos são
            # exercitados nas suítes próprias, sem fabricar evidências aqui.
            _tela("sa_oficina_cadastro_tela")
        elif renpy.get_screen("sa_evo_notebook"):
            # Só leitura: o mesmo Return(True) de "Seguir a conversa".
            _tela("sa_evo_notebook")
        elif any(renpy.get_screen(t) for t in TELAS_SAUDE):
            nome = next(t for t in TELAS_SAUDE if renpy.get_screen(t))
            _tela(nome)
            valor = _saude(nome)
        elif renpy.get_screen("st_gastos_tela"):
            _tela("st_gastos_tela")
        elif renpy.get_screen("teste_animado_tela"):
            _tela("teste_animado_tela")
            valor = _teste_animado()
        elif renpy.get_screen("co_arquivo_fontes"):
            _tela("co_arquivo_fontes")
            fontes = [f[0] for f in store.CO_ARQUIVO_FONTES]
            for fonte in (reversed(fontes) if ap.modo == "ultima" else fontes):
                store.co_arquivo_abrir(fonte)
        elif renpy.get_screen("co_bastao_bilhete"):
            _tela("co_bastao_bilhete")
            valor = list(store.CO_BASTAO_ORDEM[-2:] if ap.modo == "ultima" else store.CO_BASTAO_ORDEM[:2])
        elif renpy.get_screen("st_rascunho"):
            # "ultima" devolve sem mexer; os outros apagam um almoço, como quem segue a Tainá.
            _tela("st_rascunho")
            if ap.modo != "ultima":
                for acao, alvo in (("abrir", "AL-18"), ("cancelar", None)):
                    store.app_usar(store.st_rascunho_vista(), store.st_rascunho_operar, acao, alvo)
        elif any(renpy.get_screen(t) for t in TELAS_STARTUP):
            nome = next(t for t in TELAS_STARTUP if renpy.get_screen(t))
            _tela(nome)
            valor = _startup(nome)
        elif renpy.get_screen("st_interface_tela"):
            _tela("st_interface_tela")
        elif renpy.get_screen("st_produto_previa"):
            _tela("st_produto_previa")
        elif renpy.get_screen("artefatos_vivos_tela"):
            _tela("artefatos_vivos_tela")
        elif renpy.get_screen("co_oficina_farol"):
            _tela("co_oficina_farol")
            valor = "pendente"
        elif renpy.get_screen("co_porta_tela"):
            # "ultima" deixa com a equipe; "primeira" joga bem; os sorteios seguem só a ajuda.
            _tela("co_porta_tela")
            valor = "equipe"
            if ap.modo != "ultima" and "co_16b_contencao" not in ap.ineditas:
                store.co_porta_comecar()
                if ap.modo == "primeira":
                    for pos in ({"jorge": "agenda", "kaua": "registro"}, {"kaua": "senhas"}, {"kaua": "senhas", "jorge": "telefone"}):
                        store.co_porta["pos"] = dict(pos)
                        store.co_porta_mandar()
                while not store.co_porta_pronta(store.co_porta):
                    store.co_porta_ajudar()
                store.co_porta_concluir()
                valor = "fim"
        elif renpy.get_screen("mj_tela"):
            # Mesma divisão: "ultima" não joga; os outros vão até o fim pela ajuda.
            _tela("mj_tela")
            valor = "equipe"
            if ap.modo != "ultima" and not ap.ineditas.intersection(("scene_17b_teste_contado", "st_16b_teste_contado")):
                store.mj_comecar(store.mj_jogo)
                while not store.mj_pronta(store.mj_jogo):
                    store.mj_ajudar(store.mj_jogo)
                store.mj_concluir(store.mj_jogo)
                valor = "fim"
        elif renpy.get_screen("ia_antes_de_escolher"):
            _tela("ia_antes_de_escolher")
        elif renpy.get_screen("joguinhos"):
            # A partida de Joice e a da pausa: o piloto abre e sai sem jogar.
            _tela("joguinhos")
            valor = False
        elif renpy.get_screen("momento_foto"):
            _tela("momento_foto")
        elif renpy.get_screen("momento_contatos"):
            _tela("momento_contatos")
            valor = "leo"
        elif renpy.get_screen("momento_pudim_mesa"):
            _tela("momento_pudim_mesa")
        elif renpy.get_screen("momento_aviso_papel"):
            _tela("momento_aviso_papel")
            valor = "passar" if ap.modo == "ultima" else "tirinha"
        elif renpy.get_screen("co_ensaio_monitor"):
            # Só leitura: o mesmo Return(True) de "Seguir a janela".
            _tela("co_ensaio_monitor")
        elif renpy.get_screen("co_fila_tela"):
            # O mesmo retorno de Voltar, que abre o menu das regras.
            _tela("co_fila_tela")
            valor = ("voltar",)
        elif renpy.get_screen("joice_caderno"):
            _tela("joice_caderno")
        elif renpy.get_screen("versoes_comparar"):
            _tela("versoes_comparar")
        elif any(renpy.get_screen(t) for t in ("pagina_sombra", "pagina_olhos", "pagina_bilhetes", "pagina_painel", "pagina_robo", "atelie_tela", "joice_tintas_tela")):
            # Os jogos têm suíte própria; aqui conta só a passagem pela tela.
            _tela(next(t for t in ("pagina_sombra", "pagina_olhos", "pagina_bilhetes", "pagina_painel", "pagina_robo", "atelie_tela", "joice_tintas_tela") if renpy.get_screen(t)))
        elif renpy.get_screen("ladeira_chao"):
            _tela("ladeira_chao")
            tela = renpy.get_screen("ladeira_chao").scope
            valor = store.ladeira_jogada(tela["tipo"], tela["escolha"], tela["passo"])[2][0][0]
        elif renpy.get_screen("copa_site"):
            _tela("copa_site")
            valor = store.rw_percursos.comando_copa()
        elif renpy.get_screen("ladeira_camera"):
            _tela("ladeira_camera")
        elif renpy.get_screen("robo_tela") or renpy.get_screen("robo_fim"):
            _tela("robo_tela")
            valor = store.rw_robo.jogada()
        elif renpy.get_screen("pagina_joice"):
            _tela("pagina_joice")
        elif renpy.get_screen("joice_previa_projeto"):
            _tela("joice_previa_projeto")
            previa = renpy.get_screen("joice_previa_projeto").scope.get("recorte")
            valor = False if ap.modo == "ultima" else bool(store.joice_previa_confirmar(previa))
        elif renpy.get_screen("universidade_aula"):
            _tela("universidade_aula")
            valor = "adiada"
        elif renpy.get_screen("universidade_apoio"):
            _tela("universidade_apoio")
            renpy.hide_screen("universidade_apoio")
            valor = None
        elif renpy.get_screen("agenda_virada"):
            # Mesmo retorno do botão agenda_virada_comecar; rever e conversar ficam para a suíte da agenda.
            _tela("agenda_virada")
            valor = "comecar"
        elif renpy.get_screen("st_reserva_tela"):
            _tela("st_reserva_tela")
            valor = _reserva()
        elif renpy.get_screen("agenda_semanal"):
            agenda_chamada = renpy.get_screen("agenda_semanal").scope.get("fechar_com_return", False)
            _tela("agenda_semanal")
            if agenda_chamada:
                renpy.end_interaction(True)
            else:
                renpy.hide_screen("agenda_semanal")
            valor = None
        elif renpy.get_screen("im_noite_escolha"):
            _tela("im_noite_escolha")
            valor = "encerrar"
        elif renpy.get_screen("ligacao_tocando"):
            # O mesmo retorno de Atender e de "Agora não".
            _tela("ligacao_tocando")
            valor = ap.modo != "ultima"
            lid = renpy.get_screen("ligacao_tocando").scope["lid"]
            if ((lid == "rafa_s5" and "ligacao_rafa_s5_subiu" in ap.ineditas)
                    or (lid == "vo_s3" and "ligacao_de_volta" in ap.ineditas)):
                valor = False
        elif any(renpy.get_screen(t) for t in ("rafa_granago", "rafa_linha_notebook", "outra_vaga_byebyefumo", "outra_vaga_compasso")):
            _tela(next(t for t in ("rafa_granago", "rafa_linha_notebook", "outra_vaga_byebyefumo", "outra_vaga_compasso") if renpy.get_screen(t)))
        elif renpy.get_screen("im_abertura_cartao"):
            _tela("im_abertura_cartao")
            if ap.mapa == "favores":
                valor = "mapa" if _favores_ofertados(store.im_semana_atual) else "pular"
            else:
                valor = "pular" if ap.mapa == "pular" else "mapa"
        elif renpy.get_screen("im_transicao"):
            _tela("im_transicao")
        elif renpy.get_screen("im_deslocamento"):
            _tela("im_deslocamento")
        elif renpy.get_screen("im_mapa"):
            _tela("im_mapa")
            if _pausar_se_favor():
                return
            valor = _escolher_mapa()
        elif renpy.get_screen("favor_folha"):
            _tela("favor_folha")
            opcoes = renpy.get_screen("favor_folha").scope.get("opcoes", ())
            valor = opcoes[0][0] if opcoes else False
        elif renpy.get_screen("campus_mesa_montagem"):
            _tela("campus_mesa_montagem")
            valor = tuple(renpy.get_screen("campus_mesa_montagem").scope["ordem"])
        elif renpy.get_screen("im_interior"):
            _tela("im_interior")
            if _pausar_se_favor():
                return
            valor = "mapa"
        elif renpy.get_screen("im_resumo"):
            _tela("im_resumo")
        elif renpy.get_screen("im_parada"):
            _tela("im_parada")
        elif renpy.get_screen("planejamento_quadro"):
            _tela("planejamento_quadro")
            valor = _quadro_plano(renpy.get_screen("planejamento_quadro").scope)
        elif renpy.get_screen("escrita_revisao"):
            _tela("escrita_revisao")
            valor = _revisao_escrita()
        elif renpy.get_screen("escrita_input"):
            _tela("escrita_input")
            etapa = renpy.get_screen("escrita_input").scope.get("etapa", 1)
            valor = _texto_escrita(etapa)
        elif renpy.get_screen("curriculo_inicial"):
            # Mesmo retorno do botão "Salvar currículo": os dados passam pela sanitização real.
            _tela("curriculo_inicial")
            if ap.modo == "primeira":
                nome, genero = "Ana", "Feminino"
            elif ap.modo == "ultima":
                nome, genero = "", "Outro"
            else:
                nome = ap.rng.choice(["Bia", "Caio [x]", "{b}Duda", ""])
                genero = ap.rng.choice(["Feminino", "Masculino", "Outro"])
            valor = store.curriculo_sanitizar(nome, genero)
        elif renpy.get_screen("tutorial_passo"):
            # Guia de uso: no modo "primeira" percorre as seis etapas; nos demais, pula.
            _tela("tutorial_passo")
            valor = "proximo" if ap.modo == "primeira" else "pular"
        elif renpy.get_screen("convite_resposta"):
            _tela("convite_resposta")
            valor = True
        elif renpy.get_screen("portal_confirmacao"):
            # Só a candidatura confirmada devolve a rota (o botão Confirmar faz o mesmo Return).
            _tela("portal_confirmacao")
            motivos = [m[0] for m in store.MOTIVOS_ESTAGIO]
            store.motivo_estagio = {"primeira": motivos[0], "ultima": motivos[-1]}.get(ap.modo) or ap.rng.choice(motivos)
            renpy.hide_screen("portal_confirmacao")
            valor = ap.rota
        elif renpy.get_screen("portal_vagas"):
            _tela("portal_vagas")
            valor = None
            renpy.show_screen("portal_confirmacao", rota=ap.rota)
        elif renpy.get_screen("input"):
            _tela("input")
            if ap.modo == "primeira":
                valor = "Ana"
            elif ap.modo == "ultima":
                valor = ""
            else:
                valor = ap.rng.choice(["Bia", "Caio [x]", "{b}Duda", ""])
        elif renpy.get_screen("chat_with_backend"):
            _tela("chat_with_backend")
            valor = _chat()
        elif renpy.get_screen("contacts_screen"):
            _tela("contacts_screen")
            valor = _contatos()
        elif renpy.get_screen("resumo_rota"):
            # Retrospectiva chamada pelo desfecho; os registros são lidos depois, na consulta do quarto.
            _tela("resumo_rota")
        elif renpy.get_screen("notebook_registros"):
            _tela("notebook_registros")
        elif renpy.get_screen("rast_escolher"):
            # Seletor aberto por clique; o piloto liga tudo direto no quadro.
            _tela("rast_escolher")
            renpy.hide_screen("rast_escolher")
            valor = None
        elif renpy.get_screen("rast_quadro"):
            _tela("rast_quadro")
            valor = _rastreabilidade(renpy.get_screen("rast_quadro").scope)
        elif renpy.get_screen("amb_marcar"):
            _tela("amb_marcar")
            valor = _ambiguidade(renpy.get_screen("amb_marcar").scope)

        if valor is not None:
            renpy.end_interaction(valor)

    config.periodic_callbacks.append(_tick)

    # Modo avulso por variável de ambiente.
    _env = os.environ.get("RW_AUTOPILOTO")
    if _env:
        _partes = _env.split(":", 1)
        _forcar = [t for t in os.environ.get("RW_AUTOPILOTO_FORCAR", "").split("|") if t]
        # RW_AUTOPILOTO_JOICE=N: no tempo livre só encontros e favores com Joice, e até N conversas por semana.
        _joice = int(os.environ.get("RW_AUTOPILOTO_JOICE") or -1)
        _novo_estado(_partes[0], _partes[1] if len(_partes) > 1 else "primeira", _forcar,
                     *(("favores", ["jardim_joice:" + e for e in store.FAVORES_JARDIM] + alvos_de(store.FAVORES_COM_JOICE), False, True) if _joice >= 0 else ()))
        ap.celular_joice = max(_joice, 0)
        ap.avulso = True
        config.exception_handler = _exception_handler
