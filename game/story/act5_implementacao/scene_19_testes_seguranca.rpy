# Pontos da autoavaliação de maturidade (0 a 12): testes de segurança feitos
# hoje (até 6) mais as três respostas do questionário (até 6).
default s19_pontos_maturidade = 0

label scene_19_testes_seguranca:
    $ set_available("developer_management", "developer_requirements", "developer_project")

    scene bg escritorio_interior_manha_ocupado
    with fade

    $ set_time(9, 0)
    $ advance_minutes(10)
    "{i}Nove e dez da manhã. Na mesa de testes, [NOME_DEVELOPER_QUALITY] já abriu o checklist. Ao lado dela, [NOME_DEVELOPER_SECURITY] confere quem pode entrar no sistema.{/i}" id scene_19_testes_seguranca_b9444834

    scene bg escritorio_manha_bancada
    show developer_quality mesa serious at sa_lugar(left_zoom)
    show developer_security serious at sa_lugar(right_zoom)
    $ cam25_foco(0.3, 0.34, 1.16, t=0)
    with corte_de_plano

    if gente_foi_ao_jogo("developer_test"):
        developer_quality "O [NOME_DEVELOPER_TEST] já chegou hoje de manhã contando do jogo no Aterro. Pelo tempo que ele levou pra descrever os dois toques, achei que tinha feito gol!"
    if _fetapa("robo", "preparar"):
        "{i}Você conta à [NOME_DEVELOPER_QUALITY] que virou robô no Centro e recebeu uma ordem de uma palavra só. ANDA.{/i}"
        developer_quality "Até onde? Olha, se eu der esse teste pra duas pessoas, uma para na porta e a outra vai até a rua!"
    developer_quality "Abre o checklist comigo. Antes de dar o ok, vamos ver o que aconteceu em cada teste."
    $ cam25_foco(0.78, 0.34, 1.16, t=3.0)
    developer_security "Hoje é sem pressa. Uma brecha pequena já dá muita dor de cabeça." id scene_19_testes_seguranca_da51d96a
    $ cam25_sai()
    if "saude_reg_inspecao" in registros:
        call screen av_documento_tela(notebook_documento("sa_doc_fagerstrom"))
        developer_quality "Lembra dos quatro pares e da recusa do 11 que a gente anotou na inspeção? A ficha diz o que a gente tem que testar. Só que estar escrito ali ainda não quer dizer que passou, né?" id scene_19_testes_seguranca_230f3204
    if energia_cansaco():
        developer_quality "Vamos devagar no checklist hoje. Com esse sono todo, é fácil pular um teste sem perceber."

    if sa_cadastro_aberta:
        show developer_test thinking at sa_lugar(right_zoom2)
        $ sa_retorno_caso = next((caso for caso, resultado in sa_cadastro_resultados.items() if sa_cadastro_evidencia_atual(resultado) and resultado["indevida"]), None)
        if sa_retorno_caso is None:
            $ sa_retorno_caso = next((caso for caso in SA_CADASTRO_CASOS if caso not in sa_cadastro_resultados or not sa_cadastro_evidencia_atual(sa_cadastro_resultados[caso])), "duplicata")
        $ sa_cadastro_ensaiar(sa_retorno_caso)
        if sa_cadastro_resultados[sa_retorno_caso]["indevida"]:
            developer_test "Rodei de novo a sequência que você guardou. A tentativa foi interrompida, mas a ficha já tinha entrado na cópia. Mexer só no aviso não resolve, tem que acertar a ordem da gravação."
        elif sa_cadastro_resultados[sa_retorno_caso]["resultado"] == "requisito_pendente":
            developer_test "Rodei de novo o caso sem CPF, e a regra ainda depende da confirmação clínica. Esse ensaio não dá pra contar como cadastro aprovado."
        else:
            developer_test "Rodei de novo um caso na sequência guardada e comparei as fichas de antes e de depois. Tá tudo no notebook. Ajuda, mas hoje ainda tem os testes de acesso e de segurança."
        hide developer_test
        with dissolve

    # C07: de manhã, na mesa, o rascunho passa. A Dra. Nathalia digita à tarde (saude_ficha_volta).
    if not renpy.is_skipping():
        show developer_test enthusiastic at sa_lugar(right_zoom2)
        with dissolve
        developer_test "Antes do checklist, olha isso: o sistema antigo e o nosso, com a mesma ficha. Eu derrubo a rede nos dois."
        call teste_animado("sa_ficha") from _s19_teste_ficha
        if _return == "perguntar":
            developer_quality "Os três campos voltaram. De tarde é com a [NOME_DOUTORA_2] digitando, no consultório dela. A gente confirma com ela como mostrar o que falta."
        elif _return == "salva":
            developer_quality "Os campos voltaram, mas ainda falta resposta. Vamos levar como rascunho. De tarde é com a [NOME_DOUTORA_2] digitando, no consultório dela."
        else:
            developer_quality "Na mesa, passou. De tarde é com a [NOME_DOUTORA_2] digitando, no consultório dela."
        hide developer_test
        with dissolve

    # Exibe checklist baseado nos artefatos reais
    "{i}No notebook, você abre o checklist de testes:{/i}"
    window hide
    pause 1.2
    $ anotacoes_disponiveis.add("sa_doc_checklist_testes")
    call screen av_documento_tela(sa_material_estudos("sa_doc_checklist_testes"))
    window show

    $ testes_realizados = []
    $ checklist_opcoes = ["unidade", "integracao", "permissoes", "injeção", "cobertura", "autenticacao", "logs", "backup"]
    $ bugs_encontrados = 0
    $ vulnerabilidades = 0

    $ revisoes = 0
    while revisoes < 4:
        menu (tipo="trabalho"):
            "Por onde começar os testes?"
            "Testes de unidade" if "unidade" in checklist_opcoes:
                $ testes_realizados.append("unidade")
                $ checklist_opcoes.remove("unidade")
                show developer_test enthusiastic at sa_lugar(right_zoom2)
                with dissolve
                developer_test "Boa! Teste de unidade pega a falha logo de cara. Olha aí, já achei um bug na função de cadastro de paciente!" id scene_19_testes_seguranca_c43d49ff
                $ bugs_encontrados += 1
                hide developer_test with dissolve
            "Testes de integração" if "integracao" in checklist_opcoes:
                $ testes_realizados.append("integracao")
                $ checklist_opcoes.remove("integracao")
                show developer_quality mesa positive at sa_lugar(left_zoom)
                with corte_de_plano
                developer_quality "Boa escolha! Aqui a gente pega o erro na conversa entre os módulos: o relatório que não exporta, a notificação que não chega." id scene_19_testes_seguranca_59d071e0
                hide developer_quality with dissolve
            "Validação de permissões" if "permissoes" in checklist_opcoes:
                $ testes_realizados.append("permissoes")
                $ checklist_opcoes.remove("permissoes")
                show developer_security thinking at sa_lugar(right_zoom)
                with corte_de_plano
                if rast_lacuna_achada("saude_rast_acesso"):
                    developer_security "A recepção abrindo o histórico, o teste do quadro já tinha pegado. Sobrou outro: o perfil administrativo vê relatório clínico sem precisar. Esse tem que corrigir logo."
                else:
                    developer_security "Olha aqui, um usuário comum entrando onde não devia. Papel mal definido dá problema sério, corrige isso logo." id scene_19_testes_seguranca_02231ca8
                $ vulnerabilidades += 1
                hide developer_security with dissolve
            "Testes de injeção" if "injeção" in checklist_opcoes:
                $ testes_realizados.append("injeção")
                $ checklist_opcoes.remove("injeção")
                show developer_security enthusiastic at sa_lugar(right_zoom)
                with corte_de_plano
                developer_security "Achou um campo vulnerável a SQL Injection. Anota, que esse a gente corrige já!" id scene_19_testes_seguranca_4fa433cf
                $ vulnerabilidades += 1
                hide developer_security with dissolve
            "Cobertura de código" if "cobertura" in checklist_opcoes:
                $ testes_realizados.append("cobertura")
                $ checklist_opcoes.remove("cobertura")
                show developer_quality mesa serious at sa_lugar(left_zoom)
                with dissolve
                "{i}O relatório mostra 82\% de cobertura. O que falta está nas telas de relatório.{/i}"
                developer_quality "Passou de 80\%. Agora abre a parte dos relatórios comigo, que eu quero ver o que ficou sem teste." id scene_19_testes_seguranca_91a8a086
                hide developer_quality with dissolve
            "Testes de autenticação" if "autenticacao" in checklist_opcoes:
                $ testes_realizados.append("autenticacao")
                $ checklist_opcoes.remove("autenticacao")
                show developer_security serious at sa_lugar(right_zoom)
                with dissolve
                developer_security "Confere duas coisas: se o link de recuperar a senha expira direito e se o login bloqueia depois de algumas tentativas erradas." id scene_19_testes_seguranca_b0adc981
                "{i}O login bloqueia depois de cinco tentativas, e o link de recuperação expira em uma hora.{/i}"
                hide developer_security with dissolve
            "Verificação de logs e backups" if "logs" in checklist_opcoes or "backup" in checklist_opcoes:
                if "logs" in checklist_opcoes:
                    $ testes_realizados.append("logs")
                    $ checklist_opcoes.remove("logs")
                    show developer_ai positive at sa_lugar(right_zoom2)
                    with dissolve
                    developer_ai "Com log bem feito, fica fácil entender um incidente e rastrear bug. E se der pra mandar isso automático pra um SIEM, melhor ainda!" id scene_19_testes_seguranca_03f07b77
                    hide developer_ai with dissolve
                if "backup" in checklist_opcoes:
                    $ testes_realizados.append("backup")
                    $ checklist_opcoes.remove("backup")
                    show developer_test positive at sa_lugar(right_zoom2)
                    with dissolve
                    developer_test "E restaurar, você testou? Só simulando pra saber se o backup funciona." id scene_19_testes_seguranca_ea57c31b
                    if not pista_tem("saude_p_backup"):
                        "{i}A cópia abre no ambiente de teste com todas as fichas.{/i}"
                    hide developer_test with dissolve
        $ revisoes += 1

    $ registrar("saude_reg_testes")

    # Inclusão da avaliação de conformidade (questionário de maturidade)
    "{i}Antes da reunião de fechamento, [NOME_DEVELOPER_SECURITY] sugere uma autoavaliação rápida usando o modelo de maturidade de privacidade e segurança.{/i}"

    show developer_security serious at sa_lugar(right_zoom)
    with dissolve
    $ cam25_foco(0.72, 0.32, 1.14, t=6.0)
    developer_security "Funciona assim: cada teste de segurança de hoje vale dois pontos, no máximo seis. Depois vêm três perguntas sobre como o time trabalha."
    developer_security "Prática adequada vale 2 pontos, meia solução vale 1 e o resto vale 0. Sem chutar pra cima, combinado?"
    $ cam25_sai()

    # Testes de segurança feitos hoje: 2 pontos cada, até 3 testes.
    $ s19_pontos_maturidade = 2 * min(3, len([t for t in ("permissoes", "injeção", "autenticacao", "logs") if t in testes_realizados]))

    menu (tipo="trabalho", questao="scene_19_testes_seguranca_questao_1"):
        "Os relatórios de pesquisa da [NOME_DOUTORA_1] exportam dados de pacientes. O que o time faz?"
        "Anonimiza antes de exportar: tira nome, CPF e contato e confere se ainda dá pra identificar alguém pelos outros dados." (ajuda=True, orientacao=_("O relatório de pesquisa precisa dos indicadores, não da identificação dos pacientes. Retirar nome, CPF e contato reduz a exposição; uma senha sozinha mantém esses dados no arquivo.")):
            $ s19_pontos_maturidade += 2
            developer_security "Isso. A pesquisa precisa dos números, ninguém ali precisa saber quem é o paciente. É o que a LGPD pede."
        "Coloca senha no arquivo exportado.":
            $ s19_pontos_maturidade += 1
            developer_security "Ajuda, mas é meia solução. Se a senha vaza, vai tudo junto, com nome e CPF."
        "Envia a planilha completa só para a [NOME_DOUTORA_1], que é a responsável pela pesquisa.":
            developer_security "Eu confio nela, mas isso não protege o arquivo. Planilha se perde, vai pro e-mail errado, fica num pendrive."

    menu (tipo="trabalho", questao="scene_19_testes_seguranca_questao_2"):
        "Alguém alterou o peso de um paciente no prontuário. Como saber quem foi?"
        "Pelo log de auditoria: usuário, data, campo e valor anterior." (ajuda=True, orientacao=_("O log relaciona a alteração ao usuário, momento, campo e valor anterior. Comparar backups pode mostrar a diferença, mas não demonstra por si quem realizou a mudança.")):
            $ s19_pontos_maturidade += 2
            developer_security "Exato. Em prontuário, rastreabilidade tem que ser requisito. A gente precisa saber quem mudou o dado e quando."
        "Restaurando o backup da véspera e comparando.":
            $ s19_pontos_maturidade += 1
            developer_security "Assim você vê o que mudou, mas não quem mudou. E dá um trabalho enorme."
        "Perguntando no grupo da equipe médica.":
            developer_security "Aí depende da memória de cada um. Não dá pra auditar assim."

    menu (tipo="trabalho", questao="scene_19_testes_seguranca_questao_3"):
        "E se houver um vazamento de dados amanhã?"
        "Seguir o plano de resposta: conter, avaliar o impacto e avisar o Instituto, os pacientes afetados e, se o risco for relevante, a ANPD." (ajuda=True, orientacao=_("Um plano de resposta define como conter o vazamento, avaliar seu impacto e comunicar os afetados. Isso permite agir com responsabilidades claras em vez de improvisar ou ocultar o incidente.")):
            $ s19_pontos_maturidade += 2
            developer_security "Isso. Com o plano escrito, ninguém precisa improvisar no meio da confusão."
        "Corrigir a falha logo e avisar só se alguém perguntar.":
            developer_security "E se ninguém perguntar, ninguém fica sabendo? O certo é avisar o Instituto, ver o que saiu e seguir o plano pra decidir quem mais precisa saber."
        "Ainda não temos plano, mas a gente resolve na hora.":
            $ s19_pontos_maturidade += 1
            developer_security "Pelo menos você falou. Vou anotar aqui que ainda falta preparar o plano. Antes do deploy isso tem que estar pronto."
    hide developer_security
    with dissolve

    $ maturidade_percentual = s19_pontos_maturidade * 100 // 12
    if maturidade_percentual >= 91:
        $ nivel_maturidade = "Excelente"
    elif maturidade_percentual >= 71:
        $ nivel_maturidade = "Avançado"
    elif maturidade_percentual >= 41:
        $ nivel_maturidade = "Básico"
    elif maturidade_percentual >= 11:
        $ nivel_maturidade = "Inicial"
    else:
        $ nivel_maturidade = "Inexistente"

    show developer_quality mesa positive at sa_lugar(left_zoom)
    $ cam25_foco(0.34, 0.3, 1.22)
    developer_quality "Juntei os testes de hoje com as três respostas. A gente tá no nível [nivel_maturidade]." id scene_19_testes_seguranca_ae69a02b
    if maturidade_percentual < 91:
        show developer_quality mesa thinking at sa_lugar(left_zoom)
        developer_quality "Pra chegar no Excelente, falta testar mais a segurança ou fechar o que ficou pela metade."
    hide developer_quality

    show developer_security thinking at sa_lugar(right_zoom)
    with dissolve
    $ cam25_sai()
    developer_security "Mantenham o checklist atualizado, por favor. O que a gente conseguir resolver agora já diminui o risco na hora de publicar." id scene_19_testes_seguranca_26108af3
    hide developer_security

    # Padding: Revisão coletiva e resolução colaborativa de bugs/vulns
    $ telas_etapa = "teste" if rast_lacuna_achada("saude_rast_acesso") else "teste_falha"
    scene bg escritorio_interior_tarde_ocupado
    with passa_o_tempo
    $ time_at_least(14, 0)
    play sound "audio/effects/ambiente_reuniao.ogg"
    "{i}À tarde, o time se reúne para debater as vulnerabilidades e bugs encontrados, documentando as correções e discutindo oportunidades de melhoria contínua.{/i}"

    # O critério C3 do quadro de rastreabilidade (scene_17): com o teste
    # escrito, a falha nem chegou; sem ele, aparece agora.
    if rast_lacuna_achada("saude_rast_acesso"):
        show developer_test confident at sa_lugar(right_zoom2)
        with dissolve
        developer_test "Boa notícia! Lembra do teste do quadro? Ele pegou a recepção abrindo o histórico inteiro, e o [NOME_DEVELOPER_CODING] corrigiu no mesmo dia."
        hide developer_test
        with dissolve
    else:
        show developer_security serious at sa_lugar(right_zoom)
        show developer_test thinking at sa_lugar(right_zoom2)
        with dissolve
        $ cam25_foco(0.68, 0.36, 1.18)
        developer_security "Antes do almoço eu rodei a revisão de papéis. A falha mais séria é que o perfil da recepção abre o histórico de saúde inteiro. Diagnóstico, escalas, tudo."
        $ cam25_foco(0.48, 0.36, 1.18)
        developer_test "Voltei naquele quadro de rastreabilidade que a gente montou duas semanas atrás. O critério tava lá, C3: recepção abre o histórico, acesso negado. Só que nenhum teste cobria. Foi aí que passou."
        $ cam25_sai()
        developer_test "Já escrevi o teste que faltava. Agora ele roda em todo commit, e a correção só entra se ele passar."
        hide developer_security
        hide developer_test
        with dissolve

    # Pequena ramificação: pedir ajuda
    menu (tipo="trabalho"):
        "Enfrenta dificuldade para corrigir uma falha crítica. O que faz?"
        "Chama [NOME_DEVELOPER_CODING] para revisar código seguro.":
            show developer_coding serious at sa_lugar(right_zoom2)
            with dissolve
            developer_coding "Vamos ver isso junto, linha por linha. Nessa parte eu também prefiro mais alguém olhando." id scene_19_testes_seguranca_80efaa9a
            hide developer_coding
            with dissolve
        "Solicita apoio de [NOME_DEVELOPER_AI] para automatizar testes de segurança.":
            show developer_ai thinking at sa_lugar(left_zoom)
            with dissolve
            developer_ai "Eu tenho um script de fuzzing que acha falha bem mais rápido. Vou te mandar!" id scene_19_testes_seguranca_c246f349
            hide developer_ai
            with dissolve
        "Procura documentação e fóruns especializados.":
            "{i}Você encontra boas práticas nos fóruns. Para chegar à correção mais rápido, ainda vale conferir com a equipe como elas se aplicam ao código de vocês.{/i}" id scene_19_testes_seguranca_5c92d38c
        "Lembrar ao [NOME_DEVELOPER_SECURITY] da senha emprestada: a recepção entra com a senha da médica" (tipo="pista") if pista_tem("saude_p_papeis"):
            $ pista_usar("saude_p_papeis")
            show developer_security thinking at sa_lugar(right_zoom)
            with dissolve
            if rast_lacuna_achada("saude_rast_acesso"):
                developer_security "A senha emprestada... O teste garante que o perfil da recepção não abre o histórico. Mas se a recepção entra com a senha da doutora, o teste passa e o problema continua."
            else:
                developer_security "A senha emprestada... Então corrigir o perfil não basta. Se a recepção continuar com a senha da doutora, a pessoa errada abre o histórico e na trilha fica o nome da médica."
            developer_security "São duas coisas pra fazer: um login pra cada pessoa da recepção, com agenda e cadastro, e uma conversa com a [NOME_DOUTORA_2] sobre senha emprestada."
            "{i}Vocês escrevem juntos para a [NOME_DOUTORA_2], sem culpar ninguém: cada pessoa da recepção vai ter login próprio, com agenda e cadastro.{/i}"
            $ add_friendship_point("developer_security", 0.5)
            hide developer_security
            with dissolve

    $ rw_gesto("sol")
    "{i}No começo da tarde, a correção passa nos testes e segue para revisão.{/i}"
    $ telas_etapa = "teste"
    $ energia_gastar(1, _("dia inteiro caçando bugs"))
    call saude_ficha_volta from _s19_ficha_volta

    # Tempo livre da semana 7. A cena seguinte já troca o fundo.
    call im_intermissao(7) from _im_saude_s7
    $ time_at_least(19, 10)

    # Fechamento: Reflexão e estatísticas
    scene bg escritorio_interior_noite_ocupado
    with passa_o_tempo
    "{i}No fim do expediente, você guarda no checklist os resultados e o que falta testar.{/i}"

    # Feedback final e conquistas
    if bugs_encontrados + vulnerabilidades >= 3:
        "{i}Você desbloqueou a conquista: 'Caça a Bugs e Vulnerabilidades'!{/i}"
        $ inventario.append("conquista_bug_vuln")
        play sound "audio/effects/recompensa.ogg"
    if maturidade_percentual >= 91:
        "{i}Time em nível 'Excelente': conquista 'Privacidade Levada a Sério' adicionada ao inventário!{/i}"
        $ inventario.append("conquista_guardiao_privacidade")
        play sound "audio/effects/recompensa.ogg"

    call encontro_sonia from _s19_encontro_sonia

    # Em casa, a equipe volta a poder escrever.
    $ set_available('all')
    scene bg quarto_noite
    with fade
    "{i}Já em casa, você ainda pensa na lista do que falta testar.{/i}" id scene_19_testes_seguranca_24702855
    call recado_chegando from _recado_sa_s7
    # Se ainda couber, chega mais um: o sonho de César só faz sentido antes da implantação.
    $ recados_entregar()

    if pista_tem("saude_p_memoria"):
        # A resposta vem no travamento da semana 8.
        call fecha_semana("sa_7") from _fecha_scene_19_testes_seguranca
        "{i}Fim da Semana 7\n\nO servidor de testes ainda reinicia toda madrugada. Ninguém sabe o que isso esconde.{/i}"
        hide ultima_imagem
        with dissolve
    else:
        call fecha_semana() from _fecha_scene_19_testes_seguranca_1
        "{i}Fim da Semana 7\n\nAgora existe um teste que tenta abrir o histórico com o perfil da recepção. Tem que dar acesso negado.{/i}" id scene_19_testes_seguranca_5b9c180d

    return
