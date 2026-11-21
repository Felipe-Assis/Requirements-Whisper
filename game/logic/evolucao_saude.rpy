# Evolução da Saúde: o que a rota lembra da prática da jogadora ou do jogador.
# Só lê a bancada de cadastro e a entrega; nada aqui altera ensaio, entrega ou aprendizagem.

# Comparação das duas fichas da semana 6. Vazio em saves anteriores: nesse caso a
# semana 8 não cita comparação nenhuma, em vez de inventar uma.
default sa_evo_comparacao = {}

init python:
    # Os oito marcos do plano (docs/superpowers/plans/2026-11-20-...). "efetivo": a
    # ligação já existe no código e lê o que ocorreu na partida. "parcial": a cena
    # existe, mas o retorno é mais fraco do que o plano descreve.
    SA_EVO_MARCOS = [
        {"semana": 1, "origem": "scene_4_retorno_casa", "volta": "scene_6_entrevista_stakeholders", "estado": "parcial",
         "nota": "Anotações da semana 1 chegam à entrevista, mas não há comparação entre relato e registro."},
        {"semana": 2, "origem": "scene_6_entrevista_stakeholders", "volta": "scene_7_avaliacao_requisitos", "estado": "efetivo",
         "nota": "A abertura e a pergunta sobre ambiguidade mudam a leitura da entrevista na classificação."},
        {"semana": 3, "origem": "scene_12_especificacao_requisitos", "volta": "scene_19_testes_seguranca", "estado": "efetivo",
         "nota": "Os pares achados na inspeção voltam como especificação dos testes."},
        {"semana": 4, "origem": "scene_14_discussao_arquitetura", "volta": "scene_21_avaliacao_final", "estado": "efetivo",
         "nota": "O acordo sobre o Adeus Cigarro passa pela semana 5 e volta na apresentação."},
        {"semana": 5, "origem": "scene_16_reuniao_gerenciamento", "volta": "scene_21_avaliacao_final", "estado": "efetivo",
         "nota": "O que as doutoras pediram e ficou fora da folha de capacidade vira pendência na semana 8."},
        {"semana": 6, "origem": "scene_18_codificacao_implementacao", "volta": "scene_19_testes_seguranca", "estado": "efetivo",
         "nota": "Duas fichas comparadas na cópia do cadastro; a bancada é reexecutada na semana 7."},
        {"semana": 7, "origem": "scene_19_testes_seguranca", "volta": "scene_21_avaliacao_final", "estado": "parcial",
         "nota": "A trilha de acesso vem da semana 5. Falta uma tentativa negada feita pelo jogador."},
        {"semana": 8, "origem": "scene_20_deploy_final", "volta": "scene_21_avaliacao_final", "estado": "efetivo",
         "nota": "Evidência observada, pendência e próxima verificação saem do que foi demonstrado."},
    ]

    # Índices dos cartões de scene_16 que as doutoras confirmaram na entrevista.
    SA_EVO_PLANO_CONFIRMADOS = {
        0: _("o autosave do histórico"),
        1: _("o cálculo da HAD com aviso de resposta incompleta"),
    }

    def sa_evo_comparar(ordem=None):
        """Roda a ficha completa e a ficha sem nome em cópias, na sequência da bancada.
        A bancada, a entrega e a aprendizagem não mudam."""
        ordem = list(ordem or store.sa_cadastro_ordem)
        provisorio = sa_cadastro_provisorio_confirmado()
        aceita = sa_cadastro_executar(ordem, "valido", provisorio)
        recusada = sa_cadastro_executar(ordem, "nome_ausente", provisorio)
        return {"ordem": ordem, "aceita": aceita, "recusada": recusada,
                "intacto": recusada["depois"] == recusada["antes"]}

    def sa_evo_registrar_comparacao(previsao):
        """Guarda só a primeira previsão. Devolve True se registrou agora."""
        if store.sa_evo_comparacao or previsao not in ("intacto", "gravada", "mensagem"):
            return False
        comparacao = sa_evo_comparar()
        observado = "intacto" if comparacao["intacto"] else "gravada"
        recusada = comparacao["recusada"]
        store.sa_evo_comparacao = {
            "previsao": previsao, "observado": observado, "acertou": previsao == observado,
            "ordem": list(comparacao["ordem"]),
            "antes": len(recusada["antes"]), "depois": len(recusada["depois"])}
        return True

    def sa_evo_reconferir():
        """Repete a comparação depois de uma troca de ordem. Só marca a correção
        quando já havia uma ficha gravada e agora o cadastro ficou intacto."""
        comparacao = sa_evo_comparar()
        registro = store.sa_evo_comparacao
        if registro and registro["observado"] == "gravada" and comparacao["intacto"]:
            store.sa_evo_comparacao = dict(registro, reconferido=True, ordem_final=list(comparacao["ordem"]))
        return comparacao

    def sa_evo_nivel():
        """revisao: só leu e conversou. com_ajuda: demonstrou a bancada depois de abrir a
        orientação. propria: demonstrou sem orientação. Não distingue quem rodou os casos
        depois de abrir a orientação."""
        casos = projeto_avaliar("saude")["casos"]
        if not any(c["resultado"] == "aprovado" for c in casos.values()):
            return "revisao"
        return "com_ajuda" if "oficina_saude_cadastro" in store.aprendizagem_apoios else "propria"

    def sa_evo_plano_fora():
        plano = store.planejamentos.get("saude_plano")
        if not plano:
            return []
        return [__(SA_EVO_PLANO_CONFIRMADOS[i]) for i in sorted(SA_EVO_PLANO_CONFIRMADOS) if i not in plano["selecionados"]]

    def sa_evo_comparacao_texto():
        registro = store.sa_evo_comparacao
        if not registro:
            return ""
        if registro["observado"] == "intacto":
            return _("Na comparação das duas fichas, a recusa deixou o cadastro intacto.")
        if registro.get("reconferido"):
            return _("Na comparação das duas fichas, a ficha recusada chegou a ficar gravada. Depois da troca de ordem, o cadastro ficou intacto.")
        return _("Na comparação das duas fichas, a ficha recusada ficou gravada e a pendência foi anotada.")

    def sa_evo_caso_pendente(avaliacao):
        """Primeiro caso que não foi aprovado: falha observada, depois acordo pendente,
        evidência antiga e, por último, caso ainda não rodado."""
        for resultado in ("falhou", "pendente", "desatualizado", "nao_observado"):
            for caso in avaliacao["casos"].values():
                if caso["resultado"] == resultado:
                    return resultado, caso
        return None, None

    def sa_evo_fechamento():
        """Evidência observada, pendência honesta e próxima verificação da semana 8."""
        avaliacao = projeto_avaliar("saude")
        casos = avaliacao["casos"]
        total = len(casos)
        aprovados = sum(1 for c in casos.values() if c["resultado"] == "aprovado")
        demonstrada = projeto_entrega("saude") is not None
        if demonstrada:
            evidencia = _("{n} de {total} casos de cadastro aprovados na cópia demonstrada.").format(n=aprovados, total=total)
            comparacao = sa_evo_comparacao_texto()
            if comparacao:
                evidencia += " " + comparacao
        else:
            evidencia = _("Nenhuma revisão do cadastro foi incorporada à demonstração.")
        resultado, caso = sa_evo_caso_pendente(avaliacao) if demonstrada else (None, None)
        fora = sa_evo_plano_fora()
        if not demonstrada:
            pendencia = _("Os {total} casos de cadastro não entraram na demonstração.").format(total=total)
            proxima = _("Abrir a bancada, rodar os {total} casos e incorporar a revisão à demonstração.").format(total=total)
        elif resultado == "falhou":
            pendencia = _("{titulo}: a ficha recusada ficou gravada na cópia e isso continua aberto.").format(titulo=caso["titulo"])
            proxima = _("Repetir “{titulo}” depois de corrigir a ordem das etapas.").format(titulo=caso["titulo"])
        elif resultado == "pendente":
            pendencia = _("{titulo}: depende de confirmar com a equipe clínica a alternativa sem CPF.").format(titulo=caso["titulo"])
            proxima = _("Repetir “{titulo}” quando a equipe clínica confirmar a regra.").format(titulo=caso["titulo"])
        elif resultado == "desatualizado":
            pendencia = _("{titulo}: foi rodado numa sequência antiga e precisa ser repetido.").format(titulo=caso["titulo"])
            proxima = _("Repetir “{titulo}” na sequência demonstrada.").format(titulo=caso["titulo"])
        elif resultado == "nao_observado":
            pendencia = _("{titulo}: ainda não foi rodado.").format(titulo=caso["titulo"])
            proxima = _("Rodar “{titulo}” na bancada e incorporar o resultado à demonstração.").format(titulo=caso["titulo"])
        elif fora:
            itens = _(" e ").join(fora)
            pendencia = _("Ficou fora do plano da primeira entrega algo que as doutoras tinham confirmado: {itens}.").format(itens=itens)
            proxima = _("Levar {itens} ao próximo planejamento da equipe.").format(itens=itens)
        elif store.s14_acordo_escopo == "base_primeiro":
            pendencia = _("A integração com o Adeus Cigarro continua adiada: falta investigar o que dá para fazer.")
            proxima = _("Marcar com a equipe clínica a investigação da integração com o Adeus Cigarro.")
        else:
            pendencia = _("Esta bancada só cobre o cadastro, com cinco casos fictícios. O resto do sistema não foi ensaiado aqui.")
            proxima = _("Repetir os cinco casos sempre que o cadastro mudar.")
        return {"nivel": sa_evo_nivel(), "aprovados": aprovados, "total": total,
                "evidencia": evidencia, "pendencia": pendencia, "proxima": proxima}
