# Nomes e lugares em cor (logic/destaque_nomes.rpy).
init 4 python in rw_destaque:
    from store import (destaque_trechos, destaque_cor, destaque_contraste, destaque_tokens, COR_LUGAR,
        DESTAQUE_PESSOAS, DESTAQUE_CONTRASTE)

    # texto -> trechos que recebem cor, na ordem.
    CASOS = [
        ("A Lorena fez XYZ.", ["Lorena"]),
        ("Hoje de manhã estive no Centro Clínico.", ["Centro Clínico"]),
        ("A Dra. Michelle e a Nathalia ligaram.", ["Dra. Michelle", "Nathalia"]),
        ("Dona Nair e Helena Duarte viram o Danilo.", ["Dona Nair", "Helena Duarte", "Danilo"]),
        ("Vocês vão ao Cineclube do Centro.", ["Cineclube do Centro"]),
        ("Lá fora, o Centro passa apressado.", ["Centro"]),
        ("O bandejão abre às 11h30. A fila do bandejão é longa.", ["bandejão", "bandejão"]),
        ("Você atravessa a praça até o Instituto.", ["praça", "Instituto"]),
        ("Quinze minutos a pé até o Aterro.", ["Aterro"]),
        ("A equipe tinha guardado um bolo na copa.", ["copa"]),
        ("No refeitório, a Bia espera.", ["refeitório", "Bia"]),
        ("Este é o Jorge Takeda.", ["Jorge Takeda"]),
        ("Bia, Bia! (Bia)", ["Bia", "Bia", "Bia"]),
        # Não são a pessoa nem o lugar.
        ("Ele lia a Biazinha e o Davison em Lorenax.", []),
        ("Jogo na Copa do Aterro e nas Amendoeiras.", []),
        ("Você deita e olha a copa da árvore.", []),
        ("Lancei o bandejão, R$ 4,50, sem sinal.", []),
        ("Tenho opiniões sobre bancos de praça. Vi um jardim em rede.", []),
        ("Eu amo biblioteca nova de animações na biblioteca de datas.", []),
        ("Tenho ambulatório daqui a pouco, no centro da mesa.", []),
        ("O Botafogo ganhou. A GranaGo e o Grupo Vértice também.", []),
        ("Veja https://exemplo.com/Lorena/Bia e Bia@exemplo.com ou Lorena.txt", []),
    ]

    def errados():
        return [(t, e, [t[a:b] for a, b, _ in destaque_trechos(t)]) for t, e in CASOS
                if [t[a:b] for a, b, _ in destaque_trechos(t)] != e]

    def pintado(texto):
        """Texto do widget com as tags que o desenho usa."""
        w = renpy.store.TextoDestaque(texto, substitute=False)
        w.update()
        return "".join("{%s}" % v if t == 2 else "\n" if t == 3 else v for t, v in w.tokens), w._tts(False)

    def sem_contraste():
        return [(n, f) for f in ("#22343a", "#2a333d", "#24425e")
                for n, c in list(DESTAQUE_PESSOAS.items()) + [("lugar", COR_LUGAR)]
                if destaque_contraste(destaque_cor(c, f), f) < DESTAQUE_CONTRASTE]

testsuite destaque_nomes:
    before testcase:
        python hide:
            renpy._destaque_prefs = (persistent.texto_maior, _preferences.text_cps)
            persistent.texto_maior = False
            _preferences.text_cps = 0
            renpy.set_physical_size((1920, 1080))
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    after testcase:
        $ persistent.texto_maior, _preferences.text_cps = renpy._destaque_prefs

    testcase casos:
        assert eval rw_destaque.errados() == []

    testcase cores_e_contraste:
        assert eval rw_destaque.sem_contraste() == []
        assert eval DESTAQUE_PESSOAS["Lorena"] == COR_ST_QUALIDADE and DESTAQUE_PESSOAS["Helena"] == favor_helena.who_args["color"]
        # Cor que já se lê sobre a caixa não muda.
        assert eval destaque_cor(COR_ST_ESTUDANTE, "#22343a") == COR_ST_ESTUDANTE

    testcase tags_e_texto_digitado:
        $ player_name = "Lucas"
        $ st_escrita_requisito = "A Lorena confere no Instituto"
        assert eval rw_destaque.pintado("Oi, Lucas.")[0] == "Oi, Lucas."
        assert eval "{color" not in rw_destaque.pintado("Requisito: A Lorena confere no Instituto")[0]
        assert eval rw_destaque.pintado("{color=#fff}Lorena{/color} {a=x}Bia{/a}{alt}Davi{/alt}")[0] == "{color=#fff}Lorena{/color} {a=x}Bia{/a}{alt}Davi{/alt}"
        assert eval rw_destaque.pintado("no {i}Centro{/i}, {{Emily}")[0] == "no {i}{color=%s}Centro{/color}{/i}, {{color=%s}Emily{/color}}" % (COR_LUGAR, COR_DEVELOPER_REQUIREMENTS)
        # Leitura por voz: o texto original, sem as tags de cor.
        assert eval rw_destaque.pintado("A Lorena está no Centro.")[1] == "A Lorena está no Centro."

    testcase fala_historico_e_celular:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        $ chosen_job = "startup"
        run Jump("rw_destaque_cena")
        pause until "Hoje de manhã"
        assert eval isinstance(renpy.get_widget("say", "what"), TextoDestaque)
        assert eval _last_say_what == "{i}Hoje de manhã estive no Centro Clínico com a Lorena.{/i} Depois a Dra. Michelle atravessou a praça até o Instituto, e o Joseph ficou no bandejão."
        screenshot rw_insp.cap("destaque_narracao", maior)
        advance
        pause until "ficou de ver"
        screenshot rw_insp.cap("destaque_fala", maior)
        run ShowMenu("history")
        pause until screen "history"
        screenshot rw_insp.cap("destaque_historico", maior)
        keysym "game_menu"
        pause until not screen "history"
        pause until screen "say"
        $ amigo_selecionado = "st_mentora"
        $ contato_st_mentora = True
        $ disponivel_st_mentora = True
        $ chat_historicos["st_mentora"] = [("assistant", "O Otávio e a Lorena estão na sala de vidro. O Mateus, a Dra. Michelle e o Seu Ivo passaram no casarão."), ("user", "Vou ao Café da esquina com a Bia, a Valéria e o Mateus. A Dra. Michelle vai à orla.")]
        run Call("chat_amigo")
        advance until screen "chat_with_backend"
        pause 0.3
        screenshot rw_insp.cap("destaque_celular", maior)
        click id "chat_fechar"

    testcase fala_em_partes_com_digitacao:
        # Texto letra a letra, com pausa no meio e continuação da fala.
        $ _preferences.text_cps = 80
        run Jump("rw_destaque_partes")
        pause until "vai ao"
        pause 1.0
        advance
        pause 1.0
        advance until "Fim da cena de destaque."
        assert eval any(renpy.filter_text_tags(h.what, allow=[]) == "A Lorena vai ao Centro. E a Bia fica no casarão." for h in _history_list)

label rw_destaque_partes:
    st_mentora "A Lorena vai ao {w}Centro."
    extend " E a Bia fica no casarão."
    "Fim da cena de destaque."
    return

label rw_destaque_cena:
    scene bg startup_coworking_tarde
    "{i}Hoje de manhã estive no Centro Clínico com a Lorena.{/i} Depois a Dra. Michelle atravessou a praça até o Instituto, e o Joseph ficou no bandejão."
    st_mentora "O [NOME_ST_TECHLEAD] ficou de ver isso com o Davi, o [NOME_DEVELOPER_PROJECT], o Mateus e a Valéria no terraço do casarão. Depois a gente desce para o café da esquina com o Seu Ivo, a Sônia e a Joice."
    "Fim da cena de destaque."
    return
