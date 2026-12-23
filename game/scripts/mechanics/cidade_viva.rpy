# cidade_viva.rpy
# -------------------------------
# DESLOCAMENTO NA HISTÓRIA: componente único para ruas, transportes e fachadas
# -------------------------------
# Trajeto completo, com narração pronta (no máximo dois cliques):
#     call cidade_trajeto("republica", "torre_vertice") from _cv_co_04
# Um plano só, com a narração escrita na cena:
#     $ cidade_mostrar("fachada", "casarao")
#     with cidade_corte()
#     "{i}Às nove, você empurra o portão do casarão.{/i}"
# Corredor, escada ou elevador, entre a rua e a sala:
#     $ cidade_mostrar("interno", "torre_vertice")
#
# Nada aqui mexe no relógio, na energia nem no tempo livre. O plano sai do horário
# do jogo; entre os que servem, entra o visto há mais tempo. "chuva" é da cena:
# passe True quando a história diz que chove.
# Depois do componente, a cena mostra o próprio fundo ("scene bg ... with fade").

init python:

    def cidade_opcoes(tipo, lugar=None, chuva=False, luz=None, de=None, para=None):
        """Ids dos planos que combinam com o pedido, na ordem de CIDADE_PLANOS."""
        luz = luz or time_period()
        pontas = {_cidade_bairro(l) for l in (de, para) if l}
        saida = []
        for pid, p in CIDADE_PLANOS.items():
            if p["tipo"] != tipo or luz not in p["luz"] or bool(p.get("chuva")) != bool(chuva):
                continue
            if lugar and p.get("lugar") != lugar:
                continue
            if pontas and p.get("bairros") and not pontas <= set(p["bairros"]):
                continue
            if pontas and p.get("vai") and not pontas & set(p["vai"]):
                continue
            saida.append(pid)
        return saida

    def cidade_escolher(tipo, lugar=None, chuva=False, luz=None, de=None, para=None):
        """O plano visto há mais tempo entre os que servem, ou None. Só consulta."""
        opcoes = cidade_opcoes(tipo, lugar, chuva, luz, de, para)
        return cidade_mais_antiga(opcoes) if opcoes else None

    def _cidade_nome(plano):
        # O mapa também usa artes de fora de images/cidade: o nome do arquivo serve de id.
        return plano.rsplit("/", 1)[-1].split(".", 1)[0]

    def cidade_mais_antiga(planos):
        """O primeiro nunca visto; senão, o visto há mais tempo."""
        vistos = store.cidade_vistos
        return min(planos, key=lambda p: vistos.index(_cidade_nome(p)) if _cidade_nome(p) in vistos else -1)

    def cidade_viu(plano):
        nome = _cidade_nome(plano)
        store.cidade_vistos = [v for v in store.cidade_vistos if v != nome] + [nome]

    def cidade_do_mapa(meio, luz, de=None, para=None):
        """Artes para a tela de deslocamento do tempo livre (im_preparar_variante)."""
        if meio in ("elevador", "escada"):
            return [cidade_arquivo(p) for p in cidade_opcoes("interno", para, luz=luz)] if para else []
        return [cidade_arquivo(p) for p in cidade_opcoes(meio, luz=luz, de=de, para=para)]

    def cidade_mostrar(tipo, lugar=None, chuva=False, luz=None, de=None, para=None):
        """Põe o plano na tela como fundo e devolve o id. Sem plano para a hora, usa a fachada de sempre."""
        pid = cidade_escolher(tipo, lugar, chuva, luz, de, para)
        fachada = cenario_fachada(lugar) if pid is None and tipo == "fachada" else None
        if pid is None and not fachada:
            return None
        cam25_sai(0)
        renpy.scene()
        if fachada:
            renpy.show("bg " + fachada.rsplit("/", 1)[-1][:-4], what=cenario_cobrir(fachada))
            return None
        renpy.show("bg cidade_" + pid)
        cidade_viu(pid)
        return pid

    def cidade_corte():
        return fade if im_transicoes_ligadas() else None

    def cidade_fala(pid):
        """Narração do plano; alterna quando ele volta a aparecer."""
        falas = CIDADE_PLANOS[pid]["falas"]
        return falas[store.cidade_viagens.get(pid, 0) % len(falas)]

    def cidade_contar(chave):
        store.cidade_viagens = dict(store.cidade_viagens, **{chave: store.cidade_viagens.get(chave, 0) + 1})

    CIDADE_SOM_SAIDA = {"metro": "audio/local/sfx/metro_door.wav", "onibus": "audio/local/sfx/bus_door.wav",
                        "calcada": "audio/local/sfx/walk_sidewalk.wav", "campus": "audio/local/sfx/walk_campus.wav"}


label cidade_trajeto(de, para, fala=None, chegada=None, chuva=False):
    # fala e chegada trocam a narração do caminho e a da fachada. Do terceiro
    # trajeto igual em diante, só o caminho ou a fachada aparece, alternando.
    $ renpy.dynamic("cd_meio", "cd_chave", "cd_vezes", "cd_plano", "cd_texto")
    $ cd_meio = im_trajeto_lugares(de, para)[1]
    $ cd_chave = de + ">" + para
    $ cd_vezes = cidade_viagens.get(cd_chave, 0)
    $ cidade_contar(cd_chave)
    if fala or chegada or cd_vezes < 2 or cd_vezes % 2 == 0:
        $ cd_plano = cidade_mostrar(cd_meio, chuva=chuva, de=de, para=para)
        if cd_plano:
            $ im_tocar_som(CIDADE_SOM_SAIDA.get(cd_meio))
            with cidade_corte()
            $ cd_texto = fala or cidade_fala(cd_plano)
            $ cidade_contar(cd_plano)
            "{i}[cd_texto!ti]{/i}"
        elif fala:
            "{i}[fala!ti]{/i}"
    if fala or chegada or cd_vezes < 2 or cd_vezes % 2 == 1:
        $ cd_plano = cidade_mostrar("fachada", para, chuva=chuva)
        with cidade_corte()
        if chegada:
            "{i}[chegada!ti]{/i}"
        elif cd_plano and not fala:
            $ cd_texto = cidade_fala(cd_plano)
            $ cidade_contar(cd_plano)
            "{i}[cd_texto!ti]{/i}"
        else:
            # Chegada sem texto: um respiro, que o clique encurta.
            window hide
            pause 1.6
            window auto
    return
