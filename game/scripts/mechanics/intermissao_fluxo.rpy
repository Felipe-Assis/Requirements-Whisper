# intermissao_fluxo.rpy
# -------------------------------
# FLUXO DO TEMPO LIVRE: im_intermissao, im_executar, deslocamento, ponto de
# parada, pista_lembrar e as falas genéricas
# -------------------------------
# Lógica e dados em logic/intermissao.rpy; telas em mapa_screen.rpy.
#
# Nas cenas (etapa de conteúdo, E5):
#   call im_intermissao(3) from _im_startup_s3      # tempo livre da semana 3
#   call im_ponto_parada(3) from _pp_startup_s3     # depois do cartão "Fim da Semana 3"
#   call pista_lembrar("st_p_tunel") from _pl_st13  # antes de um menu pedagógico
#   menu:
#       "Opção que já existe":
#           ...
#       "Contar o que você viu" (tipo="pista") if pista_tem("st_p_retencao"):
#           $ pista_usar("st_p_retencao")
#
# Conteúdo das ações: labels com nome por convenção (ver im_label_conteudo).
# Eles rodam sobre o fundo do local, podem ler im_op (a opção escolhida),
# im_semana_atual e energia_cansaco(), e terminam com return. Não aplicam
# recompensa: o motor faz isso depois.

# Altura da pilha de chamadas enquanto a pessoa escolhe para onde ir; 0 fora disso. Só então o
# celular e o notebook podem levá-la a outro lugar.
default im_escolhendo = 0
default im_destino = ""

label im_intermissao(semana):
    if not im_dados(semana):
        $ renpy.log("im_intermissao: rota %s sem dados da semana %s" % (current_route(), semana))
        return
    if semana == 2:
        call vo_audio_s2 from _im_vo_audio
    elif semana == 6:
        $ print_voltar()
    $ renpy.dynamic("im_musica_antes")
    $ im_musica_antes = renpy.music.get_playing()
    if im_bloco_concluido(semana, "principal"):
        return
    $ im_iniciar(semana)
    # Depois do tempo livre, a cena segue no dia dele.
    $ rw_tempo_dia(RW_TEMPO_DIA_LIVRE[current_route()][semana - 1])
    $ jogos_convite_adiado(semana)
    $ npc_encontros_migrar(semana)
    if persistent.im_pular:
        call tintas_da_sexta(semana, saindo=True) from _im_tintas_pulado_preferencia
        $ im_pular(semana)
        if semana in (1, 2):
            call im_ir_para_casa from _im_ir_para_casa_pulado_preferencia
        $ im_encerrar(semana)
        return
    $ im_tocar_musica()
    # O painel abre e fecha sobre um lugar, nunca no preto: aqui, o de onde a pessoa sai.
    call im_fundo_do_lugar from _im_fundo_abertura
    with fade
    call screen im_abertura_cartao(semana)
    if _return == "pular":
        call tintas_da_sexta(semana, saindo=True) from _im_tintas_pulado_cartao
        $ im_pular(semana)
        if semana in (1, 2):
            call im_ir_para_casa from _im_ir_para_casa_pulado_cartao
        $ im_encerrar(semana)
        $ im_restaurar_musica(im_musica_antes)
        return
    call joice_convite_legado(semana) from _joice_convite_legado
    call expression im_label_abertura(semana) from _im_abertura_conteudo
    $ im_avisar_novos(semana)
    call gente_copa_pedido(semana) from _im_gente_copa_pedido

label .mapa:
    call tintas_da_sexta(semana) from _im_tintas_no_caminho
    $ im_escolhendo = renpy.call_stack_depth()
    call screen im_mapa(semana)
    $ im_escolhendo = 0
    if _return == "encerrar":
        $ im_encerrar_cedo(semana)
        call tintas_da_sexta(semana, saindo=True) from _im_tintas_saindo
        if im_volta_ao_trabalho(semana):
            call im_voltar_ao_trabalho(semana) from _im_voltar_ao_trabalho
        else:
            call im_ir_para_casa from _im_ir_para_casa
        jump .fim
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        call im_visitar(semana, _return[1]) from _im_visitar_mapa
        jump .local
    call im_executar(semana, _return) from _im_executar_acao
    jump .local

label .local:
    # Chegar pode gastar o último minuto. O lugar continua visível e as
    # saídas permanecem disponíveis mesmo sem outra atividade que caiba.
    if im_luz_do_local({"poi": im_local}):
        with dissolve
    $ im_escolhendo = renpy.call_stack_depth()
    call screen im_interior(semana)
    $ im_escolhendo = 0
    if _return == "mapa":
        jump .mapa
    if _return == "encerrar":
        $ im_encerrar_cedo(semana)
        call tintas_da_sexta(semana, saindo=True) from _im_tintas_saindo_local
        if im_volta_ao_trabalho(semana):
            call im_voltar_ao_trabalho(semana) from _im_voltar_ao_trabalho_local
        else:
            call im_ir_para_casa from _im_ir_para_casa_local
        jump .fim
    if isinstance(_return, (tuple, list)) and _return[0] == "visitar":
        call im_visitar(semana, _return[1]) from _im_visitar_sala
    else:
        call im_executar(semana, _return) from _im_executar_local
    jump .local

label .destino:
    # "Ir para lá", no mapa do celular ou de um favor (ver im_ir_para).
    $ im_escolhendo = 0
    hide screen mapa_aonde
    hide screen notebook_registros
    call im_visitar(semana, im_destino) from _im_visitar_destino
    jump .local

label .fim:
    call screen im_resumo(semana)
    $ im_encerrar(semana)
    $ im_restaurar_musica(im_musica_antes)
    return


label im_executar(semana, valor):
    # Deslocamento (tempo e transição), custo da ação, conteúdo e recompensa.
    $ renpy.dynamic("im_op")
    $ im_op = im_preparar(semana, valor)
    if im_op is None:
        return
    if im_op["acao"] == "favor":
        # Favores cobram só a etapa iniciada (ver favor_executar).
        call favor_executar(im_op) from _im_executar_favor
        return
    call im_deslocar(im_op) from _im_deslocar_acao
    # O painel da rede só cobra se a pessoa jogar (ver rede_acertar_conta).
    if im_op["acao"] != "laboratorio_rede":
        $ im_pagar_acao(im_op)
    $ im_mostrar_local(im_op)
    $ lugar_titulo_chegar(ladeira_titulo(im_op["poi"]))
    $ renpy.dynamic("im_cenario_clinico")
    $ im_cenario_clinico = cenario_clinico(im_op)
    if im_cenario_clinico:
        $ cenario_exibir(im_cenario_clinico)
    call jogos_depois(im_op) from _im_jogos_depois
    call expression im_label_conteudo(im_op) from _im_conteudo_acao
    $ renpy.dynamic("im_valeu")
    # Quem só acenou não conversou: o encontro continua disponível e não conta no limite da tarde.
    $ im_valeu = (im_op["acao"], _return) != ("convivencia", "passou") and (im_op["acao"] != "laboratorio_rede" or rede_acertar_conta(im_op, _return))
    if im_cenario_clinico:
        $ im_mostrar_local(im_op)
    if im_op["acao"] == "conversar":
        call gente_assuntos(im_op["alvo"], opiniao=False) from _im_gente_assuntos
    call npc_retornos_oferecer(im_op) from _im_retornos_pessoas
    call interior_retornos_oferecer(im_op) from _im_retornos_exploracao
    $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, semana))
    if im_valeu:
        $ im_aplicar_recompensa(im_op)
        if im_luz_do_local(im_op):
            with dissolve
    if im_op["acao"] in ("conversar", "mentoria") and im_op["alvo"] == AGENDA_MENTORES[current_route()]:
        call agenda_conversa(agenda_semana_visivel()) from _agenda_conversa_mentor
    return


label im_visitar(semana, pid):
    if not im_visita_disponivel(pid, semana):
        return
    call im_deslocar({"poi": pid}) from _im_deslocar_visita
    $ im_mostrar_local({"poi": pid})
    $ lugar_titulo_chegar(ladeira_titulo(pid))
    if pid == "campus_sala":
        call momento_mural_copa from _im_visitar_mural_copa
    if pid == "favor_ladeira_largo" and not ladeira_chegou:
        call ladeira_chegada from _ladeira_chegada_porta
        $ cam25_corta()
        $ im_mostrar_local({"poi": pid})
    return


label im_deslocar(op):
    # O marcador anda no mapa (~1 s), depois a tela de transição (2,5 s) com
    # som e relógio correndo (mapa-cidade.md §7). Clique, Enter ou Espaço
    # pulam. Com "Transições: desligadas": cartão contextual estático de 1 s.
    $ renpy.dynamic("im_desl")
    $ im_desl = im_deslocamento_info(op)
    if im_desl is None:
        return
    call im_trajeto_telas(im_desl) from _im_trajeto_telas_acao
    call gente_caminho(im_desl) from _im_gente_caminho
    $ im_pagar_deslocamento(op, im_desl)
    $ chat_equipe_do_bloco()
    $ chat_atualizar_disponibilidade_cidade(favor_presentes(im_local, im_semana_atual))
    if im_desl["de"] != im_desl["para"]:
        call cenario_chegada(im_desl["para"]) from _cenario_chegada_mapa
    $ im_tocar_som(im_desl["som_chegada"])
    return


label im_viagem_inicial(destino, hora, minuto):
    # A hora combinada é a de chegada; o custo pertence só a este trajeto.
    $ renpy.dynamic("im_primeiro_minutos", "im_primeiro_meio", "im_primeiro_desl")
    $ im_primeiro_minutos, im_primeiro_meio = im_trajeto_lugares(MAPA_CASA, destino)
    $ set_time(*_im_hm(hora * 60 + minuto - im_primeiro_minutos))
    $ im_primeiro_desl = _im_desl_info({"minutos": im_primeiro_minutos, "meio": im_primeiro_meio, "de": MAPA_CASA, "para": destino}, __(MAPA_LUGARES[MAPA_CASA]["nome"]), __(MAPA_LUGARES[destino]["nome"]), None, cobra=True)
    $ im_primeiro_desl["marcador"] = False
    call im_trajeto_telas(im_primeiro_desl) from _im_trajeto_inicial
    $ advance_minutes(im_primeiro_minutos)
    return


label im_fundo_do_lugar:
    $ cam25_sai(0)
    $ im_mostrar_local({"poi": im_local})
    $ localidades_conteudo_limpar()
    return


label im_ir_para_casa:
    # "Encerrar o tempo livre" = ir para casa: mesma sequência, com a porta no
    # fim. O relógio anda; os minutos do tempo livre, não.
    $ renpy.dynamic("im_desl")
    $ im_desl = im_deslocamento_casa_info()
    if im_desl is None:
        # Sem trajeto, a última cena pode ter terminado no preto.
        call im_fundo_do_lugar from _im_fundo_em_casa
        with dissolve
        if im_lugar_do_poi(im_local) == MAPA_CASA:
            $ im_registro_bloco()["retorno_apresentado"] = True
        return
    call im_trajeto_telas(im_desl) from _im_trajeto_telas_casa
    $ advance_minutes(im_desl["hora_fim"] - im_desl["hora_ini"])
    $ im_local = ""
    # A chegada só mostra a fachada na primeira vez em cada luz.
    if ("republica", time_period()) in cenarios_fachadas_vistas:
        $ cidade_mostrar("fachada", "republica")
        with fade
    call cenario_chegada("republica") from _cenario_chegada_casa
    $ im_tocar_som(im_desl["som_chegada"])
    $ im_registro_bloco()["retorno_apresentado"] = True
    return


label im_voltar_ao_trabalho(semana):
    # A cena seguinte continua com a equipe: o trajeto de volta, sem a casa.
    $ renpy.dynamic("im_volta_texto", "im_desl")
    $ im_desl = im_deslocamento_trabalho_info()
    if im_desl is not None:
        call im_trajeto_telas(im_desl) from _im_trajeto_telas_trabalho
        $ advance_minutes(im_desl["hora_fim"] - im_desl["hora_ini"])
        # A narração da volta aparece sobre o prédio da equipe.
        $ cidade_mostrar("fachada", im_desl["para"])
        with fade
    else:
        call im_fundo_do_lugar from _im_fundo_no_trabalho
        with dissolve
    $ im_volta_texto = im_volta_ao_trabalho(semana)
    "{i}[im_volta_texto!t]{/i}"
    $ im_local = ""
    return


label im_trajeto_telas(desl):
    # Caminhada e tela do meio, ou cartão contextual com transições desligadas.
    if desl.get("tela") and not renpy.is_skipping():
        $ im_preparar_variante(desl)
    $ rw_audio_transport(desl)
    if im_transicoes_ligadas():
        if desl["marcador"]:
            $ IM_DIAG.telas.append("deslocamento")
            call screen im_deslocamento(im_semana_atual, desl)
        if desl["tela"]:
            $ IM_DIAG.telas.append("transicao")
            call screen im_transicao(desl)
    elif desl["tela"]:
        $ IM_DIAG.telas.append("cartao")
        call screen im_transicao(desl, cartao=True)
    $ rw_audio_transport_stop()
    return


label im_ponto_parada(semana):
    # Fim de cada semana (1 a 7): autosave, nome do save e a tela com o
    # resumo e os botões Continuar / Salvar / Voltar ao menu.
    # Antes do autosave, o momento curto da semana (story/momentos_curtos.rpy).
    # Sexta, sábado e domingo, nesta ordem. Cada cena diz o seu dia e a sua hora, que valem só nela.
    $ cena_dia(None)
    $ renpy.dynamic("im_joice_passou")
    # Na semana 4 da Startup, o convite e o encontro já couberam no sábado (st_sabado_semana4).
    $ im_joice_passou = semana == 4 and current_route() == "startup" and bool(st_sabado)
    # O convite vem antes de tudo: o dia do encontro decide o dia das ligações (ligacao_cede).
    if not im_joice_passou:
        call encontro_da_sexta(tintas=RW_TEMPO_DIA_LIVRE[current_route()][semana - 1] != "sexta") from _im_parada_sexta
    if semana == 7:
        # Na véspera do encontro: a volta dele pode chegar às onze da noite.
        call cozinha_da_semana from _im_parada_cozinha
    if semana == 6 and current_route() == "startup" and not ligacao_cede("davi_s6"):
        # Sábado de manhã cedo, antes do resto do fim de semana.
        call ligacao_davi_s6 from _im_parada_ligacao_davi
    call jogos_fim_de_semana(semana, manha=True) from _im_parada_jogos_manha
    call momentos_do_sabado(semana) from _im_parada_momento_sabado
    # O jogo do Aterro é sábado à tarde, antes de qualquer encontro da mesma noite.
    call gente_campeonato(semana) from _im_parada_campeonato
    if not im_joice_passou:
        call encontro_do_fim_de_semana(semana, sexta=False) from _im_parada_encontro
    if semana == 6 and current_route() == "startup":
        # Cedeu o sábado ao encontro: toca no domingo cedo.
        call ligacao_davi_s6 from _im_parada_ligacao_davi_domingo
    call momentos_da_semana(semana) from _im_parada_momento
    call jogos_fim_de_semana(semana, manha=False) from _im_parada_jogos
    # Daqui até a semana seguinte é domingo à noite, depois de tudo.
    $ cena_dia("domingo")
    $ set_time(*domingo_a_noite(21, 20))
    if semana == 7 and rede_convite is None:
        # Antes do resumo, para o registro novo aparecer nele.
        call rede_convite_semana7 from _rede_convite_semana7
    # Antes da agenda: ela já passa para a semana seguinte, e a mensagem é desta.
    $ im_gancho_entregar(semana)
    call agenda_planejar_proxima(semana + 1) from _agenda_proxima_semana
    $ renpy.dynamic("im_parada_novos")
    $ im_parada_novos = im_parada_preparar(semana)
    $ autosave_solicitar(__("Semana {n} concluída").format(n=semana))
    call screen im_parada(semana, im_parada_novos)
    call ligacao_de_segunda(semana) from _im_parada_ligacao_segunda
    if semana == 7 and current_route() == "corporativo":
        # Quinta da semana 8: a próxima cena já é na sexta.
        call ligacao_ingrid_s8 from _im_parada_ligacao_ingrid
    $ renpy.dynamic("im_proxima_cena")
    $ im_proxima_cena = im_cena_semana_seguinte(current_route(), semana)
    if im_proxima_cena:
        # set_time só detecta o novo dia quando a hora recua.
        if (game_hour, game_minute) <= im_proxima_cena[1]:
            $ rw_player_new_day()
        $ set_time(*im_proxima_cena[1])
        call im_indicador_dia(im_proxima_cena[0], semana + 1, *im_proxima_cena[2:]) from _im_dia_proxima_semana

    return


init python:
    def im_cena_semana_seguinte(rota, semana):
        # Dia, hora, fundo, lugar. Sem dia civil, o quinto campo nomeia a fase.
        cenas = {
            "saude": {
                3: (None, (9, 0), "escritorio_interior_manha_ocupado", _("Escritório"), _("Arquitetura")),
                4: ("sexta", (9, 0), "escritorio_interior_manha_ocupado", _("Escritório")),
                5: ("segunda", (14, 10), "escritorio_interior_tarde_ocupado", _("Escritório")),
                6: (None, (9, 0), "escritorio_interior_manha_ocupado", _("Escritório"), _("Testes")),
                7: (None, (9, 0), "escritorio_interior_manha_ocupado", _("Escritório"), _("Implantação")),
            },
            "startup": {
                1: ("segunda", (9, 30), "startup_coworking_manha", _("Coworking")),
                2: ("segunda", (9, 0), "startup_coworking_manha", _("Coworking")),
                3: ("segunda", (10, 0), "startup_coworking_manha", _("Coworking")),
                4: ("segunda", (9, 30), "casarao_reuniao_dia", _("Sala de reuniões")),
                5: ("terca", (10, 0), "startup_coworking_manha", _("Coworking")),
                6: ("quarta", (9, 0), "startup_coworking_manha", _("Coworking")),
                7: ("segunda", (9, 0), "startup_coworking_manha", _("Coworking")),
            },
            "corporativo": {
                1: ("segunda", (9, 0), "compasso_escritorio_manha_ocupado", _("Escritório")),
                2: ("segunda", (9, 0), "compasso_escritorio_manha_ocupado", _("Escritório")),
                3: ("terca", (9, 0), "torre_reuniao_dia", _("Sala de reuniões")),
                4: ("segunda", (9, 0), "torre_reuniao_dia", _("Sala de reuniões")),
                5: ("segunda", (9, 0), "compasso_escritorio_manha_ocupado", _("Escritório")),
                6: ("segunda", (9, 15), "compasso_escritorio_manha_ocupado", _("Escritório")),
                7: ("sexta", (18, 0), "compasso_escritorio_tarde_ocupado", _("Escritório")),
            },
        }
        if rota == "saude" and semana == 2 and not persistent.im_pular and agenda_noite_disponivel(3, "terca") and not im_bloco_concluido(3, "terca"):
            return ("terca", _im_hm(AGENDA_INICIO), "campus_sala_noite", _("Campus"))
        return cenas.get(rota, {}).get(semana)

label im_indicador_dia(dia, semana, fundo="quarto_manha", contexto=None, fase=None):
    # O avanço rápido não deve ficar preso em cartões temporizados.
    if not renpy.is_skipping():
        $ renpy.dynamic("im_dia_plano")
        $ im_dia_plano = cidade_cartao(fundo)
        call screen im_indicador_dia(dia, semana, fundo, contexto, fase, im_dia_plano)
    return

transform im_dia_entrada:
    alpha 0.0
    linear 0.8 alpha 1.0

screen im_indicador_dia(dia, semana, fundo="quarto_manha", contexto=None, fase=None, plano=None):
    modal True
    zorder 200
    add ("bg cidade_" + plano if plano else "bg " + fundo)
    if im_animacoes_ligadas():
        add Solid("#15212b55") at im_dia_entrada
    else:
        add Solid("#15212b55")
    if dia is None:
        $ titulo = __("Semana {n} · {fase}").format(n=semana, fase=__(fase))
    else:
        $ nome_dia = {"segunda": _("Segunda-feira"), "terca": _("Terça-feira"), "quarta": _("Quarta-feira"), "quinta": _("Quinta-feira"), "sexta": _("Sexta-feira"), "sabado": _("Sábado"), "domingo": _("Domingo")}[dia]
        $ titulo = __(nome_dia) + " · " + __("Semana {n}").format(n=semana)
    frame:
        style "nb_painel"
        xalign 0.5
        yalign 0.38
        xmaximum 1100
        padding (52, 32)
        vbox:
            spacing 8
            xalign 0.5
            text titulo:
                id "im_dia_titulo"
                style "nb_titulo"
                text_align 0.5
            text ((contexto or _("República")) + " · " + im_hora_texto((game_hour, game_minute))) style "nb_texto" text_align 0.5 xalign 0.5
    timer (2.8 if im_animacoes_ligadas() else 1.4) action Return()
    key "dismiss" action Return()
    button:
        xfill True
        yfill True
        background None
        action Return()


label pista_lembrar(pid):
    # Formato 1 (§3.3): antes de um menu pedagógico. Sem a pista (ou já
    # usada), não mostra nada. O menu seguinte não muda.
    if not pista_disponivel(pid):
        return
    $ renpy.dynamic("pl_titulo", "pl_texto")
    $ pl_titulo = pista_dados(pid)["titulo"]
    $ pl_texto = pista_dados(pid)["texto"]
    menu:
        "Lembrar: [pl_titulo!t]" (tipo="pista"):
            $ pista_usar(pid)
            "{i}[pl_texto!t]{/i}"
        "Seguir sem lembrar" (tipo="pista"):
            pass
    return


# -------------------------------
# Falas genéricas: usadas quando o label de conteúdo ainda não existe.
# O nome que faltou vai para o log e para IM_DIAG.genericos.
# -------------------------------
label im_generico_abertura:
    if im_semana_atual == 1:
        "{i}Agora você tem um tempo livre. No mapa dá para ver quem está em cada lugar e o que dá para fazer por lá. Confira quantos minutos leva cada atividade, porque não dá tempo de fazer tudo.{/i}"
        "{i}Você gasta energia quando ajuda alguém, observa ou estuda. Se precisar recuperar energia, pode descansar. Dá para aprender o que o estágio exige mesmo sem fazer nenhuma dessas atividades.{/i}"
    elif energia_cansaco():
        "{i}A semana pesou. Hoje o tempo livre é mais curto.{/i}"
    return

label im_generico_conversar:
    $ renpy.say(None, im_fala_generica(im_op))
    $ renpy.dynamic("im_g_fala")
    $ im_g_fala = im_fala_offline(im_op["alvo"])
    if im_g_fala:
        $ renpy.say(im_g_fala[0], im_g_fala[1])
    return

label im_generico_observar:
    $ renpy.say(None, im_fala_generica(im_op))
    return

label im_generico_estudar:
    $ renpy.say(None, im_fala_generica(im_op))
    return

label im_generico_descansar:
    $ renpy.say(None, im_fala_generica(im_op))
    return

label im_generico_ajudar:
    $ renpy.say(None, im_fala_generica(im_op))
    return

label im_generico_mentoria:
    $ renpy.say(None, im_fala_generica(im_op))
    return
