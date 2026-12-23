# Preparação visual das cenas dos favores com arte que já existe: jardim de Joice, Pingo, praça e
# roupas por ocasião. Não muda custo, escolha, recompensa nem retorno; só o que aparece na tela.
# Rodar pelo nome, com as capturas fora do repositório:
#   $env:RW_INSPECAO_DIR = "X:/dev-tmp/requirements-whisper/preparacao-visual-cgs"
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test preparacao_visual_cgs --savedir "<pasta>"
default rw_pv_retorno = None
default rw_pv_label = "favor_jardim_joice"
default rw_pv_etapa = "conhecer"
default rw_pv_poi = ""

image rw_pv_sentinela = Solid("#d94f4f", xysize=(120, 120))

init python:
    def rw_contatos_trocados():
        """Sem o menu de trocar contato no meio das falas: as suítes esperam as escolhas da história."""
        for cid in CONTATOS_CIDADE:
            setattr(store, "contato_" + cid, True)

# Chama uma história pelo nome e termina com uma fala-marcador (a cena fica na tela até ela).
label rw_pv_chamar:
    # Como o despachante: o fundo do local da etapa já está na tela quando a história começa.
    if rw_pv_poi:
        # O mapa faz as duas coisas ao chegar (fundo e im_local); sem im_local a faixa de local fica errada.
        $ im_local = rw_pv_poi
        $ im_mostrar_local({"poi": rw_pv_poi})
    $ rw_contatos_trocados()
    call expression rw_pv_label pass (etapa=rw_pv_etapa) from _rw_pv_chamar_historia
    $ rw_pv_retorno = _return
    "Fim da cena de teste."
    return

label rw_pv_cenario_original:
    scene bg quarto_manha
    show rw_pv_sentinela at left
    $ rw_contatos_trocados()
    call expression rw_pv_label pass (etapa=rw_pv_etapa) from _rw_pv_cenario_historia
    $ rw_pv_retorno = _return
    "De volta ao cenário original."
    return

label rw_pv_cena_seguinte:
    scene bg quarto_manha
    "Cena seguinte, sem restos da anterior."
    return

label rw_pv_passeio:
    $ im_local = "joice_passeio"
    $ im_mostrar_local({"poi": "joice_passeio"})
    show expression joice_sprite("neutral") as joice at right_zoom
    "Palmeiras da praça."
    hide joice
    return

testsuite preparacao_visual_cgs:
    before testcase:
        python hide:
            renpy._rw_pv_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        # A CG da abertura (camada "cg", de outro trabalho) não pode cobrir as cenas destes testes.
        $ renpy.scene(layer="cg")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ favores_itens = {}
        $ joice_conhecida = True
        $ joice_entrada_semana = 1
        $ joice_convite_casa = True
        $ im_bloco_atual = "principal"
        $ im_semana_atual = 3
        $ im_local = "joice_casa"
        $ rw_pv_poi = ""
        $ set_time(15, 0)

    after testcase:
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_pv_prefs
            del renpy._rw_pv_prefs

    # ---------- jardim de Joice ----------

    testcase jardim_usa_fundo_gato_e_roupa_da_rotina:
        parameter semana = [3, 5, 6, 8]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = semana
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "conhecer"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        pause 0.3
        assert eval FAVORES_DIAG.bg == ("favor_jardim_joice_chuva" if semana == 5 else "favor_jardim_joice")
        assert eval FAVORES_DIAG.joice == "joice " + {3: "casa", 5: "chuva", 6: "casa", 8: "celebracao"}[semana] + "_neutral"
        assert eval renpy.showing("favor_animal gato") and renpy.showing("joice") and renpy.showing("bg")
        screenshot rw_insp.cap("jardim_s" + str(semana), maior)
        click "Seguir o caminho sem se aproximar"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is True and favor_historia_valor("foto_joice", "jardim_encontro")
        assert eval not renpy.showing("favor_animal") and not renpy.showing("joice")

    testcase jardim_a_noite_usa_o_fundo_escurecido:
        $ im_semana_atual = 6
        $ set_time(19, 10)
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "conhecer"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        pause 0.3
        assert eval FAVORES_DIAG.bg == "favor_jardim_joice_noite"
        screenshot rw_insp.cap("jardim_noite")
        click "Seguir o caminho sem se aproximar"
        advance until "Fim da cena de teste."

    testcase tigela_nao_mostra_o_gato_e_recusa_nao_deixa_nada:
        $ im_semana_atual = 5
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "tigela"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        assert eval not renpy.showing("favor_animal") and renpy.showing("joice")
        click "Preferir só acompanhar Joice"
        advance until "Fim da cena de teste."
        assert eval not renpy.showing("joice") and not renpy.showing("favor_animal")
        assert eval "jardim_tigela" not in favores_itens

    testcase retorno_ao_jardim_mostra_o_gato_e_sai_limpo:
        $ im_semana_atual = 8
        $ favor_escolher("foto_joice", "gato_nome", "Nori")
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "retorno"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        assert eval renpy.showing("favor_animal gato")
        click "Só ficar um pouco aqui"
        advance until "Fim da cena de teste."
        assert eval not renpy.showing("favor_animal")

    testcase save_e_load_no_jardim_conservam_gato_e_joice:
        $ im_semana_atual = 3
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "conhecer"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        run FileSave("rw_pv_jardim", confirm=False)
        pause 0.3
        run Function(renpy.hide, "favor_animal")
        run Function(renpy.hide, "joice")
        assert eval not renpy.showing("favor_animal")
        run FileLoad("rw_pv_jardim", confirm=False)
        pause until eval renpy.showing("favor_animal gato") and renpy.get_screen("choice") timeout 15
        assert eval renpy.showing("joice")
        click "Seguir o caminho sem se aproximar"
        advance until "Fim da cena de teste."
        assert eval not renpy.showing("favor_animal")

    # ---------- Pingo ----------

    testcase pingo_dorme_no_plantao_e_a_recusa_sai_limpa:
        $ im_semana_atual = 4
        $ rw_pv_label = "favor_historia_animais"
        $ rw_pv_etapa = "preparar"
        $ rw_pv_poi = "favor_pontes_sala"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        assert eval renpy.showing("favor_animal pingo_deitado") and renpy.showing("favor_pessoa")
        assert eval "Pontes" in hud_local_dados()["nome"] and "Joice" not in hud_local_dados()["nome"]
        pause 0.3
        screenshot rw_insp.cap("pingo_plantao")
        click "Recusar este favor"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and not favor_aceito("animais")
        assert eval favor_estado("animais")["escolhas"]["convite"] == "recusado"
        assert eval not renpy.showing("favor_animal") and not renpy.showing("favor_pessoa")

    testcase adiar_o_convite_de_pingo_tambem_sai_limpo:
        $ im_semana_atual = 4
        $ rw_pv_label = "favor_historia_animais"
        $ rw_pv_etapa = "preparar"
        $ rw_pv_poi = "favor_pontes_sala"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Conferir a agenda e decidir depois"
        advance until "Fim da cena de teste."
        assert eval rw_pv_retorno is False and favor_estado("animais")["escolhas"]["convite"] == "adiado"
        assert eval not renpy.showing("favor_animal") and not renpy.showing("favor_pessoa")

    # Cada ação real mostra a pose real de Pingo, pelo envelope (a entrada do Centro Pontes); a captura é
    # tirada na fala que vem depois da escolha, e ao fim o cão tem de ter sumido.
    testcase pingo_caminha_com_a_guia_no_patamar_e_some_ao_sair:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 6
        $ favor_iniciar("animais")
        $ favor_concluir("animais", "apresentacao_e_devolutiva")
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = "favor_historia_animais"
        $ rw_pv_etapa = "continuidade"
        $ rw_pv_poi = "favor_pontes_entrada"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        assert eval renpy.showing("favor_animal pingo_sentado")
        assert eval "Pontes" in hud_local_dados()["nome"] and "entrada" in hud_local_dados()["nome"].lower()
        pause 0.3
        screenshot rw_insp.cap("pingo_antes_do_passeio", maior)
        click "Caminhar junto, deixando Bento segurar a guia"
        advance until "Acho que o passeio dele tem capítulos. Sempre relê esse canto."
        pause 0.3
        assert eval renpy.showing("favor_animal pingo_guia") and not renpy.showing("favor_animal pingo_deitado")
        assert eval "Pontes" in hud_local_dados()["nome"]
        python hide:
            x, y, w, h = renpy.get_image_bounds("favor_animal")
            renpy._rw_pv_pingo = (int(x), int(y + h), int(w), int(h))
        # Patamar diante da porta: pés no mesmo chão, fora do gradil/portão (x < 1000) e menor que Bento.
        assert eval renpy._rw_pv_pingo[1] == 688 and renpy._rw_pv_pingo[1] <= 720
        assert eval renpy._rw_pv_pingo[3] <= 200
        screenshot rw_insp.cap("pingo_passeio_caminhar", maior)
        advance until "Fim da cena de teste."
        assert eval favor_historia_valor("animais", "passeio") == "caminhar"
        assert eval not renpy.showing("favor_animal") and not renpy.showing("favor_pessoa")

    testcase pingo_no_passeio_curto_tambem_usa_a_guia:
        $ im_semana_atual = 6
        $ favor_iniciar("animais")
        $ favor_concluir("animais", "apresentacao_e_devolutiva")
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = "favor_historia_animais"
        $ rw_pv_etapa = "continuidade"
        $ rw_pv_poi = "favor_pontes_entrada"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Observar um pequeno trecho e voltar mais cedo"
        advance until "Acho que o passeio dele tem capítulos. Sempre relê esse canto."
        assert eval favor_historia_valor("animais", "passeio") == "curto" and renpy.showing("favor_animal pingo_guia")
        advance until "Fim da cena de teste."
        assert eval not renpy.showing("favor_animal")

    testcase conversar_no_banco_nao_mostra_passeio:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 6
        $ favor_iniciar("animais")
        $ favor_concluir("animais", "apresentacao_e_devolutiva")
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = "favor_historia_animais_cena"
        $ rw_pv_etapa = "continuidade"
        $ rw_pv_poi = "favor_pontes_entrada"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        click "Preferir conversar no banco"
        advance until "Fim da cena de teste."
        assert eval favor_historia_valor("animais", "passeio") == "banco"
        assert eval renpy.showing("favor_animal pingo_deitado") and not renpy.showing("favor_animal pingo_guia")
        pause 0.3
        screenshot rw_insp.cap("pingo_banco", maior)

    # O chão dos animais é físico: não muda com o tamanho do texto e os pés ficam acima da caixa maior (720 px).
    testcase animais_pequenos_no_mesmo_chao_nas_duas_fontes:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ im_semana_atual = 6
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "conhecer"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        pause 0.3
        python hide:
            x, y, w, h = renpy.get_image_bounds("favor_animal")
            renpy._rw_pv_gato = (int(x), int(y + h), int(w))
        assert eval renpy._rw_pv_gato[1] == 735 and renpy._rw_pv_gato[2] <= 200
        click "Seguir o caminho sem se aproximar"
        advance until "Fim da cena de teste."

    # O envelope devolve o cenário depois do banco: Pingo descansa na cena, mas não vaza para a seguinte.
    testcase conversar_no_banco_pelo_envelope_nao_vaza_o_cao:
        $ im_semana_atual = 6
        $ favor_iniciar("animais")
        $ favor_concluir("animais", "apresentacao_e_devolutiva")
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = "favor_historia_animais"
        $ rw_pv_etapa = "continuidade"
        run Jump("rw_pv_cenario_original")
        advance until screen "choice"
        click "Preferir conversar no banco"
        advance until "De volta ao cenário original."
        assert eval favor_historia_valor("animais", "passeio") == "banco"
        assert eval not renpy.showing("favor_animal") and renpy.showing("rw_pv_sentinela")

    # ---------- concurso e campus ----------

    testcase concurso_usa_roupa_da_ocasiao_sem_antecipar_resultado:
        parameter etapa = ["preparar", "evento"]
        $ im_semana_atual = 4 if etapa == "preparar" else 7
        $ favor_iniciar("concurso_joice")
        $ favor_escolher("concurso_joice", "modalidade", "aberta")
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = "favor_historia_concurso_joice_cena"
        $ rw_pv_etapa = etapa
        if eval etapa == "preparar":
            run Jump("rw_pv_chamar")
            advance until screen "favor_folha"
            assert eval FAVORES_DIAG.joice == "joice campus_thinking"
            keysym "K_ESCAPE"
            advance until "Fim da cena de teste."
        else:
            $ rw_pv_poi = "favor_mercado_salao"
            run Jump("rw_pv_chamar")
            advance until "Passei a semana tirando excesso e vim vestida de sobra."
            pause 0.3
            assert eval FAVORES_DIAG.joice == "joice passeio_neutral"
            screenshot rw_insp.cap("concurso_evento")
            advance until "Fim da cena de teste."
            assert eval not favor_historia_valor("concurso_joice", "premio") and favor_historia_valor("concurso_joice", "resultado") == "mostra_sem_juri"
            assert eval not renpy.showing("favor_banco")

    testcase segundo_passeio_do_campus_e_externo_na_luz_do_horario:
        parameter hora = [9, 15, 19]
        $ im_semana_atual = 6
        $ set_time(hora, 20)
        $ im_local = "campus_sala"
        $ favor_iniciar("campus_avesso")
        $ favor_escolher("campus_avesso", "primeiro_passeio", True)
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = "favor_historia_campus_avesso_cena"
        $ rw_pv_etapa = "evento"
        $ rw_pv_poi = "campus_sala"
        run Jump("rw_pv_chamar")
        advance until "Ele recebeu decoração."
        pause 0.3
        assert eval FAVORES_DIAG.bg == {9: "favor_praca_manha", 15: "favor_praca_tarde", 19: "favor_praca_noite"}[hora]
        assert eval FAVORES_DIAG.joice == "joice campus_neutral" and renpy.showing("joice")
        screenshot rw_insp.cap("campus_segundo_passeio_h" + str(hora))
        advance until "Fim da cena de teste."
        assert eval favor_historia_valor("campus_avesso", "segundo_passeio") is True

    testcase passeio_da_semana_7_e_na_praca_e_nao_na_fachada:
        parameter hora = [9, 15, 19]
        $ im_semana_atual = 7
        $ set_time(hora, 0)
        assert eval im_poi_bg("joice_passeio", 7) == {9: "favor_praca_manha", 15: "favor_praca_tarde", 19: "favor_praca_noite"}[hora]
        assert eval "fachada" not in str(im_poi("joice_passeio")["bg"])
        $ im_local = "joice_passeio"
        run Jump("rw_pv_passeio")
        advance until "Palmeiras da praça."
        assert eval renpy.showing("joice") and "Passeio com Joice" in hud_local_dados()["nome"] and "Palmeiras" in hud_local_dados()["lugar"]
        pause 0.3
        screenshot rw_insp.cap("praca_semana7_h" + str(hora))

    # ---------- limpeza sobre o cenário do chamador ----------

    testcase historia_devolve_o_cenario_original_e_nao_contamina_a_proxima:
        parameter historia = [("favor_historia_foto_joice", "preparar", "recusar"), ("favor_jardim_joice", "conhecer", "seguir"), ("favor_historia_animais", "preparar", "adiar"), ("favor_historia_campus_avesso", "evento", "")]
        $ im_semana_atual = 6
        $ im_local = "campus_sala"
        $ favor_iniciar("campus_avesso")
        run Hide("favor_aceito_aviso")
        $ rw_pv_label = historia[0]
        $ rw_pv_etapa = historia[1]
        run Jump("rw_pv_cenario_original")
        if eval historia[2] == "recusar":
            advance until screen "choice"
            click "Recusar este favor"
        if eval historia[2] == "seguir":
            advance until screen "choice"
            click "Seguir o caminho sem se aproximar"
        if eval historia[2] == "adiar":
            advance until screen "choice"
            click "Conferir a agenda e decidir depois"
        advance until "De volta ao cenário original."
        assert eval renpy.showing("rw_pv_sentinela")
        assert eval not renpy.showing("favor_animal") and not renpy.showing("favor_pessoa") and not renpy.showing("joice")
        assert eval tuple(renpy.get_attributes("bg") or ()) == ("quarto_manha",)
        run Jump("rw_pv_cena_seguinte")
        advance until "Cena seguinte, sem restos da anterior."
        assert eval not renpy.showing("favor_animal") and not renpy.showing("joice") and not renpy.showing("rw_pv_sentinela")

    testcase jardim_com_movimento_reduzido_continua_legivel:
        parameter maior = [False, True]
        $ persistent.vida_movimento = False
        $ persistent.texto_maior = maior
        $ im_semana_atual = 5
        $ rw_pv_label = "favor_jardim_joice"
        $ rw_pv_etapa = "conhecer"
        run Jump("rw_pv_chamar")
        advance until screen "choice"
        pause 0.3
        assert eval renpy.showing("favor_animal gato") and FAVORES_DIAG.bg == "favor_jardim_joice_chuva"
        screenshot rw_insp.cap("jardim_movimento_reduzido", maior)
        click "Seguir o caminho sem se aproximar"
        advance until "Fim da cena de teste."
