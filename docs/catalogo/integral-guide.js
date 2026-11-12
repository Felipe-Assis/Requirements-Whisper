/* Guia editorial do jogo. Revisar junto dos contratos e evidências citados. */
window.RW_FULL_GUIDE = {
  "overview": {
    "premise": "Requirements Whisper acompanha um estágio de oito semanas em engenharia de software. A escolha da vaga leva a um projeto clínico, a um aplicativo financeiro ou à manutenção de um sistema corporativo. O trabalho passa por descoberta, entrevistas, especificação, arquitetura, planejamento, código, testes e entrega; café, ônibus, festas e conversas mostram as pessoas por trás das decisões.",
    "opening": "O despertador toca na República das Amendoeiras. No quarto, o jogador pega o notebook na escrivaninha e o celular no criado-mudo por clique ou Enter; bloco, caneta, mochila e garrafa completam o kit. Atualiza o currículo com nome opcional (Alex se ficar vazio) e gênero, lê três vagas e envia a candidatura. Não há seleção por idade nem sorteio de aprovação: a vaga escolhida determina a rota. A chegada da Saúde acontece em scene_2_escritorio; nas outras vagas, a apresentação começa na primeira cena própria.",
    "loop": "As cenas de trabalho alternam conversas, revisão e oficinas com tempo livre na cidade. O mapa conserva seus custos e o relógio do jogo. A agenda permite combinar estudo ou curso com a mentoria; as semanas 2, 3 e 4 têm blocos de terça e quinta previstos na cronologia. Um save antigo no meio da semana continua pelo fluxo legado até a próxima semana completa. Reserva não marca presença. O notebook reúne Registros, Documentos e Mensagens, incluindo agenda e entrega demonstrada. Joice participa das três rotas com uma rotina própria, visitas por convite e conversas que não substituem o trabalho da equipe. A aula aberta oferece hierarquia e feedback, critério observável e capacidade, com uma ideia que pode ser aplicada voluntariamente no instrumento do estágio. Entradas públicas do Instituto, Casarão e Torre Vértice podem ser visitadas nas três rotas. Biblioteca e laboratório são salas do Polo com horários e gates próprios; areia é sublocal da orla, sem novo marcador. Recepção e atendimento clínico enquadram observações autorizadas da Saúde, sem acesso livre às consultas. Mesma República entre rotas não exige residências novas. A Aceleradora oferece uma oficina aberta com Daiana como facilitadora convidada a partir da semana 2, sem abrir o trabalho privado da Startup. Os artefatos do notebook acompanham escolhas e casos já executados.",
    "duration": "São oito semanas narrativas por partida, com sete pontos de parada intermediários e epílogo. A estimativa de projeto é de 140–155 minutos por rota com tempo livre, ou 95–110 com a preferência de pular intermissões; esses valores vêm de docs/design/sistemas-intermissoes.md e não são uma medição de leitura desta entrega. Escolhas, rolagem, chat e atividades mudam o tempo real. Três rotas significam três partidas para conhecer os projetos completos.",
    "progress": "O save conserva amizade, registros, primeira tentativa das decisões, rascunhos, energia, oficinas, acordos e histórico por noite. A revisão de uma bancada só entra na entrega quando o jogador escolhe incorporá-la. O painel final separa comportamento observado da entrega, percurso de aprendizagem e relações. Amizade não compensa falha técnica; conversar ou marcar autoavaliação não equivale a demonstrar o produto.",
    "limitations": [
      "Este HTML consulta uma fotografia dos fontes e das mídias rastreadas. Não executa labels, carrega seu save ou chama o serviço de chat.",
      "Abertura, três rotas de oito semanas e epílogo permanecem. Arquivos, falas, testes e imagens não medem duração, diversão ou aprendizagem.",
      "As oficinas usam amostras fictícias. Incorporar uma revisão à partida não publica software de produção nem aprova módulos sem ensaio.",
      "Arrastar e soltar continua uma proposta. As operações atuais usam seleção e botões, com alternativa por teclado.",
      "O chat local filtra rota, marco e participantes. O serviço remoto conserva o contrato anterior e não foi validado com o contexto factual.",
      "A edição inglesa é parcial: 554 blocos narrativos ativos ainda estão em português; 174 foram arquivados com origem preservada. Recuperação e correção técnica não representam tradução integral.",
      "O protocolo de playtest está preparado; nenhuma sessão humana foi realizada nesta entrega."
    ]
  },
  "routes": [
    {
      "id": "saude",
      "name": "Saúde",
      "project": "Instituto XX · ByeByeFumo",
      "summary": "Um sistema web de apoio ao tratamento do tabagismo precisa acompanhar a rotina clínica sem transformar atendimento em preenchimento de tela. Emily apresenta uma equipe de oito especialistas; as doutoras Michelle e Nathalia trazem histórias, escalas, relatórios e notificações. A rota acompanha o projeto da primeira reunião à apresentação no Instituto, com recuperação de formulário, cadastro sem CPF, privacidade e segurança como questões concretas.",
      "arc": [
        {
          "title": "Semana 1 · Ato 1 · scene_1_quarto — a candidatura",
          "description": "A abertura compartilhada apresenta o quarto, os objetos e o currículo. A vaga de sistema web em parceria com a universidade escolhe a Saúde. A promessa de impacto social inicia a jornada, mas detalhes do cadastro e das integrações ainda terão de ser levantados.",
          "source": "game/story/act1_descoberta/scene_1_quarto.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · scene_2_escritorio — conhecer a equipe",
          "description": "Depois do ônibus, Emily recebe o protagonista no prédio do projeto. O escritório, os colegas e o ByeByeFumo dão rosto ao estágio. Os contatos entram no celular conforme a apresentação; estar no mesmo ambiente explica por que uma pessoa pode aparecer indisponível para mensagens.",
          "source": "game/story/act1_descoberta/scene_2_escritorio.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · scene_3_reuniao_inicial — o ciclo completo",
          "description": "A reunião apresenta elicitação, especificação, arquitetura, codificação, testes e implantação. O jogador pode perguntar por que cada etapa importa, como uma falha se propaga e como a equipe organiza o processo. Segurança aparece desde o começo, junto do primeiro registro no notebook.",
          "source": "game/story/act1_descoberta/scene_3_reuniao_inicial.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · scene_4_retorno_casa — levar perguntas para casa",
          "description": "O retorno à república permite organizar a primeira semana, abrir os contatos e preparar a próxima conversa. O bloco de tempo livre e o ponto de parada encerram a descoberta sem exigir explorar todos os lugares. A partir daqui a agenda distribui pessoas e atividades pela cidade.",
          "source": "game/story/act1_descoberta/scene_4_retorno_casa.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · scene_5_preparacao_entrevista — preparar a escuta",
          "description": "O trajeto e o café situam a preparação com Emily. O roteiro serve para descobrir situações de uso, não só pedir aprovação de uma solução desenhada. A forma de lidar com o atraso e de oferecer café constrói relação; o estudo de elicitação prepara a entrevista clínica.",
          "source": "game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · scene_6_entrevista_stakeholders — ouvir as médicas",
          "description": "Michelle e Nathalia descrevem o trabalho e disputam prioridade entre relatórios e notificações. Pedir um episódio recente ajuda a sair da lista abstrata de funcionalidades. A palavra “prático” precisa virar tarefa observável. Histórico de saúde, comorbidades, psiquiatria, álcool e tabagismo ampliam o levantamento.",
          "source": "game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · scene_7_avaliacao_requisitos — classificar e revisar",
          "description": "A equipe devolve feedback da entrevista. Três itens exigem distinguir requisito funcional, não funcional e desejo ainda não confirmado. O jogador recebe explicação e revisão orientada depois de uma resposta inadequada; a primeira tentativa continua registrada para o resumo de aprendizagem.",
          "source": "game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · scene_8_cafe_informal — aprender com colegas",
          "description": "No café, projetos antigos, hobbies, tarefas e perrengues abrem conversas diferentes. A revisão de código é discutida como prática de colaboração, com espaço para revisão própria e por pares. O conteúdo social aproxima a equipe antes da especificação, sem funcionar como entrevista com os stakeholders.",
          "source": "game/story/act2_levantamento/scene_8_cafe_informal.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · scene_9_retorno_casa_sem2 — consolidar o levantamento",
          "description": "A volta para casa fecha a semana de entrevistas e classificação. Notebook e contatos permitem reler o que foi registrado e conversar com quem está disponível. A próxima semana transforma situações clínicas em fluxos e critérios, em vez de tratar a primeira anotação como especificação pronta.",
          "source": "game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · scene_10_criacao_casos_uso — cadastro e exceções",
          "description": "Emily trabalha o UC1: Cadastro de Paciente, incluindo fluxos alternativos e palavras vagas. Quem observou o paciente sem CPF pode trazer essa pista: a alternativa provisória exige nome, data de nascimento e nome da mãe. É preciso confirmar essa regra; a oficina posterior mantém a pendência se ela não foi discutida.",
          "source": "game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · scene_11_almoco_equipe — escolher com quem sentar",
          "description": "Três mesas aproximam o jogador de Joseph e Heitor, César e Lucas, ou Daiana e Mateus. As conversas misturam trabalho e vida pessoal. A escolha distribui oportunidades de amizade e prepara o tom das cenas de código, qualidade e do aniversário; não muda qual projeto está sendo construído.",
          "source": "game/story/act3_especificacao/scene_11_almoco_equipe.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · scene_12_especificacao_requisitos — inspecionar antes de codar",
          "description": "Quatro inspeções encontram lacunas na escala HAD, na lista de substâncias, nas fronteiras da pontuação e na medição de desempenho. A escrita pede requisito e critério para avisar no mesmo dia a profissional quando um paciente faltar ao retorno. O feedback mostra por que informação ausente pode produzir implementações diferentes.",
          "source": "game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · scene_13_retorno_casa_sem3 — reler o documento",
          "description": "Em casa, a semana de casos de uso e inspeção vira material de estudo. O registro conserva o aprendizado e a escrita livre conserva o que foi redigido, mesmo quando ficou pendente. O fechamento dá lugar à arquitetura e à conversa sobre o que cabe na primeira entrega.",
          "source": "game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy"
        },
        {
          "title": "Semana 4 · Ato 4 · scene_14_discussao_arquitetura — decisão e acordo",
          "description": "Monolito, microsserviços e modularização progressiva recebem argumentos concretos. Michelle pede integração com o Adeus Cigarro; a equipe mostra o impacto sobre autosave e escalas. O jogador negocia entregar a base primeiro ou investigar agora com nova data. Prometer tudo ou recusar sem conversa leva à revisão, não a uma integração entregue.",
          "source": "game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy"
        },
        {
          "title": "Semana 4 · Ato 4 · scene_15_aniversario_surpresa — celebrar Mateus",
          "description": "Bolo, vaquinha, cartões, playlist, enfeites e slides oferecem formas de participar do aniversário de Mateus. Quem acompanhou o almoço reconhece melhor um detalhe da vida dele. A festa dá continuidade às relações do escritório antes de a cobrança do cronograma voltar ao centro.",
          "source": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy"
        },
        {
          "title": "Semana 5 · Ato 4 · scene_16_reuniao_gerenciamento — priorizar o trabalho",
          "description": "A equipe avalia ritmo, prazo e retrabalho. Cabem dois itens: autosave do histórico e cálculo HAD com aviso de resposta incompleta cobrem a necessidade; gráficos 3D e integração do Adeus Cigarro disputam a mesma capacidade. A conversa de riscos e organização do time procura sustentar a entrega combinada.",
          "source": "game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy"
        },
        {
          "title": "Semana 5 · Ato 4 · scene_17_tarde_estudos_tecnicos — estudar com retorno",
          "description": "Perguntas sobre critério de aceitação e code review conectam teoria e trabalho. É possível aprofundar o estudo ou seguir; qualidade e inteligência artificial abrem outros assuntos. Acertar todas as perguntas da tarde libera a Medalha de Estudo, enquanto os demais resultados recebem incentivo para continuar aprendendo.",
          "source": "game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy"
        },
        {
          "title": "Semana 6 · Ato 5 · scene_18_codificacao_implementacao — construir e ensaiar",
          "description": "Rapidez, boas práticas, pair programming e inovação arriscada alteram o desenvolvimento. A bancada de cadastro permite ordenar validação, duplicidade e gravação e observar fichas recusadas que foram gravadas cedo demais. Terminar à noite abre a escolha entre virar a madrugada ou descansar e revisar pela manhã. A imagem final de interface não apaga pendências do ensaio.",
          "source": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy"
        },
        {
          "title": "Semana 6 · Ato 5 · scene_18_2_codificacao_final — revisão da manhã",
          "description": "Cena auxiliar chamada quando o jogador deixa o trabalho da noite para a manhã seguinte. Reabre o ensaio e apresenta o diff de função, validação e documentação. Revisar função e validação pode conceder Código Limpo e Código sem Bugs; a entrega pode ser uma demo, um PR explicado ou um aviso direto ao grupo.",
          "source": "game/story/act5_implementacao/scene_18_2_codificacao_final.rpy"
        },
        {
          "title": "Semana 7 · Ato 5 · scene_19_testes_seguranca — testar e proteger",
          "description": "Testes e segurança colocam dados clínicos em foco: anonimizar exportações, registrar quem alterou um campo e responder a incidentes. A pista da senha emprestada pode trazer a recepção para a discussão de papéis. Bugs e vulnerabilidades encontrados geram conquista; a autoavaliação de maturidade pode chegar a Excelente e liberar Privacidade Levada a Sério.",
          "source": "game/story/act5_implementacao/scene_19_testes_seguranca.rpy"
        },
        {
          "title": "Semana 8 · Ato 5 · scene_20_deploy_final — conferir antes de publicar",
          "description": "A documentação, os testes e o backup entram no checklist. O jogador escolhe servidor próprio, nuvem ou Docker com CI/CD. Um bug crítico exige corrigir vazamento de memória, dividir a investigação ou fazer rollback. As pistas do backup nunca restaurado e do servidor que reinicia permitem questionar evidências que pareciam suficientes.",
          "source": "game/story/act5_implementacao/scene_20_deploy_final.rpy"
        },
        {
          "title": "Semana 8 · Ato 5 · scene_21_avaliacao_final — mostrar o que foi construído",
          "description": "Após o último tempo livre, a equipe vai ao Instituto e demonstra o sistema às médicas. O diálogo recupera o acordo do Adeus Cigarro, as pendências ou evidências do cadastro e a mentoria no ambulatório. A avaliação calcula Excelente, Bom ou OK e sugere melhorias quando necessário. O protagonista volta ao quarto antes do epílogo compartilhado.",
          "source": "game/story/act5_implementacao/scene_21_avaliacao_final.rpy"
        }
      ],
      "choices": [
        "Entrevista: pedir uma situação recente e esclarecer “prático” produz informação verificável; escolher tela ou função antes de entender a rotina recebe revisão.",
        "UC1 e pista do CPF: só usar a pista observada na conversa confirma a alternativa provisória. Ter observado algo e tê-lo levado à decisão são estados distintos.",
        "Escopo: base_primeiro preserva autosave e escalas e adia a investigação do Adeus Cigarro; investigar_agora adia a entrega até entender a integração. O final retoma o acordo escolhido.",
        "Arquitetura: monolito, microsserviços e híbrido alteram argumentos e falas; a flag arquitetural não é requisito direto do final excelente.",
        "Código: a abordagem muda tempo e bugs. Virar a noite custa energia e uma hora do próximo bloco; descansar abre scene_18_2 e permite revisar o diff.",
        "Deploy: Docker concede Visão DevOps; investigar o vazamento concede Bug Crítico Resolvido; dividir o problema concede Trabalho em Equipe; rollback concede Resiliência. São consequências específicas, não quatro caminhos obrigatórios.",
        "Laços sociais: mesas de almoço, conversas, festa, ajuda e chat disponível podem aumentar amizade. As médicas são interlocutoras importantes, mas não entram na soma dos oito developers usada para as relações com a equipe."
      ],
      "endings": [
        "Saúde: conferir os cinco casos do cadastro, a revisão demonstrada e o acordo provisório. Caso ausente permanece Não observado.",
        "Entrega consistente: todos os casos obrigatórios aprovados na revisão demonstrada. Com pendências: faltas, falhas não críticas, acordo ausente ou evidência desatualizada. Requer revisão: falha crítica observada. Ainda sem avaliação: nenhuma entrega incorporada.",
        "Aprendizagem conserva a primeira decisão e distingue operações demonstradas. Corrigir depois não transforma a primeira tentativa em acerto sem apoio.",
        "Relações mudam a despedida e a convivência; equipe próxima ou distante não altera a classificação técnica.",
        "Save antigo sem evidência não recebe aprovação inventada. Resultado anterior pode aparecer identificado como histórico."
      ],
      "people": [
        "Emily · requisitos e guia do estágio; a roupa de campo aparece em encontro de tempo livre.",
        "Joseph · codificação e revisão; César · testes; Robert · gestão; Lucas · inteligência artificial; Daiana · qualidade; Heitor · projeto; Mateus · segurança e aniversariante.",
        "Dra. Michelle e Dra. Nathalia · profissionais do Instituto, fontes do levantamento e da validação; Nathalia conduz a mentoria Um dia de ambulatório.",
        "Dona Célia · paciente no arco de mentoria, que testa o protótipo; colegas e equipe da recepção dão contexto às observações do ambulatório.",
        "Joice · amiga do campus nas três rotas. Moda, design, rascunhos e companhia; não integra a equipe avaliada no estágio. A casa exige convite e a rotina depende da semana."
      ],
      "learning": [
        "Oito registros centrais: ciclo de vida, entrevista, classificação, casos de uso, inspeção, arquitetura, testes e segurança, implantação.",
        "Atividades: caça à ambiguidade, requisito e critério por escrito, planejamento com capacidade, rastreabilidade até testes e oficina de cadastro.",
        "Mentoria opcional Um dia de ambulatório: triagem e escala no papel; retorno de paciente; quem vê o quê; consulta de 15 minutos; paciente no protótipo. Cinco encontros concluem Olhar de Ambulatório.",
        "Pistas: paciente sem CPF, escala pela metade, formulário perdido, senha emprestada, servidor que reinicia e backup nunca restaurado. Cada uma tem janela e uso próprio; o estado e os resumos distinguem encontrar de usar.",
        "Aulas abertas: hierarquia e feedback, critério observável e capacidade. Guardar a ideia conserva a primeira experiência; aplicar exige uma operação real no instrumento da rota. A nota sozinha não altera o produto nem certifica competência."
      ],
      "sources": [
        "game/script.rpy",
        "game/data/routes.rpy",
        "game/data/intermissoes_saude.rpy",
        "game/story/act5_implementacao/scene_21_avaliacao_final.rpy",
        "game/story/epilogue/scene_epilogo_conquistas_final.rpy"
      ]
    },
    {
      "id": "startup",
      "name": "Startup",
      "project": "GranaGo · app de gastos para universitários",
      "summary": "No segundo andar de um casarão em Botafogo, a GranaGo prepara a versão 1.0 antes da chegada dos calouros e do demo day da Aceleradora Maré. O beta tem cerca de 800 estudantes, nota 3,4 e retenção de 30 dias caindo de 40% para 22%. Bia precisa confiar no total do mês; Vinícius quer tração e importação bancária. Um almoço duplicado liga a rotina de quem usa a decisões de produto, sincronização, privacidade e escopo.",
      "arc": [
        {
          "title": "Semana 1 · Ato 1 · st_01_chegada — o beta tem um problema",
          "description": "Tainá apresenta Otávio, Davi e Lorena, o aplicativo de gastos e o painel de métricas. As avaliações repetem total errado e impossibilidade de apagar um lançamento. O prazo de oito semanas une versão 1.0 e demo day; o jogador escolhe por onde começar a conhecer o trabalho e recebe os contatos da equipe.",
          "source": "game/story/rota_startup/st_01_chegada.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · st_02_reuniao_ciclo — mínimo no escopo",
          "description": "Vinícius abre a reunião e sai para falar com investidores. Tainá mostra Kanban e um ciclo curto que conserva descoberta, construção, testes e medição. A pergunta sobre MVP distingue resolver um problema real de entregar um app inteiro sem acabamento ou um protótipo só para o pitch.",
          "source": "game/story/rota_startup/st_02_reuniao_ciclo.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · st_03_casa_sem1 — sentir o duplicado",
          "description": "No ônibus, o jogador lança um lanche de R$ 7. O túnel derruba a conexão, um novo toque em Salvar e o reenvio fazem o total subir R$ 14. Em casa, o defeito deixa de ser só avaliação da loja: horário, lugar e passos viram perguntas para a entrevista.",
          "source": "game/story/rota_startup/st_03_casa_sem1.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · st_04_preparacao — dados para perguntar melhor",
          "description": "Lorena agrupa avaliações e suporte; Tainá prepara a entrevista com Bia e Vinícius. O roteiro adequado combina episódios recentes e dados já existentes, sem levar a tela pronta para aprovação. O estudo na sala de vidro também permite examinar a pasta da entrevista e guardar a diferença entre episódio e opinião.",
          "source": "game/story/rota_startup/st_04_preparacao.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · st_05_entrevista — Bia e Vinícius",
          "description": "Pedir a última situação em que o app atrapalhou revela o gasto duplicado. “Fácil” precisa virar algo que Bia consiga fazer; a divergência com o CEO deve voltar ao objetivo comum de confiar no total e continuar usando. As duas pessoas viram contatos; o Open Finance permanece uma ideia a investigar.",
          "source": "game/story/rota_startup/st_05_entrevista.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · st_06_classificacao — separar regra e hipótese",
          "description": "Excluir um gasto é comportamento funcional; abrir a lista com desempenho mensurável é não funcional. Importação bancária exige evidência e restrições como consentimento e parceiro autorizado. O feedback impede transformar pedido do CEO automaticamente em obrigação da versão 1.0 e incentiva anotar contexto suficiente para confirmar depois.",
          "source": "game/story/rota_startup/st_06_classificacao.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · st_07_social — conhecer Davi e Lorena",
          "description": "O primeiro app, a mudança da sala de aula para tecnologia e aplicativos bancários irritantes abrem histórias pessoais. Assistir a testes com calouros, jogar no sábado ou descansar dão respostas sociais diferentes. Lorena também poderá conduzir o Clube das Testers nas intermissões.",
          "source": "game/story/rota_startup/st_07_social.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · st_08_casa_sem2 — voltar ao contexto do defeito",
          "description": "Em casa, as anotações da entrevista e a conversa por mensagem aproximam o relato do ônibus da investigação técnica. A semana fecha a fase de levantamento. O jogador conserva o que aprendeu e prepara a passagem de queixa para história de usuário, critério e exceção.",
          "source": "game/story/rota_startup/st_08_casa_sem2.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · st_09_historias — R$ 100, R$ 80 ou cancelar",
          "description": "A história pede exclusão com confirmação para recuperar a confiança no total. O critério usa R$ 100 com um gasto de R$ 20: confirmar deixa R$ 80; cancelar mantém R$ 100. Há caça à ambiguidade e opção de organizar total, lançamentos e ações na prévia por seleção e troca de posições.",
          "source": "game/story/rota_startup/st_09_historias.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · st_10_almoco — vínculos no casarão",
          "description": "Sentar com Otávio e Davi ou com Tainá e Lorena abre conversas e laços diferentes. A equipe pequena ganha história fora das reuniões. O almoço funciona como pausa antes da inspeção: uma oportunidade de conhecer colegas, não um atalho para acertar todos os requisitos.",
          "source": "game/story/rota_startup/st_10_almoco.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · st_11_inspecao — três defeitos e uma escrita",
          "description": "O RF03 deixa “muito” sem medida; o RF05 omite confirmação, cancelamento e recálculo; RF08 e RNF02 entram em conflito sobre dados. Depois de inspecionar, o jogador redige requisito e critério para corrigir o valor de um gasto maior que zero e refletir a alteração na lista e no total.",
          "source": "game/story/rota_startup/st_11_inspecao.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · st_12_casa_sem3 — revisar o próprio rascunho",
          "description": "O texto escrito reaparece como foi guardado, ou como pendência se o exercício não foi confirmado. Surge outra pergunta: o que acontece ao corrigir um gasto de um mês já fechado? A escrita é retomável; a dúvida vai para Bia em vez de ser resolvida por suposição.",
          "source": "game/story/rota_startup/st_12_casa_sem3.rpy"
        },
        {
          "title": "Semana 4 · Ato 4 · st_13_arquitetura — um identificador e um acordo",
          "description": "O celular gera um identificador por lançamento e o servidor ignora repetições desse mesmo ID; valores ficam em centavos inteiros. Vinícius pede Open Finance. O jogador confirma entregar exclusão e duplicado primeiro ou investigar a parceria agora e renegociar a data. O acordo preserva qualidade e explicita que investigação não entrega integração.",
          "source": "game/story/rota_startup/st_13_arquitetura.rpy"
        },
        {
          "title": "Semana 4 · Ato 4 · st_14_comemoracao — mil estudantes",
          "description": "A equipe celebra o marco de cadastros com playlist, nomes de beta testers e guaraná. Os brindes podem valorizar retenção, acolhimento ou o próximo bug encontrado antes do usuário. A festa não resolve a métrica de produto: cadastro é um marco; voltar a usar continua sendo o desafio.",
          "source": "game/story/rota_startup/st_14_comemoracao.rpy"
        },
        {
          "title": "Semana 5 · Ato 4 · st_15_gestao — fazer caber",
          "description": "O plano escolhe dois de quatro itens: confirmação com cancelamento e lista/total após excluir ou sincronizar são necessários; medalhas e redes sociais ficam de fora. Riscos precisam de dono, gatilho e plano. Retenção e total conferido são mais úteis que downloads ou número de funcionalidades no demo day.",
          "source": "game/story/rota_startup/st_15_gestao.rpy"
        },
        {
          "title": "Semana 6 · Ato 5 · st_16_codificacao — reproduzir, corrigir e revisar",
          "description": "Testes do critério e do cancelamento precedem um PR pequeno. Na oficina, abrir a confirmação já apaga AL-18 na versão defeituosa: comparar antes/depois, trocar para excluir ao confirmar e testar cancelar, confirmar e desfazer produz evidência local. O review também questiona dados pessoais nos logs e a repetição do mesmo ID.",
          "source": "game/story/rota_startup/st_16_codificacao.rpy"
        },
        {
          "title": "Semana 7 · Ato 5 · st_17_testes_seguranca — pico e dados financeiros",
          "description": "O teste de carga simula o almoço dos calouros, em vez de confiar que a infraestrutura escalará sozinha. Tokens exigem armazenamento seguro; excluir conta precisa tratar dados e consentimentos. Pistas sobre conexões e e-mail nos logs ampliam a investigação. Resolver um bug sozinho até tarde reduz energia e tempo livre seguinte.",
          "source": "game/story/rota_startup/st_17_testes_seguranca.rpy"
        },
        {
          "title": "Semana 8 · Ato 5 · st_18_lancamento — lojas, calouros e demo day",
          "description": "A versão passa pelas lojas e deve chegar a 10%, 50% e 100% com acompanhamento e feature flag. O teste prévio de carga muda a passagem pelo pico: tranquila ou com correção após lentidão. Na Maré, o jogador ajuda a preparar o pitch, vê a prévia com o layout salvo e recebe a avaliação de Bia e Vinícius.",
          "source": "game/story/rota_startup/st_18_lancamento.rpy"
        }
      ],
      "choices": [
        "A primeira resposta adequada conta em 24 decisões centrais; corrigir depois permite seguir, mas não converte a primeira tentativa em acerto sem apoio.",
        "Negociação: base_primeiro mantém exclusão segura e correção do duplicado na 1.0; investigar_agora reserva uma semana de Otávio e exige renegociar a data. São dois acordos válidos.",
        "Planejamento: a primeira cobertura dos dois itens necessários importa para Foco no MVP. A escrita confirmada libera Primeiro rascunho após autoavaliação; não há correção semântica automática do texto.",
        "Implementação: começar por testes e PR pequeno, revisar os logs e testar idempotência pode liberar Revisão que protege. Refazer a tela por animação ou programar rápido recebe consequência e revisão.",
        "A oficina não apaga todas as compras do mesmo valor: AL-17 e AL-18 apontam para o mesmo recibo C-071; TR-09 também vale R$ 20, mas representa outra compra.",
        "Rollout, teste de carga, revisão de loja, acessibilidade, logs e retenção deixam retornos narrativos no lançamento. A amizade participa da despedida; a avaliação técnica vem da entrega demonstrada."
      ],
      "endings": [
        "GranaGo: conferir cancelar, confirmar e desfazer na mesma revisão, incluindo lançamentos e total. Perder um lançamento ao cancelar é falha crítica observada.",
        "Entrega consistente: todos os casos obrigatórios aprovados na revisão demonstrada. Com pendências: faltas, falhas não críticas, acordo ausente ou evidência desatualizada. Requer revisão: falha crítica observada. Ainda sem avaliação: nenhuma entrega incorporada.",
        "Aprendizagem conserva a primeira decisão e distingue operações demonstradas. Corrigir depois não transforma a primeira tentativa em acerto sem apoio.",
        "Relações mudam a despedida e a convivência; equipe próxima ou distante não altera a classificação técnica.",
        "Save antigo sem evidência não recebe aprovação inventada. Resultado anterior pode aparecer identificado como histórico."
      ],
      "people": [
        "Tainá Duarte · produto, requisitos e mentoria do estágio; Otávio Ramos · CTO, arquitetura e dados.",
        "Davi Matsuda · desenvolvimento mobile e pair programming; Lorena Bezerra · qualidade, pesquisa, acessibilidade e Clube das Testers.",
        "Vinícius Prado · CEO e pressão por tração e demo day; Beatriz Tavares, Bia · estudante, bolsista e usuária do beta que precisa confiar no orçamento.",
        "Joana, Rayane e Ítalo · participantes do arco de testes; suas experiências trazem leitor de tela, primeiro uso e relato de bug reproduzível.",
        "Joice · amiga do campus nas três rotas. Moda, design, rascunhos e companhia; não integra a equipe avaliada no estágio. A casa exige convite e a rotina depende da semana."
      ],
      "learning": [
        "Oito registros: MVP e ciclo curto; da queixa ao requisito; tipos; história, critério e limite; inspeção; negociação de mudança; capacidade, riscos e métricas; LGPD e Open Finance.",
        "Oito conquistas pedagógicas: Ouvido de produto, Dado/quando/então, Lupa de requisitos, Primeiro rascunho, Acordo possível, Foco no MVP, Revisão que protege e Guardião dos dados.",
        "Mentoria opcional Clube das Testers, com Lorena: apresentar o beta, cinco tarefas cronometradas, leitor de tela de Joana, calouros e pico, primeiro relato de bug. Cinco encontros concluem a conquista extra do arco.",
        "Pistas: desistir no meio, salvar duas vezes no subsolo, só no dia da bolsa, lixeira sem nome, conexões no limite, e-mail no relatório, dois dias na fila da loja e pergunta sobre retenção.",
        "Aulas abertas: hierarquia e feedback, critério observável e capacidade. Guardar a ideia conserva a primeira experiência; aplicar exige uma operação real no instrumento da rota. A nota sozinha não altera o produto nem certifica competência."
      ],
      "sources": [
        "game/story/rota_startup/rota_startup.rpy",
        "game/story/rota_startup/estado_startup.rpy",
        "game/data/intermissoes_startup.rpy",
        "game/story/rota_startup/st_18_lancamento.rpy"
      ]
    },
    {
      "id": "corporativo",
      "name": "Corporativo",
      "project": "Grupo Vértice · SGC e Projeto Compasso",
      "summary": "Uma distribuidora de energia mantém o SGC desde 2008. O chamado 48213 aparece Resolvido, mas sem solução descrita, e Edson ainda precisa telefonar para saber do equipamento. O Compasso nasce ao lado do legado para mostrar o acompanhamento e registrar mudanças sem interromper o atendimento. A rota une entrevistas, regras antigas, memória de Jorge, transição gradual e uma janela de implantação que precisa saber parar e voltar.",
      "arc": [
        {
          "title": "Semana 1 · Ato 1 · co_01_chegada — o chamado 48213",
          "description": "Valéria apresenta Jorge, Kauã e Ingrid na torre do Grupo Vértice. O SGC antigo continua em operação; o Compasso não recebe uma folha em branco. A tela com chamado resolvido e solução vazia estabelece o problema. Conversar com o legado, desenvolvimento ou qualidade oferece primeiros vínculos e perguntas.",
          "source": "game/story/rota_corporativo/co_01_chegada.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · co_02_ciclo_legado — entender antes de trocar",
          "description": "A mudança evolutiva deve preservar o que já funciona. A opção adequada combina compreender o comportamento atual e testes de regressão; reescrever tudo ou alterar diretamente a tela ignora dependências. RFC, CAB, janela e rollback entram no ciclo. Na central, o tempo livre pode revelar três ligações de acompanhamento em vinte minutos.",
          "source": "game/story/rota_corporativo/co_02_ciclo_legado.rpy"
        },
        {
          "title": "Semana 1 · Ato 1 · co_03_casa_sem1 — acesso é responsabilidade",
          "description": "Valéria envia referências para começar a leitura e o jogador decide como responder. O notebook conserva as orientações e o primeiro registro. Dados e chamados pertencem ao ambiente da empresa: receber acesso não autoriza retirar informações nem aprovar sozinho uma mudança em produção.",
          "source": "game/story/rota_corporativo/co_03_casa_sem1.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · co_04_preparacao — arqueologia do SGC",
          "description": "Chamados reais, código, rotinas do banco e pessoas devem ser cruzados; o manual de 2011 não prova o que roda agora. Jorge explica a regra das 72 horas e sua história. Registrar motivo e data no wiki transforma memória individual em referência que outra pessoa pode revisar.",
          "source": "game/story/rota_corporativo/co_04_preparacao.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · co_05_entrevista — central e campo",
          "description": "Rosângela e Edson contam a última dificuldade com um chamado. O jogador precisa esclarecer “fácil” e buscar o que cada um quer evitar, com um dado aceitável para ambos. As ligações da central e o retorno de campo ajudam a encontrar um problema comum sem escolher um vencedor pela hierarquia.",
          "source": "game/story/rota_corporativo/co_05_entrevista.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · co_06_avaliacao — desempenho e restrição",
          "description": "O requisito de tempo recebe número, carga e ponto de medição. A regra de não interromper o SGC limita a solução e exige gestão de mudanças. A classificação separa comportamento, qualidade e restrições do ambiente. Valéria devolve feedback e deixa espaço para conversar sobre o primeiro requisito mal escrito.",
          "source": "game/story/rota_corporativo/co_06_avaliacao.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · co_07_cafe — o legado tem história",
          "description": "Jorge e Kauã conversam sobre programar em 2008, trabalhar com legado e códigos estranhos. Perguntar o que vale trocar ou o que nunca pode mudar sem teste expõe perspectivas complementares. A conversa aproxima gerações sem transformar o sistema antigo ou quem o criou em vilão.",
          "source": "game/story/rota_corporativo/co_07_cafe.rpy"
        },
        {
          "title": "Semana 2 · Ato 2 · co_08_casa_sem2 — histórias além do expediente",
          "description": "A troca de mensagens continua o humor sobre o SGC e pode levar uma história a Jorge. O fechamento guarda a semana de fontes cruzadas, entrevistas e avaliação. Na etapa seguinte, o foco deixa de ser só saber que a consulta falha: será preciso definir exatamente o que deve aparecer para o solicitante.",
          "source": "game/story/rota_corporativo/co_08_casa_sem2.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · co_09_historias — estado e solução juntos",
          "description": "O critério liga a ação do suporte à consulta pública: Resolvido e o texto da solução aparecem juntos. Sem descrição, o chamado deve continuar Em atendimento e orientar o preenchimento. A ambiguidade é trabalhada antes do código. A prévia do Compasso mostra o fluxo proposto, ainda sem equivaler a implantação.",
          "source": "game/story/rota_corporativo/co_09_historias.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · co_10_almoco — memória e equipe",
          "description": "Sentar com Jorge e Ingrid ou com Valéria e Kauã aproxima pessoas e assuntos diferentes. A caneca e os causos do SGC reforçam a história do trabalho. Esses encontros preparam tanto a colaboração técnica quanto a homenagem de Jorge, sem substituir o registro das regras de negócio.",
          "source": "game/story/rota_corporativo/co_10_almoco.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · co_11_inspecao — reabrir não é só um botão",
          "description": "O RF-05 omite quem reabre, até quando, motivo e preservação da solução anterior. O RNF-01 exige medição; o fechamento com solução entra em conflito com a RN-07. A dona da regra participa da resolução. O jogador escreve requisito e critério de reabertura e o guarda com autoavaliação.",
          "source": "game/story/rota_corporativo/co_11_inspecao.rpy"
        },
        {
          "title": "Semana 3 · Ato 3 · co_12_casa_sem3 — reler e perguntar",
          "description": "O rascunho reaparece no celular ou continua registrado como pendência. O jogador pensa em quem reabre, por quê e o que fica visível. Uma foto enviada por Jorge convida a perguntar pelas pessoas e a guardar a memória no wiki, em vez de deixar tudo preso à conversa daquele dia.",
          "source": "game/story/rota_corporativo/co_12_casa_sem3.rpy"
        },
        {
          "title": "Semana 4 · Ato 4 · co_13_arquitetura — conviver e negociar",
          "description": "O Compasso cresce ao lado do SGC por uma camada de tradução e assume funções aos poucos. A trilha guarda inclusões com quem, perfil, quando e valores antes/depois. O pedido de WhatsApp pode ficar para investigação posterior ou ser investigado agora com data renegociada; o acordo precisa ser lido e confirmado com ambos.",
          "source": "game/story/rota_corporativo/co_13_arquitetura.rpy"
        },
        {
          "title": "Semana 4 · Ato 4 · co_14_comemoracao — o conhecimento de Jorge",
          "description": "Bolo, caneca e cartão coletivo preparam a homenagem. Propor o wiki Causos do SGC pode gerar a conquista Memória Viva quando Jorge aceita gravar; um brinde ou piada seguem outros retornos. A celebração reconhece o legado humano antes da preparação da mudança técnica.",
          "source": "game/story/rota_corporativo/co_14_comemoracao.rpy"
        },
        {
          "title": "Semana 5 · Ato 4 · co_15_gestao — uma janela com plano de volta",
          "description": "Cabem dois itens: consulta com estado/atendente/solução e bloqueio de resolução sem descrição cobrem a necessidade; tema de cores e PDF ficam de fora. A RFC normal precisa de impacto, regressão e rollback. Ensaiar a carga em cópia define a parada; ficar até 22h30 custa energia e trinta minutos da intermissão.",
          "source": "game/story/rota_corporativo/co_15_gestao.rpy"
        },
        {
          "title": "Semana 6 · Ato 5 · co_16_codificacao — regra no servidor",
          "description": "Testes de caracterização incluem a rotina das 72 horas antes de uma mudança pequena. Na oficina, o jogador compara bloqueio só na tela, atualização atômica do chamado e alteração de todos os chamados; só a segunda protege a operação correta. O PR precisa recusar descrição vazia na API, inclusive quando contém apenas espaços.",
          "source": "game/story/rota_corporativo/co_16_codificacao.rpy"
        },
        {
          "title": "Semana 7 · Ato 5 · co_17_testes_seguranca — tentar o acesso proibido",
          "description": "O quadro de rastreabilidade e a oficina de perfis verificam solicitante em chamado alheio, atendente em outro setor e atendente na trilha. A recusa deve acontecer na operação e deixar registro. Regressão cobre o SGC atingido pelo Compasso, incluindo RN-07 e relatório mensal. A senha no repositório deve ser relatada sem expor ou culpar colegas.",
          "source": "game/story/rota_corporativo/co_17_testes_seguranca.rpy"
        },
        {
          "title": "Semana 8 · Ato 5 · co_18_implantacao_avaliacao — voltar uma parte e continuar",
          "description": "Na janela de sábado, a carga de histórico falha. A decisão adequada reverte só esse passo, mantém a base conferida, registra o problema e agenda nova carga. O acordo muda piloto ou liberação ampla. Edson reabre a amostra com motivo e solução anterior preservada. A avaliação retorna às necessidades da central e do campo; Jorge e a equipe fecham os arcos sociais.",
          "source": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy"
        }
      ],
      "choices": [
        "A rota registra 21 decisões pedagógicas centrais e permite revisão orientada. O desempenho aparece junto de relações e conquistas, sem reduzir a história a uma pergunta final.",
        "Fontes: cruzar chamado, código, banco e usuários evita tomar o manual ou a memória de uma pessoa como verdade completa.",
        "Negociação: base_primeiro entrega consulta e bloqueio e investiga WhatsApp depois; investigar_agora renegocia a data e mantém um piloto. O parecer e a liberação completa continuam sendo próximos passos, não integração já entregue.",
        "Oficina: resolver só na tela deixa estado interno e público divergentes; aplicar a todos altera chamados indevidos. A alteração atômica valida e publica somente o chamado escolhido, incluindo tratamento explícito da RN-07.",
        "Segurança: esconder botão não bloqueia URL. Os testes tentam operações por perfil e setor e registram recusas. A nota interna da central não vira solução pública.",
        "Implantação: critério de parada leva a rollback parcial do histórico, sem improvisar correção manual em produção. A reabertura registra retorno de uso; não prova que a VPN já foi reparada.",
        "Homenagem e mentoria: gravar Causos do SGC pode gerar Memória Viva e a entrega da caneca de 2008. Esse arco social não entra no total de conquistas pedagógicas do final."
      ],
      "endings": [
        "Compasso: conferir os quatro casos de resolução/RN-07 e os três de perfis na mesma revisão. Acesso indevido e perda de histórico são falhas críticas observadas.",
        "Entrega consistente: todos os casos obrigatórios aprovados na revisão demonstrada. Com pendências: faltas, falhas não críticas, acordo ausente ou evidência desatualizada. Requer revisão: falha crítica observada. Ainda sem avaliação: nenhuma entrega incorporada.",
        "Aprendizagem conserva a primeira decisão e distingue operações demonstradas. Corrigir depois não transforma a primeira tentativa em acerto sem apoio.",
        "Relações mudam a despedida e a convivência; equipe próxima ou distante não altera a classificação técnica.",
        "Save antigo sem evidência não recebe aprovação inventada. Resultado anterior pode aparecer identificado como histórico."
      ],
      "people": [
        "Valéria Nogueira · mentora e coordenação do trabalho; Jorge Takeda · memória do SGC, dependências e mentor de Causos do SGC.",
        "Kauã Ferreira · desenvolvimento e parceiro de código; Ingrid Batista · qualidade, testes e gestão de mudança.",
        "Rosângela Arruda · supervisora da central e dona das regras do atendimento; Edson Moura · solicitante da equipe de campo, que precisa acompanhar e reabrir demandas.",
        "A central e a equipe de campo mostram as consequências de uma informação incompleta. Wellington aparece no contexto do chamado 48213; a oficina usa amostras locais, não chamados de produção.",
        "Joice · amiga do campus nas três rotas. Moda, design, rascunhos e companhia; não integra a equipe avaliada no estágio. A casa exige convite e a rotina depende da semana."
      ],
      "learning": [
        "Oito registros: manutenção e mudança controlada, leitura do legado, elicitação, classificação, critério e limite, inspeção, transição e auditoria, verificação de segurança e regressão.",
        "Oito conquistas pedagógicas: Arqueologia do Legado, Escuta que Pergunta, Inspeção em Dia, Acordo Registrado, Troca com o Avião Voando, Rede de Regressão, Guardião da Trilha e Janela Cumprida. Memória Viva é a nona e é social; as conquistas são mostradas no percurso de aprendizagem, separadas da avaliação técnica.",
        "Mentoria opcional Causos do SGC: caneca de 2008 e Tia Neide, codificação de 2014, fuso do Norte, primeiro causo no wiki, mapa dos causos. Cinco encontros concluem a conquista extra Causos Registrados.",
        "Pistas: três ligações em vinte minutos, três espaços na solução, codificação antiga, hora do Norte, botão que só sumiu, linha provisória no build e tempo para voltar. O fuso do Norte permanece fora da mudança da bancada.",
        "Aulas abertas: hierarquia e feedback, critério observável e capacidade. Guardar a ideia conserva a primeira experiência; aplicar exige uma operação real no instrumento da rota. A nota sozinha não altera o produto nem certifica competência."
      ],
      "sources": [
        "game/story/rota_corporativo/rota_corporativo.rpy",
        "game/story/rota_corporativo/estado_corporativo.rpy",
        "game/data/intermissoes_corporativo.rpy",
        "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy"
      ]
    }
  ],
  "mechanics": [
    {
      "id": "abertura",
      "title": "Quarto e coleta inicial",
      "status": "Implementado no roteiro",
      "description": "O novo quarto usa fundo e objetos separados. Notebook e celular ficam sobre os móveis e respondem a clique, botão ou Enter no momento em que a cena pede a coleta. O objeto some do ambiente quando a posse é registrada; os demais itens entram no kit pelo roteiro.",
      "how": [
        "Pegue o notebook na escrivaninha e o celular no criado-mudo.",
        "Informe nome opcional e gênero, leia as vagas e escolha o projeto.",
        "Abra a mochila pelo botão do canto para consultar o kit."
      ],
      "persistence": "As flags item_* guardam posse; o save conserva a escolha da vaga e a identidade do protagonista.",
      "visual": "Quarto de manhã e à noite, com objetos próprios apoiados nos móveis. Não há caminhada livre pelo quarto.",
      "assets": [
        "game/images/evolucao/quarto/quarto_manha_base.png",
        "game/images/evolucao/quarto/quarto_noite_base.png",
        "game/images/evolucao/quarto/notebook_fechado_manha.png",
        "game/images/evolucao/quarto/celular_manha.png"
      ],
      "sources": [
        "game/story/act1_descoberta/scene_1_quarto.rpy",
        "game/scripts/mechanics/quarto_objetos.rpy"
      ]
    },
    {
      "id": "mapa",
      "title": "Cidade, agenda e deslocamento",
      "status": "Circulação e horários verificados no motor",
      "description": "Uma cidade fictícia inspirada no Rio reúne treze lugares em sete bairros. As agendas abrem sublocais e mostram pessoas em atividades. A nova ação Entrar leva ao interior; dali o jogador visita outras salas abertas do mesmo prédio sem gastar minutos. Executar a ação continua cobrando seu tempo e energia, e deslocamentos externos continuam no orçamento. A luz do mapa segue a hora corrente: manhã, tarde ou noite. A Casa de Joice é um ponto residencial ficcional em Laranjeiras; a agenda do atlas é potencial, sem presumir convite ou presença numa partida.",
      "how": [
        "Consulte pessoas e ações da semana; use Entrar para ver o interior e as salas abertas.",
        "Mude entre salas do mesmo prédio sem custo; confira tempo e energia antes de executar uma ação.",
        "Use a alternativa em lista ou volte ao mapa por Esc. Encerrar o tempo livre conserva a saída para casa."
      ],
      "persistence": "im_feitas guarda ações e minutos por semana; im_local e im_minutos representam o bloco atual. A preferência de mapa em lista fica fora do save.",
      "visual": "Laranjeiras, Botafogo, Aterro, Centro, Cais da Maré, Cidade Universitária e Caju. Lugares: república, prédio do projeto, praça, Instituto, bandejão, casarão GranaGo, café, orla, parque, torre Vértice, aceleradora e subestação. A base da manhã conserva o traçado original; tarde e noite usam artes próprias. A suíte de mundo verificou circulação, saldo zero, teclado, fonte maior e save/load. A inspeção de arte registrou manhã, tarde e noite, além do campus normal e maior.",
      "assets": [
        "game/images/mapa/cidade_base.png",
        "game/images/mapa/cidade_tarde.png",
        "game/images/mapa/cidade_noite.png"
      ],
      "sources": [
        "game/data/mapa_cidade.rpy",
        "game/logic/intermissao.rpy",
        "game/scripts/mechanics/mapa_screen.rpy",
        "game/data/intermissoes_saude.rpy",
        "game/data/intermissoes_startup.rpy",
        "game/data/intermissoes_corporativo.rpy",
        "game/logic/mundo_rotina.rpy",
        "game/scripts/mechanics/mundo_rotina.rpy",
        "docs/validacao/mundo-rotina-relogio.md"
      ]
    },
    {
      "id": "tempo-energia",
      "title": "Tempo livre e energia semanal",
      "status": "Implementado",
      "description": "Conversar custa 30 minutos; estudar e descansar, 60; observar, ajudar e mentoria, 90, antes dos trajetos. Estudar e observar gastam um ponto de energia, ajudar gasta dois, mentoria gasta um e descansar recupera dois. Os blocos são limitados: o jogo não exige fazer tudo.",
      "how": [
        "Leia tempo restante e energia no HUD.",
        "Com energia 2–3, o próximo bloco perde 30 minutos; com 0–1 perde 60. Falas de cansaço começam em 3.",
        "Horas extras das cenas também encurtam o próximo bloco. É possível pular tempo livre nas preferências sem remover atividades do caminho principal."
      ],
      "persistence": "Energia semanal inteira entre 0 e 10, inicialmente 8; hora extra pendente e ações ficam no save. Energia não causa game over nem entra diretamente na fórmula dos finais.",
      "visual": "Relógio e texto Alta, Boa, Cansaço ou Exaustão acompanham o número. A luz do ambiente segue o horário previsto pelo jogo.",
      "assets": [],
      "sources": [
        "game/logic/energia.rpy",
        "game/logic/intermissao.rpy",
        "game/logic/state_time.rpy",
        "game/scripts/mechanics/intermissao_fluxo.rpy"
      ]
    },
    {
      "id": "amizade",
      "title": "Pessoas, amizade e mentoria",
      "status": "Implementado",
      "description": "Escolhas sociais, ajuda e conversas constroem relação com personagens. Cada contato tem amizade entre 0 e 10. Tempo livre oferece ganhos limitados por pessoa e por bloco; os finais usam a equipe própria da rota. As três mentorias têm cinco encontros sequenciais, com semana mínima, pequenas histórias e conquistas extras.",
      "how": [
        "Escolha pessoas na agenda, converse ou ajude quando a ação estiver disponível.",
        "Saúde: acompanhe Nathalia em Um dia de ambulatório.",
        "Startup: acompanhe Lorena no Clube das Testers. Corporativo: ouça Jorge em Causos do SGC."
      ],
      "persistence": "Amizade e mentoria ficam no save. A equipe própria da rota participa das relações e da despedida, sem substituir a evidência técnica do produto.",
      "visual": "Contatos mostram retrato, nome, disponibilidade e valor de amizade. A agenda diferencia presença física de disponibilidade para mensagem.",
      "assets": [],
      "sources": [
        "game/logic/friendship.rpy",
        "game/logic/intermissao.rpy",
        "game/data/routes.rpy",
        "game/data/intermissoes_saude.rpy",
        "game/data/intermissoes_startup.rpy",
        "game/data/intermissoes_corporativo.rpy"
      ]
    },
    {
      "id": "celular",
      "title": "Celular e fatos conhecidos por cada contato",
      "status": "Local validado no motor; remoto não validado",
      "description": "Histórico por contato e resposta local usam 24 marcos explícitos. Rota, apresentação e participação filtram o fato; semana estimada não libera conhecimento futuro.",
      "how": [
        "Voltar ao contato conserva a conversa. Um colega ausente não recebe automaticamente o conteúdo do seu caderno.",
        "Só a mentoria retoma a cópia do acordo confirmado. Reservas alteradas precisam de conversa.",
        "Usar resposta local durante a espera cancela o token; callbacks antigos são ignorados."
      ],
      "persistence": "Conversas são salvas. Fila e requisições são transitórias; fechar, trocar contato ou carregar invalida callbacks. Texto de resposta não altera progresso ou agenda.",
      "visual": "A lista usa três ou cinco colunas conforme a quantidade conhecida e uma área de rolagem para as listas maiores. Fechar e descrição ficam fora dela. Nome, disponibilidade, amizade e instruções de teclado acompanham os retratos. O modo local e a mesma fonte factual aparecem no chat; tags e interpolações são texto literal.",
      "assets": [],
      "sources": [
        "game/logic/chat_contexto.rpy",
        "game/data/chat_fatos.rpy",
        "game/tests/chat_contextual.rpy",
        "docs/design/contrato-chat-contextual.md",
        "docs/validacao/chat-contextual.md",
        "game/tests/contatos_completos.rpy"
      ]
    },
    {
      "id": "notebook",
      "title": "Notebook: memória da partida",
      "status": "Documentos e navegação verificados nas suítes próprias",
      "description": "Antes de escolher a vaga, o notebook apresenta o contexto pessoal e mantém a Agenda de estágio indisponível. Depois da escolha, consulta o projeto correto, preservando os saves Saúde antigos com evidência legítima. O notebook tem três abas: Registros lista os oito conteúdos centrais; Documentos e Mensagens leem acontecimentos que já ocorreram, como orientação inicial, UC1, acordos, rascunhos, ensaios e notas dos interiores. Pistas, estudo extra e mentoria também têm estado e resumos nas telas do tempo livre; não há uma aba de pistas neste notebook. Abrir mensagem não cria aprendizagem nem melhora amizade. A apresentação desta fase trata escrita, planejamento e rastreabilidade como instrumentos de trabalho com áreas próprias e rolagem, preservando o conteúdo e o estado.",
      "how": [
        "Na mochila, abra o notebook e escolha a aba.",
        "Leia mensagens e abra o anexo correspondente.",
        "Nos documentos das oficinas, volte à bancada para revisar o ensaio disponível. A leitura preserva pendências e resultados, sem completar casos sozinha."
      ],
      "persistence": "Registros, escritas, planejamentos, notas e oficinas ficam no save. notebook_mensagens_lidas marca o que foi lido; mensagens e anexos são derivados dos marcos e da revisão atual.",
      "visual": "Cartões escuros de navegação abrem folhas claras com título, origem, estado e corpo; conteúdo longo tem rolagem e tamanho maior.",
      "assets": [],
      "sources": [
        "game/scripts/mechanics/notebook_screen.rpy",
        "game/logic/learning.rpy",
        "game/logic/correspondencia.rpy",
        "game/scripts/mechanics/mapa_screen.rpy",
        "docs/validacao/evolucao-documentos.md",
        "docs/validacao/revisao-notebook-inicial.md"
      ]
    },
    {
      "id": "ambiguidade",
      "title": "Caça à ambiguidade",
      "status": "Folha revisada verificada; regra pedagógica preservada",
      "description": "O jogador marca termos vagos em um requisito e distingue palavras que parecem suspeitas mas não são vagas. Depois escolhe reescritas verificáveis. A atividade mostra a consequência de cada distrator e conserva o resultado da primeira tentativa.",
      "how": [
        "Marque termos por clique ou foco e Enter.",
        "Confira a seleção; se faltar algo, revise. Na segunda conferência o apoio explicita as vagas restantes.",
        "Escolha uma reescrita por termo e leia o requisito reconstruído."
      ],
      "persistence": "amb_resultados guarda marcações iniciais, iscas, apoio recebido e reescritas; amb_atual permite retomar a atividade no save.",
      "visual": "Texto com palavras selecionáveis, sublinhado e colchetes, acompanhado de explicação escrita. Não depende somente de cor. Nesta fase, a inspeção recebe folha clara e avisos em tinta escura; o resultado da primeira tentativa continua separado da revisão.",
      "assets": [],
      "sources": [
        "game/scripts/mechanics/ambiguidade.rpy",
        "game/data/ambiguidade_dados.rpy",
        "docs/validacao/evolucao-documentos.md"
      ]
    },
    {
      "id": "escrita-plano",
      "title": "Escrita livre e planejamento com capacidade",
      "status": "Escrita e plano verificados nas três rotas",
      "description": "A escrita pede requisito e critério de aceitação e quatro marcas de autoavaliação. O jogador pode confirmar a revisão ou guardar pendente; não há avaliador automático do significado do texto. O planejamento limita quantos itens cabem e compara a cobertura com necessidades do projeto.",
      "how": [
        "Escreva o requisito e o critério; confira as quatro perguntas de revisão.",
        "Confirme apenas com ambos os textos e as quatro marcas, ou conserve o rascunho.",
        "No planejamento, selecione dentro da capacidade e examine o que deixou descoberto."
      ],
      "persistence": "escritas guarda os textos, marcas e status; planejamentos guarda seleção, cobertura e primeira cobertura. Reabrir não perde o rascunho.",
      "visual": "Editor em folha clara com pedido de origem, campo de texto, contador e checklist na margem; revisão em áreas separadas. O plano mostra candidatos e vagas numeradas, com capacidade e conferência. Foco, save/load, rollback e texto maior foram verificados nas suítes e capturas documentadas.",
      "assets": [],
      "sources": [
        "game/scripts/mechanics/learning_activities.rpy",
        "game/logic/learning.rpy",
        "game/story/rota_startup/estado_startup.rpy",
        "game/story/rota_corporativo/estado_corporativo.rpy",
        "game/scripts/mechanics/documento_styles.rpy",
        "docs/validacao/evolucao-documentos.md"
      ]
    },
    {
      "id": "rastreabilidade",
      "title": "Quadro de requisito → critério → teste",
      "status": "Matriz verificada nas três rotas",
      "description": "Cada critério precisa apontar para o requisito de origem e um teste que o cobre. Existe uma lacuna real: nem todo critério tem teste. A primeira conferência apenas pergunta pela cobertura; a atividade evita anunciar automaticamente a resposta que o jogador precisa descobrir.",
      "how": [
        "Escolha o requisito e o teste por seletores de cada linha.",
        "Use Nenhum teste cobre quando não houver evidência.",
        "Confira e revise. A lacuna identificada pode voltar como opção de investigação na semana de testes."
      ],
      "persistence": "rast_quadros guarda ligações, conferências, primeira tentativa, lacuna e lembrança posterior; a atividade em curso também é salva.",
      "visual": "Matriz em papel claro, com requisito, critério e teste/cobertura por linha. Setas mudam célula ou valor, Enter abre lista e Alt + cima/baixo rola referências. Alterar um vínculo invalida a conferência daquela linha; as suítes e capturas da revisão passaram nas três rotas, com fonte normal e maior.",
      "assets": [],
      "sources": [
        "game/scripts/mechanics/rastreabilidade.rpy",
        "game/data/rastreabilidade_dados.rpy",
        "game/scripts/mechanics/documento_styles.rpy",
        "docs/validacao/evolucao-documentos.md"
      ]
    },
    {
      "id": "oficina-saude",
      "title": "Oficina Saúde: quando gravar a ficha",
      "status": "Funcional no runtime",
      "description": "Três passos começam na ordem defeituosa Gravar ficha → Conferir obrigatórios → Conferir documento duplicado. O jogador troca posições e executa cópias para enxergar que recusar depois não desfaz uma gravação prematura. A alternativa sem CPF depende da regra confirmada no levantamento.",
      "how": [
        "Selecione um passo e a posição desejada; os dois passos trocam de lugar.",
        "Execute nome em branco, documento repetido, cadastro completo, CPF pendente com dados completos e provisório sem nome da mãe.",
        "Compare fichas antes/depois, resultado esperado e rastro. Se mudar a ordem ou confirmar a alternativa clínica depois, repita os casos da revisão atual."
      ],
      "persistence": "Ordem, seleção, revisão e relatórios ficam no save e participam de rollback. Documento e mensagem de César refletem o ensaio; pendências podem ser guardadas sem impedir seguir.",
      "visual": "Ficha e rastro legíveis, com dados DEMO fictícios. Sem CPF real ou prontuário de paciente.",
      "assets": [
        "game/images/artifacts/cadastro_screen.png"
      ],
      "sources": [
        "game/logic/oficina_saude.rpy",
        "game/scripts/mechanics/oficina_saude.rpy",
        "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy",
        "game/logic/correspondencia.rpy",
        "docs/validacao/integracao-oficinas.md"
      ]
    },
    {
      "id": "oficina-trocado",
      "title": "Oficina GranaGo: excluir só ao confirmar",
      "status": "Funcional no runtime",
      "description": "Uma amostra de quatro lançamentos soma R$ 100. AL-17 e AL-18 apontam ao mesmo recibo; TR-09 custa o mesmo mas é outra compra. O patch inicial remove AL-18 ao abrir a pergunta. O jogador observa a falha no cancelamento, muda o momento da exclusão e testa a nova revisão.",
      "how": [
        "Rode os casos da versão anterior e leia o rastro do cancelamento.",
        "Abra, cancele, confirme, desfaça ou edite uma linha; só o ID escolhido pode mudar.",
        "Troque para excluir ao confirmar, reponha a amostra se necessário e execute cancelar, confirmar e desfazer.",
        "Organize total, lançamentos e ações por botões; o layout salvo reaparece na prévia do demo day."
      ],
      "persistence": "Estado dos gastos, antes/depois, testes, patch e ordem de módulos sobrevivem no save. Alterações invalidam evidência anterior. Relatório e mensagem de Lorena conservam revisão e pendências.",
      "visual": "App de gastos operável, relatório comparativo e organizador de três módulos. A prévia do produto é separada da versão das lojas.",
      "assets": [
        "game/images/artifacts/st_app_gastos.png"
      ],
      "sources": [
        "game/logic/oficina_trocado.rpy",
        "game/scripts/mechanics/oficina_trocado.rpy",
        "game/story/rota_startup/st_09_historias.rpy",
        "game/story/rota_startup/st_16_codificacao.rpy",
        "game/story/rota_startup/st_18_lancamento.rpy",
        "docs/validacao/integracao-oficinas.md"
      ]
    },
    {
      "id": "oficina-farol",
      "title": "Oficina Compasso: resolução, perfil e reabertura",
      "status": "Funcional no runtime em três etapas",
      "description": "A bancada acompanha o chamado 48213 e dois controles. Resolver precisa publicar estado e solução juntos, preservar outros chamados e cobrir a RN-07 das 72 horas. A etapa de perfis tenta acessos indevidos; a reabertura exige motivo e mantém solução anterior, histórico e nota interna.",
      "how": [
        "Compare o legado com bloqueio na tela, atualização atômica ou alteração em todos os chamados.",
        "Execute descrição válida, espaços, preservação de outro chamado e RN-07.",
        "Tente Edson em chamado alheio, atendente em outro setor pela URL e atendente na trilha.",
        "Na última etapa, escreva o motivo e reabra a amostra Resolvida. Compare a visão pública com a interna."
      ],
      "persistence": "Patch, registros, testes, amostra, auditoria, motivo e reabertura ficam no save. Trocar patch invalida testes. Anexo e mensagem de Ingrid leem a evidência atual.",
      "visual": "Chamados com estados público e interno, solução, nota restrita e trilha das tentativas. O ensaio não altera o SGC de produção.",
      "assets": [
        "game/images/artifacts/co_farol_consulta.png",
        "game/images/artifacts/co_farol_auditoria.png"
      ],
      "sources": [
        "game/logic/oficina_farol.rpy",
        "game/scripts/mechanics/oficina_farol.rpy",
        "game/story/rota_corporativo/co_16_codificacao.rpy",
        "game/story/rota_corporativo/co_17_testes_seguranca.rpy",
        "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
        "docs/validacao/integracao-oficinas.md"
      ]
    },
    {
      "id": "interiores",
      "title": "Interiores e três evidências examináveis",
      "status": "Integrado a três ações reais de intermissão",
      "description": "Consultório, sala de entrevista e central receberam pares dia/noite e objetos separados. No ambulatório da semana 4, a prancheta conta a perda de um formulário; na sala de vidro da Startup, semana 2, a pasta compara perguntas; na central corporativa, semana 1, o terminal registra as três ligações. Examinar abre a folha antes de guardar a nota.",
      "how": [
        "Execute a observação ou estudo do sublocal na semana correspondente.",
        "Examine o objeto por clique ou Enter; leia a folha.",
        "Guarde a anotação no notebook ou siga sem anotar. Esc fecha uma camada de cada vez."
      ],
      "persistence": "interior_inspecoes guarda as notas sem duplicar. Os documentos filtram por rota. A inspeção não cobra um segundo custo além da ação original.",
      "visual": "Superfícies livres recebem prancheta, pasta ou terminal; dia e noite preservam móveis e perspectiva. A troca dia/noite acompanha o relógio, não um sistema meteorológico.",
      "assets": [
        "game/images/evolucao/interiores/saude_consultorio_dia.png",
        "game/images/evolucao/interiores/saude_consultorio_noite.png",
        "game/images/evolucao/interiores/saude_prancheta.png",
        "game/images/evolucao/interiores/trocado_entrevista_dia.png",
        "game/images/evolucao/interiores/trocado_entrevista_noite.png",
        "game/images/evolucao/interiores/trocado_pasta_recibo.png",
        "game/images/evolucao/interiores/farol_central_dia.png",
        "game/images/evolucao/interiores/farol_central_noite.png",
        "game/images/evolucao/interiores/farol_terminal.png"
      ],
      "sources": [
        "game/logic/interiores_integracao.rpy",
        "game/scripts/mechanics/interiores_integracao.rpy",
        "game/story/intermissoes/saude/s04.rpy",
        "game/story/intermissoes/startup/s02.rpy",
        "game/story/intermissoes/corporativo/s01.rpy",
        "docs/validacao/integracao-interiores.md"
      ]
    },
    {
      "id": "objetos",
      "title": "Água e caneta emprestada",
      "status": "Implementado com estado e encontros escritos",
      "description": "Beber esvazia a garrafa sem retirar sua posse. Reabastecer depende de estar no café ou copa disponível durante o tempo livre. A caneta pode ser emprestada em encontros específicos com Emily, Tainá ou Valéria e devolvida no próprio contexto. São gestos do cotidiano, sem pontos de aprendizagem, amizade ou recompensa por beber.",
      "how": [
        "Use Beber água na mochila quando a garrafa estiver cheia.",
        "Visite o café/copa aberto para reabastecer a garrafa vazia.",
        "No encontro escrito, empreste a caneta. A mochila informa com quem ficou até a devolução; não é possível emprestá-la de novo enquanto está fora."
      ],
      "persistence": "garrafinha_cheia, caneta_emprestada_para e caneta_gestos ficam no save e rollback, separados das flags de posse.",
      "visual": "Estados Cheia/Vazia e Na mochila/Emprestada aparecem por escrito. O empréstimo não é liberado só porque alguém está online.",
      "assets": [
        "game/images/items/garrafinha.png",
        "game/images/items/caneta.png"
      ],
      "sources": [
        "game/logic/objetos_uso.rpy",
        "game/scripts/mechanics/objetos_uso.rpy",
        "game/scripts/mechanics/inventory_screen.rpy",
        "docs/validacao/integracao-oficinas.md"
      ]
    },
    {
      "id": "retomada",
      "title": "Entrega demonstrada, aprendizagem e relações",
      "status": "Validado no motor: 11 casos e 28 asserções",
      "description": "Uma escolha explícita incorpora a revisão da bancada à entrega. O painel lê essa cópia; editar a bancada não muda a demonstração anterior. O final separa produto, aprendizagem e relações.",
      "how": [
        "Execute os casos e escolha incorporar a revisão à entrega demonstrada. Publicar com pendências é permitido.",
        "Mude a bancada: a demonstração conserva revisão e resultados anteriores. Nova publicação cria outra cópia.",
        "Reabra o painel no notebook, na conversa final ou no epílogo. Sem publicação: Ainda sem avaliação."
      ],
      "persistence": "Entrega e versões anteriores são cópias de dados simples no save. A primeira tentativa permanece. Amizade e conquistas não substituem evidência técnica.",
      "visual": "Estados explícitos: consistente, com pendências, requer revisão ou ainda sem avaliação. Caso ausente aparece como Não observado.",
      "assets": [],
      "sources": [
        "game/logic/entrega_projeto.rpy",
        "game/logic/avaliacao_projeto.rpy",
        "game/scripts/mechanics/entrega_projeto.rpy",
        "docs/validacao/entrega-continuidade.md"
      ]
    },
    {
      "id": "campus",
      "title": "Aula aberta: experimentar e levar uma ideia ao projeto",
      "status": "Implementado · cenários verificados no motor",
      "description": "Três folhas didáticas permitem debater, experimentar ou ver um exemplo. Hierarquia organiza uma tela de lembretes; critério compara lista antes e depois; capacidade seleciona cartões de 45, 30 e 30 minutos numa amostra de 90. Os exemplos são fictícios.",
      "how": [
        "A aula usa os 60 minutos já cobrados pela intermissão; não nasce outro relógio.",
        "Escolha uma forma de participação, interaja com a folha e selecione uma ideia para registrar. É possível adiar.",
        "Guardar e levar ao projeto prepara um apoio. A aplicação só é registrada depois de uma operação real; ler a nota não resolve um defeito."
      ],
      "persistence": "A primeira ocorrência conserva método, semana, ideia e cópia da experiência. A nota é filtrada pela rota; repetir não sobrescreve a primeira experiência nem duplica o registro.",
      "visual": "Folhas com lista, cartões e feedback usam controles Ren’Py e rolagem. A capacidade tem linha de tempo de 90 minutos e cartões com título/custo/estado. Duas capturas ciclo14 comparam 75 minutos e 105 minutos, 15 além do combinado. Não são imagens rasterizadas nem uma segunda bancada de produção.",
      "assets": [
        "game/images/evolucao/campus/campus_mesa.png",
        "game/images/evolucao/campus/campus_noite_mesa.png"
      ],
      "sources": [
        "game/data/universidade.rpy",
        "game/logic/universidade.rpy",
        "game/scripts/mechanics/universidade.rpy",
        "docs/design/aulas-universidade.md"
      ]
    },
    {
      "id": "figurinos",
      "title": "Pessoas, roupas e atuação: 29 identidades e Joice",
      "status": "Implementado · cenários verificados no motor",
      "description": "As seis pessoas de mentoria têm rosto e roupa de retorno. Joice soma cinco roupas e expressões próprias nas três rotas. A matriz mostra mídias físicas e os estados existentes, sem contar aliases como desenhos novos.",
      "how": [
        "Abra uma ficha para comparar roupas e expressões.",
        "Leia os usos estáticos e as capturas identificadas: um arquivo declarado não comprova encontro alcançado em partida.",
        "Retorno exige apresentação e ocasião posterior. Uma menção não cria encontro retroativo em save antigo."
      ],
      "persistence": "A memória de encontros é separada dos contatos. Retorno opcional não bloqueia a rota. Roupas originais e aliases antigos permanecem.",
      "visual": "As seis pessoas novas têm 36 arquivos previstos: duas roupas por três estados. A matriz conta arquivos físicos e conteúdo único; aliases do mesmo PNG não viram desenhos.",
      "assets": [],
      "sources": [
        "game/data/characters.rpy",
        "game/data/figurinos_integracao.rpy",
        "game/data/figurinos_expressoes.rpy",
        "game/logic/retornos_pessoas.rpy",
        "docs/arte/elenco-continuidade-proveniencia.json",
        "docs/arte/figurinos-expressoes-proveniencia.json"
      ]
    },
    {
      "id": "recuperacao-doador",
      "title": "Material preservado e portes com escopo explícito",
      "status": "Preservação documental; agenda adaptada",
      "description": "Código e arte da campanha menor continuam identificados como material de origem. Agenda e acordos foram adaptados ao estado canônico; microscópio e passagem de turno continuam propostas distintas.",
      "how": [
        "Consulte os inventários de origem e compare o comportamento atual.",
        "Não associe personagens do doador aos sprites canônicos por renomeação.",
        "Preservar um arquivo não significa integrar sua funcionalidade."
      ],
      "persistence": "IDs, relógio e saves continuam os das três rotas. Reserva não concede presença ou recompensa.",
      "visual": "Arquivos anteriores conservam caminho, hash e referências. Os manifests históricos não são regravados pelo atlas.",
      "assets": [],
      "sources": [
        "docs/recuperacao/revisao-doador.md",
        "docs/design/cronologia-semanal.md",
        "docs/arte/evolucao-figurinos.md"
      ]
    },
    {
      "id": "reacoes-visuais",
      "title": "Reação, pensamento e documento em cena",
      "status": "Verificado: seis casos, 48 asserções e seis capturas",
      "description": "Três momentos de inspeção mostram o trecho discutido depois da resposta e do feedback: entrada/resultado do cálculo clínico, confirmação/cancelamento da exclusão e exceção da RN-07 decidida por Rosângela. Expressões canônicas e um pensamento curto do protagonista ligam o argumento ao documento; não acrescentam uma entrega ou consequência nova.",
      "how": [
        "Saúde: na avaliação da semana 2, conclua a classificação do primeiro item.",
        "Startup: na inspeção da semana 3, leia a versão corrigida do RF05.",
        "Corporativo: acompanhe a resposta de Rosângela sobre a regra herdada. A folha sai antes da próxima pergunta."
      ],
      "persistence": "Os três calls cuidam somente da encenação. Hora, energia, amizade, aprendizagem e inventário permanecem com os mesmos comandos originais; a suíte de motor confere essa preservação.",
      "visual": "Folha central legível com os estilos dos documentos, sem texto rasterizado em PNG. As reações usam poses originais e dissolve curto, respeitando a preferência de transições. Não há flash, tremor ou sequência obrigatória de emotes.",
      "assets": [],
      "sources": [
        "game/scripts/mechanics/reacoes_visuais.rpy",
        "game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy",
        "game/story/rota_startup/st_11_inspecao.rpy",
        "game/story/rota_corporativo/co_11_inspecao.rpy",
        "game/tests/reacoes_visuais.rpy",
        "docs/validacao/revisao-visual-novel.md"
      ]
    },
    {
      "id": "agenda-semanal",
      "title": "Agenda: reservar, combinar e realizar",
      "status": "Implementado · cenários verificados no motor",
      "description": "O calendário distingue reserva, último acordo e presença. Mudar a reserva conserva o acordo anterior e pede nova conversa. Terça e quinta são blocos distintos nas semanas elegíveis.",
      "how": [
        "Escolha uma atividade por noite e confirme com a mentoria.",
        "Estudo começa na terça; quinta para estudo depende de renegociação. Curso acontece na quinta.",
        "Noite realizada ou encerrada não pode ser editada. Saves antigos não recebem noites no passado."
      ],
      "persistence": "Histórico por rota, semana e bloco conserva terça ao executar quinta. O agregado semanal permanece. Reservar e confirmar não mudam o relógio.",
      "visual": "Calendário, acordo anterior, mudança pendente e realização usam texto, sem depender apenas de cor.",
      "assets": [],
      "sources": [
        "game/logic/agenda_semanal.rpy",
        "game/scripts/mechanics/agenda_semanal.rpy",
        "docs/design/cronologia-semanal.md"
      ]
    },
    {
      "id": "joice",
      "title": "Joice: uma amizade com rotina e memória",
      "status": "Implementado · cenários verificados no motor",
      "description": "Joice estuda moda e design. As oito semanas alternam rascunhos no campus, café, casa por convite, chuva, passeio e celebração. Conhecê-la não implica presença em toda aula ou local. Quando existe uma prévia disponível, o jogador pode mostrá-la explicitamente e ouvir uma observação visual. Essa conversa conserva a versão vista, sem transformar Joice em avaliadora técnica.",
      "how": [
        "Acompanhe a rotina no mapa e respeite o convite para casa. Uma ocasião só oferece um encontro por semana.",
        "Converse, olhe o caderno, ofereça companhia ou escute seu projeto. É possível dizer que hoje não dá.",
        "Fatos do estágio só chegam ao chat de Joice quando o jogador decide compartilhar um marco já conhecido."
      ],
      "persistence": "Apresentação, convite, encontros e fatos compartilhados são guardados. A amizade não altera a avaliação técnica. Save antigo não ganha lembranças ou visitas no passado.",
      "visual": "Cinco roupas, 18 PNGs, casa com quatro variantes e um caderno de criação. Fotos pessoais de referência não são distribuídas no atlas ou no repositório.",
      "assets": [
        "game/images/evolucao/joice/caderno_colecao.png"
      ],
      "sources": [
        "game/data/joice.rpy",
        "game/logic/joice.rpy",
        "game/story/joice.rpy",
        "game/scripts/mechanics/joice.rpy",
        "docs/arte/joice-proveniencia.json"
      ]
    },
    {
      "id": "joice-previa",
      "title": "Mostrar a interface a Joice e guardar a versão vista",
      "status": "Compartilhar, cancelar, teclado e save/load verificados",
      "description": "Uma escolha opcional nos encontros abre um recorte da bancada disponível ou da cópia demonstrada. Origem e revisão ficam visíveis. Só o clique Mostrar a Joice compartilha; abrir, rolar, salvar ou cancelar não compartilha nada.",
      "how": [
        "A prévia só existe quando há bancada iniciada e disponível ou entrega incorporada. A conversa não inicializa uma oficina.",
        "Saúde mostra sequência e presença dos campos de um caso já registrado. GranaGo reutiliza a composição real com ordem e valores atuais. Compasso mostra estados públicos, presença de descrição e contagem de eventos.",
        "Nomes, valores de campos pessoais, notas internas e textos livres ficam fora do recorte. Não há ações de editar, executar, publicar ou corrigir nessa tela.",
        "Depois de Mostrar, Joice comenta a leitura do que viu. O notebook e o telefone retomam a revisão e o comentário daquela conversa, sem acompanhar alterações posteriores automaticamente."
      ],
      "persistence": "A memória guarda semana, rota, origem, revisão, recorte e comentário. Repetir a mesma confirmação é idempotente; uma nova confirmação explícita na mesma semana pode substituir aquela lembrança. O estado técnico e as recompensas não mudam.",
      "visual": "Papel do notebook, leitura com fonte ampliada e o mesmo protótipo da GranaGo. Saúde e Compasso usam recortes pequenos de leitura para não expor campos privados ou controles de oficina. Esc fecha sem compartilhar.",
      "assets": [],
      "sources": [
        "game/logic/joice_previa.rpy",
        "game/scripts/mechanics/joice_previa.rpy",
        "game/story/joice.rpy",
        "docs/design/joice-previa-projeto.md"
      ]
    },
    {
      "id": "cidade-publica",
      "title": "Visitas públicas e oficina do bairro",
      "status": "Implementado · cenários verificados",
      "description": "A escolha do emprego define o projeto, mas não impede conhecer espaços públicos da cidade. O mapa conserva o relógio, trajetos, energia e ações semanais.",
      "how": [
        "Visite a entrada pública do Instituto, a mesa do Casarão ou o café da Torre: 15 minutos mais o trajeto.",
        "Na semana 2 ou depois, reserve 45 minutos e 1 energia para a oficina da Aceleradora no bloco principal.",
        "Escolha ouvir uma dúvida ou experimentar dois cartazes. Daiana é facilitadora convidada, sem novo contato liberado em outra rota."
      ],
      "persistence": "A memória guarda a escolha por rota e semana; o controle semanal existente impede repetir a recompensa. A atividade não ocupa as noites já reservadas.",
      "visual": "Os três espaços reaproveitam cenários existentes com texto e ações próprios. A oficina coloca Daiana no auditório; não cria uma professora permanente.",
      "sources": [
        "docs/design/cidade-aberta-nov10.md",
        "game/data/cidade_aberta.rpy",
        "game/logic/cidade_aberta.rpy",
        "game/story/interiores/cidade_aberta.rpy"
      ]
    },
    {
      "id": "artefatos-vivos",
      "title": "Consultar os artefatos que acompanham as escolhas",
      "status": "Validado no motor · seis casos preparados",
      "description": "Documentos do notebook abrem uma consulta visual do estado atual, separada da cópia incorporada à entrega. O Kanban reaparece também na cena do quadro atualizado.",
      "how": [
        "Na GranaGo, compare os cartões escolhidos e adiados, a capacidade e os casos da revisão/amostra atuais.",
        "Na Saúde, confira o fluxo e as fichas antes/depois de uma tentativa já executada.",
        "No Compasso, compare o caso cuja evidência corresponde à mudança atual; a divergência entre SGC e portal continua visível."
      ],
      "persistence": "A consulta deriva do estado existente. Não cria novas decisões, não executa casos e não publica a revisão. Alterar fluxo, patch ou amostra invalida a evidência anterior.",
      "visual": "Screens reutilizam os estilos do notebook e os componentes reais do GranaGo e do Compasso. Texto é renderizado pelo jogo, sem gravar estados dinâmicos em PNG.",
      "sources": [
        "docs/validacao/artefatos-vivos-nov10.md",
        "game/scripts/mechanics/artefatos_vivos.rpy",
        "game/logic/artefatos_vivos.rpy"
      ]
    }
  ],
  "artifacts": [
    {
      "id": "inicio-projetos",
      "title": "Orientações iniciais dos três projetos",
      "route": "todas",
      "description": "ByeByeFumo: percurso do sistema clínico; GranaGo: caderno de observação do beta; Compasso: orientação de acesso e problema do 48213. Cada folha apresenta o ponto de partida e a próxima pergunta, sem fingir uma entrega pronta.",
      "unlock": "Contato da mentora conhecido e primeiro registro do ciclo descoberto na rota.",
      "revisit": "Notebook → Mensagens da mentora → anexo, ou Documentos.",
      "source": "game/logic/correspondencia.rpy",
      "assets": [],
      "kind": "Documento da partida"
    },
    {
      "id": "uc1",
      "title": "UC1: cadastro de paciente",
      "route": "saude",
      "description": "Referência do levantamento com fluxo de cadastro e documento duplicado. A alternativa sem CPF aparece confirmada apenas se a pista foi usada na conversa; caso contrário a folha preserva a pergunta clínica.",
      "unlock": "Registro saude_reg_casos_uso descoberto.",
      "revisit": "Notebook → Documentos; o ensaio de cadastro permanece como documento separado.",
      "source": "game/logic/correspondencia.rpy",
      "assets": [
        "game/images/artifacts/cadastro_screen.png"
      ],
      "kind": "Documento da partida"
    },
    {
      "id": "rascunho",
      "title": "Meu requisito e critério",
      "route": "todas",
      "description": "O texto que o jogador escreveu, com sua revisão confirmada ou pendente. Na Saúde a escrita trata o contexto clínico; na GranaGo, corrigir gasto; no Compasso, reabrir chamado. A folha não reavalia o conteúdo ao ser lida.",
      "unlock": "Iniciar o exercício de escrita da rota.",
      "revisit": "Notebook → Documentos e exercício quando o roteiro o retoma.",
      "source": "game/logic/correspondencia.rpy",
      "assets": [],
      "kind": "Documento da partida"
    },
    {
      "id": "acordos",
      "title": "Acordos de escopo confirmados",
      "route": "startup e corporativo",
      "description": "Acordo da GranaGo conserva a escolha sobre Open Finance; acordo Compasso conserva a escolha sobre WhatsApp. O texto mantém impacto em prazo, escopo e investigação, sem transformar pesquisa em integração entregue.",
      "unlock": "Confirmar a negociação da cena 13 da rota.",
      "revisit": "Notebook → Documentos. A Saúde retoma o seu acordo do Adeus Cigarro no diálogo final.",
      "source": "game/logic/correspondencia.rpy",
      "assets": [],
      "kind": "Documento da partida"
    },
    {
      "id": "relatorios-oficinas",
      "title": "Relatórios vivos das três oficinas",
      "route": "todas",
      "description": "Saúde conserva ordem, casos e fichas indevidas; GranaGo compara versão anterior e revisão atual; Compasso reúne testes, permissões e histórico com motivo da reabertura. As mensagens de César, Lorena ou Ingrid apontam para o anexo e suas pendências.",
      "unlock": "Abrir a bancada e executar os marcos relevantes; mensagens também exigem o contato do colega correspondente.",
      "revisit": "Notebook → Documentos ou Mensagens → anexo → bancada disponível.",
      "source": "game/logic/correspondencia.rpy",
      "assets": [],
      "kind": "Documento da partida"
    },
    {
      "id": "nota-ambulatorio",
      "title": "Prancheta: papel como recuperação",
      "route": "saude",
      "description": "A rede caiu durante uma escala e o digital voltou em branco. O papel permitiu continuar o atendimento, mas exigiu redigitação à noite. A nota pergunta como recuperar o preenchimento; não comprova autosave testado.",
      "unlock": "Observação do ambulatório na semana 4 e escolha de guardar a anotação.",
      "revisit": "Notebook → Documentos, sem retirar a prancheta do local.",
      "source": "game/logic/interiores_integracao.rpy",
      "assets": [
        "game/images/evolucao/interiores/saude_prancheta.png"
      ],
      "kind": "Documento da partida"
    },
    {
      "id": "nota-trocado",
      "title": "Pasta: episódio e opinião na entrevista",
      "route": "startup",
      "description": "Compara “me conta a última vez” com uma pergunta que já oferece menos botões como solução. Contexto, ação e consequência são o que explica ônibus, almoço repetido e abandono do app.",
      "unlock": "Estudo na sala de vidro na semana 2 e escolha de guardar.",
      "revisit": "Notebook → Documentos; a pasta física permanece no cenário.",
      "source": "game/logic/interiores_integracao.rpy",
      "assets": [
        "game/images/evolucao/interiores/trocado_pasta_recibo.png"
      ],
      "kind": "Documento da partida"
    },
    {
      "id": "nota-farol",
      "title": "Terminal: três ligações de acompanhamento",
      "route": "corporativo",
      "description": "Em vinte minutos, três ligações exigiram percorrer chamado, histórico, fila e e-mail. Um resolvido não tinha solução descrita. A própria folha limita a conclusão: três observações não representam uma taxa de toda a central.",
      "unlock": "Observação da central na semana 1 e escolha de guardar.",
      "revisit": "Notebook → Documentos; nenhum dado real é transportado na mochila.",
      "source": "game/logic/interiores_integracao.rpy",
      "assets": [
        "game/images/evolucao/interiores/farol_terminal.png"
      ],
      "kind": "Documento da partida"
    },
    {
      "id": "telas-saude",
      "title": "Interfaces do ByeByeFumo",
      "route": "saude",
      "description": "cadastro_screen aparece como desafio do módulo; main_screen mostra a interface após a revisão; main_screen_old aparece no ramo auxiliar da manhã. Cadastro, dashboard e listagem receberam o símbolo atual e o cabeçalho ByeByeFumo · Gestão clínica, mantendo os campos, indicadores e registros demonstrativos. São ilustrações estáticas revisadas, distintas das capturas nativas e do ensaio operável. main_screen_old permanece histórico; listagem_screen existe no acervo, sem chamada localizada nos roteiros consultados.",
      "unlock": "Cenas de codificação; a tela antiga depende do ramo scene_18_2.",
      "revisit": "A bancada é retomável pelos documentos; as imagens ilustradas reaparecem nas cenas correspondentes ao rejogar.",
      "source": ["game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy", "docs/arte/saude-identidade-proveniencia.json"],
      "assets": [
        "game/images/artifacts/cadastro_screen.png",
        "game/images/artifacts/main_screen.png",
        "game/images/artifacts/main_screen_old.png",
        "game/images/artifacts/listagem_screen.png"
      ],
      "kind": "Ilustração"
    },
    {
      "id": "telas-trocado",
      "title": "Beta, Kanban, métricas e arquitetura",
      "route": "startup",
      "description": "O beta apresenta a lista de gastos. Kanban mostra organização e capacidade; o painel sustenta a conversa sobre retenção; o diagrama acompanha a sincronização. A oficina e a prévia organizada são telas funcionais separadas desses quatro PNGs.",
      "unlock": "Chegada e cenas 02, 09, 13, 15, 16 e 18, conforme o artefato.",
      "revisit": "Acervo visual do catálogo e cenas do jogo; o layout funcional continua no estado salvo da oficina.",
      "source": "game/story/rota_startup/st_01_chegada.rpy",
      "assets": [
        "game/images/artifacts/st_app_gastos.png",
        "game/images/artifacts/st_quadro_kanban.png",
        "game/images/artifacts/st_painel_metricas.png",
        "game/images/artifacts/st_diagrama_arquitetura.png"
      ],
      "kind": "Ilustração"
    },
    {
      "id": "telas-farol",
      "title": "SGC, consulta pública, auditoria e transição",
      "route": "corporativo",
      "description": "O legado introduz 48213. A consulta mostra estado e solução ao solicitante; a auditoria apresenta a trilha; o diagrama explica construir ao lado do SGC. A oficina executa amostras com estados e perfis, em vez de transformar esses PNGs em um sistema de produção.",
      "unlock": "Chegada e cenas 04, 09, 13, 15, 16, 17 e 18, conforme a imagem; auditoria na avaliação depende do resultado.",
      "revisit": "Galeria documental e cenas correspondentes. Evidências operadas continuam em Documentos.",
      "source": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
      "assets": [
        "game/images/artifacts/co_sgc_legado.png",
        "game/images/artifacts/co_farol_consulta.png",
        "game/images/artifacts/co_farol_auditoria.png",
        "game/images/artifacts/co_farol_arquitetura.png"
      ],
      "kind": "Ilustração"
    },
    {
      "id": "entrega-demonstrada",
      "title": "Cópia demonstrada do projeto",
      "route": "todas",
      "kind": "Documento da partida",
      "description": "Configuração, revisão e resultados são preservados ao incorporar a bancada. Notebook, encontro e epílogo leem essa mesma fonte. Editar a bancada não reescreve a entrega anterior.",
      "unlock": "Incorporar a revisão à entrega. Sem publicação: Ainda sem avaliação.",
      "revisit": "Notebook → Documentos ou painel do resultado no encontro final e epílogo.",
      "source": "game/logic/entrega_projeto.rpy",
      "assets": []
    },
    {
      "id": "agenda-confirmada",
      "title": "Planejamento e acordo semanal",
      "route": "todas",
      "kind": "Documento da partida",
      "description": "Reserva, cópia do acordo e realização são separados. Uma alteração futura pode estar pendente enquanto o combinado anterior continua visível.",
      "unlock": "Abrir o planejamento; a confirmação acontece na conversa com a mentoria.",
      "revisit": "Notebook → Agenda ou documento da semana.",
      "source": "game/logic/agenda_semanal.rpy",
      "assets": []
    },
    {
      "id": "joice-caderno",
      "title": "Caderno de criação de Joice",
      "kind": "Ilustração",
      "route": "todas",
      "description": "Duas etapas de uma mesma proposta de roupa, com estudos de movimento e tecido. As legendas da conversa são renderizadas pelo jogo; olhar a imagem não modifica a entrega do estágio.",
      "unlock": "Olhar o caderno nos encontros de Joice que oferecem essa conversa.",
      "revisit": "Tela joice_caderno durante o encontro; o arquivo ilustrado também pode ser aberto neste atlas.",
      "source": "game/scripts/mechanics/joice.rpy",
      "assets": [
        "game/images/evolucao/joice/caderno_colecao.png"
      ]
    },
    {
      "id": "universidade-notas",
      "title": "Ideias da aula e aplicação no estágio",
      "kind": "Documento da partida",
      "route": "todas",
      "description": "A nota conserva a primeira ideia escolhida e a experiência. Preparar o apoio é uma intenção; executar uma operação real permite registrar a aplicação e sua revisão. Uma edição posterior não transforma essa memória em aprovação da versão atual.",
      "unlock": "Escolher um modo, interagir e selecionar uma ideia antes de concluir a aula.",
      "revisit": "Notebook → Documentos e Ideias da aula nas bancadas.",
      "source": "game/logic/universidade.rpy",
      "assets": []
    },
    {
      "id": "joice-memoria-interface",
      "title": "Conversa sobre a interface · revisão mostrada a Joice",
      "kind": "Documento da partida",
      "route": "todas",
      "description": "A revisão, a origem e o comentário pertencem à cópia compartilhada naquela semana. Mudar o produto depois não atualiza a lembrança. O documento permite reler a conversa; não publica a cópia nem executa outro teste.",
      "unlock": "Confirmar Mostrar a Joice numa prévia disponível.",
      "revisit": "Notebook → Documentos. No telefone, perguntar por interface, tela, design ou visual retoma a memória da rota atual.",
      "source": "game/logic/joice_previa.rpy",
      "assets": []
    },
    {
      "title": "GranaGo · quadro do ciclo",
      "route": "startup",
      "kind": "Consulta visual da partida",
      "description": "Duas vagas, cartões escolhidos e adiados, evidência dos casos válidos e composição atual do app. Reservar trabalho não significa que ele foi implementado.",
      "unlock": "Conferir o plano st_plano; a prévia do app depende da bancada já aberta.",
      "revisit": "Notebook → Documentos → artefato da rota → Ver artefato.",
      "source": [
        "game/logic/artefatos_vivos.rpy",
        "docs/validacao/artefatos-vivos-nov10.md"
      ]
    },
    {
      "title": "ByeByeFumo · cadastro antes e depois",
      "route": "saude",
      "kind": "Consulta visual da partida",
      "description": "A sequência escolhida e o acordo sobre CPF acompanham a última tentativa válida. Uma ficha gravada antes da recusa continua visível na comparação.",
      "unlock": "Abrir a bancada de cadastro; comparar resultados exige um caso já executado.",
      "revisit": "Notebook → Documentos → artefato da rota → Ver artefato.",
      "source": [
        "game/logic/artefatos_vivos.rpy",
        "docs/validacao/artefatos-vivos-nov10.md"
      ]
    },
    {
      "title": "Compasso · evolução da consulta",
      "route": "corporativo",
      "kind": "Consulta visual da partida",
      "description": "O antes/depois vem da evidência correspondente à revisão, mudança, descrição e amostra. Retorno de uso é uma cópia separada.",
      "unlock": "Iniciar a bancada; comparar resultados exige evidência correspondente ao caso atual.",
      "revisit": "Notebook → Documentos → artefato da rota → Ver artefato.",
      "source": [
        "game/logic/artefatos_vivos.rpy",
        "docs/validacao/artefatos-vivos-nov10.md"
      ]
    }
  ],
  "artDirection": {
    "summary": "A identidade continua a do jogo: pessoas, cidade e arquitetura reconhecíveis. Às 29 pessoas anteriores soma-se Joice, amiga do campus nas três rotas. A matriz distingue arquivos, roupas, expressões, usos estáticos e capturas; a cobertura de composição e de cenário está documentada por lote. A revisão final de 10/11 já aplicou 18 correções de cabelo de Joice e 18 harmonizações de Joana, Rayane e Ítalo. Sônia, Seu Ivo, Rosângela e Dona Célia completam a revisão com outros 21 arquivos. São 57 sprites corrigidos no total, nos mesmos caminhos usados pelo jogo. O comparador em estilo-elenco.html permite abrir todas as poses e originais preservados; esse material histórico não conta como arquivo novo do jogo.",
    "wardrobe": "As seis pessoas das mentorias têm 36 imagens: duas roupas com três estados para cada uma. As 29 identidades anteriores conservam seus conjuntos; Joice acrescenta cinco roupas e 18 arquivos: campus com cinco expressões, casa, passeio, chuva e celebração com três estados, além do retrato. Um alias do mesmo PNG não é outro desenho. A roupa de chuva é uma ocasião narrada, sem sistema novo de clima.",
    "lighting": "A casa de Joice acrescenta dia, tarde, noite e chuva como variantes do mesmo cenário ficcional, sem endereço ou reprodução de uma residência pessoal. O mapa mantém o relógio existente. Pares de luz do quarto e dos interiores permanecem no acervo; as capturas de rodadas anteriores não certificam automaticamente esta iteração. A ocasião narrada de chuva pertence a Joice na semana 5; não é clima compartilhado da cidade.",
    "limits": [
      "Arquivo ou alias não demonstra alcance em partida. Uso narrativo abaixo é referência estática com fonte consultável.",
      "Captura de uma expressão não valida todas as roupas, expressões ou ramos. Sem identificação, a matriz informa Sem captura associada.",
      "Capturas antigas permanecem evidência de sua revisão. Esta onda exige inspeção própria de elenco, agenda e produto.",
      "A atuação preserva identidade, roupa e proporção. Não existe seleção automática de roupa por clima.",
      "A harmonização de Bia e Lorena reúne 15 arquivos de roupas e retratos já existentes. Eles não contam como novas identidades ou conjuntos. Arte presente e troca no runtime são verificações separadas."
    ]
  },
  "roadmap": [
    {
      "title": "30 pessoas, roupas e convivência",
      "status": "Implementado · cenários documentados",
      "reason": "29 identidades anteriores e Joice aparecem no inventário. A matriz separa arte, expressão, referência e captura; os resultados de suíte não encerram a inspeção visual."
    },
    {
      "title": "Entrega em três dimensões",
      "status": "Validado no motor: 11 casos e 28 asserções",
      "reason": "Publicação, revisão e falhas observadas ficam separadas de aprendizagem e relações."
    },
    {
      "title": "Agenda e noites da semana",
      "status": "Implementado · cenários documentados",
      "reason": "Reserva, acordo e realização são distintos. A cronologia e a migração preservam a semana legada e os tetos de recompensa. A suíte específica passou com 8 casos e 20 asserções e a global ciclo15 também passou."
    },
    {
      "title": "Chat factual",
      "status": "Local validado no motor: 7 casos e 37 asserções",
      "reason": "Rota, marco e participantes filtram os fatos. A suíte local não valida o serviço remoto."
    },
    {
      "title": "Serviço remoto",
      "status": "Dependência externa",
      "reason": "Deployment e extensão factual ainda não comprovados. Disponibilidade, tom e spoilers exigem conversa sintética no servidor confirmado."
    },
    {
      "title": "Inglês completo",
      "status": "Dependência editorial",
      "reason": "554 blocos ativos correspondem ao roteiro atual e continuam em português; 174 blocos anteriores estão arquivados. IDs e bytes de origem foram preservados. A tradução e revisão editorial integral seguem pendentes."
    },
    {
      "title": "Duração, compreensão e diversão",
      "status": "Dependência de participantes",
      "reason": "Protocolo preparado para seis pessoas; nenhuma sessão humana realizada. A estimativa anterior não vira medição."
    },
    {
      "title": "Arrastar, microscópio e passagem de turno",
      "status": "Conceito preservado",
      "reason": "Propostas e material doador não viram funções entregues por existir uma imagem."
    },
    {
      "title": "Open Finance, WhatsApp e Adeus Cigarro",
      "status": "Investigação na narrativa",
      "reason": "Acordos de escopo não demonstram integrações externas funcionando."
    },
    {
      "title": "Joice e aulas aplicadas",
      "status": "Implementado · cenários documentados",
      "reason": "Rotina nas três rotas, casa ficcional, cinco roupas e três experiências de aula estão integradas. Capturas mostram abertura com anexo, roupas, caderno, objetos da casa e capacidade de 75/105 minutos. A regressão integrada ciclo15 passou; o playtest humano continua pendente."
    },
    {
      "title": "Mostrar a interface a Joice",
      "status": "Validado no motor · cenários definidos",
      "reason": "Uma escolha explícita compartilha uma cópia por revisão e guarda o comentário visual. Tempo, amizade, aprendizagem, resultados e publicação continuam separados."
    },
    {
      "title": "Harmonização de Bia e Lorena",
      "status": "Integrado · composições observadas",
      "reason": "Oito arquivos de Lorena e sete de Bia revisam o acabamento de roupas e retratos existentes. Aliases e contatos foram integrados; 14 casos e 32 asserções verificaram a composição preparada no motor. Os originais permanecem no acervo. Não é uma validação de todo o elenco."
    },
    {
      "title": "Cidade pública nas três rotas",
      "status": "Implementado · cenários definidos",
      "reason": "Quatro POIs compartilhados: três visitas públicas e a oficina aberta. Acesso, custo único, memória, retorno e save/load têm verificação própria; não se afirma caminhada livre por todos os ambientes."
    },
    {
      "title": "Artefatos vivos",
      "status": "Validado no motor",
      "reason": "Seis casos normal/maior e 46 asserções verificam escolha de cartões, sequência de cadastro, publicação do Compasso, consulta pelo notebook e persistência."
    }
  ],
  "review": {
    "strengths": [
      "Três problemas diferentes tornam o mesmo ciclo de engenharia concreto: ficha clínica, confiança no total de gastos e acompanhamento de chamado.",
      "O jogo permite errar, explica a consequência e oferece revisão sem game over. A primeira tentativa continua visível no resumo.",
      "Pistas retornam em decisões posteriores; mentoring, amizade, cansaço e acordos recebem falas próprias no final.",
      "As oficinas deixam ver defeitos de estado e não só escolher uma resposta certa: gravação prematura, exclusão ao abrir a confirmação e permissão protegida apenas pela tela.",
      "Documentos guardam pendências reais e evidências por revisão. O jogador pode seguir sem transformar um ensaio incompleto em aprovação.",
      "O mapa conserva escala, agenda e deslocamento do jogo completo; tempo limitado dá sentido a descanso, observação e convivência."
    ],
    "gaps": [
      "O inglês permanece parcial: 554 blocos ativos ainda em português e 174 arquivados, sem tradução e revisão integral das três rotas.",
      "A cidade ganhou entradas públicas e oficina, mas não oferece caminhada livre por todos os cenários. As capturas verificam os espaços e ações preparados, não a exploração completa de uma partida.",
      "O contexto factual não foi negociado nem validado no serviço remoto.",
      "O protocolo de playtest não foi executado: ritmo, duração, compreensão e diversão continuam sem observação humana.",
      "A presença de arquivo ou chamada estática não comprova composição no motor. A matriz mostra roupas e expressões sem captura associada.",
      "As oficinas usam amostras fictícias. Entrega consistente não certifica domínio profissional ou todos os módulos do produto."
    ]
  },
  "evidence": [
    {
      "id": "identidades-produtos",
      "state": "validado",
      "title": "GranaGo, Compasso e ByeByeFumo no motor",
      "detail": "A rodada GranaGo de 10/11 passou 45 casos e 216 asserções nas cinco suítes principais, além de oito casos de captura e seis asserções. Os 33 testes Python direcionados e o lint também passaram após a troca da paleta. Vinte capturas nativas em 1920 × 1080 documentam a versão 1.4.3-identidades: oito GranaGo e doze Compasso/ByeByeFumo atualizadas. As oito capturas Miúdo continuam históricas. Não é suíte global, playtest humano nem validação de todas as ilustrações estáticas.",
      "sources": ["docs/validacao/identidades-produtos.md", "docs/design/identidades-produtos.md", "docs/arte/identidades-produtos.json"]
    },
    {
      "id": "historias-cidade-propostas",
      "state": "conceito",
      "title": "14 roteiros completos para a vida na cidade",
      "detail": "As 14 histórias têm roteiros completos, com falas, escolhas, artefato e retorno para as três rotas. Continuam não jogáveis; novos personagens e lugares aguardam integração. Separadamente, o aceite da ajuda a Joice na semana 3 e as consultas Favores e Conquistas foram integrados ao notebook. As memórias narrativas completas continuam propostas.",
      "sources": ["docs/catalogo/sidequests.html", "docs/plans/2026-11-10-sidequests-cidade-campus.md", "docs/design/conquistas-cidade-proposta.md"]
    },
    {
      "id": "joice-convivencia",
      "state": "validado",
      "title": "Joice, cinco roupas e uma casa ficcional",
      "detail": "18 imagens de personagem, quatro fundos da casa ficcional, mapa e caderno integrados às três rotas. A abertura tem captura ciclo15 e suíte de 5 casos/9 asserções; a casa mostra objetos em três condições, com suíte de 6 casos/6 asserções no ciclo14. Cinco roupas e mapa em três horários também têm capturas. A regressão integrada ciclo15 passou; não houve playtest humano.",
      "sources": [
        "game/data/joice.rpy",
        "game/story/joice.rpy",
        "docs/arte/joice-proveniencia.json",
        "docs/arte/joice-cenarios-icone-proveniencia.json"
      ]
    },
    {
      "id": "elenco",
      "state": "implementado",
      "title": "Pessoas, roupas e expressões",
      "detail": "As seis pessoas novas têm 36 imagens e seis capturas de encontros preparados. O SDK registrou 46 casos e 184 asserções de figurinos. A revisão visual inspecionou 62 capturas representativas das 108 de atuação; não foi uma partida humana ou prova de todos os diálogos.",
      "sources": [
        "docs/arte/elenco-continuidade-proveniencia.json",
        "docs/arte/figurinos-expressoes-proveniencia.json",
        "docs/validacao/revisao-continuidade-joice.md"
      ]
    },
    {
      "id": "produto",
      "state": "validado",
      "title": "Publicação e resultados separados",
      "detail": "Suíte Ren’Py avaliacao_projeto: 11 casos e 28 asserções aprovados nesta onda. Não aprova todo software de produção.",
      "sources": [
        "docs/validacao/entrega-continuidade.md",
        "game/tests/avaliacao_projeto.rpy"
      ]
    },
    {
      "id": "chat-local",
      "state": "validado",
      "title": "Chat factual local e fallback",
      "detail": "Suíte Ren’Py chat_contextual: 7 casos e 37 asserções aprovados nesta onda, sem transporte real.",
      "sources": [
        "docs/design/contrato-chat-contextual.md",
        "docs/validacao/chat-contextual.md"
      ]
    },
    {
      "id": "agenda",
      "state": "validado",
      "title": "Planejamento, acordo e duas noites",
      "detail": "Estado e calendário implementados. A suíte específica passou com 8 casos e 20 asserções; capturas registram reserva/acordo e a global ciclo15 passou. Essas evidências não substituem sessões humanas.",
      "sources": [
        "docs/design/cronologia-semanal.md",
        "game/tests/agenda_semanal.rpy"
      ]
    },
    {
      "id": "remoto",
      "state": "dependencia",
      "title": "Servidor de chat",
      "detail": "Deployment e extensão factual ainda não comprovados. Latência, tom e spoilers exigem validação real.",
      "sources": [
        "docs/design/contrato-chat-contextual.md"
      ]
    },
    {
      "id": "playtest",
      "state": "dependencia",
      "title": "Sessões com jogadores",
      "detail": "Protocolo e planilha preparados; zero participantes observados. Teste automático não mede duração de partida.",
      "sources": [
        "docs/pesquisa/playtest-continuidade.md",
        "docs/pesquisa/sessoes-continuidade.csv"
      ]
    },
    {
      "id": "ingles",
      "state": "dependencia",
      "title": "Tradução e revisão em inglês",
      "detail": "554 blocos narrativos ativos, ainda em português, e 174 arquivados fora do runtime. A validação técnica passou em 6 casos e 13 asserções; isso não é tradução editorial. As três rotas continuam sem revisão integral em inglês.",
      "sources": [
        "docs/validacao/localizacao-continuidade.md"
      ]
    },
    {
      "id": "conceitos",
      "state": "conceito",
      "title": "Propostas que continuam propostas",
      "detail": "Arrastar, microscópio, passagem de turno e integrações externas não viram funções por aparecerem no material doador.",
      "sources": [
        "docs/catalogo/oficinas.html",
        "docs/recuperacao/revisao-doador.md"
      ]
    },
    {
      "id": "universidade",
      "state": "implementado",
      "title": "Três aulas com aplicação voluntária",
      "detail": "A suíte universidade passou novamente no ciclo14 com 6 casos e 21 asserções. A capacidade tem capturas de 75 e 105 minutos na mesma linha de 90, com excedente escrito. Hierarquia e critério conservam suas capturas. Esses estados preparados não comprovam aplicação posterior na bancada.",
      "sources": [
        "docs/design/aulas-universidade.md",
        "game/tests/universidade.rpy"
      ]
    },
    {
      "id": "joice-previa",
      "state": "validado",
      "title": "Prévia compartilhada e memória de Joice",
      "detail": "Compartilhar, cancelar, teclado e save/load verificados em 12 casos e 36 asserções. Há uma captura de fixture em fonte maior para cada rota. Isso não é uma partida humana; mostrar não aprova, publica ou altera o produto.",
      "sources": [
        "docs/design/joice-previa-projeto.md",
        "game/tests/joice_previa.rpy",
        "docs/validacao/capturas-continuidade.json"
      ]
    },
    {
      "id": "harmonizacao",
      "state": "validado",
      "title": "Bia e Lorena no motor",
      "detail": "Quinze arquivos revisam as roupas e retratos existentes. Aliases e contatos foram integrados; 14 casos e 32 asserções verificaram composições preparadas. O atlas publica dois trios e os contatos ampliados, sem apresentá-los como encontros novos.",
      "sources": [
        "docs/validacao/revisao-harmonizacao-mapa.md",
        "docs/validacao/capturas-continuidade.json"
      ]
    },
    {
      "id": "contatos",
      "state": "validado",
      "title": "Grade de contatos, rolagem e retorno",
      "detail": "9 casos, 48 asserções e 19 hooks aprovados no lote contatos-final. As três rotas foram exercitadas com todos os contatos, texto normal/maior e teclado até Joice; outra preparação manteve somente ela conhecida. Cinco capturas documentam topo, fim da Saúde e lista filtrada. Não é validação do backend remoto.",
      "sources": [
        "game/tests/contatos_completos.rpy",
        "docs/validacao/capturas-continuidade.json"
      ]
    },
    {
      "id": "global-campus",
      "state": "validado",
      "title": "Global canônica · revisão 1709f7c",
      "detail": "A global de 1709f7c passou com 323 casos, 1.393 asserções, 572 hooks e 31 suítes em 919,279 segundos, stderr vazio. Ela antecede o ajuste final de relógio a52dd6d e não o aprova automaticamente. Tempo de runner não é duração humana.",
      "sources": [
        "docs/validacao/entrega-campus-1.4.md"
      ]
    },
    {
      "id": "build-campus",
      "state": "validado",
      "title": "Pacote Windows 1.4 de 9/11 · histórico",
      "detail": "A entrega histórica de runtime a52dd6d passou lint e conferência do ZIP: 899 arquivos de jogo idênticos ao canônico daquela revisão, mais dois metadados oficiais do SDK. Esta evidência não valida nem inclui automaticamente as mudanças de 10/11 no checkout. Um novo pacote exige build e verificação próprios.",
      "sources": [
        "docs/validacao/entrega-campus-1.4.md",
        "docs/validacao/compatibilidade-saves.md",
        "docs/validacao/pacote-campus-manual.md"
      ]
    },
    {
      "id": "notebook-inicial",
      "state": "validado",
      "title": "Notebook antes da escolha da vaga",
      "detail": "Correção integrada em 1709f7c: notebook pessoal antes da vaga e Agenda desabilitada até haver projeto ou evidência legítima do legado Saúde. Joice e extras da faculdade não escolhem uma rota. Suíte específica 9 casos/44 asserções; cinco testes Python aprovados. Quatro capturas ciclo17 mostram o controle antes da vaga e as três rotas depois da escolha.",
      "sources": [
        "docs/validacao/revisao-notebook-inicial.md",
        "docs/validacao/notebook-antes-da-vaga.md"
      ]
    },
    {
      "id": "relogio-final",
      "state": "validado",
      "title": "Relógio nos retornos ao quarto",
      "detail": "a52dd6d corrige cinco cenas sem alterar falas, menus ou recompensas. Após o patch, Saúde, Startup e Corporativo chegaram ao final: 3 casos SDK, 36 asserções e 7 hooks aprovados em 192,353 segundos. Seis testes diretos Python passaram. Essa cobertura é separada da global anterior.",
      "sources": [
        "docs/validacao/relogio-retornos.md",
        "docs/validacao/limites-entrega-campus.md"
      ]
    },
    {
      "id": "entrega-cidade-nov10",
      "state": "validado",
      "title": "Entrega 1.4.1-cidade · runtime cc72dc4",
      "detail": "Integrada na pasta principal em 10/11. Os 219 testes Python passaram; as três rotas chegaram ao epílogo (37 asserções), incluindo a nova consulta da startup. O pacote Windows passou lint e conferência do ZIP: 909 arquivos do jogo idênticos ao canônico, mais dois metadados do SDK. A chuva continua localizada e o chat remoto não foi validado.",
      "sources": [
        "docs/validacao/entrega-cidade-1.4.1.md",
        "docs/validacao/revisao-cruzada-nov10.md"
      ]
    },
    {
      "id": "cidade-publica-nov10",
      "state": "validado",
      "title": "Cidade pública e oficina com Daiana",
      "detail": "Na rodada de 10/11, cidade_aberta passou 6 casos/51 asserções; universidade 6/21; mundo_rotina 20/92. Sete capturas mostram as três entradas públicas em fonte normal/maior e a oficina no auditório. Os 27 testes Python desses assuntos passaram. Daiana é convidada, sem contato novo ou função permanente de professora.",
      "sources": [
        "docs/design/cidade-aberta-nov10.md",
        "game/tests/cidade_aberta.rpy"
      ]
    },
    {
      "id": "artefatos-vivos-nov10",
      "state": "validado",
      "title": "Escolhas visíveis no Kanban, cadastro e Compasso",
      "detail": "A suíte artefatos_vivos passou seis casos, 46 asserções e 13 hooks. As capturas mostram os planos, a gravação indevida, a ordem revisada e a diferença do portal após uma mudança. Essa cobertura é de estados preparados e não de todo o roteiro ou de jogadores humanos.",
      "sources": [
        "docs/validacao/artefatos-vivos-nov10.md",
        "game/tests/artefatos_vivos.rpy"
      ]
    }
  ],
  "iteration": "10 de novembro de 2026 · GranaGo, Compasso e ByeByeFumo · 14 roteiros escritos; aceite inicial de Joice e consultas no notebook",
  "productIdentities": {
    "status": "Três identidades observadas no motor · versão 1.4.3-identidades",
    "summary": "GranaGo usa violeta, lima e papel claro; Compasso conserva ameixa e cobre; ByeByeFumo mantém azul clínico. As capturas atuais vêm do Ren’Py em 1920 × 1080, sem redimensionamento dos arquivos, com fonte normal e maior. As imagens das marcas anteriores permanecem identificadas como históricas. São estados preparados de teste, não uma partida humana completa; ilustrações estáticas têm procedência separada.",
    "historicalNotice": "Captura histórica de uma identidade anterior. Pode mostrar Trocado, Miúdo ou Farol e paletas substituídas; documenta aquela rodada, não a apresentação atual de GranaGo ou Compasso. O estado de revisão de cada produto está indicado no respectivo cartão.",
    "historicalCapturePaths": [
      "docs/validacao/capturas/artefatos-vivos/av_cadastro_gravacao_prematura_abaixo_maior.png",
      "docs/validacao/capturas/artefatos-vivos/av_cadastro_ordem_corrigida.png",
      "docs/validacao/capturas/artefatos-vivos/av_farol_divergente.png",
      "docs/validacao/capturas/artefatos-vivos/av_farol_publicado_maior.png",
      "docs/validacao/capturas/artefatos-vivos/av_kanban_extras.png",
      "docs/validacao/capturas/artefatos-vivos/av_kanban_revisado.png",
      "docs/validacao/capturas/continuidade/entrega_corporativo_maior.png",
      "docs/validacao/capturas/continuidade/entrega_saude_maior.png",
      "docs/validacao/capturas/continuidade/entrega_startup_maior.png",
      "docs/validacao/capturas/continuidade/joice_previa_corporativo_maior.png",
      "docs/validacao/capturas/continuidade/joice_previa_saude_maior.png",
      "docs/validacao/capturas/continuidade/joice_previa_startup_maior.png",
      "docs/validacao/capturas/identidades-produtos/miudo-organizador.png",
      "docs/validacao/capturas/identidades-produtos/miudo-organizador_maior.png",
      "docs/validacao/capturas/identidades-produtos/miudo-oficina.png",
      "docs/validacao/capturas/identidades-produtos/miudo-oficina_maior.png",
      "docs/validacao/capturas/identidades-produtos/miudo-quadro.png",
      "docs/validacao/capturas/identidades-produtos/miudo-quadro_maior.png",
      "docs/validacao/capturas/identidades-produtos/miudo-previa-joice.png",
      "docs/validacao/capturas/identidades-produtos/miudo-previa-joice_maior.png"
    ],
    "cards": [
      {
        "id": "granago", "name": "GranaGo", "route": "startup",
        "icon": "game/images/brands/granago_icon.png",
        "status": "Interface GranaGo observada no motor · fonte normal e maior",
        "palette": [{"name": "Violeta", "value": "#5B3BC4"}, {"name": "Lima", "value": "#C9F27A"}, {"name": "Papel claro", "value": "#F7F5FF"}, {"name": "Tinta", "value": "#241B3D"}],
        "description": "Carteira violeta com aba lima e seta horizontal, marca GranaGo e identidade jovem para o aplicativo financeiro. O organizador, a bancada e a prévia de Joice preservam a ordem escolhida e os valores da amostra. Lima indica seleção, sem representar dinheiro ganho ou evidência de trabalho concluído.",
        "captures": [
          {"path": "docs/validacao/capturas/identidades-produtos/granago-organizador.png", "title": "GranaGo · organizar a lista · fonte normal", "width": 1920, "height": 1080},
          {"path": "docs/validacao/capturas/identidades-produtos/granago-organizador_maior.png", "title": "GranaGo · organizar a lista · fonte maior", "width": 1920, "height": 1080},
          {"path": "docs/validacao/capturas/identidades-produtos/granago-oficina.png", "title": "GranaGo · bancada de exclusão · fonte normal", "width": 1920, "height": 1080}
        ],
        "sources": ["docs/design/identidades-produtos.md", "docs/validacao/identidades-produtos.md", "docs/arte/identidades-produtos.json"]
      },
      {
        "id": "compasso", "name": "Compasso", "route": "corporativo",
        "icon": "game/images/brands/compasso_icon.png",
        "palette": [{"name": "Ameixa", "value": "#42283f"}, {"name": "Papel", "value": "#f4f1f4"}, {"name": "Tinta", "value": "#29232c"}, {"name": "Cobre", "value": "#a85532"}],
        "description": "Trajeto angular com três nós e ponta aberta, marca em maiúsculas e separação entre identificação, estado, solução e histórico. O cobre acompanha eventos já registrados. A consulta pública continua distinguível da gestão interna e preserva divergências observadas.",
        "captures": [
          {"path": "docs/validacao/capturas/identidades-produtos/compasso-antes-depois.png", "title": "Compasso · consulta antes/depois · fonte normal", "width": 1920, "height": 1080},
          {"path": "docs/validacao/capturas/identidades-produtos/compasso-antes-depois_maior.png", "title": "Compasso · consulta antes/depois · fonte maior", "width": 1920, "height": 1080},
          {"path": "docs/validacao/capturas/identidades-produtos/compasso-oficina.png", "title": "Compasso · bancada · fonte normal", "width": 1920, "height": 1080}
        ],
        "sources": ["docs/design/identidades-produtos.md", "docs/validacao/identidades-produtos.md", "docs/arte/identidades-produtos.json"]
      },
      {
        "id": "byebyefumo", "name": "ByeByeFumo", "route": "saude",
        "icon": "game/images/brands/byebyefumo_icon.png",
        "palette": [{"name": "Azul clínico", "value": "#2563eb"}, {"name": "Título", "value": "#173b74"}, {"name": "Papel frio", "value": "#f3f6fa"}, {"name": "Tinta", "value": "#203044"}],
        "description": "Coração azul com sinal sem fumo, marca em caixa mista e campos clínicos alinhados. Sequência, ficha e rastro permanecem separados; uma ficha gravada antes da recusa continua visível. A prévia compartilhada omite o conteúdo dos campos pessoais.",
        "captures": [
          {"path": "docs/validacao/capturas/identidades-produtos/byebyefumo-fichas.png", "title": "ByeByeFumo · fichas antes/depois · fonte normal", "width": 1920, "height": 1080},
          {"path": "docs/validacao/capturas/identidades-produtos/byebyefumo-fichas_maior.png", "title": "ByeByeFumo · fichas antes/depois · fonte maior", "width": 1920, "height": 1080},
          {"path": "docs/validacao/capturas/identidades-produtos/byebyefumo-oficina.png", "title": "ByeByeFumo · bancada clínica · fonte normal", "width": 1920, "height": 1080}
        ],
        "sources": ["docs/design/identidades-produtos.md", "docs/validacao/identidades-produtos.md", "docs/arte/identidades-produtos.json"]
      }
    ],
    "proposalLinks": [
      {"title": "14 histórias além do estágio", "path": "docs/catalogo/sidequests.html", "status": "14 roteiros escritos · histórias ainda não jogáveis"},
      {"title": "Plano completo das histórias", "path": "docs/plans/2026-11-10-sidequests-cidade-campus.md", "status": "Planejamento para implementação futura"},
      {"title": "Ler todos os roteiros", "path": "docs/roteiros/favores/README.md", "status": "Falas, escolhas, agenda e retorno escritos"},
      {"title": "Memórias narrativas da cidade", "path": "docs/design/conquistas-cidade-proposta.md", "status": "Artefatos e retornos propostos; consultas básicas já integradas"},
      {"title": "Direção de áudio", "path": "docs/design/audio-direcao.md", "status": "Atuação, ambientes e uso dos canais de som"}
    ]
  },
  "revision10": {
    "cards": [
      {
        "title": "Entrar sem mudar de estágio",
        "description": "Instituto, Casarão e Torre Vértice têm espaços públicos com ações próprias nas três rotas. Cada visita custa 15 minutos, além do trajeto. Consultórios, reuniões e dados de outra rota continuam reservados.",
        "sources": [
          "game/data/cidade_aberta.rpy",
          "game/story/interiores/cidade_aberta.rpy"
        ]
      },
      {
        "title": "Uma oficina com memória",
        "description": "A partir da semana 2, Daiana conduz uma oficina aberta na Aceleradora como convidada. Ouvir uma dúvida ou experimentar dois cartazes custa 45 minutos e 1 energia. A escolha fica na semana e pode ser lembrada na próxima visita; repetir não duplica a ação.",
        "sources": [
          "docs/design/cidade-aberta-nov10.md",
          "game/logic/cidade_aberta.rpy"
        ]
      },
      {
        "title": "O projeto muda diante dos olhos",
        "description": "O notebook mostra o Kanban conforme o plano, fichas antes/depois conforme a sequência de cadastro e a consulta do Compasso conforme a evidência da bancada. Abrir a consulta não testa, publica nem aprova o produto.",
        "sources": [
          "docs/validacao/artefatos-vivos-nov10.md",
          "game/logic/artefatos_vivos.rpy"
        ]
      }
    ],
    "questions": [
      "Uma pessoa que ainda não viu o jogo distingue uma entrada pública das salas privadas do estágio?",
      "As duas opções da oficina ajudam a formar uma pergunta que a pessoa gostaria de investigar em outra visita?",
      "Ao comparar as fichas ou o portal, o jogador identifica o efeito da escolha sem confundir ensaio com entrega aprovada?",
      "As artes revisadas preservam a identidade de cada pessoa em fundos claros, escuros e em diálogos? A comparação isolada não responde por toda a composição.",
      "O tempo de leitura e a exploração cabem no ritmo esperado? Essa resposta ainda depende de playtest humano."
    ]
  }
};
