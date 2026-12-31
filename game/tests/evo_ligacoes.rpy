# Ligações (H12), a Vó (H04), a outra vaga na cozinha (C08) e o print riscado (H09).
label rw_lig_cena(alvo):
    scene bg quarto_noite
    "Antes da cena."
    $ renpy.call(alvo)
    label .fim:
    "Depois da cena."
    return

label rw_lig_celular:
    scene bg quarto_noite
    "Celular no bolso."
    call celular_abrir from rw_lig_celular_abrir
    "Celular guardado."
    return

label rw_lig_volta:
    scene bg cozinha_noite
    "No meio de outra cena."
    call ligacao_de_volta("vo_s3") from rw_lig_volta_ligar
    "Voltou."
    return

init python:
    def rw_lig_preparar(rota="startup", semana=3):
        rw_celular_preparar(rota, semana)
        rw_cel_pessoas(rota)
        store.ligacoes, store.rw_ligacoes, store.rw_conversas = {}, [], {}
        store.momentos_vistos = []
        store.vo_ligacao, store.vo_recado = None, 3
        store.epi_vaga_explorada, store.rafa_almoco_apagado, store.print_equipe = None, False, None

    def rw_lig_amizades():
        return {n: getattr(store, n) for n in dir(store) if n.startswith("amizade_") and isinstance(getattr(store, n), (int, float))}

    def rw_lig_linha(lid):
        return next((l for l in store.rw_ligacoes if l.get("lid") == lid), None)

    class RwLigMenu(object):
        """Classe, e não função local: o jogo salvo no meio do teste precisa guardar o menu."""
        def __init__(self, quais):
            self.quais = quais

        def __call__(self, itens, *args, **kwargs):
            validos = [(r, v) for r, v in itens if v is not None]
            escolha = validos[-1 if self.quais == "ultima" else 0][1]
            if not isinstance(self.quais, str):
                escolha = next((v for t in self.quais for r, v in validos if t in r), escolha)
            return getattr(escolha, "value", escolha)

    def rw_lig_menus(quais):
        """Responde os menus sozinho: a primeira opção, a última ou as da lista, por parte do texto."""
        store.menu = renpy._rw_lig_menu if quais is None else RwLigMenu(quais)

    # O que cada percurso tem de ouvir depois, na cena da rota, por ter atendido ou não.
    RW_LIG_VOLTAS = {
        "startup": ("vo_s3 rafa_s5 lorena_s4 davi_s6 vinicius_s7",
            ("Primeiro, obrigada. Segundo, você ouviu", "pô, eu vi isso no sábado", "uma senhora filma tudo"), ("Oxe, liguei e ninguém atendeu",)),
        "saude": ("vo_s3 rafa_s5 heitor_s4 cesar_s6", ("Dono localizado na quinta ligação",), ("não atendeu",)),
        "corporativo": ("vo_s3 rafa_s5 jorge_s4 edson_s7 ingrid_s8", ("Você atendeu ontem",), ("Liguei para você ontem e ninguém atendeu",)),
    }

    def rw_lig_anotar_fala(event, interact=True, **kwargs):
        if event == "end" and renpy._rw_lig_ditas is not None:
            renpy._rw_lig_ditas.append(renpy.substitute(store._last_say_what or "", translate=False))

    config.all_character_callbacks.append(rw_lig_anotar_fala)

    def rw_lig_conferir(rota, atende):
        """O que faltou ou sobrou neste percurso; lista vazia quando está certo."""
        quais, sim, nao = RW_LIG_VOLTAS[rota]
        tudo, faltas = " | ".join(renpy._rw_lig_ditas), []
        novas = {l for l in store.ligacoes if l != "sonia_s7"}
        if novas != set(quais.split()):
            faltas.append(sorted(novas))
        if len(store.ligacoes) > 5:
            faltas.append("mais de cinco")
        faltas += ["faltou " + t for t in (sim if atende else nao) if t not in tudo]
        faltas += ["sobrou " + t for t in (nao if atende else sim) if t in tudo]
        renpy.log("rw_lig_conferir %s %s: %r %r" % (rota, atende, store.ligacoes, faltas))
        return faltas

init 999 python:
    renpy._rw_lig_menu = store.menu
    renpy._rw_lig_ditas = None

testsuite evo_ligacoes:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 30
            _preferences.text_cps = 0
            persistent.texto_maior = False
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ rw_lig_antes = rw_lig_amizades()

    after testcase:
        $ persistent.texto_maior = False
        $ rw_lig_menus(None)

    # Quem não atende: outra versão, chamada perdida em Recentes, nenhuma amizade mexida.
    testcase agora_nao_em_todas:
        parameter dado = [("rafa_s5", "startup", 5), ("davi_s6", "startup", 6), ("vinicius_s7", "startup", 7), ("lorena_s4", "startup", 4),
                          ("cesar_s6", "saude", 6), ("heitor_s4", "saude", 4), ("vo_s3", "saude", 3),
                          ("jorge_s4", "corporativo", 4), ("edson_s7", "corporativo", 7), ("ingrid_s8", "corporativo", 8)]
        $ rw_lig_preparar(dado[1], dado[2])
        $ rw_lig_antes = rw_lig_amizades()
        run Call("rw_lig_cena", "ligacao_" + dado[0])
        advance until screen "ligacao_tocando"
        assert not screen "ligacao_faixa"
        click id "ligacao_nao"
        advance until "Depois da cena."
        assert eval ligacoes[dado[0]] == "perdida"
        assert eval rw_lig_linha(dado[0])["tipo"] == "perdida" and not rw_lig_linha(dado[0]).get("ouvido")
        assert eval rw_lig_amizades() == rw_lig_antes
        # Uma vez por partida.
        run Call("rw_lig_cena", "ligacao_" + dado[0])
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval len([l for l in rw_ligacoes if l.get("lid") == dado[0]]) == 1

    # Atender e ir até o fim: a faixa some e a transcrição fica.
    testcase atender_em_todas:
        parameter dado = [("rafa_s5", "startup", 5), ("davi_s6", "startup", 6), ("vinicius_s7", "startup", 7), ("lorena_s4", "startup", 4),
                          ("cesar_s6", "saude", 6), ("heitor_s4", "saude", 4), ("sonia_s7", "saude", 7),
                          ("vo_s3", "startup", 3), ("vo_s3", "saude", 3), ("vo_s3", "corporativo", 3),
                          ("edson_s7", "corporativo", 7), ("ingrid_s8", "corporativo", 8)]
        parameter opcao = ["primeira", "ultima"]
        $ persistent.texto_maior = opcao == "ultima"
        $ rw_lig_preparar(dado[1], dado[2])
        $ rw_lig_antes = rw_lig_amizades()
        $ rw_lig_menus(opcao)
        run Call("rw_lig_cena", "ligacao_" + dado[0])
        pause until "Antes da cena."
        if eval dado[0] != "sonia_s7":
            advance until screen "ligacao_tocando"
            pause 0.4
            screenshot rw_insp.cap("toca_" + dado[0] + "_" + dado[1], persistent.texto_maior)
            click id "ligacao_atender"
        advance until screen "ligacao_faixa"
        pause 0.5
        # A câmera fica fechada enquanto alguém está na linha.
        assert eval foto_bloqueio() == "ligacao"
        screenshot rw_insp.cap("faixa_" + dado[0] + "_" + dado[1], persistent.texto_maior)
        advance until "Depois da cena."
        assert not screen "ligacao_faixa"
        assert eval ligacao_ouvido is None and foto_bloqueio() != "ligacao"
        assert eval len(rw_lig_linha(dado[0])["ouvido"]) >= 1
        assert eval not any("(" in f[:2] or "[" in f for f in rw_lig_linha(dado[0])["ouvido"])
        assert eval rw_lig_amizades() == rw_lig_antes

    # Jorge não sabe que ligou: Recentes diz só que foi sem querer.
    testcase jorge_sem_transcricao:
        parameter dado = [(["Desligar"], "desligou"), (["Continuar"], "ouviu"), (["?"], "chamou")]
        $ rw_lig_preparar("corporativo", 4)
        $ rw_lig_menus(dado[0])
        run Call("rw_lig_cena", "ligacao_jorge_s4")
        advance until screen "ligacao_tocando"
        click id "ligacao_atender"
        advance until "Depois da cena."
        assert eval ligacoes["jorge_s4"] == dado[1]
        assert eval not rw_lig_linha("jorge_s4").get("ouvido")
        assert eval "sem querer" in ligacao_resumo("jorge_s4")

    # Salvar com o telefone tocando e no meio da fala; carregar e voltar uma fala.
    testcase salvar_carregar_e_voltar:
        $ rw_lig_preparar("startup", 5)
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "ligacao_rafa_s5")
        advance until screen "ligacao_tocando"
        run FileSave("rw_lig_a", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_a", confirm=False)
        pause until screen "ligacao_tocando"
        click id "ligacao_atender"
        pause until "Sou eu, do quarto"
        assert screen "ligacao_faixa"
        advance until "Nenhum!"
        assert eval len(ligacao_ouvido) == 1
        run FileSave("rw_lig_b", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_b", confirm=False)
        pause until "Nenhum!"
        assert screen "ligacao_faixa"
        assert eval len(ligacao_ouvido) == 1 and ligacoes["rafa_s5"] == "atendida"
        run Rollback()
        pause until screen "say"
        assert eval len(ligacao_ouvido) == 0
        advance until "Depois da cena."
        assert eval len(rw_lig_linha("rafa_s5")["ouvido"]) == 3
        assert not screen "ligacao_faixa"

    testcase teclado_no_aparelho:
        $ rw_lig_preparar("startup", 5)
        run Call("rw_lig_cena", "ligacao_rafa_s5")
        advance until screen "ligacao_tocando"
        # Nada vem escolhido: Enter sem querer não atende.
        assert eval renpy.display.focus.get_focused() is None or "atender" not in str(renpy.display.focus.get_focused().id)
        run Function(renpy.set_focus, "ligacao_tocando", "ligacao_atender")
        pause 0.3
        keysym "K_RETURN"
        pause until screen "ligacao_faixa"

    # Movimento desligado: a foto não treme e a onda fica parada.
    testcase sem_movimento:
        $ rw_lig_mov, hud_movimento = hud_movimento, (lambda: False)
        $ rw_lig_preparar("startup", 5)
        run Call("rw_lig_cena", "ligacao_rafa_s5")
        advance until screen "ligacao_tocando"
        click id "ligacao_atender"
        pause until screen "ligacao_faixa"
        pause 0.3
        assert screen "ligacao_faixa"
        $ hud_movimento = rw_lig_mov

    # Recentes: hora, resumo e transcrição; e "Ligar de volta" só para a Vó, até a semana 4.
    testcase recentes_e_ligar_de_volta:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar("startup", 3)
        run Call("rw_lig_cena", "ligacao_vo_s3")
        advance until screen "ligacao_tocando"
        click id "ligacao_nao"
        advance until "Depois da cena."
        assert eval vo_ligacao == "perdida" and vo_recado == 3 and vo_pode_ligar()
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_contatos"
        pause until screen "app_contatos"
        # A Vó não entra na grade de contatos nem nos laços.
        assert not id "contato_vo"
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        screenshot rw_insp.cap("recentes_vo", maior)
        $ rw_lig_menus("primeira")
        click id "ligacao_ligar"
        advance until screen "ligacao_faixa"
        pause until "Que bom. Deixa eu te perguntar"
        screenshot rw_insp.cap("vo_de_volta", maior)
        # Desligou: volta para os Contatos, de onde a ligação saiu.
        advance until screen "app_contatos"
        assert eval vo_ligacao == "feita" and vo_recado == 0 and not vo_pode_ligar()
        assert eval rw_lig_linha("vo_s3")["tipo"] == "feita" and len(rw_ligacoes) == 1
        click id "contatos_aba_recentes"
        pause 0.2
        click id "ligacao_vo_s3"
        pause 0.3
        assert not id "ligacao_ligar"
        assert id "ligacao_resumo"
        screenshot rw_insp.cap("recentes_vo_ouvida", maior)

    # "Vó, tenho que ir": dá para retomar de onde parou, e sair de novo guarda o meio.
    testcase vo_no_meio:
        parameter rota = ["startup", "saude", "corporativo"]
        $ rw_lig_preparar(rota, 3)
        $ rw_lig_menus(["tenho que ir"])
        run Call("rw_lig_cena", "ligacao_vo_s3")
        advance until screen "ligacao_tocando"
        click id "ligacao_atender"
        advance until "Depois da cena."
        assert eval vo_ligacao == "meio" and vo_recado == 2 and vo_pode_ligar()
        $ rw_lig_menus("primeira")
        run Call("rw_lig_volta")
        advance until "Onde é que a gente tava"
        advance until "Voltou."
        assert eval vo_ligacao == "feita" and vo_recado == 0
        assert eval any("tenho que ir" not in f for f in rw_lig_linha("vo_s3")["ouvido"])
        # Na semana 5 ela já resolveu.
        $ vo_ligacao = "meio"
        $ agenda_semana_atual = 5
        assert eval not vo_pode_ligar()

    # O Papo da Vó: a mensagem da gaveta, o mamoeiro e o recado da semana 8. Só o visto quando ela não escreve de volta.
    testcase vo_no_papo:
        parameter dado = [("startup", 0), ("startup", 1), ("saude", 1), ("corporativo", 3)]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar(dado[0], 2)
        $ contato_vo = True
        $ rw_lig_antes = rw_lig_amizades()
        run Call("rw_lig_cena", "vo_audio_s2")
        advance until "Depois da cena."
        assert eval [o["texto"] for o in vo_respostas()] == ["E os mamões?", "Que bom, vó!"]
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id "papo_vo"
        pause until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("papo_vo_s2_" + dado[0] + str(dado[1]), maior)
        $ chat_roteiro_escolher("vo", "recado_vo_s2", "vo_1")
        pause 0.3
        assert eval chat_roteiro_pendente("vo") is None and conversa_mensagens("vo")[-1]["autor"] == "user"
        assert eval vo_respostas() == []
        $ vo_recado = dado[1]
        $ agenda_semana_atual = 8
        run Call("rw_lig_cena", "vo_recado_s8")
        advance until screen "recado_aviso"
        pause 0.3
        screenshot rw_insp.cap("recado_vo_s8_" + dado[0] + str(dado[1]), maior)
        click id "recado_depois"
        advance until "Depois da cena."
        assert eval len(vo_respostas()) == 3
        $ chat_roteiro_escolher("vo", "recado_vo_%s_%d" % dado, "vo_coracao")
        assert eval conversa_mensagens("vo")[-1]["texto"] == "❤️" and vo_respostas() == []
        assert eval rw_lig_amizades() == rw_lig_antes

    # A cozinha: Rafa mostra o app, a pessoa mexe, a linha vai para Notas e o recado vem no domingo.
    testcase cozinha_granago:
        parameter rota = ["saude", "corporativo"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar(rota, 7)
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        advance until screen "rafa_granago"
        pause 0.4
        screenshot rw_insp.cap("rafa_app_" + rota, maior)
        assert eval epi_vaga_explorada == "startup"
        click id "app_excluir_RF-1"
        pause 0.3
        screenshot rw_insp.cap("rafa_pergunta_" + rota, maior)
        click id "app_cancelar"
        pause 0.2
        assert eval rafa_almocos() == 2
        run FileSave("rw_lig_c", confirm=False)
        pause 0.3
        run FileLoad("rw_lig_c", confirm=False)
        pause until screen "rafa_granago"
        click id "app_excluir_RF-1"
        pause 0.2
        click id "app_confirmar"
        pause 0.2
        assert eval rafa_almocos() == 1
        click id "app_desfazer"
        pause 0.2
        assert eval rafa_almocos() == 2
        click id "app_excluir_RF-2"
        pause 0.2
        click id "app_confirmar"
        pause 0.2
        click id "rafa_devolver"
        advance until screen "rafa_linha_notebook"
        pause 0.4
        screenshot rw_insp.cap("rafa_linha_" + rota, maior)
        click id "rafa_linha_guardar"
        advance until "Depois da cena."
        assert eval len(rw_notas) == 1 and rafa_almoco_apagado
        assert eval epi_outra_vaga()["rota"] == "startup" and epi_outra_vaga()["visto"]
        run Call("rw_lig_cena", "recado_rafa_almoco")
        advance until screen "recado_aviso"
        click id "recado_depois"
        advance until "Depois da cena."
        assert eval [o["id"] for o in recado_respostas("npc_roommate")] == ["planilha", "almoca"]

    testcase cozinha_recusa:
        parameter rota = ["startup", "saude", "corporativo"]
        $ rw_lig_preparar(rota, 7)
        $ rw_lig_menus("ultima")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval epi_vaga_explorada is None and not rafa_almoco_apagado
        # O convite do epílogo segue com a vaga de sempre.
        assert eval epi_outra_vaga()["rota"] == EPI_OUTRA_VAGA[rota] and not epi_outra_vaga()["visto"]
        run Call("rw_lig_cena", "recado_rafa_almoco")
        pause until "Antes da cena."
        advance until "Depois da cena."
        assert eval not papo_entregue("npc_roommate", "chega:rafa_almoco")

    testcase cozinha_startup:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar("startup", 7)
        $ rw_lig_menus("primeira")
        run Call("rw_lig_cena", "cozinha_outra_vaga")
        advance until screen "outra_vaga_byebyefumo"
        pause 0.4
        click id "vaga_fechar"
        pause 0.2
        assert id "vaga_andamento"
        click id "vaga_abrir"
        pause 0.2
        screenshot rw_insp.cap("vaga_byebyefumo", maior)
        assert eval epi_vaga_explorada == "saude"
        click id "notebook_voltar"
        advance until screen "outra_vaga_compasso"
        click id "vaga_experimentar"
        pause 0.2
        assert id "vaga_porque"
        screenshot rw_insp.cap("vaga_compasso", maior)
        assert eval epi_vaga_explorada == "corporativo"
        $ rw_lig_menus("ultima")
        click id "notebook_voltar"
        advance until "Depois da cena."
        # Duas vistas, e vale a última: também depois de carregar e na tela do convite.
        run FileSave("rw_lig_v", confirm=False)
        pause 0.3
        $ epi_vaga_explorada = None
        run FileLoad("rw_lig_v", confirm=False)
        pause until "Depois da cena."
        assert eval epi_vaga_explorada == "corporativo" and epi_outra_vaga()["rota"] == "corporativo"
        run Show("epilogo_convite", vaga=epi_outra_vaga())
        pause 0.4
        assert eval renpy.get_widget("epilogo_convite", "epi_convite_visto").text[0] == epi_outra_vaga()["visto"]
        screenshot rw_insp.cap("vaga_no_epilogo", maior)
        run Hide("epilogo_convite")

    # O print: riscar com o mouse, marcar pelos botões, mandar, e reencontrar na semana 6.
    testcase print_riscado:
        parameter dado = [("startup", "repetido", (690, 571)), ("saude", "campos", (690, 451)), ("corporativo", "solucao", (690, 626))]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_lig_preparar(dado[0], 3)
        $ rw_app_uso = {}
        $ print_equipe = None
        $ st_viu_duplicado = True
        $ contato_doutora_2 = True
        $ rw_lig_antes = rw_lig_amizades()
        run Show("print_riscado", rota=dado[0])
        pause until screen "print_riscado"
        pause 0.4
        assert not id "print_mandar"
        # Um risco no meio do pedaço, arrastando.
        drag pos (dado[2][0] - 80, dado[2][1]) to pos (dado[2][0] + 80, dado[2][1] + 20) steps 12
        pause 0.3
        assert eval renpy.get_screen("print_riscado").scope["area"] == dado[1]
        screenshot rw_insp.cap("print_" + dado[0], maior)
        click id "print_apagar"
        pause 0.2
        assert not id "print_mandar"
        # O mesmo pelo teclado.
        run Function(renpy.set_focus, "print_riscado", "print_area_" + dado[1])
        pause 0.2
        keysym "K_RETURN"
        pause 0.2
        click id "print_mandar"
        pause 0.3
        assert id "print_resposta"
        screenshot rw_insp.cap("print_enviado_" + dado[0], maior)
        click id "print_fechar"
        assert not screen "print_riscado"
        assert eval [m["autor"] == "user" for m in conversa_mensagens("grupo_" + dado[0])] == [True, False]
        $ agenda_semana_atual = 6
        $ print_voltar()
        $ print_voltar()
        assert eval len(conversa_mensagens("grupo_" + dado[0])) == 3
        run Jump("rw_lig_celular")
        advance until screen "celular_inicio"
        click id "celular_app_papo"
        pause until screen "app_papo"
        click id ("papo_grupo_" + dado[0])
        pause until screen "chat_with_backend"
        pause 0.4
        screenshot rw_insp.cap("print_conversa_" + dado[0], maior)
        assert eval rw_lig_amizades() == rw_lig_antes

    testcase print_so_com_o_defeito:
        $ rw_lig_preparar("startup", 3)
        $ rw_app_uso, print_equipe = {}, None
        $ st_viu_duplicado = False
        assert eval not print_pode(app_vista("startup", "celular", app_st_lados, None, "beta"))
        $ st_viu_duplicado = True
        assert eval print_pode(app_vista("startup", "celular", app_st_lados, None, "beta"))
        $ agenda_semana_atual = 6
        assert eval not print_pode(app_vista("startup", "celular", app_st_lados, None, "beta"))
        $ print_voltar()
        assert eval not papo_entregue("grupo_startup", "print:volta")

# Uma partida inteira por rota: quantas ligações chegam, e o comentário certo na cena seguinte da rota.
testsuite evo_ligacoes_percurso:
    before testcase:
        $ renpy._rw_lig_prefs = (_preferences.text_cps, _preferences.transitions, persistent.im_pular)
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        $ autopiloto.desligar()
        $ renpy._rw_lig_ditas = None
        $ _preferences.text_cps, _preferences.transitions, persistent.im_pular = renpy._rw_lig_prefs

    testcase percurso:
        parameter rota = ["startup", "saude", "corporativo"]
        parameter atende = [True, False]
        $ autopiloto.ligar(rota, "primeira" if atende else "ultima", forcar=["E o total, mudou?"] if atende else [], mapa="pular", joice=atende)
        $ renpy._rw_lig_ditas = []
        run Start()
        pause until eval autopiloto.terminou() timeout 900
        assert eval autopiloto.relatorio()["motivo"] == "ok" and autopiloto.relatorio()["erros"] == []
        assert eval rw_lig_conferir(rota, atende) == []
