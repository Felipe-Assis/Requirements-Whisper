# A correspondência lê fatos do roteiro; abrir o notebook não cria entregas.
default notebook_mensagens_lidas = set()
default sa_checklist_disponivel = False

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
        if rota == "saude" and (store.sa_checklist_disponivel or "saude_reg_inspecao" in store.registros):
            documentos.append(sa_checklist_documento())
        if _notebook_recebimento(rota):
            if rota == "saude":
                documentos.append({
                    "id": "sa_doc_acesso", "titulo": _("ByeByeFumo · início do projeto"),
                    "origem": AMIGOS_DATA["developer_requirements"]["name"],
                    "estado": _("Material de acompanhamento"),
                    "corpo": _("{instituto} / ByeByeFumo\n\nO trabalho acompanha o sistema de apoio ao tratamento do tabagismo. A equipe clínica participa do levantamento e da validação.\n\nPercurso do projeto\nElicitação, especificação, design e arquitetura, codificação, testes e implantação. Os registros da reunião continuam na aba Registros.\n\nPróximo passo\nOuvir as profissionais antes de definir os detalhes do cadastro. Este documento não representa um cadastro implementado nem uma entrega aprovada.").format(instituto=__(NOME_INSTITUTO_SAUDE)),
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
        documentos.extend(favores_documentos(rota))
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
                "corpo": _("Separei a orientação do beta em anexo. Usa o app e anota quando alguma coisa não fizer sentido. Depois a gente compara com as avaliações e com o que os estudantes contarem. Primeiro entender, depois construir."),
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
