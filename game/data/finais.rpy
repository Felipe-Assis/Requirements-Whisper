# Textos e tabelas do desfecho: faixas do ranking, finais de carreira e de vida,
# nomes curtos das decisões e semana de cada ilustração. As contas ficam em
# logic/finais.rpy; as telas, em scripts/mechanics/finais_tela.rpy.

init -1 python:
    # (letra, mínimo de pontos, cor da faixa, frase). Da maior para a menor.
    FINAIS_FAIXAS = (
        ("S+", 95, "#b0467a", _("Quase tudo o que as oito semanas ofereciam passou pelas suas mãos.")),
        ("S", 85, "#a8741c", _("Entrega firme, decisões cuidadosas e gente por perto.")),
        ("A", 70, "#2f7f76", _("Um trabalho sólido, com poucos pontos para rever.")),
        ("B", 55, "#3a64a4", _("Boa parte do caminho está feita, e dá para ver onde continuar.")),
        ("C", 40, "#6b5a86", _("O começo está registrado. Há pontos claros para retomar.")),
        ("D", 0, "#5b6770", _("As oito semanas aconteceram, e muita coisa ainda ficou para descobrir.")),
    )
    FINAIS_LETRAS = tuple(f[0] for f in FINAIS_FAIXAS)

    # Máximo de cada parte. A soma é 100, e o namoro não entra em nenhuma.
    FINAIS_PARTES = (
        ("entrega", 30, _("Entrega do projeto")),
        ("decisoes", 25, _("Decisões")),
        ("notebook", 10, _("Notebook")),
        ("escrita", 5, _("Escrita e planejamento")),
        ("amizades", 15, _("Amizades na equipe")),
        ("vida", 10, _("Vida fora do estágio")),
        ("extras", 5, _("Cenas e jogos extras")),
    )
    FINAIS_ENTREGA_PONTOS = {"consistente": 30, "pendente": 18, "revisao": 8, "nao_avaliado": 0}
    # Soma da amizade da equipe que vale os 15 pontos. A equipe da saúde tem oito
    # pessoas e as outras têm quatro: a mesma meta por pessoa seria inalcançável lá.
    FINAIS_AMIZADE_META = {"saude": 32.0, "startup": 28.0, "corporativo": 28.0}

    FINAIS_CARREIRA = {
        "convite": {"titulo": _("Convite para ficar"), "cg": "equipe",
            "resumo": _("A equipe pediu a sua contratação."), "pista": _("Depende da entrega e do conjunto das oito semanas.")},
        "renovado": {"titulo": _("Proposta de renovação"), "cg": "equipe",
            "resumo": _("A equipe ofereceu mais um período de estágio."), "pista": _("Aparece quando a entrega fica de pé, mesmo com pontos em aberto.")},
        "mentoria": {"titulo": _("Mais um ciclo, com mentoria"), "cg": "despedida",
            "resumo": _("A equipe propôs mais um ciclo com acompanhamento toda semana."), "pista": _("A equipe oferece quando ainda há o que conferir em dupla.")},
        "correcao": {"titulo": _("Despedida com plano de correção"), "cg": "despedida",
            "resumo": _("O estágio termina, e você leva um plano do que corrigir primeiro."), "pista": _("Nem toda despedida vem de mãos vazias.")},
    }
    FINAIS_VIDA = {
        "joice_namoro": {"titulo": _("Com [NOME_JOICE]"), "cg": "joice",
            "resumo": _("Você e [NOME_JOICE] começam o próximo capítulo no mesmo banco da praça."), "pista": _("Começa com um convite pelo celular.")},
        "joice_amizade": {"titulo": _("Amizade com [NOME_JOICE]"), "cg": "joice",
            "resumo": _("Uma amizade com caderno, café e tempo para conversar."), "pista": _("Alguém do campus gosta de companhia para desenhar.")},
        "turma": {"titulo": _("A turma"), "cg": "turma",
            "resumo": _("A mesa ficou pequena para tanta gente."), "pista": _("Favores e amizades enchem uma mesa.")},
        "trabalho": {"titulo": _("Foco no trabalho"), "cg": None,
            "resumo": _("Você dedicou as oito semanas ao projeto e fecha o dia no seu ritmo."), "pista": _("Um caminho mais silencioso, também seu.")},
    }

    # Quem conta o resultado em cada rota e o que diz.
    FINAIS_QUEM = {"saude": "developer_requirements", "startup": "st_mentora", "corporativo": "co_mentora"}
    FINAIS_FALAS = {
        "convite": {
            "saude": (_("Eu queria te contar antes de chegar o e-mail. A equipe pediu pra você ficar!"),
                      _("E não é outro estágio, não. É uma vaga, com o seu nome.")),
            "startup": (_("Levei a sua entrega pro [NOME_ST_CEO] e saí da sala com uma vaga pra você."),
                        _("Vaga mesmo, viu? Não é estágio. Bora conversar?")),
            "corporativo": (_("A sua contratação passou por todas as aprovações. Aqui isso dá três formulários, e eu preenchi os três."),
                            _("Queremos você na equipe do Compasso.")),
        },
        "renovado": {
            "saude": (_("O estágio pode continuar por mais um período, se você quiser."),
                      _("A gente já se acertou trabalhando junto, e ainda tem coisa boa pra conferir.")),
            "startup": (_("A gente quer renovar seu estágio! A próxima versão sai em dois meses."),
                        _("E eu quero você na conversa com a [NOME_ST_ESTUDANTE] desde o primeiro dia.")),
            "corporativo": (_("A renovação está aprovada, se você quiser ficar. O [NOME_CO_LEGADO] pediu para avisar que ainda faltam causos."),
                            _("E eu aviso que trabalho ainda tem bastante.")),
        },
        "mentoria": {
            "saude": (_("Pedi mais um ciclo com você, e dessa vez eu fico do seu lado na bancada."),
                      _("A gente só vai terminar o que ficou pela metade, ninguém vai começar de novo.")),
            "startup": (_("Tenho uma proposta: mais um ciclo, e eu vou junto nos testes."),
                        _("A gente pega o que ficou em aberto e roda até você conseguir me explicar sem olhar no caderno.")),
            "corporativo": (_("Vamos fazer mais um ciclo, com uma hora de mentoria toda semana."),
                            _("O que ficou pendente está anotado. Falta a gente sentar junto.")),
        },
        "correcao": {
            "saude": (_("O seu período termina aqui, e eu não vou fingir que ficou tudo pronto."),
                      _("Eu escrevi o que corrigir primeiro, leva com você. E se travar, me escreve.")),
            "startup": (_("Hoje a gente se despede, mas não some, tá?"),
                        _("Anotei o que tem pra corrigir, em ordem. Se você refizer o primeiro item, eu quero ver.")),
            "corporativo": (_("O seu estágio termina hoje, e o plano de correção vai com você."),
                            _("Está escrito o que falhou, como repetir e quem procurar. A gente trata assim qualquer chamado.")),
        },
    }
    FINAIS_RESPOSTAS = {
        "sim": {"saude": _("Que bom! Então hoje eu nem preciso me despedir. Até segunda!"),
                "startup": _("Fechado! Vou contar pro [NOME_ST_MOBILE] antes que ele adivinhe."),
                "corporativo": _("Ótimo! Vou registrar, mas de boca já está valendo.")},
        "pensar": {"saude": _("Claro. Pensa com calma no fim de semana."),
                   "startup": _("Justo. Me responde quando tiver certeza, sem pressa."),
                   "corporativo": _("Prefiro assim. Resposta rápida demais me dá trabalho depois.")},
        "guardar": {"saude": _("Obrigada pela companhia. As suas perguntas me ajudaram também."),
                    "startup": _("Obrigada por ficar até o fim! Muita gente some antes da parte difícil."),
                    "corporativo": _("Obrigada pelo trabalho. O que você registrou fica aqui e vai ser usado.")},
        "comecar": {"saude": _("Pelo caso que mais assusta. Roda uma vez, anota o que aconteceu e só depois mexe."),
                    "startup": _("Pelo primeiro da lista. Muda uma coisa só, testa, e aí vai pro segundo."),
                    "corporativo": _("Pelo que pode machucar alguém. O resto tem fila e aguenta esperar.")},
    }

    # Frases nominais com artigo: entram em "uma delas foi {decisão}".
    FINAIS_DECISOES = {
        "saude_d6_abertura": _("a primeira pergunta da entrevista com as médicas"),
        "saude_d6_ambiguidade": _("o pedido de um “cadastro mais prático”"),
        "saude_d7_carga_tabagica": _("a classificação da carga tabágica"),
        "saude_d7_desempenho": _("a classificação do tempo para abrir o prontuário"),
        "saude_d7_tela_verde": _("o pedido da tela verde"),
        "saude_d12_had": _("a revisão do requisito da escala HAD"),
        "saude_d12_substancias": _("a revisão do cadastro de outras substâncias"),
        "saude_d12_fagerstrom": _("a revisão do teste de Fagerström"),
        "saude_d12_desempenho": _("a revisão do requisito de desempenho"),
        "saude_negociacao_escopo": _("a negociação do escopo com a equipe clínica"),
        "saude_plano": _("a ordem das tarefas da entrega"),
        "saude_d18_recusa": _("a ficha recusada que não podia deixar rastro"),
        "sa_ia_ok_hoje": _("o que fazer com os resumos de IA naquele mesmo dia"),
        "sa_ia_ok_requisito": _("o requisito dos resumos feitos por IA"),
        "sa_ia_conferir": _("a conferência do resumo feito por IA"),
        "st_d02_mvp": _("a conversa sobre o que é um MVP"),
        "st_d04_roteiro": _("o roteiro da entrevista"),
        "st_d05_episodio": _("a primeira pergunta para a [NOME_ST_ESTUDANTE]"),
        "st_d05_ambiguidade": _("a palavra “fácil” na entrevista"),
        "st_d05_conflito": _("o conflito entre os dois pedidos da entrevista"),
        "st_d06_funcional": _("a classificação do pedido de excluir gasto"),
        "st_d06_nao_funcional": _("a classificação da lista rápida no 4G"),
        "st_d06_ideia": _("a ideia de importar gastos do banco"),
        "st_d09_historia": _("a história que foi para o quadro"),
        "st_d09_criterio": _("o critério de aceitação do cartão"),
        "st_d09_limite": _("o caso limite que a [NOME_ST_ESTUDANTE] encontrou"),
        "st_d11_ambiguo": _("o requisito do alerta de “gastar muito”"),
        "st_d11_ausente": _("o que faltava no cartão de segunda"),
        "st_d11_inconsistente": _("a contradição sobre os gastos excluídos"),
        "st_d13_acordo": _("o acordo sobre a importação do banco"),
        "st_d13_idempotencia": _("o lançamento repetido quando o sinal cai"),
        "st_d13_valor": _("o jeito de guardar valores em dinheiro"),
        "st_d15_plano": _("o plano da versão 1.0"),
        "st_d15_riscos": _("a lista de riscos da equipe"),
        "st_d15_metrica": _("a métrica levada para a reunião"),
        "st_d16_abordagem": _("o primeiro passo na codificação"),
        "st_d16_reserva": _("a cópia de reserva antes de excluir"),
        "st_d16_review": _("a revisão do código"),
        "st_d17_carga": _("o teste do pico de acessos"),
        "st_d17_token": _("o lugar de guardar o token do banco"),
        "st_d17_exclusao": _("a exclusão dos dados da conta"),
        "st_d18_rollout": _("a liberação da versão em etapas"),
        "st_vc_ok_lista": _("a lista de alunos aberta na página do [NOME_ST_CEO]"),
        "st_vc_ok_codigo": _("o que aproveitar das duas noites de código"),
        "st_vc_trava": _("a trava da lista no celular"),
        "co_ok_manutencao": _("o primeiro passo com o sistema antigo"),
        "co_ok_fontes": _("onde buscar as regras do SGC"),
        "co_ok_episodio": _("a primeira pergunta da entrevista"),
        "co_ok_ambiguidade": _("o pedido de “acompanhar fácil”"),
        "co_ok_conflito": _("o conflito de pedidos na entrevista"),
        "co_ok_class_nf": _("a classificação do tempo de resposta"),
        "co_ok_class_restricao": _("a classificação da restrição do CAB"),
        "co_ok_criterio": _("o critério de aceitação da história"),
        "co_ok_caso_limite": _("o chamado resolvido sem solução escrita"),
        "co_ok_insp_ausente": _("o que faltava no requisito de reabertura"),
        "co_ok_insp_ambiguo": _("a palavra “rápida” na inspeção"),
        "co_ok_insp_inconsistente": _("a contradição com a RN-07"),
        "co_ok_arquitetura": _("a estratégia de troca do SGC"),
        "co_ok_auditoria": _("a trilha de auditoria"),
        "co_ok_cab": _("a apresentação ao CAB"),
        "co_ok_risco": _("o risco dos acentos na carga"),
        "co_inc_conter": _("a contenção do incidente"),
        "co_inc_ok_avisar": _("o aviso durante o incidente"),
        "co_inc_ok_regra": _("a regra para a troca de senha de madrugada"),
        "co_ok_abordagem": _("o primeiro passo na codificação"),
        "co_ok_review": _("a revisão do pull request"),
        "co_ok_rbac": _("os testes de perfil"),
        "co_ok_regressao": _("a lista de testes de regressão"),
        "co_ok_janela": _("o critério de parada na janela de sábado"),
    }

    # Ilustrações que entram na retrospectiva: (semana, legenda, prioridade).
    # As de favor usam o título do favor e a semana em que ele terminou.
    FINAIS_FOTOS = {
        "t1": (1, _("A manhã em que tudo começou"), 1),
        "s1": (1, _("O primeiro dia no prédio da equipe"), 0),
        "s4": (4, _("O aniversário surpresa"), 0),
        "s6": (8, _("A avaliação final"), 0),
        "u1": (1, _("A chegada ao casarão"), 0),
        "u2": (2, _("A entrevista com estudantes"), 0),
        "u6": (6, _("As duas noites do [NOME_ST_CEO]"), 0),
        "u5": (8, _("O lançamento"), 0),
        "st_vinicius_palco": (8, _("[NOME_ST_CEO] no palco"), 2),
        "c1": (1, _("O SGC na primeira manhã"), 0),
        "c2": (4, _("A comemoração da equipe"), 0),
        "c4": (6, _("A manhã do incidente"), 0),
        "c3": (8, _("A implantação"), 0),
        "j6_campus": (1, _("[NOME_JOICE], na mesa do campus"), 1),
        "j7_casual_preto": (2, _("Um café com [NOME_JOICE]"), 1),
        "j8_chuva": (5, _("Chuva na casa de [NOME_JOICE]"), 1),
        "j9_casa": (6, _("Os desenhos espalhados"), 1),
        "j9_casa_noite": (6, _("Os desenhos espalhados"), 1),
        "j11": (6, _("O cartaz da sopa"), 1),
        "j11_rafa": (6, _("O cartaz da sopa"), 1),
        "j11_lia": (6, _("O cartaz da sopa"), 1),
        "j11_rafa_lia": (6, _("O cartaz da sopa"), 1),
        "j10_praia": (7, _("O passeio com [NOME_JOICE]"), 1),
        "encontro_sonia": (7, _("Uma conversa com [NOME_SAUDE_NPC_RECEPCAO]"), 2),
        "j5_casa": (8, _("A comemoração com [NOME_JOICE]"), 1),
        "j5_campus": (8, _("A comemoração com [NOME_JOICE]"), 1),
    }
    FINAIS_FOTOS_FAVOR = {"j1_seco": "jardim_joice", "j1_chuva": "jardim_joice", "j2_orla": "foto_joice",
        "j2_cafe": "foto_joice", "j2_cafe_noite": "foto_joice", "j3": "concurso_joice",
        "j2_cafe_seco": "foto_joice", "j2_cafe_seco_noite": "foto_joice",
        "copa_aterro_revisao": "copa_aterro", "copa_aterro_revisao_noite": "copa_aterro",
        "favor_conta_sopa_joice": "conta_sopa", "favor_conta_sopa_joice_noite": "conta_sopa"}
