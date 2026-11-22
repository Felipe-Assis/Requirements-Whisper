# co_cartao_chamado.rpy
# Cartões de leitura do chamado 48213 nas semanas 3 e 6 (co_09 e co_16), no lugar do PNG
# antigo, que mostrava outra solicitante e um estado fora de fase. Tudo aqui só lê: as
# funções trabalham em cópias e não gravam na bancada, no relógio, em notas ou registros.

init python:
    def _co_cartao_base():
        return co_farol_dados_iniciais()["48213"]

    def _co_cartao_descricao():
        texto = store.co_farol_descricao
        if isinstance(texto, str) and texto.strip():
            return texto
        return "VPN configurada; confira a conexão na subestação."

    def co_cartao_prototipo():
        """Semana 3: o protótipo do Kauã, com o 48213 já resolvido como exemplo de tela."""
        regs, _r = co_farol_executar(co_farol_dados_iniciais(), "48213",
                                     "VPN configurada; confira a conexão na subestação.", "atomico")
        return {"registro": regs["48213"], "fonte": "exemplo", "teste": None}

    def co_cartao_homologacao():
        """Semana 6, revisão do pull request: o 48213 como ficou na última rodada da bancada.
        Sem rodada guardada (save antigo ou bancada pulada), mostra o chamado inicial."""
        amostra = store.co_farol_amostra or {}
        registro = copy.deepcopy(amostra.get("48213") or _co_cartao_base())
        return {"registro": registro, "fonte": "amostra" if amostra.get("48213") else "inicial", "teste": None}

    def co_cartao_corrigido():
        """Semana 6, fim da tarde: a regra já está no servidor. O 48213 resolve com solução e um
        chamado de teste com três espaços é recusado. Calculado com a regra publicada, sem
        depender do que a bancada guardou."""
        regs, _r = co_farol_executar(co_farol_dados_iniciais(), "48213", _co_cartao_descricao(), "atomico")
        teste = dict(_co_cartao_base(), titulo="Chamado de teste")
        depois, resposta = co_farol_executar({"teste": teste}, "teste", "   ", "atomico")
        return {"registro": regs["48213"], "fonte": "corrigido",
                "teste": {"resposta": resposta, "estado": depois["teste"]["estado_publico"]}}
