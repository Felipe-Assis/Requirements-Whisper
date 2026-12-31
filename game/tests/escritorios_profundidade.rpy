# Os dois planos dos escritórios: cada corte troca fundo, móvel, posições e objetos juntos,
# e save, carregamento e rollback devolvem o plano certo.
init python:
    def ep_plano(nome, movel, pessoas):
        """O plano em cena é este, com ou sem móvel, e as pessoas estão nas posições dele."""
        dados = cenario_plano()
        postos = [(x, int(dados["piso"][0] + dados["piso"][1] * z), z) for x, z in dados["pos"].values()]
        pes = _planos_pes()
        return (plano_nome() == nome and bool(renpy.showing("cenario_meio")) == movel and len(pes) == pessoas
                and all(p in postos for p in pes) and bool(renpy.showing("planos_sombra")) == bool(pes and not movel))

testsuite escritorios_profundidade:
    before testcase:
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"

    testcase coworking_em_planos:
        $ chosen_job = "startup"
        run Jump("st_01_chegada")
        advance until "Eu sou a Tainá"
        assert eval ep_plano("startup_coworking_aberto", False, 1) and set(renpy.get_showing_tags("frente")) == {"objeto_perto"}
        advance until screen "choice"
        click "Prefiro conhecer as pessoas primeiro."
        advance until "Agora me dão licença"
        assert eval ep_plano("startup_coworking_aberto", False, 2)
        advance until "três celulares de teste"
        assert eval ep_plano("startup_coworking_chegada", True, 1)
        assert eval renpy.get_zorder_list("master")[-1][0] == "cenario_meio"
        assert eval renpy.get_attributes("frente", layer="frente") == ("startup_coworking_chegada",)
        # Voltar atravessa o corte e devolve o plano aberto.
        run Rollback()
        pause until "Agora me dão licença"
        assert eval ep_plano("startup_coworking_aberto", False, 2) and not renpy.get_showing_tags("frente")
        run FileSave("rw_planos_aberto", confirm=False)
        advance until "Chegou na hora certa"
        run FileSave("rw_planos_proximo", confirm=False)
        run FileLoad("rw_planos_aberto", confirm=False)
        pause until "Agora me dão licença"
        assert eval ep_plano("startup_coworking_aberto", False, 2)
        run FileLoad("rw_planos_proximo", confirm=False)
        pause until "Chegou na hora certa"
        assert eval ep_plano("startup_coworking_chegada", True, 2)
        python:
            renpy.unlink_save("rw_planos_aberto")
            renpy.unlink_save("rw_planos_proximo")
        advance until "Na tela da esquerda"
        assert eval not renpy.showing("cenario_meio")
        advance until "Agora vem a parte menos"
        assert eval renpy.showing("cenario_meio")
        advance until "E agora o desafio"
        # As métricas são desenhadas na tela do notebook, por cima da mesa.
        assert eval dict(renpy.get_zorder_list("master"))["coworking_conteudo"] > dict(renpy.get_zorder_list("master"))["cenario_meio"]
        advance until screen "choice"
        click "As avaliações dos estudantes. Quero entender o que está dando errado."
        advance until screen "cena_olhar"
        # A volta pela sala usa a mesma arte de onde saíram as áreas clicáveis.
        assert eval ep_plano("startup_coworking_aberto", False, 0) and CENA_OLHAR["startup_coworking"]["arquivo"] == "images/bg/startup_coworking_manha.png"
        click id "cena_olhar_seguir"
        advance until "Onze e meia"
        assert eval plano_nome() == "startup_coworking_aberto" and renpy.showing("coworking_conteudo")

    testcase andar_em_planos:
        $ chosen_job = "corporativo"
        run Jump("co_01_chegada")
        advance until "Ele cuida do SGC"
        assert eval ep_plano("compasso_escritorio_aberto", False, 2) and renpy.showing("cena_olhar_adereco")
        advance until "puxa uma cadeira"
        assert eval ep_plano("compasso_escritorio_chegada", True, 0)
        advance until "Só um detalhe: o SGC"
        assert eval ep_plano("compasso_escritorio_chegada", True, 2)
        advance until screen "cena_olhar"
        assert eval ep_plano("compasso_escritorio_chegada", True, 0) and not renpy.get_showing_tags("frente")
        assert eval dict(renpy.get_zorder_list("master"))["cena_olhar_adereco"] > MEIO_ZORDER
        click id "cena_olhar_seguir"
        advance until "O resto da manhã"
        assert eval ep_plano("compasso_escritorio_aberto", False, 0) and renpy.showing("cena_olhar_adereco")
