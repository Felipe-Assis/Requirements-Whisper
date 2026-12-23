# planos_save_antigo_saude.rpy
# O mesmo cuidado de planos_save_antigo.rpy para a rota de saúde. Um save feito antes dos
# planos próximos volta no fundo aberto, com as pessoas no tamanho antigo, e as falas
# seguintes já pedem as poses e os lugares novos. Quando uma pose à mesa (ou a médica no
# telão) aparece no plano aberto, a cena passa para o plano dela; quem ficou de pé vai para
# o lugar equivalente. Partidas novas nunca entram nisto.
init 2 python:
    SA_PLANO_DA_POSE = {
        "sala_reunioes_tarde": "sala_reunioes_mesa_tarde",
        "escritorio_medica": "escritorio_medica_mesa",
        "escritorio_interior_manha_ocupado": "escritorio_manha_bancada",
        "escritorio_interior_tarde_ocupado": "escritorio_tarde_bancada",
        "escritorio_interior_noite": "escritorio_noite_bancada",
    }
    SA_CENAS_COM_PLANOS = ("scene_6_", "scene_7_", "scene_10_", "scene_12_", "scene_14_", "scene_15_",
                           "scene_16_", "scene_18_", "scene_19_", "scene_20_", "scene_21_",
                           "oficina_saude", "evolucao_saude")

    def sa_posicao_usual(tag, plano={}):
        """left_zoom, center_zoom, right_zoom... se a pessoa está numa delas (ou no lugar
        equivalente de `plano`), ou None. Olha a posição na tela, porque o transform que volta
        do save não é o mesmo objeto."""
        usuais = {0.0: left_zoom, 0.2: left_zoom_2, 0.5: center_zoom, 0.8: right_zoom2, 1.0: right_zoom}
        d = renpy.game.context().scene_lists.get_displayable_by_tag("master", tag)
        if d is not None:
            # Logo depois de carregar, o transform ainda não rodou e a posição vem vazia.
            d.get_placement()
        while isinstance(d, renpy.display.motion.Transform):
            s = d.state
            if s.zoom == 0.6 and s.xpos is not None and s.xpos == s.xanchor:
                # O motor guarda a posição com uma parte em pixels e outra relativa à tela.
                return usuais.get(getattr(s.xpos, "relative", s.xpos))
            for nome, (x, zoom) in plano.get("pos", {}).items():
                if s.xpos == x and abs(s.zoom - zoom) < 0.001:
                    return {"esquerda": left_zoom, "esquerda2": left_zoom_2, "centro": center_zoom,
                            "direita2": right_zoom2, "direita": right_zoom}[nome]
            d = d.child
        return None

    def planos_save_antigo_saude():
        fundo = plano_nome()
        if fundo not in SA_PLANO_DA_POSE:
            return
        gente = [(t, renpy.get_attributes(t, layer="master"), renpy.get_at_list(t, layer="master") or [])
                 for t in renpy.get_showing_tags("master", sort=True) if t.startswith(("developer_", "doutora_")) and renpy.get_attributes(t, layer="master")]
        poses = {pose[0] for t, pose, lugar in gente}
        # config.show, como no script: com renpy.show a próxima pose herdaria o zoom duas vezes.
        if poses & {"mesa", "entrevista", "telao"}:
            usual = {t: sa_posicao_usual(t, cenario_plano()) for t, pose, lugar in gente}
            plano = SA_PLANO_DA_POSE[fundo]
            if "telao" in poses:
                plano = plano.replace("_bancada", "_quadro")
            renpy.scene()
            renpy.show("bg " + plano)
            for t, pose, lugar in gente:
                if plano == "escritorio_medica_mesa":
                    quadro = "entrevista" if t == "developer_requirements" else "mesa"
                    if pose[0] != quadro and t in ("developer_requirements", "doutora_1", "doutora_2"):
                        pose = (quadro, pose[0] if renpy.has_image((t, quadro, pose[0]), exact=True) else "neutral")
                    lugar = [cafe_lugar] if pose[0] == quadro else lugar
                elif plano == "sala_reunioes_mesa_tarde":
                    lugar = lugar if pose[0] == "mesa" else [reuniao_de_pe]
                elif pose[0] == "telao":
                    lugar = [telao_lugar]
                elif pose[0] == "mesa":
                    lugar = [sa_lugar(left_zoom)]
                elif "telao" in poses:
                    # Como na cena: quem conversa com a médica fica à direita, fora do telão.
                    lugar = [sa_lugar(right_zoom, 1700, 0.84)]
                else:
                    # A cadeira da bancada já tem dono: quem estava em pé à esquerda vai para o centro.
                    antes = usual[t] or center_zoom
                    lugar = [sa_lugar(center_zoom if antes is left_zoom and plano.endswith("_bancada") else antes)]
                config.show((t,) + pose, at_list=lugar)
        elif (renpy.get_filename_line()[0] or "").rsplit("/", 1)[-1].startswith(SA_CENAS_COM_PLANOS):
            for t, pose, lugar in gente:
                usual = sa_posicao_usual(t)
                if usual and sa_lugar(usual) is not usual:
                    config.show((t,) + pose, at_list=[sa_lugar(usual)])

    config.start_interact_callbacks.insert(0, planos_save_antigo_saude)
