# O que o notebook acrescenta aos registros: quem ensinou e onde a pessoa parou.
# São consultas: abrir uma página não muda a partida.

init -1 python:
    # O dict do próprio Python não volta com o rollback: o notebook reabre onde a pessoa parou.
    from builtins import dict as _notebook_dict

default rw_notebook_lugar = _notebook_dict()

init python:
    # Registro: contato que ensinou, a fala e a frase do registro em destaque (posição, desde 0).
    # As falas estão no roteiro da cena em que o registro nasce (caso citacoes_saem_do_roteiro).
    CADERNO_FONTES = {
        "saude_reg_ciclo": ("developer_quality", _("Se o requisito ou a especificação ficar vago, como é que eu confiro?"), 1),
        "saude_reg_entrevista": ("doutora_2", _("Perdi tudo. Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia."), 1),
        "saude_reg_classificacao": ("developer_quality", _("Não funcional é como ele se comporta: se é rápido, se é seguro, se é fácil de usar."), 1),
        "saude_reg_casos_uso": ("developer_requirements", _("Às vezes a gente escreve pensando num caminho só e nem percebe."), 1),
        "saude_reg_inspecao": ("developer_requirements", _("O que ficou sem resposta? O que dá pra ler de dois jeitos?"), 0),
        "saude_reg_arquitetura": ("developer_coding", _("Eu quero saber onde vai doer e deixar anotado por que a gente escolheu."), 1),
        "saude_reg_testes": ("developer_quality", _("Antes de dar o ok, vamos ver o que aconteceu em cada teste."), 0),
        "saude_reg_implantacao": ("developer_quality", _("E anotando tudo, que depois ninguém lembra o que fez."), 0),
        "st_reg_mvp": ("st_techlead", _("MVP não é desculpa pra pular etapa. A gente faz todas, só que menores."), 2),
        "st_reg_elicitacao": ("st_estudante", _("Égua, eu achei que tinha perdido dinheiro!"), 1),
        "st_reg_tipos": ("st_mentora", _("De um lado tá o que é necessidade confirmada, do outro o que ainda é aposta."), 1),
        "st_reg_criterio": ("st_mobile", _("Pergunta chata, mas alguém tem que fazer: e se ela excluir sem internet?"), 1),
        "st_reg_inspecao": ("st_techlead", _("Veja bem: dado que você não guarda não vaza."), -1),
        "st_reg_mudanca": ("st_mentora", _("Vou escrever no documento quem pediu, o que a gente combinou e por quê, que daqui a um mês ninguém mais lembra dessa conversa."), 0),
        "st_reg_metricas": ("st_qualidade", _("Primeiro: um cartão só tá pronto se o teste do caso limite passou."), 2),
        "st_reg_lgpd": ("st_techlead", _("O app manda ela pro próprio banco, e é lá que ela autoriza o que vai compartilhar, pra quê e por quanto tempo."), 1),
        "co_reg_manutencao": ("co_mentora", _("Quem usa o sistema sabe de coisa que ninguém nunca escreveu."), 2),
        "co_reg_legado": ("co_legado", _("Funcionou. E ninguém registrou. Nem eu."), 1),
        "co_reg_elicitacao": ("co_solicitante", _("Então, se a pessoa vê o que foi feito, ela não liga."), 1),
        "co_reg_classificacao": ("co_qualidade", _("E se está registrado sem tipo, vai acontecer errado."), 2),
        "co_reg_criterio": ("co_dev", _("Pera, e se o atendente tentar resolver sem escrever nada?"), 1),
        "co_reg_inspecao": ("co_supervisora", _("A rotina fica. Sem ela minha fila de senha explode."), 1),
        "co_reg_transicao": ("co_qualidade", _("Ninguém altera e ninguém apaga. Se tiver erro, corrige com uma linha nova."), -1),
        "co_reg_verificacao": ("co_qualidade", _("Sem o registro, como eu vou conferir?"), 1),
    }

    def caderno_registro(rec):
        """Texto com a frase em destaque e a autoria de um registro."""
        import re
        contato, fala, posicao = CADERNO_FONTES[rec["id"]]
        # O texto já vem traduzido: a posição da frase vale nos dois idiomas.
        frases = re.split(r'(?<=[.!?]) (?=[A-ZÀ-Ý"“])', __(rec["text"]))
        marcada = len(frases) - 1 if posicao < 0 else min(posicao, len(frases) - 1)
        rota = current_route()
        semana = dict(zip((r["id"] for r in route_records(rota)), SEMANAS_REGISTROS[rota]))[rec["id"]]
        return {"frases": frases, "marcada": marcada, "contato": contato, "fala": fala, "semana": semana}
