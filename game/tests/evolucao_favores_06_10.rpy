# Ecos dos favores 06 a 10 (cineclube, varal, campus pelo avesso, foto de Joice, galeria de Nara).
# Cada caso monta o estado de uma etapa, roda a cena real com um piloto que responde menus e folhas
# e confere o que o jogador pôde ler ou ver. Para rodar:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test evolucao_favores_06_10 --savedir "<pasta fora do repositório>"
label rw_ev_chamar:
    $ rw_ev.ativar()
    call expression rw_ev_label pass (etapa=rw_ev_etapa)
    $ rw_ev_retorno = _return
    $ rw_ev.desligar()
    $ rw_ev_fim = True
    "Fim da cena de teste."
    return

init 998 python in rw_ev:
    import types
    import store
    renpy = store.renpy
    estado = types.SimpleNamespace(ativo=False, folhas={}, menus=(), falas=[], eventos=[], cartoes={}, passos=0)

    def preparar(folhas=None, menus=()):
        # Só guarda as respostas. O piloto liga dentro da cena de teste, para não consumir o say anterior.
        estado.folhas = dict(folhas or {})
        estado.menus = tuple(menus)
        estado.ativo = False

    def ativar():
        estado.falas = []
        estado.eventos = []
        estado.cartoes = {}
        estado.passos = 0
        estado.ativo = True

    def desligar():
        estado.ativo = False

    def disse(trecho):
        return any(trecho in f for f in estado.falas)

    def cartao(titulo, nome):
        return dict(estado.cartoes.get(titulo, ())).get(nome, "")

    def ordem(evento):
        return next((i for i, e in enumerate(estado.eventos) if e == evento), None)

    def passo():
        if not estado.ativo or renpy.context()._menu:
            return
        estado.passos += 1
        if estado.passos > 1500:
            estado.ativo = False
            raise AssertionError("Cena de favor sem término após 1500 interações")
        folha = renpy.get_screen("favor_folha")
        menu = renpy.get_screen("choice")
        if folha:
            titulo = str(folha.scope.get("titulo"))
            opcoes = folha.scope.get("opcoes", ())
            estado.cartoes[titulo] = [(str(c), str(t)) for c, t in folha.scope.get("cartoes", ())]
            valor = False
            if opcoes:
                valor = estado.folhas.get(titulo, opcoes[0][0])
            estado.eventos.append(("folha", titulo))
            renpy.end_interaction(valor)
        elif renpy.get_screen("cinema_quadro"):
            renpy.end_interaction(True)
        elif store.rw_jogos.piloto():
            renpy.end_interaction(store.rw_jogos.piloto()[1])
        elif renpy.get_screen("campus_mesa_montagem"):
            estado.eventos.append(("mesa", "campus"))
            renpy.end_interaction(tuple(renpy.get_screen("campus_mesa_montagem").scope["ordem"]))
        elif menu:
            itens = [i for i in menu.scope.get("items", ()) if i.action is not None]
            if not itens:
                return
            escolhido = itens[0]
            for preferido in estado.menus:
                achado = next((i for i in itens if preferido in str(i.caption)), None)
                if achado is not None:
                    escolhido = achado
                    break
            estado.eventos.append(("menu", str(escolhido.caption)))
            renpy.end_interaction(escolhido.action())
        elif renpy.get_screen("say"):
            # O texto da tela já vem com as variáveis substituídas; o filtro de texto do motor não vê isso.
            estado.falas.append(str(renpy.get_screen("say").scope.get("what", "")))
            renpy.end_interaction(True)

    store.config.periodic_callbacks.append(passo)

testsuite evolucao_favores_06_10:
    before testcase:
        python hide:
            renpy._rw_ev_prefs = (persistent.texto_maior, _preferences.text_cps, _preferences.transitions)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ favores_aceitos = {}
        $ favores_dados = {}
        $ favores_itens = {}
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_intro_vista = True
        $ joice_entrada_semana = 1
        $ im_bloco_atual = "principal"
        $ im_semana_atual = 6
        $ set_time(15, 0)
        $ rw_ev_fim = False

    after testcase:
        $ rw_ev.desligar()
        run Function(renpy.hide, "favor_pessoa")
        run Hide("favor_aceito_aviso")
        run Hide("favor_concluido_aviso")
        python hide:
            persistent.texto_maior, _preferences.text_cps, _preferences.transitions = renpy._rw_ev_prefs
            del renpy._rw_ev_prefs

    # ---------------- cineclube ----------------

    testcase cineclube_retorno_da_roda_separa_realizada_de_anunciada:
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", "roda")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("Roda de relatos · realizada")
        assert eval rw_ev.disse("Exibição longa · anunciada, sem data")
        assert eval not rw_ev.disse("assistida")

    testcase cineclube_retorno_da_sessao_comentada_nomeia_o_trecho_autorizado:
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", "comentada")
        $ favor_escolher("cineclube", "trecho_autorizado", True)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("as duas partes ficaram bem separadas")
        assert eval rw_ev.disse("autorizaram")

    testcase cineclube_retorno_da_curta_diz_o_que_o_programa_nao_tem:
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", "curta")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("A conversa da parada não consta")

    testcase cineclube_retorno_respeita_foto_e_relato:
        parameter foto = ["grupo_autorizado", "cadeiras"]
        parameter relato = [True, False]
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", "curta")
        $ favor_escolher("cineclube", "foto", foto)
        $ favor_escolher("cineclube", "relato_guardado", relato)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        if eval foto == "grupo_autorizado":
            assert eval rw_ev.disse("foto do grupo ficou no arquivo")
            assert eval not rw_ev.disse("cadeiras vazias")
        else:
            assert eval rw_ev.disse("cadeiras vazias")
            assert eval not rw_ev.disse("foto do grupo ficou no arquivo")
        if eval relato:
            assert eval rw_ev.disse("transcrição autorizada")
        else:
            assert eval rw_ev.disse("só na memória")
            assert eval not rw_ev.disse("transcrição autorizada")

    testcase cineclube_continuidade_recusada_nao_vira_sessao_assistida:
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", "curta")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "continuidade"
        $ rw_ev.preparar(menus=["Continuar só com a visita"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval not favor_historia_valor("cineclube", "mare_estrelas_assistido", False)
        assert eval rw_ev.disse("Pra eu marcar como assistida")
        assert eval not rw_ev.disse("Maré de Estrelas eu marquei")

    testcase cineclube_continuidade_assistida_registra_e_mantem_a_longa_fora:
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", "roda")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "continuidade"
        $ rw_ev.preparar(menus=["Assistir a Maré de Estrelas"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("cineclube", "mare_estrelas_assistido", False) is True
        assert eval rw_ev.disse("Maré de Estrelas eu marquei")
        assert eval rw_ev.disse("ainda não chegou")

    testcase cineclube_cartao_descreve_o_formato_realizado:
        parameter formato = ["curta", "comentada", "roda"]
        $ favor_iniciar("cineclube")
        $ favor_escolher("cineclube", "formato", formato)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_cineclube", "evento"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 90
        if eval formato == "curta":
            assert eval rw_ev.disse("programa da sessão curta")
        elif eval formato == "comentada":
            assert eval rw_ev.disse("programa da sessão comentada")
        else:
            assert eval rw_ev.disse("programa da roda realizada")
            assert eval rw_ev.disse("anunciada, sem data")
        assert eval rw_ev.disse("Não são vaga garantida")

    # ---------------- varal ----------------

    testcase varal_preparar_fecha_com_o_que_foi_confirmado:
        parameter composicao = ["rodizio", "historia", "segunda_etapa"]
        $ rw_ev_label, rw_ev_etapa = "favor_historia_varal_chuva", "preparar"
        $ rw_ev.preparar(folhas={"O que aparece hoje": composicao}, menus=["Aceitar este favor"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("varal_chuva", "composicao") == composicao
        if eval composicao == "rodizio":
            assert eval rw_ev.disse("sem hora marcada")
            assert eval not rw_ev.disse("etiqueta de Iara")
        elif eval composicao == "historia":
            assert eval rw_ev.disse("etiqueta de Iara")
            assert eval not rw_ev.disse("sem hora marcada")
        else:
            assert eval rw_ev.disse("Obras menores no varal")
            assert eval not rw_ev.disse("sem hora marcada")
        assert eval favor_estado("varal_chuva")["concluido"]

    testcase varal_retorno_pendente_continua_sem_data:
        parameter decisao = ["Manter a lembrança", "Encerrar meu lembrete"]
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "composicao", "segunda_etapa")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_varal_chuva", "retorno"
        $ rw_ev.preparar(menus=[decisao])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        if eval decisao == "Manter a lembrança":
            assert eval favor_historia_valor("varal_chuva", "etapa_posterior") == "pendente"
            assert eval rw_ev.disse("eu aviso a Iara primeiro")
        else:
            assert eval favor_historia_valor("varal_chuva", "etapa_posterior") == "lembrete_encerrado"
            assert eval rw_ev.disse("a segunda etapa ninguém marcou como feita")

    testcase varal_continuidade_responde_ao_destino_da_impressao:
        parameter destino = ["quarto", "mochila"]
        $ favor_iniciar("varal_chuva")
        $ favor_escolher("varal_chuva", "presente_varal_impressao", True)
        $ favor_entregar("varal_chuva", "varal_impressao")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_varal_chuva", "continuidade"
        $ rw_ev.preparar(menus=["Guardar a impressão para minha parede" if destino == "quarto" else "Continuar protegendo"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("varal_chuva", "destino_impressao") == destino
        assert eval favores_itens["varal_impressao"]["destino"] == destino
        assert eval rw_ev.disse("Na parede, então" if destino == "quarto" else "Na mochila também serve")

    # ---------------- campus pelo avesso ----------------

    testcase campus_selecionar_so_mostra_a_serie_no_destino_autorizado:
        parameter destino = ["concurso", "mural", "privado", "descartado"]
        $ favor_iniciar("campus_avesso")
        $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        $ rw_ev_label, rw_ev_etapa = "favor_historia_campus_avesso", "selecionar"
        $ rw_ev.preparar(menus=[{"concurso": "Concurso e exposição", "mural": "Mural do campus", "privado": "Álbum privado", "descartado": "Descartar as imagens"}[destino]])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("campus_avesso", "destino") == destino
        if eval destino == "descartado":
            assert eval favor_historia_valor("campus_avesso", "quadros") == ()
            assert eval rw_ev.disse("Nenhuma cópia fica")
            assert eval not rw_ev.disse("Banco reparado →")
        else:
            assert eval rw_ev.disse("Banco reparado → Corrimão → Sala aberta")
        if eval destino == "privado":
            assert eval rw_ev.disse("nada no mural")
        if eval destino == "mural":
            assert eval rw_ev.disse("no mural do campus")

    testcase campus_retorno_retirar_da_exposicao_vira_album_privado:
        $ favor_iniciar("campus_avesso")
        $ favor_escolher("campus_avesso", "destino", "mural")
        $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        $ rw_ev_label, rw_ev_etapa = "favor_historia_campus_avesso", "retorno"
        $ rw_ev.preparar(menus=["Retirar e conservar"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("campus_avesso", "destino") == "privado"
        assert eval rw_ev.disse("sai do mural")
        assert eval rw_ev.disse("Fica só no nosso álbum")

    testcase campus_retorno_manter_exposta_leva_os_titulos_para_o_suporte:
        $ favor_iniciar("campus_avesso")
        $ favor_escolher("campus_avesso", "destino", "concurso")
        $ favor_escolher("campus_avesso", "quadros", ("banco", "corrimao", "sala"))
        $ favor_escolher("campus_avesso", "ordem", ("banco", "corrimao", "sala"))
        $ rw_ev_label, rw_ev_etapa = "favor_historia_campus_avesso", "retorno"
        $ rw_ev.preparar(menus=["Manter a série exposta"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("campus_avesso", "exposta") is True
        assert eval rw_ev.disse("traz só os títulos da série exposta")
        assert eval rw_ev.disse("Banco reparado → Corrimão → Sala aberta")

    testcase campus_retorno_descartado_deixa_o_suporte_vazio:
        $ favor_iniciar("campus_avesso")
        $ favor_escolher("campus_avesso", "destino", "descartado")
        $ favor_escolher("campus_avesso", "quadros", ())
        $ rw_ev_label, rw_ev_etapa = "favor_historia_campus_avesso", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("Como as fotos foram descartadas, ele fica vazio")
        assert eval not rw_ev.disse("títulos da série")

    testcase campus_continuidade_sabe_o_que_ainda_pode_ser_consultado:
        parameter destino = ["descartado", "privado", "mural"]
        $ im_semana_atual = 8
        $ favor_iniciar("campus_avesso")
        $ favor_escolher("campus_avesso", "destino", destino)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_campus_avesso", "continuidade"
        $ rw_ev.preparar(folhas={"Uma cadeira, dois enquadramentos": "borda"})
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("campus_avesso", "oficina") == "borda"
        assert eval rw_ev.disse("Cortando assim, parece que a sala continua")
        if eval destino == "descartado":
            assert eval rw_ev.disse("Como a gente não ficou com as fotos")
        elif eval destino == "privado":
            assert eval rw_ev.disse("As nossas fotos ficam no álbum")
        else:
            assert eval rw_ev.disse("As nossas fotos continuam expostas")

    # ---------------- foto de Joice ----------------

    testcase foto_retorno_riso_so_cita_o_pao_se_ele_aconteceu:
        parameter momento = ["pao", "silencio"]
        $ favor_iniciar("foto_joice")
        $ favor_escolher("foto_joice", "versao", "riso")
        $ favor_escolher("foto_joice", "copia", False)
        $ favor_escolher("foto_joice", "momento", momento)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_foto_joice", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("aquele pão") == (momento == "pao")

    testcase foto_retorno_descartada_so_oferece_bilhete_sem_retrato:
        $ favor_iniciar("foto_joice")
        $ favor_escolher("foto_joice", "versao", "descartada")
        $ favor_escolher("foto_joice", "copia", False)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_foto_joice", "retorno"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("moldura vazia")
        assert eval rw_ev.disse("Não há retrato anexado")
        assert eval not rw_ev.disse("Botei perto do copo")
        assert eval not favor_historia_valor("foto_joice", "impressao_autorizada", False)

    testcase foto_retorno_com_copia_responde_a_cada_decisao:
        parameter decisao = ["Aceitar a moldura", "Preferir o bilhete", "Agradecer e recusar"]
        $ favor_iniciar("foto_joice")
        $ favor_escolher("foto_joice", "versao", "tranquila")
        $ favor_escolher("foto_joice", "copia", True)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_foto_joice", "retorno"
        $ rw_ev.preparar(menus=[decisao])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        if eval decisao == "Aceitar a moldura":
            assert eval favor_historia_valor("foto_joice", "presente") == "moldura"
            assert eval rw_ev.disse("Nada de perfil nem de grupo")
        elif eval decisao == "Preferir o bilhete":
            assert eval favor_historia_valor("foto_joice", "presente") == "bilhete"
            assert eval not favor_historia_valor("foto_joice", "impressao_autorizada", False)
            assert eval rw_ev.disse("A moldura fica comigo")
        else:
            assert eval favor_historia_valor("foto_joice", "presente") is None
            assert eval rw_ev.disse("a impressão fica comigo")

    testcase foto_continuidade_descartada_convida_para_sair_sem_camera:
        $ favor_iniciar("foto_joice")
        $ favor_escolher("foto_joice", "versao", "descartada")
        $ favor_escolher("foto_joice", "copia", False)
        $ favor_escolher("foto_joice", "presente", None)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_foto_joice", "continuidade"
        $ rw_ev.preparar()
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("Eu fazia aquele passeio de novo. Só que da próxima vez a câmera pode ficar em casa.")
        assert eval not rw_ev.disse("retrato")

    testcase foto_continuidade_nomeia_o_presente_aceito:
        parameter presente = ["moldura", "bilhete"]
        $ favor_iniciar("foto_joice")
        $ favor_escolher("foto_joice", "versao", "tranquila")
        $ favor_escolher("foto_joice", "copia", True)
        $ favor_escolher("foto_joice", "presente", presente)
        $ favor_entregar("foto_joice", "foto_joice_" + presente)
        if eval presente == "bilhete":
            python hide:
                for favor, item in (("mostra", "passe_colaborador"), ("portfolio", "nara_zine"), ("concurso_joice", "amostra_tecido")):
                    favor_iniciar(favor)
                    favor_entregar(favor, item)
                    favor_item_destino(item, "quarto")
        $ rw_ev_label, rw_ev_etapa = "favor_historia_foto_joice", "continuidade"
        $ rw_ev.preparar(menus=["Quero deixar na mesa do quarto"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev.disse("a moldura, achou um canto" if presente == "moldura" else "o bilhete, achou um canto")
        assert eval rw_ev.disse("A mesa está cheia") == (presente == "bilhete")
        $ rw_ev_destino = "mochila" if presente == "bilhete" else "quarto"
        assert eval favor_historia_valor("foto_joice", "destino_presente") == rw_ev_destino
        assert eval favores_itens["foto_joice_" + presente]["destino"] == rw_ev_destino

    testcase jardim_depois_do_descarte_nao_leva_camera_nem_retrato:
        parameter versao = ["descartada", "tranquila"]
        $ favor_iniciar("foto_joice")
        $ favor_escolher("foto_joice", "versao", versao)
        $ rw_ev_label, rw_ev_etapa = "favor_jardim_joice", "conhecer"
        $ rw_ev.preparar(menus=["Observar do banco", "Confirmar este apelido"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("foto_joice", "jardim_encontro")
        assert eval rw_ev.disse("Hoje é sem câmera") == (versao == "descartada")
        assert eval not rw_ev.disse("retrato")

    # ---------------- galeria de Nara ----------------

    testcase portfolio_preparar_mostra_a_placa_antes_de_pedir_a_aprovacao:
        parameter abertura = ["tema", "processo"]
        parameter legenda = ["sombra", "zine"]
        $ rw_ev_label, rw_ev_etapa = "favor_historia_portfolio", "preparar"
        $ rw_ev.preparar(folhas={"Abertura da vitrine": abertura}, menus=["Aceitar este favor", "Amostra com capa e duas páginas", "Legenda autorizada" if legenda == "sombra" else "Legenda: Janela às seis", "Rever com Nara"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval favor_historia_valor("portfolio", "aprovado")
        assert eval rw_ev.ordem(("folha", "Placa para Nara aprovar")) is not None
        assert eval rw_ev.ordem(("folha", "Placa para Nara aprovar")) < next(i for i, e in enumerate(rw_ev.estado.eventos) if e[0] == "menu" and e[1].startswith("Rever com Nara"))
        if eval legenda == "sombra":
            assert eval "Às seis, a sombra recolhe a roupa" in rw_ev.cartao("Placa para Nara aprovar", "Legenda")
        else:
            assert eval "do zine As casas acordadas" in rw_ev.cartao("Placa para Nara aprovar", "Legenda")
        assert eval ("janela" in rw_ev.cartao("Placa para Nara aprovar", "O que a revisão mudou").lower()) == (abertura == "tema")
        assert eval "duas páginas" in rw_ev.cartao("Placa para Nara aprovar", "Amostra")
        assert eval rw_ev.disse("Vou pôr a mesma abertura na plaquinha")

    testcase portfolio_rascunho_nao_conclui:
        $ rw_ev_label, rw_ev_etapa = "favor_historia_portfolio", "preparar"
        $ rw_ev.preparar(menus=["Aceitar este favor", "Guardar só o rascunho"])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        assert eval rw_ev_retorno is False
        assert eval not favor_historia_valor("portfolio", "aprovado", False)
        assert eval not rw_ev.disse("Vou pôr a mesma abertura na plaquinha")

    testcase portfolio_retorno_conta_como_a_legenda_foi_lida:
        parameter legenda = ["sombra", "zine"]
        parameter sequencia = ["Acrescentar História em sequência", "Manter a legenda aprovada"]
        $ favor_iniciar("portfolio")
        $ favor_escolher("portfolio", "abertura", "tema")
        $ favor_escolher("portfolio", "amostra", 1)
        $ favor_escolher("portfolio", "legenda", legenda)
        $ rw_ev_label, rw_ev_etapa = "favor_historia_portfolio", "retorno"
        $ rw_ev.preparar(menus=[sequencia])
        run Jump("rw_ev_chamar")
        pause until eval rw_ev_fim timeout 60
        if eval legenda == "sombra":
            assert eval rw_ev.disse("parou ali e quis saber")
        else:
            assert eval rw_ev.disse("foi direto procurar o zine")
        if eval sequencia.startswith("Acrescentar"):
            assert eval favor_historia_valor("portfolio", "historia_sequencia") is True
            assert eval rw_ev.disse("a página avisa que tem continuação")
        else:
            assert eval favor_historia_valor("portfolio", "historia_sequencia") is False
            assert eval rw_ev.disse("do jeito que a gente leu junto")
