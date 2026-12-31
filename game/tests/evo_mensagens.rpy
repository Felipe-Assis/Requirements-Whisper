# Mensagens que chegam sozinhas: a fila, o aviso em casa, o que as cenas guardam no Papo e a conta da semana.
init python in rw_msg:
    import os
    import json
    import store

    EQUIPE = dict(startup=("st_mentora", "st_techlead", "st_mobile", "st_qualidade", "st_ceo", "st_estudante"))

    def preparar(rota, semana):
        """Todo mundo com contato e livre, na semana pedida."""
        store.chosen_job = rota
        store.agenda_entrar_semana(semana)
        for cid in EQUIPE[rota] + ("npc_roommate", "joice"):
            setattr(store, "contato_" + cid, True)
            setattr(store, "disponivel_" + cid, True)
            store.contacts.add(cid)

    def por_semana():
        """{semana: [quem começou conversa]}, só as pessoais."""
        saida = {}
        for cid, mensagens in store.rw_conversas.items():
            if cid not in store.CEL_GRUPOS:
                for m in mensagens:
                    if m["id"].startswith(("chega:", "fim_semana_")):
                        saida.setdefault(m["semana"], []).append((cid, m["id"]))
        return saida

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
            # Quem está na sala não escreve, e conversa pela metade não é atropelada.
            store.disponivel_npc_roommate = False
            assert recado_proximo() is None
            store.disponivel_npc_roommate = True
            store.chat_roteiro_progresso["npc_roommate"] = {"concluidos": set(), "atual": None, "pendente": {"assunto": "x"}}
            assert recado_proximo() is None
            del store.chat_roteiro_progresso["npc_roommate"]
            # Sem o contato de Rafa, o convite espera.
            store.contato_npc_roommate = False
            store.contacts.discard("npc_roommate")
            assert recado_proximo() is None
            store.contato_npc_roommate = True
            store.contacts.add("npc_roommate")
            assert recados_entregar() == "npc_roommate"
            assert [m["id"] for m in conversa_mensagens("npc_roommate")] == ["chega:louca", "louca:2", "louca:3"]
            assert conversa_nao_lidas("npc_roommate") == 3
            assert "joguinhos" in rw_apps("celular", "startup", 3)
            assert not [a for a in chat_roteiro_assuntos("npc_roommate", limite=None) if a["id"].startswith("recado_")]
            assert recados_entregar() is None
            # Um convite de jogo por semana, e com três conversas ninguém mais começa outra.
            agenda_entrar_semana(4)
            for n, cid in enumerate(("joice", "st_mentora", "st_techlead")):
                assert recados_cabe() == (n < 3)
                conversa_entregar(cid, "chega:teste%d" % n, cid, "Oi")
            assert not recados_cabe() and recado_proximo() is None
            agenda_entrar_semana(5)
            assert recados_entregar() == "st_ceo" and recados_entregar() is None
            agenda_entrar_semana(6)
            assert recados_entregar() == "st_estudante"
            # O que ficou para trás não some.
            assert recados_entregar() == "st_mobile" and recados_entregar() is None
            agenda_entrar_semana(8)
            assert recados_entregar() == "st_qualidade"
            assert not rw_msg.repetidas()

    testcase bom_dia_tem_lugar:
        run Start()
        pause until screen "say"
        python hide:
            rw_msg.preparar("startup", 6)
            store.jogos_tem.update(["louca", "frescobol", "pombo"])
            for cid in ("npc_roommate", "st_qualidade"):
                conversa_entregar(cid, "chega:x", cid, "Oi")
            assert recado_proximo()["id"] == "st_s6_davi"
            store.namoro_estado = "namoro"
            assert namorando() and recado_proximo() is None
            store.namoro_reacoes_vistas = ["bom_dia"]
            assert recado_proximo()["id"] == "st_s6_davi"
            store.namoro_reacoes_vistas = []
            agenda_entrar_semana(8)
            assert recado_proximo()["id"] == "st_s6_davi"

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
        assert eval conversa_nao_lidas("st_mobile") == 0 and chat_roteiro_assuntos("st_mobile")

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
        assert eval conversa_nao_lidas("joice") == 2 and conversa_mensagens("joice")[0]["semana"] == 1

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
        run Call("rw_msg_cena", "momentos_da_semana", 5)
        advance until screen "choice"
        assert eval not momento_falta("formula") and conversa_mensagens("npc_roommate")[0]["semana"] == 5

    # O papel novo do mural: a notícia da copa só aparece para quem já viu a troca de horário publicada.
    testcase papel_no_mural:
        parameter copa = [False, True]
        run Start()
        pause until screen "say"
        $ rw_msg.preparar("startup", 5)
        $ momentos_vistos = ["formula"]
        if eval copa:
            $ copa_gravar(dict(copa_estado(), publica=2))
        run Call("rw_msg_cena", "momento_o_aviso")
        advance until screen "momento_aviso_papel"
        click id "aviso_tirinha"
        advance until eval renpy.showing("campus_mural")
        pause 1.0
        screenshot rw_insp.cap("mural_copa" if copa else "mural_guarda_chuva")
        advance until eval "prenderam outro papel" in _last_say_what
        assert eval ("Copa do Aterro" in _last_say_what) == copa
        advance until "Fim da cena."
        assert eval not renpy.showing("campus_mural")

    # Uma partida inteira: até três por semana, a semana 8 com a sua, nada repetido nem com marca de cena.
    testcase percurso:
        parameter rota = ["startup"]
        parameter jeito = ["cheio", "vazio"]
        if eval jeito == "cheio":
            $ autopiloto.ligar(rota, "primeira", forcar=["Tento resolver por conta própria"], joice=True)
        else:
            $ autopiloto.ligar(rota, "ultima", forcar=["Responder depois", "Deixar"], mapa="pular")
        run Start()
        pause until eval autopiloto.terminou() timeout 600
        $ rw_msg.anotar(rota + "_" + jeito)
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval all(len(v) <= 3 for v in rw_msg.por_semana().values())
        assert eval all(len({c for c, _i in v}) == len(v) for s, v in rw_msg.por_semana().items() if s != 1)
        assert eval rw_msg.por_semana().get(8)
        assert eval conversa_ler("grupo_startup") and any(m["foto"] and renpy.loadable(m["foto"]) for m in rw_conversas["grupo_startup"])
        assert eval not rw_msg.repetidas() and not rw_msg.sem_prefixo()
