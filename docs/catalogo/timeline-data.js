/* Janelas nominais dos dados; ramos editoriais com fontes no guia. */
window.RW_TIMELINE = {
  "routes": {
    "saude": {
      "title": "Saúde · ByeByeFumo",
      "doc": "../roteiros/saude.md",
      "weeks": [
        "Conhecer a equipe e o problema",
        "Ouvir e classificar",
        "Especificar e inspecionar",
        "Arquitetura e escopo",
        "Planejar e estudar",
        "Implementar e revisar",
        "Testar e proteger",
        "Publicar e avaliar"
      ],
      "scenes": [
        {
          "week": 1,
          "title": "scene_1_quarto — a candidatura",
          "text": "A abertura compartilhada apresenta o quarto, os objetos e o currículo. A vaga de sistema web em parceria com a universidade escolhe a Saúde. A promessa de impacto social inicia a jornada, mas detalhes do cadastro e das integrações ainda terão de ser levantados.",
          "source": "game/story/act1_descoberta/scene_1_quarto.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "scene_2_escritorio — conhecer a equipe",
          "text": "Depois do ônibus, Emily recebe o protagonista no prédio do projeto. O escritório, os colegas e o ByeByeFumo dão rosto ao estágio. Os contatos entram no celular conforme a apresentação; estar no mesmo ambiente explica por que uma pessoa pode aparecer indisponível para mensagens.",
          "source": "game/story/act1_descoberta/scene_2_escritorio.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "scene_3_reuniao_inicial — o ciclo completo",
          "text": "A reunião apresenta elicitação, especificação, arquitetura, codificação, testes e implantação. O jogador pode perguntar por que cada etapa importa, como uma falha se propaga e como a equipe organiza o processo. Segurança aparece desde o começo, junto do primeiro registro no notebook.",
          "source": "game/story/act1_descoberta/scene_3_reuniao_inicial.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "scene_4_retorno_casa — levar perguntas para casa",
          "text": "O retorno à república permite organizar a primeira semana, abrir os contatos e preparar a próxima conversa. O bloco de tempo livre e o ponto de parada encerram a descoberta sem exigir explorar todos os lugares. A partir daqui a agenda distribui pessoas e atividades pela cidade.",
          "source": "game/story/act1_descoberta/scene_4_retorno_casa.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "scene_5_preparacao_entrevista — preparar a escuta",
          "text": "O trajeto e o café situam a preparação com Emily. O roteiro serve para descobrir situações de uso, não só pedir aprovação de uma solução desenhada. A forma de lidar com o atraso e de oferecer café constrói relação; o estudo de elicitação prepara a entrevista clínica.",
          "source": "game/story/act2_levantamento/scene_5_preparacao_entrevista.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "scene_6_entrevista_stakeholders — ouvir as médicas",
          "text": "Michelle e Nathalia descrevem o trabalho e disputam prioridade entre relatórios e notificações. Pedir um episódio recente ajuda a sair da lista abstrata de funcionalidades. A palavra “prático” precisa virar tarefa observável. Histórico de saúde, comorbidades, psiquiatria, álcool e tabagismo ampliam o levantamento.",
          "source": "game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "scene_7_avaliacao_requisitos — classificar e revisar",
          "text": "A equipe devolve feedback da entrevista. Três itens exigem distinguir requisito funcional, não funcional e desejo ainda não confirmado. O jogador recebe explicação e revisão orientada depois de uma resposta inadequada; a primeira tentativa continua registrada para o resumo de aprendizagem.",
          "source": "game/story/act2_levantamento/scene_7_avaliacao_requisitos.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "scene_8_cafe_informal — aprender com colegas",
          "text": "No café, projetos antigos, hobbies, tarefas e perrengues abrem conversas diferentes. A revisão de código é discutida como prática de colaboração, com espaço para revisão própria e por pares. O conteúdo social aproxima a equipe antes da especificação, sem funcionar como entrevista com os stakeholders.",
          "source": "game/story/act2_levantamento/scene_8_cafe_informal.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "scene_9_retorno_casa_sem2 — consolidar o levantamento",
          "text": "A volta para casa fecha a semana de entrevistas e classificação. Notebook e contatos permitem reler o que foi registrado e conversar com quem está disponível. A próxima semana transforma situações clínicas em fluxos e critérios, em vez de tratar a primeira anotação como especificação pronta.",
          "source": "game/story/act2_levantamento/scene_9_retorno_casa_sem2.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "scene_10_criacao_casos_uso — cadastro e exceções",
          "text": "Emily trabalha o UC1: Cadastro de Paciente, incluindo fluxos alternativos e palavras vagas. Quem observou o paciente sem CPF pode trazer essa pista: a alternativa provisória exige nome, data de nascimento e nome da mãe. É preciso confirmar essa regra; a oficina posterior mantém a pendência se ela não foi discutida.",
          "source": "game/story/act3_especificacao/scene_10_criacao_casos_uso.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "scene_11_almoco_equipe — escolher com quem sentar",
          "text": "Três mesas aproximam o jogador de Joseph e Heitor, César e Lucas, ou Daiana e Mateus. As conversas misturam trabalho e vida pessoal. A escolha distribui oportunidades de amizade e prepara o tom das cenas de código, qualidade e do aniversário; não muda qual projeto está sendo construído.",
          "source": "game/story/act3_especificacao/scene_11_almoco_equipe.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "scene_12_especificacao_requisitos — inspecionar antes de codar",
          "text": "Quatro inspeções encontram lacunas na escala HAD, na lista de substâncias, nas fronteiras da pontuação e na medição de desempenho. A escrita pede requisito e critério para avisar no mesmo dia a profissional quando um paciente faltar ao retorno. O feedback mostra por que informação ausente pode produzir implementações diferentes.",
          "source": "game/story/act3_especificacao/scene_12_especificacao_requisitos.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "scene_13_retorno_casa_sem3 — reler o documento",
          "text": "Em casa, a semana de casos de uso e inspeção vira material de estudo. O registro conserva o aprendizado e a escrita livre conserva o que foi redigido, mesmo quando ficou pendente. O fechamento dá lugar à arquitetura e à conversa sobre o que cabe na primeira entrega.",
          "source": "game/story/act3_especificacao/scene_13_retorno_casa_sem3.rpy",
          "conditional": false
        },
        {
          "week": 4,
          "title": "scene_14_discussao_arquitetura — decisão e acordo",
          "text": "Monolito, microsserviços e modularização progressiva recebem argumentos concretos. Michelle pede integração com o Adeus Cigarro; a equipe mostra o impacto sobre autosave e escalas. O jogador negocia entregar a base primeiro ou investigar agora com nova data. Prometer tudo ou recusar sem conversa leva à revisão, não a uma integração entregue.",
          "source": "game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy",
          "conditional": false
        },
        {
          "week": 4,
          "title": "scene_15_aniversario_surpresa — celebrar Mateus",
          "text": "Bolo, vaquinha, cartões, playlist, enfeites e slides oferecem formas de participar do aniversário de Mateus. Quem acompanhou o almoço reconhece melhor um detalhe da vida dele. A festa dá continuidade às relações do escritório antes de a cobrança do cronograma voltar ao centro.",
          "source": "game/story/act4_arquitetura/scene_15_aniversario_surpresa.rpy",
          "conditional": false
        },
        {
          "week": 5,
          "title": "scene_16_reuniao_gerenciamento — priorizar o trabalho",
          "text": "A equipe avalia ritmo, prazo e retrabalho. Cabem dois itens: autosave do histórico e cálculo HAD com aviso de resposta incompleta cobrem a necessidade; gráficos 3D e integração do Adeus Cigarro disputam a mesma capacidade. A conversa de riscos e organização do time procura sustentar a entrega combinada.",
          "source": "game/story/act4_arquitetura/scene_16_reuniao_gerenciamento.rpy",
          "conditional": false
        },
        {
          "week": 5,
          "title": "scene_17_tarde_estudos_tecnicos — estudar com retorno",
          "text": "Perguntas sobre critério de aceitação e code review conectam teoria e trabalho. É possível aprofundar o estudo ou seguir; qualidade e inteligência artificial abrem outros assuntos. Acertar todas as perguntas da tarde libera a Medalha de Estudo, enquanto os demais resultados recebem incentivo para continuar aprendendo.",
          "source": "game/story/act4_arquitetura/scene_17_tarde_estudos_tecnicos.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "scene_17b_resumos_ia — catorze resumos",
          "text": "A Dra. Nathalia colou catorze anotações do grupo num chat de IA. Uma resposta trouxe de volta o adesivo que ela tinha suspendido. A equipe testa com uma ficha inventada, decide o que fazer hoje e escreve um pedido que dê para conferir: cada frase mostra de onde veio, e o resumo só vale com a assinatura da médica.",
          "source": "game/story/act5_implementacao/scene_17b_resumos_ia.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "scene_18_codificacao_implementacao — construir e ensaiar",
          "text": "Rapidez, boas práticas, pair programming e inovação arriscada alteram o desenvolvimento. A bancada de cadastro permite ordenar validação, duplicidade e gravação e observar fichas recusadas que foram gravadas cedo demais. Terminar à noite abre a escolha entre virar a madrugada ou descansar e revisar pela manhã. A imagem final de interface não apaga pendências do ensaio.",
          "source": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "scene_18_2_codificacao_final — revisão da manhã",
          "text": "Cena auxiliar chamada quando o jogador deixa o trabalho da noite para a manhã seguinte. Reabre o ensaio e apresenta o diff de função, validação e documentação. Revisar função e validação pode conceder Código Limpo e Código sem Bugs; a entrega pode ser uma demo, um PR explicado ou um aviso direto ao grupo.",
          "source": "game/story/act5_implementacao/scene_18_2_codificacao_final.rpy",
          "conditional": true
        },
        {
          "week": 7,
          "title": "scene_19_testes_seguranca — testar e proteger",
          "text": "Testes e segurança colocam dados clínicos em foco: anonimizar exportações, registrar quem alterou um campo e responder a incidentes. A pista da senha emprestada pode trazer a recepção para a discussão de papéis. Bugs e vulnerabilidades encontrados geram conquista; a autoavaliação de maturidade pode chegar a Excelente e liberar Privacidade Levada a Sério.",
          "source": "game/story/act5_implementacao/scene_19_testes_seguranca.rpy",
          "conditional": false
        },
        {
          "week": 8,
          "title": "scene_20_deploy_final — conferir antes de publicar",
          "text": "A documentação, os testes e o backup entram no checklist. O jogador escolhe servidor próprio, nuvem ou Docker com CI/CD. Um bug crítico exige corrigir vazamento de memória, dividir a investigação ou fazer rollback. As pistas do backup nunca restaurado e do servidor que reinicia permitem questionar evidências que pareciam suficientes.",
          "source": "game/story/act5_implementacao/scene_20_deploy_final.rpy",
          "conditional": false
        },
        {
          "week": 8,
          "title": "scene_21_avaliacao_final — mostrar o que foi construído",
          "text": "A equipe demonstra o sistema às médicas. A avaliação separa a cópia incorporada, os casos observados, o percurso de aprendizagem e as relações antes do retorno ao quarto.",
          "source": "game/story/act5_implementacao/scene_21_avaliacao_final.rpy",
          "conditional": false
        }
      ],
      "branches": [
        {
          "week": 2,
          "question": "Como transformar “prático” em requisito?",
          "options": [
            {
              "title": "Pedir um episódio e uma tarefa",
              "effect": "A entrevista produz uma situação observável para discutir."
            },
            {
              "title": "Antecipar tela ou solução",
              "effect": "A equipe explica a lacuna; a revisão permite seguir sem apagar a primeira tentativa."
            }
          ],
          "after": "Os caminhos voltam ao levantamento. Resposta inadequada não elimina a campanha.",
          "scene": "game/story/act2_levantamento/scene_6_entrevista_stakeholders.rpy"
        },
        {
          "week": 3,
          "question": "Em qual mesa do almoço sentar?",
          "options": [
            {
              "title": "Joseph e Heitor",
              "effect": "Conversa e vínculos próprios dessa mesa."
            },
            {
              "title": "César e Lucas",
              "effect": "Outro diálogo e oportunidades de amizade."
            },
            {
              "title": "Daiana e Mateus",
              "effect": "Conversa que deixa contexto para o aniversário de Mateus."
            }
          ],
          "after": "Uma mesa é escolhida nessa ocasião; as três conversas não ocorrem no mesmo almoço. A especificação continua depois.",
          "scene": "game/story/act3_especificacao/scene_11_almoco_equipe.rpy"
        },
        {
          "week": 4,
          "question": "Integração com Adeus Cigarro: qual acordo?",
          "options": [
            {
              "title": "Base primeiro",
              "effect": "Autosave e escalas permanecem na entrega; investigar a integração fica para depois."
            },
            {
              "title": "Investigar agora",
              "effect": "A investigação entra antes, com renegociação da data."
            }
          ],
          "after": "Ambos são acordos válidos lembrados na entrega. Prometer tudo sem negociar recebe revisão.",
          "scene": "game/story/act4_arquitetura/scene_14_discussao_arquitetura.rpy"
        },
        {
          "week": 6,
          "question": "Só se ainda houver trabalho após sair do escritório",
          "options": [
            {
              "title": "Virar a noite",
              "effect": "Gasta 3 de energia e adiciona 60 min de hora extra a descontar no próximo bloco; não chama a revisão da manhã."
            },
            {
              "title": "Descansar e revisar pela manhã",
              "effect": "Chama scene_18_2_codificacao_final, com revisão e formas de apresentar o que foi feito.",
              "source": "game/story/act5_implementacao/scene_18_2_codificacao_final.rpy"
            }
          ],
          "after": "Se já terminou no escritório, nenhuma dessas duas opções aparece. Os caminhos seguem à semana 7; evidências da oficina continuam independentes da fala narrativa.",
          "scene": "game/story/act5_implementacao/scene_18_codificacao_implementacao.rpy"
        }
      ],
      "events": [
        {
          "week": 1,
          "kind": "Item",
          "title": "Notebook, celular e kit",
          "text": "Coleta no quarto: notebook e celular entram na mochila; bloco, caneta e garrafa completam os materiais. A vaga seleciona uma campanha inteira.",
          "links": [
            [
              "../roteiros/abertura-e-epilogo.md",
              "Abertura e itens"
            ]
          ]
        },
        {
          "week": 2,
          "kind": "Atividade",
          "title": "Campus, biblioteca e oficina aberta",
          "text": "Aulas e grupo têm duração própria. Biblioteca abre a partir da semana 2; a oficina aberta da Maré é outra atividade, diferente da mostra e do demo day.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Ações e condições"
            ],
            [
              "../guia/mecanicas.md",
              "Custos e memória"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Atividade",
          "title": "Laboratório e noites do campus",
          "text": "Laboratório livre abre a partir da semana 3, com horário diurno. Terça/quinta têm oportunidades nas semanas 2–4 (Saúde só 3–4); favores não usam essas noites.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Acesso aos ambientes"
            ],
            [
              "../../game/logic/agenda_semanal.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Retorno",
          "title": "Quarto e epílogo",
          "text": "Itens no quarto, favores e lembranças dependem da posse, do destino escolhido e do que foi vivido. A campanha termina: não há uma semana 9 para recuperar uma janela perdida.",
          "links": [
            [
              "../roteiros/abertura-e-epilogo.md",
              "Epílogo"
            ],
            [
              "../roteiros/favores/README.md",
              "Retornos e objetos"
            ]
          ]
        },
        {
          "week": 2,
          "kind": "Pista",
          "title": "Observar cadastro sem CPF",
          "text": "A observação opcional no ambulatório custa tempo. É preciso levar a pista à discussão de UC1; observação sozinha não confirma o acordo provisório.",
          "links": [
            [
              "../roteiros/saude.md",
              "Pista e uso na campanha"
            ],
            [
              "../../game/data/intermissoes_saude.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Artefato",
          "title": "UC1, inspeção e escrita livre",
          "text": "O notebook conserva requisito e critério redigidos, além dos registros. Confirmar a autoavaliação não corrige semanticamente o texto.",
          "links": [
            [
              "../roteiros/saude.md",
              "Cena e alternativas"
            ],
            [
              "../guia/mecanicas.md",
              "Registros e estado"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Atividade",
          "title": "Plano de capacidade e estudo",
          "text": "Os itens selecionados precisam caber na capacidade. A primeira cobertura e as decisões de estudo têm memória própria.",
          "links": [
            [
              "../roteiros/saude.md",
              "Planejamento e estudo"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Artefato",
          "title": "Bancada clínica e entrega incorporada",
          "text": "Compare obrigatórios, duplicidade, cadastro completo e dois casos provisórios. Revisão, ensaio e publicação não são a mesma operação.",
          "links": [
            [
              "../../game/logic/oficina_saude.rpy",
              "Regras e fonte"
            ],
            [
              "../../game/logic/entrega_projeto.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Pista",
          "title": "Papéis e restauração",
          "text": "As pistas de senha emprestada e backup sem restauração só aparecem no retorno se observadas e usadas nas condições da campanha.",
          "links": [
            [
              "../roteiros/saude.md",
              "Uso das pistas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Artefato",
          "title": "Demonstração no ISR-UG",
          "text": "O Instituto de Saúde Respiratória da Universidade da Guanabara recebe a equipe. A avaliação confere a cópia incorporada, os cinco casos e as pendências.",
          "links": [
            [
              "../../game/logic/avaliacao_projeto.rpy",
              "Regras e fonte"
            ],
            [
              "../roteiros/saude.md",
              "Encerramento"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Encontro",
          "title": "Joseph e o relato para Renan",
          "text": "Depois da reunião de arquitetura, Joseph precisa avisar um antigo estagiário sobre um defeito. Você ajuda a escrever passos, esperado e obtido. A resposta chega na semana 8, com risoto.",
          "links": [
            [
              "../../game/story/act4_arquitetura/evolucao_joseph.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Jogo",
          "title": "Shiu!",
          "text": "No aniversário surpresa, esconda a equipe e o bolo dos dois pontos de vista de Mateus.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Encontro",
          "title": "Almoço com Sônia",
          "text": "Sônia escreve de cor uma receita de risoto. O papel volta na semana 7.",
          "links": [
            [
              "../../game/story/encontros_semana7.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Opcional",
          "title": "A receita de Sônia",
          "text": "Joice segue a receita na cozinha da república e o risoto vira parede. Sônia vem ver o que ela fazia de memória e o papel não dizia.",
          "links": [
            [
              "../../game/story/encontros_semana7.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Opcional",
          "title": "Uma hora sem sistema",
          "text": "No tempo livre, Mateus e Sônia ensaiam a recepção com o sistema fora do ar.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Ações por semana"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Jogo",
          "title": "Só a lanterna",
          "text": "Na visita à casa de Joice, a luz acaba. Ache a vela, os fósforos e o caderno com a luz do celular.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Opcional",
          "title": "O cartaz da sopa",
          "text": "Guto copiou as flores de Joice com uma IA. Os três refazem o cartaz com tesoura e papel, com o nome de quem fez.",
          "links": [
            [
              "../../game/story/cartaz_sopa.rpy",
              "Roteiro"
            ],
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Jogo",
          "title": "Feche a saída",
          "text": "Rafa digitou a senha num cartaz falso. No Laboratório didático, ligue as camadas que param a saída de fichas. Dá para voltar pelo laboratório, até 22h.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Jogo",
          "title": "Todo mundo de olho aberto",
          "text": "Escolha a foto da equipe na última cena.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Final",
          "title": "O dia seguinte e a retrospectiva",
          "text": "Um final de carreira e um de vida se combinam, e a retrospectiva mostra as escolhas, o ranking e o álbum.",
          "links": [
            [
              "../guia/ranking-e-finais.md",
              "Ranking e finais"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Opcional",
          "title": "Um encontro com Joice",
          "text": "Com 10 de afinidade, em qualquer semana, o convite abre na conversa do celular. O encontro acontece no fim de semana e não usa o tempo livre.",
          "links": [
            [
              "../roteiros/favores/22-um-convite.md",
              "Um convite"
            ]
          ]
        }
      ],
      "budgets": [
        "120 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo."
      ],
      "slots": [
        "Dentro de scene_4, antes da volta para casa.",
        "Dentro de scene_9, no dia da entrevista.",
        "Dentro de scene_13, antes da volta para casa.",
        "No começo de scene_15, antes do aniversário.",
        "Após o estudo de scene_17.",
        "Dentro de scene_18, antes da decisão sobre o trabalho que restou.",
        "Após os testes, ainda dentro de scene_19.",
        "Dentro de scene_21, antes da viagem da avaliação ao Instituto."
      ]
    },
    "startup": {
      "title": "Startup · GranaGo",
      "doc": "../roteiros/startup.md",
      "weeks": [
        "O beta e o gasto duplicado",
        "Entrevistar e classificar",
        "Exclusão, histórias e inspeção",
        "Arquitetura e negociação",
        "Priorizar o MVP",
        "Implementar e revisar",
        "Carga, acessibilidade e privacidade",
        "Lojas, calouros e demo day"
      ],
      "scenes": [
        {
          "week": 1,
          "title": "scene_1_quarto — candidatura e escolha da vaga",
          "text": "A abertura compartilhada prepara pessoa, kit e candidatura antes de chamar a cadeia específica desta rota.",
          "source": "game/story/act1_descoberta/scene_1_quarto.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "st_01_chegada — o beta tem um problema",
          "text": "Tainá apresenta Otávio, Davi e Lorena, o aplicativo de gastos e o painel de métricas. As avaliações repetem total errado e impossibilidade de apagar um lançamento. O prazo de oito semanas une versão 1.0 e demo day; o jogador escolhe por onde começar a conhecer o trabalho e recebe os contatos da equipe.",
          "source": "game/story/rota_startup/st_01_chegada.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "st_02_reuniao_ciclo — mínimo no escopo",
          "text": "Vinícius abre a reunião e sai para falar com investidores. Tainá mostra Kanban e um ciclo curto que conserva descoberta, construção, testes e medição. A pergunta sobre MVP distingue resolver um problema real de entregar um app inteiro sem acabamento ou um protótipo só para o pitch.",
          "source": "game/story/rota_startup/st_02_reuniao_ciclo.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "st_03_casa_sem1 — sentir o duplicado",
          "text": "No ônibus, o jogador lança um lanche de R$ 7. O túnel derruba a conexão, um novo toque em Salvar e o reenvio fazem o total subir R$ 14. Em casa, o defeito deixa de ser só avaliação da loja: horário, lugar e passos viram perguntas para a entrevista.",
          "source": "game/story/rota_startup/st_03_casa_sem1.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "st_04_preparacao — dados para perguntar melhor",
          "text": "Lorena agrupa avaliações e suporte; Tainá prepara a entrevista com Bia e Vinícius. O roteiro adequado combina episódios recentes e dados já existentes, sem levar a tela pronta para aprovação. O estudo na sala de vidro também permite examinar a pasta da entrevista e guardar a diferença entre episódio e opinião.",
          "source": "game/story/rota_startup/st_04_preparacao.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "st_05_entrevista — Bia e Vinícius",
          "text": "Pedir a última situação em que o app atrapalhou revela o gasto duplicado. “Fácil” precisa virar algo que Bia consiga fazer; a divergência com o CEO deve voltar ao objetivo comum de confiar no total e continuar usando. As duas pessoas viram contatos; o Open Finance permanece uma ideia a investigar.",
          "source": "game/story/rota_startup/st_05_entrevista.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "st_06_classificacao — separar regra e hipótese",
          "text": "Excluir um gasto é comportamento funcional; abrir a lista com desempenho mensurável é não funcional. Importação bancária exige evidência e restrições como consentimento e parceiro autorizado. O feedback impede transformar pedido do CEO automaticamente em obrigação da versão 1.0 e incentiva anotar contexto suficiente para confirmar depois.",
          "source": "game/story/rota_startup/st_06_classificacao.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "st_07_social — conhecer Davi e Lorena",
          "text": "O primeiro app, a mudança da sala de aula para tecnologia e aplicativos bancários irritantes abrem histórias pessoais. Assistir a testes com calouros, jogar no sábado ou descansar dão respostas sociais diferentes. Lorena também poderá conduzir o Clube das Testers nas intermissões.",
          "source": "game/story/rota_startup/st_07_social.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "st_08_casa_sem2 — voltar ao contexto do defeito",
          "text": "Em casa, as anotações da entrevista e a conversa por mensagem aproximam o relato do ônibus da investigação técnica. A semana fecha a fase de levantamento. O jogador conserva o que aprendeu e prepara a passagem de queixa para história de usuário, critério e exceção.",
          "source": "game/story/rota_startup/st_08_casa_sem2.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "st_09_historias — R$ 100, R$ 80 ou cancelar",
          "text": "A história pede exclusão com confirmação para recuperar a confiança no total. O critério usa R$ 100 com um gasto de R$ 20: confirmar deixa R$ 80; cancelar mantém R$ 100. Há caça à ambiguidade e opção de organizar total, lançamentos e ações na prévia por seleção e troca de posições.",
          "source": "game/story/rota_startup/st_09_historias.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "st_10_almoco — vínculos no casarão",
          "text": "Sentar com Otávio e Davi ou com Tainá e Lorena abre conversas e laços diferentes. A equipe pequena ganha história fora das reuniões. O almoço funciona como pausa antes da inspeção: uma oportunidade de conhecer colegas, não um atalho para acertar todos os requisitos.",
          "source": "game/story/rota_startup/st_10_almoco.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "st_11_inspecao — três defeitos e uma escrita",
          "text": "O RF03 deixa “muito” sem medida; o RF05 omite confirmação, cancelamento e recálculo; RF08 e RNF02 entram em conflito sobre dados. Depois de inspecionar, o jogador redige requisito e critério para corrigir o valor de um gasto maior que zero e refletir a alteração na lista e no total.",
          "source": "game/story/rota_startup/st_11_inspecao.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "st_12_casa_sem3 — revisar o próprio rascunho",
          "text": "O texto escrito reaparece como foi guardado, ou como pendência se o exercício não foi confirmado. Surge outra pergunta: o que acontece ao corrigir um gasto de um mês já fechado? A escrita é retomável; a dúvida vai para Bia em vez de ser resolvida por suposição.",
          "source": "game/story/rota_startup/st_12_casa_sem3.rpy",
          "conditional": false
        },
        {
          "week": 4,
          "title": "st_13_arquitetura — um identificador e um acordo",
          "text": "O celular gera um identificador por lançamento e o servidor ignora repetições desse mesmo ID; valores ficam em centavos inteiros. Vinícius pede Open Finance. O jogador confirma entregar exclusão e duplicado primeiro ou investigar a parceria agora e renegociar a data. O acordo preserva qualidade e explicita que investigação não entrega integração.",
          "source": "game/story/rota_startup/st_13_arquitetura.rpy",
          "conditional": false
        },
        {
          "week": 4,
          "title": "st_14_comemoracao — mil estudantes",
          "text": "A equipe celebra o marco de cadastros com playlist, nomes de beta testers e guaraná. Os brindes podem valorizar retenção, acolhimento ou o próximo bug encontrado antes do usuário. A festa não resolve a métrica de produto: cadastro é um marco; voltar a usar continua sendo o desafio.",
          "source": "game/story/rota_startup/st_14_comemoracao.rpy",
          "conditional": false
        },
        {
          "week": 5,
          "title": "st_15_gestao — fazer caber",
          "text": "O plano escolhe dois de quatro itens: confirmação com cancelamento e lista/total após excluir ou sincronizar são necessários; medalhas e redes sociais ficam de fora. Riscos precisam de dono, gatilho e plano. Retenção e total conferido são mais úteis que downloads ou número de funcionalidades no demo day.",
          "source": "game/story/rota_startup/st_15_gestao.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "st_16_codificacao — reproduzir, corrigir e revisar",
          "text": "Testes do critério e do cancelamento precedem um PR pequeno. Na oficina, abrir a confirmação já apaga AL-18 na versão defeituosa: comparar antes/depois, trocar para excluir ao confirmar e testar cancelar, confirmar e desfazer produz evidência local. O review também questiona dados pessoais nos logs e a repetição do mesmo ID.",
          "source": "game/story/rota_startup/st_16_codificacao.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "st_16b_duas_noites — programei em duas noites",
          "text": "Vinícius fez com IA um app que avisa quando a bolsa cai. Duzentas e doze pessoas se inscreveram, e a lista de telefones está aberta para quem tiver o link. A equipe tira o app do ar, olha os acessos, avisa as pessoas e decide o que aproveitar do protótipo.",
          "source": "game/story/rota_startup/st_16b_duas_noites.rpy",
          "conditional": false
        },
        {
          "week": 7,
          "title": "st_17_testes_seguranca — pico e dados financeiros",
          "text": "O teste de carga simula o almoço dos calouros, em vez de confiar que a infraestrutura escalará sozinha. Tokens exigem armazenamento seguro; excluir conta precisa tratar dados e consentimentos. Pistas sobre conexões e e-mail nos logs ampliam a investigação. Resolver um bug sozinho até tarde reduz energia e tempo livre seguinte.",
          "source": "game/story/rota_startup/st_17_testes_seguranca.rpy",
          "conditional": false
        },
        {
          "week": 8,
          "title": "st_18_lancamento — lojas, calouros e demo day",
          "text": "A versão passa pelas lojas e deve chegar a 10%, 50% e 100% com acompanhamento e feature flag. O teste prévio de carga muda a passagem pelo pico: tranquila ou com correção após lentidão. Na Maré, o jogador ajuda a preparar o pitch, vê a prévia com o layout salvo e recebe a avaliação de Bia e Vinícius.",
          "source": "game/story/rota_startup/st_18_lancamento.rpy",
          "conditional": false
        }
      ],
      "branches": [
        {
          "week": 2,
          "question": "Entrevistar sobre o episódio ou propor função?",
          "options": [
            {
              "title": "Ouvir Bia e o contexto do erro",
              "effect": "O almoço duplicado e a confiança no total orientam o requisito."
            },
            {
              "title": "Partir da solução presumida",
              "effect": "O feedback pede um episódio concreto antes de validar a ideia."
            }
          ],
          "after": "Revisão orientada permite continuar. A primeira tentativa fica no percurso de aprendizagem.",
          "scene": "game/story/rota_startup/st_05_entrevista.rpy"
        },
        {
          "week": 4,
          "question": "Importação bancária ou base confiável primeiro?",
          "options": [
            {
              "title": "Base primeiro",
              "effect": "Exclusão segura e correção do duplicado ficam na 1.0; investigar a importação vem depois."
            },
            {
              "title": "Investigar agora",
              "effect": "Reserva uma semana de Otávio e renegocia a data; não declara integração bancária concluída."
            }
          ],
          "after": "O acordo escolhido reaparece no lançamento.",
          "scene": "game/story/rota_startup/st_13_arquitetura.rpy"
        },
        {
          "week": 6,
          "question": "Por onde começar o cartão de exclusão?",
          "options": [
            {
              "title": "Testes e PR pequeno",
              "effect": "Começa pelos critérios de confirmar e cancelar, com revisão delimitada."
            },
            {
              "title": "Codificar rápido ou reescrever a tela",
              "effect": "Recebe consequências e uma escolha de revisão: voltar aos testes da Bia e ao tamanho do cartão."
            }
          ],
          "after": "A revisão reconduz à implementação. Ensaiar e incorporar o candidato continuam sendo ações distintas.",
          "scene": "game/story/rota_startup/st_16_codificacao.rpy"
        },
        {
          "week": 6,
          "question": "Quando a exclusão remove o lançamento?",
          "options": [
            {
              "title": "Ao abrir a confirmação",
              "effect": "O cancelamento revela a perda indevida de AL-18."
            },
            {
              "title": "Só ao confirmar",
              "effect": "Cancelar preserva R$ 100; confirmar remove só AL-18 e leva a R$ 80; desfazer restaura."
            }
          ],
          "after": "São configurações experimentáveis na bancada, não rotas narrativas irreversíveis. Alterar a revisão exige repetir os casos antes de publicar a evidência.",
          "scene": "game/story/rota_startup/st_16_codificacao.rpy"
        }
      ],
      "events": [
        {
          "week": 1,
          "kind": "Item",
          "title": "Notebook, celular e kit",
          "text": "Coleta no quarto: notebook e celular entram na mochila; bloco, caneta e garrafa completam os materiais. A vaga seleciona uma campanha inteira.",
          "links": [
            [
              "../roteiros/abertura-e-epilogo.md",
              "Abertura e itens"
            ]
          ]
        },
        {
          "week": 2,
          "kind": "Atividade",
          "title": "Campus, biblioteca e oficina aberta",
          "text": "Aulas e grupo têm duração própria. Biblioteca abre a partir da semana 2; a oficina aberta da Maré é outra atividade, diferente da mostra e do demo day.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Ações e condições"
            ],
            [
              "../guia/mecanicas.md",
              "Custos e memória"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Atividade",
          "title": "Laboratório e noites do campus",
          "text": "Laboratório livre abre a partir da semana 3, com horário diurno. Terça/quinta têm oportunidades nas semanas 2–4 (Saúde só 3–4); favores não usam essas noites.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Acesso aos ambientes"
            ],
            [
              "../../game/logic/agenda_semanal.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Retorno",
          "title": "Quarto e epílogo",
          "text": "Itens no quarto, favores e lembranças dependem da posse, do destino escolhido e do que foi vivido. A campanha termina: não há uma semana 9 para recuperar uma janela perdida.",
          "links": [
            [
              "../roteiros/abertura-e-epilogo.md",
              "Epílogo"
            ],
            [
              "../roteiros/favores/README.md",
              "Retornos e objetos"
            ]
          ]
        },
        {
          "week": 2,
          "kind": "Pista",
          "title": "Clube das Testers",
          "text": "Joana, Rayane e Ítalo trazem condições de uso; encontros e pistas são opcionais e dependem da agenda.",
          "links": [
            [
              "../roteiros/startup.md",
              "Testers e retornos"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Artefato",
          "title": "História de usuário e critério",
          "text": "A escrita livre fica como redigida; cancelar e excluir são comportamentos diferentes. AL-17/AL-18 repetem recibo; TR-09 tem o mesmo preço, mas é outra compra.",
          "links": [
            [
              "../roteiros/startup.md",
              "Histórias e inspeção"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Atividade",
          "title": "Fazer caber o MVP",
          "text": "A seleção inicial de itens necessários é guardada; não é preciso aceitar toda função solicitada para entregar uma base confiável.",
          "links": [
            [
              "../roteiros/startup.md",
              "Planejamento"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Artefato",
          "title": "Exclusão e módulos da interface",
          "text": "Testar cancelar, confirmar e desfazer produz evidências. A ordem escolhida de total, lista e ações reaparece na prévia.",
          "links": [
            [
              "../../game/logic/oficina_trocado.rpy",
              "Regras e fonte"
            ],
            [
              "../../game/logic/artefatos_vivos.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Atividade",
          "title": "Testar carga e exposição de dados",
          "text": "A segurança e o comportamento na carga têm consequências no lançamento; ver um protótipo não comprova sincronização nem publicação.",
          "links": [
            [
              "../roteiros/startup.md",
              "Testes e segurança"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Artefato",
          "title": "Demo day da GranaGo",
          "text": "A versão apresentada retoma acordo, layout e cópia incorporada. Só os três casos da amostra observados e atuais sustentam a avaliação.",
          "links": [
            [
              "../../game/logic/avaliacao_projeto.rpy",
              "Regras e fonte"
            ],
            [
              "../roteiros/startup.md",
              "Lançamento e final"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Jogo",
          "title": "A lâmpada que apagou",
          "text": "Na festa dos mil estudantes, ache a lâmpada queimada cortando as suspeitas pela metade.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Encontro",
          "title": "A lata de Vinícius",
          "text": "Vinícius guarda as notas como a mãe guardava, numa lata de biscoito.",
          "links": [
            [
              "../../game/story/rota_startup/evolucao_vinicius.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Opcional",
          "title": "A fatura da nuvem",
          "text": "No tempo livre, Otávio mostra uma fatura que cresceu de uma noite para outra.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Ações por semana"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Opcional",
          "title": "Oitenta letras",
          "text": "Vinícius tenta dizer o que o GranaGo faz no texto da loja. O caderno da mãe dele volta no Demo Day da semana 8.",
          "links": [
            [
              "../../game/story/encontros_semana7.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Jogo",
          "title": "Só a lanterna",
          "text": "Na visita à casa de Joice, a luz acaba. Ache a vela, os fósforos e o caderno com a luz do celular.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Opcional",
          "title": "O cartaz da sopa",
          "text": "Guto copiou as flores de Joice com uma IA. Os três refazem o cartaz com tesoura e papel, com o nome de quem fez.",
          "links": [
            [
              "../../game/story/cartaz_sopa.rpy",
              "Roteiro"
            ],
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Jogo",
          "title": "Feche a saída",
          "text": "Rafa digitou a senha num cartaz falso. No Laboratório didático, ligue as camadas que param a saída de fichas. Dá para voltar pelo laboratório, até 22h.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Jogo",
          "title": "Todo mundo de olho aberto",
          "text": "Escolha a foto da equipe na última cena.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Final",
          "title": "O dia seguinte e a retrospectiva",
          "text": "Um final de carreira e um de vida se combinam, e a retrospectiva mostra as escolhas, o ranking e o álbum.",
          "links": [
            [
              "../guia/ranking-e-finais.md",
              "Ranking e finais"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Opcional",
          "title": "Um encontro com Joice",
          "text": "Com 10 de afinidade, em qualquer semana, o convite abre na conversa do celular. O encontro acontece no fim de semana e não usa o tempo livre.",
          "links": [
            [
              "../roteiros/favores/22-um-convite.md",
              "Um convite"
            ]
          ]
        }
      ],
      "budgets": [
        "120 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "210 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo."
      ],
      "slots": [
        "Entre a reunião inicial e a volta para casa.",
        "Após a convivência e a noite de quinta; antes da volta para casa.",
        "Após inspeção e noite de quinta; antes da volta para casa.",
        "Após as noites do campus e antes da comemoração.",
        "Dentro de st_15, antes da volta para casa.",
        "Dentro de st_16, após a revisão.",
        "Dentro de st_17, antes da continuação do expediente.",
        "Dentro de st_18, depois do pico e antes do demo day."
      ]
    },
    "corporativo": {
      "title": "Corporativo · Compasso",
      "doc": "../roteiros/corporativo.md",
      "weeks": [
        "O chamado sem explicação",
        "Conhecer a operação do legado",
        "Histórias, regras e inspeção",
        "Conviver e negociar",
        "Planejar a janela de implantação",
        "Implementar a regra no servidor",
        "Perfis, segurança e histórico",
        "Implantar, reverter e avaliar"
      ],
      "scenes": [
        {
          "week": 1,
          "title": "scene_1_quarto — candidatura e escolha da vaga",
          "text": "A abertura compartilhada prepara pessoa, kit e candidatura antes de chamar a cadeia específica desta rota.",
          "source": "game/story/act1_descoberta/scene_1_quarto.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "co_01_chegada — o chamado 48213",
          "text": "Valéria apresenta Jorge, Kauã e Ingrid na torre do Grupo Vértice. O SGC antigo continua em operação; o Compasso não recebe uma folha em branco. A tela com chamado resolvido e solução vazia estabelece o problema. Conversar com o legado, desenvolvimento ou qualidade oferece primeiros vínculos e perguntas.",
          "source": "game/story/rota_corporativo/co_01_chegada.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "co_02_ciclo_legado — entender antes de trocar",
          "text": "A mudança evolutiva deve preservar o que já funciona. A opção adequada combina compreender o comportamento atual e testes de regressão; reescrever tudo ou alterar diretamente a tela ignora dependências. RFC, CAB, janela e rollback entram no ciclo. Na central, o tempo livre pode revelar três ligações de acompanhamento em vinte minutos.",
          "source": "game/story/rota_corporativo/co_02_ciclo_legado.rpy",
          "conditional": false
        },
        {
          "week": 1,
          "title": "co_03_casa_sem1 — acesso é responsabilidade",
          "text": "Valéria envia referências para começar a leitura e o jogador decide como responder. O notebook conserva as orientações e o primeiro registro. Dados e chamados pertencem ao ambiente da empresa: receber acesso não autoriza retirar informações nem aprovar sozinho uma mudança em produção.",
          "source": "game/story/rota_corporativo/co_03_casa_sem1.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "co_04_preparacao — arqueologia do SGC",
          "text": "Chamados reais, código, rotinas do banco e pessoas devem ser cruzados; o manual de 2011 não prova o que roda agora. Jorge explica a regra das 72 horas e sua história. Registrar motivo e data no wiki transforma memória individual em referência que outra pessoa pode revisar.",
          "source": "game/story/rota_corporativo/co_04_preparacao.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "co_05_entrevista — central e campo",
          "text": "Rosângela e Edson contam a última dificuldade com um chamado. O jogador precisa esclarecer “fácil” e buscar o que cada um quer evitar, com um dado aceitável para ambos. As ligações da central e o retorno de campo ajudam a encontrar um problema comum sem escolher um vencedor pela hierarquia.",
          "source": "game/story/rota_corporativo/co_05_entrevista.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "co_06_avaliacao — desempenho e restrição",
          "text": "O requisito de tempo recebe número, carga e ponto de medição. A regra de não interromper o SGC limita a solução e exige gestão de mudanças. A classificação separa comportamento, qualidade e restrições do ambiente. Valéria devolve feedback e deixa espaço para conversar sobre o primeiro requisito mal escrito.",
          "source": "game/story/rota_corporativo/co_06_avaliacao.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "co_07_cafe — o legado tem história",
          "text": "Jorge e Kauã conversam sobre programar em 2008, trabalhar com legado e códigos estranhos. Perguntar o que vale trocar ou o que nunca pode mudar sem teste expõe perspectivas complementares. A conversa aproxima gerações sem transformar o sistema antigo ou quem o criou em vilão.",
          "source": "game/story/rota_corporativo/co_07_cafe.rpy",
          "conditional": false
        },
        {
          "week": 2,
          "title": "co_08_casa_sem2 — histórias além do expediente",
          "text": "A troca de mensagens continua o humor sobre o SGC e pode levar uma história a Jorge. O fechamento guarda a semana de fontes cruzadas, entrevistas e avaliação. Na etapa seguinte, o foco deixa de ser só saber que a consulta falha: será preciso definir exatamente o que deve aparecer para o solicitante.",
          "source": "game/story/rota_corporativo/co_08_casa_sem2.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "co_09_historias — estado e solução juntos",
          "text": "O critério liga a ação do suporte à consulta pública: Resolvido e o texto da solução aparecem juntos. Sem descrição, o chamado deve continuar Em atendimento e orientar o preenchimento. A ambiguidade é trabalhada antes do código. A prévia do Compasso mostra o fluxo proposto, ainda sem equivaler a implantação.",
          "source": "game/story/rota_corporativo/co_09_historias.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "co_10_almoco — memória e equipe",
          "text": "Sentar com Jorge e Ingrid ou com Valéria e Kauã aproxima pessoas e assuntos diferentes. A caneca e os causos do SGC reforçam a história do trabalho. Esses encontros preparam tanto a colaboração técnica quanto a homenagem de Jorge, sem substituir o registro das regras de negócio.",
          "source": "game/story/rota_corporativo/co_10_almoco.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "co_11_inspecao — reabrir não é só um botão",
          "text": "O RF-05 omite quem reabre, até quando, motivo e preservação da solução anterior. O RNF-01 exige medição; o fechamento com solução entra em conflito com a RN-07. A dona da regra participa da resolução. O jogador escreve requisito e critério de reabertura e o guarda com autoavaliação.",
          "source": "game/story/rota_corporativo/co_11_inspecao.rpy",
          "conditional": false
        },
        {
          "week": 3,
          "title": "co_12_casa_sem3 — reler e perguntar",
          "text": "O rascunho reaparece no celular ou continua registrado como pendência. O jogador pensa em quem reabre, por quê e o que fica visível. Uma foto enviada por Jorge convida a perguntar pelas pessoas e a guardar a memória no wiki, em vez de deixar tudo preso à conversa daquele dia.",
          "source": "game/story/rota_corporativo/co_12_casa_sem3.rpy",
          "conditional": false
        },
        {
          "week": 4,
          "title": "co_13_arquitetura — conviver e negociar",
          "text": "O Compasso cresce ao lado do SGC por uma camada de tradução e assume funções aos poucos. A trilha guarda inclusões com quem, perfil, quando e valores antes/depois. O pedido de WhatsApp pode ficar para investigação posterior ou ser investigado agora com data renegociada; o acordo precisa ser lido e confirmado com ambos.",
          "source": "game/story/rota_corporativo/co_13_arquitetura.rpy",
          "conditional": false
        },
        {
          "week": 4,
          "title": "co_14_comemoracao — o conhecimento de Jorge",
          "text": "Bolo, caneca e cartão coletivo preparam a homenagem. Propor o wiki Causos do SGC pode gerar a conquista Memória Viva quando Jorge aceita gravar; um brinde ou piada seguem outros retornos. A celebração reconhece o legado humano antes da preparação da mudança técnica.",
          "source": "game/story/rota_corporativo/co_14_comemoracao.rpy",
          "conditional": false
        },
        {
          "week": 5,
          "title": "co_15_gestao — uma janela com plano de volta",
          "text": "Cabem dois itens: consulta com estado/atendente/solução e bloqueio de resolução sem descrição cobrem a necessidade; tema de cores e PDF ficam de fora. A RFC normal precisa de impacto, regressão e rollback. Ensaiar a carga em cópia define a parada; ficar até 22h30 custa energia e trinta minutos da intermissão.",
          "source": "game/story/rota_corporativo/co_15_gestao.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "co_16_codificacao — regra no servidor",
          "text": "Testes de caracterização incluem a rotina das 72 horas antes de uma mudança pequena. Na oficina, o jogador compara bloqueio só na tela, atualização atômica do chamado e alteração de todos os chamados; só a segunda protege a operação correta. O PR precisa recusar descrição vazia na API, inclusive quando contém apenas espaços.",
          "source": "game/story/rota_corporativo/co_16_codificacao.rpy",
          "conditional": false
        },
        {
          "week": 6,
          "title": "co_16b_incidente — foi o Edson que ligou?",
          "text": "Às 7h10, a conta de Edson copia a agenda da empresa, e ele está em campo. Alguém ligou de madrugada e ganhou uma senha nova. Kauã e Jorge seguram o incidente sem perder o registro; depois a equipe decide quem avisar e que regra vale para trocar senha por telefone.",
          "source": "game/story/rota_corporativo/co_16b_incidente.rpy",
          "conditional": false
        },
        {
          "week": 7,
          "title": "co_17_testes_seguranca — tentar o acesso proibido",
          "text": "O quadro de rastreabilidade e a oficina de perfis verificam solicitante em chamado alheio, atendente em outro setor e atendente na trilha. A recusa deve acontecer na operação e deixar registro. Regressão cobre o SGC atingido pelo Compasso, incluindo RN-07 e relatório mensal. A senha no repositório deve ser relatada sem expor ou culpar colegas.",
          "source": "game/story/rota_corporativo/co_17_testes_seguranca.rpy",
          "conditional": false
        },
        {
          "week": 8,
          "title": "co_18_implantacao_avaliacao — voltar uma parte e continuar",
          "text": "Na janela de sábado, a carga de histórico falha. A decisão adequada reverte só esse passo, mantém a base conferida, registra o problema e agenda nova carga. O acordo muda piloto ou liberação ampla. Edson reabre a amostra com motivo e solução anterior preservada. A avaliação retorna às necessidades da central e do campo; Jorge e a equipe fecham os arcos sociais.",
          "source": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy",
          "conditional": false
        }
      ],
      "branches": [
        {
          "week": 2,
          "question": "Qual fonte explica o chamado?",
          "options": [
            {
              "title": "Cruzar pessoas, chamado, código e banco",
              "effect": "O levantamento confronta regra escrita e operação real."
            },
            {
              "title": "Tratar manual ou memória como verdade única",
              "effect": "A revisão mostra o que a fonte isolada não explica."
            }
          ],
          "after": "O projeto segue; a escolha inicial continua registrada.",
          "scene": "game/story/rota_corporativo/co_04_preparacao.rpy"
        },
        {
          "week": 6,
          "question": "Como publicar a resolução do chamado?",
          "options": [
            {
              "title": "Alterar só a tela",
              "effect": "Estado mostrado e estado interno podem divergir."
            },
            {
              "title": "Aplicar a todos",
              "effect": "Altera chamados que não foram escolhidos."
            },
            {
              "title": "Validar e publicar só o selecionado",
              "effect": "Operação atômica trata solução, estado, histórico e RN-07."
            }
          ],
          "after": "A bancada admite comparar e revisar configurações. O caso e a revisão demonstrados determinam a evidência.",
          "scene": "game/story/rota_corporativo/co_16_codificacao.rpy"
        },
        {
          "week": 4,
          "question": "WhatsApp entra agora ou depois da base?",
          "options": [
            {
              "title": "Base primeiro",
              "effect": "Consulta e bloqueio são a base; a integração fica para investigação posterior."
            },
            {
              "title": "Investigar agora",
              "effect": "Renegocia data e escopo de piloto. Parecer e liberação completa não ficam automaticamente entregues."
            }
          ],
          "after": "A avaliação retoma o acordo e as evidências; boa relação não libera uma integração.",
          "scene": "game/story/rota_corporativo/co_13_arquitetura.rpy"
        },
        {
          "week": 8,
          "question": "A janela de implantação ultrapassou o critério",
          "options": [
            {
              "title": "Respeitar o plano de parada",
              "effect": "A reversão parcial protege o histórico e permite retomar o trabalho."
            },
            {
              "title": "Improvisar sem conferir o critério",
              "effect": "O retorno orientado pede o plano de parada e a investigação."
            }
          ],
          "after": "A história volta à operação e à avaliação. Não há conserto de produção comprovado por uma escolha de diálogo.",
          "scene": "game/story/rota_corporativo/co_18_implantacao_avaliacao.rpy"
        }
      ],
      "events": [
        {
          "week": 1,
          "kind": "Item",
          "title": "Notebook, celular e kit",
          "text": "Coleta no quarto: notebook e celular entram na mochila; bloco, caneta e garrafa completam os materiais. A vaga seleciona uma campanha inteira.",
          "links": [
            [
              "../roteiros/abertura-e-epilogo.md",
              "Abertura e itens"
            ]
          ]
        },
        {
          "week": 2,
          "kind": "Atividade",
          "title": "Campus, biblioteca e oficina aberta",
          "text": "Aulas e grupo têm duração própria. Biblioteca abre a partir da semana 2; a oficina aberta da Maré é outra atividade, diferente da mostra e do demo day.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Ações e condições"
            ],
            [
              "../guia/mecanicas.md",
              "Custos e memória"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Atividade",
          "title": "Laboratório e noites do campus",
          "text": "Laboratório livre abre a partir da semana 3, com horário diurno. Terça/quinta têm oportunidades nas semanas 2–4 (Saúde só 3–4); favores não usam essas noites.",
          "links": [
            [
              "../roteiros/atividades-comuns.md",
              "Acesso aos ambientes"
            ],
            [
              "../../game/logic/agenda_semanal.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Retorno",
          "title": "Quarto e epílogo",
          "text": "Itens no quarto, favores e lembranças dependem da posse, do destino escolhido e do que foi vivido. A campanha termina: não há uma semana 9 para recuperar uma janela perdida.",
          "links": [
            [
              "../roteiros/abertura-e-epilogo.md",
              "Epílogo"
            ],
            [
              "../roteiros/favores/README.md",
              "Retornos e objetos"
            ]
          ]
        },
        {
          "week": 1,
          "kind": "Pista",
          "title": "Observar a central",
          "text": "O chamado 48213 tem estado Resolvido sem explicação suficiente; acompanhar o uso ajuda a separar estado e solução.",
          "links": [
            [
              "../roteiros/corporativo.md",
              "Central e chamado"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Artefato",
          "title": "Reabertura e critério RN-07",
          "text": "Regra, prazo e solução entram na especificação; a nota interna da central não vira automaticamente explicação pública.",
          "links": [
            [
              "../roteiros/corporativo.md",
              "Histórias e inspeção"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Convivência",
          "title": "Memória de Jorge",
          "text": "Homenagem e mentoria podem reconhecer os Causos do SGC e a caneca. São marcos sociais, sem aprovação técnica automática.",
          "links": [
            [
              "../roteiros/corporativo.md",
              "Homenagem, mentoria e objeto"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Atividade",
          "title": "Janela, capacidade e plano de volta",
          "text": "Escolhas de escopo e critérios de parada orientam o trabalho; o plano precisa distinguir intenção de ensaio realizado.",
          "links": [
            [
              "../roteiros/corporativo.md",
              "Gestão"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Artefato",
          "title": "Chamados, estado e histórico",
          "text": "A oficina compara patches e deixa rastro. O candidato pode ser guardado com pendências; o notebook não o corrige ao abrir.",
          "links": [
            [
              "../../game/logic/oficina_farol.rpy",
              "Regras e fonte"
            ],
            [
              "../../game/logic/entrega_projeto.rpy",
              "Regras e fonte"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Atividade",
          "title": "Tentar acessos por perfil",
          "text": "Esconder um botão não protege uma URL. Três recusas por perfil entram entre os sete casos/operações avaliados.",
          "links": [
            [
              "../../game/logic/avaliacao_projeto.rpy",
              "Regras e fonte"
            ],
            [
              "../roteiros/corporativo.md",
              "Testes e permissões"
            ]
          ]
        },
        {
          "week": 3,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Arco paralelo",
          "title": "Jardim e gato de Joice",
          "text": "Possibilidade de visita de 15 min na ocasião de casa, com convite e Joice presente. Conhecer o gato vem antes; entregar a tigela e voltar ao banco exigem semanas posteriores. Uma etapa não repete recompensa. O jardim independe de aceitar o retrato.",
          "links": [
            [
              "../roteiros/favores/09-foto-joice.md",
              "Jardim, presença e objeto"
            ],
            [
              "../../game/logic/favores_mundo.rpy",
              "Ordem e espera entre visitas"
            ]
          ]
        },
        {
          "week": 2,
          "kind": "Jogo",
          "title": "O tapa certo",
          "text": "No café da sexta, descubra o jeito da máquina de Jorge e deixe um bilhete que Kauã consiga seguir.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Encontro",
          "title": "A agenda do salão",
          "text": "A agenda que Kauã fez aos dezesseis anos parou. Ele encontra o próprio aviso de não mexer.",
          "links": [
            [
              "../../game/story/rota_corporativo/evolucao_kaua.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Opcional",
          "title": "O campo errado",
          "text": "Kauã quer limpar os nomes da agenda e descobre o que a madrinha guardava ali. A conversa fecha na semana 8.",
          "links": [
            [
              "../../game/story/encontros_semana7.rpy",
              "Roteiro"
            ]
          ]
        },
        {
          "week": 5,
          "kind": "Jogo",
          "title": "Só a lanterna",
          "text": "Na visita à casa de Joice, a luz acaba. Ache a vela, os fósforos e o caderno com a luz do celular.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 6,
          "kind": "Opcional",
          "title": "O cartaz da sopa",
          "text": "Guto copiou as flores de Joice com uma IA. Os três refazem o cartaz com tesoura e papel, com o nome de quem fez.",
          "links": [
            [
              "../../game/story/cartaz_sopa.rpy",
              "Roteiro"
            ],
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 7,
          "kind": "Jogo",
          "title": "Feche a saída",
          "text": "Rafa digitou a senha num cartaz falso. No Laboratório didático, ligue as camadas que param a saída de fichas. Dá para voltar pelo laboratório, até 22h.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Jogo",
          "title": "Todo mundo de olho aberto",
          "text": "Escolha a foto da equipe na última cena.",
          "links": [
            [
              "../guia/minigames.md#jogos-dentro-das-cenas",
              "Jogos dentro das cenas"
            ]
          ]
        },
        {
          "week": 8,
          "kind": "Final",
          "title": "O dia seguinte e a retrospectiva",
          "text": "Um final de carreira e um de vida se combinam, e a retrospectiva mostra as escolhas, o ranking e o álbum.",
          "links": [
            [
              "../guia/ranking-e-finais.md",
              "Ranking e finais"
            ]
          ]
        },
        {
          "week": 4,
          "kind": "Opcional",
          "title": "Um encontro com Joice",
          "text": "Com 10 de afinidade, em qualquer semana, o convite abre na conversa do celular. O encontro acontece no fim de semana e não usa o tempo livre.",
          "links": [
            [
              "../roteiros/favores/22-um-convite.md",
              "Um convite"
            ]
          ]
        }
      ],
      "budgets": [
        "120 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. O bloco retoma o dia: a hora real da cena pode reduzir a janela. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo.",
        "180 min nominais no bloco principal; viagens e atividades dividem esse orçamento. Cansaço e hora extra podem descontar tempo."
      ],
      "slots": [
        "Entre o ciclo do legado e a volta para casa.",
        "Após o café e antes da volta para casa.",
        "Após inspeção e noite de quinta; antes da volta para casa.",
        "Após as noites do campus e antes da comemoração.",
        "Dentro de co_15, antes do cartão de fim da semana.",
        "Dentro de co_16, antes do cartão de fim da semana.",
        "Dentro de co_17, antes do cartão de fim da semana.",
        "Antes de co_18 e da implantação/avaliação."
      ]
    }
  },
  "favors": [
    {
      "id": "mostra",
      "title": "Mostra dos três minutos",
      "doc": "../roteiros/favores/01-mostra.md",
      "condition": "Preparação só na semana 3, evento só na 4. O evento exige preparação anterior; retorno e continuidade são estados distintos.",
      "steps": [
        {
          "id": "preparar",
          "title": "Preparar os três cartões",
          "first": 3,
          "last": 3,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "evento",
          "title": "Participar da mostra",
          "first": 4,
          "last": 4,
          "place": "aceleradora",
          "minutes": 60,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "A pergunta que sobrou",
          "first": 5,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Visita de montagem com Helena",
          "first": 6,
          "last": 8,
          "place": "aceleradora",
          "minutes": 20,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "cartoes_mostra",
          "name": "Três cartões da mostra",
          "type": "proprio"
        },
        {
          "id": "passe_colaborador",
          "name": "Passe da edição da mostra",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "prova",
      "title": "Prova de consulta",
      "doc": "../roteiros/favores/02-prova.md",
      "condition": "Preparação só na semana 3. Fazer a prova e receber a devolutiva exigem as etapas anteriores, em semanas distintas.",
      "steps": [
        {
          "id": "preparar",
          "title": "Estudo ou descanso antes da prova",
          "first": 3,
          "last": 3,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "evento",
          "title": "Fazer a prova de consulta",
          "first": 4,
          "last": 7,
          "place": "predio_projeto",
          "minutes": 60,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Receber a devolutiva",
          "first": 5,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Rever um caso com Helena",
          "first": 6,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "folha_prova",
          "name": "Folha corrigida da optativa",
          "type": "documento"
        }
      ]
    },
    {
      "id": "concurso_joice",
      "title": "Bonita quando se move",
      "doc": "../roteiros/favores/03-concurso-joice.md",
      "condition": "É preciso conhecer Joice. Confirmar na semana 6 exige o encontro dela nessa semana. Evento na 7 ou relato na 8; ausência do evento continua registrada.",
      "steps": [
        {
          "id": "preparar",
          "title": "Observar a peça em movimento",
          "first": 4,
          "last": 5,
          "place": "mercado",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "confirmar",
          "title": "Combinar a apresentação após a revisão",
          "first": 6,
          "last": 6,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "evento",
          "title": "Acompanhar a apresentação de Joice",
          "first": 7,
          "last": 7,
          "place": "mercado",
          "minutes": 60,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "O que fica na pasta",
          "first": 8,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Experimentar um retalho com Joice",
          "first": 8,
          "last": 8,
          "place": "mercado",
          "minutes": 30,
          "energy": -1
        },
        {
          "id": "relato",
          "title": "Receber o relato de Joice (se não foi ao evento)",
          "first": 8,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0,
          "extra": true
        }
      ],
      "items": [
        {
          "id": "amostra_tecido",
          "name": "Amostra da peça de Joice",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "feira",
      "title": "Feira das coisas que ainda servem",
      "doc": "../roteiros/favores/04-feira.md",
      "condition": "Passeio só na semana 7. Trocas e empréstimos têm estados próprios; a consulta não oferece o item que já foi trocado.",
      "steps": [
        {
          "id": "preparar",
          "title": "Passear entre as mesas da feira",
          "first": 7,
          "last": 7,
          "place": "praca_campus",
          "minutes": 60,
          "energy": 0
        },
        {
          "id": "retorno",
          "title": "Voltar à mesa de retirada",
          "first": 8,
          "last": 8,
          "place": "praca_campus",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "feira_luminaria",
          "name": "Luminária de Nair",
          "type": "emprestimo"
        },
        {
          "id": "feira_caixa_costura",
          "name": "Caixa de costura trocada na feira",
          "type": "proprio"
        },
        {
          "id": "feira_porta_retrato",
          "name": "Porta-retrato restaurado",
          "type": "proprio"
        },
        {
          "id": "feira_desenho",
          "name": "Desenho da curva da luminária",
          "type": "documento"
        },
        {
          "id": "feira_receita",
          "name": "Receita de Nair, com lacuna anotada",
          "type": "documento"
        }
      ]
    },
    {
      "id": "jantar",
      "title": "Jantar para sete, panelas para três",
      "doc": "../roteiros/favores/05-jantar.md",
      "condition": "Preparação nas semanas 3–4; retorno posterior. Receita, participação e destino dos objetos dependem das escolhas.",
      "steps": [
        {
          "id": "preparar",
          "title": "Preparar e dividir a refeição",
          "first": 3,
          "last": 4,
          "place": "republica",
          "minutes": 60,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Voltar à cozinha",
          "first": 4,
          "last": 8,
          "place": "republica",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Planejar a prateleira compartilhada",
          "first": 5,
          "last": 8,
          "place": "republica",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "jantar_receita",
          "name": "Receita da refeição compartilhada",
          "type": "documento"
        },
        {
          "id": "jantar_panela_funda",
          "name": "Panela do colega",
          "type": "emprestimo"
        }
      ]
    },
    {
      "id": "cineclube",
      "title": "O filme que termina antes da hora",
      "doc": "../roteiros/favores/06-cineclube.md",
      "condition": "Preparar antes do evento, em semanas distintas. Acesso à cabine exige visita combinada; sessões alternativas dependem da visita concluída.",
      "steps": [
        {
          "id": "preparar",
          "title": "Conferir a cópia que chegou",
          "first": 5,
          "last": 6,
          "place": "cineclube",
          "minutes": 45,
          "energy": 0
        },
        {
          "id": "evento",
          "title": "Participar da sessão combinada",
          "first": 6,
          "last": 7,
          "place": "cineclube",
          "minutes": 60,
          "energy": 0
        },
        {
          "id": "retorno",
          "title": "Rever o programa no foyer",
          "first": 7,
          "last": 8,
          "place": "cineclube",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Conhecer a cabine com Celina",
          "first": 7,
          "last": 8,
          "place": "cineclube",
          "minutes": 20,
          "energy": 0
        },
        {
          "id": "filme_mare_estrelas",
          "title": "Sessão alternativa · Maré de Estrelas",
          "first": 7,
          "last": 8,
          "place": "cineclube",
          "minutes": 20,
          "energy": 0,
          "extra": true
        },
        {
          "id": "filme_ponte_nuvens",
          "title": "Sessão alternativa · A Ponte das Nuvens",
          "first": 7,
          "last": 8,
          "place": "cineclube",
          "minutes": 20,
          "energy": 0,
          "extra": true
        },
        {
          "id": "filme_cidade_orbital",
          "title": "Sessão alternativa · Cidade Orbital",
          "first": 7,
          "last": 8,
          "place": "cineclube",
          "minutes": 20,
          "energy": 0,
          "extra": true
        }
      ],
      "items": [
        {
          "id": "cine_cartao_programa",
          "name": "Cartão e programa da sessão",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "varal_chuva",
      "title": "O varal depois da chuva",
      "doc": "../roteiros/favores/07-varal-chuva.md",
      "condition": "Montagem precede retorno em semana posterior. Continuidade é conversa e exige retorno, sem inventar reserva. A troca confirmada controla a série exposta.",
      "steps": [
        {
          "id": "preparar",
          "title": "Montar a exposição coberta",
          "first": 5,
          "last": 6,
          "place": "aterro",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Ver o abrigo depois da montagem",
          "first": 6,
          "last": 8,
          "place": "aterro",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Conversar sobre a impressão",
          "first": 7,
          "last": 8,
          "place": "aterro",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "varal_impressao",
          "name": "Impressão da janela da tarde · Iara",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "campus_avesso",
      "title": "Campus pelo avesso",
      "doc": "../roteiros/favores/08-campus-avesso.md",
      "condition": "É preciso conhecer Joice. Primeiro passeio antes da semana 6; segundo passeio e seleção só na 6. A seleção pode ocorrer após o passeio na mesma semana.",
      "steps": [
        {
          "id": "preparar",
          "title": "Primeiro passeio de fotografias",
          "first": 4,
          "last": 5,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "evento",
          "title": "Segundo passeio de fotografias",
          "first": 6,
          "last": 6,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "selecionar",
          "title": "Montar e destinar a série",
          "first": 6,
          "last": 6,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "retorno",
          "title": "Três lugares ocupados",
          "first": 7,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Oficina de enquadramento",
          "first": 8,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": -1
        }
      ],
      "items": [
        {
          "id": "campus_suporte_fotos",
          "name": "Suporte de papel para três imagens",
          "type": "proprio"
        },
        {
          "id": "campus_camera",
          "name": "Câmera da oficina do campus",
          "type": "emprestimo"
        }
      ]
    },
    {
      "id": "foto_joice",
      "title": "Uma foto só minha",
      "doc": "../roteiros/favores/09-foto-joice.md",
      "condition": "É preciso conhecer Joice e ter dois encontros. Consentimento, destino, descarte e posse da foto geram retornos diferentes. A saída curta custa 30 min; orla normal ou café, 45 min. Escolher uma variante não realiza as outras.",
      "steps": [
        {
          "id": "preparar",
          "title": "Passeio e escolha do retrato",
          "first": 4,
          "last": 7,
          "place": "orla",
          "minutes": 45,
          "energy": 0
        },
        {
          "id": "retorno",
          "title": "Perto do copo de lápis",
          "first": 5,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Um canto para a lembrança",
          "first": 6,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "foto_joice_moldura",
          "name": "Moldura com retrato privado autorizado",
          "type": "proprio"
        },
        {
          "id": "foto_joice_bilhete",
          "name": "Bilhete de Joice sobre o passeio",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "portfolio",
      "title": "Uma vitrine, duas histórias",
      "doc": "../roteiros/favores/10-portfolio.md",
      "condition": "Apresentação precede retorno. Continuidade depende de conclusão e acesso solicitado, não só de visitar a galeria.",
      "steps": [
        {
          "id": "preparar",
          "title": "Montar a abertura com Nara",
          "first": 3,
          "last": 7,
          "place": "galeria",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Rever a placa da exposição",
          "first": 4,
          "last": 8,
          "place": "galeria",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Uma dobra na mesa de artistas",
          "first": 5,
          "last": 8,
          "place": "galeria",
          "minutes": 30,
          "energy": -1
        }
      ],
      "items": [
        {
          "id": "nara_zine",
          "name": "As casas acordadas · exemplar de Nara",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "catalogo",
      "title": "O catálogo que ficou grande demais",
      "doc": "../roteiros/favores/11-catalogo.md",
      "condition": "Revisar precede retorno. Bancada dos fundos exige o acesso combinado.",
      "steps": [
        {
          "id": "preparar",
          "title": "Revisar o catálogo com Sérgio",
          "first": 3,
          "last": 7,
          "place": "galeria",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Conferir a atualização de Sérgio",
          "first": 4,
          "last": 8,
          "place": "galeria",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Usar a bancada acompanhada",
          "first": 5,
          "last": 8,
          "place": "galeria",
          "minutes": 30,
          "energy": -1
        }
      ],
      "items": [
        {
          "id": "sergio_folha_catalogo",
          "name": "Catálogo anotado de Sérgio",
          "type": "documento"
        }
      ]
    },
    {
      "id": "academia",
      "title": "Tem lugar para mim nessa aula?",
      "doc": "../roteiros/favores/12-academia.md",
      "condition": "Revisão precede retorno. A visita ao estúdio exige confirmação, sem transformar consulta em participação.",
      "steps": [
        {
          "id": "preparar",
          "title": "Revisar a chegada com Antônio",
          "first": 3,
          "last": 7,
          "place": "academia",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Conferir o quadro na recepção",
          "first": 4,
          "last": 8,
          "place": "academia",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Conhecer o grupo no estúdio",
          "first": 5,
          "last": 8,
          "place": "academia",
          "minutes": 30,
          "energy": -1
        }
      ],
      "items": [
        {
          "id": "academia_cartao",
          "name": "Cartão do grupo Passo Livre",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "voluntariado",
      "title": "Sábado não tem gente infinita",
      "doc": "../roteiros/favores/13-voluntariado.md",
      "condition": "Combinar capacidade precede o retorno sobre o sábado. Proposta de oficina e oficina realizada são estados diferentes.",
      "steps": [
        {
          "id": "preparar",
          "title": "Combinar a manhã de oficinas",
          "first": 4,
          "last": 7,
          "place": "pontes",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Ouvir o que aconteceu no sábado",
          "first": 5,
          "last": 8,
          "place": "pontes",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Fazer um caderno com Aline",
          "first": 6,
          "last": 8,
          "place": "pontes",
          "minutes": 45,
          "energy": -1
        }
      ],
      "items": [
        {
          "id": "pontes_chave",
          "name": "Chave da sessão na sala de fazer",
          "type": "emprestimo"
        },
        {
          "id": "pontes_caderno",
          "name": "Caderno feito no Centro Pontes",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "animais",
      "title": "Conhecer antes de levar",
      "doc": "../roteiros/favores/14-animais.md",
      "condition": "Revisão da apresentação de Jujuba precede retorno. Passeio de Pingo exige acompanhamento; o favor não equivale a levar o animal para casa.",
      "steps": [
        {
          "id": "preparar",
          "title": "Revisar a apresentação de Jujuba",
          "first": 4,
          "last": 7,
          "place": "pontes",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Ouvir a pergunta que chegou",
          "first": 5,
          "last": 8,
          "place": "pontes",
          "minutes": 15,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Passeio acompanhado com Pingo",
          "first": 6,
          "last": 8,
          "place": "pontes",
          "minutes": 20,
          "energy": -1
        }
      ],
      "items": [
        {
          "id": "bento_caderno_campo",
          "name": "Caderno de campo do Pátio Animal",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "copa_aterro",
      "title": "A tabela também joga",
      "doc": "../roteiros/favores/15-campeonato-proposta.md",
      "condition": "Aceite e etapas anteriores. Remarcação só na semana 6; retorno depois. Consulta do site não confirma inscrição nem repete cobrança.",
      "steps": [
        {
          "id": "combinar",
          "title": "O quarto time · combinar a copa",
          "first": 3,
          "last": 4,
          "place": "aterro",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "conferir",
          "title": "Duas partidas, um campo · conferir",
          "first": 4,
          "last": 5,
          "place": "aterro",
          "minutes": 30,
          "energy": -1
        },
        {
          "id": "remarcar",
          "title": "O aviso que chegou pela metade",
          "first": 6,
          "last": 6,
          "place": "aterro",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "retorno",
          "title": "Quem olhou antes de sair",
          "first": 7,
          "last": 8,
          "place": "aterro",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "copa_casos",
          "name": "Casos que a tabela aprendeu",
          "type": "documento"
        },
        {
          "id": "copa_cartao",
          "name": "Cartão da Copa do Aterro",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "versoes_joice",
      "title": "Final, agora vai",
      "doc": "../roteiros/favores/17-versoes-joice.md",
      "condition": "Exige Joice conhecida. A visita final é opcional.",
      "steps": [
        {
          "id": "preparar",
          "title": "O arquivo que encolheu",
          "first": 4,
          "last": 7,
          "place": "predio_projeto",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "A cópia volta quando precisa?",
          "first": 5,
          "last": 8,
          "place": "cafe_esquina",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Um recado para cada versão",
          "first": 6,
          "last": 8,
          "place": "casa_joice",
          "minutes": 30,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "versoes_etiqueta",
          "name": "Etiqueta bordada por Joice",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "conta_sopa",
      "title": "A conta que não fecha",
      "doc": "../roteiros/favores/18-conta-sopa.md",
      "condition": "Exige Joice conhecida. Conclui no retorno; a visita da continuidade é opcional.",
      "steps": [
        {
          "id": "preparar",
          "title": "A quinta da sopa dá prejuízo",
          "first": 4,
          "last": 7,
          "place": "republica",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Sessenta reais por extenso",
          "first": 5,
          "last": 8,
          "place": "republica",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Quem avisa até terça",
          "first": 6,
          "last": 8,
          "place": "republica",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "guto_conta_lapis",
          "name": "Conta a lápis da sopa",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "camisas",
      "title": "Dois camisas 10",
      "doc": "../roteiros/favores/19-camisas.md",
      "condition": "Exige Joice conhecida. Conclui no retorno; a visita da continuidade é opcional.",
      "steps": [
        {
          "id": "preparar",
          "title": "Nove pessoas, oito camisas",
          "first": 4,
          "last": 7,
          "place": "mercado",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Quem fica com a 10",
          "first": 5,
          "last": 8,
          "place": "aterro",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "A camisa que sobrou",
          "first": 6,
          "last": 8,
          "place": "mercado",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "danilo_etiqueta_a0",
          "name": "Etiqueta A0 do time",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "plaquinha",
      "title": "A plaquinha do Pingo",
      "doc": "../roteiros/favores/20-plaquinha.md",
      "condition": "Exige Joice conhecida. Conclui no retorno; a visita da continuidade é opcional.",
      "steps": [
        {
          "id": "preparar",
          "title": "O que cabe na coleira",
          "first": 4,
          "last": 7,
          "place": "pontes",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "retorno",
          "title": "Perdido de mentira",
          "first": 5,
          "last": 8,
          "place": "pontes",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "Uma ligação de verdade",
          "first": 6,
          "last": 8,
          "place": "pontes",
          "minutes": 15,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "bento_plaquinha_teste",
          "name": "Chaveiro da primeira plaquinha",
          "type": "proprio"
        }
      ]
    },
    {
      "id": "pagina_joice",
      "title": "Uma página para os desenhos",
      "doc": "../roteiros/favores/21-pagina-joice.md",
      "condition": "Exige Joice conhecida e, para duas etapas, o convite para a casa dela. Para ver os sete encontros, comece na semana 3 ou 4.",
      "steps": [
        {
          "id": "preparar",
          "title": "Uma foto sem a sombra dela",
          "first": 3,
          "last": 7,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": -1
        },
        {
          "id": "catalogo",
          "title": "Uma frase para cada desenho",
          "first": 4,
          "last": 7,
          "place": "cafe_esquina",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "cor",
          "title": "Que cor você daria?",
          "first": 5,
          "last": 7,
          "place": "casa_joice",
          "minutes": 45,
          "energy": 0
        },
        {
          "id": "bilhetes",
          "title": "Os pedidos em bilhetes",
          "first": 5,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 30,
          "energy": -1
        },
        {
          "id": "painel",
          "title": "Um painel no lugar dos bilhetes",
          "first": 6,
          "last": 8,
          "place": "predio_projeto",
          "minutes": 45,
          "energy": -1
        },
        {
          "id": "robo",
          "title": "As regras do robô",
          "first": 7,
          "last": 8,
          "place": "casa_joice",
          "minutes": 30,
          "energy": 0
        },
        {
          "id": "continuidade",
          "title": "As tulipas de Bento",
          "first": 8,
          "last": 8,
          "place": "pontes",
          "minutes": 20,
          "energy": 0
        }
      ],
      "items": [
        {
          "id": "pagina_peca",
          "name": "Peça que você coloriu no ateliê de Joice",
          "type": "proprio"
        }
      ]
    }
  ],
  "joice": [
    {
      "title": "Rascunhos no campus",
      "text": "Ouvir, comparar com o estágio ou pedir uma pausa. É possível emprestar a caneta quando elegível. Convite de casa pode ser aceito ou preferido fora."
    },
    {
      "title": "Café e limites da semana",
      "text": "Compartilhar um marco, ouvir ou ficar sem falar de trabalho. O encontro pertence a esta semana, não é recuperado por uma conversa futura."
    },
    {
      "title": "A peça em movimento",
      "text": "Casa com convite, ou campus. Oferecer ajuda aceita o concurso; ouvir a história não aceita o favor silenciosamente."
    },
    {
      "title": "Companhia e escolhas de prioridade",
      "text": "Compartilhar, ouvir ou pedir companhia. Abraço exige escolha de consentimento; preferir só companhia conserva esse limite."
    },
    {
      "title": "Chuva e pausa",
      "text": "Casa com convite, ou campus. A CG depende de local, luz e roupa; não é um sistema de clima global."
    },
    {
      "title": "Rever sem apagar o começo",
      "text": "Encontro importante para confirmar o concurso. Sem realizá-lo, a confirmação exigida nessa semana não é liberada."
    },
    {
      "title": "Passeio sem obrigação de trabalhar",
      "text": "Praça ou campus conforme agenda. A Feira também só ocorre nesta semana: ambos disputam o bloco e as viagens."
    },
    {
      "title": "Pequena comemoração",
      "text": "Casa com convite, ou campus. A memória recupera os fatos compartilhados; não atribui testes ou etapas não realizados."
    }
  ]
};
