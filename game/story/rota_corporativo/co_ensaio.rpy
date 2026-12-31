# co_ensaio.rpy
# Frente G (Corporativo). Três peças que ligam as semanas 5 e 8 pelo mesmo dado:
#
#  1. co_ensaio_registro (chamado em co_15): o registro do ensaio de quarta traz a carga e duas
#     formas de desfazê-la. Quem ficou no ensaio lê o registro e escolhe a reversão da janela.
#     Quem foi descansar recebe o resultado por mensagem e a equipe escolhe pela marca.
#  2. co_janela_reversao e co_acompanhamento (chamados em co_18): a mesma escolha muda o que a
#     equipe observa na madrugada e o que fica com dono depois da implantação.
#  3. co_retrospectiva_fila (opcional, fim da co_18): fila e triagem de chamados. Funciona sem aula.
#     Só cita a aula se a nota do caderno tiver aplicação registrada.
#
# Estado novo (todos com default; save antigo cai no texto antigo da co_18):
#   co_ensaio_papel, co_ensaio_reversao, co_ensaio_decidido_por, co_ensaio_dados_vistos,
#   co_retro_fila_primeira, co_retro_fila, co_retro_fila_regras, co_retro_triagem, co_retro_notas.
# Aplicação na aula: a retrospectiva chama universidade_registrar_operacao("corporativo", "ensaio", ...)
# só com evidência (fila: comparou prioridade com prazo; IA: escolheu e ouviu a consequência).
# O mecanismo do B só grava se a nota estava preparada e ainda sem aplicação; a primeira vale.
# Nada aqui mexe em co_ok_*, co_score, conquistas ou aprendizagem: a nota final não muda.

default co_ensaio_papel = ""
default co_ensaio_reversao = ""
default co_ensaio_decidido_por = ""
default co_ensaio_dados_vistos = []
default co_retro_fila_primeira = ""
default co_retro_fila = ""
default co_retro_fila_regras = []
default co_retro_triagem = ""
# Primeira devolutiva de cada folha, guardada mesmo sem aula ou sem nota preparada: {"fila": texto, "ia": texto}.
default co_retro_notas = {}
# Última ordem montada na TV da central (piloto 3). Save antigo fica com a lista vazia.
default co_retro_fila_ordem = []

# Linhas que a rotina das 72 h grava entre 1h e 2h da janela, e senhas vencidas com a rotina pausada.
define CO_JANELA_LINHAS_ROTINA = 9
define CO_JANELA_CHAMADOS_PAUSA = 12

# Itens do planejamento da co_15. atividade_planejamento já chama universidade_conversar_plano ao fim.
define CO_PLANO_ITENS = [
    _("Consulta do solicitante com estado, atendente e solução"),
    _("Bloquear resolução sem descrição, com a exceção registrada da rotina das 72 h"),
    _("Tema de cores personalizável no painel da supervisão"),
    _("Relatório mensal de chamados em PDF"),
]

# Fila de sábado, 8h. Minutos contados a partir das 8h; cada atendimento leva 30 min a partir das 8h15.
define CO_FILA_CHAMADOS = [
    {"id": "48301", "titulo": _("Impressora do 3º andar sem toner"), "chegada": 2, "prioridade": 3, "prazo": 1440},
    {"id": "48302", "titulo": _("Folha sem acesso ao fechamento"), "chegada": 5, "prioridade": 1, "prazo": 120},
    {"id": "48303", "titulo": _("VPN caiu na subestação"), "chegada": 9, "prioridade": 1, "prazo": 45},
    {"id": "48304", "titulo": _("Senha bloqueada na contabilidade"), "chegada": 14, "prioridade": 2, "prazo": 240},
]
define CO_FILA_PRIORIDADES = {1: _("Alta"), 2: _("Média"), 3: _("Baixa")}

# Oito chamados de teste da triagem automática. Urgentes: 1, 2 e 3.
define CO_TRIAGEM_CHAMADOS = {
    1: _("Servidor de arquivos da diretoria fora do ar"),
    2: _("Folha sem acesso ao fechamento"),
    3: _("VPN caiu na subestação"),
    4: _("Newsletter com URGENTE no assunto"),
    5: _("Pedido com \"crítico\" na descrição"),
    6: _("Troca de monitor"),
    7: _("Senha expirada de quem está de férias"),
    8: _("Ramal do 2º andar mudo"),
}

init python:
    def co_ensaio_registro_dados():
        """Registro do ensaio de quarta, na cópia de produção. Dados fictícios do Compasso."""
        return {
            "carga": {"total": 200000, "rejeitadas": 5400, "matriz_2008_2012": 4200, "matriz_2013_2019": 1200,
                      "filiais_lidas": 2000, "sem_cobertura": "Belém"},
            "restauracao": {"minutos": 6, "linhas_rotina_apagadas": 14},
            "marca": {"minutos": 4, "linhas_rotina_apagadas": 0},
        }

    def co_janela_efeito(reversao):
        """O que a reversão escolhida no ensaio causa na madrugada da janela (co_18).
        reversao vazia: partida sem registro de ensaio, vale o texto antigo."""
        base = {"linhas_perdidas": 0, "chamados_abertos": 0, "pendencia": None}
        if reversao == "restauracao":
            base["linhas_perdidas"] = CO_JANELA_LINHAS_ROTINA
            base["pendencia"] = ("co_legado", _("Vou reaplicar a rotina das 72 h nos nove chamados da madrugada e conferir a trilha. Eles estão fechados, mas falta a linha que diz quem fechou."))
        elif reversao == "pausa":
            base["chamados_abertos"] = CO_JANELA_CHAMADOS_PAUSA
            base["pendencia"] = ("co_qualidade", _("Com a rotina parada, a central fechou duas senhas à mão e dez esperaram a rodada das quatro. No próximo ensaio vamos testar a reversão pela marca para ver se ainda precisamos pausar."))
        elif reversao == "marca":
            base["pendencia"] = ("co_legado", _("A marca id_carga entra em toda carga futura. Ela só desfaz inserção: se a carga um dia atualizar linha antiga, a marca não basta."))
        return base

    def co_fila_hora(minutos):
        return "%dh%02d" % (8 + minutos // 60, minutos % 60)

    def co_fila_simular(regra):
        """Ordena a fila de sábado pela regra ("chegada", "prioridade" ou "prazo") e confere os prazos."""
        chaves = {"chegada": lambda c: (c["chegada"],),
                  "prioridade": lambda c: (c["prioridade"], c["chegada"]),
                  "prazo": lambda c: (c["prioridade"], c["prazo"])}
        return co_fila_simular_ordem([c["id"] for c in sorted(CO_FILA_CHAMADOS, key=chaves[regra])])

    def co_fila_simular_ordem(ids):
        """Confere os prazos de uma ordem qualquer dos quatro chamados (lista de ids)."""
        por_id = {c["id"]: c for c in CO_FILA_CHAMADOS}
        ordem = [por_id[i] for i in ids]
        atrasados, espera, atraso_max, fim, atraso_de = [], {}, 0, {}, {}
        for pos, c in enumerate(ordem):
            inicio = 15 + 30 * pos
            fim[c["id"]] = inicio + 30
            espera[c["id"]] = inicio - c["chegada"]
            atraso = fim[c["id"]] - (c["chegada"] + c["prazo"])
            atraso_de[c["id"]] = max(0, atraso)
            if atraso > 0:
                atrasados.append(c["id"])
                atraso_max = max(atraso_max, atraso)
        return {"ordem": ordem, "atrasados": atrasados, "atraso_max": atraso_max, "espera": espera,
                "fim": fim, "atraso": atraso_de}

    def co_fila_regra_da_ordem(ids):
        """A regra que produz exatamente esta ordem, ou None."""
        for regra in ("chegada", "prioridade", "prazo"):
            if [c["id"] for c in co_fila_simular(regra)["ordem"]] == list(ids):
                return regra
        return None

    def co_fila_aplicar(ids, acao):
        """Nova ordem depois de uma ação da TV: ("trocar", i, j) ou ("regra", nome). Não altera ids."""
        ids = list(ids)
        if acao[0] == "trocar":
            i, j = acao[1], acao[2]
            if 0 <= i < len(ids) and 0 <= j < len(ids):
                ids[i], ids[j] = ids[j], ids[i]
        elif acao[0] == "regra":
            ids = [c["id"] for c in co_fila_simular(acao[1])["ordem"]]
        return ids

    def co_fila_fala_edson(ids):
        r = co_fila_simular_ordem(ids)
        if ids.index("48301") < ids.index("48303"):
            return _("A VPN da subestação ficou esperando a impressora! O Wellington ia ficar sem VPN até as {h}.").format(h=co_fila_hora(r["fim"]["48303"]))
        return _("A VPN da subestação ainda passa do prazo. O Wellington ia ficar sem VPN até as {h}.").format(h=co_fila_hora(r["fim"]["48303"]))

    def co_fila_quadro():
        linhas = []
        for c in CO_FILA_CHAMADOS:
            prazo = c["chegada"] + c["prazo"]
            limite = (_("prazo {h}").format(h=co_fila_hora(prazo)) if c["prazo"] < 720 else _("prazo no dia seguinte"))
            linhas.append(_("{id} · {prio} · chegou {h} · {limite} · {titulo}").format(
                id=c["id"], prio=__(CO_FILA_PRIORIDADES[c["prioridade"]]), h=co_fila_hora(c["chegada"]),
                limite=limite, titulo=__(c["titulo"])))
        return "\n".join(linhas)

    def co_fila_resultado(regra):
        r = co_fila_simular(regra)
        ordem = ", ".join(c["id"] for c in r["ordem"])
        if not r["atrasados"]:
            return _("A ordem fica {ordem}. Todos saem dentro do prazo.").format(ordem=ordem)
        c = next(c for c in CO_FILA_CHAMADOS if c["id"] == r["atrasados"][0])
        return _("A ordem fica {ordem}. O {id} ({titulo}) termina {m} minutos depois do prazo.").format(
            ordem=ordem, id=c["id"], titulo=__(c["titulo"]), m=r["atraso_max"])

    def co_triagem_comparar():
        """Duas sugestões de triagem sobre os mesmos oito chamados; as duas acertam seis."""
        urgentes = {1, 2, 3}
        marcou = {"a": {1}, "b": {1, 2, 3, 4, 5}}
        saida = {"total": len(CO_TRIAGEM_CHAMADOS), "urgentes": len(urgentes)}
        for k, m in marcou.items():
            erros = sorted((urgentes - m) | (m - urgentes))
            saida[k] = {"acertos": saida["total"] - len(erros), "urgentes_achados": len(urgentes & m),
                        "alarmes_falsos": len(m - urgentes), "erros": erros}
        return saida

    def co_retro_aula_nota(tema):
        return store.universidade_caderno.get("corporativo", {}).get(tema)

    def co_retro_aula_aplicada(tema):
        nota = co_retro_aula_nota(tema)
        return bool(nota and nota.get("aplicacao"))

    def co_fila_observacao():
        """Devolutiva de quem comparou prioridade com prazo e viu a ordem ou o atraso mudar; None sem isso."""
        regras = store.co_retro_fila_regras
        if "prioridade" not in regras or "prazo" not in regras:
            return None
        pri, prazo = co_fila_simular("prioridade"), co_fila_simular("prazo")
        if pri["ordem"] == prazo["ordem"] and pri["atrasados"] == prazo["atrasados"]:
            return None
        if pri["atrasados"] and not prazo["atrasados"]:
            return __("Na amostra da fila de sábado, comparei dois desempates. Pela hora de chegada, o {id} terminou {m} min depois do prazo. Pelo prazo mais curto, todo mundo ficou a tempo.").format(
                id=pri["atrasados"][0], m=pri["atraso_max"])
        return _("Na amostra da fila de sábado, comparei os dois desempates e a ordem mudou de {a} para {b}.").format(
            a=", ".join(c["id"] for c in pri["ordem"]), b=", ".join(c["id"] for c in prazo["ordem"]))

    def co_triagem_observacoes(escolha):
        """Devolutiva da triagem por ideia da folha de IA: tipo_erro vale para qualquer escolha;
        conferencia só quando uma sugestão ordenou a fila."""
        t = co_triagem_comparar()
        obs = {"tipo_erro": _("Na amostra de {n} chamados, as duas sugestões acertaram {k}. A A deixou passar {pa} urgentes sem alarme falso; a B achou os {u} urgentes e deu {fb} alarmes falsos.").format(
            n=t["total"], k=t["a"]["acertos"], pa=t["urgentes"] - t["a"]["urgentes_achados"],
            u=t["urgentes"], fb=t["b"]["alarmes_falsos"])}
        obs["tipo_erro"] += " " + {"a": _("Escolhi a A."), "b": _("Escolhi a B e conferi à mão os cinco que ela marcou."),
                                    "manual": _("Abri os oito à mão.")}[escolha]
        if escolha == "a":
            obs["conferencia"] = _("Usei a sugestão A só para ordenar a conferência da amostra, sem fechar chamado. Dois urgentes ficaram esperando até alguém abrir.")
        elif escolha == "b":
            obs["conferencia"] = _("Usei a sugestão B só para ordenar a conferência da amostra, sem fechar chamado. Foram cinco conferências curtas: três urgentes subiram e dois alarmes falsos desceram.")
        return obs

    def co_retro_aplicar(tema, texto, observacoes, detalhe):
        """Guarda a primeira devolutiva do tema e, se a nota do caderno estava preparada, registra a
        primeira aplicação pelo mecanismo da aula. Devolve True se a nota passou a aplicada agora."""
        store.co_retro_notas.setdefault(tema, texto)
        if "universidade_registrar_operacao" not in globals():
            return False
        antes = co_retro_aula_aplicada(tema)
        universidade_registrar_operacao("corporativo", "ensaio", dict(detalhe, observacoes=observacoes))
        return co_retro_aula_aplicada(tema) and not antes

    def co_acompanhamento():
        """O que continua aberto depois da implantação, com dono: (id do personagem, texto)."""
        itens = []
        if co_ok_risco:
            itens.append(("co_legado", _("A carga do histórico volta com o script corrigido e outro ensaio. Já sabemos que o problema é Belém, então a cópia leva o servidor deles.")))
        else:
            itens.append(("co_legado", _("A carga do histórico volta com o script corrigido e outro ensaio. Os registros que falharam vão separados por causa: acento, aspas do Word e texto cortado.")))
        pendencia = co_janela_efeito(store.co_ensaio_reversao)["pendencia"]
        if pendencia:
            itens.append(pendencia)
        av = projeto_avaliar("corporativo")
        if av["status"] == "consistente":
            texto = _("Os sete casos passaram numa cópia, não na produção inteira. Falta ver o relatório mensal da diretoria com a rotina nova. Eu confiro na primeira virada de mês.")
        elif av["status"] == "pendente":
            texto = _("A bancada deixou casos sem comprovar: {casos}. Eu conferiria isso antes de pedir a próxima janela.").format(
                casos="; ".join(__(p) for p in av["pendencias"][:2]))
        elif av["status"] == "revisao":
            texto = _("A bancada registrou uma falha crítica. A correção vem antes de qualquer pedido de nova janela.")
        else:
            texto = _("A gente não mostrou a bancada na demonstração. Eu tenho o relato da janela, mas como é que eu vou comprovar o que aconteceria na cópia só com isso?")
        itens.append(("co_qualidade", texto))
        return itens


# Semana 5 · quarta à noite. Chamado por co_15 logo depois da abertura "Quarta, 22h30".
label co_ensaio_registro:
    if co_ensaio_reversao:
        return

    "{i}Na primeira rodada, a validação rejeita 2,7\% das descrições antigas. O registro do ensaio detalha os motivos.{/i}" id co_ensaio_registro_5ff36c98
    "{i}O script é corrigido ali mesmo e roda de novo. Zero registro corrompido. A equipe transforma o resultado no critério de parada da janela: um único registro corrompido, e a carga volta.{/i}"

    if co_ensaio_papel == "descanso" or not co_ensaio_papel:
        scene bg quarto_noite
        with (fade if im_animacoes_ligadas() else None)
        "{i}Em casa, você recebe a mensagem de [NOME_CO_QUALIDADE]: \"Carga ok na segunda rodada. Testamos a reversão de dois jeitos. Restaurar a tabela apagou 14 linhas da rotina das 72 h, que grava na mesma tabela. Apagar pela marca da carga não apagou nenhuma. O roteiro da janela fica com a marca.\"{/i}"
        $ co_ensaio_reversao = "marca"
        $ co_ensaio_decidido_por = "equipe"
        return

    if co_ensaio_papel == "rollback":
        scene bg compasso_escritorio_telas_noite
        show co_legado mesa_neutral at corp_mesa(980, 205, 0.46)
        with corte_de_plano
        $ cam25_foco(0.51, y=0.34, z=1.14)
        "{i}Na mesa de [NOME_CO_LEGADO], o registro do ensaio chega em tempo real no notebook. Ao lado, os dois scripts de reversão que ele escreveu.{/i}"
        co_legado "Eu escrevi os dois e só confio em um. Não vou dizer qual, olha o registro e me fala."
    else:
        scene bg compasso_escritorio_telas_noite
        show co_qualidade neutral at corp_pos(900, 0.62)
        with corte_de_plano
        $ cam25_foco(0.40, y=0.32, z=1.12, t=2.0)
        "{i}[NOME_CO_QUALIDADE] projeta o registro do ensaio. Logo abaixo da carga, você vê os dois testes de reversão.{/i}"

    $ cam25_sai()

label .abrir:
    menu (tipo="trabalho"):
        "O que você abre no registro do ensaio?"

        "A carga: o que foi rejeitado e por quê." if "carga" not in co_ensaio_dados_vistos:
            $ co_ensaio_dados_vistos.append("carga")
            "{i}Carga, rodada 1 · 200 mil descrições, só INSERT, nenhum UPDATE. Matriz de 2008 a 2012: 4.200 rejeitadas, acento de outro padrão. Matriz de 2013 a 2019: 1.200, aspas coladas do Word. Total: 5.400, os 2,7\%.{/i}"
            "{i}Linha das filiais: 0 rejeitadas em 2.000 lidas. Anotação ao lado: \"amostra; a cópia de produção não trouxe o servidor de Belém\".{/i}"
            if co_ensaio_papel == "rollback":
                co_legado "Belém tinha servidor próprio em 2009, e eu devia ter lembrado de pedir a cópia."
            else:
                co_qualidade "Se os dados dessa filial não vieram na cópia, a gente não testou esse caso. Vou deixar o risco em aberto na RFC."
            jump .abrir

        "A reversão A: restaurar a tabela de antes da carga." if "restauracao" not in co_ensaio_dados_vistos:
            $ co_ensaio_dados_vistos.append("restauracao")
            "{i}Reversão A, restaurar a tabela de antes da carga · 6 minutos. A tabela volta idêntica ao que era. Só que a rotina das 72 h roda a cada hora cheia, na mesma tabela, e gravou 14 linhas enquanto a carga rodava. As 14 sumiram junto.{/i}"
            jump .abrir

        "A reversão B: apagar só as linhas com a marca da carga." if "marca" not in co_ensaio_dados_vistos:
            $ co_ensaio_dados_vistos.append("marca")
            "{i}Reversão B, apagar as linhas com a marca da carga (id_carga E-0618) · 4 minutos. A carga só insere. Ao tirar as linhas marcadas, as 14 da rotina das 72 h continuam lá, com autor \"sistema\".{/i}"
            jump .abrir

        "Já vi o bastante: escolher a reversão da janela." if "restauracao" in co_ensaio_dados_vistos and "marca" in co_ensaio_dados_vistos:
            pass

    if co_ensaio_papel == "rollback":
        co_legado "Qual vai no roteiro da sexta à noite?"
    else:
        co_qualidade "Qual reversão entra no roteiro da janela?"

    menu (tipo="trabalho"):
        "Qual reversão vai no roteiro?"

        "Restaurar a tabela como estava antes da carga.":
            $ co_ensaio_reversao = "restauracao"
            if co_ensaio_papel == "rollback":
                co_legado "É a mais simples. Foi a primeira que eu escrevi também."
            else:
                co_qualidade "Registrado. Mas no ensaio ela apagou 14 linhas da rotina, e na janela esse número pode ser outro."

        "Apagar só as linhas com a marca da carga.":
            $ co_ensaio_reversao = "marca"
            if co_ensaio_papel == "rollback":
                co_legado "Era esse que eu ia escolher. Mas ele só vale porque a carga só insere. Se um dia ela atualizar linha antiga, a marca não basta."
            else:
                co_qualidade "Então entra no roteiro a reversão pela marca id_carga. Ela serve enquanto a carga só inserir linha."

        "Pausar a rotina das 72 h durante a janela e restaurar a tabela.":
            $ co_ensaio_reversao = "pausa"
            if co_ensaio_papel == "rollback":
                co_legado "Funciona, mas alguém tem que lembrar de religar a rotina antes das quatro. Vou anotar como passo sete."
            else:
                co_qualidade "Dá certo, mas é um passo a mais na RFC, e a central fica quatro horas sem o fechamento automático. Eu ajusto a RFC."

    $ co_ensaio_decidido_por = "voce"
    $ advance_minutes(20)
    "{i}A reversão escolhida vai para a seção de plano de volta da RFC.{/i}"
    hide co_legado
    hide co_qualidade
    with dissolve
    return


# Semana 8 · 2h30, depois de decidir o que fazer com a carga que passou do critério de parada.
label co_janela_reversao:
    if co_ensaio_reversao == "marca":
        "{i}Em quatro minutos, as linhas com a marca E-0618 saem da tabela. As nove que a rotina das 72 h gravou à 1h e às 2h continuam lá, com autor \"sistema\".{/i}"
        co_qualidade "Conferi a trilha: nove linhas da rotina, nenhuma a menos."
    elif co_ensaio_reversao == "restauracao":
        "{i}Em seis minutos, a tabela volta ao estado das 23h30. A rotina das 72 h tinha gravado nove linhas depois disso, à 1h e às 2h, e as nove saem junto.{/i}"
        co_qualidade "Conferi a trilha, e são nove fechamentos automáticos sem a linha de quem fechou. Os chamados continuam fechados, mas a trilha não diz por quê."
        co_legado "Deixa comigo. Vou reaplicar a rotina nesses nove chamados e conferir a trilha." id co_janela_reversao_f4b814a3
    elif co_ensaio_reversao == "pausa":
        "{i}A restauração levou seis minutos. Como a rotina estava parada, nenhum fechamento automático sumiu.{/i}"
        co_qualidade "A pausa funcionou. Só que os chamados de senha vão se acumular na fila da central até a rotina rodar às quatro."
    else:
        "{i}Em seis minutos, a tabela de histórico volta ao estado de antes da carga. O resto do Compasso continua no lugar.{/i}"
    return


# Semana 8 · segunda à tarde, na central. O que a equipe observa e o que fica com dono.
label co_acompanhamento_cena:
    if co_ensaio_reversao == "marca":
        co_supervisora "Conferi a trilha de sábado e tá tudo lá, cada linha da madrugada com \"sistema\" e a hora. Dessa vez eu não vou ter que explicar nada em planilha."
    elif co_ensaio_reversao == "restauracao":
        co_supervisora "A trilha de sábado tem um buraco entre 1h e 2h: nove senhas fechadas sem dizer por quem. Em 2021 isso me custou uma semana de planilha. Dessa vez o [NOME_CO_LEGADO] já me mandou a lista."
    elif co_ensaio_reversao == "pausa":
        co_supervisora "Doze chamados de senha passaram das 72 h durante a pausa. Meu pessoal fechou dois na mão, e os outros dez esperaram a rodada das quatro. Foi combinado, eu sei, mas tem custo."

    if co_ensaio_reversao:
        co_qualidade "Vou deixar essas pendências em aberto e anotar quem ficou de resolver cada uma."
        $ _co_itens = co_acompanhamento()
        $ _co_i = 0
        while _co_i < len(_co_itens):
            $ renpy.say(getattr(store, _co_itens[_co_i][0]), __(_co_itens[_co_i][1]))
            $ _co_i += 1
    return


# Semana 8 · opcional, depois do acompanhamento. Sem nota, conquista ou efeito no final.
# A TV da central (piloto 3) é a terceira opção do primeiro menu: as duas primeiras e o laço
# .regra continuam iguais. Na TV, ordem que coincide com uma regra conta como aquela regra.
label co_retrospectiva_fila:
    co_supervisora "Antes de vocês saírem, eu trouxe a fila de sábado de manhã. Quer olhar comigo? É coisa de dez minutos."

    menu (tipo="conversa"):
        "Olhar a fila com [NOME_CO_SUPERVISORA].":
            pass
        "Deixar para outro dia.":
            co_supervisora "Fica anotado. A fila não foge."
            return
        "Montar a manhã na TV da central, trocando os quatro de lugar.":
            $ _co_tv = True

    $ advance_minutes(10)
    $ co_retro_fila_regras = []
    "{i}Sábado, 8h15. Na amostra da fila, quatro chamados e um atendente livre, trinta minutos para cada um.{/i}"
    $ _co_pergunta = _("Qual regra você usaria para chamar o próximo?")
    # Pulando, a TV cai no menu de regras de sempre.
    if getattr(store, "_co_tv", False) and not renpy.is_skipping():
        $ _co_tv = False
        jump .tv
    $ _co_quadro = co_fila_quadro()
    "[_co_quadro]"

label .regra:
    menu (tipo="trabalho"):
        "[_co_pergunta]"

        "Ordem de chegada: quem chegou primeiro é chamado primeiro." if "chegada" not in co_retro_fila_regras:
            $ _co_regra = "chegada"
        "Prioridade, e no empate quem chegou primeiro." if "prioridade" not in co_retro_fila_regras:
            $ _co_regra = "prioridade"
        "Prioridade, e no empate quem tem o prazo mais curto." if "prazo" not in co_retro_fila_regras:
            $ _co_regra = "prazo"
        "Ficar com esta regra." if co_retro_fila_regras:
            jump .fim_fila

    if not co_retro_fila_primeira:
        $ co_retro_fila_primeira = _co_regra
    $ co_retro_fila = _co_regra
    $ co_retro_fila_regras.append(_co_regra)
    $ _co_resultado = co_fila_resultado(_co_regra)
    co_supervisora "[_co_resultado]"
    if _co_regra == "chegada" and co_fila_simular("chegada")["atrasados"]:
        co_solicitante "Quer dizer que a VPN da subestação ficou esperando a impressora? O Wellington ia ficar sem VPN até as 9h45!"
    if len(co_retro_fila_regras) < 3:
        $ _co_pergunta = _("Quer testar outra regra com os mesmos quatro chamados?")
        jump .regra

# TV da central: trocar dois cartões de lugar ou usar um atalho de regra. Amostra, sem chamado real.
label .tv:
    co_supervisora "São quatro chamados e um atendente só. Monta a manhã aí: toca num cartão e depois em outro pra trocar os dois de lugar."
    $ _co_ordem = [c["id"] for c in CO_FILA_CHAMADOS]
    $ _co_edson = False
    window hide

label .tv_laco:
    call screen co_fila_tela(_co_ordem)
    $ _co_acao = _return
    if _co_acao[0] == "voltar":
        window auto
        $ _co_quadro = co_fila_quadro()
        "[_co_quadro]"
        jump .regra
    if _co_acao[0] == "fim":
        $ co_retro_fila_ordem = list(_co_ordem)
        window auto
        if not co_fila_simular_ordem(_co_ordem)["atrasados"]:
            if co_fila_regra_da_ordem(_co_ordem) == "prazo":
                co_supervisora "Agora cabe todo mundo! E repara que a regra é a mesma, só mudou o desempate."
            else:
                co_supervisora "Agora cabe todo mundo."
        jump .fim_fila
    $ _co_ordem = co_fila_aplicar(_co_ordem, _co_acao)
    $ _co_regra = co_fila_regra_da_ordem(_co_ordem)
    if _co_regra:
        if not co_retro_fila_primeira:
            $ co_retro_fila_primeira = _co_regra
        $ co_retro_fila = _co_regra
        if _co_regra not in co_retro_fila_regras:
            $ co_retro_fila_regras.append(_co_regra)
    if not _co_edson and "48303" in co_fila_simular_ordem(_co_ordem)["atrasados"]:
        $ _co_edson = True
        $ _co_fala = co_fila_fala_edson(_co_ordem)
        show screen co_fila_vista(_co_ordem)
        window auto
        co_solicitante "[_co_fala]"
        window hide
        hide screen co_fila_vista
    jump .tv_laco

label .fim_fila:
    $ _co_tv = False
    if co_retro_aula_aplicada("fila"):
        co_supervisora "Você já tinha mexido com desempate na aula. Olha como ele muda a espera nessa fila."
    co_supervisora "Quando dois chamados empatam, qual deles fica esperando? Mesmo que você nem pense nisso, a regra que você escolheu pra fila já decide o desempate."
    $ _co_obs = co_fila_observacao()
    if _co_obs:
        $ _co_novo = co_retro_aplicar("fila", _co_obs, {"desempate": _co_obs}, {"retrospectiva": "fila", "regras": list(co_retro_fila_regras)})
        if _co_novo:
            "{i}Você anota como o desempate mudou a espera na amostra.{/i}"

    $ _co_t = co_triagem_comparar()
    co_supervisora "Tem outra história. A central testou duas sugestões automáticas de triagem numa amostra de oito chamados, e três deles eram urgentes."
    "{i}A sugestão A marcou como urgente só o servidor da diretoria. A sugestão B marcou os três urgentes e mais dois: a newsletter com URGENTE no assunto e o pedido com \"crítico\" na descrição.{/i}"
    co_supervisora "As duas acertaram seis de oito. Só que a A deixou a folha e a VPN na fila normal, e a B deu dois alarmes falsos."

    menu (tipo="trabalho"):
        "Qual sugestão orienta a fila de segunda?"

        "A: não dá alarme falso, mesmo deixando dois urgentes passarem.":
            $ co_retro_triagem = "a"
            co_supervisora "A fila fica limpa, mas a folha e a VPN esperam até alguém abrir. Só serve se tiver gente pra abrir todo chamado."
        "B: pega os três urgentes, e alguém confere os cinco que ela marcou.":
            $ co_retro_triagem = "b"
            co_supervisora "São cinco conferências curtas: dois alarmes falsos descem e três urgentes sobem na hora. A sugestão ajuda a ordenar a fila, mas quem fecha chamado continua sendo gente."
        "Nenhuma: abrir os oito à mão.":
            $ co_retro_triagem = "manual"
            co_supervisora "Assim nada escapa. Em compensação são oito conferências, e a sugestão nem poupou trabalho. Com oito dá certo, com oitocentos não dá."

    if co_retro_aula_aplicada("ia"):
        co_supervisora "Você já tinha comparado os erros na aula. Nessa amostra dá pra ver quem ia ficar esperando."
    $ _co_obs = co_triagem_observacoes(co_retro_triagem)
    $ _co_novo = co_retro_aplicar("ia", _co_obs["tipo_erro"], _co_obs, {"retrospectiva": "ia", "escolha": co_retro_triagem})
    if _co_novo:
        co_supervisora "Essa escolha também entrou no seu caderno, com os dois tipos de erro da amostra."
    return
