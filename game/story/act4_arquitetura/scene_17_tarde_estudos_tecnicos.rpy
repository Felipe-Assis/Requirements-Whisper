# Acertos do quiz extra; None quando o jogador não fez as perguntas extras.
default acertos_extra = None

init python:
    def sa_mensagem_resumos(st, at):
        # A mensagem da Nathalia fica na tela enquanto a semana fecha.
        tam = 36 if texto_maior_ativo() else 30
        return Window(VBox(
            Text(NOME_DOUTORA_2, size=tam - 4, bold=True, color="#1f5f8b"),
            Text(__("Descobri um jeito de fazer os resumos do grupo bem mais rápido! Segunda eu conto 🙂"), size=tam, color="#16212b"),
            spacing=10), style="empty", background=Solid("#f4f8fb"), padding=(34, 28), xsize=860), None

image sa_mensagem_resumos = DynamicDisplayable(sa_mensagem_resumos)

label scene_17_tarde_estudos_tecnicos:
    $ set_available("developer_coding", "developer_management", "developer_requirements", "developer_project", "developer_security", "developer_test")

    play music music_office_relaxed fadein 1.0
    scene bg escritorio_interior_tarde_ocupado
    with dissolve

    $ advance_minutes(11)
    "{i}Após a reunião de gerenciamento, a equipe retorna ao trabalho. Você decide aproveitar a tarde para revisar algumas teorias essenciais no notebook.{/i}"

    play sound "audio/effects/notebook_open.ogg"
    show item notebook_aberto as notebook at notebook_na_mesa
    "{i}Você abre seu material digital e encontra uma lista de tópicos para revisar:{/i}"

    window hide
    pause 0.7
    $ anotacoes_disponiveis.add("sa_doc_topicos_tecnicos")
    call screen av_documento_tela(sa_material_estudos("sa_doc_topicos_tecnicos"))
    window show

    # Minijogo didático: quiz de revisão rápida
    "{i}No fim do material há duas perguntas. Você abre o caderno para anotar as respostas.{/i}" id scene_17_tarde_estudos_tecnicos_822dc8d4
    $ acertos_quiz = 0
    $ acertos_extra = None

    menu (tipo="trabalho", questao="scene_17_tarde_estudos_tecnicos_questao_1"):
        "O que é um critério de aceitação eficaz para um requisito?"
        "Deve ser objetivo, mensurável e validável." (ajuda=True, orientacao=_("Um critério de aceitação precisa permitir comparar o resultado observado com o esperado. Ser objetivo e mensurável evita aprovar o requisito apenas por gosto ou impressão.")):
            $ acertos_quiz += 1
            "Acertou! Dá para testar. Na Fagerström, 11 tem que ser recusado, e isso não depende de gosto." id scene_17_tarde_estudos_tecnicos_f4496544
        "Deve ser bonito e agradar a equipe.":
            "Não foi dessa vez. Bonito para quem? Com esse critério, ninguém sabe se o 11 passa." id scene_17_tarde_estudos_tecnicos_782d58bf
        "Serve só para a documentação ficar mais completa.":
            "Essa não. Se a ficha aceitar 11 na Fagerström, o teste precisa acusar o erro. Só preencher mais uma linha do documento não ajuda." id scene_17_tarde_estudos_tecnicos_04e1decf

    menu (tipo="trabalho", questao="scene_17_tarde_estudos_tecnicos_questao_2"):
        "O que significa 'code review'?"
        "Revisão do código por um colega para identificar melhorias e evitar bugs." (ajuda=True, orientacao=_("No code review, outra pessoa examina a alteração para encontrar defeitos e melhorar o entendimento. Isso complementa os testes e não se resume a comentários ou medição de desempenho.")):
            $ acertos_quiz += 1
            "Acertou! Quem escreveu a validação pode ter esquecido a ficha sem CPF. Outra pessoa, lendo o código, pode dar pela falta desse caso." id scene_17_tarde_estudos_tecnicos_ffbce705
        "Adicionar comentários bonitos no código.":
            "Essa não. Um comentário pode explicar o que a função faz. Na revisão, outra pessoa lê o que mudou e pode perguntar o que acontece se o CPF ficar em branco." id scene_17_tarde_estudos_tecnicos_dfdcf6a1
        "Testar a performance do sistema.":
            "Não foi dessa vez. Cronometrar a busca mede o desempenho. Na revisão, um colega lê o código da busca." id scene_17_tarde_estudos_tecnicos_dbb49ae0

    "Você acerta [acertos_quiz] de 2 perguntas no quiz."

    menu (tipo="trabalho"):
        "Deseja estudar mais e fazer mais questões, ou avançar?"
        "Sim, quero responder mais perguntas!":
            $ acertos_extra = 0
            menu (tipo="trabalho", questao="scene_17_tarde_estudos_tecnicos_questao_3"):
                "O que é TDD (Test Driven Development)?"
                "Desenvolver testes antes do código de produção." (ajuda=True, orientacao=_("No TDD, um teste explicita primeiro o comportamento esperado. Em seguida se escreve o código que o faz passar; testar apenas no fim não orienta a implementação da mesma forma.")):
                    $ acertos_extra += 1
                    "Acertou! Primeiro vem o teste. Por exemplo, você tenta cadastrar a mesma ficha duas vezes. Só depois escreve o código que impede a duplicação." id scene_17_tarde_estudos_tecnicos_69c29a96
                "Testar apenas depois de tudo pronto.":
                    "Você inverteu a ordem. Primeiro escreve o teste que recusa a ficha duplicada. Aí faz o código passar nele." id scene_17_tarde_estudos_tecnicos_b848c4e5
                "É um relatório de bugs.":
                    "Essa não. O relatório conta o que deu errado. No TDD, o teste vem antes do código que vai fazê-lo passar." id scene_17_tarde_estudos_tecnicos_4fc6cb75

            menu (tipo="trabalho", questao="scene_17_tarde_estudos_tecnicos_questao_4"):
                "Qual característica de qualidade diz quão fácil é manter o software com o tempo?"
                "Manutenibilidade." (ajuda=True, orientacao=_("Manutenibilidade trata do esforço para compreender, corrigir e evoluir o software. Eficiência mede uso de recursos; portabilidade trata da mudança de ambiente.")):
                    $ acertos_extra += 1
                    "Acertou! Se amanhã a regra de cadastro mudar, quanto trabalho vai dar para achar o trecho e corrigir?" id scene_17_tarde_estudos_tecnicos_253e45f6
                "Eficiência.":
                    "Essa não. A busca pode ser rápida e ainda dar um trabalhão para corrigir. A resposta é manutenibilidade." id scene_17_tarde_estudos_tecnicos_b3b5fdf1
                "Portabilidade.":
                    "Essa não. Portabilidade é poder levar o sistema para outro ambiente. A facilidade de fazer uma correção é manutenibilidade." id scene_17_tarde_estudos_tecnicos_28d9c24b

            "Você acerta [acertos_extra] de 2 perguntas no quiz extra."
            "{i}Na margem, quase não sobra espaço para escrever “manutenibilidade” por inteiro.{/i}" id scene_17_tarde_estudos_tecnicos_cb308762

            # Meia hora depois: ainda é tarde, e o tempo livre da semana vem em seguida.
            scene bg escritorio_interior_tarde_ocupado
            with fade
            $ advance_minutes(32)
        "Prefiro avançar para as próximas tarefas.":
            "{i}Você guarda as duas questões extras para outro dia e confere as respostas que marcou até aqui.{/i}" id scene_17_tarde_estudos_tecnicos_366dfb95
            hide notebook with dissolve

    # Estatísticas/resumo de desempenho do estudo
    $ total_acertos = acertos_quiz
    if acertos_extra is not None:
        $ total_acertos += acertos_extra
        $ total_perguntas = 4
    else:
        $ total_perguntas = 2

    "{i}Você vira a folha de lado. Entre a última resposta e a borda ainda cabe uma conta.{/i}" id scene_17_tarde_estudos_tecnicos_64fe4a48
    "{i}No fim da página, você soma os acertos a lápis. [total_acertos] de [total_perguntas].{/i}" id scene_17_tarde_estudos_tecnicos_a40f2d18

    if total_acertos == total_perguntas:
        "{i}Você fecha o notebook com a página de anotações cheia.{/i}" id scene_17_tarde_estudos_tecnicos_fa8cf975
        $ inventario.append("medalha_estudioso")
        play sound "audio/effects/recompensa.ogg"
    elif total_acertos >= (total_perguntas // 2):
        "{i}Você circula o que errou e deixa espaço ao lado para escrever um exemplo do projeto.{/i}"
    else:
        "{i}Você volta à primeira questão que errou. Na margem da página, anota o que quer perguntar à equipe.{/i}" id scene_17_tarde_estudos_tecnicos_7f557928

    menu (tipo="conversa"):
        "Quer se aprofundar em alguma coisa?"
        "Sim, quero falar com [NOME_DEVELOPER_QUALITY] sobre qualidade de software.":
            show developer_quality positive at sa_lugar(right_zoom)
            developer_quality "Dá uma olhada na ISO/IEC 25010. Ela divide a qualidade em partes: manutenibilidade, usabilidade, confiabilidade, segurança... Eu começaria por manutenibilidade."
            developer_quality "Ah, eu tenho um modelo de checklist pra revisar requisito e código. Vou te mandar por e-mail!" id scene_17_tarde_estudos_tecnicos_c4cf07e1
            $ add_friendship_point("developer_quality", 1)
            $ inventario.append("checklist_qualidade")
            hide developer_quality
        "Prefiro consultar [NOME_DEVELOPER_AI] para discutir machine learning.":
            show developer_ai positive at sa_lugar(right_zoom)
            developer_ai "Topa uma call? Eu abro uns notebooks de classificação, de clusterização, e até uns exemplos reais de predição de exame médico." id scene_17_tarde_estudos_tecnicos_af359fe0
            developer_ai "Ah, e tem um monte de dataset público pra você brincar com algoritmo sem medo!" id scene_17_tarde_estudos_tecnicos_0acf9764
            $ add_friendship_point("developer_ai", 1)
            $ inventario.append("notebook_ml_exemplo")
            hide developer_ai
        "Vou pesquisar por conta própria por enquanto.":
            "{i}Você decide seguir pelos seus próprios caminhos, mas anota dúvidas para discutir depois com a equipe.{/i}" id scene_17_tarde_estudos_tecnicos_4baa9303

    scene bg escritorio_tarde_bancada
    show developer_test mesa enthusiastic at sa_lugar(left_zoom)
    with corte_de_plano
    $ cam25_foco(0.33, 0.34, 1.18)
    developer_test "Quer revisar uns testes? Me chama! Praticando você pega muito mais rápido." id scene_17_tarde_estudos_tecnicos_76d475db
    $ cam25_foco(0.75, 0.42, 1.12, t=4.0)
    developer_test "Aliás, já que você tá aqui: monta comigo o quadro de rastreabilidade da primeira entrega? Cada critério ligado no requisito de onde veio e no teste que cobre."
    $ cam25_sai()
    call rast_atividade("saude_rast_acesso") from _rast_s17
    call screen av_documento_tela(notebook_documento("sa_doc_trilha"))
    if rast_lacuna_achada("saude_rast_acesso"):
        developer_test "C3 sem teste... Bem visto! Hoje mesmo eu escrevo um que tenta abrir o histórico com o perfil da recepção. Amanhã já entra na pipeline."
    else:
        developer_test "Quadro conferido. Semana que vem essa bateria roda inteira na pipeline."
    hide developer_test

    call sa_equipe_avisos from _s17_avisos
    $ inventario.append("anotacoes_tecnicas")
    "{i}Você salva as anotações como “estudos_final”. Já existe um “estudos_final”. Você acrescenta um 2 e fecha o notebook.{/i}"
    call im_intermissao(5) from _im_saude_s5
    $ time_at_least(19, 10)
    $ set_available('all')
    play music music_home_reflecting fadein 1.3
    scene bg quarto_noite
    with fade
    $ advance_minutes(18)

    scene bg quarto_noite_mesa
    with corte_de_plano
    $ cam25_foco(0.62, 0.45, 1.12, t=8.0, desfoque=0.0)
    "{i}Mais tarde, em casa, você compara suas anotações com o material das aulas. A parte de riscos ficou mais fácil de entender depois da reunião.{/i}" id scene_17_tarde_estudos_tecnicos_79c995fa
    $ cam25_sai()

    call recado_chegando from _recado_sa_s5
    # A última imagem da semana é a mensagem dela. A resposta vem na segunda, em scene_17b.
    call mensagem_recebida_entrada("doutora_2") from _sa_s5_mensagem_nathalia
    show doutora_2 portrait at retrato_remoto
    with dissolve
    doutora_2 "(mensagem) Descobri um jeito de fazer os resumos do grupo bem mais rápido! Segunda eu conto 🙂"
    # O mesmo ID do ponto de parada, que senão mandaria o recado de novo.
    $ papo_guardar("doutora_2", "fim_semana_5")
    hide doutora_2
    show sa_mensagem_resumos as ultima_imagem at Position(xalign=0.5, yanchor=0.5, ypos=330)
    with dissolve

    window hide
    pause 1.1
    window show

    "Fim da Semana 5" id scene_17_tarde_estudos_tecnicos_3ea72cf3
    hide ultima_imagem
    with dissolve

    return
