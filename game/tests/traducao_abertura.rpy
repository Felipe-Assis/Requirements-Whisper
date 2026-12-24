# i18n da abertura: as traduções existentes de scene_1_quarto acompanham o
# caminho novo (portal) e o fallback antigo (menu da vaga), sem blocos órfãos.
init python:
    def rw_tl_orfaos(prefixo="scene_1_quarto_", idioma="english"):
        # Blocos de tradução cujo id não existe mais em nenhuma fala do jogo.
        tr = renpy.game.script.translator
        return sorted(ident for (ident, lang) in tr.language_translates if lang == idioma
                      and ident.startswith(prefixo) and ident not in tr.default_translates)

    def rw_tl_no_atual():
        return getattr(renpy.game.script.lookup(renpy.game.context().current), "identifier", None)

    def rw_tl_tem_traducao(ident, idioma="english"):
        return (ident, idioma) in renpy.game.script.translator.language_translates

label rw_tl_vaga_legada:
    call scene_1_quarto_vaga_legado
    "Fim do legado."
    return

testsuite traducao_abertura:
    before testcase:
        python hide:
            import renpy.test.testsettings as ts
            ts._test.timeout = 40
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
        $ renpy.change_language("english")

    after testcase:
        $ renpy.change_language(None)

    testcase arquivo_de_scene_1_nao_tem_blocos_orfaos:
        assert eval rw_tl_orfaos() == []

    testcase caminho_novo_em_ingles_usa_o_id_da_fala_da_vaga_saude:
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "quarto_objetos"
        click id "quarto_pegar"
        advance until screen "curriculo_inicial"
        click id "curriculo_genero_Outro"
        click id "curriculo_continuar"
        advance until screen "choice"
        click "Responder depois"
        advance until screen "portal_vagas"
        click id "portal_detalhes_saude"
        click id "portal_candidatar"
        click id "portal_confirmar"
        advance until "Projeto: Desenvolvimento do ByeByeFumo"
        assert eval rw_tl_no_atual() == "scene_1_quarto_391c4e45"
        assert eval rw_tl_tem_traducao("scene_1_quarto_391c4e45")
        advance until screen "convite_resposta"
        click id "convite_continuar"
        advance until "Você termina de ler o convite"
        assert eval rw_tl_no_atual() == "scene_1_quarto_a31140ae" and rw_tl_tem_traducao("scene_1_quarto_a31140ae")
        advance until screen "tutorial_passo"
        click id "tutorial_pular"
        advance until "Tudo pronto."
        assert eval rw_tl_no_atual() == "scene_1_quarto_1cfa7337" and rw_tl_tem_traducao("scene_1_quarto_1cfa7337")

    testcase fallback_antigo_em_ingles_mantem_o_id_da_fala_do_corporativo:
        run Jump("rw_tl_vaga_legada")
        advance until screen "choice"
        click "3. Estágio"
        advance until "Estabilidade, benefícios"
        assert eval rw_tl_no_atual() == "scene_1_quarto_824b7f29" and rw_tl_tem_traducao("scene_1_quarto_824b7f29")

    testcase fallback_antigo_da_saude_nao_repete_o_id_do_caminho_novo:
        run Jump("rw_tl_vaga_legada")
        advance until screen "choice"
        click "1. Participar"
        advance until "Projeto: Desenvolvimento do ByeByeFumo"
        assert eval rw_tl_no_atual() != "scene_1_quarto_391c4e45"
