# rede.rpy
# -------------------------------
# "FECHE A SAÍDA": regras do minijogo das camadas de segurança
# -------------------------------
# Rafa entrou no cartaz falso da matrícula e a senha dele está sendo usada para
# levar fichas. São três salas: a porta, por dentro e o rastro. O tempo real
# (scripts/mechanics/rede_arena.rpy) e o passo a passo usam as mesmas funções daqui.
#
# O estado fica em `rede`, um dict só com texto, número, lista e dict: entra em
# save e rollback. O que se move na arena não é salvo; ao carregar, a sala
# recomeça com as camadas que estavam ligadas. `rede["n"]` conta os marcos: a
# interação termina a cada um, e a arena usa o número para saber se foi desfeita.

default rede = None
# None (não convidado), "depois", "contado" ou "aceito".
default rede_convite = None
default rede_concluida = False
default persistent.rede_devagar = False

init python:
    # n nome, q o que é, f o que faz, l o que não faz. fc e lc: versão curta para a faixa, quando a primeira frase não basta.
    REDE_CAMADAS = {
        "senha": {"n": _("Senha"), "q": _("O login diz quem você é. A senha tenta provar."),
            "f": _("Barra quem tenta adivinhar, se ela for longa e houver limite de tentativas."),
            "l": _("Não barra quem já tem uma cópia dela.")},
        "email": {"n": _("Código por e-mail"), "q": _("Segundo passo: um código chega na caixa de e-mail."),
            "f": _("Barra quem só tem a senha do portal."),
            "l": _("Não barra quem também abre o e-mail. Muita gente repete a senha.")},
        "sms": {"n": _("Código por SMS"), "q": _("Segundo passo: um código chega no celular."),
            "f": _("Barra quem só tem a senha."),
            "l": _("Não barra quem passou o número para outro chip, nem a página falsa.")},
        "app": {"n": _("App de código"), "q": _("Segundo passo: o celular gera um código, que costuma mudar a cada 30 segundos."),
            "f": _("Barra quem só tem a senha e quem trocou o chip."),
            "l": _("Não barra a página falsa que usa o código na mesma hora.")},
        "chave": {"n": _("Chave de acesso"), "q": _("Também chamada de passkey. O aparelho responde só ao endereço verdadeiro."),
            "f": _("Barra a senha copiada, o chip trocado e a página falsa."),
            "l": _("Não protege uma sessão já aberta. E, sem reserva, quem perde o aparelho fica de fora.")},
        "rosto": {"n": _("Rosto"), "q": _("Desbloqueia a chave que está no aparelho. Precisa haver outra opção, como um PIN."),
            "f": _("Dificulta que outra pessoa use o seu aparelho."),
            "l": _("Guardado no aparelho, não manda a foto para o portal. Mas, se vazar, não dá para trocar de rosto. Pela LGPD, é dado sensível."),
            "fc": _("Só desbloqueia a chave guardada no aparelho."), "lc": _("Não manda a foto para o portal.")},
        "troca": {"n": _("Trocar a senha"), "q": _("A senha que vazou deixa de valer."),
            "f": _("Barra quem tentar entrar de novo com a senha antiga."),
            "l": _("Não tira quem já entrou. Aqui, as sessões abertas continuam, e em muitos sistemas é assim."),
            "lc": _("Não tira quem já entrou. Aqui, as sessões abertas continuam.")},
        "sessao": {"n": _("Encerrar sessões"), "q": _("Sessão é o tempo em que você fica conectado sem digitar tudo de novo."),
            "f": _("Tira quem já estava dentro."),
            "l": _("Não separa invasor de gente da casa. Todo mundo entra de novo.")},
        "papeis": {"n": _("Papéis"), "q": _("Cada conta abre só o que o trabalho dela pede. É o menor privilégio."),
            "f": _("Diminui o estrago: uma conta de aluno vê uma ficha, não todas."),
            "l": _("Não impede a entrada. O que aquela conta pode ver continua exposto.")},
        "registro": {"n": _("Registro"), "q": _("Anota quem abriu o quê, e a que horas."),
            "f": _("Mostra o que cada conta fez."), "l": _("Não impede nada. Só anota.")},
        "alerta": {"n": _("Alerta"), "q": _("Avisa quando uma conta foge do comum."),
            "f": _("Chama alguém logo, sem esperar o dia seguinte."),
            "l": _("Não sabe quem é culpado. Às vezes toca por engano, e uma pessoa confere.")},
        "backup": {"n": _("Backup"), "q": _("Uma cópia guardada em outro lugar e testada."),
            "f": _("Traz de volta o que foi apagado."),
            "l": _("Não desfaz o vazamento. E falta o que mudou depois da cópia.")},
    }
    REDE_ORDEM = ("senha", "email", "sms", "app", "chave", "rosto", "troca", "sessao", "papeis", "registro", "alerta", "backup")
    # Degraus da porta, do mais fraco ao mais forte. O próximo só abre depois de um grupo inteiro tentar o anterior.
    REDE_DEGRAUS = ("email", "sms", "app", "chave")
    REDE_CURTO = {"email": _("E-mail"), "sms": _("SMS"), "app": _("App"), "chave": _("Chave"), "troca": _("Trocar a senha"),
        "papeis": _("Papéis"), "sessao": _("Encerrar sessões"), "registro": _("Registro"), "alerta": _("Alerta"), "backup": _("Backup")}
    REDE_LIGUE = {"email": _("Agora ligue o código por e-mail."), "sms": _("Agora ligue o código por SMS."),
        "app": _("Agora ligue o app de código."), "chave": _("Agora ligue a chave de acesso.")}
    REDE_APRENDEU = {
        "email": _("O e-mail já barra quem só tem a senha e quem trocou o chip. Ainda passam quem abre o e-mail da pessoa e a página falsa."),
        "sms": _("O SMS barra quem abre o e-mail. Mas passa quem trocou o chip, e a página falsa continua passando."),
        "app": _("O app barra quem abre o e-mail e quem trocou o chip. Só a página falsa ainda passa."),
        "chave": _("A chave barra também a página falsa. Ninguém de fora passou.")}
    # O que falta antes de uma camada: texto do botão, do aviso na arena e do passo a passo.
    REDE_FALTA = {
        "senha": (_("falta ver: senha"), _("Bloqueado: antes, veja só a senha"), _("Bloqueado. Antes, veja um grupo tentar com só a senha.")),
        "email": (_("falta ver: e-mail"), _("Bloqueado: antes, veja o e-mail"), _("Bloqueado. Antes, veja um grupo tentar com o e-mail.")),
        "sms": (_("falta ver: SMS"), _("Bloqueado: antes, veja o SMS"), _("Bloqueado. Antes, veja um grupo tentar com o SMS.")),
        "app": (_("falta ver: app"), _("Bloqueado: antes, veja o app"), _("Bloqueado. Antes, veja um grupo tentar com o app.")),
        "registro": (_("falta: registro"), _("Bloqueado: antes, ligue o registro"), _("Bloqueado. Antes, ligue o registro."))}
    REDE_ONDA = ("chute", "copia", "chip", "caixa", "isca")
    REDE_TIPO = {"chute": _("chutando"), "copia": _("tem a senha"), "chip": _("chip trocado"), "caixa": _("abriu o e-mail"), "isca": _("página falsa")}
    REDE_LONGO = {"chute": _("Quem tenta adivinhar a senha"), "copia": _("Quem tem a senha copiada"),
        "chip": _("Quem tem a senha e trocou o chip da pessoa"), "caixa": _("Quem tem a senha e abre o e-mail da pessoa"),
        "isca": _("Quem engana a pessoa com uma página falsa, na hora")}
    # Nome, fichas abertas hoje, usada por gente de fora?, explicação de quem o alerta marcou por engano.
    REDE_CONTAS = (
        (_("Aluna, 3º período"), 1, False, None), (_("Secretaria 1"), 60, True, None), (_("Coordenação"), 4, False, None),
        (_("Secretaria 2"), 35, False, _("É Marli, fechando as carteirinhas do mês. Está tudo certo.")),
        (_("Aluno, 1º período"), 1, False, None), (_("Secretaria 3"), 60, True, None), (_("Biblioteca"), 3, False, None),
        (_("Secretaria 4"), 60, True, None), (_("Aluna, 8º período"), 2, False, None))
    REDE_SALA = {1: _("A porta"), 2: _("Por dentro"), 3: _("O rastro")}
    REDE_FECHOU = {1: _("A porta segurou"), 2: _("Quem estava dentro saiu")}
    # Texto, condição e contagem opcional: a lista se marca sozinha.
    REDE_CRITERIOS = {
        1: ((_("Veja quem passa só com a senha"), lambda s: s["viu"].get("senhaL"), None),
            (_("Suba os degraus: e-mail, SMS e app"), lambda s: "app" in s["vistos"], lambda s: min(3, len(s["vistos"]))),
            (_("Com a chave, deixe um grupo inteiro de fora"), lambda s: s["limpa"], None),
            (_("Abra para quem perdeu o celular"), lambda s: s["celular"], None),
            (_("Guarde o rosto no lugar certo"), lambda s: s["rosto"] == "aparelho", None)),
        2: ((_("Troque a senha que vazou"), lambda s: s["troca"], None),
            (_("Limite o que cada conta abre"), lambda s: s["papeis"] and s["viu"].get("papeisF"), None),
            (_("Tire quem já estava dentro"), lambda s: s["sessao"], None)),
        3: ((_("Ligue o registro"), lambda s: s["registro"], None),
            (_("Ligue o alerta"), lambda s: s["alerta"], None),
            (_("Confira e bloqueie as contas usadas pelo invasor"), lambda s: len(s["bloq"]) > 2, lambda s: len(s["bloq"])),
            (_("Por último, recupere o que foi apagado"), lambda s: s["backup"], None))}
    REDE_NOMES = ("Bia", "Téo", "Lia", "Caio", "Nara", "Davi", "Iara", "Hugo", "Malu", "Igor", "Cora", "Nilo")
    REDE_SOBRENOMES = ((_("Exemplo"), _("Fictício"), _("Modelo"), _("de Teste"), _("Inventado")),
                       (_("Exemplo"), _("Fictícia"), _("Modelo"), _("de Teste"), _("Inventada")))
    REDE_FICHA = {"base": _("na base"), "copiada": _("copiada"), "vazou": _("vazou"), "voltou": _("voltou"), "protegida": _("protegida")}
    REDE_LICOES = (
        (_("Por que usar várias camadas de proteção?"), _("Cada uma segura uma coisa e deixa passar outra.")),
        (_("E quando alguém consegue entrar?"), _("Os papéis, o controle das sessões e o alerta ajudam a limitar o que essa pessoa consegue fazer.")),
        (_("As fichas que vazaram continuam lá fora."), _("Agora a universidade precisa avisar as pessoas e a autoridade de proteção de dados.")))
    REDE_FALA_LIGOU = {
        "email": ("r", _("Chegou um código no meu e-mail. Agora sim, né?")),
        "sms": ("h", _("Agora o código vai para o celular. A gente passa a depender da operadora.")),
        "app": ("h", _("Esse código nasce no aparelho. A operadora nem participa.")),
        "chave": ("h", _("A chave confere o endereço. A pessoa não precisa perceber a armadilha.")),
        "troca": ("r", _("Troquei a senha e eles continuam lá!")),
        "papeis": ("h", _("Agora, quando alguém entra com uma conta de aluno, só consegue abrir a própria ficha.")),
        "sessao": ("h", _("Agora todo mundo saiu. Quem tem acesso vai precisar entrar de novo com a chave.")),
        "registro": ("r", _("Agora aparece quanto cada conta abriu. Tem conta com sessenta fichas!")),
        "alerta": ("h", _("O alerta marcou quatro contas. Nem toda conta marcada é de invasor. Confira uma por uma.")),
        "backup": ("h", _("A base de notas voltou da cópia de ontem: 118 de 120. As duas de hoje, a gente refaz. O que saiu continua lá fora."))}
    REDE_FALA_PASSOU = {
        "senha": ("h", _("Esse tinha a senha certa. Para a porta, ele é o dono da conta.")),
        "sms": ("h", _("Esse passou o número da pessoa para outro chip. O SMS foi junto.")),
        "email": ("r", _("Ele abriu o e-mail também? ... Era a mesma senha.")),
        "isca": ("r", _("A página falsa! Foi assim comigo. Pediu o código e eu digitei.")),
        "isca2": ("h", _("A página falsa pediu esse código também, e usou na hora."))}
    REDE_FALA_SALA = {
        1: ("h", _("Os vermelhos são de fora: cubo, chip em dobro, crachá rachado, envelope aberto e janela com anzol. Copiam fichas e fogem pela saída, à direita. Crachá inteiro, com visto, é da casa: deixe passar.")),
        2: ("h", _("Essas quatro entraram antes. Elas usam a conta de [NOME_NPC_ROOMMATE] e de mais três alunos.")),
        3: ("r", _("Todo mundo igual. E o número subindo."))}
    # Volume de cada som, medido no protótipo. "luz" tem canal próprio: repete sem cortar os outros.
    REDE_SONS = {"luz": .23, "traca": .5, "lampiao": 1.0, "varre": .85, "fecha": 1.0}
    renpy.music.register_channel("rede_luz", mixer="sfx", loop=False)

    def rede_novo(modo="tempo"):
        return {"modo": modo, "fase": "jogo", "sala": 1, "seg": None, "testadas": [], "vistos": [], "viu": {}, "limpa": False,
            "celular": False, "espera_cel": False, "rosto": None, "rosto_erro": False, "troca": False, "papeis": False,
            "sessao": False, "registro": False, "alerta": False, "bloq": [], "conf": [], "apagou": False, "backup": False,
            "saiu": 340, "luz": 0, "ondas": 0, "cad": [{"n": n, "e": "base", "v": 0} for n in range(4)], "cad_n": 4, "cad_v": 0,
            "log": __("pronto"), "feito": {}, "fim": False, "trans": False, "cartao": None, "dito": ["h", ""],
            "res": None, "foto": [], "hist": [], "n": 0}

    def _rede_copia(o):
        # Refaz dict e lista com os tipos do Ren'Py, que acompanham o rollback.
        if isinstance(o, dict):
            return {k: _rede_copia(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)):
            return [_rede_copia(v) for v in o]
        return o

    def _rede_lembra():
        """Guarda o estado para "Voltar um passo"."""
        if rede["modo"] == "passo":
            rede["hist"].append(_rede_copia({k: v for k, v in rede.items() if k != "hist"}))

    def rede_marco():
        rede["n"] += 1
        w = RedeMundo.atual
        if w is not None and w.estado is rede:
            w.n = rede["n"]

    def _rede_mundo_vivo():
        """A arena em movimento, ou None no passo a passo."""
        w = RedeMundo.atual
        return w if rede["modo"] == "tempo" and w is not None and w.estado is rede else None

    def rede_parado():
        return not persistent.vida_movimento

    def rede_toca(nome, volume=1.0):
        if not rw_audio_allowed():
            return
        canal = "rede_luz" if nome == "luz" else "sound"
        renpy.music.play(RW_AUDIO_ASSETS["sfx"]["rede_" + nome], channel=canal, loop=False,
                         relative_volume=min(1.0, REDE_SONS[nome] * volume))
        rw_audio_log("sfx", "rede_" + nome)

    # ---------------- falas ----------------

    def rede_nome(quem):
        return __(NOME_FAVOR_HELENA if quem == "h" else NOME_NPC_ROOMMATE)

    def rede_diz(quem, texto):
        rede["dito"] = [quem, texto]
        narrator.add_history("adv", rede_nome(quem), __(texto))
        RostoVivo.falante = "rede_" + quem
        RostoVivo.fala = (renpy.display.core.get_time(), min(RostoVivo.FALAR, max(.6, len(__(texto)) * .06)))

    def rede_viu(marca, fala=None):
        if rede["viu"].get(marca):
            return False
        rede["viu"][marca] = True
        if fala:
            rede_diz(*fala)
        w = _rede_mundo_vivo()
        if w:
            w.lenta = 1.1
        rede_marco()
        return True

    # ---------------- cadastros ----------------
    # Amostra de quatro linhas, sempre inventadas. Quem vazou não volta: a linha sai e entra outra pessoa.

    def rede_pessoa(n):
        sobrenomes = REDE_SOBRENOMES[1 if n % 2 == 0 else 0]
        return REDE_NOMES[n % 12] + " " + __(sobrenomes[(n + n // 12) % 5])

    def _rede_quem(n, q):
        if n is None:
            return __("{q} fichas").format(q=q) if q > 1 else __("1 ficha")
        return rede_pessoa(n) + (__(" e mais {q}").format(q=q - 1) if q > 1 else "")

    def rede_anota(texto):
        rede["log"] = texto

    def rede_copia_ficha(q):
        """Uma ficha da amostra passa a "copiada". Devolve o número da pessoa, ou None."""
        cad = rede["cad"]
        livre = [c for c in cad if c["e"] == "base"] or [c for c in cad if c["e"] == "voltou"]
        if livre:
            c = livre[0]
        else:
            vazadas = [c for c in cad if c["e"] == "vazou"]
            if not vazadas:
                rede_muda_ficha(None, "copiada", q)
                return None
            c = min(vazadas, key=lambda c: c["v"])
            c["n"], c["v"] = rede["cad_n"], 0
            rede["cad_n"] += 1
        c["e"] = "copiada"
        rede_muda_ficha(c["n"], "copiada", q)
        return c["n"]

    def rede_muda_ficha(n, estado, q):
        c = next((c for c in rede["cad"] if n is not None and c["n"] == n), None)
        if c:
            c["e"] = estado
            if estado == "vazou":
                rede["cad_v"] += 1
                c["v"] = rede["cad_v"]
        quem = _rede_quem(c["n"] if c else None, q)
        rede_anota({"copiada": __("copiando {quem}"), "vazou": __("saiu da rede: {quem}"),
                    "voltou": __("voltou para a base: {quem}")}[estado].format(quem=quem))

    def _rede_renova_fichas():
        """Camada nova: mostra ao menos duas pessoas que ela protege."""
        while sum(c["e"] != "vazou" for c in rede["cad"]) < 2:
            c = min((c for c in rede["cad"] if c["e"] == "vazou"), key=lambda c: c["v"])
            c.update(n=rede["cad_n"], e="base", v=0)
            rede["cad_n"] += 1

    def rede_guardada():
        s = rede
        return s["fim"] or {1: s["limpa"] and s["seg"] == "chave", 2: s["papeis"], 3: len(s["bloq"]) > 2}[s["sala"]]

    def rede_cadastros():
        """[(nome, matrícula, estado)] do painel."""
        protege = rede_guardada()
        return [(rede_pessoa(c["n"]), "%04d" % (c["n"] + 1),
                 "protegida" if protege and c["e"] in ("base", "voltou") else c["e"]) for c in rede["cad"]]

    def rede_log():
        if rede["sala"] == 3 and not rede["registro"]:
            return __("quem abriu? registro desligado")
        return rede["log"]

    # ---------------- camadas ----------------

    def rede_julga(tipo, seg):
        """Única regra da porta: (passa, onde parou, motivo)."""
        if tipo == "chute":
            return (False, 1, _("errou e travou"))
        if not seg:
            return (True, 0, _("a senha bastou"))
        if tipo == "chip" and seg == "sms":
            return (True, 0, _("o SMS foi para o outro chip"))
        if tipo == "caixa" and seg == "email":
            return (True, 0, _("leu o código no e-mail"))
        if tipo == "isca":
            if seg == "chave":
                return (False, 2, _("endereço falso: sem resposta"))
            return (True, 0, _("recebeu o código na hora"))
        return (False, 2, _("sem a chave") if seg == "chave" else _("sem o código"))

    def rede_falta(k):
        """O que precisa vir antes desta camada, ou None."""
        s = rede
        if s["sala"] == 3 and k == "alerta":
            return None if s["registro"] else "registro"
        if s["sala"] != 1 or k not in REDE_DEGRAUS:
            return None
        i = REDE_DEGRAUS.index(k)
        if i == 0:
            return None if s["viu"].get("senhaL") else "senha"
        return None if REDE_DEGRAUS[i - 1] in s["vistos"] else REDE_DEGRAUS[i - 1]

    def rede_proximo():
        return next((k for k in REDE_DEGRAUS if k not in rede["vistos"]), None)

    def rede_ligada(k):
        return rede["seg"] == k if k in REDE_DEGRAUS else bool(rede[k])

    def rede_camadas_da_sala():
        """[(camada, x, y)] dos botões da arena."""
        if rede["sala"] == 1:
            return [("email", 860, 600), ("sms", 1060, 600), ("app", 1260, 600), ("chave", 1460, 600)]
        if rede["sala"] == 2:
            return [("troca", 430, 600), ("papeis", 680, 600), ("sessao", 920, 600)]
        botoes = [("registro", 430, 600), ("alerta", 680, 600)]
        if len(rede["bloq"]) > 2:
            botoes.append(("backup", 920, 600))
        return botoes

    def rede_acende(k):
        s = rede
        if rede_falta(k) or rede_ligada(k) or s["trans"] or k not in [c[0] for c in rede_camadas_da_sala()]:
            return False
        _rede_lembra()
        w = _rede_mundo_vivo()
        if k in REDE_DEGRAUS:
            s["seg"] = k
            if w:
                w.visto = set()
            if k not in s["testadas"]:
                s["testadas"].append(k)
            if k == "chave" and not s["celular"]:
                s["espera_cel"] = True
        else:
            s[k] = True
            if k == "papeis":
                _rede_renova_fichas()
        rede_anota(__("ligado: {camada}").format(camada=__(REDE_CAMADAS[k]["n"])))
        rede_toca("varre" if k == "sessao" else "lampiao")
        rede_diz(*REDE_FALA_LIGOU[k])
        if k in ("troca", "sessao", "backup", "registro"):
            s["viu"][k + "F"] = s["viu"][k + "L"] = True
        if k == "alerta":
            s["viu"]["alertaF"] = True
        if w:
            w.acendeu(k)
        primeira = not s["viu"].get("c_" + k)
        s["viu"]["c_" + k] = True
        # O que a porta anterior deixou passar sai da arena; na lista, fica como rodada passada.
        s["foto"] = []
        if s["res"]:
            s["res"] = dict(s["res"], passada=True) if s["res"]["linhas"] else None
        # Na primeira vez, o jogo para e a faixa explica a camada. A sala só confere o que falta depois da leitura.
        if primeira:
            s["cartao"] = ["ficha", k]
        else:
            rede_confere()
        rede_marco()
        return True

    def rede_guarda_rosto(onde):
        s = rede
        if s["rosto"] == "aparelho":
            return
        _rede_lembra()
        s["viu"]["rostoL"] = True
        if onde == "aparelho":
            s["rosto"] = onde
            s["viu"]["rostoF"] = True
            rw_audio_ui("fb_confirmacao")
            rede_diz("h", _("O rosto fica no aparelho e só abre a chave. Para o portal, não vai foto nenhuma."))
            s["cartao"] = ["ficha", "rosto"]
        else:
            s["rosto_erro"] = True
            rw_audio_ui("minigame_revise")
            rede_diz("r", _("Levaram o rosto de treino! Pô, se fosse a senha eu trocava. Como é que eu vou trocar de rosto?"))
        rede_marco()

    def rede_degrau(k):
        s = rede
        if not k or k in s["vistos"]:
            return
        s["vistos"].append(k)
        rw_audio_ui("fb_confirmacao")
        n = rede_proximo()
        w = _rede_mundo_vivo()
        if n and w:
            x, y = next((c[1], c[2]) for c in rede_camadas_da_sala() if c[0] == n)
            w.etiqueta_em(x, y, __("{camada}: liberado").format(camada=__(REDE_CURTO[n])), "luz", 3.5)
            w.brilho(x, y, "luz", 10)
        rede_anota(__("liberado: {camada}").format(camada=__(REDE_CAMADAS[n]["n"])) if n else __("os cinco ficaram de fora"))
        rede_confere()
        rede_marco()

    def rede_onda(passaram):
        """Os cinco já tentaram: `passaram` diz quantos entraram."""
        s = rede
        s["ondas"] += 1
        if not passaram and s["seg"] == "chave" and "chave" in s["vistos"] and not s["limpa"]:
            s["limpa"] = True
            _rede_renova_fichas()
            s["viu"]["chaveF"] = True
            rede_diz("h", _("Os cinco tentaram e os cinco ficaram de fora."))
        rede_confere()
        rede_marco()

    def rede_passou(tipo):
        s = rede
        if not s["seg"]:
            rede_viu("senhaL", REDE_FALA_PASSOU["senha"])
        elif tipo == "isca":
            rede_viu(s["seg"] + "L", REDE_FALA_PASSOU["isca2" if s["viu"].get("isca") else "isca"])
            s["viu"]["isca"] = True
        else:
            rede_viu(s["seg"] + "L", REDE_FALA_PASSOU.get(s["seg"]))

    def rede_barrou(tipo):
        if tipo == "chute":
            rede_viu("senhaF", ("h", _("Chutar adianta muito pouco: a frase é longa e a porta trava depois de poucos erros.")))
        elif rede["seg"]:
            rede["viu"][rede["seg"] + "F"] = True

    def rede_abre_celular():
        s = rede
        s["celular"], s["espera_cel"], s["viu"]["chaveL"] = True, False, True
        rw_audio_ui("fb_confirmacao")
        rede_diz("r", _("Ela tinha uma chave reserva na gaveta. Vou fazer uma para mim."))
        rede_confere()
        rede_marco()

    def rede_confere_conta(i):
        s = rede
        if i in s["bloq"] or i in s["conf"] or not s["registro"]:
            return
        _rede_lembra()
        nome, _q, invasor, explica = REDE_CONTAS[i]
        rede_anota((__("conta bloqueada: {conta}") if invasor else __("conta conferida: {conta}")).format(conta=__(nome)))
        if invasor:
            s["bloq"].append(i)
            rw_audio_ui("fb_confirmacao")
            if len(s["bloq"]) == 1:
                rede_diz("h", _("Bloqueada, e o aparelho estranho saiu do cadastro. Só bloquear não bastava."))
            elif len(s["bloq"]) == 2:
                s["apagou"] = True
                rede_toca("traca")
                rede_diz("r", _("Apagaram a base de notas! Se a gente recuperar agora, apagam de novo. Falta uma conta."))
            else:
                _rede_renova_fichas()
                rede_diz("h", _("Três contas bloqueadas, nenhuma ficha saindo. Agora dá para recuperar as notas."))
        else:
            s["conf"].append(i)
            if explica:
                s["viu"]["alertaL"] = True
            rw_audio_ui("ui_tab")
            rede_diz("h", explica or _("Consulta comum. Pode seguir."))
        rede_confere()
        rede_marco()

    # ---------------- critérios e salas ----------------

    def rede_criterios():
        """[(texto, feito, contagem)] da sala atual."""
        saida = []
        for i, (texto, cumpre, conta) in enumerate(REDE_CRITERIOS[rede["sala"]]):
            ok = bool(rede["feito"].get("%d.%d" % (rede["sala"], i)) or cumpre(rede))
            saida.append((texto, ok, conta(rede) if conta and not ok else None))
        return saida

    def rede_confere():
        s = rede
        todos = True
        for i, (_t, cumpre, _c) in enumerate(REDE_CRITERIOS[s["sala"]]):
            chave = "%d.%d" % (s["sala"], i)
            if not cumpre(s):
                todos = False
            elif not s["feito"].get(chave):
                s["feito"][chave] = True
                rw_audio_ui("fb_confirmacao")
                rede_marco()
        if todos and not s["trans"]:
            # A sala fecha depois da última fala: em tempo real, passado o tempo de ler, com a arena parada
            # (RedeMundo.passo);
            # no passo a passo, em Continuar.
            s["trans"] = True
            w = _rede_mundo_vivo()
            if w:
                w.para()
            rede_marco()

    def rede_tempo_de_ler():
        """Segundos em que a última fala fica na tela antes de a sala fechar em tempo real."""
        return max(1.4, min(5.0, len(__(rede["dito"][1])) * .045))

    def rede_fecha_sala():
        s = rede
        if s["sala"] < 3:
            rede_toca("fecha", .6)
            s["cartao"] = ["sala", s["sala"]]
        else:
            s["fim"] = True
            s["viu"]["papeisL"] = s["viu"]["alertaF"] = True
            s["hist"] = []
            rede_toca("fecha")
            if s["modo"] == "passo":
                s["fase"] = "fim"
        rede_marco()

    def rede_entra_sala():
        """Começa (ou recomeça) a sala atual."""
        for c in rede["cad"]:
            if c["e"] == "copiada":
                c["e"] = "base"
        rede.update(trans=False, cartao=None, res=None, foto=[], hist=[])
        quem, fala = REDE_FALA_SALA[rede["sala"]]
        rede_diz(quem, renpy.substitute(__(fala), translate=False))
        RedeMundo.atual = None
        RedeMundo.pausa = False
        # A tela do fim não ouve a arena: uma tecla solta lá continuaria apertada aqui.
        RedeTeclas.solta()
        rede_marco()

    def rede_fecha_cartao():
        tipo = rede["cartao"][0]
        rede["cartao"] = None
        if tipo == "sala":
            rede["sala"] += 1
            rede_entra_sala()
        else:
            rede_confere()
        rede_marco()

    def rede_comeca(modo):
        store.rede = rede_novo(modo)
        rede_entra_sala()

    def rede_refaz_sala():
        s = rede
        sala = s["sala"]
        novo = rede_novo(s["modo"])
        for k in ("sala", "saiu", "luz", "viu", "n", "cad", "cad_n", "cad_v"):
            novo[k] = s[k]
        for i in range(1, sala):
            for j in range(len(REDE_CRITERIOS[i])):
                novo["feito"]["%d.%d" % (i, j)] = True
        if sala > 1:
            novo.update(testadas=s["testadas"], vistos=s["vistos"], seg=s["seg"], rosto="aparelho", celular=True, limpa=True)
            novo["viu"].pop("papeisF", None) if sala == 2 else None
        else:
            novo["viu"].pop("senhaL", None)
        if sala > 2:
            novo.update(papeis=True, sessao=True, troca=True)
        store.rede = novo
        rede_entra_sala()

    def rede_troca_modo():
        rede["modo"] = "passo" if rede["modo"] == "tempo" else "tempo"
        # Sala já cumprida que esperava a animação de fechar: fecha agora.
        fechava = rede["trans"] and not rede["cartao"]
        rede_entra_sala()
        if fechava:
            rede_confere()

    def rede_volta_passo():
        if not rede["hist"]:
            return
        hist, n = rede["hist"], rede["n"]
        antes = hist.pop()
        antes["hist"], antes["n"], antes["trans"], antes["cartao"] = hist, n, False, None
        antes["res"] = {"titulo": _("Você voltou um passo"), "linhas": [], "nota": __("As escolhas de antes continuam valendo.")}
        store.rede = antes
        rede_diz("h", _("Pode refazer daqui."))
        rede_marco()

    def rede_agora():
        """Uma frase com o próximo passo."""
        s, t = rede, rede["modo"] == "tempo"
        if s["fim"]:
            return _("A saída está fechada.")
        if s["trans"] or all(ok for _t, ok, _c in rede_criterios()):
            return _("Pronto, esta sala fechou.")
        if s["sala"] == 1:
            if not s["viu"].get("senhaL"):
                return _("Olhe quem chega à porta.") if t else _("Deixe o primeiro grupo tentar.")
            n = rede_proximo()
            if n and s["seg"] != n:
                base = __(REDE_APRENDEU[s["vistos"][-1]]) if s["vistos"] else __("Só a senha não basta.")
                dica = " " + __("Vá até o botão, embaixo, e fique em cima.") if t and not s["vistos"] else ""
                return base + " " + __(REDE_LIGUE[n]) + dica
            if n and n != "chave":
                if not t:
                    return _("Agora deixe um grupo tentar.")
                return {"email": _("Olhe quem ainda passa com o e-mail."), "sms": _("Olhe quem ainda passa com o SMS."),
                        "app": _("Olhe quem ainda passa com o app.")}[n]
            if not s["limpa"]:
                if s["seg"] != "chave":
                    return _("Volte para a chave de acesso.")
                return _("Espere os cinco tentarem.") if t else _("Agora deixe um grupo tentar.")
            if not s["celular"]:
                return _("Chegue perto de quem está parada na porta.") if t else _("Uma pessoa ficou de fora. Use a chave reserva.")
            return _("Pegue o rosto de treino, lá em cima, e leve para um dos dois lugares.") if t else _("Decida onde guardar o rosto de treino.")
        if s["sala"] == 2:
            if not (s["troca"] or s["papeis"] or s["sessao"]):
                return _("Há quatro contas usadas por gente de fora. Ligue uma camada e veja o que muda.")
            visto = s["viu"].get("papeisF")
            if s["papeis"] and not visto:
                if s["sessao"] and t:
                    return _("Veja quanto a conta esquecida consegue levar.")
                return _("Agora olhe quanto uma conta consegue levar.") if t else _("Passe um minuto e veja quanto cada conta leva.")
            if not s["sessao"]:
                return _("Elas levam pouco, mas continuam conectadas. Falta tirá-las daqui.") if s["papeis"] else _("Elas continuam conectadas. Experimente outra camada.")
            if not visto:
                return _("Um computador do laboratório ficou aberto. O que essa conta deveria abrir?")
            return _("Falta trocar a senha que vazou.")
        if not s["registro"]:
            return _("Está saindo ficha e ninguém sabe por onde. Comece pelo registro.")
        if not s["alerta"] and len(s["bloq"]) < 3:
            return _("Os números mostram quanto cada conta abriu. O alerta ajuda a achar.")
        if len(s["bloq"]) > 2 and not s["backup"]:
            return _("Traga as notas de volta com o backup.")
        if not s["alerta"]:
            return _("Ligue o alerta, para a próxima vez.")
        return _("Chegue perto de uma conta marcada e fique ali para conferir.") if t else _("Confira uma conta marcada.")

    def rede_objetivo(aberto=None):
        """O próximo passo em uma linha, para a barra. A frase inteira de rede_agora() fica na lista."""
        s, t = rede, rede["modo"] == "tempo"
        if aberto:
            return _("Feche a lista para voltar ao jogo.") if aberto == "lista" else _("Feche o menu para voltar ao jogo.")
        faixa = rede_faixa()
        if faixa and faixa[0] == "ficha":
            return _("Camada nova. Leia e toque em Continuar.")
        if s["fim"] or s["trans"] or all(ok for _t, ok, _c in rede_criterios()):
            return rede_agora()
        if s["sala"] == 1:
            n = rede_proximo()
            if s["viu"].get("senhaL") and n and s["seg"] != n:
                return _("Vá até E-mail, embaixo, e fique em cima.") if t and not s["vistos"] else REDE_LIGUE[n]
            if s["limpa"] and not s["celular"]:
                return _("Chegue perto de quem perdeu o celular.") if t else _("Toque em quem perdeu o celular.")
            if s["limpa"] and t:
                w = RedeMundo.atual
                return _("Leve o rosto a um dos dois lugares.") if w and w.carrega else _("Pegue o rosto de treino, lá em cima.")
            return rede_agora()
        if s["sala"] == 2:
            if not (s["troca"] or s["papeis"] or s["sessao"]):
                return _("Gente de fora usa quatro contas. Ligue uma camada.")
            if s["papeis"] and not s["viu"].get("papeisF"):
                return _("Veja quanto uma conta consegue levar.") if t else _("Passe um minuto e veja o que muda.")
            if not s["sessao"]:
                return _("Elas continuam conectadas. Tente outra camada.")
            return _("Falta limitar o que cada conta abre.") if not s["papeis"] else rede_agora()
        if not s["registro"]:
            return _("Descubra por onde sai. Ligue o registro.")
        if not s["alerta"]:
            return _("Ligue o alerta. Ele ajuda a achar.") if len(s["bloq"]) < 3 else rede_agora()
        if len(s["bloq"]) > 2:
            return rede_agora()
        return _("Fique perto de uma conta marcada.") if t else rede_agora()

    def rede_faixa():
        """O que a faixa de baixo explica com o jogo parado: ["ficha", camada], ["sala", número] ou None."""
        return rede["cartao"]

    def rede_frase(texto):
        """A primeira frase. A explicação inteira fica na lista."""
        inicio, ponto, _resto = __(texto).partition(". ")
        return inicio + "." if ponto else inicio

    # ---------------- passo a passo ----------------
    # res = o que aconteceu: título, linhas (cor, começo em destaque, resto), uma nota no fim e "com", a porta daquele
    # grupo. passada: outra camada foi ligada depois; sai da arena e da faixa e fica só na lista.

    def rede_passo_grupo():
        """Deixa um grupo tentar a porta."""
        s = rede
        if s["trans"]:
            return
        _rede_lembra()
        linhas, foto, passaram = [], [], 0
        for tipo in REDE_ONDA:
            passa, onde, motivo = rede_julga(tipo, s["seg"])
            foto.append([tipo, passa, onde])
            texto = "%s: %s." % (__(REDE_LONGO[tipo]), __(motivo).replace(": ", ", "))
            if passa:
                passaram += 1
                s["saiu"] += 20
                rede_muda_ficha(rede_copia_ficha(20), "vazou", 20)
                rede_passou(tipo)
                linhas.append(["traca", __("Passou"), texto + " " + __("Levou 20 fichas.")])
            else:
                rede_barrou(tipo)
                linhas.append(["luz", __("Ficou fora"), texto])
        if s["espera_cel"]:
            linhas.append(["gente", __("Da casa: ficou presa"), __("Uma aluna que perdeu o celular. A chave estava nele.")])
        else:
            linhas.append(["gente", __("Da casa: entrou"), __("Uma aluna, com a própria conta.")])
        if passaram:
            titulo = (__("Grupo {n}: {q} levaram {f} fichas") if passaram > 1 else __("Grupo {n}: 1 levou {f} fichas")).format(
                n=s["ondas"] + 1, q=passaram, f=passaram * 20)
        else:
            titulo = __("Grupo {n}: ninguém passou").format(n=s["ondas"] + 1)
        nota = ""
        com = __("com {camada}").format(camada=__(REDE_CAMADAS[s["seg"]]["n"])) if s["seg"] else __("só com a senha")
        if s["seg"] and s["seg"] not in s["vistos"]:
            nota = __(REDE_APRENDEU[s["seg"]])
            rede_degrau(s["seg"])
            n = rede_proximo()
            if n:
                nota += " " + __("Degrau liberado: {camada}.").format(camada=__(REDE_CAMADAS[n]["n"]))
        s["foto"] = foto
        s["res"] = {"titulo": titulo, "linhas": linhas, "nota": nota, "com": com}
        rede_onda(passaram)

    def rede_passo_minuto():
        """Passa um minuto na sala 2."""
        s = rede
        if s["trans"]:
            return
        _rede_lembra()
        dentro = 0 if s["sessao"] and s["viu"].get("papeisF") else 1 if s["sessao"] else 4
        linhas, nota, titulo = [], "", __("Depois de um minuto")
        if not dentro:
            nota = __("Ninguém de fora está conectado. O computador esquecido saiu sozinho: sessão parada também expira.")
        else:
            q = 1 if s["papeis"] else 20
            s["saiu"] += dentro * q
            titulo = __("Em um minuto, saíram {q} fichas").format(q=dentro * q) if dentro * q > 1 else __("Em um minuto, saiu 1 ficha")
            for _i in range(dentro):
                rede_muda_ficha(rede_copia_ficha(q), "vazou", q)
            if s["papeis"]:
                s["viu"]["papeisF"] = True
                texto = __("Cada uma viu só a própria ficha. Saíram 4.") if dentro > 1 else __("Viu só a própria ficha. Saiu 1.")
            else:
                texto = (__("Abriram qualquer cadastro. Saíram {q} fichas.") if dentro > 1 else __("Abriu qualquer cadastro. Saíram {q} fichas.")).format(q=dentro * q)
            s["foto"] = [["copia", True, q]] * dentro
            linhas.append(["traca", __("Quatro contas") if dentro > 1 else __("Computador esquecido"), texto])
            if s["troca"] and not s["sessao"]:
                linhas.append(["traca", __("Continuam dentro"), __("A senha mudou, mas a sessão não caiu.")])
        s["res"] = {"titulo": titulo, "linhas": linhas, "nota": nota}
        rede_confere()
        rede_marco()

    def rede_passo_celular():
        s = rede
        if not s["espera_cel"] or s["trans"]:
            return
        _rede_lembra()
        s["res"] = {"titulo": __("Porta aberta"), "linhas": [["gente", __("Da casa: entrou"),
            __("A aluna que perdeu o celular usou a chave reserva.")]], "nota": ""}
        rede_abre_celular()

    # ---------------- jogo inteiro ----------------

    def rede_responde(r):
        """Aplica o que a tela devolveu. Marcos da arena já estão aplicados."""
        if not isinstance(r, tuple):
            return
        acao = r[0]
        if acao == "modo":
            rede_comeca(r[1])
        elif acao == "cartao" and rede["cartao"]:
            rede_fecha_cartao()
        elif acao == "fechar" and rede["trans"] and not rede["cartao"] and not rede["fim"]:
            rede_fecha_sala()
        elif acao == "refazer":
            rede_refaz_sala()
        elif acao == "trocar":
            rede_troca_modo()
        elif acao == "voltar":
            rede_volta_passo()
        elif rede["cartao"] or rede["trans"]:
            # A camada nova espera a leitura, e a sala cumprida espera fechar: nada da arena responde.
            return
        elif acao == "ligar":
            rede_acende(r[1])
        elif acao == "grupo":
            rede_passo_grupo()
        elif acao == "minuto":
            rede_passo_minuto()
        elif acao == "celular":
            rede_passo_celular()
        elif acao == "rosto" and rede["limpa"]:
            rede_guarda_rosto(r[1])
        elif acao == "conta":
            rede_confere_conta(r[1])

    def rede_registro_id(rota=None):
        return "rede_%s_camadas" % im_rota(rota)

    def rede_aberta():
        """Fica no laboratório depois do convite. Save da semana 8 sem convite também entra."""
        return store.rede_convite is not None or store.im_semana_atual >= 8

    def rede_acertar_conta(op, saida):
        """No mapa: recusar não custa nada; parar no meio cobra uma vez e deixa retomar no mesmo bloco.
        Devolve True quando o jogo terminou e a atividade pode ser registrada."""
        if saida == "nao" and not im_acao_paga(op["valor"]):
            return False
        im_pagar_acao(op)
        # "pagas" cuida do tempo livre; o relógio tem conta própria, porque o save antigo pagava ao entrar
        # e só andava com o relógio ao terminar.
        relogio = im_registro_bloco().setdefault("relogio", [])
        if saida != "fim" and list(op["valor"]) not in relogio:
            relogio.append(list(op["valor"]))
            advance_minutes(op["min_acao"])
        return saida == "fim"

# Registro e conquista extras, iguais nas três rotas. Os oito registros e o final não mudam.
init 6 python:
    for _rede_rota in ("saude", "startup", "corporativo"):
        ROUTES[_rede_rota]["extras"].append({"id": "rede_%s_camadas" % _rede_rota, "title": _("Camadas, não muralha"),
            "text": _("Cada proteção segura uma coisa e deixa passar outra. Senha, segundo passo e chave cuidam da porta. Papéis, sessões, registro e alerta diminuem o estrago de quem entrou. O backup traz de volta o que foi apagado, mas não o que vazou.")})
        ROUTES[_rede_rota]["conquistas_extra"].append({"id": "rede_concluida", "var": "rede_concluida",
            "icone": "images/evolucao/rede/conquista.png", "title": _("Saída fechada"),
            "desc": _("Ajudou Helena e [NOME_NPC_ROOMMATE] a parar a saída de fichas do Portal do Aluno.")})
