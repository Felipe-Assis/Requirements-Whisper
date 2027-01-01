# abertura.rpy
# -------------------------------
# O QUE A ABERTURA E A COZINHA GUARDAM: o motivo da candidatura e o nome no papel da louça
# -------------------------------
# Nada aqui vale ponto nem muda o final. Vazio ou None quer dizer que a pessoa não passou por ali:
# quem usa pula a cena, em vez de mostrar uma frase em branco.

default motivo_estagio = ""
# A vaga com a confirmação aberta no portal. Só o rascunho: a rota continua sendo chosen_job.
default portal_rascunho = ""
# None: ainda não perguntaram. "rafa", "inicial" ou "branco": o que ficou escrito no papel.
default papel_louca = None
# Vale para as próximas partidas: libera ir direto ao currículo.
default persistent.abertura_vista = False

define abertura_vo = Character(_("Vó"), color="#E8C39E")
define abertura_porta = Character(_("[NOME_NPC_ROOMMATE], do outro lado da porta"), color="#8EC07C")

init python:
    import unicodedata as _abertura_unicode

    # (id, botão, frase do formulário, o que acontece ao escrever, o que a mentora diz na despedida)
    MOTIVOS_ESTAGIO = [
        ("casa", _("Pagar a minha parte da casa"),
         _("Preciso da bolsa para pagar a minha parte da casa."),
         _("Você procura um jeito mais bonito de dizer. Não acha, e deixa assim."),
         _("Foi a resposta mais direta que eu li naquele dia. Gostei dela na hora.")),
        ("medo", _("Medo de me formar sem experiência"),
         _("Tenho medo de me formar sem nunca ter trabalhado na área."),
         _("Você troca “medo” por “preocupação”. Lê de novo e volta para “medo”."),
         _("Eu também já tive esse medo. Mas olha, se alguém perguntar se você já trabalhou na área, agora você tem o que contar.")),
        ("usar", _("Fazer uma coisa que alguém use"),
         _("Quero fazer uma coisa que alguém use de verdade."),
         _("Você conta da escala da louça. Com a nota e com a lista de compras."),
         _("A história da escala da louça eu contei para a equipe inteira. Lá em casa também ninguém usaria.")),
        ("curiosidade", _("Curiosidade"),
         _("Quero saber quem decide que o ônibus chega em 3 minutos durante vinte."),
         _("Saem quatro linhas sobre o aplicativo do ônibus. Você corta três."),
         _("Depois que eu li isso, nunca mais acreditei nos três minutos do ponto.")),
        ("gente", _("Conhecer gente"),
         _("Passei o semestre programando sem falar com ninguém. Quero uma equipe."),
         _("Você confere se ficou parecendo pedido de amizade. Ficou um pouco. Vai assim mesmo."),
         _("Essa última frase eu li em voz alta para a equipe. Ninguém fez piada, e olha que aqui fazem.")),
        ("ajudar", _("Ajudar alguém"),
         _("Quero que o meu trabalho ajude alguém."),
         _("Antes estava “a sociedade”. Você troca por “alguém”, e parece mais verdade."),
         _("Gostei do “alguém”. Quase todo mundo escreve “a sociedade”, e aí eu não consigo imaginar ninguém.")),
    ]

    def motivo_dados():
        """(id, botão, frase, comentário, despedida) do motivo escolhido, ou None."""
        return next((m for m in MOTIVOS_ESTAGIO if m[0] == store.motivo_estagio), None)

    def portal_rascunho_guarda(rota):
        """Salvar com a confirmação aberta guarda a vaga e o motivo, sem gravar a rota."""
        store.portal_rascunho = rota
        renpy.retain_after_load()

    def louca_letra_do_nome():
        """A primeira letra ou número do nome, ou "" se ele só tiver símbolos."""
        nome = _abertura_unicode.normalize("NFC", store.player_name or "")
        return next((c for c in nome if c.isalnum()), "").upper()[:1]

    def louca_inicial():
        return louca_letra_do_nome() or "A"

    def louca_opcao_inicial():
        """Sem letra no nome, o botão já diz qual vai para o papel."""
        if louca_letra_do_nome():
            return __("Escrever a sua inicial")
        return __("Escrever a letra {letra}").format(letra=louca_inicial())

    def louca_nome():
        return {"rafa": __(NOME_NPC_ROOMMATE).upper(), "inicial": louca_inicial() + "."}.get(store.papel_louca, "")

    # A caneta desenha o alfabeto latino; o resto sai na letra do jogo.
    def _letra_a_mao():
        g = FontGroup()
        for inicio, fim in ((0x20, 0x20), (0x27, 0x27), (0x2c, 0x2e), (0x30, 0x39), (0x3f, 0x3f), (0x41, 0x5a), (0x61, 0x7a)):
            g.add("fonts/mao/escrita.ttf", inicio, fim)
        for c in "ÁÀÂÃÄÉÈÊËÍÎÏÓÒÔÕÖÚÙÛÜÑÇáàâãäéèêëíîïóòôõöúùûüñç":
            g.add("fonts/mao/escrita.ttf", ord(c), ord(c))
        return g.add(gui.text_font, None, None)
