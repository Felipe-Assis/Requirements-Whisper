# mj_base.rpy
# Base comum de "Fita e fio" (scene_17b), "Passa o celular" (st_16b) e "Recortes" (cartaz da sopa):
# abertura, jogo e resumo; critérios que se marcam sozinhos; ajuda em três passos; peças que se
# arrastam ou se escolhem. Telas em scripts/mechanics/mj_base.rpy; regras em mj_fio, mj_celular e mj_cartaz.
# Cada jogo preenche MJ[jogo] com: var (nome do estado), nova(), abre (textos), crit(s), dica(s),
# solta(s, peça, lugar, xy), toca(s, lugar), fim(s) e registra(s, resumo).
# O estado usa só listas, dicts, textos e números, para save, load e rollback.

init -5 python:
    MJ = {}

init python:
    def mj_s(jogo):
        return getattr(store, MJ[jogo]["var"])

    def mj_inicio(jogo):
        """Partida nova, na tela de abertura."""
        s = {"fase": "abre", "mao": None, "mov": 0, "falas": [], "ecos": [], "novos": [],
             "apoio": False, "dica": 0, "dica_de": "", "resumo": None}
        s.update(MJ[jogo]["nova"]())
        return s

    def mj_crit(jogo):
        """[(id, frase, "ok" | "falta" | "nao", motivo)], sempre calculado do estado."""
        return MJ[jogo]["crit"](mj_s(jogo))

    def mj_pronta(jogo):
        return all(c[2] == "ok" for c in mj_crit(jogo))

    def mj_diz(s, *falas):
        s["falas"] = [list(f) for f in falas]

    def mj_agir(jogo, acao, *args):
        """Faz a ação e diz em palavras o que mudou na lista de critérios."""
        s = mj_s(jogo)
        antes = dict((c[0], c[2]) for c in mj_crit(jogo))
        s["ecos"], s["novos"] = [], []
        acao(s, *args)
        for cid, frase, estado, motivo in mj_crit(jogo):
            if cid not in antes:
                # A lista trocou de parte: ela mesma mostra o que falta.
                continue
            if antes[cid] == estado:
                continue
            modelo = {"ok": __("Pronto: {t}"), "nao": __("Não passou: {t}"), "falta": __("Voltou a faltar: {t}")}[estado]
            s["ecos"].append(modelo.format(t=frase) + (" (%s)" % motivo if estado == "nao" and motivo else ""))
            s["novos"].append(cid)
        if s["novos"]:
            s["dica"], s["dica_de"] = 0, ""
        if mj_pronta(jogo):
            s["mao"] = None
            s["ecos"].append(__("Todos os critérios estão prontos. Pode concluir."))

    # ---------------- ações das telas ----------------

    def mj_comecar(jogo):
        s = mj_s(jogo)
        s["fase"] = "jogo"
        MJ[jogo]["comeca"](s)

    def mj_recomecar(jogo):
        setattr(store, MJ[jogo]["var"], mj_inicio(jogo))

    def mj_pegar(jogo, peca):
        s = mj_s(jogo)
        if mj_pronta(jogo):
            return
        if "clica" in MJ[jogo]:
            # No cartaz, clicar já cola (ou escolhe a peça que vai ser ajustada).
            mj_agir(jogo, MJ[jogo]["clica"], peca)
            return
        s["mao"] = None if s["mao"] == peca else peca
        rw_audio_sfx("mouse_click")

    def mj_soltar(jogo, peca, lugar, xy=None):
        s = mj_s(jogo)
        s["mao"] = None
        s["mov"] += 1  # muda a posição pedida: o drag só obedece à tela quando ela muda
        if not mj_pronta(jogo):
            mj_agir(jogo, MJ[jogo]["solta"], peca, lugar, xy)
            if jogo != "cartaz" and not (jogo == "fio" and peca in FIO_FRASES) and not (jogo == "celular" and peca == "celular"):
                rw_audio_sfx("paper_handle")

    def mj_tocar(jogo, lugar):
        """Clique ou Enter num lugar: recebe a peça escolhida, ou alguém explica o lugar."""
        s = mj_s(jogo)
        if s["mao"]:
            mj_soltar(jogo, s["mao"], lugar)
        elif not mj_pronta(jogo):
            mj_agir(jogo, MJ[jogo]["toca"], lugar)

    def mj_fazer(jogo, nome, *args):
        """Botões próprios de cada jogo."""
        mj_agir(jogo, MJ[jogo][nome], *args)

    def mj_ajuda_rotulo(jogo):
        return (__("Pedir ajuda a {nome}").format(nome=__(MJ[jogo]["ajudante"][1])),
                __("Quero mais uma dica"), __("Faça comigo"))[mj_s(jogo)["dica"]]

    def mj_ajudar(jogo):
        """Três passos: a pergunta certa, o que fazer, e fazer junto."""
        s = mj_s(jogo)
        dica = MJ[jogo]["dica"](s)
        if dica is None:
            return
        pergunta, como, acao = dica[0], dica[1], dica[2]
        if pergunta != s["dica_de"]:
            s["dica"], s["dica_de"] = 0, pergunta
        primeira = not s["apoio"]
        s["apoio"] = True
        if MJ[jogo].get("decisao"):
            aprendizagem_orientar(MJ[jogo]["decisao"])
        if s["dica"] == 2:
            s["dica"], s["dica_de"], s["mao"] = 0, "", None
            s["mov"] += 1
            mj_agir(jogo, acao, *dica[3:])
            return
        pose, nome = MJ[jogo]["ajudante"]
        mj_diz(s, [pose, __(nome), como if s["dica"] else pergunta])
        s["ecos"] = [__("Peça ajuda quando quiser. O resumo só anota “com apoio”.")] if primeira and MJ[jogo].get("decisao") else []
        s["dica"] += 1

    def mj_concluir(jogo):
        s = mj_s(jogo)
        if not mj_pronta(jogo) or s["fase"] != "jogo":
            return
        s["resumo"] = MJ[jogo]["fim"](s)
        s["fase"] = "fim"
        rw_audio_ui("document_check")
        MJ[jogo]["registra"](s, s["resumo"])
