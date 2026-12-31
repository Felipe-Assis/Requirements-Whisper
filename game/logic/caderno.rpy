# O que o notebook acrescenta aos registros: quem ensinou, a exceção que a pessoa
# encontrou e onde ela parou. São consultas: abrir uma página não muda a partida.

init -1 python:
    # O dict do próprio Python não volta com o rollback: o notebook reabre onde a pessoa parou.
    from builtins import dict as _notebook_dict

default rw_notebook_lugar = _notebook_dict()

init python:
    # Registro: contato que ensinou, a fala e a frase do registro em destaque (posição, desde 0).
    # Toda fala é ouvida antes do registro, qualquer que seja a escolha (suíte evo_notebook_rotas).
    CADERNO_FONTES = {
        "saude_reg_ciclo": ("developer_quality", _("E pra testar, eu preciso saber o que esperar. Se o requisito ou a especificação ficar vago, como é que eu confiro?"), 0),
        "saude_reg_entrevista": ("doutora_2", _("Perdi tudo! Aí tive que perguntar tudo de novo pra ele, coitado, com a sala de espera cheia!"), 1),
        "saude_reg_classificacao": ("developer_quality", _("Não funcional é como ele se comporta: se é rápido, se é seguro, se é fácil de usar."), 1),
        "saude_reg_casos_uso": ("developer_requirements", _("Às vezes a gente escreve pensando num caminho só e nem percebe."), 1),
        "saude_reg_inspecao": ("developer_requirements", _("O que ficou sem resposta? O que dá pra ler de dois jeitos?"), 0),
        "saude_reg_arquitetura": ("developer_coding", _("Cada escolha dessas é mais uma coisa pra monitorar e pra integrar."), 0),
        "saude_reg_testes": ("developer_quality", _("Antes de dar o ok, vamos ver o que aconteceu em cada teste."), 0),
        "saude_reg_implantacao": ("developer_quality", _("E anotando tudo, que depois ninguém lembra o que fez."), 0),
        "st_reg_mvp": ("st_techlead", _("Então não é porque a gente chama de MVP que vai pular etapa. Vai ter todas, cada uma num tamanho que a gente dá conta."), 2),
        "st_reg_elicitacao": ("st_estudante", _("Égua! Eu achei que tinha perdido dinheiro!"), 1),
        "st_reg_tipos": ("st_mentora", _("De um lado tá o que é necessidade confirmada, do outro o que ainda é aposta."), 1),
        "st_reg_criterio": ("st_mentora", _("É com eles que a Lorena vai dizer se o cartão ficou pronto."), 1),
        "st_reg_inspecao": ("st_techlead", _("Veja bem: dado que você não guarda não vaza."), -1),
        "st_reg_mudanca": ("st_mentora", _("Vou escrever no documento quem pediu, o que a gente combinou e por quê, que daqui a um mês ninguém mais lembra dessa conversa."), 0),
        "st_reg_metricas": ("st_qualidade", _("Primeiro: um cartão só tá pronto se o teste do caso limite passou."), 2),
        "st_reg_lgpd": ("st_techlead", _("O app manda ela pro próprio banco, e é lá que ela autoriza o que vai compartilhar, pra quê e por quanto tempo."), 1),
        "co_reg_manutencao": ("co_qualidade", _("Se for aprovada, a mudança entra numa janela, um horário combinado."), 2),
        "co_reg_legado": ("co_legado", _("Funcionou. E ninguém registrou. Nem eu."), 1),
        "co_reg_elicitacao": ("co_solicitante", _("Então, se a pessoa vê o que foi feito, ela não liga."), 1),
        "co_reg_classificacao": ("co_qualidade", _("E se está registrado sem tipo, vai acontecer errado."), 2),
        "co_reg_criterio": ("co_dev", _("Pera, e se o atendente tentar resolver sem escrever nada?"), 1),
        "co_reg_inspecao": ("co_supervisora", _("A rotina fica. Sem ela minha fila de senha explode."), 1),
        "co_reg_transicao": ("co_mentora", _("Mostra o impacto, combina a prioridade e registra o acordo."), -1),
        "co_reg_verificacao": ("co_qualidade", _("Sem o registro, como eu vou conferir?"), 1),
    }

    # Lição de cada semana encerrada: o que aconteceu, a regra e o que ficou em aberto.
    CADERNO_SEMANAS = {
        "saude": (
            (_("Você conheceu a equipe do ByeByeFumo e as seis etapas do projeto."),
             _("Uma etapa depende da outra. O erro do começo reaparece lá na frente."),
             _("O roteiro da entrevista ainda está em branco.")),
            (_("[NOME_DOUTORA_2] contou que perdeu um histórico inteiro no meio do plantão."),
             _("Peça um caso que aconteceu. Ele mostra com quem foi, onde foi e o que se perdeu."),
             _("[NOME_DOUTORA_1] quer relatórios e [NOME_DOUTORA_2] quer avisos. Falta combinar o que vem primeiro.")),
            (_("O documento passou a dizer o que fazer com uma pontuação 11 na escala de Fagerström: recusar."),
             _("Um critério de aceitação inclui os valores de fronteira e o valor inválido."),
             _("O critério está escrito, mas o teste ainda não rodou.")),
            (_("A equipe escolheu a arquitetura e ainda deu conta da festa do [NOME_DEVELOPER_SECURITY]."),
             _("Toda arquitetura tem um lado ruim. Anote qual é e por que a equipe escolheu assim."),
             _("A integração com o Adeus Cigarro depende de autorização, e ninguém da equipe conhece a API.")),
            (_("Nem tudo cabia na primeira entrega. A equipe escolheu dois itens e fechou o cronograma."),
             _("Decidir o que vem primeiro conta tanto quanto programar."),
             _("Falta começar o código do cadastro de pacientes.")),
            (_("O cadastro de pacientes já tem código."),
             _("Teste cada parte assim que ela ficar pronta. Duas pessoas olhando acham mais erros que uma."),
             _("Falta tentar quebrar o sistema antes que alguém de fora tente.")),
            (_("A equipe conferiu o resultado de cada teste e somou os pontos de segurança."),
             _("Teste de acesso é tentar abrir o que aquele perfil não pode ver."),
             _("O sistema ainda não foi para o ar.")),
            (_("O ByeByeFumo foi ao ar depois que o cadastro de mais de mil pacientes passou no teste."),
             _("Se o teste final falha, segure a publicação, ache a causa e repita."),
             _("Falta ver o sistema na rotina do ambulatório.")),
        ),
        "startup": (
            (_("Você lançou um lanche de R$ 7 no ônibus. Ele apareceu duas vezes, e não havia como apagar."),
             _("Um MVP é pequeno no escopo, nunca na qualidade."),
             _("Ninguém sabe ainda por que o gasto aparece repetido.")),
            (_("Bia contou que almoçou uma vez, o app contou duas, e ela ficou três dias sem usar."),
             _("Pergunte o que aconteceu, não o que a pessoa quer."),
             _("Bia ainda confere no caderno tudo o que lança no app.")),
            (_("Excluir um gasto virou uma história com critério e caso limite."),
             _("Um bom critério diz a situação, a ação e um resultado que dá para conferir."),
             _("[NOME_ST_TECHLEAD] foi procurar o seu lanche nos registros do servidor. Ainda não disse o que achou.")),
            (_("A equipe achou a causa: o app mandava de novo, e o servidor contava outro gasto."),
             _("Pedido novo no meio do caminho se negocia. Mostre o que vai atrasar e registre o acordo."),
             _("A importação bancária ainda precisa ser investigada.")),
            (_("Os downloads foram para o slide pequeno. O grande ficou para a retenção."),
             _("Uma boa métrica mostra se a pessoa voltou e se confiou no total."),
             _("A revisão das lojas pode levar dias, e isso não depende da equipe.")),
            (_("O gasto repetido acabou nos testes: a rede caiu, voltou, e apareceu um café só."),
             _("Teste primeiro, mudança pequena e revisão com motivo."),
             _("Ninguém sabe ainda se o app aguenta os calouros todos de uma vez.")),
            (_("Bia perguntou se apagar a conta apaga mesmo os gastos. A resposta é sim, em até 15 dias."),
             _("Guarde pouco, proteja bem e apague quando a pessoa pedir."),
             _("A versão 1.0 foi para as lojas e espera a aprovação.")),
            (_("Bia contou no palco que lançou o bandejão no túnel, e ele apareceu uma vez só."),
             _("O ciclo só termina quando a equipe mede se as pessoas voltam."),
             _("Falta saber quantos dos calouros vão continuar usando.")),
        ),
        "corporativo": (
            (_("[NOME_CO_LEGADO] contou por que a reescrita do SGC em 2016 foi cancelada depois de catorze meses."),
             _("Em sistema antigo, primeiro conheça o que existe. Depois proteja com testes, e só então mude."),
             _("Ninguém sabe quantas regras do SGC estão fora dos documentos.")),
            (_("[NOME_CO_SOLICITANTE] ligou três vezes pelo mesmo chamado. Na terceira, já estava resolvido, e ninguém tinha escrito como."),
             _("Quando dois pedidos brigam, procure um dado que os dois lados aceitem."),
             _("O aviso pelo WhatsApp resolve uma necessidade real, mas ninguém sabe quanto custa.")),
            (_("Duas regras brigaram: a descrição obrigatória e a rotina das 72 h. [NOME_CO_SUPERVISORA] decidiu a exceção."),
             _("Conflito entre regras se resolve com quem é dono delas."),
             _("[NOME_CO_DEV] vai passar o fim de semana desenhando um sistema novo.")),
            (_("A equipe decidiu crescer ao lado do SGC, uma função por vez."),
             _("Trilha de auditoria só recebe linha nova. Ninguém altera e ninguém apaga."),
             _("[NOME_CO_LEGADO] se aposenta em março, e metade das rotinas noturnas do SGC não está em documento nenhum.")),
            (_("O ensaio está feito e a RFC está escrita."),
             _("Uma boa mudança tem plano de ida e plano de volta."),
             _("Quem decide é o CAB, na quinta da semana 7.")),
            (_("Um chamado sem descrição já não é resolvido, e a rotina das 72 h passou a escrever o motivo."),
             _("Em sistema antigo, primeiro teste o que o código faz hoje. Depois mexa."),
             _("Falta ver o que acontece quando alguém entra com o perfil errado.")),
            (_("Uma senha de 2012 saiu do repositório, foi para o cofre e foi trocada."),
             _("Teste de permissão se faz pelo lado do não."),
             _("Falta a janela, no sábado, da meia-noite às quatro. O CAB já autorizou.")),
            (_("O Compasso foi ao ar ao lado do SGC, dentro da janela."),
             _("A implantação não encerra o ciclo. Ela abre a próxima conversa."),
             _("A carga das descrições antigas ficou para outra janela.")),
        ),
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

    # Exceção de um registro: como saber que a pessoa já a encontrou, o texto, quem contou e a semana.
    CADERNO_EXCECOES = {
        "saude_reg_casos_uso": (lambda: "saude_p_cpf" in store.pistas_usadas,
            _("Paciente sem documento: entra um cadastro provisório, com nome, data de nascimento e nome da mãe. O CPF fica pendente."),
            # Sem semana: quem não contou na semana 3 confirma o cadastro provisório na bancada, na 6.
            "developer_requirements", None),
        "saude_reg_arquitetura": (lambda: bool(store.joseph_relato),
            _("Peça pronta também falha: a partir das 21h, a biblioteca de datas mostrava o dia seguinte."),
            "developer_coding", 4),
        "st_reg_criterio": (lambda: "st_reg_mudanca" in store.registros,
            _("O gasto excluído some da lista, mas a data da exclusão fica no servidor. Sem ela, um envio atrasado traria o almoço de volta."),
            "st_techlead", 4),
        "st_reg_lgpd": (lambda: "st_reg_lgpd" in store.registros,
            _("Os registros de acesso ficam guardados mesmo depois que a pessoa apaga a conta. É a lei que manda."),
            "st_techlead", 7),
        "co_reg_manutencao": (lambda: "co_reg_verificacao" in store.registros,
            _("Mudança padrão já nasce aprovada e não espera o CAB. Foi assim com a troca da senha antiga."),
            "co_qualidade", 7),
        "co_reg_criterio": (lambda: "co_reg_inspecao" in store.registros,
            _("Chamado de senha sem resposta: a rotina das 72 h fecha sozinha e escreve uma descrição padrão."),
            "co_supervisora", 3),
        "co_reg_legado": (lambda: "co_p_norte" in store.pistas,
            _("Chamado de Manaus: a rotina das 72 h grava a hora de Brasília, e o relatório mostra 73."),
            "co_legado", None),
    }

    # "No relatório das filiais do Norte... 73 horas", em co_16_codificacao.
    CADERNO_FALA_FUSO = "co_16_codificacao_8967052a"

    def caderno_excecao(registro_id):
        """None: este registro não tem a pergunta. Dict vazio: ainda não sei."""
        if registro_id not in CADERNO_EXCECOES:
            return None
        contada, texto, contato, semana = CADERNO_EXCECOES[registro_id]
        if contada():
            # O prazo da lei só é dito a quem erra a primeira resposta.
            if registro_id == "st_reg_lgpd" and store.aprendizagem.get("st_d17_exclusao") is False:
                texto = _("Os registros de acesso ficam guardados por seis meses, mesmo depois que a pessoa apaga a conta. É a lei que manda.")
            return {"texto": texto, "contato": contato, "semana": semana}
        # Quem não ouviu o causo do Jorge encontra a mesma diferença no teste da semana 6. A fala que
        # conta isso está no Histórico até a saída da bancada, que preenche o nome da mudança.
        if registro_id == "co_reg_legado" and (getattr(store, "co_av_mudanca", None)
                or any(getattr(h, "rw_fala", None) == CADERNO_FALA_FUSO for h in store._history_list)):
            return {"texto": texto, "contato": "co_dev", "semana": 6}
        return {}

    def caderno_semanas():
        """Semanas já encerradas, da mais nova para a mais antiga."""
        if not notebook_projeto_escolhido():
            return []
        # agenda_semana_atual só muda no fim da última cena da semana.
        ultima = retomada_contexto()["semana_concluida"] or store.agenda_semana_atual - 1
        return list(range(ultima, 0, -1))

    def caderno_licao(semana):
        rota = current_route()
        aconteceu, regra, aberto = CADERNO_SEMANAS[rota][semana - 1]
        registros = [r["title"] for r, s in zip(route_records(rota), SEMANAS_REGISTROS[rota])
                     if s == semana and r["id"] in store.registros]
        return {"aconteceu": aconteceu, "regra": regra, "aberto": aberto, "registros": registros}

    def caderno_semana_titulo(semana):
        trabalho = AGENDA_SEMANA_TRABALHO.get(current_route(), {}).get(semana) or _("chegada ao estágio")
        return __("Semana {n}, {trabalho}").format(n=semana, trabalho=__(trabalho))
