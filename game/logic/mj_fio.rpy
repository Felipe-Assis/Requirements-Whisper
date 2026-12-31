# mj_fio.rpy
# Regras do minijogo "Fita e fio" (scene_17b). Parte 1: esconder de quem é uma ficha de treino, até
# ver que o problema é o lugar para onde ela vai. Parte 2: ligar cada frase do resumo à anotação de
# onde veio, consertar o rascunho e levar para a doutora assinar. Pessoas e ficha são inventadas.

default mj_fio = {}
default sa_fio_feito = False
default sa_conq_fio = False

# Depois de conquistas_extra (data/intermissoes_*.rpy, init 3).
init 4 python:
    ROUTES["saude"]["conquistas_extra"].append(
        {"id": "sa_conq_fio", "var": "sa_conq_fio", "cena": True, "title": _("O Fio da Meada"),
         "desc": _("Achou de onde veio cada frase de um resumo feito por IA.")})

init python:
    # Nome, idade mínima, trabalho, bairro e dia do grupo.
    FIO_GENTE = [("Seu Valdir", 60, "portaria", "Penha", "quarta"), ("Dona Cida", 60, "portaria", "Centro", "segunda"),
                 ("Seu Osmar", 60, "cozinha", "Penha", "quarta"), ("Wagner", 40, "portaria", "Penha", "quarta"),
                 ("Seu Nilo", 60, "portaria", "Penha", "segunda"), ("Rita", 40, "cozinha", "Centro", "quarta"),
                 ("Dona Zélia", 60, "cozinha", "Centro", "segunda"), ("Joel", 40, "portaria", "Centro", "segunda")]
    # Campo: (rótulo, o que está escrito, o que o lápis põe no lugar).
    FIO_CAMPOS = {
        "nome": (_("Nome"), _("Valdir Reis"), _("um paciente")),
        "idade": (_("Idade"), _("62 anos"), _("mais de 40 anos")),
        "prof": (_("Trabalho"), _("portaria"), _("algum serviço")),
        "bairro": (_("Bairro"), _("Penha"), _("zona norte")),
        "dia": (_("Grupo"), _("quarta-feira"), _("um dos grupos")),
        "alergia": (_("Cuidado"), _("alergia ao adesivo"), _("uma alergia"))}
    FIO_ORDEM = ("nome", "idade", "prof", "bairro", "dia", "alergia")
    # Frase da IA: (texto, anotação de onde veio).
    FIO_FRASES = {
        "goma": (_("Usa goma de 2 mg."), "n1"),
        "adesivo": (_("Usa adesivo todos os dias."), "n2"),
        "faltou": (_("Faltou a um encontro."), "n3"),
        "sono": (_("Está dormindo bem."), "nada")}
    FIO_FRASES_ORDEM = ("goma", "adesivo", "faltou", "sono")
    FIO_NOTAS = {"n3": _("Não veio no dia 10. Remarquei."), "n4": _("Ligar só depois das 18h."),
                 "n1": _("Goma 2 mg, até seis por dia."), "n2": _("Suspendi o adesivo: alergia.")}
    FIO_NOTAS_ORDEM = ("n3", "n4", "n1", "n2")

    def fio_num(k):
        return FIO_NOTAS_ORDEM.index(k) + 1

    def fio_nova():
        return {"parte": 1, "tapa": {}, "espera": False, "virada": False, "novo": False, "lugar": "",
                "fios": {}, "certa": False, "extra": False, "assinou": False, "erros": 0}

    def fio_combina(s, pessoa):
        nome, idade, prof, bairro, dia = pessoa
        t = s["tapa"]
        valdir = nome == "Seu Valdir"
        return ((t.get("nome") or valdir) and (t.get("idade") or idade == 60) and (t.get("prof") or prof == "portaria")
                and (t.get("bairro") or bairro == "Penha") and (t.get("dia") or dia == "quarta")
                and (not s["virada"] or bool(t.get("alergia")) or valdir))

    def fio_de_pe(s):
        return sum(1 for p in FIO_GENTE if fio_combina(s, p))

    def fio_todas(s):
        return len(s["fios"]) == len(FIO_FRASES)

    def fio_crit(s):
        if s["parte"] == 1:
            n, ok = fio_de_pe(s), s["lugar"] == "ok"
            alergia = s["tapa"].get("alergia")
            return [
                ("quem", __("Quem é de fora não descobre de quem é a ficha"), "ok" if ok or n >= 3 else "falta",
                 __("só a equipe do cuidado abre") if ok else __("Joseph sabe que é seu Valdir") if n == 1
                 else __("duas pessoas combinam, ainda é pouco") if n == 2 else __("{n} pessoas combinam").format(n=n)),
                ("serve", __("A doutora ainda lê a alergia, que muda o tratamento"), "nao" if alergia else "ok",
                 __("“uma alergia” não diz a quê") if alergia == "lapis" else __("a fita cobriu") if alergia else ""),
                ("onde", __("A ficha está no lugar onde vai ser resumida"), "ok" if ok else "falta",
                 "" if ok else __("escolha o lugar") if s["novo"] else __("ainda está na mesa")),
                # A parte 1 nunca fecha o jogo: falta conferir o texto da IA.
                ("texto", __("O texto da IA foi conferido"), "falta", __("é a parte 2"))]
        n = len(s["fios"])
        return [
            ("conf", __("Cada frase da IA foi conferida na anotação"), "ok" if fio_todas(s) else "falta",
             "" if fio_todas(s) else __("{n} de 4 já conferidas").format(n=n)),
            ("contra", __("Nenhuma frase diz o contrário da anotação"),
             "ok" if s["certa"] else "nao" if "adesivo" in s["fios"] else "falta",
             __("a IA errou a do adesivo") if "adesivo" in s["fios"] and not s["certa"] else ""),
            ("fora", __("Nada importante ficou de fora"), "ok" if s["extra"] else "falta",
             __("uma anotação sobrou") if fio_todas(s) and not s["extra"] else ""),
            ("ass", __("A doutora leu e assinou"), "ok" if s["assinou"] else "falta", "")]

    # ---------------- falas ----------------

    def _fio_f(quem, pose, texto):
        nome = {"developer_coding": NOME_DEVELOPER_CODING, "doutora_2": NOME_DOUTORA_2, "developer_ai": NOME_DEVELOPER_AI}[quem]
        return [quem + " " + pose, __(nome), texto]

    def _fio_lucas():
        return _fio_f("developer_ai", "thinking", __("Então com fita não dá. E se a gente mudar o lugar para onde a ficha vai?"))

    def _fio_joseph(s):
        n, t = fio_de_pe(s), s["tapa"]
        if n == 1 and not t.get("nome"):
            return _fio_f("developer_coding", "neutral", __("O nome está escrito aí. Valdir Reis. Nem precisei pensar."))
        if n == 1 and s["virada"] and not t.get("alergia"):
            return _fio_f("developer_coding", "serious", __("Só um deles teve essa alergia. É o seu Valdir."))
        if n == 1:
            sobra = [{"idade": __("a idade"), "prof": __("o trabalho"), "bairro": __("o bairro"), "dia": __("o dia do grupo")}[k]
                     for k in ("idade", "prof", "bairro", "dia") if not t.get(k)]
            lista = sobra[0] if len(sobra) == 1 else __("{a} e {b}").format(a=", ".join(sobra[:-1]), b=sobra[-1])
            return _fio_f("developer_coding", "neutral", __("Sem o nome, eu ainda leio {lista}. É o seu Valdir.").format(lista=lista))
        if n == 2:
            return _fio_f("developer_coding", "thinking", __("Fiquei entre dois. Com uma pergunta na recepção eu descubro qual."))
        if n < 8:
            return _fio_f("developer_coding", "thinking", __("Agora são {n}. Só com isso eu não acerto.").format(n=n))
        return _fio_f("developer_coding", "thinking", __("Nesta lista, pode ser qualquer um. Com outra lista na mão, eu já não garanto."))

    def fio_comeca(s):
        s["mao"] = "fita"
        mj_diz(s, _fio_f("developer_coding", "neutral", __("Eu vou fazer o papel de alguém de fora. Fica de pé quem combina com o que eu consigo ler. Se sobrar um só, eu sei quem é.")))
        s["ecos"] = [__("Escolha a fita, que esconde, ou o lápis, que troca por algo menos exato. Depois toque numa informação da ficha, ou arraste até ela. Tocar de novo desfaz.")]

    def fio_solta(s, p, k, xy=None):
        if s["parte"] == 1:
            if p in ("fita", "lapis"):
                s["mao"] = p  # a ferramenta continua na mão
                if k in FIO_CAMPOS:
                    fio_tapar(s, k, p)
                else:
                    mj_diz(s, _fio_f("developer_coding", "neutral", __("A fita e o lápis servem nas informações da ficha.")))
            elif p == "ficha":
                if k in ("net", "ok"):
                    fio_levar(s, k)
                else:
                    mj_diz(s, _fio_f("developer_ai", "thinking", __("A ficha inteira vai para um dos dois lugares.")))
        elif p in FIO_FRASES:
            if k in FIO_NOTAS or k == "nada":
                fio_ligar(s, p, k)
        elif p in ("n2", "n4"):
            if k == ("adesivo" if p == "n2" else "faltava"):
                fio_arrumar(s, p)
            else:
                mj_diz(s, _fio_f("doutora_2", "thinking", __("Essa anotação corrige a frase do adesivo.") if p == "n2" else __("Essa a IA deixou de fora. Tem um espaço para ela no fim do rascunho.")))
        elif p == "rascunho":
            if k == "doutora":
                fio_assinar(s)
            else:
                mj_diz(s, _fio_f("doutora_2", "neutral", __("Pode trazer para mim que eu leio.")))

    def fio_toca(s, k):
        if k in FIO_CAMPOS:
            mj_diz(s, _fio_f("developer_coding", "neutral", __("Escolha a fita ou o lápis primeiro.")))
        elif k == "ok":
            mj_diz(s, _fio_f("developer_ai", "thinking", __("É um serviço contratado pelo Instituto. Está combinado quem abre, o que fica guardado e por quanto tempo.")))
        elif k == "net":
            mj_diz(s, _fio_f("developer_ai", "thinking", __("Pode ser uma ferramenta ótima. Mas aqui ninguém combinou com a empresa o que ela faz com o texto.")))
        elif k in FIO_NOTAS:
            mj_diz(s, _fio_f("doutora_2", "neutral", __("Eu escrevi assim: “{t}”").format(t=__(FIO_NOTAS[k]))))
        else:
            mj_diz(s, _fio_f("developer_coding", "neutral", __("Escolha uma peça com borda amarela e depois o lugar dela.")))

    # ---------------- parte 1 ----------------

    def fio_tapar(s, k, como):
        if s["lugar"] or s["espera"]:
            return
        if s["tapa"].get(k) == como:
            del s["tapa"][k]
        else:
            s["tapa"][k] = como
        fio_depois(s)

    def fio_depois(s):
        alergia = s["tapa"].get("alergia")
        if not s["novo"] and fio_de_pe(s) >= 3:
            if not alergia:
                s["espera"] = True
                mj_diz(s, _fio_joseph(s), _fio_f("doutora_2", "thinking", __("Espera. Tem uma coisa que o Joseph não sabe.")))
                return
            s["novo"] = True
            mj_diz(s, _fio_joseph(s), _fio_f("doutora_2", "serious", __("Mas sem a alergia o resumo pode sugerir adesivo para quem não pode usar. Essa parte eu preciso ler.")), _fio_lucas())
            s["ecos"].append(__("Apareceram dois lugares. Leve a ficha inteira até um deles."))
        elif alergia == "lapis":
            mj_diz(s, _fio_f("doutora_2", "thinking", __("Alergia a quê? Camarão? Eu preciso saber que é ao adesivo.")))
        else:
            mj_diz(s, _fio_joseph(s))

    def fio_ouvir(s):
        s["espera"], s["virada"], s["novo"] = False, True, True
        mj_diz(s, _fio_f("doutora_2", "serious", __("Na quarta ele chegou com o braço vermelho, e o grupo inteiro viu. A alergia continua escrita na ficha.")),
               _fio_f("developer_coding", "thinking", __("Então os outros se sentam. Sobrou o seu Valdir de novo.")), _fio_lucas())
        s["ecos"].append(__("Apareceram dois lugares. Leve a ficha inteira até um deles."))

    def fio_levar(s, k):
        t = s["tapa"]
        if k == "net":
            if not t.get("nome"):
                mj_diz(s, _fio_f("developer_coding", "serious", __("Foi para a internet com o nome escrito. Foi o que aconteceu com as catorze.")))
            elif t.get("alergia"):
                mj_diz(s, _fio_f("doutora_2", "serious", __("Voltou assim: “Segue muito bem com o adesivo.” A IA não sabia da alergia, porque a gente escondeu.")))
            else:
                mj_diz(s, _fio_f("doutora_2", "serious", __("O resumo veio bom. Só que quem estava no grupo de quarta sabe que é ele.")))
            s["ecos"].append(__("A ficha volta para a mesa. Aqui, um dos critérios sempre fica de fora."))
            return
        s["lugar"], s["tapa"], s["mao"] = "ok", {}, None
        mj_diz(s, _fio_f("doutora_2", "positive", __("Aqui a ficha pode ficar inteira. Eu leio a alergia, e quem é de fora não entra.")),
               _fio_f("developer_coding", "neutral", __("Agora deu pra atender aos dois critérios de uma vez. Era só mudar pra onde a gente mandava a ficha.")))
        s["ecos"].append(__("Parte 1 pronta. Falta saber se o texto da IA está certo."))

    def fio_virar(s):
        s["parte"], s["mao"] = 2, None
        mj_diz(s, _fio_f("doutora_2", "neutral", __("À esquerda está o resumo que a IA escreveu. À direita, o que eu anotei. De onde saiu cada frase?")))
        s["ecos"] = [__("Leve cada frase até a anotação de onde ela veio. Se não achar, use “Não está na anotação”.")]

    # ---------------- parte 2 ----------------

    def fio_ligar(s, p, k):
        if p in s["fios"]:
            return
        if FIO_FRASES[p][1] != k:
            s["erros"] += 1
            mj_diz(s, _fio_f("doutora_2", "thinking", __("Está na anotação, sim. Procura mais um pouco.") if k == "nada" else __("Não é essa. Essa anotação fala de outra coisa.")))
            return
        s["fios"][p] = k
        rw_audio_sfx("cable_connect")
        falas = [{"goma": _fio_f("doutora_2", "positive", __("Isso. A dose está certa.")),
                  "adesivo": _fio_f("doutora_2", "serious", __("Veio daqui, sim. Só que eu escrevi que suspendi!")),
                  "faltou": _fio_f("doutora_2", "neutral", __("Certo. Ele faltou uma vez, e eu remarquei.")),
                  "sono": _fio_f("developer_coding", "serious", __("Ninguém anotou nada sobre sono. A IA completou por conta própria."))}[p]]
        if fio_todas(s):
            falas.append(_fio_f("developer_coding", "thinking", __("Tudo conferido. Agora falta consertar: tem uma frase errada e uma anotação que ficou de fora.")))
            s["ecos"].append(__("Leve as anotações da direita para os lugares certos do rascunho."))
        mj_diz(s, *falas)

    def fio_arrumar(s, p):
        if p == "n2":
            s["certa"] = True
            mj_diz(s, _fio_f("doutora_2", "positive", __("Agora está como eu escrevi.")))
        else:
            s["extra"] = True
            mj_diz(s, _fio_f("doutora_2", "neutral", __("Ele trabalha até as seis. Se eu ligar antes, ele não atende. Foi ele quem pediu.")))
        if s["certa"] and s["extra"]:
            s["ecos"].append(__("O rascunho está corrigido. Leve até a doutora."))

    def fio_assinar(s):
        s["assinou"] = True
        mj_diz(s, _fio_f("doutora_2", "positive", __("Li, corrigi e assinei. Levou dois minutos, e agora quem responde por esse texto sou eu.")))

    def _fio_esconder_tudo(s):
        s["tapa"] = {"nome": "fita", "idade": "fita", "prof": "fita"}
        fio_depois(s)

    def fio_dica(s):
        if s["parte"] == 1:
            if s["lugar"]:
                return (__("A primeira parte já está certa. O que falta conferir?"), __("Aperte “Ir para a parte 2”."), fio_virar)
            if s["espera"]:
                return (__("A doutora quer contar uma coisa. Melhor ouvir."), __("Aperte “Ouvir a doutora”."), fio_ouvir)
            if s["novo"]:
                return (__("Nesse serviço da internet ainda falta atender a um dos dois critérios. E se você tentar mandar a ficha para outro lugar?"),
                        __("Leve a ficha inteira para o ambiente do Instituto."), fio_levar, "ok")
            return (__("O nome é só uma das pistas. O que mais aponta para o seu Valdir?"),
                    __("Esconda o nome, a idade e o trabalho. Veja quantas pessoas continuam de pé."), _fio_esconder_tudo)
        falta = next((f for f in FIO_FRASES_ORDEM if f not in s["fios"]), None)
        if falta:
            alvo = FIO_FRASES[falta][1]
            pergunta = {"goma": __("A frase da goma tem uma dose. Que anotação fala dessa dose?"),
                        "adesivo": __("Quem falou de adesivo? Leia a anotação até o fim."),
                        "faltou": __("Faltou quando? Procure um dia."),
                        "sono": __("Procure alguma coisa sobre sono nas anotações. Achou?")}[falta]
            como = (__("Leve “{f}” até “Não está na anotação”.").format(f=__(FIO_FRASES[falta][0])) if alvo == "nada"
                    else __("Leve “{f}” até a anotação {n}.").format(f=__(FIO_FRASES[falta][0]), n=fio_num(alvo)))
            return (pergunta, como, fio_ligar, falta, alvo)
        if not s["certa"]:
            return (__("A IA diz que ele usa adesivo. E a anotação?"), __("Leve a anotação {n} até a frase errada.").format(n=fio_num("n2")), fio_arrumar, "n2")
        if not s["extra"]:
            return (__("Leia as anotações que não foram usadas. A IA deixou uma de fora."),
                    __("Leve a anotação {n} até o espaço do que faltou.").format(n=fio_num("n4")), fio_arrumar, "n4")
        if not s["assinou"]:
            return (__("Quem responde por este texto? Não é a IA, nem você."), __("Leve o rascunho corrigido até a doutora."), fio_assinar)
        return None

    def fio_fim(s):
        ok = not s["apoio"] and not s["erros"]
        como = []
        if ok:
            como.append(__("Testar a fita fazia parte. Depois, você ligou as quatro frases sem errar."))
        if s["apoio"]:
            como.append(__("{nome} ajudou no caminho.").format(nome=__(NOME_DEVELOPER_CODING)))
        if s["erros"]:
            como.append(__("Uma frase foi para o lugar errado antes de você achar o certo.") if s["erros"] == 1
                        else __("{n} tentativas foram para o lugar errado antes de você achar o certo.").format(n=s["erros"]))
        return {"titulo": __("Rascunho com fonte"), "ok": ok,
                "houve": __("Na internet, ou a ficha mostrava que era seu Valdir, ou perdia a alergia. Num ambiente aprovado, ela pôde ficar inteira. Depois você conferiu o resumo: duas frases batiam, uma dizia o contrário, uma não estava em lugar nenhum, e um pedido do paciente tinha ficado de fora."),
                "fica": __("Tirar o nome não basta para esconder uma pessoa. E texto de IA é rascunho: dá para mostrar de onde veio cada frase, e alguém lê e assina."),
                "avalia": (__("De primeira.") if ok else __("Com apoio.") if s["apoio"] else __("Corrigiu no caminho.")) , "como": " ".join(como),
                "nota": __("Rascunho com fonte"), "conquista": __("O Fio da Meada")}

    def fio_registra(s, r):
        # Só a primeira conclusão fica anotada; jogar de novo não apaga nem melhora.
        if not store.sa_fio_feito:
            store.sa_fio_feito = True
            decisao("sa_ia_conferir", r["ok"])
            im_registrar_extra("saude_extra_fonte")
            store.sa_conq_fio = True

    MJ["fio"] = {
        "var": "mj_fio", "nova": fio_nova, "crit": fio_crit, "dica": fio_dica, "solta": fio_solta, "toca": fio_toca,
        "comeca": fio_comeca, "ouvir": fio_ouvir, "virar": fio_virar, "fim": fio_fim, "registra": fio_registra,
        "decisao": "sa_ia_conferir", "ajudante": ("developer_coding thinking", NOME_DEVELOPER_CODING), "sair": _("Deixar com a equipe"),
        "abre": {"pose": "doutora_2 thinking", "onde": _("Segunda-feira, 14h10. ByeByeFumo, o sistema que ajuda quem quer parar de fumar."),
                 "titulo": _("Catorze resumos"),
                 "historia": _("Para ganhar tempo, a Dra. Nathalia colou catorze fichas de pacientes num chat de IA da internet. Os resumos voltaram bem escritos, e um deles estava errado."),
                 "faca": _("Com Joseph, você vai testar uma ficha inventada, em duas partes curtas. Na primeira: dá para esconder de quem ela é? Na segunda: dá para confiar no texto que a IA devolveu?")}}
