# mj_celular.rpy
# Regras do minijogo "Passa o celular" (st_16b). O mesmo botão mostra outra coisa na mão de cada
# pessoa. O jogador testa uma cópia do app "Caiu?", com nomes inventados, e escolhe onde pôr a
# trava. Mudou o app, os testes voltam a zero.

default mj_celular = {}
default st_cel_feito = False
default st_conq_mao = False

# Depois de conquistas_extra (data/intermissoes_*.rpy, init 3).
init 4 python:
    ROUTES["startup"]["conquistas_extra"].append(
        {"id": "st_conq_mao", "var": "st_conq_mao", "cena": True, "title": _("De Mão em Mão"),
         "desc": _("Testou o app de Vinícius na mão de três pessoas até fechar a lista.")})

init python:
    CEL_GENTE = {"vini": ("st_ceo", NOME_ST_CEO, _("fez o app")), "davi": ("st_mobile", NOME_ST_MOBILE, _("se inscreveu")),
                 "otavio": ("st_techlead", NOME_ST_TECHLEAD, _("só achou o link"))}
    CEL_ORDEM = ("vini", "davi", "otavio")
    CEL_BOTOES = (("cad", _("Meu cadastro")), ("lista", _("Quem se inscreveu")),
                  ("aviso", _("Testar o aviso da bolsa")), ("mudar", _("Mudar o telefone de Marta")))
    CEL_LISTA = (("Marta Dez", "99999-0010"), ("Zico da Vila", "99999-0011"), ("Davi", "99999-0012"), ("Formiga", "99999-0013"))
    CEL_TRAVAS = (("porta", _("Na entrada do app"), _("uma senha para abrir")),
                  ("lista", _("Na lista toda"), _("ninguém mais abre a lista")),
                  ("linha", _("Em cada nome da lista"), _("cada pessoa só abre o seu")))

    # O que o botão faz: (tipo, texto do celular, pose de quem está com ele, fala).
    # tipo: "bom", "ruim" (aberto demais, ou quebrado) ou "nada" (não prova nada).
    # Texto "*" é a lista inteira; "=" é só a linha de quem está com o celular.
    CEL_T = {
        "": {
            "vini": {"cad": ("bom", _("Oi, Vinícius!"), "neutral", _("Olha aí, meu, funciona!")),
                     "lista": ("bom", "*", "neutral", _("Essa é a lista. É todo mundo que se inscreveu.")),
                     "aviso": ("bom", _("Caiu! Sua bolsa entrou."), "neutral", _("Chegou na hora. Era isso que eu queria quando era bolsista.")),
                     "mudar": ("nada", _("Telefone de Marta mudou para 00000-0000."), "thinking", _("Mudou? Eu só apertei para ver se dava..."))},
            "davi": {"cad": ("bom", _("Oi, Vinícius!"), "thinking", _("Pô, por que ele me chama de Vinícius?")),
                     "lista": ("ruim", "*", "serious", _("Eu estou vendo o telefone da Marta. E o de todo mundo.")),
                     "aviso": ("bom", _("Caiu! Sua bolsa entrou."), "neutral", _("Esse aviso eu queria ter, de verdade.")),
                     "mudar": ("ruim", _("Telefone de Marta mudou para 00000-0000."), "serious", _("Eu mudei o número dela. Agora ela não recebe mais o aviso."))},
            "otavio": {"cad": ("nada", _("Oi, Vinícius!"), "thinking", _("Veja bem, eu nem me inscrevi. E ele acha que eu sou o Vinícius.")),
                       "lista": ("ruim", "*", "serious", _("Eu não tenho conta nenhuma, e a lista inteira abriu para mim.")),
                       "aviso": ("nada", _("Caiu! Sua bolsa entrou."), "neutral", _("Minha última bolsa foi em 1994. Este teste não vale para mim.")),
                       "mudar": ("ruim", _("Telefone de Marta mudou para 00000-0000."), "serious", _("Eu não só vejo os dados. Eu consigo mudar também."))}},
        "porta": {
            "vini": {"cad": ("bom", _("Senha certa. Oi, Vinícius!"), "neutral", _("Pediu senha! Agora ficou seguro, não ficou?")),
                     "lista": ("bom", "*", "neutral", _("Para mim continua tudo aqui.")),
                     "aviso": ("bom", _("Caiu! Sua bolsa entrou."), "neutral", _("O aviso chegou.")),
                     "mudar": ("nada", _("Telefone de Marta mudou para 00000-0000."), "thinking", _("Ainda dá para mudar o dela..."))},
            "davi": {"cad": ("bom", _("Senha certa. Oi, Davi!"), "neutral", _("Boa, agora ele sabe que sou eu.")),
                     "lista": ("ruim", "*", "serious", _("Entrei com a minha senha e continuo vendo a Marta.")),
                     "aviso": ("bom", _("Caiu! Sua bolsa entrou."), "neutral", _("O aviso está chegando.")),
                     "mudar": ("ruim", _("Telefone de Marta mudou para 00000-0000."), "serious", _("Mesmo com senha, eu mudei o número dela."))},
            "otavio": {"cad": ("bom", _("Digite a senha."), "neutral", _("Aqui eu parei. Está certo.")),
                       "lista": ("ruim", "*", "serious", _("O link da lista abre direto, sem passar pela tela de senha.")),
                       "aviso": ("nada", _("Digite a senha."), "neutral", _("Também parei aqui.")),
                       "mudar": ("ruim", _("Telefone de Marta mudou para 00000-0000."), "serious", _("Pelo link eu ainda mudo o telefone dela."))}},
        "lista": {
            "vini": {"cad": ("bom", _("Oi, Vinícius!"), "neutral", _("Eu consigo entrar.")),
                     "lista": ("nada", _("Acesso negado."), "thinking", _("Nem eu abro mais a lista?")),
                     "aviso": ("ruim", _("Erro: nenhum destinatário."), "thinking", _("Ele não sabe mais para quem mandar. E era só para isso que ele servia!")),
                     "mudar": ("bom", _("Acesso negado."), "neutral", _("Ninguém muda nada."))},
            "davi": {"cad": ("ruim", _("Erro: cadastro não encontrado."), "thinking", _("Sumiu até o meu cadastro.")),
                     "lista": ("ruim", _("Acesso negado."), "thinking", _("Não vejo o telefone dos outros. Só que nem o meu eu vejo.")),
                     "aviso": ("ruim", _("Erro: nenhum destinatário."), "serious", _("Pô, a bolsa caiu e ele não avisou.")),
                     "mudar": ("bom", _("Acesso negado."), "neutral", _("Não consigo mudar o dela. Nem o meu."))},
            "otavio": {"cad": ("bom", _("Faça seu cadastro."), "neutral", _("Justo. Eu não me inscrevi.")),
                       "lista": ("bom", _("Acesso negado."), "neutral", _("Fechou para mim. Quero ver se ainda funciona para quem se inscreveu.")),
                       "aviso": ("nada", _("Faça seu cadastro."), "neutral", _("Justo também.")),
                       "mudar": ("bom", _("Acesso negado."), "neutral", _("Não consigo mudar."))}},
        "linha": {
            "vini": {"cad": ("bom", _("Oi, Vinícius!"), "neutral", _("Esse sou eu.")),
                     "lista": ("bom", "=", "thinking", _("Só aparece o meu. É, eu também não preciso ver o telefone de todo mundo.")),
                     "aviso": ("bom", _("Caiu! Sua bolsa entrou."), "neutral", _("E o aviso continua chegando, meu!")),
                     "mudar": ("bom", _("Você só muda o seu."), "neutral", _("Nem eu mexo no dela. Bom."))},
            "davi": {"cad": ("bom", _("Oi, Davi!"), "neutral", _("Agora acertou o meu nome.")),
                     "lista": ("bom", "=", "neutral", _("Só a minha linha. Fechou.")),
                     "aviso": ("bom", _("Caiu! Sua bolsa entrou."), "neutral", _("O aviso continua chegando.")),
                     "mudar": ("bom", _("Você só muda o seu."), "neutral", _("O da Marta eu não consigo mudar."))},
            "otavio": {"cad": ("bom", _("Faça seu cadastro."), "neutral", _("Correto. Eu não me inscrevi.")),
                       "lista": ("bom", _("Nada para mostrar."), "neutral", _("Não aparece nada. Era isso que eu queria ver.")),
                       "aviso": ("nada", _("Faça seu cadastro."), "neutral", _("Correto de novo.")),
                       "mudar": ("bom", _("Faça seu cadastro."), "neutral", _("Não consigo mexer em nada."))}},
    }

    def cel_nova():
        # ok: "pessoa_botao" -> "ok" ou "nao", só da versão atual do app.
        return {"dono": "vini", "trava": "", "vis": None, "ok": {}, "achou": False, "primeira": "", "versao": 1, "mudou": False}

    def cel_f(p, pose, texto):
        return [CEL_GENTE[p][0] + " " + pose, __(CEL_GENTE[p][1]), texto]

    def cel_viram(s):
        return sum(1 for p in CEL_ORDEM if p + "_lista" in s["ok"])

    def cel_junta(*valores):
        """Um "nao" reprova; falta quem não testou; só passa com todos."""
        return "nao" if "nao" in valores else "ok" if all(v == "ok" for v in valores) else "falta"

    def cel_crit(s):
        o = s["ok"]
        a, b = o.get("davi_lista"), o.get("otavio_lista")
        md, mo = o.get("davi_mudar"), o.get("otavio_mudar")
        mudar = cel_junta(md, mo)
        avisos = [o[k] for k in ("davi_aviso", "vini_aviso") if k in o]
        aviso = "falta" if not avisos else "nao" if "nao" in avisos else "ok"
        n = cel_viram(s)
        return [
            ("davi", __("Quem se inscreveu vê só o próprio telefone"), a or "falta",
             __("teste com Davi") if not a else "" if a == "ok" else __("Davi não vê nem o dele") if s["trava"] == "lista" else __("Davi viu o de todos")),
            ("otavio", __("Quem não se inscreveu não vê telefone nenhum"), b or "falta",
             __("teste com Otávio") if not b else __("Otávio viu a lista toda") if b == "nao" else ""),
            ("mudar", __("Ninguém muda o telefone de outra pessoa"), mudar,
             __("o de Marta foi trocado") if mudar == "nao" else "" if mudar == "ok"
             else __("falta Otávio tentar") if md else __("falta Davi tentar") if mo else __("teste com Davi e com Otávio")),
            ("aviso", __("O aviso da bolsa continua chegando"), aviso,
             __("teste com Davi ou com Vinícius") if aviso == "falta" else __("a trava bloqueou o aviso") if aviso == "nao" else ""),
            ("tres", __("Os três abriram a lista nesta versão do app"), "ok" if n == 3 else "falta", __("{n} de 3 já abriram").format(n=n))]

    def cel_comeca(s):
        mj_diz(s, cel_f("vini", "neutral", __("Pode apertar tudo. É só uma cópia, e os nomes são inventados.")))
        s["ecos"] = [__("Aperte os botões do celular. Para testar como outra pessoa, toque nela ou arraste o celular até ela.")]

    def cel_apertar(s, b):
        tipo, texto, pose, fala = CEL_T[s["trava"]][s["dono"]][b]
        s["vis"] = b
        if texto == _("Telefone de Marta mudou para 00000-0000."):
            s["mudou"] = True
        if tipo != "nada" or b == "lista":
            s["ok"][s["dono"] + "_" + b] = "nao" if tipo == "ruim" else "ok"
        falas = [cel_f(s["dono"], pose, __(fala))]
        if tipo == "ruim" and not s["achou"]:
            s["achou"] = True
            falas.append(cel_f("vini", "thinking", __("Eu apertei esse botão umas vinte vezes. Só que sempre com o meu cadastro.")))
            falas.append(cel_f("otavio", "thinking", __("Então precisa de uma trava. Onde você põe?")))
            s["ecos"].append(__("Apareceu uma trava. Escolha a trava e depois um dos três lugares."))
        mj_diz(s, *falas)

    def cel_passar(s, p):
        if p == s["dono"]:
            mj_diz(s, cel_f(p, "neutral", __("O celular já está comigo.")))
            return
        s["dono"], s["vis"] = p, None
        rw_audio_sfx("phone_pick")
        mj_diz(s, cel_f(p, "neutral", {"vini": __("Deixa comigo. Esse eu conheço."), "davi": __("Eu me inscrevi ontem. Deixa eu ver."),
                                       "otavio": __("Eu não me inscrevi. Faz de conta que alguém me mandou o link.")}[p]))
        s["ecos"].append(__("Agora quem aperta é {nome}.").format(nome=__(CEL_GENTE[p][1])))

    def cel_travar(s, k):
        if s["trava"] == k:
            mj_diz(s, cel_f("otavio", "neutral", __("A trava já está aí.")))
            return
        s["trava"], s["vis"], s["ok"], s["mudou"] = k, None, {}, False
        s["primeira"] = s["primeira"] or k
        s["versao"] += 1
        mj_diz(s, cel_f("otavio", "thinking", __("Mudou o app, então os testes de antes não valem mais. Precisa testar de novo.")))
        s["ecos"].append(__("Versão {n}: os testes voltaram a zero. Passe o celular e teste com os três.").format(n=s["versao"]))

    def cel_solta(s, p, k, xy=None):
        travas = [t[0] for t in CEL_TRAVAS]
        if p == "celular":
            if k in CEL_GENTE:
                cel_passar(s, k)
            else:
                mj_diz(s, cel_f("otavio", "neutral", __("O celular vai para uma pessoa.")))
        elif p == "trava":
            if k in travas:
                cel_travar(s, k)
            else:
                mj_diz(s, cel_f("otavio", "neutral", __("A trava vai numa parte do app.")))

    def cel_toca(s, k):
        if k in CEL_GENTE:
            cel_passar(s, k)
        else:
            nome, explica = next((t[1], t[2]) for t in CEL_TRAVAS if t[0] == k)
            mj_diz(s, cel_f("otavio", "thinking", __("{lugar}: {explica}. Se for aí, escolha a trava e depois este lugar.").format(lugar=__(nome), explica=__(explica))))

    def _cel_teste(s, p, b):
        s["dono"] = p
        cel_apertar(s, b)

    def cel_dica(s):
        o = s["ok"]

        def passo(p, b, pergunta):
            botao = __(dict(CEL_BOTOES)[b])
            return (pergunta, __("Passe o celular para {nome} e aperte “{b}”.").format(nome=__(CEL_GENTE[p][1]), b=botao), _cel_teste, p, b)

        if "nao" in o.values():
            return ({"": __("O telefone está aberto para quem não devia. Onde você põe a trava?"),
                     "porta": __("A senha está na entrada. O telefone de Marta está na lista."),
                     "lista": __("A trava pegou todo mundo, até quem devia receber o aviso.")}.get(s["trava"], __("O que falhou nesta versão?")),
                    __("Ponha a trava em cada nome da lista. Assim cada pessoa só abre o dela."), cel_travar, "linha")
        if "davi_lista" not in o:
            return passo("davi", "lista", __("Vinícius testou no celular dele. Quem mais usa este app?"))
        if "otavio_lista" not in o:
            return passo("otavio", "lista", __("E quem só recebeu o link, sem se inscrever?"))
        if "davi_mudar" not in o:
            return passo("davi", "mudar", __("Já vimos quem consegue ler. E quem consegue mudar?"))
        if "otavio_mudar" not in o:
            return passo("otavio", "mudar", __("Davi não consegue mudar. E quem nem se inscreveu?"))
        if "davi_aviso" not in o and "vini_aviso" not in o:
            return passo("davi", "aviso", __("Está tudo fechado. Mas o app ainda faz o que prometia?"))
        if "vini_lista" not in o:
            return passo("vini", "lista", __("Falta alguém abrir a lista nesta versão."))
        return None

    def cel_fim(s):
        ok = not s["apoio"] and s["primeira"] == "linha"
        como = []
        if ok:
            como.append(__("Você acertou o lugar da trava na primeira vez."))
        if s["apoio"]:
            como.append(__("{nome} ajudou no caminho.").format(nome=__(NOME_ST_TECHLEAD)))
        if s["primeira"] and s["primeira"] != "linha":
            como.append(__("A primeira trava não resolveu, e o teste mostrou por quê."))
        return {"titulo": __("Três pessoas, uma lista fechada"), "ok": ok,
                "houve": __("Na cópia de teste, cada pessoa vê e muda só o que é dela, e o aviso da bolsa continua chegando. O app de verdade continua fora do ar: isto foi só para entender o que deu errado."),
                "fica": __("Só testar com o próprio cadastro não basta. A trava precisa proteger os dados mesmo quando alguém abre a lista sem passar pela tela. Depois de mudar o app, repita os testes com os três."),
                "avalia": __("De primeira.") if ok else __("Com apoio.") if s["apoio"] else __("Corrigiu no caminho."), "como": " ".join(como),
                "nota": __("Protótipo aposentado"), "conquista": __("De Mão em Mão")}

    def cel_registra(s, r):
        if not store.st_cel_feito:
            store.st_cel_feito = True
            decisao("st_vc_trava", r["ok"])
            im_registrar_extra("st_extra_prototipo")
            store.st_conq_mao = True

    MJ["celular"] = {
        "var": "mj_celular", "nova": cel_nova, "crit": cel_crit, "dica": cel_dica, "solta": cel_solta, "toca": cel_toca,
        "comeca": cel_comeca, "apertar": cel_apertar, "fim": cel_fim, "registra": cel_registra,
        "decisao": "st_vc_trava", "ajudante": ("st_techlead thinking", NOME_ST_TECHLEAD), "sair": _("Deixar com a equipe"),
        "abre": {"pose": "st_ceo neutral", "onde": _("Sexta-feira, 9h30. Coworking da GranaGo."), "titulo": _("O app de duas noites"),
                 "historia": _("Vinícius pediu a uma IA um app que avisa quando a bolsa de estudos cai na conta. Ficou pronto em duas noites, e 212 pessoas já deixaram o telefone lá. Ele testou em dois celulares, os dois dele."),
                 "faca": _("Você vai testar uma cópia, com nomes inventados. Passe o celular de uma pessoa para outra e aperte os botões: o mesmo botão pode mostrar outra coisa. Se algo estiver aberto demais, escolha onde pôr a trava.")}}
