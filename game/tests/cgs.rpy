# CGs da onda 1.
#   cgs          : o helper (camada, telas escondidas, preferências, save/load, rollback, skip)
#                  com uma imagem de teste, sem depender da arte das 17 CGs.
#   cgs_ganchos  : os ganchos do roteiro nas três rotas e nos favores da Joice. Um gravador no
#                  lugar de cg_mostrar prova que a linha foi alcançada, mesmo sem a arte.
#   cgs_final    : opt-in; com RW_CGS_FINAL=1 roda as rotas com a arte real.
#   cgs_capturas : opt-in; capturas em X:/dev-tmp/requirements-whisper/cgs-onda1.
# Rodar pelo nome, um SDK por vez:
#   & "<sdk>\lib\py3-windows-x86_64\python.exe" "<sdk>\renpy.py" "<projeto>" test cgs --savedir "<pasta>"

init 10 python:
    import os as rw_cgs_os

    CGS["rw_teste"] = {"momento": "teste", "ocultar": ["quarto_ambiente"], "noite": False,
                       "arquivo": "images/bg/escritorio_interior_festa.png"}
    renpy.image("cg_rw_teste", cg_cobrir(CGS["rw_teste"]["arquivo"]))

    rw_cgs_gravacao = []
    rw_cgs_original = cg_mostrar

    def rw_cgs_gravar(cid):
        # Registra a chamada e deixa o roteiro seguir como se a CG não existisse.
        rw_cgs_gravacao.append(cid)
        return False

    RW_CGS_ESPERADAS = {
        "saude": ["t1", "s1", "s4", "s6"],
        "startup": ["t1", "u1", "u2", "u5"],
        "corporativo": ["t1", "c1", "c2", "c3"],
    }
    RW_CGS_FINAL = rw_cgs_os.environ.get("RW_CGS_FINAL") == "1"

    class RwCgsTrilha(object):
        # Amostra, a cada fala, os atributos de Joice e a CG aberta (fora de save e rollback).
        def __init__(self):
            self.ativa = False
            self.linhas = []

        def ligar(self):
            self.ativa = True
            self.linhas = []

        def desligar(self):
            self.ativa = False

    rw_cgs_trilha = RwCgsTrilha()

    def rw_cgs_gesto():
        # Gesto de Joice na tela agora (lido da árvore de exibição; show expression não guarda atributos).
        achados = []

        def visita(d):
            nome = getattr(d, "name", None)
            if isinstance(nome, tuple):
                nome = " ".join(nome)
            if isinstance(nome, str) and nome.startswith("joice "):
                achados.append(nome[len("joice "):])
        try:
            imagem = renpy.display.core.displayable_by_tag("master", "joice")
            if imagem is not None:
                imagem.visit_all(visita)
        except Exception:
            pass
        return achados[0] if achados else None

    def rw_cgs_amostrar(evento, interact=True, **kwargs):
        if evento == "begin" and rw_cgs_trilha.ativa:
            rw_cgs_trilha.linhas.append((rw_cgs_gesto(), store.cg_ativa))

    config.all_character_callbacks.append(rw_cgs_amostrar)

image rw_cgs_sentinela = Solid("#d94f4f", xysize=(120, 120))

label rw_cgs_cena:
    scene bg quarto_manha
    show rw_cgs_sentinela at left
    show screen quarto_ambiente
    "Antes da CG."
    $ cg_mostrar("rw_teste")
    "Fala 1 da CG."
    "Fala 2 da CG."
    $ cg_retirar()
    "Depois da CG."
    hide screen quarto_ambiente
    return

# Termina num menu: o skip para nele e a cena não sai do teste.
label rw_cgs_cena_skip:
    scene bg quarto_manha
    show rw_cgs_sentinela at left
    show screen quarto_ambiente
    "Antes da CG."
    $ cg_mostrar("rw_teste")
    "Fala 1 da CG."
    "Fala 2 da CG."
    $ cg_retirar()
    "Depois da CG."
    menu:
        "Fim do skip":
            pass
    return

# Destino de um salto que não mostra a tela do quarto.
label rw_cgs_destino:
    scene bg quarto_noite
    "Destino do salto."
    return

label rw_cgs_jardim:
    $ rw_fh_piloto.ligar(0)
    call favor_jardim_joice("conhecer") from _rw_cgs_jardim
    $ rw_fh_piloto.desligar()
    $ rw_cgs_fim = True
    "Fim do jardim."
    return

label rw_cgs_foto:
    $ favor_iniciar("foto_joice")
    $ favor_escolher("foto_joice", "local", rw_cgs_local)
    $ favor_escolher("foto_joice", "duracao", rw_cgs_duracao)
    $ rw_fh_piloto.ligar(0)
    call favor_historia_foto_joice("preparar") from _rw_cgs_foto
    $ rw_fh_piloto.desligar()
    $ rw_cgs_fim = True
    "Fim da foto."
    return

# Como rw_cgs_foto, mas sem o piloto: para no menu logo depois da saída da CG.
label rw_cgs_foto_manual:
    $ favor_iniciar("foto_joice")
    $ favor_escolher("foto_joice", "local", rw_cgs_local)
    $ favor_escolher("foto_joice", "duracao", 45)
    call favor_historia_foto_joice("preparar") from _rw_cgs_foto_manual
    "Fim da foto manual."
    return

label rw_cgs_captura:
    scene bg quarto_manha
    $ cg_mostrar(rw_cgs_captura_id)
    "Uma fala longa o bastante para ocupar a caixa de diálogo em duas ou três linhas, como as falas reais do roteiro, e mostrar se a zona livre inferior da CG continua legível."
    $ cg_retirar()
    "Fim da captura."
    return

default rw_cgs_fim = False
default rw_cgs_local = "orla"
default rw_cgs_duracao = 45
default rw_cgs_captura_id = "t1"

testsuite cgs:
    before testcase:
        python hide:
            renpy._rw_cgs_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen)
            persistent.texto_maior = False
            persistent.vida_movimento = True
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        # O T1 real já pode ter aberto a CG do quarto: limpa antes de montar a cena de teste.
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions, _preferences.skip_unseen = renpy._rw_cgs_prefs
            del renpy._rw_cgs_prefs
            renpy.config.skipping = None
            # Mesmo que um caso falhe no meio, o próximo começa limpo.
            CGS["rw_teste"]["arquivo"] = "images/bg/escritorio_interior_festa.png"
            renpy.unlink_save("cgs-rw_cgs")

    testcase entrada_e_saida_limpa:
        run Jump("rw_cgs_cena")
        pause until "Antes da CG."
        # Compare dentro da mesma cena. O salto para o quarto pode mudar a trilha.
        python hide:
            renpy._rw_cgs_audio = [renpy.music.get_playing(c) for c in ("music", "sound", "voice")]
        advance until "Fala 1 da CG"
        assert eval cg_ativa == "rw_teste"
        assert eval renpy.showing("cg_rw_teste", layer="cg")
        assert eval renpy.showing("rw_cgs_sentinela")
        assert eval not renpy.get_screen("quarto_ambiente")
        assert eval cg_telas_ocultas == ["quarto_ambiente"]
        assert screen "say"
        advance until "Depois da CG"
        assert eval cg_ativa is None
        assert eval not renpy.showing("cg_rw_teste", layer="cg")
        assert eval renpy.showing("rw_cgs_sentinela")
        assert eval renpy.get_screen("quarto_ambiente") is not None
        assert eval cg_telas_ocultas == []
        assert eval cg_vistas.count("rw_teste") == 1
        # A CG não mexe em música, efeitos nem voz.
        assert eval [renpy.music.get_playing(c) for c in ("music", "sound", "voice")] == renpy._rw_cgs_audio

    # Sem pause automático: a CG espera o jogador.
    testcase controle_manual:
        run Jump("rw_cgs_cena")
        advance until "Fala 1 da CG"
        pause 1.5
        assert eval cg_ativa == "rw_teste"
        assert screen "say"

    # Um salto para outro label com a CG aberta (como os testes que dão Start e depois Jump) não a deixa cobrindo a cena.
    testcase salto_de_label_nao_deixa_cg_para_tras:
        run Jump("rw_cgs_cena")
        advance until "Fala 1 da CG"
        assert eval cg_ativa == "rw_teste"
        run Jump("rw_cgs_destino")
        advance until "Destino do salto."
        assert eval cg_ativa is None and not renpy.showing("cg_rw_teste", layer="cg")
        assert eval cg_telas_ocultas == []
        # A guarda não reabre a tela escondida: quem saltou decide a cena seguinte.
        assert eval not renpy.get_screen("quarto_ambiente")

    testcase pedir_duas_vezes_nao_duplica:
        run Jump("rw_cgs_cena")
        advance until "Fala 1 da CG"
        assert eval cg_mostrar("rw_teste") is True
        assert eval cg_telas_ocultas == ["quarto_ambiente"]
        assert eval len(renpy.get_showing_tags("cg")) == len(set(renpy.get_showing_tags("cg")))
        advance until "Depois da CG"
        assert eval cg_vistas.count("rw_teste") == 1

    testcase camada_fica_entre_cena_e_telas:
        assert eval config.layers.index("cg") > config.layers.index("master")
        assert eval config.layers.index("cg") == config.layers.index("frente") + 1
        assert eval config.layers.index("cg") < config.layers.index("screens")
        $ persistent.texto_maior = True
        run Jump("rw_cgs_cena")
        advance until "Fala 1 da CG"
        assert eval renpy.showing("cg_rw_teste", layer="cg")
        assert screen "say"
        advance until "Depois da CG"

    testcase transicoes_respeitam_preferencias:
        python hide:
            _preferences.transitions = 0
            assert cg_transicao() is None
            _preferences.transitions = 2
            persistent.vida_movimento = False
            assert cg_transicao() is None
            persistent.vida_movimento = True
            assert cg_transicao() is not None
        # Com transição ligada o fluxo inteiro também fecha limpo.
        $ _preferences.transitions = 2
        run Jump("rw_cgs_cena")
        advance until "Depois da CG"
        assert eval cg_ativa is None and not renpy.showing("cg_rw_teste", layer="cg")

    testcase arte_ausente_nao_derruba_a_cena:
        python hide:
            CGS["rw_teste"]["arquivo"] = "images/cgs/nao_existe.png"
        run Jump("rw_cgs_cena")
        advance until "Fala 1 da CG"
        assert eval cg_ativa is None
        assert eval renpy.get_screen("quarto_ambiente") is not None
        advance until "Depois da CG"

    testcase save_load_e_rollback_com_cg_aberta:
        run Jump("rw_cgs_cena")
        advance until "Fala 1 da CG"
        run FileSave("rw_cgs", page="cgs", confirm=False)
        pause 0.3
        advance until "Depois da CG"
        assert eval cg_ativa is None
        run FileLoad("rw_cgs", page="cgs", confirm=False)
        pause until eval cg_ativa == "rw_teste" and renpy.showing("cg_rw_teste", layer="cg")
        assert eval not renpy.get_screen("quarto_ambiente")
        assert eval cg_telas_ocultas == ["quarto_ambiente"]
        advance until "Depois da CG"
        assert eval cg_ativa is None and renpy.get_screen("quarto_ambiente") is not None
        # Voltar uma fala traz a CG e esconde a tela de novo.
        run Rollback()
        pause until eval cg_ativa == "rw_teste"
        assert eval renpy.showing("cg_rw_teste", layer="cg")
        assert eval not renpy.get_screen("quarto_ambiente")
        advance until "Depois da CG"
        assert eval cg_ativa is None

    testcase skip_atravessa_sem_duplicar:
        $ _preferences.skip_unseen = True  # restaurado no after testcase
        run Jump("rw_cgs_cena_skip")
        advance until "Fala 1 da CG"
        # A praia da abertura tem outra música: a medida começa dentro da cena.
        pause 0.6
        python hide:
            renpy._rw_cgs_audio = [renpy.music.get_playing(c) for c in ("music", "sound", "voice")]
        run Skip(fast=True)
        pause until screen "choice" timeout 20
        assert eval cg_ativa is None and not renpy.showing("cg_rw_teste", layer="cg")
        assert eval renpy.get_screen("quarto_ambiente") is not None
        assert eval cg_vistas.count("rw_teste") == 1
        assert eval [renpy.music.get_playing(c) for c in ("music", "sound", "voice")] == renpy._rw_cgs_audio

    # Entrega final: sem RW_CGS_FINAL a arte ainda pode estar em produção, mas o que existe tem de abrir.
    testcase arte_real_abre:
        python hide:
            faltando = [c for c in CGS if c != "rw_teste" and not cg_disponivel(c)]
            renpy._rw_cgs_faltando = faltando
            if RW_CGS_FINAL:
                assert not faltando, faltando
        python hide:
            for cid in CGS:
                if cid != "rw_teste" and cg_disponivel(cid):
                    renpy.show("cg_" + cid, layer="cg")
        pause 0.5
        python hide:
            renpy.scene(layer="cg")

testsuite cgs_ganchos:
    before testcase:
        python hide:
            renpy._rw_cgg_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
            del rw_cgs_gravacao[:]
            del cg_guarda_disparos[:]
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        python hide:
            store.cg_mostrar = rw_cgs_original
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_cgg_prefs
            del renpy._rw_cgg_prefs
        $ autopiloto.desligar()
        $ rw_fh_piloto.desligar()

    # Percurso real de cada rota até o epílogo: todos os ganchos da rota são alcançados.
    testcase alcance_nas_rotas:
        parameter rota = ["saude", "startup", "corporativo"]
        $ cg_mostrar = rw_cgs_gravar
        $ autopiloto.ligar(rota, "primeira")
        run Start()
        pause until eval autopiloto.terminou() timeout 600
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval set(RW_CGS_ESPERADAS[rota]) <= set(rw_cgs_gravacao)
        assert eval cg_ativa is None
        # A guarda de label nunca precisou agir: nenhuma janela de gancho atravessa um label.
        assert eval cg_guarda_disparos == []
        # Cada gancho vale uma vez por percurso.
        assert eval all(rw_cgs_gravacao.count(c) == 1 for c in RW_CGS_ESPERADAS[rota])

    # Oito semanas de convivência pelo motor de ações: o brinde da semana 8 em casa e no campus.
    testcase alcance_j5:
        parameter rota = ["saude", "startup", "corporativo"]
        parameter modo = ["primeira", "ultima"]
        $ cg_mostrar = rw_cgs_gravar
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        run Call("rw_joice_oito_semanas", rota, modo)
        pause until eval autopiloto.terminou() timeout 180
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval rw_cgs_gravacao.count("j5_casa" if modo == "primeira" else "j5_campus") >= 1
        assert eval cg_ativa is None

    # Percurso real das etapas de cada favor, o mesmo das cenas dos favores.
    testcase alcance_favores:
        parameter favor = ["foto_joice", "concurso_joice"]
        $ cg_mostrar = rw_cgs_gravar
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ player_name = "Ana"
        $ chosen_job = "saude"
        $ joice_conhecida = True
        $ contato_joice = True
        $ joice_intro_vista = True
        $ joice_entrada_semana = 1
        $ im_bloco_atual = "principal"
        $ rw_fh_fim = False
        $ rw_fh_id = favor
        $ rw_fh_piloto.ligar(0)
        run Jump("rw_fh_percurso")
        pause until eval rw_fh_fim timeout 120
        assert eval cg_ativa is None
        if eval favor == "concurso_joice":
            assert eval rw_cgs_gravacao.count("j3") == 1
        else:
            assert eval rw_cgs_gravacao.count("j2_orla") + rw_cgs_gravacao.count("j2_cafe") >= 1

    # J2 nos dois lugares e na saída curta (a duração não muda a CG).
    testcase alcance_j2_orla_e_cafe:
        parameter local = ["orla", "cafe"]
        parameter duracao = [45, 30]
        $ cg_mostrar = rw_cgs_gravar
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ joice_conhecida = True
        $ contato_joice = True
        $ rw_cgs_fim = False
        $ rw_cgs_local = local
        $ rw_cgs_duracao = duracao
        # O Start real já gravou o T1: a conferência começa do zero.
        $ del rw_cgs_gravacao[:]
        run Jump("rw_cgs_foto")
        pause until eval rw_cgs_fim timeout 60
        $ rw_cgs_esperado = ["j2_cafe" if local == "cafe" else "j2_orla"]
        python hide:
            assert rw_cgs_gravacao == rw_cgs_esperado, (rw_cgs_gravacao, rw_cgs_esperado, favores_aceitos, favor_estado("foto_joice"))
        assert eval cg_ativa is None

    # J2 nas semanas 4 a 7 (roupas da rotina: campus, chuva, casa, passeio): o passeio fica do começo ao fim
    # da etapa, os três gestos aparecem e o positivo nunca fica escondido sob a CG.
    testcase foto_joice_passeio_em_todas_as_semanas:
        parameter semana = [4, 5, 6, 7]
        parameter local = ["orla", "cafe"]
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ joice_conhecida = True
        $ contato_joice = True
        $ im_semana_atual = semana
        $ rw_cgs_fim = False
        $ rw_cgs_local = local
        $ rw_cgs_duracao = 30 if semana == 5 else 45
        $ del cg_guarda_disparos[:]
        $ rw_cgs_trilha.ligar()
        run Jump("rw_cgs_foto")
        pause until eval rw_cgs_fim timeout 60
        $ rw_cgs_trilha.desligar()
        assert eval cg_guarda_disparos == []
        assert eval cg_ativa is None
        assert eval ("j2_cafe" if local == "cafe" else "j2_orla") in cg_vistas
        assert eval momento_falta("vestido_areia") == (local == "cafe" or semana < 5)
        assert eval any("desce para a areia" in h.what for h in _history_list) == (local == "orla" and semana >= 5)
        python hide:
            amostras = [g for g, c in rw_cgs_trilha.linhas if g]
            assert amostras and all(g.startswith(("passeio_", "banco_")) for g in amostras), rw_cgs_trilha.linhas
            gestos = set(amostras)
            # Na orla o passeio termina com Joice sentada no banco, na mesma roupa.
            assert {"passeio_neutral", "banco_neutral" if rw_cgs_local == "orla" else "passeio_positive"} <= gestos, gestos
            # O positivo só aparece com a CG já fora da tela.
            assert not [1 for g, c in rw_cgs_trilha.linhas if g in ("passeio_positive", "banco_neutral") and c], rw_cgs_trilha.linhas
        if eval local == "orla":
            assert eval "passeio_thinking" in set(g for g, c in rw_cgs_trilha.linhas if g)

    testcase alcance_j1_seco_e_chuva:
        parameter semana = [3, 5]
        $ cg_mostrar = rw_cgs_gravar
        run Start()
        pause until screen "say"
        run Hide("quarto_ambiente")
        $ chosen_job = "saude"
        $ joice_conhecida = True
        $ contato_joice = True
        $ im_semana_atual = semana
        $ im_minutos = 240
        $ rw_cgs_fim = False
        # O Start real já gravou o T1: a conferência começa do zero.
        $ del rw_cgs_gravacao[:]
        run Jump("rw_cgs_jardim")
        pause until eval rw_cgs_fim timeout 60
        assert eval rw_cgs_gravacao == ["j1_chuva" if semana == 5 else "j1_seco"]
        assert eval cg_ativa is None

# Opt-in (rodar pelo nome, com RW_CGS_FINAL=1): as rotas com a arte real, mostrando as CGs de verdade.
testsuite cgs_final:
    enabled False

    before testcase:
        python hide:
            renpy._rw_cgf_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            _preferences.text_cps = 0
            _preferences.transitions = 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_cgf_prefs
            del renpy._rw_cgf_prefs
        $ autopiloto.desligar()

    testcase percurso_com_arte:
        parameter rota = ["saude", "startup", "corporativo"]
        assert eval RW_CGS_FINAL
        $ del cg_guarda_disparos[:]
        $ autopiloto.ligar(rota, "primeira")
        run Start()
        pause until eval autopiloto.terminou() timeout 600
        assert eval autopiloto.relatorio()["motivo"] == "ok"
        assert eval autopiloto.relatorio()["erros"] == []
        assert eval autopiloto.relatorio()["imagens_nao_encontradas"] == []
        assert eval set(RW_CGS_ESPERADAS[rota]) <= set(cg_vistas)
        assert eval cg_ativa is None
        assert eval cg_guarda_disparos == []

testsuite cgs_capturas:
    enabled False

    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            renpy._rw_cgc_prefs = (persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions)
            ts._test.timeout = 30
            _preferences.text_cps = 0
            _preferences.transitions = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        run Function(cg_retirar, False)
        run Hide("quarto_ambiente")

    after testcase:
        python hide:
            persistent.texto_maior, persistent.vida_movimento, _preferences.text_cps, _preferences.transitions = renpy._rw_cgc_prefs
            del renpy._rw_cgc_prefs

    testcase uma_por_uma:
        parameter cid = ["t1", "s1", "s4", "s6", "u1", "u2", "u5", "c1", "c2", "c3", "j1_seco", "j1_chuva", "j2_orla", "j2_cafe", "j3", "j5_casa", "j5_campus"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ rw_cgs_captura_id = cid
        run Jump("rw_cgs_captura")
        advance until "Uma fala longa"
        pause 0.3
        screenshot rw_insp.cap(cid, maior)
        advance until "Fim da captura"

    # O gesto positivo de Joice, já com a CG fora da tela, no menu que vem depois de "Pode começar".
    # Semana 5: a roupa da rotina é a de chuva, então o vestido de passeio precisa ser o que aparece.
    testcase j2_positivo_visivel_depois_da_cg:
        parameter local = ["orla", "cafe"]
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "saude"
        $ joice_conhecida = True
        $ contato_joice = True
        $ im_semana_atual = 5
        $ rw_cgs_local = local
        run Jump("rw_cgs_foto_manual")
        advance until screen "choice"
        pause 0.3
        assert eval cg_ativa is None and not renpy.showing("cg_j2_" + local, layer="cg")
        assert eval rw_cgs_gesto() == "passeio_positive"
        screenshot rw_insp.cap("j2_positivo_" + local, maior)
