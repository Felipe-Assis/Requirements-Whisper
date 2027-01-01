# A correspondência lê fatos do roteiro; abrir o notebook não cria entregas.
default notebook_mensagens_lidas = set()
default sa_checklist_disponivel = False
default st_checklist_disponivel = False
default co_checklist_disponivel = False
default sa_revisao_documentos = set()
default anotacoes_disponiveis = set()

init python:
    def sa_checklist_documento():
        return {"id": "sa_doc_checklist_inspecao", "rota": "saude",
            "titulo": _("ByeByeFumo · checklist de inspeção"),
            "origem": _("Revisão de requisitos"), "estado": _("Material de consulta"),
            "corpo": _("Perguntas para examinar cada requisito:"),
            "linhas": [
                (_("Informação ausente"), _("Alguma informação importante está ausente?")),
                (_("Ambiguidade"), _("Existe dupla interpretação?")),
                (_("Consistência"), _("Alguma regra é inconsistente ou contraditória?")),
                (_("Contexto"), _("Algum detalhe foge do contexto ou da linguagem do usuário?")),
                (_("Teste"), _("O requisito é testável, específico e mensurável?")),
            ],
            "limite": _("A consulta não registra uma resposta nem comprova aprendizagem.")}

    def checklist_outra_rota(rota):
        if rota == "startup":
            titulo, perguntas = _("GranaGo · checklist de inspeção"), [
                _("Falta alguma coisa?"), _("Dá para entender de dois jeitos?"),
                _("Contradiz outra regra?"), _("Dá para testar?")]
        else:
            titulo, perguntas = _("Compasso · checklist de inspeção"), [
                _("Falta alguma coisa?"), _("Tem duas leituras?"),
                _("Briga com outra regra?"), _("É estranho ao contexto?"),
                _("Dá para testar?")]
        return {"id": ("st" if rota == "startup" else "co") + "_doc_checklist_inspecao",
            "rota": rota, "titulo": titulo, "origem": _("Revisão de requisitos"),
            "estado": _("Material de consulta"), "corpo": _("Perguntas para examinar cada requisito:"),
            "linhas": [(str(i + 1), pergunta) for i, pergunta in enumerate(perguntas)],
            "limite": _("A consulta não registra uma resposta nem comprova aprendizagem.")}

    def sa_revisao_documento(doc_id):
        textos = {
            "sa_doc_revisao_rf01": (_("ByeByeFumo · RF01: Cadastro de paciente"), _("O sistema deve permitir o cadastro do paciente conforme a seção de Identificação do formulário de história clínica.\n\nCritério de aceitação: Cadastro validado e paciente exibido imediatamente na listagem, com todos os campos obrigatórios destacados e verificados.")),
            "sa_doc_revisao_rf08a": (_("ByeByeFumo · RF08A: Dependência tabágica"), _("O sistema deve permitir o cálculo automático da dependência tabágica do paciente com base na escala de Fagerström. Para informar a dependência tabágica, considerar pontuações: entre 0 e 2 == Muito baixa; 3 e 4 Baixa; 5 == Média; 6 e 7 == Elevada; entre 8 e 10 == Muito Elevada.")),
            "sa_doc_revisao_dr01": (_("ByeByeFumo · DR01: Desempenho"), _("O sistema deve garantir que o tempo de resposta para carregamento completo das interfaces de cadastro de paciente e consulta ao prontuário clínico seja inferior a 2 segundos, em pelo menos 95% das requisições realizadas sob carga normal (até 100 usuários simultâneos), em ambiente de produção.")),
        }
        titulo, corpo = textos[doc_id]
        return {"id": doc_id, "rota": "saude", "titulo": titulo,
            "origem": _("Revisão de requisitos"), "estado": _("Texto em análise"), "corpo": corpo,
            "linhas": [], "limite": _("A consulta não registra uma resposta nem comprova aprendizagem.")}

    def sa_material_estudos(doc_id):
        materiais = {
            "sa_doc_topicos_tecnicos": (_("ByeByeFumo · Tópicos de estudo"), [
                _("Testes automatizados"), _("Métricas de qualidade de software"),
                _("Algoritmos de Machine Learning"), _("Práticas de documentação"),
                _("Revisão de código colaborativa")]),
            "sa_doc_checklist_testes": (_("ByeByeFumo · Checklist de testes"), [
                _("Testes de unidade (funções críticas, validação de campos)"),
                _("Testes de integração (cadastro, autenticação, notificações, exportação de relatórios)"),
                _("Validação de permissões de acesso (papéis de usuário, RBAC, fluxos administrativos)"),
                _("Testes de injeção (SQL Injection, XSS, campos editáveis e uploads)"),
                _("Cobertura de código (buscando alcançar acima de 80%)"),
                _("Testes de autenticação, redefinição de senha, e multi-fator"),
                _("Verificação de logs, backups e anonimização de dados"),
                _("Plano de resposta a incidentes")]),
        }
        titulo, itens = materiais[doc_id]
        return {"id": doc_id, "rota": "saude", "titulo": titulo,
            "origem": _("Anotações do projeto"), "estado": _("Material de consulta"),
            "corpo": "", "linhas": [(str(i + 1), item) for i, item in enumerate(itens)],
            "limite": _("A consulta não registra uma resposta nem comprova aprendizagem.")}

    def anotacoes_documento(doc_id):
        dados = {
            "sa_doc_anotacoes_sem1": ("saude", _("ByeByeFumo · Anotações da primeira semana"), _("• Etapas do ciclo de desenvolvimento\n• Importância de requisitos bem definidos\n• Valor da comunicação e integração da equipe\n• Primeiras impressões dos colegas")),
            "st_doc_anotacoes_sem1": ("startup", _("GranaGo · Anotações da primeira semana"), _("• Ciclo de vida inteiro, em voltas de uma semana: descobrir, especificar, construir, testar, lançar, medir.\n• MVP: pequeno no escopo, não na qualidade.\n• Quadro Kanban: no máximo duas tarefas em andamento por pessoa.\n• O desafio: versão 1.0 nas lojas em oito semanas, antes do semestre, e o demo day na mesma semana.")),
            "co_doc_ciclo_legado": ("corporativo", _("Compasso · Ciclo do sistema legado"), _("1. Entender o que já existe\n2. Levantar o que precisa mudar\n3. Especificar\n4. Projetar a transição\n5. Implementar com testes de regressão\n6. Mudar com aprovação\n7. Operar e aprender")),
            "co_doc_anotacoes_sem1": ("corporativo", _("Compasso · Anotações da primeira semana"), _("Tipos de manutenção: corretiva, adaptativa, evolutiva, preventiva. O Compasso é evolutiva.\n\nCaminho de uma mudança: RFC, CAB, janela de sábado, plano de volta e revisão depois.\n\nQuem é quem: [NOME_CO_MENTORA] guia, [NOME_CO_LEGADO] lembra, [NOME_CO_DEV] constrói, [NOME_CO_QUALIDADE] confere.")),
            "sa_doc_anotacoes_sem2": ("saude", _("ByeByeFumo · Anotações da entrevista"), _("• Problemas enfrentados no sistema atual\n• Demandas prioritárias da [NOME_DOUTORA_1] e da [NOME_DOUTORA_2]\n• Dilema entre relatórios e notificações\n• Sugestões de melhoria e integrações necessárias")),
            "st_doc_anotacoes_sem2": ("startup", _("GranaGo · Anotações da entrevista"), _("• O episódio da [NOME_ST_ESTUDANTE]: almoço de R$ 20, sinal caindo, toque repetido, total errado.\n• A regra: excluir com confirmação e ver o total atualizado.\n• O conflito: total confiável primeiro; importação do banco como hipótese.\n• As quatro colunas da parede de vidro.")),
            "co_doc_anotacoes_sem2": ("corporativo", _("Compasso · Anotações da entrevista"), _("• O episódio do Wellington e o dia de campo perdido\n• O que o [NOME_CO_SOLICITANTE] precisa: abrir o chamado pelo número e ver estado, quem pegou e o que foi feito\n• 18% das ligações da central são cobrança de andamento\n• As quatro colunas: funcional, não funcional, restrição e desejo")),
            "sa_doc_dicas_sem3": ("saude", _("ByeByeFumo · Dicas de especificação"), _("• Use sempre verbos no infinitivo nos requisitos (ex: 'Permitir cadastro de paciente')\n• Critérios de aceitação devem ser objetivos e fáceis de testar\n• Prefira frases curtas e sem ambiguidade\n• Separe o que é necessidade real do usuário de opiniões ou desejos")),
            "st_doc_riscos": ("startup", _("GranaGo · Riscos do lançamento"), _("Pico de cadastros no início do semestre. Dono: Otávio. Gatilho: a lista passar de 2 segundos no teste de carga da semana 7. Plano: ajustar a API e o banco antes da semana 8.\n\nRevisão das lojas. Dono: Davi. Gatilho: qualquer rejeição. Plano: enviar a versão com uma semana de folga.\n\nTextos de consentimento e privacidade. Dono: Otávio. Gatilho: qualquer texto novo sobre dados. Plano: revisão dele antes de ir para a loja.")),
            "co_doc_casos_uso": ("corporativo", _("Compasso · Casos de uso"), _("UC01 Consultar chamado (solicitante)\nUC02 Registrar solução e resolver (atendente)\nUC03 Reabrir chamado (solicitante)\nUC04 Consultar trilha de auditoria (supervisor)\nUC05 Gerenciar perfis (admin)")),
        }
        rota, titulo, corpo = dados[doc_id]
        return {"id": doc_id, "rota": rota, "titulo": titulo, "origem": _("Anotações do projeto"),
            "estado": _("Material de consulta"), "corpo": corpo, "linhas": [],
            "limite": _("A consulta não registra uma resposta nem comprova aprendizagem.")}

    def notebook_projeto_escolhido():
        if getattr(store, "chosen_job", "") in ROUTES:
            return True
        # Saves da campanha Saúde anterior às rotas podem não ter chosen_job.
        # Joice e extras da faculdade não comprovam escolha de projeto.
        contatos = route_team("saude") + route_data("saude")["stakeholders"]
        return (any(getattr(store, "contato_" + cid, False) for cid in contatos)
                or any(rec["id"] in store.registros for rec in route_records("saude")))

    def _notebook_recebimento(rota):
        # Os registros já existem em saves antigos e comprovam o marco da cena.
        fatos = {
            "saude": ("developer_requirements", "saude_reg_ciclo"),
            "startup": ("st_mentora", "st_reg_mvp"),
            "corporativo": ("co_mentora", "co_reg_manutencao"),
        }
        if rota not in fatos:
            return False
        contato, marco = fatos[rota]
        return (bool(getattr(store, "contato_" + contato, False))
                and marco in store.registros)

    def notebook_documentos(rota=None):
        """Documentos da rota, derivados somente de fatos já disponíveis."""
        rota = rota or current_route()
        documentos = []
        anotacoes = {
            "saude": [("sa_doc_anotacoes_sem1", "saude_reg_entrevista"), ("sa_doc_anotacoes_sem2", "saude_reg_inspecao"), ("sa_doc_dicas_sem3", "saude_reg_arquitetura")],
            "startup": [("st_doc_anotacoes_sem1", "st_reg_elicitacao"), ("st_doc_anotacoes_sem2", "st_reg_inspecao"), ("st_doc_riscos", "st_reg_metricas")],
            "corporativo": [("co_doc_ciclo_legado", "co_reg_manutencao"), ("co_doc_anotacoes_sem1", "co_reg_elicitacao"), ("co_doc_anotacoes_sem2", "co_reg_inspecao"), ("co_doc_casos_uso", "co_reg_criterio")],
        }
        for doc_id, marco in anotacoes.get(rota, []):
            if doc_id in store.anotacoes_disponiveis or marco in store.registros:
                documentos.append(anotacoes_documento(doc_id))
        if rota == "saude":
            for doc_id in ("sa_doc_topicos_tecnicos", "sa_doc_checklist_testes"):
                # Estas variáveis só são criadas após as listas nas cenas originais.
                marco_legado = ((doc_id == "sa_doc_topicos_tecnicos" and
                    ("anotacoes_tecnicas" in store.inventario or hasattr(store, "acertos_quiz")))
                    or (doc_id == "sa_doc_checklist_testes" and hasattr(store, "testes_realizados")))
                if doc_id in store.anotacoes_disponiveis or "saude_reg_testes" in store.registros or marco_legado:
                    documentos.append(sa_material_estudos(doc_id))
        if rota == "saude" and (store.sa_checklist_disponivel or "saude_reg_inspecao" in store.registros):
            documentos.append(sa_checklist_documento())
        if rota == "saude":
            for doc_id in ("sa_doc_revisao_rf01", "sa_doc_revisao_rf08a", "sa_doc_revisao_dr01"):
                if doc_id in store.sa_revisao_documentos or "saude_reg_inspecao" in store.registros:
                    documentos.append(sa_revisao_documento(doc_id))
        if rota == "startup" and (store.st_checklist_disponivel or "st_reg_inspecao" in store.registros):
            documentos.append(checklist_outra_rota(rota))
        if rota == "corporativo" and (store.co_checklist_disponivel or "co_reg_inspecao" in store.registros):
            documentos.append(checklist_outra_rota(rota))
        if _notebook_recebimento(rota):
            if rota == "saude":
                documentos.append({
                    "id": "sa_doc_acesso", "titulo": _("ByeByeFumo · início do projeto"),
                    "origem": AMIGOS_DATA["developer_requirements"]["name"],
                    "estado": _("Material de acompanhamento"),
                    "corpo": __("{instituto} / ByeByeFumo\n\nO trabalho acompanha o sistema de apoio ao tratamento do tabagismo. A equipe clínica participa do levantamento e da validação.\n\nPercurso do projeto\nElicitação, especificação, design e arquitetura, codificação, testes e implantação. Os registros da reunião continuam na aba Registros.\n\nPróximo passo\nOuvir as profissionais antes de definir os detalhes do cadastro. Este documento não representa um cadastro implementado nem uma entrega aprovada.").format(instituto=__(NOME_INSTITUTO_SAUDE)),
                })
            elif rota == "startup":
                documentos.append({
                    "id": "st_doc_beta", "titulo": _("GranaGo · caderno do beta"),
                    "origem": AMIGOS_DATA["st_mentora"]["name"],
                    "estado": _("Observação do beta"),
                    "corpo": _("GranaGo / beta com 800 estudantes\n\nNo beta apresentado pela equipe, o app registra gastos e mostra o total do mês, mas a lista ainda não permite apagar um lançamento incorreto.\n\nO que observar\nQuando o total não bater, anotar o que aconteceu e o caminho percorrido. Duas despesas de mesmo valor não provam, por si só, que uma delas é duplicada.\n\nCritério de trabalho\nO MVP resolve um problema real com qualidade e permite aprender com estudantes. As entrevistas e os critérios vêm antes da implementação."),
                })
            elif rota == "corporativo":
                documentos.append({
                    "id": "co_doc_acesso", "titulo": _("SGC / Compasso · orientação de acesso"),
                    "origem": AMIGOS_DATA["co_mentora"]["name"],
                    "estado": _("Material de acompanhamento"),
                    "corpo": _("Grupo Vértice / Projeto Compasso\n\nO Compasso nasce ao lado do SGC para permitir que a pessoa solicitante consulte o andamento do chamado. O sistema legado continua em operação.\n\nPonto de partida\nO chamado 48213 foi apresentado com estado Resolvido e sem descrição da solução. O levantamento deve esclarecer como o atendimento e a pessoa solicitante acompanham esse histórico.\n\nCuidado com os dados\nAs informações de funcionários e chamados ficam no ambiente da empresa. Acesso não autoriza retirar dados nem aprovar mudanças em produção; a implantação passa pela gestão de mudanças."),
                })

        if rota == "saude" and "saude_reg_casos_uso" in store.registros:
            sem_cpf = (_("Fluxo alternativo discutido com a equipe: o cadastro provisório exige nome, data de nascimento e nome da mãe. O CPF fica pendente para uma próxima visita.")
                if "saude_p_cpf" in getattr(store, "pistas_usadas", set())
                else _("A alternativa sem CPF ainda precisa de confirmação com a equipe clínica antes de virar regra de implementação."))
            documentos.append({
                "id": "sa_doc_uc1", "titulo": _("ByeByeFumo · UC1: cadastro de paciente"),
                "origem": _("Reunião de casos de uso"), "estado": _("Referência do levantamento"),
                "corpo": __("UC1 / Cadastro de Paciente\n\nO cadastro deve considerar o fluxo principal e as exceções discutidas com a equipe clínica. Um documento já cadastrado não deve criar uma segunda ficha.\n\n{alternativa}\n\nEste material registra o levantamento; não comprova execução de teste.").format(alternativa=__(sem_cpf)),
            })

        rascunhos = {
            "saude": ("sa", "saude_escrita"),
            "startup": ("st", "st_escrita_valor"),
            "corporativo": ("co", "co_reabrir"),
        }
        if rota in rascunhos:
            prefixo, eid = rascunhos[rota]
            escrita = store.escritas.get(eid)
            if escrita:
                # req/crit já são escapados por exercicio_escrita. Não duplicar
                # o rascunho persistido nem reavaliar a autoavaliação ao ler.
                documentos.append({
                    "id": prefixo + "_doc_rascunho", "titulo": _("Meu requisito e critério"),
                    "origem": _("Exercício de escrita"),
                    "estado": (_("Autoavaliação confirmada") if escrita.get("status") == "confirmado" else _("Rascunho pendente")),
                    "corpo": __("Requisito\n{req}\n\nCritério de aceitação\n{crit}\n\nA autoavaliação registra sua revisão; não substitui um teste do produto.").format(req=escrita.get("req", ""), crit=escrita.get("crit", "")),
                })

        if rota == "startup" and getattr(store, "st_acordo_confirmado", False):
            documentos.append({
                "id": "st_doc_acordo", "titulo": _("GranaGo · acordo de escopo"),
                "origem": _("Reunião de arquitetura"), "estado": _("Acordo registrado"),
                "corpo": escapar_texto(store.st_acordo_texto) + __("\n\nO acordo registra a decisão da equipe. Investigar Open Finance não significa que a integração bancária foi entregue."),
            })
        if rota == "corporativo" and getattr(store, "co_negociacao_completa", False):
            documentos.append({
                "id": "co_doc_acordo", "titulo": _("Compasso · acordo de escopo"),
                "origem": _("Reunião de arquitetura"), "estado": _("Acordo registrado"),
                "corpo": escapar_texto(store.co_negociacao_acordo) + __("\n\nA combinação de escopo não substitui a aprovação da mudança nem comprova implantação."),
            })

        if rota == "startup":
            documentos.extend(st_gastos_documentos())
        elif rota == "saude" and store.sa_cadastro_aberta:
            relatorio = sa_cadastro_documento()
            documentos.append({
                "id": "sa_doc_oficina_cadastro", "titulo": _("ByeByeFumo · ensaio de cadastro"),
                "origem": _("Bancada de cadastro da equipe"),
                "estado": relatorio["estado"], "corpo": escapar_texto(relatorio["corpo"]),
            })
        elif rota == "corporativo" and co_farol_resumo()["iniciado"]:
            resumo = co_farol_resumo()
            documentos.append({
                "id": "co_doc_oficina_farol", "titulo": _("Compasso · evidências do ensaio"),
                "origem": _("Bancada do Compasso"),
                "estado": (_("Casos básicos conferidos") if resumo["pronto"] else _("Ensaio pendente")),
                # O histórico pode incluir o motivo livre da reabertura.
                "corpo": escapar_texto(co_farol_documento()),
            })
        documentos.extend(artefatos_vivos_documentos(rota))
        documentos.extend(av_documentos_didaticos(rota))
        documentos.extend(interior_documentos(rota))
        documentos.extend(agenda_documentos(rota))
        documentos.extend(universidade_documentos(rota))
        documentos.extend(cenarios_documentos(rota))
        documentos.extend(joice_previa_documentos(rota))
        documentos.extend(jc_documentos(rota))
        documentos.extend(favores_documentos(rota))
        documentos.extend(gente_documentos(rota))
        documentos.extend(vaga_documentos(rota))
        if _notebook_recebimento(rota):
            documentos.extend(projeto_documentos(rota))
        return documentos

    def notebook_documento(documento_id):
        """Busca somente entre os anexos disponíveis na rota atual."""
        return next((doc for doc in notebook_documentos() if doc["id"] == documento_id), None)

    def _notebook_mensagens_oficinas(rota):
        if rota == "startup" and getattr(store, "contato_st_qualidade", False):
            mensagens = st_gastos_mensagens()
            # O relatório pendente e os casos conferidos são marcos distintos,
            # mesmo quando o patch não mudou entre as duas leituras.
            for mensagem in mensagens:
                mensagem["id"] += "_conferido" if st_gastos_pronto() else "_pendente"
            return mensagens
        if rota == "saude" and store.sa_cadastro_aberta and getattr(store, "contato_developer_test", False):
            atuais = {caso: rel for caso, rel in store.sa_cadastro_resultados.items()
                if sa_cadastro_evidencia_atual(rel)}
            if not atuais:
                return []
            marco = "_".join(caso + "-" + ("indevida" if atuais[caso]["indevida"] else atuais[caso]["resultado"])
                for caso in SA_CADASTRO_CASOS if caso in atuais)
            return [{"id": "sa_msg_cadastro_r%d_%s" % (store.sa_cadastro_revisao, marco),
                "remetente": AMIGOS_DATA["developer_test"]["name"],
                "assunto": _("Evidência do ensaio de cadastro"),
                "corpo": sa_cadastro_resumo(), "anexo_id": "sa_doc_oficina_cadastro"}]
        if rota == "corporativo" and getattr(store, "contato_co_qualidade", False):
            resumo = co_farol_resumo()
            if not resumo["iniciado"] or not (resumo["testes"] or resumo["reaberto"]):
                return []
            marco = "_".join(caso + "-" + resumo["testes"].get(caso, "pendente")
                for caso, titulo in CO_FAROL_CASOS + CO_FAROL_PERFIS)
            # Comparar o legado muda a evidência mesmo sem mudar o candidato.
            return [{"id": "co_msg_farol_%s_%s_l%d_h%d" % (resumo["patch"], marco, store.co_farol_reproduzido, len(resumo["historico"])),
                "remetente": AMIGOS_DATA["co_qualidade"]["name"],
                "assunto": _("Evidências da mudança no Compasso"),
                "corpo": __("O anexo reúne os casos executados e o histórico da amostra. ") + __(resumo["pendencia"]),
                "anexo_id": "co_doc_oficina_farol"}]
        return []

    def notebook_mensagens(rota=None):
        """Mensagens recebidas no marco do roteiro, sem chamar o chat externo."""
        rota = rota or current_route()
        oficinas = _notebook_mensagens_oficinas(rota) + agenda_mensagens(rota)
        if not _notebook_recebimento(rota):
            return oficinas
        if rota == "saude":
            return [{"id": "sa_msg_acesso", "remetente": AMIGOS_DATA["developer_requirements"]["name"],
                "assunto": _("Nosso ponto de partida no ByeByeFumo"),
                "corpo": _("Deixei uma orientação do projeto em anexo. A reunião está registrada no caderno. Vamos usar as conversas com a equipe clínica para detalhar o sistema; guarde as dúvidas para o levantamento."),
                "anexo_id": "sa_doc_acesso"}] + oficinas
        if rota == "startup":
            return [{"id": "st_msg_beta", "remetente": AMIGOS_DATA["st_mentora"]["name"],
                "assunto": _("O beta também é nosso caderno de campo"),
                "corpo": _("Mandei a orientação do beta em anexo. Usa o app e anota o que não fizer sentido. Antes de mexer nele, vamos comparar suas notas com as avaliações e com o que os estudantes contarem, pra entender o que aconteceu."),
                "anexo_id": "st_doc_beta"}] + oficinas
        return [{"id": "co_msg_acesso", "remetente": AMIGOS_DATA["co_mentora"]["name"],
            "assunto": _("Referências para começar no Compasso"),
            "corpo": _("Deixei as orientações de acesso e o ponto de partida do Compasso em anexo. O SGC continua funcionando durante nosso trabalho. Vamos levantar as regras com a central e manter as decisões registradas."),
            "anexo_id": "co_doc_acesso"}] + oficinas

    def notebook_ler_mensagem(mensagem_id):
        """Marca uma mensagem recebida, sem alterar relações ou aprendizagem."""
        if not any(msg["id"] == mensagem_id for msg in notebook_mensagens()):
            return False
        store.notebook_mensagens_lidas.add(mensagem_id)
        return True
