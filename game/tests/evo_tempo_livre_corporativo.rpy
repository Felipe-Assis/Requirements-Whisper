# As cenas opcionais do Corporativo com gente param numa escolha, e as duas primeiras respostas seguem até o fim.
init python:
    import re
    RW_TL_CENAS = sorted(l for l in renpy.get_all_labels()
                         if re.match(r"im_corporativo_(s\d_(conversar|ajudar|observar)_|mentoria_\d$)", l))
    renpy._rw_tl_reacoes = {}

    def rw_tl_poi(label):
        fim = label.rsplit("_", 1)[-1]
        return "central" if fim in ("central", "supervisora") else "arquivo" if fim == "legado" else "cafe" if fim == "solicitante" else "baia"

    def rw_tl_caixa():
        return "|".join(renpy.get_widget("say", w).text[0] for w in ("who", "what") if renpy.get_widget("say", w))

label rw_tl_cena(alvo):
    "Antes da conversa."
    $ im_mostrar_local({"poi": rw_tl_poi(alvo)})
    call expression alvo
    $ rw_tl_fim = True
    "Depois da conversa."
    return

testsuite evo_tempo_livre_corporativo:
    enabled False
    before testcase:
        python hide:
            renpy._rw_tl_prefs = (_preferences.text_cps, _preferences.transitions)
            _preferences.text_cps, _preferences.transitions = 0, 0
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.hide_screen("quarto_ambiente")

    after testcase:
        $ rw_gf.piloto_desligar()
        python hide:
            _preferences.text_cps, _preferences.transitions = renpy._rw_tl_prefs
            del renpy._rw_tl_prefs

    testcase quantas_cenas:
        assert eval len(RW_TL_CENAS) == 61

    testcase responde:
        parameter cena = list(range(61))
        parameter resposta = [0, 1]
        $ rw_tl_alvo = RW_TL_CENAS[cena]
        $ chosen_job = "corporativo"
        $ im_semana_atual = int(rw_tl_alvo[16]) if rw_tl_alvo[16].isdigit() else 5
        $ im_local = rw_tl_poi(rw_tl_alvo)
        $ set_time(15, 0)
        $ rw_tl_fim = False
        run Call("rw_tl_cena", rw_tl_alvo)
        advance until screen "choice"
        assert eval not rw_tl_fim and len(renpy.get_screen("choice").scope["items"]) >= 2
        if eval resposta == 0:
            screenshot rw_insp.cap("tl_" + rw_tl_alvo[15:])
            click id "choice_opcao_0"
        else:
            click id "choice_opcao_1"
        pause until screen "say" and not screen "choice"
        # Alguém responde, e cada opção tem a sua resposta.
        $ renpy._rw_tl_reacoes[(rw_tl_alvo, resposta)] = rw_tl_caixa()
        assert eval resposta == 0 or renpy._rw_tl_reacoes[(rw_tl_alvo, 1)] != renpy._rw_tl_reacoes.get((rw_tl_alvo, 0))
        # O resto da cena vai sozinho, pela primeira opção. A central da semana 1 ainda abre a inspeção do posto.
        $ rw_gf.piloto_ligar(0)
        if eval rw_tl_alvo.endswith("s1_observar_central"):
            pause until screen "interior_observar"
            click id "interior_seguir"
        pause until eval rw_tl_fim timeout 40
        assert eval rw_tl_fim
