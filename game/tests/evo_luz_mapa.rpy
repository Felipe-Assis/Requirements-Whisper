# A matriz inclui quem pode chegar por um favor ou passeio, mesmo que o save
# usado para abrir o jogo ainda não tenha desbloqueado essa pessoa.
init python:
    def evo_visitas_mapa(rota, semana, poi):
        visitas = {(cid, None) for cid in im_quem_esta(poi, semana, rota)}
        retornos = ROUTES[rota].get("retornos_pessoas", {}).get(semana, {})
        visitas.update((cid, None) for cid in retornos.get(poi, ()))
        if (ROUTES[rota].get("mentoria", {}).get("mentor"), None) in visitas:
            for participantes in CONVIVENCIA_MENTORIAS.get(rota, {}).values():
                visitas.update((cid, None) for cid in participantes)
        if poi in ("campus_sala", "biblioteca"):
            visitas.add((campus_colega(rota), None))
        if poi == "cidade_oficina":
            visitas.add(("developer_quality", None))
        for chave, local in FAVORES_ALVOS:
            if local == poi:
                alvo = favor_alvo(chave)
                if alvo["favor"] in FAVORES_COM_JOICE or alvo["jardim"]:
                    visitas.add(("joice", None))
                visitas.update((cid, None) for cid in FAVORES_PESSOAS if favor_pessoa_participa(cid, alvo))
        for eid, encontro in CONVIVENCIA_ENCONTROS.items():
            if encontro["poi"] == poi and (not encontro.get("rota") or encontro["rota"] == rota):
                visitas.add((encontro["cid"], eid))
                visitas.update((cid, None) for cid in encontro.get("junto", ()))
        return visitas

    def evo_visitante_mapa(cid, eid):
        if eid:
            convivencia_mostrar(cid, eid)
        elif cid == "favor_celina":
            celina_mostrar("preparo", "conferir")
        elif cid in NPC_ENCONTROS:
            config.show(npc_sprite(cid), at_list=[right_zoom])
        elif cid.startswith("favor_") and not renpy.has_image(cid + " neutral", exact=True):
            favor_historia_pessoa(cid[6:])
        else:
            poses = {"developer_security": "thinking", "developer_ai": "concentrated",
                     "developer_management": "serious", "developer_quality": "positive",
                     "developer_test": "confident", "copa_tomas": "a_prancheta",
                     "copa_danilo": "a_papel", "copa_renato": "a_notebook"}
            imagem = joice_sprite() if cid == "joice" else cid + " " + poses.get(cid, "neutral")
            assert renpy.has_image(imagem, exact=True), imagem
            config.show(imagem, at_list=[sa_lugar(right_zoom)])

    def evo_quadro_mapa(quem, ocupados, erros):
        # Sem esperar um quadro para cada combinação, rode os mesmos
        # callbacks que reposicionam o elenco e montam a sombra.
        g2_profundidade_sincroniza()
        planos_sincroniza()
        bg = plano_nome()
        gente = [t for t in renpy.get_showing_tags("master")
                 if t not in EVO_SEM_CORPO and evo_gente(sombra_pose(t)[0])]
        if quem and not gente:
            erros.add((bg, quem, "sem corpo"))
        if gente:
            ocupados.add(bg)
            if bg.startswith("empresa_exterior_") and bg not in SOMBRA_PLANOS:
                erros.add((bg, quem, "sem piso"))
        for t in evo_sem_luz():
            erros.add((bg, quem or store.im_local, "sem luz " + t))
        for t in evo_sombra_coberta():
            erros.add((bg, quem or store.im_local, "sombra atrás de " + t))

    def evo_luz_mapa():
        with open(os.path.join(config.gamedir, "tests", "luz.tsv"), encoding="utf-8") as f:
            vazios = {l.split("\t")[0] for l in f if "\tninguém em cena\t" in l}
        vistos, ocupados, erros = set(), set(), set()
        store.im_bloco_atual = "principal"
        for rota in ROUTES:
            store.chosen_job = rota
            store.favores_aceitos, store.favores_dados = {}, {}
            for semana in range(1, 9):
                store.im_semana_atual = semana
                # Em semanas posteriores o salão do cinema acende e o abrigo ganha a exposição.
                if semana == 5:
                    favor_iniciar("cineclube")
                    favor_retornar("cineclube", "preparar")
                    favor_iniciar("varal_chuva")
                    favor_concluir("varal_chuva", "exposicao")
                for p in ROUTES[rota]["mapa"]["pois"]:
                    poi = store.im_local = p["id"]
                    visitas = evo_visitas_mapa(rota, semana, poi)
                    for hora in ((10, 0), (15, 0), (17, 30), (19, 0)):
                        set_time(*hora)
                        bg = im_poi_bg(poi, semana, rota)
                        assert bg, (rota, semana, poi)
                        if rota == "saude" and poi == "praca":
                            esperado = "poente" if hora == (17, 30) else time_period()
                            if bg != "empresa_exterior_" + esperado:
                                erros.add((poi, esperado, bg))
                        for cid, eid in visitas or [(None, None)]:
                            # A agenda pode repetir o mesmo plano, pessoa e luz em várias semanas.
                            chave = (poi, bg, cid, eid, sol_baixo())
                            if chave in vistos:
                                continue
                            vistos.add(chave)
                            im_mostrar_local({"poi": poi}, rota)
                            assert plano_nome() == bg, (poi, bg, plano_nome())
                            if cid:
                                evo_visitante_mapa(cid, eid)
                            evo_quadro_mapa(eid or cid, ocupados, erros)
                            if eid:
                                for momento in (1, 2):
                                    g2_passeio_camera(eid, momento)
                                    evo_quadro_mapa(eid, ocupados, erros)
                                cam25_corta()
                        if poi == "joice_casa" and favor_bg_jardim() not in ocupados:
                            renpy.scene()
                            renpy.show(("bg", favor_bg_jardim()))
                            config.show(favor_joice_imagem(), at_list=[g1_pe(1330, .70)])
                            evo_quadro_mapa("joice", ocupados, erros)
        print("Luz do mapa", len(vistos), "casos,", len(ocupados), "fundos com gente,", len(vazios), "vazios")
        erros.update((bg, "luz.tsv", "ninguém em cena") for bg in vazios & ocupados)
        assert not erros, sorted(erros)

testsuite evo_luz_mapa:
    testcase lugares_e_pessoas:
        run Start()
        pause until screen "say"
        $ evo_luz_mapa()
