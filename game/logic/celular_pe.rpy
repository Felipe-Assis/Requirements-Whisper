# Smartphone do jogo em pé, para quem joga no celular pelo navegador.
# O jogo só diz à página qual aparelho está na tela. Quem amplia e escreve os avisos é tools/web_celular_pe.js.

# "auto", "pedir" ou "nao".
default persistent.rw_celular_pe = "auto"

# Telas em que tudo o que se lê e se toca fica dentro do aparelho, com o lugar do centro na largura.
# As que não estão aqui têm coluna, fala ou botão ao lado e continuam inteiras.
define CELULAR_PE_TELAS = {
    "celular_inicio": 0.5, "contacts_screen": 0.5, "chat_with_backend": 0.5, "ligacao_tocando": 0.5,
    "app_agenda": 0.5, "app_contas": 0.5, "app_contatos": 0.5, "app_copa": 0.5, "app_fotos": 0.5, "app_joice": 0.5,
    "app_mapa": 0.5, "app_notas": 0.5, "app_papo": 0.5, "app_portal": 0.5, "app_tocador": 0.5, "app_vagas": 0.5, "app_wiki": 0.5,
    "bastao_conversa": 0.5, "curta_mandar": 0.5, "curta_conversa": 0.5,
}

init python:
    def celular_pe_tem():
        """Só o navegador de um aparelho de toque pode ficar em pé."""
        return bool(renpy.emscripten) and renpy.variant("touch")

    def celular_pe_ao_lado(nome, escopo):
        """A mesma tela também mostra coisas fora do aparelho: arrumação, mapa em tela cheia, recado de quem liga."""
        # Na primeira interação a tela ainda não foi montada, e os parâmetros dela estão só em _args e _kwargs.
        dados = {**(escopo.get("_kwargs") or {}), **escopo}
        lid = dados.get("lid") or next(iter(escopo.get("_args") or ()), None)
        return bool((nome == "celular_inicio" and dados.get("arr")) or (nome == "app_mapa" and dados.get("cheio"))
                    or (nome == "ligacao_tocando" and LIGACOES.get(lid, {}).get("texto"))
                    or dados.get("aparelho") == "notebook")

    def celular_pe_onde():
        """Centro do aparelho, de 0 a 1, e o texto do botão de guardar. Sem centro, a tela inteira fica à vista."""
        # Quem decide é a tela modal da frente: uma folha ou pergunta por cima do aparelho usa a largura toda.
        telas = [renpy.get_screen(tag, layer="screens") for tag in renpy.get_showing_tags("screens", sort=True)]
        frente = next((t for t in reversed(telas) if t and t.modal), None)
        nome = frente.screen_name[0] if frente else None
        centro = CELULAR_PE_TELAS.get(nome)
        if centro is not None and celular_pe_ao_lado(nome, frente.scope):
            centro = None
        # O botão de guardar fica ao lado do aparelho. Em pé, a página o mostra embaixo.
        guarda = centro is not None and nome == "celular_inicio" and not frente.scope.get("folha")
        return centro, __("Guardar o celular") if guarda else None

    def celular_pe_estado(onde=None):
        """O que a página precisa saber."""
        centro, guardar = onde or celular_pe_onde()
        return {
            "modo": persistent.rw_celular_pe,
            "centro": centro,
            "pequeno": bool(renpy.variant("small")),
            "guardar": guardar,
            "textos": {
                "deite": __("Deite o celular: o jogo fica maior."),
                "dica": __("Com o seu celular em pé, o celular do jogo fica maior."),
                "ampliar": __("Ampliar o celular do jogo"),
                "inteira": __("Ver a tela inteira"),
                "fechar": __("Fechar o aviso"),
            },
        }

    def celular_pe_avisar():
        import emscripten
        import json
        try:
            estado = celular_pe_estado()
        except Exception as erro:
            # Um aviso à página não pode derrubar a partida. Em desenvolvimento e nos testes, o erro aparece.
            if config.developer:
                raise
            renpy.write_log("Celular em pé: %r", erro)
            estado = celular_pe_estado((None, None))
        estado = json.dumps(estado)
        # renpy.session não entra no jogo salvo nem volta no tempo.
        if renpy.session.get("celular_pe") != estado:
            renpy.session["celular_pe"] = estado
            emscripten.run_script("window.celularPe && celularPe(%s)" % estado)

    # Sem tecla: quem dispara é o botão da página.
    config.keymap["celular_guardar"] = []

    if celular_pe_tem():
        config.interact_callbacks.append(celular_pe_avisar)
