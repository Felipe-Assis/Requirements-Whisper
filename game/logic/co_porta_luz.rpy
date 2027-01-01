# co_porta_luz.rpy
# Regras do minijogo "Porta fechada, luz acesa" (co_16b). O ataque já aconteceu: o jogador só
# dá as ordens da defesa. Aqui não há tela: só estado (co_porta) e funções que mexem nele.
# Tela em scripts/mechanics/co_porta_luz.rpy. Protótipo aprovado: proposta-temas/minijogos.html.
# O estado usa só listas, dicts, textos e números, para save, load e rollback.

default co_porta = {}
# O que a história pode citar depois, na própria co_16b.
default co_porta_feita = False
default co_porta_caiu = False
default co_porta_perdeu = False
default co_conq_plantao = False

# Depois das listas de data/intermissoes_*.rpy (init 3). "cena" separa a seção na tela de conquistas.
init 4 python:
    ROUTES["corporativo"]["conquistas_extra"].append(
        {"id": "co_conq_plantao", "var": "co_conq_plantao", "cena": True,
         "title": _("Plantão das Sete e Quinze"),
         "desc": _("Comandou a primeira hora do incidente do começo ao fim.")})

init python:
    CO_PORTA_LUGARES = ("agenda", "senhas", "registro", "telefone", "chave")
    CO_PORTA_GENTE = {"kaua": "co_dev", "jorge": "co_legado"}
    CO_PORTA_ULTIMA_HORA = 7 * 60 + 50  # a cena continua às 7h50

    def co_porta_nome(p):
        return __(NOME_CO_DEV) if p == "kaua" else __(NOME_CO_LEGADO)

    def co_porta_hora(m):
        return "%dh%02d" % (m // 60, m % 60)

    def co_porta_num(n):
        return "{:,}".format(n).replace(",", ".")

    def co_porta_nova():
        """Partida nova, na tela de abertura."""
        return {
            "fase": "abre", "hora": 7 * 60 + 15, "rodada": 0,
            "dentro": True, "senha": False, "salvo": False, "viu": False, "avisou": False,
            "conta2": False, "luz": True, "nomes": 4000, "caiu": False, "voltou": 0, "golpe": False,
            # [hora, texto, rodada em que entrou]
            "registro": [["3h38", __("senha de Edson trocada por telefone"), 0],
                         ["3h40", __("entrada na conta de Edson"), 0],
                         ["3h52", __("senha do almoxarifado trocada por telefone"), 0],
                         ["4h20", __("cópia de contatos"), 0],
                         ["5h50", __("cópia de contatos"), 0],
                         ["7h10", __("cópia de contatos"), 0]],
            "pos": {}, "mao": None, "mov": 0,
            "pilha": [], "falas": [], "ecos": [], "novos": [],
            "apoio": False, "dica": 0, "dica_de": "", "resumo": None,
        }

    CO_PORTA_MUNDO = ("hora", "rodada", "dentro", "senha", "salvo", "viu", "avisou", "conta2",
                      "luz", "nomes", "caiu", "voltou", "golpe")

    def co_porta_copia(s):
        """Só o que muda numa rodada, para "Voltar uma rodada"."""
        c = dict((k, s[k]) for k in CO_PORTA_MUNDO)
        c["registro"] = [list(l) for l in s["registro"]]
        return c

    def co_porta_lugar(s, k):
        """(nome, tarefa, explicação do Jorge, estado visível)."""
        if k == "agenda":
            return (__("Agenda de contatos"), __("Encerrar a sessão de quem está dentro"),
                    __("Ele entrou com a conta do Edson e continua lá dentro, copiando. Só sai se alguém encerrar a sessão.") if s["dentro"]
                    else __("Vazia. Se a senha ainda for a velha, ele entra de novo."),
                    __("O invasor está aqui, copiando") if s["dentro"] else __("Ninguém aqui"))
        if k == "senhas":
            estado = __("Senha de Edson: nova") if s["senha"] else __("Senha de Edson: ainda a do golpe")
            if s["senha"] and s["viu"]:
                estado += ". " + (__("Almoxarifado: nova") if s["conta2"] else __("Almoxarifado: ainda a do golpe"))
            return (__("Central de senhas"), __("Trocar uma senha roubada"),
                    __("Mudar a senha impede que ele entre de novo. Mas se já entrou, continua lá até a gente encerrar a sessão. Esse sistema é antigo."), estado)
        if k == "registro":
            return (__("Arquivo"), __("Copiar o registro"),
                    __("O registro conta quem entrou e a que horas. Só cabem seis linhas, e linha nova apaga a mais velha."),
                    __("Cópia guardada fora do servidor") if s["salvo"] else __("Sem cópia"))
        if k == "telefone":
            return (__("Telefone"), __("Ligar para o dono da conta"),
                    __("O Edson está na rua desde ontem. Ligue no número do cadastro, não no de quem ligou de madrugada."),
                    __("Edson já sabe") if s["avisou"] else __("Edson não sabe de nada"))
        return (__("Chave geral"), __("Desligar o servidor inteiro"),
                __("Expulsa o invasor e todo mundo junto. A central abre às oito e precisa disso ligado."),
                __("Desligada") if not s["luz"] else __("Ligada, em alerta") if s["dentro"] else __("Ligada"))

    def co_porta_criterios(s):
        """[(id, frase, "ok" | "falta" | "nao", motivo)]. Marcam-se sozinhos, a partir do estado."""
        lista = [
            ("fora", __("O invasor está fora do sistema"), "falta" if s["dentro"] else "ok",
             __("está copiando nomes agora") if s["dentro"] else ""),
            ("senha", __("A senha que ele roubou não abre mais"), "ok" if s["senha"] else "falta", ""),
            ("registro", __("O registro da noite tem uma cópia segura"), "ok" if s["salvo"] else "falta",
             ("" if s["viu"] else __("só do que sobrou: a madrugada já tinha sumido")) if s["salvo"] else __("só existe no servidor")),
        ]
        if s["viu"]:
            # Requisito que nasce de evidência: só existe para quem leu o registro a tempo.
            lista.append(("conta2", __("A segunda conta trocada de madrugada está fechada"),
                          "ok" if s["conta2"] else "falta", "" if s["conta2"] else __("é a do almoxarifado")))
        lista.append(("edson", __("Edson sabe o que fizeram com a conta dele"), "ok" if s["avisou"] else "falta", ""))
        lista.append(("luz", __("O sistema está no ar para o atendimento das oito"), "ok" if s["luz"] else "nao",
                      __("cuide para não cair") if s["luz"] else __("o servidor está desligado")))
        return lista

    def co_porta_pronta(s):
        return all(c[2] == "ok" for c in co_porta_criterios(s))

    def co_porta_anotar(s, texto):
        s["registro"].append([co_porta_hora(s["hora"]), texto, s["rodada"]])
        if s["salvo"]:
            # A cópia não perde a madrugada: some uma linha do meio.
            if len(s["registro"]) > 8:
                del s["registro"][6]
        else:
            while len(s["registro"]) > 6:
                del s["registro"][0]

    def co_porta_conferir(s, antes):
        """Diz em palavras o que mudou na lista de critérios."""
        velhos = dict((c[0], c) for c in antes)
        s["novos"] = []
        for cid, frase, estado, motivo in co_porta_criterios(s):
            velho = velhos.get(cid)
            if velho is None:
                aviso = __("Critério novo: {t}").format(t=frase)
            elif velho[2] == estado:
                continue
            elif estado == "ok":
                aviso = __("Pronto: {t}").format(t=frase)
            elif estado == "nao":
                aviso = __("Não passou: {t} ({m})").format(t=frase, m=motivo)
            else:
                aviso = __("Voltou a faltar: {t}").format(t=frase)
            s["novos"].append(cid)
            s["ecos"].append(aviso)
        if s["novos"]:
            s["dica"], s["dica_de"] = 0, ""
        if co_porta_pronta(s):
            s["ecos"].insert(0, __("Todos os critérios estão prontos. Pode concluir."))

    def co_porta_agir(s):
        """Uma rodada: cinco minutos, as ordens dadas e a resposta do invasor."""
        if co_porta_pronta(s) or not (s["pos"] or not s["luz"]):
            return
        antes = co_porta_criterios(s)
        s["pilha"].append(co_porta_copia(s))
        quem = dict((lugar, p) for p, lugar in s["pos"].items())
        falas, eco = [], ""
        kaua, jorge = __(NOME_CO_DEV), __(NOME_CO_LEGADO)

        def diz(lugar, pose, do_kaua, do_jorge):
            if quem[lugar] == "jorge":
                falas.append(["co_legado " + ("neutral" if pose == "serious" else pose), jorge, do_jorge])
            else:
                falas.append(["co_dev " + pose, kaua, do_kaua])

        estava_fora = not s["dentro"]
        s["rodada"] += 1
        s["hora"] = min(CO_PORTA_ULTIMA_HORA, s["hora"] + 5)
        if not s["luz"]:
            s["luz"] = True
            falas.append(["co_legado neutral", jorge, __("Religuei o servidor. A central voltou.")])
        if "agenda" in quem:
            if s["dentro"]:
                s["dentro"] = False
                co_porta_anotar(s, __("sessão de Edson encerrada"))
                diz("agenda", "serious", __("Encerrei a sessão. Caiu!"), __("Pus o moço para fora. Sem barulho."))
            else:
                diz("agenda", "thinking", __("Não tem ninguém aqui agora."), __("Vazia. Fico de olho."))
        if "senhas" in quem:
            if not s["senha"]:
                s["senha"] = True
                co_porta_anotar(s, __("senha de Edson trocada, com confirmação"))
                if s["dentro"]:
                    diz("senhas", "serious", __("Troquei a senha e ele continua lá! Por quê?"), __("Troquei. Ele nem percebeu: já estava dentro."))
                    if quem["senhas"] == "kaua":
                        falas.append(["co_legado thinking", jorge, __("Você trocou a fechadura com ele do lado de dentro.")])
                    else:
                        falas.append(["co_dev thinking", kaua, __("Então a gente trancou ele com a gente?")])
                else:
                    diz("senhas", "neutral", __("Senha nova. A chave que ele tem não serve mais."), __("Senha nova. E não anotei em papel nenhum."))
            elif s["viu"] and not s["conta2"]:
                s["conta2"] = True
                co_porta_anotar(s, __("senha do almoxarifado trocada, com confirmação"))
                diz("senhas", "neutral", __("Almoxarifado fechado. Liguei antes para confirmar. Eles também não pediram nada!"),
                    __("Fechei a do almoxarifado. Confirmei por telefone primeiro."))
            else:
                diz("senhas", "thinking", __("Aqui já está tudo trocado."), __("Já trocamos essa. Vai gastar o teclado."))
        if "registro" in quem:
            if not s["salvo"]:
                s["salvo"] = True
                s["viu"] = any(l[0] == "3h52" for l in s["registro"])
                diz("registro", "neutral", __("Copiei o registro pra fora do servidor. Agora, se apagarem o que tá lá, eu ainda tenho a cópia."),
                    __("Guardei uma cópia do registro fora do servidor. Aqui dentro qualquer um pode apagar o original."))
                falas.append(["co_dev thinking", kaua, __("Olha a linha das 3h52. Trocaram outra senha esta noite: a do almoxarifado.") if s["viu"]
                              else __("As linhas da madrugada já tinham sumido. Ficou só o que veio depois.")])
            else:
                diz("registro", "thinking", __("A cópia já está guardada."), __("Está guardado, menino."))
        if "telefone" in quem:
            nome = __("{nome}, ao telefone").format(nome=__(NOME_CO_SOLICITANTE))
            falas.append(["co_solicitante neutral", nome,
                          __("Já me avisaram! Continuo em cima da escada.") if s["avisou"]
                          else __("Eu? Não pedi senha nenhuma! Estou em cima de uma escada. Desço e ligo de volta.")])
            s["avisou"] = True
        if "chave" in quem:
            s["luz"], s["dentro"], s["caiu"] = False, False, True
            if not s["salvo"]:
                s["registro"] = []
            co_porta_anotar(s, __("servidor desligado"))
            falas.append(["co_legado serious", jorge, __("Parou tudo. A central também. Ainda bem que o registro já tinha cópia.") if s["salvo"]
                          else __("Parou tudo. A central também. E o registro que estava na memória foi junto.")])

        # A vez do invasor.
        if s["luz"]:
            if s["dentro"]:
                s["nomes"] = min(6000, s["nomes"] + 300)
                co_porta_anotar(s, __("cópia de contatos"))
                eco = __("Enquanto isso, o invasor copiou mais 300 nomes.")
            elif estava_fora and not s["senha"]:
                s["dentro"] = True
                s["voltou"] += 1
                s["nomes"] = min(6000, s["nomes"] + 300)
                co_porta_anotar(s, __("entrada na conta de Edson"))
                falas.append(["co_dev serious", kaua, __("Ué. Voltou!")])
                falas.append(["co_legado thinking", jorge, __("Voltou com a mesma senha. Ninguém trocou.")])
                eco = __("O invasor entrou de novo e copiou mais 300 nomes.")
            elif s["senha"] and estava_fora and not s["golpe"]:
                s["golpe"] = True
                falas.append(["", __("Alguém, ao telefone da central"), __("Bom dia! Aqui é o Edson. Perdi a senha de novo.")])
                falas.append(["co_dev serious", kaua, __("O Edson de verdade já falou com a gente! Tava em cima de uma escada e disse que não pediu senha nenhuma.") if s["avisou"]
                              else __("Não troquei nada. Mas o Edson ainda nem sabe que tem outro Edson.")])
                eco = __("O invasor tentou o mesmo golpe outra vez. Não colou.")
            elif s["senha"]:
                eco = __("O invasor tentou a senha velha. Não abriu.")
            else:
                eco = __("Agora o invasor está do lado de fora, com a senha velha na mão.")
        s["pos"], s["mao"] = {}, None
        s["mov"] += 1
        s["falas"], s["ecos"] = falas, [eco] if eco else []
        co_porta_conferir(s, antes)

    def co_porta_dica(s):
        """(pergunta, o que fazer, quem, lugar) do próximo passo; lugar None religa o servidor."""
        if not s["luz"]:
            return (__("Desligado, ninguém trabalha. Nem nós."), __("Mande agir uma vez e eu religo."), None, None)
        if s["dentro"]:
            return (__("Ele já está dentro. Porta trancada não tira quem entrou antes."),
                    __("Leve alguém até a Agenda e mande agir. Depois troque a senha, senão ele volta."), "jorge", "agenda")
        if not s["senha"]:
            return (__("Saiu, mas a chave continua no bolso dele."), __("Leve alguém até a Central de senhas."), "kaua", "senhas")
        if not s["salvo"]:
            return (__("E como a gente prova o que aconteceu? O registro apaga sozinho."),
                    __("Leve alguém até o Arquivo antes que as linhas sumam."), "jorge", "registro")
        if s["viu"] and not s["conta2"]:
            return (__("Leia o papel. O Edson não foi o único."),
                    __("A senha do almoxarifado também foi trocada. É na Central de senhas."), "kaua", "senhas")
        if not s["avisou"]:
            return (__("Tem um homem na rua que não sabe de nada disso."), __("Leve alguém até o Telefone."), "kaua", "telefone")
        return None

    def co_porta_resumo(s):
        """Textos do fim. "aval" é (de primeira?, frase)."""
        mais = s["nomes"] - 4000
        ok = not s["apoio"] and not s["voltou"] and not s["caiu"] and s["viu"]
        houve = [__("Às {h}, o invasor está fora e não consegue voltar.").format(h=co_porta_hora(s["hora"]))]
        houve.append(__("Enquanto vocês agiam, ele levou mais {n} nomes: mais gente para avisar.").format(n=co_porta_num(mais)) if mais
                     else __("Nenhum nome saiu depois que você chegou."))
        houve.append(__("O registro mostrou uma segunda conta, e ela foi fechada antes de ser usada.") if s["viu"]
                     else __("As linhas da madrugada sumiram antes da cópia. Nelas havia outra senha trocada, e vocês vão ter que procurar à mão."))
        if s["caiu"]:
            houve.append(__("A central ficou fora do ar por alguns minutos, e vão perguntar quem desligou."))
        como = []
        if ok:
            como.append(__("O invasor não voltou nenhuma vez, e a central não caiu."))
        if s["apoio"]:
            como.append(__("{nome} ajudou no caminho.").format(nome=__(NOME_CO_LEGADO)))
        if s["voltou"]:
            como.append(__("O invasor voltou com a senha velha, e você fechou depois."))
        if s["caiu"]:
            como.append(__("A central caiu, e vocês religaram."))
        if not s["viu"]:
            como.append(__("Parte do registro se perdeu."))
        titulo = __("De primeira.") if ok else __("Com apoio.") if s["apoio"] else __("Corrigiu no caminho.")
        return {"houve": " ".join(houve), "titulo": titulo, "como": " ".join(como), "ok": ok}

    # ---------------- ações da tela (mexem em store.co_porta) ----------------

    def co_porta_comecar():
        s = store.co_porta
        s["fase"] = "jogo"
        s["falas"] = [["co_dev serious", __(NOME_CO_DEV), __("Somos dois, e tem cinco lugares. Onde a gente vai primeiro?")]]
        s["ecos"] = [__("Escolha um lugar para {nome} explicar. Para dar a ordem, arraste uma pessoa até o lugar, ou escolha a pessoa e depois o lugar.").format(nome=__(NOME_CO_LEGADO))]

    def co_porta_recomecar():
        store.co_porta = co_porta_nova()

    def co_porta_pegar(p):
        s = store.co_porta
        if s["fase"] == "jogo" and not co_porta_pronta(s):
            s["mao"] = None if s["mao"] == p else p

    def co_porta_soltar(p, k):
        """Põe a pessoa no lugar. Soltar fora de um lugar (k None) devolve a peça."""
        s = store.co_porta
        s["mao"] = None
        s["mov"] += 1  # muda a posição pedida: o drag só obedece à tela quando ela muda
        if p not in CO_PORTA_GENTE or co_porta_pronta(s):
            return
        if k not in CO_PORTA_LUGARES:
            s["pos"].pop(p, None)
            return
        for outro in list(s["pos"]):
            if s["pos"][outro] == k:
                del s["pos"][outro]
        s["pos"][p] = k
        falas = {"agenda": __("Vou tirar ele de lá."), "senhas": __("Troco a senha."),
                 "registro": __("Copio o registro para fora."), "telefone": __("Ligo para o número do cadastro."),
                 "chave": __("Tem certeza? A central inteira cai.") if p == "jorge" else __("Meu dedo já está na chave.")}
        s["falas"] = [[CO_PORTA_GENTE[p] + " serious", co_porta_nome(p), falas[k]]]
        outro = "jorge" if p == "kaua" else "kaua"
        s["ecos"] = [__("Os dois já têm lugar. Mande agir.") if len(s["pos"]) == 2
                     else __("Falta dar um lugar para {nome}, ou mande agir assim mesmo.").format(nome=co_porta_nome(outro))]

    def co_porta_tocar(k):
        """Clique ou Enter num lugar: recebe quem está na mão, ou o Jorge explica."""
        s = store.co_porta
        if s["mao"]:
            co_porta_soltar(s["mao"], k)
        else:
            s["falas"] = [["co_legado thinking", __(NOME_CO_LEGADO), co_porta_lugar(s, k)[2]]]
            s["ecos"] = []

    def co_porta_mandar():
        co_porta_agir(store.co_porta)

    def co_porta_desfazer():
        s = store.co_porta
        if s["pilha"]:
            s.update(s["pilha"].pop())
            s["pos"], s["mao"], s["novos"] = {}, None, []
            s["mov"] += 1
            s["falas"] = [["co_legado neutral", __(NOME_CO_LEGADO), __("Voltamos cinco minutos.")]]
            s["ecos"] = []

    def co_porta_ajuda_rotulo(s):
        return (__("Pedir ajuda a {nome}").format(nome=__(NOME_CO_LEGADO)), __("Quero mais uma dica"), __("Faça comigo"))[s["dica"]]

    def co_porta_ajudar():
        """Três passos: a pergunta certa, o que fazer, e fazer junto."""
        s = store.co_porta
        dica = co_porta_dica(s)
        if dica is None:
            return
        if dica[0] != s["dica_de"]:
            s["dica"], s["dica_de"] = 0, dica[0]
        primeira = not s["apoio"]
        s["apoio"] = True
        aprendizagem_orientar("co_inc_conter")
        if s["dica"] == 2:
            s["dica"], s["dica_de"] = 0, ""
            s["pos"] = {dica[2]: dica[3]} if dica[2] else {}
            co_porta_agir(s)
            return
        s["falas"] = [["co_legado thinking", __(NOME_CO_LEGADO), dica[s["dica"]]]]
        s["ecos"] = [__("Peça ajuda quando quiser. O resumo só anota “com apoio”.")] if primeira else []
        s["dica"] += 1

    def co_porta_concluir():
        s = store.co_porta
        if not co_porta_pronta(s):
            return
        s["resumo"] = co_porta_resumo(s)
        s["fase"] = "fim"
        # Só a primeira conclusão fica anotada; jogar de novo não apaga nem melhora.
        if not store.co_porta_feita:
            store.co_porta_feita = True
            store.co_porta_caiu, store.co_porta_perdeu = s["caiu"], not s["viu"]
            decisao("co_inc_conter", s["resumo"]["ok"])
            im_registrar_extra("co_extra_incidente")
            store.co_conq_plantao = True
