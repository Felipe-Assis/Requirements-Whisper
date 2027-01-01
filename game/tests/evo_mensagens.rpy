# Mensagens que chegam sozinhas: a fila, o aviso em casa, o que as cenas guardam no Papo e a conta da semana.
init python in rw_msg:
    import os
    import json
    import store

    EQUIPE = dict(saude=("developer_requirements", "developer_ai", "developer_coding", "developer_test", "developer_quality", "doutora_2"),
                  corporativo=("co_mentora", "co_legado", "co_dev", "co_qualidade", "co_supervisora", "co_solicitante"),
                  startup=("st_mentora", "st_techlead", "st_mobile", "st_qualidade", "st_ceo", "st_estudante"))

    def preparar(rota, semana):
        """Todo mundo com contato e livre, na semana pedida."""
        store.chosen_job = rota
        store.agenda_entrar_semana(semana)
        for cid in EQUIPE[rota] + ("npc_roommate", "joice"):
            setattr(store, "contato_" + cid, True)
            setattr(store, "disponivel_" + cid, True)
            store.contacts.add(cid)

    def por_semana():
        """{semana: [quem começou conversa]}, só as pessoais. Começa quem escreveu a primeira mensagem do assunto,
        tenha ela "chega:" ou não: assim aparece também a que o jogo esqueceu de contar."""
        saida = {}
        for cid, mensagens in store.rw_conversas.items():
            if cid not in store.CEL_GRUPOS:
                assuntos = set()
                for m in mensagens:
                    # Ficam fora a chamada perdida, o recado deixado logo depois de ligar, o áudio que já se
                    # ouviu na abertura e o bilhete do epílogo. Os outros áudios da Vó e o Davi da semana 7 contam.
                    if m["id"].split(":")[0] in ("vo_perdida", "lig_davi_s6", "lig_vinicius_s7", "lig_cesar_s6", "vo_gaveta", "bastao"):
                        continue
                    # Quem joga conta do erro, e Davi responde. Mesmo assim, a conversa ocupa um lugar da semana.
                    if m["id"] == "st_s7_davi:eu":
                        continue
                    partes = m["id"].replace("chega:", "").split(":")
                    # "Tem um minuto?" e o que a pessoa conta em seguida são a mesma conversa.
                    assunto = "presenca" if partes[0].startswith("presenca_") else ":".join(partes[:2]) if partes[0] == "roteiro" else partes[0]
                    if assunto not in assuntos:
                        assuntos.add(assunto)
                        if m["autor"] != "user":
                            saida.setdefault(m["semana"], []).append((cid, m["id"]))
        return saida

    def fora_da_conta():
        """Conversas que alguém começou e que recados_da_semana() não veria."""
        marcadas = {(c, m["id"].replace("chega:", "").split(":")[0]) for c, ms in store.rw_conversas.items() for m in ms
                    if m["id"].startswith(("chega:", "fim_semana_"))}
        return [(c, i) for v in por_semana().values() for c, i in v if (c, i.replace("chega:", "").split(":")[0]) not in marcadas]

    def anotar(nome):
        """A conta de um percurso, para o relatório da entrega."""
        pasta = os.environ.get("RW_INSPECAO_DIR")
        if pasta:
            os.makedirs(pasta, exist_ok=True)
            with open(os.path.join(pasta, "percurso_%s.json" % nome), "w", encoding="utf-8") as f:
                json.dump({"semanas": {str(s): v for s, v in sorted(por_semana().items())},
                           "conversas": {c: [[m["id"], m["autor"], m["texto"]] for m in ms] for c, ms in store.rw_conversas.items()}},
                          f, ensure_ascii=False, indent=1)

    def repetidas():
        return [c for c, ms in store.rw_conversas.items() if len({m["id"] for m in ms}) != len(ms)]

    def conferir_reservas(rota, semana, sozinho, namorando):
        store.joice_conhecida, store.joice_projetos, store.amizade_joice = True, {}, 0.0
        preparar(rota, semana)
        assert set(store.recados_reservas()) == sozinho, store.recados_reservas()
        store.namoro_estado = "namoro"
        assert set(store.recados_reservas()) == namorando, store.recados_reservas()
        while store.recados_entregar():
            pass
        assert len(store.recados_da_semana()) + len(store.recados_reservas()) <= 3

    def conferir_cesar(namora):
        store.joice_conhecida, store.joice_projetos, store.amizade_joice = True, {}, 0.0
        preparar("saude", 7)
        store.jogos_tem.update(["louca", "frescobol"])
        if namora:
            store.namoro_estado = "namoro"
        assert store.recados_entregar() == "developer_coding"
        assert store.recados_entregar() == (None if namora else "developer_test")
        assert set(store.recados_reservas()) == ({"risoto", "apoio"} if namora else {"risoto"})
        assert store.recados_cabe("risoto") and store.recados_cabe("apoio") == namora and store.recados_entregar() is None

    def ditas_na_cena(cid):
        """Para cada mensagem guardada da pessoa, se a cena mostrou o mesmo texto."""
        ditas = " | ".join(h.what for h in store._history_list if h.what)
        return [m["texto"] in ditas for m in store.conversa_mensagens(cid) if m["autor"] == cid]

    def sem_prefixo():
        """Nada do que foi guardado leva a marca da cena nem um nome por trocar."""
        return [m["texto"] for ms in store.rw_conversas.values() for m in ms
                if m["texto"].startswith("(") or "[NOME" in m["texto"] or "[player" in m["texto"]]

label rw_msg_recado:
    scene bg quarto_noite
    "Antes do recado."
    call recado_chegando
    "Fim do recado."
    return

label rw_msg_cena(alvo, *args):
    call expression alvo pass (*args)
    "Fim da cena."
    return

testsuite evo_mensagens:
    before testcase:
        $ renpy._rw_msg = (_preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.im_pular)
        $ _preferences.text_cps = 0
        $ _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        $ _preferences.text_cps, _preferences.transitions, persistent.texto_maior, persistent.im_pular = renpy._rw_msg

    testcase fila:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 3)
            # Quem está na sala não escreve.
            store.disponivel_npc_roommate = False
            assert recado_proximo() is None
            store.disponivel_npc_roommate = True
            # Sem o contato de Rafa, o convite espera.
            store.contato_npc_roommate = False
            store.contacts.discard("npc_roommate")
            assert recado_proximo() is None
            store.contato_npc_roommate = True
            store.contacts.add("npc_roommate")
            assert recados_entregar() == "npc_roommate"
            assert [m["id"] for m in conversa_mensagens("npc_roommate")] == ["chega:louca", "louca:2", "louca:3"]
            assert conversa_nao_lidas("npc_roommate") == 3
            assert not [a for a in chat_roteiro_assuntos("npc_roommate", limite=None) if a["id"].startswith("recado_")]
            assert recados_entregar() is None
            # Um convite de jogo por semana, e com três conversas ninguém mais começa outra.
            agenda_entrar_semana(4)
            # Na 4, a foto do sábado de Rafa guarda um dos três lugares: sobram dois.
            for n, cid in enumerate(("joice", "st_mentora")):
                assert recados_cabe()
                conversa_entregar(cid, "chega:teste%d" % n, cid, "Oi")
            assert recados_reservas() == {"sabado": "npc_roommate"} and recados_cabe("sabado")
            assert not recados_cabe() and recado_proximo() is None
            agenda_entrar_semana(5)
            assert recados_entregar() == "st_ceo" and recados_entregar() is None
            agenda_entrar_semana(6)
            assert recados_entregar() == "st_estudante"
            # Sem vaga na 6, Davi tenta de novo na 7. O da Lorena não sai pela fila.
            for cid in ("joice", "st_techlead"):
                conversa_entregar(cid, "chega:outro", cid, "Oi")
            assert recados_entregar() is None
            agenda_entrar_semana(7)
            assert recados_entregar() == "st_mobile"
            while recados_entregar():
                pass
            assert not papo_entregue("st_qualidade", "chega:st_s8_lorena")
            assert not rw_msg.repetidas()

    # Quem tem dia marcado na história guarda o lugar, e o recado de rotina cede.
    testcase lugares_reservados:
        run Start()
        pause until screen "say"
        python hide:
            store.joice_conhecida, store.joice_projetos = True, {}
            rw_msg.preparar("startup", 1)
            conversa_entregar("joice", "chega:joice_candidaturas", "joice", "Oi")
            assert recados_cabe()
            conversa_entregar("st_mentora", "chega:st_s1_mentora", "st_mentora", "Oi")
            assert recados_reservas() == {"blusa": "joice"} and not recados_cabe() and recados_cabe("blusa")

            rw_msg.preparar("startup", 6)
            store.jogos_tem.update(["louca", "frescobol", "pombo"])
            assert set(recados_reservas()) == {"sessao", "cartaz"} and recado_proximo()["id"] == "st_s6_davi"
            store.namoro_estado = "namoro"
            assert set(recados_reservas()) == {"sessao", "cartaz", "bom_dia"} and recado_proximo() is None
            # A sessão recusada não segura lugar para sempre.
            conversa_entregar("st_qualidade", "chega:st_s6_sessao", "st_qualidade", "Oi")
            assert "sessao" not in recados_reservas() and recados_cabe("bom_dia") and not recados_cabe()

            # Tentar resolver até tarde na 7: Bia, a loja e o apoio já fecham a semana.
            agenda_entrar_semana(7)
            conversa_entregar("st_estudante", "chega:st_s7_conta", "st_estudante", "Oi")
            for store.namoro_estado, store.encontro_marcado, pontos, cabe in (
                    ("namoro", None, 10, False), (None, {"programa": "praca"}, 10, False), (None, None, 10, False),
                    # Uma conversa em casa ainda leva de 9 a 10.
                    (None, None, 9, False), (None, None, 8, False), (None, None, 2, True)):
                store.amizade_joice = pontos
                assert recados_cabe() == cabe, (store.namoro_estado, pontos)
                assert (recado_proximo() is not None) == cabe

    # Joice escreve no almoço da semana 2 e completa as três com a Vó e a Bia: Otávio pergunta ao vivo.
    testcase semana_2_e_7_da_startup:
        run Start()
        pause until screen "say"
        python hide:
            store.joice_conhecida, store.joice_projetos = True, {}
            rw_msg.preparar("startup", 2)
            assert recados_cabe("horario")
            conversa_entregar("joice", "chega:joice_st_s2", "joice", "Oi")
            assert not recados_cabe("horario")
            store.st_horario_ao_vivo = True
            assert set(recados_reservas()) == {"vo", "caderno"} and recados_cabe("caderno") and recados_cabe("vo")
            # Na 7, com Bia, Davi e o apoio, a loja também vira conversa ao vivo. Sem ter perguntado do total, Davi não guarda lugar.
            rw_msg.preparar("startup", 7)
            store.namoro_estado = "namoro"
            conversa_entregar("st_estudante", "chega:st_s7_conta", "st_estudante", "Oi")
            assert recados_cabe("loja")
            store.ligacoes = {"davi_s6": "total"}
            assert not recados_cabe("loja")
            conversa_entregar("st_mobile", "chega:st_s7_davi", "st_mobile", "pô")
            assert not recados_cabe("loja")
            store.st_loja_ao_vivo = True
            assert set(recados_reservas()) == {"apoio"} and recados_cabe("apoio")

    # O sonho de César vem depois do pombo de Joseph, se o apoio e o risoto deixarem lugar.
    testcase cesar_quando_sobra_lugar:
        parameter namora = [False, True]
        run Start()
        pause until screen "say"
        $ rw_msg.conferir_cesar(namora)

    # Joice escreve na cena, e quem deixou para depois responde pelo Papo.
    testcase resposta_a_joice:
        parameter caso = [("saude", 8, "evolucao_joseph_risoto", "sa_s8_risoto", "pote"), ("corporativo", 5, "joice_cel_co_s5", "joice_co_s5", "trinta")]
        parameter depois = [False, True]
        run Start()
        pause until screen "say"
        $ joice_conhecida, encontros_semana7 = True, {"saude": "observar"}
        $ rw_msg.preparar(caso[0], caso[1])
        $ rw_msg_caso = caso
        run Call("rw_msg_cena", caso[2])
        advance until screen "choice"
        pause 0.3
        screenshot rw_insp.cap("joice_" + caso[3])
        if eval depois:
            click "Responder depois"
        else:
            click id "choice_opcao_0"
        if eval caso[0] == "corporativo":
            advance until screen "choice"
            click id "choice_opcao_0"
        advance until "Fim da cena."
        assert eval papo_entregue("joice", rw_msg_caso[3] + ":eu") != depois and len(recado_respostas("joice")) == (2 if depois else 0)
        assert eval rw_msg.por_semana() == {rw_msg_caso[1]: [("joice", "chega:" + rw_msg_caso[3])]}
        if eval depois:
            $ disponivel_joice = True
            run Call("chat_no_aparelho", "joice")
            pause until screen "chat_with_backend"
            click id ("chat_escolha_" + rw_msg_caso[4])
            pause until eval not chat_roteiro_pendente("joice")
            assert eval len(conversa_mensagens("joice")) == 5 and recado_respostas("joice") == []

    # A mesma conversa nos dois aparelhos. A lista do notebook vem com a frente 2B; sem ela não há o que conferir.
    testcase papo_no_notebook:
        parameter primeiro = ["notebook", "celular"]
        run Start()
        pause until screen "say"
        if eval renpy.has_screen("notebook_papo"):
            $ rw_msg.preparar("startup", 6)
            $ recados_entregar("st_s6_davi")
            assert eval conversa_nao_lidas("st_mobile") == 2
            if eval primeiro == "celular":
                run Call("chat_no_aparelho", "st_mobile")
                pause until screen "chat_with_backend"
                click id "chat_escolha_cancelou"
                pause until eval not chat_roteiro_pendente("st_mobile")
                $ rw_msg_antes = [m["texto"] for m in conversa_mensagens("st_mobile")]
                run [Hide("chat_with_backend"), Show("notebook_registros")]
                pause until screen "notebook_registros"
                assert eval renpy.get_widget("notebook_registros", "notebook_papo_nao_lidas") is None
                click id "notebook_aba_papo"
                pause 0.2
                click id "notebook_papo_st_mobile"
                pause 0.3
            else:
                run Show("notebook_registros")
                pause until screen "notebook_registros"
                assert eval renpy.get_widget("notebook_registros", "notebook_papo_nao_lidas").text[0] == "2"
                click id "notebook_aba_papo"
                pause 0.2
                click id "notebook_papo_st_mobile"
                pause 0.3
                click id "notebook_papo_resposta_cancelou"
                pause until eval not chat_roteiro_pendente("st_mobile")
                $ rw_msg_antes = [m["texto"] for m in conversa_mensagens("st_mobile")]
                run Hide("notebook_registros")
                run Call("chat_no_aparelho", "st_mobile")
                pause until screen "chat_with_backend"
            pause 0.3
            screenshot rw_insp.cap("papo_dois_aparelhos_" + primeiro)
            assert eval conversa_nao_lidas("st_mobile") == 0 and not any(a["app"] == "papo" for a in cel_avisos())
            assert eval len(rw_msg_antes) == 4 and [m["texto"] for m in conversa_mensagens("st_mobile")] == rw_msg_antes
            assert eval recado_respostas("st_mobile") == []

    # As mesmas reservas nas outras duas rotas, com quem tem a mensagem marcada.
    testcase lugares_das_outras_rotas:
        parameter caso = [("saude", 5, {"formula", "resumos"}, {"formula", "resumos"}), ("saude", 6, {"cartaz"}, {"cartaz", "bom_dia"}),
                          ("saude", 7, {"risoto"}, {"risoto", "apoio"}), ("corporativo", 6, {"cartaz", "botao"}, {"cartaz", "botao", "bom_dia"}),
                          ("corporativo", 7, {"pato"}, {"pato", "apoio"})]
        run Start()
        pause until screen "say"
        $ rw_msg.conferir_reservas(*caso)

    # O recado de Edson na véspera da virada só vem quando a cena de sexta o chama.
    testcase vespera_da_virada:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("corporativo", 8)
            while recados_entregar():
                pass
            assert not papo_entregue("co_solicitante", "chega:co_s8_edson")
        run Call("rw_msg_cena", "recado_chegando", "co_s8_edson")
        advance until screen "recado_aviso"
        keysym "K_RETURN"
        advance until "Fim da cena."
        assert eval papo_entregue("co_solicitante", "chega:co_s8_edson") and len(chat_roteiro_opcoes("co_solicitante")) == 2

    # O apoio e o bom-dia ocupam um lugar cada um; a resposta de quem joga, nenhum.
    testcase resposta_nao_conta:
        parameter caso = [("namoro_apoio_entrega", 7, "namoro_apoio", "Como você sabe?"), ("namoro_bom_dia", 5, "namoro_bom_dia", "Dormi pensando em você")]
        run Start()
        pause until screen "say"
        $ joice_conhecida, namoro_estado = True, "namoro"
        $ rw_msg.preparar("startup", caso[1])
        run Call("rw_msg_cena", caso[0])
        advance until screen "choice"
        click expression caso[3]
        if eval caso[1] == 5:
            advance until screen "choice"
            click "É a"
        advance until "Fim da cena."
        assert eval recados_da_semana() == [("joice", "chega:" + caso[2])] == rw_msg.por_semana()[caso[1]]
        assert eval papo_entregue("joice", caso[2] + ":eu")

    # O recado do suco só vem na quarta, e uma conversa aberta com Lorena não some com ele.
    testcase suco_depois_do_lancamento:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 8)
            store.jogos_tem.update(["louca", "frescobol", "pombo"])
            while recados_entregar():
                pass
            assert not papo_entregue("st_qualidade", "chega:st_s8_lorena")
            chat_abrir("st_qualidade")
            chat_roteiro_escolher("st_qualidade", "apresentacao")
            chat_roteiro_entregar("st_qualidade", chat_roteiro_pendente("st_qualidade"))
            chat_fechar()
            abertas = [o["assunto_id"] for o in chat_roteiro_opcoes("st_qualidade")]
            assert abertas and set(abertas) == {"apresentacao"}
        run Call("rw_msg_cena", "recado_chegando", "st_s8_lorena")
        advance until screen "recado_aviso"
        keysym "K_RETURN"
        advance until "Fim da cena."
        python hide:
            assert papo_entregue("st_qualidade", "chega:st_s8_lorena")
            chat_abrir("st_qualidade")
            primeira = chat_roteiro_opcoes("st_qualidade")[0]
            assert primeira["assunto_id"] == "apresentacao"
            chat_roteiro_escolher("st_qualidade", "apresentacao", primeira["id"])
            chat_roteiro_entregar("st_qualidade", chat_roteiro_pendente("st_qualidade"))
            assert [o["id"] for o in chat_roteiro_opcoes("st_qualidade")] == ["suco", "guardar"]

    # O convite de jogo não prende a conversa, e o aplicativo aparece com o primeiro jogo aceito.
    testcase primeiro_jogo_aceito:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 4)
            store.contato_npc_roommate = False
            store.contacts.discard("npc_roommate")
            assert recados_entregar() == "st_ceo"
        run Call("chat_no_aparelho", "st_ceo")
        pause until screen "chat_with_backend"
        assert eval [o["id"] for o in chat_roteiro_opcoes("st_ceo")] == ["baixar", "depois"] and chat_roteiro_assuntos("st_ceo")
        assert id "chat_assunto_apresentacao"
        pause 0.3
        screenshot rw_insp.cap("recado_e_assuntos")
        click id "chat_escolha_depois"
        pause until eval not chat_roteiro_pendente("st_ceo")
        assert eval "joguinhos" not in rw_apps("celular", "startup", 4) and [o["id"] for o in chat_roteiro_opcoes("st_ceo")] == ["baixar"]
        click id "chat_escolha_baixar"
        pause until eval not chat_roteiro_pendente("st_ceo")
        assert eval "frescobol" in jogos_tem and "joguinhos" in rw_apps("celular", "startup", 4)
        assert eval cel_aviso_texto("joguinhos", "novo").startswith(im_nome("st_ceo")) and "Rafa" not in cel_aviso_texto("joguinhos", "novo")
        assert eval not chat_roteiro_opcoes("st_ceo")

    # Dois jogos no mesmo minuto: o aviso continua com o nome de quem mandou o primeiro.
    testcase quem_mandou_o_primeiro_jogo:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 4)
            conversa_entregar("st_ceo", "roteiro:recado_st_frescobol:baixar:user", "user", "Bora! Se a gente chegar na quarta já tá valendo")
            conversa_entregar("npc_roommate", "roteiro:recado_louca:baixar:user", "user", "Baixei")
            assert jogos_tem == {"louca", "frescobol"} and jogo_mandado_por() == im_nome("st_ceo")

    # Quem só lê na semana seguinte ainda responde, sem falar do dia que passou.
    testcase resposta_na_semana_seguinte:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 1)
            recados_entregar("joice_candidaturas")
            assert [o["id"] for o in recado_respostas("joice")] == ["coracao", "conto"]
            agenda_entrar_semana(2)
            assert [o["id"] for o in recado_respostas("joice")] == ["depois"]
        run Call("chat_no_aparelho", "joice")
        pause until screen "chat_with_backend"
        click id "chat_escolha_depois"
        pause until eval len(conversa_mensagens("joice")) == 5
        assert eval recado_respostas("joice") == []

    # O aviso do grupo leva o nome do grupo, não a chave dele.
    testcase aviso_do_grupo:
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 4)
        $ conversa_entregar("grupo_startup", "x", "st_mobile", "Oi")
        assert eval any(a["texto"].startswith("Equipe GranaGo") for a in cel_avisos()) and not any("grupo_" in a["texto"] for a in cel_avisos())

    # O que ela aceita na cena é o que fica no Papo.
    testcase aceite_igual_ao_da_cena:
        parameter segundo = [False, True]
        run Start()
        pause until screen "say"
        $ joice_conhecida, amizade_joice, joice_pontos_dados = True, 10.0, sorted(joice_pontos_vividos())
        $ rw_msg.preparar("startup", 5)
        if eval segundo:
            $ encontros_feitos, namoro_estado = [dict(programa="orla_noite", hora="sabado_noite", objeto="nada", semana=4, lembrancas=[])], "calma"
        run Call("rw_msg_cena", "encontro_oferecer")
        advance until screen "choice"
        click "Convidar"
        pause until screen "encontro_convite"
        click id "encontro_programa_praca"
        pause 0.2
        click id "encontro_mandar"
        pause until not screen "encontro_convite"
        advance until "Fim da cena."
        assert eval rw_msg.ditas_na_cena("joice") == [True, True]

    # Qualquer plaquinha conta só a conversa de Kauã: o que Jorge responde fica no grupo.
    testcase plaquinha_no_grupo:
        parameter placa = [0, 1, 2, 3]
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("corporativo", 2)
        run Jump("co_08_casa_sem2")
        advance until screen "av_documento_tela"
        click id "av_documento_voltar"
        advance until screen "choice"
        click id ("choice_opcao_%d" % placa)
        advance until "Antes de dormir"
        assert eval [c for c, _i in rw_msg.por_semana()[2]] == ["co_dev"] and rw_msg.fora_da_conta() == []
        assert eval len(conversa_mensagens("grupo_corporativo")) == (0, 4, 3, 0)[placa] and not conversa_mensagens("co_legado")
        assert eval [m["autor"] for m in conversa_mensagens("co_dev")] == ["co_dev"] * 4 + ([] if placa == 3 else ["user"]) + ["co_dev"]
        assert eval rw_msg.sem_prefixo() == [] and CO_PLACAS[co_placa_kaua].replace("[NOME_CO_LEGADO]", "Jorge") in " ".join(m["texto"] for m in conversa_mensagens("co_dev"))

    testcase foto_da_camera_no_papo:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 4)
            fotos_minhas.guardar(dict(img=foto_jpeg(renpy.load_surface("images/momentos/blusa_parada.webp")), semana=4, data="semana 4", hora="10:00", lugar="Casa", tags=(), rosto=(), corpo=(),
                                      filtro=FOTO_FILTROS[0][0], vertical=False, legenda="Teste", mostrada_a=(), enviada_a=(), detalhe=None))
            foto_enviar(0, "st_mobile")
            assert [m["autor"] for m in conversa_mensagens("st_mobile")] == ["user", "st_mobile"]
        run Call("chat_no_aparelho", "st_mobile")
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("foto_no_papo")
        run FileSave("rw_foto", slot=True, confirm=False)
        run FileLoad("rw_foto", slot=True, confirm=False)
        pause until screen "chat_with_backend"
        assert eval conversa_mensagens("st_mobile")[0]["foto"]["legenda"] == "Teste"

    testcase jogo_ja_baixado:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 3)
            store.jogos_tem.add("louca")
            assert recado_proximo() is None

    testcase ler_agora:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 3)
        run Call("rw_msg_recado")
        advance until screen "recado_aviso"
        pause 0.3
        screenshot rw_insp.cap("recado_aviso", maior)
        run FileSave("rw_recado", slot=True, confirm=False)
        click id "recado_ler_agora"
        pause until screen "chat_with_backend"
        assert not screen "recado_aviso"
        assert eval conversa_nao_lidas("npc_roommate") == 0
        assert eval [o["id"] for o in chat_roteiro_opcoes("npc_roommate")] == ["baixar", "depois"]
        screenshot rw_insp.cap("recado_conversa", maior)
        click id "chat_escolha_baixar"
        pause until eval len(conversa_mensagens("npc_roommate")) == 5
        assert eval "louca" in jogos_tem
        run FileSave("rw_recado2", slot=True, confirm=False)
        # Carregar no aviso devolve a mensagem por ler, sem jogo baixado.
        run FileLoad("rw_recado", slot=True, confirm=False)
        pause until screen "recado_aviso"
        assert eval conversa_nao_lidas("npc_roommate") == 3 and "louca" not in jogos_tem
        run FileLoad("rw_recado2", slot=True, confirm=False)
        pause until screen "chat_with_backend"
        assert eval len(conversa_mensagens("npc_roommate")) == 5 and "louca" in jogos_tem
        keysym "K_ESCAPE"
        advance until "Fim do recado."

    testcase deixar_para_depois:
        parameter como = ["botao", "tecla", "voltar"]
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 6)
        $ jogos_tem.update(["louca", "frescobol", "pombo"])
        run Call("rw_msg_recado")
        advance until screen "recado_aviso"
        if eval como == "botao":
            click id "recado_depois"
        elif eval como == "tecla":
            keysym "K_RETURN"
        else:
            run Rollback()
            pause until "Antes do recado."
            assert eval not conversa_mensagens("st_mobile")
            advance until screen "recado_aviso"
            keysym "K_RETURN"
        pause until not screen "recado_aviso"
        assert "Fim do recado."
        assert eval conversa_nao_lidas("st_mobile") == 2 == len(conversa_mensagens("st_mobile"))
        assert eval any(a["app"] == "papo" and "apagar uma foto" not in a["texto"] for a in cel_avisos())
        # Aberta depois, a resposta continua lá.
        run Call("chat_no_aparelho", "st_mobile")
        pause until screen "chat_with_backend"
        click id "chat_escolha_cancelou"
        pause until eval len(conversa_mensagens("st_mobile")) == 4
        assert eval conversa_nao_lidas("st_mobile") == 0 and chat_roteiro_assuntos("st_mobile") and not chat_roteiro_opcoes("st_mobile")

    testcase cena_guardada:
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 4)
        run Call("rw_msg_cena", "momento_a_formula")
        advance until screen "choice"
        assert eval [m["id"] for m in conversa_mensagens("npc_roommate")] == ["chega:rafa_formula", "rafa_formula:2"]
        run FileSave("rw_cena", slot=True, confirm=False)
        click "Blz! Como vc descobriu?"
        advance until "Fim da cena."
        assert eval [m["autor"] for m in conversa_mensagens("npc_roommate")] == ["npc_roommate", "npc_roommate", "user", "npc_roommate"]
        assert eval conversa_nao_lidas("npc_roommate") == 0 and not rw_msg.sem_prefixo()
        run FileLoad("rw_cena", slot=True, confirm=False)
        pause until screen "choice"
        assert eval len(conversa_mensagens("npc_roommate")) == 2
        click "Valeu por devolver"
        advance until "Fim da cena."
        assert eval len(conversa_mensagens("npc_roommate")) == 4 and "linha por linha" in conversa_mensagens("npc_roommate")[-1]["texto"]

    testcase prologo_para_depois:
        run Start()
        pause until screen "say"
        run Call("rw_msg_cena", "joice_apresentacao")
        advance until screen "choice"
        click "Responder depois"
        advance until "Fim da cena."
        assert eval conversa_nao_lidas("joice") == 3 and conversa_mensagens("joice")[0]["semana"] == 1
        # Dá para responder depois, e o caderno ficou na conversa.
        assert eval renpy.loadable(conversa_mensagens("joice")[-1]["foto"])
        run Call("chat_no_aparelho", "joice")
        pause until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("joice_para_depois")
        click id "chat_escolha_conto"
        pause until eval len(conversa_mensagens("joice")) == 5
        assert eval not [o for o in chat_roteiro_opcoes("joice") if o["assunto_id"].startswith("recado_")]

    # Ouvir não responde por quem joga.
    testcase prologo_ouvir:
        parameter resposta = [("Mandar um coração", ["💛"]), ("Dizer que depois conta", ["Bora! Depois te conto como foi"]), ("Guardar e responder", [])]
        run Start()
        pause until screen "say"
        run Call("rw_msg_cena", "joice_apresentacao")
        advance until screen "choice"
        click "Ouvir a mensagem"
        advance until screen "choice"
        assert eval not [m for m in conversa_mensagens("joice") if m["autor"] == "user"]
        click expression resposta[0]
        advance until "Fim da cena."
        assert eval [m["texto"] for m in conversa_mensagens("joice") if m["autor"] == "user"] == resposta[1]
        assert eval bool([o for o in chat_roteiro_opcoes("joice") if o["assunto_id"] == "recado_joice_candidaturas"]) == (not resposta[1])

    # A semana 4 cheia passa a fórmula de Rafa para o domingo seguinte.
    testcase quarta_conversa_muda_de_semana:
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 4)
        python hide:
            for cid in ("joice", "st_ceo", "st_estudante"):
                conversa_entregar(cid, "chega:x", cid, "Oi")
        run Call("rw_msg_cena", "momentos_da_semana", 4)
        advance until "Fim da cena."
        assert eval momento_falta("formula")
        $ agenda_entrar_semana(5)
        $ momentos_vistos = ["aviso"]
        $ ligacoes["rafa_s5"] = "perdida"
        run Call("rw_msg_cena", "momentos_da_semana", 5)
        advance until screen "choice"
        assert eval not momento_falta("formula") and conversa_mensagens("npc_roommate")[0]["semana"] == 5

    # O papel novo do mural: na semana 5, os guarda-chuvas.
    testcase papel_no_mural:
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 5)
        $ momentos_vistos = ["formula"]
        run Call("rw_msg_cena", "momento_o_aviso")
        advance until screen "momento_aviso_papel"
        click id "aviso_tirinha"
        advance until eval renpy.showing("campus_mural")
        pause 1.0
        screenshot rw_insp.cap("mural_guarda_chuva")
        advance until eval "guarda-chuvas" in _last_say_what
        advance until "Fim da cena."
        assert eval not renpy.showing("campus_mural")

    # A troca de horário só chega ao mural na primeira visita depois de publicada pelo caminho do jogo.
    testcase copa_no_mural:
        parameter semana = [6, 7]
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 4)
            store.im_semana_atual = 4
            favor_iniciar("copa_aterro")
            copa_alterar("politica", "ordem_completos")
            copa_alterar("botao", "Enviar pedido")
            copa_ajudar_testes()
            copa_horario(870, "Tomás")
            assert copa_publicar(1, "organização")
            store.im_semana_atual = 6
            copa_preparar_revisao()
            copa_alterar("formato", "comparacao_curta")
        run Call("rw_msg_cena", "momento_mural_copa")
        advance until "Fim da cena."
        assert eval momento_falta("mural_copa")
        python hide:
            copa_confirmar_recebimento("D", "Renato")
            assert copa_publicar(2, "organização")
            store.im_local = "campus_sala"
        $ im_semana_atual = semana
        run Call("rw_msg_cena", "momento_mural_copa")
        advance until eval renpy.showing("campus_mural")
        pause 1.0
        screenshot rw_insp.cap("mural_copa_s%d" % semana)
        assert eval "Copa do Aterro" in _last_say_what
        advance until "Fim da cena."
        assert eval not renpy.showing("campus_mural") and not momento_falta("mural_copa")
        run Call("rw_msg_cena", "momento_mural_copa")
        advance until "Fim da cena."
        assert eval not renpy.showing("campus_mural")

    # Uma partida inteira: até três por semana, a semana 8 com a sua, nada repetido nem com marca de cena.
    testcase percurso:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter jeito = ["cheio", "vazio", "namoro"]
        if eval jeito == "namoro":
            $ autopiloto.ligar(rota, "primeira", forcar=["Quero namorar você.", "Tento resolver por conta própria"], mapa="favores", favores=["jardim_joice:" + e for e in FAVORES_JARDIM] + autopiloto.alvos_de(FAVORES_COM_JOICE), joice=True)
            $ autopiloto.ap.celular_joice = 1
        elif eval jeito == "cheio":
            # Perguntar do total na ligação de Davi faz com que ele escreva na semana 7, a mais cheia da Startup.
            $ autopiloto.ligar(rota, "primeira", forcar=["Tento resolver por conta própria", "E o total, mudou?"], joice=True)
        else:
            $ autopiloto.ligar(rota, "ultima", forcar=["Responder depois", "Deixar"], mapa="pular")
        run Start()
        pause until eval autopiloto.terminou() timeout 1800
        $ rw_msg.anotar(rota + "_" + jeito)
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval all(len(v) <= 3 for v in rw_msg.por_semana().values())
        # Só Joice começa duas na mesma semana: na abertura, na 7 para quem está com ela, e com o convite do frescobol.
        assert eval all(len({c for c, i in v if i != "chega:jogos_joice"}) == len([i for _c, i in v if i != "chega:jogos_joice"]) for s, v in rw_msg.por_semana().items() if s != 1 and jeito != "namoro")
        assert eval rw_msg.fora_da_conta() == []
        assert eval jeito != "namoro" or namorando()
        # Quem namora recebe o bom-dia e o apoio nas três rotas, cada um na sua semana.
        assert eval jeito != "namoro" or ("joice", "chega:namoro_bom_dia") in rw_msg.por_semana()[6] and ("joice", "chega:namoro_apoio") in rw_msg.por_semana()[7]
        if eval rota == "corporativo" and jeito != "vazio":
            assert eval papo_entregue("grupo_corporativo", "co_s6_revisao") and papo_entregue("co_qualidade", "co_s6_senha:eu")
        if eval rota == "saude" and jeito != "namoro":
            assert eval ("developer_test", "chega:sa_s7_cesar") in rw_msg.por_semana()[7]
        if eval rota == "corporativo":
            assert eval ("co_solicitante", "chega:co_s8_edson") in rw_msg.por_semana()[8] and "wiki" in rw_apps("celular", rota, 8)
        assert eval ("vo", "chega:vo_s2") in rw_msg.por_semana()[2] and ("vo", "chega:vo_s8") in rw_msg.por_semana()[8]
        if eval rota == "startup":
            # O que não coube no celular aconteceu ao vivo, e uma vez só.
            assert eval papo_entregue("st_techlead", "chega:st_s2_horario") != st_horario_ao_vivo
            assert eval papo_entregue("st_ceo", "chega:st_s7_loja") != st_loja_ao_vivo
            assert eval jeito != "cheio" or (st_horario_ao_vivo and ("st_mobile", "chega:st_s7_davi") in rw_msg.por_semana()[7])
            assert eval ("st_qualidade", "chega:st_s8_lorena") in rw_msg.por_semana()[8]
            assert eval conversa_mensagens("st_estudante") and papo_entregue("st_estudante", "st_s7_conta:2") and papo_entregue("grupo_startup", "st_s3_checklist:foto")
        assert eval any(m["foto"] and renpy.loadable(m["foto"]) for m in rw_conversas["grupo_" + rota])
        assert eval not rw_msg.repetidas() and not rw_msg.sem_prefixo()
