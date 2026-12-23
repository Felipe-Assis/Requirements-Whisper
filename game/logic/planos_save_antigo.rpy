# planos_save_antigo.rpy
# Um save guarda o fundo que estava em cena. Quem salvou no meio destas duas
# cenas antes dos dois planos volta na arte do plano aberto, mas o que vem depois
# (áreas do olhar, poses com cadeira) foi feito para o próximo. Aqui o plano é
# trocado antes de a interação ser desenhada. Partidas novas nunca entram nisto.
init 2 python:
    # Lugar de cada pessoa à mesa, como em co_05_entrevista.
    TORRE_MESA_LUGARES = {"co_mentora": torre_mesa_de_pe, "co_supervisora": torre_mesa_centro, "co_solicitante": torre_mesa_direita}

    def planos_save_antigo():
        fundo = plano_nome()
        if fundo == "compasso_escritorio_manha_ocupado" and renpy.get_screen("cena_olhar"):
            renpy.scene()
            renpy.show("bg compasso_escritorio_chegada")
            cena_olhar_adereco_mostrar("corporativo_andar")
        elif fundo == "torre_reuniao_dia":
            gente = [t for t in TORRE_MESA_LUGARES if renpy.showing(t, layer="master")]
            if not any(TORRE_MESA_LUGARES[t] in (renpy.get_at_list(t, layer="master") or []) for t in gente):
                return
            poses = {t: renpy.get_attributes(t, layer="master")[0] for t in gente}
            renpy.scene()
            renpy.show("bg torre_reuniao_mesa")
            for t in gente:
                sentada = "mesa_" + poses[t]
                pose = sentada if renpy.has_image((t, sentada), exact=True) else poses[t]
                # config.show, como no script: com renpy.show a próxima pose herdaria o zoom duas vezes.
                config.show((t, pose), at_list=[TORRE_MESA_LUGARES[t]])

    # Antes de frente_sincroniza e planos_sincroniza, que seguem o nome do fundo.
    config.start_interact_callbacks.insert(0, planos_save_antigo)
