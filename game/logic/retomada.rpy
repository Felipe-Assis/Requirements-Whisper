# O menu de carregar lê apenas o JSON do slot. A leitura de um save antigo
# sem rw_retomada não deve buscar dados na partida aberta.
init python:
    def retomada_contexto():
        # O menu de salvar pode estar em outro contexto. Os retornos da
        # história continuam na pilha da partida, inclusive no automático.
        retornos = renpy.game.contexts[0].get_return_stack()
        epilogo = any(r in retornos for r in ("_scene_epilogo_conquistas_final",
                      "_epilogo_favores_oferecer", "_epilogo_finais_desfecho", "_epilogo_quarto"))
        semana_agenda = agenda_semana_visivel()
        semana = semana_agenda
        concluida = None
        if epilogo:
            semana = concluida = 8
        elif hasattr(store, "im_parada_novos") and not hasattr(store, "im_proxima_cena"):
            # im_ponto_parada(N) prepara a agenda de N+1 antes de salvar.
            # Ao sair do resumo, o indicador de dia já pertence à nova semana.
            semana = concluida = store.semana

        rota = current_route() if store.chosen_job or concluida or semana > 1 or store.registros else ""
        trabalho = AGENDA_SEMANA_TRABALHO.get(rota, {})
        assunto = __(trabalho[semana]) if semana in trabalho else (
            __("Chegada ao estágio") if rota else __("Escolha da vaga"))
        feito = ""
        pendencia = ""
        proxima = None
        if rota and not epilogo:
            proximo = __("Retomar o trabalho com a equipe.")
            escrita = store.escritas.get(ST_ESCRITA_ID, {})
            if agenda_pendente(semana_agenda, rota) and any(
                    agenda_editavel(semana_agenda, noite, rota) for noite in AGENDA_NOITES):
                pendencia = __("A mudança na agenda ainda não foi combinada.")
                proximo = __("Conferir a agenda com a mentoria.")
            # Só a Startup oferece uma segunda tentativa, na volta para casa da sexta.
            elif (rota == "startup" and semana == 3 and not concluida
                  and "_st_12_casa_sem3" not in retornos and "_pp_startup_s3" not in retornos
                  and escrita.get("status") == "pendente"
                  and (escrita.get("req", "").strip() or escrita.get("crit", "").strip())):
                pendencia = __("O requisito ficou em rascunho.")
                proximo = __("Rever o requisito e o critério de aceitação.")

        if concluida:
            feito = __("Semana {n} concluída").format(n=semana)
            if "_epilogo_quarto" in retornos:
                proximo = __("Explorar o quarto ou apagar a luz.")
            elif semana == 8:
                proximo = __("Ver como terminou o estágio.")
            else:
                proxima = semana + 1
                if not pendencia:
                    proximo = __(trabalho[proxima])
        elif rota:
            # Só títulos conhecidos. O texto escrito e as conversas ficam fora do JSON.
            for s, registro in zip(SEMANAS_REGISTROS[rota], route_records(rota)):
                if s == semana and registro["id"] in store.registros:
                    feito = __(registro["title"])
            if not feito and semana > 1:
                feito = __("Semana {n} concluída").format(n=semana - 1)
            if store.im_semana_atual and not pendencia:
                proximo = __("Voltar ao tempo livre.")
        else:
            proximo = __("Conferir as vagas de estágio.")
        c = {"rota": rota, "semana": semana, "semana_concluida": concluida,
             "proxima_semana": proxima, "assunto": assunto, "feito": feito,
             "pendencia": pendencia, "proximo": proximo}
        # Vai pronta no save: ao carregar, o motor volta um passo, e a pilha e os registros ainda não são os da fala salva.
        historia = retomada_historia(c)
        c["historia"] = list(historia) if historia else None
        return c

    # As frases de "Onde eu parei" na Saúde, pela semana que começa: o que aconteceu, o que ficou no meio, o que vem.
    # Startup e Corporativo leem as duas primeiras no fecho da semana anterior do caderno (CADERNO_SEMANAS).
    RETOMADA_SAUDE = (
        (_("Você chegou à sala do projeto no primeiro dia."), _("A recepção ligou: “Perdi tudo de novo!”"), _("Participar da reunião de abertura do projeto.")),
        (_("Você terminou a primeira semana, e a equipe já sabe o seu nome."), _("O roteiro da entrevista ainda está em branco."), _("Ouvir as duas doutoras.")),
        (_("A [NOME_DOUTORA_2] contou que perdeu um histórico inteiro no meio do plantão."),
         _("Você anotou que o sistema precisa salvar o histórico enquanto a médica preenche a ficha."), _("Escrever os casos de uso do cadastro.")),
        (_("Você terminou a semana 3. O documento de requisitos ficou pronto."),
         _("Falta testar se o sistema recusa 11 na escala de Fagerström."), _("Conversar sobre a arquitetura do sistema.")),
        (_("A equipe escolheu a arquitetura e fez a festa do [NOME_DEVELOPER_SECURITY]."), _("A equipe combinou como tratar a integração com o Adeus Cigarro. Falta fechar o cronograma."), _("Planejar a primeira entrega.")),
        (_("Vocês fecharam o plano da primeira entrega."), _("A primeira entrega inclui salvar o histórico automaticamente e calcular a escala HAD."), _("Começar a programação com a equipe.")),
        (_("O cadastro de pacientes já tem código."), _("Falta testar com a médica o que acontece com a ficha se a rede cair."), _("Testar o sistema e revisar a segurança.")),
        (_("A [NOME_DOUTORA_2] testou a ficha com a rede caindo. Só o fim da última resposta não voltou."),
         _("O sistema ainda não está no ar."), _("Publicar e mostrar ao Instituto.")),
    )
    RETOMADA_VEM = {
        "startup": {2: _("Ouvir quem usa o app."), 3: _("Escrever com a equipe o que o app tem que fazer."), 4: _("Desenhar a arquitetura do app."),
                    5: _("Combinar o que entra primeiro."), 6: _("Programar e testar a exclusão de um gasto."),
                    7: _("Testar o app e revisar a segurança."), 8: _("Lançar o app e contar tudo no demo day.")},
        "corporativo": {2: _("Ouvir o atendimento e quem abre os chamados."), 3: _("Escrever as histórias e os critérios."),
                        4: _("Abrir o desenho do SGC com a equipe."), 5: _("Planejar a mudança que vai ao comitê."),
                        6: _("Testar a regra atual e ajustar a validação na camada entre o Compasso e o SGC."), 7: _("Testar o sistema e revisar a segurança."), 8: _("Pôr o Compasso no ar.")},
    }
    # A cena que abre cada semana. Fora dela, a frase pode já ter ficado para trás. As semanas que faltam cumprem
    # ali mesmo o que a frase deixa em aberto: nelas a frase só aparece no fim da semana anterior.
    RETOMADA_CENAS = {
        "saude": {1: "_scene_1_quarto", 3: "_scene_10_criacao_casos_uso", 4: "_scene_14_discussao_arquitetura",
                  6: "_scene_17b_resumos_ia", 7: "_scene_19_testes_seguranca", 8: "_scene_20_deploy_final"},
        "startup": {2: "_st_04_preparacao", 3: "_st_09_historias"},
        "corporativo": {3: "_co_09_historias"},
    }

    def retomada_historia(c):
        """(o que aconteceu, o que ficou no meio, o que vem) pela partida aberta. None quando a semana já andou."""
        rota, semana = c["rota"], c["proxima_semana"] or c["semana"]
        if not rota or c["semana_concluida"] == 8:
            return None
        if not c["semana_concluida"]:
            if (store.im_semana_atual or RETOMADA_CENAS[rota].get(semana) not in renpy.game.contexts[0].get_return_stack()
                    or any(s == semana and r["id"] in store.registros for s, r in zip(SEMANAS_REGISTROS[rota], route_records(rota)))):
                return None
        if rota == "saude":
            if semana == 1 and not store.contato_developer_requirements:
                return None
            aconteceu, meio, vem = RETOMADA_SAUDE[semana - 1]
            # O teste da ficha com a rede caindo pode não ter acontecido nesta partida.
            if semana == 8 and not store.saude_ficha_corte:
                aconteceu = _("A equipe terminou a semana de testes e segurança.")
            return aconteceu, (meio if semana > 1 or store.saude_telefone_ponto else ""), vem
        if semana == 1:
            return None
        licao = caderno_licao(semana - 1)
        return licao["aconteceu"], licao["aberto"], RETOMADA_VEM[rota][semana]

    # Com a semana andando, quem orienta só dá as boas-vindas: a fala da agenda convida a começar o que já pode estar feito.
    RETOMADA_VOLTA = {
        "saude": _("Que bom te ver de novo! Se precisar lembrar de alguma coisa, suas anotações estão no notebook."),
        "startup": _("Oi! Que bom que você voltou. Se esqueceu de algum detalhe, dá uma olhada no seu notebook."),
        "corporativo": _("Que bom ver você de novo. Antes de continuar, dê uma olhada nas suas anotações."),
    }

    def retomada_fala(c):
        rota, semana = c["rota"], c["proxima_semana"] or c["semana"]
        if semana not in AGENDA_FALAS_SEMANA[rota]:
            return ""
        # A fala gravada da 6 do Corporativo manda mexer no legado, e a mudança da semana é na camada.
        if not c.get("historia") or (rota, semana) == ("corporativo", 6):
            return __(RETOMADA_VOLTA[rota])
        return agenda_fala_abertura(semana, rota)

    def retomada_salvar_json(dados):
        dados["rw_retomada"] = retomada_contexto()

    config.save_json_callbacks.append(retomada_salvar_json)
