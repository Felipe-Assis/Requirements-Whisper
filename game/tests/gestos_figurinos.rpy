# Prova no motor de que as atuações por roupa aparecem em cena. Desligada por padrão: roda só pelo nome.
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/gestos-figurinos/capturas"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test gestos_figurinos --savedir "<projeto>/.test-saves"
#   ... test gestos_figurinos_favores
# Não rodar junto com outra janela do SDK. O espião lê o que está na tela; não muda estado nem substitui API.

init python in rw_gf:
    import io
    import json
    import os
    import re
    import store
    renpy = store.renpy
    ativo = [False]
    vistos = {}
    # PNG -> até 3 posições de script (arquivo:linha) em que apareceu; imagens por nome ("joice casual_preto_neutral").
    arquivos = {}
    nomes = set()
    contextos = {}
    ENV = os.environ.get("RW_GF_ESPIAO")
    SAIDA = os.environ.get("RW_GF_SAIDA", "X:/dev-tmp/requirements-whisper/gestos-figurinos/evidencia")

    # Arquivos esperados por favor: as chamadas de expressão que entraram nas falas-chave.
    ESPERADO = {
        "mostra": ("helena", ("positive", "thinking", "retorno_thinking", "retorno_positive")),
        "prova": ("helena", ("positive", "folhas_neutral", "folhas_thinking")),
        "portfolio": ("nara", ("positive", "thinking", "retorno_thinking", "retorno_positive")),
        "catalogo": ("sergio", ("positive", "thinking", "retorno_positive", "retorno_thinking")),
        "academia": ("malu", ("mural", "positive", "retorno_positive", "retorno_thinking")),
        "voluntariado": ("aline", ("positive", "thinking", "retorno_thinking", "retorno_positive")),
        "animais": ("bento", ("positive", "thinking", "retorno_neutral", "retorno_thinking")),
    }

    # Pessoas novas: (rota, labels reais). Os labels de retorno só rodam no modo retorno.
    NPC_LABELS = {
        "saude_npc_ivo": ("saude", ["im_saude_mentoria_2", "im_saude_retorno_ivo"]),
        "saude_npc_celia": ("saude", ["im_saude_mentoria_5", "im_saude_retorno_celia"]),
        "saude_npc_recepcao": ("saude", ["im_saude_mentoria_3", "im_saude_s2_observar_ambulatorio", "im_saude_s5_observar_ambulatorio"]),
        "st_npc_joana": ("startup", ["im_startup_mentoria_1", "im_startup_mentoria_2", "im_startup_mentoria_3", "im_startup_mentoria_5",
                                     "im_startup_s6_conversar_st_estudante", "im_startup_s6_observar_cafe"]),
        "st_npc_rayane": ("startup", ["im_startup_mentoria_1", "im_startup_mentoria_2", "im_startup_mentoria_4", "im_startup_mentoria_5",
                                      "im_startup_s4_observar_bandejao", "im_startup_s5_observar_bandejao",
                                      "im_startup_s6_conversar_st_estudante", "im_startup_s6_observar_cafe"]),
        "st_npc_italo": ("startup", ["im_startup_mentoria_4", "im_startup_retorno_italo"]),
    }
    NPC_RODADAS_BASE = [(c, r, l) for c, (r, ls) in sorted(NPC_LABELS.items()) for l in ls if "_retorno_" not in l]
    NPC_RODADAS_RETORNO = [(c, r, l) for c, (r, ls) in sorted(NPC_LABELS.items()) for l in ls]

    def zerar():
        vistos.clear()
        arquivos.clear()
        nomes.clear()
        contextos.clear()

    def _contexto():
        """Cadeia de acesso no momento em que o arquivo aparece: semana, local, custo (energia), escolha do mapa e pilha de labels."""
        c = {"semana": getattr(store, "im_semana_atual", None), "local": getattr(store, "im_local", None),
             "bloco": getattr(store, "im_bloco_atual", None), "energia": getattr(store, "energia_semana", None),
             "minutos": getattr(store, "im_minutos", None), "rota": getattr(store, "chosen_job", None)}
        try:
            ap = store.autopiloto.ap
            if ap.ativo and ap.mapa_escolhas:
                c["acao_do_mapa"] = list(ap.mapa_escolhas[-1])
        except Exception:
            pass
        try:
            c["pilha"] = [str(x) for x in renpy.get_return_stack()[-4:]]
        except Exception:
            pass
        return c

    def ligar():
        zerar()
        ativo[0] = True

    def desligar():
        ativo[0] = False

    def _local():
        try:
            fn, ln = renpy.get_filename_line()
            return "%s:%d" % (fn.replace("\\", "/"), ln)
        except Exception:
            return None

    def na_tela(tag):
        """Arquivos PNG que a tag mostra agora, lidos da árvore de exibição."""
        achados = set()

        def visita(d):
            nome = getattr(d, "filename", None)
            if isinstance(nome, str) and nome.endswith(".png"):
                achados.add(nome.replace("\\", "/"))
        try:
            imagem = renpy.display.core.displayable_by_tag("master", tag)
            if imagem is not None:
                imagem.visit_all(visita)
        except Exception:
            # Imagem ainda sem alvo resolvido: a próxima leitura pega.
            pass
        return achados

    def _nomes(tag):
        achados = set()

        def visita(d):
            nome = getattr(d, "name", None)
            if isinstance(nome, tuple):
                nome = " ".join(nome)
            if isinstance(nome, str) and " " in nome:
                achados.add(nome)
        try:
            imagem = renpy.display.core.displayable_by_tag("master", tag)
            if imagem is not None:
                imagem.visit_all(visita)
        except Exception:
            pass
        return achados

    def agora(npc, estado):
        return "images/characters/%s/%s.png" % (npc, estado) in na_tela("favor_pessoa")

    def espiao():
        if not ativo[0]:
            return
        novo = False
        for tag in renpy.get_showing_tags("master"):
            achados = na_tela(tag)
            if achados:
                vistos.setdefault(tag, set()).update(achados)
                local = _local()
                for png in achados:
                    locais = arquivos.setdefault(png, [])
                    if not locais:
                        novo = True
                        contextos[png] = _contexto()
                    if local and local not in locais and len(locais) < 3:
                        locais.append(local)
            nomes.update(_nomes(tag))
        if ENV and novo:
            salvar_env()

    def faltando(favor):
        npc, estados = ESPERADO[favor]
        todos = vistos.get("favor_pessoa", set())
        return [e for e in estados if "images/characters/%s/%s.png" % (npc, e) not in todos]

    def viu(png):
        return png in arquivos

    def viu_todos(pngs):
        return [p for p in pngs if p not in arquivos]

    def _grava(caminho, dados):
        pasta = os.path.dirname(caminho)
        if pasta and not os.path.isdir(pasta):
            os.makedirs(pasta)
        with io.open(caminho, "w", encoding="utf-8") as f:
            f.write(json.dumps(dados, ensure_ascii=False, indent=1, sort_keys=True))

    def salvar(teste, tipo="cena_real", extra=None):
        """Grava o que o espião viu neste teste. Tipos: cena_real, fixture (mecanismo com arte de teste) ou palco."""
        slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", teste).strip("_")
        _grava("%s/%s.json" % (SAIDA, slug), {"teste": teste, "tipo": tipo, "arquivos": arquivos, "nomes": sorted(nomes), "contextos": contextos, "extra": extra})

    def salvar_env():
        _grava(ENV, {"teste": "percurso avulso do autopiloto", "tipo": "cena_real", "arquivos": arquivos, "nomes": sorted(nomes), "contextos": contextos, "extra": None})

    if ENV:
        ativo[0] = True
    store.config.periodic_callbacks.append(espiao)

# Oito pares que a auditoria marcou como diferença sutil. Cada encontro real mostra as três atuações na mesma roupa.
default rw_gf_caso = None
default rw_gf_id = ""
default rw_gf_etapa = "preparar"
default rw_gf_label = ""

label rw_gf_palco_lorena:
    $ renpy.scene()
    $ renpy.show("bg startup_coworking_tarde")
    show st_qualidade neutral at center_zoom
    st_qualidade "Lorena na roupa original, pose neutra."
    show st_qualidade serious at center_zoom
    st_qualidade "Mesma roupa, expressão séria."
    show st_qualidade positive at center_zoom
    st_qualidade "Mesma roupa, gesto aberto."
    show st_qualidade thinking at center_zoom
    st_qualidade "Mesma roupa, mão no queixo."
    "Fim do palco."
    return

label rw_gf_cena:
    $ im_semana_atual = FAVORES_HISTORIAS[rw_gf_id]["etapas"][0]["semana_min"]
    $ im_minutos = 240
    $ energia_semana = 8
    $ favor_iniciar(rw_gf_id)
    call expression rw_gf_label pass (etapa=rw_gf_etapa)
    "Fim da cena de teste."
    return

testsuite gestos_figurinos:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        python hide:
            renpy._rw_gf_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"

    after testcase:
        run Function(renpy.hide, "favor_pessoa")
        run Function(renpy.hide, "favor_banco")
        $ rw_gf.desligar()
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_gf_prefs
            del renpy._rw_gf_prefs

    # Retornos com roupa própria: neutral, thinking e positive na roupa de retorno, no encontro real, com fonte maior e sem movimento.
    testcase retornos_no_encontro_real:
        parameter indice = [3, 4, 6, 17, 18]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        $ rw_gf_caso = RW_FIGURINOS_CASOS[indice]
        $ rw_figurino_caso = rw_gf_caso
        $ chosen_job = rw_gf_caso["route"]
        $ im_semana_atual = 4
        $ im_local = "cafe"
        $ renpy.scene()
        $ renpy.show("bg " + {"saude": "escritorio_medica", "startup": "startup_coworking_tarde", "corporativo": "central_atendimento_tarde"}[chosen_job])
        run Jump("rw_teste_figurino_encontro")
        advance until eval renpy.showing((rw_gf_caso["id"], "retorno"))
        pause 0.3
        screenshot rw_insp.cap("gestos_" + rw_gf_caso["id"] + "_retorno", maior)
        # Projeto e Leo só mostram o thinking depois da primeira opção do menu; Diego mostra antes do menu.
        if eval indice in (4, 6):
            advance until screen "choice"
            click expression renpy.get_screen("choice").scope["items"][0].caption
        advance until eval renpy.showing((rw_gf_caso["id"], "retorno_thinking"))
        pause 0.3
        screenshot rw_insp.cap("gestos_" + rw_gf_caso["id"] + "_thinking", maior)
        # O Edson também: a resposta dele vem depois da escolha.
        if eval indice in (3, 18):
            advance until screen "choice"
            click expression renpy.get_screen("choice").scope["items"][0].caption
        advance until eval renpy.showing((rw_gf_caso["id"], "retorno_positive"))
        pause 0.3
        screenshot rw_insp.cap("gestos_" + rw_gf_caso["id"] + "_positive", maior)
        assert eval renpy.showing((rw_gf_caso["id"], "retorno_positive"))

    # st_qualidade na roupa original: a pose séria foi a única marcada como sutil.
    testcase lorena_original_quatro_estados:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        run Jump("rw_gf_palco_lorena")
        advance until eval renpy.showing(("st_qualidade", "neutral"))
        pause 0.3
        screenshot rw_insp.cap("gestos_st_qualidade_neutral", maior)
        advance until eval renpy.showing(("st_qualidade", "serious"))
        pause 0.3
        screenshot rw_insp.cap("gestos_st_qualidade_serious", maior)
        advance until eval renpy.showing(("st_qualidade", "positive"))
        pause 0.3
        screenshot rw_insp.cap("gestos_st_qualidade_positive", maior)
        advance until eval renpy.showing(("st_qualidade", "thinking"))
        pause 0.3
        screenshot rw_insp.cap("gestos_st_qualidade_thinking", maior)

    # Antônio sentada: mesmas três roupas de retorno, com o banco como âncora.
    testcase malu_retorno_com_banco:
        parameter estado = ["retorno_neutral", "retorno_positive", "retorno_thinking"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        run Function(renpy.show, "bg", what=bg_cobrir("images/favores/bg/academia_recepcao_tarde.png"))
        run Function(favor_historia_pessoa, "malu", estado)
        run Hide("say")
        assert eval renpy.showing("favor_pessoa") and renpy.showing("favor_banco")
        pause 0.3
        screenshot rw_insp.cap("gestos_malu_" + estado, maior)

    # Falas-chave no começo das histórias, antes de qualquer menu: expressão aparece e volta à neutral.
    testcase fala_chave_visivel:
        parameter caso = [("mostra", "favor_historia_mostra", "helena", "caixa_neutral"), ("portfolio", "favor_historia_portfolio", "nara", "positive"), ("portfolio", "favor_historia_portfolio", "nara", "thinking"), ("catalogo", "favor_historia_catalogo", "sergio", "telefone"), ("catalogo", "favor_historia_catalogo", "sergio", "thinking"), ("academia", "favor_historia_academia", "malu", "positive"), ("voluntariado", "favor_historia_voluntariado", "aline", "faixa")]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ persistent.vida_movimento = not maior
        $ rw_gf_id = caso[0]
        $ rw_gf_label = caso[1]
        $ rw_gf_etapa = "preparar"
        $ rw_gf.ligar()
        $ renpy.scene()
        $ renpy.show("bg campus_sala_dia")
        $ rw_contatos_trocados()
        run Jump("rw_gf_cena")
        advance until eval rw_gf.agora(caso[2], caso[3])
        pause 0.3
        screenshot rw_insp.cap("gestos_fala_" + caso[2] + "_" + caso[3], maior)

# Percurso completo de cada história pelo piloto da suíte de favores, só para ver quais arquivos chegaram à tela.
testsuite gestos_figurinos_favores:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 45
        python hide:
            renpy._rw_gff_prefs = (_preferences.text_cps, _preferences.transitions)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_intro_vista = True
        $ joice_entrada_semana = 1
        $ im_bloco_atual = "principal"
        $ rw_fh_fim = False

    after testcase:
        $ rw_fh_piloto.desligar()
        $ rw_gf.desligar()
        run Hide("favor_aceito_aviso")
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_gff_prefs
            del renpy._rw_gff_prefs

    testcase expressoes_chegam_a_tela:
        parameter favor = ["mostra", "prova", "portfolio", "catalogo", "academia", "voluntariado", "animais"]
        $ chosen_job = "saude"
        $ rw_fh_id = favor
        $ rw_fh_tecnico = (deepcopy(aprendizagem), set(registros), projeto_candidato(), projeto_entrega())
        $ rw_gf.ligar()
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_fh_percurso")
        pause until eval rw_fh_fim timeout 120
        assert eval all(concluida is True for etapa, concluida in rw_fh_resultados)
        assert eval rw_gf.faltando(favor) == []
        $ rw_gf.salvar("favor_" + favor)
        assert eval (aprendizagem, registros, projeto_candidato(), projeto_entrega()) == rw_fh_tecnico

init python in rw_gf:
    def diag(rotulo):
        import io
        with io.open("X:/dev-tmp/requirements-whisper/gestos-figurinos/diag.txt", "a", encoding="utf-8") as f:
            f.write("== %s\n" % rotulo)
            for camada in renpy.config.layers:
                f.write("%s: %s\n" % (camada, renpy.get_showing_tags(camada, sort=True)))

# Diagnóstico curto: o que está nas camadas quando a captura mostra o quarto sem personagem.
testsuite gestos_figurinos_diag:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"

    testcase camadas_na_captura:
        run Function(rw_gf.diag, "antes do jump")
        run Jump("rw_gf_palco_lorena")
        advance until eval renpy.showing(("st_qualidade", "serious"))
        pause 0.3
        run Function(rw_gf.diag, "lorena serious")
        screenshot rw_insp.cap("diag_lorena")


# ---------------------------------------------------------------------------
# Evidência em cenas reais e gates, para as 75 duplas ativas. Cada teste grava o que chegou à tela
# (arquivo PNG e posição de script) em RW_GF_SAIDA; tools/audit_gestos_figurinos.py --importar-evidencia consolida.
# ---------------------------------------------------------------------------
default rw_gf_fim = False
default rw_gf_cid = ""
default rw_gf_modo = "base"
default rw_gf_label_atual = ""
default rw_gf_poi = "bandejao"

init python in rw_gf:
    def esperados(caso):
        """Arquivos das três atuações da roupa alternativa do caso (atributo, _thinking, _positive)."""
        prefixo = caso["attr"].split("_")[0]
        # Com a roupa do dia, a semana 4 só tem as poses neutra e pensativa.
        atributos = ["neutral", "thinking"] if prefixo == "neutral" else [caso["attr"], prefixo + "_thinking", prefixo + "_positive"]
        return [renpy.get_registered_image((caso["id"], a)).filename for a in atributos]

    def verifica_arte_joice():
        """Erros de integração da arte dos looks novos (lista vazia = ok)."""
        import hashlib
        base = renpy.config.basedir
        erros = []

        def sha(caminho):
            with io.open(caminho, "rb") as f:
                return hashlib.sha256(f.read()).hexdigest()
        with io.open(base + "/docs/arte/joice-gestos-extras.json", encoding="utf-8") as f:
            manifesto = json.load(f)
        if manifesto["validation"]["errors"]:
            erros.append("manifesto do produtor traz errors")
        for a in manifesto["assets"]:
            if sha(base + "/" + a["path"]) != a["output_sha256"]:
                erros.append("hash diferente do manifesto: " + a["path"])
        copias = {"docs/arte/sidequests/joice/casual-preto.png": "joice_casual_preto_neutral.png",
                  "docs/arte/sidequests/joice/casual-preto-chiclete.png": "joice_casual_preto_chiclete.png",
                  "docs/arte/sidequests/joice/praia.png": "joice_praia_neutral.png"}
        for origem, destino in copias.items():
            if not os.path.exists(base + "/" + origem):
                erros.append("original apagado: " + origem)
            elif sha(base + "/" + origem) != sha(base + "/game/images/evolucao/figurinos/" + destino):
                erros.append("cópia diferente do original: " + destino)
        # sem alias: todos os gestos dos looks novos são arquivos diferentes entre si e dos looks que já existiam
        todos = [joice_arquivo(l, e) for l, es in store.JOICE_LOOKS_NOVOS.items() for e in es]
        antigos = ["images/characters/joice/%s_%s.png" % (r, e) for r in ("campus", "casa", "passeio", "chuva", "celebracao") for e in ("neutral", "positive", "thinking")]
        hashes = [sha(base + "/game/" + a) for a in todos]
        if len(set(hashes)) != len(hashes):
            erros.append("gestos repetidos entre os looks novos")
        if set(hashes) & set(sha(base + "/game/" + a) for a in antigos):
            erros.append("gesto novo igual a um look antigo")
        return erros

    def joice_arquivo(look, estado):
        return store.joice_look_arquivo(look, estado)

    JOICE_ESPERADOS = ["images/characters/joice/%s_%s.png" % (l, e)
                       for l in ("campus", "casa", "passeio", "chuva", "celebracao") for e in ("neutral", "positive", "thinking")] + [
        "images/characters/joice/campus_caring.png", "images/characters/joice/campus_laugh.png"]

    # Piloto simples: avança as falas e escolhe sempre a opção de índice `indice` (ou a última, se houver menos).
    estado = {"ativo": False, "indice": 0, "passos": 0}

    def piloto_ligar(indice=0):
        estado.update(ativo=True, indice=indice, passos=0)

    def piloto_desligar():
        estado["ativo"] = False

    def piloto_passo():
        if not estado["ativo"] or renpy.context()._menu:
            return
        estado["passos"] += 1
        if estado["passos"] > 1500:
            estado["ativo"] = False
            raise AssertionError("Cena sem término após 1500 interações")
        menu = renpy.get_screen("choice")
        if menu:
            itens = [i for i in menu.scope.get("items", ()) if i.action is not None]
            if itens:
                renpy.end_interaction(itens[min(estado["indice"], len(itens) - 1)].action())
        elif renpy.get_screen("say"):
            renpy.end_interaction(True)

    store.config.periodic_callbacks.append(piloto_passo)

label rw_gf_encontro:
    call rw_teste_figurino_encontro from _rw_gf_encontro
    $ rw_gf_fim = True
    "Fim do encontro de teste."
    return

label rw_gf_npc_label:
    $ im_op = {"poi": rw_gf_poi}
    $ npc_encontros = {}
    if rw_gf_modo == "retorno":
        $ npc_encontro_registrar(rw_gf_cid, 2)
        $ im_semana_atual = 7
    else:
        $ im_semana_atual = 2
    call expression rw_gf_label_atual
    $ rw_gf_fim = True
    "Fim do teste."
    return

label rw_gf_joice_cena:
    call expression rw_gf_label_atual
    $ rw_gf_fim = True
    "Fim da cena de Joice."
    return

# 23 roupas alternativas nos encontros reais: as três atuações têm de aparecer.
testsuite gestos_figurinos_retornos:
    enabled False

    before testcase:
        python hide:
            renpy._rw_gfr_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"

    after testcase:
        $ rw_gf.piloto_desligar()
        $ rw_gf.desligar()
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_gfr_prefs
            del renpy._rw_gfr_prefs

    testcase encontro_real:
        parameter indice = list(range(23))
        $ rw_figurino_caso = RW_FIGURINOS_CASOS[indice]
        $ chosen_job = rw_figurino_caso["route"]
        $ im_semana_atual = 4
        $ im_local = "cafe"
        $ rw_gf_fim = False
        $ rw_gf.ligar()
        $ renpy.scene()
        $ renpy.show("bg " + ("quarto_noite" if indice == 19 else {"saude": "escritorio_medica", "startup": "startup_coworking_tarde", "corporativo": "central_atendimento_tarde"}[chosen_job]))
        run Jump("rw_gf_encontro")
        if eval indice == 19:
            advance until screen "av_documento_tela" timeout 30
            click id "av_documento_voltar"
            pause until not screen "av_documento_tela" timeout 30
            advance until screen "contacts_screen" timeout 30
            click id "contatos_fechar"
            pause until not screen "contacts_screen" timeout 30
        # st_ceo (índice 12) só mostra o thinking na segunda opção do menu; os demais, na primeira.
        $ rw_gf.piloto_ligar(1 if indice == 12 else 0)
        pause until eval rw_gf_fim timeout 90
        assert eval rw_gf_fim
        assert eval rw_gf.viu_todos(rw_gf.esperados(rw_figurino_caso)) == []
        $ rw_gf.salvar("retorno_" + rw_figurino_caso["id"])

# Pessoas novas, nas duas roupas, pelos labels reais e pela regra de retorno (npc_roupa_retorno).
testsuite gestos_figurinos_npcs:
    enabled False

    before testcase:
        python hide:
            renpy._rw_gfn_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"

    after testcase:
        $ rw_fh_piloto.desligar()
        $ rw_gf.desligar()
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_gfn_prefs
            del renpy._rw_gfn_prefs

    testcase primeiro_encontro_roupa_original:
        parameter i = list(range(20))
        assert eval len(rw_gf.NPC_RODADAS_BASE) == 20
        $ rw_gf_cid, rw_gf_rota, rw_gf_label_atual = rw_gf.NPC_RODADAS_BASE[i]
        $ chosen_job = rw_gf_rota
        $ rw_gf_modo = "base"
        $ rw_gf_fim = False
        $ rw_gf.ligar()
        $ renpy.scene()
        $ renpy.show("bg " + {"saude": "escritorio_medica", "startup": "startup_coworking_tarde"}[chosen_job])
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_gf_npc_label")
        pause until eval rw_gf_fim timeout 90
        assert eval rw_gf_fim
        $ rw_gf.salvar("npc_base_%s_%s" % (rw_gf_cid, rw_gf_label_atual))

    testcase encontro_posterior_roupa_de_retorno:
        parameter i = list(range(23))
        assert eval len(rw_gf.NPC_RODADAS_RETORNO) == 23
        $ rw_gf_cid, rw_gf_rota, rw_gf_label_atual = rw_gf.NPC_RODADAS_RETORNO[i]
        $ chosen_job = rw_gf_rota
        $ rw_gf_modo = "retorno"
        $ rw_gf_fim = False
        $ rw_gf.ligar()
        $ renpy.scene()
        $ renpy.show("bg " + {"saude": "escritorio_medica", "startup": "startup_coworking_tarde"}[chosen_job])
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_gf_npc_label")
        pause until eval rw_gf_fim timeout 90
        assert eval rw_gf_fim
        $ rw_gf.salvar("npc_retorno_%s_%s" % (rw_gf_cid, rw_gf_label_atual))

# Joice: os cinco looks de antes pelos oito encontros reais (mapa, convite à casa e rotina) e os dois looks novos com a
# arte real: casual preto no café da semana 2 e praia na praça da semana 7, nas três rotas.
testsuite gestos_figurinos_joice:
    enabled False

    before testcase:
        python hide:
            renpy._rw_gfj_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"

    after testcase:
        $ autopiloto.desligar()
        $ rw_gf.piloto_desligar()
        $ rw_gf.desligar()
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_gfj_prefs
            del renpy._rw_gfj_prefs

    testcase oito_encontros_nas_tres_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter modo = ["primeira", "ultima"]
        $ rw_gf.ligar()
        run Call("rw_joice_oito_semanas", rota, modo)
        pause until eval autopiloto.terminou() timeout 240
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        assert eval set(joice_encontros) == set(range(1, 9))
        # Os gestos dos looks novos aparecem; o café e a praça deixam de usar o passeio, que segue nos favores.
        # No café ela recebe de pé e depois se senta: aparecem as duas poses. O campus também.
        assert eval {"joice casual_preto_neutral", "joice campus_positive", "joice mesa_positive"} <= set(rw_gf.nomes)
        assert eval {"joice cafe_neutral", "joice cafe_positive"} <= set(rw_gf.nomes)
        assert eval {"joice praia_neutral", "joice praia_positive", "joice praia_thinking"} <= set(rw_gf.nomes)
        assert eval not [n for n in rw_gf.nomes if n.startswith("joice passeio_")]
        assert eval rw_gf.viu_todos([joice_look_arquivo("praia", e) for e in JOICE_LOOKS_NOVOS["praia"]]) == []
        $ rw_gf.salvar("joice_oito_encontros_%s_%s" % (rota, modo))

    testcase looks_novos_com_arte_real_sem_alias:
        assert eval rw_gf.verifica_arte_joice() == []
        assert eval JOICE_LOOKS_ATIVOS == set(JOICE_LOOKS_NOVOS)
        assert eval joice_look_arquivo("casual_preto", "thinking") != joice_look_arquivo("casual_preto", "chiclete") and renpy.has_image(("joice", "casual_preto_thinking"))
        assert eval renpy.has_image(("joice", "casual_preto_chiclete")) and renpy.has_image(("joice", "praia_thinking"))

    testcase gates_e_cgs_preservados:
        # Café da semana 2 e praça da semana 7 usam o look novo; o resto da rotina e as CGs ficam como estavam.
        assert eval joice_roupa(2, "joice_cafe") == "casual_preto" and joice_roupa(7, "joice_passeio") == "praia"
        assert eval joice_roupa(2, "joice_campus") == "campus" and joice_roupa(7, "joice_campus") == "campus"
        assert eval [joice_roupa(sem, JOICE_ROTINA[sem]["poi"]) for sem in (1, 3, 4, 5, 6, 8)] == ["campus", "casa", "campus", "chuva", "casa", "celebracao"]
        assert eval favor_joice_roupa(2) == "passeio" and favor_joice_roupa(7) == "passeio" and favor_joice_roupa(8) == "celebracao"
        $ im_semana_atual = 2
        $ im_local = "joice_cafe"
        assert eval joice_sprite("neutral") == "joice casual_preto_neutral" and joice_sprite("thinking") == "joice casual_preto_chiclete" and joice_sprite("positive") == "joice casual_preto_positive"
        $ im_semana_atual = 7
        $ im_local = "joice_passeio"
        assert eval joice_sprite("neutral") == "joice praia_neutral" and joice_sprite("thinking") == "joice praia_thinking" and joice_sprite("positive") == "joice praia_positive"
        # A imagem do favor continua a do passeio nessas semanas (CGs J2 e J3 passeio).
        assert eval favor_joice_imagem("neutral") == "joice passeio_neutral"
        $ im_semana_atual = 8
        $ im_local = "joice_casa"
        assert eval joice_sprite("positive") == "joice celebracao_positive"

label rw_gf_conversa:
    $ im_op = {"poi": rw_gf_poi}
    call expression rw_gf_label_atual
    $ rw_gf_fim = True
    "Fim da conversa de teste."
    return

# Os cinco estados extras das roupas originais (base_positive) ficam em conversas opcionais e num ramo de menu:
# o percurso avulso do autopiloto, que só escolhe a primeira opção, não chega a eles.
testsuite gestos_figurinos_conversas:
    enabled False

    before testcase:
        python hide:
            renpy._rw_gfc_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Function(renpy.scene, "cg")
        $ player_name = "Ana"

    after testcase:
        $ rw_gf.piloto_desligar()
        $ rw_gf.desligar()
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_gfc_prefs
            del renpy._rw_gfc_prefs

    testcase conversa_opcional_da_semana:
        parameter caso = [("im_corporativo_s2_conversar_co_solicitante", "corporativo", 2), ("im_corporativo_s5_conversar_co_supervisora", "corporativo", 5), ("im_startup_s1_conversar_st_ceo", "startup", 1), ("im_startup_s2_conversar_st_estudante", "startup", 2)]
        $ rw_gf_label_atual, chosen_job, im_semana_atual = caso
        $ rw_gf_fim = False
        $ rw_gf.ligar()
        $ renpy.scene()
        $ renpy.show("bg " + {"startup": "startup_coworking_tarde", "corporativo": "central_atendimento_tarde"}[chosen_job])
        $ rw_gf.piloto_ligar(0)
        run Jump("rw_gf_conversa")
        pause until eval rw_gf_fim timeout 60
        assert eval rw_gf_fim
        $ rw_gf.salvar("conversa_" + rw_gf_label_atual)

    # Segunda opção do menu da reunião de gerenciamento: é nela que Lucas aparece na roupa original, sorrindo.
    testcase reuniao_de_gerenciamento_segunda_opcao:
        $ chosen_job = "saude"
        $ rw_gf_label_atual = "scene_16_reuniao_gerenciamento"
        $ rw_gf_fim = False
        $ rw_gf.ligar()
        $ rw_gf.piloto_ligar(1)
        run Jump("rw_gf_conversa")
        pause until eval rw_gf.viu("images/evolucao/figurinos/developer_management_base_positive.png") timeout 60
        assert eval rw_gf.viu("images/evolucao/figurinos/developer_management_base_positive.png")
        $ rw_gf.salvar("cena_scene_16_reuniao_de_gerenciamento_opcao2")

# Estratégia de mapa de quem quer conhecer a equipe: prefere conversar com quem menos ouviu, a Joice primeiro, e só depois
# segue a prioridade padrão. É a mesma escolha que o jogador faz no mapa; nada de flag é ligado por fora.
# Liga só no percurso avulso: RW_GF_MAPA=conversar:<n> (n gira o desempate entre as pessoas).
# Na mesma prioridade máxima, autopiloto.rpy inicializa antes pela ordem dos arquivos.
init 999 python in rw_gf:
    import zlib

    def mapa_conversar(giro):
        ap = store.autopiloto.ap

        def escolher():
            sem = store.im_semana_atual
            ap.voltas_mapa[sem] = ap.voltas_mapa.get(sem, 0) + 1
            if ap.voltas_mapa[sem] > store.autopiloto.LIMITE_VOLTAS_MAPA:
                return "encerrar"
            ops = [o for o in store.im_opcoes(sem) if o["acao"] != "favor"]
            if not ops:
                return "encerrar"
            conversas = [o for o in ops if o["acao"] == "conversar"]
            # RW_GF_ALVOS="1:st_ceo,7:st_qualidade": nessas semanas, conversa com essa pessoa se ela estiver no mapa.
            pedidos = [o for o in conversas if "%s:%s" % (sem, o["alvo"]) in ALVOS]
            if pedidos:
                escolha = pedidos[0]
                ap.mapa_escolhas.append([sem, escolha["poi"], escolha["acao"], escolha["alvo"]])
                return escolha["valor"]
            if conversas:
                feitas = {}
                for e in ap.mapa_escolhas:
                    if e[2] == "conversar":
                        feitas[e[3]] = feitas.get(e[3], 0) + 1
                escolha = min(conversas, key=lambda o: (o["alvo"] != "joice", feitas.get(o["alvo"], 0),
                                                        zlib.crc32(("%s:%s:%s" % (giro, sem, o["alvo"])).encode())))
            else:
                escolha = min(ops, key=lambda o: store.autopiloto.PRIORIDADE_MAPA.index(o["acao"]))
            ap.mapa_escolhas.append([sem, escolha["poi"], escolha["acao"], escolha["alvo"]])
            return escolha["valor"]
        return escolher

    ALVOS = [x for x in os.environ.get("RW_GF_ALVOS", "").split(",") if x]
    _mapa_env = os.environ.get("RW_GF_MAPA", "")
    if _mapa_env.startswith("conversar"):
        store.autopiloto._escolher_mapa = mapa_conversar(_mapa_env.split(":")[-1])

# Favores pelo mapa, como o jogador faz: o piloto joga a campanha até o epílogo e só abre o mapa onde há etapa dos favores
# pedidos (mesma configuração de favores_campanha.matriz_campanha, sem pausa e sem salvar/carregar no meio).
# A: Helena (mostra, prova). B: Nara, Sérgio, Antônio. C: Aline e Bento.
testsuite gestos_figurinos_campanha_favores:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        $ rw_gf.desligar()

    testcase favores_pelo_mapa:
        parameter conjunto = ["A", "B", "C"]
        $ rw_gf.ligar()
        $ autopiloto.ligar("saude", "primeira", forcar=RW_COV_FORCAR, mapa="favores", favores=[a for a in autopiloto.alvos_de(RW_COV_CONJUNTOS[conjunto]) if a not in RW_COV_EXCLUIR.get(conjunto, [])], pausar=False, joice=(conjunto in RW_COV_COM_JOICE))
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        $ rw_gf.salvar("campanha_favores_" + conjunto)

# Favores com Joice pelo mapa: a foto no passeio (09) mostra Joice de passeio, a roupa das CGs J2 e J3, em falas da etapa preparar.
# E: foto e concurso. G: foto combinada no café. H: foto em passeio curto.
testsuite gestos_figurinos_campanha_joice:
    enabled False

    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        $ rw_gf.desligar()

    testcase favores_com_joice_pelo_mapa:
        parameter conjunto = ["E", "G", "H"]
        $ rw_gf.ligar()
        $ autopiloto.ligar("saude", "primeira", forcar=RW_COV_FORCAR, mapa="favores", favores=[a for a in autopiloto.alvos_de(RW_COV_CONJUNTOS[conjunto]) if a not in RW_COV_EXCLUIR.get(conjunto, [])], pausar=False, joice=True)
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        $ rw_gf.salvar("campanha_favores_joice_" + conjunto)
