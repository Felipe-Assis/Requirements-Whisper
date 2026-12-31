# Os cadastros são montados antes da partida. Ler o nome no store evita gravar
# a escolha nas tabelas compartilhadas e mantém o apelido ao voltar ou carregar.
init 6 python:
    class FichaRafael(dict):
        def __getitem__(self, chave):
            if chave in ("name", "nome") and chave in self:
                return getattr(store, "NOME_NPC_ROOMMATE", super().__getitem__(chave))
            return super().__getitem__(chave)

        def get(self, chave, padrao=None):
            return self[chave] if chave in self else padrao

    CONTATOS_CIDADE["npc_roommate"] = AMIGOS_DATA["npc_roommate"] = FichaRafael(CONTATOS_CIDADE["npc_roommate"])
    FAVORES_PESSOAS["npc_roommate"] = FichaRafael(FAVORES_PESSOAS["npc_roommate"])


label escolher_nome_rafael:
    "{i}Você lê em voz alta um nome na folha das contas da república. “Rafael?”{/i}"
    npc_roommate "Sou eu! No papel da república eu sou Rafael. Só a minha avó me chama assim, quando eu esqueço de ligar."
    npc_roommate "Aqui é Rafa. Ou Fael, se quiser estrear um apelido."
    menu (tipo="conversa"):
        "Rafa":
            $ NOME_NPC_ROOMMATE = _("Rafa")
            npc_roommate "[NOME_NPC_ROOMMATE]? Não fez esforço nenhum! Gostei."
        "Rafael":
            $ NOME_NPC_ROOMMATE = _("Rafael")
            npc_roommate "[NOME_NPC_ROOMMATE]… Ih, agora vou ter que te ligar todo domingo também!"
        "Fael":
            $ NOME_NPC_ROOMMATE = _("Fael")
            npc_roommate "[NOME_NPC_ROOMMATE]! Gostei de ouvir. Se eu não olhar de primeira, chama de novo."
    return
