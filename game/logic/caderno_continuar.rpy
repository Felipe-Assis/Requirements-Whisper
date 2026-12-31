# "Para continuar", na Mesa do notebook: o que falta em cada momento da história.

init python:
    # Cada linha vale enquanto uma das cenas (o nome do from da chamada) está em andamento.
    # Passos em ordem: (o que encerra o passo, texto, registro que ajuda). Vale o primeiro ainda não
    # encerrado; None nunca encerra, e um número encerra com o tempo livre daquela semana. O texto diz só o que a pessoa já sabe quando o passo começa, e
    # continua certo para quem errou a primeira tentativa.
    def _cc_startup():
        mvp, elicitacao, tipos, criterio = "st_reg_mvp", "st_reg_elicitacao", "st_reg_tipos", "st_reg_criterio"
        inspecao, mudanca, metricas, lgpd = "st_reg_inspecao", "st_reg_mudanca", "st_reg_metricas", "st_reg_lgpd"
        bia = _("A [NOME_ST_ESTUDANTE] vem às duas. Falta escolher a primeira pergunta.")
        restricoes = _("Falta o [NOME_ST_TECHLEAD] olhar as restrições, principalmente a LGPD.")
        separar = _("A entrevista está anotada. Falta separar cada pedido por tipo.")
        calouros = _("O semestre está chegando. Falta saber se o app aguenta todos os calouros de uma vez.")
        fila = _("O acordo com o [NOME_ST_CEO] está registrado. Falta o [NOME_ST_MOBILE] montar a fila com o id de cada gasto.")
        return (
            (("_scene_1_quarto",), (
                (None, _("A vaga escolhida é a da GranaGo. Falta se preparar para o primeiro dia."), None),)),
            (("_st_01_chegada",), (
                (None, _("Primeiro dia na GranaGo. Falta conhecer a equipe e o aplicativo."), None),)),
            (("_st_02_reuniao_ciclo",), (
                (mvp, _("A [NOME_ST_MENTORA] pediu para lançar tudo o que você gastar na semana. Hoje falta a reunião com a equipe toda."), None),
                (None, _("As avaliações falam de total errado. Falta descobrir por quê."), mvp))),
            (("_im_startup_s1", "_st_03_casa_sem1"), (
                ("st_viu_duplicado", _("Falta lançar os gastos da semana e anotar a hora e o lugar do que parecer estranho."), mvp),
                (None, _("O lanche de R$ 7 apareceu duas vezes, e não deu para apagar. Falta contar para a equipe."), mvp))),
            (("_pp_startup_s1",), (
                (None, _("O lanche de R$ 7 apareceu duas vezes, e não deu para apagar. Falta contar para a equipe."), mvp),)),
            (("_st_04_preparacao",), (
                ("st_d04_roteiro", _("O lanche de R$ 7 apareceu duas vezes. Falta contar para a equipe e preparar a entrevista."), mvp),
                (None, bia, mvp))),
            (("_st_05_entrevista",), (
                ("st_d05_episodio", bia, mvp),
                ("st_d05_ambiguidade", _("O [NOME_ST_CEO] pediu um jeito fácil de controlar os gastos. Falta saber o que “fácil” quer dizer."), mvp),
                ("st_d05_conflito", _("Falta entender do que cada um dos dois precisa."), mvp),
                (elicitacao, _("Falta passar a conversa a limpo enquanto está fresca."), mvp),
                (None, separar, elicitacao))),
            (("_st_06_classificacao", "_agenda_startup_s2_terca"), (
                (tipos, separar, elicitacao),
                (None, restricoes, tipos))),
            (("_st_07_social", "_agenda_startup_s2_quinta", "_im_startup_s2", "_st_08_casa_sem2"), (
                (None, _("A parede está separada por tipo. Falta escrever o que o app tem que fazer."), tipos),)),
            (("_pp_startup_s2",), (
                (None, _("O [NOME_ST_TECHLEAD] vai procurar o seu lanche nos registros do servidor. Falta ele dizer o que achou."), elicitacao),)),
            (("_st_09_historias",), (
                ("st_d09_historia", _("O pedido de excluir um gasto está na parede. Falta transformar o post-it em uma história."), tipos),
                ("st_d09_criterio", _("A história vai para o cartão. Falta o critério que diz quando ficou pronto."), tipos),
                (criterio, _("Falta a [NOME_ST_ESTUDANTE] confirmar a regra de exclusão."), tipos),
                (None, _("O cartão tem dois critérios. Falta a [NOME_ST_ESTUDANTE] confirmar."), criterio))),
            (("_st_10_almoco", "_agenda_startup_s3_terca"), (
                (None, _("E se a exclusão for feita sem internet? A pergunta ficou aberta para a arquitetura."), criterio),)),
            (("_st_11_inspecao", "_agenda_startup_s3_quinta", "_im_startup_s3", "_st_12_casa_sem3"), (
                (inspecao, _("A especificação está num documento só. Falta a equipe procurar os defeitos."), criterio),
                (None, _("O RF08 está bloqueado. Falta o [NOME_ST_TECHLEAD] definir finalidade e prazo."), inspecao))),
            (("_pp_startup_s3",), (
                (None, _("Semana que vem começa a arquitetura. Falta o [NOME_ST_TECHLEAD] dizer o que achou sobre o seu lanche."), inspecao),)),
            (("_st_13_arquitetura", "_agenda_startup_s4_terca", "_agenda_startup_s4_quinta", "_im_startup_s4", "_st_14_comemoracao"), (
                ("st_d13_idempotencia", _("O gasto da [NOME_ST_ESTUDANTE] aparece duas vezes. Falta achar a causa."), inspecao),
                ("st_d13_valor", _("O app envia de novo quando a resposta se perde. Falta acertar como os dados são guardados."), inspecao),
                (mudanca, _("A causa do gasto repetido está no quadro. Falta o [NOME_ST_MOBILE] montar a fila."), inspecao),
                (None, fila, mudanca))),
            (("_st_sabado_semana4", "_pp_startup_s4"), (
                (None, _("O app passou de mil cadastros. Falta saber quantas pessoas vão voltar."), mudanca),)),
            (("_st_15_gestao", "_pp_startup_s5"), (
                ("st_plano", _("Falta escolher o que cabe no último ciclo."), mudanca),
                ("st_d15_riscos", _("O plano tem duas vagas. Falta conferir junto com a equipe."), mudanca),
                (metricas, _("O demo day está chegando. Falta saber se quem baixa o app continua usando."), mudanca),
                (None, _("O plano está fechado com dois itens. Falta tirar os dois do papel."), metricas))),
            (("_st_16_codificacao", "_pp_startup_s6"), (
                ("st_d16_abordagem", _("O cartão “Excluir gasto com confirmação” é seu. Falta decidir por onde começar."), criterio),
                ("st_d16_review", _("O cartão de exclusão está em andamento. Falta passar nos testes de confirmar e de cancelar."), criterio),
                (None, calouros, metricas))),
            (("_st_16b_duas_noites",), (
                ("st_vc_ok_lista", calouros, metricas),
                ("st_vc_ok_codigo", _("A lista de inscritos do “Caiu?” estava aberta para qualquer pessoa. Falta decidir o que fazer com o protótipo."), inspecao),
                (None, calouros, metricas))),
            (("_st_17_testes_seguranca",), (
                ("st_d17_carga", _("O semestre está chegando. Falta testar o app com todo mundo entrando junto."), metricas),
                ("st_d17_token", _("O teste de carga está no plano. Falta olhar a segurança dos dados."), metricas),
                (lgpd, _("Falta conferir se os gastos somem quando alguém apaga a conta."), inspecao),
                (None, _("A 1.0 precisa passar pela revisão das lojas, que pode levar dias."), lgpd))),
            (("_pp_startup_s7",), (
                (None, _("A 1.0 foi para as lojas. Falta a aprovação."), lgpd),)),
            (("_st_18_lancamento",), (
                ("st_d18_rollout", _("A 1.0 está na revisão das lojas. Falta decidir como liberar."), metricas),
                # Definido quando o projetor se apaga, depois da Bia.
                ("_st_status", _("A semana do lançamento começou. Falta o demo day, na quinta."), metricas),
                (None, _("O demo day passou. Falta saber quantos dos calouros vão continuar usando."), metricas))),
        )

    def _cc_corporativo():
        manutencao, legado, elicitacao, classificacao = "co_reg_manutencao", "co_reg_legado", "co_reg_elicitacao", "co_reg_classificacao"
        criterio, inspecao, transicao, verificacao = "co_reg_criterio", "co_reg_inspecao", "co_reg_transicao", "co_reg_verificacao"
        ler = _("A [NOME_CO_MENTORA] separou 30 chamados reais. Falta ler e achar o que se repete.")
        separar = _("A entrevista está anotada. Falta separar requisito, restrição e desejo.")
        ensaio = _("O ensaio está feito e a RFC está escrita. Falta a decisão do CAB, na quinta da semana 7.")
        janela = _("O CAB aprovou a janela de sábado, da meia-noite às quatro. Falta descansar antes. A chegada ao prédio é na sexta, às onze e meia da noite.")
        cab = _("A RFC vai ao CAB na quinta da semana 7. Falta fechar os testes.")
        return (
            (("_scene_1_quarto",), (
                (None, _("A vaga escolhida é a do Grupo Vértice. Falta se preparar para o primeiro dia."), None),)),
            (("_co_01_chegada",), (
                (None, _("Primeiro dia no Grupo Vértice. Falta conhecer a equipe e o SGC."), None),)),
            (("_co_02_ciclo_legado", "_im_corporativo_s1", "_co_03_casa_sem1"), (
                (manutencao, _("O chamado 48213 está como Resolvido, sem uma linha sobre a solução. Falta entender como se muda um sistema desses."), None),
                (None, _("O chamado 48213 foi fechado sem explicação. Falta descobrir quantos outros ficaram assim."), manutencao))),
            (("_pp_corporativo_s1",), (
                (None, ler, manutencao),)),
            (("_co_04_preparacao", "_agenda_corporativo_s2_terca"), (
                ("co_ok_fontes", ler, manutencao),
                (legado, _("O manual é de 2011. Falta conferir com quem usa o SGC o que ele faz de verdade."), manutencao),
                (None, _("A rotina das 72 h fecha chamado de senha sozinha. Falta levar esse número para a entrevista."), legado))),
            (("_co_05_entrevista",), (
                ("co_ok_episodio", _("A [NOME_CO_SUPERVISORA] cuida da fila e o [NOME_CO_SOLICITANTE] cuida do campo. Falta escolher a primeira pergunta."), legado),
                ("co_ok_ambiguidade", _("Falta ouvir o que aconteceu com cada um, sem oferecer solução."), legado),
                ("co_ok_conflito", _("Cada um puxa para o seu lado. Falta achar um dado que os dois aceitem."), legado),
                (elicitacao, _("Falta passar a conversa para o notebook enquanto está fresca."), legado),
                (None, separar, elicitacao))),
            (("_co_06_avaliacao", "_agenda_corporativo_s2_quinta", "_co_07_cafe", "_im_corporativo_s2", "_co_08_casa_sem2", "_pp_corporativo_s2"), (
                (classificacao, separar, elicitacao),
                (None, _("Cada pedido está na sua coluna. Falta escrever as histórias."), classificacao))),
            (("_co_09_historias", "_co_10_almoco", "_agenda_corporativo_s3_terca"), (
                ("co_ok_criterio", _("Falta transformar a conversa em história e critério."), classificacao),
                (criterio, _("Falta achar o caso que o critério ainda não cobre."), classificacao),
                (None, _("Descrição obrigatória e rotina das 72 h não combinam. Falta decidir como as duas convivem."), criterio))),
            (("_co_11_inspecao", "_agenda_corporativo_s3_quinta", "_im_corporativo_s3", "_co_12_casa_sem3"), (
                (inspecao, _("Falta a inspeção: achar no documento o que está vago, faltando ou em conflito."), criterio),
                (None, _("As duas regras já convivem, com a exceção registrada. Falta fechar quem pode reabrir um chamado."), inspecao))),
            (("_pp_corporativo_s3",), (
                (None, _("Falta ver o desenho que o [NOME_CO_DEV] vai fazer no fim de semana."), inspecao),)),
            (("_co_13_arquitetura", "_agenda_corporativo_s4_terca", "_agenda_corporativo_s4_quinta", "_im_corporativo_s4", "_co_14_comemoracao"), (
                ("co_ok_arquitetura", _("O SGC não pode parar. Falta decidir como o Compasso vai crescer."), inspecao),
                ("co_ok_auditoria", _("O Compasso depende do SGC. Falta proteger o que já funciona."), inspecao),
                ("co_negociacao_acordo", _("O desenho está no quadro. Falta passar o diagrama a limpo."), inspecao),
                (transicao, _("O pedido do WhatsApp foi combinado. Falta registrar o acordo."), inspecao),
                (None, _("O acordo do WhatsApp está registrado. Falta planejar a implantação."), transicao))),
            (("_pp_corporativo_s4",), (
                (None, _("O [NOME_CO_LEGADO] se aposenta em março. Falta escrever as rotinas que só ele conhece."), legado),)),
            (("_co_15_gestao",), (
                ("co_plano", _("A implantação é de madrugada, num sábado. Falta escolher o que entra."), transicao),
                ("co_ok_cab", _("O plano tem duas vagas. Falta preparar a mudança para o CAB."), manutencao),
                ("co_ok_risco", _("Falta achar o que pode dar errado antes da janela."), manutencao),
                (5, _("A RFC precisa chegar ao CAB até a quinta da semana 7."), manutencao),
                (None, ensaio, manutencao))),
            (("_im_corporativo_s5", "_pp_corporativo_s5"), (
                (None, ensaio, manutencao),)),
            (("_co_16_codificacao",), (
                ("co_ok_abordagem", _("O cartão da camada entre o Compasso e o SGC é seu. Falta decidir por onde começar."), legado),
                ("co_ok_review", _("Falta provar com testes que chamado sem descrição não é resolvido."), criterio),
                (None, cab, manutencao))),
            (("_co_16b_incidente",), (
                ("co_inc_ok_avisar", cab, manutencao),
                ("co_inc_ok_regra", _("A agenda de contatos saiu pela conta do [NOME_CO_SOLICITANTE]. Falta uma regra para trocar senha por telefone."), manutencao),
                (None, cab, manutencao))),
            (("_pp_corporativo_s6",), (
                (None, _("Falta ver o que acontece quando alguém entra com o perfil errado."), inspecao),)),
            (("_co_17_testes_seguranca",), (
                ("co_ok_rbac", _("A RFC vai ao CAB na quinta. Falta provar que cada perfil só faz o que pode."), manutencao),
                ("co_ok_regressao", _("Falta a lista do que roda antes da janela."), manutencao),
                (verificacao, _("Falta fechar o registro dos testes para o CAB."), manutencao),
                (7, _("Os testes estão registrados. Falta chegar à janela sem pular etapa."), verificacao),
                (None, janela, verificacao))),
            (("_im_corporativo_s7", "_co17_encontro_kaua", "_pp_corporativo_s7", "_im_corporativo_s8"), (
                (None, janela, verificacao),)),
            (("_co_18_implantacao_avaliacao",), (
                ("co_ok_janela", _("A janela fecha às quatro da manhã. Falta cumprir o roteiro, um passo de cada vez."), manutencao),
                (None, _("A carga das descrições antigas parou no meio. Falta acertar isso com a equipe."), transicao))),
        )

    def _cc_saude():
        ciclo, entrevista, classificacao, casos_uso = "saude_reg_ciclo", "saude_reg_entrevista", "saude_reg_classificacao", "saude_reg_casos_uso"
        inspecao, arquitetura, testes, implantacao = "saude_reg_inspecao", "saude_reg_arquitetura", "saude_reg_testes", "saude_reg_implantacao"
        separar = _("A entrevista está anotada. Falta separar requisito de desejo.")
        terminar = _("Falta terminar o cadastro de pacientes e pedir revisão.")
        no_ar = _("Os testes estão registrados. Falta colocar o sistema no ar.")
        resumos = _("A [NOME_DOUTORA_2] achou um jeito mais rápido de fazer os resumos do grupo. Falta ela contar como.")
        return (
            (("_scene_1_quarto",), (
                ("contato_developer_requirements", _("A vaga escolhida é a do ByeByeFumo. Falta se preparar para o primeiro dia."), None),
                (None, _("A [NOME_DEVELOPER_REQUIREMENTS] vai apresentar a equipe. Falta a primeira reunião do projeto."), None))),
            (("_scene_3_reuniao_inicial", "_scene_4_retorno_casa"), (
                (ciclo, _("Falta a reunião de abertura do projeto."), None),
                (None, _("O projeto tem seis etapas, e a primeira é ouvir quem vai usar o sistema. Falta começar."), ciclo))),
            (("_pp_saude_s1",), (
                (None, _("O roteiro da entrevista ainda está em branco."), ciclo),)),
            (("_scene_5_preparacao_entrevista",), (
                (None, _("O roteiro está pronto. Falta entrevistar as médicas."), ciclo),)),
            (("_scene_6_entrevista_stakeholders",), (
                ("saude_d6_abertura", _("As médicas usam o sistema todo dia. Falta escolher a primeira pergunta."), ciclo),
                ("saude_d6_ambiguidade", _("Falta entender do que cada médica precisa primeiro."), ciclo),
                (entrevista, _("Falta passar as anotações para o notebook."), ciclo),
                (None, separar, entrevista))),
            (("_scene_7_avaliacao_requisitos", "_scene_8_cafe_informal", "_scene_9_retorno_casa_sem2", "_agenda_saude_s3_terca"), (
                (classificacao, separar, entrevista),
                (None, _("A lista está separada por tipo. Falta montar o documento de requisitos."), classificacao))),
            (("_pp_saude_s2",), (
                (None, _("A [NOME_DOUTORA_1] quer relatórios, e a [NOME_DOUTORA_2] quer avisos. Falta combinar o que vem primeiro."), entrevista),)),
            (("_scene_10_criacao_casos_uso", "_scene_11_almoco_equipe"), (
                (casos_uso, _("Falta escrever os casos de uso, começando pelo cadastro do paciente."), classificacao),
                (None, _("Os casos de uso estão no rascunho. Falta a [NOME_DEVELOPER_QUALITY] revisar."), casos_uso))),
            (("_scene_12_especificacao_requisitos",), (
                (inspecao, _("Falta inspecionar os requisitos antes de fechar o documento."), casos_uso),
                (None, _("O documento foi revisado. Falta conferir se ninguém entende de dois jeitos."), inspecao))),
            (("_agenda_saude_s3_quinta", "_scene_13_retorno_casa_sem3"), (
                (None, _("A [NOME_DOUTORA_2] quer saber no mesmo dia quando um paciente faltar ao retorno. Falta confirmar o critério com ela."), inspecao),)),
            (("_pp_saude_s3",), (
                (None, _("Semana que vem tem arquitetura. Falta escolher como montar o sistema."), inspecao),)),
            (("_scene_14_discussao_arquitetura", "_agenda_saude_s4_terca", "_agenda_saude_s4_quinta", "_scene_15_aniversario_surpresa", "_pp_saude_s4"), (
                (arquitetura, _("Falta escolher a arquitetura e anotar o motivo."), inspecao),
                ("saude_negociacao_escopo", _("A arquitetura foi escolhida. Falta desenhar os módulos e o banco."), arquitetura),
                (None, _("O pedido da [NOME_DOUTORA_1] está combinado. Falta investigar a integração com o Adeus Cigarro."), arquitetura))),
            (("_scene_16_reuniao_gerenciamento", "_scene_17_tarde_estudos_tecnicos"), (
                ("saude_plano", _("Nem tudo cabe na primeira entrega. Falta escolher o que entra."), arquitetura),
                (None, _("O cronograma está fechado. Falta tirar os dois itens do papel."), inspecao))),
            (("_pp_saude_s5",), (
                (None, resumos, inspecao),)),
            (("_scene_17b_resumos_ia",), (
                ("sa_ia_ok_hoje", resumos, inspecao),
                ("sa_ia_ok_requisito", _("Catorze anotações já saíram do Instituto. Falta escrever o pedido do jeito certo."), inspecao),
                (None, _("O resumo com IA virou um pedido escrito. Falta começar o código do cadastro."), casos_uso))),
            (("_scene_18_codificacao_implementacao",), (
                (6, _("O cadastro de pacientes é seu. Falta testar cada parte antes de entregar."), casos_uso),
                (None, terminar, casos_uso))),
            (("_im_saude_s6", "_scene_18_2_codificacao_final"), (
                (None, terminar, casos_uso),)),
            (("_pp_saude_s6",), (
                (None, _("O cadastro já tem código. Falta a semana de testes."), casos_uso),)),
            (("_scene_19_testes_seguranca",), (
                (testes, _("Falta ver o resultado de cada teste antes de dar o ok."), inspecao),
                (7, _("Falta conferir quem consegue abrir o histórico de um paciente."), testes),
                (None, no_ar, testes))),
            (("_im_saude_s7", "_s19_encontro_sonia", "_pp_saude_s7"), (
                (None, no_ar, testes),)),
            (("_scene_20_deploy_final",), (
                (implantacao, _("Falta passar pelo checklist antes de publicar."), testes),
                (None, _("O checklist está registrado. Falta a apresentação para o Instituto."), implantacao))),
            (("_scene_21_avaliacao_final",), (
                ("final_grade", _("O sistema está no ar. Falta apresentar o resultado às médicas."), implantacao),
                (None, _("O resultado foi apresentado. Falta ver o sistema na rotina do ambulatório."), implantacao))),
        )

    CADERNO_CONTINUAR = {
        rota: {cena: passos for cenas, passos in linhas for cena in cenas}
        for rota, linhas in (("startup", _cc_startup()), ("corporativo", _cc_corporativo()), ("saude", _cc_saude()))}

    def caderno_passo_encerrado(fim):
        if isinstance(fim, int):
            return fim in store.im_feitas.get(current_route(), {})
        return (fim in store.aprendizagem or fim in store.registros or fim in store.planejamentos
                or bool(getattr(store, fim, None)))

    def caderno_continuar():
        """O que falta agora na história, com o registro ligado (None se ainda não foi encontrado).
        None quando a cena não deixa nada pendente."""
        cenas = CADERNO_CONTINUAR[current_route()]
        # A cena mais de dentro vale primeiro: o tempo livre e os momentos especiais acontecem dentro de outra.
        for cena in reversed(renpy.game.contexts[0].get_return_stack()):
            for fim, texto, registro in cenas.get(cena, ()):
                if fim is None or not caderno_passo_encerrado(fim):
                    return {"texto": texto, "registro": registro if registro in store.registros else None}
        return None
