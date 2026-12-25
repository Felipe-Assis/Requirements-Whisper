# Mostrar e retirar uma CG a partir de um label do roteiro:
#     $ cg_mostrar("s4")      # entra por cima do fundo e dos sprites do chamador
#     ...                     # 2 a 4 falas, no ritmo do jogador (sem pause)
#     $ cg_retirar()          # volta ao fundo e aos sprites que já estavam lá
# A CG vive numa camada própria entre o fundo/sprites (master) e as telas, então
# a caixa de fala, o HUD e o histórico continuam por cima. Ver uma CG não muda
# amizade, registro ou conquista: o roteiro e os gates seguem como estavam.

init -1 python:
    renpy.add_layer("cg", above="master", menu_clear=True, sticky=False)

# Mesmo tom dos fundos noturnos dos favores.
transform cg_noite:
    matrixcolor TintMatrix("#aab8ff") * BrightnessMatrix(-0.12)

# Estado salvo com o jogo. Camadas e telas escondidas entram no save e no
# rollback; estas variáveis só dizem o que a camada mostra e o que devolver.
default cg_ativa = None
default cg_telas_ocultas = []
# Só registra o que já apareceu (apoio a testes). Não desbloqueia nada.
default cg_vistas = []

init python:
    def cg_disponivel(cid):
        dados = CGS[cid]
        if "monitor" in dados and dados["monitor"] is None:
            return False
        return renpy.loadable(dados["arquivo"])

    def cg_transicao():
        # Sem dissolve com "Transições: desligadas" ou sem movimento.
        if _preferences.transitions == 0 or not persistent.vida_movimento:
            return None
        return cg_troca

    def cg_troca(old_widget=None, new_widget=None):
        """A ilustração traz a própria pessoa pintada: com alguém em cena, o dissolve misturaria as
        duas figuras e mostraria mãos em dobro. Aí a passagem é por um escuro curto."""
        gente = []
        for quadro in (old_widget, new_widget):
            if quadro is not None:
                quadro.visit_all(lambda d: gente.append(d) if isinstance(d, RostoVivo) else None)
        efeito = Fade(0.16, 0.02, 0.34, color="#12191d") if gente else Dissolve(0.4)
        return efeito(old_widget=old_widget, new_widget=new_widget)

    def cg_mostrar(cid):
        # Devolve True se a CG entrou. Arte ausente não derruba a cena: o
        # roteiro segue sem ela e o teste de entrega (tests/cgs.rpy) reprova.
        if store.cg_ativa == cid:
            return True
        if store.cg_ativa:
            cg_retirar()
        if not cg_disponivel(cid):
            renpy.log("CG indisponível: " + cid)
            return False
        ocultas = [t for t in CGS[cid]["ocultar"] if renpy.get_screen(t)]
        for tela in ocultas:
            renpy.hide_screen(tela)
        store.cg_telas_ocultas = ocultas
        noite = CGS[cid]["noite"] and time_period() == "noite"
        renpy.show("cg_" + cid, at_list=[cg_noite] if noite else [], layer="cg")
        store.cg_ativa = cid
        if cid not in store.cg_vistas:
            store.cg_vistas.append(cid)
        trans = cg_transicao()
        if trans:
            renpy.with_statement(Dissolve(CGS[cid]["entrada"]) if CGS[cid].get("entrada") else trans)
        return True

    def cg_trocar(cid):
        """Passa para outro quadro da ilustração aberta, sem mostrar a cena entre os dois."""
        if not store.cg_ativa or not cg_disponivel(cid):
            return False
        renpy.hide("cg_" + store.cg_ativa, layer="cg")
        renpy.show("cg_" + cid, layer="cg")
        store.cg_ativa = cid
        if cid not in store.cg_vistas:
            store.cg_vistas.append(cid)
        if cg_transicao():
            renpy.with_statement(Dissolve(0.4))
        return True

    def cg_retirar(animar=True, restaurar=True):
        # Faça antes qualquer troca de sprite que deva aparecer na saída: a
        # transição dissolve direto para o estado final da cena.
        # A camada também conta: a arte pode ficar nela sem o marcador.
        if not store.cg_ativa and not renpy.get_showing_tags("cg"):
            return
        renpy.scene(layer="cg")
        store.cg_ativa = None
        if restaurar:
            for tela in store.cg_telas_ocultas:
                renpy.show_screen(tela)
        store.cg_telas_ocultas = []
        trans = cg_transicao() if animar else None
        if trans:
            renpy.with_statement(trans)

    # Fora de save e rollback: só os testes leem. Num percurso normal fica vazia.
    cg_guarda_disparos = []

    def cg_guarda_de_label(nome, anormal):
        # Rede de segurança: a janela de um gancho nunca atravessa um label, então
        # uma CG ainda aberta aqui sobrou de um salto (teste, atalho, erro) e não
        # pode ficar cobrindo a cena seguinte. Sai sem transição e sem reabrir telas:
        # quem saltou decide o que existe na cena seguinte. Labels de arranque
        # (menu principal, splash) rodam antes dos default existirem.
        if getattr(store, "cg_ativa", None):
            cg_guarda_disparos.append(nome)
            cg_retirar(animar=False, restaurar=False)

    config.label_callbacks.append(cg_guarda_de_label)
