# Peças comuns das perguntas que pedem leitura (scripts/mechanics/leitura.rpy).
# As medidas servem às suítes das três rotas.
init python in rw_leitura:
    from store import store

    def _alturas():
        """{índice: (y, altura)} das opções do menu aberto, como estão na tela."""
        opcoes = {}
        for f in store.renpy.display.focus.focus_list:
            for i in range(len(store.renpy.get_screen("choice").scope["items"])):
                if f.widget is store.renpy.get_widget("choice", "choice_opcao_%d" % i):
                    opcoes[i] = (f.y, f.h)
        return opcoes

    def papel_livre(fim=0):
        """O papel inteiro acima do selo e da primeira opção. `fim`: até onde vai outro objeto do caso."""
        folha = store.renpy.get_widget("leitura_papel", "leitura_folha")
        fim = max(fim, 24 + folha.window_size[1])
        return fim + (44 if store.persistent.texto_maior else 34) <= min(y for y, _h in _alturas().values())

    def certa_destoa():
        """A certa sozinha numa linha, ou sozinha em duas, se entrega pelo tamanho."""
        alturas = _alturas()
        certa = next(i for i, item in enumerate(store.renpy.get_screen("choice").scope["items"]) if item.kwargs.get("ajuda"))
        return alturas[certa][1] not in [h for i, (_y, h) in alturas.items() if i != certa]

label rw_leitura_caso:
    scene black
    $ leitura_enganos = []
    show screen leitura_papel("RF05", "Ao excluir um gasto, ele é removido da lista.")

label rw_leitura_caso.pergunta:
    menu (tipo="trabalho", questao="rw_leitura", coluna=LEITURA_OPCOES):
        "A pessoa cancelou. O que está escrito para essa hora?"
        "O RF05 manda tirar o gasto.":
            if leitura_errar("tirar"):
                jump rw_leitura_caso.outra_vez
            "Ele fala de quem exclui."
            jump rw_leitura_caso.pergunta
        "O RF05 manda manter o gasto.":
            if leitura_errar("manter"):
                jump rw_leitura_caso.outra_vez
            "Procura essa frase no papel."
            jump rw_leitura_caso.pergunta
        "O RF05 deixa isso em aberto." (ajuda=True, orientacao="O texto fala de quem exclui. Quem cancela ficou de fora."):
            $ leitura_certo()
    hide screen leitura_papel
    "fim do caso"
    return

label rw_leitura_caso.outra_vez:
    if leitura_dica():
        "Olha o dado de novo."
    else:
        call leitura_lembrar
    jump rw_leitura_caso.pergunta

testsuite leitura_pecas:
    before testcase:
        $ persistent.texto_maior = False
        if not screen "main_menu":
            run MainMenu(confirm=False)
        pause until screen "main_menu"
        run Start()
        pause until screen "say"
    after testcase:
        $ persistent.texto_maior = False

    testcase papel_coluna_e_orientacao_nao_se_cobrem:
        parameter maior = [False, True]
        $ persistent.texto_maior = maior
        run Jump("rw_leitura_caso")
        advance until screen "choice"
        pause 0.4
        assert eval rw_leitura.papel_livre() and not rw_leitura.certa_destoa()
        click id "choice_resolver"
        pause 0.4
        assert eval renpy.get_widget("choice", "choice_orientacao_texto") and rw_leitura.papel_livre()

    # Cada engano tem a sua fala; repetir alterna o dado a olhar e a lembrança da orientação.
    testcase enganos_dica_e_lembranca:
        run Jump("rw_leitura_caso")
        advance until screen "choice"
        click "O RF05 manda tirar o gasto."
        pause until "Ele fala de quem exclui."
        advance until screen "choice"
        click "O RF05 manda manter o gasto."
        pause until "Procura essa frase no papel."
        advance until screen "choice"
        click "O RF05 manda tirar o gasto."
        pause until "Olha o dado de novo."
        advance until screen "choice"
        assert screen "leitura_papel"
        click "O RF05 manda tirar o gasto."
        pause until "continua ali do lado"
        run Rollback()
        pause until screen "choice"
        assert eval leitura_enganos == ["tirar", "manter", "tirar"]
        click "O RF05 deixa isso em aberto."
        pause until "fim do caso"
        assert eval leitura_enganos == [] and aprendizagem_submissao is None and "rw_leitura" not in aprendizagem
        assert not screen "leitura_papel"
