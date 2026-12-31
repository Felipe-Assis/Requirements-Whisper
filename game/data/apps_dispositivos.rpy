# Só a disposição atravessa partidas.
default persistent.rw_apps_lugares = {}
default rw_apps_eventos = {}
default rw_apps_recados = {}
default rw_apps_lidos = set()
default rw_papel_parede = None

# Evento da história -> primeira semana possível, rota, aplicativos e modos
# (celular, notebook). Um favor opcional só entra ao chamar rw_app_apresentar.
define RW_APPS_EVENTOS = {
    "chegada_startup": (1, "startup", {"granago": ("beta", "bancada")}),
    "copia_rafa": (6, "startup", {"granago": ("teste", "bancada")}),
    "chegada_saude": (1, "saude", {"byebyefumo": ("pagina", "projeto")}),
    "publicacao_byebyefumo": (8, "saude", {"byebyefumo": ("ler", "projeto")}),
    "chegada_corporativo": (1, "corporativo", {"compasso": ("consulta", "projeto"), "sgc": (None, "central")}),
    "implantacao_compasso": (8, "corporativo", {"compasso": ("reabrir", "projeto")}),
    "wiki_central": (2, "corporativo", {"wiki": ("ler", "editar")}),
    "combinar_copa": (3, None, {"copa": ("ler", "organizar")}),
    "pagina_joice": (3, None, {"joice": ("ler", "pagina")}),
    "primeiro_jogo": (3, None, {"joguinhos": ("jogar", None)}),
    "conta_sopa": (4, None, {"contas": ("lancar", "formula")}),
    "portal_aluno": (4, None, {"portal": ("pagina", "pagina")}),
    "primeiro_favor": (1, None, {"tocador": ("tocar", None)}),
}
define RW_APPS_GRADE = tuple("g%d" % i for i in range(16))
define RW_APPS_BARRA = ("b0", "b1", "b2", "b3")

init python:
    def rw_app_apresentar(evento, rota, semana):
        desde, exclusiva, apps = RW_APPS_EVENTOS[evento]
        if (exclusiva and exclusiva != rota) or not desde <= semana <= 8 or evento in rw_apps_eventos:
            return False
        store.rw_apps_eventos[evento] = semana
        for app, modos in apps.items():
            if modos[0]:
                rw_app_avisar(app, "novo", rota, semana)
        return True

    def rw_apps(aparelho, rota, semana):
        """Consulta pura. Vagas já está no aparelho na primeira manhã, antes da escolha."""
        indice = ("celular", "notebook").index(aparelho)
        apps = {"papo": "conversar", "vagas": "pagina"}
        if aparelho == "celular":
            pessoa = "ligacoes" if rota == "corporativo" else "contatos"
            apps.update({pessoa: "ligar", "mapa": "mapa", "agenda": "agenda", "fotos": "album", "notas": "anotar"})
        for evento, inicio in rw_apps_eventos.items():
            desde, exclusiva, novos = RW_APPS_EVENTOS[evento]
            if inicio <= semana and (not exclusiva or exclusiva == rota):
                apps.update({app: modos[indice] for app, modos in novos.items() if modos[indice]})
        if aparelho == "celular":
            if "byebyefumo" in apps and semana >= 6:
                apps["byebyefumo"] = "ler"
            if "granago" in apps and semana == 8 and st_versao_bia():
                apps["granago"] = "publicado"
        return apps

    def _rw_app_id(app):
        if app in ("granago", "byebyefumo", "compasso"):
            return "empresa"
        return "contatos" if app == "ligacoes" else app

    def _rw_app_vaga(lugares, reservadas=()):
        livres = [g for g in RW_APPS_GRADE if g not in lugares.values()]
        return next((g for g in livres if g not in reservadas), livres[0])

    def rw_apps_lugares(rota, semana):
        preferencias = persistent.rw_apps_lugares or {
            "papo": "b0", "contatos": "b1", "mapa": "b2", "agenda": "b3"}
        lugares = {}
        for app in rw_apps("celular", rota, semana):
            lugar = preferencias.get(_rw_app_id(app))
            if lugar != "guardados" and lugar in lugares.values():
                lugar = None
            lugares[app] = lugar
        # Preserve também a vaga de quem ainda vai chegar nesta partida.
        for app, lugar in lugares.items():
            if lugar is None:
                lugares[app] = _rw_app_vaga(lugares, preferencias.values())
        return lugares

    def rw_app_mover(app, destino, rota, semana):
        lugares = rw_apps_lugares(rota, semana)
        if app not in lugares or destino not in RW_APPS_GRADE + RW_APPS_BARRA + ("guardados",):
            return False
        origem = lugares[app]
        if origem == destino:
            return False
        outro = next((a for a, lugar in lugares.items() if lugar == destino), None)
        lugares[app] = destino
        if outro and destino != "guardados":
            lugares[outro] = origem if origem != "guardados" else _rw_app_vaga(lugares)
        ocupados = set(lugares.values()) - {"guardados"}
        ordem = {a: lugar for a, lugar in persistent.rw_apps_lugares.items() if lugar not in ocupados}
        ordem.update({_rw_app_id(a): lugar for a, lugar in lugares.items()})
        persistent.rw_apps_lugares = ordem
        return True

    def rw_apps_repor(anterior=None):
        """Guarde o retorno no contexto da tela e passe-o de volta para desfazer."""
        previa = dict(persistent.rw_apps_lugares)
        persistent.rw_apps_lugares = dict(anterior or {})
        return previa

    def rw_app_papel(imagem, vistas):
        """A tela fornece os IDs de cenas e desenhos vistos nesta partida."""
        if imagem is not None and imagem not in vistas:
            return False
        store.rw_papel_parede = imagem
        return True

    def rw_app_avisar(app, aviso, rota, semana):
        chave = (app, aviso)
        if app not in rw_apps("celular", rota, semana):
            if config.developer and not any(
                    exclusiva in (None, rota) and app in apps and apps[app][0]
                    for _, exclusiva, apps in RW_APPS_EVENTOS.values()):
                raise ValueError("Aplicativo de celular desconhecido na rota %s: %s" % (rota, app))
            return False
        if chave in rw_apps_recados:
            return False
        store.rw_apps_recados[chave] = semana
        return True

    def rw_apps_avisos(rota, semana):
        lugares = rw_apps_lugares(rota, semana)
        pendentes = [k for k, s in rw_apps_recados.items()
                     if s <= semana and k not in rw_apps_lidos and k[0] in lugares]
        return dict(avisos=pendentes, guardados=sum(lugares[k[0]] == "guardados" for k in pendentes))

    def rw_app_abrir(app, aparelho, rota, semana):
        """A história e a tela usam o mesmo acesso, inclusive em Guardados."""
        modo = rw_apps(aparelho, rota, semana).get(app)
        if modo:
            store.rw_apps_lidos.update(k for k, s in rw_apps_recados.items() if k[0] == app and s <= semana)
        return modo
