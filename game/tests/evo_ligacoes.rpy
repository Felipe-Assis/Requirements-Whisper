# Ligações (H12), a Vó (H04), a outra vaga na cozinha (C08) e o print riscado (H09).
label rw_lig_cena(alvo):
    scene bg quarto_noite
    "Antes da cena."
    $ renpy.call(alvo)
    label .fim:
    "Depois da cena."
    return

label rw_lig_celular:
    scene bg quarto_noite
    "Celular no bolso."
    call celular_abrir from rw_lig_celular_abrir
    "Celular guardado."
    return

label rw_lig_volta:
    scene bg cozinha_noite
    "No meio de outra cena."
    call ligacao_de_volta("vo_s3") from rw_lig_volta_ligar
    "Voltou."
    return

# Uma fala e um menu com pergunta, para abrir a mochila de verdade por cima deles.
label rw_lig_historia:
    scene bg cozinha_noite
    show screen inventory_button
    "Fala de antes."
    "Fala do meio."
    menu:
        st_ceo "Pergunta em cima do menu."
        "Seguir":
            pass
    "Fala de depois."
    return

# O fim de uma semana inteiro, com o autopiloto só até o cartão da semana seguinte.
label rw_lig_parada(semana):
    scene bg quarto_noite
    "Antes da cena."
    call im_ponto_parada(semana) from rw_lig_parada_ponto
    $ autopiloto.desligar()
    "Depois da cena."
    return

label rw_lig_nada:
    return

screen rw_lig_quadro(quadro):
    zorder 200
    add quadro align (.5, .5)

init python:
    def rw_lig_preparar(rota="startup", semana=3):
        rw_celular_preparar(rota, semana)
        rw_cel_pessoas(rota)
        store.ligacoes, store.rw_ligacoes, store.rw_conversas = {}, [], {}
        store.momentos_vistos = []
        store.vo_ligacao, store.vo_recado = None, 3
        store.epi_vaga_explorada, store.rafa_almoco_apagado, store.print_equipe = None, False, None
        store.ligacao_em_curso, store.ligacoes_mudaram, store.ligacoes_dias, store.ligacoes_explicadas = None, {}, [], []
        store.vo_parou, store.vo_corte = None, 0
        store.print_rascunho, store.vaga_tela, store.vaga_comparacao, store.rw_notas = None, {}, None, []
        store.encontro_marcado, store.encontros_feitos, store.namoro_estado = None, [], None

    def rw_lig_escrito():
        """O que está desenhado em rw_lig_quadro, mesmo dentro de um Composite."""
        from renpy.text.text import Text
        achados = []
        renpy.get_screen("rw_lig_quadro").visit_all(lambda d: achados.append("".join(str(t) for t in d.text)) if isinstance(d, Text) else None)
        return " | ".join(achados)

    def rw_lig_beta():
        return app_vista("startup", "celular", app_st_lados, None, "beta")

    def rw_lig_joice_aceita():
        return True

    RW_LIG_DIAS = ("segunda", "terca", "quarta", "quinta", "sexta", "sabado", "domingo")

    def rw_lig_passo(semana, dia, hora, minuto):
        renpy._rw_lig_passos.append((semana, RW_LIG_DIAS.index(dia), hora * 60 + minuto))

    def rw_lig_no_label(label, _abnormal):
        # Só as cenas com dia e hora contam; o resto do fim de semana não mostra o relógio.
        if renpy._rw_lig_passos is None:
            return
        if label == "encontro_joice":
            m = store.encontro_marcado
            rw_lig_passo(m["semana"], m["hora"].split("_")[0], *ENCONTRO_HORAS[m["hora"]][1:3])
        elif label == "encontro_ligacao" and store.encontros_feitos:
            m = store.encontros_feitos[-1]
            rw_lig_passo(m["semana"], m["hora"].split("_")[0], store.game_hour, store.game_minute)

    config.label_callbacks.append(rw_lig_no_label)

    # ---------------- todas as chamadas ----------------

    RW_LIG_CHAMADAS = ("chamada_recebida_entrada", "chamada_feita_entrada", "ligacao_toca", "ligacao_ligar")
    # Quem fala por um telefone que não é o de quem joga: o viva-voz da sala, o aparelho de um colega, a videochamada.
    RW_LIG_DE_OUTROS = ("co_16b_incidente", "co_caso_janela", "co_18_implantacao_avaliacao", "scene_17b_")

    def rw_lig_tocou(label, _abnormal):
        """Cada toque, com o dia, contando as chamadas que não vão para Recentes."""
        if label in RW_LIG_CHAMADAS and renpy._rw_lig_toques is not None:
            de = renpy.get_return_stack()[-1]
            renpy._rw_lig_toques.append((ligacao_hoje(), str(de), label.startswith("ligacao_") or ligacao_hoje() in [chamada_dia(c) for c in CHAMADAS]))

    config.label_callbacks.append(rw_lig_tocou)

    def rw_lig_de(de):
        """Quem ligou, pelo ponto de volta: a mesma pessoa tocando de novo não é outra ligação."""
        return "vo" if de.startswith("_lig_vo") else de.replace("_volta", "_toca")

    def rw_lig_dois_no_dia():
        """Os dias com duas pessoas ao telefone, e os dias em que o botão da Vó ainda deixava somar mais uma."""
        faltas, dias = [], {}
        for dia, de, previsto in renpy._rw_lig_toques:
            if dia[1]:
                dias.setdefault(dia, set()).add(rw_lig_de(de))
            if not previsto:
                faltas.append(("fora da tabela", dia, de))
        faltas += [("dois no dia", d, sorted(q)) for d, q in dias.items() if len(q) > 1]
        livres = {(s, d) for s, d, livre in renpy._rw_lig_livres if livre}
        faltas += [("a Vó cabia", d, sorted(q)) for d, q in dias.items() if d in livres and q != {"vo"}]
        faltas += [("dia sem nome", d) for d in livres if d[1] is None]
        return faltas

    def rw_lig_cenas():
        """(as cenas em que o telefone de quem joga toca, as cenas em que alguém fala por um telefone)."""
        import re
        tocam, falam, atual = set(), set(), {}
        for no in renpy.game.script.all_stmts:
            if "/tests/" in no.filename or "/tl/" in no.filename or not "/story/" in no.filename:
                continue
            if isinstance(no, renpy.ast.Label) and isinstance(no.name, str) and not no.name.startswith("_") and "." not in no.name:
                atual[no.filename] = no.name
            elif isinstance(no, renpy.ast.Call) and no.label in RW_LIG_CHAMADAS:
                tocam.add(atual[no.filename])
            elif isinstance(no, renpy.ast.Say) and re.match(r"\((telefone|no telefone|no viva-voz|chamada)\)", no.what or ""):
                falam.add(atual[no.filename])
        return tocam, falam

    def rw_lig_na_tela(trecho):
        """O que está escrito na caixa de fala. _last_say_what não guarda o que saiu por renpy.say."""
        tela = renpy.get_screen("say")
        return bool(tela) and trecho in (tela.scope.get("what") or "")

    def rw_lig_blocos_com_fala():
        """Blocos python com mais de uma instrução que falam ou esperam resposta: repetir um deles repetiria a fala."""
        import re, ast
        return [(no.filename, no.linenumber) for no in renpy.game.script.all_stmts
                if isinstance(no, renpy.ast.Python) and no.filename.startswith("game/") and "/tests/" not in no.filename
                and not isinstance(no, renpy.ast.EarlyPython)
                and re.search(r"^\s*(\S+ = )?renpy\.(say|call_screen|pause|input|display_menu)\(", no.code.source, re.M)
                and not re.search(r"^\s*(def|class) ", no.code.source, re.M) and len(ast.parse(no.code.source.strip()).body) > 1]

    def rw_lig_piloto_ate_o_ponto(label, _abnormal):
        if label == "encontro_ponto" and renpy._rw_lig_ate_o_ponto:
            renpy._rw_lig_ate_o_ponto = False
            autopiloto.desligar()

    config.label_callbacks.append(rw_lig_piloto_ate_o_ponto)

    def rw_lig_encontro_na_4(label, _abnormal):
        """No percurso: ao começar a semana 4, o encontro já está marcado."""
        if renpy._rw_lig_marca and label in ("scene_14_discussao_arquitetura", "st_13_arquitetura", "co_13_arquitetura"):
            hora, renpy._rw_lig_marca = renpy._rw_lig_marca, None
            assert encontro_hora_motivo(hora, 4) is None, hora
            store.joice_conhecida, store.amizade_joice = True, 10
            store.encontro_marcado = {"programa": "cinema" if hora == "sabado_noite" else "praca", "hora": hora, "objeto": "nada", "semana": 4}

    config.label_callbacks.append(rw_lig_encontro_na_4)

    def rw_lig_no_livro(trecho):
        """Se dá para achar a fala no Histórico, de onde ela iria para o livro ou tocaria de novo."""
        return any(trecho in (h.what or "") for h in store._history_list)

    def rw_lig_na_mochila():
        store.item_celular = store.item_mochila = store.item_notebook = store.inventory_enabled = True

    def rw_lig_quantas(trecho):
        """Quantas vezes a fala está no Histórico, contando a que está na tela."""
        return len([h for h in store._history_list if trecho in (h.what or "")])

    def rw_lig_imagens(tela):
        """Os arquivos de imagem desenhados na tela."""
        achados = set()
        renpy.get_screen(tela).visit_all(lambda d: achados.add(getattr(d, "filename", None)))
        return achados

    def rw_lig_amizades():
        return {n: getattr(store, n) for n in dir(store) if n.startswith("amizade_") and isinstance(getattr(store, n), (int, float))}

    def rw_lig_linha(lid):
        return next((l for l in store.rw_ligacoes if l.get("lid") == lid), None)

    class RwLigMenu(object):
        """Classe, e não função local: o jogo salvo no meio do teste precisa guardar o menu."""
        def __init__(self, quais):
            self.quais = quais

        def __call__(self, itens, *args, **kwargs):
            validos = [(r, v) for r, v in itens if v is not None]
            escolha = validos[-1 if self.quais == "ultima" else 0][1]
            if not isinstance(self.quais, str):
                escolha = next((v for t in self.quais for r, v in validos if t in r), escolha)
            return getattr(escolha, "value", escolha)

    def rw_lig_menus(quais):
        """Responde os menus sozinho: a primeira opção, a última ou as da lista, por parte do texto."""
        store.menu = renpy._rw_lig_menu if quais is None else RwLigMenu(quais)

    # O que cada percurso tem de ouvir depois, na cena da rota, por ter atendido ou não.
    RW_LIG_VOLTAS = {
        "startup": ("vo_s3 rafa_s5 lorena_s4 davi_s6 vinicius_s7",
            ("Primeiro, obrigada. Segundo, você ouviu", "pô, eu vi isso no sábado", "uma senhora filma tudo"), ("Oxe, liguei e ninguém atendeu",)),
        "saude": ("vo_s3 rafa_s5 heitor_s4 cesar_s6", ("Dono localizado na quinta ligação",), ("não atendeu",)),
        "corporativo": ("vo_s3 rafa_s5 jorge_s4 edson_s7 ingrid_s8", ("Você atendeu ontem",), ("Liguei para você ontem e ninguém atendeu",)),
    }

    def rw_lig_anotar_fala(event, interact=True, **kwargs):
        if event == "end" and renpy._rw_lig_ditas is not None:
            renpy._rw_lig_ditas.append(renpy.substitute(store._last_say_what or "", translate=False))
            if store.inventory_enabled and vo_espera():
                renpy._rw_lig_livres.append(ligacao_hoje() + (vo_pode_ligar(),))
        # Só as cenas que acertam também a hora; as outras do fim de semana dizem o dia e deixam o relógio parado.
        if (event == "end" and renpy._rw_lig_passos is not None and store.cel_dia and store.cel_dia[1] in RW_LIG_DIAS
                and renpy.get_filename_line()[0].endswith(("story/ligacoes.rpy", "story/vo.rpy", "story/outras_vagas.rpy", "22_um_convite.rpy"))):
            rw_lig_passo(store.cel_dia[0], store.cel_dia[1], store.game_hour, store.game_minute)

    config.all_character_callbacks.append(rw_lig_anotar_fala)

    def rw_lig_conferir(rota, atende):
        """O que faltou ou sobrou neste percurso; lista vazia quando está certo."""
        quais, sim, nao = RW_LIG_VOLTAS[rota]
        tudo, faltas = " | ".join(renpy._rw_lig_ditas), []
        novas = {l for l in store.ligacoes if l != "sonia_s7"}
        if novas != set(quais.split()):
            faltas.append(sorted(novas))
        if len(store.ligacoes) > 5:
            faltas.append("mais de cinco")
        faltas += ["faltou " + t for t in (sim if atende else nao) if t not in tudo]
        faltas += ["sobrou " + t for t in (nao if atende else sim) if t in tudo]
        renpy.log("rw_lig_conferir %s %s: %r %r" % (rota, atende, store.ligacoes, faltas))
        return faltas

init 999 python:
    renpy._rw_lig_menu = store.menu
    renpy._rw_lig_ditas = None
    renpy._rw_lig_livres = []
    renpy._rw_lig_passos = None
    renpy._rw_lig_toques = None
    renpy._rw_lig_marca = None
    renpy._rw_lig_ate_o_ponto = False

testsuite evo_ligacoes:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            _preferences.text_cps = 0
            persistent.texto_maior = False
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_lig_antes = rw_lig_amizades()

    after testcase:
        $ autopiloto.desligar()
        $ renpy._rw_lig_passos = renpy._rw_lig_toques = None
        $ _preferences.afm_enable = False
        $ persistent.texto_maior = False
        $ rw_lig_menus(None)

    # Quem não atende: outra versão, chamada perdida em Recentes, nenhuma amizade mexida.
    testcase agora_nao_em_todas:
        parameter dado = [("rafa_s5", "startup", 5), ("davi_s6", "startup", 6), ("vinicius_s7", "startup", 7), ("lorena_s4", "startup", 4),
                          ("cesar_s6", "saude", 6), ("heitor_s4", "saude", 4), ("vo_s3", "saude", 3),
                          ("jorge_s4", "corporativo", 4), ("edson_s7", "corporativo", 7), ("ingrid_s8", "corporativo", 8)]
        $ rw_lig_preparar(dado[1], dado[2])
        $ rw_lig_antes = rw_lig_amizades()
        run Call("rw_lig_cena", "ligacao_" + dado[0])
        advance until screen "ligacao_tocando"
        assert not screen "ligacao_faixa"
        click id "ligacao_nao"
        advance until "Depois da cena."
        assert eval ligacoes[dado[0]] == "perdida"
        assert eval rw_lig_linha(dado[0])["tipo"] == "perdida" and not rw_lig_linha(dado[0]).get("ouvido")
        # Recentes não conta o motivo antes da história. Rafa, Davi, Vinícius e César já se explicam na própria cena.
        assert eval (ligacao_resumo(dado[0]) == "Tocou, e você não atendeu.") == (dado[0] not in ("rafa_s5", "davi_s6", "vinicius_s7", "cesar_s6"))
        $ ligacao_explicar(dado[0])
        assert eval ligacao_resumo(dado[0]) != "Tocou, e você não atendeu." or dado[0] in ("vo_s3", "edson_s7")
        assert eval rw_lig_amizades() == rw_lig_antes
        # Uma vez por partida.
        run Call("rw_lig_cena", "ligacao_" + dado[0])
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval len([l for l in rw_ligacoes if l.get("lid") == dado[0]]) == 1

    # Atender e ir até o fim: a faixa some e a transcrição fica.
    testcase atender_em_todas:
        parameter dado = [("rafa_s5", "startup", 5), ("davi_s6", "startup", 6), ("vinicius_s7", "startup", 7), ("lorena_s4", "startup", 4),
                          ("cesar_s6", "saude", 6), ("heitor_s4", "saude", 4), ("sonia_s7", "saude", 7),
                          ("vo_s3", "startup", 3), ("vo_s3", "saude", 3), ("vo_s3", "corporativo", 3),
                          ("edson_s7", "corporativo", 7), ("ingrid_s8", "corporativo", 8)]
        parameter opcao = ["primeira", "ultima"]
        $ persistent.texto_maior = opcao == "ultima"
        $ rw_lig_preparar(dado[1], dado[2])
        $ rw_lig_antes = rw_lig_amizades()
        $ rw_lig_menus(opcao)
        run Call("rw_lig_cena", "ligacao_" + dado[0])
        pause until "Antes da cena."
        if eval dado[0] != "sonia_s7":
            advance until screen "ligacao_tocando"
            pause 0.4
            screenshot rw_insp.cap("toca_" + dado[0] + "_" + dado[1], persistent.texto_maior)
            click id "ligacao_atender"
        advance until screen "ligacao_faixa"
        pause 0.5
        # A câmera fica fechada enquanto alguém está na linha.
        assert eval foto_bloqueio() == "ligacao"
        screenshot rw_insp.cap("faixa_" + dado[0] + "_" + dado[1], persistent.texto_maior)
        advance until "Depois da cena."
        assert not screen "ligacao_faixa"
        assert eval ligacao_ouvido is None and foto_bloqueio() != "ligacao"
        assert eval len(rw_lig_linha(dado[0])["ouvido"]) >= 1
        assert eval not any("(" in f[:2] or "[" in f for f in rw_lig_linha(dado[0])["ouvido"])
        assert eval rw_lig_amizades() == rw_lig_antes

    # Jorge não sabe que ligou: Recentes diz só que foi sem querer.
    testcase jorge_sem_transcricao:
        parameter dado = [(["Desligar"], "desligou"), (["Continuar"], "ouviu"), (["?"], "chamou")]
        $ rw_lig_preparar("corporativo", 4)
        $ rw_lig_menus(dado[0])
        run Call("rw_lig_cena", "ligacao_jorge_s4")
        advance until screen "ligacao_tocando"
        click id "ligacao_atender"
        advance until "Contei para eles"
        # A legenda aparece, e nada é recolhido, nem num jogo salvo no meio.
        assert eval ligacao_ouvido is None and not rw_lig_no_livro("Contei para eles")
        run FileSave("rw_lig_j", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_j", confirm=False)
        pause until "Contei para eles"
        assert screen "ligacao_faixa"
        assert eval ligacao_ouvido is None
        if eval dado[1] == "ouviu":
            advance until "Ficou todo mundo quieto"
            run Rollback()
            pause until screen "say"
            assert screen "ligacao_faixa"
        advance until "Depois da cena."
        assert eval ligacoes["jorge_s4"] == dado[1]
        assert eval not rw_lig_linha("jorge_s4").get("ouvido")
        assert eval not any(rw_lig_no_livro(t) for t in ("Contei para eles", "Ficou todo mundo quieto", "não apita", "no bolso", "boa-noite", "Ninguém diz alô"))
        # Desligou: o Histórico volta a guardar.
        advance
        run Call("rw_lig_cena", "rw_lig_nada")
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval rw_lig_no_livro("Antes da cena.")
        assert eval "sem querer" in ligacao_resumo("jorge_s4")

    # Salvar com o telefone tocando e no meio da fala; carregar e voltar uma fala.
    testcase salvar_carregar_e_voltar:
        $ rw_lig_preparar("startup", 5)
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "ligacao_rafa_s5")
        advance until screen "ligacao_tocando"
        run FileSave("rw_lig_a", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_a", confirm=False)
        pause until screen "ligacao_tocando"
        click id "ligacao_atender"
        pause until "Tô ligando da padaria"
        assert screen "ligacao_faixa"
        advance until "Nenhum!"
        assert eval len(ligacao_ouvido) == 1
        run FileSave("rw_lig_b", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_b", confirm=False)
        pause until "Nenhum!"
        assert screen "ligacao_faixa"
        assert eval len(ligacao_ouvido) == 1 and ligacoes["rafa_s5"] == "atendida"
        run Rollback()
        pause until screen "say"
        assert eval len(ligacao_ouvido) == 0
        advance until "Depois da cena."
        assert eval len(rw_lig_linha("rafa_s5")["ouvido"]) == 3
        assert not screen "ligacao_faixa"

    testcase teclado_no_aparelho:
        $ rw_lig_preparar("startup", 5)
        run Call("rw_lig_cena", "ligacao_rafa_s5")
        advance until screen "ligacao_tocando"
        # Nada vem escolhido: Enter sem querer não atende.
        assert eval renpy.display.focus.get_focused() is None or "atender" not in str(renpy.display.focus.get_focused().id)
        run Function(renpy.set_focus, "ligacao_tocando", "ligacao_atender")
        pause 0.3
        keysym "K_RETURN"
        pause until screen "ligacao_faixa"

    # Movimento desligado: a foto não treme e a onda fica parada.
    testcase sem_movimento:
        $ rw_lig_mov, hud_movimento = hud_movimento, (lambda: False)
        $ rw_lig_preparar("startup", 5)
        run Call("rw_lig_cena", "ligacao_rafa_s5")
        advance until screen "ligacao_tocando"
        click id "ligacao_atender"
        pause until screen "ligacao_faixa"
        pause 0.3
        assert screen "ligacao_faixa"
        $ hud_movimento = rw_lig_mov

    # Recentes: hora, resumo e transcrição; e "Ligar de volta" só para a Vó, até a semana 4.
    testcase recentes_e_ligar_de_volta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar("startup", 3)
        $ cel_dia = (3, "domingo")
        run Call("rw_lig_cena", "ligacao_vo_s3")
        advance until screen "ligacao_tocando"
        click id "ligacao_nao"
        advance until "Depois da cena."
        assert eval vo_ligacao == "perdida" and vo_recado == 3 and vo_pode_ligar()
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_contatos"
        pause until screen "app_contatos"
        # A Vó não entra na grade de contatos nem nos laços.
        assert not id "contato_vo"
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        screenshot rw_insp.cap("recentes_vo", maior)
        $ rw_lig_menus("primeira")
        click id "ligacao_ligar"
        advance until screen "ligacao_faixa"
        pause until "Que bom. Deixa eu te perguntar"
        screenshot rw_insp.cap("vo_de_volta", maior)
        # Desligou: volta para os Contatos, de onde a ligação saiu.
        advance until screen "app_contatos"
        assert eval vo_ligacao == "feita" and vo_recado == 0 and not vo_pode_ligar()
        assert eval rw_lig_linha("vo_s3")["tipo"] == "feita" and len(rw_ligacoes) == 1
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        assert not id "ligacao_ligar"
        assert id "ligacao_resumo"
        screenshot rw_insp.cap("recentes_vo_ouvida", maior)

    # "Vó, tenho que ir": dá para retomar de onde parou, e sair de novo guarda o meio.
    testcase vo_no_meio:
        parameter rota = ["startup", "saude", "corporativo"]
        $ rw_lig_preparar(rota, 3)
        $ cel_dia = (3, "domingo")
        $ rw_lig_menus(["tenho que ir"])
        run Call("rw_lig_cena", "ligacao_vo_s3")
        advance until screen "ligacao_tocando"
        click id "ligacao_atender"
        advance until "Depois da cena."
        assert eval vo_ligacao == "meio" and vo_recado == 2 and vo_pode_ligar()
        assert eval vo_parou == "abertura"
        $ rw_lig_uma, rw_lig_corte = list(rw_lig_linha("vo_s3")["ouvido"]), vo_corte
        # Segunda interrupção, já no segundo menu.
        $ rw_lig_menus(["O meu é de anotar gasto", "Acho que não foi ela", "Não é aqui, vó", "tenho que ir"])
        run Call("rw_lig_volta")
        advance until "Onde é que a gente tava"
        advance until "Voltou."
        assert eval vo_ligacao == "meio" and vo_parou == "sistema" and vo_corte > rw_lig_corte
        $ rw_lig_duas = list(rw_lig_linha("vo_s3")["ouvido"])
        assert eval len(rw_ligacoes) == 1
        # A volta final: retoma no segundo menu, com cada fala uma vez só e a despedida no fim.
        $ rw_lig_menus("primeira")
        run Call("rw_lig_volta")
        advance until "Onde é que a gente tava"
        advance until "Voltou."
        assert eval vo_ligacao == "feita" and vo_recado == 0
        $ rw_lig_ouvido = list(rw_lig_linha("vo_s3")["ouvido"])
        assert eval len(rw_ligacoes) == 1 and len(set(rw_lig_ouvido)) == len(rw_lig_ouvido)
        assert eval rw_lig_ouvido[:rw_lig_corte] == rw_lig_uma[:rw_lig_corte] and not set(rw_lig_uma[rw_lig_corte:]) & set(rw_lig_ouvido)
        assert eval rw_lig_ouvido[:vo_corte] == rw_lig_duas[:vo_corte]
        # Já terminou: nem o botão nem o label ligam de novo.
        assert eval not vo_pode_ligar()
        $ rw_lig_antes_vo = list(rw_ligacoes)
        run Call("rw_lig_volta")
        pause until "No meio de outra cena."
        advance
        pause until "Voltou."
        assert not screen "ligacao_faixa"
        assert eval rw_ligacoes == rw_lig_antes_vo
        # Na semana 5 ela já resolveu.
        $ vo_ligacao = "meio"
        $ agenda_semana_atual = 5
        assert eval not vo_pode_ligar()

    # Com alguém na linha, o botão some e o label recusa: a primeira ligação não perde a transcrição.
    testcase uma_ligacao_de_cada_vez:
        $ rw_lig_preparar("startup", 4)
        $ ligacoes, vo_ligacao, contato_vo = {"vo_s3": "perdida"}, "perdida", True
        $ cel_dia = (4, "quinta")
        assert eval vo_pode_ligar()
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "ligacao_lorena_s4")
        advance until screen "ligacao_tocando"
        assert eval not vo_pode_ligar()
        click id "ligacao_atender"
        advance until screen "ligacao_faixa"
        pause until screen "say"
        advance
        pause until screen "say"
        assert eval ligacao_em_curso == "lorena_s4" and not vo_pode_ligar()
        run Call("ligacao_de_volta", "vo_s3")
        pause until screen "say"
        assert eval ligacao_aberta == "lorena_s4" and ligacoes["vo_s3"] == "perdida" and vo_ligacao == "perdida"
        advance until "Depois da cena."
        assert eval ligacao_em_curso is None and vo_pode_ligar()
        assert eval len(rw_lig_linha("lorena_s4")["ouvido"]) >= 1 and rw_lig_linha("vo_s3") is None

    # Pelo botão da mochila: a ligação sai do menu e acontece na história, com voltar e salvar; depois, a mesma fala.
    testcase vo_pela_mochila:
        parameter por = ["recentes", "papo"]
        $ rw_lig_preparar("startup", 3)
        $ rw_lig_na_mochila()
        $ contato_vo, vo_ligacao, cel_dia = True, "perdida", (3, "domingo")
        $ ligacao_anotar("vo_s3", "perdida")
        $ conversa_entregar("vo", "vo_perdida", "vo", "Chamada perdida", lida=True)
        run Jump("rw_lig_historia")
        advance until "Fala do meio."
        click id "hud_mochila"
        pause until screen "inventory_screen"
        assert eval renpy.context_nesting_level() == 1
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        if eval por == "recentes":
            click id "celular_app_contatos"
            pause until screen "app_contatos"
            click id "contatos_aba_recentes"
            pause 0.2
            click id "ligacao_vo_s3"
            pause 0.3
            click id "ligacao_ligar"
        else:
            click id "celular_app_papo"
            pause until screen "app_papo"
            click id "papo_vo"
            pause until screen "chat_with_backend"
            pause 0.3
            click id "chat_ligar"
        pause until "Você procura um canto mais quieto."
        assert eval renpy.context_nesting_level() == 0 and historia_pedido.label is None
        advance until screen "choice"
        click "O meu é de anotar gasto"
        advance until screen "choice"
        assert eval vo_parou == "sistema" and renpy.context_nesting_level() == 0
        run FileSave("rw_lig_m", confirm=False)
        pause 0.3
        # Voltar funciona no meio da ligação.
        run Rollback()
        pause until screen "say"
        run Rollback()
        pause 0.5
        assert eval vo_parou == "abertura" and ligacao_em_curso == "vo_s3"
        # Carregar também cai no segundo menu.
        run FileLoad("rw_lig_m", confirm=False)
        pause until screen "choice"
        assert eval vo_parou == "sistema" and ligacao_em_curso == "vo_s3" and renpy.context_nesting_level() == 0
        assert screen "ligacao_faixa"
        click "tenho que ir"
        advance until "Fala do meio."
        assert not screen "ligacao_faixa"
        assert eval vo_ligacao == "meio" and ligacao_em_curso is None
        assert eval rw_lig_quantas("Fala do meio.") == 1 and rw_lig_quantas("Fala de antes.") == 1
        # Termina pelo outro acesso, agora por cima do menu: a pergunta volta junto.
        advance until screen "choice"
        pause 0.3
        assert eval renpy.get_screen("say") and "Pergunta em cima do menu." in renpy.get_screen("say").scope["what"]
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        if eval por == "papo":
            click id "celular_app_contatos"
            pause until screen "app_contatos"
            click id "contatos_aba_recentes"
            pause 0.2
            click id "ligacao_vo_s3"
            pause 0.3
            click id "ligacao_ligar"
        else:
            click id "celular_app_papo"
            pause until screen "app_papo"
            click id "papo_vo"
            pause until screen "chat_with_backend"
            pause 0.3
            click id "chat_ligar"
        screenshot rw_insp.cap("vo_pela_mochila_" + por, False)
        pause until "Você procura um canto mais quieto."
        $ rw_lig_menus("primeira")
        advance until eval vo_ligacao == "feita"
        $ rw_lig_menus(None)
        advance until screen "choice"
        pause 0.3
        assert eval renpy.get_screen("say") and "Pergunta em cima do menu." in renpy.get_screen("say").scope["what"]
        assert eval rw_lig_quantas("Pergunta em cima do menu.") == 1
        assert eval len(rw_ligacoes) == 1 and ligacao_em_curso is None and renpy.context_nesting_level() == 0
        click "Seguir"
        pause until "Fala de depois."


    # Com o avanço automático ligado, a mochila segura a fala; a ligação anda sozinha e a volta cai na mesma fala.
    testcase vo_com_avanco_automatico:
        $ rw_lig_preparar("startup", 3)
        $ rw_lig_na_mochila()
        $ contato_vo, vo_ligacao, cel_dia = True, "perdida", (3, "domingo")
        $ ligacao_anotar("vo_s3", "perdida")
        run Jump("rw_lig_historia")
        advance until "Fala do meio."
        pause 0.6
        $ _preferences.afm_time, _preferences.afm_enable = 12, True
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        pause 4.0
        assert screen "celular_inicio"
        assert eval renpy.context_nesting_level() > 0 and "Fala do meio." in _last_say_what
        click id "celular_app_contatos"
        pause until screen "app_contatos"
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        click id "ligacao_ligar"
        # Daqui em diante, nenhum clique além das escolhas.
        pause until screen "choice"
        assert eval ligacao_em_curso == "vo_s3" and renpy.context_nesting_level() == 0
        click "O meu é de anotar gasto"
        pause until eval vo_parou == "sistema" and renpy.get_screen("choice")
        click "tenho que ir"
        pause until eval ligacao_em_curso is None and "Fala do meio." in _last_say_what
        assert eval rw_lig_quantas("Fala do meio.") == 1
        pause until screen "choice"
        assert eval "Pergunta em cima do menu." in renpy.get_screen("say").scope["what"]
        assert eval rw_lig_quantas("Fala do meio.") == 1 and vo_ligacao == "meio"

    # As duas falas da Ladeira: o print pedido na primeira começa nela. Voltar ou carregar outro jogo não o traz de volta.
    testcase print_na_ladeira:
        parameter saida = ["fechar", "voltar", "carregar", "carregar_do_menu"]
        $ rw_lig_preparar("startup", 3)
        $ rw_lig_na_mochila()
        $ rw_app_uso, st_viu_duplicado, ladeira_chegou = {}, True, True
        $ renpy.show_screen("inventory_button")
        run Call("rw_lig_cena", "cidade_visita_favor_ladeira_largo")
        pause until "Antes da cena."
        run FileSave("rw_lig_l", confirm=False)
        pause 0.3
        advance until eval any(rw_lig_na_tela(c) for p in LADEIRA_COISAS.values() for c in p)
        $ renpy._rw_lig_vistas = ladeira_observacoes()
        pause 0.6
        if eval saida == "carregar_do_menu":
            click id "hud_mochila"
            pause until screen "inventory_screen"
            $ historia_pedir("print_na_historia", "celular", "granago", None)
            assert eval historia_pedido.label == "print_na_historia"
            run FileLoad("rw_lig_l", confirm=False)
        else:
            click id "hud_mochila"
            pause until screen "inventory_screen"
            run Function(renpy.set_focus, "inventory_screen", "inv_celular")
            keysym "K_RETURN"
            pause until screen "celular_inicio"
            click id "celular_app_granago"
            pause until screen "app_empresa"
            pause 0.3
            click id "app_momento_1"
            pause 0.3
            click id "print_tirar"
            pause until screen "print_riscado"
            pause 0.5
            # Já na história, e ainda na primeira das duas: ela sai do Histórico porque vai se repetir.
            assert eval renpy.context_nesting_level() == 0 and historia_pedido.label is None
            assert eval rw_lig_quantas(renpy._rw_lig_vistas[0]) == rw_lig_quantas(renpy._rw_lig_vistas[1]) == 0
            if eval saida == "voltar":
                run Rollback()
            elif eval saida == "carregar":
                run FileLoad("rw_lig_l", confirm=False)
            else:
                click id "print_nao"
                pause 0.3
                keysym "K_ESCAPE"
        pause until not screen "app_empresa"
        pause until not screen "print_riscado"
        assert eval renpy.context_nesting_level() == 0 and historia_pedido.label is None and print_rascunho is None
        if eval saida.startswith("carregar"):
            pause until "Antes da cena."
        elif eval saida == "fechar":
            pause until eval rw_lig_na_tela(renpy._rw_lig_vistas[0])
        $ print("rw_lig_blocos %r" % rw_lig_blocos_com_fala())
        advance until eval rw_lig_na_tela(renpy._rw_lig_vistas[1])
        assert not screen "print_riscado"
        assert not screen "app_empresa"
        assert eval rw_lig_quantas(renpy._rw_lig_vistas[0]) == 1 and rw_lig_quantas(renpy._rw_lig_vistas[1]) == 1
        assert eval rw_lig_blocos_com_fala() == []

    # Toda cena em que o telefone de quem joga toca está em LIGACOES ou em CHAMADAS.
    testcase toda_chamada_tem_dia:
        $ rw_lig_tocam, rw_lig_falam = rw_lig_cenas()
        $ rw_lig_tabela = {c["label"] for c in CHAMADAS.values()}
        $ print("rw_lig_tocam %r\nrw_lig_falam %r" % (sorted(rw_lig_tocam), sorted(rw_lig_falam)))
        $ rw_lig_suas = tuple("ligacao_" + l for l in LIGACOES) + ("ligacao_de_volta", "vo_conversa")
        assert eval {l for l in rw_lig_tocam if not l.startswith(rw_lig_suas)} == rw_lig_tabela
        assert eval {l for l in rw_lig_falam - rw_lig_tabela if not l.startswith(rw_lig_suas + RW_LIG_DE_OUTROS)} == set()

    # O dia de cada chamada fora de LIGACOES é dela antes de tocar: o botão da Vó já não liga.
    testcase dia_reservado_antes_de_tocar:
        parameter dado = [("startup", "joice_st_s3", 3), ("saude", "joice_sa_s5", 5), ("startup", "tomas_copa", 5), ("saude", "tomas_copa", 5),
                          ("corporativo", "tomas_copa", 5), ("startup", "joice_encontro", 4), ("saude", "joice_encontro", 4), ("corporativo", "joice_encontro", 4)]
        $ rw_lig_preparar(dado[0], dado[2])
        $ contato_vo, vo_ligacao, joice_conhecida, joice_celular, gente_copa = True, "perdida", dado[1] != "tomas_copa", {}, {}
        $ rw_lig_na, gente_na_copa = gente_na_copa, rw_lig_joice_aceita
        $ rw_lig_feito = {"programa": "cinema", "hora": "sabado_noite", "objeto": "nada", "semana": 4, "fim": "namoro", "lembrancas": []}
        # Encontro no domingo da 4: na 5 a Vó ainda espera. Depois do sim, encontro_marcado já é None.
        $ encontros_feitos = [rw_lig_feito if dado[1] == "joice_encontro" else dict(rw_lig_feito, hora="domingo_manha")]
        $ namoro_estado = "namoro"
        $ rw_lig_data = chamada_dia(dado[1])
        assert eval rw_lig_data and rw_lig_data[0] == dado[2] and ligacoes_dias == []
        $ cel_dia = rw_lig_data
        assert eval ligacao_hoje() == rw_lig_data and vo_espera() and not vo_pode_ligar()
        # Num dia que a história não diz, também não: pode ser esse mesmo.
        $ cel_dia = (dado[2], None)
        assert eval vo_espera() and not vo_pode_ligar()
        # Num dia sem dono, dá.
        $ cel_dia = (dado[2], "terca")
        assert eval vo_pode_ligar()
        $ gente_na_copa = rw_lig_na

    # Depois do sim, no ponto: o celular está na mão, mas a noite é de Joice, que ainda vai ligar.
    testcase vo_no_ponto_de_onibus:
        parameter rota = ["startup", "saude"]
        $ rw_lig_preparar(rota, 4)
        $ rw_lig_na_mochila()
        $ rw_lig_aceita, encontro_joice_aceita = encontro_joice_aceita, rw_lig_joice_aceita
        $ joice_conhecida, joice_projetos, amizade_joice = True, {}, 10
        $ contato_vo, vo_ligacao, agenda_semana_atual, cel_dia = True, "perdida", 3, (3, "domingo")
        $ ligacao_anotar("vo_s3", "perdida")
        $ agenda_semana_atual, cel_dia = 4, (4, "sabado")
        $ encontro_marcado = {"programa": "cinema", "hora": "sabado_noite", "objeto": "nada", "semana": 4}
        $ renpy.show_screen("inventory_button")
        $ renpy._rw_lig_toques, renpy._rw_lig_livres = [], []
        $ autopiloto.ligar(rota, "primeira", forcar=["Quero namorar você."], mapa="pular")
        $ renpy._rw_lig_ate_o_ponto = True
        run Call("rw_lig_cena", "encontro_joice")
        pause until "O ponto está vazio" timeout 120
        assert eval namoro_estado == "namoro"
        $ encontro_joice_aceita = rw_lig_aceita
        assert eval encontro_marcado is None and ligacao_hoje() == (4, "sabado")
        pause 0.6
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        click id "celular_app_contatos"
        pause until screen "app_contatos"
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        assert id "ligacao_outro_dia"
        assert not id "ligacao_ligar"
        screenshot rw_insp.cap("vo_no_ponto_" + rota, False)
        keysym "K_ESCAPE"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until eval renpy.context_nesting_level() == 0
        pause 0.3
        pause until "O ponto está vazio"
        # Com o ponteiro na mochila, o avanço não chega à fala.
        move pos (900, 600)
        $ rw_lig_menus("primeira")
        advance until "Depois da cena." timeout 90
        assert eval len(renpy._rw_lig_toques) == 1 and renpy._rw_lig_toques[0][0] == (4, "sabado")
        assert eval rw_lig_dois_no_dia() == []
        $ cel_dia = (4, "domingo")
        assert eval vo_pode_ligar()

    # Sexta da semana 5, às 9h08: a impressora do ateliê ainda vai tocar à tarde.
    testcase vo_na_manha_da_impressora:
        parameter conhece = [True, False]
        $ rw_lig_preparar("saude", 5)
        $ rw_lig_na_mochila()
        $ joice_conhecida, joice_celular = conhece, {}
        $ contato_vo, vo_ligacao, agenda_semana_atual, cel_dia = True, "perdida", 3, (3, "domingo")
        $ ligacao_anotar("vo_s3", "perdida")
        $ agenda_semana_atual = 5
        $ encontros_feitos = [{"programa": "praca", "hora": "domingo_manha", "objeto": "nada", "semana": 4, "fim": "calma", "lembrancas": []}]
        $ renpy.show_screen("inventory_button")
        $ renpy._rw_lig_toques, renpy._rw_lig_livres = [], []
        run Call("rw_lig_cena", "scene_16_reuniao_gerenciamento")
        advance until "Pouco depois das nove"
        assert eval ligacao_hoje() == (5, "sexta") and (game_hour, game_minute) == (9, 8)
        pause 0.6
        click id "hud_mochila"
        pause until screen "inventory_screen"
        run Function(renpy.set_focus, "inventory_screen", "inv_celular")
        keysym "K_RETURN"
        pause until screen "celular_inicio"
        click id "celular_app_contatos"
        pause until screen "app_contatos"
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        if eval conhece:
            assert id "ligacao_outro_dia"
            assert not id "ligacao_ligar"
            screenshot rw_insp.cap("vo_na_impressora", False)
        else:
            # Sem Joice, ninguém mais liga nessa sexta.
            assert id "ligacao_ligar"
        keysym "K_ESCAPE"
        pause until screen "celular_inicio"
        click id "celular_guardar"
        pause until eval renpy.context_nesting_level() == 0
        pause 0.3
        pause until "Pouco depois das nove"
        # O quadro da reunião fica com o piloto.
        $ renpy._rw_lig_ditas = []
        $ autopiloto.ligar("saude", "primeira")
        pause until eval any("A reunião termina" in d for d in renpy._rw_lig_ditas) timeout 120
        $ autopiloto.desligar()
        $ renpy._rw_lig_ditas = None
        assert eval [t[0] for t in renpy._rw_lig_toques] == ([(5, "sexta")] if conhece else [])
        assert eval rw_lig_dois_no_dia() == []

    # Um dia, uma ligação, nos dois sentidos: quem liga na sexta e o encontro marcado reservam o dia antes de tocar.
    testcase dia_de_cada_um:
        parameter dado = [("startup", "lorena_s4"), ("saude", "heitor_s4"), ("corporativo", "jorge_s4")]
        $ rw_lig_preparar(dado[0], 4)
        $ contato_vo, vo_ligacao, vo_parou, cel_dia = True, "meio", "abertura", (3, "domingo")
        $ agenda_semana_atual = 3
        $ ligacao_anotar("vo_s3", "perdida")
        # No mesmo dia em que ela ligou, continuar pode.
        assert eval vo_pode_ligar()
        $ agenda_semana_atual, cel_dia = 4, (4, "sexta")
        assert eval vo_espera() and not vo_pode_ligar()
        $ rw_lig_menus("primeira")
        run Call("rw_lig_volta")
        pause until "No meio de outra cena."
        advance
        pause until "Voltou."
        assert eval vo_ligacao == "meio" and (4, "sexta") not in ligacoes_dias
        # O botão dá lugar ao aviso, sem perder a conversa.
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        pause 0.3
        # No Corporativo, o aplicativo dos Contatos se chama Ligações.
        run Function(renpy.set_focus, "celular_inicio", "celular_app_" + ("ligacoes" if dado[0] == "corporativo" else "contatos"))
        keysym "K_RETURN"
        pause until screen "app_contatos"
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        assert id "ligacao_outro_dia"
        assert not id "ligacao_ligar"
        screenshot rw_insp.cap("recentes_outro_dia_" + dado[0], False)
        # Depois que a ligação fixa tocou, a sexta continua dela.
        $ ligacao_anotar(dado[1], "atendida")
        assert eval not vo_pode_ligar()
        $ cel_dia = (4, "sabado")
        assert eval vo_pode_ligar()
        # Encontro marcado no sábado: o dia é de Joice. No domingo dá.
        $ encontro_marcado = {"programa": "praca", "hora": "sabado_tarde", "objeto": "nada", "semana": 4}
        assert eval vo_espera() and not vo_pode_ligar()
        $ cel_dia = (4, "domingo")
        assert eval vo_pode_ligar()
        # Encontro no domingo da 4: a conversa espera até a 5.
        $ encontro_marcado = {"programa": "praca", "hora": "domingo_manha", "objeto": "nada", "semana": 4}
        assert eval vo_espera() and not vo_pode_ligar()
        $ agenda_semana_atual, cel_dia = 5, (5, "quarta")
        assert eval vo_pode_ligar()
        # No outro sentido: quem liga para a Vó no fim de semana não marca o encontro para o mesmo dia.
        $ rw_lig_dia, rw_lig_outro = ("domingo", "sabado") if dado[0] == "saude" else ("sabado", "domingo")
        $ encontro_marcado, agenda_semana_atual, cel_dia = None, 4, (4, rw_lig_dia)
        $ rw_lig_antes = [h for h in ENCONTRO_HORAS if encontro_hora_motivo(h, 4) is None]
        assert eval any(h.startswith(rw_lig_dia) for h in rw_lig_antes)
        run Call("rw_lig_volta")
        advance until "Voltou."
        assert eval vo_ligacao == "feita" and (4, rw_lig_dia) in ligacoes_dias
        assert eval [h for h in ENCONTRO_HORAS if encontro_hora_motivo(h, 4) is None] == [h for h in rw_lig_antes if not h.startswith(rw_lig_dia)]
        assert eval len({(l["semana"], l["dia"]) for l in rw_ligacoes}) == len(rw_ligacoes) == 2

    # Recentes não mostra o rosto de um número desconhecido antes de Rafa contar que era ele.
    testcase rosto_do_numero_desconhecido:
        $ rw_lig_preparar("startup", 5)
        $ ligacao_anotar("rafa_s5", "perdida")
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_contatos"
        pause until screen "app_contatos"
        click id "contatos_aba_recentes"
        pause 0.3
        assert "Número desconhecido"
        assert eval AMIGOS_DATA["npc_roommate"]["portrait"] not in rw_lig_imagens("app_contatos")
        screenshot rw_insp.cap("recentes_desconhecido", False)
        $ ligacao_explicar("rafa_s5")
        # O estado mudou por fora: a tela só se refaz quando a interação recomeça.
        run Function(renpy.restart_interaction)
        pause 0.5
        assert eval AMIGOS_DATA["npc_roommate"]["portrait"] in rw_lig_imagens("app_contatos")

    # A ficha diz 19h20. Mais tarde do que isso, Recentes mostra a hora em que vocês ligaram.
    testcase hora_da_sonia:
        parameter hora = [((19, 10), "19:20"), ((19, 45), "19:45")]
        $ rw_lig_preparar("saude", 7)
        $ game_hour, game_minute = hora[0]
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "ligacao_sonia_s7")
        advance until "Depois da cena."
        assert eval rw_lig_linha("sonia_s7")["hora"] == hora[1] == "%02d:%02d" % (game_hour, game_minute)

    # Quem Vinícius acabou de chamar pessoalmente não ouve "Oi!" de novo.
    testcase vinicius_nao_cumprimenta_duas_vezes:
        parameter ao_vivo = [True, False]
        $ rw_lig_preparar("startup", 7)
        $ st_loja_ao_vivo = ao_vivo
        run Jump("encontro_vinicius_briga")
        advance until "É o texto da loja"
        assert eval renpy.substitute(_last_say_what).startswith("Oi!") != ao_vivo

    # "Você ligou" mostra a hora e a semana em que você ligou, e não as da chamada perdida.
    testcase hora_do_retorno:
        $ rw_lig_preparar("startup", 3)
        run Call("rw_lig_cena", "ligacao_vo_s3")
        advance until screen "ligacao_tocando"
        click id "ligacao_nao"
        advance until "Depois da cena."
        assert eval (rw_lig_linha("vo_s3")["semana"], rw_lig_linha("vo_s3")["hora"]) == (3, "10:05")
        $ agenda_semana_atual, cel_dia = 4, (4, "quinta")
        $ game_hour, game_minute = 18, 20
        $ rw_lig_menus("primeira")
        run Call("rw_lig_volta")
        advance until "Voltou."
        assert eval (rw_lig_linha("vo_s3")["semana"], rw_lig_linha("vo_s3")["hora"], rw_lig_linha("vo_s3")["dia"]) == (4, "18:20", "quinta")
        assert eval rw_lig_linha("vo_s3")["tipo"] == "feita" and len(rw_ligacoes) == 1

    # Encontro com Joice no dia da ligação: a ligação cede o dia, o encontro fica e o relógio não volta.
    testcase dia_do_encontro:
        parameter dado = [("startup", 6, "praca", "sabado_tarde", "davi_s6", (6, "domingo", (7, 20))),
                          ("startup", 7, "praca", "domingo_manha", "vinicius_s7", (8, "segunda", (7, 30))),
                          ("startup", 7, "cinema", "sabado_noite", "vinicius_s7", (7, "domingo", (20, 30))),
                          ("saude", 3, "praca", "domingo_manha", "vo_s3", (4, "segunda", (8, 5))),
                          ("corporativo", 5, "praca", "domingo_manha", "rafa_s5", (6, "segunda", (7, 0))),
                          ("saude", 6, "praca", "domingo_manha", "cesar_s6", (7, "segunda", (19, 0))),
                          ("saude", 7, "cinema", "sabado_noite", None, None)]
        $ rw_lig_preparar(dado[0], dado[1])
        $ rw_lig_aceita, encontro_joice_aceita = encontro_joice_aceita, rw_lig_joice_aceita
        $ joice_conhecida, joice_projetos, amizade_joice = True, {}, 10
        $ encontro_marcado = {"programa": dado[2], "hora": dado[3], "objeto": "nada", "semana": dado[1]}
        $ autopiloto.ligar(dado[0], "primeira", forcar=["Quero namorar você."], mapa="pular")
        $ renpy._rw_lig_passos = []
        run Call("rw_lig_parada", dado[1])
        pause until "Depois da cena." timeout 240
        $ encontro_joice_aceita = rw_lig_aceita
        assert eval autopiloto.ap.erros == []
        assert eval len(encontros_feitos) == 1 and namoro_estado == "namoro"
        assert eval renpy._rw_lig_passos == sorted(renpy._rw_lig_passos)
        # O encontro e a ligação estão entre os passos: a ordem acima não passa por falta do que olhar.
        assert eval (dado[1], RW_LIG_DIAS.index(dado[3].split("_")[0])) in [p[:2] for p in renpy._rw_lig_passos]
        assert eval not dado[4] or (dado[5][0], RW_LIG_DIAS.index(dado[5][1])) in [p[:2] for p in renpy._rw_lig_passos]
        if eval dado[4]:
            assert eval dado[4] in ligacoes and ligacao_data(dado[4]) == dado[5]
            assert eval dado[5][:2] in ligacoes_dias and (dado[1], dado[3].split("_")[0]) in ligacoes_dias
        # Um dia, uma ligação: a de Joice e as que ficaram em Recentes.
        $ rw_lig_dias = [(l["semana"], l["dia"]) for l in rw_ligacoes if l.get("lid")] + [(dado[1], dado[3].split("_")[0])]
        assert eval len(set(rw_lig_dias)) == len(rw_lig_dias)
        if eval dado[1] == 7:
            assert eval epi_vaga_explorada

    # Quem já falou com Davi no sábado cedo não marca o encontro para o mesmo sábado.
    testcase sabado_ja_tocou:
        $ rw_lig_preparar("startup", 6)
        $ joice_conhecida, joice_projetos, amizade_joice = True, {}, 10
        $ ligacao_dia_marcar(6, "sabado")
        assert eval all(m for h, m in encontro_horas("praca") if h.startswith("sabado"))
        assert eval any(m is None for h, m in encontro_horas("praca") if h.startswith("domingo"))

    # O Papo da Vó: a mensagem da gaveta, o mamoeiro e o recado da semana 8. Só o visto quando ela não escreve de volta.
    testcase vo_no_papo:
        parameter dado = [("startup", 0), ("startup", 1), ("saude", 1), ("corporativo", 3)]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar(dado[0], 2)
        $ contato_vo = True
        $ rw_lig_antes = rw_lig_amizades()
        run Call("rw_lig_cena", "vo_audio_s2")
        advance until "Depois da cena."
        assert eval [o["texto"] for o in vo_respostas()] == ["E os mamões?", "Que bom, vó!"]
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id "papo_vo"
        pause until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("papo_vo_s2_" + dado[0] + str(dado[1]), maior)
        $ chat_roteiro_escolher("vo", "recado_vo_s2", "vo_1")
        pause 0.3
        assert eval chat_roteiro_pendente("vo") is None and conversa_mensagens("vo")[-1]["autor"] == "user"
        assert eval vo_respostas() == []
        $ vo_recado = dado[1]
        $ agenda_semana_atual = 8
        run Call("rw_lig_cena", "vo_recado_s8")
        advance until screen "recado_aviso"
        pause 0.3
        screenshot rw_insp.cap("recado_vo_s8_" + dado[0] + str(dado[1]), maior)
        click id "recado_depois"
        advance until "Depois da cena."
        assert eval len(vo_respostas()) == 3
        $ chat_roteiro_escolher("vo", "recado_vo_%s_%d" % dado, "vo_coracao")
        assert eval conversa_mensagens("vo")[-1]["texto"] == "❤️" and vo_respostas() == []
        assert eval rw_lig_amizades() == rw_lig_antes

    # A cozinha: Rafa mostra o app, a pessoa mexe, a linha vai para Notas e o recado vem no domingo.
    testcase cozinha_granago:
        parameter rota = ["saude", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar(rota, 7)
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        advance until screen "rafa_granago"
        pause 0.4
        screenshot rw_insp.cap("rafa_app_" + rota, maior)
        assert eval epi_vaga_explorada == "startup"
        click id "app_excluir_RF-1"
        pause 0.3
        screenshot rw_insp.cap("rafa_pergunta_" + rota, maior)
        # Salvar com a pergunta aberta: ela volta aberta.
        run FileSave("rw_lig_c", confirm=False)
        pause 0.3
        click id "app_cancelar"
        pause 0.2
        assert eval rafa_almocos() == 2
        run FileLoad("rw_lig_c", confirm=False)
        pause until screen "rafa_granago"
        pause 0.3
        assert eval rafa_vista()["uso"]["pendente"]
        assert id "app_confirmar"
        click id "app_cancelar"
        pause 0.2
        # É a demonstração da tabela de versões, e não o beta da loja.
        assert eval rafa_vista()["fase"] == rw_fase_produto("startup", 7) and rafa_vista()["fase"]["selo"] == "Demonstração"
        click id "app_excluir_RF-1"
        pause 0.2
        click id "app_confirmar"
        pause 0.2
        assert eval rafa_almocos() == 1
        # Tocar em outro gasto não traz de volta "dois almoços".
        assert eval "Dois almoços" not in rafa_fala(dict(rafa_vista()["uso"], aviso=None))
        click id "app_desfazer"
        pause 0.2
        assert eval rafa_almocos() == 2
        click id "app_excluir_RF-2"
        pause 0.2
        click id "app_confirmar"
        pause 0.2
        click id "rafa_devolver"
        advance until screen "rafa_linha_notebook"
        pause 0.4
        screenshot rw_insp.cap("rafa_linha_" + rota, maior)
        click id "rafa_linha_guardar"
        advance until "Depois da cena."
        assert eval len(rw_notas) == 1 and rafa_almoco_apagado
        # A mesma comparação se relê no notebook.
        assert eval vaga_comparacao["viu"] == ("pergunta",)
        assert eval "dois almoços" not in notebook_documento("vaga_doc_comparacao")["corpo"] and "apagar um dos almoços" in notebook_documento("vaga_doc_comparacao")["corpo"]
        assert eval epi_outra_vaga()["rota"] == "startup" and epi_outra_vaga()["visto"]
        run Call("rw_lig_cena", "recado_rafa_almoco")
        advance until screen "recado_aviso"
        click id "recado_depois"
        advance until "Depois da cena."
        assert eval [o["id"] for o in recado_respostas("npc_roommate")] == ["planilha", "almoca"]

    # Só olhou, sem abrir a pergunta: a comparação aparece do mesmo jeito. Quem deixa para lá não guarda em lugar nenhum.
    testcase cozinha_so_olhou:
        parameter rota = ["saude", "corporativo"]
        parameter guarda = [True, False]
        $ rw_lig_preparar(rota, 7)
        $ rw_app_uso = {}
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        advance until screen "rafa_granago"
        click id "rafa_devolver"
        advance until screen "rafa_linha_notebook"
        pause 0.3
        screenshot rw_insp.cap("rafa_linha_so_olhou_" + rota, False)
        if eval guarda:
            click id "rafa_linha_guardar"
        else:
            click id "rafa_linha_deixar"
        advance until "Depois da cena."
        assert eval (len(rw_notas) == 1) == guarda and (notebook_documento("vaga_doc_comparacao") is not None) == guarda

    testcase cozinha_recusa:
        parameter rota = ["startup", "saude", "corporativo"]
        $ rw_lig_preparar(rota, 7)
        $ rw_lig_menus("ultima")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval epi_vaga_explorada is None and not rafa_almoco_apagado
        # O convite do epílogo segue com a vaga de sempre.
        assert eval epi_outra_vaga()["rota"] == EPI_OUTRA_VAGA[rota] and not epi_outra_vaga()["visto"]
        run Call("rw_lig_cena", "recado_rafa_almoco")
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval not papo_entregue("npc_roommate", "chega:rafa_almoco")

    testcase cozinha_startup:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar("startup", 7)
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        advance until screen "outra_vaga_byebyefumo"
        pause 0.4
        click id "vaga_fechar"
        pause 0.2
        assert id "vaga_andamento"
        click id "vaga_abrir"
        pause 0.2
        # Preenche um campo, apaga outro, fecha a ficha e carrega: tudo como ficou.
        click id "vaga_campo_mae"
        pause 0.2
        click id "vaga_campo_nome"
        pause 0.2
        click id "vaga_campo_nascimento"
        pause 0.2
        click id "vaga_fechar"
        pause 0.2
        run FileSave("rw_lig_f", confirm=False)
        pause 0.3
        click id "vaga_abrir"
        pause 0.2
        run FileLoad("rw_lig_f", confirm=False)
        pause until screen "outra_vaga_byebyefumo"
        pause 0.3
        assert id "vaga_andamento"
        assert eval vaga_tela["campos"] == ("mae",)
        click id "vaga_abrir"
        pause 0.2
        screenshot rw_insp.cap("vaga_byebyefumo", maior)
        assert eval epi_vaga_explorada == "saude"
        click id "notebook_voltar"
        advance until screen "outra_vaga_compasso"
        click id "vaga_experimentar"
        pause 0.2
        assert id "vaga_porque"
        run FileSave("rw_lig_n", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_n", confirm=False)
        pause until screen "outra_vaga_compasso"
        pause 0.3
        assert id "vaga_porque"
        screenshot rw_insp.cap("vaga_compasso", maior)
        assert eval epi_vaga_explorada == "corporativo"
        $ rw_lig_menus("ultima")
        click id "notebook_voltar"
        # Na Startup a comparação também vai para o notebook, com as duas páginas vistas.
        advance until screen "rafa_linha_notebook"
        pause 0.4
        screenshot rw_insp.cap("rafa_linha_startup", maior)
        click id "rafa_linha_guardar"
        advance until "Depois da cena."
        assert eval vaga_comparacao["viu"] == ("saude", "corporativo") and len(rw_notas) == 1
        assert eval all(t in notebook_documento("vaga_doc_comparacao")["corpo"] for t in ("ByeByeFumo", "Compasso", "GranaGo"))
        # Duas vistas, e vale a última: também depois de carregar e na tela do convite.
        run FileSave("rw_lig_v", confirm=False)
        pause 0.3
        $ epi_vaga_explorada = None
        run FileLoad("rw_lig_v", confirm=False)
        pause until "Depois da cena."
        assert eval epi_vaga_explorada == "corporativo" and epi_outra_vaga()["rota"] == "corporativo"
        run Show("epilogo_convite", vaga=epi_outra_vaga())
        pause 0.4
        assert eval renpy.get_widget("epilogo_convite", "epi_convite_visto").text[0] == epi_outra_vaga()["visto"]
        screenshot rw_insp.cap("vaga_no_epilogo", maior)
        run Hide("epilogo_convite")

    # O print: riscar com o mouse, marcar pelos botões, mandar, e reencontrar na semana 6.
    testcase print_riscado:
        parameter dado = [("startup", "repetido", (690, 571)), ("saude", "campos", (690, 451)), ("corporativo", "solucao", (690, 626))]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar(dado[0], 3)
        $ rw_app_uso = {}
        $ st_viu_duplicado = True
        $ contato_doutora_2 = True
        $ rw_lig_antes = rw_lig_amizades()
        $ print_abrir(dado[0], app_vista("startup", "celular", app_st_lados, None, "beta")["uso"]["linhas"] if dado[0] == "startup" else None)
        run Show("print_riscado")
        pause until screen "print_riscado"
        pause 0.4
        assert not id "print_mandar"
        # Um risco no meio do pedaço, arrastando.
        drag pos (dado[2][0] - 80, dado[2][1]) to pos (dado[2][0] + 80, dado[2][1] + 20) steps 12
        pause 0.3
        assert eval print_rascunho["area"] == dado[1]
        screenshot rw_insp.cap("print_" + dado[0], maior)
        click id "print_apagar"
        pause 0.2
        assert not id "print_mandar"
        # O mesmo pelo teclado.
        run Function(renpy.set_focus, "print_riscado", "print_area_" + dado[1])
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        click id "print_mandar"
        pause 0.3
        assert id "print_resposta"
        screenshot rw_insp.cap("print_enviado_" + dado[0], maior)
        click id "print_fechar"
        assert not screen "print_riscado"
        assert eval print_rascunho is None
        assert eval [m["autor"] == "user" for m in conversa_mensagens("grupo_" + dado[0])] == [True, False]
        $ agenda_semana_atual = 6
        $ print_voltar()
        $ print_voltar()
        assert eval len(conversa_mensagens("grupo_" + dado[0])) == 3
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id ("papo_grupo_" + dado[0])
        pause until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("print_conversa_" + dado[0], maior)
        assert eval rw_lig_amizades() == rw_lig_antes

    # O café lançado antes do print entra nele, no total e na comparação da semana 6; o que vem depois, não.
    testcase print_com_mais_gastos:
        $ rw_lig_preparar("startup", 3)
        $ rw_app_uso, st_viu_duplicado = {}, True
        $ app_usar(rw_lig_beta(), app_st_operar, "novo")
        $ app_usar(rw_lig_beta(), app_st_operar, "categoria", "cafe")
        $ app_usar(rw_lig_beta(), app_st_operar, "salvar")
        assert eval sum(l["valor"] for l in rw_lig_beta()["uso"]["linhas"]) == 2400
        $ print_abrir("startup", rw_lig_beta()["uso"]["linhas"])
        run Show("print_riscado")
        pause until screen "print_riscado"
        pause 0.3
        click id "print_area_repetido"
        pause 0.2
        screenshot rw_insp.cap("print_quatro_gastos", False)
        # O contorno abraça os dois biscoitos, onde quer que eles estejam na lista.
        assert eval [print_area("startup", [(500, 240 + i * print_passo(print_rascunho["linhas"]) + 30)], print_rascunho["linhas"]) for i in (1, 2)] == ["repetido", "repetido"]
        click id "print_mandar"
        pause 0.2
        click id "print_fechar"
        $ app_usar(rw_lig_beta(), app_st_operar, "novo")
        $ app_usar(rw_lig_beta(), app_st_operar, "salvar")
        assert eval sum(l["valor"] for l in print_equipe["linhas"]) == 2400
        assert eval sum(l["valor"] for l in print_sem_repetir(print_equipe["linhas"])) == 1700
        # Muitos gastos também cabem.
        $ print_equipe = dict(print_equipe, linhas=print_equipe["linhas"] + [dict(id="NV-%02d" % (n + 9), nome="Ônibus", valor=430, icone="onibus") for n in range(9)])
        run Show("rw_lig_quadro", quadro=Fixed(Transform(print_captura("startup", print_equipe["linhas"]), zoom=.9), xysize=(900, 648)))
        pause 0.2
        screenshot rw_insp.cap("print_muitos_gastos", False)
        run Hide("rw_lig_quadro")

    # O depois do Compasso é a cópia da semana 6, sem inventar quem atendeu.
    testcase print_compasso_depois:
        $ rw_lig_preparar("corporativo", 6)
        assert eval rw_fase_produto("corporativo", 6)["vpn"]["estado"] == "Em atendimento" and not rw_fase_produto("corporativo", 6)["vpn"]["atendente"]
        run Show("rw_lig_quadro", quadro=print_captura("corporativo", None, True))
        pause 0.2
        assert eval "Em atendimento" in rw_lig_escrito() and "Central" not in rw_lig_escrito()
        run Hide("rw_lig_quadro")

    # Pelo aplicativo de verdade: riscar, salvar antes de enviar, carregar e achar o risco no lugar.
    testcase print_salvo_no_meio:
        $ rw_lig_preparar("startup", 3)
        $ rw_app_uso, st_viu_duplicado = {}, True
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_granago"
        pause until screen "app_empresa"
        pause 0.3
        click id "app_momento_1"
        pause 0.3
        click id "print_tirar"
        pause until screen "print_riscado"
        pause 0.3
        drag pos (610, 571) to pos (770, 591) steps 12
        pause 0.3
        $ renpy._rw_lig_risco = [list(r) for r in print_rascunho["riscos"]]
        assert eval print_rascunho["area"] == "repetido" and len(renpy._rw_lig_risco) == 1
        run FileSave("rw_lig_p", confirm=False)
        pause 0.3
        click id "print_apagar"
        pause 0.2
        run FileLoad("rw_lig_p", confirm=False)
        pause until screen "print_riscado"
        pause 0.3
        assert eval print_rascunho["area"] == "repetido" and [list(r) for r in print_rascunho["riscos"]] == renpy._rw_lig_risco
        assert id "print_mandar"
        click id "print_mandar"
        pause 0.3
        click id "print_fechar"
        pause 0.3
        assert not screen "print_riscado"
        assert screen "app_empresa"
        assert eval print_rascunho is None and len(conversa_mensagens("grupo_startup")) == 2
        # Desistir também limpa.
        $ print_equipe = None

    # Pela mochila e pelo notebook: o print sai do menu, guarda o risco no jogo salvo e volta à mesma fala.
    testcase print_pela_historia:
        parameter dado = [("celular", "solto"), ("celular", "teclado"), ("notebook", "teclado"), ("mochila_notebook", "solto")]
        $ rw_lig_preparar("startup", 3)
        $ rw_lig_na_mochila()
        $ rw_app_uso, st_viu_duplicado = {}, True
        run Jump("rw_lig_historia")
        advance until "Fala do meio."
        if eval dado[0] == "notebook":
            run Show("notebook_registros")
        else:
            click id "hud_mochila"
            pause until screen "inventory_screen"
            run Function(renpy.set_focus, "inventory_screen", "inv_celular" if dado[0] == "celular" else "inv_notebook")
            keysym "K_RETURN"
        if eval dado[0] == "celular":
            pause until screen "celular_inicio"
            click id "celular_app_granago"
        else:
            pause until screen "notebook_registros"
            pause 0.3
            click id "notebook_app_granago"
        pause until screen "app_empresa"
        pause 0.3
        click id "app_momento_1"
        pause 0.3
        assert eval renpy.context_nesting_level() > 0
        click id "print_tirar"
        pause until screen "print_riscado"
        pause 0.8
        assert eval renpy.context_nesting_level() == 0 and historia_pedido.label is None
        assert not screen "inventory_screen"
        assert not screen "notebook_registros"
        if eval dado[1] == "solto":
            drag pos (610, 571) to pos (770, 591) steps 12
        else:
            click id "print_area_repetido"
        pause 0.3
        $ renpy._rw_lig_risco = [list(r) for r in print_rascunho["riscos"]]
        assert eval print_rascunho["area"] == "repetido" and len(renpy._rw_lig_risco) == 1
        run FileSave("rw_lig_h", confirm=False)
        pause 0.3
        click id "print_apagar"
        pause 0.2
        run FileLoad("rw_lig_h", confirm=False)
        pause until screen "print_riscado"
        pause 0.3
        assert eval renpy.context_nesting_level() == 0
        assert eval print_rascunho["area"] == "repetido" and [list(r) for r in print_rascunho["riscos"]] == renpy._rw_lig_risco
        click id "print_mandar"
        pause 0.3
        click id "print_fechar"
        pause 0.3
        assert screen "app_empresa"
        keysym "K_ESCAPE"
        pause until "Fala do meio."
        assert not screen "app_empresa"
        assert eval rw_lig_quantas("Fala do meio.") == 1 and print_rascunho is None
        # Uma entrega, uma resposta e, na semana 6, uma comparação.
        assert eval len(conversa_mensagens("grupo_startup")) == 2
        $ print_voltar()
        $ print_voltar()
        assert eval len(conversa_mensagens("grupo_startup")) == 3
        # Voltar cai no print como o jogo salvo o trouxe, com nada mandado; voltar de novo sai dele.
        run Rollback()
        pause until screen "print_riscado"
        assert eval renpy.context_nesting_level() == 0 and [list(r) for r in print_rascunho["riscos"]] == renpy._rw_lig_risco
        assert eval not conversa_mensagens("grupo_startup") and print_equipe is None
        run Rollback()
        pause until not screen "app_empresa"
        assert not screen "print_riscado"
        assert eval print_rascunho is None
        advance until screen "choice"
        assert eval rw_lig_quantas("Fala do meio.") == 1
        click "Seguir"
        pause until "Fala de depois."

    # A lista de quem está no grupo cabe sem o retrato ao lado: Texto maior, Saúde.
    testcase grupo_da_saude:
        parameter maior = [True, False]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar("saude", 6)
        $ conversa_entregar("grupo_saude", "teste", "developer_test", "Bom dia!")
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id "papo_grupo_saude"
        pause until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("grupo_saude", maior)

    testcase print_so_com_o_defeito:
        $ rw_lig_preparar("startup", 3)
        $ rw_app_uso = {}
        $ st_viu_duplicado = False
        assert eval not print_pode(app_vista("startup", "celular", app_st_lados, None, "beta"))
        $ st_viu_duplicado = True
        assert eval print_pode(app_vista("startup", "celular", app_st_lados, None, "beta"))
        $ agenda_semana_atual = 6
        assert eval not print_pode(app_vista("startup", "celular", app_st_lados, None, "beta"))
        $ print_voltar()
        assert eval not papo_entregue("grupo_startup", "print:volta")

# Uma partida inteira por rota: quantas ligações chegam, e o comentário certo na cena seguinte da rota.
testsuite evo_ligacoes_percurso:
    before testcase:
        $ renpy._rw_lig_prefs = (_preferences.text_cps, _preferences.transitions, persistent.im_pular)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        $ renpy._rw_lig_ditas = renpy._rw_lig_toques = renpy._rw_lig_marca = None
        $ _preferences.text_cps, _preferences.transitions, persistent.im_pular = renpy._rw_lig_prefs

    testcase percurso:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter atende = [True, False]
        $ autopiloto.ligar(rota, "primeira" if atende else "ultima", forcar=["E o total, mudou?"] if atende else [], mapa="pular", joice=atende)
        $ renpy._rw_lig_ditas, renpy._rw_lig_livres, renpy._rw_lig_toques = [], [], []
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval rw_lig_conferir(rota, atende) == []
        # Quem recusou a Vó acha dia livre na semana 4, e a sexta fica para quem liga nela.
        $ renpy.log("rw_lig_livres %s %r" % (rota, list(dict.fromkeys(renpy._rw_lig_livres))))
        assert eval atende or any(s == 4 and livre for s, _d, livre in renpy._rw_lig_livres)
        assert eval not any(livre for s, d, livre in renpy._rw_lig_livres if (s, d) == (4, "sexta"))
        $ print("rw_lig_toques %s %s %r" % (rota, atende, renpy._rw_lig_toques))
        assert eval rw_lig_dois_no_dia() == []

    # A partida inteira de quem recusou a Vó e começou a namorar na semana 4: todas as chamadas, as de Joice também.
    # Na Startup, a chuva tira o domingo de manhã dessa semana.
    testcase percurso_com_joice:
        parameter (rota, hora) = [("startup", "sabado_noite"), ("saude", "sabado_noite"), ("saude", "domingo_manha"), ("corporativo", "sabado_noite"), ("corporativo", "domingo_manha")]
        $ rw_lig_aceita, encontro_joice_aceita = encontro_joice_aceita, rw_lig_joice_aceita
        $ autopiloto.ligar(rota, "ultima", forcar=["Quero namorar você."], mapa="pular", joice=True)
        $ renpy._rw_lig_ditas, renpy._rw_lig_livres, renpy._rw_lig_toques, renpy._rw_lig_marca = [], [], [], hora
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        $ encontro_joice_aceita = rw_lig_aceita
        $ print("rw_lig_joice %s %s toques %r livres %r" % (rota, hora, renpy._rw_lig_toques, list(dict.fromkeys(renpy._rw_lig_livres))))
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval namoro_estado == "namoro" and any(d == (4, hora.split("_")[0]) for d, _q, _p in renpy._rw_lig_toques)
        assert eval rw_lig_dois_no_dia() == []
        # A conversa da Vó não se perde: sobra dia livre na semana 4.
        assert eval any(s == 4 and livre for s, _d, livre in renpy._rw_lig_livres)
