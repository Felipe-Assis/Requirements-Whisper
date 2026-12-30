# Pausa dramática (M06): cenário, pessoas e som param juntos numa fala.
#
#     $ rw_pausa_comeca()
#     "{i}Ninguém fala.{/i}"
#     $ rw_pausa_termina()
#
# Ponha as pessoas em cena antes: quem entra com `at` durante a pausa chega respirando. Trocar só a
# expressão (show co_dev serious) mantém a pausa. Os dois comandos ficam no mesmo label.
# Voltar a fala, salvar e carregar no meio funcionam: tudo aqui é estado da partida.
default rw_pausa = False

init python:
    def _rw_pausa_pessoas(parar):
        listas = renpy.game.context().scene_lists
        for camada in renpy.config.layers:
            for tag in renpy.get_showing_tags(camada, sort=True):
                # A at_list não serve: fica vazia quando a fala troca só a expressão.
                transforms, peca = 0, listas.get_displayable_by_tag(camada, tag)
                while isinstance(peca, renpy.display.transform.Transform):
                    transforms, peca = transforms + 1, peca.child
                if tag not in FALA_TAGS or not transforms:
                    continue
                nome = (tag,) + tuple(renpy.get_attributes(tag, layer=camada) or ())
                # Um Transform vazio herda posição, zoom e cor do que estava no mesmo lugar da lista:
                # a pessoa para onde está. Na volta, o config.show repõe o foco de quem fala e a respiração.
                if parar:
                    renpy.show(nome, at_list=[Transform() for _t in range(transforms)], layer=camada, tag=tag)
                else:
                    posicoes = transforms - (2 if persistent.vida_movimento else 1)
                    config.show(nome, at_list=[Transform() for _t in range(max(1, posicoes))], layer=camada, tag=tag)

    def rw_pausa_comeca():
        if store.rw_pausa:
            return
        store.rw_pausa = True
        # As duas funções vêm de ui/styles/movimento_ambientes.rpy (frente 1A).
        if hasattr(store, "rw_movimento_parar"):
            store.rw_movimento_parar("pausa")
        _rw_pausa_pessoas(True)

    def rw_pausa_termina():
        if not store.rw_pausa:
            return
        store.rw_pausa = False
        if hasattr(store, "rw_movimento_seguir"):
            store.rw_movimento_seguir("pausa")
        _rw_pausa_pessoas(False)
